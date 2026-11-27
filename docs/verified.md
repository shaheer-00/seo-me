# Verification

## Packaging · 2026-11-27

- [Claude Code manifest](https://code.claude.com/docs/en/plugins/manifest-reference), [skills and commands](https://code.claude.com/docs/en/skills), [hooks](https://code.claude.com/docs/en/hooks), and [marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace). The plugin uses default component discovery and needs no hooks. Plugin commands are namespaced. A standalone Claude skill exposes the bare slash command.
- [Codex packaging and marketplaces](https://developers.openai.com/plugins/build/plugins), [skills and optional agents/openai.yaml](https://learn.chatgpt.com/docs/build-skills), and the [Agent Skills specification](https://agentskills.io/specification). The repository marketplace resolves paths from the repo root. Codex supports natural-language and explicit skill invocation.

## Local checks · 2026-11-27

- Windows: Python fixture and terminal snapshot tests passed. The five stack fixtures cover fresh state, resume, and the article-only checklist. Snapshot cases cover all terminal blocks at 60 and 78 columns in Unicode and ASCII.
- Browser simulation: all four widgets passed jsdom render, interaction, CSS scoping and offline checks.
- Claude Code: manifest validation passed with package-directory warnings. A real session launched via `claude --plugin-dir .` listed all six SEO ME skills. A separate first-run menu attempt did not return and was cancelled; Claude Code native menu behavior remains unverified.
- Codex: local marketplace discovery and CLI plugin installation succeeded. A real Codex CLI session read the installed router from the plugin cache. Its first invocation could not resolve Python on PATH. A repeat with the bundled interpreter detected Static HTML and ran the installed banner and menu renderers. Desktop UI and end-to-end native task-list behavior still require verification.
- CI is configured for Windows, macOS and Linux. The local checks ran on Windows. No remote CI run was triggered.
- Live account ownership, sitemap submission, analytics consent and CMS draft handoff require site-specific verification. See [engine facts](../references/engines.md) for open [VERIFY] items.

The index workflow now previews, applies, removes a generated robots file and reconciles state in all five fixture stacks. Synthetic article fixtures passed the linter in all four tiers.
