# /products page + homepage teaser for Suraj's own paid offerings (UPI / PayPal checkout via /checkout.html; prices in data/products-config.json).
_PCF=json.load(open(os.path.join(ROOT,'data','products-config.json')))['products']
P_LIST=[(k,v['name'],v.get('cover','c-'+k),v['price'],v['price'],v.get('unit',''),v.get('tagline',''),v.get('description','')) for k,v in _PCF.items()]
_inr=lambda n:'₹'+format(n,',')
_wa=(json.load(open(os.path.join(ROOT,'data','products-config.json'))).get('whatsapp') or '').strip()
_wa=re.sub(r'\D','',_wa)
_PC=json.load(open(os.path.join(ROOT,'data','products-config.json')))['products']
_usd=lambda v:'$'+(f'{v:,.2f}'.rstrip('0').rstrip('.') if v%1 else f'{int(v):,}')
def _price(p):
    c=_PC[p[0]]; u=f' {c["unit"]}' if c.get('unit') else ''
    return f'{_inr(c["price"])}{u} <span class="sub">· {_usd(c["price_usd"])} USD via PayPal</span>'
def _pcard(p,eager=False):
    wa=(f' <a class="btn-ghost p-wa" href="https://wa.me/{_wa}?text={urllib.parse.quote("Hi, I am interested in "+p[1])}" target="_blank" rel="noopener">Ask on WhatsApp</a>' if _wa else '')
    if _PE: art,h3,stats=f'<a href="/product/{p[0]}.html" tabindex="-1" aria-hidden="true">{_pcover(p[0],p[1],eager)}</a>',f'<h3><a href="/product/{p[0]}.html">{E(p[1])}</a></h3>',f'<p class="pe-stats" data-pe-slug="{p[0]}"><span data-k="views"></span><span data-k="likes"></span><span data-k="comments"></span></p>'
    else: art,h3,stats=_PH.picture(p[2],p[1],eager)+'<span class="ph-ov"></span>',f'<h3>{E(p[1])}</h3>',''
    return (f'<article class="card sc-card p-card{" pe" if _PE else ""}" id="{p[0]}"><div class="ph">{art}<span class="rank-badge listed">Paid</span></div>'
      f'<div class="sc-body">{h3}{stats}<p class="p-hi" >{E(p[6])}</p><p class="p-price">{_price(p)}</p><p class="sub">{E(p[7])}</p>'
      f'<p class="sub p-incl">Paid product · guide book included</p>'
      +(('<p class="sub p-rel">Related guides: '+' · '.join(f'<a href="/blog/{x["slug"]}.html">{E(x["title"])}</a>' for x in POSTS_BY_PRODUCT.get(p[0],[])[:3])+'</p>') if POSTS_BY_PRODUCT.get(p[0]) else '')+
      (f'<p class="sub"><a href="/product/{p[0]}.html">Details, comments &amp; reviews →</a></p>' if _PE else '')+
      f'<p class="p-cta p-pay"><a class="cta-aff sm" href="/checkout.html?p={p[0]}&amp;m=upi">Buy now — {_inr(_PC[p[0]]["price"])} · Pay with UPI</a> <a class="btn-ghost p-pp" href="/checkout.html?p={p[0]}&amp;m=paypal">Pay with PayPal — {_usd(_PC[p[0]]["price_usd"])} USD</a>{wa}</p></div></article>')
# Preview build only (make_dist.sh VARIANT=preview sets PRODUCT_ENGAGE=1): own cover art (img/products, product_covers.py), /product/<slug>.html detail
# pages with real views / likes / comments / verified-buyer ratings (api/product.php). Production output is unchanged while the flag is off.
_PE=os.environ.get('PRODUCT_ENGAGE')=='1'
_PAB=os.environ.get('PRODUCT_ASSET_BASE',BASE).rstrip('/')
_PALT=json.load(open(os.path.join(ROOT,'data','product-covers.json'))) if os.path.exists(os.path.join(ROOT,'data','product-covers.json')) else {}
def _pcover(s,name,eager=False,sizes='(max-width:600px) 100vw, 400px'):
    a=_PALT.get(s) or f'{name} cover'
    return (f'<img class="ph-img" src="/img/products/{s}-1200.webp" srcset="/img/products/{s}-600.webp 600w, /img/products/{s}-1200.webp 1200w" sizes="{sizes}" width="1200" height="900" alt="{E(a)}" '
            +('fetchpriority="high"' if eager else 'loading="lazy"')+' decoding="async">')
