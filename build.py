#!/usr/bin/env python3
"""Static pre-render for SEO. Run: python3 build.py  (also runs automatically on Vercel via buildCommand).
Generates /category/*.html, /tools/*.html, /blog/*.html (+index), sitemap.xml, robots.txt, llms.txt,
and injects meta/OG/canonical into top-level pages. Change BASE when devresources.in is live."""
import json,os,re,html,glob,datetime,subprocess,shutil,urllib.parse
try: import markdown
except ImportError: markdown=None
BASE=os.environ.get('SITE_BASE','https://vibestack-rankings.vercel.app').rstrip('/')
GSC_VERIFICATION=''  # paste Google Search Console token here
GSCM=f'<meta name="google-site-verification" content="{GSC_VERIFICATION}">' if GSC_VERIFICATION else ''
INDEXNOW_KEY='4bc94dce2e8b15bfe59f1ffa5e81787b'
# Google Search Console HTML-file verification (root file; never add to sitemap)
GSC_HTML_FILE='google90f201efb6ea8dc1.html'
GSC_HTML_BODY='google-site-verification: google90f201efb6ea8dc1.html'
SITE='VibeStack Rankings'; ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
E=lambda s:html.escape(str(s),quote=True)
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
d=json.load(open('tools.json')); cats=d['categories']; UPD=d['updated']
_SUN='<svg class="ti ti-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>'
_MOON='<svg class="ti ti-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 14.6A8.5 8.5 0 0 1 9.4 3.5a8.5 8.5 0 1 0 11.1 11.1z"/></svg>'
_AUTO='<svg class="ti ti-auto" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" class="fill"/></svg>'
# ---- i18n (static string tables; see i18n/*.json) ----
I18N={l:json.load(open(f'i18n/{l}.json')) for l in ('en','hi')}
def T(lang,k): return I18N.get(lang,{}).get(k) or I18N['en'].get(k) or k
LANGS_AVAILABLE=[('en','English','/'),('hi','हिन्दी','/hi/')]
LANGS_PLANNED=[('bn','বাংলা'),('ta','தமிழ்'),('te','తెలుగు'),('mr','मराठी'),('gu','ગુજરાતી'),('es','Español'),('pt','Português'),('ar','العربية'),('ur','اردو')]
HI_PATHS={'/':'/hi/','/about.html':'/hi/about.html','/contact.html':'/hi/contact.html','/categories/':'/hi/categories/'}  # extended in owner_build.py
# 16 primary categories -> live directory department pages (presentations/business are hub sections until they get their own department)
CAT16=[('coding-agents','/directory/coding-agents.html'),('app-builders','/directory/app-builders.html'),('chatbots','/directory/chatbots.html'),('models','/directory/ai-apis-models.html'),
 ('image','/directory/image.html'),('video','/directory/video.html'),('voice-audio','/directory/audio-voice.html'),('writing','/directory/writing.html'),('research','/directory/research.html'),
 ('productivity','/directory/productivity.html'),('marketing','/directory/marketing-seo.html'),('design','/directory/design.html'),('automation','/directory/automation-agents.html'),
 ('presentations','/categories/#presentations'),('education','/directory/education.html'),('business','/categories/#business')]
_GLOBE='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9S9.4 5.6 12 3z"/></svg>'
def _hl(lang,u):  # link a page in the current language when a localized version exists
    return HI_PATHS.get(u,u) if lang=='hi' else u
def lang_menu(lang='en',alts=None):
    alts=alts or {}
    cur=dict((c,n) for c,n,_ in LANGS_AVAILABLE).get(lang,'English')
    av=''.join(f'<a role="menuitem" class="lang-it" lang="{c}" hreflang="{c}" data-lang="{c}" href="{alts.get(c,h)}"'+(' aria-current="true"' if c==lang else '')+f'>{n}<span class="lang-st">{E(T(lang,"lang.available"))}</span></a>' for c,n,h in LANGS_AVAILABLE)
    pl=''.join(f'<span role="menuitem" aria-disabled="true" class="lang-it soon" lang="{c}"'+(' dir="rtl"' if c in ('ar','ur') else '')+f'>{n}<span class="lang-st">{E(T(lang,"lang.soon"))}</span></span>' for c,n in LANGS_PLANNED)
    return (f'<div class="lang"><button type="button" class="lang-btn" aria-haspopup="true" aria-expanded="false" aria-controls="lang-list" aria-label="{E(T(lang,"lang.button"))}: {E(cur)}" title="{E(T(lang,"lang.button"))}">{_GLOBE}<span class="lang-cur">{"हि" if lang=="hi" else "EN"}</span></button>'
            f'<div class="lang-list" id="lang-list" role="menu"><p class="lang-h">{E(T(lang,"lang.available"))}</p>{av}<p class="lang-h">{E(T(lang,"lang.soon"))}</p>{pl}</div></div>')
LOGO=lambda lang='en':(f'<a class="logo" href="{_hl(lang,"/")}" aria-label="{E(T(lang,"nav.home_aria"))}"><img class="logo-ic" src="/assets/brand/aiuseflow-icon.svg" width="32" height="32" alt="">'
                       '<span class="logo-w">AI<b>Use</b>Flow</span></a>')
def nav(lang='en',alts=None):
    P=[('/','nav.rankings'),('/directory/','nav.directory'),('/categories/','nav.categories'),('/free.html','nav.free'),('/trending.html','nav.trending'),('/blog/','nav.blog'),('/compare.html','nav.compare')]
    M=[('/new.html','nav.new'),('/recommend.html','nav.recommend'),('/tutorials/','nav.tutorials'),('/open-source/','nav.oss'),('/ai-playground','nav.playground'),('/agent-tools.html','nav.agent_tools'),
       ('/products.html','nav.products'),('/free-apis/','nav.free_apis'),('/alternatives/','nav.alternatives'),('/recently-added.html','nav.recent'),('/deals/','nav.deals'),('/favorites.html','nav.favorites'),
       ('/submit.html','nav.submit'),('/hosting/hostinger.html','nav.hosting'),('/advertise.html','nav.featured'),('/about.html','nav.about'),('/contact.html','nav.contact'),('/faq.html','nav.faq')]
    return ('<header class="site-hdr"><nav class="nav" aria-label="Main">'+LOGO(lang)+
     '<div class="nav-menu" id="nav-menu">'+''.join(f'<a class="np" href="{_hl(lang,u)}">{E(T(lang,k))}</a>' for u,k in P)
     +f'<div class="nav-more"><button type="button" class="np nav-more-btn" aria-expanded="false" aria-controls="nav-more-list">{E(T(lang,"nav.more"))} <svg viewBox="0 0 24 24" aria-hidden="true" class="chev"><path d="M6 9l6 6 6-6"/></svg></button><div class="nav-more-list" id="nav-more-list">'
     +''.join(f'<a class="np" href="{_hl(lang,u)}">{E(T(lang,k))}</a>' for u,k in M)+'</div></div>'
     f'<a class="np nav-auth" href="/login">{E(T(lang,"nav.login"))}</a></div>'
     f'<div class="nav-tools"><button type="button" class="sx-btn" data-search aria-label="{E(T(lang,"nav.search_aria"))}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg><span class="sx-ph">{E(T(lang,"nav.search_ph"))}</span><kbd>Ctrl K</kbd></button>'
     +lang_menu(lang,alts)+
     '<button type="button" class="theme-btn" data-theme-btn aria-label="Theme: follow system (click for light)" title="Theme">'+_SUN+_MOON+_AUTO+'</button>'
     f'<button type="button" class="nav-toggle" aria-expanded="false" aria-controls="nav-menu" aria-label="{E(T(lang,"nav.menu_open"))}"><span></span><span></span><span></span></button></div></nav></header>')
