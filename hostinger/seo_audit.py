#!/usr/bin/env python3
"""Sitewide SEO audit of a built web root. Usage: seo_audit.py <public_html> [base] [--json out.json]
Prints a PASS/FAIL checklist with counts; exit code 1 if any check fails."""
import os,re,sys,json,html,collections,urllib.parse
P=sys.argv[1]; BASE=(sys.argv[2] if len(sys.argv)>2 and not sys.argv[2].startswith('--') else 'https://aiuseflow.com').rstrip('/')
ht=open(os.path.join(P,'.htaccess')).read()
RED={}  # path -> target (from simple RewriteRule ... [R=301])
for m in re.finditer(r'^RewriteRule \^([a-z0-9/-]+)(\(\\\.html\)\?)?\$ (https://aiuseflow\.com)?(/[^ ]*) \[R=301',ht,re.M):
    src=m.group(1).replace('\\',''); RED['/'+src+('.html' if m.group(2) else '')]=m.group(4)
    if m.group(2): RED['/'+src]=m.group(4)
RED.update({'/category.html':'/','/privacy.html':'/privacy','/terms.html':'/terms','/refund.html':'/refund','/disclaimer.html':'/disclaimer','/login.html':'/login','/signup.html':'/signup','/account.html':'/account','/privacy-policy':'/privacy'})
NOIDX_EXPECT={'login.html','signup.html','account.html','checkout.html','admin-orders.html','admin-stats.html','admin-promos.html','404.html','thanks.html'}
def resolve(path):
    """Return ('ok'|'redirect'|'broken', file) for an internal URL path, mimicking .htaccess."""
    path=urllib.parse.unquote(path.split('#')[0].split('?')[0]) or '/'
    if path in RED: return 'redirect',RED[path]
    if re.match(r'^/(go|api)/',path): return 'ok',None
    f=os.path.join(P,path.lstrip('/'))
    if path.endswith('/'): return ('ok',f+'index.html') if os.path.exists(f+'index.html') else ('broken',None)
    if os.path.isfile(f): return 'ok',f
    if os.path.isdir(f) and os.path.exists(f+'/index.html'): return 'ok',f+'/index.html'
    if os.path.isfile(f+'.html'): return 'ok',f+'.html'
    if path=='/deals': return 'ok',None
    return 'broken',None
pages={}
for dp,ds,fs in os.walk(P):
    ds[:]=[d for d in ds if d not in ('api','vendor','img','assets','data')]
    for f in fs:
        if f.endswith('.html') and not re.match(r'google[0-9a-f]+\.html$',f):
            rel=os.path.relpath(os.path.join(dp,f),P).replace(os.sep,'/'); pages[rel]=open(os.path.join(dp,f),encoding='utf-8',errors='replace').read()
R=collections.OrderedDict(); DET={}
def chk(name,bad,total,detail=None):
    R[name]=(len(bad) if isinstance(bad,(list,set,dict)) else bad,total); DET[name]=(sorted(bad)[:12] if isinstance(bad,(list,set)) else bad) if detail is None else detail
def ldobjs(s):
    out=[];errs=0
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        try:
            o=json.loads(m.group(1).replace('<\\/','</'))
            for x in (o.get('@graph',[o]) if isinstance(o,dict) else o): out.append(x)
        except Exception: errs+=1
    return out,errs
