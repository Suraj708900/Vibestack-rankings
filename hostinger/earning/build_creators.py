#!/usr/bin/env python3
"""Creators MVP pages (PREVIEW ONLY, draft 26 Oct 2026): creators/index.html, creators/sell.html, creators/guidelines.html.
Usage: python3 build_creators.py TEMPLATE.html OUTDIR   (same template + CSS as build_pages.py)
Listings come from GET /api/creators.php (approved items in _data/storage/creators/listings.json).
Submissions POST to /api/creators.php and are stored as pending only. No payments, no emails."""
import re, sys, html, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_pages.py'), encoding='utf-8').read()
ns = {'html': html, 're': re}; exec(src[src.index('CSS = """'):src.index('# ---------- AUDIT')], ns)
CSS, faq, steps = ns['CSS'], ns['faq'], ns['steps']
tpl = open(sys.argv[1], encoding='utf-8').read(); out = sys.argv[2]

CSS += """<style>
.cr-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 14px}
.cr-bar .svc-opts{flex:1 1 auto}.cr-search{flex:1 1 220px;max-width:340px}
.cr-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.cr-card{background:var(--sf);border:1px solid var(--bd);border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:6px;min-width:0}
.cr-card h3{margin:0;font-size:1.02rem;color:var(--tx);overflow-wrap:anywhere}.cr-card p{margin:0;font-size:.93rem;overflow-wrap:anywhere}
.cr-meta{display:flex;flex-wrap:wrap;gap:6px;font-size:.8rem}.cr-meta span{padding:2px 8px;border-radius:999px;background:rgba(255,255,255,.07);color:#CBD5E1}
.cr-card .svc-btn{margin-top:auto;align-self:flex-start}
.cr-empty{background:var(--sf);border:1px dashed rgba(255,255,255,.22);border-radius:14px;padding:22px;text-align:center}
.cr-empty h3{margin:0 0 6px;color:var(--tx)}
.cr-demo{background:repeating-linear-gradient(135deg,rgba(148,163,184,.06) 0 10px,transparent 10px 20px),var(--sf);border:2px dashed #94A3B8;opacity:.92}
.cr-demo-tag{display:inline-block;align-self:flex-start;background:#475569;color:#fff;font:700 11px/1.4 system-ui;letter-spacing:.04em;text-transform:uppercase;padding:3px 8px;border-radius:6px}
.cr-legal{background:rgba(180,83,9,.12);border:1px solid rgba(251,191,36,.45);border-radius:12px;padding:10px 14px;font-size:.9rem;color:#FDE68A;margin:8px 0 14px}
.cr-tbc{background:rgba(248,113,113,.15);border:1px dashed #F87171;border-radius:6px;padding:1px 6px;color:#FCA5A5;font-weight:600}
.svc-form .svc-check-row{display:flex;gap:10px;align-items:flex-start;font-size:.92rem}.svc-check-row input{margin-top:4px;width:18px;height:18px;flex:none}
.cr-toc{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 0}
html[data-theme=light] .cr-legal{color:#78350F}html[data-theme=light] .cr-tbc{color:#991B1B}
html[data-theme=light] .cr-meta span{background:rgba(15,23,42,.06);color:#334155}
</style>"""

def hero(title, lead, side, cta=''):
    return f"""<section class="svc-hero"><span class="svc-draft">DRAFT · preview only</span>
<div class="svc-hero-grid"><div><h1>{title}</h1><p class="lead">{lead}</p>{cta}</div>
<div class="svc-hero-side">{side}</div></div></section>"""

RULES_SIDE = '<p class="tag">The short version</p><ul><li>You list; buyers pay <b>you</b> on your own store</li><li>AIUseFlow takes no payment and no commission</li><li>Every listing is reviewed by hand</li><li>No income promises, ever</li></ul>'
LEGAL_NOTE = '<p class="cr-legal"><b>Draft legal text.</b> To be reviewed by a CA/lawyer before this goes live. Not legal or tax advice.</p>'
TBC = '<span class="cr-tbc">to be confirmed by Suraj</span>'