def foot(lang='en'):
    L=lambda u,k:f'<li><a href="{_hl(lang,u)}">{E(T(lang,k))}</a></li>'
    return ('<footer class="ft"><div class="ft-in"><div class="ft-grid">'
     f'<div class="ft-brand">{LOGO(lang)}<p>{E(T(lang,"foot.tagline"))}</p></div>'
     f'<div class="ft-col"><h2>{E(T(lang,"foot.explore"))}</h2><ul>'+L('/directory/','foot.all_tools')+L('/categories/','foot.all_categories')+L('/free.html','foot.free')+L('/new.html','foot.new')+L('/','foot.top')+L('/trending.html','foot.trending')+L('/compare.html','foot.compare')+L('/recommend.html','foot.recommend')+'</ul></div>'
     f'<div class="ft-col ft-cats"><h2>{E(T(lang,"foot.categories"))}</h2><ul>'+''.join(f'<li><a href="{_hl(lang,u)}">{E(T(lang,"cat."+k))}</a></li>' for k,u in CAT16)+'</ul></div>'
     f'<div class="ft-col"><h2>{E(T(lang,"foot.resources"))}</h2><ul>'+L('/blog/','foot.blog')+L('/tutorials/','foot.tutorials')+L('/faq.html','foot.faq')+L('/submit.html','foot.submit')+L('/favorites.html','foot.favorites')+L('/deals/','foot.deals')+L('/products.html','foot.products')+L('/advertise.html','foot.advertise')+'</ul></div>'
     f'<div class="ft-col"><h2>{E(T(lang,"foot.company"))}</h2><ul>'+L('/about.html','foot.about')+L('/contact.html','foot.contact')+L('/privacy','foot.privacy')+L('/terms','foot.terms')+L('/disclaimer','foot.disclaimer')+L('/refund','foot.refund')+'</ul></div>'
     f'</div><p class="ft-disc">{T(lang,"foot.disc")}</p>'
     f'<div class="ft-bot"><span>© 2026 {E(T(lang,"foot.owner"))}</span></div></div></footer>')
NAV=nav('en'); FOOT=foot('en')
THEME_JS='<script>(function(){try{var t=localStorage.getItem("vs-theme");var m=matchMedia("(prefers-color-scheme: light)").matches;document.documentElement.dataset.theme=(t==="light"||t==="dark")?t:(m?"light":"dark");document.documentElement.dataset.themePref=(t==="light"||t==="dark")?t:"auto"}catch(e){}})()</script>'
OG_DEFAULT='/img/og-default.png'
FAVICONS='<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
def alt_links(alts):
    if not alts: return ''
    return ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{u}">' for l,u in alts.items())+f'<link rel="alternate" hreflang="x-default" href="{BASE}{alts.get("en","/")}">'
def head(title,desc,path,typ='website',extra='',image=None,lang='en',alts=None):
    url=BASE+path; img=BASE+(image or OG_DEFAULT)
    return (f'<!doctype html><html lang="{lang}" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
     f'{THEME_JS}<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">{alt_links(alts)}{FAVICONS}'
     f'<meta property="og:type" content="{typ}"><meta property="og:site_name" content="{SITE}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">'
     f'<meta property="og:image" content="{img}"><meta property="og:image:alt" content="{E(title)}"><meta property="og:locale" content="{I18N.get(lang,I18N["en"])["_meta"]["locale"]}">'
     f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{img}">'
     f'<link rel="preconnect" href="https://www.google.com"><link rel="dns-prefetch" href="https://www.google.com"><link rel="preload" href="/fonts/inter-var-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.min.css">{GSCM}{extra}</head>')
ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
def clip(t,n=160):
    t=re.sub(r'\s+',' ',t).strip()
    if len(t)<=n: return t
    t=t[:n-1].rsplit(' ',1)[0].rstrip(',;:-'); return t+'…'
def fit(*opts):
    for o in opts:
        if len(o)<=60: return o
    return opts[-1]
def bcld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[dict({"@type":"ListItem","position":i+1,"name":n},**({"item":BASE+u} if u else {})) for i,(n,u) in enumerate(items)]}
def share(path,title):
    u=urllib.parse.quote(BASE+path,safe='');t=urllib.parse.quote(title,safe='')
    return (f'<div class="share" aria-label="Share"><span class="sub">Share:</span> <a href="https://twitter.com/intent/tweet?url={u}&text={t}" target="_blank" rel="noopener">X</a> <a href="https://www.linkedin.com/sharing/share-offsite/?url={u}" target="_blank" rel="noopener">LinkedIn</a> <a href="https://wa.me/?text={t}%20{u}" target="_blank" rel="noopener">WhatsApp</a> <button class="s" data-copy>Copy link</button></div>')
NL=('<section id="post-newsletter" class="card nl-box"><h2>Get the weekly stack</h2><p class="sub">Rank movers and new AI tools for builders, once a week. Free, no spam, unsubscribe anytime.</p>'
 '<form class="bar nlf"><input type="email" name="email" placeholder="you@example.com" required aria-label="Email"><input name="company" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true"><button type="submit">Subscribe</button><span class="nlmsg sub" style="align-self:center"></span></form></section>')
VERCEL_JS='' if os.environ.get('LEGAL_VARIANT')=='hostinger' else '<script defer src="/_vercel/insights/script.js"></script><script defer src="/_vercel/speed-insights/script.js"></script>'
SCRIPTS='<script src="/auth.js" defer></script><script src="/site.min.js" defer></script><script src="/features.min.js" defer></script><script src="/promos.min.js" defer></script><script src="/feed.min.js" defer></script><script src="/owner.js" defer></script>'+VERCEL_JS
def page(path,title,desc,body,typ='website',extra='',bodyattr='',image=None,lang='en',alts=None):
    full=os.path.join(ROOT,path.lstrip('/')); full=full+'index.html' if full.endswith('/') else full
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,'w').write(head(title,desc,path,typ,extra,image,lang,alts)+f'<body{bodyattr}>'+(NAV if lang=='en' and not alts else nav(lang,alts))+'<main>'+body+'</main>'+(FOOT if lang=='en' else foot(lang))+SCRIPTS+'</body></html>')
urls=[]
GJS='<script src="/growth.js" defer></script>'
def COMMUNITY(s,n): return (f'<section class="card cm" id="reviews" data-community="{s}" data-name="{E(n)}"><h2>Builder upvotes &amp; reviews</h2><p class="sub">Only logged-in AIUseFlow users can upvote or review {E(n)}: one upvote and one review per account. Nothing here is seeded, imported or paid for.</p><div class="cm-body"></div></section>'+GJS)
# tools
tools={}
for c in cats:
    for i,t in enumerate(c['tools']):
        s=slug(t['name']); tools.setdefault(s,{'t':t,'ranks':[]})['ranks'].append((c,i+1))
def tcard(t,i):
    return f'<div class="card"><span class="rank">#{i}</span><h3 style="margin:.4em 0"><img src="https://www.google.com/s2/favicons?domain={t["url"].split("/")[2]}&sz=64" width="22" height="22" alt="" loading="lazy" decoding="async" style="vertical-align:-4px;border-radius:5px;margin-right:6px"><a href="/tools/{slug(t["name"])}.html">{E(t["name"])}</a></h3><p>{E(t["verdict"])}</p><div class="price">{E(t["price"])}</div><p style="margin:.5em 0 0"><a href="/go/{slug(t["name"])}" data-tool="{slug(t["name"])}" target="_blank" rel="sponsored nofollow noopener">Official site ↗</a></p></div>'
