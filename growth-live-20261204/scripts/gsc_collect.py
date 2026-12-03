#!/usr/bin/env python3
"""Map GSC inspect_url result files (ULID-ordered, issued in inspect_list.txt order) to URLs -> data/gsc_inspection.csv"""
import os,re,json,csv,sys
D="/cursor/stores/user/grok-bot/agents/253cfade-a5e1-49cb-be4d-ffab03854140/assets"
OUT="/workspace/seo-audit-2026-12-04/data"
first="01M8YKGNZ9MBMNA6HNTFJ6S1M0.txt"
urls=[u.strip() for u in open(OUT+"/inspect_list.txt") if u.strip()][:31]+[u.strip() for u in open(OUT+"/inspect_list2.txt") if u.strip()]
files=sorted(f for f in os.listdir(D) if f>=first and f.endswith(".txt") and "inspectionResult" in open(f"{D}/{f}").read())
# same-millisecond ULIDs can swap neighbours: repair using the page's own userCanonical
def uc_of(f):
    t=open(f"{D}/{f}").read(); m=re.search(r'"userCanonical":\s*"([^"]*)"',t); return m.group(1).rstrip("/") if m else None
files=list(files)
for i in range(len(files)-1):
    a=uc_of(files[i]); b=uc_of(files[i+1]); ui,uj=urls[i].rstrip("/"),urls[i+1].rstrip("/")
    if (a and a==uj and a!=ui) or (b and b==ui and b!=uj): files[i],files[i+1]=files[i+1],files[i]
rows=[];mism=0
for u,f in zip(urls,files):
    t=open(f"{D}/{f}").read()
    m=re.search(r"\{.*\}",t,re.S)
    try: j=json.loads(m.group(0))["inspectionResult"]
    except Exception as e: rows.append([u,"PARSEERR","","","","","","",f]);continue
    i=j.get("indexStatusResult",{})
    uc=i.get("userCanonical","")
    if uc and uc.rstrip("/")!=u.rstrip("/") and not i.get("googleCanonical"): mism+=1
    rows.append([u,i.get("verdict",""),i.get("coverageState",""),i.get("indexingState",""),i.get("lastCrawlTime",""),i.get("pageFetchState",""),i.get("googleCanonical",""),uc,f])
w=csv.writer(open(OUT+"/gsc_inspection.csv","w",newline=""))
w.writerow(["url","verdict","coverageState","indexingState","lastCrawlTime","pageFetchState","googleCanonical","userCanonical","file"]);w.writerows(rows)
print(len(files),"files",len(urls),"urls; rows",len(rows))
bad=[r[0] for r in rows if r[6] and r[6].rstrip("/")!=r[0].rstrip("/") and r[7].rstrip("/")==r[0].rstrip("/")]
# mapping sanity: userCanonical vs url
mm=[(r[0],r[7]) for r in rows if r[7] and r[7].rstrip("/")!=r[0].rstrip("/")]
print("userCanonical differs from url:",len(mm),mm[:5])
import collections
print(collections.Counter(r[2] for r in rows))
