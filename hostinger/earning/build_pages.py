#!/usr/bin/env python3
"""Draft service pages for preview only: ai-website-audit.html, hire-me.html.
Usage: python3 build_pages.py TEMPLATE.html OUTDIR
TEMPLATE = any built preview page (e.g. curl https://preview.aiuseflow.com/refund); header/footer/GA/AdSense
are copied unchanged from it, only title/description/canonical/og are swapped and <main> replaced.
All interactive features are inline vanilla JS: no external services, nothing stored; only the enquiry
form posts to the existing /api/contact endpoint."""
import re, sys, html
tpl = open(sys.argv[1], encoding='utf-8').read(); out = sys.argv[2]

CSS = """<style>
.svc{--bg:#101525;--sf:#1B2235;--sf2:#232B42;--pr:#6D5EF8;--sc:#06B6D4;--tx:#F8FAFC;--mu:#94A3B8;--bd:rgba(255,255,255,.09);max-width:1040px;margin:0 auto;padding:24px 16px 56px;color:var(--tx)}
.svc *{box-sizing:border-box}
.svc-hero{position:relative;overflow:hidden;background:radial-gradient(600px 260px at 90% -10%,rgba(6,182,212,.22),transparent 60%),linear-gradient(135deg,rgba(109,94,248,.22),rgba(6,182,212,.08));border:1px solid var(--bd);border-radius:20px;padding:30px 24px;margin-bottom:28px}
.svc-hero-grid{display:grid;gap:20px;grid-template-columns:1.5fr 1fr;align-items:center}
.svc-hero-side{background:rgba(16,21,37,.55);border:1px solid var(--bd);border-radius:14px;padding:16px}
.svc-hero-side ul{margin:0;padding-left:1.1em}.svc-hero-side li{margin:4px 0}
.svc h1{font-size:clamp(1.65rem,4.2vw,2.45rem);margin:0 0 10px;line-height:1.18;letter-spacing:-.01em}
.svc h1 em{font-style:normal;background:linear-gradient(90deg,#A5B4FC,#67E8F9);-webkit-background-clip:text;background-clip:text;color:transparent}
.svc h2{font-size:clamp(1.2rem,2.6vw,1.45rem);margin:40px 0 6px}.svc .sub{margin:0 0 16px;color:var(--mu)}
.svc p,.svc li{color:#CBD5E1;line-height:1.6}.svc .lead{font-size:1.06rem}
.svc-draft{display:inline-block;background:#b45309;color:#fff;font:600 12px/1.4 system-ui;padding:3px 10px;border-radius:999px;margin-bottom:10px}
.svc-price{font-size:1.15rem;font-weight:700;color:var(--tx);margin:14px 0 4px}.svc-price small{color:#FBBF24;font-weight:600}
.svc-cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.svc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.svc-card{background:var(--sf);border:1px solid var(--bd);border-radius:14px;padding:16px;transition:transform .2s ease,border-color .2s ease}
.svc-card:hover{transform:translateY(-2px);border-color:rgba(109,94,248,.45)}
.svc-card h3{margin:0 0 6px;font-size:1.02rem;color:var(--tx)}.svc-card p{margin:0;font-size:.94rem}
.svc-ic{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:rgba(109,94,248,.18);margin-bottom:8px;font-size:18px}
.svc-ex{background:var(--sf);border:1px dashed var(--sc);border-radius:14px;padding:16px;overflow-x:auto}.svc .tag{color:var(--sc);font-weight:700;font-size:.8rem;text-transform:uppercase;letter-spacing:.05em}
.svc table{width:100%;border-collapse:collapse;font-size:.93rem;min-width:520px}.svc th,.svc td{padding:8px 10px;border-bottom:1px solid var(--bd);text-align:left;color:#CBD5E1}.svc th{color:var(--tx)}
.ok{color:#34D399}.warn{color:#FBBF24}.bad{color:#F87171}
.svc-panel{background:var(--sf);border:1px solid var(--bd);border-radius:16px;padding:18px}
.svc-form{background:var(--sf);border:1px solid var(--bd);border-radius:16px;padding:18px;display:grid;gap:12px}
.svc label{color:var(--tx)}
.svc-form label,.svc-fld{display:grid;gap:5px;font-size:.92rem;color:var(--tx)}
.svc input[type=text],.svc input[type=url],.svc input[type=email],.svc textarea,.svc select{background:var(--bg);color:var(--tx);border:1px solid rgba(255,255,255,.16);border-radius:10px;padding:11px;font:inherit;width:100%}
.svc textarea{min-height:120px;resize:vertical}
.svc input:focus-visible,.svc textarea:focus-visible,.svc select:focus-visible,.svc button:focus-visible,.svc a:focus-visible,.svc summary:focus-visible,.svc-opt input:focus-visible+span{outline:3px solid var(--sc);outline-offset:2px}
.svc [aria-invalid=true]{border-color:#F87171!important}
.svc-err{color:#F87171;font-size:.85rem;min-height:1.2em;margin:0}
.svc-btn{background:var(--pr);color:#fff;border:0;border-radius:10px;padding:12px 18px;font-weight:700;cursor:pointer;font-size:1rem;text-decoration:none;display:inline-block;transition:filter .15s,transform .15s}
.svc-btn:hover{filter:brightness(1.12)}.svc-btn:active{transform:translateY(1px)}.svc-btn[disabled]{opacity:.6;cursor:wait}
.svc-btn.alt{background:transparent;border:1px solid var(--sc);color:var(--sc)}
.svc-btn.sm{padding:8px 14px;font-size:.92rem}
.svc-msg{min-height:1.4em;font-size:.95rem;margin:0}.svc-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.svc-note{font-size:.88rem;color:var(--mu)}
.svc-steps{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;counter-reset:s}
.svc-steps li{counter-increment:s;background:var(--sf);border:1px solid var(--bd);border-radius:14px;padding:16px 16px 16px 58px;position:relative;margin:0}
.svc-steps li:before{content:counter(s);position:absolute;left:14px;top:14px;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-weight:800;color:#fff;background:linear-gradient(135deg,var(--pr),var(--sc))}
.svc-steps b{display:block;color:var(--tx);margin-bottom:2px}
.svc-faq details{background:var(--sf);border:1px solid var(--bd);border-radius:12px;margin:0 0 10px}
.svc-faq summary{cursor:pointer;padding:14px 44px 14px 16px;font-weight:600;color:var(--tx);list-style:none;position:relative}
.svc-faq summary::-webkit-details-marker{display:none}
.svc-faq summary:after{content:"+";position:absolute;right:16px;top:10px;font-size:1.4rem;color:var(--sc);transition:transform .2s}
.svc-faq details[open] summary:after{transform:rotate(45deg)}
.svc-faq details p{margin:0;padding:0 16px 14px}
.svc-check{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.svc-check li{display:flex;gap:10px;align-items:flex-start;margin:0}.svc-check li:before{content:"✓";color:#34D399;font-weight:800}
.svc-x li:before{content:"✕";color:#F87171}
.svc-q{border:0;margin:0 0 12px;padding:12px 0 0;border-top:1px solid var(--bd)}
.svc-q legend{font-weight:600;color:var(--tx);padding:0;margin-bottom:8px;font-size:.96rem}
.svc-q .hint{display:block;font-weight:400;color:var(--mu);font-size:.84rem;margin-top:2px}
.svc-opts{display:flex;flex-wrap:wrap;gap:8px}
.svc-opt{position:relative;cursor:pointer}
.svc-opt input{position:absolute;opacity:0;width:1px;height:1px}
.svc-opt span{display:inline-block;padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:var(--bg);color:#CBD5E1;font-size:.92rem;transition:background .15s,border-color .15s,color .15s}
.svc-opt input:checked+span{background:rgba(109,94,248,.28);border-color:var(--pr);color:#fff}
.svc-opt.card span{border-radius:12px;display:block;padding:12px 14px;min-width:150px}
.svc-opt.card span b{display:block;color:var(--tx)}
.svc-two{display:grid;grid-template-columns:1.2fr 1fr;gap:16px;align-items:start}
.svc-result{background:linear-gradient(135deg,rgba(109,94,248,.16),rgba(6,182,212,.08));border:1px solid rgba(109,94,248,.4);border-radius:14px;padding:16px;min-height:220px}
.svc-result h3{margin:0 0 6px}
.svc-big{font-size:2rem;font-weight:800;color:var(--tx);line-height:1.1;margin:4px 0}
.svc-bar{height:10px;border-radius:999px;background:rgba(255,255,255,.1);overflow:hidden;margin:8px 0 10px}
.svc-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#F87171,#FBBF24,#34D399);transition:width .5s ease}
.svc-lines{list-style:none;padding:0;margin:8px 0;display:grid;gap:4px;font-size:.93rem}
.svc-lines li{display:flex;justify-content:space-between;gap:10px;margin:0}
.svc-links{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.svc-links a{font-size:.86rem;color:var(--sc);border:1px solid rgba(6,182,212,.4);border-radius:999px;padding:5px 11px;text-decoration:none}
.svc-fade{animation:svcIn .35s ease both}@keyframes svcIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.svc-pill{display:inline-block;font-size:.78rem;font-weight:700;padding:2px 9px;border-radius:999px;background:rgba(6,182,212,.16);color:#67E8F9;margin-bottom:6px}
.svc-prefill{display:none;background:rgba(6,182,212,.1);border:1px solid rgba(6,182,212,.35);border-radius:10px;padding:10px 12px;font-size:.9rem;color:#CBD5E1}
.svc-prefill.on{display:block}
@media (max-width:760px){.svc-hero-grid,.svc-two{grid-template-columns:1fr}.svc-hero{padding:22px 16px}.svc-opt.card span{min-width:0}.svc-opt.card{flex:1 1 140px}}
@media (prefers-reduced-motion:reduce){.svc *{animation:none!important;transition:none!important}}
html[data-theme=light] .svc{--bg:#fff;--sf:#F1F5F9;--sf2:#E2E8F0;--tx:#0F172A;--mu:#475569;--bd:rgba(15,23,42,.12)}
html[data-theme=light] .svc p,html[data-theme=light] .svc li,html[data-theme=light] .svc td,html[data-theme=light] .svc-opt span,html[data-theme=light] .svc-prefill{color:#334155}
html[data-theme=light] .svc-hero-side{background:rgba(255,255,255,.7)}
html[data-theme=light] .svc-opt span,html[data-theme=light] .svc input,html[data-theme=light] .svc textarea,html[data-theme=light] .svc select{border-color:rgba(15,23,42,.2)}
html[data-theme=light] .svc-opt input:checked+span{color:#1e1b4b}
</style>"""