# blog parse
posts=[]
for f in sorted(glob.glob('content/blog/*.md')):
    with open(f, encoding='utf-8') as article:
        raw = article.read().removeprefix('---\n')
    fm, separator, body = raw.partition('\n---\n')
    if not separator:
        raise ValueError(f'{f}: missing article metadata separator')
    meta = {}
    for line in fm.splitlines():
        if not line.strip():
            continue
        key, colon, value = line.partition(':')
        if not colon or not key.strip():
            raise ValueError(f'{f}: invalid article metadata line {line!r}')
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]
        meta[key.strip()] = value
    for key in ('title', 'description'):
        if not meta.get(key):
            raise ValueError(f'{f}: missing required article metadata {key!r}')
    meta.setdefault('category', '')
    meta.setdefault('keyword', '')
    meta['date'] = meta.get('date') or meta.get('published_at', '')[:10]
    meta['slug']=os.path.basename(f)[:-3]; meta['md']=body; posts.append(meta)
for p in posts:  # Unsplash API cover (unsplash_fetch.py) replaces generic/shared theme photos
    _u=__import__('photos').us('blog:'+p['slug'])
    if _u: p['cover']=_u['key']; p['cover_alt']=(_u['alt'][:1].upper()+_u['alt'][1:]) if _u['alt'] else p['title']; p.pop('cover_credit',None)
