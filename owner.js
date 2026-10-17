/* AIUseFlow: language menu, localStorage favorites, contact form, trending, recommendations, free filter. No dependencies. */
(function(){
'use strict';
var H=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
var hi=document.documentElement.lang==='hi';
var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
// ---- language (globe) menu
function langMenu(){
  var alt={};$$('link[rel="alternate"][hreflang]').forEach(function(l){try{alt[l.hreflang]=new URL(l.href).pathname}catch(e){}});
  $$('.lang-it[data-lang]').forEach(function(a){var c=a.getAttribute('data-lang');if(alt[c])a.setAttribute('href',alt[c]);
    a.addEventListener('click',function(){try{localStorage.setItem('aiu-lang',c)}catch(e){}})});
  $$('.lang').forEach(function(w){var b=$('.lang-btn',w),l=$('.lang-list',w);if(!b||!l)return;
    var set=function(o){b.setAttribute('aria-expanded',o);l.classList.toggle('open',o);if(o){var f=$('a.lang-it',l);f&&f.focus()}};
    b.addEventListener('click',function(e){e.stopPropagation();set(b.getAttribute('aria-expanded')!=='true')});
    document.addEventListener('click',function(e){if(!e.target.closest('.lang'))set(false)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){set(false);b.focus()}})});
}
// ---- favorites (localStorage only)
var FK='aiu-favs';
function favs(){try{var v=JSON.parse(localStorage.getItem(FK)||'[]');return Array.isArray(v)?v.filter(function(x){return typeof x==='string'}).slice(0,200):[]}catch(e){return[]}}
function saveFavs(v){try{localStorage.setItem(FK,JSON.stringify(v.slice(0,200)))}catch(e){}document.dispatchEvent(new CustomEvent('aiu:favs'))}
var HEART='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.3l-1.2-1.1C6.1 15 3 12.2 3 8.7 3 6 5.1 4 7.7 4c1.6 0 3.1.8 4.3 2 1.2-1.2 2.7-2 4.3-2C18.9 4 21 6 21 8.7c0 3.5-3.1 6.3-7.8 10.5z"/></svg>';
var LBL=hi?['पसंदीदा में सेव करें','पसंदीदा से हटाएं']:['Save to favorites','Remove from favorites'];
function mkBtn(slug,name){var b=document.createElement('button');b.type='button';b.className='fav-btn';b.setAttribute('data-fav',slug);b.setAttribute('data-fav-name',name||slug);b.innerHTML=HEART;return b}
function paint(){var f=favs();$$('[data-fav]').forEach(function(b){var on=f.indexOf(b.getAttribute('data-fav'))>=0,n=b.getAttribute('data-fav-name')||'';
  b.setAttribute('aria-pressed',on);b.classList.toggle('on',on);b.setAttribute('aria-label',LBL[on?1:0]+': '+n);b.title=LBL[on?1:0]});
  $$('[data-fav-count]').forEach(function(e){e.textContent=f.length?String(f.length):''})}
function decorate(root){
  // directory / free / category cards
  $$('.dcard2 h3 a[href^="/t/"], .card > h3 a[href^="/tools/"], .card > h3 a[href^="/hi/tools/"]',root).forEach(function(a){var h=a.parentNode;if(h.querySelector('.fav-btn'))return;
    var m=a.getAttribute('href').match(/\/(?:t|tools)\/([a-z0-9-]+)\.html/);if(m)h.appendChild(mkBtn(m[1],a.textContent.trim()))});
  // tool detail pages
  var m=location.pathname.match(/^\/(?:hi\/)?(?:t|tools)\/([a-z0-9-]+)\.html$/),h1=$('main h1');
  if(m&&h1&&!h1.querySelector('.fav-btn')){h1.appendChild(mkBtn(m[1],h1.textContent.trim()))}
  paint()}
document.addEventListener('click',function(e){var b=e.target.closest('[data-fav]');if(!b)return;e.preventDefault();e.stopPropagation();
  var s=b.getAttribute('data-fav'),f=favs(),i=f.indexOf(s);if(i>=0)f.splice(i,1);else f.unshift(s);saveFavs(f);paint()},true);
document.addEventListener('aiu:favs',paint);addEventListener('storage',function(e){if(e.key===FK){paint();renderFavPage()}});
var IDX=null;function index(){return IDX||(IDX=fetch('/data/directory-index.json').then(function(r){return r.json()}).catch(function(){return[]}))}
function renderFavPage(){var box=$('#fav-list');if(!box)return;var f=favs(),clr=$('#fav-clear');
  if(!f.length){box.innerHTML='<p class="card">No favorites yet. Tap the ♥ on any tool in the <a href="/directory/">directory</a>, the <a href="/free.html">free tools</a> list or a tool page.</p>';if(clr)clr.hidden=true;return}
  index().then(function(ix){var by={};(ix||[]).forEach(function(r){by[r[1]]=r});
    box.innerHTML='<ul class="trows">'+f.map(function(s){var r=by[s];var n=r?r[0]:s,d=r?r[3]:'',l=r?r[4]:'';
      return '<li class="trow">'+(l?'<img class="row-logo" src="'+H(l)+'" width="28" height="28" alt="" loading="lazy">':'')+'<div class="trow-b"><a href="/t/'+H(s)+'.html"><b>'+H(n)+'</b></a><span class="sub l1">'+H(d)+'</span></div><button type="button" class="fav-btn" data-fav="'+H(s)+'" data-fav-name="'+H(n)+'">'+HEART+'</button></li>'}).join('')+'</ul>';
    if(clr)clr.hidden=false;paint()})}
// ---- contact form
function contact(){var f=$('#contact-form');if(!f)return;var t0=Date.now(),msg=$('.g-msg',f),D=f.dataset;
  f.addEventListener('submit',function(e){e.preventDefault();var o={};new FormData(f).forEach(function(v,k){o[k]=String(v)});o.elapsed=Date.now()-t0;
    if(!o.name||!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(o.email||'')||(o.message||'').trim().length<10){msg.textContent=D.msgFill;return}
    var b=$('button[type=submit]',f);b.disabled=true;msg.textContent=D.msgSending;
    fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(o),credentials:'same-origin'}).then(function(r){return r.json().catch(function(){return{}}).then(function(j){return{ok:r.ok,j:j}})})
     .then(function(x){b.disabled=false;if(x.ok&&x.j.ok){f.reset();msg.textContent=D.msgOk;f.classList.add('sent')}else msg.textContent=(x.j&&x.j.error)||D.msgErr})
     .catch(function(){b.disabled=false;msg.textContent=D.msgErr})})}
