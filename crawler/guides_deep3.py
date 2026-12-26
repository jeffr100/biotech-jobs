"""Long-form sections, part 3."""
from guide_art import flow, ladder, bars, timeline, cards, callout, checklist

ART = {}
DEEP = {}

# ------------------------------------------------------------ changing careers
ART["changing-careers-into-biotech"] = [
    flow([("Inventory", "List your skills and stories"), ("Target", "Choose two roles near your background"), ("Gap", "Find the one or two missing skills"),
          ("Bridge", "Course, project or volunteer role"), ("Connect", "Talk to ten people in the field"), ("Apply", "Tailored resume, steady pace")],
         "A bridge plan for career changers.", per_row=3)]
DEEP["changing-careers-into-biotech"] = """
{FIG0}
<h2>Start with what transfers</h2>
<p>People arrive in biotech from clinical practice, teaching, software, finance, law, the military, manufacturing and many other fields. Employers do not expect you to know everything; they want evidence that you can learn
quickly and that your existing skills solve one of their problems. The first exercise is an inventory: write twenty things you did well at work, then mark the ones that biotech companies also need.</p>
<h2>Maps from other fields</h2>
<ul><li><b>Nursing and clinical practice</b> map to clinical operations, medical affairs, clinical research associate roles, patient support and clinical specialist positions. See [[f:clinical-development|clinical development jobs]].</li>
<li><b>Software and data</b> map to bioinformatics, data engineering, laboratory information systems, machine learning for biology and product roles. See [[f:software-it|software and IT jobs]].</li>
<li><b>Manufacturing and engineering</b> map to biomanufacturing, process engineering, automation, validation and quality. See [[f:manufacturing-quality|manufacturing and quality jobs]].</li>
<li><b>Finance and consulting</b> map to business development, strategy, finance and market analysis. See [[f:business-operations|business and operations jobs]].</li>
<li><b>Law and compliance</b> map to regulatory affairs, intellectual property, contracts and privacy.</li>
<li><b>Teaching and communication</b> map to training, medical writing, customer education and field application roles.</li>
<li><b>Academic science in another field</b> maps to research roles after you learn the relevant techniques; read [[g:industry-resume-from-academic-cv|from academic CV to industry resume]].</li></ul>
<h2>Choose a target before you study</h2>
<p>A vague goal such as "work in biotech" wastes time. Choose two job titles, read twenty postings for each (the [[s:|search page]] makes this quick) and note the repeated requirements. Then identify the one or two gaps. Typical gaps include
knowledge of the vocabulary, a specific technique, regulatory awareness and evidence of working in a regulated environment.</p>
<h2>Bridges that work</h2>
<ol><li><b>Short courses.</b> Community-college biotechnology programmes, university certificates and online courses in molecular biology, statistics or regulatory affairs. Choose ones with laboratory components or real projects.</li>
<li><b>Volunteer or part-time roles.</b> Teaching laboratories, university cores and nonprofit research groups sometimes accept volunteers.</li>
<li><b>Contract and temporary work.</b> Staffing agencies place technicians, quality staff and clerical support in laboratories.</li>
<li><b>Projects.</b> Analyse a public data set, write a literature review for a disease area, or draft an SOP for a made-up laboratory process.</li>
<li><b>Certifications.</b> Quality, clinical research and regulatory certifications show commitment. Check that employers value them before paying.</li></ol>
<h2>Learning the language</h2>
<p>Read [[g:biotech-glossary|the glossary]], [[g:how-to-research-a-biotech-employer|how to research an employer]] and [[g:biotech-funding-stages-explained|funding stages]]. Listen to industry podcasts and read trade news. Within a month you will understand most of what a recruiter says.</p>
<h2>Writing the career-change resume</h2>
<p>Lead with a summary that names your target and your bridge: "Operations manager with ten years in regulated manufacturing, completing a certificate in biotechnology, seeking quality roles in cell therapy." Put the most relevant
achievements first, translate jargon, and keep a skills section aligned with the posting. Explain breaks briefly.</p>
<h2>Talking about the change</h2>
<p>Prepare a thirty-second answer to "Why are you changing fields?" It should have three parts: what you liked in your old work, what drew you to this field and what you have done to prepare. Avoid disparaging your old career.</p>
<h2>Networking as a newcomer</h2>
<p>Informational conversations are the fastest way in. Ask people about their day, what they would do differently, and which skills matter. See [[g:networking-in-biotech|networking in biotech]]. Ask each person for one more name.</p>
<h2>Entry points that welcome newcomers</h2>
<p>Contract research organisations, contract manufacturers and diagnostic laboratories hire in volume and often train people. Large companies run associate programmes. Startups may take chances on people with unusual backgrounds when the fit is clear. See [[g:cro-and-cdmo-careers|CRO and CDMO careers]].</p>
<h2>Pay expectations</h2>
<p>You may need to accept a lower title or pay at first, particularly when moving into laboratory roles. Treat it as an investment and look at the growth path. See [[g:biotech-pay-and-negotiation|pay and negotiation]].</p>
<h2>A realistic timeline</h2>
<p>Most career changers need six to eighteen months from decision to offer. The biggest variable is how quickly you build the bridge. A steady pace beats a burst: a few hours every week, with a monthly review.</p>
<h2>Staying motivated</h2>
<p>Rejections are common. Track the number of conversations rather than only the number of offers. Join a group of other changers, and celebrate small wins. [[g:job-searching-when-hiring-slows|Job searching when hiring slows]] contains more advice for hard markets.</p>
"""