pbycat={}
SEO=json.load(open('seo.json')) if os.path.exists('seo.json') else {}
for p in posts: pbycat.setdefault(p['category'],[]).append(p)
# categories
for c in cats:
    path=f'/category/{c["id"]}.html'; urls.append(path)
    names=', '.join(t['name'] for t in c['tools'][:3])
    title=f'Best {c["name"]} for vibe coders ({UPD[:4]}): {names}'
    desc=f'{c["q"]} Our ranked picks: '+', '.join(t['name'] for t in c['tools'])+'. Honest verdicts, pricing notes, official links.'
    if c['id'] in SEO.get('categories',{}): title,desc=SEO['categories'][c['id']]
    top=c['tools'][0]; names=', '.join(t['name'] for t in c['tools'])
    faq_pairs=[
      (c['q'], f'Our ranked picks are {names}. Top pick: {top["name"]} — {top["verdict"]} Pricing note: {top["price"]}.'),
      (f'What is the #1 pick in {c["name"]} right now?', f'{top["name"]}. {top["verdict"]} See the official site for current pricing ({top["price"]}).'),
      (f'Which tools in {c["name"]} have a free tier?', 
        ('These picks mention a free tier: '+', '.join(t['name'] for t in c['tools'] if 'free-tier' in t.get('tags',[]) or 'free' in t.get('price','').lower())+'. Always confirm on the official pricing page.')
        if any('free-tier' in t.get('tags',[]) or 'free' in t.get('price','').lower() for t in c['tools'])
        else 'Check each official pricing page — free tiers change often. We only note free when the tool tags or price field say so.'),
    ]
    faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq_pairs]}
    il={"@context":"https://schema.org","@type":"ItemList","name":c['name'],"itemListElement":[{"@type":"ListItem","position":i+1,"name":t['name'],"url":BASE+f'/tools/{slug(t["name"])}.html'} for i,t in enumerate(c['tools'])]}
    rel=''.join(f'<li><a href="/blog/{p["slug"]}.html">{E(p["title"])}</a></li>' for p in pbycat.get(c['id'],[]))
    faq_html='<section class="faq" aria-labelledby="faq-h"><h2 id="faq-h">FAQ</h2>'+''.join(
      f'<details class="faq-item"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq_pairs)+'</section>'
    _CAT_DIR={'ai-apis':('AI APIs & models','/directory/ai-apis-models.html'),'app-builders':('App builders','/directory/app-builders.html'),'coding-agents':('Coding agents','/directory/coding-agents.html'),'hosting':('Hosting & deployment','/directory/hosting.html'),'databases':('Databases & backend','/directory/databases-backend.html'),'voice':('Audio & voice','/directory/audio-voice.html'),'video':('Video','/directory/video.html')}
    _cd=_CAT_DIR.get(c['id'])
    _dirp=(f'<p class="sub">This is a ranked shortlist. See also the matching department in the <a href="/directory/">AI tool directory</a>: <a href="{_cd[1]}">{E(_cd[0])}</a>.</p>' if _cd else '<p class="sub">This is a ranked shortlist. See also every listing in the <a href="/directory/">AI tool directory</a>, grouped by department.</p>')
    body=(f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › {E(c["name"])}</nav><h1>{E(c["name"])}</h1><p class="sub">{E(c["q"])} Updated {UPD}.</p>'+_dirp+((lambda _u:f'<figure class="cat-hero">'+__import__('photos').picture(_u['key'],(_u['alt'][:1].upper()+_u['alt'][1:]) if _u['alt'] else c['name'],eager=True,sizes='(max-width:1100px) 100vw, 1100px')+f'<figcaption class="sub">{__import__("photos").credit_html(_u["key"])}</figcaption></figure>' if _u else '')(__import__('photos').us('cat:'+c['id'])))
      +share(path,title)+'<div data-promo="category-top" data-cat="'+c['id']+'"></div><h2>Ranked picks: top '+str(len(c['tools']))+' '+E(c['name'])+'</h2><div class="grid">'+''.join(tcard(t,i+1) for i,t in enumerate(c['tools']))+'</div>'
      +faq_html+(f'<h2>Guides</h2><ul>{rel}</ul>' if rel else '')+'<h2>Other categories</h2><p>'+' · '.join(f'<a href="/category/{x["id"]}.html">{E(x["name"])}</a>' for x in cats if x is not c)+'</p><aside data-promo="sidebar-card"></aside>')
    page(path,title,desc,body,extra=ld(faq)+ld(il)+ld(bcld([('Home','/'),(c['name'],None)])))
# tool pages
exec(open(os.path.join(ROOT,'tool_rich.py')).read())
for s,v in tools.items():
    t=v['t']; path=f'/tools/{s}.html'; urls.append(path)
    rk=' · '.join(f'#{r} in <a href="/category/{c["id"]}.html">{E(c["name"])}</a>' for c,r in v['ranks'])
    alts=[x for c,_ in v['ranks'] for x in c['tools'] if x['name']!=t['name']][:5]
    rel=[p for c,_ in v['ranks'] for p in pbycat.get(c['id'],[])][:4]
    dom=t['url'].split('/')[2]
    # WebPage+Thing (not SoftwareApplication): Google app rich results require review/aggregateRating, which we never invent.
    sw={"@context":"https://schema.org","@type":"WebPage","name":t['name'],"url":BASE+path,"description":t['verdict'],
        "mainEntity":{"@type":"Thing","name":t['name'],"url":t['url'],"description":t['verdict']}}
    body=rich_tool(s,v,rk,alts,rel)+f'<p class="alt-link"><a href="/alternatives/{s}.html">See all {E(t["name"])} alternatives compared →</a></p>'+COMMUNITY(s,t['name'])
    _n=t['name']; _d=f'{_n} review: {t["verdict"]} Ranked {", ".join(f"#{r} in {c["name"]}" for c,r in v["ranks"])}.'
    if len(_d)<140: _d+=f' Pricing notes, free plan, pros and cons, and the best {_n} alternatives.'
    page(path,fit(f'{_n} Review: Pricing, Features & Alternatives · {SITE}',f'{_n} Review: Pricing, Features & Alternatives',f'{_n} Review, Pricing & Alternatives',f'{_n} Review'),clip(_d),body,extra=ld(sw)+ld(bcld([('Home','/'),(v['ranks'][0][0]['name'],f'/category/{v["ranks"][0][0]["id"]}.html'),(_n,None)])))

# deals (only real, cited offers; codes only when Suraj adds them to affiliates.json)
AFF=json.load(open('affiliates.json'))['tools']
def offer_html(s,a):
    import photos as PH
    o=PH.offer(a)  # skips inactive and already-expired (expires_at) offers at build time
    if o and o['code']:
        return PH.dealbox(s,a['name'],a)
    if a.get('status')=='active' and a.get('discount_code') and False:
        return (f'<div class="card"><h3>{E(a["name"])}</h3><p>{E(a.get("discount_text",""))}</p><p><code>{E(a["discount_code"])}</code> <button data-code="{E(a["discount_code"])}" data-code-id="{s}">Copy code</button></p>'
          +(f'<p class="sub">Valid {E(a.get("start",""))} to {E(a.get("end",""))}</p>' if a.get('end') else '')+f'<a href="/go/{s}" data-tool="{s}" target="_blank" rel="sponsored nofollow noopener">Use on {E(a["name"])} ↗</a></div>')
    return ''
VERIFIED=[('n8n','n8n Cloud 14-day free trial','n8n states its Cloud plans come with a 14-day free trial.','https://n8n.io/affiliates/')]
codes=''.join(offer_html(s,a) for s,a in AFF.items())
db=('<h1>AI tool deals &amp; discount codes</h1><p class="sub">We only list offers we can verify on a public page, with the source linked. No invented codes or percentages. Last checked '+UPD+'.</p>'
  +'<h2>Verified public offers</h2><div class="grid">'+''.join(f'<div class="card"><h3><a href="/tools/{s}.html">{E(n)}</a></h3><p>{E(t)}</p><p class="sub">Source: <a href="{E(u)}" rel="noopener nofollow" target="_blank">{E(u.split("/")[2])}</a></p><a href="/go/{s}" data-tool="{s}" target="_blank" rel="sponsored nofollow noopener">Visit ↗</a></div>' for s,n,t,u in VERIFIED)+'</div>'
  +'<h2>Exclusive codes</h2>'+(f'<div class="grid">{codes}</div>' if codes else '<p class="card">No exclusive codes yet. When we get a real code from a tool\'s partner program it will appear here with its terms. Makers: <a href="/featured.html">get in touch</a>.</p>')
  +'<h2>Pricing, free trial &amp; alternatives by tool</h2><ul>'+''.join(f'<li><a href="/deals/{s}.html">{E(a["name"])} discount code, pricing &amp; free trial</a></li>' for s,a in AFF.items() if s in tools)+'</ul>')
page('/deals/',f'AI Tool Deals, Discount Codes & Free Trials · {SITE}','Verified AI tool deals, free trials and pricing notes for coding agents, app builders, video and voice tools. Only real offers with sources, never fake codes.',db,extra=ld(bcld([('Home','/'),('Deals',None)]))); urls.append('/deals/')
for s,a in AFF.items():
    if s not in tools: continue
    t=tools[s]['t']; v=tools[s]; path=f'/deals/{s}.html'; urls.append(path)
    alts=[x for c,_ in v['ranks'] for x in c['tools'] if x['name']!=t['name']][:5]
    ver=[x for x in VERIFIED if x[0]==s]; code=offer_html(s,a)
    dtxt=(f'Yes: {a["discount_text"]} (code shown below).' if code else f'We have not verified any public {t["name"]} discount code. Codes found on coupon sites are often fake or expired; we only list codes we can confirm.')
    faq=[(f'Is there a {t["name"]} discount code?',dtxt),
         (f'How much does {t["name"]} cost?',f'Our note: {t["price"]}. Prices change, so check the official {t["name"]} pricing page before buying.'),
         (f'Does {t["name"]} have a free trial or free tier?',(ver[0][2] if ver else ('Our listing tags it with a free tier; confirm on the official site.' if ('free-tier' in t.get('tags',[]) or 'free' in t.get('price','').lower()) else 'Check the official pricing page; we only state free tiers we can confirm.'))),
         (f'What are the best {t["name"]} alternatives?',', '.join(x['name'] for x in alts)+'. See the ranked comparison pages for verdicts.' if alts else 'See our category rankings.')]
    fl={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',x)}} for q,x in faq]}
    body=(f'<p class="sub"><a href="/deals/">Deals</a> › {E(t["name"])}</p><h1>{E(t["name"])} discount code, pricing, free trial &amp; alternatives</h1>'+share(path,t["name"]+' deals & pricing · '+SITE)
      +(code or '<div class="card"><p><b>No verified discount code right now.</b> We never publish made-up codes.</p></div>')
      +''.join(f'<div class="card"><h2>{E(n)}</h2><p>{E(x)}</p><p class="sub">Source: <a href="{E(u)}" rel="noopener nofollow" target="_blank">{E(u.split("/")[2])}</a></p></div>' for _,n,x,u in ver)
      +f'<div class="card"><h2>Pricing</h2><p>{E(t["price"])}</p><p>{E(t["verdict"])}</p><p><a href="/go/{s}" data-tool="{s}" target="_blank" rel="sponsored nofollow noopener">Check current {E(t["name"])} pricing ↗</a> · <a href="/tools/{s}.html">Full review</a></p></div>'
      +('<h2>Alternatives</h2><ul>'+''.join(f'<li><a href="/tools/{slug(x["name"])}.html">{E(x["name"])}</a> (<a href="/deals/{slug(x["name"])}.html">deals</a>): {E(x["verdict"])}</li>' for x in alts)+'</ul>' if alts else '')
      +'<h2>FAQ</h2>'+''.join(f'<h3>{E(q)}</h3><p>{E(x)}</p>' for q,x in faq))
    page(path,fit(f'{t["name"]} Discount Code, Pricing & Free Trial · {SITE}',f'{t["name"]} Discount Code, Pricing & Free Trial',f'{t["name"]} Deals, Pricing & Free Trial',f'{t["name"]} Deals'),clip(f'Is there a {t["name"]} discount code? Honest answer (no fake codes), current pricing notes, free trial or free tier info and the best {t["name"]} alternatives.'),body,extra=ld(fl)+ld(bcld([('Home','/'),('Deals','/deals/'),(t['name'],None)])))
# blog
_TZ_=lambda x:x if 'T' in x else x+'T00:00:00+05:30'
_fmtd=lambda x:datetime.date.fromisoformat(x[:10]).strftime('%-d %b %Y')
LOGO_URL=BASE+'/img/logo.png'
ORG={"@type":"Organization","@id":BASE+"/#org","name":SITE,"url":BASE+"/","logo":{"@type":"ImageObject","url":LOGO_URL,"width":512,"height":512}}
AUTHOR={"@type":"Person","name":"Suraj Kumar","url":BASE+"/about.html"}
_PCF0=json.load(open(os.path.join(ROOT,'data','products-config.json')))['products']
PROD_BY_CAT={'coding-agents':['vibe-coding-starter-kit'],'app-builders':['vibe-coding-starter-kit'],'vibe-coding':['vibe-coding-starter-kit','ai-learning-kit'],'hosting':['vibe-coding-starter-kit'],'databases':['vibe-coding-starter-kit'],
 'video':['content-creator-ai-pack'],'voice':['content-creator-ai-pack'],'agent-frameworks':['ai-receptionist-setup','ai-business-toolkit'],'ai-apis':['ai-prompt-library','ai-learning-kit']}
PROD_BY_POST={'best-ai-customer-support-agents':['ai-receptionist-setup','ai-business-toolkit'],'best-ai-chatbots-2026':['ai-prompt-library','ai-learning-kit'],'best-ai-research-tools':['ai-learning-kit','ai-prompt-library'],
 'best-tools-to-run-llms-locally':['ai-learning-kit'],'best-ai-tools-for-streamers-and-gamers':['content-creator-ai-pack'],'ai-tools-for-solo-founders':['ai-business-toolkit','freelancer-ai-proposal-kit'],
 'how-to-build-a-saas-with-ai':['vibe-coding-starter-kit','ai-business-toolkit'],'best-ai-tools-for-beginners-to-build-apps':['vibe-coding-starter-kit','ai-learning-kit'],'how-to-vibe-code-an-app':['vibe-coding-starter-kit']}
def post_products(p): return [k for k in (PROD_BY_POST.get(p['slug']) or PROD_BY_CAT.get(p['category'],[])) if k in _PCF0]
POSTS_BY_PRODUCT={}
for p in posts:
    for k in post_products(p): POSTS_BY_PRODUCT.setdefault(k,[]).append(p)
def _prodbox(p):
    L=post_products(p)
    if not L: return ''
    return ('<aside class="card prod-box" aria-labelledby="pb-'+p['slug']+'"><h2 id="pb-'+p['slug']+'">Our related products</h2><ul>'
      +''.join(f'<li><a href="/products.html#{k}"><b>{E(_PCF0[k]["name"])}</b></a>: {E(_PCF0[k].get("tagline",""))} <span class="sub">(paid, ₹{_PCF0[k]["price"]:,})</span></li>' for k in L)+'</ul></aside>')
def _top_table(md):
    rows=re.findall(r'^### (\d+)\. ([^:\n]+): (.+)$\n+(.*)$',md,re.M)
    if len(rows)<3: return ''
    out=[]
    for n,name,best,para in rows:
        m=re.search(r'\[([^\]]+)\]\((/(?:t|tools)/[a-z0-9-]+\.html)\)',para)
        nm=f'<a href="{m.group(2)}">{E(name)}</a>' if m else E(name)
        out.append(f'<tr><td>{n}</td><td>{nm}</td><td>{E(best[0].upper()+best[1:])}</td></tr>')
    return '<h2 id="at-a-glance">The top picks at a glance</h2><div style="overflow-x:auto"><table class="tbl"><thead><tr><th>#</th><th>Tool</th><th>Best for</th></tr></thead><tbody>'+''.join(out)+'</tbody></table></div>'
def _how(p):
    pricing_date = p.get('updated_at') or p.get('updated') or p['date']
    checked = f' ({_fmtd(pricing_date)})' if pricing_date else ''
    return ('<h2 id="how-we-ranked">How we ranked these tools</h2><p>Rankings are editorial and never sold; sponsored placements are always labelled. '
      'We rank each tool for the specific job named in its heading, using what the tool\'s own website, docs and pricing page state. Pricing notes reflect the official pricing page at the time of writing'+checked+'; prices and plans change, so confirm on the official site before you buy. '
      'Read more about <a href="/about.html">how AIUseFlow ranks tools</a>.</p>')
for p in posts:
    path=f'/blog/{p["slug"]}.html'; urls.append(path)
    md=p['md']; faqs=[]
    first_line, _, rest = md.lstrip().partition('\n')
    if first_line == '# ' + p['title']:
        md = rest.lstrip()
    if '## FAQ' in md:
        for q,a in re.findall(r'### (.+?)\n(.+?)(?=\n###|\Z)',md.split('## FAQ',1)[1],re.S): faqs.append((q.strip(),a.strip()))
    htmlbody=markdown.markdown(md,extensions=['extra','toc']) if markdown else '<p>'+E(md)+'</p>'
    words=len(md.split())
    tt=_top_table(md)
    if tt:
        i=htmlbody.find('<h2'); htmlbody=(htmlbody[:i]+tt+htmlbody[i:]) if i>=0 else htmlbody+tt
        fq=htmlbody.find('<h2 id="faq">'); hw=_how(p)
        htmlbody=(htmlbody[:fq]+hw+htmlbody[fq:]) if fq>=0 else htmlbody+hw
    if p.get('youtube'):
        yv=p['youtube'].strip(); yt=p.get('youtube_title','Video'); ych=p.get('youtube_channel','')
        emb=(f'<figure class="post-video" style="margin:1.5em 0"><div style="position:relative;aspect-ratio:16/9;width:100%;overflow:hidden;border-radius:12px;background:#000">'
             f'<iframe src="https://www.youtube-nocookie.com/embed/{E(yv)}" title="{E(yt)}" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;border:0" '
             f'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
             f'<figcaption class="sub">Video: &ldquo;{E(yt)}&rdquo; by {E(ych)} on YouTube.</figcaption></figure>')
        fq=htmlbody.find('<h2 id="faq">')
        htmlbody=htmlbody[:fq]+emb+htmlbody[fq:] if fq>=0 else htmlbody+emb
    h2s=re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',htmlbody)
    if len(h2s)>=5 or words>1200:
        toc='<nav class="toc card" aria-label="Table of contents"><b>In this guide</b><ol>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in h2s)+'</ol></nav>'
        i=htmlbody.find('<h2'); htmlbody=htmlbody[:i]+toc+htmlbody[i:] if i>=0 else htmlbody
    publication = p.get('published_at') or p['date']
    update = p.get('updated_at') or p.get('updated')
    pub = _TZ_(publication) if publication else ''
    mod = _TZ_(update) if update else pub
    lang = 'hi' if p['slug'].startswith('hi-') else 'en'
    c=next((c for c in cats if c['id']==p['category']),None)
    import photos as PH
    ck=p.get('cover') or PH.BLOG.get(p['slug']) or PH.pick(p['category'],p['slug'])
    img=f'{BASE}/img/photos/{ck}-1600.webp'
    stitle=p.get('seo_title',p['title']); sdesc=p.get('seo_description',p['description'])
    art={"@type":"BlogPosting","@id":BASE+path+"#article","headline":p['title'][:110],"description":sdesc,"image":[img],
         "author":AUTHOR,"publisher":ORG,"mainEntityOfPage":{"@type":"WebPage","@id":BASE+path},"wordCount":words,"inLanguage":lang,
         "articleSection":c['name'] if c else 'Guides'}
    if pub: art['datePublished'] = pub
    if mod: art['dateModified'] = mod
    if p['keyword']: art['keywords'] = p['keyword']
    bc={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Blog","item":BASE+"/blog/"}]
        +([{"@type":"ListItem","position":3,"name":c['name'],"item":BASE+f"/category/{c['id']}.html"}] if c else [])+[{"@type":"ListItem","position":4 if c else 3,"name":p['title']}]}
    extra=ld({"@context":"https://schema.org","@graph":[art,bc]})+(ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub(r'\[(.+?)\]\(.+?\)',r'\1',a)}} for q,a in faqs]}) if faqs else '')
    if pub: extra += f'<meta property="article:published_time" content="{E(pub)}">'
    if mod: extra += f'<meta property="article:modified_time" content="{E(mod)}">'
    extra += '<meta property="article:author" content="Suraj Kumar">'
    same=[x for x in posts if x is not p and x['category']==p['category']]; other=[x for x in posts if x is not p and x['category']!=p['category']]
    more=(same+other)[:5]
    extra+=f'<link rel="preload" as="image" fetchpriority="high" imagesrcset="/img/photos/{ck}-480.webp 480w, /img/photos/{ck}-960.webp 960w, /img/photos/{ck}-1600.webp 1600w" imagesizes="(max-width:900px) 100vw, 900px">'
    hero=f'<figure class="post-hero">'+PH.picture(ck,p.get('cover_alt') or p['title'],eager=True,sizes='(max-width:900px) 100vw, 900px')+f'<figcaption class="sub">{PH.credit_html(ck) if ck in PH.US_BY_KEY else E(p.get("cover_credit") or PH.credit(ck))} · <a href="/credits.html">credits</a></figcaption></figure>'
    byline='<p class="sub byline">By <a href="/about.html">Suraj Kumar</a>'
    if pub: byline += f' · Published <time datetime="{E(pub)}">{_fmtd(pub)}</time>'
    if update: byline += f' · Updated <time datetime="{E(mod)}">{_fmtd(mod)}</time>'
    byline += f' · {max(1,words//220)} min read</p>'
    crumbs=f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/blog/">Blog</a>'+(f' › <a href="/category/{c["id"]}.html">{E(c["name"])}</a>' if c else '')+'</nav>'
    body=(crumbs+'<article class="post">'+hero+f'<h1>{E(p["title"])}</h1>'+byline
      +share(path,p['title'])+htmlbody
      +(f'<p class="pillar">See the full ranking: <a href="/category/{c["id"]}.html">best {E(c["name"])} tools, ranked</a>.</p>' if c else '')
      +'<section class="card author-box"><h2>About the author</h2><p><b>Suraj Kumar</b> builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. <a href="/about.html">How we rank tools</a>.</p></section>'
      +share(path,p['title'])+'</article>'+_prodbox(p)+NL+'<div data-promo="sidebar-card"></div><section class="related"><h2>Related guides</h2><ul>'+''.join(f'<li><a href="/blog/{x["slug"]}.html">{E(x["title"])}</a></li>' for x in more)+'</ul></section>')
    page(path,stitle,sdesc,body,typ='article',extra=extra,bodyattr=' data-page="post"',image=f'/img/photos/{ck}-1600.webp',lang=lang)
