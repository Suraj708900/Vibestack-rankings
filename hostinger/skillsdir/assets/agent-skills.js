(function () {
  'use strict';
  var root = document.getElementById('ask-app');
  if (!root) return;
  var $ = function (s) { return root.querySelector(s); };
  var grid = $('#ask-grid'), chips = $('#ask-chips'), meta = $('#ask-meta'), more = $('#ask-more'), input = $('#ask-q'), clear = $('#ask-clear');
  var PAGE = 24, shown = PAGE, all = [], cats = [], cat = 'all', q = '';
  var params = new URLSearchParams(location.search);
  q = (params.get('q') || '').slice(0, 80); cat = params.get('cat') || 'all'; input.value = q;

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
    var p = new URLSearchParams(); if (q) p.set('q', q); if (cat !== 'all') p.set('cat', cat);
    var s = p.toString(); history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
  }
  function renderChips() {
    chips.textContent = '';
    var list = [{ slug: 'all', label: 'All', count: all.length }].concat(cats);
    list.forEach(function (c) {
      var b = el('button', 'ask-chip', c.label); b.type = 'button'; b.dataset.cat = c.slug;
      b.setAttribute('aria-pressed', String(c.slug === cat));
      var n = el('span', null, String(c.count)); b.appendChild(n);
      b.addEventListener('click', function () { cat = c.slug; shown = PAGE; renderChips(); render(); syncUrl(); });
      chips.appendChild(b);
    });
  }
  function card(s) {
    var c = el('article', 'ask-card');
    var top = el('div', 'ask-top');
    top.appendChild(el('span', 'ask-cat', label(s.category)));
    var lic = el('span', 'ask-lic', s.licenseLabel || s.license); lic.title = 'Repository licence (SPDX: ' + s.license + ')'; top.appendChild(lic);
    c.appendChild(top);
    c.appendChild(el('h2', null, s.name));
    c.appendChild(el('p', null, s.description));
    c.appendChild(el('div', 'ask-repo', s.repo));
    var links = el('div', 'ask-links');
    var u = safeGh(s.url), r = safeGh(s.repoUrl);
    if (u) links.appendChild(link(u, 'p', 'View skill on GitHub', 'View ' + s.name + ' on GitHub'));
    if (r) links.appendChild(link(r, 's', 'Repository', 'Repository ' + s.repo));
    c.appendChild(links);
    return c;
  }
  function render() {
    var list = filtered();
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

  fetch(root.getAttribute('data-src'), { credentials: 'omit' }).then(function (r) {
    if (!r.ok) throw new Error('HTTP ' + r.status); return r.json();
  }).then(function (d) {
    all = Array.isArray(d.skills) ? d.skills : []; cats = Array.isArray(d.categories) ? d.categories : [];
    if (cat !== 'all' && !cats.some(function (c) { return c.slug === cat; })) cat = 'all';
    renderChips(); render();
    var act = chips.querySelector('[aria-pressed=true]');
    if (act && cat !== 'all') chips.scrollLeft = act.offsetLeft - 12;
  }).catch(function () {
    grid.textContent = '';
    grid.appendChild(el('div', 'ask-empty', 'The skills list could not be loaded. Please refresh the page or try again later.'));
    meta.textContent = '';
  });
})();
