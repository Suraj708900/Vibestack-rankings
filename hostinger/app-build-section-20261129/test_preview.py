#!/usr/bin/env python3
"""Playwright checks for the preview-only app-build section at 390 and 1280."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

SHOT = Path("/workspace/app-build-section/shots")
SHOT.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
URL = "https://preview.aiuseflow.com/"
ORIGIN = "https://127.0.0.1:18443"
HOST = "preview.aiuseflow.com"
CHROME = "/usr/bin/google-chrome"
RESULTS = []

import urllib3, requests
urllib3.disable_warnings()
SES = requests.Session()
SES.verify = False
SES.headers.update({"User-Agent": UA, "Host": HOST})

def rt(route):
    r = route.request
    if "preview.aiuseflow.com" not in r.url and "aiuseflow.com" not in r.url:
        return route.continue_()
    try:
        url = r.url.replace("https://preview.aiuseflow.com", ORIGIN).replace("http://preview.aiuseflow.com", ORIGIN)
        url = url.replace("https://aiuseflow.com", ORIGIN).replace("http://aiuseflow.com", ORIGIN)
        host = "preview.aiuseflow.com" if "preview.aiuseflow.com" in r.url else "aiuseflow.com"
        headers = {k: v for k, v in r.headers.items() if k.lower() not in ("host", "content-length")}
        headers["Host"] = host
        x = SES.request(r.method, url, data=r.post_data_buffer if r.method == "POST" else None, headers=headers, timeout=25)
        h = {k: v for k, v in x.headers.items() if k.lower() not in ("content-encoding", "content-length", "transfer-encoding", "content-security-policy")}
        route.fulfill(status=x.status_code, headers=h, body=x.content)
    except Exception as e:
        print("ROUTE_FAIL", r.url[:80], type(e).__name__, e)
        route.abort()

def rec(name, ok, detail=""):
    RESULTS.append((name, "PASS" if ok else "FAIL", detail))
    print(("PASS" if ok else "FAIL"), name, detail)

def dismiss(page):
    for sel in [
        'button:has-text("Essential only")',
        'button:has-text("Allow optional cookies")',
        '[aria-label="Essential only"]',
        'button:has-text("Accept")',
    ]:
        loc = page.locator(sel)
        if loc.count():
            try:
                loc.first.click(timeout=1500)
                page.wait_for_timeout(250)
                return sel
            except Exception:
                pass
    return None

def layout_info(page):
    return page.evaluate("""() => {
      const sec = document.querySelector('#auf-app-build');
      if (!sec) return {missing:true};
      const r = sec.getBoundingClientRect();
      const s = getComputedStyle(sec);
      const cards = [...sec.querySelectorAll('.auf-ab-card')].map(c => {
        const cr = c.getBoundingClientRect();
        return {w: Math.round(cr.width), h: Math.round(cr.height), t: Math.round(cr.top), l: Math.round(cr.left)};
      });
      const cta = sec.querySelector('.auf-ab-cta');
      const ctaR = cta ? cta.getBoundingClientRect() : null;
      const overflowX = document.documentElement.scrollWidth - document.documentElement.clientWidth;
      const bodyOverflow = document.body.scrollWidth - document.body.clientWidth;
      const klap = document.querySelector('#featured-klap');
      const work = document.querySelector('.auf-work');
      const sol = document.querySelector('#ai-solutions-business');
      const docTop = (el) => el ? Math.round(el.getBoundingClientRect().top + window.scrollY) : null;
      return {
        missing: false,
        w: Math.round(r.width), h: Math.round(r.height),
        op: s.opacity, vis: s.visibility, disp: s.display,
        overflowHidden: s.overflow,
        cards, cardCount: cards.length,
        cta: cta ? {href: cta.getAttribute('href'), text: (cta.textContent||'').trim(),
                    w: Math.round(ctaR.width), h: Math.round(ctaR.height)} : null,
        title: (sec.querySelector('#auf-ab-title')||{}).textContent || '',
        label: (sec.querySelector('.auf-ab-gallery-label')||{}).textContent || '',
        note: (sec.querySelector('.auf-ab-gallery-note')||{}).textContent || '',
        types: [...sec.querySelectorAll('.auf-ab-cap h3')].map(e => e.textContent.trim()),
        sampleCaps: [...sec.querySelectorAll('.auf-ab-cap p')].map(e => e.textContent.trim()),
        overflowX, bodyOverflow,
        order: {sol: docTop(sol), klap: docTop(klap), ab: docTop(sec), work: docTop(work)},
        textHasPrice: /₹|\\$\\s*\\d/.test(sec.innerText||''),
        text: (sec.innerText||'').slice(0, 400)
      };
    }""")

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=CHROME,
        args=["--headless=new", "--disable-blink-features=AutomationControlled"],
    )
    for w, h, tag in [(390, 844, "m"), (1280, 800, "d")]:
        ctx = browser.new_context(
            viewport={"width": w, "height": h},
            user_agent=UA,
            has_touch=(w == 390),
            ignore_https_errors=True,
        )
        ctx.route("**/*", rt)
        page = ctx.new_page()
        cons = []
        page.on("console", lambda m: cons.append({"type": m.type, "text": m.text}) if m.type in ("error", "warning") else None)
        page.on("pageerror", lambda e: cons.append({"type": "pageerror", "text": str(e)}))
        failed = []
        http_bad = []
        page.on("requestfailed", lambda r: failed.append({"url": r.url, "err": r.failure}) if "preview.aiuseflow.com" in r.url else None)
        page.on("response", lambda r: http_bad.append({"status": r.status, "url": r.url}) if (r.status >= 400 and "aiuseflow.com" in r.url) else None)

        resp = page.goto(URL, wait_until="load", timeout=45000)
        rec(f"{tag} status", bool(resp) and resp.status == 200, str(resp.status if resp else None))
        rec(f"{tag} noindex header", "noindex" in (resp.headers.get("x-robots-tag") or "").lower(), str(resp.headers.get("x-robots-tag")))
        robots = page.locator('meta[name="robots"]').first.get_attribute("content") if page.locator('meta[name="robots"]').count() else None
        rec(f"{tag} noindex meta", robots is not None and "noindex" in robots, str(robots))
        rec(f"{tag} adsense meta", page.locator('meta[name="google-adsense-account"]').get_attribute("content") == "ca-pub-5844991183992728")
        rec(f"{tag} bing meta", page.locator('meta[name="msvalidate.01"]').get_attribute("content") == "8B2EBE938D4C8508A6C5F6930240B19B")
        rec(f"{tag} consent.js", page.evaluate("() => !!document.querySelector('script[src*=\"consent.js\"]')"))
        rec(f"{tag} css linked", page.evaluate("() => !!document.querySelector('link[href*=\"app-build-c18210923b0b.css\"]')"))

        page.wait_for_selector("#auf-app-build", timeout=20000)
        page.wait_for_timeout(800)
        dismissed = dismiss(page)
        if dismissed:
            print(f"{tag} dismissed consent via {dismissed}")
        page.wait_for_timeout(300)

        # css actually applied (computed border-radius from our stylesheet)
        css_ok = page.evaluate("""() => {
          const sec = document.querySelector('#auf-app-build');
          if (!sec) return null;
          const s = getComputedStyle(sec);
          return {radius: s.borderRadius, bg: s.backgroundColor, display: s.display};
        }""")
        rec(f"{tag} css applied", css_ok and css_ok.get("display") != "none" and "20px" in (css_ok.get("radius") or ""), json.dumps(css_ok))

        page.evaluate("() => { const e=document.querySelector('#auf-app-build'); if(e) e.scrollIntoView({block:'start'}); }")
        page.wait_for_timeout(250)
        info = layout_info(page)
        rec(f"{tag} section present", not info.get("missing") and info.get("h", 0) > 200 and info.get("w", 0) > 280, json.dumps({k: info.get(k) for k in ("w","h","op","vis","disp")}))
        rec(f"{tag} 6 templates", info.get("cardCount") == 6 and info.get("types") == ["Restaurant","Clinic","Coaching institute","Salon","Local shop","Portfolio"], json.dumps(info.get("types")))
        rec(f"{tag} sample labels", info.get("label","").strip() == "Sample templates" and all(x == "Sample template" for x in (info.get("sampleCaps") or [])), json.dumps({"label": info.get("label"), "caps": info.get("sampleCaps")}))
        rec(f"{tag} not client work note", "not client work" in (info.get("note") or "").lower(), info.get("note"))
        rec(f"{tag} no pricing in section", not info.get("textHasPrice"), info.get("text","")[:200])
        cta = info.get("cta") or {}
        rec(f"{tag} Get a quote mailto", (cta.get("text") == "Get a quote") and (cta.get("href") or "").startswith("mailto:contact@aiuseflow.com") and cta.get("h", 0) >= 44, json.dumps(cta))
        rec(f"{tag} no horizontal overflow", info.get("overflowX", 99) <= 2 and info.get("bodyOverflow", 99) <= 2, json.dumps({"overflowX": info.get("overflowX"), "bodyOverflow": info.get("bodyOverflow")}))
        order = info.get("order") or {}
        rec(f"{tag} order sol < klap < section < work",
            all(order.get(k) is not None for k in ("sol","klap","ab","work")) and order["sol"] < order["klap"] < order["ab"] < order["work"],
            json.dumps(order))
        # cards have positive size and stay inside viewport width
        cards_ok = info.get("cards") and all(c["w"] > 140 and c["h"] > 160 and c["l"] >= -1 and c["l"] + c["w"] <= w + 2 for c in info["cards"])
        rec(f"{tag} cards fit viewport", bool(cards_ok), json.dumps(info.get("cards")))
        if w == 390:
            # one column: tops strictly increasing, lefts roughly equal
            cards = info.get("cards") or []
            one_col = len(cards) == 6 and all(cards[i]["t"] < cards[i+1]["t"] - 20 for i in range(5))
            rec(f"{tag} one-column grid", one_col, json.dumps([c["t"] for c in cards]))
        if w == 1280:
            cards = info.get("cards") or []
            # 3 columns: first three share similar top
            three = len(cards) == 6 and max(c["t"] for c in cards[:3]) - min(c["t"] for c in cards[:3]) < 8 and cards[3]["t"] > cards[0]["t"] + 40
            rec(f"{tag} three-column grid", three, json.dumps([{"t":c["t"],"l":c["l"]} for c in cards]))

        # screenshots: section in view, and a full-page crop of the section
        page.screenshot(path=str(SHOT / f"home-{tag}-section.png"))
        sec = page.locator("#auf-app-build")
        sec.screenshot(path=str(SHOT / f"home-{tag}-section-only.png"))
        page.evaluate("() => scrollTo(0,0)")
        page.wait_for_timeout(150)
        page.screenshot(path=str(SHOT / f"home-{tag}-top.png"))

        # console / HTTP: allow only the known pre-existing AI Solutions 404
        known_404 = "business-lead.php"
        unexpected_http = [x for x in http_bad if known_404 not in x["url"] and "favicon" not in x["url"]]
        rec(f"{tag} no new 4xx/5xx assets", len(unexpected_http) == 0, json.dumps(http_bad[:8]))
        errors = [c for c in cons if c["type"] in ("error", "pageerror")]
        # Generic "Failed to load resource: 404" is expected from the pre-existing business-lead.php call
        unexpected_cons = [c for c in errors if known_404 not in (c.get("text") or "").lower() and "failed to load resource" not in (c.get("text") or "").lower()]
        rec(f"{tag} no new console errors", len(unexpected_cons) == 0, json.dumps({"console": errors[:8], "http_bad": http_bad[:8]}))
        if failed:
            rec(f"{tag} no failed preview assets", False, json.dumps(failed[:8]))
        else:
            rec(f"{tag} no failed preview assets", True, "")

        # portfolio heading must stay light on the dark preview
        port = page.evaluate("""() => {
          const h = document.querySelector('.abp-port h4');
          if (!h) return null;
          const s = getComputedStyle(h);
          const parse = (c) => c.match(/\d+/g).map(Number);
          const [r,g,b] = parse(s.color);
          return {color:s.color, fill:s.webkitTextFillColor, lum: 0.2126*r + 0.7152*g + 0.0722*b};
        }""")
        rec(f"{tag} portfolio heading contrast", bool(port) and port["lum"] > 160, json.dumps(port))
        ctx.close()
    browser.close()

fails = [r for r in RESULTS if r[1] == "FAIL"]
print("\n==== SUMMARY ====")
for n, st, d in RESULTS:
    print(f"{st:4} {n}")
print(f"TOTAL {len(RESULTS)}  FAIL {len(fails)}")
Path("/workspace/app-build-section/shots/test-results.json").write_text(json.dumps(RESULTS, indent=2), encoding="utf-8")
raise SystemExit(1 if fails else 0)
