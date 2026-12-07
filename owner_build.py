# exec'd from build.py (shares its globals: page, E, T, ld, bcld, BASE, SITE, urls, cats, tools, posts_by_new, slug, nav, foot, HI_PATHS, CAT16, TREND, I18N ...)
# Builds: owner /about.html, /contact.html, /faq.html, /tutorials/, /free.html, /trending.html, /recommend.html, /favorites.html, /categories/
# and the Hindi pages under /hi/ (home, about, contact, categories hub, 9 ranked categories, top 20 tool pages) with hreflang on both sides.
import photos as _OPH
_HIC=json.load(open('i18n/hi-content.json'))
_DIR=json.load(open('data/directory.json')); _DT={t['slug']:t for t in _DIR['tools']}
_DEPS=_DIR['departments']; _TD=json.load(open('tool_details.json'))
_CMAP=json.load(open('data/category-map.json'))['categories']
_POP=lambda t:(t['popularity'].get('tranco_rank') if isinstance(t.get('popularity'),dict) else None) or 10**9
OWNER={'name':'Suraj Kumar','title':'Founder & Owner — AIUseFlow','place':'Patna City, Bihar, India','photo':'/img/about/suraj-kumar.webp','w':375,'h':424,'alt':'Suraj Kumar, Founder of AIUseFlow'}
_PERSON={"@type":"Person","@id":BASE+"/about.html#owner","name":OWNER['name'],"jobTitle":"Founder & Owner","image":BASE+OWNER['photo'],"worksFor":{"@id":BASE+"/#org"},
         "address":{"@type":"PostalAddress","addressLocality":"Patna City","addressRegion":"Bihar","addressCountry":"IN"}}
# top 20 curated tools for /hi/tools/ (ranking order: #1 of every category, then #2 ...)
HI_TOOLS=[]
for _r in range(6):
    for _c in cats:
        if _r<len(_c['tools']):
            _s=slug(_c['tools'][_r]['name'])
            if _s not in HI_TOOLS and _s in _HIC['tools']: HI_TOOLS.append(_s)
HI_TOOLS=HI_TOOLS[:20]
for _s in HI_TOOLS: HI_PATHS[f'/tools/{_s}.html']=f'/hi/tools/{_s}.html'
for _c in cats: HI_PATHS[f'/category/{_c["id"]}.html']=f'/hi/category/{_c["id"]}.html'
def _alts(en): return {'en':en,'hi':HI_PATHS[en]}
def _crumb(items):
    return '<nav class="crumbs sub" aria-label="Breadcrumb">'+' › '.join(f'<a href="{u}">{E(n)}</a>' if u else E(n) for n,u in items)+'</nav>'
def _logo(t):
    l=t.get('logo') or ''
    return f'<img class="row-logo" src="{E(l)}" width="28" height="28" alt="" loading="lazy" decoding="async">' if l else ''
def _fav(s,name,lang='en'):
    return f'<button type="button" class="fav-btn" data-fav="{E(s)}" data-fav-name="{E(name)}" aria-pressed="false" aria-label="{E(T(lang,"fav.add"))}: {E(name)}" title="{E(T(lang,"fav.add"))}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.3l-1.2-1.1C6.1 15 3 12.2 3 8.7 3 6 5.1 4 7.7 4c1.6 0 3.1.8 4.3 2 1.2-1.2 2.7-2 4.3-2C18.9 4 21 6 21 8.7c0 3.5-3.1 6.3-7.8 10.5z"/></svg></button>'
def _row(t,extra=''):
    return (f'<li class="trow">{_logo(t)}<div class="trow-b"><a href="/t/{t["slug"]}.html"><b>{E(t["name"])}</b></a>{extra}<span class="sub l1">{E(clip(t["description"],120))}</span></div>{_fav(t["slug"],t["name"])}</li>')

# ---------------------------------------------------------------- About (owner)
_OWNER_CARD=lambda lang:(f'<section class="owner card" aria-label="{"संस्थापक" if lang=="hi" else "Founder"}"><img class="owner-ph" src="{OWNER["photo"]}" width="{OWNER["w"]}" height="{OWNER["h"]}" alt="{E(T(lang,"about.photo_alt") if lang=="hi" else OWNER["alt"])}" decoding="async" fetchpriority="high">'
  f'<div class="owner-b"><h2 class="owner-n">{"सूरज कुमार" if lang=="hi" else OWNER["name"]}</h2><p class="owner-t">{E(T(lang,"about.role") if lang=="hi" else OWNER["title"])}</p>'
  f'<p class="owner-p"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>{E(T(lang,"about.place") if lang=="hi" else OWNER["place"])}</p>'
  f'<p><a class="cta-aff sm" href="{"/hi/contact.html" if lang=="hi" else "/contact.html"}">{"संपर्क करें" if lang=="hi" else "Contact"}</a></p></div></section>')
