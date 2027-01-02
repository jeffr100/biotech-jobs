#!/usr/bin/env python3
"""Original reading for the site: career guides, how the site works, About, Contact and Privacy pages.

Written into <out>/guides/ (and about.html, contact.html, privacy.html next to it) and listed in the
sitemap by make_job_pages.py (--guides). The text lives here, so it is reviewed and versioned like code.
"""
import html
import os

ADSENSE = ('<meta name="google-adsense-account" content="ca-pub-8320655952951692"><script async '
           'src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8320655952951692" '
           'crossorigin="anonymous"></script>')

NAV = ('<nav class="top"><a href="{b}">All job sites</a> <a href="{j}">Biotech jobs</a> <a href="{b}guides/">Career guides</a> '
       '<a href="{b}how-it-works.html">How this site works</a> <a href="{b}about.html">About</a> '
       '<a href="{b}contact.html">Contact</a> <a href="{b}privacy.html">Privacy</a></nav>')

EXTRA_CSS = """nav.top{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;margin-bottom:6px}
article.g h1{font-size:28px;margin:0 0 4px} article.g h2{font-size:20px;margin:26px 0 6px}
article.g p,article.g li{line-height:1.65} article.g .lede{color:var(--mut);font-size:17px;margin:4px 0 14px}
.glist{list-style:none;padding:0;margin:0} .glist li{margin:0 0 12px;padding:14px 16px;border:1px solid var(--line);
border-radius:10px;background:var(--paper)} .glist a{font-weight:600;font-size:17px;text-decoration:none}
.glist span{display:block;color:var(--mut);font-size:14px;margin-top:2px}
table.snap{border-collapse:collapse;width:100%;font-size:15px}table.snap td,table.snap th{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left}table.snap td+td,table.snap th+th{text-align:right}
figure.fig{margin:18px 0;padding:12px 10px;border:1px solid var(--line);border-radius:10px;background:var(--paper)}
figure.fig svg{display:block;max-width:100%;height:auto}figcaption{font-size:13px;color:var(--mut);margin-top:8px;text-align:center}
.cmp{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}.cmp h4{margin:0 0 4px;font-size:15px;color:var(--hem)}.cmp ul{margin:0;padding-left:18px;font-size:14px}
aside.callout{margin:18px 0;padding:12px 16px;border-left:4px solid var(--hem);background:var(--paper);border-radius:6px;font-size:15px}
ul.chk{list-style:none;padding-left:4px;margin:6px 0 0}ul.chk li:before{content:"\2713\00a0";color:var(--hem);font-weight:700}
footer.g{margin-top:34px;padding-top:14px;border-top:1px solid var(--line);font-size:13px;color:var(--mut)}"""

