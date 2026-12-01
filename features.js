/* Tool of the day, compare page, theme toggle. */
(function(){
const H=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const slug=s=>s.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const post=o=>fetch('/api/track',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(o),keepalive:true}).catch(()=>{});
let TJ;const tj=()=>TJ||(TJ=fetch('/tools.json').then(r=>r.json()));
const all=d=>{const m={};d.categories.forEach(c=>c.tools.forEach((t,i)=>{const s=slug(t.name);(m[s]=m[s]||{s,t,ranks:[]}).ranks.push([c,i+1])}));return m};
// theme toggle lives in site.js (auto/light/dark)
// ---- tool of the day (homepage)
if(document.body.dataset.page==='home'){tj().then(d=>{const L=Object.values(all(d)).sort((a,b)=>a.s<b.s?-1:1);
 const day=new Date();const k=day.getFullYear()*10000+(day.getMonth()+1)*100+day.getDate();
 let h=k;h=((h^61)^(h>>>16))*9;h=h^(h>>>4);h=Math.imul(h,0x27d4eb2d);h=h^(h>>>15);const todayIN=new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Kolkata',year:'numeric',month:'2-digit',day:'2-digit'}).format(day);const chosen=document.body.dataset.totdDate===todayIN?document.body.dataset.totd:'';const p=L.find(x=>x.s===chosen)||L[(h>>>0)%L.length];
 const dom=p.t.url.split('/')[2];const el=document.createElement('section');el.className='card totd';el.id='tool-of-the-day';
 fetch('/data/photo-map.json').then(r=>r.json()).catch(()=>({})).then(pm=>{const m=pm[p.s]||[];el.classList.add('sc-card','totd-ph');
 el.innerHTML=`<div class="ph">${m[0]?`<picture><source type="image/webp" srcset="/img/photos/${m[0]}-480.webp 480w, /img/photos/${m[0]}-960.webp 960w, /img/photos/${m[0]}-1600.webp 1600w" sizes="(max-width:900px) 100vw, 1100px"><img class="ph-img" src="/img/photos/${m[0]}-960.webp" width="960" height="540" alt="" decoding="async"></picture>`:''}<span class="ph-ov"></span>${m[1]?`<img class="ph-logo" src="${m[1]}" width="56" height="56" alt="${H(p.t.name)} logo">`:''}<span class="rank-badge r1">⭐ Tool of the day</span></div><div class="sc-body"><span class="sub">${day.toISOString().slice(0,10)} · ${p.ranks.map(([c,r])=>`#${r} in ${H(c.name)}`).join(' · ')}</span><h2 style="margin:.2em 0"><a href="/tools/${p.s}.html">${H(p.t.name)}</a></h2><p>${H(p.t.verdict)}</p><p class="price">${H(p.t.price)}</p><p>${m[2]||`<a class="cta-aff" href="/go/${p.s}" data-tool="${p.s}" target="_blank" rel="sponsored nofollow noopener">Visit Official Site →</a>`} <a href="/tools/${p.s}.html">Full review</a></p></div>`});
 const a=document.querySelector('[data-promo="homepage-hero"]');a?a.after(el):document.querySelector('main').prepend(el)})}
// ---- compare page
const pick=document.getElementById('cmp-pick');
if(pick){const ins=[...pick.querySelectorAll('input[data-cmp]')],out=document.getElementById('cmp-out'),dl=document.getElementById('cmp-list');
 fetch('/data/compare-index.json').then(r=>r.json()).then(M=>{const cnt={};Object.values(M).forEach(x=>cnt[x.n.toLowerCase()]=(cnt[x.n.toLowerCase()]||0)+1);
  const lab={},bylab={};Object.entries(M).forEach(([s,x])=>{const l=cnt[x.n.toLowerCase()]>1?`${x.n} (${s})`:x.n;lab[s]=l;bylab[l.toLowerCase()]=s;bylab[s]=s});
  dl.innerHTML=Object.keys(M).sort((a,b)=>lab[a].localeCompare(lab[b])).map(s=>`<option value="${H(lab[s])}"></option>`).join('');
  const q=(new URLSearchParams(location.search).get('tools')||'').split(',').filter(s=>M[s]).slice(0,3);q.forEach((s,i)=>ins[i].value=lab[s]);
  const fd=d=>d?new Date(d+'T00:00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}):'';
  const draw=()=>{const ch=ins.map(i=>bylab[i.value.trim().toLowerCase()]).filter((v,i,a)=>v&&a.indexOf(v)===i);
   const u=new URL(location.href);ch.length?u.searchParams.set('tools',ch.join(',')):u.searchParams.delete('tools');history.replaceState(null,'',u.pathname+u.search.replace(/%2C/g,','));
   if(ch.length<2){out.innerHTML='<p class="sub">Choose at least two tools above.</p>';return}
   const R=ch.map(s=>Object.assign({s},M[s]));const row=(l,f)=>`<tr><th>${l}</th>${R.map(x=>`<td>${f(x)}</td>`).join('')}</tr>`;const na='<span class="sub">N/A</span>';
   out.innerHTML=`<div style="overflow-x:auto"><table class="tbl cmp-tbl"><tr><th></th>${R.map(x=>`<th><a href="${x.u}">${H(x.n)}</a></th>`).join('')}</tr>`
    +row('Our rank',x=>x.rk?H(x.rk):'<span class="sub">Not in our rankings</span>')+row('Department',x=>x.d?H(x.d):na)
    +row('Free plan',x=>x.fp&&x.ck?`${H(x.fp)} <span class="sub">(checked ${fd(x.ck)})</span>`:na)+row('Starting price',x=>x.sp?H(x.sp):(x.pn?H(x.pn)+' <span class="sub">(our note)</span>':na))
    +row('Popularity',x=>x.tr?`Top ${x.tr.toLocaleString()} sites <span class="sub">(Tranco)</span>`:na)+row('Key features',x=>x.kf&&x.kf.length?'<ul>'+x.kf.map(k=>`<li>${H(k)}</li>`).join('')+'</ul>':na)
    +row('Our verdict',x=>x.v?H(x.v):'<span class="sub">Not reviewed</span>')+row('What it is',x=>x.ds?H(x.ds):na)
    +row('Official site',x=>`<a href="/go/${x.s}" data-tool="${x.s}" target="_blank" rel="sponsored nofollow noopener">Visit ${H(x.n)} ↗</a>`)+'</table></div><p class="sub">Pricing changes often; always check each official pricing page. Tranco is a public top-1M site list, not visitor numbers.</p>'};
  ins.forEach(i=>{i.addEventListener('change',draw);i.addEventListener('input',()=>{if(bylab[i.value.trim().toLowerCase()]||!i.value)draw()})});draw()})}
})();
/* staggered scroll reveal (skipped for reduced motion / no IntersectionObserver) */
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
document.documentElement.classList.add('js-rv');
const io=new IntersectionObserver(es=>{let k=0;es.forEach(e=>{if(e.isIntersecting){const el=e.target;el.style.transitionDelay=(Math.min(k++,6)*70)+'ms';el.classList.add('in');io.unobserve(el)}})},{rootMargin:'0px 0px -5% 0px'});
const scan=()=>document.querySelectorAll('main .card:not(.rv)').forEach(el=>{el.classList.add('rv');if(el.getBoundingClientRect().top<innerHeight){el.classList.add('in');el.style.transition='none'}else io.observe(el)});scan();
new MutationObserver(scan).observe(document.querySelector('main')||document.body,{childList:true,subtree:true});
setTimeout(()=>document.querySelectorAll('.rv:not(.in)').forEach(el=>{const r=el.getBoundingClientRect();if(r.top<innerHeight)el.classList.add('in')}),1500)})();
/* deals: copy code/link with toast, countdowns, vote lines, show-more, admin per-tool table */
(function(){
const H=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const track=o=>{try{(window.VS_TRACK||(b=>fetch('/api/track',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b),keepalive:true})))(o)}catch(e){}};
let tw;const toast=m=>{if(!tw){tw=document.createElement('div');tw.className='toast';tw.setAttribute('role','status');tw.setAttribute('aria-live','polite');document.body.appendChild(tw)}tw.textContent=m;tw.classList.add('on');clearTimeout(tw._t);tw._t=setTimeout(()=>tw.classList.remove('on'),1800)};
const copy=t=>{if(navigator.clipboard&&window.isSecureContext)return navigator.clipboard.writeText(t).catch(()=>fb(t));return Promise.resolve(fb(t))};
const fb=t=>{const a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.cssText='position:fixed;top:-1000px;opacity:0';document.body.appendChild(a);a.select();a.setSelectionRange(0,t.length);let ok=false;try{ok=document.execCommand('copy')}catch(e){}a.remove();if(!ok)throw 0};
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy-code],[data-copy-link]');if(!b)return;e.preventDefault();if(b.getAttribute('aria-disabled')==='true')return;
 const isCode=b.hasAttribute('data-copy-code'),v=isCode?b.dataset.copyCode:b.dataset.copyLink;
 copy(v).then(()=>{toast(isCode?'Code copied!':'Link copied!');track(isCode?{kind:'code',type:'copy',id:b.dataset.codeId||'unknown'}:{kind:'link',type:'copy',id:b.dataset.linkId||'unknown'})}).catch(()=>toast('Press and hold to copy: '+v))});