# ------------------------------------------------------------ CRO CDMO
ART["cro-and-cdmo-careers"] = [
    cards([("CRO: research", ["Runs studies for sponsors", "Clinical monitoring, data management, biostatistics", "Preclinical and laboratory services", "Project-based work, many clients"]),
           ("CDMO: manufacturing", ["Develops and makes products for others", "Process development, GMP production, quality", "Analytical testing", "Capacity and scheduling drive the work"]),
           ("Sponsor", ["Owns the product and strategy", "Outsources parts of the work", "Manages vendors", "Smaller internal teams"])],
          "Who does what in outsourced development.")]
DEEP["cro-and-cdmo-careers"] = """
{FIG0}
<h2>The outsourcing model in one paragraph</h2>
<p>Many biotech companies do not run their own large laboratories, trial operations or manufacturing plants. Instead, they hire contract research organisations (CROs) to run studies and contract development and manufacturing
organisations (CDMOs) to make their product. A CRO or CDMO therefore employs many scientists and operations staff, who work on projects for several clients. These companies are some of the biggest employers on the site, and their jobs are good ways in.</p>
<h2>Roles at a CRO</h2>
<ul><li><b>Clinical research associate.</b> Visits trial sites, checks records and ensures compliance. Heavy travel in many roles.</li>
<li><b>Clinical project manager.</b> Plans timelines, budgets and communication with the sponsor.</li>
<li><b>Data manager and programmer.</b> Builds databases, cleans data and creates datasets.</li>
<li><b>Biostatistician.</b> Designs analyses and produces tables. See [[f:biostatistics-clinical-data|biostatistics and clinical data jobs]].</li>
<li><b>Regulatory affairs and medical writing.</b> Prepare submissions and reports.</li>
<li><b>Laboratory scientist.</b> Runs bioanalytical, safety or diagnostic assays for clients.</li>
<li><b>Business development.</b> Sells services and scopes projects.</li></ul>
<h2>Roles at a CDMO</h2>
<ul><li><b>Process development scientist.</b> Scales up a client's process from small to larger volumes.</li>
<li><b>Manufacturing associate and supervisor.</b> Executes batch records in controlled areas.</li>
<li><b>Quality control analyst.</b> Tests materials and finished product.</li>
<li><b>Quality assurance specialist.</b> Reviews documents, handles deviations and supports audits.</li>
<li><b>Technical operations and project management.</b> Coordinates the client, the schedule and the plant.</li>
<li><b>Validation and engineering.</b> Qualifies equipment and processes.</li></ul>
<p>These areas are described further in [[g:regulatory-alphabet-clia-cap-gmp-glp|the regulatory alphabet]]. Search [[f:manufacturing-quality|manufacturing and quality jobs]] to see openings.</p>
<h2>Advantages of working at a contract organisation</h2>
<ul><li><b>Breadth.</b> You see many products, technologies and clients in a short time.</li>
<li><b>Training.</b> Established quality systems and structured onboarding.</li>
<li><b>Volume hiring.</b> More entry-level roles than at small sponsors.</li>
<li><b>Mobility.</b> Clients sometimes hire the people they have worked with.</li></ul>
<h2>Trade-offs to consider</h2>
<ul><li><b>You do not own the product.</b> Decisions belong to the client.</li>
<li><b>Utilisation pressure.</b> Many roles are measured by billable time or capacity use.</li>
<li><b>Variable workload.</b> Projects start and stop, and a client cancellation can change your work.</li>
<li><b>Shift and travel requirements.</b> Manufacturing runs in shifts; monitoring needs travel.</li></ul>
<h2>Questions to ask in an interview</h2>
<ul><li>How are projects assigned, and how many will I work on at once?</li>
<li>What fraction of my time is billable?</li>
<li>What is the typical client mix and how stable are the contracts?</li>
<li>How do people move to project management or technical leadership?</li>
<li>What is turnover like on this team?</li></ul>
<h2>How to move up</h2>
<p>Be the person who runs the process cleanly: documentation correct, deviations closed on time, clients pleased. Ask to lead a client-facing meeting. Learn the vocabulary of sponsors. After two or three years, many people move to a sponsor
company where they become the vendor manager, or to project management at the same firm. [[g:biotech-career-ladders|Career ladders]] describes these paths.</p>
<h2>Is a CRO or CDMO the right start?</h2>
<p>If you want structure, training and exposure, yes. If you want to work on one scientific idea for years, a sponsor or research institute may suit better. Compare with [[g:startup-or-big-pharma|startup or big pharma]]. Browse openings in
[[f:clinical-development|clinical development jobs]] to see the titles used by CROs.</p>
"""

