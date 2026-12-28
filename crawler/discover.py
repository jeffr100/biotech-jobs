#!/usr/bin/env python3
"""Find job boards for US biotech, genomics, life-science tools and diagnostics companies.

Three passes (all write data/companies.json, plus a report in data/discover-report.json):

1. Tracked companies without a readable job board (most of data/companies.json): try likely board
   names on Greenhouse, Lever, Ashby, SmartRecruiters, Workable, BambooHR, Recruitee and Breezy, and
   read the company's careers page / website for links to any of those or to Workday.
2. New companies listed in crawler/candidates.txt (same method).
3. With --index: list every public job board on those systems from Common Crawl's open web index,
   and add the ones that are clearly life-science employers (judged by their job titles) and hire
   in the US.

    python3 crawler/discover.py                 # passes 1 and 2
    python3 crawler/discover.py --index         # all three (takes an hour or more)
    python3 crawler/discover.py --dry-run       # report only

Runs from GitHub Actions ("Find more companies" workflow), which can reach the job boards.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crawl  # noqa: E402
from usloc import is_us  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")
crawl.TIMEOUT = 12   # seconds; there are thousands of boards and websites to check

# Job titles that mark a life-science employer.
BIO = re.compile(r"scientist|assay|bioinformat|computational biolog|genom|sequenc|biolog|biochem|chemist|molecular|"
                 r"\bcell\b|cell therap|gene therap|crispr|protein|antibod|immun|oncolog|pharmac|biostat|toxicolog|"
                 r"translational|clinical (research|operations|trial|scientist|development|affairs)|medical (affairs|science)|"
                 r"\bmsl\b|regulatory affairs|laborator|\blab\b|patholog|microbiolog|virolog|in vivo|in vitro|vivarium|"
                 r"formulation|\bgmp\b|biologics|bioprocess|\bcmc\b|downstream|upstream|diagnostic|\bivd\b|\bclia\b|"
                 r"genetic counsel|histolog|cytometr|mass spec|proteomic|drug (discovery|development)|preclinical|"
                 r"medicinal chem|bioassay|qc analyst|quality control analyst|validation (scientist|engineer)", re.I)
BIO_NAME = re.compile(r"bio|thera|pharm|genom|gene|diagnos|medic|lab|cell|immun|onco|life sci|molecul|protein|rx\b|cur(e|a)", re.I)


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def _json(url, body=None, headers=None):
    try:
        return crawl.http_json(url, body=body, headers=headers, tries=1)
    except Exception:
        return None


def _text(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": crawl.UA})
        with urllib.request.urlopen(req, timeout=crawl.TIMEOUT) as r:
            return r.read(600_000).decode("utf-8", "replace")
    except Exception:
        return None


def summary(jobs):
    """(US jobs, life-science jobs, total) for a list of crawler jobs."""
    us = sum(1 for j in jobs if is_us(j.get("location") or ""))
    bio = sum(1 for j in jobs if BIO.search((j.get("title") or "") + " " + (j.get("department") or "")))
    return us, bio, len(jobs)


def board(platform, **ats):
    """Read one board with the crawler's own adapter: (ats, us, bio, total) or None."""
    ats = dict(platform=platform, **ats)
    try:
        jobs = crawl.ADAPTERS[platform](ats)
    except Exception:
        return None
    return (ats,) + summary(jobs)


