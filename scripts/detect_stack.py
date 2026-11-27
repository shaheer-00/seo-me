import json
from pathlib import Path

STACKS = (
    ("Next.js", "next", "public"),
    ("Astro", "astro", "public"),
    ("Nuxt", "nuxt", "public"),
    ("SvelteKit", "@sveltejs/kit", "static"),
    ("Gatsby", "gatsby", "static"),
    ("Vite", "vite", "public"),
)

def detect(root):
    root = Path(root)
    package = root / "package.json"
    if package.is_file():
        data = json.loads(package.read_text(encoding="utf-8-sig"))
        dependencies = data.get("dependencies", {}) | data.get("devDependencies", {})
        for name, dependency, public in STACKS:
            if dependency in dependencies:
                return name, public
    markers = (
        ("WordPress", ("wp-config.php", "wp-content"), "."),
        ("Hugo", ("hugo.toml", "hugo.yaml", "hugo.json"), "static"),
        ("Jekyll", ("Gemfile", "_config.yml"), "."),
        ("Shopify", ("layout/theme.liquid",), None),
        ("PHP", ("index.php", "composer.json"), "."),
        ("Static HTML", ("index.html",), "."),
    )
    for name, paths, public in markers:
        if any((root / path).exists() for path in paths):
            return name, public
    return "Unknown", None

if __name__ == "__main__":
    import sys
    print(json.dumps(detect(sys.argv[1] if len(sys.argv) > 1 else ".")))
