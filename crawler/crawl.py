#!/usr/bin/env python3
"""Weekly job crawler for genomics, diagnostics, life-science tools and biopharma companies.

Standard library only (Python 3.8+), so it runs on macOS's system python3,
on GitHub Actions, or anywhere else without installing packages.

    python3 crawler/crawl.py                # crawl every company, update data/
    python3 crawler/crawl.py --only Natera  # crawl one company (name substring)

Inputs : data/companies.json  (company list + where its jobs live)
Outputs: data/jobs.json        (current jobs + first-seen dates, read by index.html)
         data/changes.json     (what was added/removed in each run, newest first)

Supported job boards (public JSON endpoints, no login, no scraping of HTML):
  greenhouse, lever, ashby, smartrecruiters, workday
Companies with any other board keep a "careers" link and are listed without jobs.

Optional: jobs posted on Indeed, LinkedIn and Google Jobs, through a licensed
job-search API (no scraping of those sites). Off unless these are set:
  JOBSEARCH_PROVIDER = jsearch   (OpenWeb Ninja JSearch, Google-for-Jobs data)
                     | serpapi   (SerpApi Google Jobs API)
                     | jobspy    (free JobSpy library: reads LinkedIn/Indeed directly, no key; see jobspy_source.py)
  JOBSEARCH_API_KEY  = your key
  JOBSEARCH_SCOPE    = untracked (default: only companies without a supported board)
                     | all       (every company; costs one query per company per run)
  JOBSEARCH_COUNTRY  = us        (optional, two-letter country code)
Those jobs are stored with "source": "aggregator" and "via": "LinkedIn" etc.
"""
import argparse
import datetime as dt
import html
import json
import os
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usloc import is_us  # noqa: E402

US_ONLY = (os.environ.get("US_ONLY") or "1") != "0"   # set US_ONLY=0 to keep jobs in every country

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
UA = "Mozilla/5.0 (biotech-jobs-crawler; weekly; contact: repo owner)"
TIMEOUT = 30
MAX_JOBS_PER_COMPANY = 3000  # safety cap for very large employers
# Two company lists share this crawler: the biotech list (the main page) and the startups list
# (the /startups/ page, found by startups.py). Each has its own files in data/.
LISTS = {
    "main": {"companies": "companies.json", "jobs": "jobs.json", "changes": "changes.json", "site": "site.json"},
    "startups": {"companies": "startups.json", "jobs": "startup-jobs.json", "changes": "startup-changes.json",
                 "site": "site-startups.json"},
}


# At most this many requests at once to one job-board system; more and they start refusing ("429").
HOST_LIMITS = {"api.lever.co": 6, "apply.workable.com": 4, "api.ashbyhq.com": 12, "boards-api.greenhouse.io": 16,
               "bamboohr": 8, "api.rippling.com": 8, "api.gem.com": 8, "api.smartrecruiters.com": 8}
_SEMS, _SEM_LOCK = {}, threading.Lock()


# Workday limits requests per data centre (wd1, wd5, wd103...), not per company: every company on wd5
# shares one budget. So Workday calls are grouped by data centre, a few at a time, with a short gap.
WD_PER_CLUSTER = int(os.environ.get("WD_PER_CLUSTER") or "2")
WD_GAP = float(os.environ.get("WD_GAP") or "0.6")   # seconds between requests to one data centre


class _Paced:
    """A semaphore that also keeps a minimum gap between the requests it lets through."""
    def __init__(self, n, gap):
        self.sem, self.gap, self.lock, self.last = threading.BoundedSemaphore(n), gap, threading.Lock(), 0.0
        self.base, self.cool = gap, 0.0

    def penalize(self, secs):
        """The data centre said "too many requests": everyone using it waits, and the gap between requests widens."""
        with self.lock:
            self.cool = max(self.cool, time.time() + secs)
            self.gap = min(4.0, self.gap * 1.3)

    def __enter__(self):
        self.sem.acquire()
        with self.lock:
            wait = max(self.last + self.gap, self.cool) - time.time()
            if wait > 0:
                time.sleep(wait)
            self.last = time.time()
            self.gap = max(self.base, self.gap * 0.995)   # eases back to normal while requests go through
        return self

    def __exit__(self, *exc):
        self.sem.release()


def _host_slot(url):
    host = urllib.parse.urlparse(url).netloc.lower()
    host = "bamboohr" if host.endswith(".bamboohr.com") else host
    m = re.search(r"\.(wd\d+)\.myworkdayjobs\.com$", host)
    with _SEM_LOCK:
        if m:
            key = "workday-" + m.group(1)
            if key not in _SEMS:
                _SEMS[key] = _Paced(WD_PER_CLUSTER, WD_GAP)
            return _SEMS[key]
        if host not in _SEMS:
            _SEMS[host] = threading.BoundedSemaphore(HOST_LIMITS.get(host, 16))
        return _SEMS[host]


# Time limits, so one slow job board (or a slow day on one job-board system) can't hold up a whole run:
# a company gets COMPANY_MAX_SECONDS; after CRAWL_MINUTES no new company is started. A company cut off
# keeps the jobs it had yesterday, and is read again next run.
COMPANY_MAX_SECONDS = int(os.environ.get("COMPANY_MAX_SECONDS") or "900")
CRAWL_MINUTES = float(os.environ.get("CRAWL_MINUTES") or "170")
_LOCAL = threading.local()
_RUN_DEADLINE = [None]


def _check_deadline():
    d = getattr(_LOCAL, "deadline", None)
    if d and time.time() > d:
        raise TimeoutError(f"stopped after {COMPANY_MAX_SECONDS // 60} minutes; yesterday's jobs kept")


def http_json(url, body=None, headers=None, tries=3):
    data = None
    h = {"User-Agent": UA, "Accept": "application/json"}
    if body is not None:
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    if headers:
        h.update(headers)
    last = None
    for attempt in range(tries):
        _check_deadline()
        try:
            req = urllib.request.Request(url, data=data, headers=h)
            with _host_slot(url):
                with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                    return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                raise
            last = e
            if e.code in (429, 503):   # "too many requests": wait as long as the server asks, then retry
                try:
                    wait = int(e.headers.get("Retry-After") or 0)
                except ValueError:
                    wait = 0
                slot = _host_slot(url)
                if hasattr(slot, "penalize"):   # Workday: pause the whole data centre, not just this request
                    slot.penalize(min(120, max(wait, 20 * (attempt + 1)) + random.random() * 5))
                elif attempt + 1 < tries:
                    time.sleep(min(90, max(wait, 4 * 2 ** attempt + random.random() * 3)))
                continue
        except Exception as e:  # network hiccup: back off and retry
            last = e
        time.sleep(2 * (attempt + 1))
    raise last


def http_text(url, tries=3, headers=None):
    """A page or feed as text (for job boards that publish XML or HTML rather than JSON)."""
    last = None
    for attempt in range(tries):
        _check_deadline()
        try:
            with _host_slot(url):
                req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
                with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                    return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                raise
            last = e
        except Exception as e:
            last = e
        time.sleep(2 * (attempt + 1))
    raise last


def nan_safe(o):
    """Replace NaN/inf (which json.dump writes but browsers can't read) with empty values."""
    if isinstance(o, float) and (o != o or o in (float("inf"), float("-inf"))):
        return ""
    if isinstance(o, dict):
        return {k: nan_safe(v) for k, v in o.items()}
    if isinstance(o, list):
        return [nan_safe(v) for v in o]
    return o


def job(title, location, dept, url, posted, source="board", via="", pay="", payn=None, wp="", et="", desc=None):
    """One job. Optional: pay (as the employer shows it), payn (yearly pay in US dollars, for sorting),
    wp (work arrangement: remote/hybrid/onsite) and et (job type: full/part/contract/intern)."""
    d = {
        "title": (title or "").strip(),
        "location": (location or "").strip() if isinstance(location, str) else ", ".join(filter(None, location or [])),
        "department": (dept or "").strip() if isinstance(dept, str) else "",
        "url": url or "",
        "posted": (posted or "")[:10],
    }
    if source != "board":
        d["source"] = source
        d["via"] = via
    if desc:
        import keywords
        t = keywords.text_of(desc)
        if t:
            d["_d"] = t          # read for search words by keywords.build(), never saved
    if pay:
        d["pay"] = pay
    if payn:
        d["payn"] = int(payn)
    if wp:
        d["wp"] = wp
    if et:
        d["et"] = et
    return d


# ---------- pay, work arrangement and job type, as the job boards give them ----------

def norm_wp(v, remote_flag=None):
    t = str(v or "").lower().replace("-", "").replace("_", "").replace(" ", "")
    if "hybrid" in t:
        return "hybrid"
    if "remote" in t or remote_flag is True:
        return "remote"
    if t in ("onsite", "inoffice", "office", "inperson"):
        return "onsite"
    return ""


def norm_et(v):
    t = str(v or "").lower()
    if "intern" in t or "co-op" in t or "coop" in t:
        return "intern"
    if "part" in t:
        return "part"
    if any(w in t for w in ("contract", "temp", "freelance", "consult", "fixed term", "fixedterm", "seasonal")):
        return "contract"
    if "full" in t or "permanent" in t or "regular" in t:
        return "full"
    return ""


_PER_YEAR = {"hour": 2080, "day": 260, "week": 52, "month": 12, "year": 1}


def fmt_pay(lo, hi, cur="USD", interval="year"):
    """("$120K–$160K a year", 140000) from numbers; yearly US-dollar midpoint only for dollar pay."""
    try:
        lo, hi = float(lo or 0), float(hi or lo or 0)
    except (TypeError, ValueError):
        return "", None
    if not hi:
        return "", None
    unit = next((k for k in _PER_YEAR if k in str(interval or "year").lower()), "year")
    sym = {"USD": "$", "ILS": "₪", "EUR": "€", "GBP": "£", "CAD": "CA$"}.get((cur or "USD").upper(), (cur or "") + " ")
    def one(x):
        if unit == "year" and x >= 1000:
            return f"{sym}{x / 1000:.0f}K"
        return f"{sym}{x:,.0f}" if x >= 100 or x == int(x) else f"{sym}{x:,.2f}"
    text = (one(lo) if lo == hi or not lo else f"{one(lo)}–{one(hi)}") + ("" if unit == "year" else f" an {unit}" if unit == "hour" else f" a {unit}")
    mid = ((lo or hi) + hi) / 2 * _PER_YEAR[unit]
    return text, (mid if sym == "$" and 10000 <= mid <= 2000000 else None)