FORM_JS = r"""<script>(function(){var t0=Date.now(),f=document.getElementById('svc-form'),m=document.getElementById('svc-msg'),pf=document.getElementById('svc-prefill');
var req=f.dataset.siteRequired==='1';
function v(n){return(f.elements[n].value||'').trim()}
function normUrl(s){s=(s||'').trim();if(!s)return'';if(!/^https?:\/\//i.test(s))s='https://'+s;try{var u=new URL(s);if(!/^[a-z0-9-]+(\.[a-z0-9-]+)+$/i.test(u.hostname)||u.hostname.length>253)return null;return u.href}catch(e){return null}}
window.svcNormUrl=normUrl;
function setErr(n,msg){var el=f.elements[n],e=document.getElementById('err-'+n);if(!el)return;el.setAttribute('aria-invalid',msg?'true':'false');if(e)e.textContent=msg||''}
f.elements.site.addEventListener('blur',function(){var s=v('site');if(!s){setErr('site',req?'Please add your website address.':'');return}var u=normUrl(s);if(u===null)setErr('site','That does not look like a website address (example: https://yourshop.in).');else{f.elements.site.value=u;setErr('site','')}});
window.svcPrefill=function(o){if(o.need){var sel=f.elements.need;for(var i=0;i<sel.options.length;i++)if(sel.options[i].value===o.need)sel.selectedIndex=i}
if(o.site!==undefined&&o.site)f.elements.site.value=o.site;if(o.summary){f.elements.summary.value=o.summary;pf.textContent='Added to your enquiry: '+o.summary.replace(/\n/g,' · ');pf.className='svc-prefill on svc-fade'}
var msg=f.elements.message;if(o.message&&(!msg.value.trim()||msg.dataset.auto==='1')){msg.value=o.message;msg.dataset.auto='1'}
document.getElementById('enquire').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});setTimeout(function(){f.elements.name.focus({preventScroll:true})},350)};
f.elements.message.addEventListener('input',function(){this.dataset.auto='0'});
f.addEventListener('submit',function(e){e.preventDefault();var bad=[];
setErr('name',v('name').length<2?'Please add your name.':'');if(v('name').length<2)bad.push('name');
var em=/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v('email'));setErr('email',em?'':'Please add a valid email address.');if(!em)bad.push('email');
var s=v('site'),u=s?normUrl(s):'';if((req&&!s)||u===null){setErr('site',req&&!s?'Please add your website address.':'That does not look like a website address (example: https://yourshop.in).');bad.push('site')}else{setErr('site','');if(u)f.elements.site.value=u}
setErr('message',v('message').length<10?'Please write a few details (10+ characters).':'');if(v('message').length<10)bad.push('message');
if(bad.length){m.textContent='Please fix the highlighted fields: add your name, a valid email'+(req?', your website':'')+' and a few details (10+ characters).';m.className='svc-msg warn';f.elements[bad[0]].focus();return}
var b=f.querySelector('button[type=submit]');b.disabled=true;m.textContent='Sending…';m.className='svc-msg';
var body='['+f.dataset.kind+' enquiry]\nNeed: '+v('need')+'\nSite: '+(v('site')||'-')+(v('summary')?'\nSelections: '+v('summary'):'')+'\n\n'+v('message');
fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',body:JSON.stringify({name:v('name'),email:v('email'),subject:'general',message:body,website:v('website'),elapsed:Date.now()-t0,lang:'en'})})
.then(function(r){return r.json().catch(function(){return{}}).then(function(j){return{ok:r.ok,j:j}})}).then(function(x){if(x.ok){m.textContent='Thanks! Your enquiry was received. We will reply by email with a confirmed quote. Nothing has been charged.';m.className='svc-msg ok';f.reset();f.elements.summary.value='';pf.className='svc-prefill';b.disabled=false}else{m.textContent=(x.j&&x.j.error)||'Could not send. Please try again or use the contact page.';m.className='svc-msg bad';b.disabled=false}})
.catch(function(){m.textContent='Network error. Please try again or use /contact.html.';m.className='svc-msg bad';b.disabled=false})})})();</script>"""

