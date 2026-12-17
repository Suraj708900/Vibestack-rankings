# Growth pages: /open-source/ (+categories, +alternatives), /free-apis/ (+categories), /ai-playground, /alternatives/<tool>.html,
# /recently-added.html + /feed.xml, data/compare-index.json, data/tool-slugs.json, admin-submissions page.
# exec()'d from build.py after agent_tools_build.py; uses build.py globals. Data only from data/*.json (nothing invented).
import datetime as _dt
_GJS='<script src="/growth.js" defer></script>'
_fmt=lambda x:_dt.date.fromisoformat(x[:10]).strftime('%-d %b %Y')
def _gh_owner(repo): return repo.split('/')[0]
_OSS=json.load(open('data/oss-tools.json')); _OT=_OSS['tools']; _OSSD=_OSS['generated']
for t in _OT: t['slug']=slug(t['repo'].split('/')[1])
_DIR=json.load(open('data/directory.json')); _DT={t['slug']:t for t in _DIR['tools']}; _DN=_DIR['departments']
_OGROUPS=[('local-llm','Local LLM runners',['local-llm'],'Run open models on your own laptop or server.'),
 ('chat-ui','Self-hosted chat UIs',['chat-ui'],'ChatGPT-style chat interfaces you can host yourself and point at any model.'),
 ('coding-agents','Coding agents & app builders',['coding-agents','app-builders'],'Open-source coding agents and prompt-to-app builders.'),
 ('agent-frameworks','Agent frameworks & browser agents',['agent-frameworks','browser-agents'],'Libraries for building AI agents, plus agents that drive a browser.'),
 ('mcp','MCP servers & SDKs',['mcp-servers','mcp-sdks'],'Model Context Protocol servers and SDKs for Claude Code, Cursor and other agents.'),
 ('rag','RAG, document parsing & vector search',['rag-docs','vector-search'],'Turn documents into LLM-ready data and search it.'),
 ('ai-search','AI search engines',['ai-search'],'Self-hosted, Perplexity-style answer engines.'),
 ('image-video','Image & video generation',['image-video'],'Open image and video generation tools you can run locally.'),
 ('speech-audio','Speech & audio',['speech-audio'],'Open speech-to-text and text-to-speech projects.'),
 ('llm-ops','LLM training, gateways & evals',['llm-infra','evals-observability'],'Fine-tuning, model gateways, evaluation and observability.'),
 ('self-hosted','Self-hosted apps & SaaS alternatives',['self-hosting','builder-saas-alt','workspace','workflow-automation'],'Deploy platforms, workspaces and open alternatives to popular SaaS.')]
_CAT2G={c:g[0] for g in _OGROUPS for c in g[2]}
for t in _OT: t['grp']=_CAT2G.get(t['category'],'self-hosted')
_GN={g[0]:g[1] for g in _OGROUPS}
_LIC={'yes':'OSI-approved','open-core':'Open core','no':'Source-available'}
def _ocard(t,h='h3'):
    n=E(t['name']); alt=t.get('open_source_alternative_to') or []
    inst=(f'<div class="oc-code"><pre><code>{E(t["install"])}</code></pre><button type="button" class="g-copy" aria-label="Copy install command for {n}">Copy</button></div>' if t.get('install')
          else f'<p class="sub oc-note">Install: {E(t.get("notes") or "see the README")}</p>')
    hp=t.get('homepage') or ''
    return (f'<article class="oc" id="{t["slug"]}" data-grp="{t["grp"]}" data-lic="{E(t["osi_approved"])}" data-stars="{t["stars"]}" data-commit="{E(t["last_commit"][:10])}" data-name="{E(t["name"].lower())}" data-q="{E((t["name"]+" "+t["description"]+" "+t["category"]+" "+" ".join(alt)).lower())}">'
     f'<div class="oc-top"><img src="https://github.com/{E(_gh_owner(t["repo"]))}.png?size=80" width="40" height="40" alt="{n} logo" loading="lazy" decoding="async"><div><{h}>{n}</{h}><p class="oc-repo">{E(t["repo"])}</p></div></div>'
     f'<div class="oc-meta"><span title="GitHub stars, fetched {_OSSD}">★ {_fs(t["stars"])}</span><span title="{E(t.get("license_note") or "")}">{E(t["license"])}</span><span>{_LIC.get(t["osi_approved"],"")}</span><span title="Last commit on the default branch">Commit {E(t["last_commit"][:10])}</span></div>'
     f'<p>{E(t["description"])}</p>'+(f'<p class="oc-alt">Says it is an open-source alternative to <b>{E(", ".join(alt))}</b> <span class="sub">(from its README)</span></p>' if alt else '')+inst
     +f'<div class="oc-foot"><a class="g-btn pri" href="{E(t["url"])}" target="_blank" rel="noopener">GitHub ↗</a>'+(f'<a class="g-btn" href="{E(hp)}" target="_blank" rel="noopener nofollow">Website ↗</a>' if hp and 'github.com' not in hp else '')+'</div></article>')
_osrc=f'<p class="sub g-src">Stars, licences and last-commit dates come from the GitHub REST API, fetched {_fmt(_OSSD)}. Archived repos, repos with no commit in 12 months and non-open licences are excluded. Install commands are copied from each README.</p>'
_ochips=lambda cur:'<nav class="g-chips" aria-label="Open-source categories"><a href="/open-source/"'+(' class="on"' if cur is None else '')+'>All</a>'+''.join(f'<a href="/open-source/{k}/"'+(' class="on"' if k==cur else '')+f'>{E(n)} ({sum(1 for t in _OT if t["grp"]==k)})</a>' for k,n,_,_ in _OGROUPS)+'</nav>'
# alternatives (editorial grouping per listing-plan.md; README self-descriptions are labelled separately)
_ONAME={t['name']:t for t in _OT}
_OALTS=[('cursor','Cursor','AI code editors',['Aider','Tabby','goose','Qwen Code','twinny'],['zed','continue','cline','opencode'],['Cursor']),
 ('github-copilot','GitHub Copilot','AI code completion',['Tabby','twinny'],['continue'],['GitHub Copilot']),
 ('claude-code','Claude Code','terminal coding agents',['Aider','goose','Qwen Code'],['openhands','opencode','cline'],['Claude Code']),
 ('lovable','Lovable, Bolt.new and v0','prompt-to-app builders',['bolt.diy','Onlook','Open Lovable','Fragments by E2B','LlamaCoder','OpenUI','screenshot-to-code'],['dyad'],['Lovable','Bolt.new','V0','v0','Claude Artifacts','GPT Engineer','Replit Agent']),
 ('chatgpt','ChatGPT','chat apps',['AnythingLLM','NextChat','Chatbox','Cherry Studio','big-AGI','Hugging Face Chat UI'],['open-webui','librechat','jan'],['ChatGPT']),
 ('perplexity','Perplexity','AI answer engines',['Vane (formerly Perplexica)','Scira','Morphic','deep-research'],[],['Perplexity']),
 ('notion','Notion','workspaces and docs',['AppFlowy','AFFiNE','Docmost'],[],['Notion']),
 ('notebooklm','NotebookLM','research notebooks',['SurfSense','Podcastfy','Khoj'],['open-notebook'],['NotebookLM',"NotebookLM's podcast (Audio Overview) feature"]),
 ('vercel','Vercel, Netlify and Heroku','deploy platforms',['Dokploy','CapRover'],['coolify'],['Vercel','Netlify','Heroku'])]
