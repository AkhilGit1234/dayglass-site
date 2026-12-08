# -*- coding: utf-8 -*-
"""Add SEO tags to every page of dayglassapps.com, and write sitemap.xml and robots.txt.

Run from anywhere:  python3 tools/seo.py
Safe to run again: it replaces its own <!-- seo --> block in each page. Run it after
tools/build_templates.py, which rewrites the template pages without these tags.
"""
import html, json, re
from datetime import date
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
BASE = "https://dayglassapps.com/"
EMAIL = "hello@dayglassapps.com"
STORE = "https://apps.apple.com/app/id{}"

APPS = {  # folder: (App Store id, name, schema category, operating systems)
    "sign":         ("6826539257", "Dayglass Sign: Consent Forms", "BusinessApplication", "iPadOS, iOS"),
    "task-planner": ("6823517626", "Dayglass: Task Planner", "ProductivityApplication", "iOS, iPadOS"),
    "soon":         ("6824052361", "Soon: Countdown", "LifestyleApplication", "iOS, iPadOS, watchOS"),
    "bloom":        ("6825236247", "Bloom: Plant Care", "LifestyleApplication", "iOS, iPadOS, watchOS"),
    "routines":     ("6828387689", "Routines & Chores", "LifestyleApplication", "iPadOS, iOS"),
}
SIGN_IMAGE = ("assets/img/og-sign.jpg", 1200, 630)

def attr(v): return html.escape(v, quote=True)
def meta(text, name):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % name, text)
    return html.unescape(m.group(1)) if m else ""

def page_url(rel):  # "sign/index.html" -> https://dayglassapps.com/sign/
    return BASE + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)

def section(rel): return rel.split("/")[0] if "/" in rel else ""

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def app_schema(folder, desc):
    sid, name, cat, os_ = APPS[folder]
    return {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": name,
            "operatingSystem": os_, "applicationCategory": cat, "description": desc,
            "url": BASE + folder + "/", "downloadUrl": STORE.format(sid), "installUrl": STORE.format(sid),
            "image": BASE + "assets/icons/" + folder + ".png",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "Dayglass", "url": BASE}}

def templates_index():
    pages = sorted(SITE.glob("templates/*/index.html"))
    items = []
    for i, p in enumerate(pages, 1):
        t = re.search(r"<h1>(.*?)</h1>", p.read_text(encoding="utf-8"), re.S)
        items.append({"@type": "ListItem", "position": i, "name": html.unescape(t.group(1)).strip(),
                      "url": page_url(str(p.relative_to(SITE)))})
    return items

def build_block(rel, text):
    title = html.unescape(re.search(r"<title>(.*?)</title>", text, re.S).group(1)).strip()
    desc = meta(text, "description")
    url = page_url(rel)
    sec = section(rel)
    sign_family = rel == "index.html" or sec in ("sign", "templates")
    out = [f'<link rel="canonical" href="{url}">']
    # Smart App Banner: Safari on iPhone/iPad shows Open/Get for the app. Apple's own, no tracking.
    app_for_banner = "sign" if sign_family else (sec if sec in APPS else None)
    if app_for_banner and not rel.endswith("privacy/index.html"):
        out.append(f'<meta name="apple-itunes-app" content="app-id={APPS[app_for_banner][0]}">')
    # Link previews (Open Graph / X)
    if sign_family:
        img, w, h = SIGN_IMAGE
        card = "summary_large_image"
    else:
        img, w, h, card = f"assets/icons/{sec}.png", 256, 256, "summary"
    out += [ '<meta property="og:type" content="website">',
             '<meta property="og:site_name" content="Dayglass">',
            f'<meta property="og:title" content="{attr(title)}">',
            f'<meta property="og:description" content="{attr(desc)}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{BASE}{img}">',
            f'<meta property="og:image:width" content="{w}">',
            f'<meta property="og:image:height" content="{h}">',
            f'<meta name="twitter:card" content="{card}">']
    # Structured data
    if rel == "index.html":
        out.append(ld({"@context": "https://schema.org", "@type": "Organization", "name": "Dayglass",
                       "url": BASE, "logo": BASE + "assets/icons/sign.png", "email": EMAIL}))
        out.append(ld(app_schema("sign", meta((SITE / "sign/index.html").read_text(encoding="utf-8"), "description"))))
    elif sec in APPS and rel == f"{sec}/index.html":
        out.append(ld(app_schema(sec, desc)))
    elif rel == "templates/index.html":
        out.append(ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": title,
                       "description": desc, "url": url,
                       "mainEntity": {"@type": "ItemList", "itemListElement": templates_index()}}))
    elif sec == "templates":
        name = html.unescape(re.search(r"<h1>(.*?)</h1>", text, re.S).group(1)).strip()
        out.append(ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Dayglass", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Form templates", "item": BASE + "templates/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url}]}))
    return "<!-- seo -->\n" + "\n".join(out) + "\n<!-- /seo -->\n"

def main():
    sitemap = []
    for p in sorted(SITE.rglob("*.html")):
        rel = str(p.relative_to(SITE))
        if rel.startswith((".git", "tools")):
            continue
        text = p.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in text:      # old-path redirect stubs: already noindex + canonical
            continue
        text = re.sub(r"<!-- seo -->.*?<!-- /seo -->\n", "", text, flags=re.S)
        if rel == "404.html":
            if 'name="robots"' not in text:
                text = text.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
            p.write_text(text, encoding="utf-8")
            continue
        text = text.replace("</head>", build_block(rel, text) + "</head>", 1)
        p.write_text(text, encoding="utf-8")
        sitemap.append(page_url(rel))
    today = date.today().isoformat()
    urls = "\n".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in sitemap)
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    print(f"SEO tags on {len(sitemap)} pages; sitemap.xml and robots.txt written")

if __name__ == "__main__":
    main()
