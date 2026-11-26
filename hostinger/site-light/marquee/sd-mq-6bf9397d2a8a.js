/* AIUseFlow card rows: desktop auto-marquee, mobile/tablet infinite manual swipe. */
(function(){
  var DESK = window.matchMedia && matchMedia('(min-width: 1024px)');
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)');
  function isDesk(){ return !!(DESK && DESK.matches); }
  function reduce(){ return !!(RM && RM.matches); }
  function speed(){
    var t=document.querySelector('.mq-track');
    if(t){
      var d=parseFloat(getComputedStyle(t).animationDuration)||40;
      var w=t.scrollWidth/2;
      if(w>200&&d>0) return Math.max(25,Math.min(70,w/d));
    }
    return 40;
  }
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){
    es.forEach(function(e){ e.target.classList.toggle('sd-mq-off', !e.isIntersecting); });
  },{rootMargin:'100px'}):null;

  function origsOf(track){
    return [].slice.call(track.children).filter(function(c){ return !c.hasAttribute('data-sd-mq-clone'); });
  }
  function visOf(origs){
    return origs.filter(function(o){
      if(o.hasAttribute('hidden')) return false;
      var s=getComputedStyle(o);
      return s.display!=='none' && s.visibility!=='hidden';
    });
  }
  function clearClones(track){
    [].slice.call(track.querySelectorAll(':scope>[data-sd-mq-clone]')).forEach(function(c){ c.remove(); });
  }
  function stamp(c, kind){
    c.setAttribute('data-sd-mq-clone', kind||'');
    c.setAttribute('aria-hidden','true');
    c.setAttribute('inert','');
    c.removeAttribute('id');
    c.querySelectorAll('[id]').forEach(function(n){ n.removeAttribute('id'); });
    c.querySelectorAll('a,button,input,select,textarea,[tabindex]').forEach(function(n){ n.setAttribute('tabindex','-1'); });
  }
  function relLeft(el, root){
    var r=el.getBoundingClientRect(), b=root.getBoundingClientRect();
    return r.left - b.left + root.scrollLeft;
  }
  function setCardWidth(box){
    var gap=14, peek=56;
    var w=Math.round(box.clientWidth - gap - peek);
    if(w<220) w=Math.max(200, Math.round(box.clientWidth - 40));
    box.style.setProperty('--sd-mq-w', w+'px');
  }

  function buildDesktop(box, track, origs){
    box.classList.add('sd-mq');
    box.classList.remove('sd-mq-swipe');
    box.style.removeProperty('--sd-mq-w');
    box.style.scrollSnapType='';
    track.style.removeProperty('transform');
    clearClones(track);
    if(reduce()) return;
    origs.forEach(function(o){
      var c=o.cloneNode(true);
      stamp(c,'');
      track.appendChild(c);
    });
    var vis=visOf(origs), w=0;
    vis.forEach(function(o){
      var r=o.getBoundingClientRect();
      w+=r.width+(parseFloat(getComputedStyle(o).marginRight)||0);
    });
    track.style.setProperty('--sd-mq-dur', Math.max(12, w/speed()).toFixed(1)+'s');
  }

  function buildSwipe(box, track, origs){
    box.classList.add('sd-mq','sd-mq-swipe');
    track.style.removeProperty('--sd-mq-dur');
    clearClones(track);
    setCardWidth(box);
    var vis=visOf(origs);
    if(!vis.length){ box.__sdSetW=0; return; }
    var before=document.createDocumentFragment();
    var after=document.createDocumentFragment();
    vis.forEach(function(o){
      var b=o.cloneNode(true); stamp(b,'before'); before.appendChild(b);
      var a=o.cloneNode(true); stamp(a,'after'); after.appendChild(a);
    });
    track.insertBefore(before, track.firstChild);
    track.appendChild(after);
    var first=vis[0];
    var firstAfter=track.querySelector(':scope>[data-sd-mq-clone="after"]');
    if(!firstAfter){ box.__sdSetW=0; return; }
    var w=relLeft(firstAfter, box)-relLeft(first, box);
    box.__sdSetW=w;
    box.__sdAdj=1;
    box.style.scrollSnapType='none';
    box.scrollLeft=relLeft(first, box);
    box.offsetHeight;
    box.style.scrollSnapType='';
    box.__sdAdj=0;
  }

  function wrapScroll(box){
    if(box.__sdAdj || isDesk() || !box.__sdSetW) return;
    var w=box.__sdSetW;
    if(w<10) return;
    var x=box.scrollLeft;
    if(x>=w*2 || x<w){
      var wrapped=((x%w)+w)%w+w;
      if(Math.abs(wrapped-x)<0.5) return;
      box.__sdAdj=1;
      box.style.scrollSnapType='none';
      box.scrollLeft=wrapped;
      box.offsetHeight;
      box.style.scrollSnapType='';
      box.__sdAdj=0;
    }
  }

  function setup(box){
    if(box.__sdmq) return;
    box.__sdmq=1;
    var track=box.querySelector(':scope>.sd-mq-track');
    if(!track){
      track=document.createElement('div');
      track.className='sd-mq-track';
      while(box.firstChild) track.appendChild(box.firstChild);
      box.appendChild(track);
    }
    var t, mo, raf;
    function rebuild(){
      if(mo) mo.disconnect();
      var origs=origsOf(track);
      if(isDesk()) buildDesktop(box, track, origs);
      else buildSwipe(box, track, origs);
      obs();
    }
    mo=new MutationObserver(function(){
      clearTimeout(t);
      t=setTimeout(function(){ rebuild(); }, 400);
    });
    function obs(){
      origsOf(track).forEach(function(o){
        mo.observe(o,{attributes:true,attributeFilter:['class','hidden','style'],childList:true,subtree:true});
      });
      mo.observe(box,{attributes:true,attributeFilter:['class']});
    }
    rebuild();
    box.__sdWrap=function(){ wrapScroll(box); };
    var rt;
    addEventListener('resize', function(){ clearTimeout(rt); rt=setTimeout(rebuild, 300); }, {passive:true});
    if(DESK && DESK.addEventListener) DESK.addEventListener('change', rebuild);
    function onScroll(){
      if(isDesk()) return;
      if(raf) return;
      raf=requestAnimationFrame(function(){ raf=0; wrapScroll(box); });
    }
    box.addEventListener('scroll', onScroll, {passive:true});
    box.addEventListener('scrollend', function(){ if(!isDesk()) wrapScroll(box); }, {passive:true});
    var pt;
    box.addEventListener('touchstart', function(){
      if(isDesk()){ clearTimeout(pt); box.classList.add('sd-mq-hold'); }
    }, {passive:true});
    box.addEventListener('touchend', function(){
      if(isDesk()){ clearTimeout(pt); pt=setTimeout(function(){ box.classList.remove('sd-mq-hold'); }, 2500); }
      else wrapScroll(box);
    }, {passive:true});
    var more=box.parentElement && box.parentElement.querySelector('[data-show-more]');
    if(more) more.addEventListener('click', function(){ setTimeout(rebuild, 50); });
    if(io) io.observe(box);
  }

  function init(){ document.querySelectorAll('[data-sd-mq]').forEach(setup); }
  if(document.readyState==='complete') setTimeout(init, 300);
  else addEventListener('load', function(){ setTimeout(init, 300); });
})();
