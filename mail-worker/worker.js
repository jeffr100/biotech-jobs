// My Job Spotter mail helper (Cloudflare Worker)
//
// 1. Mail to jobs@myjobspotter.com (Cloudflare Email Routing -> this Worker) is passed on to the Brevo
//    inbox (FORWARD_TO), and a short preview is kept for the daily summary.
// 2. Once a day, Brevo emails one summary of that mail to DIGEST_TO (nothing is sent on days with no mail).
// 3. POST /alert takes a job-alert sign-up from the websites (same fields the Brevo form took:
//    EMAIL plus BIO_ALERT / BIO_ALERT_FREQ, or IL_ALERT / IL_ALERT_FREQ) and asks Brevo to send a
//    confirm-your-email message; the contact joins the alert list only after confirming.
//
// Settings: BREVO_API_KEY (secret), DIGEST_TO, FORWARD_TO, DOI_TEMPLATE, SENDER_EMAIL, SENDER_NAME, KV binding MAIL.

// it.myjobspotter.com alerts: their Brevo list and contact attributes are made on first use (see ensureList)
const SITES = {
  BIO_ALERT: { freq: "BIO_ALERT_FREQ", list: 12, home: "https://biotech.myjobspotter.com/" },
  IL_ALERT: { freq: "IL_ALERT_FREQ", list: 13, home: "https://il.myjobspotter.com/" },
  INTERN_ALERT: { freq: "INTERN_ALERT_FREQ", list: 16, home: "https://internships.myjobspotter.com/" },
  IT_ALERT: { freq: "IT_ALERT_FREQ", list: 0, listName: "Tech job alerts", home: "https://it.myjobspotter.com/" },
};
const ORIGINS = ["https://myjobspotter.com", "https://www.myjobspotter.com", "https://il.myjobspotter.com",
                 "https://internships.myjobspotter.com", "https://it.myjobspotter.com", "https://biotech.myjobspotter.com",
                 "https://jeffr100.github.io"];
const FREQS = ["daily", "weekly", "monthly"];
// Newsletter lists anyone may join (Brevo list id -> the site that offers it)
const DIGEST_LISTS = { 6: "https://biotech.myjobspotter.com/", 7: "https://biotech.myjobspotter.com/", 8: "https://biotech.myjobspotter.com/",
                       9: "https://il.myjobspotter.com/", 10: "https://il.myjobspotter.com/", 11: "https://il.myjobspotter.com/" };
const KEEP_DAYS = 14;   // mail not yet summarised is kept at most this long

