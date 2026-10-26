#!/usr/bin/env python3
"""Draft service pages for preview only: ai-website-audit.html, hire-me.html.
Usage: python3 build_pages.py TEMPLATE.html OUTDIR
TEMPLATE = any built preview page (e.g. curl https://preview.aiuseflow.com/refund); header/footer/GA/AdSense
are copied unchanged from it, only title/description/canonical/og are swapped and <main> replaced."""
import re, sys, html
tpl = open(sys.argv[1], encoding='utf-8').read(); out = sys.argv[2]

CSS = """<style>
.svc{--bg:#101525;--sf:#1B2235;--pr:#6D5EF8;--sc:#06B6D4;--tx:#F8FAFC;--mu:#94A3B8;max-width:1000px;margin:0 auto;padding:24px 16px 48px;color:var(--tx)}
.svc-hero{background:linear-gradient(135deg,rgba(109,94,248,.18),rgba(6,182,212,.10));border:1px solid rgba(255,255,255,.08);border-radius:16px;padding:28px 22px;margin-bottom:24px}
.svc h1{font-size:clamp(1.6rem,4vw,2.3rem);margin:0 0 10px;line-height:1.2}.svc h2{font-size:1.3rem;margin:28px 0 12px}
.svc p,.svc li{color:#CBD5E1;line-height:1.6}.svc .lead{font-size:1.05rem}
.svc-draft{display:inline-block;background:#b45309;color:#fff;font:600 12px/1.4 system-ui;padding:3px 10px;border-radius:999px;margin-bottom:10px}
.svc-price{font-size:1.15rem;font-weight:700;color:var(--tx);margin:14px 0 4px}.svc-price small{color:#FBBF24;font-weight:600}
.svc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.svc-card{background:var(--sf);border:1px solid rgba(255,255,255,.07);border-radius:12px;padding:16px}.svc-card h3{margin:0 0 6px;font-size:1.02rem;color:var(--tx)}.svc-card p{margin:0;font-size:.94rem}
.svc-ex{background:var(--sf);border:1px dashed var(--sc);border-radius:12px;padding:16px;overflow-x:auto}.svc-ex .tag{color:var(--sc);font-weight:700;font-size:.85rem;text-transform:uppercase;letter-spacing:.04em}
.svc table{width:100%;border-collapse:collapse;font-size:.93rem;min-width:520px}.svc th,.svc td{padding:8px 10px;border-bottom:1px solid rgba(255,255,255,.08);text-align:left;color:#CBD5E1}.svc th{color:var(--tx)}
.ok{color:#34D399}.warn{color:#FBBF24}.bad{color:#F87171}
.svc-form{background:var(--sf);border:1px solid rgba(255,255,255,.08);border-radius:12px;padding:18px;display:grid;gap:12px}
.svc-form label{display:grid;gap:5px;font-size:.92rem;color:var(--tx)}.svc-form input,.svc-form textarea,.svc-form select{background:#101525;color:var(--tx);border:1px solid rgba(255,255,255,.15);border-radius:8px;padding:10px;font:inherit;width:100%;box-sizing:border-box}
.svc-form textarea{min-height:110px}.svc-btn{background:var(--pr);color:#fff;border:0;border-radius:10px;padding:12px 18px;font-weight:700;cursor:pointer;font-size:1rem}.svc-btn:hover{filter:brightness(1.1)}
.svc-btn.alt{background:transparent;border:1px solid var(--sc);color:var(--sc);text-decoration:none;display:inline-block}
.svc-msg{min-height:1.2em;font-size:.95rem}.svc-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.svc-note{font-size:.88rem;color:var(--mu)}
html[data-theme=light] .svc{--sf:#F1F5F9;--tx:#0F172A}html[data-theme=light] .svc p,html[data-theme=light] .svc li,html[data-theme=light] .svc td{color:#334155}html[data-theme=light] .svc-form input,html[data-theme=light] .svc-form textarea,html[data-theme=light] .svc-form select{background:#fff}
</style>"""

