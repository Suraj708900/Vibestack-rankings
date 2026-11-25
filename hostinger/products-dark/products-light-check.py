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
import sys,json
MODE=sys.argv[1]  # base | test
LOC="/workspace/news-1600/wt/hostinger/products-dark/"
def rt2(route):
  u=route.request.url
  if MODE=="test":
    if u.split("?")[0].endswith("/products.html"): return route.fulfill(status=200,headers={"content-type":"text/html; charset=utf-8"},body=open(LOC+"live/products-light.html","rb").read())
    if "/assets/products-light/" in u: return route.fulfill(status=200,headers={"content-type":"text/css"},body=open(LOC+"products-light.css","rb").read())
  return rt(route)
SCAN=open("/workspace/sitewide-dark/products-light/scan.js").read()
res={}
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--headless=new"])
  for w,h,tag in [(390,844,"m"),(1280,900,"d")]:
    c=b.new_context(viewport={"width":w,"height":h},user_agent=UA,has_touch=(w==390)); c.route("**/*",rt2)
    pg=c.new_page(); errs=[]
    pg.on("console",lambda m: errs.append(m.text) if m.type=="error" and "405" not in m.text else None)
    r=pg.goto("https://aiuseflow.com/products.html",wait_until="domcontentloaded",timeout=60000); pg.wait_for_timeout(6000)
    btn=pg.query_selector("button:has-text('Essential only')")
    if btn: btn.click(); pg.wait_for_timeout(300)
    pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0)}"); pg.wait_for_timeout(1500)
    d=pg.evaluate(SCAN)
    out=f"products-light/{MODE}-products-{tag}.png" if MODE=="base" else f"products-light/products-{tag}.png"
    if MODE=="live": out=f"products-light/products-{tag}.png"
    pg.screenshot(path=out)
    if tag=="m" and MODE in ("test","live"): pg.screenshot(path="products-light/products-m-full.png",full_page=True)
    if tag=="d":
      # search / sort / wishlist
      vis=lambda: pg.evaluate("()=>[...document.querySelectorAll('[data-products-smart] .p-grid > *')].filter(e=>e.offsetParent).length")
      n0=vis(); pg.fill("#product-search","resume"); pg.wait_for_timeout(600); n1=vis(); pg.fill("#product-search",""); pg.wait_for_timeout(600)
      opts=pg.eval_on_selector("#product-sort","s=>[...s.options].map(o=>o.value)")
      first0=pg.evaluate("()=>{const e=[...document.querySelectorAll('[data-products-smart] .p-grid h3')].find(e=>e.offsetParent);return e&&e.textContent.trim()}")
      if len(opts)>1: pg.select_option("#product-sort",opts[-1]); pg.wait_for_timeout(600)
      first1=pg.evaluate("()=>{const e=[...document.querySelectorAll('[data-products-smart] .p-grid h3')].find(e=>e.offsetParent);return e&&e.textContent.trim()}")
      sv=pg.query_selector("[data-product-save]"); a0=sv.get_attribute("aria-pressed"); sv.click(); pg.wait_for_timeout(300); a1=sv.get_attribute("aria-pressed"); sv.click()
      buy=pg.evaluate("()=>{const a=document.querySelector('[data-products-smart] .p-grid a[href*=\"checkout.html\"]');return a&&[a.href,a.closest('article,.card,div').querySelector('.p-price')?.textContent.trim()]}")
      d["func"]={"search":[n0,n1],"sort":[opts,first0,first1],"save":[a0,a1],"buy":buy}
      if buy:
        pg.goto(buy[0],wait_until="load",timeout=60000); pg.wait_for_timeout(2500)
        d["func"]["checkoutPrices"]=pg.evaluate("()=>[...new Set((document.body.innerText.match(/₹\s?[\d,]+/g)||[]))].slice(0,5)")
    d["status"]=r.status; d["errs"]=errs[:5]; res[tag]=d; pg.close(); c.close()
  b.close()
json.dump(res,open(f"products-light/{MODE}.json","w"),ensure_ascii=False,indent=0)
for t,d in res.items(): print(MODE,t,d["status"],"items",len(d["items"]),"counts",d["counts"],"low",d["low"][:8],"theme",d["theme"],"func",d.get("func"),"errs",d["errs"])
