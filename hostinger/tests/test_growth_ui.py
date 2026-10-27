"""Playwright UI checks for the growth pages on preview (1366 + 390, dark + light).
POST /api/audit.php is mocked with a saved real preview report (MOCK_REPORT json) so UI runs spend no real audits.
Run: /workspace/shotvenv/bin/python3 test_growth_ui.py [BASE]   (SHOTS env = screenshot dir)"""
import json, os, sys
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else 'https://preview.aiuseflow.com'
S = os.environ.get('SHOTS', 'shots'); os.makedirs(S, exist_ok=True)
MOCK = json.load(open(os.environ.get('MOCK_REPORT', '/workspace/growth-platform/real-a1a731.json')))
RID = MOCK['id']
TOOLS = ['serp-preview', 'robots-txt', 'sitemap-generator', 'meta-tag-generator', 'schema-generator', 'utm-builder', 'redirect-generator', 'hreflang-generator', 'keyword-density', 'image-size-calculator', 'http-header-checker']
PAGES = ['audit-tool', 'seo-tools/', f'report/{RID}', 'ai-website-audit'] + ['seo-tools/' + t for t in TOOLS]
P = F = 0; fails = []; bgs = {}
def chk(name, cond, info=''):
    global P, F
    if cond: P += 1
    else: F += 1; fails.append(f'{name} {str(info)[:200]}')
HDR = {'ok': True, 'url': 'https://aiuseflow.com/', 'final_url': 'https://aiuseflow.com/', 'status': 200, 'hops': [], 'ttfb_ms': 40, 'headers': {'content-type': 'text/html; charset=utf-8', 'x-content-type-options': 'nosniff'}}
def route(r):
    if r.request.method == 'POST':
        try: b = json.loads(r.request.post_data or '{}')
        except Exception: b = {}
        if b.get('action') == 'headers': return r.fulfill(status=200, content_type='application/json', body=json.dumps(HDR))
        return r.fulfill(status=200, content_type='application/json', body=json.dumps(MOCK))
    return r.continue_()
