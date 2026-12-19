"""Long-form sections, part 4: the five shortest guides."""
from guide_art import flow, ladder, bars, timeline, cards, callout, checklist

ART = {}
DEEP = {}

# ---------------------------------------------------------------- research employer
ART["how-to-research-a-biotech-employer"] = [
    flow([("Product", "What do they make or test?"), ("Money", "Cash, funding, revenue"), ("News", "Last twelve months"), ("People", "Leaders and your future team"),
          ("Science", "Papers, patents, data"), ("Culture", "Reviews and conversations")],
         "Six lenses on any employer. Spend twenty minutes on each before an interview.", per_row=3)]
DEEP["how-to-research-a-biotech-employer"] = """
{FIG0}
<h2>Why this is worth an evening</h2>
<p>Biotech employers differ more than most industries. Two companies with the same job title can offer completely different security, pay and learning. Research tells you which kind you are looking at and gives you material for sharper
interview questions. It also makes your application stand out, because few candidates arrive knowing the product.</p>
<h2>Where to look, source by source</h2>
<ul><li><b>The company website.</b> Read the pipeline or product pages, the careers page and the news section. Note dates: a website whose last news item is two years old tells its own story.</li>
<li><b>The regulatory and financial filings of public companies.</b> The US Securities and Exchange Commission database ([[x:https://www.sec.gov/edgar/searchedgar/companysearch|SEC EDGAR]]) holds annual and quarterly reports. The
risk-factor section and the liquidity section are the most informative; they state in plain words what could go wrong and how long the cash lasts.</li>
<li><b>Clinical trial registries.</b> [[x:https://clinicaltrials.gov|ClinicalTrials.gov]] lists trials sponsored by the company, their status and their timelines.</li>
<li><b>Patent and publication databases.</b> [[x:https://pubmed.ncbi.nlm.nih.gov|PubMed]] and [[x:https://patents.google.com|Google Patents]] show what the scientists are doing.</li>
<li><b>Regulatory databases.</b> The FDA publishes approvals and clearances: [[x:https://www.fda.gov/drugs/development-approval-process-drugs|FDA drug approval information]].</li>
<li><b>News.</b> Industry news sites, local business journals and press releases.</li>
<li><b>People.</b> Professional networking sites, conference programmes and the interviewers' own publications.</li></ul>
<h2>Reading a pipeline page</h2>
<p>A pipeline chart shows each product as a bar running from discovery through preclinical, Phase 1, Phase 2, Phase 3 and approval. Look at how far the lead programme has advanced, how many programmes there are, and whether
any appear to have stalled. A company with a single programme in early development carries more risk than one with several. For terms, see [[g:biotech-glossary|the glossary]].</p>
<h2>Reading the money</h2>
<p>Look for three numbers: cash on hand, quarterly spending (the burn rate) and the runway the company states. Divide cash by monthly spending to estimate months of operation. A runway under a year, with no announced financing, is a warning;
the company may raise money, cut staff or both. Funding patterns are explained in [[g:biotech-funding-stages-explained|funding stages]].</p>
<h2>Warning signs and good signs</h2>
<ul><li><b>Warning:</b> several senior departures within a year; a trial that missed its goal followed by silence; repeated restructuring; postings that stay open for many months; many roles for the same job.</li>
<li><b>Good:</b> a recent financing with a multi-year runway; a partnership with an established company; consistent hiring in the team you want; leaders who have built companies before.</li></ul>
<h2>Researching the team</h2>
<p>Your manager matters more than the company logo. Find the hiring manager's background, their publications and how long they have been there. In the interview ask how the team works, how decisions are made and what happened to the previous occupant of the role.</p>
<h2>Culture without the noise</h2>
<p>Employee review sites skew toward strong opinions, so look for themes that repeat across many reviews, not single comments. Ask people you know to describe the culture, and ask the interviewers: "What do you like most and least about working here?"</p>
<h2>Competitors and context</h2>
<p>Know the main competitors and what makes this company different. In diagnostics, ask who the customers are, who pays and whether insurers reimburse the test. In therapeutics, ask what existing treatments offer and what unmet need the company addresses.</p>
<h2>A one-page company brief</h2>
<p>After researching, fill in a half-page summary: what they do in a sentence, stage and funding, three recent events, three names, two questions for the interview and one thing you would like to contribute. Review it before each interview;
it also helps you compare several employers fairly. [[g:biotech-interview-preparation|Interview preparation]] shows how to use it.</p>
<h2>Using the site</h2>
<p>The [[s:|search page]] lists jobs by employer, and the [[f:research-development|field pages]] show who hires in each area. Looking at all open roles of one company reveals which teams are growing. Many roles in one function suggest an expansion; a single, long-open role
may reflect a hard-to-fill need or a stalled search.</p>
"""

