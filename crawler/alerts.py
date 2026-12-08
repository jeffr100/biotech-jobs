#!/usr/bin/env python3
"""Personal job alerts: each subscriber gets only the new jobs matching the filters they saved.

On the website, a visitor sets filters (seniority, field, state, search words, company size...) and
clicks "Email me these jobs". The filters are saved on their Brevo contact as the same text the site
keeps after the # in its address (for example  level=senior&field=0&state=CA&q=python ), together
with how often they want emails. Every run, this script reads the alert list from Brevo, finds the
new jobs that match each person's filters, and sends each person one email (skipped when nothing
matches). The matching rules are the same as the website's filters.

Settings (GitHub variables / secrets):
  BREVO_API_KEY, BREVO_SENDER_EMAIL, BREVO_SENDER_NAME   as for the digests
  BREVO_ALERT_LIST     Brevo list that alert sign-ups go into
  ALERT_ATTR           contact attribute holding the filters (default BIO_ALERT); the frequency is
                       in <ALERT_ATTR>_FREQ (daily | weekly | monthly)
  BREVO_SEND=1         actually send (otherwise it only reports what it would send)
  ALERT_MAX            most alert emails per run (default 200; Brevo's free plan sends 300 a day)
"""
import html
import json
import os
import re
import urllib.parse
import urllib.request

SN = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming", "DC": "District of Columbia", "PR": "Puerto Rico"}
CITY = {"boston": "MA", "cambridge": "MA", "waltham": "MA", "lexington": "MA", "watertown": "MA", "woburn": "MA", "bedford": "MA", "andover": "MA", "framingham": "MA", "marlborough": "MA", "somerville": "MA", "san diego": "CA", "san francisco": "CA", "south san francisco": "CA", "redwood city": "CA", "menlo park": "CA", "palo alto": "CA", "foster city": "CA", "hayward": "CA", "emeryville": "CA", "carlsbad": "CA", "irvine": "CA", "los angeles": "CA", "thousand oaks": "CA", "fremont": "CA", "pleasanton": "CA", "san carlos": "CA", "brisbane": "CA", "alameda": "CA", "seattle": "WA", "bothell": "WA", "new york": "NY", "tarrytown": "NY", "sleepy hollow": "NY", "rensselaer": "NY", "renss": "NY", "rochester": "NY", "princeton": "NJ", "rahway": "NJ", "raritan": "NJ", "east hanover": "NJ", "summit": "NJ", "titusville": "NJ", "bridgewater": "NJ", "hopewell": "NJ", "lawrenceville": "NJ", "new brunswick": "NJ", "basking ridge": "NJ", "plainsboro": "NJ", "philadelphia": "PA", "pittsburgh": "PA", "collegeville": "PA", "malvern": "PA", "spring house": "PA", "west point": "PA", "upper gwynedd": "PA", "horsham": "PA", "chicago": "IL", "lake county": "IL", "durham": "NC", "raleigh": "NC", "research triangle park": "NC", "rtp": "NC", "morrisville": "NC", "burlington": "NC", "greenville": "NC", "sanford": "NC", "holly springs": "NC", "houston": "TX", "dallas": "TX", "austin": "TX", "baltimore": "MD", "bethesda": "MD", "gaithersburg": "MD", "rockville": "MD", "frederick": "MD", "salt lake city": "UT", "denver": "CO", "boulder": "CO", "madison": "WI", "indianapolis": "IN", "atlanta": "GA", "nashville": "TN", "minneapolis": "MN", "st. louis": "MO", "saint louis": "MO", "phoenix": "AZ", "tempe": "AZ", "miami": "FL", "tampa": "FL", "orlando": "FL", "portland": "OR", "new haven": "CT", "groton": "CT", "branford": "CT", "wilmington": "DE", "kalamazoo": "MI", "ann arbor": "MI", "juncos": "PR", "richmond": "VA", "charlotte": "NC"}
FIELDS = [(n, re.compile(r, re.I | re.A)) for n, r in [["Bioinformatics & data", "bioinformatic|computational|data scien|machine learning|\\bml\\b|software|engineer.*data|statistic|biostat|\\bai\\b"], ["Research & development", "scientist|research|r&d|discovery|assay develop|biolog|chemist"], ["Clinical lab", "clinical lab|laboratory|\\bclia\\b|molecular pathology|technologist|cytogenet|histotech|phlebotom"], ["Clinical development", "clinical (trial|research|operations|development)|\\bcra\\b|clinical study|medical monitor|pharmacovigil"], ["Genetic counseling", "genetic counsel"], ["Manufacturing & quality", "manufactur|quality|\\bqc\\b|\\bqa\\b|process develop|validation|\\bcmc\\b|bioprocess"], ["Regulatory & medical", "regulatory|medical affairs|medical science liaison|\\bmsl\\b"], ["Sales & field", "sales|account (executive|manager)|field application|commercial|market access|reimbursement"]]]
LEVEL_NAMES = {"intern": "Intern / student", "postdoc": "Postdoc / fellow", "exec": "Director & up",
               "lead": "Principal / manager", "senior": "Senior", "entry": "Entry level", "mid": "Mid-level"}