with sync_playwright() as p:
    br = p.chromium.launch()
    for dev, vp in [('desktop', {'width': 1366, 'height': 900}), ('mobile', {'width': 390, 'height': 844})]:
        for theme in ('dark', 'light'):
            ctx = br.new_context(viewport=vp, is_mobile=dev == 'mobile', has_touch=dev == 'mobile', color_scheme=theme)
            for slug in PAGES:
                pg = ctx.new_page(); errs = []; cons = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                pg.on('console', lambda m: cons.append(m.text) if m.type == 'error' and 'googlesyndication' not in m.text and 'Failed to load resource' not in m.text else None)
                pg.route('**/api/audit.php', route)
                pg.goto(f'{B}/{slug}', wait_until='networkidle'); tag = f'{slug}/{dev}/{theme}'
                bgs.setdefault(f'{slug}/{dev}', {})[theme] = pg.evaluate("getComputedStyle(document.body).backgroundColor")
                chk(f'{tag} noindex', 'noindex' in (pg.locator('meta[name=robots]').first.get_attribute('content') or ''))
                chk(f'{tag} one h1', pg.locator('h1').count() == 1, pg.locator('h1').count())
                chk(f'{tag} labels', pg.evaluate("[...document.querySelectorAll('main input:not([type=hidden]),main select,main textarea')].filter(e=>e.offsetParent&&e.tabIndex>=0).every(e=>e.closest('label')||(e.id&&document.querySelector('label[for=\"'+e.id+'\"]'))||e.getAttribute('aria-label'))"))
                chk(f'{tag} buttons named', pg.evaluate("[...document.querySelectorAll('main button')].every(b=>(b.textContent.trim()||b.getAttribute('aria-label')))"))
                if slug == 'audit-tool':
                    pg.locator('#ga-form [name=url]').focus(); pg.keyboard.type('aiuseflow.com/ai-website-audit'); pg.wait_for_timeout(1300); pg.keyboard.press('Enter')
                    pg.wait_for_selector('#ga-out .gp-ring', timeout=10000)
                    chk(f'{tag} ring aria', f"Overall score {MOCK['report']['score']}" in (pg.locator('#ga-out .gp-ring').get_attribute('aria-label') or ''))
                    chk(f'{tag} checks rendered', pg.locator('#ga-out details').count() == len(MOCK['report']['checks']), pg.locator('#ga-out details').count())
                    chk(f'{tag} focus moved to results', pg.evaluate("document.activeElement.tagName") in ('H2', 'H3'))
                    chk(f'{tag} share link', pg.locator(f'#ga-out a[href*="/report/{RID}"]').count() >= 1)
                    chk(f'{tag} psi notice honest', 'not configured' in pg.locator('#ga-psi-note').inner_text())
                if slug.startswith('seo-tools/') and slug != 'seo-tools/':
                    for el in pg.locator('main input[type=text], main input[type=url], main input:not([type]), main textarea').all():
                        if el.is_visible() and el.is_editable() and not el.input_value():
                            el.fill('https://example.com/page' if 'url' in ((el.get_attribute('name') or '') + (el.get_attribute('id') or '') + (el.get_attribute('type') or '')) else 'example seo tools example')
                    for b in pg.locator('main button:not([data-copy])').all():
                        if b.is_visible() and b.is_enabled() and 'copy' not in b.inner_text().lower(): b.click(); pg.wait_for_timeout(200)
                    out = pg.evaluate("[...document.querySelectorAll('main output, main pre, main [data-o], main textarea[readonly], main [aria-live], main table')].map(e=>e.value||e.textContent||'').join('').trim().length")
                    chk(f'{tag} tool produced output', out > 0, out)
                if slug == 'seo-tools/robots-txt':
                    t = json.dumps("User-agent: *\nDisallow: /a\nAllow: /a/b\n")
                    res = pg.evaluate(f"(()=>{{const f=x=>{{const r=window.__robotsTest({t},x,'bingbot');return String(r).indexOf('ALLOWED')>=0?true:(String(r).indexOf('BLOCKED')>=0?false:null)}};return [f('/a/x'),f('/a/b/c'),f('/z')]}})()")
                    chk(f'{tag} robots tester', res == [False, True, True], res)
                if slug == 'seo-tools/':
                    n0 = pg.locator('#gt-list li:visible').count(); pg.fill('#gt-q', 'robots'); pg.wait_for_timeout(200)
                    chk(f'{tag} hub search filters', 0 < pg.locator('#gt-list li:visible').count() < n0)
                if slug.startswith('report/'):
                    chk(f'{tag} report content', 'aiuseflow.com' in pg.locator('main').inner_text() and pg.locator('a[href*="wa.me"]').count() == 1 and pg.locator('meta[property="og:image"]').count() == 1)
                pg.keyboard.press('Tab'); pg.keyboard.press('Tab')
                chk(f'{tag} keyboard focus visible', pg.evaluate("(()=>{const a=document.activeElement;if(!a||a===document.body)return false;const s=getComputedStyle(a);return s.outlineStyle!=='none'||s.boxShadow!=='none'})()"))
                chk(f'{tag} no horizontal scroll', not pg.evaluate('document.documentElement.scrollWidth>window.innerWidth+1'), pg.evaluate('document.documentElement.scrollWidth'))
                chk(f'{tag} no JS errors', not errs and not cons, errs + cons)
                if theme == 'dark' or slug in ('audit-tool', f'report/{RID}', 'seo-tools/'):
                    pg.screenshot(path=f"{S}/{slug.strip('/').replace(RID, 'id').replace('/', '_')}-{dev}-{theme}.png", full_page=True)
                pg.close()
            ctx.close()
    br.close()
for k, v in bgs.items(): chk(f'{k} light/dark differ', v.get('dark') != v.get('light'), v)
print(f'{P} passed, {F} failed'); [print('  FAIL', x) for x in fails]
sys.exit(1 if F else 0)