# ---------------------------------------------------------------- funding stages
ART["biotech-funding-stages-explained"] = [
    timeline([("Grants", "University research"), ("Seed", "Prove the idea"), ("Series A", "Build team, first data"), ("Series B+", "Trials or scale-up"),
              ("IPO", "Public shares"), ("Partner or acquire", "Larger company joins")],
             "A common path. Many companies skip steps, raise bridges or follow a different order.")]
DEEP["biotech-funding-stages-explained"] = """
{FIG0}
<h2>Why money shapes your job</h2>
<p>Drug development is expensive and slow. A single programme can need years of spending before there is a product to sell. Diagnostic and tool companies reach revenue sooner, but they also invest heavily in validation and sales. Because of this, a biotech
company's funding stage predicts many things you care about: how many people it can hire, how safe the jobs are, what the culture feels like and what kind of pay it offers.</p>
<h2>The stages in more detail</h2>
<p><b>Grants and academic roots.</b> Many companies begin in a university or institute. Public funding pays for the early science, and licensing offices help the founders spin out a company. Small business grant programmes exist for
early-stage firms; see the [[x:https://www.sbir.gov|SBIR and STTR programmes]].</p>
<p><b>Seed.</b> The first outside investment, often from angel investors or specialised funds. The money pays a few people and rented laboratory space for a year or two. Roles are often broad. Equity is a large part of pay.</p>
<p><b>Series A.</b> A larger round that pays for a team, generates data that convinces the next investors and often supports the first regulated studies. The company may have ten to fifty employees.</p>
<p><b>Series B and later.</b> Bigger rounds fund clinical trials, manufacturing build-outs or commercial teams. Hiring expands across functions such as quality, regulatory and clinical operations.</p>
<p><b>Crossover and IPO.</b> A crossover round brings in investors who also buy public stock. An initial public offering sells shares to the public and raises more cash, with greater transparency: the company must file regular reports. See
[[g:how-to-research-a-biotech-employer|how to research an employer]] for how to read them.</p>
<p><b>Follow-on offerings and debt.</b> Public companies raise more money by selling more shares or by borrowing. Dilution and debt service affect the company's flexibility.</p>
<p><b>Partnerships.</b> A larger company may license a programme and pay an upfront fee, milestone payments and royalties. These deals bring cash without selling shares and signal that an experienced buyer has reviewed the data.</p>
<p><b>Acquisition.</b> A larger company buys the whole firm. Employees may keep their jobs, be integrated, or be laid off, depending on the deal.</p>
<h2>What changes for employees at each stage</h2>
<ul><li><b>Pay.</b> Cash pay rises as the company matures, while the share of equity falls. See [[g:biotech-pay-and-negotiation|pay and negotiation]].</li>
<li><b>Structure.</b> Early on, people wear many hats; later, roles specialise and processes arrive. Compare in [[g:startup-or-big-pharma|startup or big pharma]].</li>
<li><b>Risk.</b> The main risks shift from running out of cash to clinical or commercial disappointment.</li>
<li><b>Hiring.</b> After a financing, hiring often starts within weeks.</li></ul>
<h2>Reading funding news</h2>
<p>When you see an announcement, note the amount, the investors, the use of proceeds and any stated runway. A round led by experienced specialist investors, with existing investors participating, is generally a good sign. A "bridge" or an
extension may mean that the company needed more time. Cuts in staff soon after a raise would be unusual and worth asking about.</p>
<h2>Funding cycles</h2>
<p>Biotech funding rises and falls with market conditions and interest rates. In strong periods, companies raise easily and hire widely. In weak ones, they conserve cash, merge or close. Knowing this protects you from reading a hiring slowdown as personal.
See [[g:job-searching-when-hiring-slows|job searching when hiring slows]].</p>
<h2>Revenue-based companies</h2>
<p>Diagnostics, tools and service companies earn revenue and may be profitable. Their health shows in customer growth, reimbursement decisions and margins, not clinical trials. Look at customers and contracts. For many of the roles on this site, such as
[[f:clinical-lab|clinical laboratory jobs]] and [[f:sales-field|sales and field jobs]], this is the relevant view.</p>
<h2>Questions to ask during interviews</h2>
<ul><li>When was the last financing, and how long does it fund the company?</li>
<li>What milestones must be reached before the next raise?</li>
<li>How would a delay or a negative result affect the team?</li>
<li>Is the company planning to hire in my area during the next year?</li></ul>
<p>Asking politely and listening carefully usually earns respect. Evasive answers are informative too.</p>
<h2>Equity basics</h2>
<p>If you receive options, ask how many were granted, what fraction of the company that represents, the strike price, the vesting schedule and the exercise window after you leave. Seek tax advice. Most startup equity ends up worth little, so negotiate cash pay that you can live on.</p>
"""

