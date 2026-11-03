#!/usr/bin/env python3
"""Phase 4 browser test (blogs, tools, media, builder) (Playwright, box Chrome, normal UA). Local mode runs setup + 2FA enrollment; screenshots at 390 and 1280."""
import base64, hashlib, hmac, struct, sys, time, os, re
from playwright.sync_api import sync_playwright
BASE, TOKFILE, OUT, SITE = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]; os.makedirs(OUT, exist_ok=True)
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
def totp(sec, off=0):
    k = base64.b32decode(sec + '=' * (-len(sec) % 8)); h = hmac.new(k, struct.pack('>Q', int(time.time() // 30) + off), hashlib.sha1).digest(); o = h[19] & 15
    return '%06d' % ((struct.unpack('>I', h[o:o + 4])[0] & 0x7fffffff) % 1000000)
fails = 0; errors = []
def t(n, ok):
    global fails; print(('PASS ' if ok else 'FAIL ') + n); fails += 0 if ok else 1
NAV = ['dashboard', 'builder', 'blogs', 'tools', 'products', 'orders', 'seo', 'assistant', 'media', 'settings', 'backup', 'team', 'reports', 'security']
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome') if os.path.exists('/opt/google/chrome/chrome') else p.chromium.launch()
    ctx = b.new_context(user_agent=UA, viewport={'width': 1280, 'height': 900}); pg = ctx.new_page()
    pg.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(BASE); pg.wait_for_selector('#f-login')
    pg.click('a[href="#/setup"]'); pg.wait_for_selector('#f-setup')
    pg.fill('#tk', open(TOKFILE).read().strip()); pg.fill('#em', 'kamdevsuraj03@gmail.com'); pg.fill('#nm', 'Suraj'); pg.fill('#pw', 'Test-only-pass-123!'); pg.fill('#pw2', 'Test-only-pass-123!')
    pg.click('button[type=submit]'); pg.wait_for_selector('#f-en'); sec = pg.inner_text('#sec').replace(' ', '')
    pg.fill('#cd', totp(sec)); pg.click('#f-en button[type=submit]'); pg.wait_for_selector('.codes'); t('recovery codes shown', len(pg.query_selector_all('.codes span')) == 10)
    pg.click('#dn'); pg.wait_for_selector('#stats .stat')
    pg.on('dialog', lambda d: d.accept())
    def shots(name):
        time.sleep(0.6); pg.screenshot(path=f'{OUT}/{name}-1280.png', full_page=True); pg.set_viewport_size({'width': 390, 'height': 844}); time.sleep(0.6)
        pg.screenshot(path=f'{OUT}/{name}-390.png', full_page=True); sw = pg.evaluate('document.documentElement.scrollWidth'); t(f'{name}: no overflow at 390 ({sw})', sw <= 392); pg.set_viewport_size({'width': 1280, 'height': 900})
    def toast(txt): pg.wait_for_selector(f'.toast:has-text("{txt}")', timeout=20000); return True
    # Blogs
    pg.goto(BASE + '#/blogs'); pg.wait_for_selector('#bl table'); n = len(pg.query_selector_all('#bl tr')) - 1; t(f'blogs list shows posts ({n})', n > 10); shots('blogs')
    pg.fill('#bq', 'mouse'); time.sleep(0.3); t('blog search filters', 0 < len(pg.query_selector_all('#bl tr')) - 1 < n)
    slug = 'ai-agent-mouse-brain-surgery'; pg.goto(BASE + '#/blogs/edit/' + slug); pg.wait_for_selector('#bf'); shots('blog-edit')
    pg.fill('#f_title', 'UI Test Edited Title'); pg.fill('#f_seo_title', 'UI test SEO title'); pg.click('#bf button[type=submit]'); t('blog draft saved', toast('Draft saved'))
    pg.wait_for_selector('#vh'); time.sleep(1); t('blog versions listed (>=2)', len(pg.query_selector_all('#vh tr')) >= 3)
    live = open(f'{SITE}/blog/{slug}.html').read(); t('save does not change staging page', 'UI Test Edited Title' not in live)
    pg.click('#bpub'); t('blog published', toast('Published')); time.sleep(0.5); live = open(f'{SITE}/blog/{slug}.html').read()
    t('published page has new title + pinned assets', 'UI Test Edited Title' in live and 'style.min.css?v=e877414890' in live and 'site.min.js?v=5ad6315f63' in live)
    # Tools
    pg.goto(BASE + '#/tools'); pg.wait_for_selector('#tl table'); t('tools list renders', len(pg.query_selector_all('#tl tr')) > 10); shots('tools')
    pg.goto(BASE + '#/tools/edit/10web'); pg.wait_for_selector('#tf2'); pg.fill('#tf2 [name=affiliate_url]', 'https://example.com/aff?ref=aiuf'); pg.check('#tf2 [name=affiliate_disclosure]'); pg.check('#tf2 [name=featured]'); pg.fill('#tf2 [name=rank]', '3')
    pg.click('#tf2 button[type=submit]'); t('tool draft saved', toast('Draft saved')); shots('tool-edit'); pg.click('#tpub'); t('tool published', toast('Published'))
    tp = open(f'{SITE}/t/10web.html').read(); t('tool page has rel=sponsored affiliate', 'example.com/aff?ref=aiuf' in tp and 'sponsored' in tp)
    # Media
    pg.goto(BASE + '#/media'); pg.wait_for_selector('#mu'); pg.set_input_files('#mu input[name=file]', '/tmp/ui-test.png'); pg.fill('#mu input[name=alt]', 'UI test image')
    pg.click('#mu button[type=submit]'); t('media uploaded', toast('Uploaded')); pg.wait_for_selector('#ml img[alt="UI test image"]'); shots('media')
    ok = pg.evaluate("[...document.querySelectorAll('#ml img')].every(i => i.complete && i.naturalWidth > 0)"); t('uploaded image loads', ok)
    # Builder
    pg.goto(BASE + '#/builder'); pg.wait_for_selector('#pn'); shots('builder-list')
    pg.fill('#pn input[name=title]', 'UI Landing'); pg.fill('#pn input[name=slug]', 'ui-landing'); pg.click('#pn button[type=submit]')
    pg.wait_for_function('() => window.__builderReady === true', timeout=30000); t('builder loads GrapesJS', True); time.sleep(1.5)
    t('builder has 8 blocks', pg.evaluate('() => gjsEditor.Blocks.getAll().length') == 8)
    pg.evaluate("() => gjsEditor.addComponents('<section id=\"uit\"><h2>Builder UI test</h2><a href=\"/\">Go</a></section>')"); time.sleep(0.3)
    pg.click('#undo'); time.sleep(0.3); t('undo removes block', 'Builder UI test' not in pg.evaluate('() => gjsEditor.getHtml()'))
    pg.click('#redo'); time.sleep(0.3); t('redo restores block', 'Builder UI test' in pg.evaluate('() => gjsEditor.getHtml()'))
    pg.click('[data-dev=Mobile]'); time.sleep(0.5); t('mobile device view', pg.evaluate('() => gjsEditor.getDevice()') == 'Mobile'); pg.screenshot(path=f'{OUT}/builder-mobile-view-1280.png')
    pg.click('[data-dev=Tablet]'); time.sleep(0.5); t('tablet device view', pg.evaluate('() => gjsEditor.getDevice()') == 'Tablet'); pg.click('[data-dev=Desktop]'); time.sleep(0.5); pg.screenshot(path=f'{OUT}/builder-1280.png')
    pg.click('#save'); pg.wait_for_selector('#msg div:has-text("Draft saved")', timeout=15000); t('builder saves', True)
    pg.click('#pub'); pg.wait_for_selector('#msg div:has-text("Published")', timeout=15000); lp = open(f'{SITE}/lp/ui-landing.html').read()
    t('builder published to /lp/ with noindex + pinned css', 'Builder UI test' in lp and 'noindex' in lp and 'e877414890' in lp)
    pg.reload(); pg.wait_for_function('() => window.__builderReady === true', timeout=30000); t('builder reload keeps saved content', 'Builder UI test' in pg.evaluate('() => gjsEditor.getHtml()'))
    pg.set_viewport_size({'width': 390, 'height': 844}); time.sleep(1); pg.screenshot(path=f'{OUT}/builder-390.png'); pg.set_viewport_size({'width': 1280, 'height': 900})
    pg.goto(BASE + '#/builder'); pg.wait_for_selector('#pn'); pg.fill('#pn input[name=title]', 'Home copy'); pg.fill('#pn input[name=slug]', 'home-copy'); pg.select_option('#pn select', 'home'); pg.click('#pn button[type=submit]')
    pg.wait_for_function('() => window.__builderReady === true', timeout=30000); time.sleep(2); t('homepage copy loads in builder', len(pg.evaluate('() => gjsEditor.getHtml()')) > 2000); pg.screenshot(path=f'{OUT}/builder-home-copy-1280.png')
    pg.goto(BASE + '#/dashboard'); pg.wait_for_selector('#stats .stat')
    real = [e for e in errors if 'status of 401' not in e and 'status of 403' not in e and 'status of 404' not in e]
    t('no JS errors (' + '; '.join(real)[:400] + ')', not real)
    b.close()
print('FAILED: %d' % fails if fails else 'ALL PHASE 4 UI TESTS PASSED'); sys.exit(1 if fails else 0)
