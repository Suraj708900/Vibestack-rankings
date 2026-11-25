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
    '<label class="auf-sb-field">Site URL (used in canonical tags and sitemap)<input type="url" data-seo="domain" placeholder="https://www.your-domain.com" value="'+esc(site.seo.domain||"")+'"></label>'+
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
