import argparse
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"

def render(entries, index=False):
    root = ET.Element("sitemapindex" if index else "urlset", xmlns=SITEMAP, attrib={
        "xmlns:xhtml": "http://www.w3.org/1999/xhtml",
        "xmlns:image": "http://www.google.com/schemas/sitemap-image/1.1",
    })
    for entry in entries:
        url = entry["url"]
        parts = urlsplit(url)
        if parts.scheme not in ("https", "http") or not parts.hostname or parts.fragment:
            raise ValueError(f"Invalid sitemap URL: {url}")
        element = ET.SubElement(root, "sitemap" if index else "url")
        ET.SubElement(element, "loc").text = url
        if entry.get("lastmod"):
            date.fromisoformat(entry["lastmod"])
            ET.SubElement(element, "lastmod").text = entry["lastmod"]
        for language, href in entry.get("alternates", {}).items():
            ET.SubElement(element, "xhtml:link", rel="alternate", hreflang=language, href=href)
        for image in entry.get("images", ()):
            ET.SubElement(ET.SubElement(element, "image:image"), "image:loc").text = image
    ET.indent(root)
    return ET.tostring(root, encoding="unicode", xml_declaration=True) + "\n"

def generate(entries, origin="", limit=50000):
    if not entries:
        raise ValueError("Sitemap failed: no pages found")
    entries = list({entry["url"]: entry for entry in entries}.values())
    if len(entries) <= limit:
        return {"sitemap.xml": render(entries)}
    if not origin:
        raise ValueError("Supply the public origin for a sitemap index")
    parts = {f"sitemap-{index // limit + 1}.xml": render(entries[index:index+limit])
             for index in range(0, len(entries), limit)}
    return {"sitemap.xml": render([{"url": f"{origin.rstrip('/')}/{part}"} for part in parts], True), **parts}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--origin", default="")
    args = parser.parse_args()
    print(json.dumps(generate(json.loads(args.inventory.read_text(encoding="utf-8")), args.origin), ensure_ascii=False))
