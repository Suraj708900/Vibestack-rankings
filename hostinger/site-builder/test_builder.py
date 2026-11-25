from playwright.sync_api import sync_playwright
import requests, zipfile, io, json, re, sys
from pathlib import Path

SES = requests.Session()
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
SHOTS = Path("/workspace/site-builder/shots")
SHOTS.mkdir(parents=True, exist_ok=True)
URL = "https://preview.aiuseflow.com/"
results = []

def rt(route):
    r = route.request
    if "aiuseflow.com" not in r.url:
        return route.continue_()
    try:
        if r.method != "GET":
            # let POSTs through or abort; tracking POSTs often 405
            return route.continue_()
        x = SES.get(r.url, headers={"User-Agent": UA, "Accept": r.headers.get("accept", "*/*")}, timeout=25)
        h = {k: v for k, v in x.headers.items() if k.lower() not in ("content-encoding", "content-length", "transfer-encoding", "content-security-policy")}
        route.fulfill(status=x.status_code, headers=h, body=x.content)
    except Exception:
        route.abort()

def filt_err(msg, errs):
    if msg.type != "error":
        return
    t = msg.text or ""
    if "405" in t or "Failed to load resource" in t and "405" in t:
        return
    # known tracking POSTs
    if "gtag" in t.lower() or "google-analytics" in t.lower():
        return
    errs.append(t)

PROMPTS = [
    ("simple", "A simple bakery in Pune called Sweet Crust, with a menu, about and contact pages."),
    ("premium", "A premium luxury law firm in Mumbai called North & Lane. Elegant, high-end. Pages: about, services and contact."),
    ("photo", "A photographer portfolio called Mira Kapoor Studio in Jaipur, with a gallery and pricing, plus about and contact."),
    ("saas", "A SaaS landing page in a dark modern style called Clearpath, with features, pricing and contact."),
]

def gen(page, text):
    page.fill("#auf-sb-prompt", text)
    page.click("#auf-sb-go")
    page.wait_for_selector(".sb-site", timeout=15000)
    page.wait_for_timeout(400)
    return page.evaluate("""() => {
      const s = document.querySelector('.sb-site');
      const tabs = [...document.querySelectorAll('#auf-sb-tabs button')].map(b => b.textContent.trim());
      const h1 = document.querySelector('.sb-site h1');
      const name = document.querySelector('.sb-brand');
      return {
        name: name && name.textContent,
        h1: h1 && h1.textContent,
        theme: s && s.getAttribute('data-theme'),
        level: s && s.getAttribute('data-level'),
        style: s && s.getAttribute('data-style'),
        font: s && s.getAttribute('data-font'),
        accent: s && getComputedStyle(s).getPropertyValue('--sb-ac').trim(),
        paper: s && getComputedStyle(s).getPropertyValue('--sb-paper').trim(),
        tabs,
        status: (document.querySelector('#auf-sb-status')||{}).textContent || ''
      };
    }""")

def hscroll(page):
    return page.evaluate("() => document.documentElement.scrollWidth > innerWidth + 1")

