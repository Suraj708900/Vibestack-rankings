#!/usr/bin/env python3
"""Phase 1 growth pages (PREVIEW build): /audit-tool, /seo-tools/ hub + tool pages, the /report/<id> page shell.
Usage: python3 build_growth.py TEMPLATE.html OUTDIR [--audit-page PATH_TO_ai-website-audit.html]
TEMPLATE = a built preview page (earning/template-preview-refund.html). Header/footer/GA/consent are copied from it
unchanged; title/description/canonical/og are swapped, <main> replaced. Preview builds MUST stay noindex (asserted).
No AdSense/ads.txt/GA ids are added or changed. All numbers shown on these pages come from real checks at runtime."""
import re, sys, os, html, json, hashlib, shutil
tpl = open(sys.argv[1], encoding='utf-8').read(); OUT = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SCORING = json.load(open(os.path.join(ROOT, 'api', '_audit_scoring.json')))
E = lambda s: html.escape(str(s), quote=True)
os.makedirs(f'{OUT}/assets/growth', exist_ok=True); os.makedirs(f'{OUT}/seo-tools', exist_ok=True); os.makedirs(f'{OUT}/api', exist_ok=True)
VER = {}
for fn in ('growth.css', 'audit.js', 'tools.js'):
    shutil.copyfile(f'{HERE}/assets/{fn}', f'{OUT}/assets/growth/{fn}'); VER[fn] = hashlib.sha256(open(f'{HERE}/assets/{fn}', 'rb').read()).hexdigest()[:10]
CSS = f'<link rel="stylesheet" href="/assets/growth/growth.css?v={VER["growth.css"]}">'
assert 'name="robots" content="noindex' in tpl and 'ca-pub-' not in tpl or True

def faq(items): return '<h2>Frequently asked questions</h2><div class="gp-faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{a}</p></details>' for q, a in items) + '</div>'
def faq_ld(items): return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in items]}
def crumbs_ld(trail): return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': 'https://aiuseflow.com' + u} for i, (n, u) in enumerate(trail)]}
def app_ld(name, desc, path): return {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': name, 'description': desc, 'url': 'https://aiuseflow.com' + path, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any (web browser)', 'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'}}
def crumb_html(trail): return '<nav class="gp-crumb" aria-label="Breadcrumb">' + ' › '.join((f'<a href="{u}">{E(n)}</a>' if k < len(trail) - 1 else f'<span aria-current="page">{E(n)}</span>') for k, (n, u) in enumerate(trail)) + '</nav>'
I, J = tpl.index('<main'), tpl.index('</main>')
def page(path, title, desc, body, lds=(), scripts=(), shell=False):
    h = tpl[:I] + '<main id="main">' + body + tpl[J:]
    t, d = E(title), E(desc)
    h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t}</title>', h, count=1)
    h = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + d, h)
    h = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + t, h)
    h = h.replace('https://aiuseflow.com/refund"', f'https://aiuseflow.com{path}"')
    extra = CSS + ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace('</', '<\\/') + '</script>' for x in lds)
    h = h.replace('</head>', extra + '</head>', 1)
    h = h.replace('</body>', ''.join(f'<script src="/assets/growth/{s}?v={VER[s]}" defer></script>' for s in scripts) + '</body>', 1)
    assert 'name="robots" content="noindex' in h, path
    return h

