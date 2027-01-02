"""Appendices (worked examples, FAQ, mistakes) for guides, part 5. Appended after the main text."""
DEEP = {}
ART = {}

DEEP["how-to-read-a-biotech-job-posting"] = """
<h2>Frequently asked questions</h2>
<p><b>Should I apply if I meet only some requirements?</b> Yes, when you meet the core ones and can show how you would learn the rest. Do not apply when a legal requirement, such as a licence, is missing.</p>
<p><b>How long should I wait before assuming a posting is stale?</b> Many employers keep postings open for weeks or months. If the posted date is more than two months old and the role is still open, ask the recruiter; sometimes it is a standing opening.</p>
<p><b>What if the posting lists a pay range that seems too low?</b> Consider whether the range covers several levels. Ask which level the team has in mind, and compare with similar roles in [[s:|the search page]].</p>
<p><b>Do keywords really matter?</b> Yes, in two places: the automated filter that sorts applications and the human reader who scans for terms in the first thirty seconds. Use the same words as the posting where they are true.</p>
<p><b>Can I apply to several roles at the same company?</b> Usually yes, but pick the two or three that fit best. A scattershot application suggests you have not decided what you want.</p>
<h2>Red flags and green flags</h2>
<ul><li><b>Red:</b> a list of twenty unrelated duties; "fast-paced environment" with no description of the work; no mention of the team or manager; a very wide pay range with no level; a role reposted for many months.</li>
<li><b>Green:</b> a named team and clear first-year goals; specific methods or systems; a pay range; a described career path; a posting date within the last month.</li></ul>
<h2>Mini-exercise: dissect a posting</h2>
<p>Choose a posting from the search page. With a highlighter or a document, mark: (1) the level, (2) three duties in the first half, (3) required skills, (4) preferred skills, (5) hidden hints about the team's stage, and (6) a question to ask. Compare with another posting for the same title at a different employer; differences show how the same title varies. Repeat for three postings and you will start to see patterns you can use on your resume. See [[g:industry-resume-from-academic-cv|resume advice]] and [[g:biotech-interview-preparation|interview preparation]] for next steps.</p>
"""

DEEP["biotech-career-ladders"] = """
<h2>Frequently asked questions</h2>
<p><b>Is the individual-contributor track really equal to management?</b> At many established companies, yes: principal and distinguished scientist titles exist and pay overlaps with management. At smaller firms the technical ladder may stop early, so ask.</p>
<p><b>How long should I stay at one level?</b> Two to four years is common at the early levels. Moves can be faster in growing companies and slower in stable ones.</p>
<p><b>Does a doctorate change the starting level?</b> Often it starts research roles at scientist rather than associate level. Experience can compensate in other fields.</p>
<p><b>What if my company has no clear ladder?</b> Ask your manager to write one with you. Use postings from other employers as a reference. [[s:senior|Searching for "senior"]] shows what senior means elsewhere.</p>
<h2>Worked example: three people, three paths</h2>
<p><b>Priya</b> joined as a research associate with a bachelor's degree, took ownership of a sequencing library method, trained two colleagues and moved to scientist after four years. Her promotion rested on a method others used.</p>
<p><b>Marcus</b> began as a clinical laboratory technician, completed a technologist certification, became a shift lead and then quality supervisor. His step into quality came from noticing and fixing documentation errors.</p>
<p><b>Elena</b> started as an analyst in a data team, moved to a bioinformatics scientist role, and was offered management. She chose the principal track and now designs pipelines across teams.</p>
<p>These are illustrations, not real people. They show that promotion usually follows a demonstrated change in scope.</p>
<h2>Building a development plan</h2>
<ol><li>Write the next-level title and copy three postings for it.</li>
<li>Underline the skills you lack.</li>
<li>Choose one skill per quarter and one project that uses it.</li>
<li>Ask your manager for the project and for feedback at the halfway point.</li>
<li>Record the outcome with numbers and share it at your next review.</li></ol>
<h2>Ladders outside the lab</h2>
<p>Commercial ladders run from associate to manager to director, with results measured by sales, adoption or customer outcomes. Operations ladders follow scale: coordinator, manager, senior manager, director. Corporate functions such as finance and people operations have their own ladders; browse
[[f:business-operations|business and operations jobs]] to see titles. For movement across functions see [[g:changing-careers-into-biotech|changing careers into biotech]].</p>
"""