# (slug, title, one-line summary, body HTML)
GUIDES = [
("how-to-read-a-biotech-job-posting", "How to read a biotech job posting",
 "What the title ladder, the requirements list and the small print really tell you.",
 """<p>Job postings in biotech, genomics and diagnostics follow patterns once you know where to look. Reading them well
saves hours of applying to roles that were never a fit, and shows you which roles are quietly open to your background.</p>
<h2>Start with the title ladder</h2>
<p>Most laboratory and R&amp;D organisations use a numbered or tiered ladder: Research Associate I, II, III; Scientist I, II,
III; Senior Scientist; Principal Scientist; Associate Director; Director. The level is usually the most important word in
the posting. Associate-level roles expect you to execute protocols well. Scientist-level roles expect you to design
experiments and interpret results. Principal and Director-level roles expect you to set direction, manage people or
programs, and defend decisions to other functions. A "II" or "III" in a title is a seniority signal, not a typo.</p>
<h2>Separate the must-haves from the wish list</h2>
<p>Requirements are written by committee. Lines such as "Bachelor's degree and 2+ years of experience" describe the
minimum; a long list of preferred techniques describes the ideal candidate, whom the team may never find. As a rough rule,
if you meet most of the required items and some of the preferred ones, apply. Look for the verbs: "own", "lead" and
"design" mean independence; "support", "assist" and "perform under direction" mean a more junior seat.</p>
<h2>Read the regulatory language</h2>
<p>Clinical laboratories and manufacturers use phrases that tell you what the work is like. CLIA, CAP and ISO 15189
point to a clinical or accredited laboratory, where documentation and reproducibility matter as much as discovery. GMP
and GLP point to regulated manufacturing or non-clinical safety studies. "21 CFR Part 11" means electronic records are
audited. None of this is a barrier if you are new to it, but it explains why such roles value care and traceability.</p>
<h2>Location, remote status and travel</h2>
<p>Laboratory roles are almost always on site. Computational, data and commercial roles are more often hybrid or remote,
though many postings still list a hub city. A posting that says "remote" but lists several states may be limited to
residents of those states for tax and employment-law reasons. Check the fine print for travel percentage and shift work,
especially in diagnostics, where weekend and early-morning schedules are common.</p>
<h2>Pay and benefits</h2>
<p>A growing number of states require salary ranges in postings, so many now include them. Treat the range as the span
across levels the company might hire into, not as an offer for you. Where no range is given, compare similar titles at
similar companies and ask about the range early in the recruiter conversation.</p>
<h2>Check how the job reached you</h2>
<p>A posting on the company's own careers page is the source of truth. Copies on aggregator sites can lag behind and keep
showing a role after it has been filled. This site links straight to the employer's own page for that reason.</p>"""),

("biotech-career-ladders", "Career ladders in biotech: research, clinical, data and commercial",
 "Typical paths from entry-level to leadership, and what each step asks of you.",
 """<p>Biotech is several careers sharing one building. The routes below are typical, not guaranteed; titles vary by
company, and smaller companies often compress several steps into one.</p>
<h2>Laboratory research and development</h2>
<p>A common path runs from Research Associate to Senior Research Associate, then Scientist, Senior Scientist, Principal
Scientist, Associate Director and Director. Early steps reward bench skill and reliability. Moving into Scientist usually
means you propose experiments rather than only running them. Beyond Senior Scientist the split is between a technical
track (Principal, then Fellow-style titles) and a management track (Associate Director, Director). Many companies let you
choose, and choosing deliberately matters more than the title itself.</p>
<h2>Clinical laboratory operations</h2>
<p>Clinical laboratories hire Clinical Laboratory Scientists or Medical Technologists, then Lead and Supervisor roles,
then Laboratory Manager and Director. Licensing requirements vary by state, and some states license laboratory personnel
individually. Quality roles (Quality Specialist, Quality Manager) and regulatory affairs roles are natural lateral moves
for people who enjoy documentation and process.</p>
<h2>Bioinformatics, data science and software</h2>
<p>Bioinformatics Analyst or Scientist, Senior, Staff or Principal, then Manager or Director of Computational Biology is the
typical ladder. Data engineering, machine-learning and software roles follow technology-company ladders inside biotech
companies. These careers are the most portable between industries, which also means competition from outside the field.</p>
<h2>Clinical development</h2>
<p>Clinical Research Associates monitor trial sites and can move to Clinical Trial Manager, then Clinical Operations
Director. Clinical scientists, biostatisticians and data managers sit alongside them. Regulatory, safety and medical
affairs offer parallel routes, and many require an advanced degree for the senior steps.</p>
<h2>Commercial and business roles</h2>
<p>Field application scientists, technical support, sales, marketing, business development and medical science liaisons
usually come from a scientific background and trade bench work for customer contact. These roles often carry variable pay
and travel. They suit people who like explaining science more than producing it.</p>
<h2>Moving between ladders</h2>
<p>The easiest moves are neighbouring ones: bench to quality, bench to field application, analyst to data scientist. When
you change ladders you may step down a level in title but not in pay. Say which skills carry over and which you are
learning, in plain terms, in your cover note.</p>"""),

("bioinformatics-careers", "Starting a bioinformatics career: skills, titles and where the jobs are",
 "What employers actually screen for, and how to show it without industry experience.",
 """<p>Bioinformatics sits between biology and computing, and employers hire it under many names: bioinformatics scientist,
computational biologist, genomic data scientist, research software engineer, pipeline engineer.</p>
<h2>What employers screen for</h2>
<p>Almost every posting asks for the same core: fluency in Python or R, comfort on the Linux command line, version control
with Git, and experience with the data types of the field, such as sequencing reads, variant calls or expression
matrices. Workflow managers such as Nextflow or Snakemake, and containers such as Docker, appear in a growing share of
postings because teams need analyses that can be rerun exactly. Cloud experience is valued where the data are large.</p>
<h2>Biology still matters</h2>
<p>A candidate who can explain why a result might be an artefact of library preparation, batch or low coverage is rarer
than one who can run a tool. Interviewers often ask you to interpret a plot or a table. Prepare to talk through quality
control, normalisation and what you would check before believing a finding.</p>
<h2>Showing your skills without industry experience</h2>
<ul><li>Publish a small, reproducible analysis on public data, with a readme that lets a stranger rerun it.</li>
<li>Contribute fixes or documentation to an open-source tool you actually use.</li>
<li>Describe thesis or lab work in terms of the pipeline you built, the data size and the decisions you made.</li>
<li>Keep code readable: tests, clear names and a short design note impress reviewers more than clever tricks.</li></ul>
<h2>Clinical versus research settings</h2>
<p>Research groups tolerate exploratory code. Clinical genomics and diagnostics teams validate pipelines, lock versions
and keep audit trails, so the same skills come with an added emphasis on documentation and change control. If a posting
mentions validation, CLIA or accreditation, expect that culture.</p>
<h2>Where the jobs are</h2>
<p>Large clusters sit around Boston and Cambridge, the San Francisco Bay Area, San Diego, the New Jersey and Philadelphia
corridor, the Research Triangle in North Carolina and the Washington, D.C. region, with growing hubs elsewhere. Remote
and hybrid computational roles are more common than remote laboratory roles, but postings differ, so read each one.</p>"""),

("biotech-jobs-without-a-phd", "Getting a biotech job without a PhD",
 "Roles, routes and the credentials that carry weight at the bachelor's and master's level.",
 """<p>A doctorate is required for many scientist-track and director roles, but a large share of biotech jobs are open to
people with a bachelor's or master's degree, or with a certificate and hands-on experience.</p>
<h2>Where the openings are</h2>
<p>Research associates, laboratory technicians, manufacturing associates, quality control analysts, quality assurance
specialists, clinical laboratory scientists, clinical research coordinators and associates, regulatory and
documentation specialists, supply chain and operations staff, and technical support or field roles all regularly list
bachelor's or master's degrees as the requirement.</p>
<h2>Experience that counts</h2>
<p>Employers treat internships, co-ops, undergraduate research, and even a semester as a teaching-lab assistant as real
experience. Describe techniques by name (for example cell culture, PCR, ELISA, chromatography, library preparation) and
say how often you did them and at what scale. Employers reading quickly look for those words.</p>
<h2>Credentials worth having</h2>
<p>For clinical laboratory work, certification and state licensure can matter a great deal, and the requirements depend
on the state. For manufacturing and quality, short courses in good manufacturing practice and documentation help.
Software and data skills stand out in almost every function.</p>
<h2>Moving up</h2>
<p>Many people move from associate to senior associate and into supervision, quality or project coordination without an
advanced degree, and some employers pay for part-time study. Ask about tuition support and promotion criteria in
interviews. A master's degree can shorten the route into scientist-level roles; a doctorate generally opens the
principal and director-level science tracks.</p>
<h2>A practical search plan</h2>
<ol><li>Pick two or three titles that match your skills and search each one by region.</li>
<li>Apply to companies of different sizes; smaller companies often take people with broad skills.</li>
<li>Tailor the first third of your resume to the posting's required list.</li>
<li>Follow up with a short note to the recruiter two weeks after applying.</li></ol>"""),

("clinical-genomics-and-diagnostics-careers", "Careers in clinical genomics and diagnostics",
 "How clinical sequencing laboratories are organised and the roles inside them.",
 """<p>Clinical genomics laboratories turn patient samples into reports that doctors act on, so their work is organised
around accuracy, traceability and turnaround time.</p>
<h2>How the laboratory flows</h2>
<p>Samples arrive through accessioning, where they are logged and checked. Technologists extract nucleic acids, prepare
libraries and run instruments. Bioinformatics pipelines process the raw data. Variant scientists, geneticists or
pathologists review results, and report writers and laboratory directors sign out the final report. Quality, regulatory,
informatics and customer-support teams keep the system running.</p>
<h2>Common roles</h2>
<ul><li><b>Accessioning and laboratory assistants:</b> entry points that teach the sample workflow.</li>
<li><b>Clinical laboratory scientists and technologists:</b> run validated assays; licensure rules differ by state.</li>
<li><b>Research and development scientists:</b> develop and validate new tests before launch.</li>
<li><b>Bioinformatics and software engineers:</b> maintain validated pipelines and report systems.</li>
<li><b>Variant and clinical scientists, genetic counsellors:</b> interpret results and communicate them.</li>
<li><b>Quality and regulatory specialists:</b> manage accreditation, audits and change control.</li>
<li><b>Laboratory directors:</b> carry the legal responsibility for the laboratory's results.</li></ul>
<h2>What makes the culture different</h2>
<p>Laboratories subject to CLIA and often accredited by the College of American Pathologists document each step and
require validation before any change reaches patients. People who like precise procedures and clear accountability do
well. People who prefer open-ended exploration usually thrive in R&amp;D groups instead.</p>
<h2>Trends to follow</h2>
<p>Liquid biopsy and minimal residual disease testing, long-read sequencing, newborn and rare-disease sequencing, and
automation of library preparation are all driving hiring. Postings mention these terms, so learn the vocabulary even if
you have not yet used the technology.</p>"""),

("industry-resume-from-academic-cv", "Turning an academic CV into an industry resume",
 "What to cut, what to translate, and how to lead with impact.",
 """<p>An academic CV records everything you have done. An industry resume answers one question: why should this team
hire you for this job? Plan to cut most of the CV.</p>
<h2>Length and shape</h2>
<p>Aim for one page for early-career roles and two for senior ones. Lead with a two-line summary that names your field,
your key techniques and the kind of role you want. Put recent, relevant experience first.</p>
<h2>Translate academic work into outcomes</h2>
<p>Instead of "studied the role of gene X in cancer", write what you built, ran or delivered: "developed and validated a
sequencing assay on 200 samples; reduced hands-on time by a third". Numbers help. Name tools, techniques and instruments
exactly, because both recruiters and software that scans applications look for those words.</p>
<h2>Publications and talks</h2>
<p>Select the three to five most relevant papers and add "full list available" with a link. Industry readers care more
about whether you can work in a team and ship results than about the length of the list.</p>
<h2>Skills that industry values and academia hides</h2>
<p>Mention project management, working to deadlines, cross-functional collaboration, documentation, mentoring, and
experience with regulated or quality-controlled work. Teaching and grant writing show communication and planning.</p>
<h2>Match each application</h2>
<p>Copy the required skills from the posting, then check your resume honestly: each one you have should be visible in
the first third of the page. Do not claim what you cannot discuss. Save the file as a PDF with a plain layout, because
elaborate templates can confuse applicant-tracking software.</p>
<h2>The cover note</h2>
<p>Three short paragraphs are enough: why this company, what you will bring, and a concrete example. Avoid repeating
the resume.</p>"""),

("biotech-hiring-hubs-in-the-us", "Where biotech hiring clusters in the United States",
 "The main hubs, what each is known for, and how to look beyond them.",
 """<p>Biotech employment concentrates in regions with universities, hospitals, venture capital and a supply of
laboratory space. Knowing the hubs helps you decide where to search and whether to relocate.</p>
<h2>Boston and Cambridge, Massachusetts</h2>
<p>The densest cluster in the country, with a wide mix of therapeutics, tools and genomics companies, plus large
academic medical centres. Competition for roles is strong, and the cost of living is high.</p>
<h2>San Francisco Bay Area</h2>
<p>Strong in therapeutics, genomics and tools, with deep software and venture-capital ties. South San Francisco, the
peninsula and the East Bay all host laboratories.</p>
<h2>San Diego</h2>
<p>Known for genomics, oncology and cell therapy, with many mid-sized companies and a strong university base.</p>
<h2>New Jersey, New York and Philadelphia</h2>
<p>A corridor with large pharmaceutical companies, contract research and manufacturing organisations, and growing
cell and gene therapy groups. This area also has many clinical and diagnostic laboratories.</p>
<h2>Research Triangle, North Carolina</h2>
<p>Home to contract research, manufacturing and clinical development organisations, plus agricultural and
therapeutic research, at costs lower than the coasts.</p>
<h2>Washington, D.C. and Maryland</h2>
<p>Strong in government-linked research, genomics, vaccines and regulatory work, with many employers near federal
agencies.</p>
<h2>Seattle, Texas, the Midwest and beyond</h2>
<p>Seattle is known for immunotherapy and computational biology. Houston, Austin and Dallas have clinical and academic
growth. Chicago, Indianapolis, Minneapolis, St. Louis, Salt Lake City and Madison all host specialised clusters.
Searching by state on this site shows where a particular field is concentrated.</p>
<h2>Remote and hybrid</h2>
<p>Computational, regulatory, clinical operations and commercial roles are the most likely to allow remote work.
Laboratory roles rarely do. Always read the location line and the fine print.</p>"""),

("biotech-internships-timeline", "Biotech internships: when to apply and how to stand out",
 "A season-by-season calendar for summer internships and co-ops.",
 """<p>Internship hiring follows an academic calendar, and many programs close earlier than students expect.</p>
<h2>A typical calendar</h2>
<ul><li><b>August to October:</b> large companies open applications for the following summer. Some fill on a rolling
basis, so early applications have an advantage.</li>
<li><b>November to January:</b> interviews, often a short video screen and a technical conversation.</li>
<li><b>February to April:</b> smaller companies and academic programs post roles; offers continue.</li>
<li><b>May onward:</b> late openings appear when students decline offers. They are worth checking.</li></ul>
<p>Co-op programs run on a different rhythm, often starting in January or September, so search for them separately.</p>
<h2>What employers look for</h2>
<p>Hands-on laboratory or computing experience, even from coursework, reliability, curiosity and clear communication.
Describe the techniques you have used and what a result meant. Bring one project you can explain in two minutes.</p>
<h2>Where to look</h2>
<p>Company careers pages, university career offices, professional society boards, government and national laboratory
programs, and this site's internships section, which lists openings read directly from employers' pages.</p>
<h2>Interview basics</h2>
<p>Expect questions about a time you troubleshot a failed experiment, how you handle deadlines, and why you chose this
company. Ask about the project you would own and who would mentor you.</p>
<h2>Turning an internship into an offer</h2>
<p>Ask for feedback early, document your work in a short summary, meet people outside your team, and say clearly that
you want a return offer. Keep in touch after the internship ends.</p>"""),

("biotech-interview-preparation", "Preparing for a biotech R&D or laboratory interview",
 "Typical stages, the questions behind the questions, and how to prepare in a week.",
 """<p>Interview processes differ, but most laboratory and R&amp;D hiring follows a similar arc.</p>
<h2>The usual stages</h2>
<ol><li><b>Recruiter call</b> (20 to 30 minutes): motivation, logistics, pay expectations, timing.</li>
<li><b>Hiring manager conversation:</b> your background and how it fits the team's work.</li>
<li><b>Technical interview or seminar:</b> for scientist-level roles, a talk on your past work, followed by questions.</li>
<li><b>Panel or on-site day:</b> several short meetings with teammates and cross-functional partners.</li>
<li><b>References and offer:</b> the final checks, then discussion of pay, level and start date.</li></ol>
<h2>What the questions are really testing</h2>
<p>"Tell me about a failed experiment" tests how you reason and what you changed. "How would you validate this assay"
tests whether you think about controls, reproducibility and acceptance criteria. "Describe a conflict" tests whether you
collaborate. Prepare two or three specific stories with a clear problem, action and result.</p>
<h2>Preparing the technical talk</h2>
<p>Open with why the question mattered, give only the methods needed to trust the result, and finish with what you
would do next. Rehearse to time and leave room for questions.</p>
<h2>Research the company</h2>
<p>Read the careers page, recent press releases and publications or posters. Know the product or pipeline in one
sentence and be ready to say how your skills help it.</p>
<h2>Questions to ask</h2>
<p>Ask what success looks like in the first six months, how decisions are made, how the team handles a failed run,
and what development support exists. Thoughtful questions signal interest and help you judge fit.</p>
<h2>After the interview</h2>
<p>Send a short thank-you within a day, mentioning one specific topic from the conversation. If you have not heard back
after the stated timeframe, a polite one-line follow-up is normal.</p>"""),
]

