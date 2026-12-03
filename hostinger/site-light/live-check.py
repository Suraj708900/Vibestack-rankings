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
  H="https://aiuseflow.com"
  for w,h,tag,todo in [(390,844,"m",[("home","/"),("blog","/blog/ai-api-pricing-guide.html"),("skills","/agent-skills/"),("contact","/contact.html"),("products","/products.html")]),(1280,800,"d",[("home","/"),("tool","/t/10web.html")])]:
    c=b.new_context(viewport={"width":w,"height":h},user_agent=UA,has_touch=(w==390))
    c.route("**/*",rt)
    for n,u in todo:
      pg=c.new_page(); errs=[]
      pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
      r=pg.goto(H+u,wait_until="load",timeout=60000); pg.wait_for_timeout(2500)
      info=pg.evaluate("""()=>{const q=s=>document.querySelector(s),cs=(e,p)=>e?getComputedStyle(e)[p]:null;
       return {css:(q('link[data-site-dark]')||{}).href,hscroll:document.documentElement.scrollWidth>innerWidth,
        showcase:cs(q('.sd-showcase'),'display'),arc:q('.auf-home-hero')?getComputedStyle(q('.auf-home-hero'),'::before').display:null,
        navHi:[...document.querySelectorAll('.nav-menu>a.np')].filter(a=>{const bg=getComputedStyle(a).backgroundColor;return bg!=='rgba(0, 0, 0, 0)'&&bg!=='transparent'}).map(a=>a.textContent),
        ic:[...document.querySelectorAll('.auf-hero-cards .sh-ic')].map(e=>cs(e,'boxShadow').slice(0,40)),
        alt:cs(q('.auf-cta-alt'),'backgroundColor'),off:[cs(q('.pp-f.off'),'color'),cs(q('.pp-f.off'),'backgroundColor')],logo:cs(q('.tool-hero .ph-logo'),'backgroundColor'),
        byline:[cs(q('.byline'),'fontSize'),cs(q('.byline'),'color')],cls:document.documentElement.className,ads:!!document.querySelector('script[src*="ca-pub-2883658344475339"]'),ga:document.documentElement.outerHTML.includes('G-CBP9BS8996'),bing:!!document.querySelector('meta[name="msvalidate.01"]'),skillsLink:!!document.querySelector('a[href="/agent-skills/"]'),theme:document.documentElement.dataset.theme,
        low:(()=>{const L=c=>{const m=c.match(/[\d.]+/g);if(!m)return null;const v=m.slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)});return [.2126*v[0]+.7152*v[1]+.0722*v[2],m[3]===undefined?1:+m[3]]};
          const bgOf=e=>{while(e){const b=getComputedStyle(e).backgroundColor;const l=L(b);if(l&&l[1]>.5&&getComputedStyle(e).backgroundImage==='none')return l[0];if(getComputedStyle(e).backgroundImage!=='none')return null;e=e.parentElement}return 1};
          const out=[];for(const e of document.querySelectorAll('body *')){if(!e.childNodes.length||![...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim()))continue;const r=e.getBoundingClientRect();if(!r.width||r.top>3000)continue;const st=getComputedStyle(e);if(st.visibility=='hidden'||st.opacity=='0')continue;
           const f=L(st.color);const b=bgOf(e);if(!f||b==null)continue;const cr=(Math.max(f[0],b)+.05)/(Math.min(f[0],b)+.05);if(cr<3)out.push(e.tagName+'.'+(e.className||'')+':'+e.textContent.trim().slice(0,25)+' '+cr.toFixed(1))}return out.slice(0,15)})()}}""")
      pg.screenshot(path=f"live-light/{n}-{tag}.png")
      if tag=="d" and n=="home":
        el=pg.query_selector(".auf-hero-cards .sh-card")
        before=el.evaluate("e=>getComputedStyle(e).transform"); el.hover(); pg.wait_for_timeout(450)
        after=el.evaluate("e=>getComputedStyle(e).transform"); info["herohover"]=(before,after)
        pg.screenshot(path="live-light/home-hero-hover-d.png",clip={"x":0,"y":80,"width":1280,"height":640})
      print(tag,n,r.status,info,"errors:",errs[:3])
      pg.close()
  b.close()
