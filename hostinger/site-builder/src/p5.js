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
  else if(/yoursite\.example|example\.com|example\.invalid/i.test(site.seo.domain||"")) add("warn","domain","The site URL still looks like a placeholder. Use your real domain.");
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
