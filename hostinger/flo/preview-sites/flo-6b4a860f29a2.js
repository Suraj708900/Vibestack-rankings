/* Flo, the AIUseFlow assistant One shared tag; lazy UI; answers from /api/flo-chat.php (built from the site's own pages; no AI API). */
(function () {
  if (window.__flo) return; window.__flo = 1;
  var API = '/api/flo-chat.php', LOGO = '/favicon.svg';
  var GREET = "Hi, I'm Flo 👋 I can help with AIUseFlow products, new AI tools and the website builder.";
  var CHIPS = ['Our AI products', 'Newest AI tools', "Editor's picks", 'Website builder', 'Talk to a person'];
  var CSS = '#flo-root{all:initial;font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;color:#14151f}' +
  '#flo-root *{box-sizing:border-box;font-family:inherit}' +
  '#flo-root .flo-launch{position:fixed;right:20px;bottom:var(--flo-b,20px);z-index:2147483000;display:flex;align-items:center;gap:8px;height:56px;min-width:56px;padding:0 18px 0 8px;border:0;border-radius:999px;background:#3339f1;color:#fff;font:600 15px/1 Inter,ui-sans-serif,system-ui,sans-serif;cursor:pointer;box-shadow:0 10px 30px rgba(51,57,241,.35),0 2px 6px rgba(20,21,31,.12);transition:transform .2s cubic-bezier(.2,.8,.2,1),bottom .25s}' +
  '#flo-root .flo-launch:hover{transform:translateY(-2px)}#flo-root .flo-launch:focus-visible{outline:3px solid #9598fa;outline-offset:3px}' +
  '#flo-root .flo-launch img{width:40px;height:40px;border-radius:50%;background:#fff;padding:5px}' +
  '#flo-root .flo-launch .flo-lbl{font:600 15px/1 Inter,system-ui,sans-serif;color:#fff;white-space:nowrap}' +
  '#flo-root.flo-open .flo-launch{display:none}' +
  '#flo-root .flo-panel{position:fixed;right:20px;bottom:var(--flo-b,20px);z-index:2147483001;width:380px;max-width:calc(100vw - 40px);height:min(600px,calc(100vh - 40px));display:none;flex-direction:column;background:#fff;border:1px solid #ececf3;border-radius:18px;box-shadow:0 24px 60px rgba(20,21,31,.18),0 4px 14px rgba(20,21,31,.08);overflow:hidden}' +
  '#flo-root.flo-open .flo-panel{display:flex;animation:flo-in .22s cubic-bezier(.2,.8,.2,1)}@keyframes flo-in{from{opacity:0;transform:translateY(12px) scale(.98)}to{opacity:1;transform:none}}' +
  '#flo-root .flo-head{display:flex;align-items:center;gap:10px;padding:14px 14px 14px 16px;background:linear-gradient(135deg,#3339f1,#6d4dff);color:#fff}' +
  '#flo-root .flo-head img{width:38px;height:38px;border-radius:50%;background:#fff;padding:5px;flex:none}' +
  '#flo-root .flo-ttl{flex:1;min-width:0}#flo-root .flo-ttl b{display:block;font:700 16px/1.2 Inter,ui-sans-serif,system-ui,sans-serif;color:#fff}#flo-root .flo-ttl span{display:block;font:500 12px/1.3 Inter,ui-sans-serif,system-ui,sans-serif;color:rgba(255,255,255,.85)}' +
  '#flo-root .flo-x{width:36px;height:36px;border:0;border-radius:10px;background:rgba(255,255,255,.16);color:#fff;font:400 22px/1 Inter,ui-sans-serif,system-ui,sans-serif;cursor:pointer}#flo-root .flo-x:hover,#flo-root .flo-x:focus-visible{background:rgba(255,255,255,.3);outline:none}' +
  '#flo-root .flo-log{position:relative;flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:10px;background:#fafafc;overscroll-behavior:contain}' +
  '#flo-root .flo-m{flex-shrink:0;max-width:86%;padding:10px 13px;border-radius:16px;font:400 14px/1.5 Inter,ui-sans-serif,system-ui,sans-serif;white-space:pre-line;word-wrap:break-word}' +
  '#flo-root .flo-bot{align-self:flex-start;background:#fff;border:1px solid #ececf3;color:#14151f;border-bottom-left-radius:6px}' +
  '#flo-root .flo-me{align-self:flex-end;background:#3339f1;color:#fff;border-bottom-right-radius:6px}' +
  '#flo-root .flo-links{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}#flo-root .flo-links a{display:inline-block;padding:6px 10px;border-radius:999px;background:#eef0ff;color:#2a30d6;font:600 13px/1.2 Inter,ui-sans-serif,system-ui,sans-serif;text-decoration:none}#flo-root .flo-links a.flo-ext{background:#fff;border:1px solid #d9dcff}#flo-root .flo-links a:hover,#flo-root .flo-links a:focus-visible{background:#dfe2ff;outline:none}' +
  '#flo-root .flo-chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 16px 10px;background:#fafafc}#flo-root .flo-chips button{padding:7px 11px;border:1px solid #d9dcff;border-radius:999px;background:#fff;color:#2a30d6;font:600 13px/1.2 Inter,ui-sans-serif,system-ui,sans-serif;cursor:pointer}#flo-root .flo-chips button:hover,#flo-root .flo-chips button:focus-visible{background:#eef0ff;outline:none}' +
  '#flo-root .flo-cards{flex-shrink:0;display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 8px;margin:0 -2px;align-self:stretch;-webkit-overflow-scrolling:touch;scrollbar-width:thin}' +
  '#flo-root .flo-card{flex:0 0 200px;scroll-snap-align:start;display:flex;flex-direction:column;background:#fff;border:1px solid #ececf3;border-radius:14px;overflow:hidden;color:#14151f;text-decoration:none}' +
  '#flo-root .flo-cards.flo-one .flo-card{flex-basis:min(280px,100%)}' +
  '#flo-root .flo-card .flo-ci{width:100%;aspect-ratio:16/9;background:#f1f2f8;display:flex;align-items:center;justify-content:center;overflow:hidden}' +
  '#flo-root .flo-card .flo-ci img{width:100%;height:100%;object-fit:cover;display:block}#flo-root .flo-card .flo-ci.flo-logo img{width:56px;height:56px;object-fit:contain;border-radius:12px}' +
  '#flo-root .flo-card .flo-cb{padding:10px 12px 12px;display:flex;flex-direction:column;gap:4px;flex:1}' +
  '#flo-root .flo-card b{font:700 14px/1.3 Inter,ui-sans-serif,system-ui,sans-serif;color:#14151f}#flo-root .flo-card .flo-cm{font:600 12px/1.3 Inter,ui-sans-serif,system-ui,sans-serif;color:#2a30d6}' +
  '#flo-root .flo-card .flo-cs{font:400 12.5px/1.4 Inter,ui-sans-serif,system-ui,sans-serif;color:#4a5263;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}' +
  '#flo-root .flo-card .flo-cbt{display:flex;gap:6px;margin-top:auto;padding-top:6px}#flo-root .flo-card .flo-cbt a{flex:1;text-align:center;padding:7px 8px;border-radius:10px;background:#3339f1;color:#fff;font:600 12.5px/1.2 Inter,ui-sans-serif,system-ui,sans-serif;text-decoration:none}#flo-root .flo-card .flo-cbt a.flo-sec{background:#eef0ff;color:#2a30d6}' +
  '#flo-root .flo-card .flo-cbt a:focus-visible{outline:3px solid #9598fa;outline-offset:2px}' +
  '#flo-root .flo-sug{flex-shrink:0;display:flex;flex-wrap:wrap;gap:6px;align-self:flex-start;max-width:92%}#flo-root .flo-sug button{padding:7px 11px;border:1px solid #d9dcff;border-radius:999px;background:#fff;color:#2a30d6;font:600 13px/1.25 Inter,ui-sans-serif,system-ui,sans-serif;cursor:pointer;text-align:left}#flo-root .flo-sug button:hover,#flo-root .flo-sug button:focus-visible{background:#eef0ff;outline:none}' +
  '#flo-root .flo-form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid #ececf3;background:#fff}' +
  '#flo-root .flo-in{flex:1;min-width:0;height:44px;padding:0 14px;border:1px solid #d9dbe6;border-radius:12px;background:#fff;color:#14151f;font:400 15px/1 Inter,ui-sans-serif,system-ui,sans-serif}#flo-root .flo-in:focus{outline:none;border-color:#3339f1;box-shadow:0 0 0 3px rgba(51,57,241,.15)}' +
  '#flo-root .flo-send{height:44px;padding:0 16px;border:0;border-radius:12px;background:#3339f1;color:#fff;font:600 14px/1 Inter,ui-sans-serif,system-ui,sans-serif;cursor:pointer}#flo-root .flo-send:disabled{opacity:.6;cursor:default}' +
  '#flo-root .flo-note{padding:0 12px 10px;background:#fff;color:#5b6475;font:400 11.5px/1.4 Inter,ui-sans-serif,system-ui,sans-serif;text-align:center}' +
  '#flo-root .flo-typing{color:#5b6475;font-style:italic}' +
  '@media (max-width:600px){#flo-root .flo-launch{right:14px;height:52px;padding:0 6px}#flo-root .flo-launch .flo-lbl{display:none}#flo-root .flo-panel{inset:0;right:0;bottom:0;width:100%;max-width:none;height:100%;height:100dvh;border-radius:0;border:0}#flo-root .flo-in{font-size:16px}}' +
  '@media (prefers-reduced-motion:reduce){#flo-root .flo-panel,#flo-root .flo-launch{animation:none!important;transition:none!important}}';
  var root, panel, log, input, send, launch, lastFocus, built = false, busy = false, bodyOv = '', fb = 0, chipsEl;
  function el(t, c, txt) { var e = document.createElement(t); if (c) e.className = c; if (txt != null) e.textContent = txt; return e; }
  function safe(u) { return typeof u === 'string' && /^\/(?!\/)/.test(u) ? u : null; }
  function msg(text, who, links) {
    var m = el('div', 'flo-m ' + (who === 'me' ? 'flo-me' : 'flo-bot'), text);
    if (links && links.length) { var w = el('div', 'flo-links'); links.forEach(function (l) { var ext = l.ext && typeof l.u === 'string' && /^https:\/\/[^\s"<>]+$/.test(l.u), u = ext ? l.u : safe(l.u); if (!u) return; var a = el('a', ext ? 'flo-ext' : '', l.t + (ext ? ' ↗' : '')); a.href = u; if (ext) { a.target = '_blank'; a.rel = 'nofollow noopener noreferrer'; a.setAttribute('aria-label', l.t + ' (official site, opens in a new tab)'); } w.appendChild(a); }); m.appendChild(w); }
    log.appendChild(m); log.scrollTop = log.scrollHeight; return m;
  }
  function cards(list) {
    var ok = (list || []).filter(function (c) { return c && c.title && safe(c.url); }); if (!ok.length) return;
    var row = el('div', 'flo-cards' + (ok.length === 1 ? ' flo-one' : '')); row.setAttribute('role', 'list');
    ok.forEach(function (c) {
      var card = el('div', 'flo-card'); card.setAttribute('role', 'listitem');
      var im = safe(c.img); if (im) { var box = el('div', 'flo-ci' + (/-logo\.|\/logos?\//.test(im) ? ' flo-logo' : '')), i = el('img'); i.loading = 'lazy'; i.decoding = 'async'; i.src = im; i.alt = c.title; i.onerror = function () { box.remove(); }; box.appendChild(i); card.appendChild(box); }
      var b = el('div', 'flo-cb'); b.appendChild(el('b', '', c.title)); if (c.meta) b.appendChild(el('span', 'flo-cm', c.meta)); if (c.sub) b.appendChild(el('span', 'flo-cs', c.sub));
      var bt = el('div', 'flo-cbt'), a = el('a', '', c.btn || 'View'); a.href = safe(c.url); a.setAttribute('aria-label', (c.btn || 'View') + ': ' + c.title); bt.appendChild(a);
      if (c.btn2 && safe(c.url2)) { var a2 = el('a', 'flo-sec', c.btn2); a2.href = safe(c.url2); a2.setAttribute('aria-label', c.btn2 + ': ' + c.title); bt.appendChild(a2); }
      b.appendChild(bt); card.appendChild(b); row.appendChild(card);
    });
    log.appendChild(row);
  }
  function suggest(list) {
    if (!list || !list.length) return; var w = el('div', 'flo-sug');
    list.slice(0, 6).forEach(function (s) { if (typeof s !== 'string') return; var b = el('button', '', s); b.type = 'button'; b.onclick = function () { ask(s); }; w.appendChild(b); });
    log.appendChild(w);
  }
  function ask(q) {
    q = (q || '').trim(); if (!q || busy) return; if (q.length > 300) q = q.slice(0, 300);
    msg(q, 'me'); input.value = ''; if (chipsEl) chipsEl.style.display = 'none'; busy = true; send.disabled = true;
    var t = msg('Flo is typing…', 'bot'); t.classList.add('flo-typing');
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ q: q, fb: fb }), credentials: 'same-origin' })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (j) { t.remove(); if (j && j.answer) { var first = msg(j.answer, 'bot', j.links); cards(j.cards); suggest(j.suggest); fb = j.intent === 'fallback' ? fb + 1 : 0; log.scrollTop = first.offsetTop - 8; } else msg((j && j.error) || "Sorry, I couldn't answer just now. Please try again, or use the contact form.", 'bot', j && j.error ? [] : [{ t: 'Contact form', u: '/contact.html' }]); })
      .catch(function () { t.remove(); msg("Sorry, I couldn't reach the server. Please try again, or use the contact form.", 'bot', [{ t: 'Contact form', u: '/contact.html' }]); })
      .then(function () { busy = false; send.disabled = false; });
  }
  function build() {
    built = true;
    panel = el('div', 'flo-panel'); panel.id = 'flo-panel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-modal', 'false'); panel.setAttribute('aria-label', 'Chat with Flo, the AIUseFlow assistant');
    var head = el('div', 'flo-head'), img = el('img'); img.src = LOGO; img.alt = ''; img.width = 38; img.height = 38;
    var ttl = el('div', 'flo-ttl'); ttl.appendChild(el('b', '', 'Flo')); ttl.appendChild(el('span', '', 'AIUseFlow assistant · automated answers'));
    var x = el('button', 'flo-x', '×'); x.type = 'button'; x.setAttribute('aria-label', 'Close chat'); x.onclick = close;
    head.appendChild(img); head.appendChild(ttl); head.appendChild(x);
    log = el('div', 'flo-log'); log.setAttribute('role', 'log'); log.setAttribute('aria-live', 'polite');
    var chips = el('div', 'flo-chips'); chipsEl = chips; CHIPS.forEach(function (c) { var b = el('button', '', c); b.type = 'button'; b.onclick = function () { ask(c); }; chips.appendChild(b); });
    var f = el('form', 'flo-form'); input = el('input', 'flo-in'); input.type = 'text'; input.maxLength = 300; input.placeholder = 'Ask Flo about products, tools…'; input.setAttribute('aria-label', 'Your question for Flo'); input.autocomplete = 'off';
    send = el('button', 'flo-send', 'Send'); send.type = 'submit';
    f.appendChild(input); f.appendChild(send); f.onsubmit = function (e) { e.preventDefault(); ask(input.value); };
    panel.appendChild(head); panel.appendChild(log); panel.appendChild(chips); panel.appendChild(f);
    panel.appendChild(el('div', 'flo-note', 'Automated answers from AIUseFlow pages, not a person. Please don’t share personal details.'));
    root.appendChild(panel); msg(GREET, 'bot');
  }
  function open() { if (!built) build(); lastFocus = document.activeElement; root.classList.add('flo-open'); launch.setAttribute('aria-expanded', 'true');
    if (matchMedia('(max-width:600px)').matches) { bodyOv = document.documentElement.style.overflow; document.documentElement.style.overflow = 'hidden'; }
    setTimeout(function () { input.focus({ preventScroll: true }); }, 30); }
  function close() { root.classList.remove('flo-open'); launch.setAttribute('aria-expanded', 'false'); document.documentElement.style.overflow = bodyOv; (launch || lastFocus).focus({ preventScroll: true }); }
  function clearAds() { /* keep the launcher clear of anchor ads / cookie bars at the bottom-right */
    if (!launch || root.classList.contains('flo-open')) return; var b = 20, w = innerWidth, h = innerHeight;
    [[w - 40, h - 24], [w - 120, h - 12]].forEach(function (pt) { (document.elementsFromPoint(pt[0], pt[1]) || []).forEach(function (e) {
      if (root.contains(e) || e === document.body || e === document.documentElement) return; var s = getComputedStyle(e);
      if (s.position === 'fixed' || s.position === 'sticky') { var r = e.getBoundingClientRect(); if (r.height < h * .6) b = Math.max(b, h - r.top + 12); } }); });
    root.style.setProperty('--flo-b', b + 'px'); }
  function init() {
    root = el('div'); root.id = 'flo-root'; var st = el('style'); st.textContent = CSS; root.appendChild(st);
    launch = el('button', 'flo-launch'); launch.type = 'button'; launch.setAttribute('aria-label', 'Chat with Flo, the AIUseFlow assistant'); launch.setAttribute('aria-expanded', 'false'); launch.setAttribute('aria-controls', 'flo-panel');
    var li = el('img'); li.src = LOGO; li.alt = ''; li.width = 40; li.height = 40; launch.appendChild(li); launch.appendChild(el('span', 'flo-lbl', 'Ask Flo'));
    launch.onclick = function () { root.classList.contains('flo-open') ? close() : open(); };
    root.appendChild(launch); document.body.appendChild(root);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && root.classList.contains('flo-open')) close(); });
    clearAds(); setInterval(clearAds, 2000); addEventListener('resize', clearAds, { passive: true });
  }
  var go = function () { (window.requestIdleCallback || function (f) { setTimeout(f, 1200); })(init, { timeout: 2500 }); };
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
})();
