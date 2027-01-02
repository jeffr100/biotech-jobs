"""Builds the homepage (myjobspotter.com): hub/index.html with the guide list and field links written in as plain HTML."""
import html
import os
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_guides  # noqa: E402

FIELDS = ["Bioinformatics", "Genomics", "Clinical laboratory", "Research & development", "Manufacturing", "Quality",
          "Regulatory affairs", "Clinical operations", "Data science", "Sales & marketing", "Field application scientist",
          "Medical affairs"]
FAQ = [
    ("Where do the jobs come from?", "Directly from employers' own career pages and applicant-tracking systems such as Greenhouse, Lever, Workday, Ashby and SmartRecruiters. Each listing links to the employer's own application page."),
    ("How often is it updated?", "Every day. Closed roles and duplicates are removed, and jobs older than about a month drop off, so what you see is open now."),
    ("Why are some jobs not on LinkedIn or Indeed?", "Many smaller employers post only on their own career page. Reading those pages directly finds openings that never reach the large boards."),
    ("Does it cost anything?", "No. Searching, saving jobs and email alerts are free, and you do not need an account."),
    ("How can I add a company?", "Send the company's name and career-page address through the Contact page and it will be added to the next crawl."),
]


def main(out):
    src = open(os.path.join(HERE, "..", "hub", "index.html"), encoding="utf-8").read()
    g = "".join(f'<li><a href="guides/{html.escape(sl)}.html"><b>{html.escape(t)}</b></a><br><span class="small">{html.escape(d)}</span></li>'
                for sl, t, d, _ in make_guides.GUIDES)
    br = "".join(f'<a class="chip" href="https://biotech.myjobspotter.com/#q={urllib.parse.quote(f)}">{html.escape(f)}</a>' for f in FIELDS)
    fq = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in FAQ)
    for key, val in (("<!--GUIDES-->", g), ("<!--BROWSE-->", br), ("<!--FAQ-->", fq)):
        assert key in src, key
        src = src.replace(key, val)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(src)
    print(f"homepage: {len(make_guides.GUIDES)} guides listed")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "_site")