def form(kind, options, site_required, site_label, placeholder):
    opts = ''.join(f'<option value="{html.escape(o)}">{html.escape(o)}</option>' for o in options)
    req = ' required' if site_required else ''
    return f"""<form class="svc-form" id="svc-form" data-kind="{kind}" data-site-required="{1 if site_required else 0}" novalidate>
<p class="svc-prefill" id="svc-prefill" aria-live="polite"></p>
<label for="f-name">Your name<input id="f-name" type="text" name="name" required maxlength="80" autocomplete="name" aria-describedby="err-name"></label><p class="svc-err" id="err-name"></p>
<label for="f-email">Email<input id="f-email" name="email" type="email" required maxlength="254" autocomplete="email" aria-describedby="err-email"></label><p class="svc-err" id="err-email"></p>
<label for="f-site">{site_label}<input id="f-site" name="site" type="url" inputmode="url"{req} maxlength="200" placeholder="https://yourbusiness.in" autocomplete="url" aria-describedby="err-site"></label><p class="svc-err" id="err-site"></p>
<label for="f-need">What do you need?<select id="f-need" name="need">{opts}</select></label>
<label for="f-msg">Details<textarea id="f-msg" name="message" required minlength="10" maxlength="3000" placeholder="{html.escape(placeholder, quote=True)}" aria-describedby="err-message"></textarea></label><p class="svc-err" id="err-message"></p>
<input type="hidden" name="summary" value="">
<div class="svc-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="svc-note">This sends a message through our normal contact form. No payment is taken here and nothing else is saved by this page. If we can help, we reply by email with a confirmed quote first; you pay only after you agree.</p>
<div><button class="svc-btn" type="submit">Send enquiry</button></div><p class="svc-msg" id="svc-msg" role="status" aria-live="polite"></p></form>
{FORM_JS}"""

def faq(items):
    return '<div class="svc-faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def steps(items):
    return '<ol class="svc-steps">' + ''.join(f'<li><b>{t}</b>{d}</li>' for t, d in items) + '</ol>'