HOW = """<article class="g card"><h1>How this site works</h1>
<p class="lede">Where the jobs come from, how often they change and what we leave out.</p>
<h2>Source: employers' own career pages</h2>
<p>Each day, a program reads the public job boards that companies use to publish openings. Most employers run these on a
small number of applicant-tracking systems, and the boards expose the same information that a visitor would see on the
careers page: title, location, department, a link to apply and a posting date. We read those boards directly and link
every listing back to the employer. We do not ask you to create an account or apply through us.</p>
<h2>Why some jobs are not on LinkedIn or Indeed</h2>
<p>Companies often post only a selection of their openings on large job sites, and smaller employers may skip them
entirely to save fees. Reading the employer's own board finds roles that those sites never carried. The daily email
leaves out companies that already have jobs on LinkedIn, Indeed, Glassdoor or Google, so it highlights roles you may not
have seen.</p>
<h2>Keeping the list current</h2>
<ul><li>The crawl runs every morning and each listing shows the date it was first seen.</li>
<li>A job that disappears from the employer's board disappears here on the next update.</li>
<li>Jobs first listed more than about a month ago are hidden, except for internships, which are kept longer because
they are posted well ahead of the season.</li>
<li>The same job listed under two employer names, or repeated for the same place, is shown once.</li></ul>
<h2>Which companies we include</h2>
<p>The biotech, genomics, diagnostics and life-science tools employers come from member directories, industry lists,
open datasets and our own searches. Employers outside the field are removed, and companies that appear only through
aggregators are checked before being shown. If we have missed an employer, or included one that does not fit, please tell
us through the contact page.</p>
<h2>Email alerts</h2>
<p>You can save a search (words, field, location, seniority and more) and receive an email only when new jobs match. You
can change or stop an alert from the link at the bottom of every email.</p>
<h2>Limits</h2>
<p>We read public pages and cannot see jobs that employers keep private. Some career sites block automated reading, so
a company may be missing or have fewer jobs than it really does. Always confirm details on the employer's page before
applying.</p></article>"""

