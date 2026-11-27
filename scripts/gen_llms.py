import argparse
import json
from pathlib import Path

def generate(title, summary, pages):
    lines = [f"# {title}", "", f"> {' '.join(summary.split())}", "", "## Key pages", ""]
    for page in pages:
        lines.append(f"- [{page['title']}]({page['url']})" + (f": {page['description']}" if page.get("description") else ""))
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("title")
    parser.add_argument("summary")
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    print(generate(args.title, args.summary, json.loads(args.inventory.read_text(encoding="utf-8"))), end="")