_I = re.I | re.A   # ASCII word boundaries, like the website
def level(t):
    """Seniority from the job title (same rules as the website)."""
    t = t or ""
    if re.search(r"\b(intern(ship)?|co-?op|student|summer associate|trainee|apprentice)\b", t, _I): return "intern"
    if re.search(r"\b(post-?doc(toral)?|postdoctoral|fellowship)\b", t, _I): return "postdoc"
    if re.search(r"\b(director|head of|vice president|vp|svp|evp|chief|president|general manager)\b", t, _I): return "exec"
    t2 = re.sub(r"\b(account|territory|key account|regional account|area sales|district sales|sales) manager\b", "", t, flags=_I)
    if re.search(r"\b(principal|manager|team lead|group lead|lead|supervisor|staff scientist)\b", t2, _I): return "lead"
    if re.search(r"\b(senior|sr)\b|\bstaff\b", t, _I) or re.search(r"\b(III|IV|V)\b", t, re.A): return "senior"
    if re.search(r"\b(entry|junior|jr|associate|assistant|technician|new grad|graduate|level 1)\b", t, _I) or re.search(r"\bI\b", t, re.A): return "entry"
    return "mid"

_RX1 = re.compile(r"(?:,|\s|-)\s*(" + "|".join(SN) + r")(?:\b|$)", re.A)
_RX2 = re.compile(r"\b(" + "|".join(re.escape(v) for v in SN.values()) + r")\b", _I)
_NM2AB = {v.lower(): k for k, v in SN.items()}
def region(loc):
    """US states (and "remote") a location string mentions (same rules as the website)."""
    loc = loc or ""
    r = set()
    if re.search("remote", loc, _I): r.add("remote")
    r.update(_RX1.findall(loc))
    r.update(_NM2AB[m.lower()] for m in _RX2.findall(loc))
    if not r or r == {"remote"}:
        low = loc.lower()
        for city, st in CITY.items():
            if city in low:
                r.add(st); break
    return r


def parse(saved):
    p = urllib.parse.parse_qs((saved or "").lstrip("#"))
    g = lambda k: (p.get(k) or [""])[0]
    return {"q": parse_q(g("q")), "locs": {x for x in g("state").split(",") if x}, "near": g("near"), "wp": {x for x in g("wp").split(",") if x}, "et": {x for x in g("et").split(",") if x}, "pay": g("pay") == "1", "within": float(g("within")) if g("within").replace(".", "", 1).isdigit() else 25, "remote": g("remote") == "1", "size": g("size"), "only": g("only") == "1",
            "levels": {x for x in g("level").split(",") if x in LEVEL_NAMES},
            "fields": {int(x) for x in g("field").split(",") if x.isdigit() and int(x) < len(FIELDS)}}


UNIT, PER_KM = "mi", 1.609344   # the site's distance unit


def _location_ok(f, j):
    """Same rule as the website: in any chosen state, or within the distance of the chosen place."""
    if not f["locs"] and not f["near"]:
        return True
    if f["locs"] and region(j.get("location") or "") & f["locs"]:
        return True
    if f["near"]:
        import geo
        pt = geo.anchor(f["near"])
        if pt:
            pts = j.get("geo") or geo.coords(j.get("location"), j.get("region"))
            if any(geo.distance(pt, q) / PER_KM <= f["within"] for q in pts):
                return True
        if f["remote"] and "remote" in region(j.get("location") or ""):
            return True
    return False


# Same word matching as the website's search box: "genome" finds genomic and genomics, "biologist"
# finds biology, a part-word ("bioinf") matches the start of a word. (The site also forgives one typo.)
_SUFFIXES = [("ologics", "ologic"), ("ologicals", "olog"), ("ological", "olog"), ("ologists", "olog"), ("ologies", "olog"),
             ("ologist", "olog"), ("ology", "olog"), ("icians", ""), ("ician", ""), ("ically", ""), ("ations", ""),
             ("ation", ""), ("ical", ""), ("ists", ""), ("ings", ""), ("ics", ""), ("ist", ""), ("ing", ""), ("ies", "y"),
             ("ers", ""), ("ic", ""), ("er", ""), ("es", ""), ("ed", ""), ("s", ""), ("e", "")]