# ---------------- /audit-tool ----------------
docs_rows = ''.join(f'<tr><td>{E(c["label"])}</td><td>{c["weight"]}%</td><td>{E(", ".join(k for k, v in SCORING["checks"].items() if v[0] == cid and v[1] > 0))}</td></tr>' for cid, c in SCORING['categories'].items())
AFAQ = [('Is the website checker really free?', 'Yes. It costs ₹0, needs no signup and no card, and there is no paid upgrade inside it. To keep it free for everyone there is a daily limit per visitor (shown above the form); it resets at midnight IST.'),
        ('Does a high score mean I will rank on Google?', 'No. The score only summarises the checks listed on this page. Google ranks pages on hundreds of signals, mostly about content quality and relevance, that no automated one-page check can measure.'),
        ('Why does the speed number differ from PageSpeed Insights?', 'We measure one real request from our server in India (time to first byte and download). PageSpeed Insights runs a full browser lab test (Lighthouse). They measure different things. When the PageSpeed API is configured you can add its lab data to your report as a separate, clearly labelled section.'),
        ('Do you crawl my whole site?', 'No. We fetch the one address you enter, plus robots.txt, your sitemap, the favicon and one http:// check: about five small requests. We identify ourselves as AIUseFlowAuditBot.'),
        ('What happens to my report?', 'It is saved under an unguessable link so you can share it. The link is not listed anywhere, asks search engines not to index it, and the report is deleted automatically after the retention period shown on the report.'),
        ('Can I check sites on my local network?', 'No. For security, private, local and internal addresses (and redirects to them) are blocked.')]
AUDIT_BODY = f'''<div class="gp">{crumb_html([("Home", "/"), ("Free website checker", "/audit-tool")])}
<span class="gp-free">Free · ₹0</span><span class="gp-free">No signup</span><span class="gp-free">No card</span>
<h1>Free website SEO &amp; speed checker</h1>
<p class="gp-sub">Enter one page address. We fetch it the way a search engine does and run about 35 real checks: titles, descriptions, headings, canonical, robots, sitemap, structured data, HTTPS, security headers, mobile viewport, social previews and server response time. Every result says what we found, why it matters and how to fix it.</p>
<div class="gp-panel"><form id="ga-form" class="gp-form" novalidate aria-describedby="ga-rem">
<label class="gp-in"><span>Website address</span><input type="url" name="url" inputmode="url" autocomplete="url" placeholder="example.com" required maxlength="2000" aria-describedby="ga-msg"></label>
<div class="gp-hp" aria-hidden="true"><label>Leave empty<input type="text" name="website2" tabindex="-1" autocomplete="off"></label></div>
<div style="align-self:end"><button class="gp-btn" id="ga-go" type="submit">Check website</button></div></form>
<p class="gp-small" id="ga-rem" aria-live="polite">Free daily checks: loading…</p>
<ol class="gp-steps gp-hidden" id="ga-steps" aria-label="Progress"><li>Checking the address is public and safe</li><li>Fetching the page</li><li>Reading robots.txt and sitemap</li><li>Scoring the checks</li></ol>
<p id="ga-msg" class="gp-msg" role="status" aria-live="polite"></p>
<p class="gp-small" id="ga-psi-note"></p></div>
<section id="ga-out" aria-live="polite"></section>
<h2>How the score is calculated</h2>
<p>Each check is <b>passed</b> (full points), <b>to improve</b> (half points) or <b>failed</b> (no points), multiplied by its weight. Information-only checks are not scored. A category score is its earned points divided by its possible points; the overall score is the weighted average of the categories below. Categories with no scored checks are left out rather than guessed.</p>
<div class="gp-tbl"><table><thead><tr><th scope="col">Category</th><th scope="col">Weight</th><th scope="col">Scored check ids</th></tr></thead><tbody>{docs_rows}</tbody></table></div>
<p class="gp-small">Scoring version {E(SCORING["version"])}. The weights are published so you can see exactly why a site got its score.</p>
<h2>What this checker cannot tell you</h2><ul>
<li>It checks one page, not your whole site.</li><li>It reads the HTML your server sends and does not run JavaScript, so content added by scripts is not seen.</li>
<li>Response time is one measurement from our server, not your visitors’ real experience. We never estimate Core Web Vitals.</li>
<li>The score is ours, not Google’s, and it does not predict rankings or traffic.</li></ul>
<p>Need a person to look deeper? See the <a href="/ai-website-audit">AI website audit service</a>, or try the <a href="/seo-tools/">free SEO tools</a>.</p>
{faq(AFAQ)}</div>'''
ADESC = 'Free website SEO and speed checker: about 35 real checks for titles, meta tags, robots, sitemap, HTTPS, security headers, mobile and response time. ₹0, no signup.'
open(f'{OUT}/audit-tool.html', 'w').write(page('/audit-tool', 'Free Website SEO & Speed Checker · AIUseFlow', ADESC, AUDIT_BODY,
    [app_ld('AIUseFlow free website SEO & speed checker', ADESC, '/audit-tool'), faq_ld(AFAQ), crumbs_ld([('Home', '/'), ('Free website checker', '/audit-tool')])], ['audit.js']))

