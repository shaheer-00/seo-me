#!/usr/bin/env python3
"""Assemble section files into one article and report word counts.

Usage:
    python assemble.py work/<slug> --status [--tier pillar]
    python assemble.py work/<slug> [--out article.html] [--tier pillar]

Reads work/<slug>/sections/*.html in filename order.
Replaces the token <!--TOC--> with a table of contents built from H2 (and H3 with id) tags.
Standard library only.
"""
import argparse
import glob
import os
import re
import sys

TIERS = {"standard": 2000, "long": 4000, "pillar": 7000, "mega": 12000}


def visible_words(html):
    html = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", html)
    html = re.sub(r"(?s)<!--.*?-->", " ", html)
    text = re.sub(r"<[^>]+>", " ", html)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", text))


def build_toc(html):
    items = re.findall(r'(?is)<(h2|h3)\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</\1>', html)
    out, in_sub = ["<ul>"], False
    for tag, hid, inner in items:
        label = " ".join(re.sub(r"<[^>]+>", "", inner).split())
        if tag == "h2":
            if in_sub:
                out.append("</ul></li>")
                in_sub = False
            elif len(out) > 1:
                out.append("</li>")
            out.append(f'<li><a href="#{hid}">{label}</a>')
        else:
            if not in_sub:
                out.append("<ul>")
                in_sub = True
            out.append(f'<li><a href="#{hid}">{label}</a></li>')
    if in_sub:
        out.append("</ul>")
    if len(out) > 1:
        out.append("</li>")
    out.append("</ul>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workdir")
    ap.add_argument("--status", action="store_true", help="print counts only, don't write")
    ap.add_argument("--tier", default="pillar", choices=TIERS)
    ap.add_argument("--target", type=int, help="override target word count")
    ap.add_argument("--out", default="article.html")
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.workdir, "sections", "*.html")))
    if not files:
        sys.exit(f"No section files in {args.workdir}/sections/")

    target = args.target or TIERS[args.tier]
    parts, total = [], 0
    print(f"{'file':44} words")
    for f in files:
        html = open(f, encoding="utf-8").read()
        n = visible_words(html)
        total += n
        parts.append(html)
        print(f"{os.path.basename(f):44} {n:>5}")
    print(f"{'TOTAL':44} {total:>5}   target {target} ({args.tier})")
    gap = target - total
    print(f"Remaining: {gap} words" if gap > 0 else f"Target reached (+{-gap}).")
    h2_count = sum(len(re.findall(r"(?i)<h2\b", p)) for p in parts)
    print(f"H2 sections so far: {h2_count}")

    if args.status:
        return

    article = "\n\n".join(parts)
    article = article.replace("<!--TOC-->", build_toc(article))
    out_path = os.path.join(args.workdir, args.out)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(article)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