DEEP["bioinformatics-careers"] = """
<h2>Frequently asked questions</h2>
<p><b>Do I need a PhD?</b> Not for every role. Analyst and engineer roles often accept a bachelor's or master's degree with strong skills. Senior scientist and leadership roles commonly prefer a doctorate or equivalent experience. See [[g:biotech-jobs-without-a-phd|biotech jobs without a PhD]].</p>
<p><b>Python or R?</b> Learn one well first, then the other. Python dominates pipelines and machine learning; R dominates statistics and many Bioconductor workflows. Many jobs want both.</p>
<p><b>How important is cloud experience?</b> Increasingly important. Learn the basics of one provider: storage, compute, permissions and cost.</p>
<p><b>How do I get clinical experience without a clinical job?</b> Study the guidelines for variant classification, review public databases of variants and write about a case series. Mention it in interviews.</p>
<p><b>What about machine learning?</b> It is valuable but hard to separate from hype. Show that you can validate a model, avoid leakage and explain results to biologists.</p>
<h2>Mistakes beginners make</h2>
<ul><li>Running a tool with default settings and trusting the result.</li>
<li>Skipping exploratory plots.</li>
<li>Failing to record software versions and parameters.</li>
<li>Comparing groups that were processed in different batches.</li>
<li>Presenting a p-value without an effect size.</li>
<li>Writing code that works only on one laptop.</li></ul>
<h2>Sample 12-week learning plan</h2>
<p><b>Weeks 1 to 3.</b> Command line, version control and Python basics. <b>Weeks 4 to 6.</b> Statistics with R, plotting, a first analysis of a public expression data set. <b>Weeks 7 to 9.</b> A sequencing workflow from reads to variants with a workflow manager.
<b>Weeks 10 to 12.</b> Document and publish a project; practise explaining it in five minutes. Use [[s:bioinformatics|current bioinformatics postings]] to adjust the plan to the skills employers name. Pair it with the [[g:thirty-day-biotech-job-search-plan|30-day job search plan]] when you begin applying.</p>
<h2>Cross-training with the lab</h2>
<p>Spend time at the bench if you can. Understanding how a library is made, where contamination arises and why a run fails turns you into a better analyst. If you cannot, shadow laboratory colleagues, read protocols and ask about failure modes. See [[g:sequencing-technologies-for-job-seekers|sequencing technologies]].</p>
"""

DEEP["biotech-jobs-without-a-phd"] = """
<h2>Frequently asked questions</h2>
<p><b>Can I become a scientist without a doctorate?</b> Yes, at many companies. Experience, a master's degree and a record of contributions can lead to scientist titles. Ladders vary, so ask about them during interviews.</p>
<p><b>Do technicians earn less than scientists?</b> Generally yes at the start. The gap narrows with promotion in quality, manufacturing and operations.</p>
<p><b>What certifications are worth it?</b> It depends on the path. Laboratory technologist certifications matter for clinical laboratories. Quality and clinical research certifications help in those fields. Ask people in the role before paying.</p>
<p><b>Will I be stuck at the bench?</b> Not if you plan. Ask about cross-training, rotation programmes and educational support.</p>
<h2>Sample bachelor's-degree resume summary</h2>
<p>"Biology graduate with eighteen months of hands-on experience in PCR, cell culture and ELISA in a university laboratory. Maintained notebook and reagent records for a team of six. Seeking a research associate role in a molecular diagnostics company."</p>
<p>Notice what it contains: the degree, specific techniques, a measure of scale and a target. Replace the details with your own.</p>
<h2>Five-year paths that do not need a doctorate</h2>
<ul><li><b>Quality route:</b> QC analyst, then QA specialist, then QA manager.</li>
<li><b>Manufacturing route:</b> associate, then lead, then supervisor, then manager.</li>
<li><b>Clinical route:</b> coordinator, then clinical research associate, then trial manager.</li>
<li><b>Technical route:</b> research associate, then senior associate, then scientist.</li>
<li><b>Customer route:</b> technical support, then field application specialist, then sales or product manager.</li></ul>
<p>Each of these is described in more detail in [[g:biotech-career-ladders|career ladders]]. If you also want a lab-based start, read [[g:clinical-genomics-and-diagnostics-careers|clinical genomics careers]] and [[g:cro-and-cdmo-careers|CRO and CDMO careers]].</p>
<h2>Funding further education</h2>
<p>Ask your employer about tuition benefits. Community colleges and public universities often offer affordable certificates. Federal student aid information is at [[x:https://studentaid.gov|studentaid.gov]]. Compare the cost of a programme with the pay step it unlocks before committing.</p>
"""