export default {
  async email(message, env, ctx) {
    let raw = "";
    try { raw = await new Response(message.raw).text(); } catch (e) { raw = ""; }
    const head = raw.split(/\r?\n\r?\n/)[0] || "";
    const h = (name) => {
      const m = head.match(new RegExp("^" + name + ":[ \\t]*([^\\r\\n]*(?:\\r?\\n[ \\t][^\\r\\n]*)*)", "im"));
      return m ? decodeWords(m[1].replace(/\r?\n[ \t]+/g, " ").trim()) : "";
    };
    const item = {
      at: new Date().toISOString(),
      from: cleanFrom(h("From") || message.from),
      to: message.to,
      subject: h("Subject") || "(no subject)",
      snippet: snippet(raw).slice(0, 400),
      size: message.rawSize,
    };
    const key = "m:" + item.at + ":" + Math.random().toString(36).slice(2, 8);
    await env.MAIL.put(key, JSON.stringify(item), { expirationTtl: KEEP_DAYS * 86400 });
    // the full message still goes to the Brevo inbox (a verified Cloudflare destination), to read and reply there
    if (env.FORWARD_TO) await message.forward(env.FORWARD_TO);
  },

  async scheduled(event, env, ctx) {
    if (event.cron === "17 12 * * *") ctx.waitUntil(sendDigest(env));
    else ctx.waitUntil(startCrawls(env, event.cron));
  },

  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "internships.myjobspotter.com") return subsite(request, url, "internships", false);
    if (url.hostname === "it.myjobspotter.com") return subsite(request, url, "tech", true);
    if (url.hostname === "biotech.myjobspotter.com") return subsite(request, url, "biotech", false);
    if (url.hostname === "myjobspotter.com" || url.hostname === "www.myjobspotter.com") return mainSite(request, url);
    const origin = request.headers.get("Origin") || "";
    const cors = {
      "Access-Control-Allow-Origin": ORIGINS.includes(origin) ? origin : ORIGINS[0],
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Vary": "Origin",
    };
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (url.pathname === "/subscribe" && request.method === "POST") {
      const r = await digestSignup(request, env, url);
      return new Response(JSON.stringify(r.body), { status: r.status, headers: { ...cors, "Content-Type": "application/json" } });
    }
    if (url.pathname === "/alert" && request.method === "POST") {
      const r = await alertSignup(request, env);
      return new Response(JSON.stringify(r.body), { status: r.status, headers: { ...cors, "Content-Type": "application/json" } });
    }
    if (url.pathname === "/health") {
      const n = (await env.MAIL.list({ prefix: "m:" })).keys.length;
      const last = JSON.parse((await env.MAIL.get("crawl:last")) || "null");
      return new Response(JSON.stringify({ ok: true, waiting: n, key: !!env.BREVO_API_KEY, crawlStarter: !!env.GH_DISPATCH_TOKEN, lastCrawlStart: last }), { headers: { "Content-Type": "application/json" } });
    }
    return new Response("My Job Spotter mail helper", { status: 404 });
  },
};

