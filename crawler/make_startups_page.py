#!/usr/bin/env python3
"""Write startups/index.html (jobs at US startups and small companies, every field) from index.html.

Both pages share one source: this copies index.html, points it at data/site-startups.json and the
shared files one folder up, gives it job fields for every kind of work, and swaps the headline. Run it
after editing index.html; the publish workflow also runs it, so the two pages always match.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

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


page = {"startups": True, "data": "../data/site-startups.json", "fields": FIELDS}
swap('<script src="site.config.js"></script>',
     '<script src="../site.config.js"></script>\n<script>window.PAGE=' + json.dumps(page) + '</script>\n'
     # every company here is small and every job is from its own job board
     '<style>#sizegroup,#srcgroup{display:none}</style>')
swap('href="data/feed.xml"', 'href="../data/feed.xml"')
swap('<a class="brand" href="./">', '<a class="brand" href="../">')
swap('<a class="nav" href="startups/" id="otherpage">Startup jobs</a>', '<a class="nav" href="../" id="otherpage">Biotech jobs</a>')
between("<title>", "</title>", "<title>Startup jobs in the US: openings at startups and small companies</title>")
between('<meta name="description"', ">", '<meta name="description" content="Jobs at thousands of US startups and small '
        'companies, in every field, read straight from their own job boards and checked every day.">')
between('<h1 id="headline">', "</h1>", '<h1 id="headline">Jobs at US startups and small companies</h1>')
between('<p class="lede">', "</p>", '<p class="lede">Openings at thousands of startups and small companies, in every '
        'field from engineering to sales, read straight from their own job boards and checked every morning. '
        'Many never reach LinkedIn or Indeed.</p>')
os.makedirs(os.path.join(ROOT, "startups"), exist_ok=True)
open(os.path.join(ROOT, "startups", "index.html"), "w", encoding="utf-8").write(s)
print("wrote startups/index.html")
