"""Long-form sections, part 2."""
from guide_art import flow, ladder, bars, timeline, cards, callout, checklist

ART = {}
DEEP = {}

# ---------------------------------------------------------------- hiring hubs
ART["biotech-hiring-hubs-in-the-us"] = [
    cards([("Northeast", ["Greater Boston and Cambridge", "New Jersey pharma corridor", "Philadelphia and cell and gene therapy", "New York and Long Island"]),
           ("Mid-Atlantic and Southeast", ["Maryland and Washington region", "Research Triangle, North Carolina", "Atlanta and Florida"]),
           ("West and Midwest", ["San Francisco Bay Area", "San Diego", "Seattle", "Chicago, Minneapolis, Madison", "Texas and Colorado"])],
          "Major clusters. Each has a different mix of research, manufacturing and clinical work.")]
DEEP["biotech-hiring-hubs-in-the-us"] = """
{FIG0}
<h2>Why clusters form</h2>
<p>Biotech companies gather where four things overlap: research universities that train scientists, hospitals that run trials, investors who fund young companies and
a supply of laboratory space. Once a cluster forms it feeds itself. People change jobs without moving house, suppliers set up nearby, and new companies spin out of old ones.
That is why a single metropolitan area can account for a large share of the openings you see in [[s:|the home-page search]].</p>
<h2>Reading a hub by what it specialises in</h2>
<p><b>Boston and Cambridge.</b> The densest concentration of discovery-stage companies, large pharma research sites and hospital systems. Roles lean toward research, translational
science and computational biology. Competition is intense and pay is high, but so is the cost of living. Many postings list several hybrid days.</p>
<p><b>New Jersey and the surrounding region.</b> Home to many established pharmaceutical companies, contract research and manufacturing firms and diagnostic laboratories. This is a strong market
for quality, regulatory, clinical operations and manufacturing, and for people who prefer a suburban commute.</p>
<p><b>Philadelphia and its suburbs.</b> A centre for cell and gene therapy, with academic medical centres feeding new companies, plus several large manufacturing sites.</p>
<p><b>Maryland and the Washington region.</b> Close to federal agencies and research institutes, with a mix of vaccines, genomics tools, regulatory consulting and government contractors.</p>
<p><b>Research Triangle, North Carolina.</b> A major location for contract research, clinical trials, agricultural biotechnology and manufacturing, with a lower cost of living than the coasts.</p>
<p><b>San Francisco Bay Area.</b> A long history in therapeutics, tools and genomics, with a strong computational and software culture.</p>
<p><b>San Diego.</b> Known for genomics and diagnostics, antibody discovery and a large number of early-stage companies.</p>
<p><b>Seattle.</b> Immunotherapy, computational biology and strong ties to large technology employers.</p>
<p><b>The Midwest and elsewhere.</b> Chicago, Minneapolis, Madison, St. Louis, Indianapolis and Cleveland have medical device, diagnostics, agricultural and academic strengths. Texas, Colorado, Utah
and Arizona have growing clusters, often with lower costs.</p>
<p>The summaries above are broad generalisations from public knowledge; use the live search to see what is actually open now, and do not assume any employer is hiring because it is in a cluster.</p>
<h2>How to compare locations</h2>
<ol><li><b>Count openings in your field.</b> Use the location filter on the [[s:|search page]] and the [[f:clinical-lab|field landing pages]]. Compare counts and notice whether they cluster in two or three employers or spread across many.</li>
<li><b>Estimate real cost.</b> Compare rent, commute, taxes and childcare, not only salary.</li>
<li><b>Check the depth of the ecosystem.</b> If your employer closes, how many alternatives exist within a reasonable commute?</li>
<li><b>Think about the partner and family.</b> A hub that offers two good careers is worth more than one with a slightly higher salary.</li></ol>
<h2>Relocation</h2>
<p>Moving costs money, so ask early whether the employer offers relocation assistance and what it covers. Some offers include a lump sum; others reimburse specific expenses. If you are
changing regions, mention in your cover note that you plan to move and give a date. Recruiters often skip out-of-area applicants when they cannot tell whether the person is serious.
See [[g:biotech-pay-and-negotiation|negotiating pay]] for how to discuss moving costs.</p>
<h2>Remote and hybrid in a hub-driven industry</h2>
<p>Laboratory work needs people in the building, but computational, clinical operations, regulatory and commercial roles are increasingly flexible. If you want to live outside a hub, target those
functions and read [[g:remote-and-hybrid-work-in-biotech|remote and hybrid work in biotech]].</p>
<h2>Smaller markets, real opportunities</h2>
<p>Outside the big clusters, hospitals, universities, regional diagnostic laboratories, contract manufacturers and agricultural and food companies employ many scientists. They may offer
better work-life balance and faster promotion. Search your state on the site and look at the employers that appear repeatedly: they are your local market.</p>
<h2>Using hubs in your search</h2>
<ul><li>Pick two hubs and one flexible option and set an email alert for each.</li>
<li>Join the local professional groups and attend one event a month. See [[g:networking-in-biotech|networking in biotech]].</li>
<li>Read local business news to learn which companies recently raised money and might hire. [[g:biotech-funding-stages-explained|Funding stages]] explains the signals.</li>
<li>Ask contacts about neighbourhoods and commutes before you accept an offer.</li></ul>
<h2>For international candidates</h2>
<p>Visa rules affect which employers can hire you. Large companies and universities more often sponsor work visas, and some roles are restricted by security rules. Ask about sponsorship
early and politely. The US government's page on employment-based immigration is a starting point: [[x:https://www.uscis.gov/working-in-the-united-states|USCIS: working in the United States]]. This is general information, not legal advice; consult an immigration attorney for your case.</p>
"""