_ABOUT_LD=lambda path,lang,title,desc:ld({"@context":"https://schema.org","@graph":[dict(_PERSON),{"@type":"AboutPage","@id":BASE+path,"url":BASE+path,"name":title,"description":desc,"inLanguage":lang,"about":{"@id":BASE+"/#org"},"mainEntity":{"@id":BASE+"/about.html#owner"}}]})
_at='About AIUseFlow: Suraj Kumar, Founder & Owner'; _ad='Meet Suraj Kumar, founder and owner of AIUseFlow (Patna City, Bihar, India): why AIUseFlow exists, our mission and vision, and how we rank AI tools.'
page('/about.html',_at,_ad,
 _crumb([('Home','/'),('About',None)])+'<article class="post about"><h1>About AIUseFlow</h1>'+_OWNER_CARD('en')+
 '<p class="lead">Hi, I am Suraj Kumar. I started AIUseFlow so that anyone can find the right AI tool for the job without spending hours on research.</p>'
 '<h2>Our mission</h2><p>Help developers, creators, students and small-business owners choose the right AI tool quickly and with confidence, with clear verdicts, real pricing notes and direct links to official sites.</p>'
 '<h2>Our vision</h2><p>A trustworthy, free guide to AI tools in many Indian languages, so language is never a barrier to learning new technology. We are starting with <a href="/hi/" lang="hi">हिन्दी</a>.</p>'
 '<h2>How we rank</h2><ul><li>Rankings are editorial: we pick the top tools per task (<a href="/category/coding-agents.html">coding agents</a>, <a href="/category/app-builders.html">app builders</a>, databases, hosting, AI APIs, agent frameworks, video and voice) and write a short verdict for each.</li>'
 '<li>Pricing notes always point to the official pricing page. Prices and free tiers change often, so confirm on the official site before you buy.</li>'
 '<li>We do not invent statistics, user counts or discount codes. <a href="/directory/">Directory listings</a> link to official sites that were checked live, and descriptions come from each tool&rsquo;s own website.</li>'
 '<li>Popularity hints in the directory use the public <a href="https://tranco-list.eu/" rel="noopener">Tranco list</a> and GitHub data; we never estimate traffic.</li></ul>'
 '<h2>Affiliate links and sponsored placements</h2><p>Some links are affiliate links, so we may earn a commission at no extra cost to you. Rankings are never sold, and sponsored listings are always labelled. See the <a href="/disclaimer">disclaimer</a> and <a href="/featured.html">sponsored placement options</a>.</p>'
 '<h2>Our own products</h2><p>We also sell a few paid digital products (kits and guides). They are listed on the <a href="/products.html">products page</a> and are clearly marked as our own.</p>'
 '<h2>Get in touch</h2><p>Questions, corrections or partnerships: use the <a href="/contact.html">contact page</a>. Know a tool we should cover? <a href="/submit.html">Submit a tool</a>.</p><p>Want our current top picks on your own blog or docs? Use the free <a href="/embed.html">AI tools embed widget</a>, or browse our <a href="/agent-tools.html">open-source agent tools</a> with setup code.</p></article>',
 typ='profile',extra=_ABOUT_LD('/about.html','en',_at,_ad)+ld(bcld([('Home','/'),('About',None)])),image=OWNER['photo'],alts=_alts('/about.html'))
urls.append('/about.html')

# ---------------------------------------------------------------- Contact
def _contact_form(lang):
    t=lambda k,en:T(lang,k) if lang=='hi' else en
    subj=[('general',t('contact.s_general','General question')),('listing',t('contact.s_listing','Correct a listing')),('ads',t('contact.s_ads','Advertising / sponsorship')),('partner',t('contact.s_partner','Partnership')),('privacy',t('contact.s_privacy','Privacy / data request'))]
    return (f'<form id="contact-form" class="card g-form" novalidate data-msg-ok="{E(t("contact.ok","Thanks! Your message has been received. We will reply soon."))}" data-msg-err="{E(t("contact.err","Could not send your message. Please try again in a little while."))}" data-msg-fill="{E(t("contact.fill","Please add your name, a valid email and a message (at least 10 characters)."))}" data-msg-sending="{E(t("contact.sending","Sending…"))}">'
     f'<label>{E(t("contact.name","Your name"))}<input name="name" required maxlength="80" autocomplete="name"></label>'
     f'<label>{E(t("contact.email","Your email"))}<input name="email" type="email" required maxlength="254" autocomplete="email"></label>'
     f'<label>{E(t("contact.subject","Subject"))}<select name="subject">'+''.join(f'<option value="{k}">{E(v)}</option>' for k,v in subj)+'</select></label>'
     f'<label>{E(t("contact.message","Message"))}<textarea name="message" required minlength="10" maxlength="5000" rows="6"></textarea></label>'
     '<div class="hpot" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div><input type="hidden" name="lang" value="'+lang+'">'
     f'<p class="sub">{t("contact.consent","By sending this form you agree that we store your name and email to reply to your message. See the <a href=\"/privacy\">privacy policy</a>.")}</p>'
     f'<button type="submit">{E(t("contact.send","Send message"))}</button><p class="g-msg" role="status" aria-live="polite"></p></form>')
