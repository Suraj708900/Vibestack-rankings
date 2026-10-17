/* AIUseFlow promo renderer. Reads /promotions.json, shows active in-date promos per placement,
   rotates when several share a slot. Indexes by placement once, so hundreds of promos are fine. */
(function(){
const PLACEMENTS={'homepage-hero':'Homepage hero banner','category-top':'Category top slot','sidebar-card':'Sidebar card','new-this-week':'New-this-week highlight','sitewide-strip':'Sitewide strip'};
const H=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const safeUrl=u=>/^(https?:\/\/|\/|mailto:)/i.test(u||'')?u:'#';
const today=new Date().toISOString().slice(0,10);
const live=p=>p&&p.active!==false&&(!p.start||p.start<=today)&&(!p.end||p.end>=today)&&PLACEMENTS[p.placement];
function html(p,cls){
  const ex='';const lab=(p.house||p.example)?'Advertise':'Sponsored';
  if(cls==='promo-sitewide-strip'){const it=`<span class="mq-i"><b>${H(p.tool)}</b><span>${H(p.headline)}</span></span><span class="mq-sep" aria-hidden="true">✦</span>`;
    return `<div class="promo ${cls}${p.house?' promo-house':''}" data-id="${H(p.id)}"><span class="promo-label">${lab}</span><div class="mq"><div class="mq-track"><div class="mq-g">${it}</div><div class="mq-g" aria-hidden="true">${it}</div></div></div><a class="promo-cta" href="${H(safeUrl(p.link))}" ${/^https?:/.test(p.link)?'target="_blank" rel="sponsored nofollow noopener"':''}>${H(p.cta||'Learn more')} →</a></div>`}
  const logo=p.logo?`<img class="promo-logo" src="${H(safeUrl(p.logo))}" alt="" loading="lazy" width="40" height="40">`:'<span class="promo-logo promo-ph">★</span>';
  return `<div class="promo ${cls}" data-id="${H(p.id)}"><span class="promo-label">${lab}</span>${ex}${logo}<div class="promo-body"><b>${H(p.tool)}</b><span>${H(p.headline)}</span>${p.offer?`<span class="promo-offer">${H(p.offer)}</span>`:''}${(p.offer||p.code)&&p.expires_at?`<span class="deal-timer" data-expires="${H(p.expires_at)}">Ends in <b class="cd">…</b></span>`:''}${p.code?` <code>${H(p.code)}</code> <button type="button" data-code="${H(p.code)}" data-code-id="${H(p.id)}">Copy code</button>`:''}</div><a class="promo-cta" href="${H(safeUrl(p.link))}" ${/^https?:/.test(p.link)?'target="_blank" rel="sponsored nofollow noopener"':''}>${H(p.cta||'Learn more')} →</a></div>`;
}
// seamless marquee: fill one group wider than the viewport, clone it, animate -50% at ~50px/s
function marquee(el){const mq=el.querySelector('.mq');if(!mq)return;const g=mq.querySelectorAll('.mq-g'),unit=g[0].innerHTML;
  const fit=()=>{g[0].innerHTML=unit;let n=1;while(g[0].scrollWidth<mq.clientWidth+40&&n<40){g[0].innerHTML+=unit;n++}g[1].innerHTML=g[0].innerHTML;
    mq.querySelector('.mq-track').style.setProperty('--mq-dur',Math.max(8,g[0].scrollWidth/50)+'s')};
  fit();let w=innerWidth;addEventListener('resize',()=>{if(innerWidth!==w){w=innerWidth;fit()}})}
function mount(el,list,cls){
  if(!list.length){el.remove();return}
  // weighted-by-priority order: higher priority first, then rotate
  list.sort((a,b)=>(b.priority||0)-(a.priority||0));
  let i=Math.floor(Math.random()*Math.min(list.length,3));
  const seen=new Set(JSON.parse(sessionStorage.getItem('vs-imp')||'[]'));const imp=p=>{if(seen.has(p.id))return;seen.add(p.id);sessionStorage.setItem('vs-imp',JSON.stringify([...seen]));window.VS_TRACK&&VS_TRACK({kind:'promo',type:'impression',id:p.id})};
  el.addEventListener('click',e=>{const a=e.target.closest('.promo-cta'),pid=el.querySelector('.promo')?.dataset.id;if(a&&pid&&window.VS_TRACK)VS_TRACK({kind:'promo',type:'click',id:pid})});
  const show=()=>{imp(list[i%list.length]);el.innerHTML=html(list[i%list.length],cls)+(list.length>1?`<span class="promo-dots">${i%list.length+1}/${list.length}</span>`:'');marquee(el)};
  show();
  if(list.length>1){let t=setInterval(()=>{i++;show()},8000);el.addEventListener('mouseenter',()=>clearInterval(t));el.addEventListener('mouseleave',()=>{clearInterval(t);t=setInterval(()=>{i++;show()},8000)})}
}
fetch('/promotions.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{
  const by={};(d.promotions||[]).filter(live).forEach(p=>(by[p.placement]=by[p.placement]||[]).push(p));
  // sitewide strip goes at top of every page
  if(!document.querySelector('[data-promo="sitewide-strip"]')){const s=document.createElement('div');s.dataset.promo='sitewide-strip';document.body.prepend(s)}
  const qcat=new URLSearchParams(location.search).get('c')||'';
  document.querySelectorAll('[data-promo]').forEach(el=>{
    const pl=el.dataset.promo;let list=(by[pl]||[]).slice();
    if(pl==='category-top'){const cat=el.dataset.cat||qcat;const specific=list.filter(p=>p.category&&p.category===cat);list=specific.length?specific:list.filter(p=>!p.category)}
    mount(el,list,'promo-'+pl);
  });
}).catch(()=>document.querySelectorAll('[data-promo]').forEach(e=>e.remove()));
window.VS_PLACEMENTS=PLACEMENTS;
})();
