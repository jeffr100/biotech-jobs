# mail.myjobspotter.com (Cloudflare Worker "myjobspotter-mail")

- Mail to jobs@myjobspotter.com is saved (preview only, up to 14 days); a Brevo email to the
  owner summarises it once a day at 12:17 UTC. Nothing is forwarded.
- POST /alert takes job-alert sign-ups from both sites and sends a Brevo double opt-in
  (template 5); confirmed contacts join list 12 (US) or 13 (Israel) with their filters.
- GET /health shows how many messages are waiting.

Settings in Cloudflare (Workers > myjobspotter-mail > Settings): secret BREVO_API_KEY;
text DIGEST_TO, DOI_TEMPLATE, SENDER_EMAIL, SENDER_NAME; KV binding MAIL.
