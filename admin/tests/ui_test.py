#!/usr/bin/env python3
"""Browser test (Playwright, box Chrome, normal UA). Local mode runs setup + 2FA enrollment; screenshots at 390 and 1280."""
import base64, hashlib, hmac, struct, sys, time, os, re
from playwright.sync_api import sync_playwright
BASE, TOKFILE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(OUT, exist_ok=True)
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
    pg.goto(BASE); pg.wait_for_selector('#f-login'); t('login page renders', pg.is_visible('#em'))
    t('Google not configured notice', 'Google login not configured' in pg.inner_text('body'))
    pg.screenshot(path=f'{OUT}/login-1280.png'); pg.set_viewport_size({'width': 390, 'height': 844}); pg.screenshot(path=f'{OUT}/login-390.png'); pg.set_viewport_size({'width': 1280, 'height': 900})
    pg.fill('#em', 'kamdevsuraj03@gmail.com'); pg.fill('#pw', 'wrong-password-1'); pg.click('button[type=submit]'); pg.wait_for_selector('#f-login .err:not(:empty)')
    t('wrong password shows error', 'incorrect' in pg.inner_text('.err'))
    pg.click('a[href="#/setup"]'); pg.wait_for_selector('#f-setup')
    pg.fill('#tk', open(TOKFILE).read().strip()); pg.fill('#em', 'kamdevsuraj03@gmail.com'); pg.fill('#nm', 'Suraj'); pg.fill('#pw', 'Test-only-pass-123!'); pg.fill('#pw2', 'Test-only-pass-123!')
    pg.click('button[type=submit]'); pg.wait_for_selector('#f-en'); sec = pg.inner_text('#sec').replace(' ', '')
    pg.screenshot(path=f'{OUT}/enroll-1280.png')
    pg.fill('#cd', totp(sec)); pg.click('#f-en button[type=submit]'); pg.wait_for_selector('.codes'); t('recovery codes shown', len(pg.query_selector_all('.codes span')) == 10)
    pg.click('#dn'); pg.wait_for_selector('#stats .stat'); pg.wait_for_selector('#health h3'); pg.wait_for_selector('#tasks h3'); time.sleep(1)
    t('dashboard stat cards = 6', len(pg.query_selector_all('#stats .stat')) == 6)
    t('sidebar has 13 items', len(pg.query_selector_all('.nav a')) == 13)
    pg.click('#runh'); pg.wait_for_selector('#health .sub:has-text("passed")', timeout=90000); t('Run check now records a run', 'passed' in pg.inner_text('#health .sub'))
    pg.fill('#tt', 'UI test task'); pg.click('#f-task button[type=submit]'); pg.wait_for_selector('text=UI test task'); t('Add task works', True)
    pg.fill('#q', 'cursor'); pg.wait_for_selector('#qres a', timeout=5000); t('header search returns results', len(pg.query_selector_all('#qres a')) > 0); pg.keyboard.press('Escape'); pg.click('h1')
    pg.click('#bell'); pg.wait_for_selector('#nlist b'); t('notifications open', pg.is_visible('#nlist')); pg.click('h1')
    pg.click('#theme'); t('theme switch to light', pg.get_attribute('html', 'data-theme') == 'light'); pg.screenshot(path=f'{OUT}/dashboard-light-1280.png', full_page=True); pg.click('#theme')
    pg.screenshot(path=f'{OUT}/dashboard-1280.png', full_page=True)
    for n in NAV:
        pg.goto(BASE + '#/' + n); time.sleep(0.8); pg.wait_for_selector('#view h1'); body = pg.inner_text('#view')
        t(f'page {n} renders', len(body) > 20 and 'Server error' not in body)
        if n in ('team', 'backup', 'security', 'orders'): pg.screenshot(path=f'{OUT}/{n}-1280.png', full_page=True)
    pg.goto(BASE + '#/dashboard'); pg.set_viewport_size({'width': 390, 'height': 844}); time.sleep(1.5); pg.screenshot(path=f'{OUT}/dashboard-390.png', full_page=True)
    sw = pg.evaluate('document.documentElement.scrollWidth'); t(f'no horizontal overflow at 390 (scrollWidth={sw})', sw <= 392)
    pg.click('#burger'); time.sleep(0.4); pg.screenshot(path=f'{OUT}/menu-390.png'); t('mobile menu opens', 'open' in pg.get_attribute('#side', 'class')); pg.click('.nav a[data-nav=team]'); time.sleep(1)
    pg.screenshot(path=f'{OUT}/team-390.png', full_page=True); sw = pg.evaluate('document.documentElement.scrollWidth'); t(f'team no overflow at 390 ({sw})', sw <= 392)
    pg.click('#me'); pg.click('#menu [data-act=logout]'); pg.wait_for_selector('#f-login'); t('logout returns to sign-in', True)
    real = [e for e in errors if 'status of 401' not in e and 'status of 403' not in e and not ('localhost' in BASE and 'status of 404' in e)]
    t('no JS errors (' + '; '.join(real)[:300] + ')', not real)
    b.close()
print('FAILED: %d' % fails if fails else 'ALL UI TESTS PASSED'); sys.exit(1 if fails else 0)