idx={}; sitemap_set=set(); 
sm=open(os.path.join(P,'sitemap.xml')).read(); sm_urls=re.findall(r'<loc>([^<]+)</loc>',sm); sm_lm=re.findall(r'<lastmod>([^<]+)</lastmod>',sm)
B=collections.defaultdict(list)
titles=collections.defaultdict(list); descs=collections.defaultdict(list)
links_total=0; img_total=0
for rel,s in pages.items():
    if '/'+rel in RED: continue
    hd=s[:s.find('</head>')] if '</head>' in s else s
    noidx=bool(re.search(r'<meta name="robots" content="[^"]*noindex',hd))
    indexable=not noidx
    body=s[s.find('<body'):]
    main=(re.search(r'<main[^>]*>(.*)</main>',s,re.S) or [None,body])[1]
    if rel in NOIDX_EXPECT and not noidx: B['noindex on private pages'].append(rel)
    if not re.search(r'<html[^>]* lang="[a-z]',s): B['lang attribute'].append(rel)
    if 'name="viewport"' not in hd: B['viewport meta'].append(rel)
    h1=len(re.findall(r'<h1[\s>]',body))
    if h1!=1: B['exactly one H1'].append(f'{rel}({h1})')
    lv=[int(x) for x in re.findall(r'<h([1-6])[\s>]',main)]; prev=1 if h1 else 0; skip=False
    for x in lv:
        if x>prev+1: skip=True
        prev=x
    if skip: B['heading order (no skipped levels)'].append(rel)
    for im in (re.findall(r'<img\b[^>]*>',s) if not rel.startswith('admin') else []):
        img_total+=1
        if not re.search(r'\salt=',im): B['alt attribute on every <img>'].append(rel)
        if not (re.search(r'\swidth=',im) and re.search(r'\sheight=',im)): B['img width/height set'].append(rel)
        if 'loading=' not in im and 'fetchpriority=high' not in im: B['img lazy-loading (or eager hero)'].append(rel)
    t=re.search(r'<title>(.*?)</title>',s,re.S); t=html.unescape(t.group(1)).strip() if t else ''
    d=re.search(r'<meta name="description" content="([^"]*)"',hd); d=html.unescape(d.group(1)) if d else ''
    c=re.search(r'<link rel="canonical" href="([^"]+)"',hd); c=c.group(1) if c else ''
    if indexable:
        if not t: B['title present'].append(rel)
        titles[t].append(rel); descs[d].append(rel)
        if len(t)>60: B['title <= 60 chars'].append(f'{rel}({len(t)})')
        if not (70<=len(d)<=165): B['meta description 70-165 chars'].append(f'{rel}({len(d)})')
        self_ok={BASE+'/'+rel, BASE+'/'+rel[:-len('index.html')] if rel.endswith('index.html') else None, BASE+'/'+rel[:-5]}
        if not c: B['canonical present (indexable)'].append(rel)
        elif c not in self_ok: B['canonical self-referencing on aiuseflow.com'].append(f'{rel}->{c}')
        for k in ('og:title','og:description','og:url','og:image'):
            if f'property="{k}"' not in hd: B['Open Graph tags (title/desc/url/image)'].append(rel); break
        for k in ('twitter:card','twitter:title','twitter:description','twitter:image'):
            if f'name="{k}"' not in hd: B['Twitter card tags'].append(rel); break
        for m in re.finditer(r'<meta (?:property|name)="(?:og:url|og:image|twitter:image)" content="([^"]+)"',hd):
            if not m.group(1).startswith(BASE+'/'): B['OG/Twitter URLs absolute on aiuseflow.com'].append(rel); break
        if c and c not in sm_urls: B['sitemap covers every indexable page'].append(c)
    objs,errs=ldobjs(s)
    if errs: B['JSON-LD parses'].append(rel)
    types={o.get('@type') for o in objs if isinstance(o,dict)}
    if rel.startswith('blog/') and rel!='blog/index.html':
        art=[o for o in objs if o.get('@type') in ('BlogPosting','Article')]
        if not art or not all(re.search(r'T\d\d:\d\d:\d\d[+-]\d\d:\d\d$',str(art[0].get(k,''))) for k in ('datePublished','dateModified')) or not art[0].get('image') or not art[0].get('publisher',{}).get('logo'):
            B['BlogPosting schema with tz dates, image, publisher logo'].append(rel)
    if re.match(r'(blog/|tools/|t/|category/|compare/|deals/[a-z])',rel) and indexable and 'BreadcrumbList' not in types: B['BreadcrumbList on content pages'].append(rel)
    if re.search(r'<h2[^>]*>(FAQ|Frequently asked)',s) and 'FAQPage' not in types and indexable: B['FAQPage where a FAQ section exists'].append(rel)
    if 'FAQPage' in types and not re.search(r'>(FAQ|Frequently asked)',s): B['FAQPage only with visible FAQ'].append(rel)
    if re.search('vibestack',s,re.I): B["zero 'VibeStack' in HTML"].append(rel)
    for m in re.finditer(r'<a\b[^>]*\shref="([^"]+)"',body):
        h=html.unescape(m.group(1))
        if h.startswith(BASE): h=h[len(BASE):] or '/'
        if not h.startswith('/') or h.startswith('//') or '${' in h or "'+" in h: continue
        links_total+=1
        st,tg=resolve(h)
        if st=='broken': B['internal links: 0 broken'].append(f'{rel} -> {h}')
        elif st=='redirect': B['internal links: none via redirects (clean URLs)'].append(f'{rel} -> {h}')
        if re.search(r'/index\.html($|[?#])',h): B['internal links: none via redirects (clean URLs)'].append(f'{rel} -> {h}')