DEEP["clinical-genomics-and-diagnostics-careers"] = """
<h2>Frequently asked questions</h2>
<p><b>Is clinical work different from research?</b> Yes. Clinical work emphasises reproducibility, documentation and turnaround time. Research emphasises novelty. Many people enjoy both at different times.</p>
<p><b>What hours do laboratories work?</b> Many run several shifts and some on weekends, because patients need results. Ask about schedules.</p>
<p><b>Can I work remotely?</b> Interpretation, informatics and some customer-facing roles can be flexible. Bench roles cannot. See [[g:remote-and-hybrid-work-in-biotech|remote and hybrid work]].</p>
<p><b>What certifications help?</b> Technologist certification, genetic counselling certification, and for doctoral scientists, boards in clinical molecular genetics. Check the current requirements of the certifying body.</p>
<h2>A week in the life: a molecular technologist</h2>
<p>Monday: extraction batch and quality control. Tuesday: library preparation for two panels and a failed-sample investigation. Wednesday: loading the sequencer, reviewing run metrics and releasing data to the analysis team. Thursday: validation study support, comparing results across instruments.
Friday: documentation review, training a new colleague and inventory. Throughout, every step is recorded. The pace is steady, and accuracy matters more than speed.</p>
<h2>A week in the life: a variant scientist</h2>
<p>Review of prepared cases, literature searches, case conferences with colleagues, drafting reports, answering questions from clinicians and updating classification notes. The work is analytical and collaborative. Strong writing is essential.</p>
<h2>Career paths</h2>
<ul><li>Bench to supervisor, manager or director.</li>
<li>Bench to validation, quality or regulatory.</li>
<li>Bench to development of new tests.</li>
<li>Bioinformatics to clinical informatics or data engineering.</li>
<li>Scientist to medical affairs, which communicates results to physicians.</li></ul>
<p>For more about titles, read [[g:understanding-diagnostics-lab-job-titles|understanding diagnostics lab job titles]], and set a search alert for [[s:clinical genomics|clinical genomics jobs]]. If you are building skills for the computational side, see [[g:bioinformatics-careers|bioinformatics careers]].</p>
<h2>Patient impact and ethics</h2>
<p>People who work in clinical laboratories handle information that affects health decisions. They protect privacy, report errors and respect informed consent. If you have concerns about how a result is used, raise them through the quality system. Understanding the ethics of genetic testing, including incidental findings and data sharing, will set you apart in interviews. The
National Human Genome Research Institute has educational material: [[x:https://www.genome.gov/about-genomics/policy-issues|NHGRI: policy and ethics]].</p>
"""