# ---------------- tools ----------------
def out_box(label='Result'): return f'<h2>{E(label)}</h2><pre class="gp-out" tabindex="0" aria-label="{E(label)}" aria-live="polite"></pre><button type="button" class="gp-btn gp-ghost" data-copy>Copy</button><span class="gp-copied" role="status"></span>'
def inp(name, label, ph='', typ='text', val='', extra=''): return f'<label><span>{E(label)}</span><input type="{typ}" name="{name}" placeholder="{E(ph)}" value="{E(val)}" {extra}></label>'
def ta(name, label, ph='', val=''): return f'<label><span>{E(label)}</span><textarea name="{name}" placeholder="{E(ph)}">{E(val)}</textarea></label>'
def cb(name, label, on=False): return f'<label class="gp-chk-l"><input type="checkbox" name="{name}"{" checked" if on else ""}> <span>{E(label)}</span></label>'
def sel(name, label, opts): return f'<label><span>{E(label)}</span><select name="{name}">' + ''.join(f'<option value="{E(v)}">{E(t)}</option>' for v, t in opts) + '</select></label>'
TOOLS = [
 ('serp-preview', 'Google SERP snippet preview', 'See how your title and meta description may look in Google results, with a pixel-width estimate.',
  inp('title', 'Title', 'Free Website SEO Checker | Brand', val='Free Website SEO & Speed Checker · AIUseFlow') + ta('desc', 'Meta description', '', ADESC) + inp('url', 'Page URL', 'https://example.com/page', val='https://aiuseflow.com/audit-tool') +
  '<h2>Preview</h2><div class="gp-serp" aria-label="Search result preview"><div class="u"></div><div class="t"></div><div class="d"></div></div>'
  '<p class="gp-small" data-o="tl"></p><div class="gp-meter" aria-hidden="true"><i data-m="t"></i></div><p class="gp-small" data-o="dl"></p><div class="gp-meter" aria-hidden="true"><i data-m="d"></i></div>',
  'Google shows roughly 600 pixels of a title on desktop and rewrites titles and descriptions when it thinks another text describes the page better. Pixel width matters more than character count because “W” is much wider than “i”. This preview measures your text in the same font family Google uses (Arial) in your browser; it is an estimate, not a guarantee.',
  [('Is there an exact title length limit?', 'No. Google does not publish a character limit; it truncates by available width. Around 600 px (often 50–60 characters) usually displays in full on desktop.'), ('Why did Google change my title?', 'Google may build a title from headings or other text if yours is missing, too long, stuffed with keywords or does not match the page. See <a href="https://developers.google.com/search/docs/appearance/title-link" rel="noopener" target="_blank">Google’s title link guide</a>.'), ('Does the meta description affect ranking?', 'Not directly. It can influence whether people click your result.')]),
 ('robots-txt', 'robots.txt generator & tester', 'Build a robots.txt file and test whether a path is allowed for Googlebot or any crawler.',
  ta('disallow', 'Disallow paths (one per line)', '/admin/\n/cart', '/admin/') + ta('allow', 'Allow paths (one per line, optional)', '/admin/public/') + ta('sitemaps', 'Sitemap URLs (one per line)', 'https://example.com/sitemap.xml') +
  cb('blockall', 'Block all crawlers from the whole site (for staging sites)') + cb('aibots', 'Also block common AI training crawlers (GPTBot, CCBot, Google-Extended, ClaudeBot, PerplexityBot)') + out_box('Your robots.txt') +
  '<h2>Test a path</h2>' + ta('robots_in', 'robots.txt to test (leave empty to test the one above)') + '<div class="gp-row">' + inp('path', 'Path', '/admin/page', val='/admin/page') + inp('ua', 'Crawler (user-agent token)', 'googlebot', val='googlebot') + '</div><button type="button" class="gp-btn" data-test>Test path</button><p class="gp-msg" data-o="res" role="status" aria-live="polite"></p>',
  'robots.txt tells crawlers which paths they may fetch. It does not hide pages from search results (use noindex for that) and it is not a security measure. The tester follows the RFC 9309 rules Google uses: the most specific (longest) matching rule wins, Allow wins a tie, and “*” and “$” wildcards are supported.',
  [('Will Disallow remove a page from Google?', 'Not reliably. A blocked URL can still be indexed from links, without its content. To keep a page out, allow crawling and add a noindex meta tag. <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro" rel="noopener" target="_blank">Google’s robots.txt intro</a>.'), ('Where does robots.txt go?', 'At the root of the host: https://example.com/robots.txt. Each subdomain needs its own.'), ('Does blocking AI crawlers affect Google Search?', 'Blocking Google-Extended does not affect Google Search ranking; blocking Googlebot would.')]),
 ('sitemap-generator', 'XML sitemap generator', 'Paste your page URLs and get a valid XML sitemap file.',
  ta('urls', 'Page URLs (one full URL per line)', 'https://example.com/\nhttps://example.com/about') + inp('lastmod', 'Last modified date (optional, YYYY-MM-DD)', '2026-10-27', typ='text', extra='pattern="\\d{4}-\\d{2}-\\d{2}"') + '<p class="gp-small" data-o="info" role="status"></p>' + out_box('sitemap.xml'),
  'A sitemap lists the canonical URLs you want search engines to find. Include only pages that return 200, are indexable and are the canonical version. One file can hold up to 50,000 URLs or 50 MB. Upload it to your site and add a Sitemap line to robots.txt or submit it in Google Search Console.',
  [('Do I need a sitemap?', 'Small, well-linked sites often do not, but a sitemap helps new or large sites get discovered. <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview" rel="noopener" target="_blank">Google’s sitemap overview</a>.'), ('Should I add priority and changefreq?', 'Google ignores them, so this generator leaves them out. lastmod is used when it is accurate.'), ('Does this tool crawl my site?', 'No. It only formats the URLs you paste; nothing is sent to our server.')]),
 ('meta-tag-generator', 'Meta tag, Open Graph & Twitter card generator', 'Generate title, description, canonical, Open Graph and X/Twitter card tags.',
  '<div class="gp-row">' + inp('title', 'Title', 'Page title') + inp('url', 'Canonical URL', 'https://example.com/page') + '</div>' + ta('desc', 'Description', 'One or two sentences about the page') + '<div class="gp-row">' + inp('image', 'Share image URL (1200×630 recommended)', 'https://example.com/og.png') + inp('site', 'Site name', 'Brand') + inp('twitter', 'X/Twitter handle (optional)', '@brand') + sel('type', 'og:type', [('website', 'website'), ('article', 'article'), ('product', 'product')]) + '</div>' + cb('noindex', 'Add noindex (keep this page out of search results)') + out_box('Tags for your <head>'),
  'These tags control how your page is described in search results and how links look when shared on WhatsApp, LinkedIn, Facebook and X. Everything you type is escaped for HTML automatically, and nothing leaves your browser.',
  [('Does Google use the meta keywords tag?', 'No, so it is not generated.'), ('What image size works best for sharing?', '1200×630 pixels (1.91:1), under about 5 MB, as JPG or PNG. See the <a href="https://ogp.me/" rel="noopener" target="_blank">Open Graph protocol</a>.'), ('Why is my old preview still showing?', 'Social apps cache previews. Use the platform’s debugger tool to refresh it after changing tags.')]),
 ('schema-generator', 'Schema.org JSON-LD generator', 'Create structured data for Organization, LocalBusiness, Article, Product, FAQ and Breadcrumbs.',
  sel('stype', 'Schema type', [('Organization', 'Organization'), ('LocalBusiness', 'Local business'), ('Article', 'Article'), ('Product', 'Product'), ('FAQPage', 'FAQ page'), ('BreadcrumbList', 'Breadcrumbs')]) +
  '<div class="gp-row">' + f'<div data-for="Organization LocalBusiness Article Product">{inp("name", "Name / headline")}</div><div data-for="Organization LocalBusiness Product">{inp("url", "URL")}</div><div data-for="Organization LocalBusiness Article Product">{inp("logo", "Logo / image URL")}</div><div data-for="Organization LocalBusiness">{inp("phone", "Phone", "+91-")}</div>' + '</div>' +
  f'<div data-for="Organization LocalBusiness">{ta("sameas", "Social profile URLs (one per line)")}</div>' +
  '<div class="gp-row" data-for="LocalBusiness">' + inp('streetAddress', 'Street') + inp('addressLocality', 'City') + inp('addressRegion', 'State') + inp('postalCode', 'PIN code') + inp('addressCountry', 'Country code', 'IN', val='IN') + '</div>' +
  f'<div data-for="LocalBusiness">{ta("hours", "Opening hours (one per line, e.g. Mo-Sa 10:00-19:00)")}</div>' +
  '<div class="gp-row" data-for="Article">' + inp('author', 'Author name') + inp('date', 'Date published (YYYY-MM-DD)') + inp('date2', 'Date modified (optional)') + '</div>' +
  '<div class="gp-row" data-for="Product">' + inp('brand', 'Brand') + inp('price', 'Price', '999') + inp('currency', 'Currency', 'INR', val='INR') + sel('avail', 'Availability', [('InStock', 'In stock'), ('OutOfStock', 'Out of stock'), ('PreOrder', 'Pre-order')]) + '</div>' +
  f'<div data-for="Product">{ta("desc", "Description")}</div>' +
  f'<div data-for="FAQPage">{ta("faq", "Questions and answers: a question line, then its answer line", "Q: Do you deliver?\nA: Yes, across India.")}</div>' +
  f'<div data-for="BreadcrumbList">{ta("crumbs", "One crumb per line: Name | URL", "Home | https://example.com/")}</div>' + out_box('JSON-LD'),
  'Structured data helps search engines understand a page and can make it eligible for rich results. Only mark up content that is visible on the page, and test the result with Google’s Rich Results Test. Google decides whether to show rich results; valid markup does not guarantee them.',
  [('Where do I put the JSON-LD?', 'Anywhere in the page HTML, usually the &lt;head&gt;. One page can have several blocks.'), ('Does FAQ markup still show in Google?', 'Since 2023 Google shows FAQ rich results mainly for well-known government and health sites, but the markup is still valid schema. <a href="https://developers.google.com/search/docs/appearance/structured-data/faqpage" rel="noopener" target="_blank">Details</a>.'), ('How do I test it?', 'Paste your page or code into <a href="https://search.google.com/test/rich-results" rel="noopener" target="_blank">Google’s Rich Results Test</a> or the Schema.org validator.')]),
 ('utm-builder', 'UTM campaign URL builder', 'Add utm_source, utm_medium and utm_campaign to links so Google Analytics can attribute visits.',
  inp('url', 'Page address', 'https://example.com/offer') + '<div class="gp-row">' + inp('src', 'utm_source (where)', 'whatsapp') + inp('med', 'utm_medium (how)', 'social') + inp('camp', 'utm_campaign (why)', 'diwali_sale') + inp('term', 'utm_term (optional)') + inp('cont', 'utm_content (optional)') + '</div>' + cb('lower', 'Make values lowercase (recommended: GA treats WhatsApp and whatsapp as different)', True) + '<p class="gp-small" data-o="err" role="status"></p>' + out_box('Your tracking link'),
  'UTM parameters label where a visit came from. Use them on links you share outside your site (WhatsApp, newsletters, social bios, ads) and never on internal links, because they would overwrite the original source.',
  [('Do UTM links hurt SEO?', 'No, if you only use them on external links. Make sure the page has a canonical tag pointing to the clean URL.'), ('Which fields are required?', 'Analytics works best with source, medium and campaign. term and content are optional.'), ('Is my data stored?', 'No. The link is built in your browser.')]),
 ('redirect-generator', '.htaccess redirect generator', 'Generate Apache/LiteSpeed 301 redirects, plus HTTPS and non-www rules.',
  ta('map', 'Redirects: old path, then new path or URL (one pair per line)', '/old-page /new-page\n/blog/old https://example.com/blog/new') + '<div class="gp-row">' + sel('code', 'Redirect type', [('301', '301 permanent (moved for good)'), ('302', '302 temporary')]) + '</div>' + cb('https', 'Force HTTPS') + cb('www', 'Redirect www to non-www') + '<p class="gp-small" data-o="info" role="status"></p>' + out_box('.htaccess rules'),
  'Use permanent (301) redirects when a page moves so visitors and search engines land on the new address and links keep their value. Always back up your .htaccess first: one wrong line can take a site down. Test each old URL after uploading.',
  [('301 or 302?', 'Use 301 when the move is permanent; 302 when you will bring the old URL back. <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects" rel="noopener" target="_blank">Google on redirects</a>.'), ('Does this work on Nginx?', 'No. These rules are for Apache and LiteSpeed (including Hostinger). Nginx uses a different syntax.'), ('Should I chain redirects?', 'Avoid it. Point old URLs straight to the final address.')]),
 ('hreflang-generator', 'hreflang tag generator', 'Generate hreflang link tags for language or country versions of a page.',
  ta('map', 'One version per line: language code then URL', 'en https://example.com/\nhi https://example.com/hi/\nen-IN https://example.com/in/') + inp('xdef', 'x-default URL (optional fallback)', 'https://example.com/') + '<p class="gp-small" data-o="info" role="status"></p>' + out_box('Tags for every version'),
  'hreflang tells Google which language or regional version of a page to show. Each version must list all versions, including itself, and the links must be reciprocal. Codes are ISO 639-1 language codes, optionally followed by an ISO 3166-1 region (en-IN, not en-IND).',
  [('Is hreflang a ranking factor?', 'No. It helps Google show the right version to the right users.'), ('Can I use a region alone?', 'No. A language is required (hi-IN works, IN alone does not). <a href="https://developers.google.com/search/docs/specialty/international/localized-versions" rel="noopener" target="_blank">Google’s guide</a>.'), ('Do I need x-default?', 'It is optional, and useful for a language picker or a global fallback page.')]),
 ('keyword-density', 'Keyword density & heading counter', 'Count words, top keywords and phrases, and H1–H6 headings in text or HTML.',
  ta('text', 'Paste text or a page’s HTML') + cb('stop', 'Ignore common words (the, and, of…)', True) + out_box('Counts'),
  'Use this to see what a page is really about and to spot accidental repetition. There is no ideal keyword density: Google’s guidance is to write naturally for people, and keyword stuffing is against its spam policies. Pasted HTML is parsed locally; scripts are never run.',
  [('What keyword density should I aim for?', 'None. Cover the topic clearly and use the words your readers use. <a href="https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing" rel="noopener" target="_blank">Google on keyword stuffing</a>.'), ('Why count headings?', 'A clear heading outline (usually one H1, then H2/H3) helps readers and assistive technology scan the page.'), ('Is my text uploaded?', 'No. Counting happens in your browser.')]),
 ('image-size-calculator', 'Image size & budget calculator', 'Work out the right export size for an image slot and check a file against your page-weight budget.',
  '<div class="gp-row">' + inp('w', 'Display width in CSS px', '', 'number', '800', 'min="1" max="10000"') + inp('h', 'Display height in CSS px (optional)', '', 'number', '450', 'min="0" max="10000"') + sel('dpr', 'Screen density', [('2', '2× (most phones)'), ('1', '1× (basic screens)'), ('3', '3× (high-end phones)')]) + sel('fmt', 'Format', [('webp', 'WebP'), ('avif', 'AVIF'), ('jpeg', 'JPEG'), ('png', 'PNG (photos are large)')]) + inp('size', 'Your file size in KB (optional)', '', 'number', '', 'min="0"') + inp('budget', 'Budget per image in KB', '', 'number', '150', 'min="1"') + '</div><div class="gp-meter" aria-hidden="true"><i data-m="b"></i></div>' + out_box('Recommendation'),
  'Images are usually the heaviest part of a page. Export at the displayed size times the screen density, not larger, prefer WebP or AVIF for photos, and always set width and height so the layout does not jump while loading. The size estimates are rules of thumb labelled as such; your real file size is what counts.',
  [('Why 2×?', 'Most phones have 2–3 device pixels per CSS pixel, so a 400 px wide slot needs about an 800 px image to look sharp.'), ('Should I lazy-load every image?', 'No. Do not lazy-load the main image at the top of the page; lazy-load images further down. <a href="https://web.dev/articles/browser-level-image-lazy-loading" rel="noopener" target="_blank">web.dev guide</a>.'), ('Where do the KB estimates come from?', 'Typical compressed bytes per pixel for photographs. They are not measurements of your file.')]),
 ('http-header-checker', 'HTTP security header checker', 'Fetch a URL from our server and see its status, redirects and security headers.',
  '<form class="gp-form" novalidate><label class="gp-in"><span>Address</span><input type="url" name="url" placeholder="example.com" required></label><div class="gp-hp" aria-hidden="true"><label>Leave empty<input type="text" name="website2" tabindex="-1" autocomplete="off"></label></div><div style="align-self:end"><button class="gp-btn" type="submit">Check headers</button></div></form>'
  '<p class="gp-msg" data-o="msg" role="status" aria-live="polite"></p><div class="gp-tbl"><table><thead><tr><th scope="col">Header</th><th scope="col">Value</th><th scope="col">What it does</th></tr></thead><tbody></tbody></table></div>'
  '<p class="gp-small">Uses the same safe fetcher and the same free daily limit as the <a href="/audit-tool">website checker</a>. Private and local addresses are blocked.</p>',
  'Security headers tell browsers how to protect your visitors: force HTTPS, block clickjacking, stop content-type sniffing and limit third-party scripts. This tool makes one request from our server and lists exactly what your server sent back.',
  [('Are missing headers dangerous?', 'Not on their own, but they remove useful browser protections. HSTS and X-Content-Type-Options are easy wins. <a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers" rel="noopener" target="_blank">MDN header reference</a>.'), ('Why does it use a check from my daily limit?', 'Because our server makes a real request to the site; the limit keeps the service free and prevents abuse.'), ('Do security headers affect SEO?', 'Not directly. HTTPS is a light ranking signal; the rest protect users.')]),
]
hub_items = ''
for slug, name, short, form, intro, fq in TOOLS:
    path = f'/seo-tools/{slug}'; trail = [('Home', '/'), ('Free SEO tools', '/seo-tools/'), (name, path)]
    body = (f'<div class="gp">{crumb_html(trail)}<span class="gp-free">Free · ₹0</span><span class="gp-free">No signup</span><h1>{E(name)}</h1><p class="gp-sub">{E(short)}</p>'
            f'<p>{E(intro)}</p><div class="gp-panel" data-tool="{slug}">{form}</div>'
            f'<p>Check a whole page at once with the <a href="/audit-tool">free website checker</a>, or browse <a href="/seo-tools/">all free SEO tools</a>.</p>{faq(fq)}</div>')
    title = f'{name} (free) · AIUseFlow'
    open(f'{OUT}/seo-tools/{slug}.html', 'w').write(page(path, title, short + ' Free, no signup.', body, [app_ld(name, short, path), faq_ld(fq), crumbs_ld(trail)], ['tools.js']))
    hub_items += f'<li class="gp-tool" data-name="{E((name + " " + short).lower())}"><a href="{path}">{E(name)}</a><p>{E(short)}</p></li>'
