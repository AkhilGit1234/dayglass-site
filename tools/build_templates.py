# -*- coding: utf-8 -*-
"""Render the Sign consent-form template pages into the dayglass-web site."""
import html, importlib.util, re, sys
from urllib.parse import quote
from pathlib import Path

spec = importlib.util.spec_from_file_location("t", str(Path(__file__).parent / "templates.py"))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
TEMPLATES = T.TEMPLATES
IN_APP = sum(1 for t in TEMPLATES if t.get("in_app", True))  # built into the Sign app

def pdf_name(t):
    """File name of the downloadable PDF, e.g. tattoo-consent-release-form.pdf."""
    slug = re.sub(r"[^a-z0-9]+", "-", t["title"].lower().replace("&", " ")).strip("-")
    return slug + "-form.pdf"

SITE = Path(__file__).resolve().parent.parent
EMAIL = "hello@dayglassapps.com"
SIGN_STORE = "https://apps.apple.com/app/apple-store/id6826539257?pt=129624763&amp;ct=site-templates&amp;mt=8"
APPLE = '<svg viewBox="0 0 384 512" aria-hidden="true"><path d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.5 71.9 26.1 2 49.9-11.4 69.4-34.3z"/></svg>'
e = html.escape

APPS = [("task-planner","Task Planner"),("soon","Soon"),("bloom","Bloom"),("sign","Sign"),("routines","Routines")]

def footer(root):
    links = "".join(f'<a href="{root}{s}/">{e(n)}</a>' for s,n in APPS)
    priv = "".join(f'<a href="{root}{s}/privacy/">{e(n)} privacy</a>' for s,n in APPS)
    return f"""<footer class="glass">
  <p class="links">{links}</p>
  <p class="links">{priv}</p>
  <p>Questions? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <p class="fine">No tracking, no cookies, no analytics. © 2026 Dayglass</p>
</footer>"""

def head(root, title, desc, nav, cls="app-sign", extra_css="", narrow=True):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#eef3fa">
<link rel="icon" href="{root}assets/icons/sign.png">
<link rel="apple-touch-icon" href="{root}assets/icons/sign.png">
<link rel="stylesheet" href="{root}assets/site.css">
<link rel="stylesheet" href="{root}assets/templates.css">
</head>
<body class="{cls}">
<div class="sky" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<header class="top"><div class="bar glass">
  <a class="brand" href="{root}"><span class="dot"></span>Dayglass</a>
  <nav>{nav}</nav>
</div></header>
<div class="wrap{' narrow' if narrow else ''}">"""

def tail(root):
    return f"\n{footer(root)}\n</div>\n</body>\n</html>\n"

def store_btn(text="App Store"):
    return f'<a class="btn store" href="{SIGN_STORE}">{APPLE}<span class="two"><small>Download on the</small><b>{text}</b></span></a>'

def cta(in_app=True):
    body = ("Customise this template in Dayglass Sign: change the questions, add your logo, and collect signatures on an iPad or iPhone."
            if in_app else
            "Build this form in Dayglass Sign: start from one of its waivers, paste in your wording, add your logo, and collect signatures on an iPad or iPhone.")
    return f"""<section class="cta-sign glass">
  <img src="../../assets/icons/sign.png" alt="Dayglass Sign app icon" width="64" height="64">
  <div class="cta-text">
    <h2>Make this form your own</h2>
    <p>{body} Every signed form becomes a PDF with an audit trail, saved to the client’s history. Works offline, no account.</p>
  </div>
  <div class="cta-act">{store_btn()}<a class="more" href="../">See the app</a></div>
</section>"""

def cta_mini(t):
    return f"""<section class="cta-mini glass no-print">
  <p>Want to change the questions or add your logo? Customise this template in Dayglass Sign.</p>
  {store_btn()}
  {android_line(t)}
</section>"""

def android_line(t):
    """Small Android/Windows interest check under the Sign box: an email link with a fixed
    subject, so sign-ups can be counted with one mail search. No form, nothing collected."""
    href = (f"mailto:{WAITLIST_EMAIL}?subject={quote('Android waitlist')}"
            f"&body={quote('Template: ' + t['title'])}")
    return f'<p class="alt-platform">Use an Android or Windows tablet? <a href="{e(href)}">Join the waitlist.</a></p>' 

WAITLIST_EMAIL = "dailyglassapp@gmail.com"

def waitlist(t):
    """Interest check for a web version: a plain email link, so the site still collects nothing."""
    subject = f'Web signing waitlist: {t["title"]}'
    body = ("Hi Dayglass,\n\nPlease let me know when clients can fill in and sign forms online.\n\n"
            "Business type:\nRoughly how many forms a month:\n")
    href = f"mailto:{WAITLIST_EMAIL}?subject={quote(subject)}&body={quote(body)}"
    return f"""<section class="cta-mini waitlist glass no-print">
  <p>Want clients to sign this online, without an iPad? We’re looking at a web version of Dayglass Sign. Email us to hear first.</p>
  <a class="btn" href="{e(href)}">Join the waitlist</a>
