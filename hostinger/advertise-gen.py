import re,sys
TOOLS,POSTS=744,85
CSS=r"""<style>
.adv{max-width:1100px;margin:0 auto;padding:0 18px 20px}
.adv section{margin-top:56px;scroll-margin-top:84px}
.adv h2{font-size:clamp(1.35rem,4.5vw,1.8rem);margin:0 0 8px}
.adv .lead{color:var(--tx2);max-width:68ch;margin:0 0 20px}
.adv .hero{padding:34px 0 8px}
.adv .hero h1{font-size:clamp(1.8rem,7vw,3rem);line-height:1.12;margin:10px 0 12px}
.adv .hero h1 span{color:var(--ac)}
.adv .kick{display:inline-block;font-size:.8rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--ac)}
.adv .abtns{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0}
.adv .abtn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 18px;border-radius:10px;font-weight:700;text-decoration:none;border:2px solid var(--ac);color:var(--tx);background:transparent;cursor:pointer;font:inherit;font-weight:700}
.adv .abtn.pri{background:var(--ac);color:#fff}
.adv .abtn:hover{filter:brightness(1.08)}
.adv a:focus-visible,.adv button:focus-visible,.adv input:focus-visible,.adv select:focus-visible,.adv textarea:focus-visible,.adv summary:focus-visible{outline:3px solid var(--ac);outline-offset:2px;box-shadow:var(--ring)}
.adv .promise{display:flex;gap:10px;align-items:flex-start;padding:12px 14px;border:1px solid var(--bd);border-left:4px solid var(--ac2);border-radius:10px;background:var(--card);max-width:720px}
.adv .subnav{flex-wrap:nowrap!important;position:sticky;top:64px;z-index:5;margin:28px -18px 0;padding:8px 18px;background:var(--hdr,var(--bg));backdrop-filter:blur(8px);border-bottom:1px solid var(--bd);display:flex;gap:6px;overflow-x:auto;scrollbar-width:thin}
.adv .subnav a{white-space:nowrap;padding:6px 12px;border-radius:999px;font-size:.9rem;text-decoration:none;color:var(--tx2);border:1px solid transparent}
.adv .subnav a:hover{color:var(--tx);border-color:var(--bd2)}
@media (max-width:860px){.adv .subnav{position:static}}
.adv .grid{display:grid;gap:14px;grid-template-columns:1fr}
@media (min-width:640px){.adv .g2{grid-template-columns:repeat(2,1fr)}}
@media (min-width:900px){.adv .g3{grid-template-columns:repeat(3,1fr)}.adv .g4{grid-template-columns:repeat(4,1fr)}}
@media (min-width:640px) and (max-width:899px){.adv .g4,.adv .g3{grid-template-columns:repeat(2,1fr)}}
.adv .box{background:var(--card);border:1px solid var(--bd);border-radius:14px;padding:18px;box-shadow:var(--sh)}
.adv .box h3{margin:6px 0 8px;font-size:1.1rem}
.adv .box p{margin:0 0 8px;color:var(--tx2)}
.adv .ic{font-size:1.4rem}
.adv .stats{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
.adv .stat b{display:block;font-size:1.9rem;color:var(--tx)}
.adv .stat span{color:var(--tx2);font-size:.92rem}
.adv .pk{display:flex;flex-direction:column;position:relative;transition:transform .2s,border-color .2s,box-shadow .2s}
.adv .pk ul{list-style:none;padding:0;margin:10px 0 16px;flex:1}
.adv .pk li{padding:5px 0 5px 24px;position:relative;color:var(--tx2)}
.adv .pk li::before{content:"✓";position:absolute;left:0;color:var(--ac2);font-weight:700}
.adv .price{font-size:1.25rem;font-weight:800;color:var(--tx);margin:4px 0}
.adv .tag{display:inline-block;align-self:flex-start;font-size:.75rem;font-weight:700;padding:2px 9px;border-radius:999px;border:1px solid var(--bd2);color:var(--tx2)}
.adv .tag.sp{border-color:var(--ac);color:var(--ac)}
.adv .pk.rec{border-color:var(--ac);box-shadow:0 0 0 2px var(--ac),var(--sh2);transform:translateY(-3px)}
.adv .pk .recb{display:none;position:absolute;top:-11px;right:14px;background:var(--ac);color:#fff;font-size:.75rem;font-weight:700;padding:2px 10px;border-radius:999px}
.adv .pk.rec .recb{display:block}
.adv .plans{align-items:stretch}
.adv .pk .once{font-size:.8rem;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--tx3);margin:0 0 6px}
.adv .pk .tl{font-weight:700;color:var(--tx);margin:0 0 4px}
.adv .pk .bf{font-size:.92rem;border-top:1px solid var(--bd);padding-top:10px;margin:0 0 14px}
.adv .pk .abtn{width:100%;box-sizing:border-box}
.adv .pk.best{border-color:var(--ac);border-width:2px}
.adv .pk .ribbon{position:absolute;top:-12px;left:50%;transform:translateX(-50%);background:var(--ac);color:#fff;font-size:.72rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:3px 12px;border-radius:999px;white-space:nowrap}
.adv .pk.best .recb{right:auto;left:14px;top:14px;display:none}
.adv .pk.best.rec .recb{display:none}
@media (max-width:899px){.adv .plans .pk.best{margin-top:10px}}
.adv .seo{display:grid;gap:18px;grid-template-columns:1fr}
@media (min-width:900px){.adv .seo{grid-template-columns:2fr 1fr;align-items:start}}
.adv .seo .fc{display:grid;gap:12px;grid-template-columns:1fr}
@media (min-width:640px){.adv .seo .fc{grid-template-columns:1fr 1fr}}
.adv .seo .pk.best{margin-top:12px}
.adv .one .req{font-weight:700;text-decoration:none;color:var(--ac)}
.adv .one .box{display:flex;flex-direction:column}.adv .one .box .sp2{flex:1}
.adv ul.goals{list-style:none;padding:0;margin:0 0 16px;display:grid;gap:8px}
.adv ul.goals a{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;padding:12px 14px;border:1px solid var(--bd);border-radius:12px;background:var(--card);text-decoration:none;color:var(--tx)}
.adv ul.goals a:hover{border-color:var(--ac)}
.adv ul.goals span{color:var(--tx2)}
.adv .advisor{margin-top:16px}.adv .advout{margin-top:12px}.adv .advsum{margin-top:14px;border-color:var(--ac2)}
.adv [aria-invalid=true]{border-color:#dc2626;outline:1px solid #dc2626}.adv ul.goals b{color:var(--ac)}
.adv .tw{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--bd);border-radius:12px;background:var(--card)}
.adv table{width:100%;min-width:560px;border-collapse:collapse;font-size:.95rem}
.adv th,.adv td{padding:11px 12px;border-bottom:1px solid var(--bd);text-align:center;vertical-align:middle}
.adv th:first-child,.adv td:first-child{text-align:left;position:sticky;left:0;background:var(--card)}
.adv thead th{font-size:.9rem;background:var(--card2)}
.adv thead th:first-child{background:var(--card2)}
.adv tbody th{font-weight:600;font-size:.9rem}
.adv .y{color:var(--ac2);font-weight:800}.adv .n{color:var(--tx3)}
.adv .hint{font-size:.85rem;color:var(--tx3);margin:6px 0 0}
.adv .steps{list-style:none;padding:0;margin:0;counter-reset:s;display:grid;gap:14px}
@media (min-width:900px){.adv .steps{grid-template-columns:repeat(4,1fr)}}
.adv .steps li{counter-increment:s;position:relative;padding:18px 16px 16px 60px;border:1px solid var(--bd);border-radius:14px;background:var(--card)}
.adv .steps li::before{content:counter(s);position:absolute;left:16px;top:16px;width:32px;height:32px;border-radius:50%;background:var(--ac);color:#fff;font-weight:800;display:grid;place-items:center}
.adv .steps b{display:block;margin-bottom:4px}
.adv .steps span{color:var(--tx2)}
.adv .pick{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.adv .pick button[aria-pressed=true]{background:var(--ac);color:#fff}
.adv .pickout{min-height:1.5em;font-weight:600}
.adv form.inq{display:grid;gap:14px;grid-template-columns:1fr}
@media (min-width:700px){.adv form.inq{grid-template-columns:1fr 1fr}.adv form.inq .full{grid-column:1/-1}}
.adv label{display:block;font-weight:600;margin-bottom:6px}
.adv input,.adv select,.adv textarea{width:100%;box-sizing:border-box;min-height:44px;padding:10px 12px;border-radius:10px;border:1px solid var(--bd2);background:var(--bg);color:var(--tx);font:inherit}
.adv textarea{min-height:90px}
.adv details{border:1px solid var(--bd);border-radius:12px;background:var(--card);margin:10px 0;padding:0 16px}
.adv summary{cursor:pointer;font-weight:700;padding:14px 0;min-height:24px}
.adv details p{color:var(--tx2);margin:0 0 14px}
.adv .final{text-align:center;padding:34px 18px;border-radius:18px;border:1px solid var(--bd);background:linear-gradient(135deg,color-mix(in srgb,var(--ac) 14%,var(--card)),var(--card))}
.adv .final .btns{justify-content:center}
.adv ul.rules li{margin:8px 0;color:var(--tx2)}
@media (prefers-reduced-motion:reduce){.adv *{transition:none!important;scroll-behavior:auto!important}.adv .pk.rec{transform:none}}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
</style>"""
def main(B):
    mail="contact@aiuseflow.com"
    subj="Advertise%20on%20"+B.replace(" ","%20")
    return f"""<main class="adv">{CSS}
<div class="hero"><span class="kick">Advertise · Sponsored placements</span>
<h1>Reach people while they <span>choose their next AI tool</span></h1>
<p class="lead">{B} is a directory and set of hands-on guides for builders, creators and small teams comparing AI tools. Put your product on the pages where that comparison happens, with a clear <b>Sponsored</b> label.</p>
<div class="btns"><a class="abtn pri" href="#inquiry">Plan a placement</a><a class="abtn" href="#packages">See plans</a></div>
<p class="promise"><span aria-hidden="true">🛡️</span><span><b>Rankings are never sold; sponsored listings are always labeled.</b> Paying buys visibility, never a better score or review.</span></p></div>
<nav class="subnav" aria-label="On this page"><a href="#facts">Facts</a><a href="#where">Where you appear</a><a href="#packages">Plans</a><a href="#compare">Compare</a><a href="#seo">Search &amp; AI</a><a href="#addons">Single placements</a><a href="#how">How it works</a><a href="#fit">Which fits?</a><a href="#inquiry">Inquiry</a><a href="#faq">FAQ</a></nav>

<section id="facts" aria-labelledby="facts-h"><h2 id="facts-h">What we can tell you today</h2>
<p class="lead">Counted from the pages on this site on 31 October 2026. Nothing estimated.</p>
<div class="stats"><div class="box stat"><b>{TOOLS}</b><span>AI tool pages in the directory</span></div><div class="box stat"><b>{POSTS}</b><span>blog guides and news posts</span></div><div class="box stat"><b>On request</b><span>traffic and audience numbers for the pages you care about</span></div></div>
<p class="hint">We share traffic figures privately on request and will not quote numbers we cannot show you.</p></section>

<section id="where" aria-labelledby="where-h"><h2 id="where-h">Where your tool can appear</h2>
<p class="lead">Placements sit on pages people open when they already have a job to do and are shortlisting tools for it.</p>
<div class="grid g3">
<div class="box"><span class="ic" aria-hidden="true">🗂️</span><h3>Category and directory pages</h3><p>Visitors browse a category to build a shortlist. A sponsored slot puts you at the top of the category that matches your product.</p></div>
<div class="box"><span class="ic" aria-hidden="true">⚖️</span><h3>Tool and comparison pages</h3><p>Someone reading about a competitor or a head-to-head is close to a decision. A labeled card can add your tool to the options they consider.</p></div>
<div class="box"><span class="ic" aria-hidden="true">📘</span><h3>Guides and newsletter</h3><p>Our how-to guides cover real tasks. A marked sponsor block in a relevant guide or the weekly email reaches readers already into the topic.</p></div>
</div></section>

<section id="packages" aria-labelledby="packages-h"><h2 id="packages-h">Choose how your tool gets seen</h2>
<p class="lead">Three simple plans. Paid plans are a one-time payment, not a subscription, and every paid placement carries a <b>Sponsored</b> or <b>Featured</b> label. Single placements are available on top.</p>
<p class="hint">All prices are in US dollars (USD).</p>
<div class="grid g3 plans">
<div class="box pk" id="pk-free" data-pk="free"><span class="recb">Recommended for you</span><span class="tag">Free</span><h3>Free listing</h3><p class="price">$0</p><p class="once">Forever</p><p class="tl">A fair spot in the directory</p><ul><li>Editorial review by a person</li><li>Your own tool page plus a category listing</li><li>1 link to your website</li><li>Ranked on the same rules as every tool</li><li>One free listing per product</li></ul><p class="bf"><b>Best for:</b> new tools that can wait for a manual review, which can take a few weeks.</p><a class="abtn" href="/submit.html">Submit for free</a></div>
<div class="box pk" id="pk-starter" data-pk="starter"><span class="recb">Recommended for you</span><span class="tag sp">Featured</span><h3>Starter</h3><p class="price">$30</p><p class="once">One-time</p><p class="tl">Get reviewed sooner and stand out</p><ul><li>Everything in Free listing</li><li>Priority review, ahead of the free queue</li><li>Up to 2 links to your website</li><li>“Featured” label on your listing</li><li>Sponsored slot on category and tool pages while the listing stays approved</li></ul><p class="bf"><b>Best for:</b> a simple, lasting boost when you launch.</p><a class="abtn pri" href="#inquiry" data-choose="Starter (one-time)">Choose Starter</a></div>
<div class="box pk best" id="pk-advanced" data-pk="advanced"><span class="ribbon">Best visibility</span><span class="recb">Recommended for you</span><span class="tag sp">Featured + Sponsored review</span><h3>Advanced</h3><p class="price">$300</p><p class="once">One-time</p><p class="tl">The fullest presence we offer</p><ul><li>Everything in Starter</li><li>A written review article about your tool, clearly labeled Sponsored</li><li>Up to 4 links to your website</li><li>Top priority in Featured sections</li><li>FAQ and structured data on your tool page, written to be easy for search and AI assistants to read</li><li>Tool page added to the sitemap</li><li>Priority support by email</li></ul><p class="bf"><b>Best for:</b> teams that want a detailed write-up and the most visible spot.</p><a class="abtn pri" href="#inquiry" data-choose="Advanced (one-time)">Choose Advanced</a></div>
</div>
<p class="hint">Paid plans buy visibility and speed, never a better rank or review score. We may still decline tools that do not fit the directory.</p></section>

<section id="seo" aria-labelledby="seo-h"><h2 id="seo-h">Built to be found on Google and by AI assistants</h2>
<p class="lead">With Advanced, your sponsored review page is written to be easy for search engines and AI assistants to read.</p>
<div class="seo"><div class="fc">
<div class="box"><span class="tag">SEO</span><h3>Search-ready page</h3><p>Keyword-researched title, meta description and headings, internal links from related pages, and an entry in the sitemap.</p></div>
<div class="box"><span class="tag">AEO</span><h3>Clear answers</h3><p>A question-and-answer structure with FAQ markup, so answer engines can pick out a direct answer.</p></div>
<div class="box"><span class="tag">GEO</span><h3>Readable by AI assistants</h3><p>Factual, sourced and quotable writing, backed by structured data.</p></div>
<div class="box"><span class="tag">Schema</span><h3>Structured data</h3><p>FAQ plus SoftwareApplication and Article JSON-LD on the review page.</p></div>
</div>
<div class="box pk best"><span class="ribbon">Best visibility</span><span class="tag sp">Advanced</span><h3>Advanced</h3><p class="price">$300</p><p class="once">One-time</p><p class="tl">Review article plus the full setup</p><ul><li>Everything in Starter</li><li>Sponsored review article</li><li>SEO, FAQ and structured data</li></ul><a class="abtn pri" href="#inquiry" data-choose="Advanced (one-time)">Choose Advanced</a><p class="hint">Only want the article? The <a href="#addons">Sponsored review</a> is also available on its own.</p></div>
</div>
<p class="hint">We deliver the article and the technical setup. Rankings and AI citations depend on your product and market, so they are never promised.</p></section>

<section id="compare" aria-labelledby="compare-h"><h2 id="compare-h">Compare the plans</h2>
<div class="tw" role="region" aria-label="Plan comparison table" tabindex="0"><table><thead><tr><th scope="col">Included</th><th scope="col">Free listing</th><th scope="col">Starter</th><th scope="col">Advanced</th></tr></thead><tbody>
<tr><th scope="row">Editorial review</th><td>Standard queue</td><td>Priority</td><td>Top priority</td></tr>
<tr><th scope="row">Tool page + category listing</th><td class="y" aria-label="Yes">✓</td><td class="y" aria-label="Yes">✓</td><td class="y" aria-label="Yes">✓</td></tr>
<tr><th scope="row">Links to your website</th><td>1</td><td>Up to 2</td><td>Up to 4</td></tr>
<tr><th scope="row">“Featured” label</th><td class="n" aria-label="No">–</td><td class="y" aria-label="Yes">✓</td><td class="y" aria-label="Yes">✓</td></tr>
<tr><th scope="row">Sponsored slot on category and tool pages</th><td class="n" aria-label="No">–</td><td class="y" aria-label="Yes">✓</td><td>✓ top priority</td></tr>
<tr><th scope="row">Written review article (labeled Sponsored)</th><td class="n" aria-label="No">–</td><td class="n" aria-label="No">–</td><td class="y" aria-label="Yes">✓</td></tr>
<tr><th scope="row">FAQ + structured data</th><td class="n" aria-label="No">–</td><td class="n" aria-label="No">–</td><td class="y" aria-label="Yes">✓</td></tr>
<tr><th scope="row">Sitemap entry</th><td class="n" aria-label="No">–</td><td class="n" aria-label="No">–</td><td class="y" aria-label="Yes">✓</td></tr>
<tr><th scope="row">Priority support</th><td class="n" aria-label="No">–</td><td class="n" aria-label="No">–</td><td class="y" aria-label="Yes">✓</td></tr>
<tr><th scope="row">Same ranking rules as every tool</th><td class="y" aria-label="Yes">✓</td><td class="y" aria-label="Yes">✓</td><td class="y" aria-label="Yes">✓</td></tr>
<tr><th scope="row">Duration</th><td>Ongoing</td><td>While approved</td><td>While approved</td></tr>
<tr><th scope="row">Price</th><td>$0</td><td>$30 one-time</td><td>$300 one-time</td></tr>
</tbody></table></div><p class="hint">On small screens, swipe the table sideways.</p></section>

<section id="addons" aria-labelledby="addons-h"><h2 id="addons-h">Only need one placement?</h2>
<p class="lead">Book these on their own or next to any plan. Every one carries a Sponsored label.</p>
<div class="grid g3 one">
<div class="box"><span class="ic" aria-hidden="true">📌</span><h3>Featured weekly placement</h3><p class="sp2">Pinned at the top of one relevant category for 7 days.</p><p><b>$90 per week</b></p><a class="req" href="#inquiry" data-choose="Featured weekly placement">Request →</a></div>
<div class="box"><span class="ic" aria-hidden="true">⚖️</span><h3>Sponsored alternative</h3><p class="sp2">A labeled placement on relevant alternatives and comparison pages, where people weigh you against a competitor.</p><p><b>$75 for 1 year</b></p><a class="req" href="#inquiry" data-choose="Sponsored alternative">Request →</a></div>
<div class="box"><span class="ic" aria-hidden="true">📝</span><h3>Sponsored review</h3><p class="sp2">The written review article on its own, clearly labeled Sponsored. Included in Advanced.</p><p><b>$150 one-time</b></p><a class="req" href="#inquiry" data-choose="Sponsored review">Request →</a></div>
<div class="box"><span class="ic" aria-hidden="true">🏠</span><h3>Homepage banner</h3><p class="sp2">A banner on the AIUseFlow homepage for a set period.</p><p><b>$500 for 3 months</b></p><a class="req" href="#inquiry" data-choose="Homepage banner">Request →</a></div>
<div class="box"><span class="ic" aria-hidden="true">🏢</span><h3>Enterprise</h3><p class="sp2">Several tools, reserved inventory or custom content, quoted per request.</p><p><b>From $999, custom quote</b></p><a class="req" href="#inquiry" data-choose="Enterprise">Request →</a></div>
</div></section>

<section id="how" aria-labelledby="how-h"><h2 id="how-h">How it works</h2>
<ol class="steps">
<li><b>Send an inquiry</b><span>Tool name, website, placement, dates and budget. The form below fills the email for you.</span></li>
<li><b>We check fit</b><span>Only real, working AI tools that suit the page. We may say no.</span></li>
<li><b>Confirm in writing</b><span>We send dates and price. Nothing runs until you agree and pay.</span></li>
<li><b>Goes live, labeled</b><span>Runs for the agreed dates with a Sponsored label, then ends.</span></li>
</ol></section>

<section id="fit" aria-labelledby="fit-h"><h2 id="fit-h">Not sure which option fits?</h2>
<p class="lead">Pick your goal to see the matching option.</p>
<ul class="goals">
<li><a href="#pk-free"><span>Get listed for free</span><b>Free listing · $0</b></a></li>
<li><a href="#pk-starter"><span>A simple paid boost</span><b>Starter · $30</b></a></li>
<li><a href="#seo"><span>Show up in search and AI answers</span><b>Advanced · $300</b></a></li>
<li><a href="#addons"><span>Reach people comparing you with a competitor</span><b>Sponsored alternative · $75 / year</b></a></li>
<li><a href="#addons"><span>Only a detailed review article</span><b>Sponsored review · $150</b></a></li>
<li><a href="#addons"><span>A banner on the homepage</span><b>Homepage banner · $500 / 3 months</b></a></li>
</ul>
<p>Promoting several tools, or still unsure? <a href="#inquiry" data-choose="Not sure yet">Ask for advice</a> or <a href="mailto:{mail}?subject={subj}">email us</a>.</p>
<p class="lead">Or answer one question:</p>
<ul class="rules nojs-fit"><li><b>Just get listed</b>: Free listing.</li><li><b>A lasting boost at launch</b>: Starter.</li><li><b>The most visibility and a written review</b>: Advanced.</li></ul>
<div class="pick" hidden><button type="button" class="abtn" data-goal="free" aria-pressed="false">Just get listed</button><button type="button" class="abtn" data-goal="starter" aria-pressed="false">A lasting boost at launch</button><button type="button" class="abtn" data-goal="advanced" aria-pressed="false">Most visibility + a review</button></div>
<p class="pickout" aria-live="polite"></p>
<div class="box advisor" id="advisor" hidden><h3>Tell us about your tool, get a recommended plan</h3>
<p class="hint" style="margin-top:0">An AI assistant suggests one option from the prices on this page and explains why. English, Hindi or Hinglish. It cannot visit your website and never promises rankings.</p>
<form id="advise-form" class="inq" novalidate>
<div class="full"><label for="a-desc">What does your tool do?</label><textarea id="a-desc" maxlength="600" placeholder="e.g. An AI tool that writes product descriptions for small online shops"></textarea></div>
<div><label for="a-goal">Main goal</label><select id="a-goal"><option value="">Not sure</option><option value="listed">Just get listed</option><option value="boost">A simple paid boost</option><option value="search">Show up in search and AI answers</option><option value="category">Top of my category for a week</option><option value="compare">Reach people comparing competitors</option><option value="review">Only a review article</option><option value="homepage">Homepage visibility</option><option value="several">Several tools</option></select></div>
<div><label for="a-bud">Budget (USD, optional)</label><input id="a-bud" maxlength="40" placeholder="e.g. $150"></div>
<div class="full"><button class="abtn pri" type="submit">Recommend a plan</button></div></form>
<div class="advout" aria-live="polite"></div></div></section>

<section id="inquiry" aria-labelledby="inq-h"><h2 id="inq-h">Send an inquiry</h2>
<p class="lead">Send your details here and we reply by email, usually within 2–3 working days. Prefer email? Write to <a href="mailto:{mail}">{mail}</a>.</p>
<form class="inq box" id="advform" action="mailto:{mail}" method="get" enctype="text/plain" novalidate>
<div><label for="f-tool">Tool name</label><input id="f-tool" name="tool" autocomplete="organization" maxlength="100" required></div>
<div><label for="f-site">Website</label><input id="f-site" name="website" type="url" inputmode="url" placeholder="https://" maxlength="300" required></div>
<div><label for="f-pl">Plan or placement</label><select id="f-pl" name="placement"><option>Free listing</option><option selected>Starter (one-time)</option><option>Advanced (one-time)</option><option>Featured weekly placement</option><option>Sponsored alternative</option><option>Sponsored review</option><option>Homepage banner</option><option>Enterprise</option><option>Not sure yet</option></select></div>
<div><label for="f-email">Your email</label><input id="f-email" name="email" type="email" autocomplete="email" maxlength="254" required></div>
<div><label for="f-bud">Budget</label><input id="f-bud" name="budget" maxlength="60" placeholder="e.g. $150"></div>
<div><label for="f-dt">Preferred dates</label><input id="f-dt" name="dates" maxlength="100" placeholder="e.g. 10–17 Nov 2026"></div>
<div class="full"><label for="f-note">Anything else (optional)</label><textarea id="f-note" name="notes" maxlength="3000"></textarea></div>
<div class="hp" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden"><label for="f-fax">Leave this empty</label><input id="f-fax" name="company_fax" tabindex="-1" autocomplete="off"></div>
<p class="full hint" style="margin:0">We use your details only to reply about your advertising request. See our <a href="/privacy">privacy policy</a>.</p>
<div class="full"><button class="abtn pri" type="submit">Send inquiry</button> <a class="abtn" id="advmail" href="mailto:{mail}?subject={subj}">Or email us instead</a><p class="hint" id="advmsg" aria-live="polite"></p></div>
</form>
<div class="box advsum" id="advsum" hidden tabindex="-1"></div></section>

<section id="rules" aria-labelledby="rules-h"><h2 id="rules-h">Our rules</h2><ul class="rules">
<li>Rankings and review scores are never sold. Paying does not change a tool's rank or review.</li>
<li>Every paid placement shows a <b>Sponsored</b> or <b>Featured</b> label, and paid review articles are labeled Sponsored.</li>
<li>Placements run for fixed dates. Boxes marked EXAMPLE on this site are open slots, not real sponsors.</li>
<li>No ads for scams, malware, adult content or misleading claims.</li></ul></section>

<section id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Questions advertisers ask</h2>
<details><summary>Can I pay to rank higher?</summary><p>No. Rankings are never sold. A sponsored slot is shown separately from the rankings and is labeled.</p></details>
<details><summary>Is a free listing really free?</summary><p>Yes. <a href="/submit.html">Submit your tool</a>; it is reviewed and listed at no cost if it fits the directory.</p></details>
<details><summary>Can you share traffic numbers?</summary><p>Yes, on request. Tell us which pages or categories you are interested in and we will share what we have.</p></details>
<details><summary>Is Starter or Advanced a subscription?</summary><p>No. Both are a single payment. Your Featured label and sponsored slot stay while the listing stays approved. Single placements run for their stated period: one week, one year or three months.</p></details>
<details><summary>Do you guarantee Google rankings or AI assistant mentions?</summary><p>No. We deliver the article and the technical setup. Rankings and AI citations depend on your product and market, so they are never promised.</p></details>
<details><summary>How long does it take to go live?</summary><p>Once dates and payment are confirmed, the placement starts on the agreed date.</p></details>
<details><summary>Does Advanced buy a positive review?</summary><p>No. Advanced includes a written article about your tool, clearly labeled Sponsored. We describe what the tool does honestly, and it never changes the tool's rank or score.</p></details>
</section>

<section aria-labelledby="final-h"><div class="final"><h2 id="final-h">Ready to put your tool in front of AI tool buyers?</h2><p class="lead" style="margin:0 auto 6px">Tell us the tool and the plan or placement you want. We reply with next steps and a written price.</p><div class="btns"><a class="abtn pri" href="#inquiry">Start an inquiry</a><a class="abtn" href="/submit.html">List for free</a></div></div></section>
<script>
(function(){{var M="{mail}",S="Advertise on {B}";
var pick=document.querySelector('#fit .pick'),out=document.querySelector('#fit .pickout'),nj=document.querySelector('#fit .nojs-fit');
var names={{free:"Free listing",starter:"Starter (one-time)",advanced:"Advanced (one-time)"}};var labels={{free:"Free listing",starter:"Starter",advanced:"Advanced"}};
if(pick){{pick.hidden=false;if(nj)nj.hidden=true;
pick.addEventListener('click',function(e){{var b=e.target.closest('button[data-goal]');if(!b)return;var g=b.getAttribute('data-goal');
pick.querySelectorAll('button').forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false')}});
document.querySelectorAll('.pk').forEach(function(p){{p.classList.toggle('rec',p.getAttribute('data-pk')===g)}});
out.innerHTML='';out.appendChild(document.createTextNode('Recommended: '+labels[g]+'. '));var a=document.createElement('a');a.href='#pk-'+g;a.textContent='See plan';out.appendChild(a);
var sel=document.getElementById('f-pl');if(sel)sel.value=names[g];}});}}
document.querySelectorAll('[data-choose]').forEach(function(a){{a.addEventListener('click',function(){{var s=document.getElementById('f-pl');if(s)s.value=a.getAttribute('data-choose')}})}});
function build(f){{var v=function(n){{return (f.elements[n].value||'').trim()}};
var body='Tool name: '+v('tool')+'\\nWebsite: '+v('website')+'\\nPlacement: '+v('placement')+'\\nEmail: '+v('email')+'\\nBudget: '+v('budget')+'\\nPreferred dates: '+v('dates')+(v('notes')?'\\n\\n'+v('notes'):'');
return 'mailto:'+M+'?subject='+encodeURIComponent(S+(v('tool')?' — '+v('tool'):''))+'&body='+encodeURIComponent(body.replace(/\\n/g,'\\r\\n'));}}
window.advBuildMailto=build;
var t0=Date.now(),API='/api/advertise.php';
function post(d){{return fetch(API,{{method:'POST',headers:{{'Content-Type':'application/json'}},credentials:'same-origin',body:JSON.stringify(d)}}).then(function(r){{return r.json().then(function(j){{j._s=r.status;return j}})}})}}
function el(t,txt,c){{var e=document.createElement(t);if(txt)e.textContent=txt;if(c)e.className=c;return e}}
var f=document.getElementById('advform');if(f){{f.addEventListener('submit',function(e){{e.preventDefault();var m=document.getElementById('advmsg');
f.querySelectorAll('[aria-invalid]').forEach(function(x){{x.removeAttribute('aria-invalid')}});
var need=[['tool','Please add your tool name.'],['website','Please add your website.'],['email','Please add your email so we can reply.']];
for(var i=0;i<need.length;i++){{if(!f.elements[need[i][0]].value.trim()){{m.textContent=need[i][1];f.elements[need[i][0]].setAttribute('aria-invalid','true');f.elements[need[i][0]].focus();return}}}}
var u=build(f);document.getElementById('advmail').href=u;var btn=f.querySelector('button[type=submit]');btn.disabled=true;m.textContent='Sending…';
var d={{action:'inquiry',elapsed:Date.now()-t0}};['tool','website','placement','email','budget','dates','notes','company_fax'].forEach(function(n){{d[n]=f.elements[n].value}});
post(d).then(function(j){{btn.disabled=false;
if(j.ok){{m.textContent='';var s=document.getElementById('advsum');s.innerHTML='';s.appendChild(el('h3','Thanks, your request was received'));
s.appendChild(el('p','Reference: '+(j.id||'')+'. We reply by email, usually within 2–3 working days. No automatic emails are sent.'));
if(j.summary){{s.appendChild(el('p','Your plan summary: '+j.summary.label+' · '+j.summary.price+'. Includes: '+j.summary.what+'.','tl'));s.appendChild(el('p','Final price and dates are confirmed in writing before anything runs. Rankings are never sold.','hint'))}}
s.hidden=false;f.reset();s.focus();return}}
if(j.fields){{Object.keys(j.fields).forEach(function(k){{if(f.elements[k])f.elements[k].setAttribute('aria-invalid','true')}});m.textContent=Object.values(j.fields).join(' ');return}}
m.textContent=(j.error||'Could not send.')+' You can use “Or email us instead”.'}}).catch(function(){{btn.disabled=false;m.textContent='Could not reach the server. Opening your email app instead…';location.href=u}});}});}}
var adv=document.getElementById('advisor'),af=document.getElementById('advise-form');
if(adv&&af&&window.fetch){{adv.hidden=false;var ao=adv.querySelector('.advout');
af.addEventListener('submit',function(e){{e.preventDefault();var desc=document.getElementById('a-desc').value.trim();
if(desc.length<5){{ao.textContent='Please describe your tool in a few words.';return}}var bt=af.querySelector('button');bt.disabled=true;ao.textContent='Thinking…';
post({{action:'advise',desc:desc,goal:document.getElementById('a-goal').value,budget:document.getElementById('a-bud').value}}).then(function(j){{bt.disabled=false;ao.innerHTML='';
if(!j.plan){{ao.textContent=j.error||'Could not get a recommendation. Use the goal list above.';return}}
ao.appendChild(el('p',(j.source==='ai'?'Suggested: ':'Suggested (AI unavailable, rule-based): ')+j.label+' · '+j.price,'tl'));ao.appendChild(el('p',j.reason));
if(j.error)ao.appendChild(el('p',j.error,'hint'));
var c=el('a','Use this in the inquiry form','abtn');c.href='#inquiry';c.addEventListener('click',function(){{var s=document.getElementById('f-pl');if(s)s.value=j.label}});ao.appendChild(c);
ao.appendChild(el('p','AI suggestions can be wrong. Prices and terms on this page apply. Rankings and AI citations are never promised.','hint'))}}).catch(function(){{bt.disabled=false;ao.textContent='The advisor is not available right now. Use the goal list above or send an inquiry.'}})}});}}
}})();
</script>
</main>"""
LD='<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"WebPage","@id":"https://aiuseflow.com/advertise.html#webpage","url":"https://aiuseflow.com/advertise.html","name":"Advertise on BRAND","description":"Sponsored placements for AI tools on BRAND. Rankings are never sold; sponsored listings are always labeled.","isPartOf":{"@type":"WebSite","name":"BRAND","url":"https://aiuseflow.com/"},"breadcrumb":{"@id":"https://aiuseflow.com/advertise.html#bc"}},{"@type":"BreadcrumbList","@id":"https://aiuseflow.com/advertise.html#bc","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://aiuseflow.com/"},{"@type":"ListItem","position":2,"name":"Advertise","item":"https://aiuseflow.com/advertise.html"}]}]}</script>'
src,dst,B=sys.argv[1],sys.argv[2],sys.argv[3]
s=open(src).read()
i=s.index('<main class="adv">');j=s.index('</main>')+7
s=s[:i]+main(B)+s[j:]
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@graph":\[\{"@type":"WebPage","@id":"https://aiuseflow.com/advertise.html#webpage".*?</script>','',s,flags=re.S)
s=s.replace('</head>',LD.replace('BRAND',B)+'</head>',1)
open(dst,'w').write(s)
# LIVE with AI advisor + server form (enabled 31 Oct 2026): run WITHOUT the 5th arg on the live page as input, e.g.
#   python3 advertise-gen.py live-advertise.html out.html AIUseFlow   (needs live api/advertise.php + ADVERTISE_API/ADVERTISE_MAIL in private config)
# LIVE fallback mode (5th arg "live"): no AI advisor, no server endpoint; the form opens the visitor's email app (mailto).
if len(sys.argv)>4 and sys.argv[4]=='live':
    s=open(dst).read()
    a=s.index('<div class="box advisor" id="advisor" hidden>'); b=s.index('<div class="advout" aria-live="polite"></div></div>',a)+len('<div class="advout" aria-live="polite"></div></div>')
    s=s[:a]+s[b:]
    for x,y in [("var t0=Date.now(),API='/api/advertise.php';","var t0=Date.now(),API=null;"),
                ("document.getElementById('advmail').href=u;","document.getElementById('advmail').href=u;if(!API){m.textContent='Opening your email app…';location.href=u;return}"),
                ("Send your details here and we reply by email, usually within 2–3 working days.","Fill in your details and the form opens your email app with everything filled in. We reply by email, usually within 2–3 working days."),
                ('<button class="abtn pri" type="submit">Send inquiry</button>','<button class="abtn pri" type="submit">Open email with details</button>')]:
        assert s.count(x)==1,x; s=s.replace(x,y)
    open(dst,'w').write(s)
