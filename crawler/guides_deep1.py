"""Long-form sections, part 1. Link tokens: [[g:slug|text]] guide, [[f:field|text]] job-search landing page,
[[s:terms|text]] search on the home page, [[x:url|text]] outside source. {FIG0}, {FIG1}: this guide's figures."""
from guide_art import flow, ladder, bars, timeline, cards, callout, checklist

ART = {}
DEEP = {}

# ------------------------------------------------------------------ how to read a posting
ART["how-to-read-a-biotech-job-posting"] = [
    ladder([("Research Associate I-III", "Runs protocols, keeps records, learns instruments"),
            ("Scientist I-III", "Designs experiments, interprets data, writes reports"),
            ("Senior / Principal Scientist", "Leads projects, mentors, sets technical direction"),
            ("Associate Director / Director", "Owns a program, budget and a team")],
           "A typical research ladder. The number or level in a title is the most useful clue to expected experience."),
    flow([("Read", "Title, level, team and location"), ("Sort", "Must-haves versus nice-to-haves"),
          ("Match", "Map each must-have to your resume"), ("Tailor", "Rewrite your top third"),
          ("Apply", "Use the employer's own page"), ("Follow up", "Two weeks later, one short note")],
         "A repeatable routine for each application.", per_row=3),
]
DEEP["how-to-read-a-biotech-job-posting"] = """
{FIG0}
<h2>The anatomy of a posting</h2>
<p>Almost every posting is built from the same blocks, and each block answers a different question. Knowing which block you
are reading lets you decide what to trust and what to discount.</p>
<ul><li><b>Headline and level.</b> Tells you the function and rank. Check whether the title contains a Roman numeral, a "Senior"
or a "Lead", and whether the department is named.</li>
<li><b>Summary paragraph.</b> Written by human resources or the hiring manager to sell the job. It is the best place to learn what
the team actually produces.</li>
<li><b>Responsibilities.</b> A list of verbs. The first three bullets usually describe the real job; later ones are padding.</li>
<li><b>Qualifications.</b> Split into required and preferred. Required items are used to screen applications; preferred items break ties.</li>
<li><b>Compensation and benefits.</b> Present in a growing number of postings, because several states require pay ranges.</li>
<li><b>Equal opportunity statement and legal text.</b> Standard and not worth reading closely, except lines about
background checks, vaccination or drug screening, which can matter for clinical settings.</li></ul>
<h2>Decoding responsibilities</h2>
<p>Look at the verbs and what follows them. "Execute assays according to SOPs" describes technician-level work. "Develop, optimise and
validate assays" describes scientist-level work. "Define the assay strategy and review data from the team" describes a leadership role.
A posting that mixes all three is either a small team where one person does everything or a poorly written description; the
interview will tell you which.</p>
<p>Also notice what is missing. If a posting for a diagnostic laboratory never mentions regulatory frameworks, the company may be a
research-use-only business. If a data role never mentions the data type, ask what the data are and how large they are.</p>
<h2>Qualifications: how strict are they really?</h2>
<p>Hiring managers generally write the requirements around the person who left, or around an ideal they have imagined. Studies of
how people read job ads, including widely reported research on gender differences in applying, suggest that many candidates screen
themselves out too early. A practical rule is to apply when you meet about two thirds of the required items and can explain how
you would learn the rest, provided no legal or safety requirement (a licence, a clearance or a degree demanded by law) is missing.</p>
<p>Degrees deserve a closer look. "PhD required" is firm for roles that lead research or sign off on clinical results. "Bachelor's
degree or equivalent experience" signals real flexibility. "Master's degree preferred" almost always means a bachelor's degree with
solid experience is acceptable.</p>
<h2>Years of experience</h2>
<p>Years are a proxy for independence. A posting that asks for "3 to 5 years" is describing a person who can be handed a project and
work without daily supervision. If you have fewer years but a strong project record, say so concretely. If you have many more years,
check whether the role is really below your level; overqualified applicants are sometimes screened out, and you may prefer a more
senior opening. You can compare levels across employers by using the search filters on the [[s:senior|home page]].</p>
<h2>Technical keywords and how they are used</h2>
<p>Recruiters and applicant-tracking systems search for exact terms. If the posting says "next-generation sequencing", use that phrase
rather than only "NGS", and use both if you have room. Mirror the spelling of tools and platforms (for example "Python" and "R", "Illumina
sequencing", "digital PCR"). Do not claim a tool you cannot discuss, because the first technical interview will probe it.</p>
<h2>Location, hybrid and remote language</h2>
<p>Postings use a handful of phrases for where you will work: "on site", "hybrid" (some days on site), "remote" (anywhere in a list
of states or the whole country) and "field-based" (travel to customers or sites). Some employers publish one posting for several
cities, so check the listed locations carefully. On this site the work arrangement is shown on each job when the employer states it, and you
can filter for remote roles in the filters panel. For more on flexible roles see [[g:remote-and-hybrid-work-in-biotech|remote and hybrid work in biotech]].</p>
<h2>Pay transparency</h2>
<p>Where a range is posted, read it as the whole span for the title, not a promise. Lower portions are for people who meet the minimum, and
upper portions are for people with experience beyond the requirements. A range of unusual width can mean the employer will hire at several
levels, so ask which level the team has in mind. For negotiating, see [[g:biotech-pay-and-negotiation|pay and negotiation]].</p>
<h2>Is the posting real?</h2>
<p>Occasionally a posting is stale, a duplicate, or a "talent pool" listing that is not tied to an open role. Signs include an old
posting date, wording copied from several other roles, and no named location or team. Because this site reads postings directly
from employers' own career pages, you will see the employer's current list, but a role can still be on hold. A polite email to the
recruiter, or a note when you apply, can clarify.</p>
<p>Scams exist too, mostly on large open job sites: requests for payment, bank details or a Social Security number before an offer, and
interviews held only by text message. Legitimate employers do not ask you to pay for equipment or a background check up front.
The US Federal Trade Commission's guidance on job scams is a useful reference: [[x:https://consumer.ftc.gov/articles/job-scams|FTC: job scams]].</p>
<h2>Three postings, read closely</h2>
<p><b>"Research Associate II, Molecular Biology".</b> Level II, so roughly two to four years or a master's degree. Molecular biology plus a named
team suggests bench work with PCR, cloning or sequencing preparation. Expect protocols, notebooks and some independence in planning
a week's work.</p>
<p><b>"Senior Bioinformatics Scientist, Clinical Genomics".</b> "Senior" means you own pipelines and mentor others. "Clinical" means validated
software, change control and documentation. Check for words such as "CLIA", "validation" and "reporting". See [[g:bioinformatics-careers|bioinformatics careers]]
and [[g:clinical-genomics-and-diagnostics-careers|clinical genomics careers]].</p>
<p><b>"Field Application Scientist".</b> This is a customer-facing technical job: travel, demonstrations, troubleshooting at customer sites
and training. Bench skill matters, but so do patience and communication. The pay often includes a bonus.</p>
{FIG1}
<h2>A one-page worksheet</h2>
<p>Before applying, write four lines on a sheet of paper: (1) the three duties that will fill most of the week, (2) the three required
skills you can prove with a story, (3) the one required skill you must learn, and (4) one question you would ask the hiring manager.
If you cannot fill in line 2, the role may be too far from your experience; if you cannot fill in line 1, you have not understood the job yet.</p>
""" + checklist("Quick checklist before you apply", [
    "Title level and function match what you want next.",
    "You can give an example for each required skill.",
    "The location, hybrid and travel terms work for you.",
    "You know the company's product, stage and funding.",
    "You applied through the employer's own page, with a resume tailored to the posting."])

