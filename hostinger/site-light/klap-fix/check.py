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
import sys
TAG=sys.argv[1]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--headless=new"])
  for w,h in [(390,844),(1280,900)]:
    c=b.new_context(viewport={"width":w,"height":h},user_agent=UA,has_touch=(w==390)); c.route("**/*",rt)
    c.add_init_script("try{localStorage.setItem('aiuf-consent','essential')}catch(e){}")
    for n,u in [("home","/"),("tklap","/t/klap.html")]:
      if n=="tklap" and w==1280: continue
      pg=c.new_page(); errs=[]; pg.on("console",lambda m: errs.append(m.text) if m.type=="error" and "405" not in m.text else None)
      r=pg.goto("https://preview.aiuseflow.com"+u,wait_until="load",timeout=60000); pg.wait_for_timeout(2500)
      bt=pg.query_selector("button:has-text('Essential only')")
      if bt: bt.click(); pg.wait_for_timeout(300)
      pg.add_style_tag(content=".auf-uc-track{animation:none!important}")
      info={}
      for sel,nm in [(".klap-feature","klap"),("#auf-usecases","usecases")]:
        el=pg.query_selector(sel)
        if el:
          el.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
          el.screenshot(path=f"klap-fix/{TAG}-{n}-{nm}-{w}.png")
          info[nm]=el.evaluate("e=>[...e.querySelectorAll('h2,p,small,span,a,div')].slice(0,12).map(x=>x.className+':'+getComputedStyle(x).color)")
      print(TAG,n,w,r.status,info,"errs",errs[:3]); pg.close()
    c.close()
  b.close()
