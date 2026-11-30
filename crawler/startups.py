#!/usr/bin/env python3
"""Build data/startups.json: thousands of US startups and small companies, in every field, whose job
boards the crawler can read. The /startups/ page shows their jobs (crawl.py --list startups).

Where the companies come from:
1. Y Combinator's public company directory (the open yc-oss copy): every active company that is
   hiring. Its website is read for a job-board link, and its YC name is tried on the job-board systems.
2. Common Crawl's open web index (--index): every public board on Greenhouse, Lever, Ashby, Workable,
   BambooHR, Recruitee and Breezy that it has seen.
3. crawler/startup_candidates.txt: any you add by hand (Name|website).

A company is kept if it has at least one job in the US and is small: at most STARTUP_MAX_JOBS open
jobs in all (default 100), not a large company on the biotech list, and (for YC companies) at most
STARTUP_MAX_TEAM people. Run monthly by the "Find startups" workflow:

    python3 crawler/startups.py                # Y Combinator + your list
    python3 crawler/startups.py --index        # also every board in Common Crawl (an hour or two)
    python3 crawler/startups.py --dry-run      # report only
"""
import argparse
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crawl  # noqa: E402
import discover as d  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")
MAX_JOBS = int(os.environ.get("STARTUP_MAX_JOBS") or "100")
MAX_TEAM = int(os.environ.get("STARTUP_MAX_TEAM") or "1000")
YC_URL = "https://yc-oss.github.io/api/companies/hiring.json"
GUESS = ["ashby", "greenhouse", "lever", "workable"]


def small(us, total):
    return us >= 1 and total <= MAX_JOBS


def _board_names_match(ats, name):
    """A guessed board belongs to this company only if the board's own name says so (where known)."""
    own = d.board_name(ats, "") if ats["platform"] in ("greenhouse", "workable") else ""
    return not own or d.norm(own) == d.norm(name) or d.norm(name) in d.norm(own)


def probe(c):
    """(ats, us, total) for a company's job board, or None."""
    found = d.scan_site(c.get("careers") or c.get("website") or "")
    for ats, us, bio, total in found:
        if us:
            return ats, us, total
    if found:
        return None
    for s in dict.fromkeys([c.get("slug") or ""] + d.slugs(c["name"], c.get("website") or "")):
        if len(s) < 3:
            continue
        for p in GUESS:
            r = d.board(p, slug=s)
            if r and r[1] and _board_names_match(r[0], c["name"]):
                return r[0], r[1], r[3]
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
        out.append({"name": x.get("name", "").strip(), "website": x.get("website") or "", "slug": x.get("slug") or "",
                    "yc": x.get("batch") or "", "origin": "ycombinator"})
    print(f"Y Combinator: {len(out)} active hiring companies (of {len(data)} listed)")
    return [c for c in out if c["name"]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", action="store_true", help="also take every board from Common Crawl's index")
    ap.add_argument("--index-pages", type=int, default=60)
    ap.add_argument("--workers", type=int, default=48)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    path = os.path.join(DATA, "startups.json")
    old = json.load(open(path)) if os.path.exists(path) else []
    biotech = json.load(open(os.path.join(DATA, "companies.json")))
    large = {d.norm(c["name"]) for c in biotech if c.get("size") == "large"}
    taken_names = {d.norm(c["name"]) for c in biotech}   # already on the biotech list (small ones show up anyway)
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

    # 1 and 3: named companies
    named = yc_companies() + [dict(c, origin="list") for c in d.read_candidates(os.path.join(HERE, "startup_candidates.txt"))]
    named = [c for c in named if d.norm(c["name"]) not in names and d.norm(c["name"]) not in taken_names]
    if a.limit:
        named = named[:a.limit]
    print(f"looking for the job boards of {len(named)} named companies")
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for c, r in zip(named, ex.map(probe, named)):
            if r and keep(c["name"], r[0], r[1], r[2], {k: c[k] for k in ("website", "yc", "origin") if c.get(k)}):
                print(f"  + {c['name'][:40]:40s} {r[0]['platform']:15s} {r[1]} US jobs")

    # 2: every board in the web index
    if a.index:
        print("listing job boards from Common Crawl's index ...")
        boards = [b for b in d.index_boards(a.index_pages)
                  if d.board_key({"platform": b[0], "slug": b[1]}) not in have
                  and d.board_key({"platform": b[0], "slug": b[1]}) not in taken_boards]
        if a.limit:
            boards = boards[:a.limit]
        print(f"checking {len(boards)} boards")

        def check(b):
            r = d.board(b[0], slug=b[1])
            return r if r and small(r[1], r[3]) else None
        hits = []
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            for i, r in enumerate(ex.map(check, boards)):
                if r:
                    hits.append(r)
                if i and i % 2000 == 0:
                    print(f"  ... {i} boards checked, {len(hits)} small US employers so far", flush=True)
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            named_hits = list(ex.map(lambda r: (d.board_name(r[0], r[0]["slug"]), r), hits))
        for name, (ats, us, bio, total) in named_hits:
            keep(name, ats, us, total, {"origin": "commoncrawl"})

    out = sorted(list(have.values()), key=lambda c: c["name"].lower())
    print(f"\n{len(added)} companies added; {len(out)} on the startups list")
    if not a.dry_run:
        json.dump(out, open(path, "w"), indent=0, ensure_ascii=False)
    json.dump({"added": [{"name": c["name"], "board": c["ats"]} for c in added]},
              open(os.path.join(DATA, "startups-report.json"), "w"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()
