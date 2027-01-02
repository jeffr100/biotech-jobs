"""Longer sections for the existing career guides (EXTRA, appended by slug) and new guides (NEW).
Written for readers entering or changing jobs; general advice, no claims about specific employers."""

EXTRA = {
"how-to-read-a-biotech-job-posting": """
<h2>A worked example</h2>
<p>Take a posting titled "Scientist II, Assay Development". The "II" tells you the company expects some years of
independent bench experience, often three to six with a master's degree or none to three after a doctorate. "Assay
development" means you would design, optimise and validate a test, which usually includes writing protocols, running
side-by-side comparisons and presenting to a cross-functional team. If the requirements list "experience with digital PCR
or next-generation sequencing library preparation", the team already uses those platforms and wants someone who can start
without training. If the list says "familiarity with" a technique, you can usually learn it on the job.</p>
<h2>Red flags and green flags</h2>
<ul><li><b>Green:</b> a named team or product, a salary range, a clear description of what the first year looks like,
and a mix of required and preferred skills.</li>
<li><b>Caution:</b> a very long list of unrelated required techniques, vague titles such as "Scientist" with no level, or a
posting that never says what the company does. These sometimes describe several jobs combined into one.</li>
<li><b>Caution:</b> postings that stay open for many months. A role may be evergreen (the company hires continuously) or
may already be filled informally. Ask the recruiter.</li></ul>
<h2>Decoding common phrases</h2>
<ul><li>"Fast-paced environment" usually means small team, changing priorities and fewer defined processes.</li>
<li>"Ability to lift 25 pounds" and "stand for extended periods" are standard laboratory requirements, not a trick.</li>
<li>"Other duties as assigned" is boilerplate in nearly every posting.</li>
<li>"Equivalent combination of education and experience" signals flexibility: apply even if your degree differs.</li>
<li>"Must be authorised to work in the United States" is a legal screen. Some employers sponsor visas; the posting may
or may not say so, so ask early.</li></ul>
<h2>What to do before you apply</h2>
<ol><li>Copy the required skills into a checklist and mark where each appears in your resume.</li>
<li>Find the hiring team or a person in the function on a professional network and read what they publish.</li>
<li>Check how recently the job was posted and apply while it is fresh; early applications are more likely to be read.</li>
<li>Prepare a two-sentence answer to "why this role at this company" before you start the form.</li></ol>""",

"biotech-career-ladders": """
<h2>How long each step usually takes</h2>
<p>Timelines vary widely, and fast promotion is normal at growing companies. As a rough sense of pace, people often
spend two to four years at each of the associate and scientist levels before moving up, though a strong performer at a
small company may move faster, and a large organisation with formal review cycles may move slower. Promotions usually
follow changes in scope: you lead a project, you mentor others, or you take responsibility for a result that matters to
the whole program. Ask a prospective manager how promotions work and what the last person in the role moved on to.</p>
<h2>Choosing between the technical and management tracks</h2>
<p>Management is not a prize for good scientists. It is a different job: hiring, budgets, conflict, planning and
communicating upward. Many companies maintain a parallel technical track so that experts can grow without managing
people. Before choosing, try small pieces of leadership such as mentoring an intern, running a journal club or
coordinating a validation study, and notice whether you enjoy the work or only the title.</p>
<h2>Small company, large company: how ladders differ</h2>
<p>At a large company the ladder is formal, titles are consistent, and the scope of each level is written down. At a
small company or startup titles are looser, and you may do the work of two levels without the title. In exchange you
often see the whole program from end to end and learn faster. When comparing offers, compare the work, the mentors and
the funding runway, not just the title.</p>
<h2>Moving into industry from academia</h2>
<p>Postdoctoral fellows commonly enter at Scientist or Senior Scientist level depending on experience, and faculty
and staff scientists may enter higher. Industry cares about outcomes, timelines and teamwork, so translate your
research into those terms. Master's-level scientists and experienced technicians can often reach the scientist level
with a track record of independent work.</p>
<h2>Skills that help at every level</h2>
<ul><li>Clear written documentation, because notebooks and reports outlast projects.</li>
<li>Comfort with data: statistics, plotting and basic programming are useful even for bench scientists.</li>
<li>Reliability, meaning you finish what you start and flag problems early.</li>
<li>Understanding the business: how a test or drug becomes a product, what regulators require and who pays.</li></ul>""",

"bioinformatics-careers": """
<h2>A realistic learning plan</h2>
<p>If you are starting from biology, spend your first months on three things: the command line, one programming
language, and one data type. A suitable first project is to download a small public sequencing data set, run quality
control, align the reads, call variants or count expression, and write a short report explaining what you found and what
could be wrong with it. If you are starting from computing, spend the same time on the biology: how sequencing
chemistry works, what errors it produces, and what the results mean for a patient or an experiment.</p>
<h2>Core skills in more detail</h2>
<ul><li><b>Statistics:</b> distributions, hypothesis testing, multiple-testing correction, and the difference between
statistical and biological significance.</li>
<li><b>Data handling:</b> reading and reshaping large tables, handling missing values, and keeping track of sample
metadata, which is where many real errors hide.</li>
<li><b>Pipelines:</b> chaining tools in a way that is documented, versioned and repeatable.</li>
<li><b>Visualisation:</b> clear plots that a biologist can read at a glance.</li>
<li><b>Communication:</b> explaining a result to a scientist, a clinician and a manager, in different words each time.</li></ul>
<h2>Typical interview exercises</h2>
<p>Employers commonly give a take-home analysis, a live coding exercise, or a discussion of a plot. Strong answers state
assumptions, check the data before modelling it, explain choices, and finish with limitations and next steps. Being able
to say "I would verify this by..." matters more than producing a perfect answer.</p>
<h2>Specialities to know</h2>
<p>Common areas include clinical variant interpretation, tumour sequencing and minimal-residual-disease monitoring,
single-cell and spatial analysis, microbiome and metagenomics, population and statistical genetics, and drug-discovery
data science. Each has its own vocabulary and its own employers, so read a few postings in the area that attracts you and
note the repeated words.</p>
<h2>Staying current</h2>
<p>Tools change quickly. Follow the release notes of the tools you use, read methods papers from groups in your area,
and rerun an old analysis with a new tool to see what changed. A habit of small, regular practice is worth more than
occasional bursts of study.</p>""",

"biotech-jobs-without-a-phd": """
<h2>Roles in detail</h2>
<ul><li><b>Research associate or technician:</b> run experiments designed by scientists, keep records and maintain
equipment. A good route into research groups.</li>
<li><b>Manufacturing associate:</b> produce a product under defined procedures in a controlled environment. Training is
usually provided; shift work is common.</li>
<li><b>Quality control analyst:</b> test samples against specifications and document the results.</li>
<li><b>Quality assurance specialist:</b> review records, manage deviations and support audits. Attention to detail is the
main skill.</li>
<li><b>Clinical research coordinator or associate:</b> manage trial participants, data and site documentation.</li>
<li><b>Laboratory operations, accessioning and logistics:</b> keep samples and supplies moving in diagnostic laboratories.</li>
<li><b>Technical support and field roles:</b> help customers use instruments and kits, often after a few years at the bench.</li></ul>
<h2>Turning a modest background into a strong application</h2>
<p>If your experience is limited, make the most of what you have. Quantify coursework projects (number of samples, number
of replicates, techniques used). Include volunteering in a laboratory, relevant clubs and online courses. Put a skills
section near the top that mirrors the posting's required list. A reference from a professor or supervisor who can describe
your reliability and technique carries real weight.</p>
<h2>Common questions</h2>
<p><b>Will I be stuck at a low level?</b> Not necessarily. Many people with bachelor's or master's degrees reach senior
technical, supervisory and managerial roles. Moving across to quality, regulatory, operations or data roles can raise
your ceiling.</p>
<p><b>Should I get a master's degree?</b> It can help if you want scientist roles and cannot get them now. Compare the cost
with the promotion you expect, and look for programs with industry placements or employer tuition support.</p>
<p><b>Is it worth changing city?</b> Hubs have far more openings, but remote-friendly and mid-sized regional employers
exist, and a first job anywhere gives you experience to move on.</p>""",

"clinical-genomics-and-diagnostics-careers": """
<h2>A day in the laboratory</h2>
<p>A typical day starts with a review of the overnight sequencing runs and any quality flags. Technologists prepare the
next batch of samples with strict records of reagent lots and instrument settings. Bioinformatics staff monitor
pipelines and investigate samples that failed quality thresholds. Scientists review difficult cases, and the director
signs reports. Meetings are short and procedural, and a good laboratory makes problems visible quickly rather than
hiding them.</p>
<h2>Validation and change control</h2>
<p>Before a clinical test is offered, the laboratory shows that it is accurate, precise, sensitive and specific for its
intended use. Afterwards, any change to a reagent, instrument, software version or procedure goes through documented
review. People who appreciate that discipline find the work rewarding because the results reach patients. People who
want to change a protocol on the fly will find it frustrating.</p>
<h2>Skills that make candidates stand out</h2>
<ul><li>Experience with next-generation sequencing workflows, from extraction to analysis.</li>
<li>Familiarity with quality systems, standard operating procedures and audit preparation.</li>
<li>Comfort with laboratory information systems and electronic records.</li>
<li>Clear, accurate writing, because reports and procedures are the product.</li></ul>
<h2>Where the field is heading</h2>
<p>Laboratories are automating sample preparation, moving more analysis into the cloud, and expanding into
multi-cancer detection, monitoring after treatment, pharmacogenomics and newborn sequencing. These trends create
roles in automation engineering, data engineering, clinical informatics and regulatory strategy alongside traditional
laboratory work.</p>
<h2>Getting in</h2>
<p>Entry routes include accessioning and laboratory assistant roles, technologist positions for people with relevant
degrees, internships at diagnostic companies, and bioinformatics or software roles for people with computing skills.
Search by the words "clinical", "CLIA", "diagnostic" and "genomic" together with the function you want.</p>""",

"industry-resume-from-academic-cv": """
<h2>A before-and-after example</h2>
<p><b>Before:</b> "Investigated the role of chromatin remodelling in tumour progression using ChIP-seq and RNA-seq."</p>
<p><b>After:</b> "Designed and ran ChIP-seq and RNA-seq experiments on 60 tumour samples; built an analysis pipeline in
Python and R that cut turnaround from two weeks to three days; presented results to a six-person team and a partner
company."</p>
<p>The second version says what you did, the scale, the tools, the improvement and the audience, which is what a hiring
manager is looking for.</p>
<h2>Sections and order</h2>
<ol><li>Name and contact information, with a link to a professional profile or code repository.</li>
<li>A short summary tailored to the role.</li>
<li>Skills grouped by type: laboratory techniques, computing, instruments, regulatory or quality experience.</li>
<li>Experience in reverse chronological order, each with three to five bullets.</li>
<li>Education, then selected publications and patents.</li></ol>
<h2>Common mistakes</h2>
<ul><li>Listing every poster and talk, which pushes important content off the page.</li>
<li>Using jargon that only your sub-field understands.</li>
<li>Describing duties instead of results.</li>
<li>Sending the same resume to every posting.</li>
<li>Typos and inconsistent formatting, which suggest carelessness in a field that values accuracy.</li></ul>
<h2>Applicant-tracking systems</h2>
<p>Many employers use software to organise applications. Use standard section headings, a plain single-column layout,
and the same wording the posting uses for required skills, provided it is true for you. Avoid putting key information in
headers, footers, text boxes or images.</p>
<h2>Interviews start with the resume</h2>
<p>Anything on the page can become a question, so be prepared to discuss every item for several minutes. Remove what you
cannot defend, and add a short line of context where a result needs explanation.</p>""",

"biotech-hiring-hubs-in-the-us": """
<h2>How to choose where to search</h2>
<p>Match the hub to your field. Therapeutics and discovery cluster in Boston, the Bay Area and San Diego. Large
pharmaceutical and manufacturing employers cluster in the New Jersey and Philadelphia corridor and the Research
Triangle. Diagnostics laboratories appear in many metropolitan areas because they need access to hospital networks and
couriers. Government and regulatory-adjacent work clusters near Washington, D.C.</p>
<h2>Cost of living and pay</h2>
<p>Pay is usually higher in the most expensive hubs, but housing can consume the difference. Compare offers by
estimating monthly costs rather than by comparing headline salary. Lower-cost regions often offer faster promotion
because there are fewer qualified candidates, and some employers there allow hybrid work for computational roles.</p>
<h2>Emerging and mid-sized hubs</h2>
<p>Look at the Raleigh-Durham area, Atlanta, Nashville, Salt Lake City, Madison, Minneapolis, Pittsburgh, Houston,
Austin, Denver and Boulder, Seattle, Portland, Phoenix and Tampa, among others. Each has a handful of anchor employers
and a growing number of startups, often tied to a university or hospital system.</p>
<h2>Relocating for a job</h2>
<p>Ask whether the employer offers relocation support, and whether it is repayable if you leave early. Visit the area
before you commit, and talk to colleagues about commute times, laboratory culture and the housing market. Check that your
profession's licence, where one is required, is valid in the new state.</p>
<h2>Using this site to see the map</h2>
<p>Filter by state, or open a company page to see where it hires. The number beside each state on the home page is the
current count of open jobs, so you can see which regions are most active at any moment.</p>""",

"biotech-internships-timeline": """
<h2>Types of programs</h2>
<ul><li><b>Summer internships:</b> ten to twelve weeks, usually with a defined project and a final presentation.</li>
<li><b>Co-ops:</b> longer, often six months, alternating with study at some universities.</li>
<li><b>Research experiences for undergraduates:</b> run by universities and institutes, with stipends in many cases.</li>
<li><b>Post-baccalaureate and rotation programs:</b> one to two years of research before graduate or medical school.</li>
<li><b>Government and national laboratory programs:</b> competitive and early, with their own application windows.</li></ul>
<h2>Writing a strong internship application</h2>
<p>Lead with the techniques and tools you have used, then say what you want to learn and what you can contribute. A short
paragraph naming a specific project or paper from the company is more persuasive than praise of the company in general.
Ask a professor or supervisor for a reference early.</p>
<h2>If you miss the deadlines</h2>
<p>Apply anyway to rolling programs and smaller companies. Look for part-time roles during the semester, volunteer in a
university laboratory, or take a short-term technician job. Check back in spring, when employers fill late openings.</p>
<h2>Pay, visas and eligibility</h2>
<p>Most industry internships are paid. International students should ask their university's international office about
work authorisation, which differs by program and visa. Some government programs require citizenship.</p>
<h2>Making the most of it</h2>
<ul><li>Write down your goals in week one and share them with your supervisor.</li>
<li>Keep a log of what you did so your resume and final talk are easy to write.</li>
<li>Ask for a conversation with someone in a different function.</li>
<li>Request feedback at the midpoint and the end.</li></ul>""",

"biotech-interview-preparation": """
<h2>A one-week preparation plan</h2>
<ol><li><b>Day 1:</b> read the job description closely and list the five skills that matter most.</li>
<li><b>Day 2:</b> research the company's products or pipeline, recent news and the interviewers' backgrounds.</li>
<li><b>Day 3:</b> write out three stories using the situation, action and result pattern.</li>
<li><b>Day 4:</b> rehearse the technical talk or walk-through of your best project to time.</li>
<li><b>Day 5:</b> practise answers aloud, ideally with a friend who will interrupt.</li>
<li><b>Day 6:</b> prepare questions and confirm logistics, including how you will connect or travel.</li>
<li><b>Day 7:</b> rest, review notes briefly and arrive early.</li></ol>
<h2>Sample technical questions</h2>
<ul><li>How would you troubleshoot a PCR that suddenly stopped working?</li>
<li>Your assay shows high variability between replicates. What do you check first?</li>
<li>How do you decide whether a difference between two groups is real?</li>
<li>What controls would you include when validating a new sequencing assay?</li>
<li>Describe how you would document a method change so that someone else can reproduce it.</li></ul>
<p>Good answers move step by step, state what you would measure at each step, and admit what you would need to find out.</p>
<h2>Behavioural questions</h2>
<p>Expect "tell me about a time you disagreed with a colleague", "how do you prioritise when everything is urgent" and "what
did you learn from a project that did not work". Pick real examples and be specific about your role.</p>
<h2>Negotiation and offers</h2>
<p>When an offer arrives, ask for it in writing, take a day to review, and compare level, base pay, bonus, equity,
benefits, location, start date and relocation. It is normal and professional to ask whether there is flexibility on
any item. Be courteous, and be ready to explain why your experience supports your request.</p>""",
}

