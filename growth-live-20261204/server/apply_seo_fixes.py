#!/usr/bin/env python3
"""Surgical SEO fixes for aiuseflow.com (run on the Hostinger box). Idempotent; backs up each file before writing.
Usage: python3 apply_seo_fixes.py [--apply]   (default = dry run, prints what would change)"""
import os,re,sys,json,shutil,glob,html
ROOT=os.path.expanduser("~/domains/aiuseflow.com/public_html")
BK=os.path.expanduser("~/aiuseflow_live_backup_20261204_seo")
APPLY="--apply" in sys.argv
BASE="https://aiuseflow.com"
changed=[]; 
def rd(rel): return open(os.path.join(ROOT,rel),encoding="utf-8").read()
def wr(rel,new,why):
    old=rd(rel)
    if old==new: return False
    changed.append((rel,why))
    if APPLY:
        b=os.path.join(BK,rel)
        if not os.path.exists(b):
            os.makedirs(os.path.dirname(b),exist_ok=True); shutil.copy2(os.path.join(ROOT,rel),b)
        p=os.path.join(ROOT,rel); st=os.stat(p)
        tmp=p+".seotmp"; open(tmp,"w",encoding="utf-8").write(new); os.chmod(tmp,st.st_mode&0o777); os.replace(tmp,p)
    return True
E=lambda s:html.escape(s,quote=True)
LD=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'

# P1 product stubs: no <head>, description, canonical, OG, schema -> full valid head + Product JSON-LD (visible price only)
for f in sorted(glob.glob(ROOT+"/product/*.html")):
    rel=os.path.relpath(f,ROOT); s=rd(rel)
    if 'rel="canonical"' in s or not s.startswith("<!doctype html><meta charset"): continue
    slug=os.path.basename(rel)[:-5]
    m=re.search(r"<title>(.*?)</title>",s); h1=re.search(r"<h1[^>]*>(.*?)</h1>",s); pd=re.search(r"</h1><p>(.*?)</p>",s); pr=re.search(r"Buy now: ₹([\d,]+) / \$([\d.]+)",s)
    css=re.search(r'<link rel="stylesheet" href="[^"]+">',s) or re.match("",""); mi=s.find("<main")
    if not(m and h1 and pd and pr and mi>0): print("SKIP stub",rel); continue
    inr=int(pr.group(1).replace(",","")); usd=float(pr.group(2)); name=html.unescape(h1.group(1)); url=f"{BASE}/product/{slug}.html"
    desc=html.unescape(pd.group(1)).rstrip(".")+f". Digital product by AIUseFlow, ₹{inr} / ${usd:.2f} USD."
    ld={"@context":"https://schema.org","@type":"Product","name":name,"description":desc,"url":url,"sku":slug,"brand":{"@type":"Brand","name":"AIUseFlow"},
        "offers":[{"@type":"Offer","priceCurrency":"INR","price":inr,"availability":"https://schema.org/InStock","url":f"{BASE}/checkout.html?p={slug}"},
                  {"@type":"Offer","priceCurrency":"USD","price":usd,"availability":"https://schema.org/InStock","url":f"{BASE}/checkout.html?p={slug}"}]}
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Products","item":BASE+"/products.html"},{"@type":"ListItem","position":2,"name":name,"item":url}]}
    t=m.group(1)
    head=('<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      f'<title>{t}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">'
      f'<meta property="og:type" content="product"><meta property="og:site_name" content="AIUseFlow"><meta property="og:title" content="{t}"><meta property="og:description" content="{E(desc)}">'
      f'<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/og-default.png"><meta property="og:locale" content="en_US">'
      f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}/img/og-default.png">'
      f'{css.group(0)}<script type="application/ld+json" id="p-ld">{json.dumps(ld,ensure_ascii=False)}</script>{LD(bc)}</head><body>')
    wr(rel,head+s[mi:].rstrip()+"</body></html>\n","product stub: head, description, canonical, OG/Twitter, Product+Breadcrumb JSON-LD")