def _oalt_page(k,X,kind,picks,site,names):
    selfd=[t for t in _OT if set(t.get('open_source_alternative_to') or [])&set(names)]
    ours=[_ONAME[n] for n in picks if n in _ONAME and _ONAME[n] not in selfd]
    st=[_DT[s] for s in site if s in _DT]
    path=f'/open-source/alternatives/{k}/'; urls.append(path)
    alln=[t['name'] for t in selfd+ours]+[t['name'] for t in st]
    faq=[(f'What are the best open-source alternatives to {X}?',f'Our picks: {", ".join(alln)}. Each one is open source; check the licence before commercial use.')]
    if selfd: faq.append((f'Which projects say they are a {X} alternative?',', '.join(t['name'] for t in selfd)+' describe themselves as an open-source alternative in their own README or repo description.'))
    faq.append((f'Can I self-host a {X} alternative for free?','The software is free to use under its licence. You still pay for your own hosting and for any model API you connect, unless you run a local model.'))
    fl={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    il={"@context":"https://schema.org","@type":"ItemList","name":f'Open-source alternatives to {X}',"itemListElement":[{"@type":"ListItem","position":i+1,"name":t['name'],"url":t['url']} for i,t in enumerate(selfd+ours)]}
    body=(f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/open-source/">Open source</a> › Alternatives to {E(X)}</nav>'
      f'<h1>Open-source alternatives to {E(X)}</h1><p class="sub">{len(alln)} open-source {E(kind)} you can use instead of {E(X)}. Self-described alternatives are labelled separately from our own picks.</p>'+share(path,f'Open-source alternatives to {X}')
      +(f'<h2>They say they are a {E(X)} alternative</h2><p class="sub">These projects describe themselves as an open-source alternative in their own README or GitHub description.</p><div class="oc-grid">'+''.join(_ocard(t) for t in selfd)+'</div>' if selfd else '')
      +(f'<h2>Our picks</h2><p class="sub">Editorial picks: open-source projects that do a similar job to {E(X)}.</p><div class="oc-grid">'+''.join(_ocard(t) for t in ours)+'</div>' if ours else '')
      +(f'<h2>Also listed on AIUseFlow</h2><div class="g-list">'+''.join(f'<a class="card g-li" href="/t/{t["slug"]}.html"><b>{E(t["name"])}</b><span class="sub">{E(t["description"][:120])}</span></a>' for t in st)+'</div>' if st else '')
      +_osrc+'<section class="faq" aria-labelledby="faq-h"><h2 id="faq-h">FAQ</h2>'+''.join(f'<details class="faq-item"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)+'</section>'
      +'<h2>More open-source alternatives</h2><p>'+' · '.join(f'<a href="/open-source/alternatives/{a[0]}/">{E(a[1])}</a>' for a in _OALTS if a[0]!=k)+'</p>')
    page(path,fit(f'Open-Source {X} Alternatives ({_OSSD[:4]}) · {SITE}',f'Best Open-Source {X} Alternatives ({_OSSD[:4]})',f'Open-Source {X} Alternatives',f'{X} Alternatives (Open Source)'),
         clip(f'{len(alln)} open-source alternatives to {X}: '+', '.join(alln[:5])+'. Real GitHub stars, licences, last-commit dates and install commands.'),body+_GJS,
         extra=ld(fl)+ld(il)+ld(bcld([('Home','/'),('Open source','/open-source/'),(f'Alternatives to {X}',None)])))
    return len(alln)
for _a in _OALTS: _oalt_page(*_a)
# hub
_NOSI=sum(1 for t in _OT if t['osi_approved']=='yes'); _STARSO=sum(t['stars'] for t in _OT)
_ofilters=('<div class="g-filters" data-oss-filter><input type="search" placeholder="Search '+str(len(_OT))+' open-source tools…" aria-label="Search open-source tools" data-f="q">'
  '<select data-f="grp" aria-label="Category"><option value="">All categories</option>'+''.join(f'<option value="{k}">{E(n)}</option>' for k,n,_,_ in _OGROUPS)+'</select>'
  '<select data-f="lic" aria-label="Licence"><option value="">Any licence</option><option value="yes">OSI-approved only</option><option value="open-core">Open core</option></select>'
  '<select data-f="sort" aria-label="Sort"><option value="stars">Most GitHub stars</option><option value="commit">Most recent commit</option><option value="name">A–Z</option></select><span class="sub" data-count></span></div>')
_hub=(f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Open source</nav><section class="g-hero"><span class="at-pill">◆ Open source · GitHub data {_fmt(_OSSD)}</span>'
  f'<h1>Open-source AI tools for builders</h1><p class="sub g-lead">{len(_OT)} open-source AI and builder tools you can self-host, fork or run locally: local LLMs, coding agents, agent frameworks, MCP servers, RAG, speech and more. Each card shows real GitHub stars, licence, last commit and the install command from the README.</p>'
  f'<div class="g-stats"><div class="g-stat"><b>{len(_OT)}</b><span>Open-source tools</span></div><div class="g-stat"><b>{(f"{_STARSO/1e6:.1f}M" if _STARSO>=10**6 else _fs(_STARSO))}</b><span>Combined GitHub stars</span></div><div class="g-stat"><b>{_NOSI}</b><span>OSI-approved licences</span></div><div class="g-stat"><b>{len(_OGROUPS)}</b><span>Categories</span></div></div></section>'
  +_ochips(None)+'<h2>Open-source alternatives to popular tools</h2><div class="g-list">'+''.join(f'<a class="card g-li" href="/open-source/alternatives/{a[0]}/"><b>{E(a[1])} alternatives</b><span class="sub">Open-source {E(a[2])}</span></a>' for a in _OALTS)+'</div>'
  +f'<h2>Browse all {len(_OT)} tools</h2>'+_ofilters+'<div class="oc-grid" data-oss-grid>'+''.join(_ocard(t) for t in sorted(_OT,key=lambda t:-t['stars']))+'</div>'+_osrc
  +'<p>Looking for MCP servers and CLIs with setup code? See <a href="/agent-tools.html">Agent Tools</a>. Free API tiers are on <a href="/free-apis/">Free AI APIs</a>.</p>')
page('/open-source/',f'{len(_OT)} Open-Source AI Tools to Self-Host ({_OSSD[:4]})',f'{len(_OT)} open-source AI tools for builders: local LLMs, coding agents, agent frameworks, MCP servers and RAG, with real GitHub stars, licences and install commands.',
     _hub+_GJS,extra=ld({"@context":"https://schema.org","@type":"ItemList","name":"Open-source AI tools","numberOfItems":len(_OT),"itemListElement":[{"@type":"ListItem","position":i+1,"name":t['name'],"url":t['url']} for i,t in enumerate(sorted(_OT,key=lambda t:-t['stars']))]})+ld(bcld([('Home','/'),('Open source',None)])))
urls.append('/open-source/')
for k,n,cs,intro in _OGROUPS:
    L=sorted([t for t in _OT if t['grp']==k],key=lambda t:-t['stars']); path=f'/open-source/{k}/'; urls.append(path)
    rel=[a for a in _OALTS if any(_ONAME.get(p) in L for p in a[3])]
    body=(f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/open-source/">Open source</a> › {E(n)}</nav><h1>Open-source {E(n[0].lower()+n[1:])}</h1>'
      f'<p class="sub">{E(intro)} {len(L)} projects, sorted by GitHub stars.</p>'+share(path,f'Open-source {n}')+_ochips(k)+f'<h2>{len(L)} open-source {E(n.lower())}</h2><div class="oc-grid">'+''.join(_ocard(t) for t in L)+'</div>'+_osrc
      +('<h2>Related alternatives pages</h2><ul>'+''.join(f'<li><a href="/open-source/alternatives/{a[0]}/">Open-source alternatives to {E(a[1])}</a></li>' for a in rel)+'</ul>' if rel else ''))
    il={"@context":"https://schema.org","@type":"ItemList","name":f'Open-source {n}',"itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Thing","name":t['name'],"url":t['url'],"offers":{"@type":"Offer","price":0,"priceCurrency":"USD"}}} for i,t in enumerate(L)]}
    page(path,fit(f'Open-Source {n} ({_OSSD[:4]}) · {SITE}',f'{len(L)} Open-Source {n} ({_OSSD[:4]})',f'Open-Source {n}',f'Open-Source {n.split(" ")[0]} Tools'),
         clip(f'{len(L)} open-source {n.lower()}: '+', '.join(t['name'] for t in L[:5])+'. GitHub stars, licence, last commit and install command for each.'),body+_GJS,
         extra=ld(il)+ld(bcld([('Home','/'),('Open source','/open-source/'),(n,None)])))
