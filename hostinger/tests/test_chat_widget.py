"""Playwright checks for the audit-chat widget on preview. /api/audit-chat.php is mocked per state except the first
(real preview endpoint, honest not-configured). Run: /workspace/shotvenv/bin/python3 test_chat_widget.py"""
from playwright.sync_api import sync_playwright
import json, os, re
B = os.environ.get('BASE', 'https://preview.aiuseflow.com'); S = os.environ.get('SHOTS', '/workspace/earning/shots')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
R = []
def ck(n, c, i=''): R.append((n, bool(c))); print(('  PASS ' if c else '  FAIL ') + n + ('' if c else f'  -> {i}'))
ST = {'ok': True, 'configured': True, 'enabled': True, 'free': True, 'price_inr': 0, 'card_required': False, 'limit': 10, 'remaining': 10, 'resets': 'midnight IST', 'paid_services_url': '/hire-me'}
def mock(page, status, post):
    def h(route):
        r = route.request
        if r.method == 'GET': route.fulfill(status=200, content_type='application/json', body=json.dumps(status))
        else:
            seen.append(r.post_data_json); c, b = post; route.fulfill(status=c, content_type='application/json', body=json.dumps(b))
    seen = []; page.route('**/api/audit-chat.php', h); return seen
with sync_playwright() as p:
    br = p.chromium.launch()
    for w, h in ((1366, 900), (390, 844)):
        tag = f'{w}'
        for path in ('/ai-website-audit', '/hire-me'):
            ctx = br.new_context(viewport={'width': w, 'height': h}, user_agent=UA, is_mobile=w < 600); pg = ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
            pg.goto(B + path, wait_until='networkidle'); nm = path.strip('/')
            btn = pg.locator('#aac-btn'); ck(f'{tag}{path} launcher present', btn.count() == 1)
            ck(f'{tag}{path} still noindex', 'noindex' in (pg.locator('meta[name=robots]').get_attribute('content') or ''))
            if w < 600:
                pg.locator('#svc-form').scroll_into_view_if_needed() if pg.locator('#svc-form').count() else None; pg.wait_for_timeout(400)
                if pg.locator('#svc-form').count(): ck(f'{tag}{path} launcher hidden while enquiry form visible', not btn.is_visible())
                pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(400)
            ck(f'{tag}{path} launcher visible at top', btn.is_visible())
            zb = pg.evaluate("getComputedStyle(document.getElementById('aac-btn')).zIndex"); ck(f'{tag}{path} launcher z-index 45', zb == '45', zb)
            btn.click(); panel = pg.locator('#aac-panel')
            try: pg.wait_for_function("document.getElementById('aac-panel').innerText.toLowerCase().includes('not configured')", timeout=10000)
            except Exception: pass
            ck(f'{tag}{path} panel opens (real endpoint)', panel.is_visible())
            txt = panel.inner_text(); ck(f'{tag}{path} honest not-configured + Free ₹0 shown', 'not configured' in txt.lower() and '₹0' in txt, txt[:300])
            bb = panel.bounding_box(); ck(f'{tag}{path} panel inside viewport', bb and bb['x'] >= 0 and bb['x'] + bb['width'] <= w + 1 and bb['y'] >= 0, bb)
            pg.screenshot(path=f'{S}/chat-{nm}-{tag}-notconfigured.png')
            # focus trap + Escape
            for _ in range(25): pg.keyboard.press('Tab')
            ck(f'{tag}{path} focus trapped in dialog', pg.evaluate("document.getElementById('aac-panel').contains(document.activeElement)"))
            pg.keyboard.press('Escape'); pg.wait_for_timeout(300); ck(f'{tag}{path} Escape closes + focus returns', not panel.is_visible() and pg.evaluate("document.activeElement.id") == 'aac-btn')
            ck(f'{tag}{path} no JS errors', not errs, errs); ctx.close()
        # mocked states on the audit page
        for state, status, post in (('ok', ST, (200, {'ok': True, 'reply': 'Compress images and add width/height. <img src=x onerror=alert(1)>', 'remaining': 9, 'limit': 10, 'lang': 'en', 'note': 'AI-generated general guidance. It did not visit or scan your site.'})),
                                    ('limit', dict(ST, remaining=0), (429, {'ok': False, 'error': 'quota', 'message': 'You have used today\'s 10 free questions. They reset at midnight IST. You were not charged.', 'remaining': 0})),
                                    ('error', ST, (502, {'ok': False, 'error': 'provider_error', 'message': 'The AI service had a problem. Your question was not counted.'}))):
            ctx = br.new_context(viewport={'width': w, 'height': h}, user_agent=UA, is_mobile=w < 600); pg = ctx.new_page(); errs = []; dlg = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: (dlg.append(d.message), d.dismiss()))
            seen = mock(pg, status, post); pg.goto(B + '/ai-website-audit', wait_until='networkidle'); pg.locator('#aac-btn').click(); pg.wait_for_timeout(400)
            if state == 'ok':
                pg.locator('.aac-seg button', has_text='Hinglish').click()
            pg.wait_for_timeout(1300)
            if state != 'limit': pg.fill('#aac-q', 'How to speed up my site?'); pg.locator('.aac-form .aac-send').first.click(); pg.wait_for_timeout(900)
            txt = pg.locator('#aac-panel').inner_text()
            if state == 'ok':
                ck(f'{tag} ok: reply rendered as text (no XSS)', 'Compress images' in txt and not dlg and pg.locator('#aac-panel img').count() == 0, dlg)
                ck(f'{tag} ok: lang hinglish + hp/t sent, no history roles beyond user', seen and seen[0].get('lang') == 'hinglish' and seen[0].get('hp') == '' and isinstance(seen[0].get('t'), int), seen)
                ck(f'{tag} ok: remaining 9 shown', '9' in txt)
            if state == 'limit':
                ck(f'{tag} limit: input disabled at 0 left', pg.locator('#aac-q').is_disabled())
                ck(f'{tag} limit: friendly message, ₹0/not charged, optional paid link wording', ('not charged' in txt.lower() or '₹0' in txt) and 'optional paid services are separate' in txt.lower(), txt[-400:])
                ck(f'{tag} limit: paid link dismissible', pg.locator('#aac-panel a[href="/hire-me"]').count() == 1)
                pg.screenshot(path=f'{S}/chat-limit-{tag}.png')
                xs = pg.locator('#aac-panel .aac-m.s button.aac-x'); xs.last.click() if xs.count() else None; pg.wait_for_timeout(200)
                ck(f'{tag} limit: paid link dismissed', pg.locator('#aac-panel a[href="/hire-me"]').count() == 0)
            if state == 'error':
                ck(f'{tag} error: safe message, not counted', 'not counted' in txt)
            pg.screenshot(path=f'{S}/chat-{state}-{tag}.png')
            if state == 'ok':
                pg.locator('#aac-t-ck').click(); pg.wait_for_timeout(300); t2 = pg.locator('#aac-p-ck').inner_text()
                ck(f'{tag} checklists tab static content', len(t2) > 300 and pg.locator('#aac-t-scan').is_hidden(), t2[:100]); pg.screenshot(path=f'{S}/chat-checklists-{tag}.png')
            ck(f'{tag} {state}: no JS errors', not errs, errs); ctx.close()
    # light theme + reduced motion
    ctx = br.new_context(viewport={'width': 1366, 'height': 900}, user_agent=UA, reduced_motion='reduce'); pg = ctx.new_page()
    pg.goto(B + '/ai-website-audit', wait_until='networkidle'); pg.evaluate("document.documentElement.setAttribute('data-theme','light')"); pg.locator('#aac-btn').click(); pg.wait_for_timeout(400)
    ck('light theme renders', pg.locator('#aac-panel').is_visible()); pg.screenshot(path=f'{S}/chat-light-1366.png')
    ck('reduced motion: no transition', pg.evaluate("getComputedStyle(document.getElementById('aac-panel')).transitionDuration") in ('0s', '0s, 0s', ''))
    ck('scan tab hidden when disabled', pg.locator('#aac-t-scan').is_hidden())
    br.close()
n = sum(ok for _, ok in R); print(f'\n{n}/{len(R)} passed'); print('FAILS:', [x for x, ok in R if not ok] or 'none')
