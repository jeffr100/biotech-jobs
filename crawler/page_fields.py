"""Job fields for the startups and All US jobs pages, and the seniority rule the pages use.
The crawler uses them to sort each job into fields and a level ahead of time, so the big pages
don't have to test tens of thousands of titles in the visitor's browser. index.html has the same
level() rule in JavaScript; keep the two in step.
"""
import re

# Job fields on the startups page: every kind of work. A job can be in more than one.
FIELDS = [
    ["Software engineering", r"software|developer|front.?end|back.?end|full.?stack|devops|\bsre\b|site reliability|"
                             r"platform engineer|infrastructure engineer|mobile|\bios\b|android|web engineer|"
                             r"engineering manager|cloud engineer|security engineer|\bqa\b|test automation|founding engineer"],
    ["Data & AI", r"data (scien|engineer|analy|platform)|machine learning|\bml\b|\bai\b|artificial intelligence|\bllm|"
                  r"analytics|research (scientist|engineer)|applied scientist|computer vision|\bnlp\b|deep learning"],
    ["Hardware & engineering", r"hardware|electrical|mechanical|firmware|embedded|robotic|aerospace|avionic|manufactur|"
                               r"process engineer|systems engineer|technician|civil engineer|chemical engineer|"
                               r"\brf\b|asic|fpga|battery|propulsion"],
    ["Product", r"product manag|product owner|product lead|head of product|program manag|technical program"],
    ["Design", r"design(er)?\b(?!.{0,15}engineer)|\bux\b|\bui\b|user research|brand"],
    ["Sales & business development", r"sales|account executive|\bsdr\b|\bbdr\b|business development|partnership|"
                                     r"account manag|revenue|go.?to.?market"],
    ["Marketing & content", r"marketing|growth|content|social media|communications|\bpr\b|\bseo\b|copywrit|"
                            r"community|editor|writer"],
    ["Customer success & support", r"customer (success|support|experience|service)|support (engineer|specialist)|"
                                   r"solutions? (engineer|architect|consultant)|implementation|onboarding|technical account"],
    ["Operations", r"operations|\bops\b|logistics|supply chain|procurement|project manag|chief of staff|"
                   r"office manag|facilities|executive assistant|strategy"],
    ["Finance, legal & admin", r"financ|accounting|accountant|controller|\bfp&a\b|\btax\b|legal|(?<!genetic )counsel|attorney|"
                               r"paralegal|compliance|payroll|bookkeep"],
    ["People & recruiting", r"recruit|talent|\bpeople\b|human resources|\bhr\b"],
    ["Science, biotech & health", r"scientist|biolog|chemist|research associate|laborator|clinical|nurse|physician|"
                                  r"medical|pharmac|genom|bioinformat|assay|therap|health"],
]


# The All US jobs page covers every kind of work, so it adds fields for jobs outside offices.
ALL_FIELDS = [f for f in FIELDS if f[0] != "Science, biotech & health"] + [
    ["Science & biotech", r"scientist|biolog|chemist|research associate|laborator|genom|bioinformat|assay|biotech"],
    ["Healthcare & nursing", r"nurse|\brn\b|\blpn\b|\bcna\b|physician|medical assistant|clinic|patient|therap|pharmac|"
                             r"dental|hygienist|radiolog|sonograph|phlebotom|caregiver|home health|behavioral health|counselor"],
    ["Skilled trades & maintenance", r"electrician|plumber|\bhvac\b|mechanic|technician|maintenance|welder|carpenter|"
                                     r"machinist|installer|lineman|construction|foreman|journeyman|apprentice"],
    ["Warehouse, logistics & driving", r"warehouse|forklift|picker|packer|material handler|driver|\bcdl\b|delivery|courier|"
                                       r"dispatch|shipping|receiving|fulfillment|loader"],
    ["Retail, food & hospitality", r"retail|store|cashier|sales associate|barista|cook|chef|(?<!sql )(?<!web )(?<!mcp )server\b(?! (engineer|admin))|bartender|host(ess)?\b|"
                                   r"housekeep|front desk|hotel|restaurant|crew member|team member"],
    ["Education & childcare", r"teacher|tutor|instructor|professor|lecturer|school|education|child ?care|preschool|para(professional|educator)"],
    ["Government & public service", r"police|firefighter|correction|public safety|social worker|caseworker|city of|county"],
]


_FIELD_RX = {}


def fields(title, dept, which):
    """Indices of the fields (in FIELDS or ALL_FIELDS) a job's title and department fall in."""
    lst = FIELDS if which == "startups" else ALL_FIELDS
    rx = _FIELD_RX.get(which)
    if rx is None:
        rx = _FIELD_RX[which] = [re.compile(r, re.I | re.A) for _, r in lst]
    s = (title or "") + " " + (dept or "")
    return [i for i, r in enumerate(rx) if r.search(s)]


def _rs(p, t, flags=0):
    return re.search(p, t, flags | re.A)   # ASCII word boundaries, as in JavaScript


def _rsub(p, r, t, flags=0):
    return re.sub(p, r, t, flags=flags | re.A)


def level(t):
    """Seniority from a job title; the same rule as level() in index.html."""
    t = t or ""
    if _rs(r"\b(intern(ship)?|co-?op|student|summer associate|trainee|apprentice)\b", t, re.I):
        return "intern"
    if _rs(r"\b(post-?doc(toral)?|postdoctoral|fellowship)\b", t, re.I):
        return "postdoc"
    if _rs(r"\b(director|head of|vice president|vp|svp|evp|chief|president|general manager)\b", t, re.I):
        return "exec"
    t2 = _rsub(r"\b(account|territory|key account|regional account|area sales|district sales|sales) manager\b", "", t, flags=re.I)
    if _rs(r"\b(principal|manager|team lead|group lead|lead|supervisor|staff scientist)\b", t2, re.I):
        return "lead"
    if _rs(r"\b(senior|sr)\b|\bstaff\b", t, re.I) or _rs(r"\b(III|IV|V)\b", t):
        return "senior"
    if _rs(r"\b(entry|junior|jr|associate|assistant|technician|new grad|graduate|level 1)\b", t, re.I) or _rs(r"\bI\b", t):
        return "entry"
    return "mid"


_MAIN = None


def main_fields():
    """The main biotech page's job fields, as written in index.html ([name, pattern] pairs), compiled."""
    global _MAIN
    if _MAIN is None:
        import json
        import os
        try:
            src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html"),
                       encoding="utf-8").read()
            m = re.search(r"const FIELDS=\(PAGE\.fields\|\|(\[\[.*?\]\])\)", src, re.S)
            _MAIN = [re.compile(r, re.I | re.A) for _, r in json.loads(m.group(1))] if m else []
        except (OSError, ValueError):
            _MAIN = []
    return _MAIN


def main_fields_of(title, dept):
    s = (title or "") + " " + (dept or "")
    return [i for i, r in enumerate(main_fields()) if r.search(s)]
