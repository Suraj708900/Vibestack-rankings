/* AIUseFlow AI Studio (preview). Talks only to same-origin /api/ai; no keys in the browser. History lives in this tab only (sessionStorage). */
(function(){
function H(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function J(u,o){o=o||{};var h={'Accept':'application/json'};if(o.body){h['Content-Type']='application/json';o.body=JSON.stringify(o.body)}o.headers=h;o.credentials='same-origin';
 return fetch(u,o).then(function(r){return r.json().catch(function(){return{}}).then(function(j){j._s=r.status;return j})})}
function inline(t){return t.replace(/`([^`\n]+)`/g,'<code>$1</code>').replace(/\*\*([^*\n]+)\*\*/g,'<b>$1</b>').replace(/\n/g,'<br>')}
function fmt(t){var out='',re=/```([\w+#.-]*)\n?([\s\S]*?)(```|$)/g,last=0,m;
 while((m=re.exec(t))){out+=inline(H(t.slice(last,m.index)));out+='<div class="ai-code">'+(m[1]?'<span class="ai-lang">'+H(m[1])+'</span>':'')+'<button type="button" class="ai-copy">Copy</button><pre><code>'+H(m[2].replace(/\n$/,''))+'</code></pre></div>';last=re.lastIndex;if(!m[0])break}
 return out+inline(H(t.slice(last)))}
function extractHtml(t){var m=/```html\s*\n?([\s\S]*?)```/i.exec(t)||/```\s*\n?(<!doctype[\s\S]*?)```/i.exec(t);if(m)return m[1].trim();var i=t.search(/<!doctype html|<html/i);return i>=0?t.slice(i).trim():''}
document.addEventListener('click',function(e){var b=e.target.closest('.ai-copy');if(!b)return;var c=b.parentNode.querySelector('code');
 (navigator.clipboard?navigator.clipboard.writeText(c.textContent):Promise.reject()).then(function(){b.textContent='Copied ✓';setTimeout(function(){b.textContent='Copy'},1500)},function(){b.textContent='Select & copy'})});
var NEXT=encodeURIComponent(location.pathname);
document.querySelectorAll('.ai-app').forEach(function(app){
 var tool=app.dataset.tool||'chat',log=app.querySelector('.ai-log'),f=app.querySelector('form'),ta=f.querySelector('textarea'),btn=f.querySelector('.ai-btn'),sel=app.querySelector('select'),
  badge=app.querySelector('.ai-badge'),note=app.querySelector('.ai-gate'),SK='aiuf_'+tool+'_hist',hist=[],info={models:[],user:null};
 try{hist=JSON.parse(sessionStorage.getItem(SK)||'[]')}catch(e){hist=[]}
 function save(){try{sessionStorage.setItem(SK,JSON.stringify(hist.slice(-16)))}catch(e){}}
 function add(role,html){var d=document.createElement('div');d.className='ai-m ai-'+role;d.innerHTML=html;log.appendChild(d);log.scrollTop=log.scrollHeight;return d}
 function cur(){var k=sel.value;return info.models.filter(function(m){return m.key===k})[0]||null}
 function gate(){var m=cur();if(!m)return;badge.textContent=m.tier==='pro'?'Premium · login':'Free';badge.className='ai-badge'+(m.tier==='pro'?' pro':'');
  if(m.login&&!info.user){note.hidden=false;note.innerHTML='🔒 <b>'+H(m.label)+'</b> needs a free account. <a href="/login?next='+NEXT+'">Log in</a> or <a href="/signup?next='+NEXT+'">sign up</a> — free model works without login. <span lang="hi">लॉग इन करें या मुफ़्त मॉडल चुनें।</span>'}
  else if(info.user&&m.tier==='pro'){note.hidden=false;note.textContent='Logged in as '+info.user.name+' · premium requests today: '+(info.user.used_today||0)+' / '+info.limits.user_day}else note.hidden=true}
 if(tool!=='site')hist.forEach(function(h){add(h.role==='user'?'user':'bot',h.role==='user'?H(h.content).replace(/\n/g,'<br>'):fmt(h.content))});
 app.querySelectorAll('.ai-ex button').forEach(function(b){b.onclick=function(){ta.value=b.textContent;ta.focus()}});
 var clr=app.querySelector('.ai-clear');if(clr)clr.onclick=function(){hist=[];save();log.innerHTML=''};
 ta.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey&&tool!=='site'){e.preventDefault();f.requestSubmit?f.requestSubmit():f.dispatchEvent(new Event('submit'))}});
 J('/api/ai',{cache:'no-store'}).then(function(s){info=s;info.limits=s.limits||{};if(!s.enabled){note.hidden=false;note.textContent='Coming soon. / जल्द आ रहा है।';btn.disabled=true;return}
  var pref=null;try{pref=localStorage.getItem('aiuf_model_'+tool)}catch(e){}
  sel.innerHTML=s.models.map(function(m){return'<option value="'+H(m.key)+'">'+H(m.label)+(m.tier==='pro'?' ★':'')+'</option>'}).join('');
  var def=s.models.filter(function(m){return m.key===pref})[0]||(s.user?s.models.filter(function(m){return m.tier==='pro'})[0]:null)||s.models.filter(function(m){return m.tier==='free'})[0]||s.models[0];
  if(def)sel.value=def.key;gate()}).catch(function(){note.hidden=false;note.textContent='Could not load models. Refresh the page.'});
 sel.onchange=function(){try{localStorage.setItem('aiuf_model_'+tool,sel.value)}catch(e){}gate()};
 f.addEventListener('submit',function(e){e.preventDefault();var msg=ta.value.trim(),m=cur();if(!msg||btn.disabled)return;
  if(m&&m.login&&!info.user){gate();return}
  var send=tool==='site'?[{role:'user',content:msg}]:hist.concat([{role:'user',content:msg}]).slice(-16);
  if(tool!=='site'){add('user',H(msg).replace(/\n/g,'<br>'));ta.value=''}
  btn.disabled=true;var w=add('bot','<span class="ai-note">'+(tool==='site'?'Building your page… / पेज बन रहा है…':'Thinking… / सोच रहा है…')+'</span>');
  J('/api/ai',{method:'POST',body:{tool:tool,model:sel.value,messages:send}}).then(function(r){btn.disabled=false;
   if(r.error){w.innerHTML='<span class="ai-err">'+H(r.error)+'</span>'+(r.login?' <a href="/login?next='+NEXT+'">Log in</a>':'');return}
   var meta='<div class="ai-meta">'+H(r.label||r.model)+(r.fallback?' · premium model unavailable, answered by the free model':'')+(r.provider==='mock'?' · test mode':'')+'</div>';
   if(tool==='site'){var html=extractHtml(r.reply||'');if(!html){w.innerHTML='<span class="ai-err">No HTML came back. Try rephrasing.</span>'+meta;return}
    w.innerHTML='Done ✓ Your page is below.'+meta;app.dispatchEvent(new CustomEvent('ai:html',{detail:html}));return}
   hist=send.concat([{role:'assistant',content:r.reply||''}]);save();w.innerHTML=fmt(r.reply||'')+meta;
   if(info.user&&r.provider==='aiqana'&&!r.fallback){info.user.used_today=(info.user.used_today||0)+1;gate()}
  }).catch(function(){btn.disabled=false;w.innerHTML='<span class="ai-err">Network error. Try again.</span>'})});
 if(tool==='site'){var pv=app.querySelector('.ai-preview'),fr=pv.querySelector('iframe'),dl=app.querySelector('.ai-dl'),src=app.querySelector('.ai-src'),cur_html='';
  app.addEventListener('ai:html',function(e){cur_html=e.detail;fr.srcdoc=cur_html;pv.hidden=false;app.querySelector('.ai-ptools').hidden=false;src.querySelector('code').textContent=cur_html;pv.scrollIntoView({behavior:'smooth',block:'start'})});
  dl.onclick=function(){if(!cur_html)return;var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([cur_html],{type:'text/html'}));a.download='aiuseflow-site.html';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)};
  app.querySelector('.ai-tsrc').onclick=function(){src.hidden=!src.hidden}}
});
})();
