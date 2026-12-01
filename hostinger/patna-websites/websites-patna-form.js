(function(){
  var form=document.getElementById("patna-form");
  if(!form)return;
  var statusEl=document.getElementById("patna-status");
  var elapsed=document.getElementById("patna-elapsed");
  var ccSel=document.getElementById("patna-cc");
  var phoneNat=document.getElementById("patna-phone-national");
  var phoneHid=document.getElementById("patna-phone");
  var COUNTRIES=[{"iso":"AF","name":"Afghanistan","dial":"93","min":9,"max":9},{"iso":"AL","name":"Albania","dial":"355","min":8,"max":9},{"iso":"DZ","name":"Algeria","dial":"213","min":8,"max":9},{"iso":"AS","name":"American Samoa","dial":"1","min":10,"max":10},{"iso":"AD","name":"Andorra","dial":"376","min":6,"max":9},{"iso":"AO","name":"Angola","dial":"244","min":9,"max":9},{"iso":"AI","name":"Anguilla","dial":"1","min":10,"max":10},{"iso":"AG","name":"Antigua & Barbuda","dial":"1","min":10,"max":10},{"iso":"AR","name":"Argentina","dial":"54","min":10,"max":11},{"iso":"AM","name":"Armenia","dial":"374","min":8,"max":8},{"iso":"AW","name":"Aruba","dial":"297","min":7,"max":7},{"iso":"AC","name":"Ascension Island","dial":"247","min":5,"max":5},{"iso":"AU","name":"Australia","dial":"61","min":9,"max":9},{"iso":"AT","name":"Austria","dial":"43","min":4,"max":13},{"iso":"AZ","name":"Azerbaijan","dial":"994","min":9,"max":9},{"iso":"BS","name":"Bahamas","dial":"1","min":10,"max":10},{"iso":"BH","name":"Bahrain","dial":"973","min":8,"max":8},{"iso":"BD","name":"Bangladesh","dial":"880","min":6,"max":10},{"iso":"BB","name":"Barbados","dial":"1","min":10,"max":10},{"iso":"BY","name":"Belarus","dial":"375","min":9,"max":9},{"iso":"BE","name":"Belgium","dial":"32","min":8,"max":9},{"iso":"BZ","name":"Belize","dial":"501","min":7,"max":7},{"iso":"BJ","name":"Benin","dial":"229","min":10,"max":10},{"iso":"BM","name":"Bermuda","dial":"1","min":10,"max":10},{"iso":"BT","name":"Bhutan","dial":"975","min":7,"max":8},{"iso":"BO","name":"Bolivia","dial":"591","min":8,"max":8},{"iso":"BA","name":"Bosnia & Herzegovina","dial":"387","min":8,"max":9},{"iso":"BW","name":"Botswana","dial":"267","min":7,"max":8},{"iso":"BR","name":"Brazil","dial":"55","min":10,"max":11},{"iso":"IO","name":"British Indian Ocean Territory","dial":"246","min":7,"max":7},{"iso":"VG","name":"British Virgin Islands","dial":"1","min":10,"max":10},{"iso":"BN","name":"Brunei","dial":"673","min":7,"max":7},{"iso":"BG","name":"Bulgaria","dial":"359","min":6,"max":9},{"iso":"BF","name":"Burkina Faso","dial":"226","min":8,"max":8},{"iso":"BI","name":"Burundi","dial":"257","min":8,"max":8},{"iso":"KH","name":"Cambodia","dial":"855","min":8,"max":9},{"iso":"CM","name":"Cameroon","dial":"237","min":9,"max":9},{"iso":"CA","name":"Canada","dial":"1","min":10,"max":10},{"iso":"CV","name":"Cape Verde","dial":"238","min":7,"max":7},{"iso":"BQ","name":"Caribbean Netherlands","dial":"599","min":7,"max":7},{"iso":"KY","name":"Cayman Islands","dial":"1","min":10,"max":10},{"iso":"CF","name":"Central African Republic","dial":"236","min":8,"max":8},{"iso":"TD","name":"Chad","dial":"235","min":8,"max":8},{"iso":"CL","name":"Chile","dial":"56","min":9,"max":9},{"iso":"CN","name":"China","dial":"86","min":7,"max":11},{"iso":"CX","name":"Christmas Island","dial":"61","min":9,"max":9},{"iso":"CC","name":"Cocos (Keeling) Islands","dial":"61","min":9,"max":9},{"iso":"CO","name":"Colombia","dial":"57","min":8,"max":10},{"iso":"KM","name":"Comoros","dial":"269","min":7,"max":7},{"iso":"CG","name":"Congo - Brazzaville","dial":"242","min":9,"max":9},{"iso":"CD","name":"Congo - Kinshasa","dial":"243","min":7,"max":10},{"iso":"CK","name":"Cook Islands","dial":"682","min":5,"max":5},{"iso":"CR","name":"Costa Rica","dial":"506","min":8,"max":8},{"iso":"HR","name":"Croatia","dial":"385","min":8,"max":9},{"iso":"CU","name":"Cuba","dial":"53","min":6,"max":10},{"iso":"CW","name":"Cura\u00e7ao","dial":"599","min":7,"max":8},{"iso":"CY","name":"Cyprus","dial":"357","min":8,"max":8},{"iso":"CZ","name":"Czechia","dial":"420","min":9,"max":9},{"iso":"CI","name":"C\u00f4te d\u2019Ivoire","dial":"225","min":10,"max":10},{"iso":"DK","name":"Denmark","dial":"45","min":8,"max":8},{"iso":"DJ","name":"Djibouti","dial":"253","min":8,"max":8},{"iso":"DM","name":"Dominica","dial":"1","min":10,"max":10},{"iso":"DO","name":"Dominican Republic","dial":"1","min":10,"max":10},{"iso":"EC","name":"Ecuador","dial":"593","min":8,"max":9},{"iso":"EG","name":"Egypt","dial":"20","min":8,"max":10},{"iso":"SV","name":"El Salvador","dial":"503","min":8,"max":8},{"iso":"GQ","name":"Equatorial Guinea","dial":"240","min":9,"max":9},{"iso":"ER","name":"Eritrea","dial":"291","min":7,"max":7},{"iso":"EE","name":"Estonia","dial":"372","min":7,"max":8},{"iso":"SZ","name":"Eswatini","dial":"268","min":8,"max":8},{"iso":"ET","name":"Ethiopia","dial":"251","min":9,"max":9},{"iso":"FK","name":"Falkland Islands","dial":"500","min":5,"max":5},{"iso":"FO","name":"Faroe Islands","dial":"298","min":6,"max":6},{"iso":"FJ","name":"Fiji","dial":"679","min":7,"max":7},{"iso":"FI","name":"Finland","dial":"358","min":5,"max":10},{"iso":"FR","name":"France","dial":"33","min":9,"max":9},{"iso":"GF","name":"French Guiana","dial":"594","min":9,"max":9},{"iso":"PF","name":"French Polynesia","dial":"689","min":8,"max":8},{"iso":"GA","name":"Gabon","dial":"241","min":7,"max":8},{"iso":"GM","name":"Gambia","dial":"220","min":7,"max":9},{"iso":"GE","name":"Georgia","dial":"995","min":9,"max":9},{"iso":"DE","name":"Germany","dial":"49","min":5,"max":15},{"iso":"GH","name":"Ghana","dial":"233","min":9,"max":9},{"iso":"GI","name":"Gibraltar","dial":"350","min":8,"max":8},{"iso":"GR","name":"Greece","dial":"30","min":10,"max":10},{"iso":"GL","name":"Greenland","dial":"299","min":6,"max":6},{"iso":"GD","name":"Grenada","dial":"1","min":10,"max":10},{"iso":"GP","name":"Guadeloupe","dial":"590","min":9,"max":9},{"iso":"GU","name":"Guam","dial":"1","min":10,"max":10},{"iso":"GT","name":"Guatemala","dial":"502","min":8,"max":8},{"iso":"GG","name":"Guernsey","dial":"44","min":10,"max":10},{"iso":"GN","name":"Guinea","dial":"224","min":8,"max":9},{"iso":"GW","name":"Guinea-Bissau","dial":"245","min":9,"max":9},{"iso":"GY","name":"Guyana","dial":"592","min":7,"max":7},{"iso":"HT","name":"Haiti","dial":"509","min":8,"max":8},{"iso":"HN","name":"Honduras","dial":"504","min":8,"max":8},{"iso":"HK","name":"Hong Kong SAR China","dial":"852","min":8,"max":8},{"iso":"HU","name":"Hungary","dial":"36","min":8,"max":9},{"iso":"IS","name":"Iceland","dial":"354","min":7,"max":9},{"iso":"IN","name":"India","dial":"91","min":10,"max":10},{"iso":"ID","name":"Indonesia","dial":"62","min":7,"max":12},{"iso":"IR","name":"Iran","dial":"98","min":6,"max":10},{"iso":"IQ","name":"Iraq","dial":"964","min":8,"max":10},{"iso":"IE","name":"Ireland","dial":"353","min":7,"max":10},{"iso":"IM","name":"Isle of Man","dial":"44","min":10,"max":10},{"iso":"IL","name":"Israel","dial":"972","min":8,"max":12},{"iso":"IT","name":"Italy","dial":"39","min":6,"max":12},{"iso":"JM","name":"Jamaica","dial":"1","min":10,"max":10},{"iso":"JP","name":"Japan","dial":"81","min":9,"max":10},{"iso":"JE","name":"Jersey","dial":"44","min":10,"max":10},{"iso":"JO","name":"Jordan","dial":"962","min":8,"max":9},{"iso":"KZ","name":"Kazakhstan","dial":"7","min":10,"max":10},{"iso":"KE","name":"Kenya","dial":"254","min":7,"max":9},{"iso":"KI","name":"Kiribati","dial":"686","min":5,"max":8},{"iso":"XK","name":"Kosovo","dial":"383","min":8,"max":12},{"iso":"KW","name":"Kuwait","dial":"965","min":8,"max":8},{"iso":"KG","name":"Kyrgyzstan","dial":"996","min":9,"max":9},{"iso":"LA","name":"Laos","dial":"856","min":8,"max":10},{"iso":"LV","name":"Latvia","dial":"371","min":8,"max":8},{"iso":"LB","name":"Lebanon","dial":"961","min":7,"max":8},{"iso":"LS","name":"Lesotho","dial":"266","min":8,"max":8},{"iso":"LR","name":"Liberia","dial":"231","min":7,"max":9},{"iso":"LY","name":"Libya","dial":"218","min":9,"max":9},{"iso":"LI","name":"Liechtenstein","dial":"423","min":7,"max":9},{"iso":"LT","name":"Lithuania","dial":"370","min":8,"max":8},{"iso":"LU","name":"Luxembourg","dial":"352","min":4,"max":11},{"iso":"MO","name":"Macao SAR China","dial":"853","min":8,"max":8},{"iso":"MG","name":"Madagascar","dial":"261","min":9,"max":9},{"iso":"MW","name":"Malawi","dial":"265","min":7,"max":9},{"iso":"MY","name":"Malaysia","dial":"60","min":8,"max":10},{"iso":"MV","name":"Maldives","dial":"960","min":7,"max":7},{"iso":"ML","name":"Mali","dial":"223","min":8,"max":8},{"iso":"MT","name":"Malta","dial":"356","min":8,"max":8},{"iso":"MH","name":"Marshall Islands","dial":"692","min":7,"max":7},{"iso":"MQ","name":"Martinique","dial":"596","min":9,"max":9},{"iso":"MR","name":"Mauritania","dial":"222","min":8,"max":8},{"iso":"MU","name":"Mauritius","dial":"230","min":7,"max":8},{"iso":"YT","name":"Mayotte","dial":"262","min":9,"max":9},{"iso":"MX","name":"Mexico","dial":"52","min":10,"max":10},{"iso":"FM","name":"Micronesia","dial":"691","min":7,"max":7},{"iso":"MD","name":"Moldova","dial":"373","min":8,"max":8},{"iso":"MC","name":"Monaco","dial":"377","min":8,"max":9},{"iso":"MN","name":"Mongolia","dial":"976","min":8,"max":10},{"iso":"ME","name":"Montenegro","dial":"382","min":8,"max":8},{"iso":"MS","name":"Montserrat","dial":"1","min":10,"max":10},{"iso":"MA","name":"Morocco","dial":"212","min":9,"max":9},{"iso":"MZ","name":"Mozambique","dial":"258","min":8,"max":9},{"iso":"MM","name":"Myanmar (Burma)","dial":"95","min":6,"max":10},{"iso":"NA","name":"Namibia","dial":"264","min":8,"max":9},{"iso":"NR","name":"Nauru","dial":"674","min":7,"max":7},{"iso":"NP","name":"Nepal","dial":"977","min":8,"max":10},{"iso":"NL","name":"Netherlands","dial":"31","min":9,"max":11},{"iso":"NC","name":"New Caledonia","dial":"687","min":6,"max":6},{"iso":"NZ","name":"New Zealand","dial":"64","min":8,"max":10},{"iso":"NI","name":"Nicaragua","dial":"505","min":8,"max":8},{"iso":"NE","name":"Niger","dial":"227","min":8,"max":8},{"iso":"NG","name":"Nigeria","dial":"234","min":10,"max":10},{"iso":"NU","name":"Niue","dial":"683","min":4,"max":7},{"iso":"NF","name":"Norfolk Island","dial":"672","min":6,"max":6},{"iso":"KP","name":"North Korea","dial":"850","min":8,"max":10},{"iso":"MK","name":"North Macedonia","dial":"389","min":8,"max":8},{"iso":"MP","name":"Northern Mariana Islands","dial":"1","min":10,"max":10},{"iso":"NO","name":"Norway","dial":"47","min":8,"max":8},{"iso":"OM","name":"Oman","dial":"968","min":8,"max":8},{"iso":"PK","name":"Pakistan","dial":"92","min":9,"max":10},{"iso":"PW","name":"Palau","dial":"680","min":7,"max":7},{"iso":"PS","name":"Palestinian Territories","dial":"970","min":8,"max":9},{"iso":"PA","name":"Panama","dial":"507","min":7,"max":8},{"iso":"PG","name":"Papua New Guinea","dial":"675","min":7,"max":8},{"iso":"PY","name":"Paraguay","dial":"595","min":7,"max":9},{"iso":"PE","name":"Peru","dial":"51","min":8,"max":9},{"iso":"PH","name":"Philippines","dial":"63","min":6,"max":10},{"iso":"PL","name":"Poland","dial":"48","min":7,"max":9},{"iso":"PT","name":"Portugal","dial":"351","min":9,"max":9},{"iso":"PR","name":"Puerto Rico","dial":"1","min":10,"max":10},{"iso":"QA","name":"Qatar","dial":"974","min":8,"max":8},{"iso":"RO","name":"Romania","dial":"40","min":6,"max":9},{"iso":"RU","name":"Russia","dial":"7","min":10,"max":10},{"iso":"RW","name":"Rwanda","dial":"250","min":8,"max":9},{"iso":"RE","name":"R\u00e9union","dial":"262","min":9,"max":9},{"iso":"WS","name":"Samoa","dial":"685","min":5,"max":10},{"iso":"SM","name":"San Marino","dial":"378","min":8,"max":10},{"iso":"SA","name":"Saudi Arabia","dial":"966","min":9,"max":9},{"iso":"SN","name":"Senegal","dial":"221","min":9,"max":9},{"iso":"RS","name":"Serbia","dial":"381","min":7,"max":12},{"iso":"SC","name":"Seychelles","dial":"248","min":7,"max":7},{"iso":"SL","name":"Sierra Leone","dial":"232","min":8,"max":8},{"iso":"SG","name":"Singapore","dial":"65","min":8,"max":8},{"iso":"SX","name":"Sint Maarten","dial":"1","min":10,"max":10},{"iso":"SK","name":"Slovakia","dial":"421","min":6,"max":9},{"iso":"SI","name":"Slovenia","dial":"386","min":8,"max":8},{"iso":"SB","name":"Solomon Islands","dial":"677","min":5,"max":7},{"iso":"SO","name":"Somalia","dial":"252","min":6,"max":9},{"iso":"ZA","name":"South Africa","dial":"27","min":5,"max":9},{"iso":"KR","name":"South Korea","dial":"82","min":5,"max":10},{"iso":"SS","name":"South Sudan","dial":"211","min":9,"max":9},{"iso":"ES","name":"Spain","dial":"34","min":9,"max":9},{"iso":"LK","name":"Sri Lanka","dial":"94","min":9,"max":9},{"iso":"BL","name":"St. Barth\u00e9lemy","dial":"590","min":9,"max":9},{"iso":"SH","name":"St. Helena","dial":"290","min":4,"max":5},{"iso":"KN","name":"St. Kitts & Nevis","dial":"1","min":10,"max":10},{"iso":"LC","name":"St. Lucia","dial":"1","min":10,"max":10},{"iso":"MF","name":"St. Martin","dial":"590","min":9,"max":9},{"iso":"PM","name":"St. Pierre & Miquelon","dial":"508","min":6,"max":9},{"iso":"VC","name":"St. Vincent & Grenadines","dial":"1","min":10,"max":10},{"iso":"SD","name":"Sudan","dial":"249","min":9,"max":9},{"iso":"SR","name":"Suriname","dial":"597","min":6,"max":7},{"iso":"SJ","name":"Svalbard & Jan Mayen","dial":"47","min":8,"max":8},{"iso":"SE","name":"Sweden","dial":"46","min":7,"max":9},{"iso":"CH","name":"Switzerland","dial":"41","min":9,"max":9},{"iso":"SY","name":"Syria","dial":"963","min":8,"max":9},{"iso":"ST","name":"S\u00e3o Tom\u00e9 & Pr\u00edncipe","dial":"239","min":7,"max":7},{"iso":"TW","name":"Taiwan","dial":"886","min":8,"max":9},{"iso":"TJ","name":"Tajikistan","dial":"992","min":9,"max":9},{"iso":"TZ","name":"Tanzania","dial":"255","min":9,"max":9},{"iso":"TH","name":"Thailand","dial":"66","min":8,"max":9},{"iso":"TL","name":"Timor-Leste","dial":"670","min":7,"max":8},{"iso":"TG","name":"Togo","dial":"228","min":8,"max":8},{"iso":"TK","name":"Tokelau","dial":"690","min":4,"max":7},{"iso":"TO","name":"Tonga","dial":"676","min":5,"max":7},{"iso":"TT","name":"Trinidad & Tobago","dial":"1","min":10,"max":10},{"iso":"TA","name":"Tristan da Cunha","dial":"290","min":4,"max":4},{"iso":"TN","name":"Tunisia","dial":"216","min":8,"max":8},{"iso":"TR","name":"Turkey","dial":"90","min":10,"max":10},{"iso":"TM","name":"Turkmenistan","dial":"993","min":8,"max":8},{"iso":"TC","name":"Turks & Caicos Islands","dial":"1","min":10,"max":10},{"iso":"TV","name":"Tuvalu","dial":"688","min":5,"max":7},{"iso":"VI","name":"U.S. Virgin Islands","dial":"1","min":10,"max":10},{"iso":"UG","name":"Uganda","dial":"256","min":9,"max":9},{"iso":"UA","name":"Ukraine","dial":"380","min":9,"max":9},{"iso":"AE","name":"United Arab Emirates","dial":"971","min":8,"max":9},{"iso":"GB","name":"United Kingdom","dial":"44","min":9,"max":10},{"iso":"US","name":"United States","dial":"1","min":10,"max":10},{"iso":"UY","name":"Uruguay","dial":"598","min":8,"max":8},{"iso":"UZ","name":"Uzbekistan","dial":"998","min":9,"max":9},{"iso":"VU","name":"Vanuatu","dial":"678","min":5,"max":7},{"iso":"VA","name":"Vatican City","dial":"39","min":6,"max":11},{"iso":"VE","name":"Venezuela","dial":"58","min":10,"max":10},{"iso":"VN","name":"Vietnam","dial":"84","min":9,"max":10},{"iso":"WF","name":"Wallis & Futuna","dial":"681","min":6,"max":6},{"iso":"EH","name":"Western Sahara","dial":"212","min":9,"max":9},{"iso":"YE","name":"Yemen","dial":"967","min":7,"max":9},{"iso":"ZM","name":"Zambia","dial":"260","min":9,"max":9},{"iso":"ZW","name":"Zimbabwe","dial":"263","min":9,"max":9},{"iso":"AX","name":"\u00c5land Islands","dial":"358","min":6,"max":10}];
  var userSetCC=false;
  function byIso(iso){iso=String(iso||"").toUpperCase();for(var i=0;i<COUNTRIES.length;i++){if(COUNTRIES[i].iso===iso)return COUNTRIES[i]}return null}
  function flag(iso){try{return String.fromCodePoint.apply(null,String(iso).split("").map(function(c){return 127397+c.charCodeAt(0)}))}catch(e){return ""}}
  function fillCountries(selected){
    if(!ccSel)return;
    var sel=selected||"IN";
    var html=[];
    for(var i=0;i<COUNTRIES.length;i++){
      var c=COUNTRIES[i];
      html.push('<option value="'+c.iso+'"'+(c.iso===sel?' selected':'')+'>'+flag(c.iso)+' '+c.name+' (+'+c.dial+')</option>');
    }
    ccSel.innerHTML=html.join("");
    ccSel.value=byIso(sel)?sel:"IN";
  }
  function currentCountry(){return byIso(ccSel&&ccSel.value)||byIso("IN")}
  function applyPhoneRules(){
    var c=currentCountry();
    if(!phoneNat||!c)return;
    phoneNat.setAttribute("maxlength",String(c.max));
    phoneNat.maxLength=c.max;
    phoneNat.setAttribute("minlength",String(c.min));
    var v=(phoneNat.value||"").replace(/\D/g,"");
    if(v.length>c.max)v=v.slice(0,c.max);
    phoneNat.value=v;
    if(c.iso==="IN")phoneNat.placeholder="10-digit mobile number";
    else if(c.min===c.max)phoneNat.placeholder=c.max+"-digit number";
    else phoneNat.placeholder=c.min+"\u2013"+c.max+" digit number";
    composePhone();
  }
  function composePhone(){
    var c=currentCountry();
    var v=phoneNat?String(phoneNat.value||"").replace(/\D/g,""):"";
    var e164=(c&&v)?("+"+c.dial+v):"";
    if(phoneHid)phoneHid.value=e164;
    return e164;
  }
  function detectCountry(){
    var iso="";
    try{
      var tz=Intl.DateTimeFormat().resolvedOptions().timeZone;
      if(tz==="Asia/Kolkata"||tz==="Asia/Calcutta")iso="IN";
    }catch(e){}
    if(!iso){
      var lang=(navigator.language||navigator.userLanguage||"").toUpperCase();
      var m=lang.match(/-([A-Z]{2})$/);
      if(m&&byIso(m[1]))iso=m[1];
    }
    return byIso(iso)?iso:"IN";
  }
  fillCountries(detectCountry());
  applyPhoneRules();
  if(ccSel){ccSel.addEventListener("change",function(){userSetCC=true;applyPhoneRules();clearErr("phone")})}
  if(phoneNat){
    phoneNat.addEventListener("input",function(){
      phoneNat.value=String(phoneNat.value||"").replace(/\D/g,"").slice(0,parseInt(phoneNat.getAttribute("maxlength")||phoneNat.maxLength||15,10));
      composePhone();
      if(phoneNat.value)clearErr("phone");
    });
  }
  function meaningful(s){return (String(s||"").match(/[\p{L}\p{N}]/gu)||[]).length>=10}
  function showErr(key,msg){
    var el=document.getElementById("patna-err-"+key);
    var field=key==="phone"?phoneNat:(document.getElementById("patna-"+key)||form.querySelector('[name="'+key+'"]'));
    if(el){el.textContent=msg||""}
    if(field){field.classList.add("is-inv");field.setAttribute("aria-invalid","true")}
  }
  function clearErr(key){
    var el=document.getElementById("patna-err-"+key);
    var field=key==="phone"?phoneNat:(document.getElementById("patna-"+key)||form.querySelector('[name="'+key+'"]'));
    if(el){el.textContent=""}
    if(field){field.classList.remove("is-inv");field.removeAttribute("aria-invalid")}
  }
  function clearAllErr(){["name","email","phone","message"].forEach(clearErr)}
  var t0=Date.now();
  function setElapsed(){if(elapsed)elapsed.value=String(Date.now()-t0)}
  form.addEventListener("submit",function(e){
    setElapsed();
    composePhone();
    var fd=new FormData(form);
    var name=(fd.get("name")||"").toString().trim();
    var email=(fd.get("email")||"").toString().trim();
    var message=(fd.get("message")||"").toString().trim();
    var c=currentCountry();
    var national=phoneNat?String(phoneNat.value||"").replace(/\D/g,""):"";
    var phone=composePhone();
    if(statusEl){statusEl.className="patna-status";statusEl.textContent=""}
    clearAllErr();
    var errs={};
    if(!name||name.length<2)errs.name="Please enter your name (at least 2 characters).";
    if(!email||!/^[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/i.test(email))errs.email="Please enter a valid email address.";
    if(!national){errs.phone="Please enter your phone number."}
    else if(c&&c.iso==="IN"&&!/^[6-9][0-9]{9}$/.test(national)){errs.phone="Please enter a valid 10-digit Indian mobile number starting with 6, 7, 8 or 9."}
    else if(c&&(national.length<c.min||national.length>c.max)){errs.phone=c.min===c.max?("Please enter a valid "+c.max+"-digit phone number for the selected country."):("Please enter a valid "+c.min+"\u2013"+c.max+" digit phone number for the selected country.")}
    if(!meaningful(message))errs.message="Please enter a message of at least 10 letters or numbers.";
    if(Object.keys(errs).length){
      e.preventDefault();
      Object.keys(errs).forEach(function(k){showErr(k,errs[k])});
      var first=errs.name||errs.email||errs.phone||errs.message;
      if(statusEl){statusEl.classList.add("is-err");statusEl.textContent=first}
      return;
    }
    // Valid: native POST to https://aiuseflow.com/api/business-lead.php
    // (preview has no copy of this API; fetch would be blocked as cross-origin).
    if(statusEl){statusEl.textContent="Sending your request\u2026"}
  });

  var mail=document.getElementById("patna-mailto");
  if(mail){
    mail.addEventListener("click",function(){
      var name=(document.getElementById("patna-name")||{}).value||"";
      var email=(document.getElementById("patna-email")||{}).value||"";
      var message=(document.getElementById("patna-message")||{}).value||"";
      var phone=composePhone();
      var body="Name: "+name+"\nEmail: "+email+"\nPhone: "+phone+"\n\n"+message;
      mail.href="mailto:contact@aiuseflow.com?subject="+encodeURIComponent("Website quote for a Patna / Bihar business")+"&body="+encodeURIComponent(body);
    });
  }

  var wa=document.getElementById("patna-wa");
  if(wa){
    wa.addEventListener("click",function(ev){
      ev.preventDefault();
      var note=document.getElementById("patna-wa-banner");
      if(note){note.focus({preventScroll:false});note.scrollIntoView({block:"nearest"})}
      if(statusEl){/* keep form status alone */}
    });
  }
})();
