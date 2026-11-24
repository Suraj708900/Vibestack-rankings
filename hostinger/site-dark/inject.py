"""Inject the site-wide dark theme into preview HTML (one pass, idempotent). Usage: inject.py SRC_DIR OUT_DIR"""
import os,re,sys,hashlib,shutil
src,out=sys.argv[1],sys.argv[2]
css=open(os.path.join(os.path.dirname(__file__),'site-dark.css')).read()
h=hashlib.sha256(css.encode()).hexdigest()[:12]; name=f'site-dark-{h}.css'
os.makedirs(f'{out}/assets/site-dark',exist_ok=True); open(f'{out}/assets/site-dark/{name}','w').write(css)
SKIP_DIRS={'admin','seo-final-qa-20261109T115031Z','smart-tools-v4','products-pricing-v1','blog-editorial-20261102','professional-home-v4',
 'checkout-repair-v1','google-signin-v1','products-smart-v1','blog-drafts','api','bot','public_html','.private','audit-shots','v2','assets','_data'}
SKIP_FILES={'products.html','google90f201efb6ea8dc1.html'}
TAG=f'<link rel="stylesheet" href="/assets/site-dark/{name}" data-site-dark><script>(function(d){{d.classList.add("sd-dark");d.dataset.theme="dark";new MutationObserver(function(){{if(d.dataset.theme!=="dark")d.dataset.theme="dark"}}).observe(d,{{attributes:true,attributeFilter:["data-theme"]}})}})(document.documentElement)</script>'
done=[];skipped=[]
for root,dirs,files in os.walk(src):
    rel=os.path.relpath(root,src)
    top=rel.split(os.sep)[0]
    if top in SKIP_DIRS or top.startswith('admin'): dirs[:]=[];continue
    for f in files:
        if not f.endswith('.html'): continue
        r=os.path.normpath(os.path.join(rel,f))
        if r in SKIP_FILES or f.startswith('admin'): skipped.append((r,'excluded'));continue
        p=os.path.join(root,f); s=open(p,encoding='utf-8',errors='surrogateescape').read()
        if 'data-site-dark' in s: s=re.sub(r'<link rel="stylesheet" href="/assets/site-dark/[^"]+" data-site-dark><script>.*?</script>','',s)
        if s.count('</head>')<1: skipped.append((r,'no </head>'));continue
        i=s.index('</head>'); s=s[:i]+TAG+s[i:]
        s=re.sub(r'<html\b([^>]*)>',lambda m:'<html'+(re.sub(r'class="','class="sd-dark ',m.group(1)) if 'class="' in m.group(1) else m.group(1)+' class="sd-dark"')+'>',s,count=1)
        o=os.path.join(out,r); os.makedirs(os.path.dirname(o),exist_ok=True)
        open(o,'w',encoding='utf-8',errors='surrogateescape').write(s); done.append(r)
from collections import Counter
c=Counter(d.split('/')[0] if '/' in d else '(root)' for d in done)
print(name,len(done),dict(c)); print('skipped',skipped)
open(f'{out}/../manifest.txt','w').write('\n'.join(done))