def demo(t, ty, title, desc, price):
    return (f'<article class="cr-card cr-demo" aria-label="Example listing, not a real creator"><span class="cr-demo-tag">Example listing — not a real creator</span>'
            f'<div class="cr-meta"><span>{ty}</span><span>{price}</span></div><h3>{title}</h3><p>{desc}</p>'
            f'<p class="svc-note">By “{t}” (fictional). The real button would open the creator’s own store.</p>'
            f'<span class="svc-btn alt sm" aria-disabled="true" style="opacity:.6;cursor:not-allowed">Visit creator’s store ↗</span></article>')

LIST_JS = r"""<script>(function(){
var g=document.getElementById('cr-grid'),em=document.getElementById('cr-empty'),st=document.getElementById('cr-status'),q=document.getElementById('cr-q'),items=[],T={},C={};
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
function safe(u){try{var x=new URL(u);return x.protocol==='https:'?x.href:null}catch(e){return null}}
function render(){var ty=(document.querySelector('input[name=cr-type]:checked')||{}).value||'all',s=q.value.trim().toLowerCase();
var list=items.filter(function(i){return(ty==='all'||i.type===ty)&&(!s||(i.title+' '+i.description+' '+i.name+' '+(C[i.category]||'')).toLowerCase().indexOf(s)>=0)});
g.textContent='';list.forEach(function(i){var a=safe(i.link);if(!a)return;var c=el('article','cr-card');c.dataset.type=i.type;
var m=el('div','cr-meta');m.appendChild(el('span','',T[i.type]||i.type));m.appendChild(el('span','',i.price));if(C[i.category])m.appendChild(el('span','',C[i.category]));if(i.sponsored)m.appendChild(el('span','','Sponsored / affiliate'));c.appendChild(m);
c.appendChild(el('h3','',i.title));c.appendChild(el('p','',i.description));c.appendChild(el('p','svc-note','By '+i.name+' · you pay the creator directly'));
var b=el('a','svc-btn alt sm','Visit creator’s store ↗');b.href=a;b.target='_blank';b.rel='noopener nofollow ugc'+(i.sponsored?' sponsored':'');c.appendChild(b);g.appendChild(c)});
em.hidden=items.length>0;st.textContent=items.length?(list.length?'Showing '+list.length+' of '+items.length+' approved listings.':'No listings match this filter.'):''}
document.querySelectorAll('input[name=cr-type]').forEach(function(r){r.addEventListener('change',render)});q.addEventListener('input',render);
fetch('/api/creators.php',{credentials:'same-origin',headers:{'Accept':'application/json'}}).then(function(r){return r.ok?r.json():{items:[]}}).catch(function(){return{items:[]}}).then(function(j){items=Array.isArray(j.items)?j.items:[];T=j.types||{};C=j.categories||{};render()});
})();</script>"""

TYPES = [('prompt-pack', 'Prompt pack'), ('template', 'n8n / agent template'), ('service', 'AI service')]
CATS = [('writing', 'Writing & content'), ('marketing', 'Marketing & SEO'), ('automation', 'Automation & workflows'), ('coding', 'Coding & dev'),
        ('design', 'Design & images'), ('business', 'Business & productivity'), ('education', 'Education'), ('other', 'Other')]
chip = lambda v, l, c=False: f'<label class="svc-opt"><input type="radio" name="cr-type" value="{v}"{" checked" if c else ""}><span>{l}</span></label>'