def opt(name, value, label, typ='radio', checked=False, extra=''):
    c = ' checked' if checked else ''
    return f'<label class="svc-opt{extra}"><input type="{typ}" name="{name}" value="{html.escape(value, quote=True)}"{c}><span>{label}</span></label>'

# ---------- AUDIT ----------
CHECKS = [
 ('seo', 'Does every important page have its own unique title (the text in the browser tab / Google result)?', ''),
 ('seo', 'Is there a sitemap.xml and is the site added to Google Search Console?', 'Try opening yoursite/sitemap.xml'),
 ('speed', 'Does your home page open in about 3 seconds or less on mobile data?', 'Use the PageSpeed link below to check'),
 ('speed', 'Are big photos compressed (for example WebP/JPG under ~300 KB each)?', ''),
 ('mobile', 'On a phone, can you read text and tap buttons without zooming or scrolling sideways?', ''),
 ('security', 'Does the site always open on https:// with a padlock and no warnings?', ''),
 ('content', 'Is it clear within 5 seconds what you offer, where, and how to contact you?', ''),
 ('ai', 'Are your key facts (services, prices, hours, location) written as text, not only inside images?', 'AI assistants and search engines read text'),
 ('ai', 'Do you have an FAQ section answering the questions customers actually ask?', ''),
 ('content', 'Does each main page have one clear next step (call, WhatsApp link, form, buy)?', ''),
]
CAT = {'seo': 'SEO basics', 'speed': 'Speed', 'mobile': 'Mobile', 'security': 'Security', 'content': 'Content', 'ai': 'AI-search readiness'}
qhtml = ''.join(
    f'<fieldset class="svc-q" data-cat="{c}"><legend>{n+1}. {q}{f"<span class=hint>{h}</span>" if h else ""}</legend><div class="svc-opts">'
    + opt(f'c{n}', '2', 'Yes') + opt(f'c{n}', '0', 'No') + opt(f'c{n}', '1', 'Not sure') + '</div></fieldset>'
    for n, (c, q, h) in enumerate(CHECKS))
CHECK_JSON = '[' + ','.join('{c:"%s",q:"%s"}' % (c, q.replace('"', '\\"')) for c, q, h in CHECKS) + ']'

AUDIT_JS = r"""<script>(function(){
var CK=__CHECKS__,CAT=__CAT__,inr=function(n){return '₹'+n.toLocaleString('en-IN')};
/* self-check */
var sc=document.getElementById('sc'),su=document.getElementById('sc-url'),se=document.getElementById('err-sc-url'),out=document.getElementById('sc-out'),last=null;
function links(u){var e=encodeURIComponent(u),h='';try{h=new URL(u).hostname}catch(x){}
return [['PageSpeed Insights (speed, mobile)','https://pagespeed.web.dev/analysis?url='+e],['Rich Results Test (structured data)','https://search.google.com/test/rich-results?url='+e],['Security headers','https://securityheaders.com/?hide=on&followRedirects=on&q='+e],['Your sitemap.xml',new URL('/sitemap.xml',u).href],['Your robots.txt',new URL('/robots.txt',u).href]]}
sc.addEventListener('submit',function(ev){ev.preventDefault();var u=window.svcNormUrl(su.value);
if(!su.value.trim()||u===null){su.setAttribute('aria-invalid','true');se.textContent='Please enter your website address, for example https://yourshop.in';su.focus();return}
su.setAttribute('aria-invalid','false');se.textContent='';su.value=u;
var tot=0,max=0,unk=0,miss=[],by={},ans=0;
CK.forEach(function(k,i){var r=sc.querySelector('input[name=c'+i+']:checked');by[k.c]=by[k.c]||[0,0];by[k.c][1]+=2;max+=2;if(!r){miss.push(k);unk++;return}ans++;var n=+r.value;tot+=n;by[k.c][0]+=n;if(n<2)miss.push(k);if(n===1)unk++});
if(ans<CK.length){var first=sc.querySelector('fieldset.svc-q:not(:has(input:checked))');se.textContent='Please answer all '+CK.length+' questions ('+(CK.length-ans)+' left). "Not sure" is a fine answer.';if(first){var fi=first.querySelector('input');fi&&fi.focus()}return}
var pct=Math.round(tot/max*100),lvl=pct>=80?['Looks healthy','ok']:pct>=50?['Some gaps','warn']:['Needs attention','bad'];
var host=new URL(u).hostname,cats=Object.keys(by).map(function(c){var p=Math.round(by[c][0]/by[c][1]*100);return '<li><span>'+CAT[c]+'</span><b class="'+(p>=80?'ok':p>=50?'warn':'bad')+'">'+p+'%</b></li>'}).join('');
var todo=miss.slice(0,5).map(function(k){return '<li>'+k.q.replace(/\?$/,'')+'</li>'}).join('');
out.innerHTML='<div class="svc-fade"><span class="svc-pill">Self-check · not an audit</span><h3>'+host.replace(/[<>&"]/g,'')+'</h3><p class="svc-big '+lvl[1]+'">'+pct+'/100</p><div class="svc-bar" aria-hidden="true"><i style="width:0"></i></div><p><b class="'+lvl[1]+'">'+lvl[0]+'</b> — based only on your own answers. This page did not scan or contact your site.</p><ul class="svc-lines">'+cats+'</ul>'+(todo?'<p><b>Start with:</b></p><ol>'+todo+'</ol>':'<p>No gaps from your answers. A real audit can still find hidden technical issues.</p>')+'<p class="svc-note">Check these yourself with free public tools (opens in a new tab):</p><div class="svc-links">'+links(u).map(function(l){return '<a href="'+l[1]+'" target="_blank" rel="noopener nofollow">'+l[0]+'</a>'}).join('')+'</div><button type="button" class="svc-btn sm" id="sc-use">Add this self-check to my enquiry</button></div>';
requestAnimationFrame(function(){requestAnimationFrame(function(){var b=out.querySelector('.svc-bar i');if(b)b.style.width=pct+'%'})});
last={u:u,pct:pct,unk:unk,todo:miss.map(function(k){return k.q})};
document.getElementById('sc-use').addEventListener('click',function(){window.svcPrefill({site:last.u,need:'Full website audit',summary:'Self-check score '+last.pct+'/100 (own answers)',message:'Self-check score: '+last.pct+'/100 ('+last.unk+' "not sure").\nAreas I answered No / Not sure:\n- '+(last.todo.join('\n- ')||'none')+'\n\nPlease audit my site and tell me what to fix first.'})})});
/* estimator */
var es=document.getElementById('est'),eo=document.getElementById('est-out');
var SZ={s:{l:'1–5 pages',p:4999},m:{l:'Up to 20 pages',p:7999},l:{l:'50+ pages',p:null}},AD={ai:{l:'AI-search readiness section',p:1999},call:{l:'30-min walkthrough call',p:999}};
function calc(){var s=es.querySelector('input[name=size]:checked').value,z=SZ[s],lines=[],tot=z.p||0,ad=[];
lines.push('<li><span>'+z.l+'</span><b>'+(z.p?inr(z.p):'Quoted')+'</b></li>');
es.querySelectorAll('input[name=addon]:checked').forEach(function(a){var x=AD[a.value];ad.push(x.l);tot+=x.p;lines.push('<li><span>+ '+x.l+'</span><b>'+inr(x.p)+'</b></li>')});
var big=z.p?inr(tot):'From '+inr(4999+ (tot));
eo.innerHTML='<span class="svc-pill">Indicative · confirmed by email</span><h3>Your estimate</h3><p class="svc-big" id="est-total">'+(z.p?inr(tot):'Custom quote')+'</p><ul class="svc-lines">'+lines.join('')+'</ul><p class="svc-note">'+(z.p?'Indicative one-time price. The final price is confirmed by email after we look at your site; you pay only after agreeing. GST handling confirmed in the quote.':'Large sites are quoted by email after a quick look (starts above the ₹4,999 base). Add-ons are priced as shown.')+'</p><button type="button" class="svc-btn sm" id="est-use">Use this in my enquiry</button>';
document.getElementById('est-use').onclick=function(){var sum='Size: '+z.l+(ad.length?'; Add-ons: '+ad.join(', '):'')+'; Indicative: '+(z.p?inr(tot):'custom quote');window.svcPrefill({need:'Full website audit',summary:sum,message:'I would like an audit.\n'+sum+'\n\nAbout my site: '})}}
es.addEventListener('change',calc);calc();
})();</script>""".replace('__CHECKS__', CHECK_JSON).replace('__CAT__', '{' + ','.join(f'{k}:"{v}"' for k, v in CAT.items()) + '}')

