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
import json
CHK="""()=>{const r=[];document.querySelectorAll('[data-sd-mq]').forEach(b=>{const t=b.querySelector('.sd-mq-track');if(!t){r.push(null);return}
const cl=[...t.children].filter(c=>c.hasAttribute('data-sd-mq-clone'));r.push([getComputedStyle(t).animationName,t.children.length-cl.length,cl.length,cl.every(c=>c.hasAttribute('inert'))])});
return {rows:r,hscroll:document.documentElement.scrollWidth>innerWidth,h2:(document.querySelector('#ai-sol-title')||{}).textContent,h2c:getComputedStyle(document.querySelector('#ai-sol-title')).color,orbit:document.querySelectorAll('.sd-orbit-item').length,ring:getComputedStyle(document.querySelector('.auf-cta-alt[href="/products.html"]')).animationName,builder:!!document.querySelector('#auf-site-builder *'),uc:!!document.querySelector('#auf-usecases,[data-usecases]'),noindex:!!document.querySelector('meta[name=robots][content*=noindex]'),css:[...document.querySelectorAll('link[href*=site-light]')].map(l=>l.href.split('/').pop())}}"""
def prep(pg,u):
  r=pg.goto(u,wait_until="domcontentloaded",timeout=60000); pg.wait_for_timeout(5000)
  bt=pg.query_selector("button:has-text('Essential only')")
  if bt: bt.click(); pg.wait_for_timeout(300)
  return r.status
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--headless=new"])
  for vw,tag in ((390,'m'),(1280,'d')):
    c=b.new_context(viewport={"width":vw,"height":900},user_agent=UA); c.route("**/*",rt)
    pg=c.new_page(); errs=[]; pg.on("pageerror",lambda e: errs.append(str(e)[:120])); pg.on("console",lambda m: errs.append('console:'+m.text[:100]) if m.type=="error" and "405" not in m.text else None)
    st=prep(pg,"https://aiuseflow.com/"); r=pg.evaluate(CHK)
    print(tag,'status',st,{k:v for k,v in r.items() if k!='rows'},flush=True); print(tag,'rows',r['rows'],flush=True); print(tag,'errs',errs[:5],flush=True)
    t1=pg.evaluate("[...document.querySelectorAll('.sd-mq-track')].slice(0,3).map(t=>getComputedStyle(t).transform)")
    pg.mouse.move(1,1); pg.wait_for_timeout(2500)
    t2=pg.evaluate("[...document.querySelectorAll('.sd-mq-track')].slice(0,3).map(t=>getComputedStyle(t).transform)")
    print(tag,'moving',[x!=y for x,y in zip(t1,t2)],flush=True)
    pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(500); pg.screenshot(path=f"homepage-live/home-{tag}.png")
    pg.query_selector('#trending').scroll_into_view_if_needed(); pg.wait_for_timeout(800); pg.screenshot(path=f"homepage-live/picks-{tag}.png")
    pg.query_selector('#ai-solutions-business').scroll_into_view_if_needed(); pg.wait_for_timeout(500); pg.screenshot(path=f"homepage-live/aisol-{tag}.png")
    c.close()
  c=b.new_context(viewport={"width":390,"height":900},user_agent=UA); c.route("**/*",rt)
  for u in ["https://aiuseflow.com/products.html","https://aiuseflow.com/free-tools.html"]:
    pg=c.new_page(); errs=[]; pg.on("pageerror",lambda e: errs.append(str(e)[:120]))
    st=prep(pg,u); print(u,'status',st,'hscroll',pg.evaluate("document.documentElement.scrollWidth>innerWidth"),'css',pg.evaluate("[...document.querySelectorAll('link[href*=site-light],link[href*=products-light]')].map(l=>l.href.split('/').pop())"),'buy',pg.evaluate("document.querySelectorAll('button,a').length"),'errs',errs[:3],flush=True)
    pg.screenshot(path="homepage-live/"+u.split('/')[-1].replace('.html','')+"-m.png"); pg.close()
  b.close()
