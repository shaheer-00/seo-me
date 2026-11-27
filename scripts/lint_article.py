#!/usr/bin/env python3
"""Lint a WordPress article HTML file for SEO/AEO structure, widgets and AI-sounding writing.

Usage:
    python lint_article.py article.html --keyword "primary keyword" [--tier pillar] [--domain example.com]

Tiers: standard (2000+ words), long (4000+), pillar (7000+, default), mega (12000+).
Exit code 1 if any ERROR is found, 0 otherwise. Warnings don't fail the run.
Standard library only.
"""
import argparse
import json
import re
import statistics
import sys
from urllib.parse import urlsplit
from html.parser import HTMLParser

BANNED = [
    "delve", "dive into", "deep dive", "landscape", "realm", "tapestry", "navigate",
    "unlock", "unleash", "elevate", "leverage", "harness", "seamless", "robust",
    "crucial", "vital", "essential", "pivotal", "game-changer", "game changer",
    "game-changing", "cutting-edge", "cutting edge", "state-of-the-art",
    "comprehensive guide", "ultimate guide", "in conclusion", "in summary", "to sum up",
    "it's important to note", "it's worth noting", "it's worth mentioning",
    "whether you're a", "look no further", "embark", "journey", "bustling", "nestled",
    "vibrant", "testament", "fast-paced world", "ever-evolving", "ever-changing",
    "at the end of the day", "when it comes to", "plays a crucial role", "a myriad of",
    "a wide range of", "take it to the next level", "foster", "empower", "streamline",
    "holistic", "synergy", "let's explore", "let's dive", "moreover", "furthermore",
]
GENERIC_ANCHORS = {"click here", "read more", "here", "this link", "learn more", "link"}
ALLOWED_TAGS = {
    "h1", "h2", "h3", "h4", "p", "ul", "ol", "li", "dl", "dt", "dd", "details", "summary",
    "table", "thead", "tbody", "tr", "th", "td", "figure", "img", "figcaption", "a",
    "strong", "em", "blockquote", "script", "div", "br",
}
ALLOWED_DIV_CLASSES = {"cta-box", "key-facts", "callout", "pros-cons"}
VOID = {"img", "br", "hr", "input", "meta", "link"}

TIERS = {
    #            min words, max words, min H2, min images, min internal links, max CTA boxes
    "standard": (2000, 3000, 6, 4, 5, 2),
    "long":     (4000, 6000, 10, 6, 8, 2),
    "pillar":   (7000, 12000, 15, 10, 12, 3),
    "mega":     (12000, None, 25, 15, 20, 3),
}
WIDGET_BAD_JS = [
    (r"\bfetch\s*\(", "fetch()"), (r"XMLHttpRequest", "XMLHttpRequest"),
    (r"\b(?:WebSocket|EventSource|Worker|SharedWorker)\b", "browser network or worker API"),
    (r"sendBeacon", "sendBeacon"), (r"localStorage|sessionStorage", "browser storage"),
    (r"document\.cookie", "document.cookie"), (r"\beval\s*\(", "eval()"),
    (r"document\.write", "document.write"),
]


