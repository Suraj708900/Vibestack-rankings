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
  var called=t.match(/\b(?:called|named|name is)\s+["']?([A-Za-z0-9][\w'&]*(?:\s+[A-Za-z0-9][\w'&]*){0,4})["']?/i);
  if(called) return called[1].trim();
  var branded=t.match(/\bfor\s+([A-Z][\w'&]*(?:\s+[A-Z][\w'&]*){0,3})\b/);
  if(branded) return branded[1].trim();
  return "";
}
function extractCity(raw){
  var t=text(raw);
  var m=t.match(/\b(?:in|at|based in|from)\s+([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){0,2})\b/);
  if(m) return m[1];
  var lower=t.match(/\b(?:in|based in|from)\s+([a-z][a-z]+)(?:\s|,|\.|$)/i);
  if(lower) return titleCase(lower[1]);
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
  function add(group){
    (TOOLS[group]||[]).forEach(function(t){
      if(picks.length<4&&!picks.some(function(x){return x.slug===t.slug;})) picks.push(t);
    });
  }
  add("builders");
  if(kind==="photographer"||kind==="agency") add("image");
  else add("image");
  add("seo");
  add("copy");
  return picks.slice(0,4).map(function(t){return {slug:t.slug,name:t.name,blurb:t.blurb,href:"/t/"+t.slug+".html"};});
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
