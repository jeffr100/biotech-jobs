#!/usr/bin/env python3
"""Build data/startups.json: US startups and small companies, in every field, whose job boards the
crawler can read. The /startups/ page shows their jobs (crawl.py --list startups).

Where the companies come from:
1. Common Crawl's open web index: every public board it has seen on Greenhouse, Lever, Ashby,
   Workable, BambooHR, Recruitee, Breezy, Rippling and Gem, in its two latest crawls. Boards found
   before are remembered in data/boards/<system>.txt and checked again each month.
2. Y Combinator's public company directory (the open yc-oss copy): every active company. Its website
   is read for a job-board link, and its YC name is tried on the job-board systems.
3. crawler/startup_candidates.txt: any you add by hand (Name|website).

A company is kept if it has at least one job in the US and is small: at most STARTUP_MAX_JOBS open
jobs in all (default 100), not a large company on the biotech list, and (for YC companies) at most
STARTUP_MAX_TEAM people.

The "Find startups" workflow runs one job per job-board system at the same time (each reads that
system's part of the index and checks its boards), then a final job merges them:

    python3 crawler/startups.py --boards lever --out found/lever.json    # one system
    python3 crawler/startups.py --merge found/                           # + YC + your list -> startups.json
    python3 crawler/startups.py --index                                  # everything in one go (slow)
"""
import argparse
import datetime
import glob
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crawl  # noqa: E402
import discover as d  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")
MAX_JOBS = int(os.environ.get("STARTUP_MAX_JOBS") or "100")
MAX_TEAM = int(os.environ.get("STARTUP_MAX_TEAM") or "1000")
YC_URL = "https://yc-oss.github.io/api/companies/all.json"
GUESS = ["ashby", "greenhouse", "lever", "workable", "rippling", "gem"]
SYSTEMS = list(dict.fromkeys(p for p, _, _ in d.INDEX_PATTERNS))


def small(us, total):
    return us >= 1 and total <= MAX_JOBS


def _board_names_match(ats, name):
    """A guessed board belongs to this company only if the board's own name says so (where known)."""
    own = d.board_name(ats, "") if ats["platform"] in ("greenhouse", "workable") else ""
    return not own or d.norm(own) == d.norm(name) or d.norm(name) in d.norm(own)


NAMED_MINUTES = float(os.environ.get("STARTUP_NAMED_MINUTES") or "150")   # time budget for named companies
_T0 = time.time()


def probe(c):
    """(ats, us, total) for a named company's job board, None if none, or "skip" when out of time.
    Cheapest first: the company's own names on the job-board systems, then a quick look at its website."""
    if time.time() - _T0 > NAMED_MINUTES * 60:
        return "skip"
    for s in dict.fromkeys([c.get("slug") or ""] + d.slugs(c["name"], c.get("website") or "")[:2]):
        if len(s) < 3:
            continue
        for p in GUESS:
            r = d.board(p, slug=s)
            if r and r[1] and _board_names_match(r[0], c["name"]):
                return r[0], r[1], r[3]
    for ats, us, bio, total in d.scan_site(c.get("careers") or c.get("website") or "", quick=True):
        if us:
            return ats, us, total
    return None


def yc_companies():
    data = d._json(YC_URL) or []
    out = []
    for x in data:
        if (x.get("status") or "Active") != "Active":
            continue
        team = x.get("team_size") or 0
        if team and team > MAX_TEAM:
            continue
        out.append({"name": (x.get("name") or "").strip(), "website": x.get("website") or "", "slug": x.get("slug") or "",
                    "yc": x.get("batch") or "", "origin": "ycombinator"})
    print(f"Y Combinator: {len(out)} active companies (of {len(data)} listed)")
    return [c for c in out if c["name"]]


# ---------- one job-board system ----------

def _cache_path(system):
    return os.path.join(DATA, "boards", f"{system}.txt")


