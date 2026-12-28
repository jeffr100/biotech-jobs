"""Offline tests for the generic JobPosting (JSON-LD) reader. Run: python3 crawler/test_jsonld.py"""
import gzip, html, json, os, sys, unittest
from unittest import mock
sys.path.insert(0, os.path.dirname(__file__))
import crawl  # noqa: E402

FUT = "2999-01-01"


def jp(title, **kw):
    d = {"@type": "JobPosting", "title": title, "datePosted": "2026-12-20", "validThrough": FUT,
         "jobLocation": {"@type": "Place", "address": {"addressLocality": "Boston", "addressRegion": "MA",
                                                       "addressCountry": "US"}}}
    d.update(kw)
    return d


def page(obj, escaped=False):
    j = json.dumps(obj)
    if escaped:
        j = html.escape(j)
    return f'<html><script type="application/ld+json">{j}</script></html>'


class Site:
    """Fake web: url -> text/bytes. Missing = 404."""
    def __init__(self, files):
        self.files = files

    def text(self, url, tries=3, headers=None):
        if url not in self.files:
            raise OSError("404")
        v = self.files[url]
        return v if isinstance(v, str) else v.decode()

    def sm(self, url):
        if url not in self.files:
            raise OSError("404")
        v = self.files[url]
        v = v if isinstance(v, bytes) else v.encode()
        return gzip.decompress(v).decode() if v[:2] == b"\x1f\x8b" else v.decode()

    def run(self, slug="https://x.com"):
        with mock.patch.object(crawl, "http_text", self.text), mock.patch.object(crawl, "_sitemap_text", self.sm):
            return crawl.jsonld({"platform": "jsonld", "slug": slug})


def urlset(*urls):
    return "<urlset>" + "".join(f"<url><loc>{u}</loc><lastmod>2999-01-01</lastmod></url>" for u in urls) + "</urlset>"


class T(unittest.TestCase):
    def test_postings_shapes(self):
        g = {"@graph": [{"@type": "WebSite"}, jp("A")]}
        self.assertEqual(len(crawl._postings(page(g))), 1)
        self.assertEqual(len(crawl._postings(page([jp("A"), jp("B")]))), 2)
        self.assertEqual(len(crawl._postings(page(jp("A"), escaped=True))), 1)
        self.assertEqual(len(crawl._postings(page({"@type": ["Thing", "JobPosting"], "title": "T"}))), 1)
        self.assertEqual(len(crawl._postings(page({"@type": "https://schema.org/JobPosting", "title": "T"}))), 1)
        il = {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "item": jp("A")}]}
        self.assertEqual(len(crawl._postings(page(il))), 1)
        self.assertEqual(crawl._postings("<html>no ld</html>"), [])

    def test_robots_index_gz_cdata(self):
        s = Site({
            "https://x.com/robots.txt": "User-agent: *\nSitemap: https://x.com/sm-index.xml\n",
            "https://x.com/sm-index.xml": "<sitemapindex><sitemap><loc>https://x.com/blog.xml</loc></sitemap>"
                                          "<sitemap><loc><![CDATA[https://x.com/jobs-sitemap.xml.gz]]></loc></sitemap></sitemapindex>",
            "https://x.com/jobs-sitemap.xml.gz": gzip.compress(urlset(
                "https://x.com/jobs/1-chemist", "https://x.com/jobs/2-biologist?a=1&amp;b=2", "https://x.com/about").encode()),
            "https://x.com/jobs/1-chemist": page(jp("Chemist")),
            "https://x.com/jobs/2-biologist?a=1&b=2": page({"@graph": [jp("Biologist")]}, escaped=True),
        })
        r = s.run()
        self.assertEqual(sorted(j["title"] for j in r), ["Biologist", "Chemist"])
        self.assertIn("MA", r[0]["location"])

    def test_expired_and_dupes(self):
        s = Site({"https://x.com/sitemap.xml": urlset("https://x.com/job/a1", "https://x.com/job/a2"),
                  "https://x.com/job/a1": page(jp("Old", validThrough="2001-01-01")),
                  "https://x.com/job/a2": page(jp("New", url="https://x.com/job/a2"))})
        self.assertEqual([j["title"] for j in s.run()], ["New"])

    def test_listing_paging_fallback(self):
        s = Site({"https://x.com/careers": '<a href="/jobs/one-x">j</a><link rel="next" href="/careers?page=2">'
                                           + page({"@type": "ItemList", "itemListElement": [{"item": jp("L1")}]}),
                  "https://x.com/careers?page=2": '<a href="/jobs/two-y">j</a>' + page(jp("L2")),
                  "https://x.com/jobs/one-x": page(jp("P1")), "https://x.com/jobs/two-y": page(jp("P2"))})
        self.assertEqual(sorted(j["title"] for j in s.run()), ["L1", "L2", "P1", "P2"])

    def test_nothing(self):
        self.assertEqual(Site({}).run(), [])

    def test_timeout_keeps_partial(self):
        s = Site({"https://x.com/sitemap.xml": urlset("https://x.com/job/a1", "https://x.com/job/a2"),
                  "https://x.com/job/a1": page(jp("One"))})
        orig = s.text

        def t(url, tries=3, headers=None):
            if url.endswith("a2"):
                raise TimeoutError("slow")
            return orig(url)
        s.text = t
        self.assertEqual([j["title"] for j in s.run()], ["One"])


if __name__ == "__main__":
    unittest.main()
