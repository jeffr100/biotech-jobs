#!/usr/bin/env python3
"""The internships site (internships.myjobspotter.com): every internship, co-op and summer student
position from all the job boards the other pages read.

    python3 crawler/make_internships.py            # data/site-internships.json, kw-internships.json,
                                                   # internship-jobs.json and internships/sitemap.xml
    python3 crawler/make_internships.py --alerts   # email new internships to alert subscribers

Sources: data/jobs.json (biotech), data/startup-jobs.json (startups) and data/all-state.json.gz (the
All US jobs crawl, from the all-data branch). Any that is missing is skipped.
"""
import datetime as dt
import gzip
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crawl  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
SITE = "https://internships.myjobspotter.com/"
KEEP_DAYS = int(os.environ.get("INTERN_KEEP_DAYS") or "120")   # every source lists only postings that are open today; internships stay open for months,
                  # so only year-old ones (usually "apply here" pages that never close) are left out

INTERN = re.compile(
    r"\binterns?(hips?)?\b|\bco-?ops?\b|\bsummer (student|associate|analyst|scholar|program|research|intern)|"
    r"\bapprentice(ship)?s?\b|\btraineeships?\b|\bexterns?(hips?)?\b|\bstudent (worker|researcher|assistant|employee|trainee)|"
    r"\bgraduate (student|intern)|\bundergraduate\b|\bwork[- ]study\b|\bpraktik", re.I | re.A)
NOT_INTERN = re.compile(r"\binternal\b|\binternational\b|\binternist\b|\binternal medicine\b|"
                        r"\b(manager|director|coordinator|head|lead|recruiter|supervisor) of (the )?(intern|co-?op|student)|"
                        r"\b(intern|co-?op|student|campus|university)(ship)? (program )?(manager|coordinator|recruiter|director|lead)\b", re.I | re.A)


SENIOR = re.compile(r"\b(senior|sr\.?|manager|director|principal|staff|lead|head|vice president|vp)\b", re.I)


def is_internship(j):
    t = re.sub(r"\binternal( medicine)?\b|\binternational\b|\binternist\b", " ", j.get("title") or "", flags=re.I)
    if NOT_INTERN.search(t) or re.search(r"\bpost-?doc", t, re.I):
        return False
    if SENIOR.search(t) and re.search(r"\bprogram\b|recruit|university relations|early career", t, re.I) \
            and not re.search(r"\b(intern|co-?op|apprentice)\b(?!\s*(program|recruit|coordinator|manager))|\(internship\)", t, re.I):
        return False   # staff who run an internship program
    if INTERN.search(t):
        return True
    # the board calls it an internship but the title reads like an ordinary job: leave it out
    return j.get("et") == "intern" and not SENIOR.search(t)


def kind(t):
    """Internship, co-op, apprenticeship, graduate/PhD research or part-time student job (the page's "Job type")."""
    t = t or ""
    if re.search(r"\bapprentice", t, re.I):
        return "apprentice"
    if re.search(r"\bco-?ops?\b", t, re.I):
        return "coop"
    if re.search(r"\bph\.?d\b|doctoral|graduate (student|research|intern)|\b(ms|master'?s) (student|intern)|"
                 r"\bgraduate\b.*\bresearch|research (assistant|fellow)ship|student researcher", t, re.I):
        return "grad"
    if re.search(r"work[- ]study|student (worker|assistant|employee)|part[- ]time", t, re.I) and not re.search(r"\bintern", t, re.I):
        return "part"
    return "intern"


SEASON = re.compile(r"\b(summer|fall|autumn|spring|winter)\b[\s,-]*'?(20\d\d|\d\d)\b|\b(20\d\d)\s+(summer|fall|autumn|spring|winter)\b", re.I)


def season(t):
    m = SEASON.search(t or "")
    if not m:
        return ""
    s, y = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
    y = y if len(y) == 4 else "20" + y
    return f"{s.title().replace('Autumn', 'Fall')} {y}"


def _load(path, gz=False):
    p = os.path.join(DATA, path)
    if not os.path.exists(p):
        print(f"internships: {path} not found, skipped")
        return None
    with (gzip.open(p, "rt", encoding="utf-8") if gz else open(p, encoding="utf-8")) as f:
        return json.load(f)


