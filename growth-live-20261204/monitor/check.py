#!/usr/bin/env python3
"""AIUseFlow SEO monitor: reads a GSC inspection CSV + crawls the live sitemaps, writes a dated report.

  python3 check.py                         # inspection CSV (default path) + full crawl of every sitemap URL
  python3 check.py --max-urls 300          # quicker sample crawl
  python3 check.py --csv my.csv --no-crawl # only summarise the CSV (and diff vs the previous report)

Crawl checks (per URL): HTTP status, redirect, X-Robots-Tag / meta robots noindex, canonical (present, https, self),
title (missing/short/long/duplicate), meta description (missing/short/long/duplicate), exactly one <h1>, JSON-LD parses,
<img> without alt attribute, broken internal links (checked once each, HEAD->GET), sitemap hygiene
(duplicates across sitemaps, non-200 or noindex URLs listed, robots.txt references). Stdlib only (Python 3.8+).
Exit code: 0 = no critical issues, 1 = critical issues found (see report)."""
import argparse,csv,collections,concurrent.futures as cf,datetime,json,os,re,sys,time,urllib.parse,urllib.request,urllib.error,html
HERE=os.path.dirname(os.path.abspath(__file__))
UA="AIUseFlow-SEO-Monitor/1.0 (+https://aiuseflow.com)"
ap=argparse.ArgumentParser()
ap.add_argument("--base",default="https://aiuseflow.com")
ap.add_argument("--csv",default="/workspace/seo-audit-2026-12-04/data/gsc_inspection.csv")
ap.add_argument("--out",default=os.path.join(HERE,"reports"))
ap.add_argument("--max-urls",type=int,default=0,help="0 = all sitemap URLs")
ap.add_argument("--workers",type=int,default=6)
ap.add_argument("--no-crawl",action="store_true")
ap.add_argument("--check-links",type=int,default=150,help="pages whose internal links are verified (0=skip)")
a=ap.parse_args()
BASE=a.base.rstrip("/"); today=datetime.date.today().isoformat()
os.makedirs(a.out,exist_ok=True)

def get(url,method="GET",timeout=25,body=True):
    req=urllib.request.Request(url,method=method,headers={"User-Agent":UA,"Accept-Encoding":"identity"})
    class NoRedir(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*x,**k): return None
    op=urllib.request.build_opener(NoRedir)
    try:
        r=op.open(req,timeout=timeout); data=r.read(2_000_000) if body else b""
        return r.status,dict(r.headers),data
    except urllib.error.HTTPError as e:
        return e.code,dict(e.headers),(e.read(200_000) if body else b"")
    except Exception as e:
        return 0,{},str(e).encode()

issues=collections.defaultdict(list)   # type -> [(url,detail)]
def add(t,u,d=""): issues[t].append((u,d))
CRIT={"http-error","noindex-in-sitemap","non-200-in-sitemap","url-in-multiple-sitemaps","canonical-not-self","missing-title","sitemap-fetch-failed","broken-internal-link","robots-blocks-all","jsonld-invalid"}

# ---- 1. GSC CSV summary
gsc={}
if os.path.exists(a.csv):
    rows=list(csv.DictReader(open(a.csv)))
    gsc["total"]=len(rows); gsc["by_state"]=dict(collections.Counter(r["coverageState"] or "unknown" for r in rows))
    gsc["by_area"]={}
    for r in rows:
        p=r["url"].replace(BASE,"").split("/"); ar=p[1] if len(p)>2 else "root"
        gsc["by_area"].setdefault(ar,collections.Counter())[r["coverageState"] or "unknown"]+=1
    gsc["by_area"]={k:dict(v) for k,v in gsc["by_area"].items()}
    gsc["not_indexed"]=[r["url"] for r in rows if r["coverageState"] not in ("Submitted and indexed","Indexed, not submitted in sitemap")]
else: gsc["error"]=f"CSV not found: {a.csv}"

