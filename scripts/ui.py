import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from state import active_steps, read

STRINGS = json.loads((Path(__file__).resolve().parents[1] / "references/strings.json").read_text(encoding="utf-8"))
SYMBOLS = STRINGS["statuses"]
ASCII = dict(zip(SYMBOLS, ("[x]", "[ ]", "[!]", "[-]", "[~]")))

def progress(data):
    steps = [step for step in active_steps(data).values() if step["status"] != "skipped"]
    done = sum(step["status"] == "done" for step in steps)
    total = len(steps)
    fill = round(done * 10 / total) if total else 0
    return f"{'▰' * fill}{'▱' * (10 - fill)} {done}/{total} done"

def checklist(data, group=None):
    lines = [f"SEO ME · {data['domain']}", progress(data)]
    previous = None
    for label, step in active_steps(data).items():
        if group and group.casefold() != step["group"].casefold():
            continue
        if previous != step["group"]:
            previous = step["group"]
            lines.extend(("", previous))
        note = step["note"]
        lines.append(f"{SYMBOLS[step['status']]} {label:<22} {note}".rstrip())
    return "\n".join(lines)

def menu(items, next_step="pick one"):
    return "\n".join([*(f"{index}) {item}" for index, item in enumerate(items, 1)), f"Next: {next_step}"])

def resume(data):
    waiting = " · ".join(label for label, step in active_steps(data).items() if step["status"] == "needs_you")
    days = (datetime.now(timezone.utc) - datetime.fromisoformat(data.get("previous_run", data["last_run"]))).days
    age = "today" if days <= 0 else f"{days} day{'s' if days != 1 else ''} ago"
    lines = [f"Welcome back · {data['domain']}", f"{progress(data)} · last run {age}"]
    if data.get("scope") == "audit":
        lines.append("Scope: audit and repair only")
    if waiting:
        lines.append(f"▲ Waiting on you: {waiting}")
    return "\n".join(lines)

def format_output(block, width=78, ascii_mode=False):
    if ascii_mode:
        pairs = dict(zip(SYMBOLS.values(), ASCII.values()))
        pairs.update({"·": "|", "▰": "#", "▱": "-", "…": "...", "›": ">", "✖": "[!]"})
        for source, target in pairs.items():
            block = block.replace(source, target)
        block = block.encode("ascii", "replace").decode("ascii")
    ellipsis = "..." if ascii_mode else "…"
    return "\n".join(line if len(line) <= width else line[:width-len(ellipsis)].rstrip() + ellipsis
                     for line in block.splitlines())

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--ascii", action="store_true")
    parser.add_argument("--width", type=int, default=78, choices=range(20, 79), metavar="20-78")
    parser.add_argument("--color", choices=("auto", "never", "always"), default="auto")
    parser.add_argument("--group")
    parser.add_argument("--option", action="append", default=[])
    parser.add_argument("command", choices=("banner", "resume", "checklist", "line", "needs-you", "options", "card", "error"))
    parser.add_argument("values", nargs="*")
    args = parser.parse_intermixed_args()
    values = args.values
    command = args.command
    if command == "banner":
        stack, domain = values
        block = "\n".join((STRINGS["banner"], STRINGS["detected"].format(stack=stack, domain=domain), STRINGS["first"]))
    elif command == "resume":
        block = resume(read(args.root))
    elif command == "checklist":
        block = checklist(read(args.root), args.group)
    elif command == "line":
        status, label, note = values
        block = f"{dict(ok='✔', warn='▲', skip='–')[status]} {label}  {note}".rstrip()
    elif command == "needs-you":
        label, instruction, *details = values
        block = "\n".join([f"▲ {label} · needs you", f"  {instruction}", *("  " + line for line in details)])
    elif command == "card":
        block = f"Article ready  {values[0]}\n▲ {STRINGS['review']}"
    elif command == "error":
        label, cause, *options = values
        block = f"✖ {label} · {cause}\n" + menu(options or ["Show details"])
    else:
        block = menu(values)
    if args.option:
        if command in ("options", "error") or len(args.option) > 4:
            parser.error("Use up to four --option values on display blocks")
        block += "\n" + menu(args.option)
    if not block.splitlines()[-1].startswith("Next:"):
        block += "\nNext: " + {
            "banner": "pick one", "resume": "pick one", "checklist": "pick one",
            "line": "continue", "needs-you": "finish the step, then run `seo me`", "card": "pick one",
        }[command]
    ascii_mode = args.ascii or os.environ.get("SEO_ME_ASCII") == "1" or "utf" not in (sys.stdout.encoding or "").lower()
    print(format_output(block, args.width, ascii_mode))

if __name__ == "__main__":
    main()