# ------------------------------------------------------------------ career ladders
ART["biotech-career-ladders"] = [
    cards([("Research and development", ["Research Associate", "Scientist", "Senior and Principal Scientist", "Associate Director, Director"]),
           ("Clinical laboratory", ["Accessioner, Technician", "Laboratory Scientist", "Supervisor, Manager", "Laboratory Director"]),
           ("Data and software", ["Analyst", "Scientist or Engineer", "Senior, Staff, Principal", "Manager, Director"]),
           ("Clinical development", ["Coordinator", "Clinical Research Associate", "Trial Manager", "Operations Director"])],
          "Four common ladders. Names vary by company; the shape rarely does."),
    timeline([("Year 0", "Associate or analyst"), ("Years 2-4", "Scientist or senior associate"),
              ("Years 5-8", "Senior or lead"), ("Years 8-12", "Principal or manager"), ("Years 12+", "Director or fellow")],
             "A rough, illustrative timeline. Individual paths vary widely."),
]
DEEP["biotech-career-ladders"] = """
{FIG0}
<h2>Reading your own position</h2>
<p>The first useful exercise is to place yourself on a ladder honestly. Look at three or four postings one level above yours and
list the verbs. If most describe things you already do without supervision, you are probably ready to apply. If most describe things
you have only observed, you need more time or a deliberate stretch project. [[s:scientist|Searching a level above yours]] on this site is a quick way to see
what employers expect at the next step.</p>
<h2>Research and development in detail</h2>
<p><b>Research associate.</b> The base of the ladder. You carry out experiments designed by others, keep careful notebooks, maintain
reagents and learn the lab's instruments. Reliability and technique matter most. Many people stay at this level for two to four years, and a
promotion to senior associate often reflects taking responsibility for a method or a piece of equipment.</p>
<p><b>Scientist.</b> You stop being handed protocols and start proposing them. You choose controls, plan sample numbers, interpret
results and present to the team. Scientists often supervise associates. At many companies the scientist ladder has three internal
levels, and a doctorate is common but not universal.</p>
<p><b>Senior and principal scientist.</b> You lead a project or a method area. You decide what to test, resolve disagreements about data
and represent your work to other functions such as regulatory and manufacturing. Principal-level roles are often individual-contributor
positions with influence but no direct reports.</p>
<p><b>Associate director and director.</b> You are accountable for a program, a budget and a group. The job changes from doing science to
deciding what science gets done, recruiting, managing conflict and explaining priorities upward. Some leaders find this deeply satisfying;
others miss the bench. That is why a technical track is valuable.</p>
<h2>Clinical laboratory and diagnostics</h2>
<p>Diagnostic laboratories are organised around accuracy, throughput and legal responsibility. An entry-level accessioner or
technician learns the sample workflow. A laboratory scientist or technologist performs tests, interprets quality control and releases results under
supervision. Supervisors and managers handle staffing, scheduling and inspections. The laboratory director is legally responsible for the
quality of testing. Alongside this ladder runs a quality and regulatory ladder, and a development ladder for people who build new tests.
Our guides on [[g:clinical-genomics-and-diagnostics-careers|clinical genomics careers]] and
[[g:understanding-diagnostics-lab-job-titles|diagnostics lab job titles]] go into more detail, and you can browse
[[f:clinical-lab|clinical laboratory jobs]] directly.</p>
<h2>Data, software and computational roles</h2>
<p>Computational roles follow technology-company ladders: analyst or engineer, senior, staff, principal, then manager or director. Promotion
depends on scope and independence. A junior analyst runs analyses defined by others. A senior scientist designs the analysis and teaches the
team to interpret it. A staff or principal engineer shapes architecture across several teams. See [[g:bioinformatics-careers|bioinformatics careers]]
and [[f:bioinformatics-computational-biology|current computational biology jobs]].</p>
<h2>Clinical development, regulatory and medical roles</h2>
<p>Clinical development is the part of a company that tests a product in people. Coordinators and associates handle the day-to-day of
trials. Clinical research associates visit sites, check records and keep the study compliant. Trial managers plan and run studies, and
directors oversee programs. Regulatory affairs staff write and manage submissions to agencies; medical affairs staff discuss the science with
physicians. These roles often require advanced degrees at senior levels, but nurses, pharmacists and experienced laboratory staff move in at all
levels. Browse [[f:clinical-development|clinical development jobs]] and [[f:regulatory-medical|regulatory and medical jobs]].</p>
<h2>Manufacturing and quality</h2>
<p>Manufacturing associates run processes in controlled environments. Senior associates and shift leads coordinate the floor. Supervisors and
managers schedule, hire and resolve deviations. In parallel, quality control analysts test products and quality assurance specialists
review records and release batches. These ladders reward procedural care, and they lead into validation, process engineering and operations leadership.
See [[f:manufacturing-quality|manufacturing and quality jobs]].</p>
<h2>Commercial and customer-facing roles</h2>
<p>Field application scientists, technical support specialists, sales representatives, marketing managers and business developers form a
commercial ladder. Many people move to it from the bench after three to eight years. Pay often includes variable compensation, travel is
common, and success depends on explaining technology clearly. [[f:sales-field|Sales and field jobs]] are plentiful in tools and diagnostics companies.</p>
{FIG1}
<h2>Lateral moves that pay off</h2>
<ul><li><b>Bench to quality.</b> Your hands-on knowledge makes you a credible auditor and trainer.</li>
<li><b>Bench to field application.</b> Customers value someone who has run the experiment.</li>
<li><b>Analyst to data engineer.</b> Learn production practices such as testing and monitoring.</li>
<li><b>Coordinator to clinical research associate.</b> Add monitoring and travel.</li>
<li><b>Scientist to project management.</b> Use your planning skills to run programs.</li></ul>
<h2>How to be promoted</h2>
<p>Promotion usually follows evidence that you already operate at the next level. Keep a running list of results, improvements you made,
people you trained and problems you solved. Ask your manager what the next level requires and request a written development plan. If the
organisation cannot describe the criteria, that is itself information.</p>
<h2>When to change employers</h2>
<p>Internal promotion is slower in some companies than in others. If you have met the next level's criteria for a year and the path is
blocked, an external move often brings a title and pay step at once. Do it for a reason you can explain to the next employer, for example
broader scope or a new technology, and not only for a bigger number.</p>
<h2>Further reading</h2>
<p>The US Bureau of Labor Statistics describes typical education, duties and outlook for many roles in its Occupational Outlook Handbook:
[[x:https://www.bls.gov/ooh/life-physical-and-social-science/home.htm|life, physical and social science occupations]].</p>
"""