ABOUT = """<article class="g card"><h1>About My Job Spotter</h1>
<p class="lede">A free job search for biotech, genomics and related fields, built from employers' own career pages.</p>
<p>My Job Spotter began with a simple frustration: many good laboratory, data and clinical jobs never show up on the big
job sites. This project reads the career pages of thousands of employers every day, removes duplicates and expired
listings, and puts them in one searchable place.</p>
<h2>What you will find</h2>
<ul><li>Biotech, genomics, diagnostics and life-science jobs across the United States.</li>
<li>Separate sections for internships, startups and small companies, and technology jobs.</li>
<li>Company pages and pages by field and place, such as research jobs in a particular state.</li>
<li>Career guides on this site, written to explain the field to people entering or changing jobs.</li></ul>
<h2>What we do not do</h2>
<p>We are not a recruiter and we do not charge job seekers. We do not take applications or personal information
beyond an email address if you ask for alerts. Each job links to the employer's own application page.</p>
<h2>Independence</h2>
<p>Listings are included because the employer published them, not because anyone paid. Advertising, when it appears, is
shown by Google AdSense and does not affect which jobs are listed or how they are ordered.</p>
<h2>Get in touch</h2>
<p>Questions, corrections and suggestions are welcome through the <a href="{b}contact.html">contact page</a>.</p></article>"""

