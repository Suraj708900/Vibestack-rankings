/* Sitewide: Ctrl/Cmd+K search, tool-click tracking, trending upgrade, gentle newsletter CTA. */
(function(){
const H=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const beacon=(o)=>{try{const b=JSON.stringify(o);navigator.sendBeacon?navigator.sendBeacon('/api/track',new Blob([b],{type:'application/json'})):fetch('/api/track',{method:'POST',headers:{'Content-Type':'application/json'},body:b,keepalive:true})}catch(e){}};
window.VS_TRACK=beacon;
// ---- theme: auto (system) / light / dark; pre-paint value set by the inline <head> script
(function(){const R=document.documentElement,K='vs-theme',mq=matchMedia('(prefers-color-scheme: light)');
 const pref=()=>{const t=localStorage.getItem(K);return t==='light'||t==='dark'?t:'auto'};
 const apply=()=>{const p=pref();R.dataset.themePref=p;R.dataset.theme=p==='auto'?(mq.matches?'light':'dark'):p;
  const nx={auto:'light',light:'dark',dark:'auto'}[p],lab={auto:'follow system',light:'light',dark:'dark'};
  document.querySelectorAll('[data-theme-btn]').forEach(b=>{b.setAttribute('aria-label','Theme: '+lab[p]+' (click for '+lab[nx]+')');b.title='Theme: '+lab[p]})};
 const set=v=>{R.classList.add('theme-anim');v==='auto'?localStorage.removeItem(K):localStorage.setItem(K,v);apply();setTimeout(()=>R.classList.remove('theme-anim'),400)};
 (mq.addEventListener?mq.addEventListener('change',()=>{if(pref()==='auto')set('auto')}):mq.addListener(()=>{if(pref()==='auto')set('auto')}));
 document.addEventListener('click',e=>{const b=e.target.closest('[data-theme-btn]');if(!b)return;set({auto:'light',light:'dark',dark:'auto'}[pref()])});
 addEventListener('storage',e=>{if(e.key===K)apply()});apply()})();
// ---- nav: hamburger (mobile), "More" dropdown, current page
(function(){const nav=document.querySelector('header nav');if(!nav)return;
 const tg=nav.querySelector('.nav-toggle'),menu=nav.querySelector('.nav-menu'),mb=nav.querySelector('.nav-more-btn'),ml=nav.querySelector('.nav-more-list');
 const here=location.pathname.replace(/index\.html$/,'');
 nav.querySelectorAll('.nav-menu a[href^="/"]').forEach(a=>{const h=a.getAttribute('href').split('#')[0];if(h&&h!=='/'&&(here===h||here.startsWith(h.endsWith('/')?h:h.replace(/\.html$/,'')+'/'))||(h==='/'&&here==='/'&&!a.getAttribute('href').includes('#')))a.setAttribute('aria-current','page')});
 const setOpen=o=>{if(!tg)return;tg.setAttribute('aria-expanded',o);tg.setAttribute('aria-label',o?'Close menu':'Open menu');document.body.classList.toggle('nav-open',o);if(o){const f=menu.querySelector('a,button');f&&f.focus()}};
 tg&&tg.addEventListener('click',()=>setOpen(tg.getAttribute('aria-expanded')!=='true'));
 const more=o=>{if(!mb)return;mb.setAttribute('aria-expanded',o);ml.classList.toggle('open',o)};
 mb&&mb.addEventListener('click',e=>{e.stopPropagation();more(mb.getAttribute('aria-expanded')!=='true')});
 document.addEventListener('click',e=>{if(mb&&!e.target.closest('.nav-more'))more(false);if(e.target.closest('.nav-menu a'))setOpen(false)});
 document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(mb&&mb.getAttribute('aria-expanded')==='true'){more(false);mb.focus()}if(tg&&tg.getAttribute('aria-expanded')==='true'){setOpen(false);tg.focus()}});
 matchMedia('(min-width:900px)').addEventListener&&matchMedia('(min-width:900px)').addEventListener('change',e=>{if(e.matches)setOpen(false)});
 const mac=/Mac|iPhone|iPad/.test(navigator.platform||'');nav.querySelectorAll('.sx-btn kbd').forEach(k=>k.textContent=mac?'⌘ K':'Ctrl K')})();
