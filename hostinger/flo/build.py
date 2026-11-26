#!/usr/bin/env python3
"""Build Flo knowledge JSON from real preview site files (src/ pulled from the preview at build time).
Never types prices: every price comes from products.html / homepage cards / product pages."""
import re, json, html, hashlib, os, sys
SRC = '/workspace/flo/src'
def rd(p): return open(os.path.join(SRC, p), encoding='utf-8').read()
def clean(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
idx = rd('index.html'); prod = rd('products.html')
# 1) catalogue from products.html
cat = re.findall(r"\['([a-z0-9-]+)','([^']+)',(\d+),'([^']+)','([^']*)','[^']*'\]", prod)
assert len(cat) >= 6, cat
products = []
for pid, name, inr, ccat, desc in cat:
    p = {'id': pid, 'name': html.unescape(name), 'inr': int(inr), 'cat': ccat, 'desc': html.unescape(desc), 'url': '/product/%s.html' % pid, 'list': '/products.html#%s' % pid}
    pp = os.path.join(SRC, 'product', pid + '.html')
    if os.path.exists(pp):
        s = open(pp, encoding='utf-8').read()
        m = re.search(r'\$(\d+\.\d\d) USD', s); p['usd'] = m.group(1) if m else None
        md = re.search(r'<meta name="description" content="([^"]*)"', s); p['long'] = html.unescape(md.group(1)) if md else ''
    else:
        p['url'] = p['list']
    products.append(p)
byid = {p['id']: p for p in products}
# 2) homepage products row (price text incl. unit) — must agree with catalogue
k = idx.index('class="showcase p-teaser"')
home = re.findall(r'<h3><a href="/products.html#([a-z0-9-]+)">([^<]+)</a></h3><p class="p-price">([^<]*)<span class="sub">([^<]*)', idx[k:k + 20000])
homepage_products = []
for pid, name, ptxt, sub in home:
    p = byid[pid]; ptxt = re.sub(r'\s+', ' ', ptxt).strip()
    assert ptxt.startswith('₹%d' % p['inr']), (pid, ptxt, p['inr'])
    p['price_text'] = ptxt; homepage_products.append(pid)
    m = re.search(r'\$(\d+\.\d\d)', sub)
    if m: p['usd'] = m.group(1)
for p in products:
    p.setdefault('price_text', '₹%d' % p['inr'])
payment = clean(re.search(r'<section class="showcase p-teaser">.*?<p class="sub">(.*?)</p>', idx, re.S).group(1))
# 3) editor's picks
t = idx.index('<section id="trending"'); te = idx.index('</section>', t)
picks = [{'name': html.unescape(n), 'url': u, 'desc': html.unescape(d)} for u, n, d in re.findall(r'<h3><a href="([^"]+)">([^<]+)</a></h3><p class="sub l1">([^<]*)', idx[t:te])]
for m, pk in zip(re.findall(r'<span class="tag[^"]*">([^<]+)</span>', idx[t:te])[:0], picks): pass
# 4) newest tools: recently-added.html, newest day that has a tool group
ra = rd('recently-added.html')
newest = {'date': None, 'count': None, 'items': []}; tools = []
for day in re.findall(r'<section class="rec-day"><h2>([^<]+)</h2>(.*?)</section>', ra, re.S):
    g = re.search(r'<div class="rec-grp" data-k="tool"><h3>([^<]+)</h3>(.*?)</div>', day[1], re.S)
    if not g: continue
    items = [{'name': html.unescape(n), 'url': u, 'desc': html.unescape(d)} for u, n, d in re.findall(r'<a class="card g-li" href="(/t/[^"]+)"><b>([^<]+)</b><span class="sub">([^<]*)</span>', g.group(2))]
    if newest['date'] is None:
        newest = {'date': day[0], 'count': clean(g.group(1)), 'items': items[:6]}
    tools += items
have = set(open(os.path.join(SRC, 't-list.txt')).read().split())
tools = [x for x in tools if x['url'][3:] in have]
newest['items'] = [x for x in newest['items'] if x['url'][3:] in have]
# 5) builder facts, each asserted against the builder source
sb = open('/workspace/news-1600/wt/hostinger/site-builder/src/site-builder.js', encoding='utf-8').read()
def fact(text, *needles):
    for n in needles: assert n in sb, n
    return text
builder = {'title': re.search(r'id="auf-sb-title">([^<]+)<', sb).group(1), 'url': '/#auf-site-builder', 'facts': [
    fact('You describe the website you want and it builds an instant layout preview in your browser from templates.', 'is a layout preview built from your description'),
    fact('You can download the result as a zip with HTML pages, CSS, robots.txt, sitemap.xml and a 404 page.', 'robots.txt generated from this layout preview', 'sitemaps.org'),
    fact('It checks the generated HTML, robots.txt, sitemap.xml and JSON-LD (Site Health).', 'Site Health checked the generated HTML'),
], 'limits': [
    fact('It is a layout preview, not a published or hosted website.', 'not a published site'),
    fact('Forms and buttons in the preview do not send or store anything, and it cannot take orders or bookings.', 'does not send or store anything', 'cannot take orders', 'nothing is reserved or paid for'),
    fact('It uses placeholder text and layout blocks, not real photos or reviews.', 'These are layout blocks, not stock photos', 'not a real review'),
    fact('It does not load Google Maps or any map API.', 'does not load Google Maps'),
]}
kb = {'built_from': 'preview site files', 'products': products, 'homepage_products': homepage_products, 'payment': payment,
      'picks': picks, 'newest': newest, 'tools': tools, 'slugs': sorted(x[:-5] for x in have if x.endswith('.html')), 'builder': builder,
      'links': {'products': '/products.html', 'directory': '/directory/', 'recent': '/recently-added.html', 'contact': '/contact.html', 'builder': '/#auf-site-builder'}}
os.makedirs('release', exist_ok=True)
open('release/flo-kb.json', 'w').write(json.dumps(kb, ensure_ascii=False, indent=0))
print('products', len(products), 'home', homepage_products, 'picks', [p['name'] for p in picks], 'newest', newest['date'], [x['name'] for x in newest['items']], 'tools', len(tools))
print({p['id']: (p['price_text'], p.get('usd')) for p in products})