NEW = [
("biotech-pay-and-negotiation", "Understanding biotech pay and negotiating an offer",
 "How compensation is built, how to research a fair range, and how to ask for more.",
 """<p>Pay in biotech, genomics and diagnostics varies by function, level, region, company size and funding stage. This
guide explains the parts of an offer and how to prepare for a conversation about it. It does not quote specific
salaries, because figures differ widely and change over time; use current postings and trusted survey sources for
numbers.</p>
<h2>The parts of a package</h2>
<ul><li><b>Base salary:</b> the fixed annual pay. Laboratory roles are often paid hourly or salaried depending on level
and state law.</li>
<li><b>Bonus:</b> a target percentage of base pay tied to company and personal performance. Ask what share was paid in
recent years.</li>
<li><b>Equity:</b> stock options or restricted stock, especially at startups. Ask about the number of shares, the vesting
schedule, the strike price and the total shares outstanding, so you can judge what your grant represents.</li>
<li><b>Benefits:</b> health insurance, retirement matching, paid time off, parental leave, tuition support and training budgets.</li>
<li><b>Sign-on and relocation:</b> one-time payments, often with repayment terms if you leave early.</li></ul>
<h2>How to research a fair range</h2>
<p>Start with postings: in places that require pay transparency, the posted range tells you what the company expects to
pay across the level. Compare similar titles at similar companies in the same region. Use professional society salary
surveys, public data from government labour statistics, and conversations with people in the field. Treat anonymous
online figures with caution, because they are self-reported and often skewed.</p>
<h2>Startups versus established companies</h2>
<p>Startups may offer lower base pay with more equity and broader responsibility; established companies offer steadier
pay, formal benefits and clearer ladders. Equity at an early-stage company may end up worth a great deal or nothing. Decide
how much risk suits your finances and your stage of life.</p>
<h2>Negotiating</h2>
<ol><li><b>Wait for the offer.</b> Early in the process, give a range based on your research rather than a single number.</li>
<li><b>Know your priorities.</b> Pay, title, flexibility, development and start date can all be negotiated.</li>
<li><b>Ask in a collaborative tone.</b> For example: "I'm excited about the role. Based on my experience with X and the
range for similar roles, I was hoping for Y. Is there flexibility?"</li>
<li><b>Get it in writing</b> and read the details on bonus, equity and notice periods.</li></ol>
<h2>Level matters as much as pay</h2>
<p>A step up in level changes your pay for years afterwards. If you have experience that fits the level above the
posting, say so, and ask whether the company considers candidates at that level.</p>"""),

("regulatory-alphabet-clia-cap-gmp-glp", "CLIA, CAP, GMP, GLP: the regulatory alphabet explained for job seekers",
 "What each acronym means and what working under it feels like day to day.",
 """<p>Postings in diagnostics, drug development and manufacturing use acronyms that can look intimidating. Each describes a
set of rules that exist to protect patients and ensure that results can be trusted. You do not need to be an expert to apply,
but understanding the vocabulary helps you read postings and prepare for interviews.</p>
<h2>CLIA</h2>
<p>The Clinical Laboratory Improvement Amendments set United States federal standards for laboratories that test human
samples to inform patient care. A CLIA-certified laboratory follows rules on personnel qualifications, quality control,
proficiency testing and record keeping. Working in such a laboratory means documented procedures, trained and competent
staff, and review of results before release.</p>
<h2>CAP</h2>
<p>The College of American Pathologists runs an accreditation program with detailed checklists that go beyond the basic
legal requirements. Laboratories prepare for inspections, so you may see postings mentioning inspection readiness, audit
support and corrective actions.</p>
<h2>ISO 15189 and other standards</h2>
<p>ISO 15189 is an international standard for the quality and competence of medical laboratories. Some employers hold it
in addition to, or instead of, other accreditation, particularly outside the United States.</p>
<h2>GMP</h2>
<p>Good Manufacturing Practice describes how medicines and some devices must be made: controlled facilities, trained
personnel, validated equipment, batch records and traceability of materials. Work under GMP involves gowning,
meticulous documentation and a "document it or it did not happen" culture. Roles include manufacturing associates,
quality control analysts, quality assurance reviewers and validation engineers.</p>
<h2>GLP</h2>
<p>Good Laboratory Practice governs non-clinical safety studies submitted to regulators. It stresses study plans,
traceable data, independent quality assurance and archiving. Roles include study directors, toxicologists, histology and
pathology staff, and quality assurance auditors.</p>
<h2>GCP</h2>
<p>Good Clinical Practice covers clinical trials: protecting participants, ensuring data integrity and following the protocol.
Clinical research associates, coordinators, monitors and data managers work under it.</p>
<h2>Electronic records and data integrity</h2>
<p>Regulations on electronic records and signatures require that systems track who changed what and when. A common
principle is that data should be attributable, legible, contemporaneous, original and accurate. If you are a
programmer or scientist, expect version control, validation of software and change approval.</p>
<h2>How to talk about it in an interview</h2>
<p>If you lack direct experience, describe related habits: careful notebooks, following written procedures, reporting
deviations, and willingness to be reviewed. Express interest in learning the framework and name one or two courses you
plan to take.</p>"""),

("sequencing-technologies-for-job-seekers", "Sequencing technologies explained for job seekers",
 "Short reads, long reads, single cells and what each means for the jobs you will see.",
 """<p>Genomics job postings list platforms and methods by name. Knowing what each does helps you understand what the work is
and which of your skills transfer.</p>
<h2>Short-read sequencing</h2>
<p>Short-read platforms produce hundreds of millions of reads of roughly 50 to 300 bases with high accuracy and low cost per
base. They dominate clinical testing, tumour profiling, exome and genome sequencing, and expression studies. Jobs
mention library preparation, hybrid capture, amplicon panels, flow cells and demultiplexing. The bioinformatics side
involves alignment, variant calling and annotation.</p>
<h2>Long-read sequencing</h2>
<p>Long-read platforms read thousands to millions of bases in a single molecule. They resolve repeats, structural
variants and complex regions and can detect some DNA modifications directly. Postings mention high-molecular-weight DNA
extraction, long-read library preparation, assembly and structural-variant analysis. Accuracy and cost have improved
quickly, and more clinical groups are adopting them.</p>
<h2>Single-cell and spatial methods</h2>
<p>Single-cell methods measure RNA, accessible chromatin or proteins in individual cells, and spatial methods preserve
where in a tissue each measurement came from. They are central to immunology, oncology and developmental biology. Roles
involve tissue dissociation, microfluidic or plate-based workflows, and analysis with clustering, trajectory and
integration methods.</p>
<h2>Targeted and amplicon sequencing</h2>
<p>Targeted panels capture a defined set of genes. They are cost-effective, achieve high depth, and are the workhorse of
many cancer and inherited-disease tests. Deep sequencing is used to detect rare variants, for example in minimal residual
disease monitoring and circulating tumour DNA.</p>
<h2>Digital PCR, arrays and mass spectrometry</h2>
<p>Not everything is sequencing. Digital PCR gives absolute counts of target molecules, arrays measure many markers
cheaply, and mass spectrometry profiles proteins and metabolites. Many employers combine methods, so breadth is valuable.</p>
<h2>Skills that transfer across platforms</h2>
<ul><li>Careful sample handling and tracking.</li>
<li>Understanding quality metrics such as yield, complexity, coverage and error rates.</li>
<li>Troubleshooting failed libraries.</li>
<li>Reading instrument and software documentation.</li>
<li>Analysing data with Python, R and the command line.</li></ul>
<h2>Learning more</h2>
<p>Manufacturers publish technical notes and application guides, and many universities offer short courses. Hands-on
experience in a core facility, even as a volunteer or intern, is the fastest way to learn.</p>"""),

("changing-careers-into-biotech", "Changing careers into biotech from software, finance, healthcare or another field",
 "Which skills carry over, which gaps to close and how to present your story.",
 """<p>Biotech hires many people who did not start there. The industry needs software engineers, data scientists, project
managers, finance and legal professionals, nurses, pharmacists and operations experts alongside laboratory scientists.</p>
<h2>From software and data</h2>
<p>Computational biology, bioinformatics engineering, clinical data platforms, laboratory automation and machine learning
for drug discovery all need strong software skills. Close the biology gap with an introductory course in molecular
biology and genomics, and build a project using public biological data. Explain in your cover note why the problem
interests you and what you would build first.</p>
<h2>From healthcare</h2>
<p>Nurses, pharmacists, technologists and clinicians are valued in clinical development, medical affairs, patient
advocacy, clinical operations and diagnostic laboratories. Your understanding of patients and clinical workflows is
something that scientists often lack. Learn the vocabulary of trials and regulation, and look at roles such as clinical
research associate, medical science liaison and clinical scientist.</p>
<h2>From finance, consulting or law</h2>
<p>Business development, corporate strategy, finance, intellectual property and regulatory affairs roles exist in every
company of size. A short course in the basics of drug development or diagnostics, plus a clear sense of which part of the
business you want to support, will make your application credible.</p>
<h2>From manufacturing or engineering</h2>
<p>Process engineers, quality professionals and supply-chain staff from other regulated industries transfer well to
biomanufacturing and medical devices. Emphasise your experience with validation, statistical process control and
documentation.</p>
<h2>Presenting your story</h2>
<ol><li>Open with a summary that names the role you want and the strengths you bring.</li>
<li>Translate achievements into terms the new field understands.</li>
<li>Show early steps: a course, a project, a conversation with someone in the field.</li>
<li>Be honest about the gap and say how you will close it.</li></ol>
<h2>Making contact</h2>
<p>Ask for short conversations with people in roles you want. Ask what they do, what they wish they had known and who else to
speak with. These conversations produce better advice than any article and often lead to referrals.</p>"""),

("cro-and-cdmo-careers", "Contract research and manufacturing organisations: a way into the industry",
 "What CROs and CDMOs do, the roles they hire and how they compare with working at a drug developer.",
 """<p>Many biotech and pharmaceutical companies outsource work to specialist service providers. Contract research
organisations (CROs) run studies and assays; contract development and manufacturing organisations (CDMOs) develop and
make products for clients. They are among the largest employers in the sector and often the most accessible first job.</p>
<h2>What CROs do</h2>
<p>CROs run clinical trials, laboratory testing, bioanalysis, toxicology studies, genomics services and data management on
behalf of sponsors. Roles include clinical research associates, project managers, laboratory analysts, study directors,
biostatisticians and programmers, and business development staff.</p>
<h2>What CDMOs do</h2>
<p>CDMOs develop manufacturing processes, run analytical methods and make clinical and commercial batches. Roles
include process development scientists, manufacturing associates, quality control analysts, quality assurance staff,
engineers and supply-chain specialists.</p>
<h2>The upside</h2>
<ul><li>Exposure to many projects, techniques and clients, which builds skills quickly.</li>
<li>Frequent hiring at all levels, including entry level.</li>
<li>Clear procedures and training, especially in regulated work.</li>
<li>Strong preparation for later moves to sponsor companies.</li></ul>
<h2>The trade-offs</h2>
<ul><li>You serve client priorities and timelines, so your work can shift quickly.</li>
<li>You may not see a project from discovery through to approval.</li>
<li>Utilisation targets can mean pressure to bill time.</li></ul>
<h2>How to choose</h2>
<p>Ask about turnover, how projects are assigned, how promotions work and how many clients you would support. If you want to
learn broadly and quickly, a service provider can be ideal. If you want to own a single program from start to finish, a
product company may suit you better.</p>
<h2>Finding openings</h2>
<p>Search for the terms "CRO", "CDMO", "contract", "bioanalytical", "process development" and "clinical operations" with a
location. Postings from these companies appear throughout this site's listings.</p>"""),

("cell-and-gene-therapy-careers", "Careers in cell and gene therapy",
 "A fast-growing area with distinctive roles in process development, manufacturing and quality.",
 """<p>Cell and gene therapies modify a patient's own cells or deliver genetic material to treat disease. They are
manufactured rather than synthesised, so the workforce looks different from that of a small-molecule drug company.</p>
<h2>The main stages of work</h2>
<ul><li><b>Research and discovery:</b> designing vectors, editing tools or engineered cells and testing them in models.</li>
<li><b>Process development:</b> turning a laboratory method into a reproducible process that can be scaled.</li>
<li><b>Analytical development:</b> building assays that show potency, purity, identity and safety.</li>
<li><b>Manufacturing:</b> making clinical and commercial batches in clean rooms, often in small, patient-specific lots.</li>
<li><b>Quality:</b> reviewing records, releasing batches and managing deviations.</li>
<li><b>Clinical and supply chain:</b> coordinating patient collection, shipping, infusion and follow-up.</li></ul>
<h2>Skills employers want</h2>
<p>Aseptic technique and cell culture are valued in manufacturing and process development roles. Flow cytometry,
molecular assays, sequencing and digital PCR matter in analytical work. Experience with bioreactors and chromatography
is useful for vector production. Regulatory knowledge, documentation habits and project management are valued
everywhere.</p>
<h2>Working conditions</h2>
<p>Manufacturing suites are controlled environments with gowning and scheduled shifts. Patient-specific products
may need weekend and holiday coverage. The work has a sense of urgency because a patient is waiting.</p>
<h2>Entry points</h2>
<p>Manufacturing associate and technician roles are common first jobs, as are analyst roles in quality control. People with
laboratory experience in immunology, virology or cell biology can move into process or analytical development. Software
and automation engineers support the growing digital side.</p>
<h2>Risks and realities</h2>
<p>The field is young, and companies can raise and lose funding quickly. Look at a company's funding, clinical stage and
partners, and ask how long its runway is.</p>"""),

("startup-or-big-pharma", "Startup or large company? How to choose your first or next biotech employer",
 "A practical framework for comparing risk, learning, pay and stability.",
 """<p>Early in a career, the type of employer can shape the skills you build and the contacts you make. Neither choice is
better in general; they suit different priorities.</p>
<h2>What a startup offers</h2>
<ul><li>Broad responsibility and a fast pace of learning.</li>
<li>Direct access to leaders and decision makers.</li>
<li>Equity that may become valuable if the company succeeds.</li>
<li>Flexibility in how work gets done.</li></ul>
<h2>What a startup risks</h2>
<ul><li>Funding can run out, leading to layoffs or closure.</li>
<li>Processes and training may be informal.</li>
<li>Roles shift as priorities change.</li>
<li>Benefits and pay may be thinner than at larger firms.</li></ul>
<h2>What a large company offers</h2>
<ul><li>Structured training, mentors and clear ladders.</li>
<li>Stable pay, benefits and resources.</li>
<li>Specialised roles that let you deepen expertise.</li>
<li>A recognised name on your resume.</li></ul>
<h2>What a large company risks</h2>
<ul><li>Narrower scope and slower decisions.</li>
<li>Reorganisations that change teams and priorities.</li>
<li>Less visibility for individual contributions.</li></ul>
<h2>Questions to ask any employer</h2>
<ol><li>How is the company funded, and how long is the runway?</li>
<li>What milestones are expected in the next twelve months?</li>
<li>How low is turnover on this team, and why did the last person leave?</li>
<li>What will I learn in the first year, and who will teach me?</li>
<li>How are promotions decided?</li></ol>
<h2>Mid-sized and service companies</h2>
<p>Do not overlook mid-sized companies and contract service providers. They often combine structure with real
responsibility, and they hire steadily.</p>
<h2>A simple decision rule</h2>
<p>Early in your career, choose where you will learn the most from good mentors. Later, choose where your skills have the most
impact and where the pay, risk and lifestyle fit your life.</p>"""),

("networking-in-biotech", "Networking in biotech without feeling awkward",
 "Practical ways to meet people, ask for advice and turn contacts into interviews.",
 """<p>Many biotech jobs are filled through referrals, because hiring managers trust people who are recommended by
colleagues. Networking is simply meeting people in your field and being useful to them. It does not need to feel pushy.</p>
<h2>Start with people you already know</h2>
<p>Former supervisors, classmates, lab mates, professors and alumni from your school are your warmest contacts. Tell
them what you are looking for in one or two sentences and ask whether they know anyone who works in that area.</p>
<h2>Informational conversations</h2>
<p>Ask for 20 minutes to learn about someone's work, not for a job. Prepare three questions, such as how they got into
their role, what they would do differently and what skills matter most. Send a thank-you note and, a month later, a short
update on what you did with their advice.</p>
<h2>Where to meet people</h2>
<ul><li>Conferences and local meetings of scientific societies. Volunteer or present a poster to make introductions easier.</li>
<li>Alumni networks and university career events.</li>
<li>Professional networking sites, where thoughtful comments on posts or a brief, specific message work better than
generic requests.</li>
<li>Seminars and company open houses in biotech hubs.</li></ul>
<h2>Writing a good message</h2>
<p>Keep it brief and specific: who you are, why you are writing to them, what you would like to ask, and how little of
their time it needs. Mention a shared connection or something you read of theirs. Avoid sending your resume unasked.</p>
<h2>Turning contacts into interviews</h2>
<p>When you find an opening that fits, tell your contact, ask whether they would be comfortable sharing it with the hiring
manager, and give them a short summary of why you are a fit. Referred candidates are often read first.</p>
<h2>Give back</h2>
<p>Share job postings, introduce people and offer help where you can. A reputation for being generous and reliable
lasts longer than any single job search.</p>"""),

("job-searching-when-hiring-slows", "Job searching when biotech hiring slows down",
 "How to stay productive, widen your options and use the time well when openings are scarce.",
 """<p>Biotech hiring follows funding cycles. When money gets tighter, companies delay hiring, restructure or close, and
candidates face more competition. A slowdown is difficult, but a methodical search still works.</p>
<h2>Widen your target</h2>
<ul><li>Look at neighbouring roles that use your skills, such as quality, regulatory, field application, operations or data.</li>
<li>Consider contract service providers, academic cores and hospital laboratories, which often hire steadily.</li>
<li>Include regions outside the largest hubs and hybrid roles.</li>
<li>Consider contract or temporary work, which can lead to permanent roles and keeps your skills current.</li></ul>
<h2>Check the health of employers</h2>
<p>Look at a company's recent funding, clinical milestones, partnerships and news. A company with a long runway can be a
safer choice than a better-known firm in difficulty. Ask in interviews how the company plans to fund its next stage.</p>
<h2>Use the time to build</h2>
<ul><li>Complete a certificate or short course in an area employers ask for.</li>
<li>Publish a project on public data or write up a method.</li>
<li>Volunteer in a laboratory or mentor students.</li>
<li>Update your resume and make a list of tailored versions.</li></ul>
<h2>Keep a routine</h2>
<p>Set weekly goals: applications sent, conversations held, skills practised. Track them in a simple spreadsheet. A
steady routine helps you stay motivated and shows what is working.</p>
<h2>Explaining a gap or layoff</h2>
<p>Be brief and factual: the company reduced its team, you completed a course and a project, and you are looking for the
next role. Hiring managers know that layoffs have been common and rarely hold them against candidates.</p>
<h2>Protect your well-being</h2>
<p>A long search is stressful. Talk to friends and mentors, keep to healthy habits and seek support if you feel
overwhelmed. Many people in the field have been through the same experience and are willing to help.</p>"""),
]