AUDIT = f"""<div class="svc">
<section class="svc-hero"><span class="svc-draft">DRAFT · preview only</span>
<div class="svc-hero-grid"><div>
<h1>AI Website Audit: <em>a clear fix list</em>, in plain language</h1>
<p class="lead">A hands-on check of your website by the person who builds and runs AIUseFlow. You get a short report: what works, what is broken, and an ordered action list you or your developer can follow.</p>
<p class="svc-price">Starting from ₹4,999 <small>(one-time report)</small></p>
<p class="svc-note">Final price depends on site size and is confirmed by email before any payment. Nothing is charged on this page.</p>
<div class="svc-cta"><a class="svc-btn" href="#self-check">Try the free self-check</a><a class="svc-btn alt" href="#estimate">Estimate my price</a></div></div>
<div class="svc-hero-side"><p class="tag">What you get</p><ul><li>Report by email (PDF or Google Doc)</li><li>Issues ranked by impact and effort</li><li>Plain English or Hinglish fix notes</li><li>One round of follow-up questions by email</li></ul></div></div></section>

<h2 id="self-check">Free quick self-check</h2>
<p class="sub">Answer 10 yes/no questions about your own site to get a rough score and a starting to-do list. Honest note: this runs only in your browser on your answers. It does <b>not</b> scan your website, and nothing is sent or saved.</p>
<form class="svc-panel" id="sc" novalidate>
<div class="svc-fld"><label for="sc-url">Your website address</label><input id="sc-url" type="url" inputmode="url" placeholder="https://yourshop.in" maxlength="200" aria-describedby="err-sc-url"></div>
<div class="svc-two" style="margin-top:12px"><div>{qhtml}</div>
<div><div class="svc-result" id="sc-out" aria-live="polite"><span class="svc-pill">Your result</span><h3>Fill in the questions</h3><p>Your score, the weakest areas and links to free public tools (PageSpeed Insights, Rich Results Test, security headers) for your URL will appear here.</p></div></div></div>
<p class="svc-err" id="err-sc-url" role="alert"></p>
<button class="svc-btn" type="submit">See my self-check score</button></form>

<h2 id="estimate">Package estimator</h2>
<p class="sub">Pick your site size and add-ons for an indicative price. It is confirmed by email after we look at your site.</p>
<div class="svc-two"><form class="svc-panel" id="est" onsubmit="return false">
<fieldset class="svc-q" style="border-top:0;padding-top:0"><legend>How big is your site?</legend><div class="svc-opts">
{opt('size','s','<b>1–5 pages</b>Small business / landing','radio',True,' card')}{opt('size','m','<b>Up to 20 pages</b>Shop, clinic, agency','radio',False,' card')}{opt('size','l','<b>50+ pages</b>Blog, store, catalogue','radio',False,' card')}</div></fieldset>
<fieldset class="svc-q"><legend>Add-ons (optional)</legend><div class="svc-opts">
{opt('addon','ai','AI-search readiness section (+₹1,999)','checkbox')}{opt('addon','call','30-min walkthrough call (+₹999)','checkbox')}</div></fieldset>
</form><div class="svc-result" id="est-out" aria-live="polite"></div></div>

<h2>What you get</h2>
<p class="sub">Every audit report includes these sections.</p>
<div class="svc-grid">
<div class="svc-card"><div class="svc-ic" aria-hidden="true">🔎</div><h3>SEO basics</h3><p>Titles, descriptions, headings, canonical tags, sitemap and robots.txt, broken links, indexing hints.</p></div>
<div class="svc-card"><div class="svc-ic" aria-hidden="true">⚡</div><h3>Speed</h3><p>Page weight, image sizes, render-blocking files and Core Web Vitals from public tools such as Lighthouse / PageSpeed Insights.</p></div>
<div class="svc-card"><div class="svc-ic" aria-hidden="true">📱</div><h3>Mobile</h3><p>Layout on small screens, tap targets, font sizes, sideways scrolling and viewport setup.</p></div>
<div class="svc-card"><div class="svc-ic" aria-hidden="true">🔒</div><h3>Security headers</h3><p>HTTPS, HSTS, CSP, X-Frame-Options and similar headers (a surface check, not a penetration test).</p></div>
<div class="svc-card"><div class="svc-ic" aria-hidden="true">🤖</div><h3>Content &amp; AI-search readiness</h3><p>Clear answers, structured data, FAQ markup, llms.txt, and whether AI assistants can understand what you offer. Deeper with the add-on.</p></div>
<div class="svc-card"><div class="svc-ic" aria-hidden="true">✅</div><h3>Ordered action list</h3><p>Every issue ranked by impact and effort with a short "how to fix" note.</p></div>
</div>
<h2>What it does not cover</h2>
<ul class="svc-check svc-x"><li>No guaranteed rankings, traffic or revenue. Nobody can honestly promise those.</li><li>No hacking/penetration testing, no legal or tax advice.</li><li>Fixes are not included by default; we can quote separately if you want them done.</li></ul>

<h2>Sample audit structure</h2>
<div class="svc-ex"><p class="tag">Example data — not a real client</p>
<p>Site: <b>example-bakery.in</b> (fictional) · Pages checked: 12 (example)</p>
<table><thead><tr><th>Area</th><th>Example finding</th><th>Status</th><th>Priority</th></tr></thead><tbody>
<tr><td>SEO basics</td><td>5 pages share the same title tag</td><td class="warn">Needs work</td><td>High</td></tr>
<tr><td>Speed</td><td>Hero image is 2.4 MB; convert to WebP and resize</td><td class="bad">Problem</td><td>High</td></tr>
<tr><td>Mobile</td><td>Menu button too small to tap</td><td class="warn">Needs work</td><td>Medium</td></tr>
<tr><td>Security headers</td><td>HTTPS on; HSTS and CSP missing</td><td class="warn">Needs work</td><td>Medium</td></tr>
<tr><td>AI-search readiness</td><td>No LocalBusiness structured data; opening hours only in an image</td><td class="warn">Needs work</td><td>Medium</td></tr>
<tr><td>Sitemap</td><td>sitemap.xml present and submitted</td><td class="ok">OK</td><td>—</td></tr>
</tbody></table>
<p><b>Example action list:</b> 1) Compress the hero image · 2) Write unique titles for 5 pages · 3) Add LocalBusiness schema · 4) Enlarge the mobile menu button · 5) Add HSTS header.</p></div>

<h2>How it works</h2>
{steps([('Enquire','Send the form with your website link (your self-check or estimate can be added in one click).'),('Quote by email','We reply with scope, final price and delivery time.'),('Pay after agreeing','Only once you say yes; payment details are shared privately by email.'),('Report delivered','By email, usually within a few working days, plus one round of follow-up questions.')])}

<h2>FAQ</h2>
{faq([('Is the self-check on this page a real audit?','No. It only scores your own answers, in your browser. It does not scan or contact your site. The paid audit is done by hand with real tools.'),
('Why is the estimate only "indicative"?','Sites differ a lot. We look at yours first and confirm the exact price by email before you pay anything.'),
('Will this get me to the top of Google?','We cannot promise rankings, traffic or leads, and you should be careful with anyone who does. The audit tells you clearly what to fix.'),
('Do you need my passwords or admin access?','No. The audit uses only what is public. If you later want fixes done, access is discussed separately.'),
('What is the AI-search readiness section?','A deeper look at whether AI assistants and AI search can understand your business: structured data, FAQ content, llms.txt and key facts written as text.'),
('Can you fix the issues too?','Yes, if you want. Fixes are quoted separately after the report, so you only pay for what you choose.')])}

<h2 id="enquire">Request an audit</h2>
{form('AI Website Audit', ['Full website audit', 'Single page check', 'Audit + help fixing issues', 'Not sure yet'], True, 'Website address', 'Tell us about your site and what you want to improve.')}
{AUDIT_JS}
</div>"""