# ---------------------------------------------------------------- internships
ART["biotech-internships-timeline"] = [
    timeline([("Aug-Sep", "Update resume, list targets"), ("Oct-Nov", "Applications open at large firms"), ("Dec-Jan", "First interviews"),
              ("Feb-Mar", "Offers and smaller firms post"), ("Apr-May", "Late openings, confirm housing"), ("Jun-Aug", "Internship, then ask about next steps")],
             "A typical summer-internship year. Dates vary; check each employer's page."),
]
DEEP["biotech-internships-timeline"] = """
{FIG0}
<h2>What an internship is, and is not</h2>
<p>A biotech internship is a fixed-term job, usually ten to twelve weeks in summer, or a longer co-op that alternates with study. You work on a defined project under a supervisor, and often
present your results at the end. The best ones give you real responsibility and a reference. A weak one is a series of errands. You can tell the difference by asking, in the interview, what the
intern project is, who supervises it and what happened to last year's intern.</p>
<h2>Types of internships</h2>
<ul><li><b>Research and development.</b> Bench or computational projects in a discovery or development group.</li>
<li><b>Quality and manufacturing.</b> Work in controlled environments, testing, documentation and process improvement.</li>
<li><b>Clinical operations.</b> Trial coordination, data review and regulatory document support.</li>
<li><b>Data science and bioinformatics.</b> Pipelines, dashboards and machine-learning projects.</li>
<li><b>Business and commercial.</b> Market research, finance, business development and communications.</li>
<li><b>Government and nonprofit research programmes.</b> Many federal institutes, such as the [[x:https://www.training.nih.gov|NIH training programmes]], run structured summer programmes.</li></ul>
<h2>The yearly rhythm</h2>
<p>Large employers recruit early: applications for summer roles can open in the preceding autumn and close within weeks. Smaller companies and startups hire later and often only when funding
and a project align, so keep looking until spring. Academic summer programmes have fixed deadlines, commonly between December and February. Set a calendar reminder for each one.
You can browse current openings in the [[s:intern|internships section]] and the dedicated site at
[[x:https://internships.myjobspotter.com|internships.myjobspotter.com]].</p>
<h2>Building an application for someone with little experience</h2>
<p>Employers know that interns have little experience, so they look for three things: evidence that you finish what you start, enough technical foundation to be trained quickly, and enthusiasm
for the company's work. Support these with:</p>
<ul><li>coursework with laboratory components, listed with the techniques you learned;</li>
<li>a research project, even a short one, described by question, method and result;</li>
<li>programming or data skills with a link to code;</li>
<li>a reference from a professor or supervisor who can speak to reliability.</li></ul>
<p>See [[g:industry-resume-from-academic-cv|converting an academic CV into an industry resume]] for the formatting.</p>
<h2>Where to find openings</h2>
<ol><li>Employer career pages (the site reads many of them directly).</li>
<li>University career centres and handshake-type platforms for students.</li>
<li>Professors and teaching laboratories, who know of local openings.</li>
<li>Professional societies and conferences with student sessions.</li>
<li>Cold emails to small companies, short and specific.</li></ol>
<h2>Writing a cold email</h2>
<p>Keep it under 120 words. Line one: who you are and what you study. Line two: one specific thing about the company's work. Line three: what you can contribute and when you are available.
Attach a one-page resume and ask for a short conversation. Follow up once after a week. A sample structure: "I am a third-year biology student with experience in qPCR and cell culture. I read about
your assay for early detection and would like to learn how you validate it. I am available from late May and can send a resume. Could we speak for fifteen minutes?"</p>
<h2>Interviews for interns</h2>
<p>Expect questions about a project you did, a technique you used and why you want the role. Prepare to explain one experiment from start to finish: the question, the controls, a problem and how you solved it.
Ask your own questions. See [[g:biotech-interview-preparation|interview preparation]].</p>
<h2>Making the most of the summer</h2>
<ul><li>Write down your goals with your supervisor in week one.</li>
<li>Keep a daily log of what you did and learned.</li>
<li>Ask for feedback in week four and week eight, not only at the end.</li>
<li>Meet people in other groups. A coffee with someone in quality or regulatory teaches you the company.</li>
<li>Prepare a short presentation and a one-page summary for your resume.</li>
<li>Ask about return opportunities before the last week.</li></ul>
<h2>Pay and legal basics</h2>
<p>Paid internships are the norm in industry. Unpaid internships at for-profit employers are restricted in the United States; the Department of Labor explains the test:
[[x:https://www.dol.gov/agencies/whd/fact-sheets/71-flsa-internships|DOL fact sheet on internships]]. International students on student visas may need work authorisation for practical training; speak to your school's international office before accepting an offer.</p>
<h2>After the internship</h2>
<p>Send thank-you notes, connect with colleagues, and ask your supervisor for a reference while the work is fresh. If you want a full-time offer, say so clearly in the last weeks. If the company cannot hire you, ask
for introductions. Add the project to your resume with results and numbers.</p>
<h2>If you missed the main season</h2>
<p>Look for spring and fall part-time roles, university laboratory positions, volunteer research, short online courses and project-based work. Many entry-level positions on this site, such as technician and
associate roles, are open all year. Read [[g:job-searching-when-hiring-slows|job searching when hiring slows]] for more ideas.</p>
"""

