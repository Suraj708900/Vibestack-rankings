'use strict';
const ENVN = location.hostname.startsWith('preview.') ? 'Staging' : 'Live', ENVL = ENVN.toLowerCase();
(() => {
const $ = (s, r = document) => r.querySelector(s);
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const app = $('#app'); let S = { csrf: '', user: null, perms: [] };
const fmtN = n => n == null ? '—' : Number(n).toLocaleString('en-US');
const fmtT = ts => ts ? new Date(ts * 1000).toLocaleString('en-GB', { dateStyle: 'medium', timeStyle: 'short' }) : '—';
const fmtB = b => b == null ? '—' : b > 1e9 ? (b / 1e9).toFixed(2) + ' GB' : b > 1e6 ? (b / 1e6).toFixed(1) + ' MB' : (b / 1e3).toFixed(0) + ' KB';
const ago = ts => { if (!ts) return 'never'; const s = Date.now() / 1000 - ts; return s < 90 ? 'just now' : s < 5400 ? Math.round(s / 60) + ' min ago' : s < 129600 ? Math.round(s / 3600) + ' h ago' : Math.round(s / 86400) + ' days ago'; };
const can = p => S.perms.includes(p);
async function api(a, body, q = '') {
  const o = { method: body ? 'POST' : 'GET', credentials: 'same-origin', headers: { Accept: 'application/json' } };
  if (body) { o.headers['Content-Type'] = 'application/json'; o.headers['X-CSRF-Token'] = S.csrf; o.body = JSON.stringify(body); }
  const r = await fetch('api.php?a=' + a + q, o); let j = {}; try { j = await r.json(); } catch (e) { j = { error: 'Unexpected response (' + r.status + ').' }; }
  if (r.status === 401 && S.user && !['login', 'totp-verify', 'totp-confirm', 'change-password', 'recovery-regen'].includes(a)) { S.user = null; boot(); throw new Error('Session ended. Please sign in again.'); }
  if (!r.ok) throw new Error(j.error || ('Request failed (' + r.status + ')'));
  return j;
}
function toast(msg, bad) { const t = document.createElement('div'); t.className = 'card toast ' + (bad ? 'err' : 'ok'); t.textContent = msg; document.body.appendChild(t); setTimeout(() => t.remove(), 3500); }
const I = n => { const p = {
  dash: '<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
  build: '<path d="M3 21h18M5 21V8l7-5 7 5v13"/><path d="M9 21v-6h6v6"/>', blog: '<path d="M4 4h16v16H4z"/><path d="M8 8h8M8 12h8M8 16h5"/>', tools: '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18v3h3l6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
  box: '<path d="M21 8l-9-5-9 5 9 5 9-5zM3 8v8l9 5 9-5V8"/>', cart: '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.5 12h12L22 7H6"/>', seo: '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
  ai: '<path d="M12 3l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M19 16l1 2 2 1-2 1-1 2-1-2-2-1 2-1z"/>', media: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1A1.7 1.7 0 0 0 9 19.4a1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1A1.7 1.7 0 0 0 4.6 9a1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
  backup: '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l3 2"/>', team: '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 4a4 4 0 0 1 0 8M22 21a7 7 0 0 0-4-6.3"/>', report: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  bell: '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10 21a2 2 0 0 0 4 0"/>', sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  moon: '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>', menu: '<path d="M3 6h18M3 12h18M3 18h18"/>', heart: '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>', eye: '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8S1 12 1 12z"/><circle cx="12" cy="12" r="3"/>',
  task: '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>' }[n] || '';
  return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'; };
const NAV = [['dashboard', 'Dashboard', 'dash'], ['builder', 'Website Builder', 'build'], ['blogs', 'Blogs', 'blog'], ['tools', 'AI Tools', 'tools'], ['products', 'Products', 'box', 'later'], ['orders', 'Orders', 'cart'],
  ['seo', 'SEO Center', 'seo', 5], ['assistant', 'AI Assistant', 'ai', 5], ['media', 'Media Library', 'media'], ['settings', 'Website Settings', 'gear', 'later'], ['backup', 'Backup & Restore', 'backup'], ['team', 'Team & Access', 'team'], ['reports', 'Reports', 'report', 5]];
const theme = () => localStorage.getItem('aiuf-adm-theme') || 'dark'; document.documentElement.dataset.theme = theme();

// ---------- auth screens ----------
function authCard(inner) { app.innerHTML = '<div class="auth"><div class="card glow"><div class="brand"><div class="logo">A</div>AIUseFlow Admin <span class="pill" style="margin-left:auto">' + ENVN + '</span></div>' + inner + '</div></div>'; }
function formErr(f, m) { const e = $('.err', f); if (e) e.textContent = m; }
function bindForm(sel, fn) { const f = $(sel); f.addEventListener('submit', async ev => { ev.preventDefault(); const b = $('button[type=submit]', f); b.disabled = true; formErr(f, ''); try { await fn(new FormData(f), f); } catch (e) { formErr(f, e.message); } finally { b.disabled = false; } }); }
function showLogin(st) {
  const g = st.google_configured ? '<div id="gbtn" style="margin-top:14px;min-height:44px"></div>' : '<div class="notice" id="gnote">Google login not configured. Sign in with email and password.</div>';
  authCard('<h2 style="margin:18px 0 4px">Sign in</h2><p class="muted small">Owner and team access only. Two-factor authentication is required.</p>' +
    '<form id="f-login" autocomplete="on"><label for="em">Email</label><input id="em" name="email" type="email" autocomplete="username" required><label for="pw">Password</label><input id="pw" name="password" type="password" autocomplete="current-password" required>' +
    '<p class="small" style="margin:2px 0 8px;text-align:right"><a href="#/forgot">Forgot password?</a></p><div class="err" role="alert"></div><button class="btn primary" type="submit" style="width:100%;margin-top:6px">Continue</button></form>' + g +
    (st.setup_open ? '<p class="small" style="margin-top:16px"><a href="#/setup">First-time setup</a></p>' : ''));
  bindForm('#f-login', async fd => { const r = await api('login', { email: fd.get('email'), password: fd.get('password') }); boot(r.need); });
  if (st.google_configured) loadGoogle(st.google_client_id);
}
function loadGoogle(cid) {
  const s = document.createElement('script'); s.src = 'https://accounts.google.com/gsi/client'; s.async = true;
  s.onload = () => { google.accounts.id.initialize({ client_id: cid, callback: async resp => { try { const r = await api('google', { credential: resp.credential }); boot(r.need); } catch (e) { formErr($('#f-login'), e.message); } } });
    google.accounts.id.renderButton($('#gbtn'), { theme: 'filled_black', size: 'large', width: 360, text: 'signin_with' }); };
  s.onerror = () => { $('#gbtn').innerHTML = '<div class="notice">Google sign-in could not load.</div>'; }; document.head.appendChild(s);
}
function showSetup() {
  authCard('<h2 style="margin:18px 0 4px">First-time setup</h2><p class="muted small">Create the owner account. You need the one-time setup token. Setup closes after it is used.</p>' +
    '<form id="f-setup"><label for="tk">Setup token</label><input id="tk" name="token" autocomplete="off" required><label for="em">Owner email (must be on the owner allowlist)</label><input id="em" name="email" type="email" autocomplete="username" required>' +
    '<label for="nm">Name</label><input id="nm" name="name" autocomplete="name"><label for="pw">Password (12+ characters)</label><input id="pw" name="password" type="password" autocomplete="new-password" minlength="12" required>' +
    '<label for="pw2">Repeat password</label><input id="pw2" name="password2" type="password" autocomplete="new-password" required><div class="err" role="alert"></div><button class="btn primary" type="submit" style="width:100%;margin-top:6px">Create owner account</button></form><p class="small"><a href="#/">Back to sign in</a></p>');
  bindForm('#f-setup', async fd => { if (fd.get('password') !== fd.get('password2')) throw new Error('Passwords do not match.'); await api('setup', { token: fd.get('token'), email: fd.get('email'), name: fd.get('name'), password: fd.get('password') }); location.hash = '#/'; boot('enroll'); });
}
function showInvite(tok) {
  authCard('<h2 style="margin:18px 0 4px">Accept invite</h2><p class="muted small">Choose a password. Two-factor setup follows.</p><form id="f-inv"><label for="nm">Name</label><input id="nm" name="name"><label for="pw">Password (12+ characters)</label><input id="pw" name="password" type="password" autocomplete="new-password" required><div class="err"></div><button class="btn primary" type="submit" style="width:100%;margin-top:6px">Create account</button></form>');
  bindForm('#f-inv', async fd => { await api('accept-invite', { token: tok, name: fd.get('name'), password: fd.get('password') }); location.hash = '#/'; boot('enroll'); });
}
function showForgot() {
  authCard('<h2 style="margin:18px 0 4px">Forgot password</h2><p class="muted small">Enter your admin email. If it belongs to an admin account, a one-time reset link (valid 30 minutes) is sent to that address. Two-factor is still required after the reset.</p>' +
    '<form id="f-forgot"><label for="em">Email</label><input id="em" name="email" type="email" autocomplete="username" required><div class="err" role="alert"></div><p class="ok small" role="status" aria-live="polite" style="color:#4ade80"></p><button class="btn primary" type="submit" style="width:100%;margin-top:6px">Send reset link</button></form><p class="small"><a href="#/">Back to sign in</a></p>');
  bindForm('#f-forgot', async (fd, f) => { const r = await api('forgot', { email: fd.get('email') }); $('.ok', f).textContent = r.message; });
}
function showReset(tok) {
  try { history.replaceState(null, '', location.pathname + '#/reset'); } catch (e) {}
  authCard('<h2 style="margin:18px 0 4px">Choose a new password</h2><p class="muted small">12+ characters. Your authenticator app stays the same; you will still need a 2FA code to sign in.</p>' +
    '<form id="f-reset"><label for="pw">New password (12+ characters)</label><input id="pw" name="password" type="password" autocomplete="new-password" minlength="12" required><label for="pw2">Repeat password</label><input id="pw2" name="password2" type="password" autocomplete="new-password" required><div class="err" role="alert"></div><p class="ok small" role="status" aria-live="polite" style="color:#4ade80"></p><button class="btn primary" type="submit" style="width:100%;margin-top:6px">Set new password</button></form><p class="small"><a href="#/">Back to sign in</a></p>');
  bindForm('#f-reset', async (fd, f) => { if (fd.get('password') !== fd.get('password2')) throw new Error('Passwords do not match.'); const r = await api('reset', { token: tok, password: fd.get('password') }); f.reset(); $('.ok', f).textContent = r.message; $('button[type=submit]', f).remove(); });
}
async function showEnroll() {
  let r; try { r = await api('totp-start', {}); } catch (e) { authCard('<p class="err">' + esc(e.message) + '</p><button class="btn" data-act="logout">Sign out</button>'); return; }
  authCard('<h2 style="margin:18px 0 4px">Set up two-factor</h2><p class="muted small">Add this account to an authenticator app (Google Authenticator, 1Password, Authy…). Paste the setup key, or open the link on the phone that has the app.</p>' +
    '<label>Setup key</label><div class="codebox" id="sec">' + esc(r.secret.replace(/(.{4})/g, '$1 ').trim()) + '</div><label>otpauth link</label><div class="codebox small"><a href="' + esc(r.uri) + '">' + esc(r.uri) + '</a></div>' +
    '<form id="f-en"><label for="cd">6-digit code from the app</label><input id="cd" name="code" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9 ]{6,7}" required><div class="err"></div><button class="btn primary" type="submit" style="width:100%">Verify and enable</button></form><p class="small"><a href="#" data-act="logout">Cancel and sign out</a></p>');
  bindForm('#f-en', async fd => { const x = await api('totp-confirm', { code: fd.get('code') }); showCodes(x.recovery_codes, () => boot()); });
}
function showCodes(codes, done) {
  authCard('<h2 style="margin:18px 0 4px">Recovery codes</h2><p class="muted small">Each code works once if you lose your authenticator. Store them somewhere safe now. They will not be shown again.</p><div class="codes codebox">' + codes.map(c => '<span>' + esc(c) + '</span>').join('') + '</div>' +
    '<div class="row" style="margin-top:14px"><button class="btn" id="cp">Copy codes</button><span class="spacer"></span><button class="btn primary" id="dn">I saved them</button></div>');
  $('#cp').onclick = async () => { try { await navigator.clipboard.writeText(codes.join('\n')); toast('Copied'); } catch (e) { toast('Copy failed; select the codes manually', 1); } }; $('#dn').onclick = done;
}
function showTotp() {
  authCard('<h2 style="margin:18px 0 4px">Two-factor check</h2><p class="muted small">Enter the 6-digit code from your authenticator, or a recovery code (XXXXX-XXXXX).</p><form id="f-tv"><label for="cd">Code</label><input id="cd" name="code" autocomplete="one-time-code" required><div class="err"></div><button class="btn primary" type="submit" style="width:100%">Verify</button></form><p class="small"><a href="#" data-act="logout">Use a different account</a></p>');
  $('#cd').focus(); bindForm('#f-tv', async fd => { await api('totp-verify', { code: fd.get('code') }); boot(); });
}

// ---------- shell ----------
function shell() {
  const n = S.user.name || S.user.email;
  app.innerHTML = '<div class="layout"><aside class="side" id="side"><div class="brand"><div class="logo">A</div><div>AIUseFlow<div class="small muted" style="font-weight:400">Admin · ' + ENVN + '</div></div></div><nav class="nav" aria-label="Admin">' +
    NAV.map(([id, l, ic, ph]) => '<a href="#/' + id + '" data-nav="' + id + '">' + I(ic) + '<span>' + l + '</span>' + (ph ? '<span class="tag">' + (ph === 'later' ? 'Later' : 'Phase ' + ph) + '</span>' : '') + '</a>').join('') + '</nav></aside><div class="scrim" id="scrim"></div>' +
    '<div class="main"><header class="top"><button class="icon-btn burger" id="burger" aria-label="Open menu">' + I('menu') + '</button>' +
    '<div class="search"><span>' + I('seo') + '</span><input id="q" type="search" placeholder="Search blogs and tools…" autocomplete="off" aria-label="Search blogs and tools"><div class="card drop" id="qres" hidden></div></div><span class="spacer"></span>' +
    '<div style="position:relative"><button class="icon-btn" id="bell" aria-label="Notifications">' + I('bell') + '<i class="dot" id="belldot" hidden></i></button><div class="card drop" id="nlist" hidden></div></div>' +
    '<button class="icon-btn" id="theme" aria-label="Switch theme">' + I(theme() === 'dark' ? 'sun' : 'moon') + '</button>' +
    '<div style="position:relative"><button class="avatar" id="me" aria-label="Profile menu">' + esc(n.slice(0, 1).toUpperCase()) + '</button><div class="card drop" id="menu" hidden><div style="padding:8px 10px"><b>' + esc(n) + '</b><div class="small muted">' + esc(S.user.email) + ' · ' + esc(S.user.role) + '</div></div>' +
    '<a href="#/security">Security, 2FA &amp; sessions</a><button class="item" data-act="logout">Sign out</button></div></div></header><main class="content" id="view"></main></div></div>';
  const side = $('#side'), scrim = $('#scrim'); const close = () => { side.classList.remove('open'); scrim.classList.remove('open'); };
  $('#burger').onclick = () => { side.classList.add('open'); scrim.classList.add('open'); }; scrim.onclick = close; side.addEventListener('click', e => { if (e.target.closest('a')) close(); });
  $('#theme').onclick = () => { const t = theme() === 'dark' ? 'light' : 'dark'; localStorage.setItem('aiuf-adm-theme', t); document.documentElement.dataset.theme = t; $('#theme').innerHTML = I(t === 'dark' ? 'sun' : 'moon'); };
  const pop = (btn, el, before) => { $(btn).onclick = async e => { e.stopPropagation(); const open = el.hidden; document.querySelectorAll('.drop').forEach(d => d.hidden = true); if (open) { if (before) await before(); el.hidden = false; } }; };
  pop('#me', $('#menu')); pop('#bell', $('#nlist'), loadNotes); document.addEventListener('click', e => { if (!e.target.closest('.drop')) document.querySelectorAll('.drop').forEach(d => d.hidden = true); });
  let qt; $('#q').addEventListener('input', e => { clearTimeout(qt); const v = e.target.value.trim(); const box = $('#qres'); if (v.length < 2) { box.hidden = true; return; }
    qt = setTimeout(async () => { try { const r = await api('search', null, '&q=' + encodeURIComponent(v)); box.innerHTML = r.results.length ? r.results.map(x => '<a href="../' + esc(x.url.replace(/^\//, '')) + '" target="_blank" rel="noopener"><span class="pill">' + esc(x.type) + '</span> ' + esc(x.title) + '</a>').join('') : '<div class="empty">No matches in staging blogs or tools.</div>'; box.hidden = false; } catch (err) { box.innerHTML = '<div class="err">' + esc(err.message) + '</div>'; box.hidden = false; } }, 220); });
  loadNotes(true);
}
async function loadNotes(dotOnly) {
  try { const r = await api('notifications'); const seen = +localStorage.getItem('aiuf-adm-seen') || 0; $('#belldot').hidden = !r.items.some(i => i.ts > seen);
    if (dotOnly === true) return; localStorage.setItem('aiuf-adm-seen', String(Math.floor(Date.now() / 1000))); $('#belldot').hidden = true;
    $('#nlist').innerHTML = '<div style="padding:6px 10px"><b>Security notifications</b></div>' + (r.items.length ? r.items.map(i => '<div style="padding:8px 10px;border-top:1px solid var(--line)"><div class="small">' + esc(i.action.replace(/[._]/g, ' ')) + (i.detail ? ': ' + esc(i.detail) : '') + '</div><div class="small muted">' + esc(i.email || 'unknown') + ' · ' + fmtT(i.ts) + '</div></div>').join('') : '<div class="empty">No security events.</div>');
  } catch (e) { if (dotOnly !== true) $('#nlist').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; }
}
const head = (t, sub, right = '') => '<div class="pagehead"><div><h1>' + t + '</h1>' + (sub ? '<div class="muted">' + sub + '</div>' : '') + '</div><div class="row">' + right + '</div></div>';
const coming = (t, ph, what) => head(esc(t), '') + '<div class="card glow"><span class="pill warn">Coming in phase ' + ph + '</span><p>' + what + '</p><p class="muted small">Nothing on this page changes the live or staging site yet.</p></div>';

// ---------- Phase 4: content (blogs, tools, media, builder). Staging only. ----------
const PROD = '<div class="notice small" style="margin-top:10px"><button class="btn sm" disabled aria-disabled="true">Production publish</button> <span class="muted">Production publish: requires approval workflow, coming in Phase 9</span></div>';
const stPill = (s, ch) => '<span class="pill ' + ({ published: 'ok', scheduled: 'warn', archived: 'bad' }[s] || '') + '">' + esc(s) + '</span>' + (ch && s !== 'draft' ? ' <span class="pill warn">unpublished changes</span>' : '');
const site = p => '../' + String(p).replace(/^\//, '');
const fld = (n, l, v, o = {}) => '<label for="f_' + n + '">' + l + (o.hint ? ' <span class="muted small">' + o.hint + '</span>' : '') + '</label>' + (o.area ? '<textarea id="f_' + n + '" name="' + n + '" rows="' + (o.rows || 3) + '"' + (o.mono ? ' style="font-family:ui-monospace,monospace;font-size:13px"' : '') + '>' + esc(v) + '</textarea>' : '<input id="f_' + n + '" name="' + n + '" value="' + esc(v) + '"' + (o.type ? ' type="' + o.type + '"' : '') + (o.ro ? ' readonly' : '') + (o.ph ? ' placeholder="' + esc(o.ph) + '"' : '') + '>');
const busy = async (b, fn) => { const t = b.textContent; b.disabled = true; b.textContent = 'Working…'; try { await fn(); } catch (e) { toast(e.message, 1); } finally { b.disabled = false; b.textContent = t; } };
async function versions(el, id, after) {
  if (!id) { el.innerHTML = '<h3>Version history</h3><div class="empty">No versions yet. Saving creates the first one.</div>'; return; }
  const r = await api('versions', null, '&id=' + id);
  el.innerHTML = '<h3>Version history</h3><div class="tablewrap"><table><tr><th>When</th><th>Who</th><th>Note</th><th></th></tr>' + r.items.map((v, i) => '<tr><td class="small">' + fmtT(v.ts) + '</td><td class="small">' + esc(v.email) + '</td><td class="small">' + esc(v.note) + ' <span class="muted">(' + esc(v.status) + ')</span></td><td>' + (i && can('content.edit') ? '<button class="btn sm" data-vr="' + v.id + '">Restore</button>' : i ? '' : '<span class="small muted">current</span>') + '</td></tr>').join('') + '</table></div>';
  el.querySelectorAll('[data-vr]').forEach(b => b.onclick = () => { if (confirm('Restore this version into the draft? The staging page changes only when you publish.')) busy(b, async () => { const x = await api('version-restore', { id, vid: +b.dataset.vr }); toast(x.note || 'Restored'); after(); }); });
}
async function pickMedia(cb) {
  const m = document.createElement('div'); m.className = 'scrim open'; m.style.cssText = 'z-index:60;display:flex;align-items:center;justify-content:center;padding:12px';
  m.innerHTML = '<div class="card" style="max-width:760px;width:100%;max-height:85vh;overflow:auto"><div class="row"><h3>Choose an image</h3><span class="spacer"></span><button class="btn sm" data-x>Close</button></div><div id="pm">Loading…</div></div>';
  document.body.appendChild(m); const close = () => m.remove(); m.querySelector('[data-x]').onclick = close; m.onclick = e => { if (e.target === m) close(); };
  try { const r = await api('media-list'); m.querySelector('#pm').innerHTML = r.items.length ? '<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:10px">' + r.items.map(x => '<button class="btn" style="padding:4px;display:block;height:auto" data-p="' + esc(x.path) + '" data-a="' + esc(x.alt) + '"><img src="' + esc(site(x.path)) + '" alt="' + esc(x.alt) + '" style="width:100%;height:90px;object-fit:cover;border-radius:6px"><div class="small" style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + esc(x.orig || x.path) + '</div></button>').join('') + '</div>' : '<div class="empty">No images yet. Upload some in the <a href="#/media">Media Library</a>.</div>';
    m.querySelectorAll('[data-p]').forEach(b => b.onclick = () => { cb(b.dataset.p, b.dataset.a); close(); }); } catch (e) { m.querySelector('#pm').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; }
}
const preview = (type, slug) => '<iframe title="Draft preview" src="api.php?a=draft-view&type=' + type + '&slug=' + encodeURIComponent(slug) + '&t=' + Date.now() + '" style="width:100%;height:70vh;border:1px solid var(--line);border-radius:10px;background:#fff"></iframe>';
const listFilter = (rows, q, fn) => { q = q.trim().toLowerCase(); return q ? rows.filter(r => fn(r).toLowerCase().includes(q)) : rows; };

// ---------- views ----------
const V = {};
V.blogs = async el => {
  const h = location.hash.split('/'); if (h[2] === 'edit' || h[2] === 'new') return blogEdit(el, h[2] === 'new' ? null : decodeURIComponent(h[3] || ''));
  el.innerHTML = head('Blogs', 'Posts on the ' + ENVL + ' site. Edits are drafts until you publish to staging.', can('content.edit') ? '<a class="btn primary" href="#/blogs/new">New post</a>' : '') +
    '<div class="card"><div class="row"><input id="bq" type="search" placeholder="Search title or slug…" style="flex:2;min-width:160px" aria-label="Search posts"><select id="bs" aria-label="Status" style="flex:1;min-width:120px"><option value="">All statuses</option><option>draft</option><option>scheduled</option><option>published</option><option>archived</option></select></div><div id="bl" style="margin-top:12px">Loading…</div></div>';
  const r = await api('blog-list'); if (r.scheduled_published.length) toast('Published scheduled: ' + r.scheduled_published.join(', '));
  const draw = () => { const st = $('#bs').value; const rows = listFilter(r.items, $('#bq').value, x => x.title + ' ' + x.slug).filter(x => !st || x.status === st);
    $('#bl').innerHTML = '<div class="small muted">' + rows.length + ' of ' + r.items.length + ' posts</div><div class="tablewrap"><table><tr><th>Post</th><th>Status</th><th class="hide-m">Updated</th><th></th></tr>' + rows.slice(0, 200).map(x => '<tr><td><a href="#/blogs/edit/' + esc(x.slug) + '">' + esc(x.title || x.slug) + '</a><div class="small muted">/blog/' + esc(x.slug) + '.html</div></td><td>' + stPill(x.status, x.changed) + (x.scheduled_at ? '<div class="small muted">' + fmtT(x.scheduled_at) + '</div>' : '') + '</td><td class="small hide-m">' + ago(x.updated) + '<div class="muted">' + esc(x.updated_by) + '</div></td><td class="row"><a class="btn sm" href="#/blogs/edit/' + esc(x.slug) + '">Edit</a>' + (x.status === 'published' ? '<a class="btn sm" target="_blank" rel="noopener" href="' + site('blog/' + x.slug + '.html') + '">View</a>' : '') + '</td></tr>').join('') + '</table></div>' + (rows.length > 200 ? '<div class="small muted">Showing first 200. Refine the search.</div>' : '') + (rows.length ? '' : '<div class="empty">No posts match.</div>'); };
  $('#bq').oninput = draw; $('#bs').onchange = draw; draw();
};
async function blogEdit(el, slug) {
  let it = { data: { format: 'markdown', body: '', title: '' }, status: 'draft', id: null };
  if (slug) it = (await api('blog-get', null, '&slug=' + encodeURIComponent(slug))).item;
  const d = it.data, isNew = !slug, pub = can('content.publish'), ed = can('content.edit');
  el.innerHTML = head(isNew ? 'New post' : 'Edit post', isNew ? 'Saved as a draft. New posts are not added to /blog/, category pages or the sitemap automatically (those come from the site generator).' : stPill(it.status, it.changed) + ' · <a target="_blank" rel="noopener" href="' + site('blog/' + slug + '.html') + '">/blog/' + esc(slug) + '.html</a>', '<a class="btn" href="#/blogs">Back</a>') +
    '<form id="bf" class="grid two" style="align-items:start"><div class="card">' + fld('title', 'Title (H1)', d.title) + (isNew ? fld('slug', 'Slug', '', { hint: 'lowercase-with-dashes, cannot change later', ph: 'my-new-post' }) : '') +
    '<label for="f_format">Body format</label><select id="f_format" name="format"><option value="markdown"' + (d.format !== 'html' ? ' selected' : '') + '>Markdown</option><option value="html"' + (d.format === 'html' ? ' selected' : '') + '>HTML (sanitized)</option></select>' +
    fld('body', 'Body', d.body, { area: 1, rows: 22, mono: 1, hint: d.format === 'html' ? 'imported posts are HTML; scripts and unsafe attributes are removed on save' : 'Markdown; raw HTML is shown as text' }) + fld('note', 'Version note (optional)', '') +
    '<div class="row" style="margin-top:12px">' + (ed ? '<button class="btn primary" type="submit">Save draft</button>' : '') + (pub && !isNew ? '<button class="btn" type="button" id="bpub">Publish to staging</button>' : '') + '</div>' +
    (pub && !isNew ? '<div class="row" style="margin-top:10px"><input type="datetime-local" id="bat" aria-label="Schedule time" style="flex:1;min-width:180px"><button class="btn sm" type="button" id="bsch">Schedule</button>' + (it.status === 'scheduled' ? '<button class="btn sm" type="button" id="bun">Cancel schedule</button>' : '') + (it.status !== 'archived' ? '<button class="btn sm danger" type="button" id="barc">Archive</button>' : '') + '</div><p class="small muted">Scheduled posts publish the first time someone opens this Blogs list after the time (this host has no background jobs).</p>' : '') +
    (!pub ? '<p class="small muted">Your role can save drafts; an Admin or Owner publishes.</p>' : '') + PROD + '<div class="err"></div></div>' +
    '<div class="card"><h3>SEO &amp; sharing</h3>' + fld('seo_title', 'SEO title', d.seo_title || '', { hint: '<span id="c_st"></span>' }) + fld('description', 'Meta description', d.description || '', { area: 1, hint: '<span id="c_de"></span>' }) +
    fld('canonical', 'Canonical URL', d.canonical || '', { ph: 'https://aiuseflow.com/blog/…', ro: !!d.slug_locked, hint: d.slug_locked ? 'kept from the existing page' : '' }) + fld('og_title', 'OG title', d.og_title || '') + fld('og_description', 'OG description', d.og_description || '', { area: 1 }) + fld('og_image', 'OG image URL', d.og_image || '', { ph: 'https://aiuseflow.com/img/…' }) +
    '<h3 style="margin-top:14px">Cover image</h3><div id="cv"></div>' + fld('cover', 'Cover path', d.cover || '', { ph: '/img/uploads/…' }) + fld('cover_alt', 'Cover alt text', d.cover_alt || '') + '<button class="btn sm" type="button" id="pick">Choose from Media Library</button>' +
    fld('category', 'Category label', d.category || '') + fld('category_url', 'Category link', d.category_url || '', { ph: '/blog/category/…' }) + fld('keyword', 'Focus keyword', d.keyword || '') + '</div></form>' +
    '<div class="card" style="margin-top:16px"><h3>Draft preview</h3><div id="pv">' + (it.id ? preview('blog', slug) : '<div class="empty">Save the draft to see a preview.</div>') + '</div></div><div class="card" style="margin-top:16px" id="vh"></div>';
  const f = $('#bf'), cnt = () => { $('#c_st').textContent = '(' + f.seo_title.value.length + '/60)'; $('#c_de').textContent = '(' + f.description.value.length + '/160)'; const c = f.cover.value; $('#cv').innerHTML = /^\/[\w./-]+$/.test(c) ? '<img src="' + esc(site(c)) + '" alt="" style="max-width:100%;max-height:160px;border-radius:8px">' : ''; };
  f.addEventListener('input', cnt); cnt(); $('#pick').onclick = () => pickMedia((p, a) => { f.cover.value = p; if (!f.cover_alt.value) f.cover_alt.value = a; cnt(); });
  const body = () => { const o = { slug: slug || f.slug.value.trim(), is_new: isNew ? 1 : 0 }; ['title', 'format', 'body', 'note', 'seo_title', 'description', 'canonical', 'og_title', 'og_description', 'og_image', 'cover', 'cover_alt', 'category', 'category_url', 'keyword'].forEach(k => o[k] = f[k].value); return o; };
  const reload = s => { if (location.hash !== '#/blogs/edit/' + s) location.hash = '#/blogs/edit/' + s; else blogEdit(el, s); };
  f.addEventListener('submit', ev => { ev.preventDefault(); busy($('button[type=submit]', f), async () => { const x = await api('blog-save', body()); toast('Draft saved'); reload(x.item.slug); }); });
  const act = (id, a, extra, msg, ask) => { const b = $(id); if (b) b.onclick = () => { if (ask && !confirm(ask)) return; busy(b, async () => { const x = await api(a, Object.assign({ slug }, extra && extra())); toast(x.note || msg); reload(slug); }); }; };
  act('#bpub', 'blog-publish', null, 'Published to staging', 'Publish the saved draft to the staging page? Unsaved edits in this form are not included.');
  act('#bsch', 'blog-schedule', () => ({ at: Math.floor(new Date($('#bat').value).getTime() / 1000) }), 'Scheduled');
  act('#bun', 'blog-unschedule', null, 'Schedule cancelled'); act('#barc', 'blog-archive', null, 'Archived', 'Archive this post? Its staging page is removed (a backup is kept) until you publish again.');
  versions($('#vh'), it.id, () => blogEdit(el, slug));
}

V.tools = async el => {
  const h = location.hash.split('/'); if (h[2] === 'edit' || h[2] === 'new') return toolEdit(el, h[2] === 'new' ? null : decodeURIComponent(h[3] || ''));
  el.innerHTML = head('AI Tools', 'The ' + ENVL + ' tool directory (data/directory.json). Publishing regenerates that tool’s staging page.', can('content.edit') ? '<a class="btn primary" href="#/tools/new">New tool</a>' : '') + '<div class="card"><div class="row"><input id="tq" type="search" placeholder="Search tools…" style="flex:2;min-width:160px" aria-label="Search tools"><select id="td" aria-label="Category" style="flex:1;min-width:140px"><option value="">All categories</option></select><select id="tf" aria-label="Filter" style="flex:1;min-width:120px"><option value="">All</option><option value="f">Featured</option><option value="a">Has affiliate link</option><option value="archived">Archived</option><option value="draft">Drafts</option></select></div><div id="tl" style="margin-top:12px">Loading…</div></div>';
  const r = await api('tool-list'); $('#td').innerHTML += Object.entries(r.departments).map(([k, v]) => '<option value="' + esc(k) + '">' + esc(v) + '</option>').join('');
  const draw = () => { const dp = $('#td').value, fl = $('#tf').value; const rows = listFilter(r.items, $('#tq').value, x => x.name + ' ' + x.slug).filter(x => (!dp || x.department === dp) && (!fl || (fl === 'f' ? x.featured : fl === 'a' ? x.affiliate : x.status === fl)));
    rows.sort((a, b) => (b.featured - a.featured) || ((a.rank ?? 1e9) - (b.rank ?? 1e9)));
    $('#tl').innerHTML = '<div class="small muted">' + rows.length + ' of ' + r.items.length + ' tools</div><div class="tablewrap"><table><tr><th>Tool</th><th class="hide-m">Category</th><th>Status</th><th></th></tr>' + rows.slice(0, 200).map(x => '<tr><td><a href="#/tools/edit/' + esc(x.slug) + '">' + esc(x.name) + '</a>' + (x.featured ? ' <span class="pill ok">featured' + (x.rank ? ' #' + x.rank : '') + '</span>' : '') + (x.affiliate ? ' <span class="pill">affiliate</span>' : '') + '<div class="small muted">/t/' + esc(x.slug) + '.html</div></td><td class="small hide-m">' + esc(r.departments[x.department] || x.department) + '</td><td>' + stPill(x.status, x.changed) + '</td><td class="row"><a class="btn sm" href="#/tools/edit/' + esc(x.slug) + '">Edit</a>' + (x.status === 'published' ? '<a class="btn sm" target="_blank" rel="noopener" href="' + site('t/' + x.slug + '.html') + '">View</a>' : '') + '</td></tr>').join('') + '</table></div>' + (rows.length > 200 ? '<div class="small muted">Showing first 200. Refine the search.</div>' : '') + (rows.length ? '' : '<div class="empty">No tools match.</div>'); };
  ['#tq', '#td', '#tf'].forEach(s => $(s).addEventListener('input', draw)); draw();
};
async function toolEdit(el, slug) {
  let it = { data: { pricing: {}, key_features: [] }, status: 'draft', id: null }, deps;
  if (slug) { const r = await api('tool-get', null, '&slug=' + encodeURIComponent(slug)); it = r.item; deps = r.departments; } else deps = (await api('tool-list')).departments;
  const d = it.data, p = d.pricing || {}, isNew = !slug, pub = can('content.publish'), ed = can('content.edit');
  const dsel = Object.entries(deps).map(([k, v]) => '<option value="' + esc(k) + '"' + (k === d.department ? ' selected' : '') + '>' + esc(v) + '</option>').join('');
  el.innerHTML = head(isNew ? 'New tool' : esc(d.name || slug), isNew ? 'New tools get a staging page at /t/&lt;slug&gt;.html when published. Category and listing pages are not regenerated (site generator).' : stPill(it.status, it.changed) + ' · <a target="_blank" rel="noopener" href="' + site('t/' + slug + '.html') + '">/t/' + esc(slug) + '.html</a>', '<a class="btn" href="#/tools">Back</a>') +
    '<form id="tf2" class="grid two" style="align-items:start"><div class="card">' + fld('name', 'Name', d.name || '') + (isNew ? fld('slug', 'Slug', '', { ph: 'my-tool', hint: 'cannot change later' }) : '') + fld('url', 'Official URL', d.url || '', { ph: 'https://…' }) + fld('description', 'Description', d.description || '', { area: 1, rows: 4 }) +
    '<label for="f_department">Main category</label><select id="f_department" name="department">' + dsel + '</select><label for="f_categories">Extra categories <span class="muted small">(Ctrl/Cmd-click for several)</span></label><select id="f_categories" name="categories" multiple size="5">' + Object.entries(deps).map(([k, v]) => '<option value="' + esc(k) + '"' + ((d.categories || []).includes(k) ? ' selected' : '') + '>' + esc(v) + '</option>').join('') + '</select>' +
    fld('tags', 'Tags', (d.tags || []).join(', '), { hint: 'comma separated' }) + fld('key_features', 'Key features', (d.key_features || []).join('\n'), { area: 1, rows: 5, hint: 'one per line' }) + fld('note', 'Version note (optional)', '') +
    '<div class="row" style="margin-top:12px">' + (ed ? '<button class="btn primary" type="submit">Save draft</button>' : '') + (pub && !isNew ? (it.status === 'archived' ? '<button class="btn" type="button" id="trs">Restore &amp; publish</button>' : '<button class="btn" type="button" id="tpub">Publish to staging</button><button class="btn danger" type="button" id="tarc">Archive</button>') : '') + '</div>' + (!pub ? '<p class="small muted">Your role can save drafts; an Admin or Owner publishes.</p>' : '') + PROD + '<div class="err"></div></div>' +
    '<div class="card"><h3>Pricing</h3><label for="f_free_plan">Free plan</label><select id="f_free_plan" name="free_plan">' + ['yes', 'no', 'unknown'].map(x => '<option' + (x === (p.free_plan || 'unknown') ? ' selected' : '') + '>' + x + '</option>').join('') + '</select>' + fld('starting_price', 'Starting price', p.starting_price || '', { ph: '$10/mo' }) + fld('pricing_url', 'Pricing page URL', p.url || '') +
    '<h3 style="margin-top:14px">Affiliate</h3>' + fld('affiliate_url', 'Affiliate link', d.affiliate_url || '', { ph: 'https://…?ref=…', hint: 'CTA gets rel="sponsored nofollow"' }) + '<label class="row small"><input type="checkbox" name="affiliate_disclosure"' + (d.affiliate_disclosure ? ' checked' : '') + ' style="width:auto"> Show affiliate disclosure on the page (required with an affiliate link)</label>' + fld('promo_code', 'Promo code', d.promo_code || '') +
    '<h3 style="margin-top:14px">Placement</h3><label class="row small"><input type="checkbox" name="featured"' + (d.featured ? ' checked' : '') + ' style="width:auto"> Featured</label>' + fld('rank', 'Rank', d.rank ?? '', { type: 'number', hint: '1 = top; stored in directory.json, used by future listing pages' }) +
    '<h3 style="margin-top:14px">Logo</h3>' + fld('logo', 'Logo path', d.logo || '', { ph: '/img/…' }) + '<button class="btn sm" type="button" id="pick">Choose from Media Library</button></div></form>' +
    '<div class="card" style="margin-top:16px"><h3>Draft preview</h3>' + (it.id ? preview('tool', slug) : '<div class="empty">Save the draft to see a preview.</div>') + '</div><div class="card" style="margin-top:16px" id="vh"></div>';
  const f = $('#tf2'); $('#pick').onclick = () => pickMedia(pth => { f.logo.value = pth; });
  const body = () => ({ slug: slug || f.slug.value.trim(), is_new: isNew ? 1 : 0, name: f.name.value, url: f.url.value, description: f.description.value, department: f.department.value, categories: [...f.categories.selectedOptions].map(o => o.value),
    tags: f.tags.value.split(',').map(s => s.trim()).filter(Boolean), key_features: f.key_features.value.split('\n').map(s => s.trim()).filter(Boolean), free_plan: f.free_plan.value, starting_price: f.starting_price.value, pricing_url: f.pricing_url.value,
    affiliate_url: f.affiliate_url.value, affiliate_disclosure: f.affiliate_disclosure.checked, featured: f.featured.checked, rank: f.rank.value, promo_code: f.promo_code.value, logo: f.logo.value, note: f.note.value });
  const reload = s => { if (location.hash !== '#/tools/edit/' + s) location.hash = '#/tools/edit/' + s; else toolEdit(el, s); };
  f.addEventListener('submit', ev => { ev.preventDefault(); busy($('button[type=submit]', f), async () => { const x = await api('tool-save', body()); toast('Draft saved'); reload(x.item.slug); }); });
  const act = (id, a, msg, ask) => { const b = $(id); if (b) b.onclick = () => { if (ask && !confirm(ask)) return; busy(b, async () => { await api(a, { slug }); toast(msg); reload(slug); }); }; };
  act('#tpub', 'tool-publish', 'Published: directory.json and staging page updated', 'Publish the saved draft? This updates staging data/directory.json and regenerates /t/' + slug + '.html (backups kept).');
  act('#tarc', 'tool-archive', 'Archived', 'Archive this tool? It is removed from staging directory.json and its page moves to backup.'); act('#trs', 'tool-restore', 'Restored and published');
  versions($('#vh'), it.id, () => toolEdit(el, slug));
}

V.media = async el => {
  const trash = location.hash === '#/media/trash';
  el.innerHTML = head('Media Library', 'Images for the ' + ENVL + ' site, stored in /img/uploads/. JPEG, PNG, WebP or GIF up to 8 MB; every file is re-encoded.', can('media.delete') ? '<a class="btn" href="#/media' + (trash ? '' : '/trash') + '">' + (trash ? 'Back to library' : 'Trash') + '</a>' : '') +
    (trash || !can('media.upload') ? '' : '<form class="card" id="mu"><h3>Upload</h3><div class="row"><input type="file" name="file" accept="image/jpeg,image/png,image/webp,image/gif" required style="flex:2;min-width:200px"><input name="alt" placeholder="Alt text (describe the image)" style="flex:2;min-width:180px"><label class="row small" id="wpl" style="flex:1"><input type="checkbox" name="webp" style="width:auto"> Convert to WebP</label><button class="btn primary" type="submit">Upload</button></div><div class="err"></div></form>') +
    '<div class="card" style="margin-top:16px"><div id="ml">Loading…</div></div>';
  const draw = async () => { const r = await api('media-list', null, trash ? '&trash=1' : ''); const w = $('#wpl'); if (w && !r.webp_available) w.innerHTML = '<span class="small muted">WebP conversion not available on this server</span>';
    $('#ml').innerHTML = r.items.length ? '<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px">' + r.items.map(x => '<div class="card" style="padding:10px"><img src="' + (trash ? '' : esc(site(x.path))) + '" alt="' + esc(x.alt) + '" style="width:100%;height:130px;object-fit:cover;border-radius:8px;background:var(--line)' + (trash ? ';display:none' : '') + '"><div class="small" style="word-break:break-all;margin-top:6px">' + esc(x.path) + '</div><div class="small muted">' + x.w + '×' + x.h + ' · ' + fmtB(x.bytes) + ' · ' + esc(x.created_by) + '</div>' +
      (trash ? '<button class="btn sm" data-rs="' + x.id + '" style="margin-top:6px">Restore</button>' : '<div class="row" style="margin-top:6px"><input data-alt="' + x.id + '" value="' + esc(x.alt) + '" placeholder="Alt text" aria-label="Alt text" style="flex:1;min-width:100px">' + (can('content.edit') ? '<button class="btn sm" data-sa="' + x.id + '">Save</button>' : '') + '</div><div class="row" style="margin-top:6px"><button class="btn sm" data-cp="' + esc(x.path) + '">Copy path</button>' + (r.can_delete ? '<button class="btn sm danger" data-del="' + x.id + '">Delete</button>' : '') + '</div>') + '</div>').join('') + '</div>' : '<div class="empty">' + (trash ? 'Trash is empty.' : 'No images uploaded yet.') + '</div>';
    $('#ml').querySelectorAll('[data-sa]').forEach(b => b.onclick = () => busy(b, async () => { await api('media-alt', { id: +b.dataset.sa, alt: $('[data-alt="' + b.dataset.sa + '"]').value }); toast('Alt text saved'); }));
    $('#ml').querySelectorAll('[data-cp]').forEach(b => b.onclick = async () => { try { await navigator.clipboard.writeText(b.dataset.cp); toast('Path copied'); } catch (e) { prompt('Copy this path', b.dataset.cp); } });
    $('#ml').querySelectorAll('[data-del]').forEach(b => b.onclick = () => { if (confirm('Move this image to the trash? Pages that use it will show a broken image until it is restored.')) busy(b, async () => { await api('media-delete', { id: +b.dataset.del }); toast('Moved to trash'); draw(); }); });
    $('#ml').querySelectorAll('[data-rs]').forEach(b => b.onclick = () => busy(b, async () => { await api('media-restore', { id: +b.dataset.rs }); toast('Restored'); draw(); })); };
  const f = $('#mu'); if (f) f.addEventListener('submit', ev => { ev.preventDefault(); const b = $('button[type=submit]', f); busy(b, async () => { formErr(f, ''); const fd = new FormData(); fd.append('file', f.file.files[0]); fd.append('alt', f.alt.value); fd.append('webp', f.webp && f.webp.checked ? '1' : '0');
    const r = await fetch('api.php?a=media-upload', { method: 'POST', credentials: 'same-origin', headers: { 'X-CSRF-Token': S.csrf, Accept: 'application/json' }, body: fd }); let j = {}; try { j = await r.json(); } catch (e) {} if (!r.ok) { formErr(f, j.error || 'Upload failed (' + r.status + ')'); throw new Error(j.error || 'Upload failed'); }
    toast('Uploaded ' + j.path); f.reset(); draw(); }); });
  draw();
};

V.builder = async el => {
  el.innerHTML = head('Website Builder', 'Drag-and-drop pages for the ' + ENVL + ' site. Pages publish to /lp/&lt;slug&gt;.html on staging only.') +
    (can('content.edit') ? '<form class="card" id="pn"><h3>New page</h3><div class="row"><input name="title" placeholder="Page title" required style="flex:2;min-width:160px" aria-label="Page title"><input name="slug" placeholder="slug-like-this" required pattern="[a-z0-9][a-z0-9\\-]{1,98}[a-z0-9]" style="flex:1;min-width:140px" aria-label="Slug"><select name="kind" style="flex:1;min-width:160px" aria-label="Start from"><option value="blank">Blank landing page</option><option value="home">Copy of staging homepage</option></select><button class="btn primary" type="submit">Create</button></div><div class="err"></div></form>' : '') +
    '<div class="card" style="margin-top:16px" id="pl">Loading…</div><div class="card" style="margin-top:16px"><h3>Limits in this version</h3><ul class="small muted"><li>Builder pages are separate files under /lp/ with noindex. The real homepage and generated blog/tool pages are not replaced; the homepage copy is a draft at /lp/&lt;slug&gt;.html.</li><li>Generated pages (blog posts, tool pages) are edited in Blogs and AI Tools as draft overrides, never by hand-editing generator output.</li><li>Scripts and interactive widgets are removed; the copy shows them as static content.</li></ul>' + PROD + '</div>';
  const draw = async () => { const r = await api('page-list');
    $('#pl').innerHTML = '<h3>Pages</h3>' + (r.items.length ? '<div class="tablewrap"><table><tr><th>Page</th><th>Status</th><th class="hide-m">Updated</th><th></th></tr>' + r.items.map(x => '<tr><td>' + esc(x.title) + '<div class="small muted">' + esc(x.url) + '</div></td><td>' + stPill(x.status, x.changed) + '</td><td class="small hide-m">' + ago(x.updated) + '<div class="muted">' + esc(x.updated_by) + '</div></td><td class="row"><a class="btn sm primary" href="builder.php#' + esc(x.slug) + '">Open builder</a>' +
      (r.can_publish ? '<button class="btn sm" data-pp="' + esc(x.slug) + '">Publish</button>' + (x.status === 'published' ? '<button class="btn sm danger" data-pu="' + esc(x.slug) + '">Unpublish</button>' : '') : '') + (x.status === 'published' ? '<a class="btn sm" target="_blank" rel="noopener" href="' + site(x.url) + '">View</a>' : '') + '<button class="btn sm" data-pv="' + x.id + '">Versions</button></td></tr><tr hidden id="pvr' + x.id + '"><td colspan="4"><div id="pvh' + x.id + '"></div></td></tr>').join('') + '</table></div>' : '<div class="empty">No builder pages yet.</div>');
    $('#pl').querySelectorAll('[data-pp]').forEach(b => b.onclick = () => { if (confirm('Publish the last saved draft to staging /lp/' + b.dataset.pp + '.html?')) busy(b, async () => { await api('page-publish', { slug: b.dataset.pp }); toast('Published to staging'); draw(); }); });
    $('#pl').querySelectorAll('[data-pu]').forEach(b => b.onclick = () => { if (confirm('Remove this page from staging? The draft stays.')) busy(b, async () => { await api('page-unpublish', { slug: b.dataset.pu }); toast('Unpublished'); draw(); }); });
    $('#pl').querySelectorAll('[data-pv]').forEach(b => b.onclick = () => { const row = $('#pvr' + b.dataset.pv); row.hidden = !row.hidden; if (!row.hidden) versions($('#pvh' + b.dataset.pv), +b.dataset.pv, draw); }); };
  const f = $('#pn'); if (f) f.addEventListener('submit', ev => { ev.preventDefault(); busy($('button[type=submit]', f), async () => { formErr(f, ''); try { const x = await api('page-new', { slug: f.slug.value.trim(), title: f.title.value, kind: f.kind.value }); location.href = 'builder.php#' + x.item.slug; } catch (e) { formErr(f, e.message); throw e; } }); });
  draw();
};

V.dashboard = async el => {
  el.innerHTML = head('Dashboard', ENVN + ' control center · numbers come from this site\'s files and a read-only snapshot of live data') + '<div class="grid stats" id="stats"><div class="card">Loading…</div></div>' +
    '<div class="grid two" style="margin-top:16px"><div class="card glow" id="health"></div><div class="card" id="tasks"></div></div>' +
    '<div class="grid two" style="margin-top:16px"><div class="card" id="orders"></div><div class="card"><div class="row"><h3>Website Builder</h3><span class="spacer"></span><a class="btn sm" href="../" target="_blank" rel="noopener">Open ' + ENVL + ' site</a></div><p class="sub">Live preview of the staging homepage. <a href="#/builder">Open the Website Builder</a> to create or edit pages.</p><iframe class="frame" src="../" title="' + ENVN + ' homepage preview" loading="lazy"></iframe></div></div>';
  let st; try { st = await api('stats'); } catch (e) { $('#stats').innerHTML = '<div class="card err">' + esc(e.message) + '</div>'; return; }
  const card = (ic, t, v, sub, src, upd) => '<div class="card stat"><div class="ico">' + I(ic) + '</div><div class="sub">' + t + '</div><div class="val">' + (v == null ? '<span class="muted" style="font-size:18px">No data</span>' : fmtN(v)) + '</div><div class="small muted">' + sub + '</div><div class="src">Source: ' + esc(src) + (upd ? ' · ' + fmtT(upd) : '') + '</div></div>';
  const o = st.orders, rv = Object.entries(o.verified_revenue || {}).map(([c, a]) => c + ' ' + fmtN(a)).join(' + '), cl = Object.entries(o.claimed || {}).map(([c, a]) => c + ' ' + fmtN(a)).join(' + ');
  const ev = st.visitors.events ? Object.entries(st.visitors.events).map(([k, n]) => fmtN(n) + ' ' + k).join(', ') : '';
  $('#stats').innerHTML = card('blog', 'Blogs', st.blogs.value, esc(st.blogs.sub), st.blogs.source, st.blogs.updated) + card('tools', 'AI Tools', st.tools.value, esc(st.tools.sub), st.tools.source, st.tools.updated) +
    card('box', 'Products', st.products.value, esc(st.products.sub), st.products.source, st.products.updated) +
    card('cart', 'Orders (manual claims)', o.value, o.value == null ? 'No snapshot yet' : Object.entries(o.status).map(([k, n]) => n + ' ' + esc(k)).join(', ') + '<br>Verified revenue: ' + (rv || '0') + (cl ? '<br>Claimed, unverified: ' + esc(cl) : ''), o.source, o.updated) +
    card('eye', esc(st.visitors.label), st.visitors.value, ev ? 'Other events (7 days): ' + esc(ev) : 'No events', st.visitors.source, st.visitors.updated) +
    card('heart', 'Website Health', st.health ? st.health.passed : null, st.health ? 'of ' + st.health.total + ' checks passed · ' + ago(st.health.ts) : 'No check run yet', 'On-demand server-side checks', st.health && st.health.ts);
  renderHealth(); renderTasks($('#tasks'), true); renderOrders(o);
};
function renderOrders(o) { const e = $('#orders'); e.innerHTML = '<h3>Recent order claims</h3><p class="sub">Customer-submitted UPI/PayPal claims from the live site (read-only snapshot). "pending" means not yet verified by you.</p>' +
  (o.recent && o.recent.length ? '<div class="tablewrap"><table><tr><th>Product</th><th>Method</th><th>Amount</th><th>Status</th><th>Date</th></tr>' + o.recent.map(r => '<tr><td>' + esc(r.product) + '</td><td>' + esc(r.method.toUpperCase()) + '</td><td>' + esc(r.currency) + ' ' + fmtN(r.amount) + '</td><td><span class="pill ' + (r.status === 'pending' ? 'warn' : '') + '">' + esc(r.status) + '</span></td><td>' + esc(String(r.created || '').slice(0, 16).replace('T', ' ')) + '</td></tr>').join('') + '</table></div>' : '<div class="empty">No data</div>'); }
async function renderHealth() {
  const e = $('#health'); if (!e) return; let h; try { h = (await api('health')).last; } catch (x) { e.innerHTML = '<div class="err">' + esc(x.message) + '</div>'; return; }
  e.innerHTML = '<div class="row"><h3>Website Health</h3><span class="spacer"></span>' + (can('health.run') ? '<button class="btn sm primary" id="runh">Run check now</button>' : '') + '</div><p class="sub">Last run: ' + (h ? fmtT(h.ts) + ' (' + ago(h.ts) + ') · ' + h.passed + '/' + h.total + ' passed · ' + (h.ms / 1000).toFixed(1) + ' s' : 'never') + '</p>' +
    (h ? '<div class="bar"><i style="width:' + Math.round(100 * h.passed / Math.max(1, h.total)) + '%"></i></div><div class="tablewrap"><table><tr><th>Check</th><th>Result</th><th>Detail</th></tr>' + h.results.map(r => '<tr><td>' + esc(r.name) + '<div class="small muted">' + esc(r.url) + '</div></td><td><span class="pill ' + (r.ok ? 'ok' : 'bad') + '">' + (r.ok ? 'OK' : 'Fail') + (r.code ? ' ' + r.code : '') + '</span></td><td class="small">' + esc(r.note) + (r.ms != null ? ' ' + r.ms + ' ms' : '') + '</td></tr>').join('') + '</table></div>' : '<div class="empty">No data. Run a check to record the first result.</div>');
  const b = $('#runh'); if (b) b.onclick = async () => { b.disabled = true; b.textContent = 'Running…'; try { await api('health', {}); toast('Health check finished'); renderHealth(); } catch (x) { toast(x.message, 1); b.disabled = false; b.textContent = 'Run check now'; } };
}
async function renderTasks(e, compact) {
  let r; try { r = await api('tasks'); } catch (x) { e.innerHTML = '<div class="err">' + esc(x.message) + '</div>'; return; }
  const today = new Date(); today.setHours(0, 0, 0, 0); const list = compact ? r.tasks.filter(t => t.created * 1000 >= today.getTime() || t.status === 'queued').slice(0, 6) : r.tasks;
  e.innerHTML = '<div class="row"><h3>' + (compact ? "Today's AI Tasks" : 'Task queue') + '</h3><span class="spacer"></span><span class="pill warn">Queued — worker not active yet</span></div><p class="sub">Tasks are saved now. Nothing runs them until the AI worker ships (phase 5).</p>' +
    (list.length ? '<div class="tablewrap"><table><tr><th>Task</th><th>Status</th><th>Added</th><th></th></tr>' + list.map(t => '<tr><td>' + esc(t.title) + (t.detail ? '<div class="small muted">' + esc(t.detail) + '</div>' : '') + '</td><td><span class="pill">' + esc(t.status) + '</span></td><td class="small">' + fmtT(t.created) + '<div class="muted">' + esc(t.by_email || '') + '</div></td><td>' + (t.status === 'queued' ? '<button class="btn sm" data-cancel="' + t.id + '">Cancel</button>' : '') + '</td></tr>').join('') + '</table></div>' : '<div class="empty">No tasks yet.</div>') +
    '<form id="f-task" style="margin-top:12px"><label for="tt">Add task</label><div class="row"><input id="tt" name="title" maxlength="160" placeholder="e.g. Draft a blog post about AI agents" required style="flex:1;min-width:180px"><button class="btn primary" type="submit">Add task</button></div><div class="err"></div></form>';
  const f = $('#f-task', e); f.addEventListener('submit', async ev => { ev.preventDefault(); try { await api('tasks', { title: f.title.value }); toast('Task queued'); renderTasks(e, compact); } catch (x) { formErr(f, x.message); } });
  e.querySelectorAll('[data-cancel]').forEach(b => b.onclick = async () => { try { await api('task-cancel', { id: +b.dataset.cancel }); renderTasks(e, compact); } catch (x) { toast(x.message, 1); } });
}
V.orders = async el => { el.innerHTML = head('Orders', 'Manual UPI/PayPal claims · read-only snapshot of the live order store') + '<div class="card" id="orders"></div><p class="muted small">Verifying or fulfilling orders from here is not built yet. Use the existing live order page for that.</p>'; try { renderOrders((await api('stats')).orders); } catch (e) { $('#orders').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; } };
V.assistant = async el => { el.innerHTML = coming('AI Assistant', 5, 'Chat with an assistant that drafts posts and runs site tasks. Until then you can queue tasks below; they are stored but not executed.') + '<div class="card" id="tasks" style="margin-top:16px"></div>'; renderTasks($('#tasks'), false); };
V.products = el => { el.innerHTML = coming('Products', 'later', 'Edit digital products and prices.'); };
V.seo = el => { el.innerHTML = coming('SEO Center', 5, 'Sitemaps, indexing and on-page checks. Sitemap URL counts already appear in Website Health on the dashboard.'); };
V.settings = el => { el.innerHTML = coming('Website Settings', 'later', 'Site name, navigation, analytics and integrations.'); };
V.reports = el => { el.innerHTML = coming('Reports', 5, 'Traffic and revenue reports. First-party pageview tracking is not recording yet, so there is nothing honest to chart today.'); };
V.backup = async el => {
  el.innerHTML = head('Backup & Restore', 'Existing server backups (read-only) and staging snapshots') + '<div class="card" id="bk">Loading…</div><p class="muted small">Restore is not available from the admin center in this phase. Snapshots copy the staging site only; live is never touched.</p>';
  const draw = async () => { let r; try { r = await api('backups'); } catch (e) { $('#bk').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; return; }
    $('#bk').innerHTML = '<div class="row"><h3>Backups</h3><span class="spacer"></span>' + (r.can_create ? '<button class="btn primary sm" id="snap">Create staging snapshot</button>' : '') + '</div>' +
      (r.items.length ? '<div class="tablewrap"><table><tr><th>Name</th><th>Type</th><th>Size</th><th>Date</th></tr>' + r.items.map(b => '<tr><td>' + esc(b.name) + (b.sha256 ? '<div class="small muted">sha256 ' + esc(b.sha256.slice(0, 16)) + '… ' + (b.verified ? '· verified' : '· not verified') + '</div>' : '') + '<div class="small muted">' + esc(b.location) + '</div></td><td>' + esc(b.kind) + (b.files ? '<div class="small muted">' + fmtN(b.files) + ' files</div>' : '') + '</td><td>' + fmtB(b.bytes) + '</td><td class="small">' + fmtT(b.mtime) + '</td></tr>').join('') + '</table></div>' : '<div class="empty">No backups found.</div>');
    const s = $('#snap'); if (s) s.onclick = async () => { if (!confirm('Create a zip snapshot of the staging site now? This can take a minute.')) return; s.disabled = true; s.textContent = 'Creating…'; try { const x = await api('snapshot', {}); toast('Snapshot created: ' + x.files + ' files'); draw(); } catch (e) { toast(e.message, 1); s.disabled = false; s.textContent = 'Create staging snapshot'; } }; };
  draw();
};
V.team = async el => {
  if (!can('team.view')) { el.innerHTML = head('Team & Access', '') + '<div class="card">Your role (' + esc(S.user.role) + ') cannot view the team. <a href="#/security">Manage your own security</a>.</div>'; return; }
  el.innerHTML = head('Team & Access', 'Users, roles, sessions, sign-in history and audit log') + '<div class="card" id="tm">Loading…</div><div class="card" id="ss" style="margin-top:16px"></div><div class="card" id="lh" style="margin-top:16px"></div>' + (can('audit.view') ? '<div class="card" id="au" style="margin-top:16px"></div>' : '');
  const mg = can('team.manage');
  const drawTeam = async () => { const r = await api('team');
    $('#tm').innerHTML = '<h3>Users</h3><div class="tablewrap"><table><tr><th>User</th><th>Role</th><th>2FA</th><th>Status</th>' + (mg ? '<th></th>' : '') + '</tr>' + r.users.map(u => { const me = u.id === S.user.id; const locked = u.locked_until > Date.now() / 1000;
      return '<tr><td>' + esc(u.name || '—') + '<div class="small muted">' + esc(u.email) + '</div></td><td>' + (mg && !me ? '<select data-role="' + u.id + '" aria-label="Role">' + ['owner', 'admin', 'editor'].map(x => '<option ' + (x === u.role ? 'selected' : '') + '>' + x + '</option>').join('') + '</select>' : esc(u.role)) + '</td><td>' + (u.totp_enabled ? '<span class="pill ok">on</span>' : '<span class="pill warn">not set</span>') + '</td><td>' + (u.disabled ? '<span class="pill bad">disabled</span>' : locked ? '<span class="pill warn">locked</span>' : '<span class="pill ok">active</span>') + '</td>' +
        (mg ? '<td class="row">' + (me ? '<span class="small muted">you</span>' : '<button class="btn sm" data-dis="' + u.id + '" data-v="' + (u.disabled ? 0 : 1) + '">' + (u.disabled ? 'Enable' : 'Disable') + '</button>' + (locked ? '<button class="btn sm" data-unl="' + u.id + '">Unlock</button>' : '')) + '</td>' : '') + '</tr>'; }).join('') + '</table></div>' +
      (mg ? '<form id="f-inv" style="margin-top:14px"><h3>Invite someone</h3><p class="sub">Creates a one-time link valid for 48 hours. Send it yourself; nothing is emailed. Owner role is limited to the allowlist: ' + esc((r.owner_allowlist || []).join(', ')) + '.</p><div class="row"><input name="email" type="email" placeholder="name@example.com" required style="flex:2;min-width:180px"><select name="role" style="flex:1;min-width:110px"><option>editor</option><option>admin</option><option>owner</option></select><button class="btn primary" type="submit">Create invite link</button></div><div class="err"></div><div id="invlink"></div></form>' : '');
    $('#tm').querySelectorAll('[data-role]').forEach(s => s.onchange = async () => { try { await api('set-role', { id: +s.dataset.role, role: s.value }); toast('Role updated'); } catch (e) { toast(e.message, 1); } drawTeam(); });
    $('#tm').querySelectorAll('[data-dis]').forEach(b => b.onclick = async () => { try { await api('set-disabled', { id: +b.dataset.dis, disabled: b.dataset.v === '1' }); } catch (e) { toast(e.message, 1); } drawTeam(); });
    $('#tm').querySelectorAll('[data-unl]').forEach(b => b.onclick = async () => { try { await api('unlock', { id: +b.dataset.unl }); } catch (e) { toast(e.message, 1); } drawTeam(); });
    const f = $('#f-inv'); if (f) f.addEventListener('submit', async ev => { ev.preventDefault(); try { const x = await api('invite', { email: f.email.value, role: f.role.value }); const url = location.origin + location.pathname.replace(/[^/]*$/, '') + x.link_path; $('#invlink').innerHTML = '<label>One-time link (shown once)</label><div class="codebox small">' + esc(url) + '</div>'; } catch (e) { formErr(f, e.message); } }); };
  try { await drawTeam(); drawSessions($('#ss'), mg); drawHistory($('#lh'), true); if (can('audit.view')) drawAudit($('#au')); } catch (e) { $('#tm').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; }
};
async function drawSessions(e, all) { const r = await api('sessions', null, all ? '&all=1' : '');
  e.innerHTML = '<div class="row"><h3>Active sessions</h3><span class="spacer"></span><button class="btn sm" id="rvo">Sign out my other sessions</button></div><div class="tablewrap"><table><tr><th>User</th><th>Device</th><th>IP</th><th>Last active</th><th></th></tr>' + r.sessions.map(s => '<tr><td>' + esc(s.email) + '<div class="small muted">' + esc(s.method) + (s.mfa ? '' : ' · 2FA pending') + '</div></td><td class="small">' + esc(s.ua.slice(0, 90)) + '</td><td class="small">' + esc(s.ip) + '</td><td class="small">' + ago(s.last_seen) + '</td><td>' + (s.current ? '<span class="pill ok">this device</span>' : '<button class="btn sm danger" data-rv="' + esc(s.ref) + '">Revoke</button>') + '</td></tr>').join('') + '</table></div>';
  e.querySelectorAll('[data-rv]').forEach(b => b.onclick = async () => { try { await api('revoke-session', { ref: b.dataset.rv }); toast('Session revoked'); } catch (x) { toast(x.message, 1); } drawSessions(e, all); });
  $('#rvo', e).onclick = async () => { try { await api('revoke-others', {}); toast('Other sessions signed out'); } catch (x) { toast(x.message, 1); } drawSessions(e, all); }; }
async function drawHistory(e, all) { const r = await api('history', null, all && can('team.view') ? '&all=1' : '');
  e.innerHTML = '<h3>Sign-in history</h3><div class="tablewrap"><table><tr><th>Time</th><th>Email</th><th>Method</th><th>Result</th><th>IP / device</th></tr>' + r.items.map(h => '<tr><td class="small">' + fmtT(h.ts) + '</td><td class="small">' + esc(h.email) + '</td><td class="small">' + esc(h.method) + '</td><td><span class="pill ' + (/ok$/.test(h.result) ? 'ok' : 'bad') + '">' + esc(h.result) + '</span></td><td class="small">' + esc(h.ip) + '<div class="muted">' + esc(h.ua.slice(0, 70)) + '</div></td></tr>').join('') + '</table></div>' + (r.items.length ? '' : '<div class="empty">No data</div>'); }
async function drawAudit(e) { const r = await api('audit');
  e.innerHTML = '<h3>Audit log</h3><div class="tablewrap"><table><tr><th>Time</th><th>Who</th><th>Action</th><th>Detail</th><th>IP</th></tr>' + r.items.map(a => '<tr><td class="small">' + fmtT(a.ts) + '</td><td class="small">' + esc(a.email || '—') + '</td><td class="small">' + esc(a.action) + '</td><td class="small">' + esc(a.detail) + '</td><td class="small">' + esc(a.ip) + '</td></tr>').join('') + '</table></div>'; }
V.security = async el => {
  el.innerHTML = head('Security', esc(S.user.email)) + '<div class="grid two"><div class="card"><h3>Two-factor authentication</h3><p class="sub">Status: <span class="pill ok">enabled</span> · recovery codes left: <b id="rc">…</b></p><form id="f-rc"><label for="rcc">Current 6-digit code</label><div class="row"><input id="rcc" name="code" inputmode="numeric" required style="flex:1;min-width:120px"><button class="btn" type="submit">New recovery codes</button></div><div class="err"></div></form></div>' +
    '<div class="card"><h3>Change password</h3><form id="f-pw"><label for="cp">Current password</label><input id="cp" name="current" type="password" autocomplete="current-password" required><label for="np">New password (12+ characters)</label><input id="np" name="password" type="password" autocomplete="new-password" required><div class="err"></div><button class="btn primary" type="submit">Change password</button></form></div></div>' +
    '<div class="card" id="ss" style="margin-top:16px"></div><div class="card" id="lh" style="margin-top:16px"></div>';
  api('recovery-count', {}).then(r => $('#rc').textContent = r.remaining).catch(() => {});
  bindForm('#f-rc', async fd => { const r = await api('recovery-regen', { code: fd.get('code') }); showCodes(r.recovery_codes, () => boot()); });
  bindForm('#f-pw', async (fd, f) => { await api('change-password', { current: fd.get('current'), password: fd.get('password') }); f.reset(); toast('Password changed; other sessions signed out'); });
  drawSessions($('#ss'), false); drawHistory($('#lh'), false);
};
async function route() {
  const h = location.hash.replace(/^#\/?/, '').split('/'); const id = V[h[0]] ? h[0] : 'dashboard'; const el = $('#view'); if (!el) return;
  document.querySelectorAll('[data-nav]').forEach(a => a.classList.toggle('on', a.dataset.nav === id)); window.scrollTo(0, 0);
  try { await V[id](el); } catch (e) { el.innerHTML = '<div class="card err">' + esc(e.message) + '</div>'; }
}
document.addEventListener('click', async e => { const b = e.target.closest('[data-act=logout]'); if (!b) return; e.preventDefault(); try { await api('logout', {}); } catch (x) {} S = { csrf: '', user: null, perms: [] }; location.hash = '#/'; boot(); });
window.addEventListener('hashchange', () => { const h = location.hash; if (S.user && S.perms.length) route(); else if (/^#\/(setup|invite|forgot|reset\/)/.test(h) || h === '#/' || h === '') boot(); });
async function boot() {
  let st; try { st = await api('status'); } catch (e) { app.innerHTML = '<div class="boot err">' + esc(e.message) + '</div>'; return; }
  S.csrf = st.csrf || ''; S.user = st.user || null; S.perms = st.perms || [];
  const inv = location.hash.match(/^#\/invite\/([\w-]{20,})$/);
  const rst = location.hash.match(/^#\/reset\/([\w-]{40,60})$/);
  if (!S.user) { if (inv) return showInvite(inv[1]); if (rst) return showReset(rst[1]); if (location.hash === '#/forgot') return showForgot(); if (location.hash === '#/setup' && st.setup_open) return showSetup(); return showLogin(st); }
  if (st.need === 'enroll') return showEnroll(); if (st.need === 'totp') return showTotp();
  shell(); route();
}
boot();
})();
