// RunBud owner dashboard. Signs in with the RunBud account (same Firebase project as the app)
// and asks the server for the numbers; the server checks that this account is a RunBud admin.
// Nothing secret is in this file: the Firebase web settings are the same ones every RunBud app uses.
import {
  initializeApp, getAuth, onAuthStateChanged, GoogleAuthProvider, OAuthProvider, signInWithPopup,
  signInWithEmailAndPassword, signOut, sendEmailVerification, getFunctions, httpsCallable,
} from './fb.js?v=20261224a';

const app = initializeApp({
  apiKey: 'AIzaSyA5tnGMullOJazaZsh-1EL_Ws0S4M42R7A',
  authDomain: 'runbud-26fe3.firebaseapp.com',
  projectId: 'runbud-26fe3',
  appId: '1:141537625664:web:12fec0edc253c8211001a5',
});
const auth = getAuth(app);
const fns = getFunctions(app);
const call = (name, data) => httpsCallable(fns, name, { timeout: 130000 })(data).then((r) => r.data);
const WEBHOOK_URL = 'https://us-central1-runbud-26fe3.cloudfunctions.net/revenuecatWebhook';
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const money = (n) => (n == null ? '–' : `${n < 0 ? '−' : ''}$${Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);
const num = (n) => (n == null ? '–' : Number(n).toLocaleString('en-US'));
const ago = (t) => { const m = Math.round((Date.now() - t) / 60000); return m < 1 ? 'just now' : m === 1 ? '1 minute ago' : m < 60 ? `${m} minutes ago` : `${Math.round(m / 60)} hours ago`; };

let data = null;
let timer = null;

// ---------- sign-in ----------
$('google').onclick = () => signInWithPopup(auth, new GoogleAuthProvider()).catch(showSignInError);
$('apple').onclick = () => { const p = new OAuthProvider('apple.com'); p.addScope('email'); signInWithPopup(auth, p).catch(showSignInError); };
$('emailform').onsubmit = (e) => { e.preventDefault(); signInWithEmailAndPassword(auth, $('email').value, $('password').value).catch(showSignInError); };
$('signout').onclick = () => signOut(auth);
$('refresh').onclick = () => load(true);

// The server only opens for a verified email, so an unverified account gets a way to fix that here.
$('sendverify').onclick = async () => {
  $('sendverify').disabled = true;
  try {
    await sendEmailVerification(auth.currentUser, { url: 'https://www.myrunbud.com/admin/' });
    $('verifynote').textContent = `Sent to ${auth.currentUser.email}. Open the link in it (check spam too), then press "I've verified it".`;
  } catch (e) {
    $('verifynote').textContent = e?.code === 'auth/too-many-requests' ? 'Too many tries. Wait a few minutes, then send it again.' : `Couldn’t send it: ${e?.message || e}`;
  }
  setTimeout(() => { $('sendverify').disabled = false; }, 15000);
};
$('checkverify').onclick = async () => {
  await auth.currentUser.reload().catch(() => {});
  if (!auth.currentUser.emailVerified) { $('verifynote').textContent = 'Not verified yet. Open the link in the email first.'; return; }
  await auth.currentUser.getIdToken(true); // the sign-in the server sees has to say "verified"
  load(true);
};
function showSignInError(e) { $('signinerror').textContent = e?.code === 'auth/popup-closed-by-user' ? '' : 'That sign-in didn’t work. Try again.'; }

onAuthStateChanged(auth, (user) => {
  $('signin').hidden = !!user;
  $('actions').hidden = !user;
  $('board').hidden = !user;
  $('verify').hidden = true;
  clearInterval(timer);
  if (!user) { $('board').innerHTML = ''; $('updated').textContent = 'Private. Only RunBud admins can see this page.'; return; }
  load(false);
  // Live: new numbers every 5 minutes while the page is open and showing.
  timer = setInterval(() => { if (document.visibilityState === 'visible') load(false); }, 5 * 60 * 1000);
});
setInterval(() => { if (data) $('updated').textContent = `Updated ${ago(data.at)}`; }, 30000);

async function load(force) {
  $('pageerror').textContent = '';
  $('verify').hidden = true;
  $('updated').textContent = 'Getting the latest numbers…';
  try {
    data = await call('adminDashboard', { force });
    render();
    $('updated').textContent = `Updated ${ago(data.at)}`;
  } catch (e) {
    $('updated').textContent = '';
    if (e?.code === 'functions/permission-denied') {
      const user = auth.currentUser;
      await user?.reload().catch(() => {});
      const fresh = await user?.getIdTokenResult().catch(() => null);
      // Verified since this sign-in was issued: renew it and try once more.
      if (user?.emailVerified && fresh?.claims.email_verified !== true) { await user.getIdToken(true); return load(true); }
      if (user && !user.emailVerified) {
        $('verifywho').textContent = user.email || 'This account';
        $('verify').hidden = false;
        return;
      }
    }
    $('pageerror').textContent = e?.code === 'functions/permission-denied'
      ? `You’re signed in as ${auth.currentUser?.email || 'another account'}. Only the RunBud owner account can open this page. Sign out and sign in with that account.`
      : `Couldn’t load the numbers: ${e?.message || e}`;
  }
}

// ---------- pieces ----------
const tile = (label, value, sub = '', cls = '') => `<div class="tile"><div class="label">${esc(label)}</div><div class="value ${cls}">${value}</div>${sub ? `<div class="sub">${sub}</div>` : ''}</div>`;
const pill = (on, yes = 'Connected', no = 'Not connected') => `<span class="pill ${on ? 'on' : 'off'}">${on ? yes : no}</span>`;
const sectionError = (s) => (s?.error ? `<p class="error">${esc(s.error)}</p>` : '');
const notConnected = (what) => `<p class="muted small">Not connected yet. Add it under Connections at the bottom of this page to see ${what}.</p>`;

/** A single-series bar chart with hover and keyboard tooltips. rows: [{ label, value, tip }] */
function bars(rows, id) {
  if (!rows?.length) return '';
  const max = Math.max(1, ...rows.map((r) => r.value));
  const W = 600; const H = 140; const pad = 18; const gap = 2;
  const w = (W - gap * (rows.length - 1)) / rows.length;
  const rects = rows.map((r, i) => {
    const h = r.value > 0 ? Math.max(3, ((H - pad - 4) * r.value) / max) : 0;
    const x = i * (w + gap); const y = H - pad - h;
    return h ? `<path class="bar" tabindex="0" data-tip="${esc(r.tip)}" data-x="${((x + w / 2) / W) * 100}" d="M${x},${H - pad} V${y + Math.min(4, h)} q0,-${Math.min(4, h)} ${Math.min(4, w / 2)},-${Math.min(4, h)} H${x + w - Math.min(4, w / 2)} q${Math.min(4, w / 2)},0 ${Math.min(4, w / 2)},${Math.min(4, h)} V${H - pad} Z"/>`
      : `<rect x="${x}" y="${H - pad - 18}" width="${w}" height="18" fill="transparent" tabindex="0" class="hit" data-tip="${esc(r.tip)}" data-x="${((x + w / 2) / W) * 100}"/>`;
  }).join('');
  const first = rows[0].label; const last = rows[rows.length - 1].label;
  return `<div class="chart" id="${id}"><svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" role="img" aria-label="${esc(`${rows.length} bars from ${first} to ${last}, highest ${max}`)}">
    ${rects}<line class="base" x1="0" x2="${W}" y1="${H - pad}" y2="${H - pad}"/>
    <text class="axis" x="0" y="${H - 3}">${esc(first)}</text><text class="axis" x="${W}" y="${H - 3}" text-anchor="end">${esc(last)}</text></svg><div class="tip" hidden></div></div>`;
}
function wireCharts() {
  document.querySelectorAll('.chart').forEach((c) => {
    const tip = c.querySelector('.tip');
    const show = (el) => { tip.textContent = el.dataset.tip; tip.style.left = `${el.dataset.x}%`; tip.style.top = '0px'; tip.hidden = false; };
    c.querySelectorAll('[data-tip]').forEach((el) => {
      el.addEventListener('mouseenter', () => show(el)); el.addEventListener('focus', () => show(el));
      el.addEventListener('mouseleave', () => { tip.hidden = true; }); el.addEventListener('blur', () => { tip.hidden = true; });
    });
  });
}
const shortDay = (d) => new Date(`${d}T12:00:00Z`).toLocaleDateString('en-US', { month: 'short', day: 'numeric', timeZone: 'UTC' });

// ---------- the board ----------
function render() {
  const d = data; const m = d.money; const s = m.spend; const inc = m.income; const p = m.subs.projected; const a = d.accounts;
  const upcoming = Math.round((p.renewalsNext30 - s.next30Days) * 100) / 100;
  const html = [];

  html.push(`<section class="panel"><h2>Money</h2><div class="tiles">
    ${tile('Income so far', money(inc.allTime.takehome), `after Apple/Stripe fees and tax · ${money(inc.allTime.gross)} paid by customers`)}
    ${tile('Spent so far', money(s.spentToDate), `${money(s.spentThisMonth)} this month`)}
    ${tile('Profit so far', money(m.net.allTime), 'income minus spending', m.net.allTime >= 0 ? 'good' : 'bad')}
    ${tile('Income, last 30 days', money(inc.last30.takehome), `${money(inc.thisMonth.takehome)} this month`)}
  </div>
  <h3>Projected</h3><div class="tiles">
    ${tile('Renewals due, next 30 days', money(p.renewalsNext30), p.trialsIfAllConvert ? `+ ${money(p.trialsIfAllConvert)} if every trial converts` : 'from active subscriptions')}
    ${tile('Spending due, next 30 days', money(s.next30Days), 'from your spending list')}
    ${tile('Next 30 days, net', money(upcoming), 'renewals minus spending', upcoming >= 0 ? 'good' : 'bad')}
    ${tile('Monthly income now', money(p.monthlyRunRate), `${money(p.yearlyRunRate)} a year at this pace`)}
    ${tile('Monthly costs now', money(s.monthlyCost), 'steady cost of what you pay for')}
    ${tile('Monthly profit now', money(m.net.monthly), '', m.net.monthly >= 0 ? 'good' : 'bad')}
  </div>
  ${inc.months.some((x) => x.takehome) ? `<h3>Income by month (after fees)</h3>${bars(inc.months.map((x) => ({ label: x.month, value: Math.max(0, x.takehome), tip: `${x.month}: ${money(x.takehome)}` })), 'incomechart')}` : ''}
  ${d.connections.revenuecatWebhook ? (d.connections.webhookSeen ? `<p class="note">Purchases come in live from RevenueCat. Last one received ${ago(d.connections.webhookSeen)}.</p>` : '<p class="note">RevenueCat webhook is set up here; no purchase has come through yet.</p>') : '<p class="note">Income and Pro counts start once the RevenueCat webhook is connected (see Connections).</p>'}
  </section>`);

  // Pro accounts by type
  const rows = m.subs.byType.map((r) => `<tr><td>${esc(r.label)}</td><td class="num">${num(r.paying)}</td><td class="num">${num(r.trial)}</td><td class="num">${num(r.cancelling)}</td></tr>`);
  if (a && !a.error && a.foundersActive) rows.push(`<tr><td>Founders (free Pro through ${esc(shortDay(new Date(Date.parse(`${a.foundersUntil}T12:00:00Z`) - 86400000).toISOString().slice(0, 10)))})</td><td class="num">${num(a.founders)}</td><td class="num">–</td><td class="num">–</td></tr>`);
  const plans = d.teams?.plans || {};
  for (const [tier, n] of Object.entries(plans)) rows.push(`<tr><td>Team plan · ${esc(tier[0].toUpperCase() + tier.slice(1))}</td><td class="num">${num(n)} team${n === 1 ? '' : 's'}</td><td class="num">–</td><td class="num">–</td></tr>`);
  html.push(`<div class="grid"><section class="panel"><h2>Pro accounts by type</h2>
    <div class="tiles">${tile('Paying', num(m.subs.paying))}${tile('On a free trial', num(m.subs.trials))}${tile('Founders', a?.error ? '–' : num(a?.founders))}</div>
    <table class="list"><thead><tr><th>Type</th><th class="num">Paying</th><th class="num">Trial</th><th class="num">Turned off renewal</th></tr></thead><tbody>${rows.join('') || '<tr><td colspan="4" class="muted">No Pro accounts yet.</td></tr>'}</tbody></table>
    <p class="note">Founders are accounts made before Pro launched; they keep Pro free until it ends. Turned off renewal means they're still Pro until their period ends.</p></section>`);

  // Downloads
  const dl = d.downloads;
  html.push(`<section class="panel"><h2>App Store downloads</h2>${sectionError(dl)}${dl.connected === false ? notConnected('downloads') : dl.error ? '' : `
    <div class="tiles">${tile('Last 7 days', num(dl.last7))}${tile('Last 30 days', num(dl.last30))}${tile('All time', num(dl.allTime), dl.stillFilling ? `still adding ${num(dl.stillFilling)} older days` : '')}${tile('Re-downloads, 30 days', num(dl.redownloads30))}</div>
    ${bars(dl.daily.map((x) => ({ label: shortDay(x.day), value: x.downloads, tip: `${shortDay(x.day)}: ${x.downloads} download${x.downloads === 1 ? '' : 's'}` })), 'dlchart')}
    ${dl.topCountries?.length ? `<p class="note">Top countries: ${dl.topCountries.map((c) => `${esc(c.cc)} ${num(c.n)}`).join(' · ')}</p>` : ''}
    <p class="note">Apple posts each day's numbers the next day${dl.latestDay ? `; latest is ${esc(shortDay(dl.latestDay))}` : ''}. Android isn't out yet.</p>`}</section></div>`);

  // Accounts and teams
  const t = d.teams;
  html.push(`<div class="grid"><section class="panel"><h2>Accounts</h2>${sectionError(a)}${a.error ? '' : `
    <div class="tiles">${tile('Total accounts', num(a.total))}${tile('New, 7 days', num(a.new7))}${tile('New, 30 days', num(a.new30))}${tile('Active today', num(a.active1))}${tile('Active, 7 days', num(a.active7))}${tile('Active, 30 days', num(a.active30))}</div>
    <h3>Sign-ups, last 30 days</h3>${bars(a.daily.map((x) => ({ label: shortDay(x.day), value: x.signups, tip: `${shortDay(x.day)}: ${x.signups} sign-up${x.signups === 1 ? '' : 's'}` })), 'suchart')}
    <p class="note">Signed in with: ${Object.entries(a.providers).map(([k, v]) => `${esc(k)} ${num(v)}`).join(' · ')}. Active means the app checked in with that account.</p>`}</section>
    <section class="panel"><h2>Teams</h2>${sectionError(t)}${t.error ? '' : `
    <div class="tiles">${tile('Teams', num(t.teams))}${tile('Coaches', num(t.roles.coach || 0))}${tile('Athletes on teams', num(t.roles.athlete || 0))}${tile('Parents', num(t.roles.guardian || 0))}${tile('Trainers and nutritionists', num((t.roles.trainer || 0) + (t.roles.nutritionist || 0)))}</div>`}
    ${d.website.connected === false ? `<h3>Website</h3>${notConnected('website visits')}` : `<h3>Website visits</h3>${sectionError(d.website)}${d.website.error ? '' : `<div class="tiles">${tile('Visits, 7 days', num(d.website.visits7))}${tile('Visits, 30 days', num(d.website.visits30))}${tile('Page views, 30 days', num(d.website.views30))}</div>${bars(d.website.daily.map((x) => ({ label: shortDay(x.day), value: x.visits, tip: `${shortDay(x.day)}: ${x.visits} visits` })), 'webchart')}`}`}
    </section></div>`);

  // RevenueCat's own numbers
  const rc = d.revenuecat;
  html.push(`<section class="panel"><h2>RevenueCat's own numbers</h2>${sectionError(rc)}${rc.connected === false ? notConnected('RevenueCat’s totals (a check on the numbers above)') : rc.error ? '' : `
    <div class="tiles">${rc.metrics.map((x) => tile(x.name, x.unit === '$' || /revenue|mrr/i.test(x.id) ? money(x.value) : num(x.value), x.period === 'P28D' ? 'last 28 days' : 'right now')).join('')}${rc.proceedsAllTime != null ? tile('Proceeds, all time', money(rc.proceedsAllTime), 'after fees and tax') : ''}</div>`}</section>`);

  // Spending
  const el = d.tools.elevenlabs;
  html.push(`<section class="panel"><h2>Spending</h2>
    <table class="list"><thead><tr><th>What</th><th class="num">Price</th><th>How often</th><th>Since</th><th class="num">Spent so far</th><th class="num">Next 30 days</th><th></th></tr></thead><tbody>
    ${s.items.map((x) => `<tr><td>${esc(x.name)}${x.planned ? ' <span class="pill off">not bought yet</span>' : ''}${x.note ? `<div class="note">${esc(x.note)}</div>` : ''}</td>
      <td class="num">${money(x.amount)}${x.firstAmount != null ? `<div class="note">first ${money(x.firstAmount)}</div>` : ''}</td><td>${x.every === 'once' ? 'Once' : x.every === 'month' ? 'Monthly' : 'Yearly'}</td>
      <td>${esc(shortDay(x.start))}${x.end ? ` to ${esc(shortDay(x.end))}` : ''}</td><td class="num">${money(x.spent)}</td><td class="num">${money(x.next30)}</td>
      <td><button class="linkbtn" data-edit="${esc(x.id)}" type="button">Edit</button> · <button class="linkbtn" data-remove="${esc(x.id)}" type="button">Remove</button></td></tr>`).join('') || '<tr><td colspan="7" class="muted">Nothing yet. Add what you pay for below, or start from the list of what RunBud uses.</td></tr>'}
    </tbody></table>
    ${s.items.length ? '' : '<p><button class="btn btn-quiet" id="starter" type="button">Add the starter list</button></p>'}
    <h3 id="spendtitle">Add spending</h3>
    <form id="spendform" class="inline">
      <input type="hidden" id="sp-id">
      <label>What <input type="text" id="sp-name" required maxlength="80" placeholder="ElevenLabs Creator"></label>
      <label>Price ($) <input type="number" id="sp-amount" required min="0" step="0.01"></label>
      <label>First charge ($, if different) <input type="number" id="sp-first" min="0" step="0.01"></label>
      <label>How often <select id="sp-every"><option value="month">Monthly</option><option value="year">Yearly</option><option value="once">Once</option></select></label>
      <label>First charge date <input type="date" id="sp-start" required></label>
      <label>Ends (optional) <input type="date" id="sp-end"></label>
      <label><span><input type="checkbox" id="sp-planned"> Not bought yet</span></label>
      <label>Note <input type="text" id="sp-note" maxlength="200"></label>
      <button class="btn" type="submit" id="sp-save">Add</button>
      <button class="btn btn-quiet" type="button" id="sp-cancel" hidden>Cancel</button>
    </form>
    ${el.connected ? `<p class="note">ElevenLabs right now: ${esc(el.tier || '?')} plan${el.nextCharge != null ? `, next charge ${money(el.nextCharge)}${el.nextChargeAt ? ` on ${new Date(el.nextChargeAt).toLocaleDateString('en-US')}` : ''}` : ''}${el.creditsLimit ? `, ${num(el.creditsUsed)} of ${num(el.creditsLimit)} credits used` : ''}.</p>` : ''}
    <p class="note">Store fees (Apple's cut, Stripe's fee) and sales tax already come out of income, so they don't go here.</p></section>`);

  // Connections
  const c = d.connections;
  html.push(`<section class="panel" id="connections"><h2>Connections</h2>
    <p class="muted small">Keys are saved on the server and never shown again here. Paste a new one any time to replace it.</p>
    <details class="conn"><summary>RevenueCat purchases (live) ${pill(c.revenuecatWebhook && c.webhookSeen, 'Receiving', c.revenuecatWebhook ? 'Waiting for first purchase' : 'Not connected')}</summary>
      <p class="note">In RevenueCat: Project settings, Integrations, Webhooks, add one. URL: <code class="copy">${WEBHOOK_URL}</code>. Authorization header: press the button below and paste the value it shows. Pick "Production and sandbox".</p>
      <p><button class="btn btn-quiet" id="newhook" type="button">${c.revenuecatWebhook ? 'Make a new webhook password' : 'Make the webhook password'}</button></p><p id="hookout"></p></details>
    <details class="conn"><summary>RevenueCat totals ${pill(c.revenuecat)}</summary>
      <form class="stack" data-conn><label>Project ID (in the RevenueCat dashboard URL, after /projects/) <input name="rcProjectId" autocomplete="off"></label>
      <label>Secret API key, v2, read-only "Charts metrics" permission (starts sk_) <input name="rcSecretKey" type="password" autocomplete="off"></label>
      <button class="btn btn-quiet" type="submit">Save</button></form></details>
    <details class="conn"><summary>App Store downloads ${pill(c.appStore)}</summary>
      <form class="stack" data-conn><p class="note">App Store Connect, Users and Access, Integrations, App Store Connect API: make a Team key with the Sales role and download the .p8 file once. Vendor number is under Payments and Financial Reports.</p>
      <label>Issuer ID <input name="ascIssuerId" autocomplete="off"></label><label>Key ID <input name="ascKeyId" autocomplete="off"></label>
      <label>Private key (open the .p8 file in TextEdit and paste all of it) <textarea name="ascPrivateKey" autocomplete="off"></textarea></label>
      <label>Vendor number <input name="ascVendorNumber" autocomplete="off"></label><label>RunBud's Apple ID (App Information page, a number) <input name="ascAppId" autocomplete="off"></label>
      <label>Count from (the day RunBud first went live) <input name="ascStartDay" type="date"></label>
      <button class="btn btn-quiet" type="submit">Save</button></form></details>
    <details class="conn"><summary>Website visits (Cloudflare Web Analytics) ${pill(c.cloudflare)}</summary>
      <form class="stack" data-conn><label>Account ID <input name="cfAccountTag" autocomplete="off"></label><label>Site tag (Web Analytics, your site, Manage site) <input name="cfSiteTag" autocomplete="off"></label>
      <label>API token with "Account Analytics: Read" <input name="cfApiToken" type="password" autocomplete="off"></label><button class="btn btn-quiet" type="submit">Save</button></form></details>
    <details class="conn"><summary>ElevenLabs plan and next charge ${pill(c.elevenlabs)}</summary>
      <form class="stack" data-conn><label>API key (elevenlabs.io, Developers, API keys; it only needs "User: Read") <input name="elevenLabsKey" type="password" autocomplete="off"></label><button class="btn btn-quiet" type="submit">Save</button></form></details>
    <p class="error" id="connerror" role="alert"></p></section>`);

  $('board').innerHTML = html.join('');
  wireCharts();
  wireSpend();
  wireConnections();
}

