"""Offline tests for the iCIMS and Oracle Recruiting Cloud adapters and their discovery. Run: python3 crawler/test_icims_oracle.py"""
import os
import sys
import unittest
import urllib.error
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crawl  # noqa: E402
import discover  # noqa: E402
from usloc import is_us  # noqa: E402

CARD = '''<li class="row"><div class="iCIMS_JobCardItem">
<a class="iCIMS_Anchor" href="https://careers-acme.icims.com/jobs/{id}/{slug}/job?in_iframe=1" title="{id} - {title}">
<h3>{title}</h3></a>
<div class="header right"><dl><dt class="iCIMS_JobHeaderField">Job Locations</dt><dd class="iCIMS_JobHeaderData"><span>{loc}</span></dd></dl>
<dl><dt>Category</dt><dd><span>{cat}</span></dd></dl>
<dl><dt>Position Type</dt><dd><span>Full-Time</span></dd></dl></div>
<span class="field-label">Posted Date</span> <span title="{date} 9:30 AM">2 days ago</span>
<div class="col-xs-12 description">Run NGS assays</div></div></li>'''


def page(cards, n_pages):
    body = "".join(CARD.format(**c) for c in cards)
    return f'<html><body><ul>{body}</ul><div>Page 1 of {n_pages}</div><a href="?pr=1">next</a></body></html>'


P0 = page([dict(id=2700, slug="scientist-i", title="Scientist I", loc="US-NJ-Moorestown", cat="R&amp;D", date="12/22/2026"),
           dict(id=2701, slug="tech", title="Lab Tech", loc="CA-ON-Toronto | US-MA-Boston", cat="Ops", date="1/5/2027")], 2)
P1 = page([dict(id=2702, slug="dir", title="Director", loc="GB-London", cat="Mgmt", date="12/2/2026"),
           dict(id=2700, slug="scientist-i", title="Scientist I", loc="US-NJ-Moorestown", cat="R&amp;D", date="12/22/2026")], 2)


class ICIMS(unittest.TestCase):
    def test_place(self):
        self.assertEqual(crawl._icims_place("US-NJ-Moorestown"), "Moorestown, NJ")
        self.assertEqual(crawl._icims_place("CA-ON-Toronto | US-MA-Boston"), "Toronto, ON, Canada; Boston, MA")
        self.assertEqual(crawl._icims_place("US-NJ-Newark, US-NY-New York"), "Newark, NJ; New York, NY")
        self.assertEqual(crawl._icims_place("GB-London"), "London, United Kingdom")
        self.assertEqual(crawl._icims_place("US-CA"), "CA, US")
        self.assertEqual(crawl._icims_place("Remote"), "Remote")
        self.assertEqual(crawl._icims_place("IN-TN-Chennai"), "Chennai, TN, India")
        self.assertFalse(is_us(crawl._icims_place("IN-TN-Chennai")))      # TN would read as Tennessee
        self.assertFalse(is_us(crawl._icims_place("CA-QC-Laval")))        # CA would read as California

    def test_parse(self):
        jobs, ids, last = crawl.icims_parse_page(P0, "https://careers-acme.icims.com")
        self.assertEqual(ids, ["2700", "2701"])
        self.assertEqual(last, 1)
        j = jobs[0]
        self.assertEqual((j["title"], j["location"], j["department"], j["posted"], j["et"]),
                         ("Scientist I", "Moorestown, NJ", "R&D", "2026-12-22", "full"))
        self.assertEqual(j["url"], "https://careers-acme.icims.com/jobs/2700/scientist-i/job")   # no in_iframe
        self.assertEqual(jobs[1]["posted"], "2027-01-05")
        self.assertEqual(jobs[1]["location"], "Toronto, ON, Canada; Boston, MA")

    def test_location_without_label(self):
        h = '<li><div class="iCIMS_JobCardItem"><a href="/jobs/9/x/job"><h3>X</h3></a><span>US-TX-Austin</span></div></li>'
        jobs, ids, _ = crawl.icims_parse_page(h, "https://a.icims.com")
        self.assertEqual(jobs[0]["location"], "Austin, TX")
        self.assertEqual(jobs[0]["url"], "https://a.icims.com/jobs/9/x/job")

    def test_paging_and_dedupe(self):
        seen = []

        def fake(url, headers=None, tries=3):
            seen.append(url)
            return P0 if "pr=0" in url else P1
        with mock.patch.object(crawl, "http_text", fake), mock.patch.object(crawl.time, "sleep"):
            jobs = crawl.icims({"platform": "icims", "slug": "careers-acme"})
        self.assertEqual(len(seen), 2)                       # stops at "Page 1 of 2"
        self.assertEqual([j["title"] for j in jobs], ["Scientist I", "Lab Tech", "Director"])   # 2700 not doubled
        self.assertTrue(all(u.startswith("https://careers-acme.icims.com/") for u in seen))

    def test_custom_host_and_empty(self):
        with mock.patch.object(crawl, "http_text", lambda u, headers=None, tries=3: "<html>no jobs</html>") as _:
            self.assertEqual(crawl.icims({"slug": "jobs.example.org"}), [])

    def test_us_filter(self):
        jobs, _, _ = crawl.icims_parse_page(P0 + P1.split("<ul>")[1], "https://a.icims.com")
        us = [j["title"] for j in jobs if is_us(j["location"])]
        self.assertIn("Scientist I", us)
        self.assertNotIn("Director", us)


def req(i, title, posted, loc="Houston, TX, United States", **kw):
    d = {"Id": str(i), "Title": title, "PostedDate": posted, "PrimaryLocation": loc, "JobFamily": "Lab",
         "WorkplaceType": "Hybrid", "secondaryLocations": [{"Name": "Dallas, TX, United States"}]}
    d.update(kw)
    return d