# ---------------------------------------------------------------- remote hybrid
ART["remote-and-hybrid-work-in-biotech"] = [
    cards([("Mostly remote", ["Bioinformatics and software", "Biostatistics, data management", "Medical writing, regulatory", "Clinical project management", "Some commercial roles"]),
           ("Hybrid", ["Scientists who split bench and desk time", "Clinical operations at larger firms", "Quality documentation and systems", "Business functions"]),
           ("On site", ["Bench research", "Manufacturing", "Clinical laboratories", "Facilities and logistics", "Field roles travel to customers"])],
          "Typical patterns by function. Policies vary by employer and change over time.")]
DEEP["remote-and-hybrid-work-in-biotech"] = """
{FIG0}
<h2>The honest picture</h2>
<p>Biotech depends on physical work: pipetting, running instruments, making product, handling patient samples. For that reason, the share of fully remote roles is smaller than in software or finance. But around the laboratory is a large group of people whose
work is on screens, and for them flexibility is common. In the last few years many employers also introduced "hybrid" policies for scientists who split their time between the bench and the desk. Policies change as companies reassess costs and culture, so read each posting and
ask directly in interviews. You can filter for remote roles on the [[s:|search page]] using the work-arrangement filter.</p>
<h2>Which functions allow flexibility</h2>
<ul><li><b>Computational biology and data science.</b> Work is on cloud or cluster systems. See [[f:bioinformatics-computational-biology|bioinformatics jobs]] and [[f:ai-ml-data-science|AI and data science jobs]].</li>
<li><b>Biostatistics and clinical data.</b> Programming and analysis. See [[f:biostatistics-clinical-data|biostatistics and clinical data jobs]].</li>
<li><b>Clinical operations.</b> Project managers, trial managers and monitors, with some travel. See [[f:clinical-development|clinical development jobs]].</li>
<li><b>Regulatory, medical and writing.</b> Document-based work. See [[f:regulatory-medical|regulatory and medical jobs]].</li>
<li><b>Commercial and field.</b> Customer-facing staff work from home and travel to customers. See [[f:sales-field|sales and field jobs]].</li>
<li><b>Business and software roles.</b> Finance, people operations, product and engineering. See [[f:business-operations|business and operations jobs]] and [[f:software-it|software and IT jobs]].</li></ul>
<h2>Reading the words in a posting</h2>
<p><b>Remote</b> may mean "from anywhere in the country", "from one of these states" or "from home near our site". <b>Hybrid</b> may mean one day or four days on site. <b>Field-based</b> means you work from home and travel. <b>Remote-first</b>
means the company designs processes for distributed teams, which is different from "remote allowed". If a posting does not say, ask. Our [[g:how-to-read-a-biotech-job-posting|posting guide]] has more on reading these details.</p>
<h2>Applying for remote roles</h2>
<ul><li>Demonstrate written communication: clear emails, documentation, a concise resume.</li>
<li>Show self-direction with examples: a project you ran with little supervision.</li>
<li>Mention tools you have used for distributed work: shared repositories, ticketing systems, video meetings.</li>
<li>Be ready for competition; remote roles attract applicants from the whole country.</li></ul>
<h2>Tax, legal and practical points</h2>
<p>Working from a state different from your employer's affects tax withholding, employment law and sometimes benefits. Many companies hire only in states where they are registered. Check whether the employer will pay for equipment, internet and a co-working
space. For laboratory staff on hybrid schedules, ask which days are required. This is general information; for personal situations consult a tax adviser.</p>
<h2>Making flexible work succeed</h2>
<ol><li><b>Over-communicate.</b> Share plans and progress in writing so colleagues know what you are doing.</li>
<li><b>Schedule relationships.</b> Plan regular one-to-one calls and in-person visits.</li>
<li><b>Protect boundaries.</b> Set working hours and stop at the end of them.</li>
<li><b>Document decisions.</b> Remote teams rely on records, not corridor conversations.</li>
<li><b>Make yourself visible.</b> Ask for feedback and share results, since out of sight can mean out of mind at promotion time.</li></ol>
<h2>Career effects</h2>
<p>Early-career people often learn faster by being on site: they watch, ask and absorb. Experienced people may value flexibility more. Consider asking about the proportion of the team that is remote, how promotions are decided for remote staff, and
how often the whole team meets.</p>
<h2>Negotiating flexibility</h2>
<p>If a role is listed as on site but could be partly remote, ask once the employer has shown interest. Propose a trial: two remote days for three months, then review. Tie the request to results, not to convenience. See [[g:biotech-pay-and-negotiation|pay and negotiation]].</p>
<h2>Where the trend is heading</h2>
<p>Large pharmaceutical companies and some tools companies have asked staff to return to sites more often, while smaller companies and computational teams remain flexible. Expect continued variation, and keep an eye on the policies of the employers you are interested in.</p>
"""