def stem(w):
    if len(w) <= 4 or re.search(r"\d", w):
        return w
    for x, r in _SUFFIXES:
        if w.endswith(x) and len(w) - len(x) + len(r) >= 4:
            return w[:-len(x)] + r
    return w


def _words(t):
    return [w for w in re.split(r"[^a-z0-9\u0590-\u05ff+#]+", (t or "").lower()) if w]


def text_match(term, hay):
    ws = _words(term)
    if not ws:
        return term in hay
    roots = " " + " ".join(stem(w) for w in _words(hay)) + " "
    for w in ws:
        s, whole = stem(w), stem(w) != w
        cands = {s} | {s[:-len(e)] for e in ("er", "or", "ist", "ian") if s.endswith(e) and len(s) - len(e) >= 5}
        if not ((w in hay if whole else (" " + w in hay or hay.startswith(w)))
                or any(" " + c + (" " if whole else "") in roots for c in cands)):
            return False
    return True


# Search syntax, the same as the website: all words match (any order); "exact phrase"; a OR b (also a|b);
# -word or -"phrase" leaves jobs out; common abbreviations also find what they stand for.
SYN = {'ml': ['machine learning'], 'ai': ['artificial intelligence'], 'llm': ['large language model'], 'nlp': ['natural language processing'], 'cv': ['computer vision'], 'ds': ['data scientist', 'data science'], 'de': ['data engineer'], 'swe': ['software engineer'], 'sde': ['software development engineer', 'software engineer'], 'sre': ['site reliability'], 'qa': ['quality assurance'], 'qc': ['quality control'], 'ux': ['user experience'], 'ui': ['user interface'], 'pm': ['product manager', 'project manager', 'program manager'], 'tpm': ['technical program manager'], 'bd': ['business development'], 'hr': ['human resources'], 'it': ['information technology'], 'ngs': ['next generation sequencing', 'next gen sequencing', 'sequencing'], 'ra': ['research associate'], 'rs': ['research scientist'], 'cra': ['clinical research associate'], 'crc': ['clinical research coordinator'], 'msl': ['medical science liaison'], 'gc': ['genetic counselor'], 'cls': ['clinical laboratory scientist'], 'mls': ['medical laboratory scientist'], 'mt': ['medical technologist'], 'fas': ['field application scientist'], 'fae': ['field application engineer'], 'cmc': ['chemistry manufacturing and controls'], 'gmp': ['good manufacturing practice'], 'ehs': ['environmental health and safety'], 'rnd': ['research and development'], 'r&d': ['research and development'], 'comp bio': ['computational biology'], 'compbio': ['computational biology'], 'bioinfo': ['bioinformatics'], 'rnaseq': ['rna seq'], 'scrnaseq': ['single cell rna seq'], 'sr': ['senior'], 'jr': ['junior'], 'mgr': ['manager'], 'dir': ['director'], 'vp': ['vice president'], 'eng': ['engineer', 'engineering'], 'dev': ['developer'], 'devops': ['dev ops'], 'fe': ['frontend', 'front end'], 'be': ['backend', 'back end'], 'fullstack': ['full stack'], 'postdoc': ['post doc', 'postdoctoral'], 'nyc': ['new york'], 'sf': ['san francisco'], 'sd': ['san diego'], 'la': ['los angeles'], 'dc': ['washington'], 'rtp': ['research triangle park'], 'tlv': ['tel aviv'], 'wfh': ['remote']}


REV = {}
for _k, _v in SYN.items():
    for _p in _v:
        REV.setdefault(" ".join(_words(_p)), []).append(_k)


def parse_q(s):
    q = {"pos": [], "neg": [], "raw": (s or "").strip()}
    cur, join = None, False
    for m in re.finditer(r'(-?)"([^"]*)"?|(\S+)', (s or "").lower()):
        neg, phrase = bool(m.group(1)), m.group(2) is not None
        t = m.group(2).strip() if phrase else m.group(3)
        if not phrase and t in ("or", "|"):
            join = True
            continue
        if not phrase and len(t) > 1 and t[0] == "-":
            neg, t = True, t[1:]
        if not t:
            continue
        alts = [t] if phrase else [x for x in t.split("|") if x]
        if neg:
            q["neg"] += alts
            join = False
            continue
        if join and cur is not None:
            cur += alts
        else:
            cur = list(alts)
            q["pos"].append(cur)
        join = False
    for n in (3, 2):
        i = 0
        while i + n <= len(q["pos"]):
            g = q["pos"][i:i + n]
            ph = " ".join(c[0] for c in g)
            if all(len(c) == 1 and len(_words(c[0])) == 1 for c in g) and ph in REV:
                q["pos"][i:i + n] = [[ph] + REV[ph]]
            i += 1
    return q