def _pimg(p): return (_PAB+f'/img/products/{p[0]}-1200.webp') if _PE else BASE+f'/img/photos/{p[2]}-1600.webp'
def _purl(p): return BASE+(f'/product/{p[0]}.html' if _PE else f'/products.html#{p[0]}')
_LD=ld({'@context':'https://schema.org','@graph':[{'@type':'Product','name':p[1],'description':p[7],'image':_pimg(p),'url':_purl(p),'brand':{'@type':'Brand','name':SITE},
  'offers':{'@type':'Offer','priceCurrency':'INR','price':_PC[p[0]]['price'],'availability':'https://schema.org/InStock','url':BASE+f'/checkout.html?p={p[0]}'}} for p in P_LIST]})
_PCSS=('<style>.p-card.pe .ph{aspect-ratio:4/3}.p-card.pe h3 a{color:inherit}.p-card.pe .ph .rank-badge{left:auto;right:10px}.pe-stats{display:flex;gap:4px 12px;flex-wrap:wrap;font-size:.82rem;color:var(--tx2);min-height:1.3em}.pe-stats span:empty{display:none}'
 '.pd{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:28px;align-items:start;margin:10px 0 24px}.pd-cover img{width:100%;height:auto;border-radius:16px;display:block;box-shadow:var(--sh2)}'
 '.pd h1{margin:.1em 0 .2em;font-size:clamp(1.7rem,3.4vw,2.4rem)}.pd ul{padding-left:1.2em;margin:.4em 0}.pd li{margin:.25em 0}.pd .p-cta{margin-top:14px}.pd-crumb{font-size:.85rem;margin:6px 0}'
 '@media(max-width:820px){.pd{grid-template-columns:1fr}}html[data-theme=light] .pd .p-hi,html[data-theme=light] .p-card.pe .p-hi{color:#5b3fd6}'
 '.pe-box{padding:20px;margin:20px 0}.pe-box>h2{margin:0 0 .3em}.pe-bar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:6px 0 14px}.pe-like{display:inline-flex;gap:8px;align-items:center;min-height:40px;padding:6px 16px;border-radius:999px;border:1px solid var(--bd2);background:var(--card2);color:var(--tx);font:inherit;cursor:pointer}'
 '.pe-like[aria-pressed=true]{background:color-mix(in srgb,var(--ac) 22%,var(--card2));border-color:var(--ac)}.pe-like svg{width:18px;height:18px}.pe-like[aria-pressed=true] svg{fill:#ff5d8f;stroke:#ff5d8f}'
 '.pe-list{list-style:none;padding:0;margin:14px 0;display:grid;gap:12px}.pe-c{display:grid;grid-template-columns:44px 1fr;gap:12px;padding:12px;border:1px solid var(--bd);border-radius:12px;background:var(--card2)}'
 '.pe-av{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:#fff;font:700 16px/1 system-ui,sans-serif;letter-spacing:.5px;text-shadow:0 1px 2px #0006}'
 '.pe-c b{font-weight:650}.pe-c .pe-meta{font-size:.8rem;color:var(--tx3);display:flex;gap:8px;flex-wrap:wrap;align-items:center}.pe-c p{margin:6px 0 0;white-space:pre-wrap;overflow-wrap:anywhere}.pe-vb{font-size:.72rem;padding:1px 8px;border-radius:999px;background:#16a34a33;color:#4ade80;border:1px solid #16a34a66}'
 '.pe-st{color:#fbbf24;letter-spacing:1px}.pe-del{background:none;border:0;color:var(--tx3);cursor:pointer;font:inherit;font-size:.8rem;text-decoration:underline}'
 '.pe-f{display:grid;gap:10px;grid-template-columns:1fr 1fr}.pe-f label{display:grid;gap:5px;font-size:.88rem}.pe-f .full{grid-column:1/-1}.pe-f input,.pe-f textarea{min-height:42px;padding:8px 12px;border-radius:10px;border:1px solid var(--bd2);background:var(--bg2);color:inherit;font:inherit}.pe-f textarea{min-height:96px;resize:vertical}'
 '.pe-stars{display:flex;gap:4px;align-items:center;flex-wrap:wrap}.pe-stars button{background:none;border:0;font-size:26px;line-height:1;color:var(--tx3);cursor:pointer;padding:2px}.pe-stars button.on{color:#fbbf24}.pe-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}'
 '.pe-buyer[hidden]{display:none}.pe-msg{min-height:1.2em}@media(max-width:600px){.pe-f{grid-template-columns:1fr}}</style>')
