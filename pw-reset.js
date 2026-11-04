/* Forgot / reset password pages. Talks to /api/auth/forgot and /api/auth/reset. */
(function(){
function post(u,b){return fetch(u,{method:'POST',credentials:'same-origin',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json().catch(function(){return{}}).then(function(j){j._s=r.status;return j})}).catch(function(){return{error:'Network error. Please try again.'}})}
function wire(id,fn){var f=document.getElementById(id);if(!f)return;var msg=f.querySelector('.af-msg'),ok=f.querySelector('.af-ok'),btn=f.querySelector('button');
 f.addEventListener('submit',function(e){e.preventDefault();msg.textContent='';ok.textContent='';btn.disabled=true;fn(f).then(function(r){btn.disabled=!!(r&&r.done);if(r&&r.done)return;if(r&&r.error)msg.textContent=r.error;else if(r&&r.message){ok.textContent=r.message}})})}
wire('forgot-form',function(f){var e=f.email.value.trim();if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e))return Promise.resolve({error:'Please enter a valid email.'});return post('/api/auth/forgot',{email:e})});
var tok=null,m=location.hash.match(/[#&]t=([A-Za-z0-9_-]{40,60})/);
if(m){tok=m[1];try{history.replaceState(null,'',location.pathname)}catch(e){}}
var rf=document.getElementById('reset-form');
if(rf&&!tok){rf.querySelector('.af-msg').textContent='This reset link is incomplete or invalid. Request a new one.';rf.querySelector('button').disabled=true}
wire('reset-form',function(f){var p=f.password.value,c=f.confirm.value;if(p.length<8||p.length>200)return Promise.resolve({error:'Password must be 8 to 200 characters.'});if(p!==c)return Promise.resolve({error:'Passwords do not match.'});
 return post('/api/auth/reset',{token:tok,password:p,confirm:c}).then(function(r){if(r.ok){f.password.value='';f.confirm.value='';f.querySelector('.af-ok').innerHTML='';var a=document.createElement('a');a.href='/login';a.textContent='Log in now';var s=f.querySelector('.af-ok');s.textContent=r.message+' ';s.appendChild(a);return{done:true}}return r})});
})();
