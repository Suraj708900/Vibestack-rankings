import sys, json
from playwright.sync_api import sync_playwright
BASE = sys.argv[1]; OUT = sys.argv[2]; PROXY = len(sys.argv) > 3 and sys.argv[3] == 'proxy'
PLAN = json.loads(sys.argv[4]) if len(sys.argv) > 4 else None
UA_M = "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36"
UA_D = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
def ask(pg, q):
    n0 = pg.locator('#flo-root .flo-bot').count(); pg.fill('#flo-root .flo-in', q); pg.press('#flo-root .flo-in', 'Enter')
    pg.wait_for_function("n=>{const b=[...document.querySelectorAll('#flo-root .flo-bot')];return b.length>n&&!b[b.length-1].classList.contains('flo-typing')}", arg=n0, timeout=30000)
    pg.wait_for_timeout(1200)
    last = pg.locator('#flo-root .flo-bot').last
    return last.inner_text().replace('\n', ' / ')[:110], pg.locator('#flo-root .flo-card').count()
res = []
with sync_playwright() as p:
    kw = {"executable_path": "/usr/bin/google-chrome", "args": ["--headless=new"]}
    if PROXY: kw["proxy"] = {"server": "socks5://127.0.0.1:1080"}
    b = p.chromium.launch(**kw)
    for page, path, vw, qs in PLAN:
        mob = vw < 600
        c = b.new_context(viewport={"width": vw, "height": 844 if mob else 860}, user_agent=UA_M if mob else UA_D, is_mobile=mob, has_touch=mob, device_scale_factor=2 if mob else 1)
        pg = c.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:120]))
        r = pg.goto(BASE + path, wait_until="domcontentloaded", timeout=60000); pg.wait_for_timeout(2500)
        try: pg.wait_for_selector("button:has-text('Essential only')", timeout=6000)
        except Exception: pass
        for t in ('Essential only', 'Reject', 'Accept'):
            bt = pg.query_selector("button:has-text('%s')" % t)
            if bt:
                try: bt.click(timeout=2000); break
                except Exception: pass
        pg.wait_for_selector('#flo-root .flo-launch', state='visible', timeout=20000)
        pg.click('#flo-root .flo-launch'); pg.wait_for_timeout(600)
        tag = '%s-%s' % (page, 'm' if mob else 'd')
        pg.screenshot(path='%s/%s-0greet.png' % (OUT, tag))
        for i, q in enumerate(qs, 1):
            a, nc = ask(pg, q)
            pg.screenshot(path='%s/%s-%d.png' % (OUT, tag, i))
            res.append([tag, q, a, nc]); pg.wait_for_timeout(2600)
            print(tag, '|', q, '=>', a, '| cards', nc, flush=True)
        print(tag, 'status', r.status if r else None, 'errors', errs, flush=True)
        c.close()
    b.close()
