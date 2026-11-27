# Verification

## Packaging · 2026-11-27

- [Claude Code manifest](https://code.claude.com/docs/en/plugins/manifest-reference), [skills and commands](https://code.claude.com/docs/en/skills), [hooks](https://code.claude.com/docs/en/hooks), and [marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace). The plugin uses default component discovery and needs no hooks. Plugin commands are namespaced. A standalone Claude skill exposes the bare slash command.
- [Codex packaging and marketplaces](https://developers.openai.com/plugins/build/plugins), [skills and optional agents/openai.yaml](https://learn.chatgpt.com/docs/build-skills), and the [Agent Skills specification](https://agentskills.io/specification). The repository marketplace resolves paths from the repo root. Codex supports natural-language and explicit skill invocation.