_PEJS='<script src="/product-engage.js" defer></script>'


# ---- AI Free / AI Plus tool sections (verified pricing only) ----
import directory_build as _DB
_DD=json.load(open('data/directory.json')); _DN=_DD['departments']; _DT={t['slug']:t for t in _DD['tools']}
_TDET=json.load(open('tool_details.json'))
_CATDEP={'coding-agents':'coding-agents','app-builders':'app-builders','databases':'databases-backend','hosting':'hosting','ai-apis':'ai-apis-models','agent-frameworks':'automation-agents','video':'video','voice':'audio-voice'}
_CUR={}
for _c in cats:
    for _t in _c['tools']:
        _s=slug(_t['name']); _CUR.setdefault(_s,(_t,_c['id']))
def _cur_free(s):
    v=(_TDET.get(s) or {}).get('free_plan','')
    if not v.lower().startswith('yes'): return None if not v.lower().startswith('no') else False
    if re.search(r'credit',v,re.I) and not re.search(r'plan|tier|open source|forever',v,re.I): return None  # trial credits only
    return True
_FREE=[];_PLUS=[];_SKIP=[]
for s in sorted(set(_DT)|set(_CUR)):
    t=_DT.get(s); p=(t or {}).get('pricing'); p=p if isinstance(p,dict) else {}
    cf=_cur_free(s) if s in _CUR else None
    if cf is False and p.get('free_plan')=='yes': _SKIP.append(s); continue  # conflicting sources
    if p.get('free_plan')=='yes' or cf is True: _FREE.append(s)
    elif p.get('starting_price') and cf is not True and not ((_TDET.get(s) or {}).get('free_plan','').lower().startswith('yes')): _PLUS.append(s)
def _tcard(s,hide):
    t=_DT.get(s)
    if t: name,dep,logo,desc,href=t['name'],t['department'],t['logo'],t['description'],f'/t/{s}.html'
    else:
        ct,cid=_CUR[s]; name,dep,logo,desc,href=ct['name'],_CATDEP.get(cid,'ai-apis-models'),f'/img/tools/{s}-logo.webp',ct.get('verdict',''),f'/tools/{s}.html'
    if s in _CUR and t: href=f'/t/{s}.html'
    pr=_DB.price_short(t,E) if t else 'Pricing: N/A'
    if s in _FREE and 'Free plan' not in pr: pr=('Free plan · '+pr) if pr!='Pricing: N/A' else 'Free plan'
    return (f'<article class="card sc-card dcard2 pt-card{" sc-more" if hide else ""}" data-dep="{dep}">'+_PH.banner(dep,s,logo,name)
      +f'<div class="sc-body"><h3><a href="{href}">{E(name)}</a></h3><p class="sub l1">{E(desc[:140])}</p><p class="p-price sm">{pr}</p>{_PH.cta(s,name,_AFFT.get(s),"cta-aff sm")}</div></article>')
def _tsec(id_,title,lead,L):
    deps={}
    for s in L: d=(_DT.get(s) or {}).get('department') or _CATDEP.get(_CUR[s][1],'ai-apis-models'); deps[d]=deps.get(d,0)+1
    chips='<nav class="chips pt-chips" aria-label="Departments"><button class="on" data-dep="">All ('+str(len(L))+')</button>'+''.join(f'<button data-dep="{k}">{E(_DN.get(k,k))} ({n})</button>' for k,n in sorted(deps.items(),key=lambda x:-x[1]))+'</nav>'
    return (f'<section class="pt-sec" id="{id_}"><h2>{title}</h2><p class="sub">{lead}</p>{chips}<div class="sc-grid pt-grid">'+''.join(_tcard(s,i>=24) for i,s in enumerate(L))
      +f'</div><p class="sc-actions"><button class="btn-ghost pt-more">Show more</button></p></section>')