// ---- trending (real outbound clicks; needs enough data)
function trending(){var sec=$('#trend-live');if(!sec)return;
  Promise.all([fetch('/api/stats?days=7').then(function(r){return r.json()}),index()]).then(function(a){var s=a[0]||{},by={};(a[1]||[]).forEach(function(r){by[r[1]]=r});
    var c={};[s.tools||{},s.aff||{}].forEach(function(o){Object.keys(o).forEach(function(k){var id=k.replace(/-pricing$/,'');if(by[id])c[id]=(c[id]||0)+o[k]})});
    var e=Object.keys(c).map(function(k){return[k,c[k]]}).filter(function(x){return x[1]>=3}).sort(function(x,y){return y[1]-x[1]}).slice(0,20);
    if(e.length<5)return; // not enough real data yet: keep the editor's picks
    $('.trend-ol',sec).innerHTML=e.map(function(x){var r=by[x[0]];return '<li class="trow">'+(r[4]?'<img class="row-logo" src="'+H(r[4])+'" width="28" height="28" alt="" loading="lazy">':'')+'<div class="trow-b"><a href="/t/'+H(x[0])+'.html"><b>'+H(r[0])+'</b></a><span class="sub l1">'+H(r[3])+'</span></div><span class="tag">'+x[1]+' clicks</span>'+'<button type="button" class="fav-btn" data-fav="'+H(x[0])+'" data-fav-name="'+H(r[0])+'">'+HEART+'</button></li>'}).join('');
    $('.trend-note',sec).textContent='Last 7 days, since '+(s.since||'')+'. Counts are outbound clicks to official sites.';sec.hidden=false;paint()}).catch(function(){})}
// ---- recommendations quiz
function recommend(){var f=$('#rec-form'),out=$('#rec-out'),dj=$('#rec-data');if(!f||!out||!dj)return;var data=JSON.parse(dj.textContent);
  var FREE=function(t){return t.g.indexOf('free-tier')>=0||t.g.indexOf('open-source')>=0||/free/i.test(t.p)};
  var BEG=['no-code','free-tier','hosting','frontend'],DEV=['cli','ide','api','open-source','python','typescript','agent','postgres','router'];
  f.addEventListener('submit',function(e){e.preventDefault();var fd=new FormData(f),g=fd.get('goal'),bud=fd.get('budget'),sk=fd.get('skill');
    var c=data.filter(function(x){return x.id===g})[0];if(!c)return;
    var sc=c.tools.map(function(t,i){var s=10-i;if(bud==='free')s+=FREE(t)?6:-8;var L=sk==='dev'?DEV:BEG;t.g.forEach(function(x){if(L.indexOf(x)>=0)s+=2});return[s,t]})
      .sort(function(a,b){return b[0]-a[0]}).slice(0,3);
    out.innerHTML='<h2>Your 3 picks for '+H(c.name)+'</h2><div class="grid">'+sc.map(function(x,i){var t=x[1];return '<div class="card"><span class="rank">#'+(i+1)+'</span><h3 style="margin:.4em 0"><a href="/tools/'+H(t.s)+'.html">'+H(t.n)+'</a></h3><p>'+H(t.v)+'</p><div class="price">'+H(t.p)+'</div>'+(bud==='free'&&!FREE(t)?'<p class="sub">No free tier listed in our data.</p>':'')+'<p style="margin:.5em 0 0"><a href="/go/'+H(t.s)+'" data-tool="'+H(t.s)+'" target="_blank" rel="sponsored nofollow noopener">Official site ↗</a> · <a href="/compare.html?tools='+sc.map(function(y){return H(y[1].s)}).join(',')+'">Compare these 3</a></p></div>'}).join('')+'</div><p class="sub">Picks come from our <a href="/category/'+H(c.id)+'.html">'+H(c.name)+' rankings</a>, re-ordered for your budget and experience.</p>';
    decorate(out);out.scrollIntoView({behavior:'smooth',block:'start'})})}
// ---- free page filter
function freeFilter(){var q=$('#free-q');if(!q)return;q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();
  $$('.free-g').forEach(function(g){var n=0;$$('.trow',g).forEach(function(r){var m=!v||r.textContent.toLowerCase().indexOf(v)>=0;r.hidden=!m;if(m)n++});g.hidden=!n})})}
function init(){langMenu();decorate(document);renderFavPage();var c=$('#fav-clear');c&&c.addEventListener('click',function(){saveFavs([]);renderFavPage()});
  contact();trending();recommend();freeFilter();
  var main=$('main');if(main&&window.MutationObserver){var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(function(){decorate(main)},120)}).observe(main,{childList:true,subtree:true})}}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',init):init();
})();
