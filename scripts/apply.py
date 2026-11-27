import argparse
from pathlib import Path
from state import guarded_write, read, set_step

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("step")
    parser.add_argument("target")
    parser.add_argument("proposed", type=Path)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--approve-edited-file", action="store_true")
    args = parser.parse_args()
    root = Path.cwd()
    data = read(root)
    if args.step not in data["steps"]:
        parser.error("Unknown checklist step")
    diff, guarded = guarded_write(root, data, args.target, args.proposed.read_text(encoding="utf-8"),
                                  apply=args.apply, approve_edit=args.approve_edited_file)
    print(diff, end="")
    if guarded and not args.approve_edited_file:
        print("Next: review the diff and approve the existing file")
    elif args.apply:
        files = {*data["steps"][args.step]["files"], args.target}
        set_step(root, data, args.step, "done", files=sorted(files))
        print("Next: continue")
    else:
        print("Next: review and apply")