def check_board(system, slug):
    """(ats, US openings, total openings) for one board, or None."""
    if system == "workday":
        host, _, site = slug.partition("/")
        r = d.workday_counts(host, site) if site else None
    elif system == "smartrecruiters":
        r = d.try_smartrecruiters(slug)
    else:
        r = d.board(system, slug=slug)
    return (r[0], r[1], r[3]) if r and r[1] else None


def boards_for(system, crawls, minutes, workers, limit=0):
    """Every employer with US openings on one job-board system: [{"ats", "us", "total", "name"}].
    (The startups list keeps the small ones; the all-jobs list keeps them all.)"""
    t0 = time.time()
    slugs = {s for p, s in d.index_slugs(system, crawls=crawls, minutes=minutes)}
    cache = _cache_path(system)
    known = set(open(cache).read().split()) if os.path.exists(cache) else set()
    print(f"{system}: {len(slugs)} boards in the web index, {len(slugs - known)} not seen before; {len(known)} remembered")
    allslugs = sorted(slugs | known)
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    open(cache, "w").write("\n".join(allslugs) + "\n")
    if limit:
        allslugs = allslugs[:limit]

    hits = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for i, r in enumerate(ex.map(lambda sl: check_board(system, sl), allslugs), 1):
            if r:
                hits.append(r)
            if i % 2000 == 0:
                print(f"  {i} of {len(allslugs)} boards checked, {len(hits)} US employers", flush=True)
    with ThreadPoolExecutor(max_workers=workers) as ex:
        names = list(ex.map(lambda r: d.board_name(r[0], r[0].get("slug") or r[0].get("tenant", "")), hits))
    print(f"{system}: {len(hits)} employers with US openings, {sum(1 for r in hits if small(r[1], r[2]))} of them small "
          f"({sum(r[1] for r in hits):,} US openings; {round((time.time() - t0) / 60)} minutes)")
    return [{"ats": r[0], "us": r[1], "total": r[2], "name": n} for r, n in zip(hits, names)]


# ---------- merge everything into data/startups.json ----------

def merge(found, workers, limit=0, dry_run=False):
    path = os.path.join(DATA, "startups.json")
    old = json.load(open(path)) if os.path.exists(path) else []
    biotech = json.load(open(os.path.join(DATA, "companies.json")))
    large = {d.norm(c["name"]) for c in biotech if c.get("size") == "large"}
    taken_names = {d.norm(c["name"]) for c in biotech}   # already on the biotech list (its small ones show up anyway)
    taken_boards = {d.board_key(c["ats"]) for c in biotech if c.get("ats")}
    have = {d.board_key(c["ats"]): c for c in old if c.get("ats")}
    names = {d.norm(c["name"]) for c in old}
    added = []

    def keep(name, ats, us, total, extra):
        k, n = d.board_key(ats), d.norm(name)
        if not small(us, total) or n in large or n in taken_names or k in taken_boards or k in have or n in names:
            return False
        c = {"name": name, "careers": d.careers_url(ats), "ats": ats, "size": "small", **extra}
        have[k] = c
        names.add(n)
        added.append(c)
        return True

    # named companies first, so they keep their YC label
    named = yc_companies() + [dict(c, origin="list") for c in d.read_candidates(os.path.join(HERE, "startup_candidates.txt"))]
    named = [c for c in named if d.norm(c["name"]) not in names and d.norm(c["name"]) not in taken_names]
    # companies checked recently with no board found aren't checked again for 45 days
    miss_path = os.path.join(DATA, "boards", "named-not-found.json")
    missed = json.load(open(miss_path)) if os.path.exists(miss_path) else {}
    today = datetime.date.today()
    recent = {k for k, v in missed.items() if (today - datetime.date.fromisoformat(v)).days < 45}
    named = [c for c in named if d.norm(c["name"]) not in recent]
    if limit:
        named = named[:limit]
    print(f"looking for the job boards of {len(named)} named companies ({len(recent)} checked recently without one)")
    skipped = 0
    with ThreadPoolExecutor(max_workers=max(workers, 64)) as ex:
        for c, r in zip(named, ex.map(probe, named)):
            if r == "skip":
                skipped += 1
            elif r:
                keep(c["name"], r[0], r[1], r[2], {k: c[k] for k in ("website", "yc", "origin") if c.get(k)})
            else:
                missed[d.norm(c["name"])] = today.isoformat()
    if skipped:
        print(f"time budget reached: {skipped} named companies left for next month")
    if not dry_run:
        os.makedirs(os.path.dirname(miss_path), exist_ok=True)
        json.dump(missed, open(miss_path, "w"), indent=0)
    by_origin = len(added)
    for f in found:
        keep(f["name"], f["ats"], f["us"], f["total"], {"origin": "commoncrawl"})
    print(f"{by_origin} added from Y Combinator and your list, {len(added) - by_origin} from the web index")
    write_all_list(found, biotech, list(have.values()), dry_run)
    out = sorted(have.values(), key=lambda c: c["name"].lower())
    print(f"{len(added)} companies added; {len(out)} on the startups list")
    if not dry_run:
        json.dump(out, open(path, "w"), indent=0, ensure_ascii=False)
    json.dump({"added": [{"name": c["name"], "board": c["ats"]} for c in added]},
              open(os.path.join(DATA, "startups-report.json"), "w"), indent=0, ensure_ascii=False)


