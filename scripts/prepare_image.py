import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

def prepare(source, target, featured=False, apply=False):
    if target.suffix.lower() != ".webp":
        raise ValueError("Use a descriptive .webp destination")
    if not source.is_file():
        raise ValueError("Choose an existing source image")
    converter = shutil.which("ffmpeg")
    if not converter:
        raise ValueError("Use a connected image tool to export WebP, or make ffmpeg available")
    filters = ("scale=1200:630:force_original_aspect_ratio=increase,crop=1200:630" if featured
               else "scale=w='min(1200,iw)':h=-1")
    if not apply:
        return f"Preview: {source} → {target} · {filters}"
    with tempfile.TemporaryDirectory() as temp:
        encoded = Path(temp) / "image.webp"
        subprocess.run([converter, "-nostdin", "-loglevel", "error", "-i", str(source),
                        "-frames:v", "1", "-vf", filters, "-c:v", "libwebp", "-quality",
                        "82", str(encoded)], check=True)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as handle:
            handle.write(encoded.read_bytes())
    return f"Created {target}"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prepare approved WebP assets")
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--featured", action="store_true")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        print(prepare(args.source, args.target, args.featured, args.apply))
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Next: {error}\n")
    print("Next: register the source and license" if args.apply else "Next: review and apply")
