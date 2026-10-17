/* AIUseFlow EEA cookie banner + Google Consent Mode v2 updates. Free, self-hosted, no third-party CMP.
   Shown only to EEA/UK/CH visitors: /api/geo.php (server/CDN country header) first, browser timezone (Europe/*) as fallback.
   Choice is stored in localStorage + a first-party cookie (aiuf_consent=granted|denied, 180 days). The default
   (denied for EEA) and the early re-apply of a stored choice run inline in <head> (hostinger/ga_tag.py CONSENT_SNIPPET). */
(function () {
  'use strict';
  var KEY = 'aiuf_consent', MAX_AGE = 15552000, d = document, w = window;
  var NON_EEA_EU_TZ = /^Europe\/(Moscow|Minsk|Kyiv|Kiev|Simferopol|Istanbul|Volgograd|Samara|Ulyanovsk|Astrakhan|Saratov|Kirov|Kaliningrad|Chisinau|Tiraspol|Belgrade|Sarajevo|Skopje|Podgorica|Tirane|Uzhgorod|Zaporozhye)$/;
  var EEA_TZ_EXTRA = /^(Atlantic\/(Reykjavik|Canary|Madeira|Azores)|Arctic\/Longyearbyen)$/;
  w.dataLayer = w.dataLayer || [];
  if (typeof w.gtag !== 'function') w.gtag = function () { w.dataLayer.push(arguments); };

  function get() {
    var v = null;
    try { v = localStorage.getItem(KEY); } catch (e) {}
    if (v !== 'granted' && v !== 'denied') { var m = d.cookie.match(/(?:^|;\s*)aiuf_consent=(granted|denied)/); v = m ? m[1] : null; }
    return v;
  }
  function store(v) {
    try { localStorage.setItem(KEY, v); localStorage.setItem(KEY + '_ts', new Date().toISOString()); } catch (e) {}
    d.cookie = KEY + '=' + v + '; Max-Age=' + MAX_AGE + '; Path=/; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '');
  }
  function apply(v) {
    w.gtag('consent', 'update', { ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v });
    try { d.dispatchEvent(new CustomEvent('aiuf:consent', { detail: { choice: v } })); } catch (e) {}
  }
  function tzEEA() {
    try { var tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; return (/^Europe\//.test(tz) && !NON_EEA_EU_TZ.test(tz)) || EEA_TZ_EXTRA.test(tz); } catch (e) { return false; }
  }
  function detect(cb) {
    var q = (location.search.match(/[?&]cc=([A-Za-z]{2})(?:&|$)/) || [])[1];
    var url = '/api/geo.php' + (q ? '?cc=' + q.toUpperCase() : ''), done = false;
    function fin(eea, src) { if (done) return; done = true; cb(eea, src); }
    var t = setTimeout(function () { fin(tzEEA(), 'timezone (geo timeout)'); }, 2500);
    try {
      fetch(url, { credentials: 'same-origin', cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        clearTimeout(t);
        if (j && typeof j.eea === 'boolean') fin(j.eea, j.src + ':' + j.cc); else fin(tzEEA(), 'timezone');
      }).catch(function () { clearTimeout(t); fin(tzEEA(), 'timezone (geo error)'); });
    } catch (e) { clearTimeout(t); fin(tzEEA(), 'timezone'); }
  }

  var CSS = '.aiuf-cc{position:fixed;left:0;right:0;bottom:0;z-index:60;display:flex;justify-content:center;padding:0 16px calc(16px + env(safe-area-inset-bottom));pointer-events:none;font-family:var(--font,system-ui,sans-serif)}' +
    '.aiuf-cc[hidden]{display:none}' +
    '.aiuf-cc-in{pointer-events:auto;width:min(760px,100%);display:flex;align-items:center;gap:var(--s5,24px);padding:var(--s4,16px) var(--s5,24px);background:var(--card,#171a21);color:var(--tx,#e6e8ee);border:1px solid var(--bd2,#313744);border-radius:var(--r-lg,16px);box-shadow:var(--sh2,0 18px 40px #0006);animation:aiuf-cc-in .22s ease-out}' +
    '.aiuf-cc-in:before{content:"";flex:none;align-self:flex-start;margin-top:4px;width:10px;height:10px;border-radius:50%;background:var(--ac,#7b6cff);box-shadow:0 0 0 4px var(--ac-soft,#7b6cff1f)}' +
    '.aiuf-cc-tx{flex:1;min-width:0}.aiuf-cc h2{margin:0 0 4px;font-size:var(--fs-md,17px);font-weight:700;letter-spacing:-.015em;line-height:1.3;color:var(--tx,#e6e8ee)}' +
    '.aiuf-cc p{margin:0;font-size:var(--fs-sm,13.5px);line-height:1.55;color:var(--tx2,#a4aaba)}.aiuf-cc p a{color:var(--link,#a99fff)}' +
    '.aiuf-cc-st{display:block;margin-top:4px;font-size:var(--fs-xs,12px);color:var(--tx3,#7d8496)}' +
    '.aiuf-cc-act{display:flex;gap:var(--s2,8px);flex:none}' +
    '.aiuf-cc-act button{min-width:112px;min-height:44px;padding:10px 18px;border-radius:var(--r,12px);border:1px solid var(--bd2,#313744);background:var(--card2,#1c2029);color:var(--tx,#e6e8ee);font:inherit;font-size:var(--fs-sm,13.5px);font-weight:650;letter-spacing:-.005em;cursor:pointer;transition:background .15s,border-color .15s}' +
    '.aiuf-cc-act button:hover{border-color:var(--ac,#7b6cff);background:var(--ac-soft,#7b6cff1f)}' +
    '.aiuf-cc-act button:focus-visible,.aiuf-cc p a:focus-visible{outline:0;box-shadow:var(--ring,0 0 0 3px #7b6cff59)}' +
    '.aiuf-cc-act button[aria-pressed=true]{border-color:var(--ac,#7b6cff)}' +
    '@keyframes aiuf-cc-in{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}' +
    '@media (prefers-reduced-motion:reduce){.aiuf-cc-in{animation:none}}' +
    '@media (max-width:640px){.aiuf-cc{padding:0 10px calc(10px + env(safe-area-inset-bottom))}.aiuf-cc-in{flex-direction:column;align-items:stretch;gap:var(--s3,12px);padding:var(--s4,16px)}.aiuf-cc-in:before{display:none}.aiuf-cc-act button{flex:1;min-width:0}}' +
    '@media print{.aiuf-cc{display:none}}';

  var el = null, lastFocus = null;
  function build() {
    if (el) return el;
    var s = d.createElement('style'); s.id = 'aiuf-cc-css'; s.textContent = CSS; d.head.appendChild(s);
    el = d.createElement('section');
    el.id = 'aiuf-cc'; el.className = 'aiuf-cc'; el.hidden = true;
    el.setAttribute('role', 'region'); el.setAttribute('aria-labelledby', 'aiuf-cc-t'); el.setAttribute('aria-describedby', 'aiuf-cc-d');
    el.innerHTML = '<div class="aiuf-cc-in"><div class="aiuf-cc-tx"><h2 id="aiuf-cc-t">Cookies on AIUseFlow</h2>' +
      '<p id="aiuf-cc-d">We\u2019d like to use cookies for analytics (Google Analytics) and ads (Google AdSense) to understand traffic and keep the site free. ' +
      'They stay off unless you accept. You can change your mind any time via \u201cCookie settings\u201d in the footer. <a href="/privacy">Privacy Policy</a>' +
      '<span class="aiuf-cc-st" id="aiuf-cc-st" hidden></span></p></div>' +
      '<div class="aiuf-cc-act"><button type="button" data-cc="denied">Decline</button><button type="button" data-cc="granted">Accept</button></div></div>';
    el.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('button[data-cc]'); if (!b) return;
      var v = b.getAttribute('data-cc'); store(v); apply(v); hide(); addManage();
    });
    el.addEventListener('keydown', function (e) { if (e.key === 'Escape' && get()) hide(); }); // Esc closes only a reopened banner (choice already stored)
    d.body.appendChild(el);
    return el;
  }
  function show(reopen) {
    build();
    var cur = get(), st = el.querySelector('#aiuf-cc-st');
    st.hidden = !cur; if (cur) st.textContent = 'Current choice: ' + (cur === 'granted' ? 'accepted' : 'declined') + '.';
    [].forEach.call(el.querySelectorAll('button[data-cc]'), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-cc') === cur)); });
    el.hidden = false;
    if (reopen) { lastFocus = d.activeElement; el.querySelector('button[data-cc]').focus(); }
  }
  function hide() {
    if (!el) return; el.hidden = true;
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus(); } catch (e) {} } lastFocus = null;
  }
  function addManage() {
    if (d.querySelector('[data-cc-manage]')) return;
    var host = d.querySelector('footer .ft-bot') || d.querySelector('footer'); if (!host) return;
    var a = d.createElement('a'); a.href = '#cookie-settings'; a.setAttribute('data-cc-manage', ''); a.textContent = 'Cookie settings';
    host.appendChild(a);
  }
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-cc-manage],a[href="#cookie-settings"]'); if (!a) return;
    e.preventDefault(); show(true);
  });

  w.aiufConsent = { get: get, open: function () { show(true); }, set: function (v) { if (v === 'granted' || v === 'denied') { store(v); apply(v); hide(); addManage(); } } };

  function init() {
    if (location.hash === '#cookie-settings') { addManage(); show(true); return; }
    if (get()) { addManage(); return; } // stored choice: already re-applied in <head>, never show again
    detect(function (eea, src) {
      w.aiufConsentGeo = { eea: eea, src: src };
      if (eea) { addManage(); show(false); }
    });
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
