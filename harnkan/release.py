"""Set the app version in index.html and version.json.

Usage: python3 release.py 1.1
Without an argument it only copies APP_VERSION from index.html into version.json.
The app checks version.json when it opens and switches to a newer build straight away,
so friends don't wait for GitHub Pages' 10-minute cache.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
page = ROOT / "index.html"
html = page.read_text(encoding="utf-8")
if len(sys.argv) > 1:
    html = re.sub(r"const APP_VERSION='[^']+'", f"const APP_VERSION='{sys.argv[1]}'", html, count=1)
    page.write_text(html, encoding="utf-8")
ver = re.search(r"const APP_VERSION='([^']+)'", html).group(1)
(ROOT / "version.json").write_text(json.dumps({"v": ver}) + "\n", encoding="utf-8")
print("version", ver)
