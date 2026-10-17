/* AIUseFlow growth features: copy buttons, open-source/API filters, recently-added filter, AI playground (tabs, lazy iframes, chat + agent),
   community upvotes/reviews (logged-in users only, one per account), submit-a-tool form. No tracking, no invented data. */
(function(){
function H(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function J(u,o){o=o||{};o.credentials='same-origin';if(o.body&&typeof o.body!=='string'){o.headers={'Content-Type':'application/json'};o.body=JSON.stringify(o.body)}
 return fetch(u,o).then(function(r){return r.json().catch(function(){return{}}).then(function(j){j._s=r.status;return j})})}
function init(){
// copy buttons
document.addEventListener('click',function(e){var b=e.target.closest('.g-copy');if(!b)return;var pre=b.parentNode.querySelector('pre');if(!pre)return;
 (navigator.clipboard?navigator.clipboard.writeText(pre.innerText):Promise.reject()).then(function(){b.textContent='Copied';b.classList.add('ok');setTimeout(function(){b.textContent='Copy';b.classList.remove('ok')},1500)}).catch(function(){b.textContent='Select + copy'})});
// open-source hub filter/sort
var of=document.querySelector('[data-oss-filter]'),og=document.querySelector('[data-oss-grid]');
if(of&&og){var cards=[].slice.call(og.children),F={};
 function run(){var q=(F.q||'').toLowerCase().trim(),n=0;var L=cards.slice();
  L.sort(function(a,b){var s=F.sort||'stars';return s==='name'?a.dataset.name.localeCompare(b.dataset.name):s==='commit'?b.dataset.commit.localeCompare(a.dataset.commit):(+b.dataset.stars)-(+a.dataset.stars)});
  L.forEach(function(c){var ok=(!F.grp||c.dataset.grp===F.grp)&&(!F.lic||c.dataset.lic===F.lic)&&(!q||c.dataset.q.indexOf(q)>=0);c.hidden=!ok;if(ok)n++;og.appendChild(c)});
  of.querySelector('[data-count]').textContent=n+' tools'}
 of.querySelectorAll('[data-f]').forEach(function(el){el.addEventListener(el.tagName==='INPUT'?'input':'change',function(){F[el.dataset.f]=el.value;run()})});run()}
// free-API hub search
var af=document.querySelector('[data-api-filter]');
if(af){var inp=af.querySelector('input'),rows=[].slice.call(document.querySelectorAll('tr[data-q]'));
 inp.addEventListener('input',function(){var q=inp.value.toLowerCase().trim(),n=0;rows.forEach(function(r){var ok=!q||r.dataset.q.indexOf(q)>=0;r.hidden=!ok;if(ok)n++});af.querySelector('[data-count]').textContent=q?n+' APIs':''})}
// recently added filter
var rf=document.querySelector('[data-rec-filter]');
if(rf)rf.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;rf.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});
 document.querySelectorAll('.rec-grp').forEach(function(g){g.hidden=!!b.dataset.k&&g.dataset.k!==b.dataset.k});
 document.querySelectorAll('.rec-day').forEach(function(d){d.hidden=![].some.call(d.querySelectorAll('.rec-grp'),function(g){return!g.hidden})})});