# ---------------------------------------------------------------- 30-day
ART["thirty-day-biotech-job-search-plan"] = [
    timeline([("Days 1-7", "Define the target"), ("Days 8-14", "Prepare materials"), ("Days 15-21", "Apply and reach out"), ("Days 22-30", "Interview and improve")],
             "Four weeks, about ten hours a week. Adjust to your situation.")]
DEEP["thirty-day-biotech-job-search-plan"] = """
{FIG0}
<h2>How to use this plan</h2>
<p>The earlier section outlines the four weeks. Here is the detail: a day-by-day schedule, tools to use and what to do when something goes wrong. Take it as a template, not a prison. If you have only five hours a week, stretch it to sixty days.
If you are employed, protect your current work and keep your search confidential.</p>
<h2>Week 1: define the target</h2>
<ul><li><b>Day 1.</b> Write down what you want in the next job: function, level, environment and non-negotiables such as location or pay floor.</li>
<li><b>Day 2.</b> Read twenty postings on the [[s:|search page]]. Copy the repeated requirements into a document.</li>
<li><b>Day 3.</b> Compare your skills with the list. Mark strengths, gaps and things you can learn quickly.</li>
<li><b>Day 4.</b> Choose two or three target titles. See [[g:biotech-career-ladders|career ladders]] to choose the right level.</li>
<li><b>Day 5.</b> List thirty companies. Use the [[f:research-development|field pages]] and state filters, and sort them by interest.</li>
<li><b>Day 6.</b> Build a tracker: company, role, link, date applied, contact, status and next step.</li>
<li><b>Day 7.</b> Rest, and set up alerts using the "Set Up Email Alert" button on the search page.</li></ul>
<h2>Week 2: prepare the materials</h2>
<ul><li><b>Day 8.</b> Write the master resume with every achievement and number. See [[g:industry-resume-from-academic-cv|resume advice]].</li>
<li><b>Day 9.</b> Create a tailored version for each target title.</li>
<li><b>Day 10.</b> Draft a cover note template with three paragraphs.</li>
<li><b>Day 11.</b> Update your professional profile and ask two people for recommendations.</li>
<li><b>Day 12.</b> Write your six interview stories. See [[g:biotech-interview-preparation|interview preparation]].</li>
<li><b>Day 13.</b> Ask a trusted friend or mentor to review your resume.</li>
<li><b>Day 14.</b> Rest, or fix what the reviewer found.</li></ul>
<h2>Week 3: apply and reach out</h2>
<ul><li><b>Days 15 to 17.</b> Apply to five to ten roles that match closely, each with a tailored resume.</li>
<li><b>Day 18.</b> Send five messages to contacts. See [[g:networking-in-biotech|networking in biotech]].</li>
<li><b>Day 19.</b> Research two companies in depth using [[g:how-to-research-a-biotech-employer|the employer checklist]].</li>
<li><b>Day 20.</b> Attend a seminar or an online event and speak to one person.</li>
<li><b>Day 21.</b> Review the tracker and send follow-ups to anyone who replied.</li></ul>
<h2>Week 4: interview and improve</h2>
<ul><li><b>Day 22.</b> Practise answers aloud and time yourself.</li>
<li><b>Day 23.</b> Do a mock interview with a friend.</li>
<li><b>Days 24 to 26.</b> Apply to five more roles, and follow up on week-three applications.</li>
<li><b>Day 27.</b> Hold two informational conversations.</li>
<li><b>Day 28.</b> Review what worked: which messages and titles produced replies?</li>
<li><b>Day 29.</b> Update the resume and targets.</li>
<li><b>Day 30.</b> Plan the next thirty days.</li></ul>
<h2>Metrics to watch</h2>
<ul><li>Applications sent per week (aim for five to ten).</li>
<li>Conversations with people per week (aim for three).</li>
<li>Reply rate on applications. If it is under ten percent after thirty applications, revisit the resume or the targets.</li>
<li>Interviews per month.</li></ul>
<h2>Troubleshooting</h2>
<p><b>No replies.</b> Check that your resume mirrors the posting's language, that the targets match your level, and that you applied through the company's own site. Add networking: referrals multiply response rates.</p>
<p><b>Interviews but no offers.</b> Practise stories and questions; ask for feedback; research companies more deeply.</p>
<p><b>Offers below expectations.</b> See [[g:biotech-pay-and-negotiation|pay and negotiation]].</p>
<p><b>Feeling overwhelmed.</b> Cut the plan to two tasks a day. Consistency beats volume. See [[g:job-searching-when-hiring-slows|job searching when hiring slows]].</p>
<h2>Tools</h2>
<p>A spreadsheet for tracking, a calendar for reminders, a document folder for resumes, a notes app for company briefs and a timer for interview practice are enough. Use this site's email alerts so new matches arrive without searching daily.</p>
""" + checklist("By day thirty you should have", ["A clear target and a list of companies", "A tailored resume for each title", "At least fifteen applications sent", "At least ten conversations with people", "A plan for the next month"])