# ---------------- free APIs ----------------
_FA=json.load(open('data/free-apis.json')); _AL=_FA['apis']
for x in _AL: x['slug']=slug(re.sub(r'\(.*?\)','',x['name']))
_AGROUPS=[('llm','Free LLM APIs',['llm'],'Free tiers and trial credits for large language model APIs.'),('embeddings-image','Free embedding & image APIs',['embeddings','image'],'Embeddings, rerankers and image generation or hosting with a free quota.'),
 ('speech','Free speech-to-text & TTS APIs',['speech'],'Transcription and voice APIs with free hours or credits.'),('search','Free web search APIs for AI agents',['search'],'Search APIs you can give an agent, with free monthly searches.'),
 ('scraping','Free web scraping & browser APIs',['scraping'],'Scraping, crawling and headless-browser APIs with free credits.'),('database','Free database, vector & storage APIs',['database','vector-db','storage'],'Databases, vector databases and object storage with free plans.'),
 ('auth','Free auth APIs',['auth'],'User authentication services with a free tier.'),('email','Free email APIs',['email'],'Transactional email APIs with a free sending quota.'),
 ('dev-tools','Free LLM gateway & observability tools',['llm-tooling','observability'],'Gateways, error tracking and product analytics with free plans.')]
_AC2G={c:g[0] for g in _AGROUPS for c in g[2]}
for x in _AL: x['grp']=_AC2G[x['category']]
_achk=lambda x:f'<span class="g-chk" title="Free-tier text read from the official pricing page">Checked on {_fmt(x["verified"])}</span>'
def _acard(x):
    src=' · '.join(f'<a href="{E(u)}" target="_blank" rel="nofollow noopener">{E(u.split("/")[2])}</a>' for u in x['pricing_source'])
    lst=x.get('already_on_site'); lst=lst if lst and lst in _DT else None
    return (f'<article class="ac card" id="{x["slug"]}"><div class="ac-top"><h3>{E(x["name"])}</h3>{_achk(x)}</div><p class="ac-free"><b>Free tier:</b> {E(x["free_tier"])}</p>'
      f'<ul class="kv"><li><b>Auth:</b> {E(x["auth"])}</li><li><b>Serving public users:</b> {E(x["serving_public_users"])}</li>'+(f'<li><b>Note:</b> {E(x["notes"])}</li>' if x.get('notes') else '')+f'<li class="sub"><b>Source:</b> {src}</li></ul>'
      f'<div class="oc-foot"><a class="g-btn pri" href="{E(x["signup_url"])}" target="_blank" rel="nofollow noopener">Get a key ↗</a>'+(f'<a class="g-btn" href="/t/{lst}.html">AIUseFlow listing</a>' if lst else '')+'</div></article>')
