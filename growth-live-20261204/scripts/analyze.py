import json,collections,re,csv
D="/workspace/seo-audit-2026-12-04/data"
R=json.load(open(f"{D}/crawl.json")); L=json.load(open(f"{D}/links.json"))
BASE="https://aiuseflow.com"
sm={}
for f in ("sitemap.xml","sitemap-tools.xml","tools-sitemap.xml"):
    for u in re.findall(r"<loc>([^<]+)</loc>",open(f"{D}/{f}.live").read()): sm.setdefault(u,[]).append(f)
def area(u):
    p=u.replace(BASE,"").split("/")
    return p[1] if len(p)>2 else "root"
pages={u:r for u,r in R.items() if r["status"]==200 and "html" in r.get("ctype","")}
print("html 200 pages",len(pages))
def noidx(r): return "noindex" in (r.get("robots","")+r.get("xrobots","")).lower()
ni=[u for u,r in pages.items() if noidx(r)]
print("noindex pages",len(ni), collections.Counter(area(u) for u in ni))
print("noindex in sitemap:",[u for u in ni if u in sm][:30], sum(1 for u in ni if u in sm))
# canonical
def expected(u): return u
cm=[];cmiss=[]
for u,r in pages.items():
    c=r.get("canonical","")
    if not c: cmiss.append(u); continue
    if c!=u and c.rstrip("/")!=u.rstrip("/") : cm.append((u,c))
    elif c!=u: cm.append((u,c))
print("canonical missing",len(cmiss),collections.Counter(area(u) for u in cmiss))
print("canonical != url",len(cm),collections.Counter(area(u) for u,_ in cm))
for x in cm[:25]: print("  ",x)
# sitemap vs crawl
bad_sm=[(u,R[u]["status"] if u in R else None) for u in sm if u not in R or R[u]["status"]!=200]
print("sitemap non-200",len(bad_sm),bad_sm[:20])
ind_not_in_sm=[u for u,r in pages.items() if u not in sm and not noidx(r)]
print("indexable 200 pages not in any sitemap",len(ind_not_in_sm),collections.Counter(area(u) for u in ind_not_in_sm))
# titles/descs
miss_t=[u for u,r in pages.items() if not r.get("title")]
miss_d=[u for u,r in pages.items() if not r.get("desc")]
print("missing title",len(miss_t),collections.Counter(area(u) for u in miss_t))
print("missing desc",len(miss_d),collections.Counter(area(u) for u in miss_d))
long_t=[u for u,r in pages.items() if len(r.get("title",""))>65]; long_d=[u for u,r in pages.items() if len(r.get("desc",""))>160]
short_d=[u for u,r in pages.items() if r.get("desc") and len(r["desc"])<70]
print("title>65",len(long_t),"desc>160",len(long_d),"desc<70",len(short_d))
dt=collections.defaultdict(list); dd=collections.defaultdict(list)
for u,r in pages.items():
    if noidx(r): continue
    if r.get("title"): dt[r["title"]].append(u)
    if r.get("desc"): dd[r["desc"]].append(u)
dup_t={k:v for k,v in dt.items() if len(v)>1}; dup_d={k:v for k,v in dd.items() if len(v)>1}
print("dup titles groups",len(dup_t),"pages",sum(len(v) for v in dup_t.values()))
print("dup desc groups",len(dup_d),"pages",sum(len(v) for v in dup_d.values()))
for k,v in list(dup_t.items())[:8]: print("  T",k[:60],len(v),v[:3])
for k,v in list(dup_d.items())[:8]: print("  D",k[:60],len(v),v[:3])
# h1
h0=[u for u,r in pages.items() if r.get("h1",0)==0]; h2=[u for u,r in pages.items() if r.get("h1",0)>1]
print("h1=0",len(h0),collections.Counter(area(u) for u in h0)); print("h1>1",len(h2),collections.Counter(area(u) for u in h2))
# images
na=[u for u,r in pages.items() if r.get("img_no_alt",0)>0]
print("pages w/ img lacking alt attr",len(na),sum(pages[u]["img_no_alt"] for u in na),collections.Counter(area(u) for u in na))
ea=sum(r.get("img_empty_alt",0) for r in pages.values()); print("empty alt imgs (decorative ok)",ea)
# schema
lb=[u for u,r in pages.items() if r.get("ld_bad",0)>0]; nold=[u for u,r in pages.items() if r.get("ld_blocks",0)==0 and not noidx(r)]
print("ld invalid",len(lb),"no ld",len(nold),collections.Counter(area(u) for u in nold))
# blog post schema types
b=[r for u,r in pages.items() if area(u)=="blog" and u!=BASE+"/blog/"]
print("blog posts",len(b),"with Article/BlogPosting",sum(1 for r in b if re.search("Article|BlogPosting",r.get("ld_types",""))),"with BreadcrumbList",sum(1 for r in b if "BreadcrumbList" in r.get("ld_types","")))
t=[r for u,r in pages.items() if area(u)=="t"]
print("t pages",len(t),"SoftwareApplication",sum(1 for r in t if "SoftwareApplication" in r.get("ld_types","")),"Breadcrumb",sum(1 for r in t if "BreadcrumbList" in r.get("ld_types","")))
# links
inc=collections.Counter(); brk=collections.defaultdict(list); redir=collections.defaultdict(list); httpl=[]
for u,ls in L.items():
    for l in ls:
        n=l["to"]
        if not n: continue
        base=n.split("?")[0]
        if "nofollow" not in l["rel"] and base!=u: inc[base]+=1
        r=R.get(n) or R.get(base)
        if r:
            if r["status"] in (404,410,0): brk[n].append(u)
            elif r["status"]in(301,302,307,308): redir[n].append(u)
        if l["href"].startswith("http://") and "aiuseflow" in l["href"]: httpl.append((u,l["href"]))
print("broken internal link targets",len(brk),{k:len(v) for k,v in list(brk.items())[:10]})
print("redirected link targets",len(redir),"total link instances",sum(len(v) for v in redir.values()))
rl=sorted(redir.items(),key=lambda kv:-len(kv[1]))[:15]
for k,v in rl: print("  ",len(v),k.replace(BASE,""),"->",R[k].get("location","")[:60],"| e.g.",v[0].replace(BASE,""))
print("http:// internal hrefs",len(httpl))
orph=[u for u,r in pages.items() if not noidx(r) and inc[u]==0 and u!=BASE+"/"]
print("orphans (0 dofollow inlinks, indexable)",len(orph),collections.Counter(area(u) for u in orph))
low=[u for u,r in pages.items() if not noidx(r) and inc[u]==1]
print("only 1 inlink",len(low),collections.Counter(area(u) for u in low))
json.dump({"orph":orph,"low":low,"brk":brk,"redir":{k:v for k,v in redir.items()},"inc":inc},open(f"{D}/analysis.json","w"))