# ------------------------------------------------------------ cell gene
ART["cell-and-gene-therapy-careers"] = [
    flow([("Collect", "Cells from patient or donor"), ("Modify", "Gene editing or vector transfer"), ("Expand", "Cells grown in controlled bioreactors"),
          ("Test", "Release assays and quality checks"), ("Freeze and ship", "Cryopreserved, tracked end to end"), ("Infuse", "Hospital delivers the treatment")],
         "A simplified autologous cell therapy chain. Each step employs different specialists.", per_row=3)]
DEEP["cell-and-gene-therapy-careers"] = """
{FIG0}
<h2>A field that behaves like manufacturing and medicine at once</h2>
<p>Cell and gene therapies treat disease by delivering genes or modified cells rather than a conventional drug. Examples include engineered immune cells, gene therapies delivered by viral vectors and gene-editing approaches.
Because the product is often alive, personalised or both, the companies need unusual combinations of skills: cell biology, process engineering, quality systems, logistics and clinical operations. The Alliance for Regenerative Medicine publishes
industry updates: [[x:https://alliancerm.org|Alliance for Regenerative Medicine]].</p>
<h2>Where the jobs are</h2>
<ul><li><b>Research and discovery.</b> Designing vectors, editing tools and cell constructs.</li>
<li><b>Process development.</b> Turning a laboratory method into a robust, scalable process.</li>
<li><b>Analytical development.</b> Building the assays that show potency, purity and identity.</li>
<li><b>Manufacturing.</b> Producing clinical and commercial batches under GMP.</li>
<li><b>Quality control and quality assurance.</b> Testing and release. See [[g:regulatory-alphabet-clia-cap-gmp-glp|the regulatory alphabet]].</li>
<li><b>Supply chain and logistics.</b> Chain-of-identity tracking, cold chain and scheduling.</li>
<li><b>Clinical and medical affairs.</b> Trials, treatment-centre relations and patient support.</li>
<li><b>Regulatory affairs.</b> Special pathways and agency interactions.</li></ul>
<p>Look at [[s:cell therapy|current cell therapy openings]] and [[s:gene therapy|gene therapy openings]], and at [[f:manufacturing-quality|manufacturing and quality jobs]].</p>
<h2>Skills employers look for</h2>
<ul><li><b>Aseptic technique and cell culture.</b> Sterile handling is the foundation.</li>
<li><b>Closed-system and automated platforms.</b> Familiarity with bioreactors and automated processing.</li>
<li><b>Analytical methods.</b> Flow cytometry, qPCR and digital PCR, cell-based potency assays, sequencing.</li>
<li><b>Documentation discipline.</b> Batch records, deviations and change control.</li>
<li><b>Viral vector knowledge.</b> Production, purification and characterisation.</li>
<li><b>Data skills.</b> Statistical process control and trending.</li></ul>
<h2>Entry routes</h2>
<p>If you have a bachelor's degree and cell-culture experience, start as a manufacturing or research associate. Hospital cell-processing laboratories and blood banks provide strong stepping stones. If you come from a drug-manufacturing background,
emphasise your GMP experience and explain how it applies. If you come from academia, highlight rigorous documentation and any experience with primary cells. See [[g:biotech-jobs-without-a-phd|biotech jobs without a PhD]].</p>
<h2>Working conditions to expect</h2>
<p>Manufacturing runs continuously because cells cannot wait. Shift work, weekends and on-call duties are common. Gowning and cleanroom discipline are daily realities. Expect training that includes aseptic qualification, where you demonstrate sterile technique.
Many people enjoy the sense of direct patient impact, and the same people find the pace tiring. Ask about schedule in interviews.</p>
<h2>Risks and realities</h2>
<p>The field has seen rapid funding swings. Companies can be acquired, pivot or close after a clinical setback. To protect yourself, research the funding runway and pipeline stage with the steps in
[[g:how-to-research-a-biotech-employer|how to research a biotech employer]] and [[g:biotech-funding-stages-explained|funding stages]]. Build transferable skills, and keep your network active.</p>
<h2>Where it connects to other fields</h2>
<p>Experience here transfers to biologics manufacturing, vaccines, diagnostics and regenerative medicine. Quality and process roles are in demand across the industry. If you move on, [[g:startup-or-big-pharma|choosing between startups and large pharma]] is the next question.</p>
<h2>Learning resources</h2>
<p>The International Society for Cell and Gene Therapy hosts educational content: [[x:https://www.isct-cytotherapy.org|ISCT]]. The FDA's Office of Therapeutic Products describes how these products are regulated:
[[x:https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products|FDA: cellular and gene therapy products]]. Many community colleges and universities offer short courses in biomanufacturing.</p>
"""

