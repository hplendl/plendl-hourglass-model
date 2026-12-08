"""Markdown report -> HTML -> PDF (headless Chrome/Chromium). Every run produces a PDF."""
import os, shutil, subprocess
import markdown

CSS = """body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5pt;line-height:1.4;margin:0;color:#111}
h1{font-size:18pt;color:#1f2a44}h2{font-size:13.5pt;color:#1f2a44;border-bottom:1px solid #1f2a44;padding-bottom:2px;margin-top:18px}
h3{font-size:11.5pt;color:#1f2a44}table{border-collapse:collapse;width:100%;margin:8px 0;font-size:8.6pt}
tr{page-break-inside:avoid}th{background:#1f2a44;color:#fff;text-align:left;padding:3px 5px}td{border-bottom:1px solid #ddd;padding:3px 5px;vertical-align:top}
tr:nth-child(even) td{background:#f4f6f9}a{color:#1f4fa0}img{max-width:100%}em{color:#444}@page{size:Letter;margin:0.6in}"""

def md_to_pdf(md_path, pdf_path, title="Predictive Hourglass Model"):
    html = os.path.join(os.path.dirname(pdf_path), "." + os.path.basename(pdf_path)[:-4] + ".html")
    body = markdown.markdown(open(md_path, encoding="utf-8").read(), extensions=["tables"])
    open(html, "w", encoding="utf-8").write(f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")
    chrome = next((c for c in ("google-chrome", "chromium", "chromium-browser", "chrome") if shutil.which(c)), None)
    if not chrome: raise RuntimeError("Chrome or Chromium is required to make the PDF (install google-chrome or chromium)")
    subprocess.run([chrome, "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", "file://" + os.path.abspath(html)], check=True, capture_output=True)
    os.remove(html)
    assert os.path.getsize(pdf_path) > 20000, "PDF missing or too small"
