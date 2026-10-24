#!/usr/bin/env python3
"""Hostinger build only: final SEO normalisation on the dist web root, then sitemap.xml + robots.txt.
Usage: seo_pass.py <public_html> <lastmod_store.json> <base>
- title guard (<=60: drop the ' · Site' suffix when too long), og/twitter image fallback, noindex on private pages
- removes merged-duplicate stub pages (the 301s live in .htaccess)
- sitemap: only indexable pages (no noindex, no refresh stubs, self canonical); lastmod = date the page's main content last changed (hash store)"""
import os,re,sys,json,hashlib,datetime,html
P,STORE,BASE=sys.argv[1],sys.argv[2],sys.argv[3].rstrip('/')
SITE='AIUseFlow'; TODAY=datetime.date.today().isoformat()
NOINDEX={'login.html','signup.html','account.html','checkout.html','admin-orders.html','admin-stats.html','admin-promos.html','404.html','thanks.html','category.html'}
REDIRECTED=set()
ht=open(os.path.join(P,'.htaccess')).read()
for m in re.finditer(r'^RewriteRule \^((?:compare|t)/[a-z0-9-]+)\(\\\.html\)\?\$',ht,re.M): REDIRECTED.add(m.group(1)+'.html')
removed=0
for r in sorted(REDIRECTED):
    f=os.path.join(P,r)
    if os.path.exists(f): os.remove(f); removed+=1
store=json.load(open(STORE)) if os.path.exists(STORE) else {}
urls=[]; fixed={'title':0,'ogimg':0,'noindex':0}
def main_hash(s):
    m=re.search(r'<main[^>]*>(.*)</main>',s,re.S); t=m.group(1) if m else s
    t=re.sub(r'<script.*?</script>','',t,flags=re.S); t=re.sub(r'\?v=[0-9a-f]+','',t)
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
    hd=re.search(r'<title>(.*?)</title>',s,re.S); d=re.search(r'<meta name="description" content="([^"]*)"',s)
    return hashlib.sha1(((hd.group(1) if hd else '')+'|'+(d.group(1) if d else '')+'|'+t).encode()).hexdigest()[:16]
for dp,ds,fs in os.walk(P):
    ds[:]=[d for d in ds if d not in ('api','vendor','data','img','assets')]
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(dp,f); rel=os.path.relpath(p,P).replace(os.sep,'/'); s=open(p,encoding='utf-8',errors='surrogateescape').read(); o=s
        if re.match(r'google[0-9a-f]+\.html$',f) or 'http-equiv="refresh"' in s: continue
        # title guard
        m=re.search(r'<title>(.*?)</title>',s,re.S)
        if m:
            t=html.unescape(m.group(1)).strip()
            if len(t)>60:
                for suf in (' · '+SITE,' | '+SITE,' - '+SITE):
                    if t.endswith(suf): t=t[:-len(suf)]; break
                s=s.replace(m.group(0),'<title>'+html.escape(t,quote=False)+'</title>',1); fixed['title']+=1
        # every Hostinger link goes through the tracked referral redirect /go/hostinger
        def _hg(m):
            a=re.sub(r'href="https?://(?:www\.)?hostinger\.[a-z.]+[^"]*"','href="/go/hostinger"',m.group(0))
            a=re.sub(r'\srel="[^"]*"','',a); a=re.sub(r'\starget="[^"]*"','',a)
            return a[:-1]+' target="_blank" rel="sponsored nofollow noopener">'
        s=re.sub(r'<a\s[^>]*href="https?://(?:www\.)?hostinger\.[a-z.]+[^"]*"[^>]*>',_hg,s); fixed['hostinger']=fixed.get('hostinger',0)+(s.count('/go/hostinger')-o.count('/go/hostinger'))
        head_end=s.find('</head>')
        # tool pages (/t/) must stay indexable (owner approved 2026-10-24): strip any robots noindex
        if rel.startswith('t/'):
            s2=re.sub(r'<meta name="robots" content="[^"]*noindex[^"]*">','',s[:head_end])
            if s2!=s[:head_end]: s=s2+s[head_end:]; fixed['t_indexable']=fixed.get('t_indexable',0)+1
            head_end=s.find('</head>')
        # noindex
        if rel in NOINDEX and 'name="robots"' not in s[:head_end]:
            s=s.replace('</head>','<meta name="robots" content="noindex, follow"></head>',1); fixed['noindex']+=1
        # og/twitter image fallback
        if '<meta property="og:title"' in s and 'og:image' not in s[:s.find('</head>')]:
            img=BASE+'/img/og-default.png'
            s=s.replace('</head>',f'<meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}"></head>',1); fixed['ogimg']+=1
        if s!=o: open(p,'w',encoding='utf-8',errors='surrogateescape').write(s)
        hd=s[:s.find('</head>')]
        if re.search(r'<meta name="robots" content="[^"]*noindex',hd) or rel in NOINDEX or rel in REDIRECTED: continue
        c=re.search(r'<link rel="canonical" href="([^"]+)"',hd)
        if not c: continue
        loc=c.group(1)
        self_url=BASE+'/'+rel
        variants={self_url,self_url[:-len('index.html')] if rel.endswith('index.html') else self_url,self_url[:-5] if rel.endswith('.html') else self_url}
        if loc not in variants: continue
        h=main_hash(s); prev=store.get(loc)
        lm=prev[1] if prev and prev[0]==h else TODAY
        store[loc]=[h,lm]; urls.append((loc,lm))
urls.sort(key=lambda x:(x[0]!=BASE+'/',x[0].count('/'),x[0]))
open(os.path.join(P,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n' for u,d in urls)+'</urlset>\n')
keep={u for u,_ in urls}; store={k:v for k,v in store.items() if k in keep}
json.dump(store,open(STORE,'w'),indent=0,sort_keys=True)
rb=open(os.path.join(P,'robots.txt')).read()
assert f'Sitemap: {BASE}/sitemap.xml' in rb and 'Disallow: /api/' in rb and 'Disallow: /_data/' in rb, 'robots.txt incomplete'
key='4bc94dce2e8b15bfe59f1ffa5e81787b'; kf=os.path.join(P,key+'.txt')
if not os.path.exists(kf) or open(kf).read().strip()!=key: open(kf,'w').write(key)
bad=[]
for dp,ds,fs in os.walk(P):
    for f in fs:
        if f.endswith(('.html','.js','.json','.txt','.xml','.css','.webmanifest','.svg')):
            q=os.path.join(dp,f)
            if re.search(rb'vibestack',open(q,'rb').read(),re.I): bad.append(os.path.relpath(q,P))
print(f'seo_pass: removed {removed} redirect stubs, fixes {fixed}, sitemap {len(urls)} urls, vibestack-leftovers {len(bad)} {bad[:5]}')