# ------------------------------------------------------------ startup vs pharma
ART["startup-or-big-pharma"] = [
    cards([("Early-stage startup", ["Small team, broad responsibility", "Faster decisions, less process", "Equity upside, lower cash pay", "Risk of funding gaps"]),
           ("Mid-size company", ["Growing structure", "Clear programmes with room to shape them", "Mix of cash and equity", "Moderate stability"]),
           ("Large pharma", ["Specialised roles and defined ladders", "Stronger benefits and cash pay", "Slower decisions, more process", "Greater stability, though layoffs happen"])],
          "Typical tendencies, not rules. Individual companies differ widely.")]
DEEP["startup-or-big-pharma"] = """
{FIG0}
<h2>The question behind the question</h2>
<p>The size of a company matters less than what it means for your daily work: who decides, how much you can learn, what you are paid and how safe the job is. Ask yourself which of those four you value most, and be honest about it. Most people
pick wrongly when they choose by prestige or by a single number.</p>
<h2>Learning and responsibility</h2>
<p>At a small company, you may handle tasks that would be split across five roles in a large one: designing experiments, vendor selection, regulatory documents and meetings with investors. That breadth speeds learning. At a large company, depth comes
from specialist training, mentors and structured programmes. Neither is better; they build different strengths. [[g:biotech-career-ladders|Career ladders]] explains how roles differ by size.</p>
<h2>Pay and equity</h2>
<p>Large employers usually pay higher base salaries, regular bonuses and robust benefits. Startups pay less cash and compensate with equity. The equity is a lottery ticket with a calculable chance: most startups do not succeed. Treat it as a bonus and decide
whether you can live on the cash. See [[g:biotech-pay-and-negotiation|pay and negotiation]] for questions to ask about options.</p>
<h2>Stability</h2>
<p>Startups depend on funding rounds, and trial results can change a company's fate overnight. Large companies are steadier, but they also reorganise, close sites and lay off staff. A useful way to judge risk is to ask about cash runway and upcoming milestones, and to
research the company's backers. See [[g:biotech-funding-stages-explained|funding stages]] and [[g:how-to-research-a-biotech-employer|researching an employer]].</p>
<h2>Culture and pace</h2>
<p>Startups move quickly, communicate informally and change direction. Large companies have formal processes, committees and documented decisions. Some people feel stifled by process; others feel safe. If you value mentoring and clear promotion criteria, a larger
company may suit you. If you want influence quickly and can tolerate ambiguity, a startup may.</p>
<h2>Visibility and promotion</h2>
<p>In a small company, good work is noticed quickly and titles can grow with the company, but there may be nowhere to go if the company stays small. In large companies, promotion follows formal cycles and takes longer, but lateral moves are easy.</p>
<h2>What it means for your resume</h2>
<p>Large-company experience signals that you can operate in regulated, structured environments. Startup experience signals initiative and versatility. A mix is attractive. Describe your responsibilities and results, not just the logo. See
[[g:industry-resume-from-academic-cv|resume advice]].</p>
<h2>Middle options</h2>
<ul><li><b>Mid-size, established biotechs</b> with one or two marketed products.</li>
<li><b>Contract organisations</b> where you gain breadth with structure; see [[g:cro-and-cdmo-careers|CRO and CDMO careers]].</li>
<li><b>Diagnostics and tools companies</b> that sell products and have revenue.</li>
<li><b>Academic and nonprofit institutes</b> with industry partnerships.</li></ul>
<h2>Questions to compare offers</h2>
<ol><li>How long is the cash runway, and what funding event is next?</li>
<li>What are the milestones for the next twelve months?</li>
<li>Who will I report to, and how long have they managed people?</li>
<li>How are decisions made, and who has final say?</li>
<li>What happened to the last person in this role?</li>
<li>How are performance and promotion evaluated?</li></ol>
<h2>A decision exercise</h2>
<p>Write the factors in a table, give each a weight from one to five according to your values, and score each offer. Then check your gut: if the winning score disagrees with how you feel, find out why. The hidden factor is often manager quality.</p>
<h2>Moving between them</h2>
<p>People move in both directions. A common path is large company, then startup for responsibility, then back. Keep your network active and your skills current. [[s:|Search by company size]] with the size toggles on the home page to see both kinds of openings side by side.</p>
"""