INDEX = f"""<div class="svc">
{hero('Creators: <em>list your AI work</em>, get paid directly', 'Creators can list their own prompt packs, n8n / agent templates and AI services here. Buyers click through to the creator’s own store (Gumroad, Lemon Squeezy, their own site) or contact them directly. AIUseFlow does not hold money, take payments or take a cut, and does not promise any income.', RULES_SIDE,
'<div class="svc-cta"><a class="svc-btn" href="/creators/sell">List your work</a><a class="svc-btn alt" href="/creators/guidelines">Read the guidelines</a></div>')}

<h2 id="listings">Creator listings</h2>
<p class="sub">Every listing is checked by hand before it appears. Prices are set by creators and paid to them, not to AIUseFlow.</p>
<div class="cr-bar"><div class="svc-opts" role="radiogroup" aria-label="Filter by type">{chip('all','All',True)}{''.join(chip(v,l+'s' if v!='service' else 'AI services') for v,l in TYPES)}</div>
<label class="cr-search svc-fld" for="cr-q"><span class="svc-note" style="margin:0">Search listings</span><input id="cr-q" type="search" placeholder="e.g. SEO, n8n, logo" maxlength="80" autocomplete="off" style="background:var(--bg);color:var(--tx);border:1px solid rgba(255,255,255,.16);border-radius:10px;padding:11px;font:inherit;width:100%"></label></div>
<p class="svc-note" id="cr-status" role="status" aria-live="polite"></p>
<div class="cr-grid" id="cr-grid"></div>
<div class="cr-empty" id="cr-empty"><h3>No creators listed yet — be the first</h3><p>The directory has just opened. Submit your prompt pack, template or service and it will appear here once it is reviewed.</p><p style="margin-top:10px"><a class="svc-btn sm" href="/creators/sell">Submit a listing</a></p></div>

<h2>What a listing looks like</h2>
<p class="sub">These grey, striped cards are made-up examples to show the format. They are not real creators, products or prices, and they are not counted above.</p>
<div class="cr-grid">
{demo('Example Creator A','Prompt pack','30 prompts for Indian small-business Instagram captions','A sample description: what is inside, who it is for and what tool it works with.','₹299 (example)')}
{demo('Example Creator B','n8n / agent template','Website form → Google Sheet + Telegram alert (n8n)','A sample description of a workflow template: apps used, setup steps, what the buyer must already have.','Free (example)')}
{demo('Example Creator C','AI service','Custom FAQ chatbot setup for clinics','A sample service description: scope, delivery time, and how to contact the creator for a quote.','Quote (example)')}
</div>

<h2>How it works</h2>
{steps([('Submit','Fill in the listing form with a https link to your own store or contact page.'),('Manual review','We check the link, the description and the disclosure. No automatic approval.'),('Listed','Approved listings appear here with a button to your store.'),('Buyers pay you','The sale, payment, delivery, refunds and taxes happen between you and the buyer.')])}

<h2>Good to know</h2>
<ul class="svc-check svc-x"><li>No payments or commissions on AIUseFlow. We never hold buyers’ or creators’ money.</li><li>No income, sales or ranking promises. Many listings sell little or nothing.</li><li>No fake reviews, ratings or counts. We do not show any until there is a real system for them.</li><li>No file uploads. Listings only link to your own store or contact page.</li></ul>

<h2>FAQ</h2>
{faq([('Does AIUseFlow take a commission?','No. Buyers pay the creator directly on the creator’s own store. AIUseFlow is not a party to the sale. If this ever changes it will be announced clearly first and will not apply to past sales.'),
('Can I list an affiliate or sponsored link?','Only if you say so in the description. Approved sponsored/affiliate listings are labelled “Sponsored / affiliate” and their links carry rel="sponsored".'),
('Who handles refunds, GST and invoices?','The creator, through their own store. Platforms such as Gumroad or Lemon Squeezy may act as merchant of record; check their terms.'),
('How long does review take?','There is no fixed time while this is in draft. Listings are approved by hand only.'),
('How do I report a listing?','Use the takedown / grievance section on the guidelines page.'),
('Is this live?','No. This is a preview draft and is not indexed by search engines.')])}
{LIST_JS}
</div>"""

