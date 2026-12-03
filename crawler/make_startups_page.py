#!/usr/bin/env python3
"""Write startups/index.html (US startups and small companies) and all/index.html (every US job on every
job board read) from index.html.

Both pages share one source: this copies index.html, points it at data/site-startups.json and the
shared files one folder up, gives it job fields for every kind of work, and swaps the headline. Run it
after editing index.html; the publish workflow also runs it, so the two pages always match.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
s = SOURCE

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
    ["Finance, legal & admin", r"financ|accounting|accountant|controller|\bfp&a\b|\btax\b|legal|counsel|attorney|"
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
    ["Retail, food & hospitality", r"retail|store|cashier|sales associate|barista|cook|chef|server|bartender|host(ess)?\b|"
                                   r"housekeep|front desk|hotel|restaurant|crew member|team member"],
    ["Education & childcare", r"teacher|tutor|instructor|professor|lecturer|school|education|child ?care|preschool|para(professional|educator)"],
    ["Government & public service", r"police|firefighter|correction|public safety|social worker|caseworker|city of|county"],
]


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
    swap('<a class="brand" href="./">', '<a class="brand" href="../">')
    swap('<a class="nav" href="startups/" id="otherpage">Startup jobs</a><a class="nav" href="all/" id="allpage">All US jobs</a>', nav)
    between("<title>", "</title>", f"<title>{title}</title>")
    between('<meta name="description"', ">", f'<meta name="description" content="{description}">')
    between('<h1 id="headline">', "</h1>", f'<h1 id="headline">{h1}</h1>')
    between('<p class="lede">', "</p>", f'<p class="lede">{lede}</p>')
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    open(os.path.join(ROOT, folder, "index.html"), "w", encoding="utf-8").write(s)
    print(f"wrote {folder}/index.html")


make("startups", {"startups": True, "data": "../data/site-startups.json", "fields": FIELDS},
     '<a class="nav" href="../" id="otherpage">Biotech jobs</a><a class="nav" href="../all/" id="allpage">All US jobs</a>',
     "Startup jobs in the US: openings at startups and small companies",
     "Jobs at thousands of US startups and small companies, in every field, read straight from their own job boards and checked every day.",
     "Jobs at US startups and small companies",
     "Openings from the past month at thousands of startups and small companies, in every field from engineering to sales, read straight "
     "from their own job boards and checked every morning. Many never reach LinkedIn or Indeed.")
make("all", {"startups": True, "sharded": True, "data": "../data/site.json", "index": "data/index.json.gz", "shards": "data/",
             "fields": ALL_FIELDS},
     '<a class="nav" href="../" id="otherpage">Biotech jobs</a><a class="nav" href="../startups/" id="allpage">Startup jobs</a>',
     "All US jobs from the past month, straight from employers' own job boards",
     "US openings posted in the past month on tens of thousands of employers' own job boards, in every field, checked every day. Search by state, town or ZIP code.",
     "Every US job, straight from the employer",
     "Openings read directly from the job boards of tens of thousands of US employers, large and small, in every "
     "field, posted in the past month and checked every day, including many that never reach LinkedIn or Indeed. Pick a state, or type a "
     "town or ZIP code, to see the jobs there.")
