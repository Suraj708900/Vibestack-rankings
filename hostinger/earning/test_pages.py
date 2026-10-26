"""Playwright checks for the two draft preview pages. /api/contact is mocked: no real enquiry is created.
Run: /workspace/shotvenv/bin/python3 test_pages.py  (screenshots go to ./shots or SHOTS env)"""
from playwright.sync_api import sync_playwright
import json, os, re
LIVE=os.environ.get('LIVE')=='1'; B='https://aiuseflow.com' if LIVE else 'https://preview.aiuseflow.com'; S=os.environ.get('SHOTS','shots'); os.makedirs(S,exist_ok=True); res=[]; fails=[]
def pick(pg,sel):
    pg.locator(sel).locator('xpath=..').click()
    assert pg.locator(sel).is_checked(), sel
def chk(c,k,cond):
    c.setdefault('checks',{})[k]=bool(cond)
    if not cond: fails.append(f"{c['page']}/{c['dev']}: {k}")
with sync_playwright() as p:
    br=p.chromium.launch()
    for dev,vp in [('desktop',{'width':1366,'height':900}),('mobile',{'width':390,'height':844})]:
        ctx=br.new_context(viewport=vp, is_mobile=dev=='mobile', has_touch=dev=='mobile', color_scheme='dark')
        for slug in ['ai-website-audit','hire-me']:
            pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); sent=[]
            if LIVE:  # never generate real analytics/ad traffic from tests on the live site
                pg.route(re.compile(r'https?://([^/]*\.)?(googletagmanager|google-analytics|googlesyndication|doubleclick|googleadservices|adtrafficquality)\.[a-z.]+/.*'),lambda r:r.abort())
            pg.route('**/api/contact',lambda r:(sent.append(r.request.post_data),r.fulfill(status=200,content_type='application/json',body='{"ok":true}')))
            pg.goto(f'{B}/{slug}?t={os.getpid()}',wait_until='networkidle'); c={'page':slug,'dev':dev}
            rb=pg.locator('meta[name=robots]').get_attribute('content') or ''
            if LIVE:
                chk(c,'index_allowed','noindex' not in rb and pg.locator('meta[name=robots]').count()==1)
                chk(c,'no_draft_label',pg.locator('.svc-draft').count()==0 and pg.locator('.staging-ribbon').count()==0)
                chk(c,'canonical',pg.locator('link[rel=canonical]').get_attribute('href')==f'https://aiuseflow.com/{slug}')
            else:
                chk(c,'noindex','noindex' in rb)
                chk(c,'draft_label',pg.locator('.svc-draft').inner_text().startswith('DRAFT'))
            hs='document.documentElement.scrollWidth>window.innerWidth+1'
            chk(c,'no_hscroll',not pg.evaluate(hs))
            chk(c,'labels',pg.evaluate("[...document.querySelectorAll('.svc input:not([type=hidden]):not([tabindex=\"-1\"]),.svc select,.svc textarea')].every(e=>e.closest('label')||document.querySelector('label[for='+e.id+']'))"))
            pg.screenshot(path=f'{S}/{"live-" if LIVE else ""}{slug}-{dev}.png',full_page=True)
            if slug=='ai-website-audit':
                body=pg.evaluate('document.body.textContent')
                BAN=['500+','Trusted by','Expert reviewed','SEO specialists','24-48','24–48','Save 29','100+ checks','14+ page','1000+','40-120','40–120','Monetag','we guarantee','guaranteed results']
                c['banned_found']=[b for b in BAN if b.lower() in body.lower()]; chk(c,'no_banned_phrases',not c['banned_found'])
                chk(c,'example_labels',pg.locator('text=Example data — not a real site').count()>=1 and body.count('example-bakery.in')>=3 and 'few working days' in body)
                chk(c,'sticky_nav',pg.evaluate("getComputedStyle(document.querySelector('.aud-nav')).position")=='sticky' and pg.locator('.aud-nav a[href="#enquire"]').is_visible())
                chk(c,'assistant_label','Guided help (not a live chatbot)' in body)
                pg.locator('.aud-chip',has_text='competitors').click(); chk(c,'assistant_answer','ask in the enquiry' in pg.inner_text('#aud-ans') and pg.locator('.aud-chip[aria-expanded=true]').count()==1)
                pick(pg,'#sc input[name=c2][value="0"]'); chk(c,'live_insights','1 of 10' in pg.inner_text('#sc-count') and 'Speed' in pg.inner_text('#sc-ins'))
                pg.evaluate("document.documentElement.setAttribute('data-theme','light')"); pg.wait_for_timeout(150)
                pg.screenshot(path=f'{S}/{slug}-{dev}-light.png',full_page=True); chk(c,'no_hscroll_light',not pg.evaluate(hs))
                pg.evaluate("document.documentElement.removeAttribute('data-theme')")
                pg.click('#sc button[type=submit]'); chk(c,'selfcheck_url_required','website address' in pg.inner_text('#err-sc-url'))
                pg.fill('#sc-url','not a url'); pg.click('#sc button[type=submit]'); chk(c,'selfcheck_bad_url',pg.get_attribute('#sc-url','aria-invalid')=='true')
                pg.fill('#sc-url','example-bakery.in'); pg.click('#sc button[type=submit]'); chk(c,'selfcheck_needs_answers','left' in pg.inner_text('#err-sc-url'))
                for i in range(10): pick(pg,f'#sc input[name=c{i}][value="{"2" if i%3 else "0"}"]')
                pg.click('#sc button[type=submit]'); txt=pg.inner_text('#sc-out')
                c['selfcheck_score']=pg.locator('#sc-out .svc-big').inner_text()
                chk(c,'selfcheck_score',c['selfcheck_score']=='60/100' and 'did not scan' in txt and 'pagespeed.web.dev' in pg.inner_html('#sc-out'))
                pg.wait_for_timeout(600); pg.locator('#sc-out').screenshot(path=f'{S}/{slug}-{dev}-selfcheck.png')
                pg.click('#sc-use'); chk(c,'selfcheck_prefill',pg.input_value('#f-site')=='https://example-bakery.in/' and 'Self-check score: 60/100' in pg.input_value('#f-msg'))
                chk(c,'est_default',pg.inner_text('#est-total')=='₹4,999' and 'Indicative' in pg.inner_text('#est-out'))
                pick(pg,'#est input[value=m]'); pick(pg,'#est input[value=ai]'); pick(pg,'#est input[value=call]')
                c['est_total']=pg.inner_text('#est-total'); chk(c,'est_calc',c['est_total']=='₹10,997')
                pick(pg,'#est input[value=l]'); chk(c,'est_large',pg.inner_text('#est-total')=='Custom quote')
                pick(pg,'#est input[value=m]'); pg.locator('#est-out').screenshot(path=f'{S}/{slug}-{dev}-estimator.png')
                pg.click('#est-use'); chk(c,'est_prefill','Up to 20 pages' in pg.input_value('#f-msg') and 'Indicative: ₹10,997' in pg.locator('#svc-form [name=summary]').input_value())
            else:
                pg.click('#qz button[type=submit]'); chk(c,'quiz_needs_answers','4 left' in pg.inner_text('#err-qz'))
                def quiz(g,n,t,s):
                    for k,v in [('goal',g),('n',n),('tools',t),('site',s)]: pick(pg,f'#qz input[name={k}][value={v}]')
                    pg.click('#qz button[type=submit]'); return pg.inner_text('#qz-out h3')
                c['quiz']={'lead':quiz('lead','one','simple','yes'),'faq':quiz('faq','one','web','yes'),'many':quiz('lead','many','many','yes')}
                chk(c,'quiz_logic',c['quiz']=={'lead':'Single n8n workflow setup','faq':'Website FAQ chatbot with lead routing','many':'Custom / bigger job'})
                quiz('faq','one','web','yes'); pg.wait_for_timeout(400); pg.locator('#qz-out').screenshot(path=f'{S}/{slug}-{dev}-quiz.png')
                pg.click('#qz-use'); chk(c,'quiz_prefill',pg.input_value('#f-need')=='Website chatbot' and '₹15,999' in pg.input_value('#f-msg'))
                pg.locator('[data-uc="Enquiry → Google Sheet"]').click(); chk(c,'usecase_prefill',pg.input_value('#f-need')=='n8n workflow' and 'Enquiry → Google Sheet' in pg.input_value('#f-msg'))
            n=len(pg.locator('.svc-faq details').all()); pg.locator('.svc-faq summary').first.focus(); pg.keyboard.press('Enter')
            chk(c,'faq_keyboard',n>=6 and pg.locator('.svc-faq details').first.get_attribute('open') is not None)
            chk(c,'no_hscroll_after',not pg.evaluate(hs))
            # empty form warning (clear prefill)
            pg.fill('#f-name',''); pg.fill('#f-email',''); pg.fill('#f-msg',''); pg.fill('#f-site','')
            pg.click('#svc-form button[type=submit]'); c['empty_msg']=pg.inner_text('#svc-msg'); chk(c,'empty_warning','Please fix' in c['empty_msg'] and not sent)
            pg.fill('#f-name','Test User'); pg.fill('#f-email','test@example.com'); pg.fill('#f-msg','Testing the draft enquiry form only (mocked).')
            pg.fill('#f-site','bad url'); pg.locator('#f-site').blur(); pg.click('#svc-form button[type=submit]'); chk(c,'url_validation',not sent and pg.get_attribute('#f-site','aria-invalid')=='true')
            pg.fill('#f-site','example-bakery.in')
            pg.wait_for_timeout(3100); pg.click('#svc-form button[type=submit]'); pg.wait_for_selector('#svc-msg.ok',timeout=5000)
            b=json.loads(sent[0]); c['msg_head']=b['message'].split('\n')[:3]; chk(c,'mock_sent',len(sent)==1 and b['subject']=='general' and 'https://example-bakery.in/' in b['message'])
            pg.locator('#svc-form').screenshot(path=f'{S}/{slug}-{dev}-form-sent.png')
            c['js_errors']=errs; chk(c,'no_js_errors',not errs); res.append(c); pg.close()
    br.close()
print(json.dumps(res,indent=1,ensure_ascii=False)); print('FAILS:',fails or 'none')
