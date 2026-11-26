#!/usr/bin/env python3
"""Flo end-to-end test on the PREVIEW (390px + 1280px). Uses a requests-routed headless Chrome (like check25/c.py) but forwards POST bodies."""
import json, time, re, sys, requests
from playwright.sync_api import sync_playwright
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
B = "https://preview.aiuseflow.com"
SES = requests.Session(); SES.proxies = {"http": "socks5h://127.0.0.1:1080", "https": "socks5h://127.0.0.1:1080"}; CACHE = {}
KB = json.load(open('/workspace/flo/app/release/flo-kb.json'))
def get(url, **kw):
    for i in range(6):
        x = SES.request(kw.pop('method', 'GET') if i == 0 else kw.get('m2', 'GET'), url, **kw) if False else None
        break
def fetch(method, url, headers, body):
    for i in range(6):
        x = SES.request(method, url, headers=headers, data=body, timeout=25)
        if x.status_code != 429 or 'flo-chat.php' in url: return x
        time.sleep(8 + 6 * i)
    return x
def rt(route):
    r = route.request
    if "aiuseflow.com" not in r.url: return route.continue_()
    try:
        static = r.method == 'GET' and re.search(r'\.(js|css|svg|png|webp|jpg|woff2?|json)(\?|$)', r.url)
        if static and r.url in CACHE: x = CACHE[r.url]
        else:
            h = {"User-Agent": UA, "Accept": r.headers.get("accept", "*/*")}
            if r.method == 'POST': h['Content-Type'] = r.headers.get('content-type', 'application/json')
            x = fetch(r.method, r.url, h, r.post_data_buffer if r.method == 'POST' else None)
            if static and x.status_code == 200: CACHE[r.url] = x
        h = {k: v for k, v in x.headers.items() if k.lower() not in ("content-encoding", "content-length", "transfer-encoding", "content-security-policy")}
        route.fulfill(status=x.status_code, headers=h, body=x.content)
    except Exception: route.abort()
by = {p['id']: p for p in KB['products']}
HP = KB['homepage_products']
PAGES = [("home", "/"), ("products", "/products.html"), ("product-page", "/product/ai-learning-kit.html"), ("tool-10web", "/t/10web.html"),
         ("tool-zapier", "/t/zapier.html"), ("tool-datapup", "/t/datapup.html"), ("directory", "/directory/"), ("blog", "/blog/canva-craft-image-model-api.html"),
         ("free-tools", "/free-tools.html"), ("agent-skills", "/agent-skills/"), ("builder", "/#auf-site-builder")]
QS = {"ai-learning-kit": "How much is the AI Learning Kit?", "ai-prompt-library": "What does the AI Prompt Library cost?", "ai-knowledge-membership": "Price of the AI Knowledge Membership?",
      "live-ai-training": "Tell me about Live AI Training", "ai-business-toolkit": "How much is the AI Business Toolkit?", "vibe-coding-starter-kit": "Vibe Coding Starter Kit price?"}
