#!/usr/bin/env python3
"""The All US jobs page (/all/): every opening in the US on every job board the crawler can read,
from data/allcos.json (built by startups.py). Far too many jobs for one file, so the page loads one
file per state.

The "All US jobs" workflow runs this in two steps:

    # 1. several crawl jobs at once, each reading one slice of the employers
    python3 crawler/alljobs.py crawl --shard 3 --of 12 --out part-3.json.gz
    # 2. merge the slices, keep each job's "first seen" date, write the page's files
    python3 crawler/alljobs.py build --parts parts/ --state state.json.gz --site out/site --state-out out/state.json.gz

The state (every job with the date it was first seen) is kept on the repository's "all-data" branch,
which is replaced every day, so the main branch's history doesn't grow by hundreds of megabytes a day.
If one crawl slice fails, its employers keep yesterday's jobs.
"""
import argparse
import datetime
import glob
import gzip
import json
import os
import re
import sys
import zlib
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("WD_DETAILS_MAX", "60")   # opening multi-site Workday jobs: a few per employer per day
import crawl  # noqa: E402
import keywords  # noqa: E402
import discover as d  # noqa: E402
import geo  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")
TODAY = datetime.date.today().isoformat()
# GitHub Pages allows a 1 GB site. If the (compressed) state files would pass this, the oldest postings
# are left out until they fit: first those first seen more than 180 days ago, then 120, 90, 60.
MAX_SITE_MB = float(os.environ.get("ALLJOBS_MAX_MB") or "760")   # leaves room for the job pages and the rest of the site
MAX_AGE_DAYS = int(os.environ.get("ALLJOBS_MAX_DAYS") or "31")   # only jobs posted (or first seen) in the past month
_REMOTE = re.compile(r"\bremote\b|work from home|\bwfh\b|anywhere in the u", re.I)
# Two-letter state codes. Ones that are also English words ("US OR Canada", "Remote IN …") count only
# at the end of a place: before a comma, a ZIP code, a bracket or the end of the text.
_WORDY = {"OR", "IN", "ME", "OK", "HI", "DE", "AS"}
_ST_ABBR = re.compile(r"(?<![A-Za-z])(" + "|".join(k for k in geo.ST if k not in ("US",) and k not in _WORDY) + r")(?![A-Za-z])"
                      r"|(?<![A-Za-z])(" + "|".join(k for k in geo.ST if k in _WORDY) + r")(?=\s*(?:$|[,;)/|]|\d{5}))")
_ST_NAME = re.compile(r"\b(" + "|".join(v for v in geo.ST.values()) + r")\b", re.I)
_NAME_TO = {v.lower(): k for k, v in geo.ST.items()}


def slice_of(ats, n):
    return zlib.crc32(d.board_key(ats).encode()) % n


def read_json(path):
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "rt", encoding="utf-8") as f:
        return json.load(f)


def write_json(path, obj):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "wt", encoding="utf-8") as f:
        json.dump(obj, f, separators=(",", ":"), ensure_ascii=False)


# ---------- 1. crawl one slice ----------

def load_cos():
    """data/allcos.json (rebuilt monthly by startups.py) plus data/allcos-extra.json: employers found in the
    public internship and new-grad lists, read from their own job boards like every other employer."""
    cos = read_json(os.path.join(DATA, "allcos.json")) or []
    extra = os.path.join(DATA, "allcos-extra.json")
    if os.path.exists(extra):
        names = {c["name"].lower() for c in cos}
        for c in read_json(extra) or []:
            if c["name"].lower() not in names:   # a company already listed keeps its board
                names.add(c["name"].lower())
                cos.append(c)
    # employers read only for their internships (data/allcos-interns.json: boards from public lists of
    # employer job boards); their other jobs are not kept and they are not listed on the All US jobs page
    interns = os.path.join(DATA, "allcos-interns.json")
    if os.path.exists(interns):
        names = {c["name"].lower() for c in cos}
        for c in read_json(interns) or []:
            if c["name"].lower() not in names:
                names.add(c["name"].lower())
                cos.append(dict(c, intern_only=True))
    return cos


