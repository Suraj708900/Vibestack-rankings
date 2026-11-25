(function(){
"use strict";
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c];});}
function text(s){return String(s==null?"":s);}
function norm(s){return String(s||"").toLowerCase().replace(/\s+/g," ").trim();}
function reduceMotion(){try{return !!(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches);}catch(e){return false;}}
function $(sel,root){return (root||document).querySelector(sel);}
function $$(sel,root){return Array.prototype.slice.call((root||document).querySelectorAll(sel));}
function titleCase(s){return String(s||"").replace(/[._-]+/g," ").replace(/\s+/g," ").trim().replace(/\b([a-z])/g,function(_,c){return c.toUpperCase();});}
function uid(){return "p"+Math.random().toString(36).slice(2,8);}

var TOOLS={
  builders:[
    {slug:"10web",name:"10Web",blurb:"AI WordPress hosting and site-building tools."},
    {slug:"durable",name:"Durable",blurb:"Business website builder."},
    {slug:"framer",name:"Framer",blurb:"Design and build a site on a visual canvas."},
    {slug:"webflow",name:"Webflow",blurb:"Visual site design and publishing."},
    {slug:"lovable",name:"Lovable",blurb:"Describe an app or site and get a working project."},
    {slug:"hostinger",name:"Hostinger",blurb:"Hosting and website tools."}
  ],
  image:[
    {slug:"canva",name:"Canva",blurb:"Graphic design for pages, posts and simple visuals."},
    {slug:"midjourney",name:"Midjourney",blurb:"Image generation for hero and gallery art you add later."},
    {slug:"ideogram",name:"Ideogram",blurb:"Image generation with stronger text in pictures."},
    {slug:"looka",name:"Looka",blurb:"Logo and simple brand kit generator."},
    {slug:"brandmark",name:"Brandmark",blurb:"Logo and basic brand graphics."}
  ],
  seo:[
    {slug:"ahrefs",name:"Ahrefs",blurb:"SEO and search-visibility toolkit."},
    {slug:"semrush",name:"Semrush",blurb:"SEO, PPC and visibility toolkit."},
    {slug:"surfer-seo",name:"Surfer SEO",blurb:"Content and visibility guidance for search."},
    {slug:"frase",name:"Frase",blurb:"Content briefing and on-page research."},
    {slug:"clearscope",name:"Clearscope",blurb:"Content optimization for search."}
  ],
  copy:[
    {slug:"copy-ai",name:"Copy.ai",blurb:"AI writing for marketing copy."},
    {slug:"jasper",name:"Jasper",blurb:"AI writing for marketing teams."},
    {slug:"writesonic",name:"Writesonic",blurb:"AI writing and search-content tools."},
    {slug:"anyword",name:"Anyword",blurb:"AI copy with performance-oriented drafts."},
    {slug:"hyperwrite",name:"HyperWrite",blurb:"AI writing and rewriting assistant."}
  ]
};

var PAGE_CATALOG=[
  {id:"home",label:"Home",file:"index.html",keys:["home","homepage","landing"]},
  {id:"about",label:"About",file:"about.html",keys:["about","our story","who we are","story"]},
  {id:"services",label:"Services",file:"services.html",keys:["service","services","feature","features","what we do","offerings"]},
  {id:"menu",label:"Menu",file:"menu.html",keys:["menu","dishes","bakery items","food menu"]},
  {id:"gallery",label:"Gallery",file:"gallery.html",keys:["gallery","portfolio","photos","our work","photographs"]},
  {id:"pricing",label:"Pricing",file:"pricing.html",keys:["pricing","prices","packages","plans","rates"]},
  {id:"blog",label:"Blog",file:"blog.html",keys:["blog","articles","news","journal"]},
  {id:"shop",label:"Shop",file:"shop.html",keys:["shop","store","ecommerce","online store","cart","buy"]},
  {id:"booking",label:"Booking",file:"booking.html",keys:["booking","book","reservation","reserve","appointment","consult"]},
  {id:"contact",label:"Contact",file:"contact.html",keys:["contact","get in touch","reach us"]}
];
var PAGE_BY_ID={};
PAGE_CATALOG.forEach(function(p){PAGE_BY_ID[p.id]=p;});

var COLOR_NAMES={
  navy:"#1e3a5f",gold:"#c6a15b",black:"#111111",white:"#ffffff",ivory:"#f7f4ee",
  cream:"#f6efe4",red:"#b42318",blue:"#3339f1",indigo:"#3339f1",green:"#1f7a4c",
  teal:"#0f766e",pink:"#c02670",purple:"#6d28d9",orange:"#c2410c",brown:"#7c4a2d",
  charcoal:"#1c1917",silver:"#c4c7ce",maroon:"#7f1d1d",beige:"#e8dcc8",burgundy:"#6b1b2a"
};

