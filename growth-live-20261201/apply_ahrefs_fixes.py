#!/usr/bin/env python3
"""Apply Ahrefs Site Audit fixes on live public_html copies.

Does not edit /t/ or /tools/ HTML (title/meta/schema left to the other worker).
Use --dry-run first. Backs up every written file when not dry-run.
"""
from __future__ import annotations

import argparse
import html as htmllib
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

PH = Path("/home/u788467405/domains/aiuseflow.com/public_html")
BACKUP_ROOT = Path("/home/u788467405/backups")
STAMP = datetime.now().strftime("%Y%m%d-%H%M")
DEFAULT_OG = "https://aiuseflow.com/img/og-default.png"
SKIP_DIRS = {
    "preview", "_data", "_bak", "bot", "node_modules", "assets", "admin",
    "public_html", ".private", "t", "tools",
}
SKIP_NAMES = {
    "404.html", "admin-promos.html", "admin-orders.html", "admin-stats.html",
    "admin-submissions.html", "google90f201efb6ea8dc1.html",
}
SKIP_NOINDEX_PREFIXES = ("affiliate/dashboard", "affiliate/index", "order-status")

# Trimmed to <=156 chars; shortened existing copy only, no new claims.
LONG_META = {
    "advertise.html": (
        "Advertise your AI tool on AIUseFlow: featured listings, category slots, homepage and newsletter placements. Rankings are never sold; sponsored listings are always labeled.",
        "Advertise on AIUseFlow: featured listings, category slots, homepage and newsletter placements. Rankings are never sold; sponsored listings are labeled.",
    ),
    "ai-trading-flow.html": (
        "AI Trading Flow: an educational paper-trading terminal with simulated prices, a rule-based AI Coach and a step-by-step trading flow. Virtual money only. Not investment advice.",
        "AI Trading Flow: educational paper-trading with simulated prices, a rule-based AI Coach and a step-by-step flow. Virtual money only. Not investment advice.",
    ),
    "blog/find-the-best-ai-for-you-chat.html": (
        "Find the best AI for you by direct chat: a copy-paste prompt that makes any chatbot recommend tools for your task and budget, where to chat free, how to check it.",
        "Find the best AI for you: a copy-paste prompt that makes any chatbot recommend tools for your task and budget, where to chat free, and how to check it.",
    ),
    "blog/ubersuggest-pricing.html": (
        "Ubersuggest pricing from the official page: three paid tiers (US$29 to US$99 a month in the US), limits per plan, lifetime vs monthly, the 7-day trial and add-ons.",
        "Ubersuggest pricing from the official page: three paid US tiers (US$29–US$99 a month), limits per plan, lifetime vs monthly, the 7-day trial and add-ons.",
    ),
    "blog/how-to-trade-stock-market-with-ai.html": (
        "How to use AI for stock market trading safely: screening, sentiment, backtesting and algo trading, free tools like TradingView and Screener.in, SEBI rules and scam warnings.",
        "How to use AI for stock trading safely: screening, sentiment, backtesting and algo trading, TradingView, Screener.in, SEBI rules and scam warnings.",
    ),
    "blog/lovable-alternatives.html": (
        "Lovable.dev alternatives compared: Bolt, Replit, v0, Base44, Google AI Studio and Cursor. Who each suits, code ownership, and when Lovable is still the best pick.",
        "Lovable.dev alternatives: Bolt, Replit, v0, Base44, Google AI Studio and Cursor. Who each suits, code ownership, and when Lovable is still the best pick.",
    ),
    "categories/index.html": (
        "Browse AI tools by category: coding agents, app builders, chatbots, models, image, video, voice & audio, writing, research, productivity, marketing, design, automation, presentations, education and business.",
        "Browse AI tools by category: coding agents, app builders, chatbots, models, image, video, voice, writing, research, marketing, design, automation and more.",
    ),
}