_asrc=f'<p class="sub g-src">Each free tier was read from the provider&rsquo;s official pricing or limits page on {_fmt(_FA["generated"])} and is linked as the source. Anything the page does not state is written as unknown. Free tiers change often, so confirm before you build on one.</p>'
_achips=lambda cur:'<nav class="g-chips" aria-label="API categories"><a href="/free-apis/"'+(' class="on"' if cur is None else '')+'>All</a>'+''.join(f'<a href="/free-apis/{k}/"'+(' class="on"' if k==cur else '')+f'>{E((lambda s:s[0].upper()+s[1:])(n.replace("Free ","").replace(" APIs","").replace(" for AI agents","")))} ({sum(1 for x in _AL if x["grp"]==k)})</a>' for k,n,_,_ in _AGROUPS)+'</nav>'
_EXC=_FA.get('excluded_after_check',{})
_ahub=(f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Free APIs</nav><section class="g-hero"><span class="at-pill">◆ Free tiers checked {_fmt(_FA["generated"])}</span><h1>Free AI &amp; developer APIs</h1>'
  f'<p class="sub g-lead">{len(_AL)} AI and developer APIs with a real free tier or trial: LLMs, speech, search, scraping, databases, auth and email. Every limit links to the official pricing page and shows the date we checked it.</p></section>'+_achips(None)
  +'<div class="g-filters" data-api-filter><input type="search" placeholder="Search free APIs…" aria-label="Search free APIs" data-f="q"><span class="sub" data-count></span></div>'
  +''.join(f'<h2 id="{k}"><a href="/free-apis/{k}/">{E(n)} →</a></h2><div style="overflow-x:auto"><table class="tbl g-tbl"><thead><tr><th>API</th><th>Free tier</th><th>Auth</th><th>Checked on</th></tr></thead><tbody>'
     +''.join(f'<tr data-q="{E((x["name"]+" "+x["category"]+" "+x["free_tier"]).lower())}"><td><a href="/free-apis/{k}/#{x["slug"]}"><b>{E(x["name"])}</b></a></td><td>{E(clip(x["free_tier"],170))}</td><td>{E(clip(x["auth"],60))}</td><td class="nw">{_fmt(x["verified"])}</td></tr>' for x in _AL if x['grp']==k)+'</tbody></table></div>' for k,n,_,_ in _AGROUPS)
  +'<h2>Checked and excluded</h2><p class="sub">We looked at these and left them out. Reasons as of '+_fmt(_FA['generated'])+':</p><ul>'+''.join(f'<li><b>{E(k)}:</b> {E(v)}</li>' for k,v in _EXC.items())+'</ul>'+_asrc
  +'<p>Want to try a free model right now? Open the <a href="/ai-playground">AI Playground</a>. Self-hosting instead? See <a href="/open-source/">open-source AI tools</a>.</p>')
page('/free-apis/',f'{len(_AL)} Free AI APIs & Dev APIs ({_FA["generated"][:4]}): Real Limits',f'{len(_AL)} free AI and developer APIs with real free-tier limits from official pricing pages: LLMs, speech, search, scraping, databases, auth and email. Dated sources.',
     _ahub+_GJS,extra=ld({"@context":"https://schema.org","@type":"ItemList","name":"Free AI and developer APIs","numberOfItems":len(_AL),"itemListElement":[{"@type":"ListItem","position":i+1,"name":x['name'],"url":x['signup_url']} for i,x in enumerate(_AL)]})+ld(bcld([('Home','/'),('Free APIs',None)])))
urls.append('/free-apis/')
for k,n,cs,intro in _AGROUPS:
    L=[x for x in _AL if x['grp']==k]; path=f'/free-apis/{k}/'; urls.append(path)
    body=(f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/free-apis/">Free APIs</a> › {E(n)}</nav><h1>{E(n)} ({_FA["generated"][:4]})</h1><p class="sub">{E(intro)} {len(L)} providers, each with the free-tier text from its official pricing page and the date we checked it.</p>'
      +share(path,n)+_achips(k)+f'<h2>{len(L)} {E(n[0].lower()+n[1:])} compared</h2><div class="ac-grid">'+''.join(_acard(x) for x in L)+'</div>'+_asrc
      +('<p>Try a free LLM in your browser on the <a href="/ai-playground">AI Playground</a>, or compare paid prices in our <a href="/blog/ai-api-pricing-guide.html">AI API pricing guide</a>.</p>' if k=='llm' else ''))
    page(path,fit(f'{n} ({_FA["generated"][:4]}): Limits Checked · {SITE}',f'{n} ({_FA["generated"][:4]}): Real Limits',f'{n} ({_FA["generated"][:4]})',n),
         clip(f'{len(L)} {n.lower()} compared: '+', '.join(x['name'] for x in L[:4])+'. Free-tier limits from official pricing pages, with the date checked.'),body,
         extra=ld({"@context":"https://schema.org","@type":"ItemList","name":n,"itemListElement":[{"@type":"ListItem","position":i+1,"name":x['name'],"url":x['signup_url']} for i,x in enumerate(L)]})+ld(bcld([('Home','/'),('Free APIs','/free-apis/'),(n,None)])))
# ---------------- AI playground ----------------
_EMB=json.load(open('data/embeddable.json'))
_PGT=[('chat','Chat'),('agent','Agent demo'),('image','Image'),('speech','Voice'),('ocr','OCR'),('coding','Web builder'),('code','Code snippets')]
def _pgchat(mode):
    ex=(['Which free LLM API has the most generous limits?','What does Groq’s free tier include?','Find open-source alternatives to Cursor','What is 18% of 2499?'] if mode=='agent'
        else ['Explain MCP in two sentences','Write a Supabase row-level security policy for a todos table','Give me 3 names for a vibe-coding app'])
    return (f'<div class="pg-chat" data-mode="{mode}"><div class="pg-soon"><b>Coming soon.</b> The live {"agent" if mode=="agent" else "chat"} demo switches on once our free model key is connected. Meanwhile, try the tools in the other tabs.</div>'
      f'<div class="pg-live" hidden><div class="pg-log" aria-live="polite"></div><div class="pg-ex">'+''.join(f'<button type="button" class="pg-exb">{E(x)}</button>' for x in ex)+'</div>'
      f'<form class="pg-form"><label class="vh" for="pg-in-{mode}">Message</label><textarea id="pg-in-{mode}" name="m" rows="2" maxlength="4000" placeholder="{"Ask the agent…" if mode=="agent" else "Ask anything…"}" required></textarea><button type="submit">Send</button></form>'
      f'<p class="sub pg-fine">Runs on an open model through our server (Groq free tier). Don&rsquo;t enter personal data. Fair-use limits per visitor per hour and per day, plus a daily cap for the whole site.</p></div></div>')