// internships.myjobspotter.com and it.myjobspotter.com are the /internships/ and /tech/ pages of the main site
// (GitHub Pages), each served under its own name: "/" is that page; everything else (data files, settings,
// job pages) is the main site's file. The tech page's per-state files are its own (/tech/data/).
// myjobspotter.com is the hub (home page, career guides, info pages). The biotech site moved to biotech.myjobspotter.com:
// its old addresses on the main domain are redirected there for good (301), so search engines move with it.
// Our own proxy fetches (header x-mjs-proxy) and every other path go straight to the GitHub Pages files.
async function mainSite(request, url) {
  if ((request.method !== "GET" && request.method !== "HEAD") || request.headers.get("x-mjs-proxy")) return fetch(request);
  const p = url.pathname;
  if (/^\/(jobs|companies|find|startups|all)(\/|$)/.test(p)) return Response.redirect("https://biotech.myjobspotter.com" + p + url.search, 301);
  if (/^\/biotech(\/|$)/.test(p)) return Response.redirect("https://biotech.myjobspotter.com" + p.replace(/^\/biotech/, "") + url.search, 301);
  if (/^\/internships(\/|$)/.test(p)) return Response.redirect("https://internships.myjobspotter.com" + p.replace(/^\/internships/, "") + url.search, 301);
  if (/^\/tech(\/|$)/.test(p) && !/^\/tech\/data\//.test(p)) return Response.redirect("https://it.myjobspotter.com" + p.replace(/^\/tech/, "") + url.search, 301);
  if (/^\/sitemap-\d+\.xml$/.test(p)) return Response.redirect("https://biotech.myjobspotter.com/biotech-" + p.slice(1) + url.search, 301);
  return fetch(request);
}

async function subsite(request, url, folder, ownData) {
  if (request.method !== "GET" && request.method !== "HEAD") return new Response("Not allowed", { status: 405 });
  let path = url.pathname;
  if (path === "/robots.txt") {
    return new Response(`User-agent: *\nAllow: /\nSitemap: https://${url.hostname}/sitemap.xml\n`,
                        { headers: { "Content-Type": "text/plain" } });
  }
  // job, company and "find" pages live on the main site: send search engines and visitors there, so
  // Google sees one address per page instead of a copy on each subdomain
  // (the biotech site is where they live, so it serves them itself)
  if (folder !== "biotech" && /^\/(jobs|companies|find)\//.test(path)) return Response.redirect("https://biotech.myjobspotter.com" + path + url.search, 301);
  if (path === "/" || path === "/index.html") path = `/${folder}/`;
  else if (path === "/sitemap.xml") path = folder === "biotech" ? "/biotech-sitemap.xml" : `/${folder}/sitemap.xml`;
  else if (ownData && /^\/data\/[A-Za-z_-]+\.json\.gz$/.test(path)) path = `/${folder}${path}`;
  const res = await fetch("https://myjobspotter.com" + path + url.search, { headers: { "x-mjs-proxy": "1" }, cf: { cacheTtl: 300, cacheEverything: true } });
  let res2 = res;
  if (folder === "biotech" && (url.pathname === "/" || url.pathname === "/index.html") && res.status === 404) {
    // before the first publish with the new layout, the biotech page is still the old home page
    res2 = await fetch("https://myjobspotter.com/" + url.search, { headers: { "x-mjs-proxy": "1" } });
  }
  const out = new Response(res2.body, res2);
  out.headers.delete("x-github-request-id");
  // browsers keep a copy for 5 minutes at most (Cloudflare would otherwise say 4 hours), so updates show quickly
  out.headers.set("Cache-Control", "public, max-age=300");
  return out;
}

// Daily/weekly/monthly digests: POST /subscribe?list=<id> with EMAIL. Brevo sends a confirm-your-email
// message (template DIGEST_TEMPLATE); the address joins the list only after it is confirmed.
async function digestSignup(request, env, url) {
  const list = Number(url.searchParams.get("list"));
  if (!DIGEST_LISTS[list]) return { status: 400, body: { ok: false, error: "list" } };
  let f;
  try { f = await request.formData(); } catch (e) { return { status: 400, body: { ok: false, error: "unreadable form" } }; }
  if (String(f.get("email_address_check") || "")) return { status: 200, body: { ok: true } };
  const email = String(f.get("EMAIL") || "").trim().toLowerCase();
  if (!/^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,}$/i.test(email)) return { status: 400, body: { ok: false, error: "email" } };
  if (!env.BREVO_API_KEY) return { status: 503, body: { ok: false, error: "not set up yet" } };
  const res = await fetch("https://api.brevo.com/v3/contacts/doubleOptinConfirmation", {
    method: "POST", headers: { "api-key": env.BREVO_API_KEY, "Content-Type": "application/json", "Accept": "application/json" },
    body: JSON.stringify({ email, includeListIds: [list], templateId: Number(env.DIGEST_TEMPLATE || env.DOI_TEMPLATE),
                           redirectionUrl: DIGEST_LISTS[list] + "?subscribed=1" }),
  });
  if (res.ok) return { status: 200, body: { ok: true } };
  console.log("brevo digest signup failed", res.status, (await res.text()).slice(0, 300));
  return { status: 502, body: { ok: false, error: "brevo " + res.status } };
}

async function alertSignup(request, env) {
  let f;
  try {
    const ct = request.headers.get("Content-Type") || "";
    if (ct.includes("application/json")) f = new Map(Object.entries(await request.json()));
    else f = await request.formData();
  } catch (e) { return { status: 400, body: { ok: false, error: "unreadable form" } }; }
  const get = (k) => String(f.get(k) || "").trim();
  if (get("email_address_check")) return { status: 200, body: { ok: true } };   // a bot filled the hidden field
  const email = get("EMAIL").toLowerCase();
  if (!/^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,}$/i.test(email)) return { status: 400, body: { ok: false, error: "email" } };
  const attr = Object.keys(SITES).find((k) => f.get(k) !== null && f.get(k) !== undefined);
  if (!attr) return { status: 400, body: { ok: false, error: "which site" } };
  const site = SITES[attr];
  const filters = get(attr).slice(0, 900);
  let freq = get(site.freq).toLowerCase();
  if (!env.BREVO_API_KEY) return { status: 503, body: { ok: false, error: "not set up yet" } };
  const H = { "api-key": env.BREVO_API_KEY, "Content-Type": "application/json", "Accept": "application/json" };
  if (!site.list) {
    try { site.list = await ensureList(env, H, site, attr); }
    catch (e) { console.log("alert list setup failed", String(e)); return { status: 502, body: { ok: false, error: "list" } }; }
  }
  if (filters === "stop" || freq === "off") {
    // "Stop my alert": clear the saved filters and leave the alert list (no confirmation needed)
    const res = await fetch("https://api.brevo.com/v3/contacts/" + encodeURIComponent(email), {
      method: "PUT", headers: H,
      body: JSON.stringify({ attributes: { [attr]: "stop", [site.freq]: "off" }, unlinkListIds: [site.list] }),
    });
    if (res.ok || res.status === 404) return { status: 200, body: { ok: true, stopped: true } };
    console.log("brevo alert stop failed", res.status, (await res.text()).slice(0, 300));
    return { status: 502, body: { ok: false, error: "brevo " + res.status } };
  }
  if (!FREQS.includes(freq)) freq = "daily";
  const res = await fetch("https://api.brevo.com/v3/contacts/doubleOptinConfirmation", {
    method: "POST",
    headers: H,
    body: JSON.stringify({
      email,
      attributes: { [attr]: filters, [site.freq]: freq },
      includeListIds: [site.list],
      templateId: Number(env.DOI_TEMPLATE),
      redirectionUrl: site.home + "?alerts=confirmed",
    }),
  });
  if (res.ok) return { status: 200, body: { ok: true } };
  const t = await res.text();
  console.log("brevo alert signup failed", res.status, t.slice(0, 300));
  return { status: 502, body: { ok: false, error: "brevo " + res.status } };
}

