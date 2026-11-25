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
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--headless=new","--disable-blink-features=AutomationControlled"])
  H="https://preview.aiuseflow.com"
  for w,h,tag,todo in [(390,844,"m",[("home","/"),("blog","/blog/ai-api-pricing-guide.html")]),(1280,800,"d",[("home","/"),("tool","/t/10web.html")])]:
    c=b.new_context(viewport={"width":w,"height":h},user_agent=UA,has_touch=(w==390))
    c.route("**/*",rt)
    for n,u in todo:
      pg=c.new_page(); errs=[]
      pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
      r=pg.goto(H+u,wait_until="networkidle",timeout=45000); pg.wait_for_timeout(800)
      info=pg.evaluate("""()=>{const q=s=>document.querySelector(s),cs=(e,p)=>e?getComputedStyle(e)[p]:null;
       return {css:(q('link[data-site-dark]')||{}).href,hscroll:document.documentElement.scrollWidth>innerWidth,
        showcase:cs(q('.sd-showcase'),'display'),arc:q('.auf-home-hero')?getComputedStyle(q('.auf-home-hero'),'::before').display:null,
        navHi:[...document.querySelectorAll('.nav-menu>a.np')].filter(a=>{const bg=getComputedStyle(a).backgroundColor;return bg!=='rgba(0, 0, 0, 0)'&&bg!=='transparent'}).map(a=>a.textContent),
        ic:[...document.querySelectorAll('.auf-hero-cards .sh-ic')].map(e=>cs(e,'boxShadow').slice(0,40)),
        alt:cs(q('.auf-cta-alt'),'backgroundColor'),off:[cs(q('.pp-f.off'),'color'),cs(q('.pp-f.off'),'backgroundColor')],logo:cs(q('.tool-hero .ph-logo'),'backgroundColor'),
        byline:[cs(q('.byline'),'fontSize'),cs(q('.byline'),'color')]}}""")
      pg.screenshot(path=f"check26/{n}-{tag}.png")
      if tag=="d" and n=="home":
        el=pg.query_selector(".auf-hero-cards .sh-card")
        before=el.evaluate("e=>getComputedStyle(e).transform"); el.hover(); pg.wait_for_timeout(450)
        after=el.evaluate("e=>getComputedStyle(e).transform"); info["herohover"]=(before,after)
        pg.screenshot(path="check26/home-hero-hover-d.png",clip={"x":0,"y":80,"width":1280,"height":640})
      print(tag,n,r.status,info,"errors:",errs[:3])
      pg.close()
  b.close()