def gather():
    """{company: [jobs]} of internships, newest sources first, each job once (by web address)."""
    out, seen, sizes = {}, {}, {}
    srcs = []
    main = _load("jobs.json")
    if main:
        srcs.append(("biotech", {n: c["jobs"] for n, c in main["companies"].items()}))
        for c in _load("companies.json") or []:
            sizes[c["name"]] = c.get("size", "small")
    st = _load("startup-jobs.json")
    if st:
        srcs.append(("startups", {n: c["jobs"] for n, c in st["companies"].items()}))
    al = _load("all-state.json.gz", gz=True)
    if al:
        srcs.append(("all", al.get("companies", {})))
    cut = (dt.date.today() - dt.timedelta(days=KEEP_DAYS)).isoformat()
    for src, cos in srcs:
        n0 = sum(map(len, out.values()))
        for name, jobs in cos.items():
            for j in jobs:
                if j.get("old") or not is_internship(j):
                    continue
                if min(j.get("posted") or "9999", j.get("first_seen") or "9999") < cut:
                    continue
                key = j.get("url") or (name + "|" + (j.get("title") or "") + "|" + (j.get("location") or ""))
                if key in seen:   # the same posting from two sources: keep the earliest first-seen date
                    k = seen[key]
                    if (j.get("first_seen") or "9999") < (k.get("first_seen") or "9999"):
                        k["first_seen"] = j["first_seen"]
                    continue
                j = {k: v for k, v in j.items() if k not in ("_d", "r", "old")}
                j["et"] = kind(j.get("title"))
                if season(j.get("title")):
                    j["season"] = season(j.get("title"))
                seen[key] = j
                out.setdefault(name, []).append(j)
        print(f"internships from {src}: {sum(map(len, out.values())) - n0:,}")
    return out, sizes


def build():
    cos, sizes = gather()
    today = dt.date.today().isoformat()
    total = sum(map(len, cos.values()))
    prev = _load("internship-jobs.json") or {}
    first_run = prev.get("first_run") or today
    # first-seen dates on this site: a posting already listed here keeps its date
    old = {j.get("url"): j.get("first_seen") for c in prev.get("companies", {}).values() for j in c}
    for jobs in cos.values():
        for j in jobs:
            if j.get("url") in old and old[j["url"]]:
                j["first_seen"] = min(old[j["url"]], j.get("first_seen") or old[j["url"]])
    json.dump({"generated": today, "first_run": first_run, "companies": cos},
              open(os.path.join(DATA, "internship-jobs.json"), "w"), separators=(",", ":"), ensure_ascii=False)
    import curation   # duplicate postings shown once with a count; spelling; employers left out
    cleaned, _ = curation.clean_companies({n: {"jobs": j} for n, j in cos.items()}, "internships")
    cos = {n: c["jobs"] for n, c in cleaned.items()}
    import geo
    for jobs in cos.values():
        geo.place_jobs(jobs)
    meta = [{"name": n, "size": sizes.get(n, "small"), "careers": "", "ats": ""} for n in cos]
    slim = {n: crawl._compact(jobs) for n, jobs in cos.items()}
    json.dump(crawl.nan_safe({"generated": today, "first_run": first_run, "pre": 1, "meta": meta, "companies": slim,
                              "changes": []}),
              open(os.path.join(DATA, "site-internships.json"), "w"), separators=(",", ":"), ensure_ascii=False)
    import keywords
    keywords.write(os.path.join(DATA, "kw-internships.json"), {n: {"jobs": j} for n, j in cos.items()}, today)
    os.makedirs(os.path.join(ROOT, "internships"), exist_ok=True)
    open(os.path.join(ROOT, "internships", "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"<url><loc>{SITE}</loc><lastmod>{today}</lastmod><changefreq>daily</changefreq></url>\n</urlset>\n")
    print(f"internships: {total:,} at {len(cos):,} employers -> data/site-internships.json")


def alerts():
    """New internships to everyone with an internship alert (Brevo list BREVO_INTERN_ALERT_LIST)."""
    import alerts as al
    import publish
    data = _load("internship-jobs.json")
    lst = (os.environ.get("BREVO_INTERN_ALERT_LIST") or "").strip()
    if not data or not lst:
        print("internship alerts: skipped (no data or no BREVO_INTERN_ALERT_LIST)")
        return
    today = dt.date.fromisoformat(data["generated"])

    def collect(days=None):
        cut = (today - dt.timedelta(days=days or 1)).isoformat()
        sel = {}
        for n, jobs in data["companies"].items():
            new = [j for j in jobs if (j.get("first_seen") or "") > cut and j.get("first_seen") != data["first_run"]]
            if new:
                sel[n] = new
        import curation
        return data["generated"], curation.for_email(sel, data["companies"])

    os.environ["BREVO_ALERT_LIST"] = lst
    os.environ["ALERT_ATTR"] = "INTERN_ALERT"
    due = {f: publish.PERIOD[f][0] for f in publish.due_today(today)}
    meta = {n: {"size": "small"} for n in data["companies"]}
    import page_fields

    def matches(f, j, co, size):   # this page's field numbers are the all-fields list's
        if f["fields"] and not set(f["fields"]) & set(page_fields.fields(j.get("title"), j.get("department"), "startups")):
            return False
        return al.matches(dict(f, fields=set()), j, co, size)
    al.send_alerts(due, collect, publish.only_here, al.parse, matches, al.describe, meta, SITE,
                   "My Job Spotter Internships", "INTERN_ALERT")


if __name__ == "__main__":
    try:
        alerts() if "--alerts" in sys.argv else build()
    except Exception as e:   # the internships site must never stop the main site
        print(f"::warning::internships: {type(e).__name__}: {e}")
