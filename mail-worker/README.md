# mail.myjobspotter.com (Cloudflare Worker "myjobspotter-mail")

- Mail to jobs@myjobspotter.com goes on to the Brevo inbox (FORWARD_TO) to read and reply there;
  a short preview is kept, and a Brevo email to the owner summarises the day's mail at 12:17 UTC.
- POST /alert takes job-alert sign-ups from both sites and sends a Brevo double opt-in
  (template 5); confirmed contacts join list 12 (US) or 13 (Israel) with their filters.
- GET /health shows how many messages are waiting.
- internships.myjobspotter.com: serves the main site's /internships/ page as its home page (other paths
  are the main site's files); internship alerts go to list 16 (INTERN_ALERT).

Settings in Cloudflare (Workers > myjobspotter-mail > Settings): secret BREVO_API_KEY;
text DIGEST_TO, FORWARD_TO, DOI_TEMPLATE, SENDER_EMAIL, SENDER_NAME; KV binding MAIL.
