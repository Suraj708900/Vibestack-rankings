/* Free SEO tools: all run in the browser except the header checker (server fetch, same quota as the checker). */
(function () {
  'use strict';
  var root = document.querySelector('[data-tool]'); if (!root) return;
  var T0 = Date.now();
  function q(s) { return root.querySelector(s); } function qa(s) { return Array.prototype.slice.call(root.querySelectorAll(s)); }
  function v(n) { var e = root.querySelector('[name="' + n + '"]'); return e ? (e.type === 'checkbox' ? e.checked : e.value.trim()) : ''; }
  function out(t) { var o = q('.gp-out'); if (o) o.textContent = t; }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function lines(s) { return s.split(/\r?\n/).map(function (x) { return x.trim(); }).filter(Boolean); }
  function live(fn) { root.addEventListener('input', fn); root.addEventListener('change', fn); fn(); }
  qa('[data-copy]').forEach(function (b) { b.addEventListener('click', function () { var o = q('.gp-out'), s = q('.gp-copied');
    (navigator.clipboard ? navigator.clipboard.writeText(o.textContent) : Promise.reject()).then(function () { if (s) s.textContent = 'Copied.'; }, function () { if (s) s.textContent = 'Select the text and copy it manually.'; }); }); });
  var cv = document.createElement('canvas').getContext('2d');
  function px(t, font) { cv.font = font; return Math.round(cv.measureText(t).width); }
  function trunc(t, max, font) { if (px(t, font) <= max) return t; while (t && px(t + ' …', font) > max) t = t.slice(0, -1); return t.replace(/\s+\S*$/, '') + ' …'; }
  var tools = {
    'serp-preview': function () {
      live(function () {
        var t = v('title'), d = v('desc'), u = v('url') || 'https://example.com/page';
        var tf = '20px Arial', df = '14px Arial', tw = px(t, tf), dw = px(d, df);
        q('.t').textContent = trunc(t || 'Your page title', 600, tf); q('.d').textContent = trunc(d || 'Your meta description shows here when Google uses it.', 920 * 1, df);
        var uu; try { uu = new URL(/^https?:/i.test(u) ? u : 'https://' + u); q('.u').textContent = uu.hostname + (uu.pathname !== '/' ? ' › ' + uu.pathname.split('/').filter(Boolean).join(' › ') : ''); } catch (e) { q('.u').textContent = u; }
        q('[data-o=tl]').textContent = t.length + ' characters · about ' + tw + ' px of ~600 px' + (tw > 600 ? ' — likely truncated' : '');
        q('[data-o=dl]').textContent = d.length + ' characters · about ' + dw + ' px of ~920 px (desktop, roughly two lines)' + (dw > 920 ? ' — likely truncated' : '');
        q('[data-m=t]').style.width = Math.min(100, tw / 6) + '%'; q('[data-m=t]').className = tw > 600 ? 'over' : '';
        q('[data-m=d]').style.width = Math.min(100, dw / 9.2) + '%'; q('[data-m=d]').className = dw > 920 ? 'over' : '';
      });
    },
    'robots-txt': function () {
      live(function () {
        var o = 'User-agent: *\n', dis = lines(v('disallow')), al = lines(v('allow'));
        if (v('blockall')) o += 'Disallow: /\n'; else { al.forEach(function (p) { o += 'Allow: ' + p + '\n'; }); dis.forEach(function (p) { o += 'Disallow: ' + p + '\n'; }); if (!dis.length && !al.length) o += 'Disallow:\n'; }
        if (v('aibots')) ['GPTBot', 'CCBot', 'Google-Extended', 'ClaudeBot', 'PerplexityBot'].forEach(function (b) { o += '\nUser-agent: ' + b + '\nDisallow: /\n'; });
        lines(v('sitemaps')).forEach(function (s) { o += '\nSitemap: ' + s; }); out(o.trim() + '\n');
      });
      var tb = q('[data-test]'); tb.addEventListener('click', function () {
        var txt = v('robots_in') || q('.gp-out').textContent, path = v('path') || '/', ua = (v('ua') || 'googlebot').toLowerCase();
        q('[data-o=res]').textContent = robotsTest(txt, path, ua);
      });
    },
    'sitemap-generator': function () {
      live(function () {
        var urls = lines(v('urls')), lm = v('lastmod'), bad = [], o = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n', n = 0;
        urls.forEach(function (u) { try { var x = new URL(u); if (!/^https?:$/.test(x.protocol)) throw 0; n++; o += '  <url>\n    <loc>' + esc(x.href) + '</loc>\n' + (lm ? '    <lastmod>' + esc(lm) + '</lastmod>\n' : '') + '  </url>\n'; } catch (e) { bad.push(u); } });
        out(o + '</urlset>\n');
        q('[data-o=info]').textContent = n + ' URL' + (n === 1 ? '' : 's') + ' added' + (bad.length ? ' · skipped ' + bad.length + ' invalid (must be full http(s) URLs): ' + bad.slice(0, 5).join(', ') : '') + (n > 50000 ? ' · over 50,000 URLs: split into several sitemaps' : '');
      });
    },
    'meta-tag-generator': function () {
      live(function () {
        var t = v('title'), d = v('desc'), u = v('url'), im = v('image'), s = v('site'), tw = v('twitter'), o = '';
        if (t) o += '<title>' + esc(t) + '</title>\n'; if (d) o += '<meta name="description" content="' + esc(d) + '">\n'; if (u) o += '<link rel="canonical" href="' + esc(u) + '">\n';
        o += '<meta name="viewport" content="width=device-width, initial-scale=1">\n';
        if (v('noindex')) o += '<meta name="robots" content="noindex, follow">\n';
        o += '<meta property="og:type" content="' + esc(v('type') || 'website') + '">\n'; if (s) o += '<meta property="og:site_name" content="' + esc(s) + '">\n';
        if (t) o += '<meta property="og:title" content="' + esc(t) + '">\n'; if (d) o += '<meta property="og:description" content="' + esc(d) + '">\n';
        if (u) o += '<meta property="og:url" content="' + esc(u) + '">\n'; if (im) o += '<meta property="og:image" content="' + esc(im) + '">\n';
        o += '<meta name="twitter:card" content="' + (im ? 'summary_large_image' : 'summary') + '">\n'; if (tw) o += '<meta name="twitter:site" content="' + esc(tw.charAt(0) === '@' ? tw : '@' + tw) + '">\n';
        out(o);
      });
    },
    'schema-generator': function () {
      function sel() { var t = v('stype'); qa('[data-for]').forEach(function (f) { f.classList.toggle('gp-hidden', f.getAttribute('data-for').split(' ').indexOf(t) < 0); }); return t; }
      live(function () {
        var t = sel(), j = { '@context': 'https://schema.org' }, n = v('name'), u = v('url');
        function put(k, x) { if (x) j[k] = x; }
        if (t === 'Organization' || t === 'LocalBusiness') { j['@type'] = t; put('name', n); put('url', u); put('logo', v('logo')); put('telephone', v('phone')); put('sameAs', lines(v('sameas')).length ? lines(v('sameas')) : null);
          if (t === 'LocalBusiness') { var a = { '@type': 'PostalAddress' }; ['streetAddress', 'addressLocality', 'addressRegion', 'postalCode', 'addressCountry'].forEach(function (k) { if (v(k)) a[k] = v(k); }); if (Object.keys(a).length > 1) j.address = a; put('priceRange', v('price')); put('openingHours', lines(v('hours')).length ? lines(v('hours')) : null); } }
        if (t === 'Article') { j['@type'] = 'Article'; put('headline', n); put('image', v('logo') ? [v('logo')] : null); put('datePublished', v('date')); put('dateModified', v('date2') || v('date')); if (v('author')) j.author = [{ '@type': 'Person', name: v('author') }]; }
        if (t === 'Product') { j['@type'] = 'Product'; put('name', n); put('image', v('logo') ? [v('logo')] : null); put('description', v('desc')); if (v('brand')) j.brand = { '@type': 'Brand', name: v('brand') };
          if (v('price')) j.offers = { '@type': 'Offer', price: v('price'), priceCurrency: v('currency') || 'INR', availability: 'https://schema.org/' + (v('avail') || 'InStock'), url: u || undefined }; }
        if (t === 'FAQPage') { j['@type'] = 'FAQPage'; j.mainEntity = []; var L = lines(v('faq')); for (var i = 0; i + 1 < L.length; i += 2) j.mainEntity.push({ '@type': 'Question', name: L[i].replace(/^Q:\s*/i, ''), acceptedAnswer: { '@type': 'Answer', text: L[i + 1].replace(/^A:\s*/i, '') } }); }
        if (t === 'BreadcrumbList') { j['@type'] = 'BreadcrumbList'; j.itemListElement = lines(v('crumbs')).map(function (l, i) { var p = l.split('|'); var it = { '@type': 'ListItem', position: i + 1, name: p[0].trim() }; if (p[1]) it.item = p[1].trim(); return it; }); }
        out('<script type="application/ld+json">\n' + JSON.stringify(j, null, 2).replace(/</g, '\\u003c') + '\n</script>\n');
      });
    },
    'utm-builder': function () {
      live(function () {
        var b = v('url'), m = q('[data-o=err]'); m.textContent = '';
        if (!b) { out('Enter your page address.'); return; }
        try { var x = new URL(/^https?:/i.test(b) ? b : 'https://' + b);
          [['utm_source', 'src'], ['utm_medium', 'med'], ['utm_campaign', 'camp'], ['utm_term', 'term'], ['utm_content', 'cont']].forEach(function (p) { var val = v(p[1]); if (val) x.searchParams.set(p[0], v('lower') ? val.toLowerCase() : val); else x.searchParams.delete(p[0]); });
          if (!v('src') || !v('med') || !v('camp')) m.textContent = 'Tip: source, medium and campaign are the three fields Google Analytics needs most.';
          out(x.href); } catch (e) { out('That does not look like a valid address.'); }
      });
    },
    'redirect-generator': function () {
      live(function () {
        var L = lines(v('map')), code = v('code') || '301', o = '# Generated by AIUseFlow redirect generator. Back up your .htaccess before editing.\n', bad = 0;
        if (v('https') || v('www')) { o += 'RewriteEngine On\n'; if (v('https')) o += 'RewriteCond %{HTTPS} off\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n'; if (v('www')) o += 'RewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]\nRewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]\n'; }
        L.forEach(function (l) { var p = l.split(/\s+|,/).filter(Boolean); if (p.length < 2 || p[0].charAt(0) !== '/') { bad++; return; } o += 'Redirect ' + code + ' ' + p[0].replace(/\s/g, '%20') + ' ' + p[1] + '\n'; });
        out(o); q('[data-o=info]').textContent = bad ? bad + ' line(s) skipped: each line needs an old path starting with / and a new path or URL.' : '';
      });
    },
    'hreflang-generator': function () {
      live(function () {
        var L = lines(v('map')), o = '', bad = [], xd = v('xdef');
        L.forEach(function (l) { var p = l.split(/\s+|,/).filter(Boolean); if (p.length < 2 || !/^([a-z]{2,3})(-[A-Za-z]{2}|-[0-9]{3}|-[A-Za-z]{4})?$/.test(p[0])) { bad.push(l); return; } o += '<link rel="alternate" hreflang="' + esc(p[0]) + '" href="' + esc(p[1]) + '">\n'; });
        if (xd) o += '<link rel="alternate" hreflang="x-default" href="' + esc(xd) + '">\n';
        out(o || 'Add lines like:  en https://example.com/'); q('[data-o=info]').textContent = (bad.length ? 'Skipped (language code not valid, use e.g. en, hi, en-IN): ' + bad.slice(0, 4).join(' · ') + '. ' : '') + 'Put the same full set on every language version, including a link to itself.';
      });
    },
    'keyword-density': function () {
      var STOP = 'a an and are as at be by for from has have in is it its of on or that the this to was were will with you your i we our not but can if so do does'.split(' ');
      live(function () {
        var raw = v('text'), txt = raw, hs = '';
        if (/<[a-z][\s\S]*>/i.test(raw)) { var d = new DOMParser().parseFromString(raw, 'text/html'); [].forEach.call(d.querySelectorAll('script,style,noscript'), function (e) { e.remove(); });
          var c = {}; [].forEach.call(d.querySelectorAll('h1,h2,h3,h4,h5,h6'), function (h) { c[h.tagName] = (c[h.tagName] || 0) + 1; }); hs = 'Headings: ' + (['H1', 'H2', 'H3', 'H4', 'H5', 'H6'].map(function (k) { return k + ' ' + (c[k] || 0); }).join(' · ')) + ((c.H1 || 0) !== 1 ? ' — usually one H1 per page is clearest.' : '');
          txt = d.body ? d.body.textContent : ''; }
        var w = (txt.toLowerCase().match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu) || []), n = w.length, f = {}, f2 = {}, skip = v('stop');
        w.forEach(function (x, i) { if (!(skip && STOP.indexOf(x) >= 0) && x.length > 1) f[x] = (f[x] || 0) + 1; if (i && !(skip && (STOP.indexOf(x) >= 0 || STOP.indexOf(w[i - 1]) >= 0))) { var k = w[i - 1] + ' ' + x; f2[k] = (f2[k] || 0) + 1; } });
        function top(m) { return Object.keys(m).sort(function (a, b) { return m[b] - m[a]; }).slice(0, 15).map(function (k) { return k + '  ×' + m[k] + '  (' + (100 * m[k] / Math.max(1, n)).toFixed(1) + '%)'; }).join('\n'); }
        out(n ? (n + ' words · about ' + Math.max(1, Math.round(n / 220)) + ' min read\n' + (hs ? hs + '\n' : '') + '\nTop words:\n' + top(f) + '\n\nTop two-word phrases:\n' + top(f2)) : 'Paste text or HTML to count words, phrases and headings.');
      });
    },
    'image-size-calculator': function () {
      live(function () {
        var w = +v('w') || 0, dpr = +v('dpr') || 1, h = +v('h') || 0, fmt = v('fmt') || 'webp', bud = +v('budget') || 0, sz = +v('size') || 0;
        var bpp = { jpeg: 0.25, webp: 0.17, avif: 0.12, png: 1.2 }[fmt];
        var pw = Math.round(w * dpr), ph = Math.round(h * dpr), est = Math.round(pw * ph * bpp / 1024);
        var o = 'Export width for this slot: ' + pw + ' px' + (ph ? ' × ' + ph + ' px' : '') + ' (CSS width × device pixel ratio).\n';
        if (ph) o += 'Typical ' + fmt.toUpperCase() + ' size at that resolution: roughly ' + est + ' KB (rule of thumb ' + bpp + ' bytes per pixel for photos; real files vary a lot).\n';
        if (sz && bud) { o += '\nYour file ' + sz + ' KB vs budget ' + bud + ' KB: ' + (sz <= bud ? 'within budget ✓' : 'over by ' + (sz - bud) + ' KB — compress or resize') + '\n'; q('[data-m=b]').style.width = Math.min(100, 100 * sz / bud) + '%'; q('[data-m=b]').className = sz > bud ? 'over' : ''; }
        o += '\nsrcset idea: <img src="photo-' + pw + '.' + fmt + '" srcset="photo-' + w + '.' + fmt + ' ' + w + 'w, photo-' + pw + '.' + fmt + ' ' + pw + 'w" sizes="(max-width: ' + w + 'px) 100vw, ' + w + 'px" width="' + w + '"' + (h ? ' height="' + h + '"' : '') + ' loading="lazy" alt="…">';
        out(o);
      });
    },
    'http-header-checker': function () {
      var f = q('form'), m = q('[data-o=msg]'), tb = q('tbody');
      var GOOD = { 'strict-transport-security': 'Forces HTTPS on return visits.', 'content-security-policy': 'Limits where scripts and other resources can load from.', 'x-content-type-options': 'Stops browsers guessing file types (should be nosniff).', 'x-frame-options': 'Stops other sites framing your pages (clickjacking).', 'referrer-policy': 'Controls how much of your URL is sent to other sites.', 'permissions-policy': 'Turns off browser features you do not use.' };
      f.addEventListener('submit', function (e) { e.preventDefault(); var b = f.querySelector('button'); b.disabled = true; m.textContent = 'Fetching headers…'; tb.textContent = '';
        fetch('/api/audit.php', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ action: 'headers', url: v('url'), hp: v('website2'), t: Date.now() - T0 }) })
          .then(function (r) { return r.json(); }).then(function (j) { b.disabled = false;
            if (!j.ok) { m.textContent = j.message || 'Could not check that address.'; return; }
            m.textContent = 'HTTP ' + j.status + ' from ' + j.final_url + (j.hops.length ? ' after ' + j.hops.length + ' redirect(s)' : '') + ' · first byte ' + j.ttfb_ms + ' ms (from our server).';
            var keys = Object.keys(GOOD).concat(Object.keys(j.headers).filter(function (k) { return !GOOD[k]; }));
            keys.forEach(function (k) { var tr = document.createElement('tr'), has = Object.prototype.hasOwnProperty.call(j.headers, k);
              [k, has ? j.headers[k] : (GOOD[k] ? 'Missing' : ''), GOOD[k] ? (has ? '✓ ' : '✕ ') + GOOD[k] : ''].forEach(function (c) { var td = document.createElement('td'); td.textContent = c; tr.appendChild(td); }); tb.appendChild(tr); });
          }, function () { b.disabled = false; m.textContent = 'Network error.'; }); });
    }
  };
  function robotsTest(txt, path, ua) {
    var groups = [], cur = null, last = '';
    txt.split(/\r?\n/).forEach(function (l) { l = l.replace(/#.*/, '').trim(); var m = l.match(/^([A-Za-z-]+)\s*:\s*(.*)$/); if (!m) return; var k = m[1].toLowerCase(), val = m[2].trim();
      if (k === 'user-agent') { if (last !== 'user-agent') { cur = { a: [], r: [] }; groups.push(cur); } cur.a.push(val.toLowerCase()); }
      else if ((k === 'allow' || k === 'disallow') && cur) cur.r.push([k, val]); last = k; });
    var g = groups.filter(function (x) { return x.a.some(function (a) { return a !== '*' && ua.indexOf(a) === 0; }); }); var who = ua;
    if (!g.length) { g = groups.filter(function (x) { return x.a.indexOf('*') >= 0; }); who = '*'; }
    var rules = [].concat.apply([], g.map(function (x) { return x.r; })), best = null;
    rules.forEach(function (r) { if (!r[1]) return; var re = new RegExp('^' + r[1].replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*').replace(/\\\$$/, '$'));
      if (re.test(path) && (!best || r[1].length > best[1].length || (r[1].length === best[1].length && r[0] === 'allow'))) best = r; });
    if (!g.length) return 'No group for this crawler or *: ' + path + ' is ALLOWED.';
    return (best && best[0] === 'disallow' ? 'BLOCKED' : 'ALLOWED') + ' for "' + who + '" group: ' + path + (best ? ' (matched ' + best[0] + ': ' + best[1] + ')' : ' (no rule matched)');
  }
  window.__robotsTest = robotsTest;
  var t = tools[root.getAttribute('data-tool')]; if (t) t();
})();