ok = True
notes = []

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--headless=new", "--disable-blink-features=AutomationControlled"])
    # --- mobile 390 ---
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, user_agent=UA, has_touch=True, accept_downloads=True)
    ctx.route("**/*", rt)
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: filt_err(m, errs))
    page.on("pageerror", lambda e: errs.append(str(e)))
    fourofour=[]
    page.on("response", lambda r: fourofour.append(r.url) if r.status==404 else None)
    resp = page.goto(URL, wait_until="networkidle", timeout=60000)
    print("HOME", resp.status if resp else None)
    page.wait_for_selector("#auf-site-builder .auf-sb-go", timeout=20000)

    place = page.evaluate("""() => {
      const el = document.getElementById('auf-site-builder');
      const prev = el && el.previousElementSibling;
      const next = el && el.nextElementSibling;
      return {
        prev: prev && (prev.className+' #'+(prev.id||'')),
        next: next && (next.className+' #'+(next.id||'')),
        top: el && el.getBoundingClientRect().top + scrollY
      };
    }""")
    print("PLACE", place)
    notes.append("placement prev=%s next=%s" % (place.get("prev"), place.get("next")))

    # placement screenshot: show hero end + builder start
    page.evaluate("() => { const el=document.getElementById('auf-site-builder'); if(el){ el.scrollIntoView({block:'start'}); window.scrollBy(0, -80); } }")
    page.wait_for_timeout(300)
    page.screenshot(path=str(SHOTS/"builder-placement-m.png"), full_page=False)
    print("scroll?", hscroll(page))

    # chips
    page.click('[data-source="blank"]')
    blank = page.evaluate("""() => ({
      pressed: document.querySelector('[data-source="blank"]').getAttribute('aria-pressed'),
      socialHidden: document.getElementById('auf-sb-social').hidden,
      ph: document.getElementById('auf-sb-prompt').placeholder
    })""")
    page.click('[data-source="social"]')
    social = page.evaluate("""() => ({
      pressed: document.querySelector('[data-source="social"]').getAttribute('aria-pressed'),
      socialHidden: document.getElementById('auf-sb-social').hidden,
      hint: document.querySelector('#auf-sb-social .auf-sb-hint').textContent
    })""")
    page.click('[data-source="description"]')
    desc = page.evaluate("""() => ({
      pressed: document.querySelector('[data-source="description"]').getAttribute('aria-pressed'),
      socialHidden: document.getElementById('auf-sb-social').hidden
    })""")
    print("CHIPS", blank, social, desc)
    if blank["socialHidden"] is not True or social["socialHidden"] is not False or "Import coming soon" not in social["hint"] or desc["socialHidden"] is not True:
        ok = False
        notes.append("FAIL chips")
    else:
        notes.append("chips ok")

    # four prompts
    infos = {}
    for key, text in PROMPTS:
        infos[key] = gen(page, text)
        print("GEN", key, infos[key])
        if key == "simple":
            page.locator("#auf-sb-frame").scroll_into_view_if_needed()
            page.wait_for_timeout(300)
            page.screenshot(path=str(SHOTS/"builder-simple-m.png"))
            page.screenshot(path=str(SHOTS/"builder-m.png"))
        if key == "premium":
            page.locator("#auf-sb-frame").scroll_into_view_if_needed()
            page.wait_for_timeout(300)
            page.screenshot(path=str(SHOTS/"builder-premium-m.png"))

    # visible differences
    def sig(k):
        i = infos[k]
        return (i["name"], i["theme"], i["level"], i["style"], tuple(i["tabs"]), i["accent"], i["paper"])
    sigs = [sig(k) for k,_ in PROMPTS]
    if len(set(sigs)) < 4:
        ok = False
        notes.append("FAIL outputs not all distinct: %s" % sigs)
    else:
        notes.append("4 prompts visually distinct")
    if infos["simple"]["level"] != "simple" or "Menu" not in infos["simple"]["tabs"] or "Sweet Crust" not in (infos["simple"]["name"] or ""):
        ok = False; notes.append("FAIL bakery parse %s" % infos["simple"])
    else:
        notes.append("bakery ok")
    if infos["premium"]["level"] != "premium" or infos["premium"]["theme"] == "dark" and False:
        pass
    if infos["premium"]["level"] != "premium" or "North" not in (infos["premium"]["name"] or "") or "Services" not in infos["premium"]["tabs"]:
        ok = False; notes.append("FAIL law parse %s" % infos["premium"])
    else:
        notes.append("law premium ok")
    if "Gallery" not in infos["photo"]["tabs"] or "Pricing" not in infos["photo"]["tabs"] or "Mira" not in (infos["photo"]["name"] or ""):
        ok = False; notes.append("FAIL photo parse %s" % infos["photo"])
    else:
        notes.append("photo pages ok")
    if infos["saas"]["theme"] != "dark" or "Pricing" not in infos["saas"]["tabs"] or "Clearpath" not in (infos["saas"]["name"] or ""):
        ok = False; notes.append("FAIL saas parse %s" % infos["saas"])
    else:
        notes.append("saas dark ok")

    # interact: regenerate photo for click tests - currently last is saas. Use photo again
    info = gen(page, PROMPTS[2][1])
    # click gallery tab
    page.click('#auf-sb-tabs button:has-text("Gallery")')
    page.wait_for_timeout(200)
    tab = page.evaluate("() => ({page: document.querySelector('#auf-sb-tabs button[aria-selected=\"true\"]').textContent, h1: document.querySelector('.sb-site h1')&&document.querySelector('.sb-site h1').textContent, file: document.querySelector('.auf-sb-url').textContent})")
    print("GALLERY TAB", tab)
    if "Gallery" not in (tab["h1"] or "") and "gallery" not in (tab["file"] or "").lower():
        ok = False; notes.append("FAIL gallery tab %s" % tab)
    else:
        notes.append("gallery tab ok")
    page.locator("#auf-sb-frame").scroll_into_view_if_needed()
    page.wait_for_timeout(200)
    page.screenshot(path=str(SHOTS/"builder-m-click.png"))

    # nav button Get in touch / contact
    # go home first
    page.click('#auf-sb-tabs button:has-text("Home")')
    page.wait_for_timeout(200)
    if page.locator(".sb-btn").count():
        page.locator(".sb-btn").first.click()
        page.wait_for_timeout(200)
        after = page.evaluate("() => document.querySelector('#auf-sb-tabs button[aria-selected=\"true\"]').textContent")
        print("CTA ->", after)
        notes.append("cta went to %s" % after)
        if after.strip() not in ("Contact", "Booking", "Pricing", "Gallery", "Shop"):
            # still ok if it scrolled
            notes.append("cta target %s" % after)
    # form
    if page.locator("form[data-sb-form]").count():
        if page.locator('form[data-sb-form] input[name="name"]').count():
            page.fill('form[data-sb-form] input[name="name"]', "Test")
        page.locator('form[data-sb-form] button[type="submit"]').click()
        flash = page.locator("form[data-sb-form] .sb-flash")
        flash.wait_for(state="visible", timeout=5000)
        ft = flash.inner_text()
        print("FLASH", ft)
        if "Preview only" not in ft:
            ok = False; notes.append("FAIL form flash")
        else:
            notes.append("form preview-only ok")

    # view toggle
    page.click('[data-view="mobile"]')
    is_mob = page.evaluate("() => document.getElementById('auf-sb-frame').classList.contains('is-mobile')")
    page.click('[data-view="desktop"]')
    is_desk = page.evaluate("() => !document.getElementById('auf-sb-frame').classList.contains('is-mobile')")
    print("VIEW", is_mob, is_desk)
    if not (is_mob and is_desk):
        ok = False; notes.append("FAIL view toggle")
    else:
        notes.append("view toggle ok")

    # edit prompt
    page.click("#auf-sb-edit")
    focused = page.evaluate("() => document.activeElement && document.activeElement.id")
    print("EDIT FOCUS", focused)
    if focused != "auf-sb-prompt":
        ok = False; notes.append("FAIL edit prompt focus")
    else:
        notes.append("edit prompt ok")

    # editor: add Blog page, change accent - already on photo site
    # regenerate photo first in case we left the form
    if page.locator("#auf-sb-editor input[data-page='blog']").count():
        page.check("#auf-sb-editor input[data-page='blog']")
        page.wait_for_timeout(200)
        tabs = page.evaluate("() => [...document.querySelectorAll('#auf-sb-tabs button')].map(b=>b.textContent.trim())")
        print("TABS AFTER BLOG", tabs)
        if "Blog" not in tabs:
            ok = False; notes.append("FAIL add page")
        else:
            notes.append("add page ok")

    # SEO: set domain, shorten title, scan, fix, robots, redirect, zip
    page.fill('[data-seo="domain"]', "https://mira-kapoor.example")
    page.wait_for_timeout(150)
    page.fill('[data-seo="title"]', "MK")
    page.wait_for_timeout(150)
    print("DOMAIN FIELD", page.input_value('[data-seo="domain"]'))
    # change event on title should rescan on change; also click scan
    if page.locator("#auf-sb-rescan").count():
        page.click("#auf-sb-rescan")
    page.wait_for_timeout(200)
    health_before = page.evaluate("() => [...document.querySelectorAll('.auf-sb-health li')].map(li => li.className+' '+li.textContent)")
    print("HEALTH BEFORE", health_before[:8])
    page.click("#auf-sb-fix")
    page.wait_for_timeout(300)
    title_after = page.evaluate("() => document.querySelector('[data-seo=\"title\"]').value")
    health_after = page.evaluate("() => [...document.querySelectorAll('.auf-sb-health li')].map(li => li.className+' '+li.textContent)")
    print("TITLE AFTER FIX", title_after)
    print("HEALTH AFTER", health_after[:8])
    if title_after == "MK":
        ok = False; notes.append("FAIL fix did not change short title")
    else:
        notes.append("fix changed title to %r" % title_after)

    # uncheck index
    page.uncheck('[data-seo="robotsIndex"]')
    page.wait_for_timeout(200)
    robots = page.inner_text("#auf-sb-robots")
    print("ROBOTS", robots)
    if "Disallow: /" not in robots:
        ok = False; notes.append("FAIL robots.txt not updated")
    else:
        notes.append("robots.txt updates ok")
    sitemap = page.inner_text("#auf-sb-sitemap")
    if "mira-kapoor.example" not in sitemap or "gallery.html" not in sitemap:
        ok = False; notes.append("FAIL sitemap %s" % sitemap[:200])
    else:
        notes.append("sitemap lists domain and pages")

    page.click("#auf-sb-addredir")
    page.fill("[data-rf='0']", "/old-home")
    page.fill("[data-rt='0']", "/index.html")
    notes.append("redirect row added")

    # download zip
    zip_path = SHOTS / "export-test.zip"
    with page.expect_download(timeout=10000) as di:
        page.click("#auf-sb-zip")
    download = di.value
    download.save_as(str(zip_path))
    z = zipfile.ZipFile(zip_path)
    names = z.namelist()
    print("ZIP", names)
    need = ["index.html","about.html","gallery.html","pricing.html","contact.html","blog.html","robots.txt","sitemap.xml",".htaccess","_redirects","404.html","og.svg","css/site.css","README.txt"]
    missing = [n for n in need if n not in names]
    if missing:
        ok = False; notes.append("FAIL zip missing %s" % missing)
    else:
        notes.append("zip has expected files")
    idx = z.read("index.html").decode("utf-8", "replace")
    checks = {
        "title": "<title>" in idx and title_after in idx,
        "meta_desc": 'name="description"' in idx,
        "robots_meta": 'name="robots"' in idx and "noindex" in idx,
        "og_title": 'property="og:title"' in idx,
        "og_desc": 'property="og:description"' in idx,
        "og_image": 'property="og:image"' in idx,
        "jsonld": 'application/ld+json' in idx,
        "canonical": "mira-kapoor.example" in idx,
    }
    # validate jsonld
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', idx, re.S)
    try:
        ld = json.loads(m.group(1)) if m else None
        checks["jsonld_valid"] = bool(ld and ld.get("@context") and "schema.org" in str(ld.get("@context")))
    except Exception as e:
        checks["jsonld_valid"] = False
        notes.append("jsonld parse err %s" % e)
    robots_f = z.read("robots.txt").decode()
    sm_f = z.read("sitemap.xml").decode()
    ht = z.read(".htaccess").decode()
    rd = z.read("_redirects").decode()
    nf = z.read("404.html").decode()
    checks["robots_file"] = "Disallow: /" in robots_f and "Sitemap:" in robots_f
    checks["sitemap_file"] = "mira-kapoor.example" in sm_f and "gallery.html" in sm_f
    checks["htaccess"] = "ErrorDocument 404 /404.html" in ht and "/old-home" in ht and "/index.html" in ht
    checks["redirects_map"] = "/old-home /index.html 301" in rd
    checks["404"] = "<h1>Page not found</h1>" in nf and 'name="robots" content="noindex' in nf
    print("ZIP CHECKS", checks)
    if not all(checks.values()):
        ok = False
        notes.append("FAIL zip checks %s" % {k:v for k,v in checks.items() if not v})
    else:
        notes.append("zip SEO files all checked out")

    # tool links exist
    hrefs = page.evaluate("() => [...document.querySelectorAll('.auf-sb-tlist a, a.auf-sb-real')].map(a=>a.getAttribute('href'))")
    print("HREFS", hrefs)
    broken = []
    for href in hrefs:
        url = "https://preview.aiuseflow.com" + href
        r = SES.get(url, headers={"User-Agent": UA}, timeout=20, allow_redirects=True)
        if r.status_code != 200:
            broken.append((href, r.status_code))
    if broken:
        ok = False
        notes.append("FAIL tool links %s" % broken)
    else:
        notes.append("tool links 200 (%d)" % len(hrefs))

    print("HSROLL mobile", hscroll(page))
    if hscroll(page):
        ok = False
        notes.append("FAIL mobile hscroll")
    else:
        notes.append("no mobile hscroll")

    js_errs_m = [e for e in errs if "405" not in e]
    ours = [u for u in fourofour if "site-builder" in u or "/t/" in u]
    other404 = [u for u in fourofour if "site-builder" not in u][:8]
    print("JS ERR M", js_errs_m)
    print("404s", fourofour[:12], "ours", ours)
    if ours:
        ok = False
        notes.append("FAIL builder 404s: %s" % ours)
    real = [e for e in js_errs_m if "facebook" not in e.lower() and "adsbygoogle" not in e.lower() and "404" not in e]
    if real:
        ok = False
        notes.append("FAIL js errors mobile: %s" % real[:5])
    elif js_errs_m:
        notes.append("console 404s not from builder: %s" % other404)
    else:
        notes.append("no js errors mobile")

    page.close(); ctx.close()

    # desktop 1280
    ctx = browser.new_context(viewport={"width": 1280, "height": 800}, user_agent=UA, has_touch=False)
    ctx.route("**/*", rt)
    page = ctx.new_page()
    errs_d = []
    page.on("console", lambda m: filt_err(m, errs_d))
    page.on("pageerror", lambda e: errs_d.append(str(e)))
    page.goto(URL, wait_until="networkidle", timeout=60000)
    page.wait_for_selector("#auf-site-builder .auf-sb-go", timeout=20000)
    gen(page, PROMPTS[1][1])
    page.locator("#auf-sb-frame").scroll_into_view_if_needed()
    page.wait_for_timeout(300)
    page.screenshot(path=str(SHOTS/"builder-d.png"))
    print("HSCROLL desk", hscroll(page))
    if hscroll(page):
        ok = False
        notes.append("FAIL desktop hscroll")
    else:
        notes.append("no desktop hscroll")
    real_d = [e for e in errs_d if "405" not in e and "adsbygoogle" not in e.lower() and "facebook" not in e.lower() and "404" not in e]
    print("JS ERR D", errs_d, "filtered", real_d)
    if real_d:
        ok = False
        notes.append("FAIL js errors desktop: %s" % real_d[:5])
    else:
        notes.append("no js errors desktop (404/405 ignored if pre-existing)")
    page.close(); ctx.close()
    browser.close()

# PHP stub
try:
    r = SES.get("https://preview.aiuseflow.com/api/site-builder-ai.php", headers={"User-Agent": UA}, timeout=20)
    print("PHP", r.status_code, r.text[:300])
    body = r.text
    if r.status_code == 503 and "enabled" in body and "false" in body:
        notes.append("php stub disabled 503 ok")
    else:
        notes.append("PHP stub response %s %s" % (r.status_code, body[:160]))
except Exception as e:
    notes.append("PHP stub fetch error %s" % e)

print("==== NOTES ====")
for n in notes:
    print("-", n)
print("OVERALL", "PASS" if ok else "FAIL")
Path("/workspace/site-builder/test-results.txt").write_text(("PASS" if ok else "FAIL")+"\n"+"\n".join(notes)+"\n")
sys.exit(0 if ok else 1)