urls.append('/blog/')
page('/blog/',f'AI Tools Blog: Guides for Vibe Coders · {SITE}','Practical, honest guides on AI coding agents, app builders, MCP, databases, hosting, AI APIs, agents, video, voice and music tools for builders and creators.',
  '<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Blog</nav><h1>AI tools blog: guides for vibe coders and builders</h1><p class="sub">Practical guides for vibe coders and builders. No invented stats; prices always point to official pages.</p><h2 class="vh">All guides</h2><div class="sc-grid">'
  +''.join(f'<a class="card sc-card blog-card" style="text-decoration:none;color:inherit" href="/blog/{p["slug"]}.html"><div class="ph">'+__import__('photos').picture(p.get('cover') or __import__('photos').BLOG.get(p['slug'],'p-35445090'),p.get('cover_alt',''))+f'<span class="ph-ov"></span></div><div class="sc-body"><span class="tag">{E(next((c["name"] for c in cats if c["id"]==p["category"]),""))}</span><h3>{E(p["title"])}</h3><p class="sub">{E(p["description"])}</p></div></a>' for p in sorted(posts,key=lambda x:x['title']))
  +'</div><div data-feed="/feed.json" data-count="3"></div>',
  extra=ld({"@context":"https://schema.org","@graph":[{"@type":"Blog","name":SITE+" Blog","url":BASE+"/blog/","publisher":ORG},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Blog"}]}]}))
posts_by_new=sorted(posts,key=lambda p:(p['date'],os.path.getmtime(f"content/blog/{p['slug']}.md")),reverse=True)
LATEST='<section class="latest"><h2>Latest from the blog</h2><div class="sc-grid">'+''.join(f'<a class="card sc-card blog-card" style="text-decoration:none;color:inherit" href="/blog/{p["slug"]}.html"><div class="ph">'+__import__('photos').picture(p.get('cover') or __import__('photos').BLOG.get(p['slug'],'p-35445090'))+f'<span class="ph-ov"></span></div><div class="sc-body"><h3 style="margin:.2em 0">{E(p["title"])}</h3><p class="sub l1">{E(p["description"])}</p></div></a>' for p in posts_by_new[:6])+'</div><p><a href="/blog/">All guides →</a></p></section>'
urls.append('/submit.html')
import legal
for k,(lt,ld_,lb) in legal.PAGES.items():
    page(f'/{k}.html',f'{lt} · {SITE}',ld_,f'<article class="post"><h1>{lt}</h1>'+getattr(legal,'NOTES',{}).get(k,legal.NOTE)+lb+'</article>'); urls.append(f'/{k}')
    _f=open(f'{k}.html').read().replace(f'{BASE}/{k}.html',f'{BASE}/{k}'); open(f'{k}.html','w').write(_f)
page('/submit.html',f'Submit an AI Tool for Review · {SITE}','Submit an AI tool to VibeStack Rankings: send the official link, category and pricing page. Every submission is checked by hand; rankings are never sold.',
 '<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Submit a tool</nav><h1>Submit a tool</h1><p class="sub">Know an AI tool vibe coders should know about? Send it in. Every submission is checked by hand (live link, official description, pricing page) before it is listed; rankings are editorial and never sold. Want a paid, clearly labelled placement instead? See <a href="/featured.html">Get featured</a>.</p>'
 '<form id="submit-form" class="card g-form" novalidate><label>Tool name<input name="name" required maxlength="80"></label><label>Official link<input name="url" type="url" required maxlength="300" placeholder="https://"></label>'
 '<label>Category<select name="department" required><option value="">Choose a category</option>'+''.join(f'<option value="{k}">{E(v)}</option>' for k,v in sorted(json.load(open('data/directory.json'))['departments'].items(),key=lambda x:x[1]))+'</select></label>'
 '<label>What is it best for? <span class="sub">(max 200 characters)</span><textarea name="best_for" required maxlength="200" rows="3"></textarea></label><label>Pricing page <span class="sub">(optional)</span><input name="pricing_url" type="url" maxlength="300" placeholder="https://"></label>'
 '<label>Your email <span class="sub">(optional, only to tell you when it is listed)</span><input name="email" type="email" maxlength="254" autocomplete="email"></label><label class="g-check"><input type="checkbox" name="maker" value="1"> I am the maker of this tool</label>'
 '<input name="company" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true"><button type="submit">Submit tool</button><p class="g-msg" role="status"></p></form>'
 '<div class="card"><h2>What happens next</h2><ul><li>We check the link is live and read the official site and pricing page.</li><li>If it fits, it is added to the <a href="/directory/">directory</a> and shows up in <a href="/recently-added.html">Recently added</a>.</li><li>Already listed tools are detected automatically, so you will see a link instead.</li></ul></div>'
 '<h2>Popular guides</h2><ul>'+''.join(f'<li><a href="/blog/{p["slug"]}.html">{E(p["title"])}</a></li>' for p in posts_by_new[:5])+'</ul>'+GJS)
# /about.html (owner About) is built in owner_build.py
# search index
six=[{"y":"category","t":c['name'],"d":c['q'],"u":f"/category/{c['id']}.html","k":' '.join(t['name'] for t in c['tools'])} for c in cats]
six+=[{"y":"tool","t":v['t']['name'],"d":v['t']['verdict'],"u":f"/tools/{s_}.html","k":' '.join(v['t']['tags'])+' '+' '.join(c['name'] for c,_ in v['ranks'])} for s_,v in tools.items()]
six+=[{"y":"guide","t":p['title'],"d":p['description'],"u":f"/blog/{p['slug']}.html","k":p['keyword']} for p in posts_by_new]
six=[dict(x,c=1) if x['y']=='tool' else x for x in six]
_DIRT=json.load(open('data/directory.json'));_seen={x['u'].split('/')[-1][:-5] for x in six if x['y']=='tool'}
six+=[{"y":"tool","t":t['name'],"d":t['description'][:110],"u":f"/t/{t['slug']}.html","k":_DIRT['departments'].get(t['department'],'')} for t in _DIRT['tools'] if t['slug'] not in _seen]
six+=[{"y":"page","t":t_,"d":d_,"u":u_} for t_,d_,u_ in [("Agent Tools","Open-source MCP servers and CLIs with setup code","/agent-tools.html"),("AI tool directory","Browse every AI tool by department","/directory/"),("Compare AI tools","Side-by-side comparisons","/compare.html"),("Products","Our paid AI kits and guides","/products.html"),("Deals","Verified AI tool deals and free trials","/deals/"),("New this week","Notable AI releases","/new.html"),("Blog","All guides","/blog/"),("Submit a tool","Suggest a tool for the rankings","/submit.html"),("Get featured","Sponsored placements","/featured.html"),("About & how we rank","Who we are and how rankings work","/about.html"),("Contact","Contact AIUseFlow","/contact.html"),("FAQ","Frequently asked questions","/faq.html"),("Tutorials","Step-by-step AI tool tutorials","/tutorials/"),("Free AI tools","AI tools with a free plan or open source","/free.html"),("Trending AI tools","What builders are clicking this week","/trending.html"),("Recommendations","Answer 3 questions, get 3 tool picks","/recommend.html"),("My favorites","Tools you saved in this browser","/favorites.html"),("All categories","16 AI tool categories","/categories/"),("हिन्दी (Hindi)","AIUseFlow हिन्दी में","/hi/")]]
json.dump(six,open('search-index.json','w'),ensure_ascii=False,separators=(',',':'))
# trending (editor picks fallback; site.js swaps in real click data when there is enough)
picks=[(c,c['tools'][0]) for c in cats][:6]
import photos as _PH
_AF=json.load(open('affiliates.json'))['tools']
TREND=('<section id="trending" class="trending"><h2>Editor\'s picks this week</h2><p class="sub">Our current #1 pick per use-case, chosen by us (not view counts). This switches to real click-based trends once there is enough data.</p><div class="sc-grid">'
 +''.join(f'<article class="card sc-card">'+_PH.banner(c['id'],slug(t['name']),f'/img/tools/{slug(t["name"])}-logo.webp',t['name'],badge='<span class="rank-badge r1" title="Editorial #1 pick">#1</span>',eager=(_i<2))
   +f'<div class="sc-body"><span class="tag">{E(c["name"])}</span><h3><a href="/tools/{slug(t["name"])}.html">{E(t["name"])}</a></h3><p class="sub l1">{E(t["verdict"])}</p>{_PH.cta(slug(t["name"]),t["name"],_AF.get(slug(t["name"])),"cta-aff sm")}{_PH.voteline(slug(t["name"]))}</div></article>' for _i,(c,t) in enumerate(picks))+'</div></section>')
# admin stats page
page('/admin-stats.html',f'Stats · {SITE}','Promo and tool click stats.','''<h1>Stats</h1><p class="sub">Promo impressions, clicks and CTR, plus outbound tool clicks. Data comes from <code>/api/stats</code> (free Vercel Blob store). Impressions count once per promo per browser session; bots are ignored. Cached for 5 minutes.</p>
<div class="bar"><select id="days"><option value="1">Last 24h</option><option value="7" selected>Last 7 days</option><option value="30">Last 30 days</option></select><button id="rf">Refresh</button><span id="st" class="sub" style="align-self:center"></span></div>
<h2>Promos</h2><div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Promo</th><th>Placement</th><th>Impressions</th><th>Clicks</th><th>CTR</th></tr></thead><tbody id="pt"></tbody></table></div>
<h2>Trending tools (outbound clicks)</h2><div style="overflow-x:auto"><table class="tbl"><thead><tr><th>#</th><th>Tool</th><th>Clicks</th></tr></thead><tbody id="tt"></tbody></table></div>
<h2>Outbound /go/ clicks (affiliate links)</h2><p class="sub">Clicks per /go/&lt;slug&gt; link. Conversions and commissions are only visible in each affiliate network's dashboard (Impact, PartnerStack, Rewardful, etc.).</p><div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Link</th><th>Clicks</th></tr></thead><tbody id="at"></tbody></table></div>
<h2>Discount code copies</h2><div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Tool</th><th>Copies</th></tr></thead><tbody id="ct"></tbody></table></div>
<script>
const H=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
async function load(){const d=document.getElementById('days').value;document.getElementById('st').textContent='Loading…';
 const [s,p]=await Promise.all([fetch('/api/stats?days='+d).then(r=>r.json()),fetch('/promotions.json').then(r=>r.json())]);
 const meta={};(p.promotions||[]).forEach(x=>meta[x.id]=x);
 const ids=[...new Set([...Object.keys(s.promos||{}),...Object.keys(meta)])];
 document.getElementById('pt').innerHTML=ids.map(id=>{const c=(s.promos||{})[id]||{impressions:0,clicks:0},m=meta[id]||{};return [id,m,c]}).sort((a,b)=>b[2].impressions-a[2].impressions).map(([id,m,c])=>`<tr><td>${H(m.tool||id)}${m.example?' <span class=tag>EXAMPLE</span>':''}<div class=sub>${H(id)}</div></td><td>${H(m.placement||'')}</td><td>${c.impressions}</td><td>${c.clicks}</td><td>${c.impressions?(100*c.clicks/c.impressions).toFixed(1)+'%':'–'}</td></tr>`).join('');
 const t=Object.entries(s.tools||{}).sort((a,b)=>b[1]-a[1]);
 const rows=(o,n)=>{const e=Object.entries(o||{}).sort((a,b)=>b[1]-a[1]);return e.length?e.map(([id,c])=>`<tr><td>/go/${H(id)}</td><td>${c}</td></tr>`).join(''):`<tr><td colspan=2 class=sub>${n}</td></tr>`};document.getElementById('at').innerHTML=rows(s.aff,'No /go/ clicks yet.');document.getElementById('ct').innerHTML=rows(s.codes,'No code copies yet.');
 document.getElementById('tt').innerHTML=t.length?t.map(([id,n],i)=>`<tr><td>${i+1}</td><td><a href="/tools/${H(id)}.html">${H(id)}</a></td><td>${n}</td></tr>`).join(''):'<tr><td colspan=3 class=sub>No clicks recorded yet.</td></tr>';
 document.getElementById('st').textContent=s.stored?('Updated '+new Date().toLocaleTimeString()+(s.truncated?' (truncated)':'')):'Storage not configured: counts are not being saved.'}
document.getElementById('rf').onclick=load;document.getElementById('days').onchange=load;load();
</script>''',extra='<meta name="robots" content="noindex,nofollow">')
# minify assets
def minify():
    css=open('style.css').read();css=re.sub(r'/\*.*?\*/','',css,flags=re.S);css=re.sub(r'\s+',' ',css);css=re.sub(r'\s*([{}:;,>])\s*',r'\1',css).replace(';}','}')
    open('style.min.css','w').write(css.strip())
    ters=shutil.which('terser') or ('/tmp/blobt/node_modules/.bin/terser' if os.path.exists('/tmp/blobt/node_modules/.bin/terser') else None)
    for f in ['site','promos','feed','app']:
        if ters and subprocess.run([ters,f+'.js','-c','-m','-o',f+'.min.js']).returncode==0: continue
        shutil.copy(f+'.js',f+'.min.js')
minify()
# inject meta into hand-written top-level pages + prerender homepage list
TOP={'index.html':('/','VibeStack Rankings: AI tools for vibe coders, ranked','Ranked AI tools for vibe coders and builders: coding agents, app builders, databases, hosting, AI APIs, agents, video and voice. Honest verdicts and official links.'),
 'new.html':('/new.html','New AI Tools This Week for Builders · VibeStack Rankings','New AI tools and notable AI releases for builders this week: coding agents, models, app builders and APIs, every item linked to its primary source.'),
 'featured.html':('/featured.html','Get Your AI Tool Featured · VibeStack Rankings','Sponsored placements on VibeStack Rankings for AI tool makers: homepage hero, category top slot, sidebar, new-this-week and sitewide strip. Always labelled.'),
 'thanks.html':('/thanks.html','Thanks for subscribing · VibeStack Rankings','Thanks for subscribing to the weekly stack.'),
 'category.html':('/category.html','Categories · VibeStack Rankings','Ranked AI tool categories for vibe coders.'),
 'admin-promos.html':(None,None,None)}
for f,(path,title,desc) in TOP.items():
    s=open(f).read(); s=re.sub(r'<!--seo-->.*?<!--/seo-->','',s,flags=re.S)
    s=re.sub(r'<header[^>]*>\s*<nav.*?</nav>\s*</header>',NAV,s,count=1,flags=re.S)
    s=re.sub(r'<footer[^>]*>.*?</footer>',FOOT,s,count=1,flags=re.S)
    if path:
        if f=='index.html' and 'home' in SEO: title,desc=SEO['home']
        s=re.sub(r'<meta name="description" content="[^"]*">','',s)
        s=re.sub(r'<title>.*?</title>','<title>'+E(title)+'</title>',s,count=1,flags=re.S)
        h=head(title,desc,path); tags=re.search(r'<link rel="canonical".*?(?=<link rel="stylesheet")',h).group(0)
        noidx='<meta name="robots" content="noindex, follow">' if f in ('thanks.html','category.html') else ''
        s=s.replace('</title>','</title><!--seo--><meta name="description" content="'+E(desc)+'">'+tags+noidx+'<!--/seo-->',1)
        if f=='index.html':
            s=s.replace('</head>','<!--seo-->'+ld({"@context":"https://schema.org","@graph":[ORG,{"@type":"WebSite","@id":BASE+"/#website","name":SITE,"url":BASE+"/","publisher":{"@id":BASE+"/#org"},"inLanguage":"en",
              "potentialAction":{"@type":"SearchAction","target":{"@type":"EntryPoint","urlTemplate":BASE+"/?q={search_term_string}"},"query-input":"required name=search_term_string"}}]})+'<!--/seo--></head>',1)
            pre='<!--seo-->'+''.join(f'<section class="cat"><h2><a href="/category/{c["id"]}.html">{E(c["name"])} →</a></h2><p class="sub">{E(c["q"])}</p><div class="grid">'+''.join(tcard(t,i+1) for i,t in enumerate(c['tools']))+'</div></section>' for c in cats)+'<!--/seo-->'
            s=re.sub(r'<div id="app">.*?</div><div data-feed','<div id="app">'+pre+'</div><div data-feed',s,count=1,flags=re.S)
            s=re.sub(r'<!--latest-->.*?<!--/latest-->','',s,flags=re.S);s=re.sub(r'<!--trend-->.*?<!--/trend-->','',s,flags=re.S)
            s=s.replace('<div class="grid" id="cats"','<!--trend-->'+TREND+'<!--/trend--><div class="grid" id="cats"',1)
            s=s.replace('<div data-feed','<!--latest-->'+LATEST+'<!--/latest--><div data-feed',1)
            urls.insert(0,'/')
        elif f!='category.html': urls.append(path)
    s=s.replace('href="/style.css"','href="/style.min.css"')
    for js in ['app','promos','feed']: s=s.replace(f'src="/{js}.js"',f'src="/{js}.min.js"')
    s=re.sub(r'<!--rt-->.*?<!--/rt-->','',s,flags=re.S)
    s=s.replace('</body>','<!--rt--><script src="/auth.js" defer></script><script src="/site.min.js" defer></script><script src="/features.min.js" defer></script><script src="/owner.js" defer></script>'+VERCEL_JS+'<!--/rt--></body>',1)
    s=re.sub(r'<script>\(function\(\)\{try\{var t=localStorage.getItem\("vs-theme"\).*?</script>','',s,flags=re.S)
    s=s.replace('<head>','<head>'+THEME_JS,1) if '<head>' in s else re.sub(r'(<head[^>]*>)',lambda m:m.group(1)+THEME_JS,s,count=1)
    if 'preconnect' not in s: s=s.replace('<link rel="stylesheet"','<link rel="preconnect" href="https://www.google.com"><link rel="stylesheet"',1)
    if GSCM and 'google-site-verification' not in s: s=s.replace('</head>',GSCM+'</head>',1)
    open(f,'w').write(s)
exec(open(os.path.join(ROOT,'build_features.py')).read())  # compare, embed, features.js
exec(open(os.path.join(ROOT,'products_sync.py')).read())  # catalog -> data/products-config.json (local only)
exec(open(os.path.join(ROOT,'products_build.py')).read())  # /products + homepage teaser
import accounts_build; accounts_build.run(globals())
import payments_build; payments_build.run(globals())  # /checkout.html, /admin-orders.html  # /signup /login /account
import directory_build; directory_build.run(globals())  # /directory/, /t/<slug>, /hosting/
exec(open(os.path.join(ROOT,'agent_tools_build.py')).read())  # /agent-tools.html + homepage teaser
exec(open(os.path.join(ROOT,'growth_build.py')).read())  # /open-source/, /free-apis/, /ai-playground, /alternatives/, /recently-added.html, feed.xml
exec(open(os.path.join(ROOT,'owner_build.py')).read())  # owner About, contact, FAQ, tutorials, free, trending, recommend, favorites, categories, /hi/
today=datetime.date.today().isoformat()
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(INDEXNOW_KEY+'.txt','w').write(INDEXNOW_KEY)
# Preserve GSC HTML verification file at site root (not listed in sitemap urls)
open(GSC_HTML_FILE,'w').write(GSC_HTML_BODY)
open('robots.txt','w').write(f'# {SITE}: crawling allowed. Login/signup/account/checkout stay crawlable so their noindex is seen.\nUser-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /_data/\nDisallow: /go/\nDisallow: /admin-orders.html\nDisallow: /admin-promos.html\nDisallow: /admin-stats.html\nDisallow: /admin-submissions.html\n\nSitemap: {BASE}/sitemap.xml\n')
news=d.get('news',[])
open('llms.txt','w').write(f'# {SITE}\n\n> Opinionated, ranked AI tools for vibe coders and builders, with honest verdicts, pricing notes (always pointing to official pricing) and official links. Sponsored placements are always labelled and never affect rankings.\n\n## Rankings\n'
 +''.join(f'- [{c["name"]}]({BASE}/category/{c["id"]}.html): {c["q"]} Picks: {", ".join(t["name"] for t in c["tools"])}\n' for c in cats)
 +('\n## New this week\n'+''.join(f'- [{n["title"]}]({n["url"]}) ({n["date"]}, via {n["source"]})\n' for n in news) if news else '')
 +'\n## Guides\n'+''.join(f'- [{p["title"]}]({BASE}/blog/{p["slug"]}.html): {p["description"]}\n' for p in posts)
 +'\n## Agent Tools\n'+f'- [Agent Tools]({BASE}/agent-tools.html): open-source MCP servers and CLI tools for AI agents\n'+''.join(f'- [{t["name"]}]({t["url"]}): {t["tagline"]}\n' for t in _ATL)
 +_GROWTH_LLMS+f'\n## Data\n- [tools.json]({BASE}/tools.json): full ranking data\n- [New this week page]({BASE}/new.html)\n')
# cache-bust static assets on every HTML page (?v=<content hash>)
import hashlib
_V={a:hashlib.md5(open(a,'rb').read()).hexdigest()[:10] for a in ['style.min.css','style.css','site.min.js','features.min.js','promos.min.js','feed.min.js','app.min.js','auth.js','growth.js','admin-submissions.js','owner.js'] if os.path.exists(a)}
for _f in glob.glob('**/*.html',recursive=True):
    if _f.startswith(('node_modules','vendor')): continue
    _s=open(_f).read(); _o=_s
    for a,h in _V.items(): _s=re.sub(r'(["\'])/'+re.escape(a)+r'(\?v=[0-9a-f]+)?(["\'])',lambda m,a=a,h=h:m.group(1)+'/'+a+'?v='+h+m.group(3),_s)
    if _s!=_o: open(_f,'w').write(_s)
print('cache-bust',_V.get('style.min.css'))
print(f'built {len(cats)} categories, {len(tools)} tools, {len(posts)} posts, {len(urls)} sitemap urls')