# ------------------------------------------------------------ networking
ART["networking-in-biotech"] = [
    flow([("Map", "List twenty people you know or could meet"), ("Reach out", "Short, specific message"), ("Talk", "Fifteen minutes, mostly listening"),
          ("Thank", "Within a day, with one detail"), ("Ask", "One more name"), ("Follow up", "Update them in a month")],
         "A simple networking loop. It works for introverts too.", per_row=3)]
DEEP["networking-in-biotech"] = """
{FIG0}
<h2>What networking really is</h2>
<p>Networking means building relationships with people who know about jobs, teams and companies before the public does. Many positions are filled with a referral, and many referrals come from people who are friendly rather than close. The practice is easier
when you treat it as curiosity: you want to learn what people do and how they got there. The jobs follow.</p>
<h2>Start with the network you already have</h2>
<p>List classmates, former colleagues, professors, supervisors, family friends, neighbours and people from clubs and societies. Mark those who work in or near biotech. Most people underestimate the size of this list. Send each a friendly message
that includes a specific request, such as a fifteen-minute call.</p>
<h2>A message that gets answers</h2>
<p>Keep it under 100 words: who you are, how you are connected, why you are writing and what you ask for. Example: "Hello Dr. Lee, I am a research associate at a university laboratory and I saw that you work in assay development at Company X.
I am exploring a move into industry and would value fifteen minutes of your time to hear about your path. Would next week suit you?" Avoid attachments in a first note, and never ask directly for a job.</p>
<h2>Conducting an informational conversation</h2>
<ol><li>Thank them and state the time you asked for.</li>
<li>Ask about their path and what they do in a normal week.</li>
<li>Ask which skills matter most and what they would learn first if they started over.</li>
<li>Ask what trends they see and which companies are interesting.</li>
<li>Ask: "Is there anyone else you would suggest I speak with?"</li>
<li>Summarise your plan and ask if it sounds sensible.</li></ol>
<p>Take notes. Send a thank-you within a day mentioning one specific piece of advice, and later tell them what you did with it. That closing of the loop is what people remember.</p>
<h2>Events and societies</h2>
<p>Professional societies, local biotech associations, university alumni events and conferences exist partly for introductions. Go with a goal of two conversations rather than collecting cards. Prepare a thirty-second introduction. Ask questions
and listen. Arrive early, when groups are smaller. Follow up with each person within two days.</p>
<h2>Using LinkedIn and email well</h2>
<p>Keep your profile current: a clear headline stating your field and target, a summary, and your achievements. Send personalised invitations. Comment thoughtfully on posts from people in your target companies. Never reuse a generic message.
Respect the platform's rules and the privacy of the people you contact.</p>
<h2>Referrals</h2>
<p>Many employers pay bonuses for referrals, so employees are glad to help when they are confident in the person. Make it easy: send the posting link, a short summary of why you are a fit and your resume. Do not ask someone to refer you until you have
spoken at least once and they know your work.</p>
<h2>Giving back</h2>
<p>The best networkers help others: forward an article, make an introduction, share an opening. Offer something small in every interaction. That generosity builds a reputation.</p>
<h2>If you are shy</h2>
<p>Prefer one-to-one conversations over large events. Written messages and video calls are legitimate. Use roles to help: volunteer to register attendees or run a poster session, which gives you a reason to talk to people.</p>
<h2>Networking while employed</h2>
<p>Do it before you need it. Keep in touch with former colleagues, answer questions from newcomers and attend a few events a year. When layoffs or reorganisations occur, your network is already warm. [[g:job-searching-when-hiring-slows|Job searching when hiring slows]] uses these relationships.</p>
<h2>Measuring progress</h2>
<p>Count conversations per week, not offers. A target of two or three a week for a month produces dozens of contacts and several useful leads. The [[g:thirty-day-biotech-job-search-plan|30-day plan]] schedules them.</p>
"""