def parse_pay(text):
    """"$81K - $87K" -> ("$81K–$87K", 84000)."""
    if not text:
        return "", None
    nums = [float(a) * {"k": 1e3, "m": 1e6}.get(b.lower(), 1)
            for a, b in re.findall(r"(\d+(?:\.\d+)?)\s*([kKmM]?)", text.replace(",", ""))]
    nums = [n for n in nums if n >= 10]
    if not nums:
        return "", None
    cur = "USD" if "$" in text else "ILS" if "₪" in text else "EUR" if "€" in text else "GBP" if "£" in text else "USD"
    interval = "hour" if re.search(r"/\s*h|hour", text, re.I) else "year"
    return fmt_pay(min(nums), max(nums), cur, interval)

_PAY_WORDS = re.compile(r"salary|pay\b|pay range|compensation|base|wage|hourly|annual|per year|ote|earn|₪|NIS", re.I)
_MONEY = r"(?:[$€£₪]|US\$|USD\s?|NIS\s?|ILS\s?)\s?(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)\s?([kK]\b)?"
_RANGE = re.compile(_MONEY + r"\s*(?:-|–|—|to|and)\s*" + _MONEY + r"(.{0,40})", re.S)
# shekel ranges usually put the currency after the numbers: "25,000-32,000 NIS", "25-32 אלף ₪"
_ILS_RANGE = re.compile(r"(\d{1,3}(?:,\d{3})+|\d+)\s*(?:-|–|—|to)\s*(\d{1,3}(?:,\d{3})+|\d+)\s*(?:NIS|ILS|₪|ש\"ח|שח)(.{0,40})", re.S)


def pay_from_text(text):
    """A pay range stated in a job description ("The base salary range is $120,000 - $150,000 per year";
    "$45.00 to $60.00 per hour"), as (pay, yearly US-dollar midpoint), or ("", None). Only ranges near pay
    words count, so "$2M–$5M in funding" isn't mistaken for a salary."""
    if not text:
        return "", None
    import html as _h
    t = re.sub(r"<[^>]+>", " ", _h.unescape(_h.unescape(text)))
    t = re.sub(r"\s+", " ", t)
    for m in _RANGE.finditer(t):
        before = t[max(0, m.start() - 160):m.start()]
        after = m.group(5) or ""
        if not (_PAY_WORDS.search(before) or _PAY_WORDS.search(after)):
            continue
        lo = float(m.group(1).replace(",", "")) * (1000 if m.group(2) else 1)
        hi = float(m.group(3).replace(",", "")) * (1000 if m.group(4) else 1)
        if hi < lo:
            continue
        sym = m.group(0).lstrip()[:1]
        cur = {"$": "USD", "€": "EUR", "£": "GBP", "₪": "ILS"}.get(sym, "ILS" if re.match(r"\s?(NIS|ILS)", m.group(0)) else "USD")
        if re.search(r"/\s*h(ou)?r|per hour|an hour|hourly", after, re.I) or (hi <= 300 and re.search(r"hour", before[-60:], re.I)):
            unit = "hour"
        elif re.search(r"/\s*mo|per month|a month|monthly", after + before[-60:], re.I) or (cur == "ILS" and hi < 200000):
            unit = "month"
        else:
            unit = "year"
        ok = {"hour": (8, 500), "month": (1000, 200000), "year": (15000, 2000000)}[unit]
        if not (ok[0] <= lo and hi <= ok[1]) or hi > lo * 4:
            continue
        return fmt_pay(lo, hi, cur, unit)
    for m in _ILS_RANGE.finditer(t):
        lo, hi = float(m.group(1).replace(",", "")), float(m.group(2).replace(",", ""))
        if hi < 1000:      # "25-32 אלף ₪": thousands
            lo, hi = lo * 1000, hi * 1000
        if 3000 <= lo <= hi <= 100000 and hi <= lo * 3:
            return fmt_pay(lo, hi, "ILS", "month")
    return "", None


# ---------- board adapters ----------

def greenhouse(ats):
    d = http_json(f"https://boards-api.greenhouse.io/v1/boards/{ats['slug']}/jobs?content=true")
    out = []
    for j in d.get("jobs", []):
        dept = ", ".join(x.get("name", "") for x in (j.get("departments") or []))
        pay, payn = pay_from_text(j.get("content"))   # the pay-transparency range in the description
        out.append(job(j.get("title"), (j.get("location") or {}).get("name"), dept,
                       j.get("absolute_url"), j.get("first_published"), pay=pay, payn=payn,
                       desc=j.get("content")))
    return out


def lever(ats):
    host = ats.get("host", "api.lever.co")
    d = http_json(f"https://{host}/v0/postings/{ats['slug']}?mode=json")
    out = []
    for j in d:
        c = j.get("categories") or {}
        posted = ""
        if j.get("createdAt"):
            posted = dt.datetime.fromtimestamp(j["createdAt"] / 1000, dt.timezone.utc).strftime("%Y-%m-%d")
        sr = j.get("salaryRange") or {}
        pay, payn = fmt_pay(sr.get("min"), sr.get("max"), sr.get("currency"), sr.get("interval")) if sr else ("", None)
        if not pay:
            pay, payn = pay_from_text(" ".join(str(j.get(k) or "") for k in ("additionalPlain", "descriptionPlain")))
        out.append(job(j.get("text"), c.get("location"), c.get("team") or c.get("department"),
                       j.get("hostedUrl"), posted, pay=pay, payn=payn,
                       wp=norm_wp(j.get("workplaceType")), et=norm_et(c.get("commitment")),
                       desc=[j.get("descriptionPlain"), [x.get("text", "") + " " + str(x.get("content", "")) for x in j.get("lists") or []],
                             j.get("additionalPlain")]))
    return out


def ashby(ats):
    d = http_json(f"https://api.ashbyhq.com/posting-api/job-board/{ats['slug']}?includeCompensation=true")
    out = []
    for j in d.get("jobs", []):
        comp = j.get("compensation") or {}
        pay, payn = parse_pay(comp.get("scrapeableCompensationSalarySummary") or comp.get("compensationTierSummary") or "")
        out.append(job(j.get("title"), j.get("location"), j.get("department") or j.get("team"), j.get("jobUrl"),
                       j.get("publishedAt"), pay=pay, payn=payn,
                       wp=norm_wp(j.get("workplaceType"), j.get("isRemote")), et=norm_et(j.get("employmentType")),
                       desc=j.get("descriptionPlain") or j.get("descriptionHtml")))
    return out


