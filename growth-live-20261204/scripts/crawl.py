#!/usr/bin/env python3
"""Live crawler: seeds = sitemaps + disk html list + homepage; follows internal links (BFS).
Records status/canonical/robots/title/desc/h1/img alt/schema per URL. Read-only."""
import re, sys, json, csv, time, html as H
from urllib.parse import urljoin, urlparse, urldefrag
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE="https://aiuseflow.com"
D="/workspace/seo-audit-2026-12-04/data"
SKIP_PREFIX=("/preview","/_data","/api/","/go/","/.private","/bot/","/public_html","/workspace","/_bak","/tmp/","/v2/","/admin/")
S=requests.Session(); S.headers["User-Agent"]="AIUseFlow-SEO-Audit/1.0 (+owner-authorized)"
adapter=requests.adapters.HTTPAdapter(pool_connections=20,pool_maxsize=20); S.mount("https://",adapter)

def disk_url(p):
    if p=="index.html": return BASE+"/"
    if p.endswith("/index.html"): return BASE+"/"+p[:-10]
    return BASE+"/"+p

def seeds():
    out=[BASE+"/"]
    for f in ("sitemap.xml","sitemap-tools.xml","tools-sitemap.xml"):
        out+=re.findall(r"<loc>([^<]+)</loc>",open(f"{D}/{f}.live").read())
    for p in open(f"{D}/disk-html.txt").read().split("\n"):
        if p.strip(): out.append(disk_url(p.strip()))
    return list(dict.fromkeys(out))

def meta(t,name=None,prop=None):
    k,v=("name",name) if name else ("property",prop)
    for pat in (rf'<meta\b[^>]*{k}=["\']{re.escape(v)}["\'][^>]*content=["\']([^"\']*)["\']', rf'<meta\b[^>]*content=["\']([^"\']*)["\'][^>]*{k}=["\']{re.escape(v)}["\']'):
        m=re.search(pat,t,re.I)
        if m: return H.unescape(m.group(1)).strip()
    return None

def fetch(u):
    r={"url":u}
    try:
        resp=S.get(u,timeout=25,allow_redirects=False)
    except Exception as e:
        r.update(status=0,error=str(e)[:80]); return r,[]
    r["status"]=resp.status_code
    r["location"]=resp.headers.get("Location","")
    r["xrobots"]=resp.headers.get("X-Robots-Tag","")
    r["ctype"]=resp.headers.get("Content-Type","")
    r["lastmod_hdr"]=resp.headers.get("Last-Modified","")
    links=[]
    if resp.status_code==200 and "html" in r["ctype"]:
        t=resp.text
        m=re.search(r"<title[^>]*>([\s\S]*?)</title>",t,re.I)
        r["title"]=H.unescape(re.sub(r"\s+"," ",m.group(1))).strip() if m else ""
        r["desc"]=meta(t,name="description") or ""
        r["robots"]=meta(t,name="robots") or ""
        m=re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)["\']',t,re.I) or re.search(r'<link\b[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\']canonical["\']',t,re.I)
        r["canonical"]=m.group(1).strip() if m else ""
        r["h1"]=len(re.findall(r"<h1\b",t,re.I))
        imgs=re.findall(r"<img\b[^>]*>",t,re.I)
        r["imgs"]=len(imgs)
        r["img_no_alt"]=sum(1 for i in imgs if not re.search(r'\salt=',i,re.I))
        r["img_empty_alt"]=sum(1 for i in imgs if re.search(r'\salt=(""|\'\')',i,re.I))
        lds=re.findall(r'<script[^>]*application/ld\+json[^>]*>([\s\S]*?)</script>',t,re.I)
        bad=0; types=[]
        for b in lds:
            try:
                o=json.loads(b)
                def w(x):
                    if isinstance(x,dict):
                        ty=x.get("@type")
                        if ty: types.extend(ty if isinstance(ty,list) else [ty])
                        for v in x.values(): w(v)
                    elif isinstance(x,list):
                        for v in x: w(v)
                w(o)
            except Exception: bad+=1
        r["ld_blocks"]=len(lds); r["ld_bad"]=bad; r["ld_types"]="|".join(sorted(set(types)))
        r["og_image"]=1 if meta(t,prop="og:image") else 0
        r["lang"]=1 if re.search(r"<html[^>]*\slang=",t,re.I) else 0
        r["viewport"]=1 if meta(t,name="viewport") else 0
        r["og_title"]=1 if meta(t,prop="og:title") else 0
        r["img_alt_text"]=sum(1 for i in imgs if re.search(r"\salt=[\"\'][^\"\']+[\"\']",i,re.I))
        r["tw_card"]=1 if meta(t,name="twitter:card") else 0
        r["ahrefs"]=1 if "analytics.ahrefs.com" in t else 0
        r["words"]=len(re.sub(r"<[^>]+>"," ",re.sub(r"<(script|style)[\s\S]*?</\1>","",t,flags=re.I)).split())
        for a in re.finditer(r"<a\b([^>]*)>",t,re.I):
            at=a.group(1)
            h=re.search(r'href\s*=\s*["\']([^"\']*)["\']',at,re.I)
            if not h: continue
            rel=re.search(r'rel\s*=\s*["\']([^"\']*)["\']',at,re.I)
            links.append((h.group(1),(rel.group(1).lower() if rel else "")))
    return r,links

def norm(base,href):
    href=href.strip()
    if not href or href.startswith(("mailto:","tel:","javascript:","#","data:")): return None
    u=urldefrag(urljoin(base,href))[0]
    p=urlparse(u)
    if p.netloc not in ("aiuseflow.com","www.aiuseflow.com"): return None
    if p.scheme=="http" or p.netloc.startswith("www"): pass
    path=p.path or "/"
    if any(path.startswith(x) for x in SKIP_PREFIX): return None
    if re.search(r"\.(png|jpe?g|webp|gif|svg|css|js|json|xml|txt|ico|woff2?|pdf|zip|mp4|md|avif)$",path,re.I): return None
    return f"{BASE}{path}"+(("?"+p.query) if p.query else "")

def main():
    queue=seeds(); seen=set(queue); results={}; linkmap={}
    print("seeds",len(queue),flush=True)
    t0=time.time()
    with ThreadPoolExecutor(14) as ex:
        while queue:
            batch=queue; queue=[]
            futs={ex.submit(fetch,u):u for u in batch}
            for f in as_completed(futs):
                r,links=f.result(); u=r["url"]; results[u]=r
                outl=[]
                for h,rel in links:
                    n=norm(u,h)
                    outl.append({"href":h,"to":n,"rel":rel})
                    if n and n not in seen:
                        seen.add(n); queue.append(n)
                linkmap[u]=outl
            print(f"done {len(results)} queue {len(queue)} {time.time()-t0:.0f}s",flush=True)
    json.dump(results,open(f"{D}/crawl.json","w"))
    json.dump(linkmap,open(f"{D}/links.json","w"))
    cols=["url","status","location","xrobots","robots","canonical","title","desc","h1","imgs","img_no_alt","img_empty_alt","ld_blocks","ld_bad","ld_types","og_image","og_title","lang","viewport","img_alt_text","tw_card","ahrefs","words","lastmod_hdr","ctype","error"]
    with open(f"{D}/crawl.csv","w",newline="") as fh:
        w=csv.DictWriter(fh,cols,extrasaction="ignore"); w.writeheader()
        for u in sorted(results): w.writerow(results[u])
    print("DONE",len(results))
main()