# ---- 2. sitemaps + robots
crawl={}; sm_urls={}
if not a.no_crawl:
    st,h,b=get(BASE+"/robots.txt"); robots=b.decode("utf8","replace")
    if re.search(r"(?im)^\s*disallow:\s*/\s*$",robots.split("User-agent:")[1] if "User-agent:" in robots else ""): add("robots-blocks-all",BASE+"/robots.txt","Disallow: / for all agents")
    sitemaps=re.findall(r"(?im)^\s*sitemap:\s*(\S+)",robots) or [BASE+"/sitemap.xml"]
    for s in sitemaps:
        st,h,b=get(s)
        if st!=200: add("sitemap-fetch-failed",s,f"HTTP {st}"); continue
        sm_urls[s]=re.findall(r"<loc>\s*([^<\s]+)\s*</loc>",b.decode("utf8","replace"))
    seen={}
    for s,us in sm_urls.items():
        for u in us:
            u=html.unescape(u)
            if u in seen and seen[u]!=s: add("url-in-multiple-sitemaps",u,f"{seen[u]} + {s}")
            seen.setdefault(u,s)
    urls=list(seen)
    if a.max_urls: urls=urls[:a.max_urls]
    # ---- 3. crawl pages
    def check(u):
        st,h,b=get(u)
        if st==0: time.sleep(2); st,h,b=get(u)
        r={"url":u,"status":st,"loc":h.get("Location","")}
        if st!=200: return r
        t=b.decode("utf8","replace"); r["html"]=t
        r["xrobots"]=h.get("X-Robots-Tag","")
        return r
    t0=time.time()
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for r in ex.map(check,urls): crawl[r["url"]]=r
    titles=collections.defaultdict(list); descs=collections.defaultdict(list)
    norm=lambda x:urllib.parse.urldefrag(x)[0].rstrip("/")
    for u,r in crawl.items():
        if r["status"]!=200: add("non-200-in-sitemap",u,f"HTTP {r['status']} {r.get('loc','')}".strip()); continue
        t=r.pop("html"); head=t[:60000]
        if "noindex" in r["xrobots"].lower(): add("noindex-in-sitemap",u,"X-Robots-Tag")
        for m in re.finditer(r"<meta\b[^>]*>",head,re.I):
            if re.search(r"name=[\"'](robots|googlebot)[\"']",m.group(0),re.I) and re.search(r"noindex",m.group(0),re.I): add("noindex-in-sitemap",u,"meta robots")
        c=re.search(r"<link\b[^>]*rel=[\"']canonical[\"'][^>]*>",head,re.I); ch=re.search(r"href=[\"']([^\"']+)",c.group(0)).group(1) if c else ""
        if not ch: add("missing-canonical",u)
        elif norm(html.unescape(ch))!=norm(u) : add("canonical-not-self",u,ch)
        elif not ch.startswith("https://"): add("canonical-not-https",u,ch)
        tt=re.search(r"<title[^>]*>(.*?)</title>",head,re.S|re.I); title=html.unescape(re.sub(r"\s+"," ",tt.group(1))).strip() if tt else ""
        if not title: add("missing-title",u)
        else:
            titles[title].append(u)
            if len(title)>70: add("title-too-long",u,f"{len(title)} chars")
            if len(title)<15: add("title-too-short",u,title)
        dm=re.search(r"<meta\b[^>]*name=[\"']description[\"'][^>]*>",head,re.I); desc=""
        if dm:
            cm=re.search(r"content=\"([^\"]*)\"|content='([^']*)'",dm.group(0)); desc=html.unescape((cm.group(1) or cm.group(2) or "") if cm else "").strip()
        if not desc: add("missing-meta-description",u)
        else:
            descs[desc].append(u)
            if len(desc)<50: add("meta-description-too-short",u,f"{len(desc)} chars")
            if len(desc)>200: add("meta-description-too-long",u,f"{len(desc)} chars")
        n1=len(re.findall(r"<h1\b",t,re.I))
        if n1!=1: add("h1-count-not-1",u,f"{n1} h1")
        for m in re.finditer(r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>",t,re.S|re.I):
            try: json.loads(m.group(1))
            except Exception as e: add("jsonld-invalid",u,str(e)[:80])
        for im in re.findall(r"<img\b[^>]*>",t,re.I):
            if not re.search(r"\balt\s*=",im,re.I): add("img-missing-alt-attribute",u,im[:90])
        r["links"]=set()
        for hr in re.findall(r"<a\b[^>]*\bhref=[\"']([^\"'#]+)",t,re.I):
            hr=html.unescape(hr)
            if hr.startswith(("mailto:","tel:","javascript:","data:")): continue
            full=urllib.parse.urljoin(u,hr)
            if full.startswith(BASE) and not re.search(r"/(go|api|preview|_data)/|\.(png|jpe?g|webp|svg|pdf|zip|css|js)(\?|$)",full): r["links"].add(full.split("#")[0])
    for k,us in titles.items():
        if len(us)>1: add("duplicate-title",us[0],f"{len(us)} pages share: {k[:70]} | e.g. {us[1]}")
    for k,us in descs.items():
        if len(us)>1: add("duplicate-meta-description",us[0],f"{len(us)} pages share: {k[:70]} | e.g. {us[1]}")
    # ---- 4. internal links (verify each unique link once, from a sample of pages)
    if a.check_links:
        pool=[u for u,r in crawl.items() if r.get("links")][:a.check_links]; targets={}
        for u in pool:
            for l in crawl[u]["links"]: targets.setdefault(l,u)
        def chk(l):
            s,h,_=get(l,"HEAD",body=False)
            if s in (0,405,403,501): s,h,_=get(l,"GET",body=False)
            return l,s,h.get("Location","")
        with cf.ThreadPoolExecutor(a.workers) as ex:
            for l,s,loc in ex.map(chk,list(targets)):
                if s==404 or s>=500 or s==0: add("broken-internal-link",targets[l],f"{l} -> HTTP {s}")
                elif s in (301,302,307,308): add("internal-link-redirects",targets[l],f"{l} -> {s} {loc}")
    crawl_meta={"urls":len(urls),"seconds":round(time.time()-t0)}
else: crawl_meta={}

# ---- 5. report
prev=sorted(f for f in os.listdir(a.out) if f.startswith("seo-report-") and f.endswith(".json") and not f.startswith(f"seo-report-{today}"))
prevd=json.load(open(os.path.join(a.out,prev[-1]))) if prev else None
summary={t:len(v) for t,v in sorted(issues.items())}
rep={"date":today,"base":BASE,"gsc":gsc,"crawl":crawl_meta,"issue_counts":summary,"issues":{t:v[:200] for t,v in issues.items()}}
json.dump(rep,open(os.path.join(a.out,f"seo-report-{today}.json"),"w"),indent=1)
L=[f"# SEO report {today} ({BASE})",""]
if "by_state" in gsc:
    L+=["## Google index status (from inspection CSV)",f"Inspected URLs: {gsc['total']}"]+[f"- {k}: {v}" for k,v in sorted(gsc["by_state"].items(),key=lambda x:-x[1])]
    if prevd and "by_state" in prevd.get("gsc",{}): L+=["",f"Change vs {prevd['date']}: "+", ".join(f"{k} {gsc['by_state'].get(k,0)-prevd['gsc']['by_state'].get(k,0):+d}" for k in sorted(set(gsc['by_state'])|set(prevd['gsc']['by_state'])))]
else: L.append(f"GSC CSV: {gsc.get('error')}")
if crawl_meta:
    L+=["",f"## Crawl ({crawl_meta['urls']} sitemap URLs in {crawl_meta['seconds']}s)","",("| issue | count | severity |","|---|---|---|")[0],"|---|---|---|"]
    L+=[f"| {t} | {n} | {'CRITICAL' if t in CRIT else 'warning'} |" for t,n in summary.items()] or ["| none | 0 | ok |"]
    for t,v in sorted(issues.items(),key=lambda x:(x[0] not in CRIT,x[0])):
        L+=["",f"### {t} ({len(v)})"]+[f"- {u} {d}".rstrip() for u,d in v[:25]]+([f"- ... {len(v)-25} more (see JSON)"] if len(v)>25 else [])
open(os.path.join(a.out,f"seo-report-{today}.md"),"w").write("\n".join(L)+"\n")
crit=sum(n for t,n in summary.items() if t in CRIT)
print("\n".join(L[:40])); print(f"\nreport: {a.out}/seo-report-{today}.md  critical_issues={crit}")
sys.exit(1 if crit else 0)
