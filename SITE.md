# Dayglass website

Served by GitHub Pages from `main` at **https://dayglassapps.com** (formerly `akhilgit1234.github.io/dayglass`). Plain HTML and one stylesheet. No build step, no scripts, no analytics, no cookies.

## Layout

```
index.html                  Home: hero, one card per app, the Dayglass promise
404.html                    Not-found page
assets/site.css             Shared frosted-glass style for every page except the ad landing pages
assets/icons/<app>.png      256 px app icons (from each app's AppIcon.appiconset)
<app>/index.html            App page: what it does, features, screenshots, pricing   e.g. /sign/
<app>/img/shot-N.jpg        Screenshots (framed App Store shots, 1100 px tall JPEG)
<app>/support/index.html    Support page        e.g. /sign/support/
<app>/privacy/index.html    Privacy policy      e.g. /sign/privacy/
sign/start/, routines/start/  Meta ad landing pages (own inline style, images in img/)
last-flight/support/, privacy/   Rescue: The Last Flight (iPad game, own dark inline style). The game links to both: don't move them.
*.html at the root          Redirects from the old github.io URLs. Do not delete.
```

Apps (`<app>`): `task-planner`, `soon`, `bloom`, `sign`, `routines`.

## Update a page

Edit the `index.html` in the page's folder. Keep links relative (`privacy/`, `../`, `../../assets/site.css`), so pages work on both the domain and the old github.io path.

Each page's `<body class="app-<slug>">` sets its tint colours (see the top of `site.css`). Glass panels use `class="glass"`; add `shine lift` for the hover sheen and lift.

New screenshot: `sips -s format jpeg -s formatOptions 80 -Z 1100 <shot.png> --out <app>/img/shot-N.jpg`. Use App Store shots with no price words.

When a privacy policy changes, also update its "Effective" date.

## Add a new app

1. Export a 256 px icon: `sips -s format png -Z 256 <App>/Assets.xcassets/AppIcon.appiconset/<1024px>.png --out assets/icons/<app>.png`
2. Copy the `sign/` folder to `<app>/` (overview, `support/`, `privacy/`, but not `start/`). Change the body class, title, description, icon, name, App Store id, `ct=site-<app>`, screenshots and text.
3. Add a card and an orbit icon to `index.html` (App Store link uses `ct=site-home`), add a tint to `site.css`, and add the app to the footer and "More from Dayglass" on every page (`grep -l 'class="links"' -r .`).
4. Preview: `python3 -m http.server 8770` in this folder, then open http://localhost:8770 at phone width (375 px) and desktop.

## Move or rename a page

Never just delete an old URL: App Store Connect, ads and old app versions may point at it. Replace the old file with a redirect stub (copy any root `*-privacy.html` and change the three paths).

## Rules

- No analytics, tracking pixels, external scripts, fonts or cookies.
- App Store links: `https://apps.apple.com/app/apple-store/id<ID>?pt=129624763&ct=<campaign>&mt=8`.
- Hive Journal is a separate brand. Keep it off this site.
- Do not put a home address or personal email here. Support email: hello@dayglassapps.com (switch to hello@dayglassapps.com once forwarding is tested).
- `CNAME` is managed by GitHub (Settings → Pages → Custom domain). Don't edit it by hand.

## Search (SEO) and link previews

`tools/seo.py` adds to every page: a canonical link to dayglassapps.com, Open Graph / X link-preview tags,
Apple's Smart App Banner (Safari shows "Open / Get" for the app), and schema.org structured data
(SoftwareApplication on app pages, CollectionPage on /templates/, breadcrumbs on each template).
It also writes `sitemap.xml` and `robots.txt`. It skips the old-path redirect stubs and marks 404.html noindex.

Run it after any page change — it is safe to run again:

    python3 tools/seo.py

## Form templates

The 17 template pages are generated from `tools/templates.py`. Sixteen are copied by hand from the Sign
app's `BuiltInTemplates.swift`; the Release of Liability Waiver (`in_app=False`) is web-only. To add or
change one, edit `tools/templates.py`, then:

    python3 tools/build_templates.py
    python3 tools/seo.py
    python3 tools/build_pdfs.py

`build_pdfs.py` makes each page's "Download PDF" file with Google Chrome's print layout (needs Chrome in
/Applications). If you change a template's wording, re-run it so the PDF matches the page.

After publishing, submit https://dayglassapps.com/sitemap.xml in Google Search Console and Bing Webmaster Tools.