DEEP["industry-resume-from-academic-cv"] = """
<h2>Frequently asked questions</h2>
<p><b>How long should my resume be?</b> One page for early-career candidates, two for most others. Senior leaders may use more, but a concise summary at the top helps.</p>
<p><b>Should I include all publications?</b> Include the three to five most relevant and a link to the full list.</p>
<p><b>Should I put my doctorate first?</b> If it is the most relevant credential for the role, yes. Otherwise lead with experience.</p>
<p><b>Do I need a cover letter?</b> Often optional, but a short, specific note helps when you can name a contact or a particular interest.</p>
<p><b>How do I show soft skills?</b> By example: "Trained six students", "Coordinated a collaboration across three institutions".</p>
<h2>A model resume entry</h2>
<p><b>Senior Research Associate, Genomics Laboratory, 2021 to 2025.</b></p>
<ul><li>Developed a targeted sequencing assay covering 120 genes; validated sensitivity above 99 percent across 300 samples.</li>
<li>Reduced library preparation time by 30 percent by automating liquid handling.</li>
<li>Wrote 12 SOPs and trained 5 staff members.</li>
<li>Presented results to cross-functional teams and a clinical partner.</li></ul>
<p>The numbers above are an example of the style; use only your own true figures.</p>
<h2>Common objections, answered</h2>
<p><b>"I have no industry experience."</b> Describe university work as projects with deliverables, deadlines and collaborators. Use language such as "delivered", "validated", "scaled" and "supported".</p>
<p><b>"My field is too narrow."</b> Pull out the transferable methods and the thinking: experimental design, statistics, troubleshooting, communication.</p>
<p><b>"I am overqualified."</b> Name the role you want and why. Hiring managers worry about retention; explain that you want the job.</p>
<p><b>"I have gaps."</b> One honest line is enough, followed by what you did to keep skills fresh.</p>
<h2>Files and formats</h2>
<p>Save as a PDF unless the employer asks otherwise, and name the file with your name and the role, for example "Rosen_Resume_Scientist.pdf". Use a standard font, 10 to 12 points, and margins of at least half an inch. Open the final file on another device to check it. See
[[g:thirty-day-biotech-job-search-plan|the 30-day plan]] for a schedule that includes resume revisions, and [[g:networking-in-biotech|networking]] for people who can review it.</p>
"""

DEEP["biotech-hiring-hubs-in-the-us"] = """
<h2>Frequently asked questions</h2>
<p><b>Which hub has the most jobs?</b> The live counts on [[s:|the search page]] change daily, so use the location filter and compare. Counts show openings, not hiring intent or competition.</p>
<p><b>Is it better to live near a hub?</b> For lab roles, a hub offers more employers and easier job changes. For computational and commercial roles, flexibility reduces the need.</p>
<p><b>Do salaries differ by hub?</b> Yes, partly reflecting cost of living. Compare real purchasing power, not headline pay. See [[g:biotech-pay-and-negotiation|pay and negotiation]].</p>
<p><b>How do I find the smaller employers?</b> Browse companies by state on the [[s:|search page]] and the company list on the site.</p>
<h2>A comparison worksheet</h2>
<p>Create a table with a row for each region you consider and columns for: number of openings in your field, number of employers, typical commute, housing costs, quality of schools or other needs, distance from family and a score from one to five for each. Fill it in with numbers from the search page and from local sources. Seeing the differences on paper often changes the order of your preferences.</p>
<h2>How hubs change</h2>
<p>Hubs rise and fall. New clusters form around universities, state incentives and large employers' expansions, and older clusters can lose companies to mergers. State economic development agencies publish reports on life sciences employment, and state biotechnology associations list members. Following one or two sources gives you early notice of expansion.</p>
<h2>Working with recruiters across regions</h2>
<p>Recruiters who specialise in life sciences are concentrated in the hubs. Tell them your target regions and be clear about relocation. If you plan to move in six months, say so; a firm start date earns respect. See [[g:networking-in-biotech|networking in biotech]].</p>
"""