def _phrase_ok(p, hay):
    ws = _words(p)
    if not ws:
        return False
    flat = " " + " ".join(_words(hay)) + " "
    roots = " " + " ".join(stem(w) for w in _words(hay)) + " "
    return (" " + " ".join(ws) + " ") in flat or (" " + " ".join(stem(w) for w in ws) + " ") in roots


def _alt_ok(t, hay):
    if (_phrase_ok(t, hay) if len(_words(t)) > 1 or t in SYN else text_match(t, hay)):   # abbreviations: whole words
        return True
    flat = " " + " ".join(_words(hay)) + " "
    return (any(_phrase_ok(p, hay) for p in SYN.get(t, []))
            or any(" " + k + " " in flat for k in REV.get(" ".join(_words(t)), [])))


def query_match(q, hay):
    return all(any(_alt_ok(a, hay) for a in cl) for cl in q["pos"]) and not any(_alt_ok(a, hay) for a in q["neg"])


def work_arrangement(j):
    """Same guess as the website: the job board's value, else the title and place."""
    if j.get("wp"):
        return j["wp"]
    t = (j.get("title") or "") + " " + (j.get("location") or "")
    if re.search(r"\bhybrid\b", t, re.I):
        return "hybrid"
    if re.search(r"\bremote\b|work from home|\bwfh\b|anywhere in", t, re.I):
        return "remote"
    rest = re.sub(r"united states|usa|\bus\b|israel", "", j.get("location") or "", flags=re.I)
    return "onsite" if re.search(r"[A-Za-z\u0590-\u05ff]{3}", rest) else ""


def employment(j):
    if j.get("et"):
        return j["et"]
    t = j.get("title") or ""
    if re.search(r"\bintern(ship)?\b|\bco-?op\b|summer (student|associate)|\bstudent\b", t, re.I):
        return "intern"
    if re.search(r"part[- ]time", t, re.I):
        return "part"
    if re.search(r"\bcontract(or)?\b|\btemp(orary)?\b|freelance|\bper diem\b|\bprn\b|seasonal|fixed[- ]term", t, re.I):
        return "contract"
    return "full"


def matches(f, j, company, size):
    if f["size"] and size != f["size"]: return False
    if f["levels"] and level(j.get("title") or "") not in f["levels"]: return False
    if f["fields"]:
        text = (j.get("title") or "") + " " + (j.get("department") or "")
        if not any(FIELDS[i][1].search(text) for i in f["fields"]): return False
    if f["q"]["pos"] or f["q"]["neg"]:
        hay = " ".join([j.get("title") or "", company, j.get("location") or "", j.get("department") or ""]).lower()
        if not query_match(f["q"], hay): return False
    if not _location_ok(f, j): return False
    if f["wp"] and work_arrangement(j) not in f["wp"]: return False
    if f["et"] and employment(j) not in f["et"]: return False
    if f["pay"] and not j.get("pay"): return False
    if f["only"]:
        from publish import only_here
        if not only_here(j): return False
    return True


def describe(f):
    parts = [LEVEL_NAMES[k] for k in sorted(f["levels"])] + [FIELDS[i][0] for i in sorted(f["fields"])]
    parts += ["Remote" if x == "remote" else SN.get(x, x) for x in sorted(f["locs"])]
    parts += [{"remote": "remote", "hybrid": "hybrid", "onsite": "on-site"}[x] for x in sorted(f["wp"]) if x in ("remote", "hybrid", "onsite")]
    parts += [{"full": "full-time", "part": "part-time", "contract": "contract", "intern": "internship"}[x] for x in sorted(f["et"]) if x in ("full", "part", "contract", "intern")]
    if f["pay"]: parts.append("pay shown")
    if f["near"]: parts.append(f"within {f['within']:g} {UNIT} of " + ("ZIP " + f["near"] if re.fullmatch(r"\d{5}", f["near"]) else f["near"]))
    if f["q"]["raw"]: parts.append("\u201c" + f["q"]["raw"] + "\u201d")
    if f["size"]: parts.append("large companies" if f["size"] == "large" else "startups and mid-size")
    if f["only"]: parts.append("not on LinkedIn or Indeed")
    return " \u00b7 ".join(parts) or "all jobs"