def crawl_slice(shard, of, out, workers):
    crawl.SEARCH_ALLOWED = set()   # no LinkedIn/Indeed searches here
    cos = [c for c in load_cos() if slice_of(c["ats"], of) == shard]
    only = {c["name"] for c in cos if c.get("intern_only")}
    import make_internships
    import tech
    print(f"slice {shard} of {of}: {len(cos)} employers ({len(only)} read for internships only)")
    res, errors, failed = {}, 0, []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for i, (name, jobs, err) in enumerate(ex.map(crawl.crawl_company, cos), 1):
            if err:
                errors += 1
                failed.append(name)
            elif jobs:
                if name in only:   # read for the internships and tech sites: keep those jobs only
                    jobs = [j for j in jobs if make_internships.is_internship(j) or tech.is_tech(j)]
                for j in jobs:   # requirements (degree, years, visa, clearance) from the description, when read
                    if j.get("_d"):
                        j.update(keywords.requirements(j.pop("_d")))
                res[name] = [{k: j[k] for k in ("title", "location", "department", "url", "posted", "pay", "payn", "wp", "et",
                                                 "deg", "vs", "clr", "yx") if j.get(k) or (k == "yx" and j.get(k) == 0)}
                             for j in jobs if j.get("title")]
            if i % 500 == 0:
                print(f"  {i} employers read, {sum(len(v) for v in res.values()):,} US jobs", flush=True)
    print(f"slice {shard}: {len(res)} employers hiring, {sum(len(v) for v in res.values()):,} US jobs, {errors} boards unreadable")
    write_json(out, {"shard": shard, "of": of, "date": TODAY, "companies": res, "failed": failed})


# ---------- 2. build the page's files ----------

def regions(j, recs):
    """State codes for a job, plus "remote"; "US" when it names no state."""
    loc = j.get("location") or ""
    st = {r[4] for r in recs if r[4] in geo.ST}
    st |= {a or b for a, b in _ST_ABBR.findall(loc)}
    st |= {_NAME_TO[m.lower()] for m in _ST_NAME.findall(loc) if m.lower() in _NAME_TO}
    out = sorted(st)
    if _REMOTE.search(loc):
        out.append("remote")
    return out or ["US"]


STALE = set()   # employers whose board was not read today (they keep yesterday's jobs): "not verified"


def build(parts_dir, state_in, site_dir, state_out, tech_dir="", tech_extra=None):
    allcos = load_cos()
    by_name = {c["name"]: c for c in allcos}
    parts = [read_json(p) for p in sorted(glob.glob(os.path.join(parts_dir, "**", "*.json.gz"), recursive=True))]
    of = parts[0]["of"] if parts else 12
    got = {p["shard"] for p in parts}
    prev = read_json(state_in) if state_in and os.path.exists(state_in) else {}
    prev_jobs = prev.get("companies", {})
    first_run = prev.get("first_run") or TODAY
    now, failed = {}, set()
    for p in parts:
        now.update(p["companies"])
        failed.update(p.get("failed", []))
    # a slice that failed today: its employers keep yesterday's jobs
    kept = 0
    for name, jobs in prev_jobs.items():
        c = by_name.get(name)
        # also an employer whose board couldn't be read today (rather than vanishing and coming back "new")
        if c and name not in now and (slice_of(c["ats"], of) not in got or name in failed):
            now[name] = jobs
            kept += 1
            STALE.add(name)
    if len(got) < of or failed:
        print(f"{of - len(got)} crawl slices missing, {len(failed)} boards unreadable; {kept} employers keep yesterday's jobs")

    # first-seen dates
    added = removed = 0
    for name, jobs in now.items():
        old = {j.get("url") or j["title"]: j.get("first_seen") for j in prev_jobs.get(name, [])}
        newboard = bool(prev_jobs) and name not in prev_jobs   # a board read for the first time: not news
        for j in jobs:
            fs = old.get(j.get("url") or j["title"])
            j["first_seen"] = fs or ((j.get("posted") or "")[:10] or first_run if newboard else TODAY)
            added += fs is None and bool(prev_jobs)
        removed += len(set(old) - {j.get("url") or j["title"] for j in jobs})
    changes = ([{"date": TODAY, "added": added, "removed": removed}] if prev_jobs else []) + \
        [c for c in prev.get("changes", []) if c.get("date") != TODAY]
    write_json(state_out, {"first_run": first_run, "changes": changes[:60], "companies": now})

    size = 0.0
    for age in [MAX_AGE_DAYS] + [d for d in (21, 14, 7) if d < MAX_AGE_DAYS]:
        if age != MAX_AGE_DAYS:
            print(f"site files are {size:.0f} MB, over {MAX_SITE_MB:.0f} MB: keeping only jobs from the past {age} days")
        kept = {n: v for n, v in _newer_than(now, age).items() if not by_name.get(n, {}).get("intern_only")}
        print(f"jobs from the past {age} days: {sum(map(len, kept.values())):,} of {sum(map(len, now.values())):,}")
        size = write_site_files(kept, by_name, allcos, first_run, changes, site_dir)
        if size <= MAX_SITE_MB:
            break
    print(f"site files: {size:.1f} MB compressed (limit {MAX_SITE_MB:.0f} MB)")
    if tech_dir:   # it.myjobspotter.com: computer science, software, data, AI, security and IT jobs
        import tech
        both = dict(now)
        for f in (tech_extra or []):   # the startups and biotech crawls' jobs too
            try:
                ex = read_json(f) or {}
            except Exception as e:
                print(f"tech site: {f} unreadable ({e})")
                continue
            for n, c in (ex.get("companies") or {}).items():
                js = [j for j in (c.get("jobs") if isinstance(c, dict) else c) or [] if not j.get("old")]
                if n not in both and js:
                    both[n] = js
                    STALE.add(n)   # read by another crawl: not verified by this one
        tk = {}
        for n, jobs in _newer_than(both, MAX_AGE_DAYS).items():
            t = [j for j in jobs if tech.is_tech(j)]
            if t:
                tk[n] = t
        print("tech site:", end=" ")
        mb = write_site_files(tk, by_name, allcos, first_run, [], tech_dir)
        print(f"tech site files: {mb:.1f} MB compressed")