</section>"""

# ---- field rendering (a blank, printable form) ----
def field(f):
    kind, label, req, detail = f
    opt = '' if req else ' <span class="opt">(optional)</span>'
    lab = e(label) + opt
    if kind in ("name","text","phone","email","dob","initials"):
        cls = "fld" + (" fld-sm" if kind in ("initials","dob") else "")
        return f'<div class="{cls}"><span class="lab">{lab}</span><span class="line"></span></div>'
    if kind == "multiline":
        return f'<div class="fld fld-area"><span class="lab">{lab}</span><span class="box"></span></div>'
    if kind == "photoid":
        return f'<div class="fld fld-id"><span class="lab">{lab}</span><span class="idbox">Photo attached</span></div>'
    if kind == "yesno":
        d = f'<div class="detail"><span class="lab">{e(detail)}</span><span class="line"></span></div>' if detail else ''
        return (f'<div class="qa"><span class="q">{lab}</span>'
                f'<span class="yn"><span class="opt-box">Yes</span><span class="opt-box">No</span></span></div>{d}')
    if kind == "ack":
        return f'<div class="ack"><span class="tick"></span><span>{lab}</span></div>'
    if kind in ("sig","gsig"):
        return (f'<div class="sig"><div class="sig-line"><span class="lab">{e(label)}</span><span class="line"></span></div>'
                f'<div class="sig-date"><span class="lab">Date</span><span class="line"></span></div></div>')
    if kind == "gname":
        return f'<div class="fld"><span class="lab">{lab}</span><span class="line"></span></div>'
    return ''

def section(sec):
    title, body, fields = sec
    if isinstance(body, str): paras = [body] if body else []
    else: paras = body
    bodyhtml = "".join(f'<p>{e(p)}</p>' for p in paras)
    fieldhtml = "\n".join(field(f) for f in fields)
    return f"""<section class="formsec">
  <h2>{e(title)}</h2>
  {bodyhtml}
  {fieldhtml}
</section>"""

def guide(t):
    """Optional plain-language guide and FAQs below the form (helps the page answer what people search)."""
    if not t.get("guide"): return ""
    parts = []
    for q, a in t["guide"]:
        body = (f'<ul>{"".join(f"<li>{e(x)}</li>" for x in a)}</ul>' if isinstance(a, list) else f'<p>{e(a)}</p>')
        parts.append(f'<h3>{e(q)}</h3>\n    {body}')
    return '<section class="tpl-guide glass no-print">\n    <h2>About this form</h2>\n    ' + "\n    ".join(parts) + '\n  </section>'

def template_page(t):
    root = "../../"
    nav = f'<a href="../">Templates</a><a href="{root}sign/">Dayglass Sign</a><a href="{root}">All apps</a>'
    secs = "\n".join(section(s) for s in t["sections"])
    agenote = f'<p class="agenote">{e(t["age"])}</p>' if t.get("age") else ''
    disclaimer = ("This template is an example to help you get started — it is not legal advice. "
                  "Laws differ by state and country, so review and adapt it for your business, and seek "
                  "professional advice if you are unsure.")
    out = head(root, e(f'{t["seo"]} | Dayglass'), e(t["meta"]), nav)
    out += f"""
