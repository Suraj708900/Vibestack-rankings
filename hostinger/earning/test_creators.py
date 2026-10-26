"""Playwright checks for the Creators MVP preview pages (desktop 1366 + mobile 390).
BASE=https://preview.aiuseflow.com MOCK=1  -> live preview; every POST to /api/creators.php is intercepted (nothing reaches storage).
BASE=http://127.0.0.1:8147 MOCK=0 SANDBOX=/tmp/crsb/pub/_data -> local php -S sandbox with a throwaway _data; real endpoint.
Run: /workspace/shotvenv/bin/python3 test_creators.py   (SHOTS env = screenshot dir)"""
from playwright.sync_api import sync_playwright
import json, os, glob
B=os.environ.get('BASE','https://preview.aiuseflow.com'); MOCK=os.environ.get('MOCK','1')=='1'; SB=os.environ.get('SANDBOX','')
S=os.environ.get('SHOTS','shots'); os.makedirs(S,exist_ok=True); tag='live' if MOCK else 'sandbox'; res=[]; fails=[]
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
DEMO=[{'id':'L1','name':'Asha','type':'prompt-pack','title':'SEO prompt pack','description':'Prompts for SEO briefs.','price':'₹299','link':'https://asha.example.com/p','category':'marketing','sponsored':False},
 {'id':'L2','name':'Ravi','type':'template','title':'n8n lead flow','description':'Form to sheet workflow.','price':'Free','link':'https://ravi.example.com/t','category':'automation','sponsored':True},
 {'id':'L3','name':'Meera','type':'service','title':'Logo <img src=x onerror=alert(1)>','description':'Design service.','price':'Quote','link':'https://meera.example.com','category':'design','sponsored':False},
 {'id':'L4','name':'Bad','type':'service','title':'Bad link','description':'x','price':'1','link':'javascript:alert(1)','category':'other','sponsored':False}]
def chk(c,k,cond):
    c.setdefault('checks',{})[k]=bool(cond)
    if not cond: fails.append(f"{c['page']}/{c['dev']}: {k}")
