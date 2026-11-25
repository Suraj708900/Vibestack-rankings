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
  return '<div class="'+cls+'" data-theme="'+esc(site.theme)+'" data-level="'+esc(site.level)+'" data-style="'+esc(site.style)+'" style="'+siteVars(site)+'">'+navHTML(site,pageId)+'<div class="sb-page-body">'+pageBody(site,pageId)+"</div></div>";
}
