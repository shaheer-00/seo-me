import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preview or install the standalone Claude command")
    parser.add_argument("project", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    target = args.project.resolve() / ".claude/commands/seo-me.md"
    content = (ROOT / "commands/seo-me.md").read_text(encoding="utf-8")
    content = content.replace("${CLAUDE_PLUGIN_ROOT}", ROOT.as_posix())
    print(f"{target}\n\n{content}")
    if args.apply:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("x", encoding="utf-8") as handle:
            handle.write(content)
    print("Next: run /seo-me" if args.apply else "Next: run again with --apply")
