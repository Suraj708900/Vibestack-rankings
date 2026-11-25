var state={site:null,page:"home",view:"desktop",source:"description",level:"auto"};
function examples(){
  return [
    {label:"A simple bakery in Pune",text:"A simple bakery in Pune called Sweet Crust, with a menu, about and contact pages."},
    {label:"A premium law firm",text:"A premium luxury law firm in Mumbai called North & Lane. Elegant, high-end. Pages: about, services and contact."},
    {label:"Photographer with gallery",text:"A photographer portfolio called Mira Kapoor Studio in Jaipur, with a gallery and pricing, plus about and contact."},
    {label:"SaaS landing, dark style",text:"A SaaS landing page in a dark modern style called Clearpath, with features, pricing and contact."}
  ];
}
function chip(id,label){
  var on=id==="description"?' aria-pressed="true"':' aria-pressed="false"';
  return '<button type="button" class="auf-sb-chip" data-source="'+id+'"'+on+">"+esc(label)+"</button>";
}
function syncSource(root){
  $$(".auf-sb-sources .auf-sb-chip",root).forEach(function(b){
    var on=b.getAttribute("data-source")===state.source;
    b.setAttribute("aria-pressed",on?"true":"false");
    b.classList.toggle("is-on",on);
  });
  var soc=$("#auf-sb-social",root);
  if(soc) soc.hidden=state.source!=="social";
  var ta=$("#auf-sb-prompt",root);
  if(!ta) return;
  if(state.source==="blank") ta.placeholder="Optional: add a short description, or generate a blank starter layout.";
  else if(state.source==="social") ta.placeholder="Optional: add a description to go with the handle. We still will not fetch a profile.";
  else ta.placeholder="Describe the website you want… e.g. a simple bakery in Pune called Sweet Crust, with a menu and contact page.";
}
function mount(root){
  if(!root) return;
  root.innerHTML='<div class="auf-sb-inner">'+
    '<p class="auf-sb-eyebrow">Instant layout preview</p>'+
    '<h2 id="auf-sb-title">Describe the website you want</h2>'+
    '<p class="auf-sb-lead">This is an instant layout preview, not a live AI website builder and not a published site. It reads the pages, style and words in your prompt and assembles a layout in your browser. Nothing is sent to a paid API.</p>'+
    '<div class="auf-sb-sources" role="group" aria-label="Source">'+
      chip("blank","Blank")+chip("description","From a description")+chip("social","From a social profile")+
    "</div>"+
    '<div class="auf-sb-social" id="auf-sb-social" hidden><label for="auf-sb-handle">Profile handle or URL</label><input id="auf-sb-handle" type="text" placeholder="@studio or instagram.com/studio" autocomplete="off"><p class="auf-sb-hint">Import coming soon. We only use the name you type. We do not fetch Instagram, Facebook or any other profile.</p></div>'+
    '<div class="auf-sb-row"><div class="auf-sb-level" role="group" aria-label="Finish level">'+
      '<button type="button" data-level="auto" aria-pressed="true">Auto</button>'+
      '<button type="button" data-level="simple" aria-pressed="false">Simple</button>'+
      '<button type="button" data-level="premium" aria-pressed="false">Premium</button>'+
    '</div><p class="auf-sb-hint" style="margin:0">Auto reads words like premium, luxury or high-end. Premium adds glass cards, a richer hero, sticky nav and motion (reduced if you prefer less motion).</p></div>'+
    '<div class="auf-sb-box"><textarea id="auf-sb-prompt" placeholder="Describe the website you want… e.g. a simple bakery in Pune called Sweet Crust, with a menu and contact page."></textarea><button type="button" class="auf-sb-go" id="auf-sb-go">Generate preview</button></div>'+
    '<div class="auf-sb-examples" id="auf-sb-ex"></div>'+
    '<p class="auf-sb-status" id="auf-sb-status" role="status"></p>'+
    '<div class="auf-sb-stage" id="auf-sb-stage" hidden></div>'+
  "</div>";
  var ex=$("#auf-sb-ex",root);
  examples().forEach(function(e){
    var b=document.createElement("button");
    b.type="button"; b.className="auf-sb-ex"; b.textContent=e.label;
    b.addEventListener("click",function(){ $("#auf-sb-prompt",root).value=e.text; state.source="description"; syncSource(root); });
    ex.appendChild(b);
  });
  $$(".auf-sb-sources .auf-sb-chip",root).forEach(function(btn){
    btn.addEventListener("click",function(){ state.source=btn.getAttribute("data-source"); syncSource(root); });
  });
  $$("[data-level]",root).forEach(function(btn){
    btn.addEventListener("click",function(){
      state.level=btn.getAttribute("data-level");
      $$("[data-level]",root).forEach(function(b){b.setAttribute("aria-pressed", b===btn?"true":"false");});
    });
  });
  $("#auf-sb-go",root).addEventListener("click",function(){ generate(root); });
  syncSource(root);
}
function generate(root){
  var prompt=$("#auf-sb-prompt",root).value;
  var handle=($("#auf-sb-handle",root)&&$("#auf-sb-handle",root).value)||"";
  if(state.source==="social"&&!handle.trim()&&!prompt.trim()){
    $("#auf-sb-status",root).textContent="Add a handle or URL (we only use the name) or write a short description.";
    return;
  }
  var level=state.level==="auto"?undefined:state.level;
  state.site=buildSite({prompt:prompt,source:state.source,handle:handle,level:level});
  state.page="home";
  renderStage(root,true);
  var site=state.site;
  $("#auf-sb-status",root).textContent="Preview ready — "+site.name+" · "+site.pages.length+" pages · "+site.level+" "+site.style+" layout. This is still a template preview, not a live site.";
}
function renderStage(root,animate){
  var site=state.site; if(!site) return;
  var stage=$("#auf-sb-stage",root);
  stage.hidden=false;
  var tools=site.tools.map(function(t){return '<li><a href="'+esc(t.href)+'"><b>'+esc(t.name)+"</b><span>"+esc(t.blurb)+"</span></a></li>";}).join("");
  var builders=TOOLS.builders.slice(0,4).map(function(t){return '<a class="auf-sb-real" href="/t/'+t.slug+'.html">'+esc(t.name)+"</a>";}).join("");
  stage.innerHTML=
    '<div class="auf-sb-toolbar">'+
      '<div class="auf-sb-tog" role="group" aria-label="Preview size">'+
        '<button type="button" data-view="desktop" aria-pressed="'+(state.view==="desktop"?"true":"false")+'">Desktop</button>'+
        '<button type="button" data-view="mobile" aria-pressed="'+(state.view==="mobile"?"true":"false")+'">Mobile</button>'+
      "</div>"+
      '<button type="button" id="auf-sb-regen">Regenerate</button>'+
      '<button type="button" id="auf-sb-edit">Edit prompt</button>'+
    "</div>"+
    '<div class="auf-sb-framewrap"><div class="auf-sb-frame '+(state.view==="mobile"?"is-mobile":"")+'" id="auf-sb-frame">'+
      '<div class="auf-sb-chrome"><span class="auf-sb-dots" aria-hidden="true"><i></i><i></i><i></i></span><div class="auf-sb-url">layout-preview / '+esc(site.name)+' / '+(PAGE_BY_ID[state.page]?PAGE_BY_ID[state.page].file:"")+'</div><span class="auf-sb-chrome-title">'+esc(pageTitle(site,state.page))+"</span></div>"+
      '<div class="auf-sb-tabs" id="auf-sb-tabs"></div>'+
      '<div class="auf-sb-screen" id="auf-sb-screen"></div>'+
    "</div></div>"+
    '<div class="auf-sb-panels">'+
      '<div class="auf-sb-panel" id="auf-sb-editor"></div>'+
      '<div class="auf-sb-panel" id="auf-sb-seo"></div>'+
    "</div>"+
    '<div class="auf-sb-tools"><h3>Recommended AIUseFlow tools for this site</h3><p>Real listings from our directory. These open the tool pages on this site.</p><ul class="auf-sb-tlist">'+tools+"</ul>"+
      '<div class="auf-sb-realrow"><span>Build it for real — open a builder in our directory:</span>'+builders+"</div></div>";
  paintTabs(root);
  paintScreen(root,animate);
  paintEditor(root);
  paintSeo(root);
  $$("[data-view]",stage).forEach(function(b){
    b.addEventListener("click",function(){
      state.view=b.getAttribute("data-view");
      $$("[data-view]",stage).forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});
      var fr=$("#auf-sb-frame",root);
      fr.classList.toggle("is-mobile",state.view==="mobile");
    });
  });
  $("#auf-sb-regen",stage).addEventListener("click",function(){ generate(root); });
  $("#auf-sb-edit",stage).addEventListener("click",function(){
    var ta=$("#auf-sb-prompt",root); ta.focus(); ta.select();
    root.scrollIntoView({behavior:reduceMotion()?"auto":"smooth",block:"start"});
  });
}
function paintTabs(root){
  var tabs=$("#auf-sb-tabs",root); if(!tabs||!state.site) return;
  tabs.innerHTML=state.site.pages.map(function(id){
    var p=PAGE_BY_ID[id]; var sel=id===state.page?' aria-selected="true"':' aria-selected="false"';
    return '<button type="button" data-tab="'+esc(id)+'"'+sel+">"+esc(p?p.label:id)+"</button>";
  }).join("");
  $$("[data-tab]",tabs).forEach(function(b){
    b.addEventListener("click",function(){ state.page=b.getAttribute("data-tab"); paintTabs(root); paintScreen(root,false); refreshChrome(root); });
  });
}
function refreshChrome(root){
  var site=state.site; if(!site) return;
  var url=$(".auf-sb-url",root), tit=$(".auf-sb-chrome-title",root);
  if(url) url.textContent="layout-preview / "+site.name+" / "+(PAGE_BY_ID[state.page]?PAGE_BY_ID[state.page].file:"");
  if(tit) tit.textContent=pageTitle(site,state.page);
}
function paintScreen(root,animate){
  var screen=$("#auf-sb-screen",root); if(!screen||!state.site) return;
  screen.innerHTML=frameBody(state.site,state.page,animate);
  refreshChrome(root);
  bindInteractive(root,screen);
}
function bindInteractive(root,screen){
  screen.addEventListener("click",function(e){
    var nav=e.target.closest("[data-sb-nav]");
    if(nav){
      e.preventDefault();
      var id=nav.getAttribute("data-sb-nav");
      if(state.site.pages.indexOf(id)!==-1){ state.page=id; paintTabs(root); paintScreen(root,false); }
      else {
        var el=screen.querySelector("#sb-"+id)||screen.querySelector("#sb-hero");
        if(el) el.scrollIntoView({behavior:reduceMotion()?"auto":"smooth",block:"start"});
      }
      return;
    }
    var act=e.target.closest("[data-sb-goto]");
    if(act&&act.tagName!=="FORM"){
      var go=act.getAttribute("data-sb-goto");
      if(go&&state.site.pages.indexOf(go)!==-1){ e.preventDefault(); state.page=go; paintTabs(root); paintScreen(root,false); }
    }
  });
  $$("form[data-sb-form]",screen).forEach(function(f){
    f.addEventListener("submit",function(e){
      e.preventDefault();
      var flash=f.querySelector(".sb-flash");
      if(flash){ flash.hidden=false; flash.textContent="Preview only — nothing was sent or booked."; }
    });
  });
}
function toColor(v){
  if(/^#[0-9a-fA-F]{6}$/.test(v)) return v;
  if(/^#[0-9a-fA-F]{3}$/.test(v)) return "#"+v[1]+v[1]+v[2]+v[2]+v[3]+v[3];
  return "#3339f1";
}
