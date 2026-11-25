from playwright.sync_api import sync_playwright
import requests
SES=requests.Session()
def rt(route):
  r=route.request
  if "aiuseflow.com" not in r.url: return route.continue_()
  try:
    x=SES.get(r.url,headers={"User-Agent":UA,"Accept":r.headers.get("accept","*/*")},timeout=20)
    h={k:v for k,v in x.headers.items() if k.lower() not in ("content-encoding","content-length","transfer-encoding","content-security-policy")}
    route.fulfill(status=x.status_code,headers=h,body=x.content)
  except Exception: route.abort()

UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
pages=[("home","https://preview.aiuseflow.com/"),("blog","https://preview.aiuseflow.com/blog/ai-api-pricing-guide.html"),("tool","https://preview.aiuseflow.com/t/10web.html")]
import json,re
SCAN=open("/workspace/sitewide-dark/products-light/scan.js").read()
def prep(pg,u):
  pg.goto(u,wait_until="domcontentloaded",timeout=60000); pg.wait_for_timeout(4000)
  bt=pg.query_selector("button:has-text('Essential only')")
  if bt: bt.click(); pg.wait_for_timeout(300)
import json
AFTER=json.load(open("/workspace/news-1600/wt/hostinger/site-light/marquee/items-after.json"))
CHK="""()=>{const r=[];document.querySelectorAll('[data-sd-mq]').forEach(b=>{const t=b.querySelector('.sd-mq-track');if(!t){r.push(null);return}
const o=[...t.children].filter(c=>!c.hasAttribute('data-sd-mq-clone'));const cl=[...t.children].filter(c=>c.hasAttribute('data-sd-mq-clone'));
const it=[];o.forEach(c=>c.querySelectorAll('a[href]').forEach(a=>it.push([a.getAttribute('href'),a.textContent])));
r.push({anim:getComputedStyle(t).animationName,dur:getComputedStyle(t).animationDuration,n:o.length,clones:cl.length,inert:cl.every(c=>c.hasAttribute('inert')&&c.getAttribute('aria-hidden')=='true'),hrefs:it.map(x=>x[0]),ov:getComputedStyle(b).overflowX,tx:getComputedStyle(t).transform})});
return {rows:r,hscroll:document.documentElement.scrollWidth>innerWidth}}"""
def prep(pg,u):
  pg.goto(u,wait_until="domcontentloaded",timeout=60000); pg.wait_for_timeout(5000)
  bt=pg.query_selector("button:has-text('Essential only')")
  if bt: bt.click(); pg.wait_for_timeout(300)
def two(pg,sel,path):
  e=pg.query_selector(sel); e.scroll_into_view_if_needed(); pg.mouse.move(1,1); pg.wait_for_timeout(800)
  e.screenshot(path=path); pg.wait_for_timeout(3000); e.screenshot(path=path.replace('.png','-2.png'))
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--headless=new"])
  for vw,tag in ((390,'m'),(1280,'d')):
    c=b.new_context(viewport={"width":vw,"height":900},user_agent=UA); c.route("**/*",rt)
    pg=c.new_page(); errs=[]; pg.on("pageerror",lambda e: errs.append(str(e)[:120])); prep(pg,"https://preview.aiuseflow.com/")
    r=pg.evaluate(CHK); names=list(AFTER)
    for n,row in zip(names,r["rows"]):
      ok=row and [h for h,_ in AFTER[n]]==row["hrefs"]
      print(tag,n[:22],'|',row and (row["anim"],row["dur"],row["n"],row["clones"],row["inert"]),'| items match' if ok else '| MISMATCH',flush=True)
    print(tag,"hscroll",r["hscroll"],"errs",errs[:3],flush=True)
    # clickable: element at center of first visible card link in picks
    print(tag,"click-target",pg.evaluate("""()=>{const b=document.querySelectorAll('[data-sd-mq]')[2];b.scrollIntoView({block:'center'});const a=[...b.querySelectorAll('.sd-mq-track>:not([data-sd-mq-clone]) h3 a')].find(a=>{const r=a.getBoundingClientRect();return r.left>0&&r.right<innerWidth});if(!a)return 'none visible';const r=a.getBoundingClientRect();const e=document.elementFromPoint(r.left+5,r.top+r.height/2);return a.getAttribute('href')+' hit='+(e===a||a.contains(e))}"""),flush=True)
    if tag=='m':
      two(pg,'#trending [data-sd-mq]','orbit/picks-row-m.png'); two(pg,'.auf-hero-cards','orbit/top-row-m.png'); two(pg,'.p-teaser','orbit/products-row-m.png')
      e=pg.query_selector('section:has(> h2:text-is("AI app builders"))') or pg.query_selector_all('[data-sd-mq]')[4]
      e.scroll_into_view_if_needed(); pg.wait_for_timeout(800); bb=e.bounding_box()
      pg.screenshot(path='orbit/bottom-rows-m.png',full_page=True,clip={"x":0,"y":bb["y"]+pg.evaluate("scrollY"),"width":390,"height":1400})
    else:
      two(pg,'#trending','orbit/picks-row-d.png')
    c.close()
  c=b.new_context(viewport={"width":390,"height":900},user_agent=UA,reduced_motion="reduce"); c.route("**/*",rt)
  pg=c.new_page(); prep(pg,"https://preview.aiuseflow.com/"); r=pg.evaluate(CHK)
  print("RM",set((x["anim"],x["ov"]) for x in r["rows"] if x),"hscroll",r["hscroll"],"clones visible",pg.evaluate("[...document.querySelectorAll('[data-sd-mq-clone]')].filter(e=>getComputedStyle(e).display!='none').length"),flush=True)
  b.close()