_ct='Contact AIUseFlow'; _cd='Contact AIUseFlow: questions, listing corrections, advertising or partnerships. Based in Patna City, Bihar, India.'
_CONTACT_LD=lambda path,lang:ld({"@context":"https://schema.org","@type":"ContactPage","url":BASE+path,"inLanguage":lang,"about":{"@id":BASE+"/#org"},"mainEntity":{"@type":"Organization","@id":BASE+"/#org","name":"AIUseFlow","url":BASE+"/","founder":{"@id":BASE+"/about.html#owner"},"address":{"@type":"PostalAddress","addressLocality":"Patna City","addressRegion":"Bihar","addressCountry":"IN"}}})
page('/contact.html',_ct,_cd,
 _crumb([('Home','/'),('Contact',None)])+'<h1>Contact us</h1><p class="sub">Questions, a correction to a listing, advertising or a partnership idea? Send a message below. We usually reply within a few working days.</p>'
 '<div class="contact-grid">'+_contact_form('en')+
 '<aside class="contact-side"><div class="card"><h2>Address</h2><p class="addr">Patna City, Bihar, India</p></div>'
 '<div class="card"><h2>Other ways</h2><ul><li>Suggest a new AI tool: <a href="/submit.html">submit a tool</a></li><li>Sponsored placements: <a href="/featured.html">get featured</a></li><li>Common questions: <a href="/faq.html">FAQ</a></li></ul></div></aside></div>'+GJS,
 extra=_CONTACT_LD('/contact.html','en')+ld(bcld([('Home','/'),('Contact',None)])),alts=_alts('/contact.html'))
urls.append('/contact.html')