home=pages.get('index.html','')
ho,_=ldobjs(home); ht_={o.get('@type') for o in ho}
ws=[o for o in ho if o.get('@type')=='WebSite']
if not ('Organization' in ht_ and ws and ws[0].get('potentialAction',{}).get('@type')=='SearchAction'): B['home: Organization + WebSite + SearchAction'].append('index.html')
for u in sm_urls:
    path=u[len(BASE):] if u.startswith(BASE) else u
    st,f=resolve(path)
    if st!='ok' or not f: B['sitemap: only 200, non-redirect URLs'].append(u); continue
    if not f.endswith('.html'): continue
    rel=os.path.relpath(f,P).replace(os.sep,'/'); s=pages.get(rel,'')
    if re.search(r'<meta name="robots" content="[^"]*noindex',s[:s.find('</head>')]) or rel in NOIDX_EXPECT: B['sitemap: excludes noindex'].append(u)
if len(set(sm_urls))!=len(sm_urls): B['sitemap: no duplicate URLs'].append('dupes')
if not all(re.match(r'\d{4}-\d\d-\d\d$',x) for x in sm_lm) or len(sm_lm)!=len(sm_urls): B['sitemap: lastmod on every URL'].append('lastmod')
dt=[(k,v) for k,v in titles.items() if len(v)>1]; dd=[(k,v) for k,v in descs.items() if len(v)>1 and k]
rb=open(os.path.join(P,'robots.txt')).read()
rbad=[x for x in ['Disallow: /api/','Disallow: /_data/','Disallow: /admin-orders.html',f'Sitemap: {BASE}/sitemap.xml'] if x not in rb]
if re.search(r'^Disallow: /\s*$',rb,re.M): rbad.append('blocks all')
for x in ['/login','/signup','/account','/checkout']:
    if re.search(r'^Disallow: '+re.escape(x),rb,re.M): rbad.append('blocks noindexed '+x)
hbad=[x for x in ['mod_deflate','DEFLATE','mod_brotli','Cache-Control "public, max-age=31536000, immutable"','max-age=2592000','ErrorDocument 404'] if x not in ht]
key='4bc94dce2e8b15bfe59f1ffa5e81787b'; kok=os.path.exists(os.path.join(P,key+'.txt')) and open(os.path.join(P,key+'.txt')).read().strip()==key
n=len(pages); idxn=sum(1 for r,s in pages.items() if not re.search(r'<meta name="robots" content="[^"]*noindex',s[:s.find('</head>')]))
order=['exactly one H1','heading order (no skipped levels)','alt attribute on every <img>','img width/height set','img lazy-loading (or eager hero)','lang attribute','viewport meta',
 'title present','title <= 60 chars','meta description 70-165 chars','canonical present (indexable)','canonical self-referencing on aiuseflow.com','Open Graph tags (title/desc/url/image)','Twitter card tags','OG/Twitter URLs absolute on aiuseflow.com',
 'noindex on private pages','home: Organization + WebSite + SearchAction','BlogPosting schema with tz dates, image, publisher logo','BreadcrumbList on content pages','FAQPage where a FAQ section exists','FAQPage only with visible FAQ','JSON-LD parses',
 'internal links: 0 broken','internal links: none via redirects (clean URLs)','sitemap covers every indexable page','sitemap: only 200, non-redirect URLs','sitemap: excludes noindex','sitemap: no duplicate URLs','sitemap: lastmod on every URL',"zero 'VibeStack' in HTML"]
fails=0
print(f'Audit of {P}: {n} HTML pages ({idxn} indexable), {links_total} internal links, {img_total} <img>, sitemap {len(sm_urls)} URLs\n')
def line(name,bad,detail):
    global fails
    ok=bad==0; fails+=0 if ok else 1
    print(f'[{"PASS" if ok else "FAIL"}] {name}: {bad} issue(s)'+('' if ok else f'  e.g. {detail}'))
for k in order:
    v=B.get(k,[]); line(k,len(set(v)),sorted(set(v))[:6])
line('unique titles (indexable)',len(dt),[(k[:50],v[:3]) for k,v in dt[:5]])
line('unique meta descriptions (indexable)',len(dd),[(k[:50],v[:3]) for k,v in dd[:5]])
line('robots.txt allows crawl, blocks /api/ /_data/ admin, Sitemap line',len(rbad),rbad)
line('.htaccess compression + caching + 404',len(hbad),hbad)
line('IndexNow key file at root',0 if kok else 1,'missing')
print(f'\n{fails} check(s) failing')
if '--json' in sys.argv: json.dump({k:sorted(set(v)) for k,v in B.items()},open(sys.argv[sys.argv.index('--json')+1],'w'),indent=1)
sys.exit(1 if fails else 0)
