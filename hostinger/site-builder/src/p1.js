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
  {id:"services",label:"Services",file:"services.html",keys:["service","services","what we do","offerings"]},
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