# ---------------------------------------------------------------- lab titles
ART["understanding-diagnostics-lab-job-titles"] = [
    ladder([("Accessioner or technician", "Receives samples, prepares reagents, runs routine steps"),
            ("Technologist or laboratory scientist", "Performs and reviews tests under the quality system"),
            ("Lead or supervisor", "Runs a bench or shift, trains staff, reviews records"),
            ("Manager", "Staffing, budget, inspections and operations"),
            ("Laboratory director", "Legal responsibility for the quality of testing")],
           "A typical clinical laboratory ladder. Some titles require licences or certification.")]
DEEP["understanding-diagnostics-lab-job-titles"] = """
{FIG0}
<h2>Why titles confuse people</h2>
<p>A single role can be called "associate scientist" at one laboratory, "technologist" at another and "specialist" at a third. Titles also mix level words (associate, senior, lead) with function words (accessioning, molecular, quality). This page gives you a method
for decoding them, plus more detail on how pay, education and duties differ. See the earlier list for definitions of common titles.</p>
<h2>A decoding method</h2>
<ol><li><b>Read the function word.</b> It tells you which part of the workflow the role belongs to: accessioning, extraction, library preparation, sequencing, bioinformatics, interpretation, quality or client services.</li>
<li><b>Read the level word.</b> Roman numerals and "senior" or "lead" mark rank. See [[g:biotech-career-ladders|career ladders]].</li>
<li><b>Check the requirements.</b> A role that requires a state licence or certification is a technologist role regardless of the title.</li>
<li><b>Check the shift.</b> Some laboratories run evenings, nights and weekends, which is often stated near the end of the posting.</li>
<li><b>Check the regulatory words.</b> "CLIA", "CAP" and "validation" indicate patient testing. See [[g:regulatory-alphabet-clia-cap-gmp-glp|the regulatory alphabet]].</li></ol>
<h2>Education and licensing</h2>
<p>Medical laboratory scientists and technologists generally need a bachelor's degree in laboratory science or a related field, and some states require a licence. Certification is available through organisations such as the
[[x:https://www.ascp.org/content/board-of-certification|ASCP Board of Certification]]. Technicians may need an associate degree or training. Laboratory directors of high-complexity testing must meet federal qualifications; see
[[x:https://www.cms.gov/medicare/quality/clinical-laboratory-improvement-amendments|CMS: CLIA]]. Genetic counsellors typically hold a master's degree and certification: [[x:https://www.abgc.net|ABGC]].</p>
<h2>A day in several roles</h2>
<p><b>Accessioner.</b> Scans tubes, compares them with requisitions, flags problems such as unlabelled or leaking samples, and routes them. Success is accuracy and speed.</p>
<p><b>Molecular technologist.</b> Extracts nucleic acid, prepares libraries, runs the sequencer, reviews quality metrics and records every step.</p>
<p><b>Variant scientist.</b> Reviews variants against databases and literature, discusses unclear cases with colleagues and drafts report text for the director.</p>
<p><b>Bioinformatics engineer.</b> Fixes failed pipeline jobs, tests new software versions and documents changes. See [[g:bioinformatics-careers|bioinformatics careers]].</p>
<p><b>Quality specialist.</b> Reviews records, closes deviations, trains staff and prepares for inspections.</p>
<p><b>Client services representative.</b> Helps clinicians with orders and results and links the laboratory and the clinic.</p>
<h2>Moving between roles</h2>
<ul><li>Accessioner to technician to technologist, with study and certification along the way.</li>
<li>Technologist to quality specialist or to validation scientist.</li>
<li>Technologist to supervisor to manager.</li>
<li>Bioinformatics analyst to scientist to team lead.</li>
<li>Laboratory staff to field application scientist for a manufacturer.</li></ul>
<h2>Searching with titles</h2>
<p>Search by function words as well as by titles. On the [[s:|search page]], try "technologist", "accessioner", "molecular" and "validation", and browse [[f:clinical-lab|clinical laboratory jobs]]. Add the state to see your local market.
Employers repeat words from the job description in the resume screening, so reuse their wording when you apply. See [[g:how-to-read-a-biotech-job-posting|how to read a posting]].</p>
<h2>Interview questions typical for lab roles</h2>
<ul><li>How do you ensure a sample is not mixed up?</li>
<li>What would you do if a control failed?</li>
<li>Describe a time you found an error in your own work.</li>
<li>How do you stay accurate during repetitive tasks?</li>
<li>Which instruments have you used, and what maintenance did you do?</li></ul>
<h2>Further reading</h2>
<p>The BLS describes the occupation and its outlook: [[x:https://www.bls.gov/ooh/healthcare/clinical-laboratory-technologists-and-technicians.htm|clinical laboratory technologists and technicians]]. Our guide to [[g:clinical-genomics-and-diagnostics-careers|clinical genomics careers]] shows how these roles fit
together in a sequencing laboratory.</p>
"""
