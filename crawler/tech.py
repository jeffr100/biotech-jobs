"""Tech jobs for it.myjobspotter.com: computer science, software, data, AI, cybersecurity and IT roles.

FIELDS is the page's field filter (name, pattern on the job title); is_tech() decides whether a job belongs
on the site at all.
"""
import re

FIELDS = [
    ["Software engineering",
     r"software|developer|programmer|full.?stack|front.?end|back.?end|web (developer|engineer)|mobile (developer|engineer)|"
     r"\bios\b|android|\.net\b|java\b|python\b|golang|\bgo engineer|react\b|node\.?js|ruby|rails|php\b|c\+\+|scala|kotlin|"
     r"typescript|javascript|engineering manager|staff engineer|principal engineer|member of technical staff|\bswe\b|\bsde\b"],
    ["Data & analytics",
     r"data (engineer|analyst|architect|platform|warehouse|governance|modeler|steward)|analytics engineer|business intelligence|"
     r"\bbi (developer|analyst|engineer)|\betl\b|database (administrator|engineer|developer)|\bdba\b|tableau|power ?bi|"
     r"\bsql (developer|analyst)|data scien"],
    ["AI & machine learning",
     r"machine learning|\bml\b|\bai\b|artificial intelligence|deep learning|\bllm|computer vision|\bnlp\b|natural language|"
     r"applied scientist|research scientist|research engineer|mlops|generative|prompt engineer"],
    ["Cybersecurity",
     r"cyber|security (engineer|analyst|architect|operations|specialist|consultant|manager|researcher|administrator)|"
     r"information security|infosec|\bsoc\b|penetration|pen ?test|red team|blue team|threat|vulnerabilit|incident response|"
     r"\bgrc\b|identity (and|&) access|\biam\b|appsec|application security|cloud security|network security|devsecops|"
     r"\bciso\b|forensic|malware|zero trust|security clearance.*(engineer|analyst)"],
    ["IT support & systems",
     r"\bit (support|specialist|technician|analyst|manager|director|administrator|engineer|operations|project|coordinator|"
     r"consultant|auditor|asset)|information technology|help ?desk|service desk|desktop support|technical support|"
     r"system(s)? administrator|sysadmin|network (engineer|administrator|technician|architect|analyst)|\bnoc\b|"
     r"systems engineer|infrastructure (engineer|analyst|manager)|active directory|microsoft 365|\bo365\b|windows server|"
     r"linux (administrator|engineer)|vmware|citrix|servicenow|\bsap\b|\berp\b|salesforce (developer|administrator|admin)|"
     r"workday (analyst|integration)|epic (analyst|application)|\bcio\b|\bcto\b|telecommunications"],
    ["Cloud, DevOps & SRE",
     r"cloud (engineer|architect|developer|operations|administrator|consultant)|devops|\bsre\b|site reliability|platform engineer|"
     r"kubernetes|\baws\b|azure|\bgcp\b|google cloud|terraform|infrastructure as code|release engineer|build engineer|"
     r"production engineer|observability"],
    ["QA & testing", r"\bqa\b|quality assurance (engineer|analyst|tester)|test (engineer|automation|analyst)|\bsdet\b|tester|automation engineer"],
    ["Product, design & UX",
     r"product (manager|owner|designer|management|lead)|\bux\b|\bui\b|user experience|user interface|interaction designer|"
     r"ux research|technical product|scrum master|agile coach"],
    ["Hardware & embedded",
     r"embedded|firmware|fpga|asic|silicon|chip design|verification engineer|hardware engineer|electrical engineer.*(digital|pcb)|"
     r"\bpcb\b|rtl\b|\bsoc design|semiconductor|robotics (software|engineer)"],
    ["Architecture & technical leadership",
     r"solutions? architect|enterprise architect|software architect|technical architect|technical lead|tech lead|"
     r"head of engineering|vp,? (of )?engineering|director,? (of )?(software|engineering|technology)|chief technology"],
    ["Technical program & sales engineering",
     r"technical program manager|\btpm\b|sales engineer|solutions engineer|customer engineer|forward deployed|"
     r"implementation (engineer|consultant|specialist)|integration engineer|technical account manager|developer (advocate|relations)"],
]
_RX = [re.compile(r, re.I) for _, r in FIELDS]
# titles that match a word above but are not computing jobs
_NOT = re.compile(
    r"\b(nurse|nursing|\brn\b|physician|therap(ist|y)|pharmac|dental|veterinar|teacher|driver|cdl|warehouse|"
    r"mechanical engineer|civil engineer|structural engineer|process engineer|manufacturing engineer|chemical engineer|"
    r"field service technician|hvac|plumb|electrician|construction|maintenance technician|security (guard|officer)|"
    r"armed|patrol|loss prevention|custodian|cook|cashier|retail associate|store (manager|associate)|sales associate|"
    r"real estate|insurance agent|recruiter|accountant|bookkeep|paralegal|attorney|counsel\b|caregiver|"
    r"medical assistant|phlebotom|laborer|landscap|housekeep|barista|server\b)", re.I)