var STYLE_PRESETS={
  minimal:{font:"sans",radius:"8px",space:"tight",theme:"light",accent:"#14151f",bg:"#ffffff",ink:"#14151f",accent2:"#9598fa"},
  modern:{font:"sans",radius:"16px",space:"normal",theme:"light",accent:"#3339f1",bg:"#ffffff",ink:"#14151f",accent2:"#9598fa"},
  bold:{font:"sans",radius:"12px",space:"normal",theme:"light",accent:"#111111",bg:"#ffffff",ink:"#111111",accent2:"#9598fa"},
  luxury:{font:"serif",radius:"6px",space:"roomy",theme:"light",accent:"#c6a15b",bg:"#f7f4ee",ink:"#1c1917",accent2:"#e8dcc8"},
  premium:{font:"serif",radius:"6px",space:"roomy",theme:"light",accent:"#c6a15b",bg:"#f7f4ee",ink:"#1c1917",accent2:"#e8dcc8"},
  playful:{font:"sans",radius:"22px",space:"normal",theme:"light",accent:"#c02670",bg:"#fff8fb",ink:"#14151f",accent2:"#9598fa"},
  dark:{font:"sans",radius:"14px",space:"normal",theme:"dark",accent:"#8b8efc",bg:"#12131a",ink:"#f3f3f7",accent2:"#4b4e8a"},
  elegant:{font:"serif",radius:"10px",space:"roomy",theme:"light",accent:"#3f3a36",bg:"#fbfaf7",ink:"#1c1917",accent2:"#c6a15b"},
  corporate:{font:"sans",radius:"8px",space:"normal",theme:"light",accent:"#1e3a5f",bg:"#ffffff",ink:"#14151f",accent2:"#7a8eab"}
};
function detectStyles(raw){
  var t=norm(raw);
  var hits=[];
  [["luxury","luxury"],["premium","premium"],["high-end","luxury"],["high end","luxury"],["minimal","minimal"],["modern","modern"],["bold","bold"],["playful","playful"],["fun","playful"],["dark","dark"],["elegant","elegant"],["corporate","corporate"],["professional","corporate"]].forEach(function(pair){
    if(t.indexOf(pair[0])!==-1&&hits.indexOf(pair[1])===-1)hits.push(pair[1]);
  });
  return hits;
}
function parseHexOrName(raw){
  var t=text(raw);
  var hex=t.match(/#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b/);
  if(hex){
    var h=hex[0];
    if(h.length===4)h="#"+h[1]+h[1]+h[2]+h[2]+h[3]+h[3];
    return h.toLowerCase();
  }
  var names=Object.keys(COLOR_NAMES);
  for(var i=0;i<names.length;i++){
    var re=new RegExp("\\b"+names[i]+"\\b","i");
    if(re.test(t)) return COLOR_NAMES[names[i]];
  }
  return "";
}
function parseHandle(s){
  var t=text(s).trim();
  if(!t) return "";
  t=t.replace(/^@/,"");
  var m=t.match(/(?:https?:\/\/)?(?:www\.)?(?:instagram\.com|x\.com|twitter\.com|facebook\.com|linkedin\.com\/in|youtube\.com\/@)\/([A-Za-z0-9._-]+)/i);
  if(m) return m[1];
  if(/^[A-Za-z0-9._-]+$/.test(t)) return t;
  return t.replace(/^https?:\/\/[^/]+\/?/,"").split(/[/?#]/)[0];
}
function extractName(raw,handle){
  if(handle) return titleCase(handle);
  var t=text(raw);
  var called=t.match(/\b(?:called|named|name is)\s+["']?(.+?)(?=\s+(?:in|with|plus|that|which|for)\s+|[.,;]|$)/i);
  if(called){
    var n=called[1].replace(/\s+/g," ").trim().replace(/\s+and$/i,"").trim();
    if(n.length>=2&&n.length<=60) return n;
  }
  var branded=t.match(/\bfor\s+([A-Z][\w'&]*(?:\s+[A-Z][\w'&]*){0,3})\b/);
  if(branded) return branded[1].trim();
  return "";
}
function extractCity(raw){
  var stop=/^(a|an|the|dark|light|modern|simple|premium|luxury|elegant|bold|style|my|our)$/i;
  var t=text(raw);
  var m=t.match(/\b(?:in|at|based in|from)\s+([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){0,2})\b/);
  if(m&&!stop.test(m[1])) return m[1];
  var lower=t.match(/\b(?:in|based in|from)\s+([a-z][a-z]+)(?:\s|,|\.|$)/i);
  if(lower&&!stop.test(lower[1])) return titleCase(lower[1]);
  return "";
}
function extractServices(raw){
  var t=text(raw);
  var list=t.match(/\b(?:services?(?:\s+include)?|offering|we offer|specialising in|specializing in|for)\s+([^.;]+)/i);
  var out=[];
  if(list){
    list[1].split(/,| and | & /i).forEach(function(part){
      var s=part.replace(/\b(in|with|a|an|the|called|named)\b.+$/i,"").trim();
      if(s&&s.length<40&&s.length>2) out.push(titleCase(s.replace(/^a |^an |^the /i,"")));
    });
  }
  var uniq=[];
  out.forEach(function(s){ if(uniq.indexOf(s)===-1&&!/^(Portfolio|Website|Site|Page|Landing)$/i.test(s)) uniq.push(s); });
  return uniq.slice(0,6);
}
function extractTagline(raw){
  var t=text(raw).replace(/\s+/g," ").trim();
  if(!t) return "";
  var cleaned=t.replace(/^(describe|build|make|create|i want|please)\s+/i,"");
  if(cleaned.length>140) cleaned=cleaned.slice(0,137)+"…";
  return cleaned;
}
function inferKind(raw){
  var t=norm(raw);
  if(/\b(bakery|baker|cake|pastry|bread|patisserie)\b/.test(t)) return "bakery";
  if(/\b(restaurant|cafe|coffee|bistro|diner)\b/.test(t)) return "restaurant";
  if(/\b(law firm|lawyer|attorney|legal|advocate)\b/.test(t)) return "law";
  if(/\b(photo|photographer|photography|portrait)\b/.test(t)) return "photographer";
  if(/\b(saas|software|startup|platform|app landing)\b/.test(t)) return "saas";
  if(/\b(shop|store|ecommerce|boutique|retail)\b/.test(t)) return "shop";
  if(/\b(coach|coaching|consultant)\b/.test(t)) return "coach";
  if(/\b(agency|studio)\b/.test(t)) return "agency";
  if(/\b(clinic|dentist|doctor|wellness)\b/.test(t)) return "clinic";
  if(/\b(blog|writer|newsletter)\b/.test(t)) return "blog";
  return "general";
}
function defaultPagesFor(kind,explicit){
  if(explicit&&explicit.length){
    var ids=["home"];
    explicit.forEach(function(id){ if(id!=="home"&&ids.indexOf(id)===-1) ids.push(id); });
    return ids;
  }
  var map={
    bakery:["home","menu","about","contact"],
    restaurant:["home","menu","about","booking","contact"],
    law:["home","about","services","contact"],
    photographer:["home","gallery","about","contact"],
    saas:["home","services","pricing","contact"],
    shop:["home","shop","about","contact"],
    coach:["home","about","services","booking","contact"],
    agency:["home","services","about","contact"],
    clinic:["home","services","booking","contact"],
    blog:["home","blog","about","contact"],
    general:["home","about","services","contact"]
  };
  return (map[kind]||map.general).slice();
}
function parsePages(raw){
  var t=norm(raw);
  var found=[];
  PAGE_CATALOG.forEach(function(p){
    if(p.id==="home") return;
    for(var i=0;i<p.keys.length;i++){
      if(t.indexOf(p.keys[i])!==-1){ found.push(p.id); break; }
    }
  });
  var list=t.match(/pages?(?:\s+are|\s+include|:)?\s+([a-z0-9 ,&/-]+)/i);
  if(list){
    list[1].split(/,| and | & /).forEach(function(part){
      var s=norm(part);
      PAGE_CATALOG.forEach(function(p){
        if(s===p.id||s===norm(p.label)||p.keys.indexOf(s)!==-1){
          if(found.indexOf(p.id)===-1) found.push(p.id);
        }
      });
    });
  }
  return found;
}
function detectLevel(raw,override){
  if(override==="simple"||override==="premium") return override;
  var t=norm(raw);
  if(/\b(premium|luxury|high-end|high end|exclusive)\b/.test(t)) return "premium";
  return "simple";
}
function recToolsFor(kind){
  var picks=[];
  function add(group,n){
    var g=TOOLS[group]||[], i;
    for(i=0;i<g.length&&n>0;i++){
      if(!picks.some(function(x){return x.slug===g[i].slug;})){ picks.push(g[i]); n--; }
    }
  }
  add("builders",1);
  add("image",1);
  add("seo",1);
  add("copy",1);
  return picks.map(function(t){return {slug:t.slug,name:t.name,blurb:t.blurb,href:"/t/"+t.slug+".html"};});
}
function defaultItems(kind,services){
  if(services&&services.length) return services;
  var d={
    bakery:["Sourdough loaves","Pastries","Custom cakes"],
    restaurant:["Seasonal menu","Lunch table","Evening table"],
    law:["Advisory","Disputes","Contracts"],
    photographer:["Portraits","Events","Prints"],
    saas:["Core plan","Team plan","Support"],
    shop:["Bestsellers","New arrivals","Gift sets"],
    coach:["1:1 sessions","Workshops","Guides"],
    agency:["Brand","Web","Content"],
    clinic:["Consults","Follow-up","Care plans"],
    blog:["Essays","Notes","Interviews"],
    general:["Planning","Delivery","Support"]
  };
  return (d[kind]||d.general).slice();
}
function blocksFor(pageId,kind,prompt){
  var t=norm(prompt);
  var blocks=[];
  function wants(keys){return keys.some(function(k){return t.indexOf(k)!==-1;});}
  if(pageId==="home"){
    blocks.push("hero");
    if(kind==="saas"||wants(["feature","platform","software"])) blocks.push("features");
    if(kind==="photographer"||wants(["gallery","portfolio"])) blocks.push("gallery");
    if(kind==="bakery"||kind==="restaurant"||wants(["menu"])) blocks.push("menu");
    if(kind==="shop"||wants(["shop","store"])) blocks.push("shop");
    if(wants(["pricing","packages","plans"])) blocks.push("pricing");
    if(kind==="law"||kind==="agency"||kind==="coach"||kind==="general"||kind==="saas") blocks.push("features");
    if(kind!=="saas") blocks.push("about");
    if(wants(["testimonial","review","quote"])) blocks.push("testimonials");
    if(wants(["faq","questions"])) blocks.push("faq");
    blocks.push("cta");
  } else if(pageId==="about"){ blocks.push("about","features","cta"); }
  else if(pageId==="services"){ blocks.push("features","faq","cta"); }
  else if(pageId==="menu"){ blocks.push("menu","cta"); }
  else if(pageId==="gallery"){ blocks.push("gallery","cta"); }
  else if(pageId==="pricing"){ blocks.push("pricing","faq","cta"); }
  else if(pageId==="blog"){ blocks.push("blog","cta"); }
  else if(pageId==="shop"){ blocks.push("shop","cta"); }
  else if(pageId==="booking"){ blocks.push("booking","contact"); }
  else if(pageId==="contact"){ blocks.push("contact","map"); }
  var uniq=[];
  blocks.forEach(function(b){ if(uniq.indexOf(b)===-1) uniq.push(b); });
  return uniq;
}
function pickHero(kind,level,style){
  if(level==="premium") return "premium";
  if(style==="elegant"||kind==="photographer") return "editorial";
  if(kind==="saas") return "saas";
  if(kind==="bakery"||kind==="restaurant"||kind==="shop") return "split";
  if(style==="minimal") return "center";
  return "split";
}
function fallbackName(kind){
  return ({bakery:"Sweet Crust",restaurant:"The Table",law:"North & Lane",photographer:"Lens Studio",saas:"Clearpath",shop:"Hearth Goods",coach:"Anchor Coaching",agency:"Northline",clinic:"Willow Care",blog:"Field Notes",general:"Your Site"})[kind]||"Your Site";
}
function defaultSeo(name,tagline,city){
  var title=name+(city?" in "+city:"");
  var desc=tagline||(name+" website"+(city?" in "+city:"")+".");
  if(desc.length>160) desc=desc.slice(0,157)+"…";
  return {domain:"",title:title,description:desc,ogTitle:title,ogDescription:desc,ogImage:"og.svg",robotsIndex:true,robotsFollow:true};
}
function buildSite(opts){
  opts=opts||{};
  var prompt=text(opts.prompt||"");
  var source=opts.source||"description";
  var handle=source==="social"?parseHandle(opts.handle||""):"";
  var kind=inferKind(prompt+(handle?" portfolio":""));
  if(source==="social"&&!prompt) kind=kind==="general"?"photographer":kind;
  var styles=detectStyles(prompt);
  var style=styles[0]||(kind==="law"?"elegant":"modern");
  if(/\bdark\b/.test(norm(prompt))) style="dark";
  if(/\b(luxury|premium|high-end)\b/.test(norm(prompt))&&style!=="dark") style=(styles.indexOf("luxury")!==-1||styles.indexOf("premium")!==-1)?"luxury":style;
  var preset=STYLE_PRESETS[style]||STYLE_PRESETS.modern;
  var named=parseHexOrName(prompt);
  var level=detectLevel(prompt,opts.level);
  var name=extractName(prompt,handle)||opts.name||fallbackName(kind);
  var city=extractCity(prompt);
  var services=extractServices(prompt);
  var items=defaultItems(kind,services);
  var tagline=extractTagline(prompt);
  if(!tagline) tagline=city?(name+" in "+city):(source==="blank"?"A simple starter layout. Add a description to personalise it.":name);
  var pages=defaultPagesFor(kind,parsePages(prompt));
  if(source==="blank"&&!prompt) pages=["home","about","contact"];
  return {
    id:uid(),prompt:prompt,source:source,handle:handle,kind:kind,style:style,level:level,
    name:name,city:city,tagline:tagline,services:items,
    accent:named||preset.accent,accent2:preset.accent2,bg:preset.bg,ink:preset.ink,
    font:preset.font,radius:preset.radius,theme:preset.theme,pages:pages,
    hero:pickHero(kind,level,style),seo:defaultSeo(name,tagline,city),redirects:[],
    tools:recToolsFor(kind)
  };
}
function pageTitle(site,pageId){
  var label=PAGE_BY_ID[pageId]?PAGE_BY_ID[pageId].label:"Page";
  if(pageId==="home") return site.seo.title||site.name;
  return site.name+" — "+label;
}
function pageDesc(site,pageId){
  if(pageId==="home") return site.seo.description;
  var label=PAGE_BY_ID[pageId]?PAGE_BY_ID[pageId].label:"page";
  var base=site.seo.description||site.tagline||site.name;
  var d=label+" — "+base;
  if(d.length>160) d=d.slice(0,157)+"…";
  return d;
}
function navHTML(site,active){
  var links=site.pages.map(function(id){
    var lab=PAGE_BY_ID[id]?PAGE_BY_ID[id].label:id;
    var on=id===active?" is-on":"";
    return '<button type="button" class="'+on+'" data-sb-nav="'+esc(id)+'">'+esc(lab)+"</button>";
  }).join("");
  return '<div class="sb-top"><a class="sb-brand" href="#home" data-sb-nav="home">'+esc(site.name)+'</a><nav class="sb-nav" aria-label="Generated site">'+links+"</nav></div>";
}
function btn(label,goto){return '<button type="button" class="sb-btn" data-sb-goto="'+esc(goto||"contact")+'">'+esc(label)+"</button>";}
function heroHTML(site){
  var where=site.city?("Based in "+site.city+". "):"";
  var kicker=site.level==="premium"?"Premium layout preview":"Instant layout preview";
  var cls="sb-hero is-"+site.hero+(site.level==="premium"&&!reduceMotion()?" sb-reveal":"");
  var cta=site.pages.indexOf("booking")!==-1?"Book a time":site.pages.indexOf("shop")!==-1?"View the shop":site.pages.indexOf("contact")!==-1?"Get in touch":"Learn more";
  var goto=site.pages.indexOf("booking")!==-1?"booking":site.pages.indexOf("shop")!==-1?"shop":site.pages.indexOf("contact")!==-1?"contact":"about";
  var art='<div class="sb-art" aria-hidden="true"><i></i></div>';
  var copy='<div><p class="sb-sample">'+esc(kicker)+'</p><h1>'+esc(site.name)+'</h1><p>'+esc(where+site.tagline)+'</p>'+btn(cta,goto)+"</div>";
  return '<section class="'+cls+'" id="sb-hero">'+copy+art+"</section>";
}
function sectionWrap(id,title,body){
  return '<section class="sb-sec" id="sb-'+esc(id)+'"><h2>'+esc(title)+"</h2>"+body+"</section>";
}
function featuresHTML(site){
  var tiles=site.services.map(function(s){
    return '<article class="sb-tile"><div class="ph" aria-hidden="true"></div><h3>'+esc(s)+'</h3><p>'+esc("A section you can edit for "+s+".")+"</p></article>";
  }).join("");
  return sectionWrap("features", site.kind==="saas"?"Features":"Services", '<div class="sb-grid is-3">'+tiles+"</div>");
}
function aboutHTML(site){
  var loc=site.city?(" in "+site.city):"";
  var body="<p>"+esc(site.name+" is a layout preview built from your description"+loc+". Replace this paragraph with your own story. This is not a published website.")+"</p>";
  if(site.services.length) body+="<p>"+esc("You mentioned: "+site.services.join(", ")+".")+"</p>";
  return sectionWrap("about","About "+site.name,body);
}
function menuHTML(site){
  var rows=site.services.map(function(s){
    return '<div class="sb-menu-row"><span>'+esc(s)+'</span><span>Add your price</span></div>';
  }).join("");
  return sectionWrap("menu","Menu","<p>Prices are left blank on purpose until you add them.</p>"+rows);
}
function galleryHTML(){
  var tiles="",i;
  for(i=0;i<6;i++) tiles+='<article class="sb-tile"><div class="ph" aria-hidden="true"></div><h3>Gallery slot '+(i+1)+'</h3><p>Colour block only — add your own photograph later.</p></article>';
  return sectionWrap("gallery","Gallery","<p>These are layout blocks, not stock photos.</p>"+'<div class="sb-grid is-3">'+tiles+"</div>");
}
function pricingHTML(site){
  var tiles=site.services.slice(0,3).map(function(s){
    return '<article class="sb-tile"><h3>'+esc(s)+'</h3><p>Add your price for this option. No sample figures are invented here.</p>'+btn("Choose "+s,"contact")+"</article>";
  }).join("");
  return sectionWrap("pricing","Pricing","<p>This table is a layout only. Enter real prices before you publish.</p>"+'<div class="sb-grid is-3">'+tiles+"</div>");
}
function testimonialsHTML(){
  return sectionWrap("testimonials","Testimonials",'<p class="sb-sample">Sample placeholder — not a real review</p><article class="sb-tile"><p>“Add a real quote from a client you actually have. This box is only here to show where it would go.”</p></article>');
}
function faqHTML(site){
  var q1="<p><strong>Where is "+esc(site.name)+" based?</strong><br>"+esc(site.city?site.city+".":"Add your city in the prompt or the editor.")+"</p>";
  var q2="<p><strong>Is this a live website?</strong><br>No. This is an instant layout preview on AIUseFlow, not a published site.</p>";
  return sectionWrap("faq","FAQ",q1+q2);
}
function ctaHTML(site){
  var lab=site.pages.indexOf("booking")!==-1?"Book a time":"Get in touch";
  var go=site.pages.indexOf("booking")!==-1?"booking":"contact";
  return '<div class="sb-cta"><h2>'+esc("Work with "+site.name)+"</h2><p>This button stays inside the preview. It does not send a message.</p>"+btn(lab,go)+"</div>";
}
function contactHTML(site){
  return sectionWrap("contact","Contact",
    "<p>"+esc(site.city?site.name+" — "+site.city:site.name)+". This form is a preview and does not send or store anything.</p>"+
    '<form class="sb-form" data-sb-form="contact"><label>Name<input type="text" name="name" autocomplete="name"></label><label>Email<input type="email" name="email" autocomplete="email"></label><label>Message<textarea name="msg" rows="3"></textarea></label><button type="submit" class="sb-btn">Send preview message</button><p class="sb-flash" hidden></p></form>');
}
function bookingHTML(){
  return sectionWrap("booking","Booking",
    "<p>Preview booking form — nothing is reserved or paid for.</p>"+
    '<form class="sb-form" data-sb-form="booking"><label>Name<input type="text" name="name"></label><label>Preferred date<input type="text" name="date" placeholder="Add a date"></label><button type="submit" class="sb-btn">Request a time</button><p class="sb-flash" hidden></p></form>');
}
function mapHTML(site){
  return sectionWrap("map","Find us",'<div class="sb-map">Map placeholder'+(site.city?(" — "+esc(site.city)):"")+". This preview does not load Google Maps or any map API.</div>");
}
function blogHTML(){
  return sectionWrap("blog","Blog","<p>No posts yet. This is an empty layout for articles you will write later.</p>"+'<article class="sb-tile"><h3>Draft slot</h3><p>Placeholder only.</p></article>');
}
function shopHTML(site){
  var tiles=site.services.map(function(s){
    return '<article class="sb-tile"><div class="ph" aria-hidden="true"></div><h3>'+esc(s)+'</h3><p>Add your price. This preview cannot take orders.</p>'+btn("View","shop")+"</article>";
  }).join("");
  return sectionWrap("shop","Shop","<p>Product cards are layout only — no stock counts or fake discounts.</p>"+'<div class="sb-grid is-3">'+tiles+"</div>");
}
var BLOCK_FN={hero:heroHTML,features:featuresHTML,about:aboutHTML,menu:menuHTML,gallery:galleryHTML,pricing:pricingHTML,testimonials:testimonialsHTML,faq:faqHTML,cta:ctaHTML,contact:contactHTML,booking:bookingHTML,map:mapHTML,blog:blogHTML,shop:shopHTML};
function pageBody(site,pageId){
  var blocks=blocksFor(pageId,site.kind,site.prompt);
  if(pageId!=="home"){
    blocks=blocks.filter(function(b){return b!=="hero";});
    var title=PAGE_BY_ID[pageId]?PAGE_BY_ID[pageId].label:pageId;
    var intro='<section class="sb-hero is-center" id="sb-hero"><div><h1>'+esc(title)+"</h1><p>"+esc(site.name+(site.city?" · "+site.city:""))+"</p></div></section>";
    return intro+blocks.map(function(b){return BLOCK_FN[b]?BLOCK_FN[b](site):"";}).join("");
  }
  return blocks.map(function(b){return BLOCK_FN[b]?BLOCK_FN[b](site):"";}).join("");
}
function siteVars(site){
  return "--sb-ac:"+site.accent+";--sb-ac2:"+site.accent2+";--sb-paper:"+site.bg+";--sb-ink:"+site.ink+";--sb-mute:"+(site.theme==="dark"?"#b3b5c0":"#5b5d6b")+";--sb-bd:"+(site.theme==="dark"?"#2a2b36":"#f0f0f1")+";--sb-soft:"+(site.theme==="dark"?"#1b1c25":"#f8f8f9")+";--sb-r:"+site.radius+";";
}
function frameBody(site,pageId,animate){
  pageId=pageId||site.pages[0]||"home";
  if(site.pages.indexOf(pageId)===-1) pageId=site.pages[0];
  var cls="sb-site"+(animate&&!reduceMotion()?" sb-build-step":"");
  return '<div class="'+cls+'" data-theme="'+esc(site.theme)+'" data-level="'+esc(site.level)+'" data-style="'+esc(site.style)+'" data-font="'+esc(site.font)+'" style="'+siteVars(site)+'">'+navHTML(site,pageId)+'<div class="sb-page-body">'+pageBody(site,pageId)+"</div></div>";
}
function robotsMeta(site){
  return (site.seo.robotsIndex?"index":"noindex")+", "+(site.seo.robotsFollow?"follow":"nofollow");
}
function originOf(site){
  var d=(site.seo.domain||"").trim();
  if(!d) return "";
  if(!/^https?:\/\//i.test(d)) d="https://"+d;
  return d.replace(/\/$/,"");
}
function jsonldFor(site){
  var origin=originOf(site);
  var type=site.city?"LocalBusiness":"Organization";
  var obj={"@context":"https://schema.org","@graph":[
    {"@type":"WebSite","name":site.name,"description":site.seo.description||site.tagline},
    {"@type":type,"name":site.name,"description":site.seo.description||site.tagline}
  ]};
  if(origin){ obj["@graph"][0].url=origin; obj["@graph"][1].url=origin; }
  if(site.city) obj["@graph"][1].address={"@type":"PostalAddress","addressLocality":site.city};
  return obj;
}
function exportCSS(site){
  var family=site.font==="serif"?'Georgia,"Times New Roman",serif':'system-ui,Segoe UI,Roboto,Helvetica,Arial,sans-serif';
  var bd=site.theme==="dark"?"#2a2b36":"#e4e4e8";
  return "/* Generated layout preview CSS */\n:root{--ac:"+site.accent+";--ink:"+site.ink+";--bg:"+site.bg+";--bd:"+bd+";}\n*{box-sizing:border-box}body{margin:0;font-family:"+family+";background:"+site.bg+";color:"+site.ink+";line-height:1.55}a{color:"+site.accent+"}img{max-width:100%}header,main,footer{max-width:960px;margin:0 auto;padding:16px}nav a{margin-right:12px}h1{letter-spacing:-.03em}form{display:grid;gap:8px;max-width:420px}input,textarea{padding:8px;border:1px solid var(--bd);border-radius:"+site.radius+"}button,.btn{background:"+site.accent+";color:#fff;border:0;padding:10px 14px;border-radius:"+site.radius+";font-weight:700;cursor:pointer}.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}.tile{border:1px solid var(--bd);border-radius:"+site.radius+";padding:12px}.sample{font-size:12px;text-transform:uppercase;letter-spacing:.04em;opacity:.7}.hero{padding:32px 16px}.cta{background:"+site.accent+";color:#fff;padding:24px 16px;border-radius:"+site.radius+";}\n";
}
function fullPageHTML(site,pageId){
  var rec=PAGE_BY_ID[pageId]||{label:pageId,file:pageId+".html"};
  var origin=originOf(site);
  var file=rec.file;
  var canonical=origin?origin+"/"+(file==="index.html"?"":file):"";
  var title=pageTitle(site,pageId);
  var desc=pageDesc(site,pageId);
  var ogTitle=site.seo.ogTitle||title;
  var ogDesc=site.seo.ogDescription||desc;
  var ogImage=(origin?origin+"/":"")+(site.seo.ogImage||"og.svg");
  var ld=JSON.stringify(jsonldFor(site));
  var main=frameBody(site,pageId,false);
  main=main.replace(/<button type="button" class="([^"]*)" data-sb-nav="([^"]+)">([^<]*)<\/button>/g,function(_,cls,id,lab){
    var p=PAGE_BY_ID[id]; return p?'<a class="'+cls+'" href="'+p.file+'">'+lab+"</a>":lab;
  });
  main=main.replace(/<a class="sb-brand" href="#home" data-sb-nav="home">/g,'<a class="sb-brand" href="index.html">');
  main=main.replace(/data-sb-form="[^"]*"/g,'action="#" method="get"');
  var ogType=pageId==="home"?"website":"article";
  var head="<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n<title>"+esc(title)+"</title>\n<meta name=\"description\" content=\""+esc(desc)+"\">\n<meta name=\"robots\" content=\""+esc(robotsMeta(site))+"\">\n";
  if(canonical) head+='<link rel="canonical" href="'+esc(canonical)+'">\n';
  head+='<meta property="og:type" content="'+ogType+'">\n<meta property="og:title" content="'+esc(ogTitle)+'">\n<meta property="og:description" content="'+esc(ogDesc)+'">\n<meta property="og:image" content="'+esc(ogImage)+'">\n';
  if(canonical) head+='<meta property="og:url" content="'+esc(canonical)+'">\n';
  head+='<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="'+esc(ogTitle)+'">\n<meta name="twitter:description" content="'+esc(ogDesc)+'">\n<script type="application/ld+json">'+ld+"</script>\n<link rel=\"stylesheet\" href=\"css/site.css\">\n</head>\n<body>\n";
  return head+main+"\n</body>\n</html>\n";
}
function robotsTxt(site){
  var origin=originOf(site);
  var lines=["# robots.txt generated from this layout preview","User-agent: *"];
  if(site.seo.robotsIndex) lines.push("Allow: /");
  else lines.push("Disallow: /");
  if(origin) lines.push("Sitemap: "+origin+"/sitemap.xml");
  lines.push("");
  return lines.join("\n");
}
function sitemapXml(site){
  var origin=originOf(site);
  var today="2026-11-25";
  var urls=site.pages.map(function(id){
    var p=PAGE_BY_ID[id]; if(!p) return "";
    var loc=origin?(origin+"/"+(p.file==="index.html"?"":p.file)):p.file;
    var pri=id==="home"?"1.0":"0.7";
    return "  <url>\n    <loc>"+esc(loc)+"</loc>\n    <lastmod>"+today+"</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>"+pri+"</priority>\n  </url>";
  }).filter(Boolean).join("\n");
  return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+"\n</urlset>\n";
}
function apacheRedirects(site){
  var lines=["# Generated redirect map for Apache","Options -Indexes","ErrorDocument 404 /404.html"];
  (site.redirects||[]).forEach(function(r){
    if(!r||!r.from||!r.to) return;
    lines.push("Redirect "+String(r.code||"301")+" "+r.from+" "+r.to);
  });
  lines.push("");
  return lines.join("\n");
}
function staticRedirects(site){
  var lines=["# Generated redirect map"];
  (site.redirects||[]).forEach(function(r){
    if(!r||!r.from||!r.to) return;
    lines.push(r.from+" "+r.to+" "+(r.code||"301"));
  });
  if(lines.length===1) lines.push("# No redirects added yet");
  lines.push("");
  return lines.join("\n");
}
function notFoundHTML(site){
  var nav=site.pages.map(function(id){var p=PAGE_BY_ID[id];return p?'<a href="'+p.file+'">'+esc(p.label)+"</a>":"";}).join(" ");
  return "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n<title>Page not found — "+esc(site.name)+"</title>\n<meta name=\"robots\" content=\"noindex, follow\">\n<meta name=\"description\" content=\"This page does not exist on "+esc(site.name)+".\">\n<link rel=\"stylesheet\" href=\"css/site.css\">\n</head>\n<body>\n<header><a href=\"index.html\">"+esc(site.name)+"</a><nav>"+nav+"</nav></header>\n<main><h1>Page not found</h1><p>This is the generated 404 page for your layout preview. It is included in the export so missing URLs have a real document.</p><p><a href=\"index.html\">Back to the home page</a></p></main>\n</body>\n</html>\n";
}
function ogSVG(site){
  var n=esc(site.name).slice(0,40);
  return '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="'+esc(site.bg)+'"/><rect x="60" y="60" width="1080" height="510" rx="16" fill="none" stroke="'+esc(site.accent)+'" stroke-width="4"/><text x="100" y="300" fill="'+esc(site.ink)+'" font-size="64" font-family="Georgia,serif">'+n+'</text><text x="100" y="370" fill="'+esc(site.accent)+'" font-size="28" font-family="system-ui,sans-serif">Layout preview · add a PNG for social sharing</text></svg>';
}
function crcTable(){
  var t=[],n,c,k;
  for(n=0;n<256;n++){c=n;for(k=0;k<8;k++)c=((c&1)?(0xEDB88320^(c>>>1)):(c>>>1));t[n]=c>>>0;}
  return t;
}
var CRC_TABLE=crcTable();
function crc32(bytes){
  var c=0^(-1),i;
  for(i=0;i<bytes.length;i++) c=(c>>>8)^CRC_TABLE[(c^bytes[i])&0xff];
  return (c^(-1))>>>0;
}
function u8(str){return new TextEncoder().encode(str);}
function putU16(v){return [v&255,(v>>>8)&255];}
function putU32(v){return [v&255,(v>>>8)&255,(v>>>16)&255,(v>>>24)&255];}
function makeZip(files){
  var locals=[],centrals=[],offset=0;
  files.forEach(function(f){
    var name=u8(f.name);
    var data=typeof f.data==="string"?u8(f.data):f.data;
    var crc=crc32(data);
    var local=[].concat([0x50,0x4b,0x03,0x04,0x14,0,0,0,0,0,0,0,0,0],putU32(crc),putU32(data.length),putU32(data.length),putU16(name.length),putU16(0));
    var localArr=new Uint8Array(local.length+name.length+data.length);
    localArr.set(local,0); localArr.set(name,local.length); localArr.set(data,local.length+name.length);
    locals.push(localArr);
    var central=[].concat([0x50,0x4b,0x01,0x02,0x14,0,0x14,0,0,0,0,0,0,0,0,0],putU32(crc),putU32(data.length),putU32(data.length),putU16(name.length),putU16(0),putU16(0),putU16(0),putU16(0),putU32(0),putU32(offset));
    var cArr=new Uint8Array(central.length+name.length);
    cArr.set(central,0); cArr.set(name,central.length);
    centrals.push(cArr);
    offset+=localArr.length;
  });
  var cdStart=offset, cdSize=0;
  centrals.forEach(function(c){cdSize+=c.length;});
  var end=[].concat([0x50,0x4b,0x05,0x06,0,0,0,0],putU16(files.length),putU16(files.length),putU32(cdSize),putU32(cdStart),putU16(0));
  var total=offset+cdSize+end.length, out=new Uint8Array(total), p=0;
  locals.forEach(function(a){out.set(a,p);p+=a.length;});
  centrals.forEach(function(a){out.set(a,p);p+=a.length;});
  out.set(end,p);
  return new Blob([out],{type:"application/zip"});
}
function exportFiles(site){
  var files=[
    {name:"css/site.css",data:exportCSS(site)},
    {name:"robots.txt",data:robotsTxt(site)},
    {name:"sitemap.xml",data:sitemapXml(site)},
    {name:".htaccess",data:apacheRedirects(site)},
    {name:"_redirects",data:staticRedirects(site)},
    {name:"404.html",data:notFoundHTML(site)},
    {name:"og.svg",data:ogSVG(site)},
    {name:"README.txt",data:"This zip is a static layout preview exported from AIUseFlow.\nIt is not a hosted website. Add your own domain in the SEO panel before using sitemap and canonical URLs.\nThe optional AI hook is disabled. Forms do not have a server.\nOG image is an SVG card; replace og.svg with a PNG for Facebook and LinkedIn.\n"}
  ];
  site.pages.forEach(function(id){
    var p=PAGE_BY_ID[id]; if(!p) return;
    files.push({name:p.file,data:fullPageHTML(site,id)});
  });
  return files;
}
function parseDoc(html){
  return new DOMParser().parseFromString(html,"text/html");
}
function metaContent(doc,sel){
  var el=doc.querySelector(sel);
  return el? (el.getAttribute("content")||"") : "";
}
function healthScan(site){
  var issues=[];
  function add(level,code,msg){issues.push({level:level,code:code,msg:msg});}
  if(!originOf(site)) add("warn","domain","Add your real site URL so sitemap.xml and canonical tags use absolute addresses.");
  else if(/^(https?:\/\/)?(www\.)?(example\.com|example\.invalid|yoursite\.example)(\/|$)/i.test(site.seo.domain||"")) add("warn","domain","The site URL still looks like a placeholder. Use your real domain.");
  var titles={};
  site.pages.forEach(function(id){
    var html=fullPageHTML(site,id);
    var doc=parseDoc(html);
    var title=(doc.querySelector("title")&&doc.querySelector("title").textContent||"").trim();
    var desc=metaContent(doc,'meta[name="description"]');
    var robots=metaContent(doc,'meta[name="robots"]');
    var ogt=metaContent(doc,'meta[property="og:title"]');
    var ogd=metaContent(doc,'meta[property="og:description"]');
    var ogi=metaContent(doc,'meta[property="og:image"]');
    var h1=doc.querySelectorAll("h1");
    var ld=doc.querySelector('script[type="application/ld+json"]');
    var rec=PAGE_BY_ID[id];
    var label=rec?rec.file:id;
    if(!title) add("bad","title-"+id,label+": missing title tag.");
    else if(title.length<15) add("warn","title-short-"+id,label+": title is short ("+title.length+" characters).");
    else if(title.length>60) add("warn","title-long-"+id,label+": title is long ("+title.length+" characters).");
    if(title&&titles[title]) add("warn","title-dup-"+id,label+": title is not unique.");
    if(title) titles[title]=1;
    if(!desc) add("bad","desc-"+id,label+": missing meta description.");
    else if(desc.length<50) add("warn","desc-short-"+id,label+": meta description is short ("+desc.length+" characters).");
    else if(desc.length>160) add("warn","desc-long-"+id,label+": meta description is long ("+desc.length+" characters).");
    if(!robots) add("bad","robots-"+id,label+": missing robots meta.");
    if(!ogt) add("bad","ogt-"+id,label+": missing og:title.");
    if(!ogd) add("bad","ogd-"+id,label+": missing og:description.");
    if(!ogi) add("warn","ogi-"+id,label+": missing og:image.");
    if(h1.length===0) add("bad","h1-"+id,label+": no H1 in the page body.");
    if(h1.length>1) add("warn","h1many-"+id,label+": more than one H1.");
    if(!ld) add("bad","ld-"+id,label+": missing JSON-LD.");
    else {
      try{
        var json=JSON.parse(ld.textContent);
        if(!json["@context"]||String(json["@context"]).indexOf("schema.org")===-1) add("bad","ldctx-"+id,label+": JSON-LD @context is not schema.org.");
        var graph=json["@graph"]||[json];
        if(!graph.length) add("bad","ldempty-"+id,label+": JSON-LD has no nodes.");
      }catch(err){ add("bad","ldparse-"+id,label+": JSON-LD is not valid JSON."); }
    }
  });
  var sm=sitemapXml(site);
  site.pages.forEach(function(id){
    var p=PAGE_BY_ID[id]; if(!p) return;
    if(p.file==="index.html"){
      if(originOf(site)){
        if(sm.indexOf(originOf(site))===-1) add("bad","sm-"+id,"sitemap.xml does not list the home URL.");
      } else if(sm.indexOf("index.html")===-1) add("bad","sm-"+id,"sitemap.xml does not list index.html.");
    } else if(sm.indexOf(p.file)===-1) add("bad","sm-"+id,"sitemap.xml does not list "+p.file+".");
  });
  var robots=robotsTxt(site);
  if(site.seo.robotsIndex&&/Disallow: \//.test(robots)&&!/Allow: \//.test(robots)) add("warn","robots-sync","robots.txt disallows all crawlers while robots meta allows indexing.");
  if(!site.seo.robotsIndex&&/Allow: \//.test(robots)&&!/Disallow: \//.test(robots)) add("warn","robots-sync2","robots meta is noindex but robots.txt allows crawling.");
  if(originOf(site)&&robots.indexOf("Sitemap:")===-1) add("warn","robots-sm","robots.txt has no Sitemap line.");
  var seen={};
  (site.redirects||[]).forEach(function(r){
    if(!r.from||!r.to) add("warn","redir-empty","A redirect row is missing a from or to path.");
    else if(r.from===r.to) add("bad","redir-loop","Redirect "+r.from+" points to itself.");
    if(r.from&&seen[r.from]) add("warn","redir-dup","More than one redirect starts at "+r.from+".");
    if(r.from) seen[r.from]=1;
  });
  if(!issues.length) add("ok","pass","Site Health checked the generated HTML, robots.txt, sitemap.xml and JSON-LD. No issues found.");
  return issues;
}
function applyFixes(site){
  function clip(s,min,max){
    s=text(s).replace(/\s+/g," ").trim();
    if(s.length>max) s=s.slice(0,max-1).replace(/\s+\S*$/,"")+"…";
    if(s.length&&s.length<min) s=s+" — "+site.name;
    if(s.length>max) s=s.slice(0,max);
    return s;
  }
  site.seo.title=clip(site.seo.title||site.name,15,60);
  site.seo.description=clip(site.seo.description||site.tagline||(site.name+" website layout preview."),50,160);
  site.seo.ogTitle=clip(site.seo.ogTitle||site.seo.title,15,70);
  site.seo.ogDescription=clip(site.seo.ogDescription||site.seo.description,50,160);
  if(!site.seo.ogImage) site.seo.ogImage="og.svg";
  return site;
}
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
function paintEditor(root){
  var el=$("#auf-sb-editor",root), site=state.site; if(!el||!site) return;
  var checks=PAGE_CATALOG.map(function(p){
    var on=site.pages.indexOf(p.id)!==-1?" checked":"";
    var dis=p.id==="home"?" disabled":"";
    return "<label><input type=\"checkbox\" data-page=\""+p.id+"\""+on+dis+"> "+esc(p.label)+"</label>";
  }).join("");
  el.innerHTML='<h3>Edit this layout</h3><p class="sub">Changes apply to the preview immediately. Home stays in the set so the site has an entry page.</p><div class="auf-sb-fields">'+
    '<label class="auf-sb-field">Business name<input type="text" data-ed="name" value="'+esc(site.name)+'"></label>'+
    '<label class="auf-sb-field">City<input type="text" data-ed="city" value="'+esc(site.city)+'"></label>'+
    '<div class="auf-sb-field">Colours<div class="auf-sb-color"><input type="color" data-ed="accent" value="'+toColor(site.accent)+'" title="Accent"><input type="color" data-ed="bg" value="'+toColor(site.bg)+'" title="Background"><input type="color" data-ed="ink" value="'+toColor(site.ink)+'" title="Text"></div></div>'+
    '<label class="auf-sb-field">Font<select data-ed="font"><option value="sans"'+(site.font==="sans"?" selected":"")+">Sans</option><option value=\"serif\""+(site.font==="serif"?" selected":"")+">Serif</option><option value=\"mixed\""+(site.font==="mixed"?" selected":"")+">Mixed (serif headings)</option></select></label>"+
    '<div class="auf-sb-field">Pages<div class="auf-sb-pageset">'+checks+"</div></div></div>";
  $$("[data-ed]",el).forEach(function(inp){
    inp.addEventListener("input",function(){
      var k=inp.getAttribute("data-ed");
      site[k]=inp.value;
      if(k==="name"||k==="city"){
        if(!site.seo._touchedTitle) site.seo.title=site.name+(site.city?" in "+site.city:"");
        if(!site.seo._touchedDesc) site.seo.description=(site.tagline||site.name).slice(0,160);
        site.seo.ogTitle=site.seo.title; site.seo.ogDescription=site.seo.description;
      }
      paintScreen(root,false); paintTabs(root); paintSeo(root);
    });
  });
  $$("[data-page]",el).forEach(function(cb){
    cb.addEventListener("change",function(){
      var id=cb.getAttribute("data-page");
      if(id==="home"){ cb.checked=true; return; }
      if(cb.checked){ if(site.pages.indexOf(id)===-1) site.pages.push(id); }
      else site.pages=site.pages.filter(function(x){return x!==id;});
      if(site.pages.indexOf(state.page)===-1) state.page="home";
      paintTabs(root); paintScreen(root,false); paintSeo(root);
    });
  });
}
function writeSeo(inp,site){
  var k=inp.getAttribute("data-seo");
  if(k==="robotsIndex"||k==="robotsFollow") site.seo[k]=inp.checked;
  else site.seo[k]=inp.value;
  if(k==="title") site.seo._touchedTitle=true;
  if(k==="description") site.seo._touchedDesc=true;
}
function paintSeo(root){
  var el=$("#auf-sb-seo",root), site=state.site; if(!el||!site) return;
  var issues=healthScan(site);
  var list=issues.map(function(i){return '<li class="'+i.level+'">'+esc(i.msg)+"</li>";}).join("");
  var redir=(site.redirects||[]).map(function(r,idx){
    return '<div class="auf-sb-redir-row"><input data-rf="'+idx+'" value="'+esc(r.from||"")+'" placeholder="/old-page"><input data-rt="'+idx+'" value="'+esc(r.to||"")+'" placeholder="/new-page"><select data-rc="'+idx+'"><option value="301"'+(String(r.code||"301")==="301"?" selected":"")+'>301</option><option value="302"'+(String(r.code)==="302"?" selected":"")+'>302</option></select><button type="button" class="auf-sb-iconbtn" data-rx="'+idx+'">Remove</button></div>';
  }).join("");
  el.innerHTML='<h3>SEO for this generated site</h3><p class="sub">These controls write real tags and files into the export. They also update the HTML Site Health is scanning. This preview does not publish the site.</p><div class="auf-sb-fields">'+
    '<label class="auf-sb-field">Site URL (used in canonical tags and sitemap)<input type="text" data-seo="domain" inputmode="url" placeholder="https://www.your-domain.com" value="'+esc(site.seo.domain||"")+'"></label>'+
    '<label class="auf-sb-field">Title<input type="text" data-seo="title" value="'+esc(site.seo.title||"")+'"></label>'+
    '<label class="auf-sb-field">Meta description<textarea data-seo="description" rows="2">'+esc(site.seo.description||"")+"</textarea></label>"+
    '<label class="auf-sb-field">OG title<input type="text" data-seo="ogTitle" value="'+esc(site.seo.ogTitle||"")+'"></label>'+
    '<label class="auf-sb-field">OG description<textarea data-seo="ogDescription" rows="2">'+esc(site.seo.ogDescription||"")+"</textarea></label>"+
    '<label class="auf-sb-field"><span><input type="checkbox" data-seo="robotsIndex"'+(site.seo.robotsIndex?" checked":"")+"> Allow search indexing (robots meta + robots.txt)</span></label>"+
    '<label class="auf-sb-field"><span><input type="checkbox" data-seo="robotsFollow"'+(site.seo.robotsFollow?" checked":"")+"> Allow following links</span></label>"+
    "</div>"+
    '<h3 style="margin-top:14px">Site Health</h3><p class="sub">Scans the generated HTML, JSON-LD, robots.txt and sitemap.xml that will go into the zip.</p>'+
    '<ul class="auf-sb-health">'+list+"</ul>"+
    '<div class="auf-sb-row" style="margin-top:8px"><button type="button" class="auf-sb-iconbtn" id="auf-sb-fix">Fix issues that can be fixed</button><button type="button" class="auf-sb-iconbtn" id="auf-sb-rescan">Scan again</button></div>'+
    '<h3 style="margin-top:14px">Redirects</h3><p class="sub">Written into an Apache config file and a _redirects map in the export, with a real 404.html page.</p>'+
    '<div class="auf-sb-redir" id="auf-sb-redir">'+redir+"</div>"+
    '<button type="button" class="auf-sb-iconbtn" id="auf-sb-addredir">Add redirect</button>'+
    '<h3 style="margin-top:14px">Export</h3>'+
    '<div class="auf-sb-row"><button type="button" class="auf-sb-dl" id="auf-sb-zip">Download site (.zip)</button></div>'+
    '<p class="sub">The zip is a static site: one HTML file per page, css/site.css, robots.txt, sitemap.xml, Apache redirects, _redirects, 404.html and og.svg.</p>'+
    '<div class="auf-sb-unavail"><strong>Search Console — unavailable.</strong> Connecting Google Search Console needs a site that is already published and a Google sign-in. This preview cannot do that, and we do not fake a connection.</div>'+
    '<div class="auf-sb-unavail"><strong>Host or publish — unavailable.</strong> Publishing or hosting the generated site is not built. Download the zip and deploy it yourself if you want it live somewhere.</div>'+
    '<h3 style="margin-top:14px">robots.txt</h3><pre class="auf-sb-code" id="auf-sb-robots">'+esc(robotsTxt(site))+"</pre>"+
    '<h3 style="margin-top:14px">sitemap.xml</h3><pre class="auf-sb-code" id="auf-sb-sitemap">'+esc(sitemapXml(site))+"</pre>";
  $$("[data-seo]",el).forEach(function(inp){
    inp.addEventListener("input",function(){ writeSeo(inp,site); });
    inp.addEventListener("change",function(){ writeSeo(inp,site); paintSeo(root); refreshChrome(root); });
  });
  $$("[data-rf],[data-rt],[data-rc]",el).forEach(function(inp){
    inp.addEventListener("input",function(){
      var i=parseInt(inp.getAttribute("data-rf")||inp.getAttribute("data-rt")||inp.getAttribute("data-rc"),10);
      if(!site.redirects[i]) site.redirects[i]={from:"",to:"",code:"301"};
      if(inp.hasAttribute("data-rf")) site.redirects[i].from=inp.value.trim();
      if(inp.hasAttribute("data-rt")) site.redirects[i].to=inp.value.trim();
      if(inp.hasAttribute("data-rc")) site.redirects[i].code=inp.value;
    });
  });
  $$("[data-rx]",el).forEach(function(btn){
    btn.addEventListener("click",function(){
      var i=parseInt(btn.getAttribute("data-rx"),10);
      site.redirects.splice(i,1);
      paintSeo(root);
    });
  });
  var add=$("#auf-sb-addredir",el); if(add) add.addEventListener("click",function(){ site.redirects.push({from:"",to:"",code:"301"}); paintSeo(root); });
  var fix=$("#auf-sb-fix",el); if(fix) fix.addEventListener("click",function(){ applyFixes(site); paintSeo(root); paintScreen(root,false); refreshChrome(root); });
  var scan=$("#auf-sb-rescan",el); if(scan) scan.addEventListener("click",function(){ paintSeo(root); });
  var zip=$("#auf-sb-zip",el); if(zip) zip.addEventListener("click",function(){ downloadZip(site); });
}
function downloadZip(site){
  var files=exportFiles(site);
  var blob=makeZip(files);
  var a=document.createElement("a");
  var safe=(site.name||"site").toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")||"layout-preview";
  a.href=URL.createObjectURL(blob);
  a.download=safe+"-layout-preview.zip";
  document.body.appendChild(a); a.click();
  setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); },1500);
}
function init(){
  var root=document.getElementById("auf-site-builder");
  if(!root) return;
  mount(root);
}
if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",init);
else init();
})();
