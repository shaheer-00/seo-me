import json
import tempfile
import unittest
from pathlib import Path
from test_core import ROOT, cli, state

CASES = {
    "banner": ["banner", "Next.js", "example.com"],
    "resume": ["resume"],
    "checklist": ["checklist"],
    "line": ["line", "ok", "robots.txt", "Googlebot · Yandex · Baidu · AI bots"],
    "needs-you": ["needs-you", "Search Console", "Add this DNS TXT record", "google-site-verification=public-value"],
    "options": ["options", "Continue", "Set up my site", "Write an article", "Audit and fix"],
    "card": ["card", "content/how-to-reach-wayanad-with-your-family-this-summer.mdx"],
    "error": ["error", "Sitemap failed", "no pages found in /content", "Pick the folder", "Skip", "Show details"],
}

def render():
    observed = {}
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        data = state.initialize(root, "example.com", "Next.js", "Growth")
        state.set_step(root, data, "Engine setup", "needs_you", "Verify ownership with a DNS record from the account portal")
        for width in (60, 78):
            for ascii_mode in (False, True):
                for name, args in CASES.items():
                    flags = ["--ascii"] if ascii_mode else []
                    result = cli("ui.py", *args, "--width", width, *flags, root=root)
                    if result.returncode:
                        raise RuntimeError(result.stderr)
                    observed[f"{name}/{width}/{'ascii' if ascii_mode else 'unicode'}"] = result.stdout
    return observed

class Snapshots(unittest.TestCase):
    def test_snapshots(self):
        observed = render()
        expected = json.loads((ROOT / "tests/ui-snapshots.json").read_text(encoding="utf-8"))
        self.assertEqual(observed, expected)
        for key, block in observed.items():
            _, width, mode = key.split("/")
            lines = block.splitlines()
            self.assertTrue(lines[-1].startswith("Next:"))
            self.assertTrue(all(len(line) <= int(width) for line in lines))
            if mode == "ascii":
                self.assertTrue(block.isascii())

if __name__ == "__main__":
    print(json.dumps(render(), ensure_ascii=False, indent=2))
