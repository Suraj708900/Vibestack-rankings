import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='dark', device_scale_factor=2, is_mobile=True, has_touch=True,
              user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36')
        pg = await ctx.new_page(); out = {}
        for u in ('https://aiuseflow.com/', 'https://aiuseflow.com/blog/ai-solutions-for-business.html', 'https://aiuseflow.com/t/cursor.html'):
            await pg.goto(u, wait_until='domcontentloaded'); await pg.wait_for_selector('footer', timeout=30000); await pg.wait_for_timeout(1500)
            out[u] = {'nav': await pg.evaluate("!!document.querySelector('.nav-more-list a[href=\"/agent-skills/\"]')"),
                      'footer': await pg.evaluate("!!document.querySelector('footer a[href=\"/agent-skills/\"]')")}
        await pg.goto('https://aiuseflow.com/', wait_until='domcontentloaded'); await pg.wait_for_selector('.nav-toggle'); await pg.wait_for_timeout(2500)
        for t in ('Essential only',):
            if await pg.locator(f'text={t}').count(): await pg.click(f'text={t}')
        await pg.click('.nav-toggle'); await pg.wait_for_timeout(500)
        if await pg.locator('.nav-more-btn').is_visible(): await pg.click('.nav-more-btn'); await pg.wait_for_timeout(500)
        l = pg.locator('.nav-more-list a[href="/agent-skills/"]')
        out['visible_in_menu'] = await l.is_visible()
        if out['visible_in_menu']: await l.scroll_into_view_if_needed()
        await pg.screenshot(path='shots/live-mobile-nav-agent-skills.png')
        if out['visible_in_menu']:
            await l.click(); await pg.wait_for_load_state('domcontentloaded'); out['clicked_to'] = pg.url
        print(json.dumps(out, indent=1)); await b.close()
asyncio.run(main())