SELL_JS = r"""<script>(function(){var t0=Date.now(),f=document.getElementById('cr-form'),m=document.getElementById('cr-msg');
function v(n){var e=f.elements[n];return e.type==='checkbox'?e.checked:(e.value||'').trim()}
function setErr(n,msg){var e=f.elements[n],x=document.getElementById('err-'+n);if(!e)return;e.setAttribute('aria-invalid',msg?'true':'false');if(x)x.textContent=msg||''}
function https(s){try{var u=new URL(s);return u.protocol==='https:'&&!u.username&&!u.password&&!u.port&&/^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}$/i.test(u.hostname)}catch(e){return false}}
var bank=/\b[A-Z]{5}[0-9]{4}[A-Z]\b|\b[A-Z]{4}0[A-Z0-9]{6}\b|\b(?:\d[ -]?){12,19}\b|\b(pan|ifsc|account number)\b/i;
function check(){var e={};if(v('name').length<2)e.name='Please add your name or brand (2–80 characters).';
if(!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v('email')))e.email='Please add a valid email address.';
if(!v('type'))e.type='Please choose a listing type.';if(v('title').length<5)e.title='Title must be 5–100 characters.';
if(v('description').length<30)e.description='Description must be 30–1500 characters.';
else if(bank.test([v('name'),v('title'),v('description'),v('price')].join(' ')))e.description='Please remove PAN, bank, account or card details. We never need them.';
if(!v('price'))e.price='Please add a price as text (for example “₹499”, “Free” or “Quote”).';
if(!https(v('link')))e.link='Please add a full https:// link to your own store or contact page (http and other links are not accepted).';
if(!v('category'))e.category='Please choose a category.';if(!v('agree'))e.agree='Please accept the creator guidelines and disclosure rules.';return e}
['name','email','title','description','price','link'].forEach(function(n){f.elements[n].addEventListener('blur',function(){if(!v(n))return;var e=check();setErr(n,e[n])})});
f.addEventListener('submit',function(ev){ev.preventDefault();var e=check(),ks=['name','email','type','title','description','price','link','category','agree'];ks.forEach(function(k){setErr(k,e[k])});
var bad=ks.filter(function(k){return e[k]});if(bad.length){m.textContent='Please fix the highlighted fields ('+bad.length+').';m.className='svc-msg warn';f.elements[bad[0]].focus();return}
var b=f.querySelector('button[type=submit]');b.disabled=true;m.textContent='Sending…';m.className='svc-msg';
var body={website:f.elements.website.value,elapsed:Date.now()-t0,agree:true};ks.slice(0,8).forEach(function(k){body[k]=v(k)});
fetch('/api/creators.php',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',body:JSON.stringify(body)})
.then(function(r){return r.json().catch(function(){return{}}).then(function(j){return{ok:r.ok,j:j}})}).then(function(x){b.disabled=false;
if(x.ok){m.textContent='Thanks! Your listing was received and is pending manual review. Nothing is published until it is approved, and nothing was charged.';m.className='svc-msg ok';f.reset();t0=Date.now()}
else{var fl=(x.j&&x.j.fields)||{};Object.keys(fl).forEach(function(k){setErr(k,fl[k])});m.textContent=(x.j&&x.j.error)||'Could not send. Please try again later.';m.className='svc-msg bad'}})
.catch(function(){b.disabled=false;m.textContent='Network error. Please try again.';m.className='svc-msg bad'})})})();</script>"""

def fld(id_, name, label, inp):
    return f'<label for="{id_}">{label}{inp}</label><p class="svc-err" id="err-{name}"></p>'
INPUT = lambda id_, name, typ='text', mx=80, extra='': f'<input id="{id_}" name="{name}" type="{typ}" maxlength="{mx}" required aria-describedby="err-{name}"{extra}>'
sel = lambda id_, name, opts, ph: (f'<select id="{id_}" name="{name}" required aria-describedby="err-{name}"><option value="">{ph}</option>'
                                   + ''.join(f'<option value="{v}">{html.escape(l)}</option>' for v, l in opts) + '</select>')