CONTACT = """<article class="g card"><h1>Contact</h1>
<p class="lede">We read every message.</p>
<p>Email <a href="mailto:jobs@myjobspotter.com">jobs@myjobspotter.com</a> for:</p>
<ul><li>a job listing that is wrong, expired or missing;</li>
<li>an employer you would like us to add, or one that should not be listed;</li>
<li>a request to correct or remove your email address from our alert lists;</li>
<li>suggestions for the site or the career guides;</li>
<li>advertising, press or partnership questions.</li></ul>
<p>If you are an employer and want a listing corrected, please include the link to your careers page. Replies usually
come within a few working days. To stop email alerts, use the "Stop this alert" link at the bottom of any alert email.</p>
</article>"""

PRIVACY = """<article class="g card"><h1>Privacy policy</h1>
<p class="lede">Last updated December 2026.</p>
<h2>What this site collects</h2>
<p><b>Email alerts.</b> If you set up an alert, we collect your email address and the search you saved (words, field,
location and similar filters), and how often you want to be emailed. They are stored with our email provider, Brevo, and
used only to send you the alert and a confirmation message. We do not sell or rent them. You can stop an alert at any time
with the link at the bottom of each email, or by writing to us.</p>
<p><b>Visits.</b> Our hosting and security provider, Cloudflare, processes the technical data that any web request
contains (such as the address of your device, the page requested and the browser type) to deliver the site and protect it
from abuse. Searches you type on the site run in your browser against files the site serves; we do not store them unless you
save an alert.</p>
<h2>Advertising and cookies</h2>
<p>This site may show ads served by Google AdSense. Google and its partners use cookies and similar technologies to show
ads based on your visits to this and other sites, and to measure how ads perform. Google's use of advertising cookies
lets it and its partners serve ads to you based on your visit to our site and other sites on the internet. You can opt out
of personalised advertising at <a href="https://www.google.com/settings/ads">Google Ads Settings</a>, and learn more at
<a href="https://policies.google.com/technologies/ads">Google's advertising policies</a>.</p>
<h2>Links to other sites</h2>
<p>Each job links to the employer's own site, which has its own privacy practices. We are not responsible for them.</p>
<h2>Your choices and rights</h2>
<p>You may ask us to show, correct or delete the information we hold about you by emailing
<a href="mailto:jobs@myjobspotter.com">jobs@myjobspotter.com</a>. Residents of some places have additional rights under
local law, and we will honour them where they apply.</p>
<h2>Children</h2>
<p>The site is intended for adults and students looking for work. We do not knowingly collect information from children
under 13.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will appear on this page with a new date.</p></article>"""