def _newer_than(now, days):
    cut = (datetime.date.fromisoformat(TODAY) - datetime.timedelta(days=days)).isoformat()
    out = {}
    for name, jobs in now.items():
        # the posting date when the job board gives one, otherwise the day we first saw it
        keep = [j for j in jobs if min(j.get("posted") or "9999", j.get("first_seen") or TODAY) >= cut]
        if keep:
            out[name] = keep
    return out


def write_site_files(now, by_name, allcos, first_run, changes, site_dir):
    """One compressed file per state, plus the index. Returns their total size in MB."""
    added = (changes[0]["added"] if changes and changes[0].get("date") == TODAY else 0)
    shards, bbox, counts = {}, {}, {}
    import curation   # duplicate postings shown once with a count; spelling; one name per employer
    cleaned, _ = curation.clean_companies({n: {"jobs": js} for n, js in now.items()}, "all")
    now = {n: c["jobs"] for n, c in cleaned.items()}
    for name, jobs in now.items():
        geo.place_jobs(jobs)
        prefer = {}
        for j in jobs:
            for r in geo._records(j.get("location")):
                prefer[r[4]] = prefer.get(r[4], 0) + 1
        prefer = sorted(prefer, key=lambda s: -prefer[s])
        for j in jobs:
            regs = regions(j, geo._records(j.get("location"), None, prefer))
            j["r"] = regs
            for st in regs:
                shards.setdefault(st, {}).setdefault(name, []).append(j)
                counts[st] = counts.get(st, 0) + 1
                for lat, lon in j.get("geo") or []:
                    b = bbox.setdefault(st, [lat, lon, lat, lon])
                    b[0], b[1], b[2], b[3] = min(b[0], lat), min(b[1], lon), max(b[2], lat), max(b[3], lon)
    os.makedirs(site_dir, exist_ok=True)
    for f in glob.glob(os.path.join(site_dir, "*.json*")):
        os.remove(f)
    for st, cos in shards.items():
        meta = []
        for name in cos:
            c = by_name.get(name, {})
            ats = c.get("ats") or {}
            meta.append({"name": name, "size": "small", "ats": ats.get("platform", ""),
                         "careers": d.careers_url(ats) if ats.get("platform") else ""})
        comp = {}
        for name, jobs in cos.items():
            k = crawl._compact(jobs)
            for kj, j in zip(k["jobs"], jobs):
                kj["r"] = j["r"]
            if name in STALE:
                k["nv"] = 1
            comp[name] = k
        write_json(os.path.join(site_dir, f"{st}.json.gz"),
                   {"generated": TODAY, "first_run": first_run, "vf": 1, "meta": meta, "companies": comp})
    total = sum(len(v) for v in now.values())
    write_json(os.path.join(site_dir, "index.json.gz"), {
        "generated": TODAY, "first_run": first_run, "vf": 1, "jobs": total, "hiring": len(now), "tracked": len(allcos),
        "counts": counts, "bbox": {k: [round(x, 2) for x in v] for k, v in bbox.items()}, "changes": changes[:30]})
    print(f"{total:,} US jobs at {len(now):,} employers ({len(allcos):,} tracked); {len(shards)} state files; "
          f"{added:,} new today")
    return sum(os.path.getsize(f) for f in glob.glob(os.path.join(site_dir, "*.json.gz"))) / 1e6


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("crawl")
    c.add_argument("--shard", type=int, required=True)
    c.add_argument("--of", type=int, required=True)
    c.add_argument("--out", required=True)
    c.add_argument("--workers", type=int, default=48)
    b = sub.add_parser("build")
    b.add_argument("--parts", required=True)
    b.add_argument("--state", default="")
    b.add_argument("--site", required=True)
    b.add_argument("--state-out", required=True)
    b.add_argument("--tech-site", default="")
    b.add_argument("--tech-extra", nargs="*", default=[])
    a = ap.parse_args()
    if a.cmd == "crawl":
        crawl_slice(a.shard, a.of, a.out, a.workers)
    else:
        build(a.parts, a.state, a.site, a.state_out, a.tech_site, a.tech_extra)


if __name__ == "__main__":
    main()
