/* AIUseFlow homepage AI Playground widget. Same API contract as the full /ai-playground (growth.js):
   GET /api/chat -> {enabled}; POST /api/chat {mode:'chat'|'agent', messages:[{role,content}]} -> {reply, steps} | {error}.
   Server enforces per-IP limits (20/hour, 60/day) and a site-wide daily cap. Prompts are not stored. */
(function(){
var root=document.querySelector('[data-hp]');if(!root)return;
var CHIPS={chat:['Explain MCP (Model Context Protocol) for AI agents in two sentences','Write a Supabase row-level security policy for a todos table','Give me 3 names for a vibe-coding app','Which database should I use for a SaaS MVP?'],
 agent:['Which free LLM API has the most generous limits?','Find open-source alternatives to Cursor','What does Groq\u2019s free tier include?','What is 18% of 2499?']};
var HELLO={chat:'Hi! Ask me a coding or product question, or tap an example below. Answers come from an open-weight model on Groq.',
 agent:'Agent mode: I can call three read-only tools (search this site, look up checked free-API limits, calculator). Each tool call shows up as a step.'};
var log=root.querySelector('.hpg-log'),f=root.querySelector('form'),ta=f.querySelector('textarea'),btn=f.querySelector('button[type=submit]'),chips=root.querySelector('.hpg-chips'),
 st=root.querySelector('.hpg-st'),off=root.querySelector('.hpg-off'),modes=[].slice.call(root.querySelectorAll('.hpg-modes [data-mode]')),mode='chat',hist=[],busy=false;
function H(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function fmt(t){return H(t).replace(/```([\s\S]*?)```/g,function(_,x){return'<pre><code>'+x.replace(/^[a-z]*\n/,'')+'</code></pre>'}).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/\n/g,'<br>')}
function J(u,o){o=o||{};o.credentials='same-origin';if(o.body&&typeof o.body!=='string'){o.headers={'Content-Type':'application/json'};o.body=JSON.stringify(o.body)}
 return fetch(u,o).then(function(r){return r.json().catch(function(){return{}}).then(function(j){j._s=r.status;return j})})}
function add(role,html){var d=document.createElement('div');d.className='pg-m pg-'+role;d.innerHTML=html;log.appendChild(d);log.scrollTop=log.scrollHeight;return d}
function reset(){log.innerHTML='';hist=[];add('bot',H(HELLO[mode]));chips.innerHTML=CHIPS[mode].map(function(c){return'<button type="button">'+H(c)+'</button>'}).join('')}
function setMode(m){if(busy||m===mode)return;mode=m;modes.forEach(function(b){b.setAttribute('aria-selected',b.dataset.mode===m)});root.dataset.mode=m;reset()}
modes.forEach(function(b){b.addEventListener('click',function(){setMode(b.dataset.mode)})});
chips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||busy)return;ta.value=b.textContent;send()});
ta.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();send()}});
ta.addEventListener('input',function(){ta.style.height='auto';ta.style.height=Math.min(ta.scrollHeight,160)+'px'});
f.addEventListener('submit',function(e){e.preventDefault();send()});
document.querySelectorAll('[data-hp-start]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();root.scrollIntoView({behavior:'smooth',block:'nearest'});ta.focus({preventScroll:true})})});
function ask(n){return J('/api/chat',{method:'POST',body:{mode:mode,messages:hist}}).then(function(r){return(!r.error&&!String(r.reply||'').trim()&&n<1)?ask(n+1):r})} // one silent retry: the open model occasionally returns an empty message
function send(){var m=ta.value.trim();if(!m||busy)return;ta.value='';ta.style.height='';add('user',fmt(m));hist.push({role:'user',content:m});hist=hist.slice(-12);
 busy=true;btn.disabled=true;var w=add('bot','<span class="hpg-typing" aria-label="Thinking"><i></i><i></i><i></i></span>');
 if(window.gtag)try{gtag('event','home_playground_send',{mode:mode})}catch(_){}
 ask(0).then(function(r){
   if(!r.error&&!String(r.reply||'').trim())r.error='The model returned an empty answer. Please try again or rephrase.';
   if(r.error){w.innerHTML='<span class="pg-err">'+H(r.error)+'</span>';hist.pop();return}
   var steps=(r.steps||[]).map(function(s){return'<div class="pg-step">\uD83D\uDD27 called <code>'+H(s.tool)+'</code>('+H(JSON.stringify(s.args||{})).slice(0,120)+') \u2192 '+H(s.summary||'')+'</div>'}).join('');
   w.innerHTML=steps+fmt(r.reply||'');hist.push({role:'assistant',content:r.reply||''});
   if(hist.length===2)w.insertAdjacentHTML('beforeend','<div class="hpg-more">Want image, voice and OCR tools too? <a href="/ai-playground">Open the full playground \u2192</a></div>');
   log.scrollTop=log.scrollHeight})
 .catch(function(){w.innerHTML='<span class="pg-err">Network error. Try again.</span>';hist.pop()})
 .then(function(){busy=false;btn.disabled=false})}
reset();
J('/api/chat',{cache:'no-store'}).then(function(s){if(s.enabled){st.dataset.on='';st.textContent='Online';return}
 st.textContent='Offline';off.hidden=false;f.hidden=true;chips.hidden=true}).catch(function(){st.textContent='Offline'});
})();
