# Install SEO ME

## Claude Code

Local smoke test: run `claude --plugin-dir /absolute/path/to/seo-me`. For recurring use run `/plugin marketplace add /absolute/path/to/seo-me` and `/plugin install seo-me@seo-me-local` inside Claude Code. Reload plugins after updating the checkout. Uninstall with `/plugin uninstall seo-me@seo-me-local`.

For standalone installation copy or symlink the six skill directories to `~/.claude/skills/` and put absolute paths to the checkout's scripts, assets and references in the router when copying. Invoke the router with `/seo-me`. Remove the installed skill directories to uninstall.

## Codex

Run `codex plugin marketplace add /absolute/path/to/seo-me`; restart the app and install SEO ME from the local catalog. Restart after updating the checkout and refresh the marketplace as needed. Uninstall in the plugin manager and run `codex plugin marketplace remove seo-me-local` if you no longer want the catalog.

Standalone: copy or symlink the six skill directories to `~/.agents/skills/`. With copies, point the router to the absolute checkout path. Invoke via `$seo-me`. Remove the installed skill directories to uninstall.

See [host documentation checks](verified.md).