SELL = f"""<div class="svc">
{hero('Sell your <em>prompts, templates or services</em>', 'Submit one listing. If it passes a manual review it appears on the creators page with a button to your own store or contact page. Buyers pay you directly; AIUseFlow never handles the money.', RULES_SIDE)}
<h2>Before you submit</h2>
<ul class="svc-check"><li>You own or have the rights to what you sell. No copied prompts, leaked templates or resold content.</li><li>Your link is https and goes to your own store (Gumroad, Lemon Squeezy, your site) or contact page.</li><li>Your description is honest: no income, ranking or “guaranteed results” claims.</li><li>Any sponsored or affiliate relationship is stated in the description.</li><li>Do <b>not</b> send PAN, bank, UPI or card details. We never need them.</li></ul>
<p class="svc-note">Full rules: <a href="/creators/guidelines">creator guidelines, disclaimer, takedown and privacy</a>.</p>

<h2>How it works</h2>
{steps([('Submit','Send this form. Your listing is saved as “pending”.'),('Review','Suraj checks it by hand. There is no automatic approval.'),('Listed or not','If approved it appears on /creators. If not, it simply is not published.'),('You sell','Buyers pay you on your own store. You handle delivery, refunds and taxes.')])}

<h2 id="submit">Submit a listing</h2>
<form class="svc-form" id="cr-form" novalidate>
{fld('c-name','name','Your name or brand',INPUT('c-name','name',extra=' autocomplete="name"'))}
{fld('c-email','email','Email (private, for review questions only)',INPUT('c-email','email','email',254,' autocomplete="email"'))}
{fld('c-type','type','Listing type',sel('c-type','type',TYPES,'Choose a type…'))}
{fld('c-title','title','Title',INPUT('c-title','title',mx=100,extra=' placeholder="e.g. 40 prompts for real-estate listings"'))}
{fld('c-desc','description','Description (what it is, who it is for, what the buyer gets)','<textarea id="c-desc" name="description" maxlength="1500" required aria-describedby="err-description" placeholder="Plain text. State any sponsored / affiliate relationship here."></textarea>')}
{fld('c-price','price','Price (as text)',INPUT('c-price','price',mx=40,extra=' placeholder="e.g. ₹499, $9, Free, Quote"'))}
{fld('c-link','link','Store or contact link (https only)',INPUT('c-link','link','url',300,' inputmode="url" placeholder="https://yourname.gumroad.com/l/…"'))}
{fld('c-cat','category','Category',sel('c-cat','category',CATS,'Choose a category…'))}
<div class="svc-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<label class="svc-check-row" for="c-agree"><input id="c-agree" name="agree" type="checkbox" required aria-describedby="err-agree"><span>I accept the <a href="/creators/guidelines" target="_blank">creator guidelines</a>, I have the rights to what I list, and I have disclosed any sponsored or affiliate relationship. I understand AIUseFlow takes no payments and promises no income.</span></label><p class="svc-err" id="err-agree"></p>
<p class="svc-note">We store what you type here plus the time and a one-way hash of your IP (for spam control) until review. Your email is never shown publicly. No files are accepted. See the <a href="/creators/guidelines#privacy">privacy note</a>.</p>
<div><button class="svc-btn" type="submit">Submit for review</button></div><p class="svc-msg" id="cr-msg" role="status" aria-live="polite"></p></form>
{SELL_JS}
</div>"""