# P2 blog posts without BreadcrumbList
for f in sorted(glob.glob(ROOT+"/blog/*.html")):
    rel=os.path.relpath(f,ROOT); s=rd(rel)
    if "BreadcrumbList" in s or '"@type": "BlogPosting"' not in s and '"@type":"BlogPosting"' not in s: continue
    h=re.search(r"<h1[^>]*>(.*?)</h1>",s,re.S); 
    if not h: continue
    name=html.unescape(re.sub(r"<[^>]+>","",h.group(1))).strip(); url=f"{BASE}/blog/{os.path.basename(rel)}"
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Blog","item":BASE+"/blog/"},{"@type":"ListItem","position":3,"name":name,"item":url}]}
    m=re.search(r'<script type="application/ld\+json">.*?</script>',s,re.S)
    if m: wr(rel,s[:m.end()]+LD(bc)+s[m.end():],"blog: add BreadcrumbList")

# P3 /t/floot, /t/klap
for slug,nm in (("floot","Floot"),("klap","Klap")):
    rel=f"t/{slug}.html"; s=rd(rel); n=s
    if "BreadcrumbList" not in n:
        bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Directory","item":BASE+"/directory/"},{"@type":"ListItem","position":3,"name":nm,"item":f"{BASE}/t/{slug}.html"}]}
        m=re.search(r'<script type="application/ld\+json">.*?</script>',n,re.S); n=n[:m.end()]+LD(bc)+n[m.end():]
    if slug=="klap":
        n=n.replace('"name": "Klap: AI Video Clipping Tool | AIUseFlow"','"name": "Klap"')
        d=re.search(r'<meta name="description" content="([^"]*)"',n).group(1); t=re.search(r"<title>(.*?)</title>",n).group(1)
        extra=""
        if 'property="og:image"' not in n: extra+=f'<meta property="og:image" content="{BASE}/img/og-default.png">'
        if 'name="twitter:card"' not in n: extra+=f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{BASE}/img/og-default.png">'
        if 'property="og:description"' not in n: extra+=f'<meta property="og:description" content="{d}">'
        if extra:
            m=re.search(r'<meta property="og:type"[^>]*>',n); n=n[:m.end()]+extra+n[m.end():]
    wr(rel,n,f"/t/{slug}: BreadcrumbList"+(", og:image/twitter, schema name" if slug=="klap" else ""))

# P4 long titles
def retitle(rel,old,new,why):
    s=rd(rel)
    if f"<title>{old}</title>" in s: wr(rel,s.replace(f"<title>{old}</title>",f"<title>{new}</title>",1),why)
retitle("blog/freelance-invoice-pdf-checklist.html","Create a Freelance Invoice PDF: Fields, Totals and Final Checks | AIUseFlow","Create a Freelance Invoice PDF: Fields, Totals and Final Checks","title <=65 chars")
retitle("blog/make-photo-50kb-without-losing-readability.html","How to Make a Photo Under 50KB Without Losing Readability | AIUseFlow","How to Make a Photo Under 50KB Without Losing Readability","title <=65 chars")
retitle("blog/merge-pdf-files-correct-order-checklist.html","Merge PDF Files in the Right Order: A Practical Checklist | AIUseFlow","Merge PDF Files in the Right Order: A Practical Checklist","title <=65 chars")
retitle("blog/ai-news-2026-11-03.html","AI News Today, 3 November 2026: India, US, UK, China, Japan, Korea","AI News Today, 3 Nov 2026: India, US, UK, China, Japan, Korea","title <=65 chars")

