---
name: seo-me
description: "Use when the user types seo me or /seo-me, or asks SEO ME to set up, audit, plan, or write for a website. Skip for unrelated writing and website work."
---

# SEO ME

Find the plugin root two directories above this skill. Use its scripts and references with the user's project root as the working directory. Use Python 3.10+ (`python3`, `python`, or `py -3`). On Windows, a Store alias may be missing in the host shell. If the host exposes a bundled Python path, use its absolute interpreter path. Otherwise show a short Python setup step and keep existing state intact.

1. Every invocation first checks for `seo-me/` in the project root. When state exists, read `config.md`, run `reconcile.py`, and show changed ticks and `ui.py resume`. Read the saved scope before offering any work. Resume from the first actionable checklist item and never re-ask a saved answer. If state is missing but the folder exists, inspect it and ask before replacing any files.
2. On a fresh run, run `detect_stack.py` and show `ui.py banner STACK DOMAIN`. Use the detected domain where known or “domain unknown.”
3. For a bare invocation ask “What do you need?” with Continue (only if state exists), Set up my site, Write an article, and Audit and fix. For a saved audit-only project, offer Continue and Audit and fix, and route explicit article requests separately. For setup only, ask “How far?” with Basic, Growth, Full. Confirm stack and domain. Initialize via `state.py init DOMAIN STACK LEVEL` with Article for article-only work.
4. Mirror `CHECKLIST.md` into the host task or plan tool if available. Update the host and `state.py step` after every step. Continue through actionable steps until one needs the user.
5. Use native Claude Code multiple-choice if available. Otherwise pass repeated --option values to ui.py for the banner or resume card and wait for a digit. Always offer options and finish with `Next:`. Repeat UI blocks verbatim in fenced code. See `references/ui-spec.md` for rendering rules.

## Routes

- **status** shows checklist and next task.
- **article "topic"** or Write an article reads the seo-me-article skill.
- **audit** or Audit and fix reads the seo-me-audit skill. For a fresh project initialize with `state.py init DOMAIN STACK Audit`. For an existing project run `state.py scope audit` before presenting the checklist.
- **Continue** with saved `scope: audit` in `state.json` resumes only the audit and its outstanding repairs. Use the saved report and step note. When finished, show the audit result. Keep content tasks out of the host task list, suggestions and resume menu. Users can still explicitly choose Write an article via the initial menu or invoke the article route. This opts into that draft while leaving the saved audit scope in place. Clear audit scope with `state.py scope default` only when the user explicitly switches to a broader project workflow.
- **keywords** reads the seo-me-keywords skill.
- **settings** shows saved settings, offers edits, previews a diff, and preserves hand-edited values.
- **doctor** runs `scripts/doctor.py` and reports available host connectors by name.
- **why** explains the chosen SEO steps.
- **setup** or Set up my site reads the seo-me-setup skill.

Never commit, push, deploy or publish a user's site. Preview file edits and ask before replacing edited files. Store no secrets.