# ---------------------------------------------------------------- interview prep
ART["biotech-interview-preparation"] = [
    flow([("Recruiter call", "20-30 minutes: fit, pay range, timing"), ("Hiring manager", "Your experience and the team's needs"),
          ("Technical round", "Methods, data or a coding exercise"), ("Seminar", "A talk on your work (often scientists)"),
          ("Panel", "Meet colleagues and cross-functional partners"), ("Offer", "Pay, start date and references")],
         "A typical interview sequence. Not every employer uses every step.", per_row=3),
]
DEEP["biotech-interview-preparation"] = """
{FIG0}
<h2>Preparation that pays off</h2>
<p>Strong candidates prepare in four layers: the company, the role, their own stories and the logistics. Spread it over three evenings so it does not become a last-night scramble.</p>
<p><b>Evening one: the company.</b> Read the website, press releases and any public filings or news. Know the lead product or service, the stage of development, recent funding and who the competitors are.
[[g:how-to-research-a-biotech-employer|How to research a biotech employer]] gives a checklist.</p>
<p><b>Evening two: the role.</b> Re-read the posting and list the five skills it emphasises. For each, write a short example from your experience. See
[[g:how-to-read-a-biotech-job-posting|how to read a posting]].</p>
<p><b>Evening three: practice.</b> Say your answers aloud, ideally to a friend or recorded on your phone. Answers that look fine on paper often ramble when spoken.</p>
<h2>The stories to prepare</h2>
<p>Prepare six short stories, each about ninety seconds, using the structure situation, task, action, result:</p>
<ol><li>A project you are proud of and your exact contribution.</li>
<li>An experiment or analysis that failed and what you did next.</li>
<li>A disagreement with a colleague or supervisor and how it ended.</li>
<li>A time you worked under a tight deadline.</li>
<li>A time you found an error, yours or someone else's, and what you did.</li>
<li>A time you taught or helped a colleague.</li></ol>
<p>These six cover most behavioural questions. Adapt them rather than memorise them word for word.</p>
<h2>Technical questions by role</h2>
<p><b>Bench scientists.</b> Expect to describe a technique you use, controls you would include and how you would troubleshoot a failing result. For example: "Your PCR gives no product. What do you check?" A good answer is a
sequence: template quality, primers, reagents, cycling conditions, controls, equipment.</p>
<p><b>Quality and manufacturing.</b> Expect questions about documentation, deviations and following procedures. "A step in the batch record does not match what you were told verbally. What do you do?" The answer is to follow the
documented process and escalate.</p>
<p><b>Computational roles.</b> Expect a coding or analysis exercise and questions on statistics. See [[g:bioinformatics-careers|bioinformatics careers]].</p>
<p><b>Clinical and regulatory.</b> Expect scenario questions about compliance. Know the terms in [[g:regulatory-alphabet-clia-cap-gmp-glp|the regulatory alphabet]].</p>
<p><b>Commercial and field roles.</b> Expect role plays: explain a technology to a customer, handle an objection, plan a territory.</p>
<h2>The research seminar</h2>
<p>For scientist roles you may be asked to present your work for thirty to forty-five minutes. Industry audiences are mixed, so open with the problem and why it matters, give only the methods needed to trust the results, show
data clearly, and end with what you would do next and how your skills apply to the company. Practise with a timer and leave time for questions. Expect interruptions; they show engagement.</p>
<h2>Questions to ask</h2>
<ul><li>What would success look like in the first six months?</li>
<li>How is the team structured and who would I work with most?</li>
<li>What is the biggest challenge the group faces right now?</li>
<li>How do you make decisions about priorities, and how are they communicated?</li>
<li>What are the next steps and the timeline?</li></ul>
<p>Avoid asking about pay and benefits in the first conversation with a hiring manager unless they raise it; the recruiter is the right person for that.</p>
<h2>Video and phone interviews</h2>
<p>Test your camera, microphone and internet in advance, sit in front of a plain background, keep notes where you can see them without reading, and look at the camera when you speak. For a phone call, stand up: it
lifts your voice. Have a glass of water and a copy of the posting and resume in front of you.</p>
<h2>On the day</h2>
<ul><li>Arrive ten minutes early, or join five minutes early online.</li>
<li>Bring copies of your resume and a notebook.</li>
<li>Be polite to everyone you meet, including reception and laboratory staff.</li>
<li>Dress one step above what people wear there. If you are not sure, ask the recruiter.</li>
<li>If you do not know an answer, say how you would find out.</li></ul>
<h2>After the interview</h2>
<p>Send a short thank-you within a day, naming one specific topic from the conversation. If you do not hear back by the date given, one polite follow-up is appropriate. If you receive a rejection, thank them and
ask for feedback; a few will answer. Keep a record of questions that surprised you and improve for next time.</p>
<h2>Handling an offer</h2>
<p>Ask for the offer in writing, take at least a day to review it, and compare it with your priorities, not only salary. See [[g:biotech-pay-and-negotiation|pay and negotiation]] for how to respond.</p>
<h2>Common mistakes</h2>
<ul><li>Criticising a past employer.</li>
<li>Describing team results as only your own, or only the team's.</li>
<li>Saying "I am a perfectionist" as a weakness. Give a real, manageable one.</li>
<li>Not knowing the company's product.</li>
<li>Asking no questions.</li></ul>
""" + checklist("The night before", ["Answers to six stories rehearsed aloud", "Three company facts you can mention", "Five questions written down", "Route or video link tested", "Clothes and documents ready"])

