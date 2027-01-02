# mail.myjobspotter.com (Cloudflare Worker "myjobspotter-mail")

- Mail to jobs@myjobspotter.com goes on to the Brevo inbox (FORWARD_TO) to read and reply there;
  a short preview is kept, and a Brevo email to the owner summarises the day's mail at 12:17 UTC.
- POST /alert takes job-alert sign-ups from both sites and sends a Brevo double opt-in
  (template 5); confirmed contacts join list 12 (US) or 13 (Israel) with their filters.
- GET /health shows how many messages are waiting.
- internships.myjobspotter.com: serves the main site's /internships/ page as its home page (other paths
  are the main site's files); internship alerts go to list 16 (INTERN_ALERT).

Settings in Cloudflare (Workers > myjobspotter-mail > Settings): secrets BREVO_API_KEY and GH_DISPATCH_TOKEN;
text DIGEST_TO, FORWARD_TO, DOI_TEMPLATE, SENDER_EMAIL, SENDER_NAME; KV binding MAIL.
- Crawl starter: GitHub runs its own schedules late or not at all, so this Worker's timers start the
  crawls: every hour at :08 both "Job crawl" workflows (with "daily", so each crawls once a day after
  6:00 local time) and at 13:35 UTC the "All US jobs" workflow. Needs the secret GH_DISPATCH_TOKEN: a
  fine-grained GitHub token for jeffr100/biotech-jobs and jeffr100/israel-tech-jobs with
  "Actions: Read and write" only.
