/* AIUseFlow card rows: infinite auto-scroll + drag at all widths. Pause only while dragging. */
(function(){
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)');
  function reduce(){ return !!(RM && RM.matches); }
  var PX = 42; /* px per second */
  var RESUME = 500;
  var THRESH = 8;
  var rows = [];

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
    if(window.innerWidth>=1024){
      box.style.removeProperty('--sd-mq-w');
      return;
    }
    var w=Math.round(box.clientWidth - 14 - 56);
    if(w<220) w=Math.max(200, Math.round(box.clientWidth - 40));
    box.style.setProperty('--sd-mq-w', w+'px');
  }
  function wrap(st){
    var box=st.box, w=st.setW;
    if(!w || box.__sdAdj) return;
    var x=box.scrollLeft;
    if(x>=w*2 || x<w){
      var wrapped=((x%w)+w)%w+w;
      if(Math.abs(wrapped-x)<0.5) return;
      box.__sdAdj=1;
      box.scrollLeft=wrapped;
      box.__sdAdj=0;
    }
  }

  function build(st){
    var box=st.box, track=st.track;
    box.classList.add('sd-mq');
    clearClones(track);
    setCardWidth(box);
    var origs=origsOf(track);
    var vis=visOf(origs);
    if(!vis.length){ st.setW=0; return; }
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
    if(!firstAfter){ st.setW=0; return; }
    var w=relLeft(firstAfter, box)-relLeft(first, box);
    st.setW=w;
    box.__sdSetW=w;
    box.__sdAdj=1;
    box.scrollLeft=relLeft(first, box);
    box.__sdAdj=0;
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
    var st={box:box, track:track, setW:0, hold:false, pauseUntil:0, suppressClick:false, autoAt:0};
    var t, mo;
    function rebuild(){
      if(mo) mo.disconnect();
      build(st);
      obs();
    }
    mo=new MutationObserver(function(muts){
      var need=false;
      for(var i=0;i<muts.length;i++){
        var m=muts[i];
        if(m.target===box && m.attributeName==='class'){
          var was=m.oldValue||'';
          if(box.classList.contains('expanded')!==(/expanded/.test(was))) need=true;
        } else need=true;
      }
      if(!need) return;
      clearTimeout(t);
      t=setTimeout(rebuild, 400);
    });
    function obs(){
      origsOf(track).forEach(function(o){
        mo.observe(o,{attributes:true,attributeFilter:['class','hidden','style'],childList:true,subtree:true});
      });
      mo.observe(box,{attributes:true,attributeFilter:['class'],attributeOldValue:true});
    }
    rebuild();

    var pid=null, x0=0, s0=0, dragged=false;
    box.addEventListener('pointerdown', function(e){
      if(e.pointerType==='mouse' && e.button!==0) return;
      pid=e.pointerId; x0=e.clientX; s0=box.scrollLeft; dragged=false;
      st.hold=true;
      box.classList.add('sd-mq-hold');
    });
    box.addEventListener('pointermove', function(e){
      if(pid!==e.pointerId) return;
      var dx=e.clientX-x0;
      if(!dragged && Math.abs(dx)>THRESH){
        dragged=true;
        try{ box.setPointerCapture(pid); }catch(err){}
      }
      if(!dragged) return;
      if(e.cancelable) e.preventDefault();
      box.__sdAdj=1;
      box.scrollLeft=s0-dx;
      box.__sdAdj=0;
      wrap(st);
    }, {passive:false});
    function pend(e){
      if(pid!==e.pointerId) return;
      pid=null;
      st.hold=false;
      box.classList.remove('sd-mq-hold');
      st.pauseUntil=performance.now()+RESUME;
      if(dragged) st.suppressClick=true;
      dragged=false;
    }
    box.addEventListener('pointerup', pend);
    box.addEventListener('pointercancel', pend);
    box.addEventListener('click', function(e){
      if(!st.suppressClick) return;
      e.preventDefault();
      e.stopPropagation();
      st.suppressClick=false;
    }, true);

    box.addEventListener('wheel', function(e){
      var dx=e.deltaX;
      if(e.shiftKey && Math.abs(e.deltaY)>Math.abs(dx)) dx=e.deltaY;
      if(!dx) return;
      if(e.cancelable) e.preventDefault();
      st.pauseUntil=performance.now()+RESUME;
      box.__sdAdj=1;
      box.scrollLeft+=dx;
      box.__sdAdj=0;
      wrap(st);
    }, {passive:false});

    box.addEventListener('scroll', function(){
      if(box.__sdAdj || st.hold) return;
      if(performance.now()-st.autoAt<50){ wrap(st); return; }
      st.pauseUntil=performance.now()+RESUME;
      wrap(st);
    }, {passive:true});

    var more=box.parentElement && box.parentElement.querySelector('[data-show-more]');
    if(more) more.addEventListener('click', function(){ setTimeout(rebuild, 50); });
    var rt;
    addEventListener('resize', function(){ clearTimeout(rt); rt=setTimeout(rebuild, 300); }, {passive:true});
    box.__sdWrap=function(){ wrap(st); };
    box.__sdState=st;
    rows.push(st);
  }

  var last=0;
  function tick(now){
    if(!last) last=now;
    var dt=Math.min(48, now-last);
    last=now;
    if(!reduce()){
      for(var i=0;i<rows.length;i++){
        var st=rows[i];
        if(!st.setW || st.hold || now<st.pauseUntil) continue;
        st.autoAt=now;
        st.box.__sdAdj=1;
        st.box.scrollLeft+=PX*dt/1000;
        st.box.__sdAdj=0;
        wrap(st);
      }
    }
    requestAnimationFrame(tick);
  }

  function init(){
    document.querySelectorAll('[data-sd-mq]').forEach(setup);
    requestAnimationFrame(tick);
  }
  if(document.readyState==='complete') setTimeout(init, 300);
  else addEventListener('load', function(){ setTimeout(init, 300); });
})();