# ---------------------------------------------------------------- pay
ART["biotech-pay-and-negotiation"] = [
    flow([("Research", "Posted ranges and public data"), ("Anchor", "Know your number and walk-away point"), ("Listen", "Let them name a range first when possible"),
          ("Counter", "Ask for a specific figure with reasons"), ("Trade", "Consider bonus, equity, start date, title"), ("Confirm", "Get the final terms in writing")],
         "A calm negotiation sequence.", per_row=3)]
DEEP["biotech-pay-and-negotiation"] = """
{FIG0}
<h2>Where pay information comes from</h2>
<p>Several states and cities now require employers to post pay ranges in job advertisements, which is why a growing share of listings on this site show a range. Beyond postings, use the US Bureau of Labor Statistics
Occupational Employment and Wage Statistics ([[x:https://www.bls.gov/oes/|BLS OEWS]]) for broad occupation data, professional-society salary surveys, public filings of larger companies, and conversations with colleagues.
Treat any single number as a hint, not a fact. Ranges vary by city, company stage, and whether the role is lab, computational or commercial.</p>
<h2>What affects pay</h2>
<ul><li><b>Level and scope.</b> Moving a level typically matters more than negotiating inside a level. See [[g:biotech-career-ladders|career ladders]].</li>
<li><b>Location.</b> Cost-of-living adjustments differ by employer; some use a single national band, others adjust by city.</li>
<li><b>Company stage.</b> Established firms pay more cash and offer steady bonuses. Startups pay less cash and give equity. See [[g:startup-or-big-pharma|startup or big pharma]].</li>
<li><b>Scarce skills.</b> Experience with new modalities, machine learning or regulatory submissions can command a premium.</li>
<li><b>Education.</b> A doctorate often places you at a higher entry level in research roles.</li></ul>
<h2>Total compensation</h2>
<p>Compare offers on the total package:</p>
<ul><li><b>Base salary.</b> The fixed amount.</li>
<li><b>Bonus.</b> Often a percentage of base, depending on company and personal performance. Ask for the target and the recent payout history.</li>
<li><b>Equity.</b> Options or restricted stock. Ask how many shares, what fraction of the company that is, the vesting schedule, and the exercise price. Options in a private company may never be worth anything.</li>
<li><b>Retirement.</b> The employer match to a 401(k) is part of pay.</li>
<li><b>Health insurance.</b> Premiums and deductibles vary widely and can be worth thousands of dollars.</li>
<li><b>Time off, flexibility and development budget.</b></li>
<li><b>Relocation and signing bonus.</b> A signing bonus often covers a bonus you leave behind.</li></ul>
<h2>When the conversation about pay happens</h2>
<p>A recruiter usually asks about expectations early. Where the law allows, you are not required to disclose your current pay, and many states prohibit employers from asking. A good reply is: "I am looking for a range that is
competitive for this role and location. What range has been approved?" If pressed, give a researched range that has your target at the lower third.</p>
<h2>Making the counter</h2>
<p>When an offer arrives, thank the employer, say you are excited and ask for time. Then counter once, in writing or by phone, with a number and a reason: "Based on my experience with validated pipelines and the market range
for senior scientists in this region, I was hoping for X. Is there flexibility?" Be specific and pleasant. A counter of about five to ten percent above the offer is common, but the figure should rest on evidence.</p>
<p>If the base cannot move, ask about a signing bonus, an earlier review date, additional vacation, a title adjustment, remote days or training support.</p>
<h2>Negotiating when you have little leverage</h2>
<p>Early-career candidates can still negotiate, particularly on start date, relocation, training and the review timeline. Ask politely and be ready to accept the first offer if it is fair; do not threaten to leave.</p>
<h2>Equity at startups</h2>
<p>Ask: What is the strike price? What was the last valuation? How many shares are outstanding? What happens if the company is acquired? How long do I have to exercise after I leave? Learn the difference between options and restricted
stock, and consider taxes. A tax adviser can explain the details for your situation; this guide gives general information only.</p>
<h2>Counteroffers from your current employer</h2>
<p>If you resign and your employer counters, think about why you wanted to leave. Pay is rarely the only reason, and a raise does not fix a poor manager or a stalled role.</p>
<h2>Know your numbers</h2>
<p>Write down: your minimum acceptable package, your target and your ideal. Add your reasons for each. This prevents emotional decisions in the moment.</p>
<h2>After you accept</h2>
<p>Get the final terms in writing before you resign from your current job. Check start date, title, base, bonus, equity details, benefits start date and any contingencies, such as a background check.</p>
<h2>Raises and promotions</h2>
<p>Keep a record of your accomplishments, ask for a meeting a few months before the review cycle, and bring evidence of larger scope: projects led, people trained, savings made. Ask what the next level requires. If the answer is unclear, compare it with openings elsewhere; the [[s:|search page]] shows what other employers expect at your level.</p>
""" + callout("A caution", "Pay figures in this guide are deliberately omitted. They change with time, region and employer, and a number copied from an article can mislead. Use current, local sources.")

