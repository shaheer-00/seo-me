# Install SEO ME

## Claude Code

Local smoke test: run `claude --plugin-dir /absolute/path/to/seo-me`. For recurring use run `/plugin marketplace add /absolute/path/to/seo-me` and `/plugin install seo-me@seo-me-local` inside Claude Code. Reload plugins after updating the checkout. Uninstall with `/plugin uninstall seo-me@seo-me-local`.

For the standalone command, run `python scripts/standalone.py /absolute/path/to/site` from this checkout. Repeat with `--apply` to create the project command pointing to this checkout. Invoke the router with `/seo-me`. Remove the project command file to uninstall.

## Codex

Run `codex plugin marketplace add /absolute/path/to/seo-me`; restart the app and install SEO ME from the local catalog. Restart after updating the checkout and refresh the marketplace as needed. Uninstall in the plugin manager and run `codex plugin marketplace remove seo-me-local` if you no longer want the catalog.

Standalone: copy or symlink the six skill directories to `~/.agents/skills/`. With copies, point the router to the absolute checkout path. Invoke via `$seo-me`. Remove the installed skill directories to uninstall.

See [host documentation checks](verified.md).

If a Windows host shell cannot resolve the Python launcher, use the host's bundled interpreter when available, or install Python 3.10+ on PATH and restart the host.