# ---------------------------------------------------------------- FAQ
_FAQ=[
 ('What is AIUseFlow?','AIUseFlow is a free directory and ranking of AI tools for builders, creators, students and small teams. Every listing links to the official site, and our top picks come with a short, honest verdict.'),
 ('How do you rank AI tools?','Rankings are editorial: for each task we pick the tools we would recommend and explain why. Pricing notes come from official pricing pages. We never invent statistics, user counts or discount codes. Read more on the <a href="/about.html">About page</a>.'),
 ('Is AIUseFlow free to use?','Yes. Browsing, searching, comparing and saving favorites is free and needs no account.'),
 ('Do you earn money from the links?','Some links are affiliate links, so we may earn a commission at no extra cost to you. We also show clearly labelled sponsored placements and ads. Rankings are never sold. See the <a href="/disclaimer">disclaimer</a>.'),
 ('How often is the data updated?','Directory links are checked regularly and each tool page shows the date its link and pricing were last verified. Prices change often, so always confirm on the official pricing page before you buy.'),
 ('How do I get my tool listed?','Use the <a href="/submit.html">submit a tool</a> form. Every submission is checked by hand (live link, official description, pricing page) before it is listed. Listings are free.'),
 ('Can I pay to be ranked higher?','No. Rankings are editorial. Paid placements exist, but they are always labelled as sponsored and never change the rankings. See <a href="/featured.html">get featured</a>.'),
 ('A listing is wrong or outdated. How do I report it?','Send us the details through the <a href="/contact.html">contact form</a> (choose "Correct a listing"). We fix verified errors quickly.'),
 ('Where are my favorites stored?','Favorites are saved only in your own browser (localStorage). Nothing is sent to us unless you log in and choose to save tools to your account. Clearing your browser data removes them.'),
 ('How does the compare tool work?','Open <a href="/compare.html">Compare</a> and pick up to 3 tools to see pricing, free plans and features side by side.'),
 ('Is AIUseFlow available in Hindi?','Yes, a first set of pages is available in <a href="/hi/" lang="hi">हिन्दी</a> (home, about, contact, categories and the top 20 tool pages). More pages and languages are coming; use the globe button in the header to switch.'),
 ('How do I contact you?','Use the <a href="/contact.html">contact page</a>. AIUseFlow is run from Patna City, Bihar, India.'),
]
_strip=lambda h:re.sub(r'<[^>]+>','',h)
page('/faq.html','AIUseFlow FAQ: Rankings, Listings, Favorites & More','Answers to common questions about AIUseFlow: how we rank AI tools, how to get listed, affiliate links, favorites, comparisons and Hindi pages.',
 _crumb([('Home','/'),('FAQ',None)])+'<h1>Frequently asked questions</h1><p class="sub">Quick answers about how AIUseFlow works. Still stuck? <a href="/contact.html">Contact us</a>.</p>'
 '<section class="faq">'+''.join(f'<details class="faq-item"'+(' open' if i==0 else '')+f'><summary>{E(q)}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(_FAQ))+'</section>',
 extra=ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":_strip(a)}} for q,a in _FAQ]})+ld(bcld([('Home','/'),('FAQ',None)])))
urls.append('/faq.html')

# ---------------------------------------------------------------- Tutorials hub
_TUT_RE=re.compile(r'how-to|tutorial|kaise|kya-hai|checklist|tips|examples|explained|guide|setup|deploy',re.I)
_tut=[p for p in posts_by_new if _TUT_RE.search(p['slug']) or _TUT_RE.search(p.get('title',''))]
_TG=[('Start here','Beginner-friendly walkthroughs: no prior AI tooling needed.',lambda p:p['category'] in ('vibe-coding',) and not re.search(r'kaise|kya-hai',p['slug'])),
     ('Coding agents & editors','Set up and get better results from Claude Code, Cursor and other coding agents.',lambda p:p['category']=='coding-agents'),
     ('Agents, APIs & MCP','Build agents, pick model APIs and connect tools with MCP.',lambda p:p['category'] in ('agent-frameworks','ai-apis')),
     ('Deploy & backend','Ship it: hosting, databases and going live.',lambda p:p['category'] in ('hosting','databases')),
     ('हिन्दी / Hinglish','Guides written for Hindi speakers.',lambda p:bool(re.search(r'kaise|kya-hai',p['slug'])))]
_tu=_OPH.us('page:tutorials')
_tut_hero=(f'<figure class="cat-hero tut-hero">'+_OPH.picture(_tu['key'],(_tu['alt'][:1].upper()+_tu['alt'][1:]) if _tu['alt'] else 'Tutorials',eager=True,sizes='(max-width:1100px) 100vw, 1100px')+f'<figcaption class="sub">{_OPH.credit_html(_tu["key"])}</figcaption></figure>') if _tu else ''
def _tthumb(p):
    k=p.get('cover') or _OPH.BLOG.get(p['slug'])
    return f'<span class="tut-th">{_OPH.picture(k,"",sizes="160px")}</span>' if k else ''
_used=set(); _tb=''
for _n,_d,_f in _TG:
    _ps=[p for p in _tut if p['slug'] not in _used and _f(p)]
    if not _ps: continue
    _used|={p['slug'] for p in _ps}
    _tb+=f'<section class="tut-g"><h2>{E(_n)}</h2><p class="sub">{E(_d)}</p><ol class="tut-list">'+''.join(f'<li class="tut-i">{_tthumb(p)}<span class="tut-tx"><a href="/blog/{p["slug"]}.html"><b>{E(p["title"])}</b></a><span class="sub l1">{E(p["description"])}</span></span></li>' for p in _ps)+'</ol></section>'
_rest=[p for p in _tut if p['slug'] not in _used]
if _rest: _tb+='<section class="tut-g"><h2>More tutorials</h2><ol class="tut-list">'+''.join(f'<li class="tut-i">{_tthumb(p)}<span class="tut-tx"><a href="/blog/{p["slug"]}.html"><b>{E(p["title"])}</b></a><span class="sub l1">{E(p["description"])}</span></span></li>' for p in _rest)+'</ol></section>'
page('/tutorials/','AI Tool Tutorials: Step-by-Step Guides for Builders','Step-by-step AI tool tutorials: vibe code an app, set up Claude Code and Cursor, build an AI agent, use MCP, and deploy your app. Free and beginner-friendly.',
 _crumb([('Home','/'),('Tutorials',None)])+_tut_hero+f'<h1>Tutorials</h1><p class="sub">{len(_tut)} hands-on, step-by-step guides. Every tutorial links to the official tools it uses. Looking for opinions instead? See the <a href="/blog/">blog</a>.</p>'+_tb,
 extra=ld({"@context":"https://schema.org","@type":"ItemList","name":"AIUseFlow tutorials","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+f'/blog/{p["slug"]}.html',"name":p['title']} for i,p in enumerate(_tut)]})+ld(bcld([('Home','/'),('Tutorials',None)])))
urls.append('/tutorials/')

# ---------------------------------------------------------------- Free AI tools
_free=[t for t in _DIR['tools'] if (isinstance(t.get('pricing'),dict) and t['pricing'].get('free_plan')=='yes') or 'Open source' in (t.get('badges') or [])]
_fb=''
for _k,_lab in sorted(_DEPS.items(),key=lambda x:x[1]):
    _ts=sorted([t for t in _free if t['department']==_k],key=_POP)
    if not _ts: continue
    _fb+=f'<section class="free-g" data-dept="{_k}"><h2 id="{_k}">{E(_lab)} <span class="sub">({len(_ts)})</span></h2><ul class="trows">'+''.join(_row(t,' '+''.join(f'<span class="tag">{E(b)}</span>' for b in (t.get('badges') or []) if b in ('Free plan','Open source'))) for t in _ts)+'</ul></section>'
_chips='<div class="chips" role="group" aria-label="Jump to department">'+''.join(f'<a class="chip" href="#{k}">{E(v)}</a>' for k,v in sorted(_DEPS.items(),key=lambda x:x[1]) if any(t['department']==k for t in _free))+'</div>'
page('/free.html',f'Free AI Tools: {len(_free)} Tools with a Free Plan or Open Source','Free AI tools for coding, app building, images, video, voice, writing and more: every tool here has a verified free plan or is open source. Links checked live.',
 _crumb([('Home','/'),('Free AI tools',None)])+f'<h1>Free AI tools</h1><p class="sub">{len(_free)} tools with a free plan (verified on the official pricing page) or an open-source licence. Free plans change, so confirm limits on the official site. Filter further in the <a href="/directory/">directory</a>.</p>'
 '<label class="ffilter">Filter <input type="search" id="free-q" placeholder="Type a tool name…" autocomplete="off"></label>'+_chips+_fb,
 extra=ld(bcld([('Home','/'),('Free AI tools',None)])))
urls.append('/free.html')

# ---------------------------------------------------------------- Trending
page('/trending.html','Trending AI Tools This Week','Trending AI tools this week on AIUseFlow, ranked by real outbound clicks from builders. Falls back to our editor\'s picks until there is enough data.',
 _crumb([('Home','/'),('Trending',None)])+'<h1>Trending AI tools</h1><p class="sub">Ranked by real clicks to official sites over the last 7 days (bots excluded). Until there is enough click data, this page shows our editor\'s picks.</p>'
 '<section id="trend-live" class="trend-live" hidden><h2>Most clicked this week</h2><ol class="trows trend-ol"></ol><p class="sub trend-note"></p></section>'+TREND,
 extra=ld(bcld([('Home','/'),('Trending',None)])))
urls.append('/trending.html')

# ---------------------------------------------------------------- Recommendations (3-question quiz, client-side)
_REC=[{"id":c['id'],"name":c['name'],"q":c['q'],"tools":[{"n":t['name'],"s":slug(t['name']),"v":t['verdict'],"p":t['price'],"g":t.get('tags',[])} for t in c['tools']]} for c in cats]
page('/recommend.html','AI Tool Recommendations: Answer 3 Questions, Get 3 Picks','Not sure which AI tool to use? Answer three quick questions (goal, budget, experience) and get three recommended tools with honest verdicts and official links.',
 _crumb([('Home','/'),('Recommendations',None)])+'<h1>Get a recommendation</h1><p class="sub">Answer three questions and we will suggest three tools from our editorial rankings. Nothing is sent anywhere: it all runs in your browser.</p>'
 '<form id="rec-form" class="card g-form rec-form"><fieldset><legend>1. What do you want to do?</legend><div class="rec-opts">'
 +''.join(f'<label class="rec-o"><input type="radio" name="goal" value="{c["id"]}"'+(' checked' if i==0 else '')+f'><span><b>{E(c["name"])}</b><small>{E(c["q"])}</small></span></label>' for i,c in enumerate(cats))+'</div></fieldset>'
 '<fieldset><legend>2. Budget</legend><div class="rec-opts rec-row"><label class="rec-o"><input type="radio" name="budget" value="free" checked><span><b>Free to start</b></span></label><label class="rec-o"><input type="radio" name="budget" value="paid"><span><b>Paid is fine</b></span></label></div></fieldset>'
 '<fieldset><legend>3. Experience</legend><div class="rec-opts rec-row"><label class="rec-o"><input type="radio" name="skill" value="beginner" checked><span><b>Beginner / no code</b></span></label><label class="rec-o"><input type="radio" name="skill" value="dev"><span><b>Developer</b></span></label></div></fieldset>'
 '<button type="submit">Show my 3 picks</button></form><section id="rec-out" class="rec-out" aria-live="polite"></section>'
 '<script type="application/json" id="rec-data">'+json.dumps(_REC,ensure_ascii=False).replace('</','<\\/')+'</script>',
 extra=ld(bcld([('Home','/'),('Recommendations',None)])))
urls.append('/recommend.html')

# ---------------------------------------------------------------- Favorites (localStorage; personal page -> noindex)
page('/favorites.html','My Favorite AI Tools · AIUseFlow','AI tools you saved with the heart button. Stored only in this browser.',
 _crumb([('Home','/'),('My favorites',None)])+'<h1>My favorites</h1><p class="sub">Tools you saved with the ♥ button. They are stored only in this browser (localStorage): no account needed, nothing is sent to us.</p>'
 '<div id="fav-list" class="fav-list"><p class="sub">Loading…</p></div><p class="fav-actions"><button type="button" class="s" id="fav-clear" hidden>Clear all favorites</button> <a href="/directory/">Browse the directory →</a></p>',
 extra='<meta name="robots" content="noindex, follow">')

# ---------------------------------------------------------------- Categories hub (16)
def _cat_cards(lang):
    out=''
    for c in _CMAP:
        name=T(lang,'cat.'+c['id']); desc=c['hi' if lang=='hi' else 'en']
        if c['dept']:
            ts=sorted([t for t in _DIR['tools'] if t['department']==c['dept'] or t['department'] in c.get('also',[])],key=_POP)
            href=f'/directory/{c["dept"]}.html'; more=('सभी देखें' if lang=='hi' else 'See all')+f' {len(ts)} →'
            out+=(f'<article class="card cat16" id="{c["id"]}"><h2><a href="{href}">{E(name)}</a> <span class="sub">({len(ts)})</span></h2><p class="sub">{E(desc)}</p>'
                  '<p class="cat16-t">'+' · '.join(f'<a href="/t/{t["slug"]}.html">{E(t["name"])}</a>' for t in ts[:5])+f'</p><p><a href="{href}">{E(more)}</a></p></article>')
        else:
            ts=[_DT[s] for s in c['slugs'] if s in _DT]
            out+=(f'<article class="card cat16 cat16-soon" id="{c["id"]}"><h2>{E(name)} <span class="sub">({len(ts)})</span></h2><p class="sub">{E(desc)}</p><p class="sub">{E(T(lang,"cats.soon") if lang=="hi" else "Full category coming soon. Current picks:")}</p>'
                  '<ul class="trows">'+''.join(_row(t) for t in ts)+'</ul></article>')
    return out
page('/categories/','AI Tool Categories: 16 Categories from Coding to Business','Browse AI tools by category: coding agents, app builders, chatbots, models, image, video, voice & audio, writing, research, productivity, marketing, design, automation, presentations, education and business.',
 _crumb([('Home','/'),('Categories',None)])+'<h1>AI tool categories</h1><p class="sub">16 categories covering every tool in the <a href="/directory/">AI tool directory</a>. Want our ranked shortlists instead? See the <a href="#ranked">ranked categories</a>.</p>'
 '<div class="cat16-grid">'+_cat_cards('en')+'</div><h2 id="ranked">Ranked categories</h2><p class="sub">Our editorial top picks with verdicts.</p><div class="chips">'+''.join(f'<a class="chip" href="/category/{c["id"]}.html">{E(c["name"])}</a>' for c in cats)+'</div>',
 extra=ld({"@context":"https://schema.org","@type":"CollectionPage","name":"AI tool categories","url":BASE+"/categories/"})+ld(bcld([('Home','/'),('Categories',None)])),alts=_alts('/categories/'))
urls.append('/categories/')

# ================================================================= Hindi (/hi/)
H=lambda k:T('hi',k)
_hv=lambda s,t:_HIC['verdicts'].get(s) or t['verdict']
_hcat=lambda c:_HIC['categories'].get(c['id'],{'name':c['name'],'q':c['q']})
def _hcard(t,i):
    s=slug(t['name']); u=HI_PATHS.get(f'/tools/{s}.html',f'/tools/{s}.html')
    return (f'<div class="card"><span class="rank">#{i}</span><h3 style="margin:.4em 0"><img src="https://www.google.com/s2/favicons?domain={t["url"].split("/")[2]}&sz=64" width="22" height="22" alt="" loading="lazy" decoding="async" style="vertical-align:-4px;border-radius:5px;margin-right:6px">'
            f'<a href="{u}">{E(t["name"])}</a></h3><p>{E(_hv(s,t))}</p><div class="price" lang="en">{E(t["price"])}</div><p style="margin:.5em 0 0"><a href="/go/{s}" data-tool="{s}" target="_blank" rel="sponsored nofollow noopener">{E(H("ui.visit"))} ↗</a></p></div>')
_NOTE=f'<p class="sub i18n-note">{E(H("ui.review_note"))}</p>'
_HORG=ld({"@context":"https://schema.org","@type":"WebSite","@id":BASE+"/hi/#website","name":"AIUseFlow","url":BASE+"/hi/","inLanguage":"hi","publisher":{"@id":BASE+"/#org"}})
# /hi/ home
page('/hi/',H('home.title'),H('home.desc'),
 f'<section class="hero hi-hero"><h1>{E(H("home.h1"))}</h1><p class="sub">{E(H("home.lead"))}</p><p><a class="cta-aff" href="/directory/">{E(H("home.cta_dir"))}</a> <a class="s cta-ghost" href="/hi/categories/">{E(H("home.cta_cats"))}</a></p></section>'
 +''.join(f'<section class="cat"><h2><a href="/hi/category/{c["id"]}.html">{E(_hcat(c)["name"])} →</a></h2><p class="sub">{E(_hcat(c)["q"])}</p><div class="grid">'+''.join(_hcard(t,i+1) for i,t in enumerate(c['tools']))+'</div></section>' for c in cats)+_NOTE,
 lang='hi',alts=_alts('/'),extra=_HORG)
urls.append('/hi/')
# /hi/about.html
page('/hi/about.html',H('about.title'),H('about.desc'),
 _crumb([(H('ui.home'),'/hi/'),(H('nav.about'),None)])+f'<article class="post about" lang="hi"><h1>{E(H("about.h1"))}</h1>'+_OWNER_CARD('hi')+f'<p class="lead">{E(H("about.intro"))}</p>'
 f'<h2>{E(H("about.mission_h"))}</h2><p>{E(H("about.mission"))}</p><h2>{E(H("about.vision_h"))}</h2><p>{E(H("about.vision"))}</p>'
 f'<h2>{E(H("about.how_h"))}</h2><ul>{H("about.how")}</ul><h2>{E(H("about.contact_h"))}</h2><p>{H("about.contact")}</p></article>'+_NOTE,
 typ='profile',lang='hi',alts=_alts('/about.html'),image=OWNER['photo'],extra=_ABOUT_LD('/hi/about.html','hi',H('about.title'),H('about.desc')))
urls.append('/hi/about.html')
# /hi/contact.html
page('/hi/contact.html',H('contact.title'),H('contact.desc'),
 _crumb([(H('ui.home'),'/hi/'),(H('nav.contact'),None)])+f'<h1>{E(H("contact.h1"))}</h1><p class="sub">{E(H("contact.lead"))}</p><div class="contact-grid">'+_contact_form('hi')+
 f'<aside class="contact-side"><div class="card"><h2>{E(H("contact.addr_h"))}</h2><p class="addr">{E(H("contact.addr"))}</p></div><div class="card"><h2>{E(H("contact.other_h"))}</h2><ul>{H("contact.other")}</ul></div></aside></div>'+GJS,
 lang='hi',alts=_alts('/contact.html'),extra=_CONTACT_LD('/hi/contact.html','hi'))
urls.append('/hi/contact.html')
# /hi/categories/
page('/hi/categories/',H('cats.title'),H('cats.desc'),
 _crumb([(H('ui.home'),'/hi/'),(H('nav.categories'),None)])+f'<h1>{E(H("cats.h1"))}</h1><p class="sub">{E(H("cats.lead"))}</p>'
 f'<h2 id="ranked">{E(H("cats.ranked_h"))}</h2><div class="chips">'+''.join(f'<a class="chip" href="/hi/category/{c["id"]}.html">{E(_hcat(c)["name"])}</a>' for c in cats)+'</div>'
 '<div class="cat16-grid">'+_cat_cards('hi')+'</div>'+_NOTE,
 lang='hi',alts=_alts('/categories/'),extra=ld({"@context":"https://schema.org","@type":"CollectionPage","name":H('cats.h1'),"url":BASE+"/hi/categories/","inLanguage":"hi"}))
urls.append('/hi/categories/')
# /hi/category/<id>.html
for c in cats:
    hc=_hcat(c); path=f'/hi/category/{c["id"]}.html'; top=c['tools'][0]; ts=slug(top['name'])
    fq=[(hc['q'],'हमारी रैंक की गई पसंद: '+', '.join(t['name'] for t in c['tools'])+f'। टॉप पसंद: {top["name"]}। {_hv(ts,top)}'),
        (H('cat.q1').format(name=hc['name']),f'{top["name"]}। {_hv(ts,top)} मौजूदा कीमत के लिए आधिकारिक साइट देखें ({top["price"]})।')]
    page(path,H('cat.page_title').format(name=hc['name'],year=UPD[:4]),f'{hc["q"]} हमारी रैंक की गई पसंद: '+', '.join(t['name'] for t in c['tools'])+'। ईमानदार राय और आधिकारिक लिंक।',
     _crumb([(H('ui.home'),'/hi/'),(H('nav.categories'),'/hi/categories/'),(hc['name'],None)])+f'<h1>{E(hc["name"])}</h1><p class="sub">{E(hc["q"])} {E(H("ui.updated"))}: {UPD}.</p>'
     '<div class="grid">'+''.join(_hcard(t,i+1) for i,t in enumerate(c['tools']))+'</div>'
     f'<section class="faq"><h2>{E(H("cat.faq_h"))}</h2>'+''.join(f'<details class="faq-item"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in fq)+'</section>'
     f'<h2>{E(H("cat.other_h"))}</h2><p>'+' · '.join(f'<a href="/hi/category/{x["id"]}.html">{E(_hcat(x)["name"])}</a>' for x in cats if x is not c)+'</p>'+_NOTE,
     lang='hi',alts=_alts(f'/category/{c["id"]}.html'),
     extra=ld({"@context":"https://schema.org","@type":"FAQPage","inLanguage":"hi","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in fq]})+ld(bcld([(H('ui.home'),'/hi/'),(hc['name'],None)])))
    urls.append(path)
# /hi/tools/<slug>.html (top 20)
for s in HI_TOOLS:
    v=tools[s]; t=v['t']; ht=_HIC['tools'][s]; det=_TD.get(s,{}); path=f'/hi/tools/{s}.html'
    rk=' · '.join(f'#{r} — <a href="/hi/category/{c["id"]}.html">{E(_hcat(c)["name"])}</a>' for c,r in v['ranks'])
    dom=t['url'].split('/')[2]
    logo=f'/img/tools/{s}-logo.webp' if os.path.exists(f'img/tools/{s}-logo.webp') else f'https://www.google.com/s2/favicons?domain={dom}&sz=128'
    alts=[x for c,_ in v['ranks'] for x in c['tools'] if x['name']!=t['name']][:5]
    body=(_crumb([(H('ui.home'),'/hi/'),(_hcat(v['ranks'][0][0])['name'],f'/hi/category/{v["ranks"][0][0]["id"]}.html'),(t['name'],None)])
      +'<section class="tool-hero card">'+_OPH.banner(v['ranks'][0][0]['id'],s,logo,t['name'],eager=True,sizes='(max-width:900px) 100vw, 1100px')
      +f'<div class="tool-hero-body"><h1 style="margin:.1em 0">{E(t["name"])}</h1><p class="sub">{E(H("tool.ranked_in"))}: {rk}</p><p>{E(_hv(s,t))}</p><a class="cta-aff" href="/go/{s}" data-tool="{s}" target="_blank" rel="sponsored nofollow noopener">{E(H("ui.visit"))} ↗</a></div></section>'
      +f'<div class="card"><h2>{E(H("tool.features"))}</h2><ul>'+''.join(f'<li>{E(x)}</li>' for x in ht['features'])+'</ul></div>'
      +f'<div class="card"><h2>{E(H("tool.pricing"))}</h2><p class="price">{E(ht["ps"])}</p><p><b>{E(H("tool.free_plan"))}:</b> {E(ht["fp"])}</p>'
      +(f'<p class="sub">{E(H("tool.checked"))}: {E(det.get("checked",""))} · '+' · '.join(f'<a href="{E(u)}" rel="noopener nofollow" target="_blank">{E(u.split("//")[1].rstrip("/"))}</a>' for u in det.get('source',[]))+'</p>' if det.get('source') else '')+'</div>'
      +f'<div class="grid"><div class="card"><h2>{E(H("tool.pros"))}</h2><ul>'+''.join(f'<li>{E(x)}</li>' for x in ht['pros'])+f'</ul></div><div class="card"><h2>{E(H("tool.cons"))}</h2><ul>'+''.join(f'<li>{E(x)}</li>' for x in ht['cons'])+'</ul></div></div>'
      +(f'<h2>{E(H("tool.alts"))}</h2><ul>'+''.join(f'<li><a href="{HI_PATHS.get("/tools/"+slug(x["name"])+".html","/tools/"+slug(x["name"])+".html")}">{E(x["name"])}</a>: {E(_hv(slug(x["name"]),x))}</li>' for x in alts)+'</ul>' if alts else '')
      +f'<p><a href="/tools/{s}.html" hreflang="en" lang="en">Read in English →</a></p>'+_NOTE)
    sw={"@context":"https://schema.org","@type":"SoftwareApplication","name":t['name'],"url":t['url'],"applicationCategory":"DeveloperApplication","description":_hv(s,t),"inLanguage":"hi"}
    page(path,H('tool.title').format(name=t['name']),clip(f'{t["name"]} रिव्यू: {_hv(s,t)} कीमत, फ्री प्लान, फायदे-कमियां और विकल्प।'),body,lang='hi',alts=_alts(f'/tools/{s}.html'),
         extra=ld(sw)+ld(bcld([(H('ui.home'),'/hi/'),(t['name'],None)])))
    urls.append(path)

# ---------------------------------------------------------------- hreflang on the English counterparts (pages built elsewhere)
def _inject_alts(en,hi):
    f=en.lstrip('/'); f=f+'index.html' if (f=='' or f.endswith('/')) else f
    if not os.path.exists(f): print('hreflang: missing',f); return
    s_=open(f).read(); s_=re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">','',s_)
    tag=alt_links({'en':en,'hi':hi}); s_=s_.replace('</head>',tag+'</head>',1)
    s_=s_.replace('<html lang="en">','<html lang="en" dir="ltr">',1)
    s_=s_.replace('data-lang="hi" href="/hi/"',f'data-lang="hi" href="{hi}"',1)  # globe menu points at the matching Hindi page
    open(f,'w').write(s_)
for _en,_hi in HI_PATHS.items(): _inject_alts(_en,_hi)
print(f'owner pages: about, contact, faq, tutorials ({len(_tut)}), free ({len(_free)}), trending, recommend, favorites, categories; hindi: {4+len(cats)+len(HI_TOOLS)} pages ({len(HI_TOOLS)} tools)')