_TOOLSEC=('<section class="pt-wrap"><div class="pt-tabs" role="tablist"><a href="#ai-free" class="on" data-tab="ai-free" role="tab">AI Free <span class="tag">'+str(len(_FREE))+'</span></a><a href="#ai-plus" data-tab="ai-plus" role="tab">AI Plus <span class="tag">'+str(len(_PLUS))+'</span></a></div>'
 '<p class="sub">Third-party AI tools from our directory, grouped by pricing we verified on each tool\'s official pricing page. Tools with unknown pricing are not listed here. Prices change: always check the official site.</p>'
 +_tsec('ai-free','AI Free: tools with a free plan','A free plan was found on the official pricing page (paid upgrades may exist).',_FREE)
 +_tsec('ai-plus','AI Plus: paid AI tools','A paid starting price was found and no free plan was detected on the official pricing page.',_PLUS)+'</section>')
_TJS=r"""<script>(function(){var secs=document.querySelectorAll('.pt-sec');function apply(sec){var d=sec.dataset.dep||'',lim=+(sec.dataset.lim||24),n=0,tot=0;sec.querySelectorAll('.pt-card').forEach(function(c){var ok=!d||c.dataset.dep===d;if(ok)tot++;var show=ok&&n<lim;if(show)n++;c.classList.toggle('sc-more',!show);c.style.display=show?'':'none'});var b=sec.querySelector('.pt-more');b.style.display=tot>n?'':'none';b.textContent='Show more ('+(tot-n)+')'}
secs.forEach(function(sec){sec.querySelectorAll('.pt-chips button').forEach(function(b){b.onclick=function(){sec.querySelectorAll('.pt-chips button').forEach(function(x){x.classList.toggle('on',x===b)});sec.dataset.dep=b.dataset.dep;sec.dataset.lim=24;apply(sec)}});sec.querySelector('.pt-more').onclick=function(){sec.dataset.lim=(+(sec.dataset.lim||24))+24;apply(sec)};apply(sec)});
function tab(){var h=location.hash==='#ai-plus'?'ai-plus':'ai-free';document.querySelectorAll('.pt-tabs a').forEach(function(a){a.classList.toggle('on',a.dataset.tab===h)})}window.addEventListener('hashchange',tab);tab()})();</script>"""

_IL=ld({"@context":"https://schema.org","@type":"ItemList","name":"AIUseFlow Products and Services",
 "itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Product","name":p[1],"description":p[7],"image":_pimg(p),"url":_purl(p),
   "offers":[{"@type":"Offer","price":str(_PC[p[0]]["price"]),"priceCurrency":"INR"},
             {"@type":"Offer","price":str(_PC[p[0]]["price_usd"]),"priceCurrency":"USD"}]}} for i,p in enumerate(P_LIST)]})
page('/products.html',f'AI Kits, Prompt Libraries & Toolkits · {SITE}','AI learning kits, prompt libraries, vibe coding starter kit, business toolkits, live training and AI receptionist setup. Pay by UPI or PayPal.',
 '<section class="p-hero"><h1>AI products for learners and small businesses</h1><p class="p-hi">Practical AI tools and training, in plain English.</p>'
 '<p class="sub">Our own products, built by Suraj Kumar. All products are paid; each includes its guide book. Pay by UPI (India) or PayPal (international), then submit your transaction ID and we email your download link after confirming the payment.</p></section>'
 '<h2>Our paid AI products</h2><div class="sc-grid p-grid">'+''.join(_pcard(p,i<2) for i,p in enumerate(P_LIST))+'</div>'+_TOOLSEC+_TJS+(_PEJS if _PE else ''),extra=_LD+_IL+(_PCSS if _PE else ''))