// disabled deal CTAs (expired) shouldn't navigate
document.addEventListener('click',e=>{const a=e.target.closest('a[aria-disabled="true"]');if(a)e.preventDefault()},true);
// countdowns (only where a real expires_at exists)
const pad=n=>String(n).padStart(2,'0');
const tick=()=>document.querySelectorAll('[data-expires]').forEach(el=>{const t=Date.parse(el.dataset.expires);if(isNaN(t)){el.hidden=true;return}const d=t-Date.now(),cd=el.querySelector('.cd');
 if(d<=0){if(el.dataset.done)return;el.dataset.done=1;el.innerHTML='<span class="badge-expired">Expired</span>';const box=el.closest('[data-deal],.promo,.card')||document;
  box.querySelectorAll('[data-copy-code],a[data-deal-cta]').forEach(x=>{x.setAttribute('aria-disabled','true');x.classList.add('is-disabled');if(x.tagName==='BUTTON')x.disabled=true;x.removeAttribute('href')});
  const sl=box.dataset&&box.dataset.deal;if(sl)document.querySelectorAll('.sticky-cta a[data-deal-cta]').forEach(x=>{x.setAttribute('aria-disabled','true');x.classList.add('is-disabled');x.removeAttribute('href')});return}
 const s=Math.floor(d/1e3);if(cd)cd.textContent=`${Math.floor(s/86400)}d ${pad(Math.floor(s%86400/3600))}h ${pad(Math.floor(s%3600/60))}m ${pad(s%60)}s`});
