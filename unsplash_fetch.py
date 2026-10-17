#!/usr/bin/env python3
"""Build-time Unsplash photo fetcher (run BEFORE build.py; make_dist.sh calls it when UNSPLASH_ACCESS_KEY is set).

For blog posts, the tutorials hub and category pages that lack a good (unique, topical) image, it searches the Unsplash API,
picks an unused landscape photo, downloads it once, converts it to WebP (480/960/1600, 16:9) in img/photos/us-<id>-*.webp,
and triggers the photo's download_location endpoint (required by the Unsplash API guidelines) exactly once per photo used.

- Key: read only from env UNSPLASH_ACCESS_KEY and sent only in the Authorization header. It is never printed, never written to disk,
  never embedded in frontend code. Image files come from images.unsplash.com (no key needed).
- Cache: data/unsplash.json (committed) holds search results and every chosen photo with its credit data, so rebuilds make 0 requests.
- Rate limit: demo apps get 50 requests/hour. Every API request is logged in ~/.cache/aiuseflow/unsplash-requests.json;
  the script stops at BUDGET (45) requests in any rolling hour, or when X-Ratelimit-Remaining drops to 2, and resumes on the next run.
- Attribution: build.py renders 'Photo by <photographer> on Unsplash' with ?utm_source=aiuseflow&utm_medium=referral links.
Usage: python3 unsplash_fetch.py [--dry-run]"""
import os,sys,json,time,io,re,urllib.request,urllib.parse,urllib.error
ROOT=os.path.dirname(os.path.abspath(__file__)); CACHE=os.path.join(ROOT,'data','unsplash.json'); IMG=os.path.join(ROOT,'img','photos')
LOG=os.path.expanduser('~/.cache/aiuseflow/unsplash-requests.json'); BUDGET=45; API='https://api.unsplash.com'
UTM='utm_source=aiuseflow&utm_medium=referral'
# query -> targets. Targets sharing a query reuse ONE cached search (each gets a different photo), which keeps the whole set under the hourly limit.
PLAN=[
 ('programmer writing code on laptop screen',['cat:coding-agents','blog:best-ai-coding-agents','blog:best-ai-code-editor-2026','blog:cursor-vs-claude-code','blog:windsurf-vs-cursor','blog:best-mcp-servers-for-cursor']),
 ('app interface design wireframe',['cat:app-builders','blog:best-ai-app-builders']),
 ('startup founder working on laptop',['cat:vibe-coding','blog:ai-tools-for-solo-founders']),
 ('server room data center',['cat:databases','blog:best-database-for-side-projects','blog:neon-vs-supabase']),
 ('network cables cloud infrastructure',['cat:hosting','blog:free-hosting-for-side-projects','blog:how-to-deploy-a-vibe-coded-app']),
 ('artificial intelligence abstract technology',['cat:ai-apis','blog:ai-api-pricing-guide','blog:claude-vs-gpt-for-coding','blog:openrouter-guide']),
 ('robot automation technology',['cat:agent-frameworks','blog:how-to-build-an-ai-agent','blog:mcp-explained']),
 ('film camera video production',['cat:video','blog:best-ai-video-generators']),
 ('microphone podcast recording studio',['cat:voice','blog:best-ai-voice-tools']),
 ('studying with laptop and notebook',['page:tutorials']),
]
KEY=os.environ.get('UNSPLASH_ACCESS_KEY','').strip(); DRY='--dry-run' in sys.argv
def load(p,d):
    try: return json.load(open(p))
    except Exception: return d
