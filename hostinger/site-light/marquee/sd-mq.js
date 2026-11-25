/* AIUseFlow shared card marquee (preview). Seamless loop: originals + aria-hidden inert copy, transform-only. */
(function(){
  var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)');
  function speed(){var t=document.querySelector('.mq-track');if(t){var d=parseFloat(getComputedStyle(t).animationDuration)||40;var w=t.scrollWidth/2;if(w>200&&d>0)return Math.max(25,Math.min(70,w/d));}return 40;}
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('sd-mq-off',!e.isIntersecting);});},{rootMargin:'100px'}):null;
  function setup(box){
    if(box.__sdmq)return;box.__sdmq=1;
    var track=document.createElement('div');track.className='sd-mq-track';
    while(box.firstChild)track.appendChild(box.firstChild);
    box.appendChild(track);box.classList.add('sd-mq');
    var origs=[].slice.call(track.children),t=0;
    function build(){
      [].slice.call(track.querySelectorAll(':scope>[data-sd-mq-clone]')).forEach(function(c){c.remove();});
      origs.forEach(function(o){var c=o.cloneNode(true);c.setAttribute('data-sd-mq-clone','');c.setAttribute('aria-hidden','true');c.setAttribute('inert','');c.removeAttribute('id');
        c.querySelectorAll('[id]').forEach(function(n){n.removeAttribute('id');});
        c.querySelectorAll('a,button,input,select,textarea,[tabindex]').forEach(function(n){n.setAttribute('tabindex','-1');});
        track.appendChild(c);});
      var w=0;origs.forEach(function(o){if(o.offsetParent!==null||getComputedStyle(o).display!=='none'){var r=o.getBoundingClientRect();w+=r.width+(parseFloat(getComputedStyle(o).marginRight)||0);}});
      track.style.setProperty('--sd-mq-dur',Math.max(12,w/speed()).toFixed(1)+'s');
    }
    build();
    var mo=new MutationObserver(function(){clearTimeout(t);t=setTimeout(function(){mo.disconnect();build();obs();},400);});
    function obs(){origs.forEach(function(o){mo.observe(o,{attributes:true,attributeFilter:['class','hidden','style'],childList:true,subtree:true});});}
    obs();
    var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(build,300);},{passive:true});
    var pt;box.addEventListener('touchstart',function(){clearTimeout(pt);box.classList.add('sd-mq-hold');},{passive:true});
    box.addEventListener('touchend',function(){clearTimeout(pt);pt=setTimeout(function(){box.classList.remove('sd-mq-hold');},2500);},{passive:true});
    if(io)io.observe(box);
  }
  function init(){document.querySelectorAll('[data-sd-mq]').forEach(setup);}
  if(document.readyState==='complete')setTimeout(init,300);else addEventListener('load',function(){setTimeout(init,300);});
})();
