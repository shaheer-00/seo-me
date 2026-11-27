import argparse
import json
from pathlib import Path
from state import dump

def register(manifest, name, source, license_name, alt, width, height, attribution="", apply=False):
    if Path(name).suffix.lower() != ".webp" or not 0 < len(alt) < 125 or min(width, height) < 1:
        raise ValueError("Provide a WebP filename, dimensions and alt under 125 characters")
    if not source or not license_name:
        raise ValueError("Provide a source and license")
    entries = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else []
    entry = dict(file=name, source=source, license=license_name, alt=alt, width=width, height=height,
                 attribution=attribution)
    entries = [item for item in entries if item["file"] != name] + [entry]
    if apply:
        dump(manifest, entries)
    return entry

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("source")
    parser.add_argument("license")
    parser.add_argument("alt")
    parser.add_argument("width", type=int)
    parser.add_argument("height", type=int)
    parser.add_argument("--attribution", default="")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    print(json.dumps(register(Path("seo-me/images/manifest.json"), args.file, args.source, args.license,
                              args.alt, args.width, args.height, args.attribution, args.apply), indent=2))