DEEP["biotech-internships-timeline"] = """
<h2>Frequently asked questions</h2>
<p><b>Do internships have to be during summer?</b> No. Co-ops, spring and autumn placements, and year-round part-time roles exist, especially near universities.</p>
<p><b>Can graduate students intern?</b> Yes. Many companies run programmes for master's and doctoral students, often focused on data science and translational research.</p>
<p><b>How many applications should I send?</b> Fifteen to thirty targeted applications is typical. Combine with networking for better odds.</p>
<p><b>What if I am rejected?</b> Ask for feedback, keep the contact warm and apply again next year. Many interns succeed on the second try.</p>
<h2>Sample application schedule for a student</h2>
<ul><li><b>September:</b> meet the career centre, update the resume and list twenty target employers.</li>
<li><b>October to November:</b> apply to large companies and note all deadlines in a calendar.</li>
<li><b>December to January:</b> interviews, plus applications to government and nonprofit programmes.</li>
<li><b>February to March:</b> apply to smaller companies, send cold emails and follow up on earlier applications.</li>
<li><b>April to May:</b> accept an offer, arrange housing, and ask the employer about onboarding.</li></ul>
<h2>An internship project proposal</h2>
<p>If a company has no formal programme, propose a project. Write one page: the problem you can help with, what you will do, what you will deliver and how it benefits them. Offer to start with a short trial. Small companies sometimes accept because the work is concrete and the risk small. Follow up politely if you hear nothing for two weeks.</p>
<h2>Turning an internship into a job</h2>
<p>Deliver one visible result, ask for a presentation slot, collect feedback in writing and keep in touch after you leave. Many employers fill early-career roles from their intern pool. [[g:biotech-jobs-without-a-phd|Biotech jobs without a PhD]] describes the entry roles that follow, and [[g:industry-resume-from-academic-cv|resume advice]] explains how to describe the internship.</p>
"""

DEEP["biotech-interview-preparation"] = """
<h2>Frequently asked questions</h2>
<p><b>How many interviews are typical?</b> Three to five rounds for scientist roles, fewer for entry-level positions.</p>
<p><b>How should I answer "Tell me about yourself"?</b> Give a ninety-second summary: current role, two achievements relevant to the job and why you are interested. End with the reason you are here.</p>
<p><b>What if I do not know the answer to a technical question?</b> Say what you know, state your assumptions and describe how you would find out. Honesty beats bluffing.</p>
<p><b>Is it acceptable to ask about work-life balance?</b> Yes, in neutral terms: "What does a typical week look like, and how does the team handle busy periods?"</p>
<h2>Sample answers</h2>
<p><b>"Describe a time an experiment failed."</b> "In a validation study, our positive control began to fail on Wednesdays. I plotted the control values against reagent lots and run times and found that a thawed enzyme stock was the cause. We changed the aliquoting process, reran the study and documented the change. Failures dropped to zero."</p>
<p><b>"Why do you want to leave your current job?"</b> "I have learned a lot in the past three years and led our assay transfer. I want to work in a setting where assays go into clinical use, which is why I am excited about this role." Note that it is positive and specific.</p>
<p><b>"Where do you see yourself in five years?"</b> "Leading a small team developing and validating new assays, with a strong grounding in quality systems." Tie the answer to the job.</p>
<h2>Handling difficult moments</h2>
<ul><li><b>A hostile interviewer.</b> Stay calm, answer the question and ask for clarification if needed.</li>
<li><b>An illegal question</b> (about family plans, age, religion). You may answer, deflect to the job-related concern or decline politely.</li>
<li><b>A long silence.</b> Take a breath, restate the question and begin.</li>
<li><b>Technical glitches in a video call.</b> Apologise briefly, reconnect and carry on.</li></ul>
<h2>Practise more</h2>
<p>Record yourself, ask a friend to ask unexpected questions and review the company's research with the [[g:how-to-research-a-biotech-employer|employer checklist]]. Use the [[g:thirty-day-biotech-job-search-plan|30-day plan]] to schedule practice sessions. After the interview, [[g:biotech-pay-and-negotiation|negotiation advice]] helps you respond to an offer.</p>
"""