// A site's alert list (by name, in the folder of the other alert lists) and its two contact attributes:
// found or made once, then remembered in KV.
async function ensureList(env, H, site, attr) {
  const key = "list:" + attr;
  const known = env.MAIL ? await env.MAIL.get(key) : null;
  if (known) return Number(known);
  for (const a of [attr, site.freq]) {   // "already exists" answers are fine
    await fetch(`https://api.brevo.com/v3/contacts/attributes/normal/${a}`, { method: "POST", headers: H, body: JSON.stringify({ type: "text" }) });
  }
  let id = 0;
  const r = await fetch("https://api.brevo.com/v3/contacts/lists?limit=50&offset=0", { headers: H });
  if (r.ok) id = ((await r.json()).lists || []).find((l) => l.name === site.listName)?.id || 0;
  if (!id) {
    const c = await fetch("https://api.brevo.com/v3/contacts/lists", { method: "POST", headers: H,
      body: JSON.stringify({ name: site.listName, folderId: SITES.BIO_ALERT.folder || 1 }) });
    if (!c.ok) throw new Error("brevo list " + c.status + " " + (await c.text()).slice(0, 200));
    id = (await c.json()).id;
  }
  if (env.MAIL) await env.MAIL.put(key, String(id));
  return id;
}

// GitHub starts its own scheduled runs hours late or not at all, so this timer starts the crawls too.
// Each hour: both daily crawls with "daily" on (the workflow crawls only if today's crawl hasn't
// happened yet, at or after 6:00 local time). Once a day: the All US jobs crawl.
async function startCrawls(env, cron) {
  const log = { at: new Date().toISOString(), cron, results: [] };
  if (!env.GH_DISPATCH_TOKEN) { log.results.push("no GH_DISPATCH_TOKEN"); await env.MAIL.put("crawl:last", JSON.stringify(log)); return; }
  const runs = cron === "35 13 * * *"
    ? [["jeffr100/biotech-jobs", "all-jobs.yml", {}]]
    : [["jeffr100/biotech-jobs", "weekly-crawl.yml", { crawl: "true", daily: "true" }],
       ["jeffr100/israel-tech-jobs", "weekly-crawl.yml", { crawl: "true", daily: "true" }]];
  for (const [repo, wf, inputs] of runs) {
    const res = await fetch(`https://api.github.com/repos/${repo}/actions/workflows/${wf}/dispatches`, {
      method: "POST",
      headers: { "Authorization": "Bearer " + env.GH_DISPATCH_TOKEN, "Accept": "application/vnd.github+json",
                 "User-Agent": "myjobspotter-mail", "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json" },
      body: JSON.stringify({ ref: "main", inputs }),
    });
    log.results.push(`${repo.split("/")[1]} ${wf}: ${res.status}${res.ok ? "" : " " + (await res.text()).slice(0, 160)}`);
  }
  await env.MAIL.put("crawl:last", JSON.stringify(log));   // shown on /health
}

