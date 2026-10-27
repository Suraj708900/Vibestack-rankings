/* AIUseFlow free AI Website Audit assistant (₹0, no card). Text-only rendering (textContent), no secrets client-side. */
(function () {
  'use strict';
  if (window.__aac) return; window.__aac = 1;
  var API = '/api/audit-chat.php', SCAN = '/api/scan.php', LS = 'aiuf_ac_lang', SS = 'aiuf_ac_log', MAX = 800;
  var T = {
    en: {
      open: 'Ask the free AI audit assistant', title: 'AI Website Audit assistant', badge: 'Free · ₹0 · no card needed', close: 'Close assistant',
      lang: 'Reply language', chat: 'Chat', ck: 'Quick checklists', scan: 'Live scan', ph: 'Ask about SEO, speed, mobile or security…', send: 'Send',
      left: '{n} of {m} free questions left today', hello: 'Hi! Ask me about SEO basics, page speed, mobile usability or security headers. I give general guidance. I do not visit or scan your site.',
      warn: 'Do not share passwords, OTPs or card details.', thinking: 'Thinking…', you: 'You', ai: 'Assistant',
      notcfg: 'AI is not configured yet, so no answers are generated. The Quick checklists below work without AI.', paused: 'The free assistant is paused right now. The Quick checklists still work.',
      quota: "You've used today's {m} free questions. They reset at midnight IST. You were not charged and never will be for this assistant.",
      capacity: "Today's free AI capacity has been reached. Please try again tomorrow (resets at midnight IST). The Quick checklists still work.", reload: 'Please reload the page and try again.',
      cooldown: 'Please wait a few seconds before the next question.', busy: "The free assistant is busy or has reached today's overall capacity. Please try again later.",
      neterr: 'Could not reach the assistant. Check your connection and try again. Your question was not counted.', proverr: 'The AI service had a problem. Your question was not counted. Please try again.',
      empty: 'Please type a question.', toolong: 'Please keep your question under 800 characters.', toofast: 'Please wait a moment, then send again.', generic: 'Something went wrong. Please try again.',
      note: 'AI-generated general guidance. It did not visit or scan your site.', paid: 'Want hands-on help? Optional paid services are separate:', paidl: 'Hire me', dismiss: 'Dismiss',
      starters: ['How do I improve my site speed?', 'What are Core Web Vitals?', 'Basic SEO checklist for a small business site', 'Which security headers should I add?'],
      ckIntro: 'Static checklists written by AIUseFlow. No AI, nothing is scanned.',
      sUrl: 'Website address', sStrat: 'Device', sMob: 'Mobile', sDesk: 'Desktop', sRun: 'Run scan', sRunning: 'Scanning with PageSpeed Insights… this can take up to a minute.',
      sSrc: 'Results from the Google PageSpeed Insights API (lab test at {t}).', sFull: 'Open the full report', sNo: 'n/a'
    },
    hi: {
      open: 'मुफ़्त AI ऑडिट असिस्टेंट से पूछें', title: 'AI वेबसाइट ऑडिट असिस्टेंट', badge: 'मुफ़्त · ₹0 · कार्ड की ज़रूरत नहीं', close: 'असिस्टेंट बंद करें',
      lang: 'जवाब की भाषा', chat: 'चैट', ck: 'त्वरित चेकलिस्ट', scan: 'लाइव स्कैन', ph: 'SEO, स्पीड, मोबाइल या सिक्योरिटी के बारे में पूछें…', send: 'भेजें',
      left: 'आज {m} में से {n} मुफ़्त सवाल बाकी', hello: 'नमस्ते! SEO की बुनियादी बातें, पेज स्पीड, मोबाइल या सिक्योरिटी हेडर के बारे में पूछें। मैं सामान्य मार्गदर्शन देता हूँ। मैं आपकी साइट को खोलता या स्कैन नहीं करता।',
      warn: 'पासवर्ड, OTP या कार्ड की जानकारी साझा न करें।', thinking: 'सोच रहा है…', you: 'आप', ai: 'असिस्टेंट',
      notcfg: 'AI अभी सेट नहीं है, इसलिए कोई जवाब नहीं बनाया जाता। नीचे की त्वरित चेकलिस्ट बिना AI के काम करती है।', paused: 'मुफ़्त असिस्टेंट अभी रुका हुआ है। त्वरित चेकलिस्ट अब भी काम करती है।',
      quota: 'आज के {m} मुफ़्त सवाल पूरे हो गए। ये भारतीय समय रात 12 बजे फिर से मिलेंगे। आपसे कोई शुल्क नहीं लिया गया और इस असिस्टेंट के लिए कभी नहीं लिया जाएगा।',
      capacity: 'आज की मुफ़्त AI क्षमता पूरी हो गई है। कृपया कल फिर कोशिश करें (रात 12 बजे IST रीसेट)। Quick checklists अभी भी काम करती हैं।', reload: 'कृपया पेज रीलोड करके फिर कोशिश करें।',
      cooldown: 'अगला सवाल भेजने से पहले कुछ सेकंड रुकें।', busy: 'मुफ़्त असिस्टेंट अभी व्यस्त है या आज की कुल सीमा पूरी हो गई है। बाद में फिर कोशिश करें।',
      neterr: 'असिस्टेंट से कनेक्ट नहीं हो सका। इंटरनेट जाँचें और फिर कोशिश करें। आपका सवाल गिना नहीं गया।', proverr: 'AI सेवा में दिक्कत आई। आपका सवाल गिना नहीं गया। फिर कोशिश करें।',
      empty: 'कृपया सवाल लिखें।', toolong: 'सवाल 800 अक्षरों से छोटा रखें।', toofast: 'एक पल रुकें, फिर भेजें।', generic: 'कुछ गड़बड़ हुई। फिर कोशिश करें।',
      note: 'AI द्वारा बनाया सामान्य मार्गदर्शन। इसने आपकी साइट को नहीं खोला या स्कैन नहीं किया।', paid: 'हाथ से मदद चाहिए? वैकल्पिक पेड सेवाएँ अलग हैं:', paidl: 'Hire me', dismiss: 'हटाएँ',
      starters: ['मेरी वेबसाइट की स्पीड कैसे बढ़ाऊँ?', 'Core Web Vitals क्या हैं?', 'छोटे बिज़नेस की साइट के लिए बेसिक SEO चेकलिस्ट', 'कौन से सिक्योरिटी हेडर लगाने चाहिए?'],
      ckIntro: 'AIUseFlow द्वारा लिखी स्थिर चेकलिस्ट। इसमें AI नहीं है, कुछ भी स्कैन नहीं होता।',
      sUrl: 'वेबसाइट का पता', sStrat: 'डिवाइस', sMob: 'मोबाइल', sDesk: 'डेस्कटॉप', sRun: 'स्कैन करें', sRunning: 'PageSpeed Insights से स्कैन हो रहा है… इसमें एक मिनट तक लग सकता है।',
      sSrc: 'नतीजे Google PageSpeed Insights API से (लैब टेस्ट {t})।', sFull: 'पूरी रिपोर्ट खोलें', sNo: 'उपलब्ध नहीं'
    },
    hinglish: {
      open: 'Free AI audit assistant se poochhein', title: 'AI Website Audit assistant', badge: 'Free · ₹0 · card ki zarurat nahi', close: 'Assistant band karein',
      lang: 'Reply ki bhasha', chat: 'Chat', ck: 'Quick checklists', scan: 'Live scan', ph: 'SEO, speed, mobile ya security ke baare mein poochhein…', send: 'Bhejein',
      left: 'Aaj {m} mein se {n} free sawaal baaki', hello: 'Namaste! SEO basics, page speed, mobile ya security headers ke baare mein poochhiye. Main general guidance deta hoon. Main aapki site ko open ya scan nahi karta.',
      warn: 'Password, OTP ya card details share na karein.', thinking: 'Soch raha hai…', you: 'Aap', ai: 'Assistant',
      notcfg: 'AI abhi configure nahi hua hai, isliye koi jawab generate nahi hota. Neeche ki Quick checklists bina AI ke kaam karti hain.', paused: 'Free assistant abhi paused hai. Quick checklists phir bhi kaam karti hain.',
      quota: 'Aaj ke {m} free sawaal poore ho gaye. Ye raat 12 baje (IST) reset honge. Aapse koi charge nahi liya gaya, aur is assistant ke liye kabhi nahi liya jayega.',
      capacity: 'Aaj ki free AI capacity poori ho gayi. Kal phir try karein (raat 12 baje IST reset). Quick checklists abhi bhi kaam karti hain.', reload: 'Page reload karke phir try karein.',
      cooldown: 'Agla sawaal bhejne se pehle kuch second rukiye.', busy: 'Free assistant abhi busy hai ya aaj ki total limit poori ho gayi. Baad mein try karein.',
      neterr: 'Assistant se connect nahi ho paya. Internet check karke phir try karein. Aapka sawaal count nahi hua.', proverr: 'AI service mein problem aayi. Aapka sawaal count nahi hua. Phir try karein.',
      empty: 'Please apna sawaal likhiye.', toolong: 'Sawaal 800 characters se chhota rakhiye.', toofast: 'Ek pal rukiye, phir bhejiye.', generic: 'Kuch gadbad hui. Phir try karein.',
      note: 'AI ka general guidance. Isne aapki site ko open ya scan nahi kiya.', paid: 'Hands-on madad chahiye? Optional paid services alag hain:', paidl: 'Hire me', dismiss: 'Hatayein',
      starters: ['Meri website ki speed kaise badhaun?', 'Core Web Vitals kya hote hain?', 'Chhote business site ke liye basic SEO checklist', 'Kaun se security headers lagane chahiye?'],
      ckIntro: 'AIUseFlow ki likhi static checklists. Isme AI nahi hai, kuch bhi scan nahi hota.',
      sUrl: 'Website address', sStrat: 'Device', sMob: 'Mobile', sDesk: 'Desktop', sRun: 'Scan karein', sRunning: 'PageSpeed Insights se scan ho raha hai… ek minute tak lag sakta hai.',
      sSrc: 'Results Google PageSpeed Insights API se (lab test {t}).', sFull: 'Poori report kholein', sNo: 'n/a'
    }
  };
  // Static, factual checklists (no AI). Thresholds are Google's published "good" Core Web Vitals values.
  var CK = {
    en: [
      ['SEO basics', ['A unique, descriptive <title> and meta description on every page', 'One clear H1 per page that matches the page topic', 'Readable URLs and internal links between related pages', 'An XML sitemap submitted in Google Search Console', 'robots.txt does not block pages you want in search; no stray noindex', 'Canonical tags on duplicate or near-duplicate pages', 'Descriptive alt text on meaningful images', 'Structured data (schema.org) only where it truly matches the content']],
      ['Speed', ['Core Web Vitals "good": LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1', 'Compress images; serve WebP/AVIF at the size they are shown', 'Set width and height on images and embeds to avoid layout shift', 'Lazy-load below-the-fold images, but not the main (LCP) image', 'Defer or remove unused JavaScript and heavy third-party scripts', 'Enable gzip/Brotli compression and browser caching', 'Check real pages in PageSpeed Insights and fix the top opportunities first']],
      ['Mobile', ['<meta name="viewport" content="width=device-width, initial-scale=1">', 'No horizontal scrolling at 360–400 px wide', 'Tap targets about 48 px with space between them', 'Body text easy to read; form inputs at 16 px avoid iOS zoom', 'Correct input types (tel, email) for mobile keyboards', 'No pop-ups that cover the main content on load', 'Test on a real phone, not only a resized desktop window']],
      ['Security headers', ['HTTPS everywhere, with HTTP redirecting to HTTPS', 'Strict-Transport-Security (HSTS) once HTTPS works on all subdomains you use', 'Content-Security-Policy (start in report-only mode)', 'X-Content-Type-Options: nosniff', 'Referrer-Policy: strict-origin-when-cross-origin', 'frame-ancestors in CSP (or X-Frame-Options) to stop clickjacking', 'Cookies with Secure, HttpOnly and SameSite', 'Keep CMS, plugins and themes updated; use 2FA and backups']]
    ],
    hi: [
      ['SEO की बुनियादी बातें', ['हर पेज का अलग, साफ़ <title> और meta description', 'हर पेज पर एक साफ़ H1 जो विषय से मेल खाए', 'पढ़ने लायक URL और संबंधित पेजों के बीच internal links', 'Google Search Console में XML sitemap जमा करें', 'robots.txt ज़रूरी पेज ब्लॉक न करे; गलती से noindex न हो', 'डुप्लिकेट पेजों पर canonical tag', 'ज़रूरी तस्वीरों पर साफ़ alt text', 'Structured data (schema.org) तभी जब वह सच में कंटेंट से मेल खाए']],
      ['स्पीड', ['Core Web Vitals "good": LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1', 'तस्वीरें compress करें; WebP/AVIF सही साइज़ में दें', 'तस्वीरों और embeds पर width और height दें ताकि लेआउट न खिसके', 'नीचे की तस्वीरें lazy-load करें, पर मुख्य (LCP) तस्वीर नहीं', 'बेकार JavaScript और भारी third-party scripts हटाएँ या defer करें', 'gzip/Brotli compression और browser caching चालू करें', 'PageSpeed Insights में असली पेज जाँचें और सबसे बड़े सुधार पहले करें']],
      ['मोबाइल', ['<meta name="viewport" content="width=device-width, initial-scale=1">', '360–400 px चौड़ाई पर कोई horizontal scroll नहीं', 'बटन/लिंक लगभग 48 px के और बीच में जगह', 'पढ़ने लायक टेक्स्ट; 16 px के इनपुट iOS zoom से बचाते हैं', 'मोबाइल कीबोर्ड के लिए सही input type (tel, email)', 'लोड होते ही मुख्य कंटेंट को ढकने वाले pop-up नहीं', 'असली फ़ोन पर टेस्ट करें, सिर्फ़ छोटी की गई डेस्कटॉप विंडो पर नहीं']],
      ['सिक्योरिटी हेडर', ['हर जगह HTTPS, और HTTP से HTTPS पर redirect', 'सभी subdomains पर HTTPS चलने के बाद Strict-Transport-Security (HSTS)', 'Content-Security-Policy (पहले report-only मोड में)', 'X-Content-Type-Options: nosniff', 'Referrer-Policy: strict-origin-when-cross-origin', 'Clickjacking रोकने के लिए CSP में frame-ancestors (या X-Frame-Options)', 'Cookies पर Secure, HttpOnly और SameSite', 'CMS, plugins और themes अपडेट रखें; 2FA और backups रखें']]
    ],
    hinglish: [
      ['SEO basics', ['Har page ka alag, saaf <title> aur meta description', 'Har page par ek clear H1 jo topic se match kare', 'Readable URLs aur related pages ke beech internal links', 'Google Search Console mein XML sitemap submit karein', 'robots.txt zaroori pages block na kare; galti se noindex na ho', 'Duplicate pages par canonical tag', 'Important images par saaf alt text', 'Structured data (schema.org) tabhi jab woh content se sach mein match kare']],
      ['Speed', ['Core Web Vitals "good": LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1', 'Images compress karein; WebP/AVIF sahi size mein dein', 'Images aur embeds par width aur height dein taaki layout shift na ho', 'Neeche wali images lazy-load karein, par main (LCP) image nahi', 'Unused JavaScript aur heavy third-party scripts hatayein ya defer karein', 'gzip/Brotli compression aur browser caching on karein', 'PageSpeed Insights mein real pages check karein, bade fixes pehle']],
      ['Mobile', ['<meta name="viewport" content="width=device-width, initial-scale=1">', '360–400 px width par koi horizontal scroll nahi', 'Buttons/links lagbhag 48 px ke, beech mein space', 'Padhne layak text; 16 px inputs iOS zoom se bachate hain', 'Mobile keyboard ke liye sahi input type (tel, email)', 'Load hote hi main content dhakne wale pop-ups nahi', 'Real phone par test karein, sirf chhoti desktop window par nahi']],
      ['Security headers', ['Har jagah HTTPS, aur HTTP se HTTPS redirect', 'Sab subdomains par HTTPS chalne ke baad Strict-Transport-Security (HSTS)', 'Content-Security-Policy (pehle report-only mode mein)', 'X-Content-Type-Options: nosniff', 'Referrer-Policy: strict-origin-when-cross-origin', 'Clickjacking rokne ke liye CSP mein frame-ancestors (ya X-Frame-Options)', 'Cookies par Secure, HttpOnly aur SameSite', 'CMS, plugins aur themes update rakhein; 2FA aur backups rakhein']]
    ]
  };
  var CK_SRC = 'Sources: web.dev/articles/vitals · developers.google.com/search/docs · developer.mozilla.org (HTTP headers)';

  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function ss(k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } }
  function el(tag, attrs, kids) {
    var n = document.createElement(tag); attrs = attrs || {};
    for (var k in attrs) { if (k === 'text') n.textContent = attrs[k]; else if (k === 'cls') n.className = attrs[k]; else n.setAttribute(k, attrs[k]); }
    (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return n;
  }
  function fmt(s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ''; }); }

  var pref = ls(LS); if (['auto', 'en', 'hi', 'hinglish'].indexOf(pref) < 0) pref = 'auto';
  function uiLang() { if (pref !== 'auto') return pref; var n = (navigator.language || 'en').toLowerCase(); return n.indexOf('hi') === 0 ? 'hi' : 'en'; }
  var st = { configured: null, enabled: true, limit: 10, remaining: null, scan: false, busy: false, openedAt: 0, tab: 'chat', paidDismissed: false };
  var log = []; try { log = JSON.parse(ss(SS) || '[]'); if (!Array.isArray(log)) log = []; } catch (e) { log = []; }
  log = log.filter(function (m) { return m && (m.r === 'u' || m.r === 'a') && typeof m.t === 'string'; }).slice(-20);

  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 11h7M8.5 14.5h4.5"/></svg>';
  var btn = el('button', { type: 'button', cls: 'aac-btn', id: 'aac-btn', 'aria-haspopup': 'dialog', 'aria-expanded': 'false', 'aria-controls': 'aac-panel' });
  btn.innerHTML = ICON; var btnTxt = el('span'); btn.appendChild(btnTxt);
  var panel = el('div', { cls: 'aac', id: 'aac-panel', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'aac-title', hidden: '' });
  var h2 = el('h2', { id: 'aac-title' }), badge = el('span', { cls: 'aac-badge' });
  var xb = el('button', { type: 'button', cls: 'aac-x', text: '×' });
  var hd = el('div', { cls: 'aac-hd' }, [el('div', {}, [h2, badge]), xb]);
  var seg = el('div', { cls: 'aac-seg', role: 'group' });
  [['auto', 'Auto'], ['en', 'EN'], ['hi', 'हिं'], ['hinglish', 'Hinglish']].forEach(function (o) {
    var b = el('button', { type: 'button', 'data-l': o[0], lang: o[0] === 'hi' ? 'hi' : 'en', text: o[1] });
    if (o[0] === 'hi') b.setAttribute('aria-label', 'हिंदी');
    b.addEventListener('click', function () { pref = o[0]; ls(LS, pref); render(); }); seg.appendChild(b);
  });
  var tabs = el('div', { cls: 'aac-tabs', role: 'tablist' });
  var tabBtns = {};
  ['chat', 'ck', 'scan'].forEach(function (k) {
    var b = el('button', { type: 'button', role: 'tab', id: 'aac-t-' + k, 'aria-controls': 'aac-p-' + k, 'data-t': k });
    b.addEventListener('click', function () { st.tab = k; render(); }); tabBtns[k] = b; tabs.appendChild(b);
  });
  tabs.addEventListener('keydown', function (e) {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    var ks = ['chat', 'ck', 'scan'].filter(function (k) { return !tabBtns[k].hidden; }), i = ks.indexOf(st.tab);
    st.tab = ks[(i + (e.key === 'ArrowRight' ? 1 : ks.length - 1)) % ks.length]; render(); tabBtns[st.tab].focus(); e.preventDefault();
  });
  var bar = el('div', { cls: 'aac-bar' }, [seg, tabs]);
  // chat tab
  var logEl = el('div', { cls: 'aac-log', role: 'log', 'aria-live': 'polite', 'aria-relevant': 'additions' });
  var startEl = el('div', { cls: 'aac-st' });
  var pChat = el('div', { cls: 'aac-body', id: 'aac-p-chat', role: 'tabpanel', 'aria-labelledby': 'aac-t-chat', tabindex: '0' }, [logEl, startEl]);
  var ta = el('textarea', { id: 'aac-q', rows: '1', maxlength: String(MAX), autocomplete: 'off' });
  var taLbl = el('label', { for: 'aac-q', cls: 'aac-sr' });
  var hp = el('input', { type: 'text', name: 'website_url_confirm', tabindex: '-1', autocomplete: 'off', 'aria-hidden': 'true', cls: 'aac-hp' });
  var sendB = el('button', { type: 'submit', cls: 'aac-send' });
  var form = el('form', { cls: 'aac-form', novalidate: '' }, [taLbl, ta, hp, sendB]);
  var quotaEl = el('span', { 'aria-live': 'polite' }), cntEl = el('span', { 'aria-hidden': 'true' });
  var ft = el('div', { cls: 'aac-ft' }, [form, el('div', { cls: 'aac-meta' }, [quotaEl, cntEl])]);
  // checklist tab
  var pCk = el('div', { cls: 'aac-body aac-ck', id: 'aac-p-ck', role: 'tabpanel', 'aria-labelledby': 'aac-t-ck', tabindex: '0', hidden: '' });
  // scan tab (only when server reports it enabled)
  var sIn = el('input', { id: 'aac-su', type: 'url', inputmode: 'url', autocomplete: 'url', placeholder: 'https://example.com', maxlength: '2048' });
  var sSel = el('select', { id: 'aac-ss' }), sGo = el('button', { type: 'submit', cls: 'aac-send' }), sOut = el('div', { 'aria-live': 'polite' });
  var sL1 = el('label', { for: 'aac-su' }), sL2 = el('label', { for: 'aac-ss' });
  var sForm = el('form', { novalidate: '' }, [sL1, sIn, sL2, sSel, sGo]);
  var pScan = el('div', { cls: 'aac-body aac-scan', id: 'aac-p-scan', role: 'tabpanel', 'aria-labelledby': 'aac-t-scan', tabindex: '0', hidden: '' }, [sForm, sOut]);
  panel.appendChild(hd); panel.appendChild(bar); panel.appendChild(pChat); panel.appendChild(pCk); panel.appendChild(pScan); panel.appendChild(ft);

  var sys = null, paidBox = null;
  function L() { return T[uiLang()]; }
  function render() {
    var t = L(), lg = uiLang();
    panel.setAttribute('lang', lg === 'hi' ? 'hi' : 'en');
    btnTxt.textContent = t.chat === 'चैट' ? 'AI सहायक' : 'AI help'; btn.setAttribute('aria-label', t.open);
    h2.textContent = t.title; badge.textContent = t.badge; xb.setAttribute('aria-label', t.close); seg.setAttribute('aria-label', t.lang);
    Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-l') === pref ? 'true' : 'false'); });
    tabBtns.chat.textContent = t.chat; tabBtns.ck.textContent = t.ck; tabBtns.scan.textContent = t.scan; tabBtns.scan.hidden = !st.scan;
    if (st.tab === 'scan' && !st.scan) st.tab = 'chat';
    ['chat', 'ck', 'scan'].forEach(function (k) { var on = st.tab === k; tabBtns[k].setAttribute('aria-selected', on ? 'true' : 'false'); tabBtns[k].tabIndex = on ? 0 : -1; });
    pChat.hidden = st.tab !== 'chat'; ft.hidden = st.tab !== 'chat'; pCk.hidden = st.tab !== 'ck'; pScan.hidden = st.tab !== 'scan';
    ta.placeholder = t.ph; taLbl.textContent = t.ph; sendB.textContent = t.send;
    renderLog(); renderStarters(); renderQuota(); renderCk(); renderScanForm();
  }
  function canAsk() { return st.configured === true && st.enabled && !st.busy && st.remaining !== 0; }
  function renderQuota() {
    var t = L(); quotaEl.textContent = st.configured && st.remaining != null ? fmt(t.left, { n: st.remaining, m: st.limit }) : t.badge;
    cntEl.textContent = ta.value.length + '/' + MAX;
    ta.disabled = !canAsk() && !st.busy; sendB.disabled = !canAsk();
  }
  function addMsg(r, text, extra) { log.push({ r: r, t: text }); log = log.slice(-20); ss(SS, JSON.stringify(log)); var n = msgNode(r, text, extra); logEl.appendChild(n); scrollEnd(); return n; }
  // Model replies are shown as plain text (textContent only). Strip leftover Markdown: **bold**, headings, code fences,
  // inline code, links, tables (rows -> "a - b - c", separator rows dropped) and "* " / "• " bullets -> "- ".
  function plain(x) {
    return String(x).replace(/\r/g, '').split('\n').map(function (l) {
      if (/^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$/.test(l) || /^\s*```/.test(l)) return null;
      if (/^\s*\|.*\|\s*$/.test(l)) l = l.trim().replace(/^\||\|$/g, '').split('|').map(function (c) { return c.trim(); }).filter(Boolean).join(' - ');
      return l.replace(/^\s{0,3}#{1,6}\s+/, '').replace(/^(\s*)[*•]\s+/, '$1- ').replace(/\*\*([^*]+)\*\*/g, '$1').replace(/__([^_]+)__/g, '$1')
        .replace(/(^|[\s(])\*([^*\s][^*]*)\*(?=[\s).,!?:;]|$)/g, '$1$2').replace(/`([^`]+)`/g, '$1').replace(/\[([^\]]+)\]\((https?:[^)\s]+)\)/g, '$1 ($2)').replace(/\s+$/, '');
    }).filter(function (l) { return l !== null; }).join('\n').replace(/\n{3,}/g, '\n\n').trim();
  }
  function msgNode(r, text, small) {
    if (r === 'a') text = plain(text);
    var t = L(), n = el('div', { cls: 'aac-m ' + r });
    n.appendChild(el('span', { cls: 'aac-sr', text: (r === 'u' ? t.you : t.ai) + ': ' })); n.appendChild(document.createTextNode(text));
    if (small) n.appendChild(el('small', { text: small }));
    return n;
  }
  function renderLog() {
    var t = L(); logEl.textContent = '';
    var intro = st.configured === false ? t.notcfg : (!st.enabled ? t.paused : t.hello);
    logEl.appendChild(el('div', { cls: 'aac-m ' + (st.configured === false || !st.enabled ? 's' : 'a'), 'data-sys': '1' }, [intro, el('small', { text: t.warn })]));
    log.forEach(function (m) { logEl.appendChild(msgNode(m.r, m.t, m.r === 'a' ? t.note : '')); });
    if (sys) logEl.appendChild(sys);
    if (st.remaining === 0 && st.configured) showLimit(true);
  }
  function renderStarters() {
    var t = L(); startEl.textContent = '';
    if (log.length) return;
    t.starters.forEach(function (q) { var b = el('button', { type: 'button', text: q }); b.disabled = !canAsk(); b.addEventListener('click', function () { ta.value = q; ask(); }); startEl.appendChild(b); });
  }
  function renderCk() {
    var lg = uiLang(); pCk.textContent = ''; pCk.appendChild(el('p', { text: L().ckIntro, style: 'margin:0 0 10px;color:var(--tx2)' }));
    CK[lg].forEach(function (s, i) { pCk.appendChild(el('details', i === 0 ? { open: '' } : {}, [el('summary', { text: s[0] }), el('ul', {}, s[1].map(function (x) { return el('li', { text: x }); }))])); });
    pCk.appendChild(el('p', { text: CK_SRC }));
  }
  function renderScanForm() {
    var t = L(); sL1.firstChild ? sL1.firstChild.textContent = t.sUrl : sL1.appendChild(document.createTextNode(t.sUrl));
    sL2.textContent = t.sStrat; sSel.textContent = ''; sSel.appendChild(el('option', { value: 'mobile', text: t.sMob })); sSel.appendChild(el('option', { value: 'desktop', text: t.sDesk }));
    sGo.textContent = t.sRun;
  }
  function scrollEnd() { pChat.scrollTop = pChat.scrollHeight; }
  function setSys(text, cls) { if (sys && sys.parentNode) sys.parentNode.removeChild(sys); sys = text ? el('div', { cls: 'aac-m ' + (cls || 'e'), role: cls === 's' ? null : 'alert' }, [text]) : null; if (!sys) return; if (cls === 's') sys.removeAttribute('role'); logEl.appendChild(sys); scrollEnd(); }
  function showLimit(silent) {
    var t = L(); setSys(fmt(t.quota, { m: st.limit }), 's');
    if (st.paidDismissed || !st.paidUrl) return;
    var a = el('a', { href: st.paidUrl, text: t.paidl }), d = el('button', { type: 'button', cls: 'aac-x', style: 'width:32px;height:32px;font-size:18px;margin-left:6px', 'aria-label': t.dismiss, text: '×' });
    paidBox = el('div', { cls: 'aac-m s' }, [t.paid + ' ', a, d]);
    d.addEventListener('click', function () { st.paidDismissed = true; paidBox.remove(); ta.focus(); });
    logEl.appendChild(paidBox); if (!silent) scrollEnd();
  }

  function api(url, opt) {
    opt = opt || {}; opt.credentials = 'same-origin'; opt.cache = 'no-store';
    return fetch(url, opt).then(function (r) { return r.json().catch(function () { return { ok: false, error: 'bad_json' }; }).then(function (j) { j.__s = r.status; return j; }); });
  }
  function loadStatus() {
    return api(API).then(function (j) {
      if (j && j.ok) { st.configured = !!j.configured; st.enabled = !!j.enabled; st.limit = j.limit || 10; st.remaining = j.remaining; st.paidUrl = typeof j.paid_services_url === 'string' && /^\/[a-z0-9-]*$/.test(j.paid_services_url) ? j.paid_services_url : ''; }
      else st.configured = false;
    }, function () { st.configured = null; setSys(L().neterr); }).then(function () {
      return api(SCAN).then(function (j) { st.scan = !!(j && j.ok && j.enabled); }, function () { st.scan = false; });
    }).then(render);
  }
  function errText(j) {
    var t = L(), e = j && j.error;
    if (e === 'not_configured') { st.configured = false; return t.notcfg; }
    if (e === 'paused') { st.enabled = false; return t.paused; }
    if (e === 'quota') { st.remaining = 0; return null; }
    return ({ capacity: t.capacity, session: t.reload, cooldown: t.cooldown, busy: t.busy, timeout: t.proverr, provider_error: t.proverr, empty_reply: t.proverr, empty: t.empty, too_long: t.toolong, too_fast: t.toofast })[e] || t.generic;
  }
  function ask() {
    var t = L(), q = ta.value.trim();
    if (!q) { setSys(t.empty); return; } if (q.length > MAX) { setSys(t.toolong); return; } if (!canAsk()) return;
    var hist = log.filter(function (m) { return m.r === 'u'; }).slice(-2).map(function (m) { return m.t; });
    setSys(null); addMsg('u', q); ta.value = ''; startEl.textContent = '';
    st.busy = true; renderQuota();
    var wait = el('div', { cls: 'aac-m a', 'aria-label': t.thinking }, [el('span', { cls: 'aac-dots', 'aria-hidden': 'true' }, [el('i'), el('i'), el('i')]), el('span', { cls: 'aac-sr', text: t.thinking })]);
    logEl.appendChild(wait); scrollEnd();
    api(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message: q, history: hist, lang: pref, hp: hp.value, t: Math.max(0, Date.now() - st.openedAt) }) })
      .then(function (j) {
        wait.remove(); st.busy = false;
        if (j && j.ok && typeof j.reply === 'string') { st.remaining = j.remaining; addMsg('a', j.reply, L().note); if (st.remaining === 0) showLimit(); }
        else { var m = errText(j); if (m === null) showLimit(); else if (j.error === 'not_configured' || j.error === 'paused') render(); else setSys(m); }
        renderQuota(); renderStarters(); if (canAsk()) ta.focus();
      }, function () { wait.remove(); st.busy = false; setSys(L().neterr); renderQuota(); });
  }
  form.addEventListener('submit', function (e) { e.preventDefault(); ask(); });
  ta.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); ask(); } });
  ta.addEventListener('input', function () { ta.style.height = 'auto'; ta.style.height = Math.min(120, ta.scrollHeight) + 'px'; renderQuota(); });
  sForm.addEventListener('submit', function (e) {
    e.preventDefault(); var t = L(); sOut.textContent = t.sRunning; sGo.disabled = true;
    api(SCAN, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ url: sIn.value.trim(), strategy: sSel.value, hp: hp.value, t: Math.max(0, Date.now() - st.openedAt) }) }).then(function (j) {
      sGo.disabled = false; sOut.textContent = '';
      if (!j || !j.ok) { sOut.appendChild(el('div', { cls: 'aac-m e', role: 'alert', text: (j && j.message) || t.generic })); return; }
      var na = t.sNo, rows = [['Performance', j.scores.performance], ['Accessibility', j.scores.accessibility], ['Best practices', j.scores.best_practices], ['SEO', j.scores.seo], ['LCP', j.lab.lcp], ['CLS', j.lab.cls], ['TBT', j.lab.tbt], ['FCP', j.lab.fcp], ['Speed Index', j.lab.si]];
      sOut.appendChild(el('table', {}, rows.map(function (r) { return el('tr', {}, [el('td', { text: r[0] }), el('td', { text: r[1] == null ? na : String(r[1]) + (typeof r[1] === 'number' ? '/100' : '') })]); })));
      sOut.appendChild(el('p', { style: 'font-size:12.5px;color:var(--tx3)', text: fmt(t.sSrc, { t: j.fetch_time || '' }) + ' ' + j.final_url }));
      if (/^https:\/\/pagespeed\.web\.dev\//.test(j.report_url)) sOut.appendChild(el('a', { href: j.report_url, target: '_blank', rel: 'noopener noreferrer', text: t.sFull }));
    }, function () { sGo.disabled = false; sOut.textContent = t.neterr; });
  });

  // open/close, focus trap, Escape
  var lastFocus = null;
  function focusables() { return Array.prototype.filter.call(panel.querySelectorAll('button,a[href],textarea,input:not([tabindex="-1"]),select,[tabindex="0"]'), function (n) { return !n.disabled && n.offsetParent !== null; }); }
  function open() {
    lastFocus = document.activeElement; panel.hidden = false; btn.setAttribute('aria-expanded', 'true'); btn.hidden = true; st.openedAt = Date.now();
    render(); if (st.configured === null) loadStatus().then(function () { if (canAsk()) ta.focus(); });
    setTimeout(function () { (canAsk() ? ta : xb).focus(); }, 30); place();
  }
  function close() { panel.hidden = true; btn.hidden = false; btn.setAttribute('aria-expanded', 'false'); (lastFocus && document.contains(lastFocus) && lastFocus !== document.body ? btn : btn).focus(); place(); }
  btn.addEventListener('click', open); xb.addEventListener('click', close);
  panel.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    if (e.key !== 'Tab') return;
    var f = focusables(); if (!f.length) return; var a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  });

  // keep clear of other fixed bottom UI (consent banner, newsletter pop, sticky CTA); hide launcher over the enquiry form on mobile
  var formVisible = false;
  function vis(n) { if (!n || n.hidden) return null; var s = getComputedStyle(n); if (s.display === 'none' || s.visibility === 'hidden' || s.position !== 'fixed') return null; var r = n.getBoundingClientRect(); return r.height > 0 && r.bottom > window.innerHeight - 4 - 200 && r.top < window.innerHeight ? r : null; }
  function place() {
    var b = 16, vw = window.innerWidth;
    ['#aiuf-cc', '.aiuf-cc', '.sticky-cta', '.nl-pop'].forEach(function (s) {
      var n = document.querySelector(s), r = vis(n); if (!r) return;
      if (s === '.nl-pop' && r.left < vw - 420 && vw > 640) return;
      b = Math.max(b, window.innerHeight - r.top + 12);
    });
    document.documentElement.style.setProperty('--aac-b', b + 'px');
    btn.classList.toggle('aac-hide', vw < 640 && formVisible);
  }
  var f = document.getElementById('svc-form');
  if (f && 'IntersectionObserver' in window) new IntersectionObserver(function (es) { formVisible = es[0].isIntersecting; place(); }, { rootMargin: '0px 0px 80px 0px' }).observe(f);
  window.addEventListener('resize', place, { passive: true }); window.addEventListener('scroll', place, { passive: true });
  setInterval(function () { if (!document.hidden) place(); }, 1500);

  function mount() { document.body.appendChild(btn); document.body.appendChild(panel); render(); place(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount); else mount();
})();
