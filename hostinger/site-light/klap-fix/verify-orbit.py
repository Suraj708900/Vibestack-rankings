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
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--headless=new"])
  c=b.new_context(viewport={"width":390,"height":844},user_agent=UA,has_touch=True); c.route("**/*",rt)
  pg=c.new_page(); prep(pg,"https://aiuseflow.com/")
  el=pg.query_selector(".ai-sol"); el.scroll_into_view_if_needed(); pg.wait_for_timeout(400); el.screenshot(path="klap-fix/headline-before-390.png")
  print("live h2:",el.evaluate("e=>{const h=e.querySelector('h2');return h.textContent+' | '+getComputedStyle(h).color}"),flush=True); pg.close()
  pg=c.new_page(); errs=[]; pg.on("console",lambda m: errs.append(m.text) if m.type=="error" and "405" not in m.text else None)
  prep(pg,"https://preview.aiuseflow.com/")
  el=pg.query_selector(".ai-sol"); el.scroll_into_view_if_needed(); pg.wait_for_timeout(400); el.screenshot(path="klap-fix/headline-after-390.png")
  print("preview h2:",el.evaluate("e=>{const h=e.querySelector('h2');return h.textContent+' | '+getComputedStyle(h).color}"),flush=True)
  btn=pg.query_selector('.auf-cta-alt[href="/products.html"]'); btn.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
  pg.screenshot(path="orbit/aiproduct-label-m.png",clip=dict(zip(["x","y","width","height"],[0,max(0,btn.bounding_box()["y"]-200),390,300])))
  print("ring anim:",btn.evaluate("e=>getComputedStyle(e).animationName+' '+getComputedStyle(e).animationDuration"),flush=True)
  o=pg.query_selector(".sd-orbit"); o.scroll_into_view_if_needed(); pg.wait_for_timeout(1500)
  sec=pg.query_selector("#trending"); sec.screenshot(path="orbit/orbit-m-section.png")
  o.screenshot(path="orbit/orbit-m.png")
  print("orbit:",pg.evaluate("()=>({w:document.querySelector('.sd-orbit').getBoundingClientRect().width,hscroll:document.documentElement.scrollWidth>innerWidth,orbit:[...document.querySelectorAll('.sd-orbit-item')].map(a=>[a.getAttribute('href'),a.textContent]),cards:[...document.querySelectorAll('#trending h3 a')].map(a=>[a.getAttribute('href'),a.textContent]),imgs:[...document.querySelectorAll('.sd-orbit img')].map(i=>i.naturalWidth>0)})"),flush=True)
  pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,50))}scrollTo(0,0)}"); pg.wait_for_timeout(1500)
  print("LOW:",pg.evaluate(SCAN)["low"],flush=True); print("errs",errs[:4],flush=True)
  pg.click("#ai-sol-open"); pg.wait_for_timeout(600)
  m=pg.query_selector(".ai-sol-modal-panel")
  if m: m.screenshot(path="klap-fix/headline-after-modal-390.png"); print("modal LOW:",pg.evaluate(SCAN)["low"][:10],flush=True)
  pg.close(); c.close()
  c=b.new_context(viewport={"width":1280,"height":900},user_agent=UA); c.route("**/*",rt)
  pg=c.new_page(); prep(pg,"https://preview.aiuseflow.com/")
  o=pg.query_selector(".sd-orbit"); o.scroll_into_view_if_needed(); pg.wait_for_timeout(1500); pg.query_selector("#trending").screenshot(path="orbit/orbit-d.png")
  print("d hscroll",pg.evaluate("document.documentElement.scrollWidth>innerWidth"),flush=True)
  b.close()
