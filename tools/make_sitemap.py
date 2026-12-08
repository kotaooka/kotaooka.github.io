import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent


def build():
    data = json.loads((ROOT / "pages.json").read_text(encoding="utf-8"))
    base = data["base"]
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for p in data["pages"]:
        ja = base + p["path"]
        if not p.get("en"):
            out += ["  <url>", f"    <loc>{escape(ja)}</loc>", f"    <lastmod>{p['lastmod']}</lastmod>", "  </url>"]
            continue
        en = ja + "en/"
        alts = [
            f'    <xhtml:link rel="alternate" hreflang="ja" href="{escape(ja)}"/>',
            f'    <xhtml:link rel="alternate" hreflang="en" href="{escape(en)}"/>',
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{escape(ja)}"/>',
        ]
        for loc in (ja, en):
            out += ["  <url>", f"    <loc>{escape(loc)}</loc>", f"    <lastmod>{p['lastmod']}</lastmod>", *alts, "  </url>"]
    out.append("</urlset>")
    return "\n".join(out) + "\n"


def main():
    text = build()
    target = ROOT / "sitemap.xml"
    if "--check" in sys.argv:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        if current != text:
            print("sitemap.xml が pages.json と合いません。python tools/make_sitemap.py で作り直してください。")
            sys.exit(1)
        print("sitemap.xml は pages.json と一致しています。")
        return
    target.write_text(text, encoding="utf-8", newline="\n")
    print(f"sitemap.xml を書きました（{text.count('<url>')} 件）。")


if __name__ == "__main__":
    main()