// playground tabs + lazy iframes
var tl=document.querySelector('.pg-tabs');
if(tl){var tabs=[].slice.call(tl.querySelectorAll('[role=tab]'));
 function load(scope){scope.querySelectorAll('.pg-frame:not([hidden]) iframe[data-src]').forEach(function(f){f.src=f.dataset.src;f.removeAttribute('data-src');var l=f.parentNode.querySelector('.pg-load');if(l)l.remove()})}
 function show(k,focus){tabs.forEach(function(t){var on=t.dataset.tab===k;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;if(on&&focus)t.focus()});
  document.querySelectorAll('.pg-panel').forEach(function(p){p.hidden=p.dataset.panel!==k;if(!p.hidden)load(p)});if(history.replaceState)history.replaceState(null,'','#'+k)}
 tabs.forEach(function(t,i){t.addEventListener('click',function(){show(t.dataset.tab)});t.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();show(tabs[(i+d+tabs.length)%tabs.length].dataset.tab,true)}})});
 document.addEventListener('click',function(e){var b=e.target.closest('[data-fr]');if(!b)return;var box=b.closest('.pg-panel');box.querySelectorAll('[data-fr]').forEach(function(x){x.classList.toggle('on',x===b)});
  box.querySelectorAll('.pg-frame').forEach(function(f){f.hidden=f.id!==b.dataset.fr});load(box)});
 var h=location.hash.slice(1);show(tabs.some(function(t){return t.dataset.tab===h})?h:tabs[0].dataset.tab);
 // chat + agent
 var chats=[].slice.call(document.querySelectorAll('.pg-chat'));
 J('/api/chat',{cache:'no-store'}).then(function(st){if(!st.enabled)return;chats.forEach(function(c){c.querySelector('.pg-soon').hidden=true;c.querySelector('.pg-live').hidden=false})}).catch(function(){});
 chats.forEach(function(c){var mode=c.dataset.mode,log=c.querySelector('.pg-log'),f=c.querySelector('form'),ta=f.querySelector('textarea'),btn=f.querySelector('button'),hist=[];
  function add(role,html){var d=document.createElement('div');d.className='pg-m pg-'+role;d.innerHTML=html;log.appendChild(d);log.scrollTop=log.scrollHeight;return d}
  function fmt(t){return H(t).replace(/```([\s\S]*?)```/g,function(_,x){return'<pre><code>'+x.replace(/^[a-z]*\n/,'')+'</code></pre>'}).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/\n/g,'<br>')}
  c.querySelectorAll('.pg-exb').forEach(function(b){b.onclick=function(){ta.value=b.textContent;ta.focus()}});
  ta.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();f.requestSubmit?f.requestSubmit():f.dispatchEvent(new Event('submit'))}});
  f.addEventListener('submit',function(e){e.preventDefault();var m=ta.value.trim();if(!m||btn.disabled)return;ta.value='';add('user',fmt(m));hist.push({role:'user',content:m});hist=hist.slice(-12);
   btn.disabled=true;var w=add('bot','<span class="sub">Thinking…</span>');
   J('/api/chat',{method:'POST',body:{mode:mode,messages:hist}}).then(function(r){btn.disabled=false;
    if(r.error){w.innerHTML='<span class="pg-err">'+H(r.error)+'</span>';hist.pop();return}
    var steps=(r.steps||[]).map(function(s){return'<div class="pg-step">🔧 called <code>'+H(s.tool)+'</code>('+H(JSON.stringify(s.args||{})).slice(0,120)+') → '+H(s.summary||'')+'</div>'}).join('');
    w.innerHTML=steps+fmt(r.reply||'');hist.push({role:'assistant',content:r.reply||''})}).catch(function(){btn.disabled=false;w.innerHTML='<span class="pg-err">Network error. Try again.</span>';hist.pop()})})})}