GUIDE = f"""<div class="svc">
{hero('Creator guidelines &amp; policies', 'Rules for listing on AIUseFlow Creators, the disclaimer, how to report a listing, and what data we keep.', '<p class="tag">On this page</p><ul><li><a href="#guidelines">Creator guidelines</a></li><li><a href="#disclaimer">Disclaimer</a></li><li><a href="#takedown">Takedown &amp; grievance</a></li><li><a href="#privacy">Privacy note</a></li></ul>')}
{LEGAL_NOTE}
<h2 id="guidelines">Creator guidelines</h2>
<ul class="svc-check"><li>List only work you created or have the right to sell. No copied, leaked or pirated prompts, templates or content.</li>
<li>Descriptions must be accurate. No promises of income, sales, rankings, followers or “guaranteed” results.</li>
<li>Disclose sponsorships and affiliate links in the description. Such listings are labelled “Sponsored / affiliate” (in line with ASCI guidance).</li>
<li>Links must be https and go to your own store or contact page. No link shorteners, redirects to unrelated sites, downloads or file attachments.</li>
<li>Templates and workflows must not contain malware, hidden credentials, data scraping of private data or anything that breaks a platform’s terms.</li>
<li>Not allowed: adult content, gambling, weapons, drugs, financial “get rich” schemes, academic cheating, impersonation, hate or harassment, or anything illegal in India.</li>
<li>One listing per submission. Spam or repeated low-quality submissions are rejected.</li>
<li>We review every listing by hand and may reject, edit for formatting, or remove any listing at any time, without giving a reason.</li></ul>

<h2 id="disclaimer">Disclaimer</h2>
<ul class="svc-check svc-x"><li>AIUseFlow is a listing directory only. It is <b>not a party</b> to any sale, does not process or hold payments, and takes no commission.</li>
<li>No income guarantee. Listing here does not mean you will make any sales or money.</li>
<li>Creators are solely responsible for their products and services, delivery, support, refunds, invoices, GST and income tax, and for following the terms of their store platform.</li>
<li>Buyers deal directly with creators. AIUseFlow does not endorse, verify or guarantee any listing, creator, price or result.</li>
<li>Nothing on these pages is legal, tax or financial advice.</li></ul>

<h2 id="takedown">Takedown &amp; grievance</h2>
<p>To report a listing (copyright, misleading claims, scam, unsafe template) or raise a grievance, contact the grievance officer with the listing link and the reason.</p>
<div class="svc-panel"><p><b>Grievance officer:</b> [name — {TBC}]<br><b>Contact:</b> [email address — {TBC}]<br><b>Response time:</b> [acknowledge within … hours, resolve within … days — {TBC}]</p></div>
<p class="svc-note">Until this is confirmed, the general <a href="/contact.html">contact page</a> can be used. Clearly unlawful listings are taken down first and reviewed after.</p>

<h2 id="privacy">Privacy note</h2>
<ul class="svc-check"><li><b>What we collect from the form:</b> name/brand, email, listing type, title, description, price text, store/contact link, category, your guidelines acceptance, the submission time, a one-way hash of your IP address and your browser’s user-agent (spam and abuse control only).</li>
<li><b>What is public after approval:</b> name/brand, title, description, price text, link, type and category. Your email, IP hash and user-agent are never published.</li>
<li><b>What we never collect:</b> PAN, Aadhaar, bank, UPI or card details, or files. Please do not send them.</li>
<li><b>Use:</b> reviewing and showing your listing, and contacting you about it. No marketing emails, no sale of data.</li>
<li><b>Retention and deletion:</b> pending and rejected submissions are deleted after [period — {TBC}]. Ask for removal or correction any time via the grievance contact (DPDP Act 2023).</li></ul>
<p class="svc-note">Back to <a href="/creators/">creators</a> · <a href="/creators/sell">submit a listing</a></p>
</div>"""

PAGES = {
 'creators/index': ('creators/', 'Creators: list your AI prompt packs, templates and services (draft) · AIUseFlow', 'Creators list their own prompt packs, n8n / agent templates and AI services. Buyers pay creators directly on their own store. AIUseFlow takes no payments.', INDEX),
 'creators/sell': ('creators/sell', 'Sell your AI prompts, templates or services (draft) · AIUseFlow', 'Submit a prompt pack, n8n / agent template or AI service for manual review. Link your own store; AIUseFlow takes no payment or commission.', SELL),
 'creators/guidelines': ('creators/guidelines', 'Creator guidelines, disclaimer and privacy (draft) · AIUseFlow', 'Rules for AIUseFlow Creators listings, the no-income-guarantee disclaimer, takedown and grievance contact, and the privacy note.', GUIDE),
}
i, j = tpl.index('<main'), tpl.index('</main>')
os.makedirs(f'{out}/creators', exist_ok=True)
for slug, (path, title, desc, body) in PAGES.items():
    h = tpl[:i] + '<main id="main">' + CSS + body + tpl[j:]
    t, d = html.escape(title), html.escape(desc, quote=True)
    h = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', h, 1)
    h = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + d, h)
    h = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + t, h)
    h = h.replace('https://aiuseflow.com/refund"', f'https://aiuseflow.com/{path}"')
    assert 'name="robots" content="noindex' in h
    open(f'{out}/{slug}.html', 'w', encoding='utf-8').write(h); print('wrote', slug)