if _PE:
    _ENG=('<section class="card pe-box" id="pe" data-pe-slug="{s}" data-pe-name="{n}"><h2>Comments &amp; reviews</h2>'
      '<div class="pe-bar"><button class="pe-like" type="button" aria-pressed="false" disabled><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 21s-7.5-4.6-9.5-9.3C1.1 8.3 3.3 5 6.6 5c2 0 3.4 1.1 4.4 2.6 1-1.5 2.4-2.6 4.4-2.6 3.3 0 5.5 3.3 4.1 6.7C19.5 16.4 12 21 12 21z"/></svg><span>Like</span> <span class="pe-n" data-k="likes"></span></button>'
      '<span class="sub" data-k="views"></span><span class="sub" data-k="count"></span><span class="sub" data-k="rating"></span></div>'
      '<p class="sub">Comments are from real visitors and appear right away; the owner may remove spam. Star ratings are only accepted from verified buyers (order ID + checkout email of a paid order). Nothing here is seeded or paid for.</p>'
      '<ol class="pe-list" aria-live="polite"></ol>'
      '<form class="pe-f" novalidate><h3 class="full" style="margin:.2em 0">Leave a comment</h3>'
      '<label>Name<input name="name" maxlength="40" autocomplete="name" required></label>'
      '<div class="full"><span class="sub">Rating (optional, verified buyers only)</span><div class="pe-stars" role="radiogroup" aria-label="Star rating">'
      +''.join(f'<button type="button" role="radio" aria-checked="false" data-v="{i}" aria-label="{i} star{"s" if i>1 else ""}">★</button>' for i in range(1,6))+'<button type="button" class="pe-del pe-clr" hidden>clear</button></div></div>'
      '<label class="pe-buyer" hidden>Order ID<input name="order_id" maxlength="16" placeholder="VS…" autocomplete="off"></label><label class="pe-buyer" hidden>Checkout email<input name="email" type="email" maxlength="254" autocomplete="email"></label>'
      '<label class="full">Comment<textarea name="body" maxlength="1000" required></textarea></label>'
      '<label class="pe-hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>'
      '<p class="full" style="margin:0;display:flex;gap:12px;align-items:center;flex-wrap:wrap"><button class="cta-aff sm" type="submit">Post comment</button><span class="pe-msg sub" role="status"></span></p>'
      '<p class="full sub" style="margin:0">Your name and comment are public. Views and likes are stored with a one-way hash of your IP; your IP itself is kept for up to 24 hours for spam limits. <button type="button" class="pe-del pe-forget">Remove my likes, views and comments on this product</button></p></form></section>')
    for i,p in enumerate(P_LIST):
        s_,n_=p[0],p[1]; c_=_PC[s_]; items=c_.get('items') or []
        wa=(f' <a class="btn-ghost p-wa" href="https://wa.me/{_wa}?text={urllib.parse.quote("Hi, I am interested in "+n_)}" target="_blank" rel="noopener">Ask on WhatsApp</a>' if _wa else '')
        rel=POSTS_BY_PRODUCT.get(s_,[])[:3]
        pld={'@context':'https://schema.org','@type':'Product','name':n_,'description':p[7],'image':[_PAB+f'/img/products/{s_}-1200.webp'],'url':BASE+f'/product/{s_}.html','sku':s_,'brand':{'@type':'Brand','name':SITE},
             'offers':[{'@type':'Offer','priceCurrency':'INR','price':c_['price'],'availability':'https://schema.org/InStock','url':BASE+f'/checkout.html?p={s_}&m=upi'},
                       {'@type':'Offer','priceCurrency':'USD','price':c_['price_usd'],'availability':'https://schema.org/InStock','url':BASE+f'/checkout.html?p={s_}&m=paypal'}]}
        pld_s='<script type="application/ld+json" id="p-ld">'+json.dumps(pld,ensure_ascii=False).replace('</','<\\/')+'</script>'
        bc=ld({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Products','item':BASE+'/products.html'},{'@type':'ListItem','position':2,'name':n_,'item':BASE+f'/product/{s_}.html'}]})
        body=(f'<p class="pd-crumb sub"><a href="/products.html">Products</a> › {E(n_)}</p><article class="pd"><div class="pd-cover">{_pcover(s_,n_,True,"(max-width:820px) 100vw, 560px")}</div><div>'
          f'<span class="tag">Paid · digital download</span><h1>{E(n_)}</h1><p class="p-hi">{E(p[6])}</p><p class="p-price">{_price(p)}</p><p>{E(p[7])}</p>'
          +(('<h2 style="font-size:1.1rem;margin:.8em 0 .2em">What you get</h2><ul>'+''.join(f'<li>{E(x)}</li>' for x in items)+'</ul>') if items else '<p class="sub">Guide book included.</p>')
          +f'<p class="p-cta p-pay"><a class="cta-aff sm" href="/checkout.html?p={s_}&amp;m=upi">Buy now — {_inr(c_["price"])} · Pay with UPI</a> <a class="btn-ghost p-pp" href="/checkout.html?p={s_}&amp;m=paypal">Pay with PayPal — {_usd(c_["price_usd"])} USD</a>{wa}</p>'
          +'<p class="sub">Pay by UPI or PayPal, submit your transaction ID, and we email your download link after confirming the payment.</p>'
          +(('<p class="sub">Related guides: '+' · '.join(f'<a href="/blog/{x["slug"]}.html">{E(x["title"])}</a>' for x in rel)+'</p>') if rel else '')
          +'</div></article>'+_ENG.format(s=s_,n=E(n_))+'<p><a href="/products.html">← All products</a></p>'+_PEJS)
        urls.append(f'/product/{s_}.html'); page(f'/product/{s_}.html',f'{n_}: AI kit, {_inr(c_["price"])} · {SITE}',(p[7][:155].rsplit(' ',1)[0]+'…') if len(p[7])>158 else p[7],body,typ='product',extra=pld_s+bc+_PCSS,image=f'/img/products/{s_}-1200.webp')
    print('products: preview detail pages',len(P_LIST))
print('products: AI Free',len(_FREE),'AI Plus',len(_PLUS),'skipped-conflict',_SKIP)
urls.append('/products.html')
_TZ=('<!--products--><section class="showcase p-teaser"><h2>Our own AI products <span class="tag">Paid</span></h2><p class="sub">AI kits, toolkits and guides from Suraj Kumar. Pay by UPI or PayPal; guide book included.</p><div class="sc-grid">'
 +''.join(f'<article class="card sc-card p-card">{_PH.picture(p[2],p[1])}<div class="sc-body"><h3><a href="/products.html#{p[0]}">{E(p[1])}</a></h3><p class="p-price">{_price(p)}</p><p class="sub l1">{E(p[7])}</p></div></article>' for p in P_LIST[:4])
 +f'</div><p class="sc-actions"><a class="cta-aff sm" href="/products.html">See all {len(P_LIST)} products →</a></p></section><!--/products-->')
_ix=open('index.html').read(); _ix=re.sub(r'<!--products-->.*?<!--/products-->','',_ix,flags=re.S)
if '<!--/showcase-->' in _ix: _ix=_ix.replace('<!--/showcase-->','<!--/showcase-->'+_TZ,1)
open('index.html','w').write(_ix)

# ---- pricing pills map (verified data only) + /go/<slug>?to=pricing whitelist ----
_PM={};_GP={}
for s_ in sorted(set(_DT)|set(_CUR)):
    t=_DT.get(s_); p=(t or {}).get('pricing'); p=p if isinstance(p,dict) else {}
    det=_TDET.get(s_) or {}
    purl=p.get('url') or next((u for u in det.get('source',[]) if 'pricing' in u.lower()),'')
    cf=_cur_free(s_) if s_ in _CUR else None
    free=1 if (s_ in _FREE) else (0 if (s_ in _PLUS or cf is False) else None)
    price=p.get('starting_price','') if s_!='anthropic-api' else ''
    paid=1 if price else None
    if free is None and paid is None and not purl: continue
    if purl.startswith('https://'): _GP[s_]=purl
    _PM[s_]=[free,paid,re.sub(r'\s+',' ',price).strip()[:28],1 if s_ in _GP else 0]
json.dump(_PM,open('data/pricing-map.json','w'),separators=(',',':'),ensure_ascii=False)
json.dump(_GP,open('data/go-pricing.json','w'),separators=(',',':'))
print('pricing-map',len(_PM),'pricing urls',len(_GP))