class Doc(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.text_parts = []
        self.blocks = []
        self.cur = None
        self.cur_text = []
        self.links = []
        self.cur_link = None
        self.images = []
        self.scripts = []            # non-widget scripts (JSON-LD)
        self.in_script = False
        self.script_buf = []
        self.script_in_widget = False
        self.in_style = False
        self.style_buf = []
        self.h2_ids = []
        self.heading_ids = set()
        self.tags_seen = set()
        self.inline_style = False
        self.divs = []
        self.widgets = []            # dicts: cls, aria, css, js, size
        self.widget_len = None       # stack length at which the open widget root sits
        self.ext_assets = []

    @property
    def in_widget(self):
        return self.widget_len is not None

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get("class", "").split()
        is_root = tag in ("section", "div") and "wgt" in classes and not self.in_widget
        if is_root:
            wcls = next((c for c in classes if c.startswith("wgt-")), "")
            self.widgets.append({"cls": wcls, "aria": a.get("aria-label"), "css": "", "js": "", "size": 0})
            self.widget_len = len(self.stack)
        inw = self.in_widget
        if not inw and not is_root:
            self.tags_seen.add(tag)
            if "style" in a:
                self.inline_style = True
            if tag == "div":
                self.divs.append(a.get("class", ""))
        if tag in ("script", "link") and (a.get("src") or (tag == "link" and a.get("href"))):
            self.ext_assets.append(a.get("src") or a.get("href"))
        if tag == "style":
            self.in_style = True
            self.style_buf = []
        if tag == "script":
            self.in_script = True
            self.script_in_widget = inw
            self.script_buf = []
            if not inw:
                self.scripts.append({"type": a.get("type", ""), "body": ""})
        if not inw:
            if tag in ("h1", "h2", "h3", "p") and self.cur is None:
                self.cur = tag
                self.cur_text = []
            if tag in ("h1", "h2", "h3") and a.get("id"):
                self.heading_ids.add(a["id"])
            if tag == "h2":
                self.h2_ids.append(a.get("id"))
            if tag == "a":
                self.cur_link = {"href": a.get("href", ""), "attrs": a, "text": []}
            if tag == "img":
                self.images.append(a)
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
            if self.in_widget and self.widgets:
                css = "".join(self.style_buf)
                self.widgets[-1]["css"] += css
                self.widgets[-1]["size"] += len(css)
        if tag == "script":
            self.in_script = False
            body = "".join(self.script_buf)
            if self.script_in_widget and self.widgets:
                self.widgets[-1]["js"] += body
                self.widgets[-1]["size"] += len(body)
            elif self.scripts:
                self.scripts[-1]["body"] = body
        if not self.in_widget:
            if tag == self.cur:
                self.blocks.append((tag, " ".join("".join(self.cur_text).split())))
                self.cur = None
            if tag == "a" and self.cur_link is not None:
                self.cur_link["text"] = " ".join("".join(self.cur_link["text"]).split())
                self.links.append(self.cur_link)
                self.cur_link = None
        if tag not in VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()
            if self.widget_len is not None and len(self.stack) == self.widget_len:
                self.widget_len = None

    def handle_data(self, data):
        if self.in_script:
            self.script_buf.append(data)
            return
        if self.in_style:
            self.style_buf.append(data)
            return
        if self.in_widget:
            return
        self.text_parts.append(data)
        if self.cur is not None:
            self.cur_text.append(data)
        if self.cur_link is not None:
            self.cur_link["text"].append(data)


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", s)


def faq_from_html(blocks):
    out, in_faq, q = [], False, None
    for tag, text in blocks:
        if tag == "h2":
            in_faq = "frequently asked" in text.lower() or text.lower().strip() == "faq"
            q = None
        elif in_faq and tag == "h3":
            q = text
        elif in_faq and tag == "p" and q:
            out.append((q, text))
            q = None
    return out


def css_selectors(css):
    css = re.sub(r"/\*.*?\*/", " ", css, flags=re.S)
    sels = []
    for m in re.finditer(r"([^{}]+)\{", css):
        head = m.group(1).strip()
        if not head or head.startswith("@"):
            continue
        for s in head.split(","):
            s = s.strip()
            if s and not re.fullmatch(r"(from|to|\d+(\.\d+)?%)", s):
                sels.append(s)
    return sels


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--keyword", required=True)
    ap.add_argument("--tier", default="pillar", choices=TIERS)
    ap.add_argument("--domain", default="", help="site domain, used to tell internal from external links")
    ap.add_argument("--min-words", type=int)
    ap.add_argument("--max-words", type=int)
    ap.add_argument("--no-article-schema", action="store_true", help="skip Article schema check (SEO plugin handles it)")
    args = ap.parse_args()

    t_min_w, t_max_w, t_h2, t_img, t_int, t_cta = TIERS[args.tier]
    min_words = args.min_words or t_min_w
    max_words = args.max_words or t_max_w

    raw = open(args.file, encoding="utf-8").read()
    d = Doc()
    d.feed(raw)

    errors, warns = [], []
    E, W = errors.append, warns.append

    full_text = " ".join(" ".join(d.text_parts).split())
    low = full_text.lower()
    kw = args.keyword.lower().strip()
    wc = len(words(full_text))

    # Length
    if wc < min_words:
        E(f"Word count {wc} is under the {args.tier} minimum of {min_words}. Add sections for uncovered questions from the topic map, don't pad.")
    if max_words and wc > max_words:
        E(f"Word count {wc} is over {max_words} for the {args.tier} tier. Move up a tier or trim.")

    # Em dashes and banned words
    n_em = full_text.count("—")
    if n_em:
        E(f"{n_em} em dash(es) found. Replace with commas, periods or brackets.")
    if full_text.count("–") > 0:
        W("En dash found. Fine in number ranges, otherwise replace.")
    for b in BANNED:
        hits = len(re.findall(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", low))
        if hits:
            E(f"Banned phrase '{b}' x{hits}")
    if re.search(r"\bnot just\b.{1,60}\bbut\b", low):
        E("'not just X but Y' pattern found.")
    if re.search(r"it(?:'|’)s not (?:just )?[a-z ]{2,30}, it(?:'|’)s", low):
        W("'It's not X, it's Y' pattern found.")

    # Placeholders, anywhere in the file (including widget data)
    for m in sorted(set(re.findall(r"\[(?:VERIFY|REAL IMAGE NEEDED)[^\]]*\]", raw))):
        W(f"Open item: {m}")
    if "SAMPLE DATA" in raw:
        E("Template 'SAMPLE DATA' marker still present. Replace the widget data and remove the comment.")

    # Structure
    h1s = [t for tag, t in d.blocks if tag == "h1"]
    h2s = [t for tag, t in d.blocks if tag == "h2"]
    if len(h1s) > 1:
        E(f"{len(h1s)} H1 tags. Use one (or none if the theme prints the title).")
    if not h1s:
        E("No H1 in body. OK only if the WordPress theme renders the post title as H1.")
    max_h2 = {"standard": 9, "long": 15, "pillar": 25, "mega": 40}[args.tier]
    if not t_h2 <= len(h2s) <= max_h2:
        E(f"{len(h2s)} H2 sections. The {args.tier} tier expects {t_h2} to {max_h2} (including the FAQ).")
    missing_ids = sum(1 for i in d.h2_ids if not i)
    if missing_ids:
        E(f"{missing_ids} H2(s) missing an id (needed for the table of contents).")
    if "ul" not in d.tags_seen:
        W("No <ul> found. Table of contents / key takeaways expected.")
    for l in d.links:
        if l["href"].startswith("#") and len(l["href"]) > 1 and l["href"][1:] not in d.heading_ids:
            E(f"Anchor link {l['href']} has no matching heading id.")
    if d.inline_style:
        E("Inline style attribute found outside a widget. Remove it.")
    bad_tags = d.tags_seen - ALLOWED_TAGS
    if bad_tags:
        W(f"Tags outside the allowed set: {sorted(bad_tags)}")
    for c in d.divs:
        if c not in ALLOWED_DIV_CLASSES:
            E(f"<div> with class '{c}'. Allowed: {sorted(ALLOWED_DIV_CLASSES)} or a widget block.")
    cta = sum(1 for c in d.divs if c == "cta-box")
    if cta == 0:
        W("No cta-box block found.")
    if cta > t_cta:
        E(f"{cta} CTA boxes. Keep it to {t_cta} or fewer for the {args.tier} tier.")

    # Widgets
    for i, w in enumerate(d.widgets, 1):
        name = w["cls"] or f"widget {i}"
        if not w["cls"]:
            E(f"Widget {i} has no unique 'wgt-NAME' class.")
        if not w["aria"]:
            W(f"{name}: root has no aria-label.")
        if not w["css"].strip():
            W(f"{name}: no <style> block found inside the widget.")
        else:
            scope = "." + w["cls"] if w["cls"] else ".wgt"
            bad = [s for s in css_selectors(w["css"]) if not s.startswith(scope)]
            if bad:
                E(f"{name}: unscoped CSS selector(s), e.g. '{bad[0]}' (+{len(bad)-1} more). Every selector must start with {scope}.")
        for pat, label in WIDGET_BAD_JS:
            if re.search(pat, w["js"]):
                E(f"{name}: script uses {label}. Widgets must not use network calls, storage or eval.")
        if "document.currentScript" not in w["js"]:
            W(f"{name}: script doesn't find its root through document.currentScript (breaks with several widgets).")
        if w["size"] >= 25000:
            E(f"{name}: {w['size']//1000} KB of CSS+JS. Keep under 25 KB.")
    for src in d.ext_assets:
        E(f"External script/stylesheet reference: {src}. Widgets and articles must be self-contained.")
    if d.widgets and "table" not in d.tags_seen:
        W("Widget(s) present but no <table> found. Each widget needs a plain-text fallback (table or list) after it.")

    # Keyword placement
    first100 = " ".join(words(full_text)[:140]).lower()
    if h1s and kw not in h1s[0].lower():
        E("Primary keyword missing from the H1.")
    if kw not in first100:
        W("Primary keyword not in the first ~100 words.")
    if not any(kw in h.lower() for h in h2s):
        W("Primary keyword not in any H2.")
    kw_count = low.count(kw)
    density = (kw_count * len(kw.split())) / max(wc, 1) * 100
    if density > 2.0:
        W(f"Keyword density {density:.1f}%. Looks stuffed.")
    if kw_count < 3:
        W(f"Primary keyword appears only {kw_count} time(s).")

    # Direct answer block
    first_p = None
    seen_h1 = not h1s
    for tag, text in d.blocks:
        if tag == "h1":
            seen_h1 = True
            continue
        if seen_h1 and tag == "p":
            first_p = text
            break
    if first_p is not None:
        n = len(words(first_p))
        if not 40 <= n <= 60:
            E(f"Direct answer block is {n} words. Target 40-60.")
    else:
        E("No direct answer paragraph found.")

    # Images
    if len(d.images) < t_img:
        E(f"{len(d.images)} images. The {args.tier} tier expects about {t_img}+.")
    for i, im in enumerate(d.images, 1):
        alt = im.get("alt", None)
        if alt is None or not alt.strip():
            E(f"Image {i} ({im.get('src','')[:40]}) has no alt text.")
        else:
            if len(alt) >= 125:
                E(f"Image {i} alt is {len(alt)} chars (must be under 125).")
            if re.match(r"(?i)^(image|picture|photo) of", alt.strip()):
                W(f"Image {i} alt starts with 'image of'.")
        if not (im.get("width") and im.get("height")):
            E(f"Image {i} missing width/height (causes layout shift).")
        if i > 1 and im.get("loading") != "lazy":
            E(f"Image {i} not lazy-loaded.")

    # Links
    internal, external = [], []
    for l in d.links:
        h = l["href"]
        if not h or h.startswith("#"):
            continue
        parts = urlsplit(h)
        if parts.scheme and parts.scheme not in ("http", "https"):
            continue
        is_ext = bool(parts.netloc and parts.hostname != args.domain.lower())
        (external if is_ext else internal).append(l)
        if l["text"].strip().lower() in GENERIC_ANCHORS:
            E(f"Generic anchor text '{l['text']}' -> {h}")
    if len(internal) < t_int:
        E(f"{len(internal)} internal links. The {args.tier} tier expects {t_int}+" + ("" if args.domain else " (pass --domain for accuracy)") + ".")
    if len(internal) > t_int * 3:
        W(f"{len(internal)} internal links. Probably too many.")
    hrefs = [l["href"] for l in internal]
    dupes = {h for h in hrefs if hrefs.count(h) > 1}
    if dupes:
        E(f"Same internal URL linked more than once: {sorted(dupes)}")
    if not external:
        W("No external links. Add authoritative sources.")
    for l in external:
        rel = l["attrs"].get("rel", "")
        if l["attrs"].get("target") == "_blank" and "noopener" not in rel:
            W(f"External link missing rel=noopener: {l['href']}")

    # Schema
    ld = []
    for s in d.scripts:
        if "ld+json" in s["type"]:
            try:
                parsed = json.loads(s["body"])
                if isinstance(parsed, dict):
                    nodes = parsed.get("@graph", [parsed])
                else:
                    nodes = parsed
                if not isinstance(nodes, list) or not all(isinstance(node, dict) for node in nodes):
                    E("Invalid JSON-LD: expected objects")
                    continue
                ld.extend(nodes)
            except json.JSONDecodeError as ex:
                E(f"Invalid JSON-LD: {ex}")
    types = [obj.get("@type") for obj in ld]
    if "FAQPage" not in types:
        E("No FAQPage JSON-LD found.")
    if not args.no_article_schema and "Article" not in types:
        E("No Article JSON-LD (skip with --no-article-schema if an SEO plugin outputs it).")
    for obj in ld:
        if obj.get("@type") == "Article":
            for k in ("headline", "author", "datePublished", "description"):
                if k not in obj:
                    E(f"Article JSON-LD missing '{k}'.")

    # FAQ vs schema
    faq_html = faq_from_html(d.blocks)
    if not faq_html:
        E("No FAQ section found (H2 'Frequently asked questions' with H3 + p pairs).")
    else:
        if not 5 <= len(faq_html) <= 8:
            E(f"{len(faq_html)} FAQ items. Target 5-8.")
        for q, a in faq_html:
            n = len(words(a))
            if not 30 <= n <= 60:
                E(f"FAQ answer for '{q[:50]}' is {n} words. Target 30-60.")
        norm = lambda s: " ".join(s.split())
        for obj in ld:
            if obj.get("@type") == "FAQPage":
                sq = [(m.get("name", "").strip(), m.get("acceptedAnswer", {}).get("text", "").strip())
                      for m in obj.get("mainEntity", [])]
                if [(norm(q), norm(a)) for q, a in faq_html] != [(norm(q), norm(a)) for q, a in sq]:
                    E("FAQPage JSON-LD does not match the visible FAQ text exactly.")

    # Rhythm
    body_paras = [t for tag, t in d.blocks if tag == "p"]
    sents = [len(words(s)) for p in body_paras for s in re.split(r"(?<=[.!?])\s+", p) if len(words(s)) > 1]
    if len(sents) > 20:
        sd, mean = statistics.pstdev(sents), statistics.mean(sents)
        if sd < 5:
            W(f"Sentence lengths are very uniform (mean {mean:.1f}, sd {sd:.1f}). Vary the rhythm.")
        if sum(1 for s in sents if s > 30) / len(sents) > 0.15:
            W("Many sentences over 30 words. Break some up.")
    starts = [m.group(1).lower() for p in body_paras for m in [re.match(r"\W*(\w+)", p)] if m]
    if len(starts) > 12:
        top = max(set(starts), key=starts.count)
        if starts.count(top) / len(starts) > 0.25:
            W(f"{starts.count(top)} of {len(starts)} paragraphs start with '{top}'.")
    # Repeated paragraph openings across a long article suggest template writing
    openers = [" ".join(p.split()[:3]).lower() for p in body_paras if len(p.split()) > 8]
    if len(openers) > 20:
        rep = max(set(openers), key=openers.count)
        if openers.count(rep) >= 4:
            W(f"{openers.count(rep)} paragraphs open with '{rep}'. Vary the openings.")
    for tag, t in d.blocks:
        if tag == "h2" and t.endswith(":"):
            W(f"H2 ends with colon: {t}")
        if tag == "h2" and ":" in t and not t.endswith("?"):
            W(f"H2 has a colon-subtitle style: '{t}'")

    # Report
    print(f"File: {args.file}  |  tier: {args.tier}")
    print(f"Words: {wc} | H2: {len(h2s)} | Images: {len(d.images)} | Widgets: {len(d.widgets)} | "
          f"Internal links: {len(internal)} | External: {len(external)} | FAQ: {len(faq_html)}")
    print()
    if errors:
        print(f"ERRORS ({len(errors)})")
        for e in errors:
            print(f"  [x] {e}")
        print()
    if warns:
        print(f"WARNINGS ({len(warns)})")
        for w in warns:
            print(f"  [!] {w}")
        print()
    if not errors and not warns:
        print("Clean.")
    elif not errors:
        print("No errors. Review the warnings.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
