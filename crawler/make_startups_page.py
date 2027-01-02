#!/usr/bin/env python3
"""Write startups/index.html (US startups and small companies) and all/index.html (every US job on every
job board read) from index.html.

Both pages share one source: this copies index.html, points it at data/site-startups.json and the
shared files one folder up, gives it job fields for every kind of work, and swaps the headline. Run it
after editing index.html; the publish workflow also runs it, so the two pages always match.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
s = SOURCE

# Job fields: kept in page_fields.py so the crawler can use them too.
from page_fields import FIELDS, ALL_FIELDS  # noqa: E402


def sync_share_tags(html):
    """Link previews (Slack, WhatsApp …) show the page's own title and description."""
    import re as _re
    t = _re.search(r"<title>(.*?)</title>", html, _re.S)
    d = _re.search(r'<meta name="description" content="(.*?)">', html)
    if t:
        html = _re.sub(r'<meta property="og:title" content=".*?">', lambda m: f'<meta property="og:title" content="{t.group(1)}">', html)
    if d:
        html = _re.sub(r'<meta property="og:description" content=".*?">', lambda m: f'<meta property="og:description" content="{d.group(1)}">', html)
    return html


def swap(a, b):
    global s
    if a not in s:
        raise SystemExit(f"make_startups_page: can't find {a[:60]!r} in index.html")
    s = s.replace(a, b)


def between(start_marker, end_marker, new):
    global s
    i = s.index(start_marker)
    j = s.index(end_marker, i) + len(end_marker)
    s = s[:i] + new + s[j:]


def make(folder, page, nav, title, description, h1, lede):
    global s
    s = SOURCE
    swap('<script src="site.config.js"></script>',
         '<script src="../site.config.js"></script>\n<script>window.PAGE=' + json.dumps(page) + '</script>\n'
         # every company here is shown the same way and every job is from its own job board
         '<style>#sizegroup,#srcgroup{display:none}</style>')
    swap('href="data/feed.xml"', 'href="../data/feed.xml"')
    # start downloading this page's own job list early (the All page loads its parts as needed instead)
    pre = '<link rel="preload" href="data/site.json" as="fetch" crossorigin="anonymous" id="predata">\n'
    swap(pre, "" if page.get("sharded") else pre.replace('href="data/site.json"', f'href="{page["data"]}"'))
    swap('<a class="brand" href="./">', '<a class="brand" href="../">')
    swap('<a class="nav" href="startups/" id="otherpage">Startup jobs</a><a class="nav" href="all/" id="allpage">All US jobs</a>'
         '<a class="nav" href="https://internships.myjobspotter.com/" id="internpage">Internships</a>', nav)
    if page.get("brand_name"):
        swap('<i aria-hidden="true"></i>Biotech &amp; Genomics Jobs</a>', f'<i aria-hidden="true"></i>{page["brand_name"]}</a>')
    if page.get("home"):   # served on its own address: say so to search engines, and send visitors there
        swap("<title>", f'<link rel="canonical" href="{page["home"]}">\n<script>if(/(^|\\.)myjobspotter\\.com$/.test(location.hostname)'
             f'&&location.origin+"/"!=={json.dumps(page["home"])})location.replace({json.dumps(page["home"])}+location.search+location.hash)</script>\n<title>')
    between("<title>", "</title>", f"<title>{title}</title>")
    between('<meta name="description"', ">", f'<meta name="description" content="{description}">')
    between('<h1 id="headline">', "</h1>", f'<h1 id="headline">{h1}</h1>')
    between('<p class="lede">', "</p>", f'<p class="lede">{lede}</p>')
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    open(os.path.join(ROOT, folder, "index.html"), "w", encoding="utf-8").write(sync_share_tags(s))
    print(f"wrote {folder}/index.html")