import guides_more  # noqa: E402

import guides_more2  # noqa: E402
import guides_deep1  # noqa: E402

GUIDES = ([(sl, t, d, b + guides_more.EXTRA.get(sl, "")) for sl, t, d, b in GUIDES] + list(guides_more.NEW))
GUIDES = [(sl, t, d, b + guides_more2.EXTRA2.get(sl, "")) for sl, t, d, b in GUIDES] + list(guides_more2.NEW2)


def snapshot(out, base, site, fields, places_fn, country="US", names=None, jobs_base=None):
    global JOBS
    JOBS = jobs_base
    """A page rebuilt with every publish from the current data: where biotech employers are hiring today."""
    import collections
    import datetime as dt
    states, flds, cos = collections.Counter(), collections.Counter(), collections.Counter()
    total = new7 = 0
    cut = (dt.date.fromisoformat(site["generated"]) - dt.timedelta(days=7)).isoformat()
    for co, c in site.get("companies", {}).items():
        for j in c.get("jobs", []):
            if not j.get("title") or j.get("source") == "aggregator":
                continue
            total += 1
            cos[co] += 1
            if (j.get("first_seen") or j.get("posted") or "") > cut:
                new7 += 1
            for st in places_fn(j, country) or []:
                st = st[0] if isinstance(st, (tuple, list)) else st   # (code, name) pairs
                states[st] += 1
            for i in j.get("f") or []:
                if 0 <= i < len(fields):
                    flds[fields[i]] += 1
    if not total:
        return []
    def rows(counter, n, label=lambda k: k):
        return "".join(f"<tr><td>{html.escape(str(label(k)))}</td><td>{v:,}</td></tr>" for k, v in counter.most_common(n))
    gen = dt.date.fromisoformat(site["generated"]).strftime("%B %-d, %Y") if os.name != "nt" else site["generated"]
    body = (f'<article class="g card"><h1>Biotech hiring snapshot</h1><p class="lede">What the {total:,} open jobs on this site look '
            f'like today, rebuilt every morning. Last updated {html.escape(gen)}.</p>'
            f'<p>{new7:,} of the jobs were first listed in the past week, across {len(cos):,} employers. The tables below show '
            f'where and in which fields the openings are concentrated. A job in several places is counted once for each state, '
            f'so state totals add up to more than the number of jobs.</p>'
            f'<h2>States with the most openings</h2><table class="snap"><tr><th>State</th><th>Open jobs</th></tr>'
            f'{rows(states, 15, lambda k: (names or {}).get(k, k))}</table>'
            f'<h2>Fields with the most openings</h2><table class="snap"><tr><th>Field</th><th>Open jobs</th></tr>{rows(flds, 12)}</table>'
            f'<h2>Employers with the most openings</h2><table class="snap"><tr><th>Employer</th><th>Open jobs</th></tr>{rows(cos, 15)}</table>'
            f'<p>Counts cover employers whose career pages we read directly. To see the jobs behind any number, '
            f'<a href="{_jb(base)}">search the home page</a> and filter by state or field. How the data are collected is explained '
            f'on <a href="{base}how-it-works.html">how this site works</a>.</p></article>')
    rel = "guides/hiring-snapshot.html"
    with open(os.path.join(out, rel), "w", encoding="utf-8") as f:
        f.write(_page(base, "Biotech hiring snapshot: where and what employers are hiring | My Job Spotter",
                      "Daily counts of open biotech and genomics jobs by state, field and employer.", body, base + rel))
    return [(base + rel, site["generated"])]