REDIR_HREFS = [
    # (pattern, replacement) — only exact path targets that 301
    (r'href="/refund.html"', 'href="/refund"'),
    (r"href='/refund.html'", "href='/refund'"),
    (r'href="/privacy.html"', 'href="/privacy"'),
    (r"href='/privacy.html'", "href='/privacy'"),
    (r'href="/terms.html"', 'href="/terms"'),
    (r"href='/terms.html'", "href='/terms'"),
    (r'href="/disclaimer.html"', 'href="/disclaimer"'),
    (r"href='/disclaimer.html'", "href='/disclaimer'"),
    (r'href="/login.html"', 'href="/login"'),
    (r"href='/login.html'", "href='/login'"),
    (r'href="/signup.html"', 'href="/signup"'),
    (r"href='/signup.html'", "href='/signup'"),
    (r'href="/account.html"', 'href="/account"'),
    (r"href='/account.html'", "href='/account'"),
    (r'href="https://www.aiuseflow.com/', 'href="https://aiuseflow.com/'),
    (r"href='https://www.aiuseflow.com/", "href='https://aiuseflow.com/"),
    (r'href="http://aiuseflow.com/', 'href="https://aiuseflow.com/'),
    (r"href='http://aiuseflow.com/", "href='https://aiuseflow.com/"),
    (r'href="http://www.aiuseflow.com/', 'href="https://aiuseflow.com/'),
    (r"href='http://www.aiuseflow.com/", "href='https://aiuseflow.com/"),
]

JSONLD_RE = re.compile(
    r'(<script type=["\']application/ld\+json["\']>)(.*?)(</script>)',
    re.I | re.S,
)
CANON_RE = re.compile(
    r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)["\']',
    re.I,
)
CANON_RE2 = re.compile(
    r'<link\b[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\']canonical["\']',
    re.I,
)
TITLE_RE = re.compile(r"<title>([^<]+)</title>", re.I)
DESC_RE = re.compile(
    r'<meta\b[^>]*name=["\']description["\'][^>]*content=["\']([^"\']*)["\']',
    re.I,
)
DESC_RE2 = re.compile(
    r'<meta\b[^>]*content=["\']([^"\']*)["\'][^>]*name=["\']description["\']',
    re.I,
)
ROBOTS_RE = re.compile(
    r'<meta\b[^>]*name=["\']robots["\'][^>]*content=["\']([^"\']+)["\']',
    re.I,
)


def log(msg: str) -> None:
    print(msg, flush=True)


def meta_len_ok() -> None:
    for path, (old, new) in LONG_META.items():
        if len(new) > 156 or len(new) < 110:
            raise SystemExit(f"bad trim length {len(new)} for {path}")
        if len(old) <= 160:
            raise SystemExit(f"old meta not long? {path} {len(old)}")


def page_url(rel: Path, html: str) -> str:
    m = CANON_RE.search(html) or CANON_RE2.search(html)
    if m:
        return m.group(1).strip()
    s = rel.as_posix()
    if s.endswith("/index.html"):
        s = s[: -len("index.html")]
        return "https://aiuseflow.com/" + s
    if s == "index.html":
        return "https://aiuseflow.com/"
    return "https://aiuseflow.com/" + s