make("startups", {"startups": True, "data": "../data/site-startups.json", "fields": FIELDS},
     '<a class="nav" href="../" id="otherpage">Biotech jobs</a><a class="nav" href="../all/" id="allpage">All US jobs</a>'
     '<a class="nav" href="https://internships.myjobspotter.com/" id="internpage">Internships</a>',
     "Startup jobs in the US: openings at startups and small companies",
     "Jobs at thousands of US startups and small companies, in every field, read straight from their own job boards and checked every day.",
     "Jobs at US startups and small companies",
     "Openings from the past month at thousands of startups and small companies, in every field from engineering to sales, read straight "
     "from their own job boards and checked every morning. Many never reach LinkedIn or Indeed. "
     "A company counts as a startup or small company here when it has at most 100 open jobs in all "
     "(Y Combinator companies: at most 1,000 people); large employers are on the other lists.")
make("all", {"startups": True, "sharded": True, "data": "../data/site.json", "index": "data/index.json.gz", "shards": "data/",
             "fields": ALL_FIELDS},
     '<a class="nav" href="../" id="otherpage">Biotech jobs</a><a class="nav" href="../startups/" id="allpage">Startup jobs</a>'
     '<a class="nav" href="https://internships.myjobspotter.com/" id="internpage">Internships</a>',
     "All US jobs from the past month, straight from employers' own job boards",
     "US openings posted in the past month on tens of thousands of employers' own job boards, in every field, checked every day. Search by state, town or ZIP code.",
     "Every US job, straight from the employer",
     "Openings read directly from the job boards of tens of thousands of US employers, large and small, in every "
     "field, posted in the past month and checked every day, including many that never reach LinkedIn or Indeed. Pick a state, or type a "
     "town or ZIP code, to see the jobs there.")
make("internships", {"startups": True, "data": "../data/site-internships.json", "fields": ALL_FIELDS,
                     "ets": [["intern", "Internship"], ["coop", "Co-op"], ["apprentice", "Apprenticeship"],
                             ["grad", "Graduate & PhD research"], ["part", "Part-time student job"]],
                     "home": "https://internships.myjobspotter.com/", "brand_name": "My Job Spotter Internships",
                     "alerts": {"form": "https://mail.myjobspotter.com/alert", "filtersField": "INTERN_ALERT",
                                "freqField": "INTERN_ALERT_FREQ", "allowAll": True, "allName": "internship"}},
     '<a class="nav" href="https://biotech.myjobspotter.com/" id="otherpage">Biotech jobs</a>'
     '<a class="nav" href="https://biotech.myjobspotter.com/startups/" id="allpage">Startup jobs</a>'
     '<a class="nav" href="https://biotech.myjobspotter.com/all/" id="internpage">All US jobs</a>',
     "Internships: summer internships, co-ops and student jobs in the US",
     "Summer internships, co-ops, apprenticeships and student positions at thousands of US employers, read straight from their own job boards and checked every day.",
     "Internships, straight from the employer",
     "Summer internships, co-ops, apprenticeships and other student positions in every field, from thousands of companies, "
     "labs and startups, read directly from their own job boards and checked every morning. Save a search to get new ones by email.")

import tech as _tech   # noqa: E402
make("tech", {"startups": True, "sharded": True, "data": "../data/site.json", "index": "data/index.json.gz", "shards": "data/",
              "fields": _tech.FIELDS, "home": "https://it.myjobspotter.com/", "brand_name": "My Job Spotter Tech",
              "alerts": {"form": "https://mail.myjobspotter.com/alert", "filtersField": "IT_ALERT",
                         "freqField": "IT_ALERT_FREQ", "allowAll": True, "allName": "tech"}},
     '<a class="nav" href="https://biotech.myjobspotter.com/" id="otherpage">Biotech jobs</a>'
     '<a class="nav" href="https://biotech.myjobspotter.com/all/" id="allpage">All US jobs</a>'
     '<a class="nav" href="https://internships.myjobspotter.com/" id="internpage">Internships</a>',
     "Tech jobs in the US: software, data, AI, cybersecurity and IT, straight from employers",
     "Software, data, AI and machine learning, cybersecurity, cloud and IT jobs at thousands of US employers, read straight from their own job boards and checked every day.",
     "Tech jobs, straight from the employer",
     "Software engineering, data, AI, cybersecurity, cloud, IT support and other computing jobs, read directly from the "
     "job boards of thousands of US companies, startups and agencies and checked every day. Pick a state, or type a town "
     "or ZIP code, and save a search to get new jobs by email.")