_ZQ='Runs on Hugging Face ZeroGPU: visitors who are not logged in to Hugging Face get about 2 minutes of GPU time per day, so you may see a quota message. Log in to Hugging Face for more.'
def _pgframes(cat):
    L=[t for t in _EMB['iframe_tools'] if t['category']==cat]
    if not L: return ''
    sub=('<div class="pg-sub" role="group" aria-label="Choose a tool">'+''.join(f'<button type="button" data-fr="{cat}-{i}"{" class=on" if i==0 else ""}>{E(t["title"])}</button>' for i,t in enumerate(L))+'</div>') if len(L)>1 else ''
    fr=''
    for i,t in enumerate(L):
        mic=' allow="microphone; clipboard-write"' if cat=='speech' else ' allow="clipboard-write"'
        fr+=(f'<figure class="pg-frame" id="{cat}-{i}"'+('' if i==0 else ' hidden')+f'><div class="pg-fh"><h3>{E(t["title"])}</h3><a class="g-btn" href="{E(t["page_url"])}" target="_blank" rel="noopener nofollow">Open on Hugging Face ↗</a></div>'
          f'<div class="pg-ifw"><iframe data-src="{E(t["embed_url"])}" title="{E(t["title"])}" loading="lazy"{mic} referrerpolicy="no-referrer"></iframe><span class="pg-load sub">Loads when you open this tab…</span></div>'
          f'<figcaption class="sub">{E(t["runtime"])} · Space licence {E(t["space_license"])} · Model {E(t["model_license"])}. {E(t.get("notes",""))}'+(f' {_ZQ}' if str(t.get('hardware','')).startswith('zero') else '')+f' Third-party Space by <a href="{E(t["page_url"])}" target="_blank" rel="noopener nofollow">{E(t["space"].split("/")[0])}</a>, checked running on {_fmt(_EMB["verified_at"][:10])}.</figcaption></figure>')
    return sub+fr
def _pgsnip(x):
    return (f'<article class="card pg-snip"><h3>{E(x["library"])}</h3><p class="sub">Install</p><div class="oc-code"><pre><code>{E(x["install"])}</code></pre><button type="button" class="g-copy" aria-label="Copy install command">Copy</button></div>'
      f'<p class="sub">Quickstart ({E(x["code_lang"])})</p><div class="oc-code"><pre><code>{E(x["code"])}</code></pre><button type="button" class="g-copy" aria-label="Copy code">Copy</button></div>'
      f'<p class="sub"><b>Needs:</b> {E(x["needs"])} · <a href="{E(x["source"])}" target="_blank" rel="noopener nofollow">Source</a></p></article>')
_PANEL={'chat':('Chat with an open model','Ask a coding or product question. Answers come from an open-weight model on Groq&rsquo;s free tier through our own PHP proxy; your key is never needed.',_pgchat('chat')+'<h3 class="pg-h3">Or try Qwen3 on Hugging Face</h3>'+_pgframes('chat').replace('<h3>','<h4>').replace('</h3>','</h4>')),
 'agent':('Agent demo: an AI that calls tools','The agent can call three read-only tools on our server: <b>search_aiuseflow_tools</b> (searches this site), <b>get_free_api_limits</b> (reads our checked free-API data) and <b>calculator</b>. Each tool call is shown as a step, so you can see what an agent framework does under the hood.',_pgchat('agent')),
 'image':('Image tools','Background removal, image generation and upscaling. Hosted on Hugging Face Spaces and embedded here.',_pgframes('image')),
 'speech':('Voice: text-to-speech and speech-to-text','Some of these run fully in your browser (WebGPU), so nothing leaves your device. The first run downloads the model.',_pgframes('speech')),
 'ocr':('OCR: image or PDF to text','Extract text or markdown from images and scanned documents.',_pgframes('ocr')),
 'coding':('Prompt-to-web-page builder','Describe a page and get working HTML. A quick way to feel what vibe coding is like.',_pgframes('coding')),
 'code':('Code snippets: agent SDK quickstarts','These SDKs need Python or Node, so they cannot run on this page. Copy the official quickstart and run it locally.','<div class="pg-snips">'+''.join(_pgsnip(x) for x in _EMB['try_it_snippets'])+'</div>')}
_pg=('<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › AI Playground</nav><section class="g-hero"><span class="at-pill">◆ Free · No sign-up</span><h1>AI Playground: try free AI tools in your browser</h1>'
  '<p class="sub g-lead">Chat with an open model, watch an agent call tools, remove backgrounds, generate images, transcribe speech and run OCR, all on one page. Embedded tools load only when you open their tab.</p></section>'
  '<div class="pg-tabs" role="tablist" aria-label="Playground tools">'+''.join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{"true" if i==0 else "false"}" data-tab="{k}">{E(l)}</button>' for i,(k,l) in enumerate(_PGT))+'</div>'
  +''.join(f'<section class="pg-panel" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}" data-panel="{k}"'+('' if i==0 else ' hidden')+f'><h2>{_PANEL[k][0]}</h2><p class="sub">{_PANEL[k][1]}</p>{_PANEL[k][2]}</section>' for i,(k,_) in enumerate(_PGT))
  +'<section class="card pg-more"><h2>Keep exploring</h2><p><a href="/free-apis/llm/">Free LLM APIs</a> for your own app · <a href="/open-source/">Open-source AI tools</a> to self-host · <a href="/agent-tools.html">Agent Tools</a> with MCP setup code.</p></section>')
page('/ai-playground.html','AI Playground: Free AI Chat, Agent & Image Tools Online','Try free AI tools in your browser: chat with an open model, watch an agent call tools, remove backgrounds, generate images, use voice tools and OCR.',_pg+_GJS,
     extra=ld({"@context":"https://schema.org","@type":"WebApplication","name":"AI Playground","url":BASE+"/ai-playground","applicationCategory":"DeveloperApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":0,"priceCurrency":"USD"}})+ld(bcld([('Home','/'),('AI Playground',None)])))
