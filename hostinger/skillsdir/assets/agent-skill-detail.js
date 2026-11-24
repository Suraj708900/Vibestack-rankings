(function () {
  'use strict';
  var root = document.getElementById('ask-detail'); if (!root || !window.fetch) return;
  Array.prototype.forEach.call(document.querySelectorAll('.ask-logo img'), function (i) {
    function fb() { var w = i.parentNode; w.textContent = w.getAttribute('data-initials') || '?'; w.className = 'ask-logo ask-logo-fb'; w.setAttribute('role', 'img'); w.setAttribute('aria-label', i.alt); }
    if (i.complete && !i.naturalWidth) fb(); else i.addEventListener('error', fb);
  });
  var repo = root.getAttribute('data-repo'), badge = root.querySelector('.ask-stars[data-repo]'); if (!badge) return;
  function fmt(n) {
    if (n >= 1e6) return (n / 1e6).toFixed(n >= 1e7 ? 0 : 1).replace(/\.0$/, '') + 'M';
    if (n >= 1e3) return (n / 1e3).toFixed(n >= 1e5 ? 0 : 1).replace(/\.0$/, '') + 'k';
    return String(n);
  }
  function ago(iso) {
    var t = Date.parse(iso); if (!t) return '';
    var m = Math.round((Date.now() - t) / 60000);
    if (m < 1) return 'just now'; if (m < 60) return m + ' min ago';
    var h = Math.round(m / 60); return h < 48 ? h + (h === 1 ? ' hour ago' : ' hours ago') : new Date(t).toLocaleDateString();
  }
  fetch(root.getAttribute('data-stars'), { credentials: 'omit' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    var v = d && d.stars && d.stars[repo];
    if (!v || typeof v.n !== 'number' || !d.updatedAt) return;
    badge.querySelector('[data-n]').textContent = fmt(v.n); badge.title = v.n.toLocaleString() + ' GitHub stars (whole repository)';
    var note = root.querySelector('[data-note]'); if (note) note.textContent = 'GitHub stars (repository), updated ' + ago(d.updatedAt);
  }).catch(function () {});
})();