# ------------------------------------------------------------------ bioinformatics
ART["bioinformatics-careers"] = [
    flow([("Samples", "Blood, tissue or cultures"), ("Sequencer", "Reads DNA or RNA"), ("Raw data", "FASTQ files, quality checks"),
          ("Alignment", "Reads placed on a genome"), ("Variant calls", "Differences found and filtered"),
          ("Interpretation", "Annotation, review, report")],
         "Where a bioinformatician sits in a sequencing workflow.", per_row=3),
    bars([("Python", 95), ("Linux command line", 90), ("R", 70), ("Git / version control", 75), ("Workflow managers", 55), ("Cloud platforms", 50)],
         "Illustrative relative frequency of skills in computational biology postings (not measured data).", unit=""),
]
DEEP["bioinformatics-careers"] = """
{FIG0}
<h2>What the work actually looks like</h2>
<p>Bioinformatics is rarely one job. In a clinical laboratory a bioinformatician maintains a validated pipeline, investigates samples that
fail quality thresholds and supports reporting. In a drug-discovery company the work might be analysing expression and screening data
for target selection. In a research institute it might be developing a new method and publishing it. In a software company serving
biology it is closer to product engineering. Reading several postings and noting the verbs is the fastest way to find the version you want.
You can start with the current [[f:bioinformatics-computational-biology|bioinformatics and computational biology jobs]] and
[[f:ai-ml-data-science|AI, machine-learning and data science jobs]] on this site.</p>
<h2>The skills ladder</h2>
<p><b>Level 1: Use tools.</b> You can run established tools on well-formed data and check that results look sensible. You can read documentation, handle
files and write short scripts.</p>
<p><b>Level 2: Build pipelines.</b> You chain tools into repeatable workflows, handle failures, use version control and write tests. You can explain every parameter
you chose.</p>
<p><b>Level 3: Design analyses.</b> You choose the statistical approach, find sources of bias such as batch effects, and evaluate performance with
appropriate controls. You mentor others.</p>
<p><b>Level 4: Set direction.</b> You decide which problems to solve, which platforms to adopt and how to validate them. You communicate with executives,
clinicians and regulators.</p>
{FIG1}
<h2>Building a portfolio that gets noticed</h2>
<p>Hiring managers read portfolios quickly. Make yours easy:</p>
<ol><li><b>Choose a public data set</b> from a source such as the NCBI Sequence Read Archive ([[x:https://www.ncbi.nlm.nih.gov/sra|SRA]]) or the
Gene Expression Omnibus ([[x:https://www.ncbi.nlm.nih.gov/geo/|GEO]]).</li>
<li><b>Ask a specific question</b>, such as which genes differ between two conditions, or how reliably a method detects low-frequency variants.</li>
<li><b>Write the pipeline</b> with a workflow manager and a container so it reruns anywhere.</li>
<li><b>Document it.</b> A readme with the question, data source, steps, results and limitations.</li>
<li><b>Show judgement.</b> Include a section on what could be wrong and what you would test next.</li></ol>
<p>Two or three small, clean projects beat one sprawling one. If you have thesis work, rewrite it as a portfolio piece with a clear statement of your
contribution.</p>
<h2>Statistics, the quiet differentiator</h2>
<p>Many candidates can run a tool; fewer can explain why a p-value is misleading when thousands of genes are tested, how a batch effect can mimic a
biological effect, or why a high-coverage region may still mislead. Review the basics: distributions, confidence intervals, multiple-testing correction, effect size,
experimental design and the difference between correlation and causation. A good habit is to plot the raw data before any model is applied.</p>
<h2>Specialisations and their vocabulary</h2>
<ul><li><b>Clinical genomics:</b> variant classification, population frequency databases, ACMG-style guidelines, validation and reporting. See
[[g:clinical-genomics-and-diagnostics-careers|careers in clinical genomics]].</li>
<li><b>Oncology and liquid biopsy:</b> somatic variant calling, low allele fractions, minimal residual disease, error suppression and molecular barcodes.</li>
<li><b>Single-cell and spatial:</b> normalisation, clustering, trajectory inference and integration across batches.</li>
<li><b>Microbiome and metagenomics:</b> taxonomic classification, assembly and diversity metrics.</li>
<li><b>Population and statistical genetics:</b> association studies, heritability, imputation and polygenic scores.</li>
<li><b>Machine learning for biology:</b> representation learning, model validation, leakage and interpretability.</li></ul>
<p>Our [[g:sequencing-technologies-for-job-seekers|sequencing technologies guide]] explains the data each platform produces.</p>
<h2>Interview formats</h2>
<p><b>Take-home analysis.</b> You receive data and a question and have a few days. Reviewers look for clear structure, correct handling of obvious pitfalls and a
readable report. State your assumptions and limitations explicitly.</p>
<p><b>Live coding.</b> Expect modest problems, such as parsing a file format or computing a summary. Think aloud, test with small examples and handle edge cases.</p>
<p><b>Biology and data discussion.</b> You may be shown a plot and asked what you see and what you would check. Practise describing what is plotted, what is expected,
what is surprising and which controls you would add.</p>
<p><b>Behavioural.</b> You will be asked about collaboration, disagreement with a scientist and meeting a deadline with imperfect data. Prepare real stories.</p>
<h2>Tools worth knowing</h2>
<p>You do not need every tool, but learning one from each category shows you understand the landscape: a workflow manager (Nextflow or Snakemake), a container
system (Docker or Singularity), a notebook environment, a plotting library, a statistics environment such as R with common Bioconductor packages, and a
cloud platform. Community projects such as [[x:https://nf-co.re|nf-core]] publish curated pipelines you can read and learn from.</p>
<h2>Where to find mentors and practice</h2>
<p>Local meetups, society special-interest groups, open-source communities and online courses all provide a route. Open-source maintainers often welcome
documentation and test contributions, which are ideal first contributions. Many universities share course materials for genomics and statistics.</p>
<h2>Career paths from here</h2>
<p>From a bioinformatics scientist role, common next steps are senior scientist, then principal or manager. Some people move to product, to clinical informatics or
to data engineering. Others go deeper in methods. A technical track exists at many companies; ask about it. For more on ladders, see
[[g:biotech-career-ladders|career ladders in biotech]].</p>
""" + callout("Try this week", "Pick one public data set, write a three-sentence question about it, and sketch the first three steps you would take. Writing the plan "
              "is the hardest part and takes an hour.")

