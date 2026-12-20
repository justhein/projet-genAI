"""Construit report/rapport.pdf à partir de report/rapport.md (Markdown → HTML → PDF via Chrome headless)."""
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
CSS = """
@page { size: A4; margin: 14mm 15mm; }
body { font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; font-size: 9.6pt; line-height: 1.38; color: #1d1d1f; }
h1 { font-size: 16pt; margin: 0 0 2pt; }
h2 { font-size: 11.5pt; margin: 10pt 0 3pt; color: #1f3a5f; border-bottom: 1px solid #c9d3e0; padding-bottom: 1pt; }
p, li { margin: 2pt 0; }
ul, ol { padding-left: 16pt; margin: 2pt 0; }
table { border-collapse: collapse; margin: 4pt 0 6pt; font-size: 8.6pt; width: 100%; }
th, td { border: 1px solid #c9d3e0; padding: 2pt 4pt; text-align: left; vertical-align: top; }
th { background: #eef2f7; }
code { font-size: 8.4pt; background: #f3f4f6; padding: 0 2px; border-radius: 2px; }
"""
CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
           shutil.which("chromium") or "", shutil.which("google-chrome") or ""]


def main():
    md = (HERE / "rapport.md").read_text(encoding="utf-8")
    body = markdown.markdown(md, extensions=["tables"])
    html = HERE / "rapport.html"
    html.write_text(f"<!DOCTYPE html><html lang='fr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
    chrome = next((c for c in CHROMES if c and Path(c).exists()), None)
    if not chrome:
        sys.exit(f"Chrome introuvable : ouvrez {html} et imprimez-le en PDF.")
    out = HERE / "rapport.pdf"
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out}", html.as_uri()],
                   check=True, capture_output=True)
    print(out)


if __name__ == "__main__":
    main()