// ---- search: instant results grouped by Tools / Guides / Categories / Pages
let idx=null,box,inp,list,sel=0,items=[],lastFocus=null;
const GROUPS=[['tool','Tools'],['oss','Open source'],['api','Free APIs'],['guide','Blog guides'],['category','Categories'],['page','Pages']];
function build(){
 box=document.createElement('div');box.className='sx';box.hidden=true;
 box.innerHTML='<div class="sx-panel" role="dialog" aria-modal="true" aria-label="Search AIUseFlow"><div class="sx-top"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg><input class="sx-in" type="search" placeholder="Search AI tools, guides, categories…" aria-label="Search AI tools, guides, categories" autocomplete="off" role="combobox" aria-expanded="true" aria-controls="sx-list" aria-autocomplete="list"><button type="button" class="sx-x" aria-label="Close search">Esc</button></div><div class="sx-list" id="sx-list" role="listbox" aria-label="Search results"></div><div class="sx-foot"><span>↑↓ move</span><span>Enter open</span><span>Esc close</span></div></div>';
 document.body.appendChild(box);inp=box.querySelector('.sx-in');list=box.querySelector('.sx-list');
 box.addEventListener('click',e=>{if(e.target===box||e.target.closest('.sx-x'))close()});
 inp.addEventListener('input',run);
 box.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){sel=Math.min(sel+1,items.length-1);paint(true);e.preventDefault()}else if(e.key==='ArrowUp'){sel=Math.max(sel-1,0);paint(true);e.preventDefault()}
  else if(e.key==='Enter'&&items[sel]&&document.activeElement===inp){e.preventDefault();location.href=items[sel].u}else if(e.key==='Escape'){e.preventDefault();close()}
  else if(e.key==='Tab'){const f=[...box.querySelectorAll('input,button,a[href]')];if(!f.length)return;const i=f.indexOf(document.activeElement);if(e.shiftKey&&i<=0){f[f.length-1].focus();e.preventDefault()}else if(!e.shiftKey&&i===f.length-1){inp.focus();e.preventDefault()}}});
}
function score(d,q){const t=d.t.toLowerCase(),k=(d.t+' '+d.d+' '+(d.k||'')).toLowerCase();let s=0;for(const w of q){if(t.startsWith(w))s+=6;else if(t.includes(w))s+=4;else if(k.includes(w))s+=1;else return 0}return s+(d.y==='tool'?0.5:0)+(d.c?1:0)}
function run(){const q=inp.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
 let res;if(!q.length){res=[...idx.filter(d=>d.y==='category'),...idx.filter(d=>d.y==='guide').slice(0,4),...idx.filter(d=>d.y==='page').slice(0,3)]}
 else{const sc=idx.map(d=>[score(d,q),d]).filter(x=>x[0]).sort((a,b)=>b[0]-a[0]);const lim={tool:8,oss:4,api:4,guide:6,category:5,page:4};const n={};res=sc.map(x=>x[1]).filter(d=>(n[d.y]=(n[d.y]||0)+1)<=(lim[d.y]||4))}
 items=[];GROUPS.forEach(([y])=>res.filter(d=>d.y===y).forEach(d=>items.push(d)));sel=0;paint()}
function paint(scroll){if(!items.length){list.innerHTML='<div class="sx-empty"><b>No results for “'+H(inp.value.trim())+'”</b><p class="sub">Try a tool name (Cursor, Supabase), a task (“video”, “database”, “mcp”) or <a href="/directory/?q='+encodeURIComponent(inp.value.trim())+'">search the full directory</a>.</p></div>';inp.removeAttribute('aria-activedescendant');return}
 let h='',i=0;GROUPS.forEach(([y,lab])=>{const g=items.filter(d=>d.y===y);if(!g.length)return;h+='<div class="sx-grp" role="group" aria-label="'+lab+'"><div class="sx-gh">'+lab+'</div>';
  g.forEach(d=>{const j=items.indexOf(d);h+=`<a class="sx-it${j===sel?' on':''}" id="sx-o${j}" href="${H(d.u)}" role="option" aria-selected="${j===sel}"><b>${H(d.t)}</b><span class="sub">${H(d.d)}</span></a>`});h+='</div>'});
 list.innerHTML=h;inp.setAttribute('aria-activedescendant','sx-o'+sel);if(scroll){const o=document.getElementById('sx-o'+sel);o&&o.scrollIntoView({block:'nearest'})}}