# ---------------------------------------------------------------- regulatory
ART["regulatory-alphabet-clia-cap-gmp-glp"] = [
    cards([("Testing patients", ["CLIA: federal rules for laboratories that report results", "CAP: accreditation by peer inspection", "State licences: for example New York", "ISO 15189: international quality standard"]),
           ("Making products", ["GMP or cGMP: how medicines and cell therapies are made", "ISO 13485: medical device quality", "QSR or QMSR: FDA device quality rules", "Validation: proof that a process works"]),
           ("Doing studies", ["GLP: nonclinical safety studies", "GCP: clinical trials with people", "IRB: ethics review", "HIPAA: privacy of health information"])],
          "Three families of rules. The one you meet depends on what the company does.")]
DEEP["regulatory-alphabet-clia-cap-gmp-glp"] = """
{FIG0}
<h2>Why the rules matter to your career</h2>
<p>Almost every job posting in diagnostics, manufacturing or clinical research mentions at least one of these acronyms. Employers use them to select people who already understand how regulated work differs from
academic research. If you know the vocabulary, you can say so truthfully in your resume and your interview, and you will understand which problems the company worries about.</p>
<h2>The principles behind all of them</h2>
<ol><li><b>Written procedures.</b> Work follows a standard operating procedure that someone reviewed and approved.</li>
<li><b>Training records.</b> You may perform a task only after you were trained and the training was documented.</li>
<li><b>Traceability.</b> Every sample, reagent, instrument and person involved can be identified.</li>
<li><b>Contemporaneous documentation.</b> You write what you did when you did it, in ink or an approved electronic system, and corrections are visible.</li>
<li><b>Change control.</b> Changes to a process or software are proposed, assessed and approved before they are made.</li>
<li><b>Independent review.</b> A second person, or a separate quality unit, checks the records.</li></ol>
<p>If you can describe these principles with an example from your own work, you are already speaking the language.</p>
<h2>CLIA, CAP and state requirements</h2>
<p>The Clinical Laboratory Improvement Amendments set federal standards for laboratory testing on human specimens used to inform health care. They address personnel qualifications, quality control, proficiency testing,
and inspections. See the federal programme page: [[x:https://www.cms.gov/medicare/quality/clinical-laboratory-improvement-amendments|CMS: CLIA]]. The College of American Pathologists runs a widely used accreditation programme with detailed checklists:
[[x:https://www.cap.org|CAP]]. Some states, notably New York, have their own approval rules. Laboratory directors carry legal responsibility, and many technologists and supervisors need specific education and, in some states, licences.
For careers in this setting, see [[g:clinical-genomics-and-diagnostics-careers|clinical genomics and diagnostics careers]] and [[g:understanding-diagnostics-lab-job-titles|lab job titles]].</p>
<h2>FDA and medical devices</h2>
<p>Many diagnostic kits and software tools are regulated as medical devices by the Food and Drug Administration. Companies selling such products need design controls, risk management, complaint handling and quality systems.
Common terms are 510(k) (clearance by showing similarity to an existing device), De Novo (a pathway for novel lower-risk devices) and PMA (premarket approval for higher-risk devices). Tests developed and used within a single laboratory have followed
a different route historically, and the policy has been evolving; follow current guidance before assuming the status of any test. The FDA's medical-device pages are a good starting point: [[x:https://www.fda.gov/medical-devices|FDA medical devices]].</p>
<h2>GMP: making medicines and cell therapies</h2>
<p>Good manufacturing practice, often written cGMP for "current", governs how drugs, biologics and cell and gene therapies are made. The aims are consistent quality and patient safety. Typical elements are controlled rooms,
gowning, environmental monitoring, qualified equipment, approved suppliers, batch records, deviation investigations and release testing. See [[g:cell-and-gene-therapy-careers|cell and gene therapy careers]] and
[[g:cro-and-cdmo-careers|CRO and CDMO careers]]. The FDA overview of drug development is at [[x:https://www.fda.gov/drugs/development-approval-process-drugs|FDA: drug development and approval]].</p>
<h2>GLP and GCP: studies</h2>
<p>Good laboratory practice applies to nonclinical safety studies submitted to regulators, such as toxicology studies in animals. It demands protocols, a study director, quality assurance audits and archived raw data.
Good clinical practice is an international standard for the design and conduct of trials involving people, and it protects participants and data integrity. You can learn more from the public trial registry at
[[x:https://clinicaltrials.gov|ClinicalTrials.gov]]. Institutional review boards approve and oversee human research.</p>
<h2>Data integrity and privacy</h2>
<p>Regulators emphasise data integrity, often summarised as ALCOA: attributable, legible, contemporaneous, original and accurate. Electronic systems must have access controls and audit trails. For health data,
the Health Insurance Portability and Accountability Act sets privacy and security rules in the United States, and the General Data Protection Regulation affects data about people in Europe.</p>
<h2>Validation, qualification and verification</h2>
<p><b>Qualification</b> shows that equipment is installed correctly and works as intended. <b>Validation</b> shows that a process or method consistently produces results that meet requirements. <b>Verification</b> confirms
that a specific requirement was met. The words are used differently across industries, so ask what a company means.</p>
<h2>Deviations, CAPA and audits</h2>
<p>A deviation is any departure from a procedure. Corrective and preventive action (CAPA) is the process of finding the root cause and preventing recurrence. Audits and inspections check compliance; they can be internal, by customers
or by regulators. A calm, honest attitude toward mistakes is the most valued trait in a regulated setting: report problems promptly and document them.</p>
<h2>How to describe your experience</h2>
<ul><li>"Followed SOPs and maintained documentation in a CLIA-regulated laboratory."</li>
<li>"Authored three SOPs and trained four colleagues."</li>
<li>"Participated in a CAP inspection and corrected two findings."</li>
<li>"Prepared batch records and supported deviation investigations under cGMP."</li></ul>
<p>Only claim what you did. Interviewers will ask for specifics. If you lack regulated experience, look for training courses, industry certifications and entry-level quality roles. Browse
[[f:regulatory-medical|regulatory and medical jobs]] and [[f:manufacturing-quality|manufacturing and quality jobs]].</p>
<h2>Where to learn more</h2>
<p>Professional organisations such as the Regulatory Affairs Professionals Society ([[x:https://www.raps.org|RAPS]]) and the American Society for Quality ([[x:https://asq.org|ASQ]]) publish learning material and offer certifications.
The standards themselves are available from the issuing bodies, and many employers provide training on joining.</p>
"""