# ------------------------------------------------------------ hiring slows
ART["job-searching-when-hiring-slows"] = [
    bars([("Applications sent", 30), ("Conversations with people", 12), ("Interviews", 5), ("Offers", 1)],
         "An illustrative funnel for a slow market: far more conversations are needed than offers. Numbers are examples, not measured data.", unit="")]
DEEP["job-searching-when-hiring-slows"] = """
{FIG0}
<h2>What a slow market does and does not mean</h2>
<p>Hiring in biotech moves with funding cycles, interest rates, clinical results and company reorganisations. In a slow period, fewer new roles open, more candidates apply to each one and decisions take longer. That is uncomfortable, but it is not a verdict on you.
It does change the tactics that work. Volume applications rarely succeed in such a market; targeted, relationship-based approaches do better.</p>
<h2>Adjust your timeline and your finances</h2>
<p>Searches often take longer than expected. Estimate a runway: how many months can you cover essential expenses? If the runway is short, consider interim work: contract roles, temporary laboratory positions or consulting, while you continue your search.
Contract work keeps skills current and fills the resume gap.</p>
<h2>Widen the target, not the quality</h2>
<ul><li><b>Adjacent job titles.</b> If scientist roles are scarce, consider associate scientist, technical specialist, quality, field application and customer support roles.</li>
<li><b>Adjacent industries.</b> Diagnostics, tools, food and agricultural biotechnology, environmental testing, medical devices and academic cores use similar skills.</li>
<li><b>Different company sizes and stages.</b> Established companies with revenue may be hiring when early-stage ones are not.</li>
<li><b>Geography.</b> Use the location filters to compare markets. See [[g:biotech-hiring-hubs-in-the-us|hiring hubs]].</li></ul>
<h2>Where hiring continues</h2>
<p>Laboratories that serve patients, contract manufacturers with full capacity, companies with commercial products and organisations replacing departed staff usually keep hiring. Roles in quality, manufacturing and clinical laboratories are less sensitive to
funding swings than early research roles. Watch [[f:clinical-lab|clinical laboratory]] and [[f:manufacturing-quality|manufacturing and quality]] listings.</p>
<h2>Make each application count</h2>
<p>Pick fewer roles and invest in each: a tailored resume, a short note to the hiring manager and a contact who can refer you. A well-targeted application with a referral has a far higher chance than ten cold ones. See
[[g:how-to-read-a-biotech-job-posting|reading a posting]] and [[g:networking-in-biotech|networking]].</p>
<h2>Use the hidden market</h2>
<p>Some openings never reach job boards. Others are filled before an advertisement. Contact managers at companies you like with a brief note explaining what you could do for them. Use alerts: the
"Set Up Email Alert" button on the [[s:|search page]] lets you save criteria and receive new matches daily or weekly.</p>
<h2>Strengthen your profile while you search</h2>
<ul><li>Take a course or certificate that fills a gap named in postings.</li>
<li>Complete a project and publish it, for example on a code repository or a short report.</li>
<li>Volunteer for a professional society committee.</li>
<li>Write a short summary of your work for a blog or a post. It gives interviewers something to ask about.</li></ul>
<h2>Handling a layoff</h2>
<p>If you have been laid off, ask about severance, benefits continuation and a reference letter. Tell your network quickly and specifically: your skills and the type of role you want. Layoffs are common in this sector, and colleagues are often supportive.
Update your resume with results while they are fresh. Consider asking former colleagues to write recommendations.</p>
<h2>Looking after yourself</h2>
<p>A long search affects morale. Keep a routine, set weekly goals you control (conversations, applications), schedule time away from the search and talk to friends or a counsellor if you are struggling. If you feel hopeless, please reach out for support; in the
United States you can call or text 988 for the Suicide and Crisis Lifeline.</p>
<h2>Know when to pivot</h2>
<p>If after three to six months you have had no interviews, change something: your resume, your target or your approach. Ask two people in the field to review your materials. If the market for your niche is shrinking, a bridge to an adjacent specialty
may be wise. [[g:changing-careers-into-biotech|Changing careers into biotech]] and the [[g:thirty-day-biotech-job-search-plan|30-day plan]] are good places to restart.</p>
"""

