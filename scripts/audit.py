import argparse
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

class Page(HTMLParser):
    def __init__(self, content):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.in_title = False
        self.meta = {}
        self.links = []
        self.images = []
        self.canonical = ""
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            self.meta[(attrs.get("name") or "").lower()] = attrs.get("content") or ""
        elif tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonical = attrs.get("href") or ""
        elif tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        elif tag == "img":
            self.images.append(attrs)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data

def local_path(root, page, url):
    parts = urlsplit(url)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    name = unquote(parts.path)
    target = (root / name.lstrip("/") if name.startswith("/") else page.parent / name).resolve()
    return target if target.is_relative_to(root) else None

def audit(root):
    root = root.resolve()
    ignored = {"seo-me", ".git", "node_modules"}
    pages = {path: Page(path.read_text(encoding="utf-8", errors="replace"))
             for path in root.rglob("*.html") if not ignored.intersection(path.relative_to(root).parts)}
    titles = Counter(page.title.strip().casefold() for page in pages.values())
    findings = []
    for path, page in sorted(pages.items()):
        checks = (
            (not page.title.strip(), "Missing title"),
            (bool(page.title.strip()) and titles[page.title.strip().casefold()] > 1, "Duplicate title"),
            (not page.meta.get("description"), "Missing description"),
            (not page.canonical, "Missing canonical"),
            (not page.meta.get("viewport"), "Missing viewport"),
            ("noindex" in page.meta.get("robots", "").lower(), "Noindex directive"),
            (page.canonical.startswith("http:"), "HTTP canonical"),
        )
        issues = [label for failed, label in checks if failed]
        for link in page.links:
            target = local_path(root, path, link)
            if target and not any(item.exists() for item in (target, target.with_suffix(".html"), target / "index.html")):
                issues.append(f"Broken local link {link}")
        for image in page.images:
            src = image.get("src") or ""
            if "alt" not in image:
                issues.append(f"Missing alt {src}")
            target = local_path(root, path, src)
            if target and target.is_file() and target.stat().st_size > 500_000:
                issues.append(f"Image exceeds 500 KB {src}")
        findings.extend(f"- {path.relative_to(root).as_posix()} · {issue}" for issue in dict.fromkeys(issues))
    return "\n".join([f"# SEO audit · {date.today()}", "", f"Scanned {len(pages)} HTML files.", "",
                     *findings, "", "Live HTTPS, redirects and speed require public checks."])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path.cwd())
    print(audit(parser.parse_args().root))