tick();setInterval(tick,1000);new MutationObserver(()=>{if(document.querySelector('[data-expires]:not([data-done])'))tick()}).observe(document.body,{childList:true,subtree:true});
// show more (homepage coding agents)
document.querySelectorAll('[data-show-more]').forEach(b=>b.addEventListener('click',()=>{const g=b.closest('section').querySelector('[data-more-grid]');g.classList.add('expanded');b.remove()}));
// admin: per-tool clicks / copies
if(location.pathname==='/admin-stats.html'){const box=document.createElement('section');box.innerHTML='<h2>Per-tool affiliate activity (30 days)</h2><p class="sub">/go clicks (logged server-side by /api/go), code copies and deal-link copies.</p><div id="aff-tbl" class="sub">Loading…</div>';document.querySelector('main').appendChild(box);
 fetch('/api/stats?days=30').then(r=>r.json()).then(j=>{const ids=[...new Set([...Object.keys(j.aff||{}),...Object.keys(j.codes||{}),...Object.keys(j.links||{})])].sort((a,b)=>((j.aff||{})[b]||0)-((j.aff||{})[a]||0));
  document.getElementById('aff-tbl').innerHTML=ids.length?'<table class="tbl"><tr><th>Tool</th><th>/go clicks</th><th>Code copies</th><th>Link copies</th></tr>'+ids.map(k=>`<tr><td>${H(k)}</td><td>${(j.aff||{})[k]||0}</td><td>${(j.codes||{})[k]||0}</td><td>${(j.links||{})[k]||0}</td></tr>`).join('')+'</table>':'No affiliate activity yet.'}).catch(()=>{document.getElementById('aff-tbl').textContent='Stats unavailable.'})}
})();
/* pricing pills (Free / Paid) under card CTAs; skip tool hero when a verified Pricing block exists */
(function(){var PM=null;function E(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function pills(s){var d=PM[s],w=document.createElement('div');w.className='pp';var pr='/go/'+s+'?to=pricing',at=' target="_blank" rel="sponsored nofollow noopener"';
 if(d&&!(d[0]==null&&d[1]==null)){var f=d[0]===1?'<a class="pp-f on" href="/go/'+s+'"'+at+' data-tool="'+s+'">Free plan</a>':'<span class="pp-f off" title="No free plan found on the official pricing page">Free · not offered</span>';
  var p=d[1]===1?'<a class="pp-p on" href="'+(d[3]?pr:'/go/'+s)+'"'+at+'>Paid'+(d[2]?' · from '+E(d[2]):'')+'</a>':(d[3]?'<a class="pp-p pp-u" href="'+pr+'"'+at+'>See official pricing</a>':'<span class="pp-p off">Paid · not listed</span>');
  w.innerHTML=f+p;return w}
 var href='/go/'+s+(d&&d[3]?'?to=pricing':'');
 w.innerHTML='<a class="pp-p pp-u" href="'+href+'"'+at+'>Check official plans &amp; pricing ↗</a>';return w}
function scan(root){if(!PM)return;var hasVerified=!!document.getElementById('pricing');(root||document).querySelectorAll('a.cta-aff[data-tool], .card a[data-tool][href^="/go/"]').forEach(function(a){if(a.closest('.sticky-cta,.pp,.p-card,.deal-box'))return;if(hasVerified&&a.closest('.tool-hero'))return;if(a.parentNode.querySelector(':scope > .pp'))return;a.after(pills(a.dataset.tool))})}
fetch('/data/pricing-map.json').then(function(r){return r.json()}).then(function(j){PM=j;scan();new MutationObserver(function(m){m.forEach(function(x){x.addedNodes.forEach(function(n){if(n.nodeType===1)scan(n)})})}).observe(document.body,{childList:true,subtree:true})}).catch(function(){})})();