// ---------- spending editor ----------
const STARTER = [
  { name: 'Apple Developer Program', amount: 99, every: 'year', start: '2026-12-01', note: 'Check the date you paid.' },
  { name: 'ElevenLabs Creator', amount: 22, firstAmount: 11, every: 'month', start: '2026-12-21', planned: true, note: '$11 the first month, then $22 a month. Uncheck "not bought yet" once you buy it.' },
  { name: 'Google Play developer account', amount: 25, every: 'once', start: '2026-12-01', note: 'One-time. Check the date, or remove it if you haven’t paid.' },
  { name: 'myrunbud.com domain', amount: 0, every: 'year', start: '2026-12-01', note: 'Add what you paid and the date.' },
  { name: 'vidIQ', amount: 0, every: 'month', start: '2026-12-01', note: 'Change the price if you’re on a paid plan.' },
  { name: 'Firebase (Blaze, pay as you go)', amount: 0, every: 'month', start: '2026-12-01', note: 'Usually $0 at this size. Google Cloud billing shows the real amount.' },
  { name: 'RevenueCat', amount: 0, every: 'month', start: '2026-12-01', note: 'Free until $2,500 a month in sales, then 1%.' },
];
function wireSpend() {
  const f = $('spendform');
  const reset = () => { f.reset(); $('sp-id').value = ''; $('sp-save').textContent = 'Add'; $('spendtitle').textContent = 'Add spending'; $('sp-cancel').hidden = true; };
  $('sp-cancel').onclick = reset;
  f.onsubmit = async (e) => {
    e.preventDefault();
    const item = { name: $('sp-name').value, amount: Number($('sp-amount').value), firstAmount: $('sp-first').value === '' ? null : Number($('sp-first').value), every: $('sp-every').value, start: $('sp-start').value, end: $('sp-end').value || null, planned: $('sp-planned').checked, note: $('sp-note').value };
    const id = $('sp-id').value;
    await saveSpend(id ? { op: 'update', id, item } : { op: 'add', item });
  };
  document.querySelectorAll('[data-edit]').forEach((b) => { b.onclick = () => {
    const x = data.money.spend.items.find((i) => i.id === b.dataset.edit); if (!x) return;
    $('sp-id').value = x.id; $('sp-name').value = x.name; $('sp-amount').value = x.amount; $('sp-first').value = x.firstAmount ?? ''; $('sp-every').value = x.every;
    $('sp-start').value = x.start; $('sp-end').value = x.end || ''; $('sp-planned').checked = !!x.planned; $('sp-note').value = x.note || '';
    $('sp-save').textContent = 'Save'; $('spendtitle').textContent = `Edit ${x.name}`; $('sp-cancel').hidden = false; f.scrollIntoView({ block: 'center' });
  }; });
  document.querySelectorAll('[data-remove]').forEach((b) => { b.onclick = () => saveSpend({ op: 'remove', id: b.dataset.remove }); });
  const st = $('starter');
  if (st) st.onclick = async () => { st.disabled = true; for (const item of STARTER) await call('adminSpend', { op: 'add', item }).catch(() => {}); load(true); };
}
async function saveSpend(req) {
  try { await call('adminSpend', req); await load(true); } catch (e) { $('pageerror').textContent = e?.message || 'Couldn’t save that.'; }
}

// ---------- connections ----------
function wireConnections() {
  document.querySelectorAll('form[data-conn]').forEach((f) => { f.onsubmit = async (e) => {
    e.preventDefault();
    const body = Object.fromEntries([...new FormData(f).entries()].filter(([, v]) => String(v).trim()));
    $('connerror').textContent = '';
    try { await call('adminConnections', body); f.reset(); await load(true); } catch (err) { $('connerror').textContent = err?.message || 'Couldn’t save that.'; }
  }; });
  $('newhook').onclick = async () => {
    try {
      const r = await call('adminConnections', { newWebhookToken: true });
      $('hookout').innerHTML = `Authorization header value (shown only now): <code class="copy">Bearer ${esc(r.webhookToken)}</code>`;
    } catch (err) { $('connerror').textContent = err?.message || 'Couldn’t make it.'; }
  };
}