# ------------------------------------------------------------------ without a PhD
ART["biotech-jobs-without-a-phd"] = [
    cards([("Bachelor's degree", ["Research associate", "Quality control analyst", "Manufacturing associate", "Clinical research coordinator", "Laboratory technologist"]),
           ("Master's degree", ["Senior associate", "Scientist I or II", "Regulatory specialist", "Bioinformatics analyst", "Clinical scientist"]),
           ("PhD or equivalent", ["Scientist and principal scientist", "Laboratory director", "Research lead", "Medical science liaison", "Director roles"])],
          "Typical entry points by degree. Experience can move you up a column."),
]
DEEP["biotech-jobs-without-a-phd"] = """
{FIG0}
<h2>Why a doctorate is not the only door</h2>
<p>A doctorate trains you to lead independent research. Industry also needs people who run assays reliably, keep manufacturing on schedule, ensure that records are
accurate, monitor trials, support customers and manage projects. Many of these roles are open to people with a bachelor's degree and, in some cases, an
associate degree or a certificate plus experience. Employers value reliability and precision because mistakes in regulated work are costly.</p>
<h2>Roles, in more depth</h2>
<p><b>Research associate.</b> You support scientists by running experiments, preparing reagents and analysing routine data. Look for postings that list cell culture, PCR, ELISA,
Western blotting or library preparation. You can see current openings among the [[f:research-development|research and development jobs]].</p>
<p><b>Manufacturing associate.</b> You follow batch records to make products in controlled rooms. Training is part of the job, and many roles run in shifts.
See [[f:manufacturing-quality|manufacturing and quality jobs]].</p>
<p><b>Quality control analyst.</b> You test raw materials and products against specifications, record results and investigate out-of-specification findings.
Skills include chromatography, spectroscopy, microbiology and careful documentation.</p>
<p><b>Quality assurance specialist.</b> You review records, approve changes, manage deviations and prepare for audits. A good reader and writer thrives here.</p>
<p><b>Clinical laboratory scientist or technologist.</b> You run patient tests and release results. Requirements vary by state, and some states require a licence. Programmes
accredited by the National Accrediting Agency for Clinical Laboratory Sciences lead to certification: [[x:https://www.naacls.org|NAACLS]].</p>
<p><b>Clinical research coordinator or associate.</b> You manage participants, records and visits for trials, or you monitor trial sites. Professional organisations such as
[[x:https://www.acrpnet.org|ACRP]] and [[x:https://www.socra.org|SOCRA]] offer certification.</p>
<p><b>Regulatory or documentation specialist.</b> You prepare documents and track submissions. Strong writing is the main requirement.</p>
<p><b>Technical support and field roles.</b> You help customers use instruments. A few years at the bench help, and curiosity about instruments helps even more.</p>
<h2>Experience counts more than you think</h2>
<p>Employers read an internship, a co-op or a long undergraduate research project as evidence that you can work in a laboratory. Describe it as you would a job: techniques,
samples, instruments, results and responsibilities. Ask a supervisor for a reference. If you lack experience, volunteer in a university laboratory, take a
short-term technician position, or look for a [[g:biotech-internships-timeline|biotech internship]]. The [[s:intern|internships section]] of this site lists openings read from employers' pages.</p>
<h2>Skills that make a bachelor's degree stand out</h2>
<ul><li><b>Data skills.</b> Spreadsheet fluency, basic statistics and a little programming in Python or R help in almost every role.</li>
<li><b>Documentation.</b> Show that your notebooks and procedures are clear enough for someone else to follow.</li>
<li><b>Instrument skills.</b> Name instruments you have used and what you did with them.</li>
<li><b>Quality mindset.</b> Show that you read procedures, follow them and speak up about problems.</li>
<li><b>Communication.</b> Practise explaining a technique in plain language.</li></ul>
<h2>Advancing without a doctorate</h2>
<p>People with bachelor's or master's degrees reach senior and leadership roles in manufacturing, quality, operations and clinical operations, and many reach
scientist level through experience. To move up: document your improvements, volunteer for new methods, learn to train others and take a course when a skill gap appears.
Ask about tuition support. Some employers fund master's degrees in regulatory science, quality or bioinformatics.</p>
<h2>When a master's degree makes sense</h2>
<p>A master's degree can shorten the path to scientist-level roles and to regulatory and clinical positions. It makes the most sense when you have a target role that
requires it, when the programme has industry placements, and when the cost is manageable or an employer will help. Professional master's programmes in biotechnology,
bioinformatics, regulatory affairs and clinical research are designed for people entering industry.</p>
<h2>When a doctorate helps</h2>
<p>A doctorate is helpful for leading research, signing out clinical results at some levels, leading scientific programmes and certain medical affairs roles.
If you are unsure, work for a few years first. You will learn what you enjoy and your employer might support further study.</p>
<h2>Common worries, answered</h2>
<p><b>"Will employers prefer a PhD even for entry roles?"</b> For associate and technician roles, employers often prefer experienced people with a lower degree, because
doctorate holders may be overqualified and seek promotion quickly.</p>
<p><b>"Is there a pay ceiling?"</b> Pay generally rises with level and scope. People without doctorates earn well in quality, manufacturing, regulatory and operations leadership.
See [[g:biotech-pay-and-negotiation|pay and negotiation]].</p>
<p><b>"What if I have a non-science degree?"</b> Business, operations, finance, data, legal and regulatory roles exist across biotech. Read
[[g:changing-careers-into-biotech|changing careers into biotech]].</p>
<h2>Your first three months</h2>
<ol><li>Pick two target titles and read twenty postings for each. List the repeated requirements.</li>
<li>Fill the biggest gap with a course, a volunteer role or a project.</li>
<li>Set up an alert so that new postings reach you. See the "Set Up Email Alert" button on the [[s:|home page]].</li>
<li>Write a resume with a skills section that mirrors the postings.</li>
<li>Apply to five roles a week and follow up two weeks later.</li></ol>
<p>The [[g:thirty-day-biotech-job-search-plan|30-day job search plan]] turns this into a weekly schedule.</p>
"""