def form(kind, options):
    opts = ''.join(f'<option>{html.escape(o)}</option>' for o in options)
    return f"""<form class="svc-form" id="svc-form" data-kind="{kind}" novalidate>
<label>Your name<input name="name" required maxlength="80" autocomplete="name"></label>
<label>Email<input name="email" type="email" required maxlength="254" autocomplete="email"></label>
<label>Website / business link (optional)<input name="site" maxlength="200" placeholder="https://"></label>
<label>What do you need?<select name="need">{opts}</select></label>
<label>Details<textarea name="message" required minlength="10" maxlength="3000" placeholder="Tell us about your site or business and what you want to improve."></textarea></label>
<div class="svc-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="svc-note">This sends a message through our normal contact form. No payment is taken here. If we can help, we reply by email with a confirmed quote first; you pay only after you agree.</p>
<button class="svc-btn" type="submit">Send enquiry</button><p class="svc-msg" id="svc-msg" role="status" aria-live="polite"></p></form>
<script>(function(){{var t0=Date.now(),f=document.getElementById('svc-form'),m=document.getElementById('svc-msg');f.addEventListener('submit',function(e){{e.preventDefault();var v=function(n){{return(f.elements[n].value||'').trim()}};
if(v('name').length<2||!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v('email'))||v('message').length<10){{m.textContent='Please add your name, a valid email and a few details (10+ characters).';m.className='svc-msg warn';return}}
var b=f.querySelector('button');b.disabled=true;m.textContent='Sending…';m.className='svc-msg';
var body='['+f.dataset.kind+' enquiry]\\nNeed: '+v('need')+'\\nSite: '+(v('site')||'-')+'\\n\\n'+v('message');
fetch('/api/contact',{{method:'POST',headers:{{'Content-Type':'application/json'}},credentials:'same-origin',body:JSON.stringify({{name:v('name'),email:v('email'),subject:'general',message:body,website:v('website'),elapsed:Date.now()-t0,lang:'en'}})}})
.then(function(r){{return r.json().catch(function(){{return{{}}}}).then(function(j){{return{{ok:r.ok,j:j}}}})}}).then(function(x){{if(x.ok){{m.textContent='Thanks! Your enquiry was received. We will reply by email.';m.className='svc-msg ok';f.reset()}}else{{m.textContent=(x.j&&x.j.error)||'Could not send. Please try again or use the contact page.';m.className='svc-msg bad';b.disabled=false}}}})
.catch(function(){{m.textContent='Network error. Please try again or use /contact.html.';m.className='svc-msg bad';b.disabled=false}})}})}})();</script>"""

AUDIT = f"""<div class="svc">
<section class="svc-hero"><span class="svc-draft">DRAFT · preview only</span>
<h1>AI Website Audit</h1>
<p class="lead">A plain-language check of your website by the person who builds and runs AIUseFlow. You get a short report with what is working, what is broken, and a simple, ordered action list you (or your developer) can follow.</p>
<p class="svc-price">Starting from ₹4,999 <small>(one-time report)</small></p>
<p class="svc-note">Final price depends on site size and is confirmed by email before any payment. You pay only after agreeing; GST handling is confirmed in the quote. Nothing is charged on this page.</p>
<a class="svc-btn" href="#enquire">Request an audit</a></section>

<h2>What the audit covers</h2>
<div class="svc-grid">
<div class="svc-card"><h3>SEO basics</h3><p>Titles, meta descriptions, headings, canonical tags, sitemap and robots.txt, broken links, indexing hints.</p></div>
<div class="svc-card"><h3>Speed</h3><p>Page weight, image sizes, render-blocking files and Core Web Vitals from public tools such as Lighthouse / PageSpeed Insights.</p></div>
<div class="svc-card"><h3>Mobile</h3><p>Layout on small screens, tap targets, font sizes, horizontal scrolling and viewport setup.</p></div>
<div class="svc-card"><h3>Security headers</h3><p>HTTPS, HSTS, Content-Security-Policy, X-Frame-Options and similar response headers (a surface check, not a penetration test).</p></div>
<div class="svc-card"><h3>Content &amp; AI-search readiness</h3><p>Clear answers, structured data, FAQ markup, llms.txt and whether AI assistants can understand what your site offers.</p></div>
<div class="svc-card"><h3>Simple action list</h3><p>Every issue ranked by impact and effort, with a short "how to fix" note in plain English or Hinglish.</p></div>
</div>
<h2>What it does not cover</h2>
<ul><li>No guaranteed rankings, traffic or revenue. Nobody can honestly promise those.</li><li>No hacking/penetration testing, no legal or tax advice.</li><li>Fixes are not included by default; we can quote separately if you want them done.</li></ul>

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
<ol><li>Send the form below with your website link.</li><li>We reply by email with scope, final price and delivery time.</li><li>You pay only after agreeing (payment details are shared privately by email).</li><li>You receive the report by email, usually within a few working days.</li></ol>

<h2 id="enquire">Request an audit</h2>
{form('AI Website Audit', ['Full website audit', 'Single page check', 'Audit + help fixing issues', 'Not sure yet'])}
</div>"""