JOBS = None   # where the job search lives when it is not on the same host as the guides


def _jb(base):
    return JOBS or base


def _render(body, base, figs=()):
    """Expand [[g:..]] [[f:..]] [[s:..]] [[x:..]] link tokens and {FIGn} placeholders."""
    import re
    import urllib.parse as up

    def tok(m):
        k, arg, text = m.group(1), m.group(2), m.group(3)
        if k == "g":
            u = f"{base}guides/{arg}.html"
        elif k == "f":
            u = f"{_jb(base)}find/{arg}-jobs.html"
        elif k == "s":
            u = _jb(base) + ("#q=" + up.quote(arg) if arg else "")
        else:
            return f'<a href="{arg}" rel="noopener" target="_blank">{text}</a>'
        return f'<a href="{u}">{text}</a>'
    body = re.sub(r"\[\[([gfsx]):([^|\]]*)\|([^\]]*)\]\]", tok, body)
    for i, f in enumerate(figs):
        if "{FIG%d}" % i in body:
            body = body.replace("{FIG%d}" % i, f)
        else:
            body = f + body if i == 0 else body + f
    return body


def _page(base, title, desc, body, canonical):
    nav = NAV.format(b=base, j=_jb(base))
    foot = (f'<footer class="g">{html.escape("© My Job Spotter")} · <a href="{base}about.html">About</a> · '
            f'<a href="{base}guides/">Career guides</a> · <a href="{base}how-it-works.html">How this site works</a> · '
            f'<a href="{base}contact.html">Contact</a> · <a href="{base}privacy.html">Privacy</a></footer>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">{ADSENSE}'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>'
            f'<meta name="description" content="{html.escape(desc, quote=True)}">'
            f'<link rel="canonical" href="{html.escape(canonical, quote=True)}">'
            f'<link rel="stylesheet" href="{_jb(base)}jobs/job.css"><style>{EXTRA_CSS}</style></head>'
            f'<body><main>{nav}{body}{foot}</main></body></html>')