def attr_escape(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def get_title(html: str) -> str:
    m = TITLE_RE.search(html)
    return htmllib.unescape(m.group(1).strip()) if m else ""


def get_desc(html: str) -> str:
    m = DESC_RE.search(html) or DESC_RE2.search(html)
    return htmllib.unescape(m.group(1).strip()) if m else ""


def has_meta_prop(html: str, prop: str) -> bool:
    return bool(re.search(
        rf'<meta\b[^>]*property=["\']{re.escape(prop)}["\']', html, re.I
    ))


def has_meta_name(html: str, name: str) -> bool:
    return bool(re.search(
        rf'<meta\b[^>]*name=["\']{re.escape(name)}["\']', html, re.I
    ))


def is_noindex(html: str) -> bool:
    m = ROBOTS_RE.search(html)
    if not m:
        return False
    return "noindex" in m.group(1).lower()


def public_html_files():
    for p in PH.rglob("*.html"):
        rel = p.relative_to(PH)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if rel.parts and str(rel.parts[0]).startswith("."):
            continue
        if rel.name in SKIP_NAMES or rel.name.startswith("google") or rel.name.startswith("admin"):
            continue
        yield p, rel


def backup_file(rel: Path, bak_dir: Path) -> None:
    dest = bak_dir / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        shutil.copy2(PH / rel, dest)


def write_file(rel: Path, text: str, dry: bool, bak_dir: Path, changed: list) -> None:
    if dry:
        changed.append(str(rel))
        return
    backup_file(rel, bak_dir)
    path = PH / rel
    path.write_text(text, encoding="utf-8")
    changed.append(str(rel))


def fix_sitemap(dry: bool, bak_dir: Path, changed: list, notes: list) -> None:
    path = PH / "sitemap.xml"
    raw = path.read_text(encoding="utf-8")
    # Only drop URLs that already appear in tools-sitemap.xml (the 53 utility pages)
    # plus the Google verification file. Keep ranked /tools/*.html that are not
    # in tools-sitemap.xml.
    ts_raw = (PH / "tools-sitemap.xml").read_text(encoding="utf-8")
    in_tools_sitemap = set(re.findall(r"<loc>([^<]+)</loc>", ts_raw))
    def drop(m: re.Match) -> str:
        block = m.group(0)
        loc = re.search(r"<loc>([^<]+)</loc>", block)
        if not loc:
            return block
        url = loc.group(1).strip()
        if "google90f201efb6ea8dc1.html" in url:
            notes.append(f"sitemap drop orphan verification {url}")
            return ""
        if url in in_tools_sitemap:
            notes.append(f"sitemap drop overlap {url}")
            return ""
        return block

    new = re.sub(r"<url>\s*<loc>[^<]+</loc>\s*(?:<lastmod>[^<]*</lastmod>\s*)?</url>\s*", drop, raw)
    # tidy leftover blank lines (max 2)
    new = re.sub(r"\n{3,}", "\n\n", new)
    if new == raw:
        notes.append("sitemap.xml unchanged (no matching /tools/ or google verification entries?)")
        return
    dropped_tools = sum(1 for n in notes if n.startswith("sitemap drop overlap"))
    dropped_google = sum(1 for n in notes if "verification" in n)
    notes.append(f"sitemap.xml removed {dropped_tools} /tools/ URLs and {dropped_google} verification URL")
    write_file(Path("sitemap.xml"), new, dry, bak_dir, changed)


def fix_robots(dry: bool, bak_dir: Path, changed: list, notes: list) -> None:
    path = PH / "robots.txt"
    raw = path.read_text(encoding="utf-8")
    line = "Sitemap: https://aiuseflow.com/tools-sitemap.xml"
    if any(ln.strip() == line for ln in raw.splitlines()):
        notes.append("robots.txt already lists tools-sitemap.xml")
        return
    # Insert after sitemap-tools.xml line if present, else after sitemap.xml
    if "Sitemap: https://aiuseflow.com/sitemap-tools.xml" in raw:
        new = raw.replace(
            "Sitemap: https://aiuseflow.com/sitemap-tools.xml",
            "Sitemap: https://aiuseflow.com/sitemap-tools.xml\n" + line,
            1,
        )
    elif "Sitemap: https://aiuseflow.com/sitemap.xml" in raw:
        new = raw.replace(
            "Sitemap: https://aiuseflow.com/sitemap.xml",
            "Sitemap: https://aiuseflow.com/sitemap.xml\n" + line,
            1,
        )
    else:
        new = raw.rstrip() + "\n" + line + "\n"
    write_file(Path("robots.txt"), new, dry, bak_dir, changed)
    notes.append("robots.txt restored tools-sitemap.xml")


def replace_meta_content(html: str, old: str, new: str) -> tuple[str, int]:
    """Replace exact description string in meta/og/twitter content attrs (escaped or raw)."""
    variants = {old, attr_escape(old), old.replace("&", "&amp;")}
    # also the raw file may already use &amp; in 'voice & audio'
    n = 0
    for o in list(variants):
        if o in html:
            html = html.replace(o, new)
            n += html.count(new) and 1
    # more precise: count how many times old appeared
    return html, n


def fix_long_metas(dry: bool, bak_dir: Path, changed: list, notes: list) -> None:
    for rel_s, (old, new) in LONG_META.items():
        path = PH / rel_s
        if not path.exists():
            notes.append(f"LONG missing file {rel_s}")
            continue
        html = path.read_text(encoding="utf-8")
        if new in html and old not in html and attr_escape(old) not in html:
            notes.append(f"LONG already trimmed {rel_s}")
            continue
        if old not in html and attr_escape(old) not in html and old.replace("&", "&amp;") not in html:
            # show current desc
            cur = get_desc(html)
            notes.append(f"LONG exact text not found {rel_s} current_len={len(cur)}")
            continue
        html2 = html.replace(old, new)
        html2 = html2.replace(attr_escape(old), attr_escape(new))
        html2 = html2.replace(old.replace("&", "&amp;"), new.replace("&", "&amp;"))
        if html2 == html:
            notes.append(f"LONG no change {rel_s}")
            continue
        notes.append(f"LONG {rel_s} {len(old)} -> {len(new)}")
        write_file(Path(rel_s), html2, dry, bak_dir, changed)


def fix_redirect_hrefs(dry: bool, bak_dir: Path, changed: list, notes: list) -> None:
    nfiles = 0
    nhits = 0
    for p, rel in public_html_files():
        html = p.read_text(encoding="utf-8", errors="replace")
        orig = html
        file_hits = 0
        for pat, repl in REDIR_HREFS:
            html, c = re.subn(pat, repl, html)
            file_hits += c
        if html != orig:
            nfiles += 1
            nhits += file_hits
            notes.append(f"REDIR {rel} ({file_hits})")
            write_file(rel, html, dry, bak_dir, changed)
    notes.append(f"REDIR files={nfiles} replacements={nhits}")


def _fix_crumb_obj(obj, url: str) -> bool:
    changed = False

    def walk(o):
        nonlocal changed
        if isinstance(o, dict):
            typ = o.get("@type")
            types = typ if isinstance(typ, list) else [typ]
            if "BreadcrumbList" in types:
                el = o.get("itemListElement")
                if isinstance(el, list) and el:
                    last = el[-1]
                    if isinstance(last, dict) and "item" not in last:
                        last["item"] = url
                        changed = True
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(obj)
    return changed


def fix_breadcrumbs(dry: bool, bak_dir: Path, changed: list, notes: list) -> None:
    ok = fail = skip = 0
    for p, rel in public_html_files():
        html = p.read_text(encoding="utf-8", errors="replace")
        if "BreadcrumbList" not in html:
            continue
        url = page_url(rel, html)
        new_parts = []
        last = 0
        file_changed = False
        for m in JSONLD_RE.finditer(html):
            new_parts.append(html[last:m.start()])
            raw = m.group(2)
            if "BreadcrumbList" not in raw:
                new_parts.append(m.group(0))
                last = m.end()
                continue
            try:
                obj = json.loads(raw)
            except json.JSONDecodeError:
                fail += 1
                notes.append(f"CRUMB json fail {rel}")
                new_parts.append(m.group(0))
                last = m.end()
                continue
            if _fix_crumb_obj(obj, url):
                file_changed = True
                oneline = "\n" not in raw.strip()
                if oneline:
                    dumped = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
                else:
                    dumped = json.dumps(obj, ensure_ascii=False, indent=2)
                new_parts.append(m.group(1) + dumped + m.group(3))
            else:
                new_parts.append(m.group(0))
            last = m.end()
        new_parts.append(html[last:])
        if not file_changed:
            skip += 1
            continue
        ok += 1
        write_file(rel, "".join(new_parts), dry, bak_dir, changed)
    notes.append(f"CRUMB fixed={ok} skipped={skip} json_fail={fail}")


def og_tags_to_add(html: str, url: str) -> str:
    title = get_title(html)
    desc = get_desc(html)
    typ = "article" if "/blog/" in url or "/newsletter/issue-" in url else "website"
    lines = []
    if title and not has_meta_prop(html, "og:title"):
        lines.append(f'<meta property="og:title" content="{attr_escape(title)}">')
    if desc and not has_meta_prop(html, "og:description"):
        lines.append(f'<meta property="og:description" content="{attr_escape(desc)}">')
    if not has_meta_prop(html, "og:image"):
        lines.append(f'<meta property="og:image" content="{DEFAULT_OG}">')
    if not has_meta_prop(html, "og:url"):
        lines.append(f'<meta property="og:url" content="{attr_escape(url)}">')
    if not has_meta_prop(html, "og:type"):
        lines.append(f'<meta property="og:type" content="{typ}">')
    if not has_meta_name(html, "twitter:card"):
        lines.append('<meta name="twitter:card" content="summary_large_image">')
    if title and not has_meta_name(html, "twitter:title"):
        lines.append(f'<meta name="twitter:title" content="{attr_escape(title)}">')
    if desc and not has_meta_name(html, "twitter:description"):
        lines.append(f'<meta name="twitter:description" content="{attr_escape(desc)}">')
    if not has_meta_name(html, "twitter:image"):
        lines.append(f'<meta name="twitter:image" content="{DEFAULT_OG}">')
    return "\n".join(lines)


def fix_og_twitter(dry: bool, bak_dir: Path, changed: list, notes: list) -> None:
    n = 0
    for p, rel in public_html_files():
        rel_s = rel.as_posix()
        if rel_s.startswith(SKIP_NOINDEX_PREFIXES):
            continue
        html = p.read_text(encoding="utf-8", errors="replace")
        if is_noindex(html):
            continue
        url = page_url(rel, html)
        tags = og_tags_to_add(html, url)
        if not tags:
            continue
        # insert before </head>
        m = re.search(r"</head>", html, re.I)
        if not m:
            notes.append(f"OG no </head> {rel}")
            continue
        html2 = html[: m.start()] + tags + "\n" + html[m.start() :]
        n += 1
        notes.append(f"OG/TW {rel}")
        write_file(rel, html2, dry, bak_dir, changed)
    notes.append(f"OG/TW pages={n}")


FOOTER_LEGAL = (
    '<li><a href="/tools/privacy/">Tools privacy</a></li>'
    '<li><a href="/tools/terms/">Tools terms</a></li>'
)


def fix_free_tools_footer(dry: bool, bak_dir: Path, changed: list, notes: list) -> None:
    rel = Path("free-tools.html")
    path = PH / rel
    if not path.exists():
        notes.append("free-tools.html missing")
        return
    html = path.read_text(encoding="utf-8", errors="replace")
    if 'href="/tools/privacy/"' in html or "href='/tools/privacy/'" in html:
        notes.append("free-tools already links /tools/privacy/")
        return
    # Insert into Resources list before FAQ if present, else before </ul> of resources
    if '<a href="/faq.html">FAQ</a>' in html:
        html2 = html.replace(
            '<a href="/faq.html">FAQ</a>',
            '<a href="/tools/privacy/">Tools privacy</a></li><li><a href="/tools/terms/">Tools terms</a></li><li><a href="/faq.html">FAQ</a>',
            1,
        )
    else:
        notes.append("free-tools FAQ anchor not found; skipped footer insert")
        return
    if html2 == html:
        notes.append("free-tools footer insert failed")
        return
    notes.append("free-tools footer + /tools/privacy/ and /tools/terms/")
    write_file(rel, html2, dry, bak_dir, changed)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--backup-dir", default="")
    args = ap.parse_args()
    meta_len_ok()
    if not PH.exists():
        sys.exit(f"public_html not found: {PH}")
    bak_dir = Path(args.backup_dir) if args.backup_dir else BACKUP_ROOT / f"aiuseflow-live-ahrefs-{STAMP}"
    if not args.dry_run:
        bak_dir.mkdir(parents=True, exist_ok=True)
        log(f"backup dir {bak_dir}")
    changed: list[str] = []
    notes: list[str] = []
    fix_sitemap(args.dry_run, bak_dir, changed, notes)
    fix_robots(args.dry_run, bak_dir, changed, notes)
    fix_long_metas(args.dry_run, bak_dir, changed, notes)
    fix_redirect_hrefs(args.dry_run, bak_dir, changed, notes)
    fix_breadcrumbs(args.dry_run, bak_dir, changed, notes)
    fix_og_twitter(args.dry_run, bak_dir, changed, notes)
    fix_free_tools_footer(args.dry_run, bak_dir, changed, notes)
    log("=== NOTES ===")
    for n in notes:
        log(n)
    uniq = list(dict.fromkeys(changed))
    log(f"=== FILES {'(dry-run) ' if args.dry_run else ''}{len(uniq)} ===")
    for f in uniq:
        log(f)
    log(f"DONE files={len(uniq)} dry={args.dry_run}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