HIRE = f"""<div class="svc">
<section class="svc-hero"><span class="svc-draft">DRAFT · preview only</span>
<h1>Hire me: AI automation setup for small businesses</h1>
<p class="lead">I am Suraj Kumar, the builder behind AIUseFlow (a directory of about 760 AI tools and around 300 guides and posts). I can set up practical, small-scale automations and simple website chatbots for small businesses and creators.</p>
<p class="svc-note">Clear starting prices below; the final price is confirmed by email before any work or payment. No payment is taken on this page.</p>
<a class="svc-btn" href="#enquire">Send an enquiry</a> <a class="svc-btn alt" href="/ai-website-audit">Or get a website audit</a></section>

<h2>What I can set up</h2>
<div class="svc-grid">
<div class="svc-card"><h3>n8n workflows</h3><p>Form to Google Sheets, email/Telegram alerts, lead capture, simple CRM updates, scheduled reports. Self-hosted or n8n Cloud on your account.</p></div>
<div class="svc-card"><h3>Website FAQ chatbot</h3><p>A basic chatbot that answers from your own FAQ/pages, embedded on your site, with a hand-off to email or WhatsApp link.</p></div>
<div class="svc-card"><h3>AI content helpers</h3><p>Prompt templates and small workflows for drafting product descriptions, replies or social posts — always reviewed by a human.</p></div>
<div class="svc-card"><h3>Handover &amp; docs</h3><p>Short written guide and walkthrough so you can run and change it yourself. Accounts stay in your name.</p></div>
</div>
<h2 id="pricing">Pricing</h2>
<div class="svc-grid">
<div class="svc-card"><h3>Single n8n workflow setup</h3><p class="svc-price">₹9,999</p><p>One workflow (for example form to Google Sheets with an email/Telegram alert), tested together, with a written handover.</p></div>
<div class="svc-card"><h3>Website FAQ chatbot with lead routing</h3><p class="svc-price">₹15,999</p><p>A chatbot that answers from your FAQ/pages and routes leads to your email, sheet or WhatsApp link.</p></div>
<div class="svc-card"><h3>Bigger or custom jobs</h3><p class="svc-price">Quoted per project</p><p>Several workflows or custom logic: scope and price agreed by email first.</p></div>
</div>
<p class="svc-note">Prices are for setup only. You pay API, hosting and tool costs (n8n Cloud, OpenAI, hosting, etc.) directly to those providers. You pay only after agreeing; GST handling is confirmed in the quote.</p>
<h2>Honest scope</h2>
<ul><li>Best for small, clear tasks (a few workflows or one chatbot), not large enterprise systems.</li>
<li>Tool subscriptions/API costs (n8n Cloud, OpenAI, hosting, etc.) are paid by you directly to those providers.</li>
<li>No guaranteed sales, leads or savings. I will tell you if something is not a good fit.</li>
<li>I do not handle sensitive data such as health records or payment card data.</li></ul>
<h2>How it works</h2>
<ol><li>Send the form with what you want automated.</li><li>I reply by email with questions, scope, price and timeline.</li><li>Work starts only after you agree; payment details are shared privately.</li><li>Delivery, testing together, and a written handover.</li></ol>
<h2 id="enquire">Send an enquiry</h2>
{form('AI Automation Setup', ['n8n workflow', 'Website chatbot', 'Both / not sure', 'Something else'])}
</div>"""

PAGES = {
 'ai-website-audit': ('AI Website Audit (draft) · AIUseFlow', 'A plain-language website audit: SEO basics, speed, mobile, security headers, AI-search readiness and a simple action list.', AUDIT),
 'hire-me': ('Hire me: AI automation setup (draft) · AIUseFlow', 'n8n workflow and simple chatbot setup for small businesses, with an honest scope. Enquire for a quote.', HIRE),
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