def smartrecruiters(ats):
    slug, out, off = ats["slug"], [], 0
    while True:
        country = "&country=us" if US_ONLY else ""
        d = http_json(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?limit=100&offset={off}{country}")
        for j in d.get("content", []):
            loc = j.get("location") or {}
            out.append(job(j.get("name"), ", ".join(filter(None, [loc.get("city"), loc.get("region"), loc.get("country", "").upper()])),
                           (j.get("department") or {}).get("label"),
                           f"https://jobs.smartrecruiters.com/{slug}/{j.get('id')}", j.get("releasedDate"),
                           wp="hybrid" if loc.get("hybrid") else norm_wp("", loc.get("remote")),
                           et=norm_et((j.get("typeOfEmployment") or {}).get("label"))))
        off += 100
        if off >= d.get("totalFound", 0) or off >= MAX_JOBS_PER_COMPANY:
            return out


def workday_location(j):
    """Workday's location text; some sites (e.g. Moderna) leave it out, but the job's address
    always starts with it: /job/Cambridge-MA/Title_R123 -> "Cambridge MA"."""
    loc = (j.get("locationsText") or "").strip()
    path = j.get("externalPath") or ""
    if (not loc or loc.endswith("Locations")) and path.startswith("/job/") and path.count("/") >= 3:
        from_path = urllib.parse.unquote(path.split("/")[2]).replace("-", " ").strip()
        if from_path:
            loc = from_path if not loc else f"{from_path} ({loc})"
    return loc


_WD_KNOWN = None   # job address -> full location list, remembered from the previous run
WD_DETAILS_MAX = int(os.environ.get("WD_DETAILS_MAX") or "120")   # detail lookups per company per run


def workday_details(base, ats, path):
    """Every location of a multi-site Workday job ("3 Locations" in the list view)."""
    d = http_json(f"{base}/wday/cxs/{ats['tenant']}/{ats['site']}{path}", tries=2)
    info = d.get("jobPostingInfo") or {}
    locs = [info.get("location") or ""] + list(info.get("additionalLocations") or [])
    return "; ".join(dict.fromkeys(l.strip() for l in locs if l and l.strip()))


def _workday_known():
    global _WD_KNOWN
    if _WD_KNOWN is None:
        _WD_KNOWN = {}
        try:
            for c in json.load(open(os.path.join(DATA, "jobs.json")))["companies"].values():
                for j in c["jobs"]:
                    if j.get("url") and j.get("location") and not re.search(r"\d+ Locations\b", j["location"]):
                        _WD_KNOWN[j["url"]] = j["location"]
        except Exception:
            pass
    return _WD_KNOWN


def workday(ats):
    # ats: {"host": "illumina.wd1.myworkdayjobs.com", "tenant": "illumina", "site": "illumina-careers"}
    base = f"https://{ats['host']}"
    api = f"{base}/wday/cxs/{ats['tenant']}/{ats['site']}/jobs"
    out, off, total, details = [], 0, None, 0
    facets = {"locationCountry": ["bc33aa3152ec42d4995f4791a106ed09"]} if US_ONLY else {}  # Workday's id for the United States
    try:
        probe = http_json(api, body={"appliedFacets": facets, "limit": 1, "offset": 0, "searchText": ""}, tries=5)
        if not probe.get("total"):
            facets = {}
    except Exception:
        facets = {}
    while True:
        d = http_json(api, body={"appliedFacets": facets, "limit": 20, "offset": off, "searchText": ats.get("search", "")}, tries=5)
        if total is None:
            total = d.get("total", 0)
        posts = d.get("jobPostings", [])
        for j in posts:
            if not (j.get("title") or "").strip():
                continue   # Workday sometimes returns empty placeholder rows
            url = f"{base}/en-US/{ats['site']}{j.get('externalPath', '')}"
            loc = workday_location(j)
            if re.search(r"\d+ Locations\b", loc):
                known = _workday_known().get(url)
                if known:
                    loc = known
                elif details < WD_DETAILS_MAX and j.get("externalPath"):
                    details += 1
                    try:
                        loc = workday_details(base, ats, j["externalPath"]) or loc
                    except Exception:
                        pass
            out.append(job(j.get("title"), loc, "", url, workday_date(j.get("postedOn", ""))))
        off += 20
        if not posts or off >= total or off >= MAX_JOBS_PER_COMPANY:
            return out
        time.sleep(0.3)


def workday_date(text):
    """Turn Workday's 'Posted 3 Days Ago' into a date ('30+ Days Ago' becomes 31 days ago)."""
    import re
    today = dt.date.today()
    if "Today" in text:
        return today.isoformat()
    if "Yesterday" in text:
        return (today - dt.timedelta(days=1)).isoformat()
    m = re.search(r"(\d+)(\+?) Days? Ago", text)
    if m and not m.group(2):
        return (today - dt.timedelta(days=int(m.group(1)))).isoformat()
    if m:   # "30+ Days Ago": over a month old, so it's treated as such (not as new)
        return (today - dt.timedelta(days=int(m.group(1)) + 1)).isoformat()
    return ""


# ---------- optional: Indeed / LinkedIn / Google Jobs via a licensed API ----------

def _norm(s):
    import re
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def _same_employer(company, employer):
    import re
    strip = lambda x: re.sub(r"\b(inc|llc|ltd|corp|corporation|co|company|plc|gmbh|ag|sa|the|laboratories|laboratory|labs|holdings|group|usa|international)\b", "", (x or "").lower())
    a, b = _norm(strip(company)), _norm(strip(employer))
    if not a or not b:
        return False
    if a == b:
        return True
    # "10x Genomics" vs "10x Genomics Inc" is the same employer, but "AccuGenomics" vs "Genomics"
    # or "Abbott Molecular" vs "Abbott" is not: one name may only add a short suffix to the other.
    short, long_ = sorted((a, b), key=len)
    return long_.startswith(short) and len(short) >= 5 and len(short) >= 0.75 * len(long_)


def jobsearch(company):
    provider = (os.environ.get("JOBSEARCH_PROVIDER") or "").lower()
    key = (os.environ.get("JOBSEARCH_API_KEY") or "")
    country = (os.environ.get("JOBSEARCH_COUNTRY") or "")
    if not provider or (not key and provider != "jobspy"):
        return None
    import urllib.parse
    out = []
    if provider == "jsearch":
        url = (os.environ.get("JOBSEARCH_URL") or "https://api.openwebninja.com/jsearch/search-v2")
        q = {"query": f'jobs at "{company}"', "page": 1, "num_pages": 1, "date_posted": "month"}
        q["country"] = country or ("us" if US_ONLY else "")
        if not q["country"]:
            q.pop("country")
        headers = {"x-api-key": key}
        if "rapidapi" in url:
            headers = {"X-RapidAPI-Key": key, "X-RapidAPI-Host": urllib.parse.urlparse(url).netloc}
        d = http_json(url + "?" + urllib.parse.urlencode(q), headers=headers)
        rows = d.get("data") or []
        if isinstance(rows, dict):
            rows = rows.get("jobs") or []
        for j in rows:
            if not _same_employer(company, j.get("employer_name")):
                continue
            loc = ", ".join(filter(None, [j.get("job_city"), j.get("job_state"), j.get("job_country")]))
            if j.get("job_is_remote"):
                loc = (loc + " (Remote)").strip()
            out.append(job(j.get("job_title"), loc, "", j.get("job_apply_link"),
                           j.get("job_posted_at_datetime_utc"), "aggregator", j.get("job_publisher") or "Google Jobs"))
            out[-1]["employer"] = j.get("employer_name") or ""
    elif provider == "jobspy":
        import jobspy_source
        names = {"linkedin": "LinkedIn", "indeed": "Indeed", "glassdoor": "Glassdoor", "google": "Google Jobs"}
        for j in jobspy_source.listings(company, country or "us"):
            if _same_employer(company, j["company"]):
                out.append(job(j["title"], j["location"], "", j["url"], "", "aggregator", names.get(j["site"], j["site"])))
                out[-1]["employer"] = j["company"]
    elif provider == "serpapi":
        q = {"engine": "google_jobs", "q": f"{company} jobs", "api_key": key}
        if country or US_ONLY:
            q["gl"] = country or "us"
        d = http_json("https://serpapi.com/search.json?" + urllib.parse.urlencode(q))
        for j in d.get("jobs_results", []):
            if not _same_employer(company, j.get("company_name")):
                continue
            opts = j.get("apply_options") or []
            link = opts[0].get("link") if opts else j.get("share_link", "")
            via = (j.get("via") or "Google Jobs").replace("via ", "")
            out.append(job(j.get("title"), j.get("location"), "", link, "", "aggregator", via))
            out[-1]["employer"] = j.get("company_name") or ""
    return out


SEARCH_ALLOWED = None   # with JobSpy: the companies allowed a LinkedIn/Indeed search this run


def merge_aggregator(c, board_jobs):
    """Add aggregator jobs that aren't already on the company's own board."""
    scope = (os.environ.get("JOBSEARCH_SCOPE") or "untracked")
    if scope != "all" and board_jobs is not None:
        return board_jobs, None
    if SEARCH_ALLOWED is not None and c["name"] not in SEARCH_ALLOWED:
        return board_jobs, None   # its turn comes on a later run
    try:
        extra = jobsearch(c["name"])
    except Exception as e:
        return board_jobs, f"job search: {type(e).__name__}: {e}"[:200]
    if extra is None:
        return board_jobs, None
    have = {_norm(j["title"]) for j in (board_jobs or [])}
    merged = list(board_jobs or [])
    for j in extra:
        if _norm(j["title"]) not in have:
            have.add(_norm(j["title"]))
            merged.append(j)
    return merged, None


def rippling(ats):
    # Rippling lists a job once per location; merge them.
    d = http_json(f"https://api.rippling.com/platform/api/ats/v1/board/{ats['slug']}/jobs")
    by = {}
    for j in d if isinstance(d, list) else []:
        k = j.get("uuid") or j.get("url")
        loc = (j.get("workLocation") or {}).get("label") or ""
        if re.fullmatch(r"[A-Z]{2}", loc):
            loc += ", US"   # sometimes only the state is given
        if k in by:
            if loc and loc not in by[k]["locs"]:
                by[k]["locs"].append(loc)
            continue
        by[k] = {"j": j, "locs": [loc] if loc else []}
    return [job(v["j"].get("name"), "; ".join(v["locs"]), (v["j"].get("department") or {}).get("label"),
                v["j"].get("url"), "") for v in by.values()]


def gem(ats):
    d = http_json(f"https://api.gem.com/job_board/v0/{ats['slug']}/job_posts/")
    out = []
    for j in d if isinstance(d, list) else []:
        locs = [(o.get("location") or {}).get("name") for o in j.get("offices") or []] or [(j.get("location") or {}).get("name")]
        loc = "; ".join(dict.fromkeys(l for l in locs if l)) or ("Remote" if j.get("location_type") == "remote" else "")
        pay, payn = pay_from_text(j.get("content"))
        out.append(job(j.get("title"), loc, ", ".join(x.get("name", "") for x in j.get("departments") or []),
                       j.get("absolute_url"), j.get("first_published_at") or j.get("created_at"),
                       pay=pay, payn=payn, desc=j.get("content"),
                       wp=norm_wp(j.get("location_type")), et=norm_et(j.get("employment_type"))))
    return out


def _place(*parts):
    return ", ".join(p for p in parts if p and isinstance(p, str))


def workable(ats):
    # Workable's public careers widget: {"name": ..., "jobs": [...]}
    d = http_json(f"https://apply.workable.com/api/v1/widget/accounts/{ats['slug']}")
    out = []
    for j in d.get("jobs", []):
        locs = j.get("locations") or [{"city": j.get("city"), "region": j.get("state"), "country": j.get("country")}]
        loc = "; ".join(_place(l.get("city"), l.get("region"), l.get("country")) for l in locs if l) or \
            ("Remote" if j.get("telecommuting") else "")
        link = j.get("url") or j.get("shortlink") or \
            (f"https://apply.workable.com/{ats['slug']}/j/{j['shortcode']}/" if j.get("shortcode") else "")
        out.append(job(j.get("title"), loc, j.get("department"), link, j.get("published_on") or j.get("created_at"),
                       wp=norm_wp("", j.get("telecommuting")), et=norm_et(j.get("employment_type"))))
    return out


def bamboohr(ats):
    # BambooHR careers page data: {"result": [{"id", "jobOpeningName", "location": {...}, ...}]}
    d = http_json(f"https://{ats['slug']}.bamboohr.com/careers/list", headers={"Accept": "application/json"})
    out = []
    for j in d.get("result", []):
        l = j.get("atsLocation") or j.get("location") or {}
        loc = _place(l.get("city"), l.get("state") or l.get("province"), l.get("country")) or \
            ("Remote" if j.get("isRemote") else "")
        out.append(job(j.get("jobOpeningName"), loc, j.get("departmentLabel"),
                       f"https://{ats['slug']}.bamboohr.com/careers/{j.get('id')}", "",
                       wp=norm_wp(j.get("locationType"), j.get("isRemote")), et=norm_et(j.get("employmentStatusLabel"))))
    return out


def recruitee(ats):
    d = http_json(f"https://{ats['slug']}.recruitee.com/api/offers/")
    out = []
    for j in d.get("offers", []):
        sal = j.get("salary") or {}
        pay, payn = fmt_pay(sal.get("min"), sal.get("max"), sal.get("currency"), sal.get("period")) \
            if isinstance(sal, dict) and sal.get("max") else pay_from_text(j.get("description"))
        out.append(job(j.get("title"), j.get("location") or _place(j.get("city"), j.get("state_name"), j.get("country")),
                       j.get("department"), j.get("careers_url"), j.get("published_at"), pay=pay, payn=payn,
                       wp="remote" if j.get("remote") else "", et=norm_et(j.get("employment_type_code")),
                       desc=[j.get("description"), j.get("requirements")]))
    return out


def breezy(ats):
    d = http_json(f"https://{ats['slug']}.breezy.hr/json")
    out = []
    for j in d if isinstance(d, list) else []:
        l = j.get("location") or {}
        loc = l.get("name") or _place(l.get("city"), (l.get("state") or {}).get("name"), (l.get("country") or {}).get("name"))
        pay, payn = parse_pay(j.get("salary")) if isinstance(j.get("salary"), str) and j.get("salary") else ("", None)
        out.append(job(j.get("name"), loc, j.get("department"), j.get("url"), j.get("published_date"), pay=pay, payn=payn))
    return out



def _grab_js(html, key):
    """Pull a JSON value assigned in the page, e.g. COMPANY_POSITIONS_DATA = [...];"""
    i = html.find(key + " = ")
    if i < 0:
        return None
    j = html.index("=", i) + 1
    while html[j] == " ":
        j += 1
    start, depth, ins, esc = j, 0, False, False
    for j in range(start, len(html)):
        c = html[j]
        if ins:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                ins = False
            continue
        if c == '"':
            ins = True
        elif c in "[{":
            depth += 1
        elif c in "]}":
            depth -= 1
            if depth == 0:
                break
    try:
        return json.loads(html[start:j + 1])
    except ValueError:
        return None


def comeet(ats):
    # ats: {"platform": "comeet", "slug": "upwind", "uid": "49.004"} (or slug "upwind/49.004", as the finder stores it)
    slug, _, uid = ats["slug"].partition("/")
    uid = ats.get("uid") or uid
    page = f"https://www.comeet.com/jobs/{slug}/{uid}"
    html = http_text(page)
    out = []
    for p in _grab_js(html, "COMPANY_POSITIONS_DATA") or []:
        loc = p.get("location") or {}
        where = _place(loc.get("city") or loc.get("name"), loc.get("state"), loc.get("country"))
        url = p.get("urlActivePage") or p.get("urlComeetHostedPage")
        if not url and p.get("uid"):
            title_slug = re.sub(r"[^a-z0-9]+", "-", (p.get("name") or "job").lower()).strip("-") or "job"
            url = f"{page}/{title_slug}/{p['uid']}"
        out.append(job(p.get("name"), where, p.get("department") or "",
                       url or page + "#" + urllib.parse.quote(p.get("name") or ""), "",
                       wp=norm_wp(p.get("workplace_type")), et=norm_et(p.get("employment_type")),
                       desc=[x.get("value") for x in p.get("details") or [] if isinstance(x, dict)]))
    return out

# ---- more job-board systems (public feeds the boards publish for applicants) ----

def pinpoint(ats):
    # Pinpoint: https://{slug}.pinpointhq.com/postings.json
    d = http_json(f"https://{ats['slug']}.pinpointhq.com/postings.json")
    out = []
    for j in d.get("data", []) if isinstance(d, dict) else []:
        loc = j.get("location") or {}
        where = _place(loc.get("city"), loc.get("province"), loc.get("name"))
        pay, payn = ("", None)
        if j.get("compensation_visible") and j.get("compensation_maximum"):
            pay, payn = fmt_pay(j.get("compensation_minimum"), j.get("compensation_maximum"),
                                j.get("compensation_currency"), j.get("compensation_frequency") or "year")
        dept = ((j.get("job") or {}).get("department") or {}).get("name")
        out.append(job(j.get("title"), where or ("Remote" if j.get("workplace_type") == "remote" else ""), dept,
                       j.get("url"), "", pay=pay, payn=payn, wp=norm_wp(j.get("workplace_type")),
                       et=norm_et(j.get("employment_type_text") or j.get("employment_type")),
                       desc=[j.get("description"), j.get("key_responsibilities"), j.get("skills_knowledge_expertise")]))
    return out


def personio(ats):
    # Personio: https://{slug}.jobs.personio.de/xml?language=en (the XML feed employers switch on)
    import xml.etree.ElementTree as ET
    root = ET.fromstring(http_text(f"https://{ats['slug']}.jobs.personio.de/xml?language=en"))
    out = []
    for p in root.iter("position"):
        g = lambda t: (p.findtext(t) or "").strip()   # noqa: E731
        offices = [g("office")] + [(o.text or "").strip() for o in p.findall("additionalOffices/office")]
        loc = "; ".join(dict.fromkeys(o for o in offices if o))
        url = g("applyUrl") or f"https://{ats['slug']}.jobs.personio.de/job/{g('id')}"
        out.append(job(g("name"), loc, g("department"), url, g("createdAt")[:10],
                       et=norm_et(g("employmentType") + " " + g("schedule")),
                       desc=[jd.findtext("value") for jd in p.findall("jobDescriptions/jobDescription")]))
    return out


def teamtailor(ats):
    # Teamtailor: the careers site's RSS feed, https://{slug}.teamtailor.com/jobs.rss
    import email.utils
    import xml.etree.ElementTree as ET
    host = ats.get("host") or f"{ats['slug']}.teamtailor.com"
    root = ET.fromstring(http_text(f"https://{host}/jobs.rss"))
    ns = {"tt": "https://teamtailor.com/locations"}
    out = []
    for it in root.iter("item"):
        locs = [_place(l.findtext("tt:city", namespaces=ns), l.findtext("tt:country", namespaces=ns))
                for l in it.findall("tt:locations/tt:location", ns)]
        remote = (it.findtext("remoteStatus") or "").lower()
        posted = ""
        try:
            posted = email.utils.parsedate_to_datetime(it.findtext("pubDate") or "").date().isoformat()
        except (TypeError, ValueError):
            pass
        out.append(job(it.findtext("title"), "; ".join(l for l in locs if l) or ("Remote" if remote == "fully" else ""),
                       it.findtext("tt:department", namespaces=ns) or "", it.findtext("link"), posted,
                       wp="remote" if remote == "fully" else norm_wp(remote), desc=it.findtext("description")))
    return out



# ---- iCIMS and Oracle Recruiting Cloud ----

ICIMS_MAX_PAGES = int(os.environ.get("ICIMS_MAX_PAGES") or "60")      # 20-50 jobs a page, up to ~3000 jobs
ICIMS_GAP = float(os.environ.get("ICIMS_GAP") or "0.4")               # polite pause between one portal's pages
_ICIMS_ROW = re.compile(r'<(?:li|div|tr)[^>]+class="[^"]*iCIMS_JobCardItem', re.I)
_ICIMS_PLACE = re.compile(r"\b[A-Z]{2}-[A-Z0-9]{2,3}-[^<|;\n]+")
_ICIMS_DATE = re.compile(r"(\d{1,2})/(\d{1,2})/(\d{4})")
_ICIMS_ISO = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


_ISO_COUNTRY = {"CA": "Canada", "GB": "United Kingdom", "UK": "United Kingdom", "IN": "India", "DE": "Germany", "FR": "France",
                "IE": "Ireland", "CN": "China", "JP": "Japan", "SG": "Singapore", "AU": "Australia", "MX": "Mexico",
                "BR": "Brazil", "IL": "Israel", "CH": "Switzerland", "NL": "Netherlands", "ES": "Spain", "IT": "Italy",
                "SE": "Sweden", "DK": "Denmark", "BE": "Belgium", "PL": "Poland", "KR": "Korea", "TW": "Taiwan",
                "NZ": "New Zealand", "AT": "Austria", "NO": "Norway", "FI": "Finland", "PT": "Portugal", "CZ": "Czech",
                "HU": "Hungary", "RO": "Romania", "MY": "Malaysia", "TH": "Thailand", "PH": "Philippines",
                "AR": "Argentina", "CL": "Chile", "CO": "Colombia", "PE": "Peru", "ZA": "South Africa", "AE": "UAE"}


def _icims_country(code):
    """Country as a word: "CA" is Canada here but California in a US place string, so is_us() needs the name."""
    return "" if code in ("US", "PR") else _ISO_COUNTRY.get(code, code)


def _icims_place(raw):
    """iCIMS writes places as "US-NJ-Moorestown" (country-state-city); several are joined with " | " or ", ".
    Non-US places end in the country's name ("CA-ON-Toronto" -> "Toronto, ON, Canada") so the US filter drops them."""
    out = []
    raw = re.sub(r"\s+", " ", raw or "").strip()
    parts = re.split(r"\s*\|\s*|\s*;\s*", raw)
    if len(parts) == 1 and len(re.findall(r"\b[A-Z]{2}-[A-Z0-9]{2,3}-", raw)) > 1:    # "US-NJ-A, US-NY-B"
        parts = [p for p in re.split(r"\s*,\s*(?=[A-Z]{2}-)", raw) if p]
    for p in parts:
        p = p.strip()
        m = re.match(r"^([A-Z]{2})-([A-Z0-9]{2,3})-(.+)$", p)
        if m:
            c = _icims_country(m.group(1))
            out.append(f"{m.group(3).strip()}, {m.group(2)}" + (f", {c}" if c else ""))
        elif re.match(r"^[A-Z]{2}-[A-Z0-9]{2,3}$", p):
            c = _icims_country(p[:2])
            out.append(p[3:] + (f", {c}" if c else ", US"))
        elif re.match(r"^[A-Z]{2}-[A-Za-z .'-]+$", p):       # country-city: "GB-London"
            c = _icims_country(p[:2])
            out.append(p[3:] + (f", {c}" if c else ""))
        elif p:
            out.append(p)
    return "; ".join(dict.fromkeys(out))


def _icims_tokens(card):
    t = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", card)
    return [re.sub(r"\s+", " ", html.unescape(x)).strip() for x in re.split(r"<[^>]+>", t) if x.strip()]


def _icims_field(tokens, *labels):
    """The text that follows a label ("Job Locations", "Category", …) in a job card, or ''."""
    want = {l.lower() for l in labels}
    for i, t in enumerate(tokens[:-1]):
        if t.lower().rstrip(":") in want:
            return tokens[i + 1]
    return ""


def _icims_posted(card, tokens):
    """ISO date from the card's "Posted Date" cell: the <span title="12/2/2026 9:00 AM"> iCIMS prints, or a date in
    its text, or schema.org datePosted. M/D/YYYY (iCIMS shows US dates)."""
    m = re.search(r'(?:Posted\s*Date|Date\s*Posted)[^<]*</[^>]+>(?:\s*<[^>]+>)*?\s*<span[^>]*title="([^"]+)"', card, re.I | re.S)
    cands = [m.group(1)] if m else []
    cands.append(_icims_field(tokens, "Posted Date", "Date Posted", "Posted"))
    cands.append(card)
    for c in cands:
        d = _ICIMS_ISO.search(c) if re.search(r"datePosted|^\d{4}-\d{2}-\d{2}", c) else None
        if d:
            return f"{d.group(1)}-{d.group(2)}-{d.group(3)}"
        d = _ICIMS_DATE.search(c)
        if d and 1 <= int(d.group(1)) <= 12 and 1 <= int(d.group(2)) <= 31:
            return f"{d.group(3)}-{int(d.group(1)):02d}-{int(d.group(2)):02d}"
    return ""


def _icims_clean_url(u):
    u = html.unescape(u)
    u = re.sub(r"[?&](?:in_iframe|mobile|needsRedirect|jan1offset|jun1offset)=[^&]*", "", u)
    return u.replace("?&", "?").rstrip("?&")


def icims_parse_page(html_, base=""):
    """Job dicts from one iCIMS search-results page (the ?in_iframe=1 HTML). Returns (jobs, ids, last_page_no or None)."""
    rows = _ICIMS_ROW.split(html_)[1:]
    jobs, ids = [], []
    for r in rows:
        m = re.search(r'href="((?:https?:)?//[^"\s]+?/jobs/(\d+)/[^"?\s]*?/job)(?:\?[^"]*)?"', r) or \
            re.search(r'href="(/jobs/(\d+)/[^"?\s]*?/job)(?:\?[^"]*)?"', r)
        if not m:
            continue
        url = m.group(1)
        url = ("https:" + url) if url.startswith("//") else (base + url if url.startswith("/") else url)
        ids.append(m.group(2))
        tokens = _icims_tokens(r)
        title = re.search(r"<h[23][^>]*>(.*?)</h[23]>", r, re.S)
        title = re.sub(r"<[^>]+>", " ", title.group(1)) if title else (tokens[0] if tokens else "")
        title = re.sub(r"\s+", " ", html.unescape(title)).strip()
        title = re.sub(r"^(?:Job\s*Title|Title)\s*:?\s*", "", title, flags=re.I)
        loc = _icims_field(tokens, "Job Locations", "Job Location", "Location", "Locations")
        if not loc:                                    # label missing: read the "US-NJ-City" token itself
            pm = _ICIMS_PLACE.search(" | ".join(tokens))
            loc = pm.group(0) if pm else ""
        place = _icims_place(loc)
        cat = _icims_field(tokens, "Category", "Job Category", "Department", "Function")
        wt = _icims_field(tokens, "Location Type", "Job Location Type", "Work Location Type", "Remote Type")
        et = _icims_field(tokens, "Position Type", "Job Type", "Employment Type", "Type")
        desc = re.search(r'class="[^"]*description[^"]*">(.*?)</div>', r, re.S)
        jobs.append(job(title, place, cat, _icims_clean_url(url), _icims_posted(r, tokens), wp=norm_wp(wt),
                        et=norm_et(et), desc=desc.group(1) if desc else None))
    pages = [int(x) for x in re.findall(r"[?&]pr=(\d+)", html_)]
    of = re.search(r"Page\s+\d+\s+of\s+(\d+)", re.sub(r"<[^>]+>", " ", html_), re.I)
    last = int(of.group(1)) - 1 if of else (max(pages) if pages else None)
    return jobs, ids, last


def icims(ats):
    # iCIMS careers portals: https://{slug}.icims.com/jobs/search?pr={page}&in_iframe=1 (the HTML iCIMS serves
    # inside the employer's own careers page; it needs the headers a browser sends for an embedded page).
    slug = ats["slug"].lower().replace("https://", "").replace("http://", "").strip("/")
    host = slug if "." in slug else f"{slug}.icims.com"
    base = f"https://{host}"
    hdr = {"Sec-Fetch-Dest": "iframe", "Sec-Fetch-Mode": "navigate", "Sec-Fetch-Site": "same-origin",
           "Referer": f"{base}/jobs/search", "Upgrade-Insecure-Requests": "1",
           "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"}
    out, seen, last_page = [], set(), None
    for page in range(ICIMS_MAX_PAGES):
        if page:
            time.sleep(ICIMS_GAP)
        html_ = http_text(f"{base}/jobs/search?pr={page}&ss=1&in_iframe=1", headers=hdr)
        jobs, ids, lp = icims_parse_page(html_, base)
        last_page = lp if lp is not None else last_page
        new = 0
        for j, i in zip(jobs, ids):
            if i not in seen:
                seen.add(i)
                new += 1
                out.append(j)
        if not new or (last_page is not None and page >= last_page):
            break
    return out


ORACLE_DAYS = int(os.environ.get("ORACLE_DAYS") or "45")     # read the newest jobs, back this many days
ORACLE_PAGE = 200
ORACLE_SITES = ["CX_1", "CX_1001", "CX", "CX_2", "CX_1002", "CX_3", "CX_2001", "CX_1003", "CX_4"]
_ORACLE_SITE_CACHE = {}
_REQ_API = "/hcmRestApi/resources/latest/recruitingCEJobRequisitions"


def _oracle_url(host, site, limit, offset):
    return (f"https://{host}{_REQ_API}?onlyData=true&expand=requisitionList.secondaryLocations"
            f"&finder=findReqs;siteNumber={site},limit={limit},offset={offset},sortBy=POSTING_DATES_DESC")


def _oracle_total(host, site):
    """Number of openings on a careers site, or 0 if the site number is wrong (Oracle answers 400/404/empty)."""
    try:
        d = http_json(_oracle_url(host, site, 1, 0), tries=2)
    except Exception as e:
        if isinstance(e, urllib.error.HTTPError) and e.code in (400, 404, 410, 500):
            return 0
        raise
    it = ((d or {}).get("items") or [{}])[0]
    return int(it.get("TotalJobsCount") or len(it.get("requisitionList") or []) or 0)


def oracle_site(host, site=""):
    """The careers-site number to read. Uses the one in the slug; else asks the tenant for its sites
    (recruitingCESites), else tries the usual numbers (CX_1, CX_1001, CX, …) and keeps the one with most jobs."""
    if site:
        return site
    if host in _ORACLE_SITE_CACHE:
        return _ORACLE_SITE_CACHE[host]
    cands = []
    try:
        d = http_json(f"https://{host}/hcmRestApi/resources/latest/recruitingCESites?onlyData=true&limit=50", tries=2)
        for it in (d or {}).get("items") or []:
            n = it.get("SiteNumber") or it.get("siteNumber")
            if n and not re.search(r"internal|employee|agency|referral", str(it.get("SiteName") or ""), re.I):
                cands.append(n)
    except Exception:
        pass
    best, best_n = "CX_1", -1
    for c in list(dict.fromkeys(cands + ORACLE_SITES))[:10]:
        try:
            n = _oracle_total(host, c)
        except Exception:
            continue
        if n > best_n:
            best, best_n = c, n
        if n > 0 and c in cands:      # the tenant itself named this site
            break
    _ORACLE_SITE_CACHE[host] = best
    return best


def _oracle_posted(r):
    for k in ("PostedDate", "PostingStartDate", "PostedDateTime", "StartDate"):
        v = str(r.get(k) or "")
        if re.match(r"\d{4}-\d{2}-\d{2}", v):
            return v[:10]
    return ""


def oracle_job(r, host, site):
    prim = r.get("PrimaryLocation") or ""
    country = r.get("PrimaryLocationCountry") or ""
    if prim and country and len(country) == 2 and country.upper() not in ("US", "PR") and not re.search(re.escape(country), prim, re.I):
        prim += ", " + _icims_country(country.upper())
    elif not prim and country:
        prim = country
    locs = [prim] + [x.get("Name") or "" for x in r.get("secondaryLocations") or []]
    return job(r.get("Title"), "; ".join(dict.fromkeys(l for l in locs if l)),
               r.get("JobFamily") or r.get("JobFunction") or r.get("Department") or "",
               f"https://{host}/hcmUI/CandidateExperience/en/sites/{site}/job/{r.get('Id')}", _oracle_posted(r),
               wp=norm_wp(r.get("WorkplaceType") or r.get("WorkplaceTypeCode")),
               et=norm_et(" ".join(str(r.get(k) or "") for k in ("JobSchedule", "WorkerType", "ContractType"))),
               desc=[r.get("ShortDescriptionStr"), r.get("ExternalResponsibilitiesStr"),
                     r.get("ExternalQualificationsStr")])


def oracle(ats):
    # Oracle Recruiting Cloud (careers sites at *.oraclecloud.com/hcmUI/CandidateExperience/…/sites/CX_n):
    # the public job search the site itself calls, newest first, 200 at a time.
    host, _, site = ats["slug"].partition("/")
    host = host.lower().replace("https://", "").strip("/")
    site = oracle_site(host, ats.get("site") or site)
    import datetime as _dt
    cut = (_dt.date.today() - _dt.timedelta(days=ORACLE_DAYS)).isoformat()
    out, total = [], None
    for offset in range(0, 6000, ORACLE_PAGE):
        if offset:
            time.sleep(0.3)
        d = http_json(_oracle_url(host, site, ORACLE_PAGE, offset))
        it = ((d or {}).get("items") or [{}])[0]
        reqs = it.get("requisitionList") or []
        if total is None and it.get("TotalJobsCount") is not None:
            total = int(it["TotalJobsCount"])
        old = 0
        for r in reqs:
            posted = _oracle_posted(r)
            if posted and posted < cut:
                old += 1
                continue
            out.append(oracle_job(r, host, site))
        if len(reqs) < ORACLE_PAGE or old == len(reqs) or (total is not None and offset + ORACLE_PAGE >= total):
            break
    return out



# ---- any careers site that marks its job pages up for Google (schema.org JobPosting) ----

JSONLD_MAX_PAGES = int(os.environ.get("JSONLD_MAX_PAGES") or "150")
JSONLD_DAYS = int(os.environ.get("JSONLD_DAYS") or "60")
_JOBLIKE = re.compile(r"/(?:jobs?|careers?|positions?|openings?|opportunit(?:y|ies)|vacanc(?:y|ies)|requisitions?|"
                      r"job-?details?|jobdetail|posting|role)s?/[^?#]*[a-z0-9]", re.I)
_LD = re.compile(r'<script[^>]+type=["\']?application/ld\+json["\']?[^>]*>(.*?)</script>', re.S | re.I)


def _sitemap_text(url):
    """A sitemap as text; .xml.gz (or gzip-looking) files are unpacked. Polite like http_text."""
    import gzip
    _check_deadline()
    with _host_slot(url):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            raw = r.read(20_000_000)
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", "replace")


def _loc(v):
    v = re.sub(r"^<!\[CDATA\[|\]\]>$", "", v.strip())
    return html.unescape(v.strip())


def _sitemap_urls(root, limit=4000):
    """(url, lastmod) pairs from a site's sitemaps (robots.txt's Sitemap lines, else /sitemap.xml)."""
    maps = []
    try:
        maps = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", http_text(root + "/robots.txt", tries=1))
    except Exception:
        pass
    maps = maps or [root + "/sitemap.xml", root + "/sitemap_index.xml", root + "/sitemap-jobs.xml"]
    out, seen = [], set()
    while maps and len(seen) < 12:
        m = maps.pop(0)
        if m in seen:
            continue
        seen.add(m)
        try:
            x = _sitemap_text(m)
        except TimeoutError:
            break
        except Exception:
            continue
        if "<sitemapindex" in x:
            kids = [_loc(k) for k in re.findall(r"<loc>\s*(.*?)\s*</loc>", x, re.S)]
            # job sitemaps first
            maps += sorted(kids, key=lambda u: 0 if re.search(r"job|career|position|posting|vacanc", u, re.I) else 1)[:20]
            continue
        for block in re.findall(r"<url>(.*?)</url>", x, re.S):
            loc = re.search(r"<loc>\s*(.*?)\s*</loc>", block, re.S)
            mod = re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", block)
            if loc:
                out.append((_loc(loc.group(1)), (mod.group(1)[:10] if mod else "")))
        if len(out) >= limit:
            break
    return out


def _postings(page):
    """Every JobPosting object in a page's JSON-LD blocks."""
    found = []

    def walk(o):
        if isinstance(o, list):
            for x in o:
                walk(x)
        elif isinstance(o, dict):
            t = o.get("@type")
            ts = t if isinstance(t, list) else [t]
            if any(isinstance(x, str) and x.rstrip("/").rsplit("/", 1)[-1].rsplit(":", 1)[-1] == "JobPosting" for x in ts):
                found.append(o)
            for k in ("@graph", "mainEntity", "itemListElement", "item", "hasPart", "mainEntityOfPage", "about"):
                if k in o:
                    walk(o[k])
    for block in _LD.findall(page or ""):
        b = re.sub(r"^\s*(?:<!--|<!\[CDATA\[|//<!\[CDATA\[)|(?:-->|\]\]>)\s*$", "", block.strip()).strip()
        for cand in (b, re.sub(r"[\x00-\x1f]", " ", b), html.unescape(b), re.sub(r"[\x00-\x1f]", " ", html.unescape(b))):
            try:
                walk(json.loads(cand))
                break
            except ValueError:
                continue
    return found


def _ld_place(p):
    a = (p or {}).get("address") or {}
    if isinstance(a, str):
        return a
    c = a.get("addressCountry")
    c = c.get("name") if isinstance(c, dict) else c
    return _place(a.get("addressLocality"), a.get("addressRegion"), c)


def posting_job(o, url):
    """A crawler job from one schema.org JobPosting."""
    locs = o.get("jobLocation") or []
    locs = locs if isinstance(locs, list) else [locs]
    where = "; ".join(dict.fromkeys(x for x in (_ld_place(l) for l in locs) if x))
    remote = "TELECOMMUTE" in str(o.get("jobLocationType") or "").upper()
    if not where and remote:
        req = o.get("applicantLocationRequirements") or {}
        req = req[0] if isinstance(req, list) and req else req
        where = "Remote, " + (req.get("name") if isinstance(req, dict) and req.get("name") else "")
    pay, payn = "", None
    sal = o.get("baseSalary") or {}
    if isinstance(sal, dict):
        v = sal.get("value") or {}
        if isinstance(v, dict) and (v.get("maxValue") or v.get("value")):
            pay, payn = fmt_pay(v.get("minValue") or v.get("value"), v.get("maxValue") or v.get("value"),
                                sal.get("currency") or "USD", (v.get("unitText") or "year").lower())
    et = o.get("employmentType")
    et = " ".join(et) if isinstance(et, list) else (et or "")
    return job(html.unescape(str(o.get("title") or "")).strip(), where.strip(", "),
               str(o.get("occupationalCategory") or o.get("industry") or "")[:80], o.get("url") or url,
               str(o.get("datePosted") or "")[:10], pay=pay, payn=payn, wp="remote" if remote else "",
               et=norm_et(et.replace("_", " ")), desc=o.get("description"))


def _listing_pages(start, max_pages=12):
    """Job-listing pages (?page=N / rel=next / /page/N) from a careers page: JobPostings found in them
    and links to job pages. Used when the sitemaps don't list job pages."""
    posts, links, seen = [], [], set()
    root = re.match(r"https?://[^/]+", start).group(0)
    nxt = [start]
    while nxt and len(seen) < max_pages:
        u = nxt.pop(0)
        if u in seen:
            continue
        seen.add(u)
        try:
            h = http_text(u, tries=1)
        except TimeoutError:
            break
        except Exception:
            continue
        for o in _postings(h):
            posts.append((o, u))
        for m in re.finditer(r'href=["\']([^"\'#]+)["\']', h):
            full = urllib.parse.urljoin(u, html.unescape(m.group(1)))
            if full.startswith(root) and _JOBLIKE.search(full) and full not in links:
                links.append(full)
        n = re.search(r'<link[^>]+rel=["\']next["\'][^>]*href=["\']([^"\']+)', h, re.I) or \
            re.search(r'<a[^>]+rel=["\']next["\'][^>]*href=["\']([^"\']+)', h, re.I) or \
            re.search(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*rel=["\']next["\']', h, re.I)
        if n:
            nxt.append(urllib.parse.urljoin(u, html.unescape(n.group(1))))
    return posts, links


def jsonld(ats):
    # ats: {"platform": "jsonld", "slug": "https://careers.example.com"} — the job pages listed in the site's
    # sitemaps (robots.txt Sitemap lines, sitemap indexes, .xml.gz), newest first, read for their JobPosting
    # data; if the sitemaps list none, the careers listing pages (following "next") are read instead.
    slug = ats["slug"] if "://" in ats["slug"] else "https://" + ats["slug"]
    root = re.match(r"https?://[^/]+", slug).group(0)
    import datetime as _dt
    today = _dt.date.today().isoformat()
    cut = (_dt.date.today() - _dt.timedelta(days=JSONLD_DAYS)).isoformat()
    out, seen_urls = [], set()

    def add(o, u):
        if str(o.get("validThrough") or "9999")[:10] < today:
            return     # closed
        j = posting_job(o, u)
        if j["title"] and j["url"] not in seen_urls:
            seen_urls.add(j["url"])
            out.append(j)

    try:
        pages = [(u, m) for u, m in _sitemap_urls(root) if _JOBLIKE.search(u) and (not m or m >= cut)]
        pages.sort(key=lambda x: x[1], reverse=True)
        listing = []
        if not pages:
            posts, links = _listing_pages(slug if len(slug) > len(root) + 1 else root + "/careers")
            if not posts and not links:
                posts, links = _listing_pages(root + "/jobs")
            for o, u in posts:
                add(o, u)
            pages = [(u, "") for u in links]
        misses = 0
        for u, _ in pages[:JSONLD_MAX_PAGES]:
            try:
                found = _postings(http_text(u, tries=1))
            except TimeoutError:
                raise
            except Exception:
                found = []
            if not found:
                misses += 1
                if misses >= 15 and not out:
                    break          # these pages don't carry job data
                continue
            for o in found:
                add(o, u)
    except TimeoutError:
        if not out:
            raise              # nothing read: keep yesterday's jobs
    return out


ADAPTERS = {"greenhouse": greenhouse, "lever": lever, "ashby": ashby,
            "smartrecruiters": smartrecruiters, "workday": workday, "workable": workable, "bamboohr": bamboohr, "recruitee": recruitee, "breezy": breezy, "rippling": rippling, "gem": gem,
            "comeet": comeet, "pinpoint": pinpoint, "personio": personio, "teamtailor": teamtailor,
            "icims": icims, "oracle": oracle, "jsonld": jsonld}


def crawl_company(c):
    if _RUN_DEADLINE[0] is None:
        _RUN_DEADLINE[0] = time.time() + CRAWL_MINUTES * 60
    if time.time() > _RUN_DEADLINE[0]:
        return c["name"], None, "not read: the run's time limit was reached (yesterday's jobs kept)"
    _LOCAL.deadline = time.time() + COMPANY_MAX_SECONDS
    try:
        return _crawl_company(c)
    except Exception as e:   # never let one company stop the run
        return c["name"], None, f"{type(e).__name__}: {e}"[:200]
    finally:
        _LOCAL.deadline = None


def _crawl_company(c):
    ats = c.get("ats")
    if not ats or ats.get("platform") not in ADAPTERS:
        merged, err = merge_aggregator(c, None)
        if merged and US_ONLY:
            merged = [j for j in merged if is_us(j["location"])]
        if merged:
            return c["name"], merged, None
        return c["name"], None, err or "no supported job board"
    try:
        jobs = ADAPTERS[ats["platform"]](ats)
        jobs, _ = merge_aggregator(c, jobs)
        if US_ONLY:
            jobs = [j for j in jobs if is_us(j["location"])]
        # de-duplicate on URL
        seen, uniq = set(), []
        for j in jobs:
            k = j["url"] or j["title"] + j["location"]
            if k not in seen:
                seen.add(k)
                uniq.append(j)
        return c["name"], uniq, None
    except Exception as e:
        return c["name"], None, f"{type(e).__name__}: {e}"[:200]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="crawl only companies whose name contains this text")
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--list", default="main", choices=sorted(LISTS), help="which company list to crawl")
    a = ap.parse_args()
    F = LISTS[a.list]

    companies = json.load(open(os.path.join(DATA, F["companies"])))
    jobs_path = os.path.join(DATA, F["jobs"])
    prev = json.load(open(jobs_path)) if os.path.exists(jobs_path) else {"companies": {}}
    today = dt.date.today().isoformat()

    todo = [c for c in companies if not a.only or a.only.lower() in c["name"].lower()]
    if a.list == "main" and not a.only:
        # employers added from broad lists (supermarkets, hospitals, banks...) whose jobs were not life-science
        # jobs last time are read only every 14th day: they never show on the biotech site, and reading their
        # big job boards daily used up Workday's request allowance that biotech employers need
        import curation
        day = int(dt.date.today().strftime("%j"))
        def _rest(c):
            if c.get("origin") not in curation.VERIFY_ORIGINS:
                return False
            js = [j for j in prev.get("companies", {}).get(c["name"], {}).get("jobs", []) if not j.get("old") and j.get("title")]
            if len(js) < 5:
                return False
            bio = sum(1 for j in js if curation.LIFE_TITLE.search(j["title"]))
            return bio < 0.15 * len(js) and (sum(map(ord, c["name"])) % 14) != day % 14
        resting = [c for c in todo if _rest(c)]
        if resting:
            names = {c["name"] for c in resting}
            todo = [c for c in todo if c["name"] not in names]
            print(f"{len(resting)} employers without life-science jobs read every 14th day only (yesterday's jobs kept)", flush=True)
    global SEARCH_ALLOWED
    if a.list != "main":
        SEARCH_ALLOWED = set()   # the LinkedIn/Indeed search is only for the biotech list
    elif (os.environ.get("JOBSEARCH_PROVIDER") or "").lower() == "jobspy":
        # JobSpy can only search a limited number of companies per run without being blocked,
        # so take turns: the companies searched longest ago (or never) go first.
        scope = (os.environ.get("JOBSEARCH_SCOPE") or "untracked")
        cap = int((os.environ.get("JOBSPY_MAX_COMPANIES") or "75") or 0) or len(todo)
        wants = [c for c in todo if scope == "all" or not c.get("ats") or c["ats"].get("platform") not in ADAPTERS]
        wants.sort(key=lambda c: prev.get("companies", {}).get(c["name"], {}).get("searched", ""))
        SEARCH_ALLOWED = {c["name"] for c in wants[:cap]}
    results = {}
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for name, jobs, err in ex.map(crawl_company, todo):
            results[name] = (jobs, err)
            if err != "no supported job board":
                status = f"{len(jobs)} jobs" if jobs is not None else err
                print(f"{name:45s} {status}", flush=True)
    # boards that said "too many requests" get a second, slower try once everything else is done
    again = [c for c in todo if results[c["name"]][0] is None and re.search(r"\b(429|503)\b|timed out", str(results[c["name"]][1] or ""))]
    if again:
        print(f"retrying {len(again)} boards that were busy", flush=True)
        time.sleep(30)
        # bounded: at most RETRY_MINUTES (default 60) more, and each board at most 5 minutes
        global COMPANY_MAX_SECONDS
        COMPANY_MAX_SECONDS = 300
        _RUN_DEADLINE[0] = min(_RUN_DEADLINE[0] or 1e18, time.time() + float(os.environ.get("RETRY_MINUTES") or 60) * 60)
        with ThreadPoolExecutor(max_workers=4) as ex:
            for name, jobs, err in ex.map(crawl_company, again):
                if jobs is not None:
                    results[name] = (jobs, err)
                print(f"{name:45s} retry: {f'{len(jobs)} jobs' if jobs is not None else err}", flush=True)

    out_companies = dict(prev.get("companies", {}))
    added, removed = [], []
    for c in todo:
        name = c["name"]
        jobs, err = results[name]
        old = prev.get("companies", {}).get(name, {})
        old_by_url = {j["url"]: j for j in old.get("jobs", [])}
        entry = {"checked": today, "error": err}
        searched = SEARCH_ALLOWED is None or name in SEARCH_ALLOWED
        if old.get("searched") or searched:
            entry["searched"] = today if searched and (os.environ.get("JOBSEARCH_PROVIDER") or "") else old.get("searched", "")
        if jobs is None:
            # keep last good list if the board failed this week. Drop LinkedIn/Indeed listings saved
            # before the employer name was recorded: an earlier name match was too loose.
            entry["jobs"] = [j for j in old.get("jobs", []) if j.get("source") != "aggregator" or j.get("employer")]
            entry["last_ok"] = old.get("last_ok")
        else:
            for j in jobs:
                o = old_by_url.get(j["url"])
                # a board crawled for the first time: its jobs are not news (the posting date stands in)
                j["first_seen"] = o["first_seen"] if o else today if old or not prev.get("companies") or not j.get("posted") else ""
                if o and "coverage" in o:
                    j["coverage"] = o["coverage"]
                if not o and old:
                    added.append({"company": name, "title": j["title"], "url": j["url"]})
            new_urls = {j["url"] for j in jobs}
            for u, o in old_by_url.items():
                if u not in new_urls:
                    removed.append({"company": name, "title": o.get("title", ""), "url": u})
            entry["jobs"] = jobs
            entry["last_ok"] = today
        out_companies[name] = entry

    import keywords
    # The extras below never stop a crawl: if one fails, the jobs are still saved and published.
    try:
        keywords.build(out_companies)   # search words and requirements from this run's job descriptions
    except Exception as e:
        print(f"::warning::search words skipped: {type(e).__name__}: {e}")
    for c in out_companies.values():    # descriptions are never saved in jobs.json
        for j in c.get("jobs", []):
            j.pop("_d", None)
    try:
        slim_old(out_companies)
    except Exception as e:
        print(f"::warning::old jobs not shortened: {type(e).__name__}: {e}")
    try:
        if a.list == "main":
            # the descriptions themselves, for the job pages (kept on the desc-data branch, not in this history)
            print(f"descriptions saved for {keywords.save_descriptions(os.path.join(DATA, 'desc.json.gz'), out_companies):,} jobs")
    except Exception as e:
        print(f"::warning::descriptions not saved: {type(e).__name__}: {e}")
    total = sum(len(v["jobs"]) for v in out_companies.values())
    json.dump(nan_safe({"generated": today, "total_jobs": total, "companies": out_companies}),
              open(jobs_path, "w"), indent=0, ensure_ascii=False)

    ch_path = os.path.join(DATA, F["changes"])
    changes = json.load(open(ch_path)) if os.path.exists(ch_path) else []
    if not a.only:
        changes.insert(0, {"date": today, "added": len(added), "removed": len(removed),
                           "added_jobs": added[:500], "removed_jobs": removed[:500]})
        json.dump(changes[:52], open(ch_path, "w"), indent=0, ensure_ascii=False)
    if a.list == "main" and os.environ.get("JOBSEARCH_PROVIDER") and (os.environ.get("COVERAGE_CHECK") or "1") != "0":
        try:
            import coverage_check
            coverage_check.run(DATA, only_new=os.environ.get("COVERAGE_ALL") != "1")
        except Exception as e:
            print("coverage check skipped:", e)
    write_site(companies, a.list)
    print(f"\n{total} jobs total; {len(added)} new, {len(removed)} removed since last run.")


SITE_MAX_DAYS = int(os.environ.get("SITE_MAX_DAYS") or "31")   # the website shows jobs from the past month only


def job_date(j):
    """When a job was listed: the employer's posting date when the job board gives one (and it's a real
    date), otherwise the day the crawler first saw it. A job kept in brief ("old") is older than anything shown."""
    if j.get("old"):
        return ""
    p = (j.get("posted") or "")[:10]
    ok = re.fullmatch(r"\d{4}-\d{2}-\d{2}", p) and p <= dt_today()
    return min(p if ok else "9999", j.get("first_seen") or "9999")


def dt_today():
    import datetime as _d
    return _d.date.today().isoformat()


def recent_only(companies_jobs, days=None):
    """{name: {"jobs": [...]}} without jobs listed more than `days` (default SITE_MAX_DAYS) ago.
    jobs.json keeps everything, so first-seen dates aren't lost; only the website leaves old jobs out."""
    import datetime as _d
    days = SITE_MAX_DAYS if days is None else days
    if not days:
        return companies_jobs
    cut = (_d.date.today() - _d.timedelta(days=days)).isoformat()
    out = {}
    for n, c in companies_jobs.items():
        keep = [j for j in c["jobs"] if job_date(j) >= cut]
        if keep:
            out[n] = dict(c, jobs=keep)
    return out


def slim_old(companies_jobs):
    """Jobs listed more than SITE_MAX_DAYS ago aren't shown anywhere, so jobs.json keeps only what the next
    crawl needs to recognise them (web address and
    first-seen date) — not their full details. Each crawl reads every
    job afresh from the employer's board, so nothing is lost; it only keeps the saved file (and the repository's
    history) small. Without this record an undated job that's still open would come back as "new"."""
    import datetime as _d
    if not SITE_MAX_DAYS:
        return companies_jobs
    cut = (_d.date.today() - _d.timedelta(days=SITE_MAX_DAYS)).isoformat()
    n = 0
    for c in companies_jobs.values():
        out = []
        for j in c.get("jobs", []):
            if job_date(j) < cut and not j.get("old"):
                j, n = {"url": j["url"], "first_seen": j.get("first_seen", ""), "old": 1}, n + 1
            out.append(j)
        c["jobs"] = out
    if n:
        print(f"{n} jobs listed more than {SITE_MAX_DAYS} days ago kept in brief only")
    return companies_jobs



def write_site(companies=None, list_name="main"):
    """Bundle everything a page needs: data/site.json (biotech) or data/site-startups.json (startups)."""
    F = LISTS[list_name]
    if list_name != "main" and not os.path.exists(os.path.join(DATA, F["jobs"])):
        return   # the startups list hasn't been crawled yet
    if companies is None:
        companies = json.load(open(os.path.join(DATA, F["companies"])))
    jobs = json.load(open(os.path.join(DATA, F["jobs"])))
    if list_name == "startups":
        companies, jobs = _with_small_biotech(companies, jobs)
    ch_path = os.path.join(DATA, F["changes"])
    changes = json.load(open(ch_path)) if os.path.exists(ch_path) else []
    first = min((j["first_seen"] for c in jobs["companies"].values() for j in c["jobs"] if j.get("first_seen")), default=jobs["generated"])
    meta = [{"name": c["name"], "size": c.get("size", "small"), "careers": c.get("careers", ""),
             "ats": (c.get("ats") or {}).get("platform", ""), **({"yc": c["yc"]} if c.get("yc") else {}),
             "partial_total": c.get("partial_total") if c.get("partial_total") and len(jobs["companies"].get(c["name"], {}).get("jobs", [])) < c.get("partial_total", 0) else None}
            for c in companies]
    # map coordinates for the "near a place" search, and the list of places that search offers
    import geo
    for c in recent_only(jobs["companies"]).values():
        geo.place_jobs(c["jobs"])
    json.dump(geo.anchors(), open(os.path.join(DATA, "places.json"), "w"), separators=(",", ":"), ensure_ascii=False)
    if list_name == "main":
        geo.write_zip_files(os.path.join(DATA, "zips"))   # ZIP code search on the website
    recent = recent_only(jobs["companies"])
    # audit clean-up: employer decisions and names, duplicate postings, spelling (see curation.py)
    import curation
    recent, review = curation.clean_companies(recent, list_name, {c["name"]: c.get("origin") for c in companies})
    if list_name == "main":
        curation.write_directory(companies, review)
    if list_name == "startups":   # the page's stated rule: at most 100 open jobs (in all)
        cap = int(os.environ.get("STARTUP_MAX_JOBS") or "100")
        recent = {n: c for n, c in recent.items() if sum(j.get("n", 1) for j in c["jobs"]) <= cap}
    _orig = {c["name"]: c.get("origin") for c in companies}
    meta = [dict(m, name=curation.display_name(m["name"])) for m in meta if curation.status(m["name"]) != "exclude"
            and (list_name != "main" or _orig.get(m["name"]) not in curation.VERIFY_ORIGINS
                 or curation.display_name(m["name"]) in recent)]
    import keywords
    slim = {n: compact_site_jobs(c["jobs"]) for n, c in recent.items()}
    extra = {}
    if list_name == "main" and page_fields.main_fields():
        # each job's level and fields worked out here, so visitors' browsers don't have to
        for name, c in slim.items():
            kws = [x.get("kw") or "" for x in recent[name]["jobs"]]
            for j, kw in zip(c["jobs"], kws):
                j["kw"] = kw
                lv = page_fields.level(j.get("title"))
                if lv != "mid":
                    j["lv"] = lv
                fl = curation.fields_of(j.get("title"), j.get("department"), j.get("kw") or "")
                if fl:
                    j["f"] = fl
                j.pop("kw", None)
        extra = {"pre": 1}
    if list_name == "startups":
        slim = {n: _compact(c["jobs"]) for n, c in recent.items()}
        extra = {"pre": 1}   # jobs carry their level ("lv") and fields ("f")
    # "Verified open today" on the page: a company whose board was not read OK in this crawl (its jobs are
    # last time's) is marked "nv" (not verified); the page tags every other board job as verified.
    _disp = {curation.display_name(n): n for n in jobs["companies"]}
    for n, c in slim.items():
        o = jobs["companies"].get(_disp.get(n, n)) or jobs["companies"].get(n)
        if not o or o.get("last_ok") != jobs["generated"]:
            c["nv"] = 1
    extra["vf"] = 1
    # search words from the job descriptions, downloaded by the page only when someone searches
    keywords.write(os.path.join(DATA, F["site"].replace("site", "kw", 1)), recent, jobs["generated"])
    json.dump(nan_safe({"generated": jobs["generated"], "first_run": first, **extra, "meta": meta, "companies": slim,
               "changes": [{k: v for k, v in c.items() if k in ("date", "added", "removed")} for c in changes]}),
              open(os.path.join(DATA, F["site"]), "w"), separators=(",", ":"), ensure_ascii=False)
    if list_name == "main":
        write_feed(jobs)
        try:
            write_site(None, "startups")   # the startups page also shows the small biotech companies
        except Exception as e:             # a problem with the startups data never stops the main site
            print(f"::warning::startups page not rebuilt: {type(e).__name__}: {e}")


import page_fields  # noqa: E402  (fields and levels for the startups page)


_COV_KEYS = ("linkedin", "indeed", "glassdoor", "google")


def compact_site_jobs(jobs):
    """The website's copy of a company's jobs, made smaller: the web address every job shares is stored once
    ("u"), "first seen" only when it differs from the posting date, the LinkedIn/Indeed check as four letters
    ("cv": 1 = found, 0 = not found, - = not checked), and no "source" for jobs read from the employer's board.
    The page puts it all back (see load() in index.html)."""
    urls = [j.get("url") or "" for j in jobs]
    pre = os.path.commonprefix(urls) if len(urls) > 1 else ""
    pre = pre[:pre.rfind("/") + 1] if pre else ""
    out = []
    for j in jobs:
        k = {}
        for f, v in j.items():
            if f in ("kw", "coverage") or (f == "source" and v == "board") or \
                    (v in (None, "", []) and f not in ("title", "location", "url")):
                continue
            if f == "first_seen" and v == j.get("posted"):
                continue
            k[f] = v
        if pre:
            k["url"] = (j.get("url") or "")[len(pre):]
        cov = j.get("coverage")
        if isinstance(cov, dict) and any(cov.get(x) is not None for x in _COV_KEYS):
            k["cv"] = "".join("-" if cov.get(x) is None else "1" if cov.get(x) else "0" for x in _COV_KEYS)
        out.append(k)
    return {"u": pre, "jobs": out} if len(pre) > 12 else {"jobs": out}


def _compact(jobs):
    """A smaller form of one company's jobs for the big startups page (index.html expands it again):
    the web address every job shares is stored once ("u"), "first seen" only when it differs from the
    posting date, short department names and rounded map points."""
    import os.path as _p
    urls = [j.get("url") or "" for j in jobs]
    pre = _p.commonprefix(urls) if len(urls) > 1 else ""
    pre = pre[:pre.rfind("/") + 1] if "/" in pre else ""
    out = []
    for j in jobs:
        k = {"title": j.get("title"), "location": j.get("location"), "url": (j.get("url") or "")[len(pre):]}
        if j.get("posted"):
            k["posted"] = j["posted"]
        if j.get("first_seen") and j.get("first_seen") != j.get("posted"):
            k["first_seen"] = j["first_seen"]
        if j.get("department"):
            k["department"] = j["department"][:40]
        if j.get("geo"):
            k["geo"] = [[round(a, 2), round(b, 2)] for a, b in j["geo"]]
        for f in ("pay", "payn", "wp", "et", "deg", "vs", "clr", "n", "season"):
            if j.get(f):
                k[f] = j[f]
        if j.get("yx") is not None:
            k["yx"] = j["yx"]
        # level and fields worked out here, so the page needn't test 60,000 titles in the browser
        lv = page_fields.level(j.get("title"))
        if lv != "mid":
            k["lv"] = lv
        fl = page_fields.fields(j.get("title"), j.get("department"), "startups")
        if fl:
            k["f"] = fl
        out.append(k)
    return {"u": pre, "jobs": out} if len(pre) > 12 else {"jobs": out}


def _with_small_biotech(companies, jobs):
    """Startups list plus the small companies from the biotech list (their jobs are already crawled)."""
    names = {_norm(c["name"]) for c in companies}
    main_cos = json.load(open(os.path.join(DATA, "companies.json")))
    main_jobs = json.load(open(os.path.join(DATA, "jobs.json")))["companies"]
    companies, out = list(companies), dict(jobs["companies"])
    for c in main_cos:
        if c.get("size") == "large" or _norm(c["name"]) in names or not main_jobs.get(c["name"], {}).get("jobs"):
            continue
        companies.append(c)
        out[c["name"]] = {"jobs": [j for j in main_jobs[c["name"]]["jobs"] if j.get("source") != "aggregator"]}
    return companies, dict(jobs, companies=out)


def write_feed(jobs, site_url=None, limit=500):
    """RSS feed of jobs first seen in the latest run, for RSS-to-email newsletters."""
    from xml.sax.saxutils import escape
    site_url = site_url or (os.environ.get("SITE_URL") or "")
    latest = jobs["generated"]
    # jobs kept in brief ("old": listed over a month ago) are never news
    items = [(n, j) for n, c in jobs["companies"].items() for j in c["jobs"]
             if j.get("first_seen") == latest and not j.get("old")]
    first_run = all(j.get("first_seen") == latest for c in jobs["companies"].values() for j in c["jobs"])
    if first_run:
        items = []  # nothing is "new" on the very first crawl
    items.sort(key=lambda x: (x[0].lower(), x[1]["title"].lower()))
    pub = dt.datetime.strptime(latest, "%Y-%m-%d").strftime("%a, %d %b %Y 06:00:00 +0000")
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>',
           "<title>New biotech and genomics jobs</title>", f"<link>{escape(site_url)}</link>",
           f"<description>{len(items)} jobs first seen on {latest}</description>", f"<lastBuildDate>{pub}</lastBuildDate>"]
    for n, j in items[:limit]:
        desc = escape(f"{n} · {j.get('location', '')}" + (f" · via {j['via']}" if j.get("via") else ""))
        out.append(f"<item><title>{escape(j['title'] + ' — ' + n)}</title><link>{escape(j['url'])}</link>"
                   f"<guid isPermaLink=\"false\">{escape(j['url'] or n + j['title'])}</guid><pubDate>{pub}</pubDate>"
                   f"<description>{desc}</description></item>")
    out.append("</channel></rss>")
    open(os.path.join(DATA, "feed.xml"), "w").write("\n".join(out))


if __name__ == "__main__":
    sys.exit(main())