_f=open('ai-playground.html').read().replace(f'{BASE}/ai-playground.html',f'{BASE}/ai-playground'); open('ai-playground.html','w').write(_f); urls.append('/ai-playground')
# ---------------- alternatives pages for ranked tools ----------------
_OSSALT={'cursor':'cursor','windsurf':'cursor','github-copilot':'github-copilot','claude-code':'claude-code','openai-codex':'claude-code','lovable':'lovable','bolt':'lovable','v0':'lovable','replit':'lovable','vercel':'vercel','netlify':'vercel'}
def _dir_row(s):
    t=_DT.get(s); p=(t or {}).get('pricing'); p=p if isinstance(p,dict) else {}
    tr=((t or {}).get('popularity') or {}).get('tranco_rank') if isinstance((t or {}).get('popularity'),dict) else None
    return t,p,tr
_ALTN={}
for s,v in tools.items():
    t=v['t']; seen={s}; L=[]
    for c,_ in v['ranks']:
        for i,x in enumerate(c['tools']):
            xs=slug(x['name'])
            if xs in seen: continue
            seen.add(xs); L.append(('r',xs,x['name'],f'#{i+1} in {c["name"]}',x['verdict']))
    dt=_DT.get(s); dep=dt['department'] if dt else None
    if dep:
        peers=[x for x in _DIR['tools'] if x['department']==dep and x['slug'] not in seen]
        peers.sort(key=lambda x:((x.get('popularity') or {}).get('tranco_rank') or 10**9 if isinstance(x.get('popularity'),dict) else 10**9, x['name'].lower()))
        for x in peers[:max(0,10-len(L))]: seen.add(x['slug']); L.append(('d',x['slug'],x['name'],_DN[dep],x['description']))
    if not L: continue
    _ALTN[s]=len(L); path=f'/alternatives/{s}.html'; urls.append(path); N=t['name']
    rows=''
    for kind,xs,xn,where,txt in L:
        dd,pp,tr=_dir_row(xs)
        link=f'/tools/{xs}.html' if kind=='r' else f'/t/{xs}.html'
        fp=(f'{E(pp.get("free_plan","unknown"))} <span class="sub">(checked {_fmt(pp["checked"])})</span>' if pp.get('checked') else '<span class="sub">N/A</span>')
        sp=E(pp['starting_price']) if pp.get('starting_price') else '<span class="sub">N/A</span>'
        rows+=(f'<tr><td><a href="{link}"><b>{E(xn)}</b></a><div class="sub">{E(clip(txt,110))}</div></td><td>{E(where)}</td><td>{fp}</td><td>{sp}</td><td>{f"{tr:,}" if tr else "<span class=sub>Not in top 1M</span>" if dd else "<span class=sub>N/A</span>"}</td>'
               f'<td class="nw"><a href="/compare.html?tools={s},{xs}">Compare</a> · <a href="/go/{xs}" data-tool="{xs}" target="_blank" rel="sponsored nofollow noopener">Site ↗</a></td></tr>')
    free=[xn for kind,xs,xn,_,_ in L if (_dir_row(xs)[1].get('free_plan')=='yes')]
    oa=_OSSALT.get(s)
    faq=[(f'What are the best alternatives to {N}?',f'Our list: {", ".join(x[2] for x in L[:6])}. Tools we rank editorially come first, then other tools in the same directory department ordered by public Tranco popularity.'),
         (f'Is there a free alternative to {N}?',(f'These alternatives show a free plan on their official pricing page (as checked): {", ".join(free[:6])}.' if free else f'None of the alternatives listed here had a verified free plan when we read their pricing pages. Check each official site, as free tiers change.'))]
    if oa: faq.append((f'Is there an open-source alternative to {N}?',f'Yes. See our list of open-source alternatives at {BASE}/open-source/alternatives/{oa}/ with GitHub stars, licences and install commands.'))
    fl={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    rk=' · '.join(f'#{r} in <a href="/category/{c["id"]}.html">{E(c["name"])}</a>' for c,r in v['ranks'])
    body=(f'<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/alternatives/">Alternatives</a> › {E(N)}</nav><h1>{E(N)} alternatives</h1>'
      f'<p class="sub">{len(L)} alternatives to {E(N)} ({rk}). Our verdict on {E(N)}: {E(t["verdict"])}</p>'+share(path,f'{N} alternatives')
      +f'<h2>{len(L)} {E(N)} alternatives compared</h2><div style="overflow-x:auto"><table class="tbl g-tbl"><thead><tr><th>Tool</th><th>Rank / department</th><th>Free plan</th><th>Starting price</th><th>Tranco rank</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>'
      +'<p class="sub">Free plan and price are read from each official pricing page on the date shown. Tranco rank is a public top-1M site list, not our traffic. Order: our editorial ranking first, then Tranco.</p>'
      +(f'<section class="card g-callout"><h2>Open-source alternatives to {E(N)}</h2><p>Prefer something you can self-host or fork? <a href="/open-source/alternatives/{oa}/">See open-source {E(N)} alternatives</a> with real GitHub stars and licences.</p></section>' if oa else '')
      +f'<p><a href="/tools/{s}.html">Read our full {E(N)} review</a> · <a href="/compare.html?tools={s},{L[0][1]}">Compare {E(N)} with {E(L[0][2])}</a></p>'
      +'<section class="faq" aria-labelledby="faq-h"><h2 id="faq-h">FAQ</h2>'+''.join(f'<details class="faq-item"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)+'</section>')
    _ail={"@context":"https://schema.org","@type":"ItemList","name":f'{N} alternatives',"numberOfItems":len(L),
          "itemListElement":[{"@type":"ListItem","position":i+1,"name":xn,
            "url":BASE+(f'/tools/{xs}.html' if kind=='r' else f'/t/{xs}.html')} for i,(kind,xs,xn,_,_) in enumerate(L)]}
    page(path,fit(f'{N} Alternatives ({UPD[:4]}): {len(L)} Options Compared · {SITE}',f'{N} Alternatives ({UPD[:4]}): {len(L)} Options Compared',f'{N} Alternatives ({UPD[:4]})',f'{N} Alternatives'),
         clip(f'The best {N} alternatives: '+', '.join(x[2] for x in L[:5])+'. Verified free plans, starting prices and popularity, with links to compare each one.'),body,
         extra=ld(fl)+ld(bcld([('Home','/'),('Alternatives','/alternatives/'),(N,None)]))+ld(_ail))
_altidx=('<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Alternatives</nav><h1>AI tool alternatives</h1><p class="sub">Alternatives for every tool in our rankings, with verified free plans, prices and popularity. Prefer self-hosting? See <a href="/open-source/">open-source alternatives</a>. You can also browse every listing in the <a href="/directory/">AI tool directory</a>, grouped by department.</p>'
  +''.join(f'<h2>{E(c["name"])}</h2><div class="g-list">'+''.join(f'<a class="card g-li" href="/alternatives/{slug(t["name"])}.html"><b>{E(t["name"])} alternatives</b><span class="sub">{_ALTN[slug(t["name"])]} options compared</span></a>' for t in c['tools'] if slug(t['name']) in _ALTN)+'</div>' for c in cats if any(slug(t['name']) in _ALTN for t in c['tools']))
  +'<h2>Open-source alternatives</h2><div class="g-list">'+''.join(f'<a class="card g-li" href="/open-source/alternatives/{a[0]}/"><b>Open-source {E(a[1])} alternatives</b><span class="sub">{E(a[2])}</span></a>' for a in _OALTS)+'</div>')
_altitems=[]
for c in cats:
    for t0 in c['tools']:
        s0=slug(t0['name'])
        if s0 in _ALTN: _altitems.append((f"{t0['name']} alternatives", f'/alternatives/{s0}.html'))
for a in _OALTS:
    _altitems.append((f'Open-source {a[1]} alternatives', f'/open-source/alternatives/{a[0]}/'))
_altil={"@context":"https://schema.org","@type":"ItemList","name":"AI tool alternatives","numberOfItems":len(_altitems),
        "itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"url":BASE+u} for i,(n,u) in enumerate(_altitems)]}
page('/alternatives/',f'AI Tool Alternatives: Compare Free & Paid Options · {SITE}','Find alternatives to popular AI tools like Cursor, Claude Code, Lovable, Supabase and ElevenLabs, with verified free plans, starting prices and compare links.',_altidx,extra=ld(bcld([('Home','/'),('Alternatives',None)]))+ld(_altil))
urls.append('/alternatives/')
# ---------------- recently added (real first-seen dates) + Atom feed ----------------
_FSP='data/first-seen.json'; _FS=json.load(open(_FSP)) if os.path.exists(_FSP) else {}
_TODAY=_dt.date.today().isoformat()
def _git_first(path,keyfn):
    out={}
    try:
        revs=subprocess.run(['git','log','--reverse','--format=%H %ad','--date=short','--',path],capture_output=True,text=True,cwd=ROOT).stdout.split('\n')
        for ln in revs:
            if not ln.strip(): continue
            h,dte=ln.split(' ',1)
            try: blob=json.loads(subprocess.run(['git','show',f'{h}:{path}'],capture_output=True,text=True,cwd=ROOT).stdout)
            except Exception: continue
            for k in keyfn(blob): out.setdefault(k,dte)
    except Exception: pass
    return out
if not _FS:
    _FS.update({'t:'+k:v for k,v in _git_first('data/directory.json',lambda b:[t['slug'] for t in b.get('tools',[])]).items()})
    _FS.update({'r:'+k:v for k,v in _git_first('tools.json',lambda b:[slug(t['name']) for c in b.get('categories',[]) for t in c['tools']]).items()})
for t in _DIR['tools']: _FS.setdefault('t:'+t['slug'],_TODAY)
for s in tools: _FS.setdefault('r:'+s,_TODAY)
for t in _OT: _FS.setdefault('o:'+t['slug'],_OSSD[:10])
for x in _AL: _FS.setdefault('a:'+x['slug'],_FA['generated'][:10])
json.dump(_FS,open(_FSP,'w'),indent=0,sort_keys=True)
_ENT=[]
for p in posts:
    published = p.get('published_at') or p['date']
    if published:
        _ENT.append((published[:10],0,'guide',p['title'],f'/blog/{p["slug"]}.html',p['description'],_TZ_(published)))
for t in _OT: _ENT.append((_FS['o:'+t['slug']],1,'oss',t['name'],f'/open-source/{t["grp"]}/#{t["slug"]}',t['description'],None))
for x in _AL: _ENT.append((_FS['a:'+x['slug']],2,'api',x['name'],f'/free-apis/{x["grp"]}/#{x["slug"]}',clip(x['free_tier'],140),None))
_rk={slug(t['name']) for c in cats for t in c['tools']}
for t in _DIR['tools']:
    if t['slug'] in _rk: continue
    _ENT.append((_FS['t:'+t['slug']],3,'tool',t['name'],f'/t/{t["slug"]}.html',t['description'][:140],None))
for s,v in tools.items(): _ENT.append((_FS['r:'+s],3,'tool',v['t']['name'],f'/tools/{s}.html',v['t']['verdict'],None))
_ENT.sort(key=lambda e:(e[0],-e[1],e[6] or ''),reverse=True)
_TL={'guide':('New guides','/blog/'),'oss':('Open-source tools added','/open-source/'),'api':('Free APIs added','/free-apis/'),'tool':('Tools added to the directory','/directory/')}
_byd={}
for e in _ENT: _byd.setdefault(e[0],{}).setdefault(e[2],[]).append(e)
_rec=('<nav class="crumbs sub" aria-label="Breadcrumb"><a href="/">Home</a> › Recently added</nav><h1>Recently added to AIUseFlow</h1>'
  '<p class="sub">New guides, tools, open-source projects and free APIs, newest first. Dates are the day each item first appeared on the site. Subscribe with the <a href="/feed.xml">Atom feed</a>.</p>'
  '<nav class="g-chips" aria-label="Filter" data-rec-filter><button type="button" class="on" data-k="">All</button>'+''.join(f'<button type="button" data-k="{k}">{E(v[0].split(" ")[0] if k!="oss" else "Open source")}</button>' for k,v in _TL.items())+'</nav>')
for dte in sorted(_byd,reverse=True)[:10]:
    _rec+=f'<section class="rec-day"><h2>{_fmt(dte)}</h2>'
    for k in ('guide','oss','api','tool'):
        L=_byd[dte].get(k,[])
        if not L: continue
        lab,hub=_TL[k]; cap=24
        _one={'guide':'new guide','oss':'open-source tool added','api':'free API added','tool':'tool added to the directory'}
        _rec+=(f'<div class="rec-grp" data-k="{k}"><h3>{len(L)} {E(lab[0].lower()+lab[1:]) if len(L)!=1 else _one[k]}</h3><div class="g-list">'
          +''.join(f'<a class="card g-li" href="{u}"><b>{E(n)}</b><span class="sub">{E(clip(d,110))}</span></a>' for _,_,_,n,u,d,_ in L[:cap])+'</div>'
          +(f'<p><a href="{hub}">See all {len(L)} →</a></p>' if len(L)>cap else '')+'</div>')
    _rec+='</section>'
page('/recently-added.html',f'Recently Added AI Tools, APIs & Guides · {SITE}','The newest AI tools, open-source projects, free APIs and guides added to AIUseFlow, newest first, with the real date each one first appeared. Atom feed.',_rec+_GJS,
     extra=f'<link rel="alternate" type="application/atom+xml" title="{SITE}: recently added" href="{BASE}/feed.xml">'+ld(bcld([('Home','/'),('Recently added',None)])))
urls.append('/recently-added.html')
_X=lambda s:html.escape(str(s),quote=False)
_feed=[]
for e in _ENT[:60]:
    up=e[6] if e[6] and 'T' in e[6] else e[0]+'T00:00:00+05:30'
    _feed.append(f'<entry><title>{_X(e[3])}</title><link href="{BASE}{e[4]}"/><id>{BASE}{e[4]}</id><updated>{up}</updated><category term="{e[2]}"/><summary>{_X(e[5])}</summary></entry>')
open('feed.xml','w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>{_X(SITE)}: recently added</title><link href="{BASE}/feed.xml" rel="self"/><link href="{BASE}/recently-added.html"/><id>{BASE}/feed.xml</id>'
  f'<updated>{(_ENT[0][6] if _ENT[0][6] and "T" in _ENT[0][6] else _ENT[0][0]+"T00:00:00+05:30")}</updated><author><name>Suraj Kumar</name></author>'+''.join(_feed)+'</feed>\n')
# ---------------- compare index (all tools) + valid slugs for votes/reviews ----------------
_CI={}
for t in _DIR['tools']:
    p=t.get('pricing') if isinstance(t.get('pricing'),dict) else {}
    pop=t.get('popularity') if isinstance(t.get('popularity'),dict) else {}
    _CI[t['slug']]={'n':t['name'],'d':_DN.get(t['department'],''),'fp':p.get('free_plan'),'sp':p.get('starting_price'),'ck':p.get('checked'),'tr':pop.get('tranco_rank'),'kf':(t.get('key_features') or [])[:3],'ds':t['description'][:160],'u':f'/t/{t["slug"]}.html'}
for s,v in tools.items():
    r=_CI.setdefault(s,{'n':v['t']['name'],'d':'','fp':None,'sp':None,'ck':None,'tr':None,'kf':[],'ds':''})
    r.update({'u':f'/tools/{s}.html','v':v['t']['verdict'],'pn':v['t']['price'],'rk':' · '.join(f'#{rr} in {c["name"]}' for c,rr in v['ranks'])})
json.dump(_CI,open('data/compare-index.json','w'),separators=(',',':'),ensure_ascii=False)
json.dump(sorted(_CI),open('data/tool-slugs.json','w'),separators=(',',':'))
# ---------------- admin: submissions + reviews moderation ----------------
page('/admin-submissions.html',f'Submissions admin · {SITE}','Tool submissions and review moderation.',
 '<h1>Submissions &amp; reviews</h1><form id="adm-login" class="bar"><input type="password" id="adm-tok" placeholder="Admin token" aria-label="Admin token" autocomplete="off"><button type="submit">Open</button></form><p id="adm-msg" class="sub"></p>'
 '<h2>Tool submissions</h2><div id="adm-subs" style="overflow-x:auto"></div><h2>Latest reviews</h2><div id="adm-revs" style="overflow-x:auto"></div><script src="/admin-submissions.js" defer></script>',extra='<meta name="robots" content="noindex,nofollow">')
# ---------------- search index + llms.txt additions ----------------
_six=json.load(open('search-index.json'))
_six+=[{"y":"oss","t":t['name'],"d":t['description'][:110],"u":f"/open-source/{t['grp']}/#{t['slug']}","k":t['category']+' open source '+' '.join(t.get('open_source_alternative_to') or [])} for t in _OT]
_six+=[{"y":"api","t":x['name'],"d":clip(x['free_tier'],110),"u":f"/free-apis/{x['grp']}/#{x['slug']}","k":x['category']+' free api'} for x in _AL]
_six+=[{"y":"page","t":t_,"d":d_,"u":u_} for t_,d_,u_ in [("Open-source AI tools",f"{len(_OT)} open-source tools with GitHub stars and install commands","/open-source/"),("Free AI APIs",f"{len(_AL)} free API tiers with checked limits","/free-apis/"),
  ("AI Playground","Free AI chat, agent demo, image, voice and OCR tools","/ai-playground"),("Recently added","Newest tools, APIs and guides","/recently-added.html"),("Alternatives","Alternatives to popular AI tools","/alternatives/")]]
_six+=[{"y":"page","t":f"{tools[s]['t']['name']} alternatives","d":f"{n} alternatives compared","u":f"/alternatives/{s}.html"} for s,n in _ALTN.items()]
_six+=[{"y":"page","t":f"Open-source {a[1]} alternatives","d":f"Open-source {a[2]}","u":f"/open-source/alternatives/{a[0]}/"} for a in _OALTS]
json.dump(_six,open('search-index.json','w'),ensure_ascii=False,separators=(',',':'))
_GROWTH_LLMS=(f'\n## Open source\n- [Open-source AI tools]({BASE}/open-source/): {len(_OT)} tools with GitHub stars, licence and install command\n'+''.join(f'- [{n}]({BASE}/open-source/{k}/)\n' for k,n,_,_ in _OGROUPS)
  +''.join(f'- [Open-source {a[1]} alternatives]({BASE}/open-source/alternatives/{a[0]}/)\n' for a in _OALTS)
  +f'\n## Free APIs\n- [Free AI and developer APIs]({BASE}/free-apis/): free-tier limits read from official pricing pages on {_FA["generated"]}\n'+''.join(f'- [{n}]({BASE}/free-apis/{k}/)\n' for k,n,_,_ in _AGROUPS)
  +f'\n## More\n- [AI Playground]({BASE}/ai-playground): free AI chat, agent demo, image, voice and OCR tools\n- [Alternatives]({BASE}/alternatives/)\n- [Recently added]({BASE}/recently-added.html) ([Atom]({BASE}/feed.xml))\n')
print('growth:',len(_OT),'oss',len(_AL),'apis',len(_ALTN),'alt pages',len(_OALTS),'oss alt pages')
