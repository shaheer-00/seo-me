import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

from detect_stack import detect
from gen_llms import generate as llms
from gen_robots import generate as robots
from gen_sitemap import generate as sitemap
from state import guarded_write, read, set_step

def outputs(root, site):
    origin = site["origin"].rstrip("/")
    parts = urlsplit(origin)
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.path or parts.query or parts.fragment:
        raise ValueError("Supply the canonical HTTPS origin")
    public = site.get("public_dir", detect(root)[1])
    if public is None:
        raise ValueError("Choose a public asset folder or use the hosted builder instructions")
    policy = site["ai_policy"]
    if policy not in ("allow", "block"):
        raise ValueError("Choose allow or block for AI crawlers")
    pages = site["pages"]
    complete_sitemap = sitemap(pages, origin)
    by_step = {
        "robots.txt": {"robots.txt": robots(origin, site.get("engines", []), policy)},
        "sitemap.xml": complete_sitemap,
        "llms.txt": {"llms.txt": llms(site["title"], site["summary"],
                                    [page for page in pages if page.get("title")])},
    }
    return {step: {(Path(public) / name).as_posix(): content for name, content in files.items()}
            for step, files in by_step.items()}

def setup(root, site, apply=False):
    data = read(root)
    for step, files in outputs(root, site).items():
        preview = {name: guarded_write(root, data, name, text) for name, text in files.items()}
        for diff, _ in preview.values():
            if diff:
                print(diff, end="" if diff.endswith("\n") else "\n")
        if any(diff and guarded for diff, guarded in preview.values()):
            print(f"Next: approve the edited files for {step} individually")
            return False
        if apply:
            for name, text in files.items():
                diff, guarded = guarded_write(root, data, name, text, apply=True)
                if diff and guarded:
                    print(f"Next: review the changed file {name}")
                    return False
            set_step(root, data, step, "done", files=files)
    print("Next: continue with schema and engines" if apply else "Next: review and apply")
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preview and write SEO index files")
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    site = json.loads(args.inventory.read_text(encoding="utf-8"))
    raise SystemExit(not setup(Path.cwd(), site, args.apply))