# ---------------------------------------------------------------- sending (shared with the Israel site)
def _brevo(method, path, payload=None):
    req = urllib.request.Request("https://api.brevo.com/v3" + path, method=method,
                                 data=json.dumps(payload).encode() if payload is not None else None,
                                 headers={"api-key": os.environ["BREVO_API_KEY"], "accept": "application/json",
                                          "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read() or b"{}")


def alert_contacts(list_id):
    out, offset = [], 0
    while True:
        d = _brevo("GET", f"/contacts/lists/{list_id}/contacts?limit=500&offset={offset}")
        rows = d.get("contacts") or []
        out += rows
        if len(rows) < 500:
            return out
        offset += 500


def email_html(title, saved, by_co, site, email, freq, only_here, site_name):
    link = lambda frag: html.escape(site.rstrip("/") + "/#" + frag)
    rows = []
    for co in sorted(by_co, key=str.lower):
        rows.append(f"<h3 style=\"margin:18px 0 4px\">{html.escape(co)}</h3><ul style=\"margin:0;padding-left:18px\">")
        for j in sorted(by_co[co], key=lambda j: j["title"].lower()):
            star = "\u2605 " if only_here(j) else ""
            rows.append(f"<li>{star}<a href=\"{html.escape(j['url'])}\">{html.escape(j['title'])}</a>"
                        f" \u2014 {html.escape(j.get('location', ''))}</li>")
        rows.append("</ul>")
    stop = urllib.parse.urlencode({"stopalert": email})
    return (f"<html><body style=\"font-family:Arial,sans-serif;max-width:680px;margin:auto;color:#1d1630\">"
            f"<h2>{html.escape(title)}</h2>{''.join(rows)}"
            f"<p style=\"margin-top:22px\"><a href=\"{link(saved)}\">See every job matching this alert</a></p>"
            f"<hr><p style=\"font-size:12px;color:#666\">You get this {freq} because you set up a job alert on "
            f"{html.escape(site_name)}. To change it, open the link above, adjust the filters and save the alert again. "
            f"<a href=\"{link(stop)}\">Stop this alert</a></p></body></html>")


def send_alerts(due, collect, only_here, parse, matches, describe, meta, site, site_name, default_attr):
    list_id = (os.environ.get("BREVO_ALERT_LIST") or "").strip()
    sender = (os.environ.get("BREVO_SENDER_EMAIL") or "").strip()
    if not (os.environ.get("BREVO_API_KEY") and list_id and sender):
        print("alerts: skipped - set BREVO_API_KEY, BREVO_ALERT_LIST and BREVO_SENDER_EMAIL")
        return
    attr = (os.environ.get("ALERT_ATTR") or default_attr).upper()
    live = os.environ.get("BREVO_SEND") == "1"
    cap = int(os.environ.get("ALERT_MAX") or 200)
    new = {f: collect(days)[1] for f, days in due.items()}
    sent = skipped = 0
    for c in alert_contacts(list_id):
        a = c.get("attributes") or {}
        saved, freq = (a.get(attr) or "").strip(), (a.get(attr + "_FREQ") or "weekly").strip().lower()
        if c.get("emailBlacklisted") or not saved or saved == "stop" or freq not in new:
            continue
        f = parse(saved)
        by_co = {}
        for co, jobs in new[freq].items():
            size = (meta.get(co) or {}).get("size", "small")
            hit = [j for j in jobs if matches(f, j, co, size)]
            if hit:
                by_co[co] = hit
        n = sum(len(v) for v in by_co.values())
        if not n:
            skipped += 1
            continue
        if sent >= cap:
            print(f"alerts: reached ALERT_MAX={cap}; the rest wait for the next run")
            break
        title = f"{n} new job{'s' if n != 1 else ''} for your alert: {describe(f)}"
        if live:
            _brevo("POST", "/smtp/email", {
                "sender": {"name": os.environ.get("BREVO_SENDER_NAME") or site_name, "email": sender},
                "to": [{"email": c["email"]}], "subject": title, "tags": ["job-alert"],
                "htmlContent": email_html(title, saved, by_co, site, c["email"], freq, only_here, site_name)})
        sent += 1
    print(f"alerts: {'sent' if live else 'would send (set BREVO_SEND=1 to send)'} {sent} email(s); "
          f"{skipped} alert(s) had no new matching jobs")
