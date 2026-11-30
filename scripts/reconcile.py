import argparse
from pathlib import Path
from urllib.request import Request, urlopen
from state import active_steps, digest, inside, now, read, save

def reachable(url):
    if not url.startswith(("https://", "http://")):
        return False
    try:
        with urlopen(Request(url, headers={"User-Agent": "SEO-ME/0.1"}), timeout=5):
            return True
    except (OSError, ValueError):
        return False

def reconcile(root, check_url=reachable):
    data = read(root)
    changes = []
    for label, step in active_steps(data).items():
        if step["status"] != "done":
            continue
        for name, expected in step["files"].items():
            path = inside(root, name)
            if not path.is_file() or digest(path) != expected:
                changes.append((label, f"{name} missing or changed"))
                break
        else:
            if any(not check_url(url) for url in step["urls"]):
                changes.append((label, "Recorded URL unavailable"))
    for label, note in changes:
        data["steps"][label].update(status="pending", note=note, updated=now())
    data["previous_run"] = data["last_run"]
    data["last_run"] = now()
    save(root, data)
    return changes

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    for name, note in reconcile(parser.parse_args().root):
        print(f"Heads up: {name} is pending. {note}.")
