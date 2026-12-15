# -*- coding: utf-8 -*-
"""Make the downloadable PDF for every form template, using Google Chrome's
print layout (the same clean layout as the page's Print button).

Run after tools/build_templates.py:  python3 tools/build_pdfs.py
Needs Google Chrome installed in /Applications. Writes templates/<id>/<name>-form.pdf.
"""
import importlib.util, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

if not Path(CHROME).exists():
    sys.exit("Google Chrome not found in /Applications; install it to make the PDFs.")

# Read the template list and file names without rebuilding the pages.
src = (HERE / "build_templates.py").read_text(encoding="utf-8").split("for t in TEMPLATES: template_page(t)")[0]
ns = {"__file__": str(HERE / "build_templates.py")}
exec(compile(src, "build_templates.py", "exec"), ns)

for t in ns["TEMPLATES"]:
    page = SITE / "templates" / t["id"] / "index.html"
    out = page.parent / ns["pdf_name"](t)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=3000", f"--print-to-pdf={out}", page.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"{out.relative_to(SITE)}  {out.stat().st_size // 1024} KB")