async function open(q){if(!box)build();lastFocus=document.activeElement;box.hidden=false;document.body.classList.add('sx-open');if(typeof q==='string')inp.value=q;inp.focus();
 if(!idx){list.innerHTML='<p class="sub sx-empty">Loading…</p>';try{idx=await fetch('/search-index.json').then(r=>r.json())}catch(e){idx=[]}}run()}
function close(){if(!box)return;box.hidden=true;document.body.classList.remove('sx-open');lastFocus&&lastFocus.focus&&lastFocus.focus()}
window.VS_SEARCH=open;
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();box&&!box.hidden?close():open()}else if(e.key==='/'&&!/input|textarea|select/i.test(document.activeElement.tagName)&&!document.activeElement.isContentEditable){e.preventDefault();open()}});
document.addEventListener('click',e=>{const b=e.target.closest('[data-search]');if(b){e.preventDefault();open()}});
try{const q0=new URLSearchParams(location.search).get('q');if(q0&&location.pathname==='/')open(q0)}catch(e){}
// ---- tool click tracking (outbound official links)
document.addEventListener('click',e=>{const a=e.target.closest('a[data-tool]');if(a)beacon({kind:'tool',type:'click',id:a.dataset.tool})});
// ---- copy link buttons
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(!b)return;e.preventDefault();navigator.clipboard&&navigator.clipboard.writeText(location.href.split('#')[0]).then(()=>{b.textContent='Copied ✓';setTimeout(()=>b.textContent='Copy link',1500)})});
// ---- trending: replace editor picks with real click data when there is enough
const tr=document.getElementById('trending');
if(tr)fetch('/api/stats?days=7').then(r=>r.json()).then(s=>{const t=Object.entries(s.tools||{}).sort((a,b)=>b[1]-a[1]);const total=t.reduce((n,x)=>n+x[1],0);if(total<10)return;
 fetch('/search-index.json').then(r=>r.json()).then(ix=>{const by={};ix.filter(d=>d.y==='tool').forEach(d=>by[d.u.split('/').pop().replace('.html','')]=d);
  const top=t.filter(([id])=>by[id]).slice(0,6);if(top.length<3)return;
  tr.querySelector('h2').textContent='Trending this week';tr.querySelector('.sub').textContent='Ranked by real outbound clicks on this site in the last 7 days.';
  // card media + CTA: curated photo-map, else brand screenshot (data/brand-images.json -> /img/photos/b-<slug>), else favicon from the
  // tool's own verified domain (data/go-directory.json) over a letter tile. CTA only when /go/<slug> resolves (affiliates/photo-map or go-directory).
  const J=u=>fetch(u).then(r=>r.ok?r.json():{}).catch(()=>({}));
  Promise.all([J('/data/photo-map.json'),J('/data/brand-images.json'),J('/data/go-directory.json')]).then(([pm,bi,gd])=>{tr.querySelector('.sc-grid').innerHTML=top.map(([id,n],i)=>{const m=pm[id]||[],nm=by[id].t,ph=m[0]||(bi[id]?'b-'+id:'');
   const url=/^https?:\/\//.test(gd[id]||'')?gd[id]:'';let dom='';try{dom=url?new URL(url).hostname:''}catch(e){}
   const fav=!ph&&dom&&!/(^|\.)github\.(com|io)$/.test(dom)?`<img class="ph-fav" src="https://${H(dom)}/favicon.ico" width="48" height="48" alt="" loading="lazy" onerror="this.remove()">`:'';
   const media=ph?`<picture><source type="image/webp" srcset="/img/photos/${ph}-480.webp 480w, /img/photos/${ph}-960.webp 960w" sizes="(max-width:600px) 100vw, 480px"><img class="ph-img" src="/img/photos/${ph}-480.webp" width="960" height="540" alt="" loading="lazy" decoding="async" onerror="this.closest('.ph').classList.add('ph-none');this.parentNode.remove()"></picture>`:'';
   const logo=m[1]&&!(bi[id]==='logo')?`<img class="ph-logo" src="${m[1]}" width="56" height="56" alt="${H(nm)} logo" loading="lazy" onerror="this.remove()">`:'';
   const cta=m[2]||(url?`<a class="cta-aff sm" href="/go/${H(id)}" data-tool="${H(id)}" data-deal-cta target="_blank" rel="sponsored nofollow noopener" aria-label="Visit Official Site for ${H(nm)}">Visit Official Site →</a>`:'');
   return `<article class="card sc-card"><div class="ph${ph?(bi[id]?' ph-brand':''):' ph-none'}" data-initial="${H((nm.match(/[A-Za-z0-9]/)||['?'])[0].toUpperCase())}">${media}${fav}<span class="ph-ov"></span>${logo}<span class="rank-badge">#${i+1}</span></div><div class="sc-body"><h3><a href="${by[id].u}">${H(nm)}</a></h3><p class="sub">${n} click${n>1?'s':''} this week</p>${cta}</div></article>`}).join('')})})}).catch(()=>{});