# ---------------------------------------------------------------- sequencing
ART["sequencing-technologies-for-job-seekers"] = [
    cards([("Short-read sequencing", ["Reads of about 50 to 300 bases", "High accuracy and low cost per base", "Workhorse for panels, exomes and RNA-seq", "Weak on repeats and large rearrangements"]),
           ("Long-read sequencing", ["Reads of thousands to millions of bases", "Resolves repeats, structural variants and phasing", "Accuracy has improved steadily", "Used in research and a growing number of clinical tests"]),
           ("Other methods", ["Sanger: confirms single targets", "Digital PCR: counts known targets precisely", "Arrays: genotype many known sites", "Single-cell and spatial: cell-level maps"])],
          "Each approach answers a different question.")]
DEEP["sequencing-technologies-for-job-seekers"] = """
{FIG0}
<h2>What "sequencing" means at work</h2>
<p>Sequencing reads the order of the letters in DNA or RNA. Behind a job title that mentions sequencing are many different tasks: preparing libraries, operating instruments, monitoring quality, building pipelines, interpreting results
and supporting customers. Understanding the main platforms and workflows helps you read postings and speak about your experience accurately. If you work on the analysis side, [[g:bioinformatics-careers|bioinformatics careers]] goes deeper.</p>
<h2>The workflow in plain language</h2>
<ol><li><b>Sample.</b> Blood, saliva, tissue, a swab or cultured cells.</li>
<li><b>Extraction.</b> DNA or RNA is isolated and quantified. Quality at this step determines everything after it.</li>
<li><b>Library preparation.</b> The nucleic acid is fragmented, tagged with adapters and often with barcodes that identify the sample, then amplified or enriched for targets.</li>
<li><b>Sequencing.</b> The instrument reads the library and produces raw data.</li>
<li><b>Primary and secondary analysis.</b> Base calling, quality control, alignment to a reference and calling of variants or counting of reads.</li>
<li><b>Tertiary analysis and reporting.</b> Annotation, interpretation and a report to a researcher or clinician.</li></ol>
<h2>Short-read platforms</h2>
<p>Short-read sequencing dominates clinical and research work today because it is accurate and cost-effective. Large instruments from several manufacturers can process thousands of samples a week, while benchtop instruments suit
smaller laboratories and panels. Typical job skills include library preparation, automation with liquid-handling robots, instrument maintenance, quality control and troubleshooting problems such as low yield or index contamination.</p>
<h2>Long-read platforms</h2>
<p>Long-read technologies read much longer stretches of DNA or RNA, which helps with repetitive regions, large structural changes, haplotype phasing and complete transcripts. They include approaches based on nanopores and on single-molecule
fluorescence. Roles combine wet-laboratory skill with software familiarity, because data formats and error profiles differ from short reads. Interest in long reads is growing in rare-disease and oncology research; our [[g:clinical-genomics-and-diagnostics-careers|clinical genomics guide]]
describes where they appear.</p>
<h2>Targeted and enrichment approaches</h2>
<p>Many clinical tests do not sequence the whole genome. They sequence a panel of selected genes or an exome. Two common strategies are hybrid capture (probes pull down the regions of interest) and amplicon sequencing
(PCR amplifies them). Capture handles large panels and is more tolerant of variation at primer sites, whereas amplicon methods are quicker and use less input. Knowing the trade-offs is a staple of technical interviews.</p>
<h2>RNA and single-cell methods</h2>
<p>RNA sequencing measures gene expression and detects fusions and splicing. Single-cell methods profile individual cells and need careful sample handling; spatial methods add tissue location. These areas lean on computational skill, and you
can follow openings in [[f:research-development|research and development jobs]] and [[f:ai-ml-data-science|AI, machine-learning and data science jobs]].</p>
<h2>Non-sequencing relatives</h2>
<p>Quantitative PCR, digital PCR, microarrays, mass spectrometry and flow cytometry appear in the same laboratories and postings. Digital PCR counts molecules of a known target with high precision and is valued for monitoring low-level disease.
Mass spectrometry is central to proteomics and metabolomics.</p>
<h2>Quality metrics you should recognise</h2>
<ul><li><b>Coverage or depth:</b> how many times each position is read.</li>
<li><b>Q scores:</b> a measure of base-call confidence.</li>
<li><b>Duplication rate:</b> how many reads are copies of the same original molecule.</li>
<li><b>On-target rate:</b> the fraction of reads in the intended regions.</li>
<li><b>Uniformity:</b> how evenly coverage is spread.</li>
<li><b>Contamination and sample identity checks:</b> do the data match the expected person?</li></ul>
<h2>Common failure modes</h2>
<p>Low input, degraded samples, inhibitors carried from extraction, adapter dimers, index hopping, over-clustering and cross-contamination all produce recognisable patterns. In interviews, being able to describe how you detected and fixed one of these
shows practical experience.</p>
<h2>How to describe sequencing experience on a resume</h2>
<p>Name the platforms and the steps you handled, the number of samples, the metrics you tracked and any validation or accreditation work. Example: "Prepared and sequenced 200 hybrid-capture libraries a month on benchtop and high-throughput
instruments; maintained run-level quality metrics and troubleshot low-complexity libraries." See [[g:industry-resume-from-academic-cv|resume advice]].</p>
<h2>Learning more</h2>
<p>The National Human Genome Research Institute has plain-language explainers: [[x:https://www.genome.gov/about-genomics/fact-sheets|NHGRI fact sheets]]. The NCBI hosts data and tutorials: [[x:https://www.ncbi.nlm.nih.gov|NCBI]]. Manufacturers publish technical notes and training videos for free.
Practise with public data sets and set up an alert for [[s:sequencing|sequencing jobs]] to see which platforms employers name.</p>
"""