def try_smartrecruiters(slug):
    d = _json(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?country=us&limit=100")
    if not d or not d.get("totalFound"):
        return None
    titles = [p.get("name", "") for p in d.get("content", [])]
    bio = sum(1 for t in titles if BIO.search(t))
    return {"platform": "smartrecruiters", "slug": slug}, d["totalFound"], bio, d["totalFound"]


def try_workday(host, site):
    tenant = host.split(".")[0]
    d = _json(f"https://{host}/wday/cxs/{tenant}/{site}/jobs",
              body={"appliedFacets": {}, "limit": 20, "offset": 0, "searchText": "scientist"})
    if d is None:
        return None
    total = d.get("total") or 0
    return {"platform": "workday", "host": host, "tenant": tenant, "site": site}, total, total, total


WD_US = "bc33aa3152ec42d4995f4791a106ed09"   # Workday's id for the United States


def workday_counts(host, site):
    """(ats, US openings, 0, all openings) for a Workday job site: two small requests, not the whole list."""
    tenant = host.split(".")[0]
    api = f"https://{host}/wday/cxs/{tenant}/{site}/jobs"
    allj = _json(api, body={"appliedFacets": {}, "limit": 1, "offset": 0, "searchText": ""})
    if not allj or not allj.get("total"):
        return None
    us = _json(api, body={"appliedFacets": {"locationCountry": [WD_US]}, "limit": 1, "offset": 0, "searchText": ""})
    usn = us.get("total") if us and "total" in us else allj["total"]   # no country filter: the crawl filters by place
    return {"platform": "workday", "host": host, "tenant": tenant, "site": site}, usn, 0, allj["total"]


GUESSABLE = ["greenhouse", "lever", "ashby", "workable", "recruitee", "breezy", "bamboohr"]


def careers_url(ats):
    p, s = ats["platform"], ats.get("slug", "")
    return {"greenhouse": f"https://job-boards.greenhouse.io/{s}", "lever": f"https://jobs.lever.co/{s}",
            "ashby": f"https://jobs.ashbyhq.com/{s}", "smartrecruiters": f"https://jobs.smartrecruiters.com/{s}",
            "workable": f"https://apply.workable.com/{s}/", "bamboohr": f"https://{s}.bamboohr.com/careers",
            "recruitee": f"https://{s}.recruitee.com/", "breezy": f"https://{s}.breezy.hr/",
            "rippling": f"https://ats.rippling.com/{s}/jobs", "gem": f"https://jobs.gem.com/{s}",
            "workday": f"https://{ats.get('host')}/en-US/{ats.get('site')}",
            "icims": f"https://{s if '.' in s else s + '.icims.com'}/jobs/search",
            "oracle": "https://{}/hcmUI/CandidateExperience/en/sites/{}/jobs".format(s.partition('/')[0], s.partition('/')[2] or "CX_1")
            if s else "",
            "pinpoint": f"https://{s}.pinpointhq.com/", "personio": f"https://{s}.jobs.personio.com/",
            "teamtailor": f"https://{s}.teamtailor.com/jobs", "comeet": ""}.get(p, "")   # unknown: no link


# Oracle Recruiting Cloud: "host/hcmUI/CandidateExperience/en/sites/CX_1/jobs"; the site number can be missing
# (…/CandidateExperience/en/ or …/hcmUI/CandidateExperience/en/jobs), and some tenants sit on oraclegovcloud.com.
ORACLE_HOST = r"([a-z0-9-]+\.fa\.(?:[a-z0-9-]+\.)+oracle(?:gov)?cloud\.com)"
ORACLE_LINK = ORACLE_HOST + r"/hcmUI/CandidateExperience/(?:[a-z]{2}(?:-[A-Z]{2})?/)?(?:sites/(CX(?:_\d+)?))?"
# iCIMS hosts that are never an employer's board
ICIMS_NOT_BOARDS = {"careers", "jobs", "www", "app", "login", "static", "cdn", "api", "community", "icims", "ims", "portal", "assets"}


# Links to readable job boards as they appear on companies' own careers pages.
LINKS = [
    (r"(?:job-boards|boards)\.greenhouse\.io/(?:embed/job_board\?for=)?([a-z0-9_-]+)", lambda m: board("greenhouse", slug=m[0].lower())),
    (r"greenhouse\.io/embed/job_board(?:/js)?\?for=([a-z0-9_-]+)", lambda m: board("greenhouse", slug=m[0].lower())),
    (r"jobs\.lever\.co/([a-z0-9_.-]+)", lambda m: board("lever", slug=m[0].lower())),
    (r"jobs\.ashbyhq\.com/([A-Za-z0-9_.%-]+)", lambda m: board("ashby", slug=m[0])),
    (r"(?:jobs|careers)\.smartrecruiters\.com/([A-Za-z0-9_-]+)", lambda m: try_smartrecruiters(m[0])),
    (r"apply\.workable\.com/([a-z0-9_-]+)", lambda m: board("workable", slug=m[0].lower())),
    (r"([a-z0-9-]+)\.bamboohr\.com", lambda m: board("bamboohr", slug=m[0].lower())),
    (r"([a-z0-9-]+)\.recruitee\.com", lambda m: board("recruitee", slug=m[0].lower())),
    (r"([a-z0-9-]+)\.breezy\.hr", lambda m: board("breezy", slug=m[0].lower())),
    (r"ats\.rippling\.com/([a-z0-9_-]+)", lambda m: board("rippling", slug=m[0].lower())),
    (r"jobs\.gem\.com/([a-z0-9_-]+)", lambda m: board("gem", slug=m[0].lower())),
    (r"([a-z0-9-]+\.wd\d+\.myworkdayjobs\.com)/(?:[a-z]{2}-[A-Z]{2}/)?([A-Za-z0-9_-]+)", lambda m: try_workday(m[0], m[1])),
    (r"([a-z0-9-]+)\.pinpointhq\.com", lambda m: board("pinpoint", slug=m[0].lower())),
    (r"([a-z0-9-]+)\.jobs\.personio\.(?:de|com)", lambda m: board("personio", slug=m[0].lower())),
    (r"([a-z0-9-]+)\.teamtailor\.com", lambda m: board("teamtailor", slug=m[0].lower())),
    (r"comeet\.(?:com|co)/jobs/([a-z0-9_.-]+)/([0-9A-F]{2}\.[0-9A-F]{3})", lambda m: board("comeet", slug=m[0].lower() + "/" + m[1].upper())),
    (r"//([a-z0-9-]+)\.icims\.com", lambda m: board("icims", slug=m[0].lower())),
    (ORACLE_LINK, lambda m: board("oracle", slug=m[0].lower() + ("/" + m[1] if m[1] else ""))),
]
LINKS = [(re.compile(rx, re.I), fn) for rx, fn in LINKS]
SKIP_SLUGS = {"www", "api", "app", "careers", "jobs", "embed", "static", "assets", "cdn", "help", "support",
              "career", "partner", "status", "developers", "docs", "blog", "login", "workwithus", "demo",
              "community", "hrjobs", "cdn-static", "www2", "talent", "my", "accounts"}
PATHS = ["", "careers", "careers/", "jobs", "company/careers", "about/careers", "join-us", "join", "work-with-us", "open-positions"]


def scan_site(url, quick=False):
    """Every readable job board linked from a company's careers page or website.
    quick: only the home page and the two commonest careers addresses."""
    if not url:
        return []
    base = url if url.startswith("http") else "https://" + url
    m = re.match(r"https?://[^/]+", base)
    if not m:
        return []
    root = m.group(0)
    pages = [base] + [root + "/" + p for p in (["careers", "jobs"] if quick else PATHS)]
    found, seen = [], set()
    for u in dict.fromkeys(pages):
        html = _text(u)
        if not html:
            continue
        for rx, fn in LINKS:
            for m in rx.finditer(html):
                key = m.group(0).lower()
                if key in seen or m.groups()[0].lower() in SKIP_SLUGS:
                    continue
                seen.add(key)
                r = fn(m.groups())
                if r:
                    found.append(r)
        if found:
            break
    if not found and not quick:
        # no known job-board system: maybe the careers site marks up its own job pages for Google
        careers = root
        for u in pages[1:]:
            h = _text(u)
            if h and re.search(r"job|career|position", h[:20000], re.I):
                careers = re.match(r"https?://[^/]+", u).group(0)
                break
        # try the careers page's own site first, then the home site and the usual careers sub-sites
        host = re.sub(r"^www\.", "", urllib.parse.urlparse(root).netloc)
        cands = list(dict.fromkeys([careers, root] + [f"https://{p}.{host}" for p in ("careers", "jobs")]))
        for cand in cands:
            r = board("jsonld", slug=cand)
            if r and r[3]:
                found.append(r)
                break
    return found


def slugs(name, website=""):
    base = re.sub(r"\s*\(.*?\)", "", name).lower()
    base = re.sub(r"\b(inc|llc|ltd|corp|corporation|co|company|the|plc|holdings|group)\b\.?", "", base)
    joined = re.sub(r"[^a-z0-9]", "", base)
    dashed = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    short = re.sub(r"\b(therapeutics|biosciences?|biotherapeutics|pharmaceuticals?|pharma|biotechnology|biotech|"
                   r"genomics|diagnostics|technologies|laboratories|labs|medicines|sciences|health)\b", "", base)
    out = [joined, dashed, re.sub(r"[^a-z0-9]", "", short), joined + "inc"]
    host = urllib.parse.urlparse(website if website.startswith("http") else "https://" + website).netloc if website else ""
    if host:
        out.append(re.sub(r"^www\.", "", host).split(".")[0])
    return [s for s in dict.fromkeys(out) if len(s) > 2]


ICIMS_PREFIXES = ["careers-", "jobs-", "", "uscareers-", "careers2-", "external-"]


def icims_guesses(name, website=""):
    """Portal host names iCIMS employers commonly get: careers-<name>, jobs-<name>, <name>, …(.icims.com)."""
    out = []
    for s in slugs(name, website):
        if "-" in s and s.count("-") > 2:
            continue
        for p in ICIMS_PREFIXES:
            out.append(p + s)
    return list(dict.fromkeys(out))


def try_icims(slug):
    """A guessed iCIMS portal: a cheap look at the search page first (a wrong name fails DNS at once), then the
    crawler's own adapter. (ats, us, bio, total) or None."""
    t = _text(f"https://{slug}.icims.com/jobs/search?ss=1&in_iframe=1")
    if not t or "iCIMS" not in t:
        return None
    return board("icims", slug=slug)


def probe(c):
    """Best US board for a company: (ats, us, bio, total) or None, and everything seen."""
    found = scan_site(c.get("careers") or c.get("website") or "")
    trusted = len(found)
    if not found:
        for s in slugs(c["name"], c.get("website") or ""):
            for p in GUESSABLE:
                r = board(p, slug=s)
                if r and r[3]:
                    found.append(r)
            r = try_smartrecruiters(s)
            if r:
                found.append(r)
        if not found:       # still nothing: iCIMS portals are named careers-<name>, jobs-<name>, <name>
            for g in icims_guesses(c["name"], c.get("website") or "")[:12]:
                r = try_icims(g)
                if r and r[3]:
                    found.append(r)
                    break
    best = None
    for i, r in enumerate(found):
        ats, us, bio, total = r
        guessed = i >= trusted
        # A guessed board name may belong to an unrelated company with the same name, so it must
        # also look like a life-science employer.
        if us and (not guessed or bio >= 1) and (not best or us > best[1]):
            best = r
    return best, [{"board": r[0], "us_jobs": r[1], "bio_jobs": r[2]} for r in found]


# ---------- pass 3: every board in Common Crawl's index ----------

INDEX_PATTERNS = [
    ("greenhouse", "job-boards.greenhouse.io/*", r"greenhouse\.io/([a-z0-9_-]+)"),
    ("greenhouse", "boards.greenhouse.io/*", r"greenhouse\.io/([a-z0-9_-]+)"),
    ("lever", "jobs.lever.co/*", r"lever\.co/([a-z0-9_.-]+)"),
    ("ashby", "jobs.ashbyhq.com/*", r"ashbyhq\.com/([A-Za-z0-9_.%-]+)"),
    ("workable", "apply.workable.com/*", r"workable\.com/([a-z0-9_-]+)"),
    ("bamboohr", "*.bamboohr.com", r"//([a-z0-9-]+)\.bamboohr\.com"),
    ("recruitee", "*.recruitee.com", r"//([a-z0-9-]+)\.recruitee\.com"),
    ("breezy", "*.breezy.hr", r"//([a-z0-9-]+)\.breezy\.hr"),
    ("rippling", "ats.rippling.com/*", r"rippling\.com/([a-z0-9_-]+)"),
    ("gem", "jobs.gem.com/*", r"gem\.com/([a-z0-9_-]+)"),
    ("smartrecruiters", "jobs.smartrecruiters.com/*", r"smartrecruiters\.com/([A-Za-z0-9_-]+)"),
    # Workday: most large employers. The "slug" kept for these is "host/site".
    ("workday", "*.myworkdayjobs.com", r"//([a-z0-9-]+\.wd\d+\.myworkdayjobs\.com)/(?:[a-z]{2}-[A-Z]{2}/)?([A-Za-z0-9_-]+)"),
    ("pinpoint", "*.pinpointhq.com", r"//([a-z0-9-]+)\.pinpointhq\.com"),
    ("personio", "*.jobs.personio.de", r"//([a-z0-9-]+)\.jobs\.personio\.de"),
    ("personio", "*.jobs.personio.com", r"//([a-z0-9-]+)\.jobs\.personio\.com"),
    ("teamtailor", "*.teamtailor.com", r"//([a-z0-9-]+)\.teamtailor\.com"),
    # Comeet: the "slug" kept is "company/uid".
    ("comeet", "www.comeet.com/jobs/*", r"comeet\.com/jobs/([a-z0-9_.-]+)/([0-9A-F]{2}\.[0-9A-F]{3})"),
    ("icims", "*.icims.com", r"//([a-z0-9-]+)\.icims\.com/jobs"),
    # Oracle: the "slug" kept is "host/CX_n" (the careers site number), or just the host when no number is in the URL.
    ("oracle", "*.oraclecloud.com", ORACLE_LINK),
    ("oracle", "*.oraclegovcloud.com", ORACLE_LINK),
]
_WD_NOT_SITES = {"wday", "login", "job", "jobs", "d", "api", "cxs", "assets", "static"}
INDEX_TIMEOUT = 240   # seconds; the web index can be slow to answer a big page


def _index_get(url):
    """One page from Common Crawl's index, retrying patiently: it is a free service under heavy load."""
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": crawl.UA})
            with urllib.request.urlopen(req, timeout=INDEX_TIMEOUT) as r:
                body = r.read().decode("utf-8", "replace")
            time.sleep(1)   # be polite between pages
            return body
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ""     # no captures for this pattern in this crawl
        except Exception:
            pass
        time.sleep(15 * (attempt + 1))
    return None


def index_slugs(only=None, crawls=2, max_pages=0, minutes=0, log=print):
    """{(platform, slug)} for every job board seen in the latest Common Crawl crawls.

    Reads every index page (or max_pages), starting at a different page each month so that a run
    cut short by `minutes` still covers new ground next time."""
    coll = _json("https://index.commoncrawl.org/collinfo.json") or []
    if not coll:
        log("Common Crawl index not reachable; skipping")
        return set()
    out, t0 = set(), time.time()
    for c in coll[:crawls]:
        api = c["cdx-api"]
        for platform, pattern, rx in INDEX_PATTERNS:
            if only and platform != only:
                continue
            rx = re.compile(rx, re.I)
            q = urllib.parse.urlencode({"url": pattern, "output": "json", "fl": "url"})
            try:
                pages = int(json.loads(_index_get(f"{api}?{q}&showNumPages=true") or "{}").get("pages", 1) or 1)
            except ValueError:
                pages = 1
            if max_pages:
                pages = min(pages, max_pages)
            start = (time.gmtime().tm_mon * 37) % pages
            before, read, failed = len(out), 0, 0
            for k in range(pages):
                if minutes and time.time() - t0 > minutes * 60:
                    log(f"  time budget reached; stopping the index read")
                    break
                text = _index_get(f"{api}?{q}&page={(start + k) % pages}")
                if text is None:
                    failed += 1
                    continue
                read += 1
                for line in text.splitlines():
                    m = rx.search(line)
                    if not m:
                        continue
                    if platform == "workday":
                        if m.group(2).lower() not in _WD_NOT_SITES:
                            out.add((platform, m.group(1).lower() + "/" + m.group(2)))
                    elif platform == "comeet":
                        out.add((platform, m.group(1).lower() + "/" + m.group(2).upper()))
                    elif platform == "oracle":
                        out.add((platform, m.group(1).lower() + ("/" + m.group(2) if m.group(2) else "")))
                    elif platform == "icims" and m.group(1).lower() in ICIMS_NOT_BOARDS:
                        continue
                    elif m.group(1).lower() not in SKIP_SLUGS:
                        keep_case = platform in ("ashby", "smartrecruiters")
                        out.add((platform, urllib.parse.unquote(m.group(1)) if keep_case else m.group(1).lower()))
            log(f"  {c['id']} {pattern}: {len(out) - before} new boards ({read} of {pages} index pages read, {failed} failed)")
    return out


def index_boards(max_pages):
    """{(platform, slug)} for every board seen in the latest Common Crawl index."""
    return index_slugs(None, crawls=1, max_pages=max_pages)


def board_name(ats, fallback):
    if ats["platform"] == "greenhouse":
        d = _json(f"https://boards-api.greenhouse.io/v1/boards/{ats['slug']}")
        if d and d.get("name"):
            return d["name"]
    if ats["platform"] == "workable":
        d = _json(f"https://apply.workable.com/api/v1/widget/accounts/{ats['slug']}")
        if d and d.get("name"):
            return d["name"]
    if ats["platform"] == "smartrecruiters":
        d = _json(f"https://api.smartrecruiters.com/v1/companies/{ats['slug']}/postings?limit=1")
        c = ((d or {}).get("content") or [{}])[0].get("company") or {}
        if c.get("name"):
            return c["name"]
    if ats["platform"] == "workday":
        return ats["tenant"].replace("-", " ").replace("_", " ").title()
    if ats["platform"] == "icims":
        # the portal's page title: "Job Listings at EMCOR Group Inc" / "Careers at …"
        sl = ats["slug"]
        t = _text(f"https://{sl if '.' in sl else sl + '.icims.com'}/jobs/search")
        m = re.search(r"<title>\s*(?:Job Listings at|Careers at|Jobs at|Search Jobs at)?\s*(.*?)\s*(?:\||-|</title>)", t or "", re.S | re.I)
        if m and m.group(1).strip():
            return m.group(1).strip()
        fallback = re.sub(r"^(?:careers|jobs|uscareers|career|external)-|-careers$", "", fallback)
    if ats["platform"] == "oracle":
        host, _, site = ats["slug"].partition("/")
        site = site or crawl.oracle_site(host)
        d = _json(f"https://{host}/hcmRestApi/resources/latest/recruitingCESites?onlyData=true&finder=SiteByNumberFinder;SiteNumber={site}")
        name = (((d or {}).get("items") or [{}])[0]).get("SiteName") or ""
        name = re.sub(r"\s*(?:external\s+)?(?:careers?|career site|jobs|job search)\s*$", "", name, flags=re.I).strip()
        if name:
            return name
        fallback = host.split(".")[0]
    return fallback.replace("-", " ").replace("_", " ").title()


def board_key(ats):
    return json.dumps({k: (str(v).lower() if k in ("slug", "host", "tenant", "site") else v)
                       for k, v in (ats or {}).items()}, sort_keys=True)


def read_candidates(path):
    out = []
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#"):
            parts = [p.strip() for p in line.split("|")]
            out.append({"name": parts[0], "website": parts[1] if len(parts) > 1 else "",
                        "size": "large" if len(parts) > 2 and parts[2].lower() == "large" else "small"})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--index", action="store_true", help="also search Common Crawl's index for new boards")
    ap.add_argument("--index-pages", type=int, default=40, help="most index pages per board system")
    ap.add_argument("--workers", type=int, default=32)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--minutes", type=float, default=float(os.environ.get("FINDER_MINUTES") or 200),
                    help="stop starting new look-ups after this long")
    ap.add_argument("--probe-minutes", type=float, default=6, help="give up on one company's look-up after this long")
    ap.add_argument("--grace-minutes", type=float, default=10,
                    help="after the time budget, wait at most this long for look-ups still going")
    a = ap.parse_args()
    path = os.path.join(DATA, "companies.json")
    companies = json.load(open(path))
    have_names = {norm(c["name"]) for c in companies}
    have_boards = {board_key(c["ats"]) for c in companies if c.get("ats")}
    report = {"boards_found": [], "added": [], "not_found": []}

    # passes 1 and 2
    missing = [c for c in companies if not c.get("ats") or c["ats"].get("platform") not in crawl.ADAPTERS]
    # Boards that have disappeared (the last crawl got "404 Not Found": a company changed job-board system or
    # slug) are looked up again too, so a moved board is found instead of the company staying empty.
    try:
        last = json.load(open(os.path.join(DATA, "jobs.json"))).get("companies", {})
    except (OSError, ValueError):
        last = {}
    gone = {n for n, v in last.items() if "404" in str(v.get("error") or "")}
    have_missing = {c["name"] for c in missing}
    stale = [c for c in companies if c["name"] in gone and c["name"] not in have_missing]
    if stale:
        print(f"{len(stale)} tracked boards no longer exist (404): looking for where they moved", flush=True)
    missing = missing + stale
    cands = read_candidates(os.path.join(HERE, "candidates.txt"))
    sites = {norm(c["name"]): c["website"] for c in cands if c["website"]}
    for c in missing:   # a tracked company with no website yet: use the one from the list
        if not (c.get("careers") or c.get("website")) and sites.get(norm(c["name"])):
            c["website"] = sites[norm(c["name"])]
    new = [dict(c, origin="finder") for c in cands if norm(c["name"]) not in have_names]
    # names looked up in the past 30 days are skipped, so each run works through the list instead of
    # starting over; a run stops starting new look-ups after --minutes and saves what it found
    tried_path = os.path.join(DATA, "finder-tried.json")
    try:
        tried = json.load(open(tried_path))
    except (OSError, ValueError):
        tried = {}
    today = dt.date.today()
    fresh = lambda c: (today - dt.date.fromisoformat(tried.get(norm(c["name"]), "2000-01-01"))).days > 30
    todo = [c for c in missing + new if fresh(c)]
    if a.limit:
        todo = todo[:a.limit]
    print(f"checking {len(todo)} of {len(missing)} tracked companies without a readable board and {len(new)} new names", flush=True)
    # Each look-up runs in its own background thread. A look-up that takes longer than --probe-minutes
    # is given up on (counted as tried, so it waits 30 days), and once the time budget is spent the run
    # waits at most --grace-minutes for the ones still going. A stuck website or a slow board can no
    # longer hold the whole run for hours: on Dec 10 a handful of slow look-ups kept it going 3.5 hours
    # past its budget, finishing 74 look-ups in that time.
    import queue
    import threading
    stop_at = time.time() + a.minutes * 60
    probe_max = a.probe_minutes * 60
    results = queue.Queue()
    active = {}      # todo index -> start time
    given_up = []
    done = []

    def run(i):
        try:
            r = probe(todo[i])
        except Exception:
            r = (None, None)
        results.put((i, r))

    nxt = iter(range(len(todo)))

    def fill():
        # never let given-up threads pile up without limit: they still hold sockets
        while time.time() < stop_at and len(active) < a.workers and len(given_up) < 4 * a.workers:
            i = next(nxt, None)
            if i is None:
                return
            active[i] = time.time()
            threading.Thread(target=run, args=(i,), daemon=True).start()

    fill()
    while active:
        try:
            i, r = results.get(timeout=10)
        except queue.Empty:
            i = None
        if i is not None and i in active:
            del active[i]
            done.append((todo[i], r))
            tried[norm(todo[i]["name"])] = today.isoformat()
            if len(done) % 200 == 0:
                print(f"  ... {len(done)} looked up", flush=True)
        now = time.time()
        for j, started in list(active.items()):
            if now - started > probe_max:
                del active[j]
                given_up.append(todo[j]["name"])
                done.append((todo[j], (None, None)))
                tried[norm(todo[j]["name"])] = today.isoformat()
                print(f"  gave up on {todo[j]['name'][:50]} after {a.probe_minutes:g} minutes", flush=True)
            elif now > stop_at + a.grace_minutes * 60:
                del active[j]   # cut off by the time budget: not marked tried, so it goes first next run
        fill()
    if given_up:
        print(f"gave up on {len(given_up)} slow look-ups", flush=True)
    if len(done) < len(todo):
        print(f"time budget reached: {len(done)} of {len(todo)} looked up; the rest go first next run", flush=True)
    if not a.dry_run:
        json.dump(tried, open(tried_path, "w"), indent=0, sort_keys=True)
    added = []
    for c, (best, seen) in done:
        if not best:
            report["not_found"].append(c["name"])
            continue
        ats, us, bio, total = best
        if board_key(ats) in have_boards:
            continue
        have_boards.add(board_key(ats))
        if c in new:
            added.append({"name": c["name"], "careers": careers_url(ats), "ats": ats, "origin": "finder",
                          "website": c.get("website", ""), "size": c.get("size", "small")})
            report["added"].append({"name": c["name"], "board": ats, "us_jobs": us, "bio_jobs": bio})
        else:
            c["ats"], c["careers"] = ats, careers_url(ats)
            report["boards_found"].append({"name": c["name"], "board": ats, "us_jobs": us, "bio_jobs": bio})
        print(f"  + {c['name'][:40]:40s} {ats['platform']:15s} {us} US jobs ({bio} life-science)")

    # pass 3
    if a.index:
        print("listing job boards from Common Crawl's index ...")
        boards = [b for b in index_boards(a.index_pages) if board_key({"platform": b[0], "slug": b[1]}) not in have_boards]
        print(f"checking {len(boards)} boards not tracked yet")

        def check(b):
            r = board(b[0], slug=b[1])
            if not r:
                return None
            ats, us, bio, total = r
            # clearly a life-science employer hiring in the US
            if us >= 1 and bio >= 3 and bio >= 0.3 * total:
                return r
            return None
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            hits = [r for r in ex.map(check, boards) if r]
        for ats, us, bio, total in hits:
            name = board_name(ats, ats["slug"])
            if norm(name) in have_names:
                continue
            have_names.add(norm(name))
            added.append({"name": name, "careers": careers_url(ats), "ats": ats, "origin": "commoncrawl",
                          "size": "large" if total >= 100 else "small"})
            report["added"].append({"name": name, "board": ats, "us_jobs": us, "bio_jobs": bio, "from": "commoncrawl"})
            print(f"  + {name[:40]:40s} {ats['platform']:15s} {us} US jobs ({bio} life-science) [index]")

    print(f"boards found for {len(report['boards_found'])} tracked companies; {len(added)} companies added; "
          f"{len(report['not_found'])} still without a readable board")
    json.dump(report, open(os.path.join(DATA, "discover-report.json"), "w"), indent=1, ensure_ascii=False)
    if not a.dry_run:
        companies = sorted(companies + added, key=lambda c: c["name"].lower())
        json.dump(companies, open(path, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
