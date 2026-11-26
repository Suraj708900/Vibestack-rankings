from playwright.sync_api import sync_playwright
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
S='/workspace/flo/shots/'
def ask(pg,q):
    n0=pg.locator('#flo-root .flo-bot').count(); pg.fill('#flo-root .flo-in',q); pg.press('#flo-root .flo-in','Enter')
    pg.wait_for_function("n=>{const b=[...document.querySelectorAll('#flo-root .flo-bot')];return b.length>n&&!b[b.length-1].classList.contains('flo-typing')}",arg=n0,timeout=30000); pg.wait_for_timeout(300)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--headless=new"],proxy={"server":"socks5://127.0.0.1:1080"})
    for vw,t in ((390,'m'),(1280,'d')):
        c=b.new_context(viewport={"width":vw,"height":844 if vw==390 else 860},user_agent=UA); pg=c.new_page()
        pg.goto("https://preview.aiuseflow.com/",wait_until="domcontentloaded",timeout=60000); pg.wait_for_timeout(3000)
        bt=pg.query_selector("button:has-text('Essential only')")
        if bt:
            try: bt.click(timeout=2000)
            except Exception: pass
        pg.wait_for_selector('#flo-root .flo-launch',state='visible',timeout=15000); pg.wait_for_timeout(500)
        pg.screenshot(path=S+f'flo-closed-{t}.png')
        pg.click('#flo-root .flo-launch'); pg.wait_for_timeout(500); pg.screenshot(path=S+f'flo-greeting-{t}.png')
        ask(pg,'How much is the Vibe Coding Starter Kit?'); pg.screenshot(path=S+f'flo-product-{t}.png')
        ask(pg,'What are the newest AI tools?'); pg.screenshot(path=S+f'flo-tool-{t}.png')
        print(t,'ok',flush=True); c.close()
    b.close()
