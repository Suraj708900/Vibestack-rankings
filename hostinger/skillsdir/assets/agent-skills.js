(function () {
  'use strict';
  var root = document.getElementById('ask-app');
  if (!root) return;
  var $ = function (s) { return root.querySelector(s); };
  var grid = $('#ask-grid'), chips = $('#ask-chips'), meta = $('#ask-meta'), more = $('#ask-more'), input = $('#ask-q'), clear = $('#ask-clear');
  var PAGE = 24, shown = PAGE, all = [], cats = [], cat = 'all', q = '', sort = 'default', stars = {}, starsNote = '';
  var sortSel = $('#ask-sort'), starsInfo = $('#ask-starsinfo'), banner = $('#ask-banner'), catGrid = $('#ask-cats');
  var catInfo = {}; try { catInfo = JSON.parse(document.getElementById('ask-catinfo').textContent) || {}; } catch (e) {}
  var IMG = root.getAttribute('data-img') || '';
  var params = new URLSearchParams(location.search);
  q = (params.get('q') || '').slice(0, 80); cat = params.get('cat') || 'all'; input.value = q;
  if (params.get('sort') === 'stars') sort = 'stars'; sortSel.value = sort;
  function fmt(n) {
    if (n >= 1e6) return (n / 1e6).toFixed(n >= 1e7 ? 0 : 1).replace(/\.0$/, '') + 'M';
    if (n >= 1e3) return (n / 1e3).toFixed(n >= 1e5 ? 0 : 1).replace(/\.0$/, '') + 'k';
    return String(n);
  }
  function ago(iso) {
    var t = Date.parse(iso); if (!t) return '';
    var m = Math.round((Date.now() - t) / 60000);
    if (m < 1) return 'just now'; if (m < 60) return m + ' min ago';
    var h = Math.round(m / 60); if (h < 48) return h + (h === 1 ? ' hour ago' : ' hours ago');
    return new Date(t).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' });
  }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function link(href, cls, text, label) {
    var a = el('a', cls, text); a.href = href; a.target = '_blank'; a.rel = 'nofollow noopener'; if (label) a.setAttribute('aria-label', label); return a;
  }
  function safeGh(u) { return /^https:\/\/github\.com\//.test(u) ? u : null; }
  function norm(s) { return (s || '').toLowerCase(); }
  function label(slug) { for (var i = 0; i < cats.length; i++) if (cats[i].slug === slug) return cats[i].label; return slug; }

  function filtered() {
    var terms = norm(q).split(/\s+/).filter(Boolean);
    return all.filter(function (s) {
      if (cat !== 'all' && s.category !== cat) return false;
      if (!terms.length) return true;
      var hay = s._h || (s._h = norm(s.name + ' ' + s.description + ' ' + s.repo + ' ' + label(s.category)));
      return terms.every(function (t) { return hay.indexOf(t) !== -1; });
    });
  }
  function syncUrl() {
    var p = new URLSearchParams(); if (q) p.set('q', q); if (cat !== 'all') p.set('cat', cat); if (sort === 'stars') p.set('sort', 'stars');
    var s = p.toString(); history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
  }
  function renderChips() {
    chips.textContent = '';
    var list = [{ slug: 'all', label: 'All', count: all.length }].concat(cats);
    list.forEach(function (c) {
      var b = el('button', 'ask-chip', c.label); b.type = 'button'; b.dataset.cat = c.slug;
      b.setAttribute('aria-pressed', String(c.slug === cat));
      var n = el('span', null, String(c.count)); b.appendChild(n);
      b.addEventListener('click', function () { setCat(c.slug); });
      chips.appendChild(b);
    });
  }
  function setCat(slug, noScroll) {
    cat = slug; shown = PAGE; renderChips(); renderBanner(); render(); syncUrl();
    if (!noScroll && slug !== 'all') { var t = $('.ask-bar'); if (t && t.scrollIntoView) t.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
  }
  function renderBanner() {
    var info = catInfo[cat];
    if (cat === 'all' || !info) { banner.hidden = true; catGrid.hidden = false; return; }
    var b = IMG + cat, img = $('#ask-banner-img');
    img.srcset = b + '-480.webp 480w, ' + b + '-960.webp 960w, ' + b + '-1280.webp 1280w';
    img.sizes = '(max-width:900px) 100vw, 420px'; img.src = b + '-960.webp'; img.alt = info.alt;
    var n = 0; all.forEach(function (s) { if (s.category === cat) n++; });
    $('#ask-banner-h').textContent = label(cat); $('#ask-banner-p').textContent = info.blurb + ' ' + n + ' skills.';
    banner.hidden = false; catGrid.hidden = true; // one image per category, shown once at a time
  }
  function starsOf(s) { var v = stars[s.repo]; return typeof v === 'number' && v >= 0 ? v : null; }
  function initials(o) { return ((o || '').replace(/[^A-Za-z0-9]/g, '').slice(0, 2) || '?').toUpperCase(); }
  function logo(s) {
    var w = el('span', 'ask-logo'); w.style.width = w.style.height = '40px';
    var alt = (s.ownerName || s.owner) + ' logo';
    if (s.logo && /^\/agent-skills\/img\/logos\/[a-z0-9_.-]+\.webp$/.test(s.logo)) {
      var i = new Image(40, 40); i.loading = 'lazy'; i.decoding = 'async'; i.alt = alt; i.src = s.logo;
      i.addEventListener('error', function () { w.textContent = initials(s.owner); w.className = 'ask-logo ask-logo-fb'; w.setAttribute('role', 'img'); w.setAttribute('aria-label', alt); });
      w.appendChild(i);
    } else { w.textContent = initials(s.owner); w.className = 'ask-logo ask-logo-fb'; w.setAttribute('role', 'img'); w.setAttribute('aria-label', alt); }
    return w;
  }
  function safePage(u) { return /^\/agent-skills\/[a-z0-9-]+\/$/.test(u || '') ? u : null; }
  function card(s) {
    var c = el('article', 'ask-card');
    var top = el('div', 'ask-top');
    top.appendChild(el('span', 'ask-cat', label(s.category)));
    var n0 = starsOf(s);
    if (n0 !== null && n0 >= 50000) { var pb = el('span', 'ask-pop', '\uD83D\uDD25 Popular repo'); pb.title = 'This repository has 50k+ GitHub stars'; top.appendChild(pb); }
    var lic = el('span', 'ask-lic', s.licenseLabel || s.license); lic.title = 'Repository licence (SPDX: ' + s.license + ')'; top.appendChild(lic);
    c.appendChild(top);
    var head = el('div', 'ask-head'); head.appendChild(logo(s));
    var h = el('h3'), pg = safePage(s.page);
    if (pg) { var ha = el('a', null, s.name); ha.href = pg; h.appendChild(ha); } else h.textContent = s.name;
    head.appendChild(h); c.appendChild(head);
    c.appendChild(el('p', null, s.description));
    var rr = el('div', 'ask-repo'); rr.appendChild(el('span', null, s.repo));
    var n = starsOf(s), r0 = safeGh(s.repoUrl);
    if (n !== null && r0) {
      var st = link(r0, 'ask-stars', '\u2605 ' + fmt(n), s.repo + ': ' + n.toLocaleString() + ' GitHub stars for the repository');
      st.title = n.toLocaleString() + ' GitHub stars (whole repository)'; st.dataset.repo = s.repo; rr.appendChild(st);
    }
    c.appendChild(rr);
    var links = el('div', 'ask-links'), u = safeGh(s.url);
    if (pg) { var d = el('a', 'p', 'Skill details'); d.href = pg; links.appendChild(d); }
    if (u) links.appendChild(link(u, 's', 'GitHub', 'View ' + s.name + ' on GitHub'));
    c.appendChild(links);
    return c;
  }
  function render() {
    var ts = document.getElementById('ask-topstar'); if (ts) ts.hidden = !!(q || cat !== 'all');
    var list = filtered();
    if (sort === 'stars') list = list.map(function (s, i) { return [s, i]; }).sort(function (a, b) {
      var x = starsOf(a[0]), y = starsOf(b[0]); x = x === null ? -1 : x; y = y === null ? -1 : y; return (y - x) || (a[1] - b[1]);
    }).map(function (p) { return p[0]; });
    grid.textContent = '';
    if (!list.length) {
      var e = el('div', 'ask-empty', all.length ? 'No skills match your search. Try another word or pick “All”.' : 'No skills to show right now.');
      grid.appendChild(e);
    } else {
      var frag = document.createDocumentFragment();
      list.slice(0, shown).forEach(function (s) { frag.appendChild(card(s)); });
      grid.appendChild(frag);
    }
    meta.textContent = list.length ? ('Showing ' + Math.min(shown, list.length) + ' of ' + list.length + ' skills' + (cat !== 'all' ? ' in ' + label(cat) : '') + (q ? ' for “' + q + '”' : '')) : '';
    more.hidden = list.length <= shown;
  }
  var t;
  input.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { q = input.value.trim().slice(0, 80); shown = PAGE; render(); syncUrl(); }, 120); });
  clear.addEventListener('click', function () { input.value = ''; q = ''; shown = PAGE; render(); syncUrl(); input.focus(); });
  more.addEventListener('click', function () { shown += PAGE; render(); });
  sortSel.addEventListener('change', function () { sort = sortSel.value === 'stars' ? 'stars' : 'default'; shown = PAGE; render(); syncUrl(); });
  $('#ask-banner-x').addEventListener('click', function () { setCat('all', true); var g = $('#ask-cats'); if (g.scrollIntoView) g.scrollIntoView({ block: 'start' }); });
  Array.prototype.forEach.call(root.querySelectorAll('.ask-tile'), function (t) { t.addEventListener('click', function () { setCat(t.getAttribute('data-cat')); }); });
  function showStarsInfo() { starsInfo.textContent = starsNote ? '\u2605 = GitHub stars of the whole repository. ' + starsNote : ''; }
  function loadLiveStars() {
    var u = root.getAttribute('data-stars'); if (!u || !window.fetch) return;
    fetch(u, { credentials: 'omit' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      var live = d && d.stars ? d.stars : {}, got = 0, known = {};
      all.forEach(function (s) { known[s.repo] = 1; });
      Object.keys(live).forEach(function (k) { var v = live[k]; if (v && typeof v.n === 'number' && v.n >= 0 && known[k]) { stars[k] = v.n; got++; } });
      if (got && d.updatedAt) { starsNote = 'Stars updated ' + ago(d.updatedAt) + ' from GitHub.'; showStarsInfo(); render(); }
    }).catch(function () {});
  }

  fetch(root.getAttribute('data-src'), { credentials: 'omit' }).then(function (r) {
    if (!r.ok) throw new Error('HTTP ' + r.status); return r.json();
  }).then(function (d) {
    all = Array.isArray(d.skills) ? d.skills : []; cats = Array.isArray(d.categories) ? d.categories : [];
    if (d.repoStars && typeof d.repoStars === 'object') Object.keys(d.repoStars).forEach(function (k) { if (typeof d.repoStars[k] === 'number') stars[k] = d.repoStars[k]; });
    if (d.starsAt) { starsNote = 'Stars as of ' + ago(d.starsAt) + ' (saved copy).'; showStarsInfo(); }
    if (cat !== 'all' && !cats.some(function (c) { return c.slug === cat; })) cat = 'all';
    renderChips(); renderBanner(); render(); loadLiveStars();
    var act = chips.querySelector('[aria-pressed=true]');
    if (act && cat !== 'all') chips.scrollLeft = act.offsetLeft - 12;
  }).catch(function () {
    grid.textContent = '';
    grid.appendChild(el('div', 'ask-empty', 'The skills list could not be loaded. Please refresh the page or try again later.'));
    meta.textContent = '';
  });
})();