# ------------------------------------------------------------ glossary
ART["biotech-glossary"] = [
    cards([("Science", ["Assay: a test that measures something", "Biomarker: a measurable sign of a condition", "Genome, exome, transcriptome", "Variant, mutation, allele"]),
           ("Clinical and regulatory", ["IND, NDA, BLA: drug applications", "Phase 1, 2, 3: trial stages", "CLIA, CAP, GMP, GLP, GCP", "Endpoint: what a trial measures"]),
           ("Business", ["Series A, B, C: funding rounds", "Runway: months of cash left", "Pipeline: products in development", "CRO, CDMO: contract partners"])],
          "A few of the terms most often seen in postings.")]
DEEP["biotech-glossary"] = """
{FIG0}
<h2>How to use this glossary</h2>
<p>The terms below recur in job postings, news and interviews. The earlier part of this page defines the core vocabulary; this section adds the next layer, grouped by theme, so that you can follow industry conversations with confidence.
Where a term is covered in depth elsewhere on the site, you will find a link.</p>
<h2>Laboratory and technical terms</h2>
<ul><li><b>Aliquot.</b> A small portion of a sample or reagent, stored separately to avoid repeated thawing.</li>
<li><b>Amplicon.</b> A DNA fragment produced by PCR.</li>
<li><b>Bioanalytical.</b> Measurement of drugs or biomarkers in biological samples.</li>
<li><b>Chain of custody.</b> Documentation of who handled a sample and when.</li>
<li><b>Control (positive and negative).</b> Samples known to give a positive or negative result, used to show that an assay works.</li>
<li><b>Limit of detection.</b> The lowest amount an assay can reliably detect.</li>
<li><b>Library (sequencing).</b> Prepared fragments ready for the sequencer. See [[g:sequencing-technologies-for-job-seekers|sequencing technologies]].</li>
<li><b>Multiplex.</b> Measuring several targets in a single reaction.</li>
<li><b>Reagent.</b> A chemical or biological ingredient used in a test.</li>
<li><b>Sensitivity and specificity.</b> How well a test finds true positives and avoids false ones.</li>
<li><b>Titre or titer.</b> A measure of concentration, such as of virus or antibody.</li></ul>
<h2>Modalities and drug types</h2>
<ul><li><b>Small molecule.</b> A conventional chemical drug.</li>
<li><b>Biologic.</b> A drug made from living systems, such as an antibody.</li>
<li><b>Monoclonal antibody.</b> A single type of antibody produced to bind a specific target.</li>
<li><b>Antibody-drug conjugate.</b> An antibody linked to a toxic payload to deliver it to specific cells.</li>
<li><b>mRNA therapeutic.</b> A drug that delivers messenger RNA to make a protein in the body.</li>
<li><b>Gene therapy and cell therapy.</b> See [[g:cell-and-gene-therapy-careers|cell and gene therapy careers]].</li>
<li><b>Biosimilar.</b> A highly similar version of an approved biologic.</li>
<li><b>Radiopharmaceutical.</b> A drug that carries a radioactive element to a target.</li></ul>
<h2>Clinical development terms</h2>
<ul><li><b>IND.</b> Investigational New Drug application, filed before human testing in the United States.</li>
<li><b>Phase 1, 2, 3.</b> Trial stages that test safety, then preliminary efficacy and dose, then confirm benefit in larger groups.</li>
<li><b>NDA and BLA.</b> Applications to market a new drug or biologic.</li>
<li><b>Endpoint.</b> The outcome a trial is designed to measure.</li>
<li><b>Placebo and blinding.</b> Methods that prevent bias in assessing outcomes.</li>
<li><b>Adverse event.</b> Any untoward medical occurrence in a trial participant.</li>
<li><b>Protocol.</b> The document that defines how a trial runs.</li>
<li><b>Site and sponsor.</b> The clinic where participants are treated and the company that pays for the trial.</li>
<li><b>Real-world evidence.</b> Evidence from routine care rather than trials.</li></ul>
<h2>Quality and operations terms</h2>
<ul><li><b>SOP.</b> Standard operating procedure.</li>
<li><b>Batch record.</b> The document that records each step of making a batch.</li>
<li><b>Deviation, CAPA, root cause.</b> See [[g:regulatory-alphabet-clia-cap-gmp-glp|the regulatory alphabet]].</li>
<li><b>Out of specification.</b> A result that fails an acceptance limit.</li>
<li><b>Lot release.</b> The decision that a batch can be sold or used.</li>
<li><b>Technology transfer.</b> Moving a process from one site or team to another.</li></ul>
<h2>Business terms</h2>
<ul><li><b>Pipeline.</b> The set of products in development.</li>
<li><b>Runway.</b> Months of operation that current cash can fund.</li>
<li><b>Burn rate.</b> Cash spent per month.</li>
<li><b>Milestone.</b> A payment or event tied to progress.</li>
<li><b>Licensing and partnership.</b> Agreements to share rights and costs.</li>
<li><b>IPO.</b> Initial public offering, when a company's shares first trade publicly.</li>
<li><b>M&A.</b> Mergers and acquisitions. See [[g:biotech-funding-stages-explained|funding stages explained]].</li></ul>
<h2>Computational terms</h2>
<ul><li><b>Pipeline (software).</b> A series of automated analysis steps.</li>
<li><b>Variant calling.</b> Identifying differences from a reference genome.</li>
<li><b>Annotation.</b> Adding information about what a variant or gene does.</li>
<li><b>Batch effect.</b> Non-biological differences between groups of samples run at different times.</li>
<li><b>Containers.</b> Packaged software environments that run identically anywhere.</li>
<li><b>LIMS.</b> Laboratory information management system. See [[g:bioinformatics-careers|bioinformatics careers]].</li></ul>
<h2>Role-related terms</h2>
<ul><li><b>FAS.</b> Field application scientist.</li>
<li><b>MSL.</b> Medical science liaison, who discusses science with physicians.</li>
<li><b>CRA.</b> Clinical research associate, who monitors trial sites.</li>
<li><b>QC and QA.</b> Quality control tests; quality assurance reviews and approves.</li>
<li><b>RA.</b> Regulatory affairs, or research associate; read the context.</li></ul>
<h2>Learning more</h2>
<p>The NIH maintains a plain-language genetics glossary: [[x:https://www.genome.gov/genetics-glossary|NHGRI Talking Glossary]]. For reading about employers, use [[g:how-to-research-a-biotech-employer|how to research a biotech employer]].
When you meet a new term, write it down with a one-line definition in your own words; within weeks the list becomes a personal study guide.</p>
"""
