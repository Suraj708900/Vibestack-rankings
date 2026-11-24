import sys,re,json,os
from playwright.sync_api import sync_playwright
MODE=sys.argv[1]  # 'route' or 'live'
URL=sys.argv[2]; OUT=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
B='/workspace/products-dark-live/build'
UA_D="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
UA_M="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
res={}
def setup(ctx):
    if MODE!='route': return
    html=open(B+'/products.html','rb').read()
    ctx.route(re.compile(r'^https://aiuseflow\.com/products\.html(\?.*)?$'),lambda r:r.fulfill(status=200,body=html,headers={'content-type':'text/html; charset=utf-8'}))
    def css(r):
        f=B+'/assets/products-dark/'+r.request.url.split('/')[-1].split('?')[0]
        r.fulfill(status=200,body=open(f,'rb').read(),headers={'content-type':'text/css'}) if os.path.exists(f) else r.continue_()
    ctx.route(re.compile(r'^https://aiuseflow\.com/assets/products-dark/.*'),css)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/google/chrome/chrome",args=["--no-sandbox","--disable-gpu","--disable-dev-shm-usage"])
    for w,theme in ((1280,'light'),(390,'light'),(1280,'dark')):
        ctx=b.new_context(viewport={"width":w,"height":900 if w>500 else 844},is_mobile=w<500,has_touch=w<500,color_scheme=theme,user_agent=UA_M if w<500 else UA_D,device_scale_factor=1)
        ctx.add_init_script("try{localStorage.setItem('vs-theme','light')}catch(e){}")
        setup(ctx)
        pg=ctx.new_page(); errs=[]; bad=[]
        pg.on("pageerror",lambda e:errs.append('PAGEERR '+str(e)[:200]))
        pg.on("console",lambda m:m.type=="error" and errs.append(m.text[:200]))
        pg.on("response",lambda r:r.status>=400 and bad.append(f"{r.status} {r.url[:120]}"))
        pg.goto(URL,wait_until="domcontentloaded",timeout=60000)
        pg.wait_for_selector("footer",timeout=30000); pg.wait_for_timeout(2500)
        # dismiss consent banner for clean screenshot (essential only)
        try:
            pg.get_by_role("button",name="Essential only").click(timeout=3000); pg.wait_for_timeout(300)
        except Exception: pass
        k=f"{w}-{theme}"
        r={}
        r['theme']=pg.evaluate("document.documentElement.dataset.theme")
        r['overflow']=pg.evaluate("document.documentElement.scrollWidth")-w
        r['cards']=pg.evaluate("[...document.querySelectorAll('.p-grid>.p-card')].map(c=>[c.id,c.querySelector('.p-price').textContent.trim()])")
        r['batch1']=pg.evaluate("document.querySelectorAll('.batch-001-revised-live').length")
        r['batch2']=pg.evaluate("document.querySelectorAll('.batch-002-live').length")
        r['free']=pg.evaluate("document.querySelectorAll('#ai-free .pt-card').length")
        r['plus']=pg.evaluate("document.querySelectorAll('#ai-plus .pt-card').length")
        r['h1']=pg.evaluate("[...document.querySelectorAll('h1')].map(h=>h.textContent)")
        r['robots']=pg.evaluate("[...document.querySelectorAll('meta[name=robots]')].map(m=>m.content)")
        r['gtag']=pg.evaluate("!!document.querySelector('script[src*=\"googletagmanager\"]')||typeof window.gtag")
        r['adsense_meta']=pg.evaluate("document.querySelector('meta[name=google-adsense-account]')?.content")
        r['skills_nav']=pg.evaluate("[...document.querySelectorAll('a[href*=agent-skills]')].map(a=>a.textContent.trim()).slice(0,3)")
        r['bg']=pg.evaluate("getComputedStyle(document.body).backgroundColor")
        pg.screenshot(path=f"{OUT}/{k}-top.png")
        pg.locator('#featured').scroll_into_view_if_needed(); pg.evaluate("document.querySelector('#featured').scrollIntoView()"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{OUT}/{k}-catalog.png")
        r['card_tops']=pg.evaluate("[...document.querySelectorAll('.p-grid>.p-card')].slice(0,3).map(c=>Math.round(c.getBoundingClientRect().top)+':'+getComputedStyle(c).transform)")
        if theme=='light':
            h=pg.evaluate("document.body.scrollHeight")
            for y in range(0,h,600): pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(40)
            pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(600)
            pg.screenshot(path=f"{OUT}/{k}-full.png",full_page=True)
        r['pp_color']=pg.evaluate("getComputedStyle(document.querySelector('.p-pp')).color")
        if w==1280 and theme=='light':
            # interactions: search, category, save, compare, buy link
            pg.fill('#product-search','resume'); pg.wait_for_timeout(300)
            r['search_resume']=pg.evaluate("[...document.querySelectorAll('.p-grid>.p-card')].filter(c=>!c.hidden).map(c=>c.id)")
            pg.click('[data-store-reset]'); pg.wait_for_timeout(200)
            pg.click('[data-store-category=business]'); pg.wait_for_timeout(200)
            r['cat_business']=pg.evaluate("[...document.querySelectorAll('.p-grid>.p-card')].filter(c=>!c.hidden).length")
            pg.click('[data-store-reset]')
            pg.click('[data-product-save="ai-prompt-library"]'); pg.wait_for_timeout(200)
            r['saved_ls']=pg.evaluate("localStorage.getItem('auf-products-favorites')")
            pg.click('[data-store-saved]'); pg.wait_for_timeout(200)
            r['saved_view']=pg.evaluate("[...document.querySelectorAll('.p-grid>.p-card')].filter(c=>!c.hidden).map(c=>c.id)")
            pg.click('[data-store-reset]'); pg.wait_for_timeout(200)
            pg.check('[data-product-compare="ai-learning-kit"]'); pg.check('[data-product-compare="ai-prompt-library"]')
            pg.click('[data-open-compare]'); pg.wait_for_timeout(400)
            r['compare_open']=pg.evaluate("document.querySelector('#product-compare-dialog').open")
            pg.screenshot(path=f"{OUT}/{k}-compare.png")
            pg.click('[data-close-compare]')
            pg.select_option('#product-sort','high'); pg.wait_for_timeout(200)
            r['sort_high_first']=pg.evaluate("[...document.querySelectorAll('.p-grid>.p-card')][0].id")
            pg.select_option('#product-sort','original')
            r['buy_links']=pg.evaluate("[...document.querySelectorAll('.p-grid .p-pay a')].map(a=>a.getAttribute('href')).slice(0,4)")
            r['goal']=None
            pg.click('[data-product-goal=career]'); pg.wait_for_timeout(600)
            r['goal']=pg.evaluate("[...document.querySelectorAll('.p-grid>.p-card')].filter(c=>!c.hidden).map(c=>c.id)")
            pg.click('[data-store-reset]')
            pg.click('.pd-hero a.pd-btn.ghost'); pg.wait_for_timeout(700)
            r['featured_anchor_y']=pg.evaluate("Math.round(document.querySelector('#featured').getBoundingClientRect().top)")
            # Buy now opens the existing checkout (no order placed)
            pg.click('#ai-learning-kit .p-pay a.cta-aff'); pg.wait_for_selector('body',timeout=30000); pg.wait_for_timeout(3000)
            r['checkout_url']=pg.url; r['checkout_title']=pg.title()
            r['checkout_has_txn']=pg.evaluate("!!document.querySelector('input[name*=txn i],input[id*=txn i],input[name*=transaction i],input[id*=transaction i],input[placeholder*=transaction i],input[placeholder*=UTR i]')")
            r['checkout_text']=pg.evaluate("document.body.innerText.slice(0,600)")
            pg.screenshot(path=f"{OUT}/{k}-checkout.png")
        r['errors']=errs; r['bad']=bad
        res[k]=r
        ctx.close()
print(json.dumps(res,indent=1,ensure_ascii=False))