def pending(): return len(glob.glob(SB+'/storage/creators/pending/*.json')) if SB else 0
hs='document.documentElement.scrollWidth>window.innerWidth+1'
with sync_playwright() as p:
    br=p.chromium.launch()
    for dev,vp in [('desktop',{'width':1366,'height':900}),('mobile',{'width':390,'height':844})]:
        ctx=br.new_context(viewport=vp,is_mobile=dev=='mobile',has_touch=dev=='mobile',color_scheme='dark',user_agent=UA)
        for slug in ['creators/','creators/sell','creators/guidelines']:
            pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('dialog',lambda d:(errs.append('dialog '+d.message),d.dismiss()))
            posts=[]
            if MOCK: pg.route('**/api/creators.php',lambda r:(posts.append(r.request.post_data),r.fulfill(status=200,content_type='application/json',body='{"ok":true,"status":"pending","id":"LTEST"}')) if r.request.method=='POST' else r.continue_())
            pg.goto(f'{B}/{slug}',wait_until='networkidle'); c={'page':slug,'dev':dev}; name=slug.strip('/').replace('/','-')
            chk(c,'noindex','noindex' in (pg.locator('meta[name=robots]').get_attribute('content') or ''))
            chk(c,'draft_label',pg.locator('.svc-draft').inner_text().startswith('DRAFT'))
            chk(c,'no_hscroll',not pg.evaluate(hs))
            pg.screenshot(path=f'{S}/{name}-{dev}-{tag}.png',full_page=True)
            if slug=='creators/':
                chk(c,'empty_state',pg.locator('#cr-empty').is_visible() and 'be the first' in pg.inner_text('#cr-empty') and pg.locator('#cr-grid .cr-card').count()==0)
                chk(c,'demo_labeled',pg.locator('.cr-demo').count()==3 and all('not a real creator' in t.lower() for t in pg.locator('.cr-demo .cr-demo-tag').all_inner_texts()) and pg.locator('.cr-demo a[href]').count()==0)
                chk(c,'no_fake_numbers',not any(w in (pg.inner_text('#cr-empty')+' '.join(pg.locator('.cr-demo').all_inner_texts())).lower() for w in ['rating','★','reviews','sold','earned','sales','creators listed:']))
                # filters + search with mocked listings
                pg.route('**/api/creators.php',lambda r:r.fulfill(status=200,content_type='application/json',body=json.dumps({'items':DEMO,'types':{'prompt-pack':'Prompt pack','template':'n8n / agent template','service':'AI service'},'categories':{'marketing':'Marketing & SEO','automation':'Automation & workflows','design':'Design & images','other':'Other'}})))
                pg.reload(wait_until='networkidle'); n=lambda:pg.locator('#cr-grid .cr-card').count()
                c['counts']={'all':n()}
                for v in ['prompt-pack','template','service']: pg.locator(f'input[name=cr-type][value={v}]').locator('xpath=..').click(); c['counts'][v]=n()
                pg.locator('input[name=cr-type][value=all]').locator('xpath=..').click(); pg.fill('#cr-q','n8n'); c['counts']['q=n8n']=n(); pg.fill('#cr-q','zzz'); c['counts']['q=zzz']=n(); st=pg.inner_text('#cr-status'); pg.fill('#cr-q','')
                chk(c,'filters',c['counts']=={'all':3,'prompt-pack':1,'template':1,'service':1,'q=n8n':1,'q=zzz':0} and 'No listings match' in st and not pg.locator('#cr-empty').is_visible())
                chk(c,'xss_escaped',pg.locator('#cr-grid img').count()==0 and '<img' in pg.inner_text('#cr-grid'))
                chk(c,'bad_link_dropped',pg.locator('#cr-grid a[href^=javascript]').count()==0)
                rel=pg.locator('#cr-grid a').nth(1).get_attribute('rel'); chk(c,'sponsored_rel','sponsored' in rel and 'Sponsored' in pg.inner_text('#cr-grid'))
                chk(c,'no_hscroll_after',not pg.evaluate(hs)); pg.locator('#cr-grid').screenshot(path=f'{S}/creators-{dev}-{tag}-mock-listings.png')
            if slug=='creators/sell':
                before=pending()
                pg.click('#cr-form button[type=submit]'); c['empty_msg']=pg.inner_text('#cr-msg'); chk(c,'empty_blocked','fix' in c['empty_msg'] and pg.get_attribute('#c-name','aria-invalid')=='true' and not posts)
                pg.fill('#c-name','Playwright Test'); pg.fill('#c-email','pw-test@example.com'); pg.select_option('#c-type','template'); pg.fill('#c-title','TEST listing please ignore')
                pg.fill('#c-desc','Automated test submission from Playwright, safe to delete.'); pg.fill('#c-price','Free'); pg.select_option('#c-cat','automation'); pg.check('#c-agree')
                pg.fill('#c-link','http://insecure.example.com/x'); pg.click('#cr-form button[type=submit]')
                chk(c,'http_rejected_client','https://' in pg.inner_text('#err-link') and not posts)
                pg.fill('#c-desc','My PAN is ABCDE1234F, pay me directly please thanks.'); pg.fill('#c-link','https://store.example.com/x'); pg.click('#cr-form button[type=submit]')
                chk(c,'pan_rejected_client','PAN' in pg.inner_text('#err-description') and not posts)
                pg.fill('#c-desc','Automated test submission from Playwright, safe to delete.')
                if not MOCK:  # server-side checks against the sandbox endpoint (bypass client validation)
                    r=pg.evaluate("""async()=>{const f=b=>fetch('/api/creators.php',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(r=>r.json().then(j=>[r.status,j]));
                      const base={name:'PW',email:'pw@example.com',type:'template',title:'Server side test',description:'Server side validation test, safe to delete.',price:'Free',category:'automation',agree:true,elapsed:9000};
                      const fd=new FormData();fd.append('file',new Blob(['x']),'a.json');
                      return {http:await f({...base,link:'http://x.example.com'}),hp:await f({...base,link:'https://x.example.com',website:'bot'}),fast:await f({...base,link:'https://x.example.com',elapsed:50}),
                       upload:await fetch('/api/creators.php',{method:'POST',body:fd}).then(r=>r.status)}}""")
                    c['server']=r; chk(c,'server_http_rejected',r['http'][0]==400 and 'link' in r['http'][1]['fields']); chk(c,'server_upload_rejected',r['upload']==415)
                    chk(c,'honeypot_and_timing_not_stored',r['hp'][0]==200 and r['fast'][0]==200 and pending()==before)
                    pg.fill('#c-name','Playwright Test'); pg.evaluate("document.querySelector('[name=website]').value='i am a bot'")
                    pg.wait_for_timeout(5200); pg.click('#cr-form button[type=submit]'); pg.wait_for_selector('#cr-msg.ok',timeout=5000)
                    chk(c,'ui_honeypot_not_stored',pending()==before)
                    for k,v in [('#c-name','Playwright Test'),('#c-email','pw-test@example.com'),('#c-title','TEST listing please ignore'),('#c-desc','Automated test submission from Playwright, safe to delete.'),('#c-price','Free'),('#c-link','https://store.example.com/x')]: pg.fill(k,v)
                    pg.select_option('#c-type','template'); pg.select_option('#c-cat','automation'); pg.check('#c-agree')
                pg.wait_for_timeout(5200); pg.click('#cr-form button[type=submit]'); pg.wait_for_selector('#cr-msg.ok',timeout=5000)
                c['ok_msg']=pg.inner_text('#cr-msg')
                if MOCK:
                    b=json.loads(posts[-1]); chk(c,'mock_payload',len(posts)==1 and b['link']=='https://store.example.com/x' and b['agree'] is True and b['website']=='' and b['elapsed']>=5000)
                else: chk(c,'stored_pending',pending()==before+1)
                pg.locator('#cr-form').screenshot(path=f'{S}/sell-{dev}-{tag}-sent.png')
            if slug=='creators/guidelines':
                t=pg.inner_text('main'); chk(c,'policy_sections',all(pg.locator(f'#{i}').count()==1 for i in ['guidelines','disclaimer','takedown','privacy']) and 'to be confirmed by Suraj' in t and 'CA/lawyer' in t)
            pg.locator('.svc-faq summary').first.focus() if pg.locator('.svc-faq summary').count() else None
            chk(c,'no_js_errors',not errs); c['js_errors']=errs; res.append(c); pg.close()
    br.close()
print(json.dumps(res,indent=1,ensure_ascii=False)); print('FAILS:',fails or 'none')
