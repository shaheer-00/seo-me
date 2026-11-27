import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from detect_stack import detect
from reconcile import reachable

KEYS = ("GOOGLE_SEARCH_CONSOLE_TOKEN", "BING_WEBMASTER_API_KEY", "BAIDU_PUSH_TOKEN",
        "DATAFORSEO_LOGIN", "DATAFORSEO_PASSWORD", "SEMRUSH_API_KEY", "AHREFS_API_KEY",
        "UNSPLASH_ACCESS_KEY", "PEXELS_API_KEY", "PIXABAY_API_KEY", "OPENAI_API_KEY")

def main():
    root = Path.cwd()
    if sys.version_info < (3, 10):
        return "Install Python 3.10 or newer."
    print(f"Python {sys.version.split()[0]}")
    if shutil.which("git"):
        result = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        print("Git: " + ("outside a repository" if result.returncode else "changes present" if result.stdout else "clean"))
    else:
        print("Git: unavailable")
    try:
        with tempfile.TemporaryFile(dir=root):
            pass
    except OSError:
        return "Give this session write access to the project."
    print("Write access: yes")
    print("Network: " + ("reachable" if reachable("https://www.indexnow.org/") else "unavailable"))
    for key in KEYS:
        print(f"{key}: {'set' if os.environ.get(key) else 'unset'}")
    print("Connectors: inspect the current host tool inventory.")
    stack, _ = detect(root)
    print(f"Stack: {stack}")
    if stack == "Unknown":
        return "Choose your site stack."

if __name__ == "__main__":
    error = main()
    print(f"Next: {error or 'run seo me'}")
    sys.exit(bool(error))