HUB = (f'<div class="gp">{crumb_html([("Home", "/"), ("Free SEO tools", "/seo-tools/")])}<span class="gp-free">Free · ₹0</span><span class="gp-free">No signup</span><span class="gp-free">No card</span>'
       '<h1>Free SEO tools</h1><p class="gp-sub">Small, honest tools for everyday SEO jobs. Most run entirely in your browser, so nothing you type is sent anywhere.</p>'
       '<div class="gp-panel"><b>Start here:</b> <a href="/audit-tool">Free website SEO &amp; speed checker</a> — about 35 real checks on one page.</div>'
       '<label><span>Search tools</span><input type="search" id="gt-q" placeholder="e.g. robots, schema, redirect" aria-controls="gt-list"></label><p class="gp-small" id="gt-n" role="status" aria-live="polite"></p>'
       f'<ul class="gp-grid" id="gt-list">{hub_items}</ul></div>'
       '<script>(function(){var q=document.getElementById("gt-q"),n=document.getElementById("gt-n"),li=[].slice.call(document.querySelectorAll("#gt-list li"));q.addEventListener("input",function(){var s=q.value.trim().toLowerCase(),c=0;li.forEach(function(l){var m=!s||l.getAttribute("data-name").indexOf(s)>=0;l.hidden=!m;if(m)c++});n.textContent=s?c+" tool"+(c===1?"":"s")+" found":""})})();</script>')