<main>
  <nav class="crumb"><a href="../">Form templates</a> <span>/</span> {e(t["title"])}</nav>
  <header class="tpl-head">
    <p class="kicker">{e(t["cat"])} · Free form template</p>
    <h1>{e(t.get("h1", t["title"]))}</h1>
    <p class="lede">A ready-to-use {e(t["title"].lower())} form you can print and fill in by hand, or collect on an iPad with Dayglass Sign.</p>
    <div class="tpl-act">
      <a class="btn store" href="{pdf_name(t)}" download>{_download()}<span class="two"><small>Free</small><b>Download PDF</b></span></a>
      <button class="btn" type="button" onclick="window.print()">Print with your business name</button>
      <a class="btn" href="../">More templates</a>
    </div>
  </header>

  <div class="note glass"><strong>Not legal advice.</strong> {disclaimer}</div>

  <section class="studio-field glass no-print">
    <label for="studio">Add your studio or business name <span class="opt">(optional)</span></label>
    <input id="studio" type="text" maxlength="80" autocomplete="organization" placeholder="e.g. Ink &amp; Co. Studio">
    <p class="studio-hint">It appears on the printed form. This stays in your browser — nothing is sent or saved anywhere.</p>
  </section>

  <article class="formpaper glass">
    <div class="paper-head">
      <h2 class="form-title">{e(t["title"])}</h2>
      {agenote}
      <p class="studioline"><span class="studio-out" data-studio-out></span><span class="studio-blank" data-studio-blank><span class="lab">Business name</span><span class="line"></span></span></p>
    </div>
    {secs}
    <p class="form-foot">{e(disclaimer)}</p>
    <p class="print-foot">Made with Dayglass Sign · sign on iPad instead: dayglassapps.com</p>
  </article>

  {guide(t)}
  {waitlist(t)}
  {cta_mini(t)}
  {cta(t.get("in_app", True))}
</main>
<script src="{root}assets/templates.js"></script>"""
    out += tail(root)
    (SITE / "templates" / t["id"]).mkdir(parents=True, exist_ok=True)
    (SITE / "templates" / t["id"] / "index.html").write_text(out, encoding="utf-8")

def _download():
    return ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 3h2v9.6l3.3-3.3 1.4 1.4L12 16.4l-5.7-5.7 1.4-1.4 3.3 3.3zM5 18h14v2H5z"/></svg>')

def _printer():
    return ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10v4H7zM5 8h14a2 2 0 0 1 2 2v6h-4v4H7v-4H3v-6a2 2 0 0 1 2-2zm4 8v3h6v-3zm9-3.5a1 1 0 1 0 0-2 1 1 0 0 0 0 2z"/></svg>')

def index_page():
    root = "../"
    nav = f'<a href="{root}sign/">Dayglass Sign</a><a href="{root}">All apps</a>'
    cards = "\n".join(f"""<a class="tpl-card glass lift" href="{t['id']}/">
    <span class="tpl-cat">{e(t['cat'])}</span>
    <span class="tpl-name">{e(t['title'])}</span>
    <span class="tpl-go">Open template →</span>
  </a>""" for t in TEMPLATES)
    desc = ("Free, printable consent, waiver and release of liability form templates (PDF) for tattoo, piercing, PMU, salon, massage, "
            "lash, nails, barber, fitness, spray tan, martial arts, trampoline parks, escape rooms, equipment rental and pet care. Print them, or collect them on "
            "iPad with Dayglass Sign.")
    out = head(root, "Free Consent & Waiver Form Templates | Dayglass", e(desc), nav, narrow=False)
    out += f"""
<main>
  <header class="hero tpl-hero">
    <span class="eyebrow glass"><b></b>{len(TEMPLATES)} free templates</span>
    <h1>Consent &amp; waiver form templates</h1>
    <p class="lede">Free, printable forms for studios, salons and classes. Use them on paper, or collect them on an iPad with signatures and a PDF audit trail in <a href="{root}sign/">Dayglass Sign</a>.</p>
  </header>

  <div class="note glass" style="margin:0 auto 28px;max-width:720px"><strong>Not legal advice.</strong> These templates are examples to adapt for your business and local laws.</div>

  <section class="tpl-grid">
{cards}
  </section>

  {_index_cta(root)}
</main>"""
    out += tail(root)
    (SITE / "templates").mkdir(parents=True, exist_ok=True)
    (SITE / "templates" / "index.html").write_text(out, encoding="utf-8")

def _index_cta(root):
    return f"""<section class="cta-sign glass" style="margin-top:36px">
  <img src="{root}assets/icons/sign.png" alt="Dayglass Sign app icon" width="64" height="64">
  <div class="cta-text">
    <h2>Sign them on an iPad, not on paper</h2>
    <p>Dayglass Sign has {IN_APP} of these built in, and you can build your own. Hand clients your iPad to fill in and sign, get a PDF with an audit trail, and keep every form in the client’s history. Works offline, no account.</p>
  </div>
  <div class="cta-act">{store_btn()}<a class="more" href="{root}sign/">See the app</a></div>
</section>"""

for t in TEMPLATES: template_page(t)
index_page()
print(f"built {len(TEMPLATES)} template pages + index")
