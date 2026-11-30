import argparse
import difflib
import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = 1
GROUPS = {
    "PROJECT": ["Project setup"],
    "INDEX FILES": ["robots.txt", "sitemap.xml", "llms.txt", "IndexNow key", "Site schema"],
    "SEARCH ENGINES": ["Engine setup"],
    "SITE BASICS": ["Trust pages", "Technical audit", "Analytics", "Local SEO"],
    "CONTENT": ["Keyword data", "Topic plan", "Internal link map", "Articles"],
}
STATUSES = ("pending", "working", "needs_you", "skipped", "done")

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        os.replace(temp, path)
    finally:
        Path(temp).unlink(missing_ok=True)

def dump(path, data):
    write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")

def inside(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("Path must stay within the project")
    return path

def read(root):
    path = root / "seo-me/state.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema", 0) == 0:
        data.update(schema=1)
        for step in data["steps"].values():
            step.setdefault("files", {})
            step.setdefault("urls", [])
            step.setdefault("updated", now())
    if data["schema"] != SCHEMA:
        raise ValueError("Update SEO ME to read this state schema")
    return data

def active_steps(data):
    if data.get("scope") == "audit":
        return {label: step for label, step in data["steps"].items()
                if label in ("Project setup", "Technical audit")}
    return data["steps"]

def set_scope(root, data, scope):
    data["scope"] = scope
    audit = data["steps"]["Technical audit"]
    if scope == "audit" and audit["status"] == "skipped":
        audit.update(status="pending", updated=now())
    save(root, data)

def save(root, data):
    from ui import checklist
    dump(root / "seo-me/state.json", data)
    write(root / "seo-me/CHECKLIST.md", "# SEO ME checklist\n\n" + checklist(data) + "\n")

def initialize(root, domain, stack, level):
    memory = root / "seo-me"
    if (memory / "state.json").exists():
        return read(root)
    for directory in ("engines", "keywords", "articles", "materials", "images", "reports", ".local"):
        (memory / directory).mkdir(parents=True, exist_ok=True)
    write(memory / ".gitignore", ".local/\n")
    write(memory / "README.md", "SEO ME tracks this project's SEO work.\nContinue with `seo me`.\n")
    write(memory / "articles/index.md", "| Article | Status |\n| --- | --- |\n")
    dump(memory / "images/manifest.json", [])
    fields = {
        "domain": domain, "stack": stack, "level": level, "markets": [], "languages": [],
        "engines": [], "tone": "", "services": [], "categories": [], "brand": {},
        "image_sources": [], "interactive_blocks": None, "existing_posts": [],
        "trusted_sources": [], "never_say": [], "articles_per_week": 3,
    }
    write(memory / "config.md", "---\n" + "".join(
        f"{key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in fields.items()
    ) + "---\n\nDrop real project material in materials/.\n")
    data = {"schema": SCHEMA, "domain": domain, "last_run": now(), "steps": {}}
    for group, labels in GROUPS.items():
        for label in labels:
            status = "pending"
            if label == "Project setup":
                status = "done"
            elif level == "Article" and label != "Articles":
                status = "skipped"
            elif level in ("Basic", "Audit") and group in ("SITE BASICS", "CONTENT"):
                status = "skipped"
            elif level == "Growth" and label == "Internal link map":
                status = "skipped"
            data["steps"][label] = dict(group=group, status=status, note="", files={}, urls=[], updated=now())
    write(memory / "log.md", f"{now()[:10]} · Project setup\n")
    if level == "Audit":
        set_scope(root, data, "audit")
    else:
        save(root, data)
    return data

def set_step(root, data, label, status, note="", files=(), urls=()):
    if status not in STATUSES:
        raise ValueError("Unknown step status")
    step = data["steps"][label]
    step.update(status=status, note=note, updated=now())
    if files:
        step["files"] = {name: digest(inside(root, name)) for name in files}
    if urls:
        step["urls"] = urls
    save(root, data)
    with (root / "seo-me/log.md").open("a", encoding="utf-8") as handle:
        handle.write(f"{now()[:10]} · {label} · {status}\n")

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def guarded_write(root, data, name, content, *, apply=False, approve_edit=False):
    path = inside(root, name)
    exists = path.is_file()
    old = path.read_text(encoding="utf-8") if exists else ""
    diff = "".join(difflib.unified_diff(old.splitlines(True), content.splitlines(True), name, name))
    hashes = {step["files"][name] for step in data["steps"].values() if name in step["files"]}
    guarded = exists and digest(path) not in hashes
    if apply and old != content and (not guarded or approve_edit):
        write(path, content)
    return diff, guarded

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init")
    init.add_argument("domain")
    init.add_argument("stack")
    init.add_argument("level", choices=("Basic", "Growth", "Full", "Article", "Audit"))
    scope = commands.add_parser("scope")
    scope.add_argument("scope", choices=("audit", "default"))
    add = commands.add_parser("add")
    add.add_argument("label")
    add.add_argument("group", choices=GROUPS)
    step = commands.add_parser("step")
    step.add_argument("label")
    step.add_argument("status", choices=STATUSES)
    step.add_argument("--note", default="")
    step.add_argument("--file", action="append", default=[])
    step.add_argument("--url", action="append", default=[])
    args = parser.parse_args()
    if args.command == "init":
        initialize(args.root, args.domain, args.stack, args.level)
    elif args.command == "scope":
        set_scope(args.root, read(args.root), args.scope)
    elif args.command == "add":
        data = read(args.root)
        steps = data["steps"]
        if args.label not in steps:
            steps[args.label] = dict(group=args.group, status="pending", note="", files={}, urls=[], updated=now())
            data["steps"] = {
                label: step for group in GROUPS for label, step in steps.items() if step["group"] == group
            }
            save(args.root, data)
    else:
        set_step(args.root, read(args.root), args.label, args.status, args.note, args.file, args.url)

if __name__ == "__main__":
    main()