# ---------- HIRE ----------
HIRE_JS = r"""<script>(function(){
var qz=document.getElementById('qz'),qo=document.getElementById('qz-out'),qe=document.getElementById('err-qz');
var R={wf:{t:'Single n8n workflow setup',p:'₹9,999',need:'n8n workflow',d:'One automation, for example website form → Google Sheet + email alert, set up on your own account and tested together.'},
bot:{t:'Website FAQ chatbot with lead routing',p:'₹15,999',need:'Website chatbot',d:'A chatbot that answers from your own FAQ/pages and sends leads to your email, sheet or a WhatsApp click-to-chat link.'},
cu:{t:'Custom / bigger job',p:'Quoted per project',need:'Both / not sure',d:'Several workflows, a chatbot plus automations, or custom logic. Scope and price agreed by email first.'}};
var L={goal:{lead:'Capture/organise enquiries',faq:'Answer repeat customer questions',both:'Both',other:'Something else'},n:{one:'1 task',few:'2–3 tasks',many:'4+ tasks'},tools:{simple:'Google Sheets/Gmail/forms',web:'My website',many:'Several apps / CRM',none:'Not sure'},site:{yes:'Has a website',no:'No website yet'}};
qz.addEventListener('submit',function(e){e.preventDefault();var a={},miss=0;['goal','n','tools','site'].forEach(function(k){var r=qz.querySelector('input[name='+k+']:checked');if(r)a[k]=r.value;else miss++});
if(miss){qe.textContent='Please answer all 4 questions ('+miss+' left).';var f=qz.querySelector('fieldset:not(:has(input:checked)) input');f&&f.focus();return}qe.textContent='';
var k='wf',why=[];
if(a.n==='many'||a.goal==='other'||a.tools==='many'||(a.goal==='both'&&a.n!=='one')){k='cu';why.push(a.n==='many'?'4+ tasks is more than one setup':a.tools==='many'?'several connected apps need custom planning':a.goal==='other'?'your need is outside the two standard setups':'a chatbot plus several automations')}
else if(a.goal==='faq'||a.goal==='both'){k='bot';why.push('you want customers\' questions answered');if(a.site==='no'){k='cu';why.push('a chatbot needs a website (or we plan one first)')}}
else{why.push('one clear enquiry task fits a single workflow');if(a.n==='few')why.push('2–3 tasks may need a small extra quote')}
var r=R[k],ans=Object.keys(a).map(function(x){return L[x][a[x]]}).join(' · ');
qo.innerHTML='<div class="svc-fade"><span class="svc-pill">Suggested setup</span><h3>'+r.t+'</h3><p class="svc-big">'+r.p+'</p><p>'+r.d+'</p><p class="svc-note">Why: '+why.join('; ')+'. This is a suggestion from your answers; the final scope and price are confirmed by email. Tool/API costs are paid by you to those providers.</p><button type="button" class="svc-btn sm" id="qz-use">Use this in my enquiry</button></div>';
document.getElementById('qz-use').onclick=function(){window.svcPrefill({need:r.need,summary:'Quiz suggestion: '+r.t+' ('+r.p+'); answers: '+ans,message:'Quiz suggested: '+r.t+' ('+r.p+').\nMy answers: '+ans+'\n\nWhat I want automated: '})}});
document.querySelectorAll('[data-uc]').forEach(function(b){b.addEventListener('click',function(){window.svcPrefill({need:b.dataset.need,summary:'Use case: '+b.dataset.uc,message:'I am interested in: '+b.dataset.uc+'.\n\nMy business and current process: '})})});
})();</script>"""