# ------------------------------------------------------------------ clinical genomics
ART["clinical-genomics-and-diagnostics-careers"] = [
    flow([("Accessioning", "Sample logged and checked"), ("Extraction", "DNA or RNA isolated"), ("Library prep", "Fragments tagged for the sequencer"),
          ("Sequencing", "Instrument run and quality control"), ("Analysis", "Pipeline, variant calling, filters"),
          ("Review", "Scientist interprets findings"), ("Report", "Director signs out"), ("Delivery", "Clinician receives result")],
         "How a sample becomes a report in a clinical genomics laboratory.", per_row=4),
]
DEEP["clinical-genomics-and-diagnostics-careers"] = """
{FIG0}
<h2>Why this corner of biotech is distinctive</h2>
<p>Clinical genomics is where research methods meet patient care. A result reaches a physician and affects a decision about treatment, so the laboratory must be
confident that the test works as described and that every sample is tracked from receipt to report. That shapes hiring: employers want people who are accurate and
comfortable with procedures, and who also enjoy solving technical problems. You can browse current openings in
[[f:clinical-lab|clinical laboratory jobs]] and [[s:genomic|genomics jobs]].</p>
<h2>The kinds of tests</h2>
<ul><li><b>Hereditary and rare disease testing.</b> Looks for inherited variants in panels, exomes or genomes.</li>
<li><b>Oncology tumour profiling.</b> Identifies mutations that guide treatment selection.</li>
<li><b>Liquid biopsy and monitoring.</b> Detects circulating tumour DNA or tracks minimal residual disease after treatment.</li>
<li><b>Pharmacogenomics.</b> Predicts how a patient will respond to drugs.</li>
<li><b>Prenatal and newborn screening.</b> Screens for conditions early.</li>
<li><b>Infectious disease sequencing.</b> Identifies pathogens and resistance patterns.</li></ul>
<p>Each has its own markets, regulations and vocabulary. Read postings in the area you like to see which technologies and terms are repeated.</p>
<h2>Roles in more detail</h2>
<p><b>Accessioning and sample management.</b> You check that tubes match requisitions, log them and route them to the right workflow. Attention to detail is critical: sample mix-ups
are among the most serious errors. This is a common entry-level step.</p>
<p><b>Laboratory technician or assistant.</b> You prepare reagents, run routine steps, maintain instruments and record everything.</p>
<p><b>Clinical laboratory scientist or technologist.</b> You perform tests and review results under the laboratory's quality system. State requirements vary, so check licensing rules for your
state. See [[x:https://www.ascls.org|ASCLS]] and [[x:https://www.ascp.org|ASCP]] for professional information and certification.</p>
<p><b>Research and development scientist.</b> You develop new assays: choose the chemistry, optimise conditions, test samples and write the validation plan. This role is closer to a
research environment but with strict documentation.</p>
<p><b>Validation scientist.</b> You plan and carry out studies that prove accuracy, precision, sensitivity, specificity and reproducibility before a test is offered.</p>
<p><b>Bioinformatics scientist or engineer.</b> You maintain the pipelines and software that turn sequencing data into variant calls and reports. See [[g:bioinformatics-careers|bioinformatics careers]].</p>
<p><b>Variant scientist or molecular geneticist.</b> You review variants, search literature and databases, classify findings and draft interpretations.</p>
<p><b>Genetic counsellor.</b> You help patients and clinicians understand results. Counsellors typically hold a master's degree and certification: [[x:https://www.nsgc.org|NSGC]].</p>
<p><b>Quality and regulatory.</b> You maintain procedures, run audits, investigate deviations and manage inspections. See [[g:regulatory-alphabet-clia-cap-gmp-glp|the regulatory alphabet]].</p>
<p><b>Laboratory manager and director.</b> You run operations, staffing and budgets. The director holds legal responsibility under federal rules.</p>
<h2>Rules that shape the work</h2>
<p>In the United States, laboratories that report patient results are regulated under the Clinical Laboratory Improvement Amendments. The Centers for Medicare and Medicaid Services
publish an overview: [[x:https://www.cms.gov/medicare/quality/clinical-laboratory-improvement-amendments|CMS: CLIA]]. Many laboratories also pursue accreditation by the College of American
Pathologists ([[x:https://www.cap.org|CAP]]). Tests sold as kits are regulated by the Food and Drug Administration ([[x:https://www.fda.gov|FDA]]). Laboratories may also need state licences,
and New York has its own approval programme.</p>
<h2>Validation, in plain terms</h2>
<p>Before a test is used for patients, the laboratory shows that it is <b>accurate</b> (agrees with a reference), <b>precise</b> (gives consistent results on repeat), <b>sensitive</b> (detects what it should),
<b>specific</b> (does not detect what it should not) and <b>robust</b> (survives small changes in conditions). It also defines its limit of detection and its reportable range. Afterward, any change to a reagent,
instrument or software goes through documented review. Being comfortable with that rigour is a major hiring criterion.</p>
<h2>What hiring teams look for</h2>
<ul><li>Careful technique and evidence of consistency, such as long experiments with many replicates.</li>
<li>Experience with sequencing workflows or related molecular methods.</li>
<li>Comfort with documentation, SOPs and audits.</li>
<li>Curiosity about why a run failed and how to prevent it.</li>
<li>Communication with clinicians, customers and colleagues.</li></ul>
<h2>Getting started</h2>
<ol><li>If you are a student, look for [[g:biotech-internships-timeline|internships]] at diagnostic companies and hospital laboratories.</li>
<li>If you have a science degree, apply for technician, accessioning or research associate roles, then move to technologist or scientist roles.</li>
<li>If you have computing skills, apply for pipeline and data roles and learn the clinical context.</li>
<li>If you come from nursing or clinical practice, consider clinical specialist, client services and clinical scientist roles.</li></ol>
<h2>Trends to watch</h2>
<p>Multi-cancer early detection, minimal residual disease, long-read sequencing for hard-to-sequence regions, rapid genome sequencing for critically ill infants, expanded newborn screening,
automation of library preparation and cloud-based analysis are all creating roles. Long-term, expect more demand for automation engineers, data engineers, regulatory specialists and
clinical informatics experts alongside bench roles.</p>
<h2>Questions to ask in an interview</h2>
<ul><li>Which tests do you run, and what volume?</li>
<li>How do you handle a failed run or a sample mix-up?</li>
<li>How long does validation of a new test take here?</li>
<li>How are bioinformatics changes reviewed and released?</li>
<li>What does career growth look like for technologists and scientists?</li></ul>
""" + checklist("Skills to put on your resume", [
    "Named sequencing or PCR platforms and the steps you handled", "Number of samples and runs you processed", "Quality control metrics you tracked",
    "Documentation you wrote or reviewed", "Any audit or inspection you supported"])