class Oracle(unittest.TestCase):
    def fake(self, sites, reqs_by_offset=None, log=None):
        def f(url, body=None, headers=None, tries=3):
            if log is not None:
                log.append(url)
            if "recruitingCESites" in url:
                return {"items": sites}
            site = url.split("siteNumber=")[1].split(",")[0]
            if site != "CX_1001":
                raise urllib.error.HTTPError(url, 400, "bad", {}, None)
            off = int(url.split("offset=")[1].split(",")[0])
            lim = int(url.split("limit=")[1].split(",")[0])
            rs = (reqs_by_offset or {}).get(off, []) if lim > 1 else [{}]
            return {"items": [{"TotalJobsCount": 3, "requisitionList": rs if lim > 1 else [{"Id": "1"}]}]}
        return f

    def test_site_detection_from_tenant(self):
        with mock.patch.object(crawl, "http_json", self.fake([{"SiteNumber": "CX_1001", "SiteName": "External Careers"}])):
            crawl._ORACLE_SITE_CACHE.clear()
            self.assertEqual(crawl.oracle_site("t1.fa.us2.oraclecloud.com"), "CX_1001")

    def test_site_detection_by_guess(self):
        with mock.patch.object(crawl, "http_json", self.fake([])):
            crawl._ORACLE_SITE_CACHE.clear()
            self.assertEqual(crawl.oracle_site("t2.fa.us2.oraclecloud.com"), "CX_1001")
        self.assertEqual(crawl.oracle_site("x", "CX_7"), "CX_7")

    def test_adapter(self):
        today = crawl.dt.date.today().isoformat()
        rs = [req(1, "Scientist", today + "T00:00:00+00:00"), req(2, "Old", "2000-01-01"),
              req(3, "Tech", "", loc="Toronto, ON", PrimaryLocationCountry="CA", secondaryLocations=[])]
        log = []
        with mock.patch.object(crawl, "http_json", self.fake([], {0: rs}, log)), mock.patch.object(crawl.time, "sleep"):
            crawl._ORACLE_SITE_CACHE.clear()
            jobs = crawl.oracle({"platform": "oracle", "slug": "t3.fa.us2.oraclecloud.com"})
        self.assertEqual([j["title"] for j in jobs], ["Scientist", "Tech"])        # the 2000 job is past the cut
        j = jobs[0]
        self.assertEqual(j["url"], "https://t3.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/1")
        self.assertEqual(j["location"], "Houston, TX, United States; Dallas, TX, United States")
        self.assertEqual((j["posted"], j["wp"]), (today, "hybrid"))
        self.assertFalse(is_us(jobs[1]["location"]))
        self.assertTrue(any("finder=findReqs;siteNumber=CX_1001,limit=200,offset=0,sortBy=POSTING_DATES_DESC" in u for u in log))
        self.assertEqual(sum("offset=200" in u for u in log), 0)                    # TotalJobsCount reached: no more pages

    def test_explicit_site_in_slug(self):
        log = []
        with mock.patch.object(crawl, "http_json", self.fake([], {0: []}, log)):
            crawl.oracle({"slug": "h.fa.us2.oraclecloud.com/CX_1001"})
        self.assertFalse(any("recruitingCESites" in u for u in log))


class Discover(unittest.TestCase):
    def links(self, text):
        out = []
        for rx, fn in discover.LINKS[-2:]:
            for m in rx.finditer(text):
                with mock.patch.object(discover, "board", lambda p, **a: (p, a)):
                    out.append(fn(m.groups()))
        return out

    def test_icims_link(self):
        self.assertEqual(self.links('<a href="https://jobs-acme.icims.com/jobs/intro?hashed=-1">'), [("icims", {"slug": "jobs-acme"})])

    def test_oracle_links(self):
        t = ('<a href="https://hdkk.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/jobs">'
             '<a href="https://iaaxmg.fa.ocs.oraclegovcloud.com/hcmUI/CandidateExperience/en-US/">')
        self.assertEqual(self.links(t), [("oracle", {"slug": "hdkk.fa.us6.oraclecloud.com/CX_1001"}),
                                         ("oracle", {"slug": "iaaxmg.fa.ocs.oraclegovcloud.com"})])

    def test_index_patterns(self):
        pats = {(p, pat): rx for p, pat, rx in discover.INDEX_PATTERNS}
        self.assertIn(("icims", "*.icims.com"), pats)
        self.assertIn(("oracle", "*.oraclegovcloud.com"), pats)

    def test_guesses(self):
        g = discover.icims_guesses("Acme Therapeutics, Inc.", "acme.com")
        self.assertIn("careers-acme", g)
        self.assertIn("jobs-acme", g)
        self.assertIn("careers-acmetherapeutics", g)

    def test_try_icims_rejects_non_portal(self):
        with mock.patch.object(discover, "_text", lambda u: None):
            self.assertIsNone(discover.try_icims("careers-nope"))
        with mock.patch.object(discover, "_text", lambda u: "<html>parked domain</html>"):
            self.assertIsNone(discover.try_icims("careers-nope"))

    def test_careers_url(self):
        self.assertEqual(discover.careers_url({"platform": "oracle", "slug": "h.fa.us2.oraclecloud.com"}),
                         "https://h.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/jobs")
        self.assertEqual(discover.careers_url({"platform": "icims", "slug": "careers-x"}), "https://careers-x.icims.com/jobs/search")


if __name__ == "__main__":
    unittest.main()