async function sendDigest(env) {
  const keys = [];
  let cursor;
  do {
    const page = await env.MAIL.list({ prefix: "m:", cursor });
    keys.push(...page.keys.map((k) => k.name));
    cursor = page.list_complete ? undefined : page.cursor;
  } while (cursor);
  if (!keys.length) return;
  const items = [];
  for (const k of keys.sort()) {
    const v = await env.MAIL.get(k);
    if (v) items.push(JSON.parse(v));
  }
  if (!items.length) return;
  const esc = (s) => String(s || "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const when = (iso) => new Date(iso).toLocaleString("en-US", { timeZone: "America/New_York", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
  const rows = items.map((m) => `<tr><td style="padding:10px 0;border-bottom:1px solid #e3e8ec;font-size:14px;line-height:20px">
      <div style="color:#5b6b78;font-size:12px">${esc(when(m.at))} &middot; to ${esc(m.to)}</div>
      <div><b>${esc(m.subject)}</b></div>
      <div>From: ${esc(m.from)}</div>
      <div style="color:#3d4b57">${esc(m.snippet)}</div></td></tr>`).join("");
  const html = `<!DOCTYPE html><html><body style="margin:0;padding:16px;font-family:Arial,Helvetica,sans-serif;color:#1d2a35">
    <p style="font-size:16px">${items.length} message${items.length === 1 ? "" : "s"} came to jobs@myjobspotter.com since the last summary.</p>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:640px">${rows}</table>
    <p style="font-size:12px;color:#5b6b78">The full messages are in your Brevo inbox (Conversations). Previews are kept here for up to ${KEEP_DAYS} days.</p></body></html>`;
  const res = await fetch("https://api.brevo.com/v3/smtp/email", {
    method: "POST",
    headers: { "api-key": env.BREVO_API_KEY, "Content-Type": "application/json", "Accept": "application/json" },
    body: JSON.stringify({
      sender: { email: env.SENDER_EMAIL, name: env.SENDER_NAME },
      to: [{ email: env.DIGEST_TO }],
      subject: `jobs@myjobspotter.com: ${items.length} message${items.length === 1 ? "" : "s"}`,
      htmlContent: html,
      tags: ["jobs-inbox-digest"],
    }),
  });
  if (!res.ok) { console.log("digest send failed", res.status, (await res.text()).slice(0, 300)); return; }
  for (const k of keys) await env.MAIL.delete(k);
}

// ---- small mail helpers ----
function decodeWords(s) {
  return s.replace(/=\?([^?]+)\?([bqBQ])\?([^?]*)\?=/g, (all, cs, enc, txt) => {
    try {
      const bytes = enc.toUpperCase() === "B"
        ? Uint8Array.from(atob(txt), (c) => c.charCodeAt(0))
        : qpBytes(txt.replace(/_/g, " "));
      return new TextDecoder(cs.toLowerCase()).decode(bytes);
    } catch (e) { return all; }
  });
}
function qpBytes(s) {
  const out = [];
  s = s.replace(/=\r?\n/g, "");
  for (let i = 0; i < s.length; i++) {
    if (s[i] === "=" && /^[0-9A-F]{2}$/i.test(s.substr(i + 1, 2))) { out.push(parseInt(s.substr(i + 1, 2), 16)); i += 2; }
    else out.push(s.charCodeAt(i) & 255);
  }
  return new Uint8Array(out);
}
function snippet(raw) {
  // the first text/plain part (else the first text/html part), decoded, as one line.
  // Transfer encoding and charset are undone BEFORE any HTML is turned into text: the paragraph
  // marker (U+2029) used below would otherwise be cut to one byte, ")", by the quoted-printable decoder.
  const all = mimeParts(raw);
  const pick = all.find((p) => /^text\/plain\b/i.test(p.type)) || all.find((p) => /^text\/html\b/i.test(p.type));
  if (!pick) return "";
  let text = decodeBody(pick);
  if (/^text\/html\b/i.test(pick.type) || /<(p|div|td|br|h\d|a)\b/i.test(text)) text = htmlText(text);
  // one line: paragraphs, headings and buttons separated by " · " instead of running together
  return entities(text).replace(/[ \t\r\n\f\v]+/g, " ").split(/\u2029/).map((x) => x.trim()).filter(Boolean).join(" · ");
}
function mimeParts(raw, depth = 0) {
  // leaf parts of a MIME message: [{ type, headers, body }]
  const i = raw.search(/\r?\n\r?\n/);
  const headers = i >= 0 ? raw.slice(0, i) : raw;
  const body = i >= 0 ? raw.slice(i).replace(/^\r?\n\r?\n/, "") : "";
  const hv = (name) => {
    const m = headers.match(new RegExp("^" + name + ":[ \\t]*([^\\r\\n]*(?:\\r?\\n[ \\t][^\\r\\n]*)*)", "im"));
    return m ? m[1].replace(/\r?\n[ \t]+/g, " ").trim() : "";
  };
  const type = hv("Content-Type") || "text/plain";
  const b = type.match(/boundary="?([^";]+)"?/i);
  if (/^multipart\//i.test(type) && b && depth < 5) {
    const sep = "--" + b[1];
    return body.split(sep).slice(1).filter((s) => !s.startsWith("--"))
      .flatMap((s) => mimeParts(s.replace(/^[ \t]*\r?\n/, ""), depth + 1));
  }
  return [{ type, headers, body, cte: hv("Content-Transfer-Encoding").toLowerCase(),
            charset: ((type.match(/charset="?([^";\s]+)"?/i) || [])[1] || "utf-8").toLowerCase() }];
}
function decodeBody(p) {
  let bytes;
  try {
    if (p.cte === "base64") bytes = Uint8Array.from(atob(p.body.replace(/[^A-Za-z0-9+/=]/g, "")), (c) => c.charCodeAt(0));
    else if (p.cte === "quoted-printable") bytes = qpBytes(p.body);
    else return p.body;
  } catch (e) { return p.body; }
  try { return new TextDecoder(p.charset).decode(bytes); } catch (e) { return new TextDecoder().decode(bytes); }
}
function htmlText(h) {
  return h.replace(/<(style|script|head)[\s\S]*?<\/\1>/gi, "")
    .replace(/<\/?(p|div|tr|td|th|li|ul|ol|table|h\d|br|a|hr)\b[^>]*>/gi, "\u2029")
    .replace(/<[^>]+>/g, " ");
}
function entities(t) {
  const named = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", rsquo: "’", lsquo: "‘",
                  rdquo: "”", ldquo: "“", ndash: "–", mdash: "—", hellip: "…", middot: "·" };
  return t.replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, e) => {
    if (e[0] === "#") { const n = e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
      try { return String.fromCodePoint(n); } catch (x) { return m; } }
    return named[e.toLowerCase()] ?? m;
  });
}
function cleanFrom(f) {   // "My Job Spotter" <jobs@…>  ->  My Job Spotter <jobs@…>
  return String(f || "").replace(/^"(.*)"(\s*<)/, "$1$2");
}
