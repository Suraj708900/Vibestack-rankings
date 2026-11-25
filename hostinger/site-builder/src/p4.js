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