// community: upvotes + reviews
var cm=document.querySelector('[data-community]');
if(cm){var slug=cm.dataset.community,name=cm.dataset.name,body=cm.querySelector('.cm-body'),me=window.VSAuth||Promise.resolve(null);
 var USED={side:'Side project',client:'Client work',learning:'Learning',team:'Team / company'};
 function stars(n){var s='';for(var i=1;i<=5;i++)s+=i<=n?'★':'☆';return'<span class="cm-stars" aria-label="'+n+' out of 5">'+s+'</span>'}
 function login(){return'/login?next='+encodeURIComponent(location.pathname+'#reviews')}
 function render(d,u){var mine=null;(d.reviews||[]).forEach(function(r){if(r.mine)mine=r});
  var up='<div class="cm-up"><button type="button" class="cm-vote'+(d.voted?' on':'')+'" aria-pressed="'+(!!d.voted)+'">▲ '+(d.voted?'Upvoted':'Upvote')+'</button><span class="sub">'+(d.upvotes?d.upvotes+' upvote'+(d.upvotes>1?'s':'')+' from logged-in users':'No upvotes yet. Be the first.')+'</span></div>';
  var sum=d.count?(d.avg!=null?'<p class="cm-sum">'+stars(Math.round(d.avg))+' <b>'+d.avg.toFixed(1)+'</b> average from '+d.count+' reviews</p>':'<p class="sub">'+d.count+' review'+(d.count>1?'s':'')+'. An average is shown once there are 3 or more.</p>'):'<p class="sub">No reviews yet.</p>';
  var list=(d.reviews||[]).map(function(r){return'<article class="cm-rev"><div>'+stars(r.stars)+' <b>'+H(r.title)+'</b></div><p>'+H(r.body)+'</p><p class="sub">'+H(r.name)+(r.used_for&&USED[r.used_for]?' · '+USED[r.used_for]:'')+' · '+H((r.ts||'').slice(0,10))+(r.mine?' · your review':'')+'</p></article>'}).join('');
  var form=u?('<details class="cm-form"'+(mine?'':' open')+'><summary>'+(mine?'Edit your review':'Write a review of '+H(name))+'</summary><form class="g-form"><fieldset class="cm-rate"><legend>Your rating</legend>'
    +[5,4,3,2,1].map(function(n){return'<label><input type="radio" name="stars" value="'+n+'"'+(mine&&mine.stars==n?' checked':'')+' required> '+n+' ★</label>'}).join('')+'</fieldset>'
    +'<label>Title<input name="title" maxlength="80" required value="'+H(mine?mine.title:'')+'"></label><label>Your experience <span class="sub">(40–1500 characters)</span><textarea name="body" rows="4" minlength="40" maxlength="1500" required>'+H(mine?mine.body:'')+'</textarea></label>'
    +'<label>Used it for<select name="used_for">'+Object.keys(USED).map(function(k){return'<option value="'+k+'"'+(mine&&mine.used_for===k?' selected':'')+'>'+USED[k]+'</option>'}).join('')+'</select></label>'
    +'<button type="submit">'+(mine?'Update review':'Post review')+'</button>'+(mine?' <button type="button" class="btn-ghost cm-del">Delete my review</button>':'')+'<p class="g-msg" role="status"></p></form></details>')
   :'<p><a href="'+login()+'">Log in</a> or <a href="/signup?next='+encodeURIComponent(location.pathname+'#reviews')+'">create a free account</a> to upvote or review '+H(name)+'.</p>';
  body.innerHTML=up+sum+list+form;
  body.querySelector('.cm-vote').onclick=function(){if(!u){location.href=login();return}J('/api/community',{method:'POST',body:{action:d.voted?'unvote':'upvote',slug:slug}}).then(function(r){if(!r.error)load()})};
  var fm=body.querySelector('form');if(fm){var msg=fm.querySelector('.g-msg');fm.onsubmit=function(e){e.preventDefault();var o={action:'review',slug:slug};new FormData(fm).forEach(function(v,k){o[k]=v});
   if((o.body||'').trim().length<40){msg.textContent='Please write at least 40 characters.';return}
   J('/api/community',{method:'POST',body:o}).then(function(r){if(r.error)msg.textContent=r.error;else load()})};
   var del=fm.querySelector('.cm-del');if(del)del.onclick=function(){if(confirm('Delete your review?'))J('/api/community',{method:'POST',body:{action:'delete_review',slug:slug}}).then(function(){load()})}}}
 function load(){Promise.all([J('/api/community?slug='+encodeURIComponent(slug),{cache:'no-store'}),me]).then(function(a){if(a[0]._s!==200){body.innerHTML='<p class="sub">Reviews are unavailable right now.</p>';return}render(a[0],a[1])}).catch(function(){body.innerHTML='<p class="sub">Reviews are unavailable right now.</p>'})}
 load()}
// submit a tool
var sf=document.getElementById('submit-form');
if(sf){var sm=sf.querySelector('.g-msg');sf.addEventListener('submit',function(e){e.preventDefault();var o={};new FormData(sf).forEach(function(v,k){o[k]=v});
 if(!o.name||!o.url||!o.department||!o.best_for){sm.textContent='Please fill in the name, link, category and what it is best for.';return}
 var b=sf.querySelector('button[type=submit]');b.disabled=true;sm.textContent='Sending…';
 J('/api/submit',{method:'POST',body:o}).then(function(r){b.disabled=false;
  if(r.listed){sm.innerHTML='Already listed: <a href="'+H(r.listed)+'">'+H(r.listed)+'</a>';return}
  if(r.ok){sf.reset();sm.textContent='Thanks! Your submission is in the review queue (reference '+r.id+').';return}
  sm.textContent=r.error||'Could not submit. Try again later.'}).catch(function(){b.disabled=false;sm.textContent='Network error. Try again.'})})}
}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',init):init();
})();
