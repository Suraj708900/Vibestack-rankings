from playwright.sync_api import sync_playwright
import json
B='https://preview.aiuseflow.com'; res=[]
with sync_playwright() as p:
    br=p.chromium.launch()
    for dev,vp in [('desktop',{'width':1366,'height':900}),('mobile',{'width':390,'height':844})]:
        ctx=br.new_context(viewport=vp, is_mobile=dev=='mobile', color_scheme='dark')
        for slug in ['ai-website-audit','hire-me']:
            pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            sent=[]
            pg.route('**/api/contact',lambda r:(sent.append(r.request.post_data),r.fulfill(status=200,content_type='application/json',body='{"ok":true}')))
            pg.goto(f'{B}/{slug}',wait_until='networkidle')
            c={'page':slug,'dev':dev}
            c['noindex']=pg.locator('meta[name=robots]').get_attribute('content')
            c['h1']=pg.locator('.svc h1').inner_text()
            c['hscroll']=pg.evaluate('document.documentElement.scrollWidth>window.innerWidth+1')
            c['ga_tags']=pg.evaluate("[...document.scripts].filter(s=>/googletagmanager|adsbygoogle|gtag/.test(s.src+s.textContent)).length")
            pg.screenshot(path=f'shots/{slug}-{dev}.png',full_page=True)
            pg.click('#svc-form button'); c['empty_msg']=pg.inner_text('#svc-msg'); c['sent_empty']=len(sent)
            pg.fill('[name=name]','Test User'); pg.fill('[name=email]','test@example.com'); pg.fill('[name=message]','Testing the draft enquiry form only.')
            pg.wait_for_timeout(3100); pg.click('#svc-form button'); pg.wait_for_selector('#svc-msg.ok',timeout=5000)
            c['ok_msg']=pg.inner_text('#svc-msg'); b=json.loads(sent[0]); c['payload']={k:b[k] for k in ('subject','elapsed')}; c['msg_prefix']=b['message'].split('\n')[0]
            pg.locator('#svc-form').screenshot(path=f'shots/{slug}-{dev}-form-sent.png')
            c['js_errors']=errs; res.append(c); pg.close()
    br.close()
print(json.dumps(res,indent=1))