results = []; links = set()
def ask(pg, q):
    n0 = pg.locator('#flo-root .flo-bot').count()
    pg.fill('#flo-root .flo-in', q); pg.press('#flo-root .flo-in', 'Enter')
    pg.wait_for_function("n=>{const b=[...document.querySelectorAll('#flo-root .flo-bot')];return b.length>n&&!b[b.length-1].classList.contains('flo-typing')}", arg=n0, timeout=30000)
    last = pg.locator('#flo-root .flo-bot').last
    return last.inner_text(), [a.get_attribute('href') for a in last.locator('a').all()]
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--headless=new"], proxy={"server": "socks5://127.0.0.1:1080"})
    k = 0
    for vw, tag in ((390, 'm'), (1280, 'd')):
        ctx = br.new_context(viewport={"width": vw, "height": 844 if vw == 390 else 900}, user_agent=UA, has_touch=(vw == 390)); pass
        for name, path in PAGES:
            pid = HP[k % len(HP)]; k += 1; row = {'page': name, 'vw': vw}
            pg = ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
            try:
                resp = pg.goto(B + path, wait_until="domcontentloaded", timeout=60000); row['status'] = resp.status if resp else None
                bt = pg.query_selector("button:has-text('Essential only')")
                pg.wait_for_timeout(2500)
                bt = pg.query_selector("button:has-text('Essential only')")
                if bt:
                    try: bt.click(timeout=2000)
                    except Exception: pass
                if name == 'builder': pg.evaluate("document.getElementById('auf-site-builder')&&document.getElementById('auf-site-builder').scrollIntoView()")
                pg.wait_for_selector('#flo-root .flo-launch', state='visible', timeout=15000)
                bb = pg.locator('#flo-root .flo-launch').bounding_box(); row['button'] = bool(bb and bb['x'] >= 0 and bb['x'] + bb['width'] <= vw + 1)
                row['tags'] = pg.evaluate("document.querySelectorAll('script[data-flo]').length")
                pg.click('#flo-root .flo-launch'); pg.wait_for_selector('#flo-root .flo-panel', state='visible', timeout=5000)
                row['header_flo'] = pg.locator('#flo-root .flo-ttl b').inner_text() == 'Flo'
                row['greeting_flo'] = "I'm Flo" in pg.locator('#flo-root .flo-bot').first.inner_text()
                row['label'] = 'automated answers' in pg.locator('#flo-root .flo-ttl span').inner_text()
                if name == 'builder':
                    a, l = ask(pg, 'How does the website builder work?'); row['builder_q'] = ('layout preview' in a and 'not a published' in a, l)
                    links.update(l)
                prod = by[pid]; a, l = ask(pg, QS[pid])
                row['product_q'] = (prod['name'] in a and prod['price_text'] in a and prod['url'] in l, QS[pid], a.split('\n')[0][:80])
                links.update(l)
                a2, l2 = ask(pg, 'What are the newest AI tools?')
                row['newtool_q'] = (KB['newest']['date'] in a2 and any(x.startswith('/t/') for x in l2), a2[:60])
                links.update(l2)
                if name == 'home' and vw == 390:
                    a3, l3 = ask(pg, 'What is the weather in Delhi tomorrow?'); row['unknown_q'] = ("I don't know that yet" in a3, l3); links.update(l3)
                pg.wait_for_timeout(300)
                if name in ('home', 'products', 'tool-10web', 'builder', 'agent-skills'): pg.screenshot(path=f'/workspace/flo/shots/{name}-{tag}-open.png')
                pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
                row['esc_closes'] = not pg.locator('#flo-root .flo-panel').is_visible()
                row['focus_back'] = pg.evaluate("document.activeElement&&document.activeElement.classList.contains('flo-launch')")
                pg.click('#flo-root .flo-launch'); pg.click('#flo-root .flo-x'); pg.wait_for_timeout(200)
                row['x_closes'] = not pg.locator('#flo-root .flo-panel').is_visible()
                row['hscroll'] = pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
                if name in ('home', 'tool-10web'): pg.screenshot(path=f'/workspace/flo/shots/{name}-{tag}-closed.png')
            except Exception as e:
                row['error'] = str(e)[:200]
            row['js_errors'] = errs[:3]; results.append(row); print(json.dumps(row, ensure_ascii=False), flush=True); pg.close()
        ctx.close()
    br.close()
# answer links return 200
bad = []; links = {u for u in links if u}
for u in sorted(links):
    x = fetch('GET', B + u.split('#')[0], {"User-Agent": UA}, None)
    if x.status_code != 200: bad.append((u, x.status_code))
print('LINKS', len(links), 'bad', bad, flush=True)
# disabled AI hook
x = SES.get(B + '/api/flo-ai.php', headers={"User-Agent": UA}); print('AI-HOOK', x.status_code, x.text[:90])
# length limit + rate limit (last)
x = SES.post(B + '/api/flo-chat.php', json={'q': 'x' * 301}, headers={"User-Agent": UA}); print('LEN-LIMIT', x.status_code, x.json().get('error'))
codes = []
for i in range(24):
    codes.append(SES.post(B + '/api/flo-chat.php', json={'q': 'hi'}, headers={"User-Agent": UA}).status_code)
print('RATE-LIMIT codes', codes)
json.dump(results, open('/workspace/flo/shots/results.json', 'w'), indent=1)
