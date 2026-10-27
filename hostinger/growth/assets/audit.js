/* Free one-page SEO & speed checker UI. All site data is inserted with textContent (never innerHTML). */
(function () {
  'use strict';
  var T0 = Date.now(), API = '/api/audit.php';
  var $ = function (id) { return document.getElementById(id); };
  var f = $('ga-form'); if (!f) return;
  var msg = $('ga-msg'), btn = $('ga-go'), out = $('ga-out'), steps = $('ga-steps'), rem = $('ga-rem');
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = String(txt); return e; }
  function band(s) { return s == null ? 'na' : s >= 90 ? 'good' : s >= 50 ? 'ok' : 'bad'; }
  function say(t, kind) { msg.textContent = t || ''; msg.className = 'gp-msg' + (kind ? ' ' + kind : ''); }
  function post(body) {
    body.hp = (f.elements.website2 || {}).value || ''; body.t = Date.now() - T0;
    return fetch(API, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return { message: 'The server returned an unexpected answer.' }; }).then(function (j) { j._s = r.status; return j; }); });
  }
  function meta() {
    fetch(API + '?meta=1', { credentials: 'same-origin' }).then(function (r) { return r.json(); }).then(function (m) {
      if (!m.ok) return; window.__gaMeta = m;
      rem.textContent = m.enabled ? (m.remaining + ' of ' + m.limit + ' free checks left today (resets midnight IST).') : 'The checker is paused for maintenance.';
      var p = $('ga-psi-note'); if (p) p.textContent = m.psi_enabled ? 'Google PageSpeed Insights lab data is available as an optional extra after the check.' : 'Speed lab data not available (PageSpeed API not configured). We only show what we measured.';
    }).catch(function () {});
  }
  var STEP_MS = [0, 900, 2200, 3600];
  function progress(on) {
    var li = steps.querySelectorAll('li'); steps.classList.toggle('gp-hidden', !on);
    li.forEach(function (x) { x.className = ''; });
    if (!on) { clearTimeout(progress.t); return; }
    var i = 0; (function next() { if (i > 0) li[i - 1].className = 'done'; if (i < li.length) { li[i].className = 'on'; i++; progress.t = setTimeout(next, STEP_MS[i] - STEP_MS[i - 1] || 1400); } })();
  }
  function render(r, id) {
    out.textContent = '';
    var h = el('h2', null, 'Results for '); h.appendChild(el('span', null, r.domain)); h.tabIndex = -1; out.appendChild(h);
    out.appendChild(el('p', 'gp-small', 'Page checked: ' + r.final_url + ' · ' + new Date(r.created_at).toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' }) + ' IST · HTTP ' + r.fetch.status + ' · first byte ' + r.fetch.ttfb_ms + ' ms (from our server)'));
    var hero = el('div', 'gp-hero'), ring = el('div', 'gp-ring gp-' + band(r.score)); ring.style.setProperty('--v', r.score || 0);
    ring.setAttribute('role', 'img'); ring.setAttribute('aria-label', 'Overall score ' + (r.score == null ? 'not available' : r.score + ' out of 100'));
    ring.appendChild(el('b', null, r.score == null ? 'n/a' : r.score)); ring.appendChild(el('small', null, '/100')); hero.appendChild(ring);
    var ul = el('ul', 'gp-cats');
    Object.keys(r.categories).forEach(function (k) { var c = r.categories[k], li = el('li', 'gp-cat gp-' + band(c.score));
      li.appendChild(el('span', 'gp-cat-n', c.score == null ? 'n/a' : c.score)); li.appendChild(el('span', 'gp-cat-l', c.label));
      li.appendChild(el('span', 'gp-cat-c', c.pass + ' passed · ' + c.warn + ' to improve · ' + c.fail + ' failed')); ul.appendChild(li); });
    hero.appendChild(ul); out.appendChild(hero);
    var link = location.origin + '/report/' + id, sh = el('div', 'gp-share');
    var a = el('a', 'gp-btn', 'Open shareable report'); a.href = '/report/' + id; sh.appendChild(a);
    var cp = el('button', 'gp-btn gp-ghost', 'Copy report link'); cp.type = 'button'; var st = el('span', null, ''); st.setAttribute('role', 'status');
    cp.onclick = function () { (navigator.clipboard ? navigator.clipboard.writeText(link) : Promise.reject()).then(function () { st.textContent = 'Link copied.'; }, function () { st.textContent = link; }); };
    sh.appendChild(cp); sh.appendChild(st); out.appendChild(sh);
    out.appendChild(el('p', 'gp-small', 'The report link is unlisted (noindex) and expires automatically. Anyone you send it to can see it.'));
    var m = window.__gaMeta;
    if (m && m.psi_enabled && !r.psi) { var pb = el('button', 'gp-btn gp-ghost', 'Add Google PageSpeed lab data (uses 1 check)'); pb.type = 'button'; var pm = el('p', 'gp-msg');
      pb.onclick = function () { pb.disabled = true; pm.textContent = 'Asking Google PageSpeed Insights… this can take 20–40 seconds.';
        post({ action: 'psi', id: id }).then(function (j) { pb.disabled = false; if (!j.ok) { pm.textContent = j.message || 'PageSpeed Insights failed.'; return; } r.psi = j.psi; render(r, id); }); };
      out.appendChild(pb); out.appendChild(pm); }
    if (r.psi) { out.appendChild(el('h3', null, 'Google PageSpeed Insights lab data (mobile)')); var pl = el('ul', 'gp-psi');
      [['performance', 'Performance'], ['accessibility', 'Accessibility'], ['best_practices', 'Best practices'], ['seo', 'SEO']].forEach(function (p) { var li = el('li'); li.appendChild(el('b', null, r.psi.scores[p[0]] == null ? 'n/a' : r.psi.scores[p[0]])); li.appendChild(document.createTextNode(' ' + p[1])); pl.appendChild(li); });
      out.appendChild(pl); out.appendChild(el('p', 'gp-small', 'LCP ' + (r.psi.lab.lcp || 'n/a') + ' · CLS ' + (r.psi.lab.cls || 'n/a') + ' · TBT ' + (r.psi.lab.tbt || 'n/a') + ' — from Google PageSpeed Insights (Lighthouse ' + r.psi.lighthouse_version + '), separate from our score.')); }
    out.appendChild(el('h3', null, 'Checks (most important first)'));
    var ord = { fail: 0, warn: 1, pass: 2, info: 3 }, lab = { fail: 'Failed', warn: 'Improve', pass: 'Passed', info: 'Info' };
    r.checks.slice().sort(function (a, b) { return ord[a.status] - ord[b.status] || b.weight - a.weight; }).forEach(function (c) {
      var d = el('details', 'gp-chk gp-s-' + c.status); if (c.status === 'fail') d.open = true;
      var s = el('summary'); s.appendChild(el('span', 'gp-badge', lab[c.status])); s.appendChild(document.createTextNode(' ' + c.label + ' ')); s.appendChild(el('span', 'gp-catname', (r.categories[c.category] || {}).label || '')); d.appendChild(s);
      var p = el('p'); p.appendChild(el('b', null, 'Found: ')); p.appendChild(document.createTextNode(c.found)); d.appendChild(p);
      if (c.why) { p = el('p'); p.appendChild(el('b', null, 'Why it matters: ')); p.appendChild(document.createTextNode(c.why)); d.appendChild(p); }
      if (c.status !== 'pass' && c.fix) { p = el('p'); p.appendChild(el('b', null, 'How to fix: ')); p.appendChild(document.createTextNode(c.fix)); d.appendChild(p); }
      if (c.learn) { p = el('p'); var l = el('a', null, 'Learn more'); l.href = c.learn; l.target = '_blank'; l.rel = 'noopener nofollow'; p.appendChild(l); d.appendChild(p); }
      out.appendChild(d); });
    h.focus();
  }
  f.addEventListener('submit', function (e) {
    e.preventDefault(); var u = f.elements.url.value.trim();
    if (!u) { say('Enter a website address, for example example.com', 'err'); f.elements.url.setAttribute('aria-invalid', 'true'); f.elements.url.focus(); return; }
    f.elements.url.removeAttribute('aria-invalid');
    btn.disabled = true; f.setAttribute('aria-busy', 'true'); say('Checking… this usually takes 3–15 seconds.'); progress(true); out.textContent = '';
    post({ url: u }).then(function (j) {
      btn.disabled = false; f.removeAttribute('aria-busy'); progress(false);
      if (!j.ok) { say(j.message || 'The check failed. Nothing was counted.', 'err'); meta(); return; }
      say(j.cached ? 'Showing a check of this page from the last hour (not counted).' : 'Done.', 'okk'); render(j.report, j.id); meta();
    }, function () { btn.disabled = false; f.removeAttribute('aria-busy'); progress(false); say('Network error. Please check your connection and try again.', 'err'); });
  });
  meta();
})();
