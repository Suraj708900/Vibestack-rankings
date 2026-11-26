#!/usr/bin/env python3
"""Flo knowledge builder. Reads a site docroot (run on the LIVE docroot) and writes flo-kb.json.
Every price/fact comes from the files; nothing is typed in. Usage: build_kb.py <docroot> <out.json> [builder_js]"""
import re, json, html, os, sys, glob
D = sys.argv[1]; OUT = sys.argv[2]
def rd(p):
    with open(os.path.join(D, p), encoding='utf-8', errors='replace') as f: return f.read()
def ex(p): return os.path.exists(os.path.join(D, p))
def clean(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()
def meta(s, n):
    m = re.search(r'<meta (?:name|property)="%s" content="([^"]*)"' % re.escape(n), s); return html.unescape(m.group(1)).strip() if m else ''
DEFAULT_OG = ('og-default', 'aiuseflow-icon', 'favicon')
def small(path):
    # prefer an existing smaller variant of the same image; only return paths that exist on disk
    if not path: return None
    path = re.sub(r'^https?://(www\.)?aiuseflow\.com', '', path).split('?')[0]
    if not path.startswith('/') or any(d in path for d in DEFAULT_OG): return None
    for a, b in (('-1600.', '-480.'), ('-1600.', '-600.'), ('-1200.', '-600.'), ('-1600.', '-960.'), ('-960.', '-480.')):
        if a in path and ex(path.replace(a, b)[1:]): return path.replace(a, b)
    return path if ex(path[1:]) else None
def ogimg(s): return small(meta(s, 'og:image'))
def title(s):
    m = re.search(r'<title>([^<]*)', s); return html.unescape(m.group(1)).strip() if m else ''
def first_sentence(t, n=220):
    t = t.strip(); m = re.match(r'(.{20,%d}?[.!?])(\s|$)' % n, t); return m.group(1) if m else t[:n].rstrip() + ('…' if len(t) > n else '')
# ---------- products (live products.html JSON-LD + visible cards) ----------
ps = rd('products.html'); products = []; seen = set()
for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', ps, re.S):
    try: j = json.loads(blk)
    except Exception: continue
    stack = [j]
    while stack:
        o = stack.pop()
        if isinstance(o, list): stack.extend(o); continue
        if not isinstance(o, dict): continue
        if o.get('@type') == 'Product' and isinstance(o.get('offers'), dict) and 'checkout' in str(o['offers'].get('url', '')):
            url = o.get('url', ''); pid = re.sub(r'.*/product/([a-z0-9-]+)\.html.*', r'\1', url)
            if pid and pid not in seen:
                seen.add(pid); products.append({'id': pid, 'img': small(o.get('image') if isinstance(o.get('image'), str) else ''), 'name': html.unescape(o['name']), 'inr': o['offers'].get('price'), 'features': html.unescape(o.get('description', '')),
                                                'url': '/product/%s.html' % pid, 'checkout': '/checkout.html?p=%s' % pid})
        for v in o.values():
            if isinstance(v, (dict, list)): stack.append(v)
for p in products:
    m = re.search(r'data-pe-slug="%s".*?<p class="p-hi"[^>]*>(.*?)</p><p class="p-price">(.*?)<span class="sub">(.*?)</span>' % re.escape(p['id']), ps, re.S)
    if m:
        p['short'] = clean(m.group(1)); p['price_text'] = clean(m.group(2)); u = re.search(r'\$(\d+\.\d\d)', m.group(3)); p['usd'] = u.group(1) if u else None
    else:
        p['short'] = first_sentence(p['features']); p['price_text'] = '₹%s' % p['inr']; p['usd'] = None
    assert p['price_text'].replace(',', '').startswith('₹%s' % p['inr']), (p['id'], p['price_text'], p['inr'])
    if ex('product/%s.html' % p['id']):
        s = rd('product/%s.html' % p['id']); p['cat'] = ''
        if not p['usd']:
            u = re.search(r'\$(\d+\.\d\d) USD', s); p['usd'] = u.group(1) if u else None
assert len(products) >= 6, len(products)
idx = rd('index.html')
k = idx.find('class="showcase p-teaser"')
homepage_products = re.findall(r'<h3><a href="/products.html#([a-z0-9-]+)">', idx[k:k + 30000]) if k >= 0 else []
pt = re.search(r'<section class="showcase p-teaser">.*?<p class="sub">(.*?)</p>', idx, re.S); payment = clean(pt.group(1)) if pt else ''
# ---------- FAQs (buying, downloads, site) ----------
faqs = []; fq = set()
for f in ['faq.html', 'index.html', 'products.html', 'checkout.html', 'contact.html'] + sorted(glob.glob(os.path.join(D, 'product', '*.html'))):
    f = os.path.relpath(f, D) if os.path.isabs(f) else f
    if not ex(f): continue
    s = rd(f)
    for q, a in re.findall(r'<summary[^>]*>(.*?)</summary>(.*?)</details>', s, re.S):
        q = clean(q); a = clean(a)
        if len(q) < 8 or len(a) < 15 or q.lower() in fq or 'setup code' in q.lower(): continue
        fq.add(q.lower()); faqs.append({'q': q, 'a': a[:600], 'src': '/' + f.replace('index.html', '')})
# ---------- editor's picks ----------
picks = []
t = idx.find('<section id="trending"')
if t >= 0:
    te = idx.index('</section>', t)
    picks = [{'name': html.unescape(n), 'url': u, 'desc': html.unescape(d)} for u, n, d in re.findall(r'<h3><a href="([^"]+)">([^<]+)</a></h3><p class="sub l1">([^<]*)', idx[t:te])]
# ---------- every tool page ----------
tools = []
for f in sorted(glob.glob(os.path.join(D, 't', '*.html'))) + sorted(glob.glob(os.path.join(D, 'tools', '*.html'))):
    rel = os.path.relpath(f, D)
    if rel.endswith('index.html'): continue
    s = open(f, encoding='utf-8', errors='replace').read()
    if 'noindex' in (meta(s, 'robots') or '') and rel.startswith('tools/'): continue
    nm = re.split(r'\s*[:|–—]\s*', title(s))[0].strip()
    if not nm or nm.lower() in ('moved', 'redirecting') or 'http-equiv="refresh"' in s[:3000]: continue
    c = re.search(r'"applicationCategory":\s*"([^"]*)"', s)
    slug = os.path.basename(rel)[:-5]
    img = None
    for cand in ('/img/tools/%s-logo.webp' % slug, '/img/photos/b-%s-480.webp' % slug):
        if ex(cand[1:]): img = cand; break
    img = img or ogimg(s)
    tools.append({'name': re.sub(r'\s+Review$', '', nm), 'url': '/' + rel, 'cat': html.unescape(c.group(1)) if c else '', 'desc': first_sentence(meta(s, 'description')), 'img': img})
# ---------- newest batch ----------
newest = {'date': None, 'count': None, 'items': []}
if ex('recently-added.html'):
    ra = rd('recently-added.html')
    batches = []
    for day in re.findall(r'<section class="rec-day"><h2>([^<]+)</h2>(.*?)</section>', ra, re.S):
        g = re.search(r'<div class="rec-grp" data-k="tool"><h3>([^<]+)</h3>(.*?)</div>', day[1], re.S)
        if g:
            items = [{'name': html.unescape(n), 'url': u, 'date': day[0]} for u, n in re.findall(r'<a class="card g-li" href="(/t/[^"]+)"><b>([^<]+)</b>', g.group(2)) if ex(u[1:])]
            batches.append((day[0], clean(g.group(1)), items))
    if batches:
        allit = []
        for b in batches:
            allit += b[2]
            if len(allit) >= 6: break
        newest = {'date': batches[0][0], 'count': batches[0][1], 'items': allit[:6]}
# ---------- main pages ----------
PAGES = [('home', 'index.html', '/', 'home homepage aiuseflow about site'), ('directory', 'directory/index.html', '/directory/', 'directory categories browse all tools'),
 ('compare', 'compare.html', '/compare.html', 'compare comparison side by side vs versus'), ('playground', 'ai-playground.html', '/ai-playground', 'playground demo try ai image voice ocr chat free demos'),
 ('free-tools', 'free-tools.html', '/free-tools.html', 'free tools free ai tools'), ('agent-skills', 'agent-skills/index.html', '/agent-skills/', 'skills skill mcp'),
 ('blog', 'blog/index.html', '/blog/', 'blog guides articles news'), ('newsletter', 'newsletter/index.html', '/newsletter/', 'newsletter weekly email subscribe stack'),
 ('contact', 'contact.html', '/contact.html', 'contact email reach support message'), ('about', 'about.html', '/about.html', 'about who runs owner team suraj'),
 ('privacy', 'privacy.html', '/privacy.html', 'privacy data cookies personal'), ('terms', 'terms.html', '/terms.html', 'terms conditions legal'),
 ('refund', 'refund.html', '/refund.html', 'refund refunds cancellation money back return'), ('faq', 'faq.html', '/faq.html', 'faq questions'),
 ('products', 'products.html', '/products.html', 'products shop store kits courses'), ('recent', 'recently-added.html', '/recently-added.html', 'recently added new tools latest'),
 ('submit', 'submit.html', '/submit.html', 'submit list my tool add tool listing'), ('advertise', 'advertise.html', '/advertise.html', 'advertise sponsor featured promote ads'),
 ('trending', 'trending.html', '/trending.html', 'trending popular'), ('ai-solutions', 'index.html', '/#ai-solutions-business', 'ai solutions business chatbot automation lead custom services')]
pages = []
for key, f, url, kw in PAGES:
    if not ex(f): continue
    s = rd(f); d = meta(s, 'description'); tt = title(s)
    if key == 'ai-solutions':
        m = re.search(r'<section class="ai-sol".*?</section>', s, re.S)
        if not m: continue
        sec = m.group(0); tt = clean(re.search(r'<h2[^>]*>(.*?)</h2>', sec, re.S).group(1)); d = clean(re.search(r'<p class="ai-sol-sub"[^>]*>(.*?)</p>', sec, re.S).group(1)) if 'ai-sol-sub' in sec else ''
        cards = [clean(x) for x in re.findall(r'<h3[^>]*>(.*?)</h3>', sec, re.S)]; d = (d + ' Services: ' + ', '.join(cards) + '.').strip()
    pages.append({'key': key, 'title': tt, 'desc': d, 'url': url, 'kw': kw, 'img': ogimg(s)})
c = rd('contact.html'); emails = sorted(set(re.findall(r'mailto:([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+)', c)))
# ---------- blog posts ----------
blog = []
for f in sorted(glob.glob(os.path.join(D, 'blog', '*.html'))):
    rel = os.path.relpath(f, D)
    if rel.endswith('index.html'): continue
    s2 = open(f, encoding='utf-8', errors='replace').read()
    if 'noindex' in meta(s2, 'robots') or 'http-equiv="refresh"' in s2[:3000]: continue
    tt = re.sub(r'\s*[|·]\s*AIUseFlow.*$', '', title(s2)).strip()
    if tt: blog.append({'title': tt, 'url': '/' + rel, 'desc': first_sentence(meta(s2, 'description'), 200), 'img': ogimg(s2)})
# ---------- homepage rankings (category sections) ----------
rankings = []
for sid, h2, body in re.findall(r'<section class="showcase" id="(sc-[a-z0-9-]+)"><h2[^>]*>(.*?)</h2>(.*?)</section>', idx, re.S):
    items = [{'name': html.unescape(n), 'url': u} for u, n in re.findall(r'<h3><a href="([^"]+)">([^<]+)</a></h3>', body)][:5]
    more = re.search(r'<a href="(/directory/[^"]+)"', body)
    rankings.append({'id': sid, 'title': clean(h2), 'items': items, 'more': more.group(1) if more else '/directory/'})
# ---------- full-site page index (everything else) ----------
site = []
skipdirs = ('preview', 't', 'tools', 'blog', 'product', 'assets', 'api', 'img', 'node_modules', 'public_html')
for r, ds, fs in os.walk(D):
    rr = os.path.relpath(r, D)
    if rr != '.' and (rr.split(os.sep)[0] in skipdirs or rr.startswith('.')): ds[:] = []; continue
    for fn in fs:
        if not fn.endswith('.html') or fn.startswith('google'): continue
        rel = os.path.normpath(os.path.join(rr, fn)); s2 = open(os.path.join(r, fn), encoding='utf-8', errors='replace').read()
        if 'noindex' in meta(s2, 'robots') or 'http-equiv="refresh"' in s2[:3000]: continue
        tt = re.sub(r'\s*[|·]\s*AIUseFlow.*$', '', title(s2)).strip()
        if not tt: continue
        u = '/' + rel.replace('index.html', '') if rel != 'index.html' else '/'
        site.append({'title': tt, 'url': u, 'desc': first_sentence(meta(s2, 'description'), 200)})
# ---------- builder (facts asserted against the live builder JS) ----------
bjs = sys.argv[3] if len(sys.argv) > 3 else sorted(glob.glob(os.path.join(D, 'assets', 'site-builder', 'site-builder-*.js')))[-1]
sb = open(bjs, encoding='utf-8').read()
def fact(text, *needles):
    for n in needles: assert n in sb, n
    return text
builder = {'title': re.search(r'id="auf-sb-title">([^<]+)<', sb).group(1), 'url': '/#auf-site-builder', 'facts': [
    fact('You describe the website you want and it builds an instant layout preview in your browser from templates.', 'is a layout preview built from your description'),
    fact('You can download the result as a zip with HTML pages, CSS, robots.txt, sitemap.xml and a 404 page.', 'robots.txt generated from this layout preview', 'sitemaps.org'),
    fact('It checks the generated HTML, robots.txt, sitemap.xml and JSON-LD (Site Health).', 'Site Health checked the generated HTML')],
  'limits': [fact('It is a layout preview, not a published or hosted website.', 'not a published site'),
    fact('Forms and buttons in the preview do not send or store anything, and it cannot take orders or bookings.', 'does not send or store anything', 'cannot take orders', 'nothing is reserved or paid for'),
    fact('It uses placeholder text and layout blocks, not real photos or reviews.', 'These are layout blocks, not stock photos', 'not a real review'),
    fact('It does not load Google Maps or any map API.', 'does not load Google Maps')]}
kb = {'built_from': os.path.abspath(D), 'products': products, 'homepage_products': homepage_products, 'payment': payment, 'faqs': faqs, 'picks': picks,
      'tools': tools, 'newest': newest, 'blog': blog, 'rankings': rankings, 'site': site, 'pages': pages, 'contact': {'emails': emails, 'url': '/contact.html'}, 'builder': builder,
      'links': {'products': '/products.html', 'directory': '/directory/', 'recent': '/recently-added.html', 'contact': '/contact.html', 'builder': '/#auf-site-builder', 'faq': '/faq.html'}}
with open(OUT, 'w', encoding='utf-8') as f: json.dump(kb, f, ensure_ascii=False, separators=(',', ':'))
print('products', len(products), [(p['name'], p['price_text'], p['usd']) for p in products])
print('blog', len(blog), 'rankings', [r['title'] for r in rankings], 'site', len(site), 'img tools', sum(1 for t in tools if t['img']), 'img products', sum(1 for p in products if p['img']));print('home', homepage_products, 'faqs', len(faqs), 'picks', len(picks), 'tools', len(tools), 'newest', newest['date'], len(newest['items']), 'pages', [p['key'] for p in pages], 'emails', emails, 'bytes', os.path.getsize(OUT))