C=load(CACHE,{'_about':'Unsplash photos chosen by unsplash_fetch.py. Cache: rebuilds never re-query. Credit: Photo by <name> on Unsplash (UTM links).','searches':{},'targets':{}})
used={v['id'] for v in C['targets'].values()}
class Stop(Exception): pass
def api(url):
    now=time.time(); lg=[t for t in load(LOG,[]) if now-t<3600]
    if len(lg)>=BUDGET: raise Stop(f'hourly budget reached ({len(lg)}/{BUDGET} requests in the last hour); rerun later')
    os.makedirs(os.path.dirname(LOG),exist_ok=True); lg.append(now); json.dump(lg,open(LOG,'w'))
    rq=urllib.request.Request(url,headers={'Authorization':'Client-ID '+KEY,'Accept-Version':'v1','User-Agent':'aiuseflow-build/1.0'})
    try:
        with urllib.request.urlopen(rq,timeout=30) as r:
            rem=r.headers.get('X-Ratelimit-Remaining'); body=json.load(r)
    except urllib.error.HTTPError as e: raise Stop(f'Unsplash API HTTP {e.code} for {urllib.parse.urlsplit(url).path}')
    if rem is not None and rem.isdigit() and int(rem)<=2: print(f'  note: X-Ratelimit-Remaining={rem}, stopping after this request'); globals()['_LOW']=True
    return body
_LOW=False
def slim(p):
    return {'id':p['id'],'raw':p['urls']['raw'],'w':p['width'],'h':p['height'],'alt':(p.get('alt_description') or p.get('description') or '').strip(),
            'name':p['user']['name'],'username':p['user']['username'],'html':p['links']['html'],'dl':p['links']['download_location'],
            'sponsored':bool(p.get('sponsorship')),'color':p.get('color')}
def save(): json.dump(C,open(CACHE,'w'),indent=1,ensure_ascii=False); open(CACHE,'a').write('\n')
def webp(ph):
    from PIL import Image
    u=ph['raw']+('&' if '?' in ph['raw'] else '?')+'w=1600&h=900&fit=crop&crop=entropy&fm=jpg&q=85'
    with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'aiuseflow-build/1.0'}),timeout=60) as r: im=Image.open(io.BytesIO(r.read())).convert('RGB')
    W,H=im.size; tw,th=(W,round(W*9/16)) if W/H<16/9 else (round(H*16/9),H)
    im=im.crop(((W-tw)//2,(H-th)//2,(W-tw)//2+tw,(H-th)//2+th))
    for w in (1600,960,480): im.resize((w,round(w*9/16)),Image.LANCZOS).save(os.path.join(IMG,f'us-{ph["id"]}-{w}.webp'),'WEBP',quality=80,method=6)
def main():
    todo=[(q,t) for q,ts in PLAN for t in ts if t not in C['targets']]
    if not todo: print('unsplash: all targets cached, 0 requests'); return
    if not KEY: print(f'unsplash: {len(todo)} targets uncached but UNSPLASH_ACCESS_KEY is not set; using existing images'); return
    if DRY: print('unsplash dry-run:',todo); return
    n=0
    try:
        for q,t in todo:
            if _LOW: raise Stop('rate limit nearly exhausted')
            if q not in C['searches']:
                r=api(f'{API}/search/photos?'+urllib.parse.urlencode({'query':q,'per_page':20,'orientation':'landscape','content_filter':'high','order_by':'relevant'}))
                C['searches'][q]={'at':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'results':[slim(p) for p in r.get('results',[])]}; save()
            ph=next((p for p in C['searches'][q]['results'] if p['id'] not in used and not p['sponsored'] and p['w']>=p['h']*1.2),None)
            if not ph: print(f'  {t}: no unused photo for "{q}"'); continue
            webp(ph)
            api(ph['dl'])  # Unsplash guideline: trigger the download endpoint when a photo is used
            used.add(ph['id']); C['targets'][t]={**{k:ph[k] for k in ('id','alt','name','username','html','color')},'key':'us-'+ph['id'],'query':q,'download_triggered':True,
                'credit':f'Photo by {ph["name"]} on Unsplash','fetched':time.strftime('%Y-%m-%d')}; save(); n+=1
            print(f'  {t}: {ph["id"]} by {ph["name"]}')
    except Stop as e: print('unsplash: stopped:',e)
    left=sum(1 for q,ts in PLAN for t in ts if t not in C['targets'])
    print(f'unsplash: {n} new photos, {len(C["targets"])} cached, {left} still to fetch')
if __name__=='__main__': main()