def write_all_list(found, biotech, startups, dry_run=False):
    """data/allcos.json: every employer with US openings on a readable job board, any size, for the
    All US jobs page (crawled by alljobs.py). One short line per company."""
    seen, names, out = set(), set(), []
    for src in (biotech, startups, found):
        for c in src:
            ats = c.get("ats")
            if not ats or ats.get("platform") not in crawl.ADAPTERS or (src is found and not c.get("us")):
                continue
            k = d.board_key(ats)
            if k in seen:
                continue
            seen.add(k)
            name = c["name"].strip() or ats.get("slug") or ats.get("tenant")
            if d.norm(name) in names:   # two employers with one name: keep both apart
                name = f"{name} ({ats.get('slug') or ats.get('tenant')})"
            names.add(d.norm(name))
            out.append({"name": name, "ats": ats})
    print(f"All US jobs list: {len(out)} employers")
    if not dry_run:
        with open(os.path.join(DATA, "allcos.json"), "w") as f:
            f.write("[\n" + ",\n".join(json.dumps(c, ensure_ascii=False, separators=(",", ":")) for c in out) + "\n]\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--boards", choices=SYSTEMS, help="find small US employers on one job-board system")
    ap.add_argument("--out", help="with --boards: where to write what was found")
    ap.add_argument("--merge", metavar="DIR", help="merge the --boards results in DIR into data/startups.json")
    ap.add_argument("--index", action="store_true", help="read every system here, then merge (slow)")
    ap.add_argument("--crawls", type=int, default=2, help="how many of Common Crawl's latest crawls to read")
    ap.add_argument("--minutes", type=int, default=200, help="time limit for reading the index, per system")
    ap.add_argument("--workers", type=int, default=32)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.boards:
        found = boards_for(a.boards, a.crawls, a.minutes, a.workers, a.limit)
        json.dump(found, open(a.out or f"found-{a.boards}.json", "w"), ensure_ascii=False)
        return
    found = []
    if a.merge:
        for f in sorted(glob.glob(os.path.join(a.merge, "**", "*.json"), recursive=True)):
            found += json.load(open(f))
        print(f"{len(found)} employers with US openings from {len(glob.glob(os.path.join(a.merge, '**', '*.json'), recursive=True))} job-board systems")
    elif a.index:
        for system in SYSTEMS:
            found += boards_for(system, a.crawls, a.minutes, a.workers, a.limit)
    merge(found, a.workers, a.limit, a.dry_run)


if __name__ == "__main__":
    main()
