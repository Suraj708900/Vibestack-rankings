(function(){
  "use strict";
  var CARDS=[
    {slug:"klap",name:"Klap",use:"Turn a YouTube video into Shorts",logo:"/assets/logos/klap-tile-c97c555978f6.svg"},
    {slug:"lovable",name:"Lovable",use:"Turn an idea into an app",logo:"/assets/logos/lovable.png"},
    {slug:"10web",name:"10Web",use:"Build a website using AI",logo:"/assets/logos/10web.png"},
    {slug:"gamma",name:"Gamma",use:"Turn a prompt into a presentation",logo:"/assets/logos/gamma.png"},
    {slug:"heygen",name:"HeyGen",use:"Create a talking avatar video",logo:"/assets/logos/heygen.png"},
    {slug:"elevenlabs",name:"ElevenLabs",use:"Generate a voiceover in seconds",logo:"/assets/logos/elevenlabs.png"},
    {slug:"cursor",name:"Cursor",use:"Write and ship code faster",logo:"/assets/logos/cursor.png"},
    {slug:"n8n",name:"n8n",use:"Automate work across your apps",logo:"/assets/logos/n8n.png"}
  ];

  function currentSlug(){
    var m=location.pathname.match(/(?:^|\/)t\/([^/]+)\.html$/);
    return m?decodeURIComponent(m[1]):"";
  }

  function cardEl(c,dup){
    var a=document.createElement("a");
    a.className="auf-uc-card";
    a.href="/t/"+c.slug+".html";
    if(dup){a.setAttribute("data-dup","");a.setAttribute("tabindex","-1");a.setAttribute("aria-hidden","true")}
    if(c.logo){
      var img=document.createElement("img");
      img.className="auf-uc-logo";
      img.src=c.logo;img.alt="";img.width=40;img.height=40;
      img.onerror=function(){var s=document.createElement("span");s.className="auf-uc-mono";s.textContent=c.name.charAt(0);img.replaceWith(s)};
      a.appendChild(img);
    }else{
      var s=document.createElement("span");s.className="auf-uc-mono";s.textContent=c.name.charAt(0);a.appendChild(s);
    }
    var use=document.createElement("span");use.className="auf-uc-use";use.textContent=c.use;a.appendChild(use);
    var w=document.createElement("span");w.className="auf-uc-with";w.textContent="with "+c.name;a.appendChild(w);
    return a;
  }

  function place(section){
    var home=document.body&&document.body.getAttribute("data-page")==="home";
    var hero=document.querySelector(".auf-home-hero");
    if(home&&hero&&hero.parentNode){hero.parentNode.insertBefore(section,hero.nextSibling);return "after-hero"}
    var ft=document.querySelector("footer.ft")||document.querySelector("footer");
    if(ft&&ft.parentNode){ft.parentNode.insertBefore(section,ft);return "before-footer"}
    document.body.appendChild(section);
    return "before-body-end";
  }

  function init(){
    if(document.getElementById("auf-usecases"))return;
    var cur=currentSlug();
    var items=CARDS.filter(function(c){return c.slug!==cur});
    if(!items.length)return;
    var section=document.createElement("section");
    section.id="auf-usecases";
    section.className="auf-uc";
    section.setAttribute("aria-labelledby","auf-uc-title");
    var inner=document.createElement("div");inner.className="auf-uc-in";
    var h2=document.createElement("h2");h2.id="auf-uc-title";h2.className="auf-uc-title";h2.textContent="What can you do with AI?";
    var sub=document.createElement("p");sub.className="auf-uc-sub";sub.textContent="Real tools from the AIUseFlow directory. Open a card to read our page on that tool.";
    var view=document.createElement("div");view.className="auf-uc-viewport";
    var track=document.createElement("div");track.className="auf-uc-track";
    var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    items.forEach(function(c){track.appendChild(cardEl(c,false))});
    if(!reduce){items.forEach(function(c){track.appendChild(cardEl(c,true))})}
    view.appendChild(track);
    inner.appendChild(h2);inner.appendChild(sub);inner.appendChild(view);
    section.appendChild(inner);
    place(section);
    function pause(){view.classList.add("is-paused")}
    function resume(){view.classList.remove("is-paused")}
    view.addEventListener("touchstart",pause,{passive:true});
    view.addEventListener("touchend",resume,{passive:true});
    view.addEventListener("touchcancel",resume,{passive:true});
    view.addEventListener("pointerdown",function(e){if(e.pointerType==="touch")pause()});
  }

  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);
  else init();
})();