DEEP = {}
ART = {}
for _m in ("guides_deep1", "guides_deep2", "guides_deep3", "guides_deep4", "guides_deep5", "guides_deep6", "guides_deep7"):
    try:
        _mod = __import__(_m)
        for _k, _v in _mod.DEEP.items():
            DEEP[_k] = DEEP.get(_k, "") + _v
        for _k, _v in getattr(_mod, "ART", {}).items():
            ART.setdefault(_k, _v)
    except ImportError:
        pass


def build(out, base, jobs_base=None):
    global JOBS
    JOBS = jobs_base
    """Write the pages; return [(url, "")] for the sitemap."""
    urls = []
    os.makedirs(os.path.join(out, "guides"), exist_ok=True)

    def write(rel, title, desc, body):
        with open(os.path.join(out, rel), "w", encoding="utf-8") as f:
            f.write(_page(base, title, desc, body, base + rel))
        urls.append((base + rel, ""))

    for slug, title, summary, body in GUIDES:
        body = _render(body + DEEP.get(slug, ""), base, ART.get(slug, ()))
        art = (f'<article class="g card"><p><a href="{base}guides/">← All career guides</a></p><h1>{html.escape(title)}</h1>'
               f'<p class="lede">{html.escape(summary)}</p>{body}'
               f'<p style="margin-top:22px"><a class="apply" href="{_jb(base)}">Search current biotech jobs</a></p></article>')
        write(f"guides/{slug}.html", f"{title} | My Job Spotter", summary, art)
    items = "".join(f'<li><a href="{base}guides/{s}.html">{html.escape(t)}</a><span>{html.escape(d)}</span></li>'
                    for s, t, d, _ in GUIDES)
    write("guides/index.html", "Career guides for biotech, genomics and diagnostics | My Job Spotter",
          "Plain-language guides to careers in biotech, genomics, diagnostics and bioinformatics.",
          f'<article class="g card"><h1>Career guides</h1><p class="lede">Plain-language guides for people entering or '
          f'changing jobs in biotech, genomics and diagnostics.</p><ul class="glist"><li><a href="{base}guides/hiring-snapshot.html">Biotech hiring snapshot</a><span>Updated every morning: open jobs by state, field and employer.</span></li>{items}</ul></article>')
    write("how-it-works.html", "How this site works | My Job Spotter",
          "Where the jobs come from, how often they are updated and what is left out.", HOW)
    write("about.html", "About My Job Spotter", "A free job search for biotech and genomics, built from employers' own career pages.",
          ABOUT.replace("{b}", base))
    write("contact.html", "Contact | My Job Spotter", "How to reach My Job Spotter about listings, corrections and alerts.", CONTACT)
    write("privacy.html", "Privacy policy | My Job Spotter", "What My Job Spotter collects, how email alerts and ads work.", PRIVACY)
    return urls
