#!/usr/bin/env python3
"""Adds topically similar 'Related guides' links to blog posts so weakly linked posts get >= 3 internal inbound links.
Safe + idempotent: only appends <li> items inside the existing <section class="related"><ul>, only between posts of the same
language, only above a similarity threshold, never more than 2 additions per source post, never duplicates a link.
Usage: python3 auto_related_links.py [--apply] [--min-inbound 3] [--threshold 0.14]"""
import os,re,sys,glob,html,shutil,json,collections
ROOT=os.path.expanduser("~/domains/aiuseflow.com/public_html"); BK=os.path.expanduser("~/aiuseflow_live_backup_20261204_seo")
APPLY="--apply" in sys.argv
arg=lambda n,d:(sys.argv[sys.argv.index(n)+1] if n in sys.argv else d)
MININ=int(arg("--min-inbound",3)); TH=float(arg("--threshold",0.15))
STOP=set("with from that this your what when into about have will more than best guide how pricing price prices plans plan free tier tiers check review reviews tutorial api tool tools today news model models open source launches launch announces billion million deal funding raises round explained works work build builds first agent agents ai new 2026 the and for are not you can its our new use using which their over after before also just they them been were was has all any one out who why get make like need via per vs".split())
posts={}
for f in glob.glob(ROOT+"/blog/*.html"):
    n=os.path.basename(f)
    if n=="index.html": continue
    s=open(f,encoding="utf-8",errors="replace").read()
    if re.search(r'<meta[^>]+name="robots"[^>]+noindex',s): continue
    h=re.search(r"<h1[^>]*>(.*?)</h1>",s,re.S); d=re.search(r'<meta name="description" content="([^"]*)"',s)
    if not h: continue
    title=re.sub(r"<[^>]+>","",h.group(1)).strip()
    lang="hi" if n.startswith("hi-") else "en"
    toks={w for w in re.findall(r"[a-z0-9][a-z0-9.+-]{3,}",(html.unescape(title)+" "+html.unescape(d.group(1) if d else "")).lower()) if w not in STOP}
    rel=re.search(r'<section class="related">(.*?)</section>',s,re.S)
    links=set(re.findall(r'href="/blog/([^"#?]+\.html)"',rel.group(1))) if rel else set()
    allin=set(re.findall(r'href="/blog/([^"#?]+\.html)"',s))
    posts[n]=dict(f=f,s=s,title=title,toks=toks,lang=lang,rel=bool(rel),links=links,allin=allin)
# global nav/footer links appear on most pages: ignore them when counting inbound
freq=collections.Counter(l for p in posts.values() for l in p["allin"])
common={l for l,c in freq.items() if c>len(posts)*0.3}
inb=collections.Counter()
for n,p in posts.items():
    for l in p["allin"]-common:
        if l!=n and l in posts: inb[l]+=1
added=collections.Counter(); plan=collections.defaultdict(list)
sim=lambda a,b:len(a&b)/max(1,len(a|b))
for t in sorted(posts,key=lambda x:inb[x]):
    need=MININ-inb[t]
    if need<=0: continue
    cands=[]
    for s_,p in posts.items():
        if s_==t or p["lang"]!=posts[t]["lang"] or not p["rel"] or t in p["allin"] or added[s_]>=2 or len(p["links"])>=5: continue
        sc=sim(posts[t]["toks"],p["toks"])
        if sc>=TH and len(posts[t]["toks"]&p["toks"])>=2: cands.append((sc,s_))
    for sc,s_ in sorted(cands,reverse=True)[:need]:
        plan[s_].append(t); added[s_]+=1; inb[t]+=1
changed=[]
for s_,ts in plan.items():
    p=posts[s_]; s=p["s"]
    m=re.search(r'(<section class="related">.*?)(</ul>)',s,re.S)
    li="".join(f'<li><a href="/blog/{t}">{posts[t]["title"]}</a></li>' for t in ts)
    new=s[:m.end(1)]+li+s[m.end(1):]
    changed.append((s_,ts))
    if APPLY:
        b=os.path.join(BK,"blog",s_)
        if not os.path.exists(b): os.makedirs(os.path.dirname(b),exist_ok=True); shutil.copy2(p["f"],b)
        st=os.stat(p["f"]); tmp=p["f"]+".seotmp"; open(tmp,"w",encoding="utf-8").write(new); os.chmod(tmp,st.st_mode&0o777); os.replace(tmp,p["f"])
low_before=sum(1 for n in posts if (freq and True) and len([1 for q in posts.values() if n in q["allin"]-common and q is not posts[n]])<MININ)
low_after=sum(1 for n in posts if inb[n]<MININ)
print(("APPLIED" if APPLY else "DRY RUN"),f"posts={len(posts)} source_posts_changed={len(changed)} links_added={sum(len(t) for _,t in changed)} below_{MININ}_before={low_before} below_{MININ}_after={low_after}")
if APPLY:
    open(os.path.join(BK,"changed-files.txt"),"a").write("\n".join("blog/"+s for s,_ in changed)+"\n")
    json.dump(changed,open(os.path.expanduser("~/seo-tools/last-related-links.json"),"w"))
else:
    for s_,ts in list(plan.items())[:int(arg('--show',8))]: print(" ",s_,"->",ts)