// ---- gentle newsletter CTA: blog posts only, after 60% scroll, once per 14 days, never if subscribed
const KEY='vs-nl-cta';
if(document.body.dataset.page==='post'&&!localStorage.getItem('vs-subscribed')&&Date.now()-(+localStorage.getItem(KEY)||0)>14*864e5){
 const onS=()=>{const h=document.documentElement;if((h.scrollTop+innerHeight)/h.scrollHeight<0.6)return;removeEventListener('scroll',onS);
  localStorage.setItem(KEY,Date.now());const c=document.createElement('div');c.className='nl-pop';
  c.innerHTML='<button class="nl-x" aria-label="Close">×</button><b>Enjoying this guide?</b><p class="sub" style="margin:.3em 0 .6em">Get the weekly stack: rank movers and new tools, once a week.</p><a class="promo-cta" href="#post-newsletter">Subscribe free</a>';
  document.body.appendChild(c);c.querySelector('.nl-x').onclick=()=>c.remove();c.querySelector('a').onclick=()=>c.remove()};
 addEventListener('scroll',onS,{passive:true});
}
// newsletter forms with class .nlf
document.addEventListener('submit',e=>{const f=e.target;if(!f.matches('.nlf'))return;e.preventDefault();const m=f.querySelector('.nlmsg');
 fetch('/api/subscribe',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:f.email.value,company:f.company.value})}).then(r=>r.json()).then(j=>{m.textContent=j.ok?"You're in! 🎉":j.error;if(j.ok){f.reset();localStorage.setItem('vs-subscribed','1')}}).catch(()=>m.textContent='Something went wrong.')});
})();

document.addEventListener('click',e=>{const b=e.target.closest('[data-code]');if(!b)return;const c=b.dataset.code;navigator.clipboard&&navigator.clipboard.writeText(c);b.textContent='Copied ✓';setTimeout(()=>b.textContent='Copy code',1500);try{window.VS_TRACK&&VS_TRACK({kind:'code',type:'copy',id:b.dataset.codeId||'unknown'})}catch(_){}});
(function(){var b=document.querySelector('.nav-more-btn'),l=document.querySelector('.nav-more-list');if(!b||!l)return;
function place(){if(!l.classList.contains('open'))return;l.style.setProperty('--nm-dx','0px');var r=l.getBoundingClientRect(),vw=document.documentElement.clientWidth,dx=0;if(r.right>vw-12)dx=vw-12-r.right;if(r.left+dx<12)dx=12-r.left;l.style.setProperty('--nm-dx',Math.round(dx)+'px');l.style.setProperty('--nm-top',Math.round(b.getBoundingClientRect().bottom+8)+'px')}
new MutationObserver(place).observe(l,{attributes:true,attributeFilter:['class']});addEventListener('resize',place);
b.setAttribute('aria-haspopup','true');
l.addEventListener('keydown',function(e){var a=[].slice.call(l.querySelectorAll('a')),i=a.indexOf(document.activeElement);if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();var n=e.key==='ArrowDown'?i+1:i-1;a[(n+a.length)%a.length].focus()}});
b.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){e.preventDefault();if(b.getAttribute('aria-expanded')!=='true')b.click();var f=l.querySelector('a');f&&f.focus()}});
document.addEventListener('focusin',function(e){if(b.getAttribute('aria-expanded')==='true'&&!e.target.closest('.nav-more'))b.click()});
document.addEventListener('touchstart',function(e){if(b.getAttribute('aria-expanded')==='true'&&!e.target.closest('.nav-more'))b.click()},{passive:true})})();