# P5 duplicate title/description category/app-builders vs blog/best-ai-app-builders
rel="category/app-builders.html"; s=rd(rel)
OT="Best AI App Builders 2026: Lovable vs Bolt vs Replit vs v0"; NT="AI App Builders Ranked 2026: Lovable, Bolt, Replit, v0"
OD="Best AI app builders in 2026, ranked: Lovable, Bolt, Replit and v0. Which to pick for prototypes, full-stack apps or UI, with honest verdicts and pricing notes."
ND="Ranked list of AI app builders in 2026: Lovable, Bolt, Replit and v0, with pricing notes and a short verdict for each. See our full comparison guide for details."
if OT in s: wr(rel,s.replace(OT,NT).replace(OD,ND),"category/app-builders: unique title and description (was duplicate of blog/best-ai-app-builders)")

# P6 site-map.html: crawlable list of all agent skills + link to it
rel="site-map.html"; s=rd(rel)
if 'id="agent-skills"' not in s:
    items=[]
    for d in sorted(glob.glob(ROOT+"/agent-skills/*/index.html")):
        sl=os.path.basename(os.path.dirname(d)); x=open(d,encoding="utf-8").read(4000)
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex',x): continue
        t=re.search(r"<title>(.*?)(?: \| AIUseFlow)?</title>",x)
        if t: items.append(f'<li><a href="/agent-skills/{sl}/">{t.group(1)}</a></li>')
    sec='<section id="agent-skills"><h2>Agent Skills</h2><ul>\n<li><a href="/agent-skills/">Agent Skills directory</a></li>\n'+"\n".join(items)+"\n</ul>\n</section>"
    n=s.replace("</section></main>","</section>"+sec+"</main>",1)
    n=n.replace('<a href="#ai">Ai</a>','<a href="#agent-skills">Agent Skills</a> <a href="#ai">Ai</a>',1)
    wr(rel,n,f"site-map: add Agent Skills section ({len(items)} links)")
# link site-map from the agent-skills hub
rel="agent-skills/index.html"; s=rd(rel)
if "/site-map.html#agent-skills" not in s:
    m=re.search(r'(<p>Find ready-made SKILL\.md skills.*?</p>)',s)
    if m: wr(rel,s[:m.end()]+'<p><a href="/site-map.html#agent-skills">Browse all agent skills as a plain list</a></p>'+s[m.end():],"agent-skills hub: crawlable link to full skill list")

# P7 robots.txt sitemap line
rel="robots.txt"; s=rd(rel)
if "sitemap-agent-skills.xml" not in s: wr(rel,s.rstrip("\n")+"\nSitemap: https://aiuseflow.com/sitemap-agent-skills.xml\n","robots: add agent-skills sitemap")

# P8 .htaccess: /tools/klap.html duplicate -> /t/klap.html (one-hop 301)
rel=".htaccess"; s=rd(rel); anchor="RewriteRule ^t/wellsaid(\\.html)?$ https://aiuseflow.com/t/wellsaid-labs.html [R=301,L]\n"
rule="RewriteRule ^tools/klap(\\.html)?$ https://aiuseflow.com/t/klap.html [R=301,L]\n"
if rule not in s and anchor in s: wr(rel,s.replace(anchor,anchor+rule,1),"htaccess: 301 /tools/klap.html -> /t/klap.html")

# P9 agent-skills titles > 70 chars: drop the " | AIUseFlow" suffix (page names stay unique)
for f in sorted(glob.glob(ROOT+"/agent-skills/*/index.html")):
    rel=os.path.relpath(f,ROOT); s=rd(rel); m=re.search(r"<title>(.*?)</title>",s)
    if m and len(html.unescape(m.group(1)))>70 and m.group(1).endswith(" | AIUseFlow"):
        wr(rel,s.replace(m.group(0),"<title>"+m.group(1)[:-len(" | AIUseFlow")]+"</title>",1),"agent-skills: title <=70 chars")

print(("APPLIED" if APPLY else "DRY RUN"),len(changed),"file changes")
import collections
for k,v in collections.Counter(w for _,w in changed).items(): print(f"  {v:4d}  {k}")
if APPLY: open(os.path.join(BK,"changed-files.txt"),"a").write("\n".join(r for r,_ in changed)+"\n")
json.dump(changed,open("/tmp/apply_seo_changed.json","w"))
