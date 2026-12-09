// Site quality check (result in window.__qa when done): paste into the browser console on a loaded job-list page (or run it through
// an automation tool). Exercises the page the way a visitor would and checks its data, links, search
// engine markup and ads. Prints {pass, fail, warn, results}. Changes nothing permanent: anything it
// saves or hides in the browser is undone, and the alert test uses "stop", which sends no email.
window.__qa = 'running';
(async () => {
  const R = [], sleep = ms => new Promise(r => setTimeout(r, ms));
  const ok = (id, cond, detail = '') => R.push({ id, ok: !!cond, detail: String(detail).slice(0, 160) });
  const warn = (id, detail) => R.push({ id, ok: 'warn', detail: String(detail).slice(0, 160) });
  const $ = id => document.getElementById(id);
  const count = () => +(($('count') || {}).innerText || '').replace(/[^\d]/g, '') || 0;
  const cards = () => [...document.querySelectorAll('#rows article.job')];
  const setQ = async v => { const q = $('q'); q.value = v; q.dispatchEvent(new Event('input', { bubbles: true })); await sleep(900); return count(); };
  const click = async el => { el.click(); await sleep(700); };
  const H0 = location.hash, host = location.hostname, today = new Date().toISOString().slice(0, 10);

  // 1. page loads with jobs
  for (let i = 0; i < 30 && !cards().length; i++) await sleep(500);
  const total = count();
  ok('01 jobs load', total > 0 && cards().length > 0, `${total} jobs, ${cards().length} cards shown`);
  // 2. data is fresh
  const gen = ($('gen') || {}).innerText || document.body.innerText.match(/Last checked ([A-Z][a-z]+ \d+, \d{4})/)?.[1] || '';
  const genD = new Date(gen.replace(/^.*?([A-Z][a-z]+ \d+, \d{4}).*$/, '$1'));
  ok('02 data fresh (≤2 days)', !isNaN(genD) && (Date.now() - genD) / 864e5 < 2.5, gen);
  // 3-7. search syntax
  const word = /israel/.test(host) ? 'engineer' : /intern/.test(host) ? 'software' : 'scientist';
  await setQ(word); await sleep(3000);   // the first search also loads the description words
  const nW = await setQ(word), nPh = await setQ(`"${word}"`), nOr = await setQ(`${word} OR manager`), nEx = await setQ(`${word} -senior`);
  const nAb = await setQ(/israel/.test(host) ? 'qa' : 'ml'), nNone = await setQ('zzqqxxnotaword');
  ok('03 search word', nW > 0 && nW < total, `${word}: ${nW}`);
  ok('04 search "phrase"', nPh > 0 && nPh <= nW, nPh);
  ok('05 search OR widens', nOr >= nW, `${nOr} ≥ ${nW}`);
  ok('06 search -exclude narrows', nEx <= nW && nEx > 0, `${nEx} ≤ ${nW}`);
  ok('07 abbreviation search', nAb > 0, nAb);
  ok('08 nonsense search finds nothing', nNone === 0 && !!$('empty') && !$('empty').hidden, nNone);
  await setQ('');
  ok('09 clearing search restores all', count() === total, count());
  // 10-11. filters
  const lv = document.querySelector('#levels .chip:not([aria-pressed=true])');
  if (lv) { await click(lv); const n = count(); ok('10 seniority filter', n > 0 && n <= total && /level=/.test(location.hash), `${n}, ${location.hash.slice(0, 40)}`); await click(lv); }
  const fd = document.querySelector('#fields .chip');
  if (fd) { await click(fd); const n = count(); ok('11 field filter', n > 0 && n < total && /field=/.test(location.hash), n); await click(fd); }
  // 12. posted-date chips match the cards
  const d3 = [...document.querySelectorAll('#dates .chip')].find(b => /3 days/.test(b.innerText));
  if (d3) {
    await click(d3);
    const ages = cards().map(c => (c.querySelector('.ago') || {}).title).filter(Boolean).map(d => (Date.now() - new Date(d + 'T12:00')) / 864e5);
    ok('12 "Last 3 days" shows only recent jobs', ages.every(a => a <= 4.2), `oldest ${Math.max(0, ...ages).toFixed(1)} days`);
    await click(document.querySelector('#dates .chip[data-dt=""]') || d3);
  }
  // 13. pay filter: every card shows pay
  const pay = $('payonly');
  if (pay && pay.offsetParent) { pay.click(); pay.dispatchEvent(new Event('change', { bubbles: true })); await sleep(800);
    const noPay = cards().filter(c => !c.querySelector('.tag.pay')).length;
    ok('13 "only jobs that show pay"', count() > 0 && noPay === 0, `${count()} jobs, ${noPay} cards without pay`);
    pay.click(); pay.dispatchEvent(new Event('change', { bubbles: true })); await sleep(800); }
  // 14. sort changes the order
  const sort = $('sort');
  if (sort) { const first = cards()[0]?.dataset.url; sort.value = 'co'; sort.dispatchEvent(new Event('change', { bubbles: true })); await sleep(800);
    const names = cards().slice(0, 15).map(c => c.querySelector('.co button')?.innerText.toLowerCase() || '');
    ok('14 sort A–Z', names.join('|') === [...names].sort().join('|') || cards()[0]?.dataset.url !== first, names.slice(0, 3).join(', '));
    sort.value = 'new'; sort.dispatchEvent(new Event('change', { bubbles: true })); await sleep(800); }
  // 15. paging
  const next = [...document.querySelectorAll('#pager button, #pager a')].find(b => /next|›|→|2/i.test(b.innerText));
  if (next && total > 60) { const f = cards()[0]?.dataset.url; await click(next); ok('15 next page', cards()[0]?.dataset.url !== f, location.hash.slice(0, 30));
    const first = [...document.querySelectorAll('#pager button, #pager a')].find(b => /prev|‹|←|^1$/i.test(b.innerText.trim())); if (first) await click(first); }
  // 16. a link in the address restores the same view
  await setQ(word); const h = location.hash, n1 = count(); await setQ('');
  location.hash = h; window.dispatchEvent(new HashChangeEvent('hashchange')); await sleep(1200);
  ok('16 shared link restores the search', count() === n1, `${count()} vs ${n1}`);
  location.hash = H0; window.dispatchEvent(new HashChangeEvent('hashchange')); await sleep(1500);
  // 17. job links
  const links = cards().slice(0, 25).map(c => c.querySelector('h4 a'));
  ok('17 job links open employer pages safely', links.length && links.every(a => /^https?:\/\//.test(a.href) && a.target === '_blank' && /noopener/.test(a.rel)), links[0]?.href);
  // 18. save a job, then undo
  const star = cards()[0]?.querySelector('[data-save]');
  if (star) { await click(star); const saved = cards()[0]?.querySelector('[data-save]')?.getAttribute('aria-pressed') === 'true';
    ok('18 save a job', saved); await click(cards()[0].querySelector('[data-save]')); }
  // 19-21. email alert
  const ab = $('alertbtn');
  if (ab && !ab.hidden) {
    await setQ(word); ab.click(); await sleep(300);
    ok('19 alert dialog opens with the search', $('alertdlg').open && !$('alertsave').disabled && /match/.test($('alertsum').innerText), $('alertsum').innerText);
    $('alertdlg').close(); await setQ('');
    ab.click(); await sleep(300);
    const dis = $('alertsave').disabled, faded = getComputedStyle($('alertsave')).opacity < 0.9;
    ok('20 alert with no filters: saving allowed, or the button looks disabled', !dis || faded, dis ? `disabled, opacity ${getComputedStyle($('alertsave')).opacity}` : 'allowed (every new job)');
    $('alertdlg').close();
    const C = typeof window.SITE_CONFIG === 'object' ? window.SITE_CONFIG : {}, al = (typeof PAGE !== 'undefined' && PAGE.alerts) || (C.newsletter || {}).alerts || {};
    if (al.form) { const fdx = new FormData(); fdx.append('EMAIL', 'qa-check@example.com'); fdx.append(al.filtersField, 'stop'); fdx.append(al.freqField, 'off'); fdx.append('email_address_check', '');
      const r = await fetch(al.form, { method: 'POST', body: fdx }).catch(e => ({ status: 'ERR ' + e }));
      ok('21 alert sign-up service answers', r.status === 200, r.status); }
  } else warn('19 alert button', 'not shown on this page');
  // 22. company list
  if ($('cos')) ok('22 company list', $('cos').children.length > 5, $('cos').children.length);
  // 23-26. search engines, ads, basics
  const canon = document.querySelector('link[rel=canonical]')?.href;
  if (canon) ok('23 canonical address is this site', new URL(canon).hostname === host, canon);
  ok('24 AdSense code', !!document.querySelector('script[src*="adsbygoogle.js?client=ca-pub-"]') && !!document.querySelector('meta[name=google-adsense-account]'));
  ok('25 page basics (language, one main heading, title, description, mobile)', document.documentElement.lang && document.querySelectorAll('h1').length === 1 && document.title.length > 10
     && document.querySelector('meta[name=description]')?.content.length > 40 && document.querySelector('meta[name=viewport]'), document.title);
  const unl = [...document.querySelectorAll('button')].filter(b => b.offsetParent && !b.innerText.trim() && !b.getAttribute('aria-label') && !b.title).length;
  ok('26 every visible button has a label', unl === 0, unl + ' unlabeled');
  // 27-30. files around the page
  const g = async u => { const r = await fetch(u, { cache: 'no-store' }); return { s: r.status, t: r.ok ? await r.text() : '' }; };
  const root = location.pathname.startsWith('/startups') || location.pathname.startsWith('/all') ? '/' : '/';
  const ads = await g(root + 'ads.txt'); ok('27 ads.txt', /pub-\d+, DIRECT/.test(ads.t), ads.t.trim());
  const rob = await g(root + 'robots.txt'); ok('28 robots.txt allows crawling and names the sitemap', /Sitemap:/i.test(rob.t) && !/Disallow:\s*\/\s*$/m.test(rob.t), rob.t.split('\n')[0]);
  const sm = await g(root + 'sitemap.xml'); const locs = (sm.t.match(/<loc>[^<]+/g) || []).map(x => x.slice(5));
  ok('29 sitemap lists only this site', locs.length > 0 && locs.every(u => new URL(u).hostname === host), `${locs.length} addresses`);
  const jp = locs.filter(u => /\/jobs\//.test(u)).sort(() => Math.random() - .5).slice(0, 5); let jpBad = [];
  for (const u of jp) { const r = await g(new URL(u).pathname); const m = r.t.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/); let d = null; try { d = m && JSON.parse(m[1]); } catch (e) {}
    const jd = d && (d['@type'] === 'JobPosting' ? d : (d['@graph'] || []).find(x => x['@type'] === 'JobPosting'));
    if (r.s !== 200 || !jd || !jd.title || !jd.datePosted || !jd.hiringOrganization || !(jd.jobLocation || jd.applicantLocationRequirements) || !jd.description || jd.datePosted > today) jpBad.push(u.split('/').pop()); }
  if (jp.length) ok('30 job pages have complete Google job markup', !jpBad.length, jpBad.join(' ') || jp.length + ' checked');
  // 31-35. data sanity (the loaded jobs)
  const J = typeof ALL !== 'undefined' ? ALL : [];
  if (J.length) {
    const fut = J.filter(j => j.posted && j.posted > today).length; ok('31 no posting dates in the future', fut === 0, fut);
    const urls = new Set(), dup = J.filter(j => urls.has(j.url) || !urls.add(j.url)).length; ok('32 no duplicate jobs', dup / J.length < 0.01, `${dup} duplicates`);
    const badPay = J.filter(j => j.payn && j.payn[0] && j.payn[1] && j.payn[0] > j.payn[1]).length; ok('33 pay ranges read correctly (min ≤ max)', badPay === 0, badPay);
    const noTitle = J.filter(j => !(j.title || '').trim() || !/^https?:/.test(j.url || '')).length; ok('34 every job has a title and a web address', noTitle === 0, noTitle);
    if (/intern/.test(host)) { const re = /\bintern|co-?op|apprentic|trainee|student|summer|extern|praktik|graduate|undergrad|work.study/i; const off = J.filter(j => !re.test(j.title) && j.et !== 'intern').length;
      ok('35 internships site lists internships', off / J.length < 0.05, `${off} of ${J.length} don't look like internships`); }
  }
  const p = R.filter(r => r.ok === true).length, f = R.filter(r => r.ok === false), w = R.filter(r => r.ok === 'warn');
  return JSON.stringify({ page: location.href, pass: p, fail: f.length, warn: w.length, failed: f, warned: w, all: R.map(r => `${r.ok === true ? '✓' : r.ok === 'warn' ? '!' : '✗'} ${r.id} — ${r.detail}`) });
})().then(r => { window.__qa = r; }, e => { window.__qa = 'ERROR ' + (e.stack || e); });