def uc(icon, title, body, price, need, note=''):
    n = f'<p class="svc-note" style="margin-top:6px">{note}</p>' if note else ''
    return (f'<div class="svc-card"><div class="svc-ic" aria-hidden="true">{icon}</div><h3>{title}</h3><p>{body}</p>{n}'
            f'<p class="svc-note" style="margin-top:8px"><b>{price}</b></p>'
            f'<button type="button" class="svc-btn alt sm" style="margin-top:8px" data-uc="{html.escape(title, quote=True)}" data-need="{need}">Enquire about this</button></div>')

HIRE = f"""<div class="svc">
<section class="svc-hero"><span class="svc-draft">DRAFT · preview only</span>
<div class="svc-hero-grid"><div>
<h1>Small-business automation, <em>set up properly</em></h1>
<p class="lead">I am Suraj Kumar, the builder behind AIUseFlow (a directory of about 760 AI tools and around 300 guides and posts). I set up practical n8n workflows and simple website FAQ chatbots, on your own accounts, with a written handover.</p>
<p class="svc-note">Clear starting prices; the final price is confirmed by email before any work or payment. No payment is taken on this page.</p>
<div class="svc-cta"><a class="svc-btn" href="#quiz">Which setup do I need?</a><a class="svc-btn alt" href="/ai-website-audit">Or get a website audit</a></div></div>
<div class="svc-hero-side"><p class="tag">Starting prices</p><ul class="svc-lines"><li><span>Single n8n workflow</span><b>₹9,999</b></li><li><span>FAQ chatbot + lead routing</span><b>₹15,999</b></li><li><span>Bigger jobs</span><b>Quoted</b></li></ul><p class="svc-note" style="margin:6px 0 0">Setup only; tool/API costs paid by you to providers.</p></div></div></section>

<h2 id="quiz">Which setup do I need?</h2>
<p class="sub">Four quick questions. Runs in your browser; nothing is sent or saved until you choose to send the enquiry.</p>
<div class="svc-two"><form class="svc-panel" id="qz" novalidate>
<fieldset class="svc-q" style="border-top:0;padding-top:0"><legend>1. What is the main problem?</legend><div class="svc-opts">{opt('goal','lead','Enquiries get lost / typed by hand')}{opt('goal','faq','Same customer questions again and again')}{opt('goal','both','Both')}{opt('goal','other','Something else')}</div></fieldset>
<fieldset class="svc-q"><legend>2. How many separate tasks to automate?</legend><div class="svc-opts">{opt('n','one','Just 1')}{opt('n','few','2–3')}{opt('n','many','4 or more')}</div></fieldset>
<fieldset class="svc-q"><legend>3. Which tools do you use today?</legend><div class="svc-opts">{opt('tools','simple','Google Sheets / Gmail / forms')}{opt('tools','web','Mainly my website')}{opt('tools','many','Several apps or a CRM')}{opt('tools','none','Not sure')}</div></fieldset>
<fieldset class="svc-q"><legend>4. Do you have a website?</legend><div class="svc-opts">{opt('site','yes','Yes')}{opt('site','no','Not yet')}</div></fieldset>
<p class="svc-err" id="err-qz" role="alert"></p><button class="svc-btn" type="submit">Show my suggestion</button></form>
<div class="svc-result" id="qz-out" aria-live="polite"><span class="svc-pill">Your suggestion</span><h3>Answer the 4 questions</h3><p>You will see the setup that fits best, its starting price and why, and you can add it to your enquiry in one click.</p></div></div>

<h2>Popular small-business automations</h2>
<p class="sub">Realistic setups for shops, clinics, coaches, agencies and creators. Descriptions are illustrative, not client results.</p>
<div class="svc-grid">
{uc('📋','Enquiry → Google Sheet','Every website or Google Form enquiry lands as a new row with date, name, phone and message, so nothing is lost in the inbox.','Single workflow · ₹9,999','n8n workflow')}
{uc('✉️','Instant auto-reply email','The customer gets a polite confirmation email right away (your wording), and you get a copy with the details.','Single workflow · ₹9,999','n8n workflow')}
{uc('🔔','New-lead alert to your phone','A Telegram or email alert the moment a lead arrives. WhatsApp alerts are possible only through an approved WhatsApp Business API provider on your account; I cannot promise Meta approval.','Single workflow · ₹9,999','n8n workflow','Provider fees and approval are outside my control.')}
{uc('💬','Website FAQ chatbot','Answers common questions from your own FAQ/pages and passes serious leads to your email, sheet or a WhatsApp click-to-chat link.','FAQ chatbot · ₹15,999','Website chatbot')}
</div>

<h2>What you get</h2>
<ul class="svc-check"><li>Setup on accounts in your name (you own everything)</li><li>Testing together with real sample entries</li><li>A short written handover guide and a walkthrough</li><li>A small fix window after delivery for bugs in what I built (exact period stated in the quote)</li></ul>

<h2>How it works</h2>
{steps([('Enquire','Use the quiz or a use-case card, then send the form.'),('Quote by email','I reply with questions, scope, price and timeline.'),('Pay after agreeing','Work starts only after you agree; payment details are shared privately.'),('Delivery &amp; handover','We test together and you get the written guide.')])}

<h2>Honest limits</h2>
<ul class="svc-check svc-x"><li>Best for small, clear tasks (a few workflows or one chatbot), not large enterprise systems.</li>
<li>Tool subscriptions/API costs (n8n Cloud, OpenAI, hosting, WhatsApp providers, etc.) are paid by you directly.</li>
<li>No guaranteed sales, leads or savings. I will tell you if something is not a good fit.</li>
<li>Chatbots can make mistakes; they answer from your content and should hand off to a human.</li>
<li>I do not handle sensitive data such as health records or payment card data.</li></ul>

<h2>FAQ</h2>
{faq([('What is n8n?','An automation tool (like Zapier) that connects apps such as forms, Google Sheets, Gmail and Telegram. It can run on n8n Cloud or on your own server.'),
('Do I need to pay anything monthly?','Possibly, to the tool providers (for example n8n Cloud or an AI API). I explain these costs before you agree. My price is for setup.'),
('Can you send leads to WhatsApp?','A WhatsApp click-to-chat link is easy. Automatic WhatsApp messages need the WhatsApp Business API through an approved provider on your account, and Meta approval is not something I can promise.'),
('How long does a setup take?','A single workflow is usually a few working days once I have access to your accounts. The exact timeline is in the email quote.'),
('Who owns the accounts and workflows?','You do. Everything is set up on your accounts and documented so you can change it later.'),
('What if my need does not fit these setups?','Pick "Something else" in the quiz or just describe it in the form. I will quote it or tell you honestly if it is not a fit.')])}

<h2 id="enquire">Send an enquiry</h2>
{form('AI Automation Setup', ['n8n workflow', 'Website chatbot', 'Both / not sure', 'Something else'], False, 'Website / business link (optional)', 'What do you want automated? Which tools do you use today?')}
{HIRE_JS}
</div>"""

PAGES = {
 'ai-website-audit': ('AI Website Audit (draft) · AIUseFlow', 'A plain-language website audit: SEO basics, speed, mobile, security headers, AI-search readiness and a simple action list. Free self-check and price estimator.', AUDIT),
 'hire-me': ('Hire me: AI automation setup (draft) · AIUseFlow', 'n8n workflow and simple FAQ chatbot setup for small businesses, with an honest scope. Take the quick quiz and enquire for a quote.', HIRE),
}
i, j = tpl.index('<main'), tpl.index('</main>')
for slug, (title, desc, body) in PAGES.items():
    h = tpl[:i] + '<main id="main">' + CSS + body + tpl[j:]
    t, d = html.escape(title), html.escape(desc, quote=True)
    h = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', h, 1)
    h = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + d, h)
    h = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + t, h)
    h = h.replace('https://aiuseflow.com/refund"', f'https://aiuseflow.com/{slug}"')
    assert 'name="robots" content="noindex' in h
    open(f'{out}/{slug}.html', 'w', encoding='utf-8').write(h)
    print('wrote', slug)