def fields_of(title):
    t = title or ""
    if _NOT.search(t):
        return []
    return [i for i, rx in enumerate(_RX) if rx.search(t)]


def is_tech(job):
    return bool(fields_of(job.get("title")))


# ---------------------------------------------------------------- email alerts (python3 crawler/tech.py --alerts)
SITE = "https://it.myjobspotter.com/"
LIST_NAME = "Tech job alerts"


def _load_all():
    """Today's tech jobs: the All US jobs crawl (data/all-state.json.gz) plus the startups and biotech crawls."""
    import gzip
    import json
    import os
    data = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    out, gen, first = {}, "", ""
    for f in ("all-state.json.gz", "startup-jobs.json", "jobs.json"):
        p = os.path.join(data, f)
        if not os.path.exists(p):
            continue
        try:
            d = json.load(gzip.open(p, "rt") if f.endswith(".gz") else open(p))
        except Exception:
            continue
        if f.startswith("all-state"):
            first = d.get("first_run", "")
            gen = max((j.get("first_seen") or "" for js in d["companies"].values() for j in js), default="")
        for n, c in (d.get("companies") or {}).items():
            js = c.get("jobs") if isinstance(c, dict) else c
            t = [j for j in js or [] if not j.get("old") and is_tech(j)]
            if t and n not in out:
                out[n] = t
    return gen, first, out


def alerts():
    import datetime as dt
    import os
    import alerts as al
    import publish
    if not os.environ.get("BREVO_API_KEY"):
        print("tech alerts: skipped (no BREVO_API_KEY)")
        return
    lists = (al._brevo("GET", "/contacts/lists?limit=50&offset=0") or {}).get("lists", [])
    lst = next((l["id"] for l in lists if l.get("name") == LIST_NAME), None)
    if not lst:
        print("tech alerts: no subscribers yet (the list is made at the first sign-up)")
        return
    gen, first, data = _load_all()
    if not gen:
        print("tech alerts: skipped (no All US jobs data)")
        return
    today = dt.date.fromisoformat(gen)

    def collect(days=None):
        cut = (today - dt.timedelta(days=days or 1)).isoformat()
        sel = {}
        for n, jobs in data.items():
            new = [j for j in jobs if (j.get("first_seen") or "") > cut and j.get("first_seen") != first]
            if new:
                sel[n] = new
        import curation
        return gen, curation.for_email(sel, data)

    os.environ["BREVO_ALERT_LIST"] = str(lst)
    os.environ["ALERT_ATTR"] = "IT_ALERT"
    due = {f: publish.PERIOD[f][0] for f in publish.due_today(today)}
    meta = {n: {"size": "small"} for n in data}

    def matches(f, j, co, size):   # field numbers are this site's own (FIELDS above)
        if f["fields"] and not set(f["fields"]) & set(fields_of(j.get("title"))):
            return False
        return al.matches(dict(f, fields=set()), j, co, size)
    al.send_alerts(due, collect, publish.only_here, al.parse, matches, al.describe, meta, SITE,
                   "My Job Spotter Tech", "IT_ALERT")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    if "--alerts" in sys.argv:
        try:
            alerts()
        except Exception as e:   # never stop the main site
            print(f"tech alerts failed: {e}")