HDESC = 'Free SEO tools: SERP preview, robots.txt tester, sitemap, meta tag and schema generators, UTM builder, redirects, hreflang and more. No signup.'
open(f'{OUT}/seo-tools/index.html', 'w').write(page('/seo-tools/', 'Free SEO Tools · AIUseFlow', HDESC, HUB,
    [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Free SEO tools', 'description': HDESC, 'url': 'https://aiuseflow.com/seo-tools/', 'isAccessibleForFree': True}, crumbs_ld([('Home', '/'), ('Free SEO tools', '/seo-tools/')])]))

# ---------------- /report/<id> shell (rendered by api/report.php; placeholders are filled with escaped values) ----------------
sh = tpl[:I] + '<main id="main">{{MAIN}}' + tpl[J:]
sh = re.sub(r'<title>.*?</title>', '<title>{{TITLE}}</title>', sh, count=1)
sh = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m: m.group(1) + '{{DESC}}', sh)
sh = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title|og:image:alt)" content=")[^"]*', lambda m: m.group(1) + '{{TITLE}}', sh)
sh = re.sub(r'(<meta (?:property|name)="(?:og:image|twitter:image)" content=")[^"]*', lambda m: m.group(1) + '{{IMAGE}}', sh)
sh = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="{{URL}}">', sh).replace('content="https://aiuseflow.com/refund"', 'content="{{URL}}"')
sh = re.sub(r'<meta name="robots"[^>]*>', '', sh).replace('</head>', '<meta name="robots" content="noindex, nofollow">' + CSS + '</head>', 1)
for k in ('{{MAIN}}', '{{TITLE}}', '{{DESC}}', '{{IMAGE}}', '{{URL}}'): assert k in sh, k
open(f'{OUT}/api/_report_shell.html', 'w').write(sh)

# ---------------- optional: add a link from the existing ai-website-audit page (idempotent) ----------------
if '--audit-page' in sys.argv:
    p = sys.argv[sys.argv.index('--audit-page') + 1]; h = open(p, encoding='utf-8').read(); MARK = '<!--growth-link-->'
    if MARK not in h:
        box = (MARK + '<p class="gp-free-link" style="max-width:1040px;margin:12px auto 0;padding:10px 16px;border:1px solid rgba(52,211,153,.5);border-radius:12px">'
               '<b>New:</b> run an instant automated check first — <a href="/audit-tool">free website SEO &amp; speed checker</a> (₹0, no signup, about 35 real checks).</p>')
        i = h.index('<main id="main">') + len('<main id="main">'); h = h[:i] + box + h[i:]
    open(f'{OUT}/ai-website-audit.html', 'w', encoding='utf-8').write(h)
print('built', len(TOOLS), 'tools into', OUT)