# ------------------------------------------------------------------ resume
ART["industry-resume-from-academic-cv"] = [
    cards([("Academic CV", ["Four to twenty pages", "Lists every paper, poster and grant", "Organised by category", "Written for peers who know your field"]),
           ("Industry resume", ["One or two pages", "Selects the most relevant work", "Organised by impact and skills", "Written for a manager scanning in seconds"])],
          "The same career, two audiences."),
]
DEEP["industry-resume-from-academic-cv"] = """
{FIG0}
<h2>Start from the audience</h2>
<p>A hiring manager in industry may open fifty applications for one position. They will probably spend less than a minute on yours before deciding whether to read more. The resume must
therefore make the top third of the first page persuasive. A recruiter will usually look for: the right level, relevant techniques, evidence of results and no red flags.
A hiring manager will look for the specific skills that they need now.</p>
<h2>A section-by-section blueprint</h2>
<p><b>Header.</b> Name, city and state, email, phone and one link: a professional profile or a code repository. Leave out photographs, birth dates and marital status.</p>
<p><b>Summary.</b> Two or three lines naming your field, your strongest methods and the type of role you want. Example: "Molecular biologist with eight years of experience in
next-generation sequencing assay development and validation, seeking a scientist role in clinical genomics."</p>
<p><b>Skills.</b> Group them: Laboratory (PCR, library preparation, cell culture), Instruments (named platforms), Computing (Python, R, SQL), Quality (SOPs, validation, audit support).
Include only what you can discuss.</p>
<p><b>Experience.</b> For each position: title, organisation, dates, and three to five bullets. Start each bullet with a verb and end with a result.</p>
<p><b>Education.</b> Degrees, institutions and years. Thesis titles are optional unless relevant.</p>
<p><b>Publications and patents.</b> The three to five most relevant, with a link to the full list.</p>
<p><b>Additional.</b> Certifications, relevant training, languages and leadership.</p>
<h2>Writing bullets that work</h2>
<p>A good bullet has an action, a scale and a result. Compare: "Responsible for PCR assays" with "Ran 400 PCR assays a month across five targets; cut failed runs from 12 percent to 4 percent
by changing the extraction protocol". The second tells a manager that you worked at volume, tracked quality and improved a process. If you do not know your numbers, estimate honestly
("about 40 samples a week").</p>
<p>Use strong verbs: designed, validated, optimised, automated, led, trained, documented, reduced, launched, analysed. Avoid weak phrases such as "helped with", "was involved in" and
"responsible for".</p>
<h2>Translating common academic items</h2>
<ul><li><b>Postdoctoral research:</b> describe projects as deliverables with timelines and collaborators.</li>
<li><b>Grant writing:</b> "Co-wrote proposals that secured funding" shows planning and communication.</li>
<li><b>Teaching assistant duties:</b> training and mentoring.</li>
<li><b>Core facility experience:</b> customer service and instrument expertise.</li>
<li><b>Conference talks:</b> communication to technical audiences.</li>
<li><b>Peer review:</b> critical evaluation and quality judgement.</li></ul>
<h2>Tailoring each application</h2>
<p>Copy the required skills from the posting, then check your resume line by line. Move the best-matching experience up, reorder the skills section, and change the summary. A tailored
resume takes fifteen minutes and substantially raises your chance of a reply. Read [[g:how-to-read-a-biotech-job-posting|how to read a biotech job posting]] to learn what to look for.</p>
<h2>Applicant tracking systems</h2>
<p>Many employers use software to collect and filter applications. To avoid problems: use standard headings (Experience, Education, Skills), a single-column layout, a common font,
no text in images, tables or text boxes, and a PDF or Word format as requested. Mirror the posting's wording for tools and techniques, and spell out abbreviations once.</p>
<h2>The cover note</h2>
<p>When allowed, write a short note of three paragraphs: why this company (one specific reason), what you bring (two examples that match the job) and what you want to do next. Keep it under 250 words.
If the application has no cover letter field, put the most important two sentences in the summary of your resume.</p>
<h2>Common mistakes</h2>
<ul><li>Twenty publications and no clear skill list.</li>
<li>Describing the question instead of your method and your result.</li>
<li>A summary that could apply to anybody.</li>
<li>Different formats for dates, fonts or bullets.</li>
<li>Skills that you list but cannot discuss.</li>
<li>Unexplained gaps. A single line is enough: "Career break for caregiving" or "Completed training in bioinformatics".</li></ul>
<h2>Before and after</h2>
<p><b>Before:</b> "Postdoctoral researcher studying DNA repair pathways in human cells."</p>
<p><b>After:</b> "Led a four-person project on DNA repair in human cells. Developed a CRISPR screening workflow that tested 6,000 guides, analysed sequencing data in Python, and presented findings to an
industry partner."</p>
<h2>Interviews and the resume</h2>
<p>Everything on your resume is a potential question. For each bullet, prepare a 60-second story: the situation, what you did, what happened and what you learned. Be ready to explain any
technique, number or tool. See [[g:biotech-interview-preparation|interview preparation]].</p>
<h2>Moving forward</h2>
<p>Update your resume every six months, even when you are not searching. It takes minutes to add a result while you remember it, and hours to reconstruct it later.
When you are ready, browse [[s:|current jobs]] and set up an alert for the roles you want.</p>
""" + checklist("Final check", ["One or two pages with consistent formatting", "Top third shows your level and key skills", "Each bullet has a verb and a result",
                               "Keywords from the posting appear where true", "No typos, and a PDF that opens correctly"])
