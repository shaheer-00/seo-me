# Build prompt: SEO ME (plugin for Claude Code and Codex)

> **How to run this (for Shaheer)**
> 1. Create an empty repo folder, e.g. `seo-me/`.
> 2. Copy this file in as `BUILD.md`. Put the old skill in `reference/seo-article-writer/` and the demo page in `reference/seo-plugin-demo.html`.
> 3. Open Claude Code (or Codex) in that folder and say: **"Read BUILD.md and build the plugin. Follow it exactly."**

---

## 0. Your job

Build **SEO ME**: one plugin that works in **Claude Code** and **Codex**, and sets up and grows SEO for **any website project** (not only WordPress). The user types `seo me` (or `/seo-me`), answers a few questions, and gets a pinned to-do checklist that the plugin works through: search engine setup, index files, site basics, keyword research, and long-form articles with images and interactive blocks.

Three things matter most:
1. **Super easy.** Few words, friendly, informative. No essays, no lessons, no recaps.
2. **It remembers.** Everything lives in a `seo-me/` folder in the user's project, so they can stop, come back, or re-run, and it picks up where it left off.
3. **The CLI experience looks designed.** Section 12 is as important as the features. Treat it as a first-class requirement.

---

## 1. Identity and credits

- Name: **SEO ME**. Slug: `seo-me`. Command: `/seo-me`. Natural trigger: "seo me".
- Tagline: *Your site, found everywhere.*
- Author: **Shaheer**
  - Website: msxmd.com
  - Instagram: @shaheer0.0
  - GitHub: https://github.com/shaheer-00/
- Suggested repo: `github.com/shaheer-00/seo-me`. License: MIT (placeholder, copyright Shaheer).
- Put the author block in: plugin manifests (author fields), README footer, LICENSE, and the first-run banner (one short line: `by Shaheer · msxmd.com`). Don't repeat it elsewhere.

---

## 2. How you must work

- **Research first.** Before writing any manifest, read the current official docs and follow them exactly. Do not guess field names or folder rules.
  - Claude Code: plugins, skills, slash commands, hooks, marketplaces.
  - Codex: https://developers.openai.com/codex/skills and the plugin build docs (plugins, marketplaces, `agents/openai.yaml`).
  - Agent Skills spec: https://agentskills.io/specification
  - Record what you verified, with dates, in `docs/verified.md`.
- **One source of truth for skills.** Write skills once in the shared `SKILL.md` format and expose them to both tools the way each tool's docs say (manifest, symlink or install script). Keep tool-specific files thin.
- **Keep a visible to-do list while you build** (the task tool in Claude Code, the plan tool in Codex). Tick items as you finish them. The last task is verification.
- **Reuse, don't reinvent.** Port `reference/seo-article-writer/` (article engine, widgets, lint, assemble). Use `reference/seo-plugin-demo.html` as the visual and interaction target.
- **Scripts:** Python 3 standard library only. Must run on Windows, macOS and Linux. No bash-only scripts. No required `pip install`.
- **Never fabricate facts** about search engines, tools or prices. Put engine facts in `references/engines.md` with a `last_verified` date per row. If you can't verify something, write `[VERIFY]` and say so in your final report.
- **Git:** small local commits per phase with clear messages. Never push. Never commit secrets.
- **Report briefly** at the end of each phase: one line on what's done, one line on what's next.

---

## 3. Modes and entry flow

Triggers: the `seo me` phrase (skill description must match it), and `/seo-me [subcommand]`.
Slash commands can't contain spaces, so `/seo-me` is the guaranteed trigger and plain "seo me" is the friendly one.

**On every run, step 0:** look for `seo-me/` in the project root.
- Found: run `reconcile` (section 4), show the **resume card** (section 12), and put **Continue where I left off** first in the menu.
- Not found: detect the stack, show the first-run banner, and ask what the user needs.

**Menu is two steps.** Claude Code's native choice UI allows at most 4 options per question (the user can always pick "Other"). So:

- **Q1 "What do you need?"** (max 4): `Continue` (only if a checklist exists) · `Set up my site` · `Write an article` · `Audit and fix`. If `Continue` is shown, drop to three others; keyword planning is reachable via "Other" or `/seo-me keywords`.
- **Q2 (only for "Set up my site") "How far?"**: `Basic` · `Growth` · `Full`.

Subcommands: `/seo-me status`, `/seo-me article "topic"`, `/seo-me audit`, `/seo-me keywords`, `/seo-me settings`, `/seo-me doctor`, `/seo-me why` (the only place that explains things).

**Always offer helpful options.** Every question and every finished step ends with numbered options plus a `Next:` line. Never leave the user with a blank prompt.

**Native choice UI:** use Claude Code's multiple-choice question tool for menus. In Codex, or if that tool is missing, print a numbered text menu and wait for a digit. Same options either way.

---

## 4. The project folder: `seo-me/` (the memory)

Created in the project root on first run. Name it exactly `seo-me/` (no space; easier in terminals). Human-readable, safe to commit, and **never contains secrets** (API keys and tokens come from environment variables only).

```
seo-me/
  README.md          2 lines: what this folder is, how to continue ("run: seo me")
  config.md          the user's answers (YAML front matter + notes), editable by hand
  state.json         machine state (schema version, every step's status, timestamps, file hashes)
  CHECKLIST.md       the pinned list as ticks. A VIEW of state.json, regenerated by scripts/ui.py
  log.md             dated one-line entries: "2026-11-25 · robots.txt written"
  engines/           one note per engine: verify method used, status, dates, sitemap submitted
  keywords/          research.md, topics.csv, clusters.md
  articles/          index.md (status table) and one folder per article (see section 9)
  materials/         the user's notes, photo folders, facts ("drop your real material here")
  images/            manifest.json: source and license of every image used
  reports/           audit-YYYY-MM-DD.md and later reports
```

`config.md` holds: domain, stack, markets and languages, enabled engines, level, tone, services (name, one line, URL, who it's for, who it's NOT for, real proof points), categories, brand colours/fonts for widgets, image sources chosen, interactive blocks on/off, existing posts for internal links, trusted external sources, and "never say" rules.

**Rules**
- **Resume first.** Read `state.json` and `config.md` before asking anything. Never ask a question already answered.
- **Reconcile on every run.** Check reality against state: files still exist, URLs load, hashes match. If something broke, flip that step back to pending and say so in one line. Don't trust old ticks.
- **Never overwrite a file the user edited.** Compare hashes. If changed, show a diff and ask.
- **`state.json` is the truth; `CHECKLIST.md` is a view.** Both are updated after every step.
- `state.json` has a `schema` number and a migration path.
- Anything private goes in `seo-me/.local/` and is git-ignored by a generated `seo-me/.gitignore`.

---

## 5. The checklist (v1)

Four groups of work, one pinned list. Steps are skipped (shown with `–`) when they don't apply to the user's markets or site.

| Step | Basic | Growth | Full |
|---|:-:|:-:|:-:|
| Detect stack, create `seo-me/` and `config.md` | ✔ | ✔ | ✔ |
| `robots.txt`, `sitemap.xml`, `llms.txt`, IndexNow key | ✔ | ✔ | ✔ |
| Site-wide schema (Organization, WebSite, Breadcrumb) | ✔ | ✔ | ✔ |
| Search engine setup, per chosen markets | ✔ | ✔ | ✔ |
| Trust pages (About, Contact, Privacy, Author) | – | ✔ | ✔ |
| Technical audit and fixes | – | ✔ | ✔ |
| Analytics, per market | – | ✔ | ✔ |
| Local SEO (auto-detected from an address on the site) | – | ✔ | ✔ |
| Keyword data (user's own search data first) | – | ✔ | ✔ |
| Topic plan | – | 30 topics | 100 topics + clusters |
| Internal link map | – | – | ✔ |
| Articles | – | first 3 | waves of 5 to 10 |

**Show the checklist as pinned.** Mirror it into the host's native task list (Claude Code: create and update tasks; Codex: the plan tool) AND write `CHECKLIST.md`. Tick each finished step, show pending ones, mark `▲` for steps that need the user.

**Run style:** keep working through steps until one needs the user, then stop with the exact one thing to do and options. After the user acts, `seo me` continues from there.

**Collapse waves.** For 100 articles, show "Wave 1 · 7/10", never 100 lines.

---

## 6. Search engines and markets (`references/engines.md`)

Ask which markets the site targets and enable only matching engines. Start from this table, **verify each row, and date-stamp it**:

| Engine | Tool | Notes to verify |
|---|---|---|
| Google | Search Console | Verify via DNS TXT, HTML file, meta tag. API for sitemaps and performance data (OAuth) |
| Bing | Webmaster Tools | Can import from Search Console. Also feeds DuckDuckGo, Yahoo, Ecosia (verify). IndexNow |
| Yandex | Webmaster | Russia and CIS. Meta, HTML or DNS verify. IndexNow |
| Baidu | Ziyuan (search resource platform) | China. Account often needs a Chinese phone number. Has its own push API. ICP filing and China hosting affect ranking. Doesn't use IndexNow |
| Naver | Search Advisor | Korea. IndexNow |
| Seznam | Webmaster | Czechia. IndexNow |
| Others | Yahoo Japan, Sogou, 360, Shenma, Daum | Research whether each is still active and independent before including |

- IndexNow works for some engines (Bing, Yandex, Naver, Seznam per current docs) and not for Google or Baidu. Verify.
- For each engine, the plugin can: generate the verification tag/file/DNS value and put it in the right place for the stack, submit the sitemap where an API exists, and write clear manual steps where it can't.
- **Logins, account creation, ownership approval and DNS changes are the user's.** Mark those `▲ needs you`. Never pretend to do them.
- Warn when an engine row's `last_verified` is older than 90 days.

---

## 7. Index files, site basics, analytics, local

**Index files** (generated into the right place for the stack, section 13)
- `robots.txt`: per-crawler rules for Googlebot, Bingbot, YandexBot, Baiduspider, Naverbot and others per market. Ask the user their policy for AI crawlers (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, others) and write it. Always include the sitemap URL.
- `sitemap.xml` (and index if large): real URLs from the project; `lastmod`; `hreflang` for multilingual; image sitemap where useful.
- `llms.txt` (and `llms-full.txt` if sensible): site summary plus key pages. **Be honest** in docs: no major engine is confirmed to rely on it. It's cheap, so generate it, but never promise results.
- IndexNow key file and a small submit helper for changed URLs.

**Site basics**
- Site-wide schema: Organization, WebSite, BreadcrumbList. LocalBusiness only when a real address exists. No fake ratings or fake reviews, ever.
- Canonicals, Open Graph, Twitter tags, favicon, 404 page present.
- **Trust pages:** draft About, Contact, Privacy, Author bio. These need real facts, so mark gaps `[VERIFY]` and list them. Don't invent company history, addresses or credentials.
- **Technical audit:** broken links, redirect chains, missing canonicals or titles or descriptions, duplicate titles, images without alt, large images, mobile viewport, HTTPS, `noindex` leftovers, slow pages (use a free public test if reachable, else say it was skipped). Output a short report to `seo-me/reports/` and a "Apply the fixes?" choice. Show a diff. Never commit.

**Analytics, per market** (ask for IDs; never invent them): Google Analytics 4 and Microsoft Clarity (global), Yandex Metrica (Russia and CIS), Baidu Tongji (China). Add a consent banner or flag the need where the law requires one (for example EU). Insert tags the correct way for the stack.

**Local SEO:** only if an address or service area is found on the site (otherwise skip with a note). Cover Google Business Profile, Bing Places, Yandex Business, Baidu Maps, Naver Place: generate the NAP data and checklist, and mark profile creation as `▲ needs you`.

---

## 8. Keywords and topic plan

**Data sources, in order**
1. The user's own search data (Search Console, Bing Webmaster) when connected.
2. Free sources: autosuggest, "People also ask", related searches, competitor headings (read, don't copy).
3. Market-specific: Yandex Wordstat (Russian), Baidu Index, 5118 or Aizhan (Chinese), Naver keyword tool (Korean).
4. Optional paid APIs via environment variables (DataForSEO, Semrush, Ahrefs). Off by default.

**Never invent search volumes or difficulty.** If there's no data source, show `unknown` and rank by intent, relevance and the user's own impressions.

`keywords/topics.csv` columns: `id, topic, primary_keyword, secondary_keywords, intent, difficulty, cluster, priority, block, market, status`.
- `block` is the interactive element for that topic (route map, calculator, compare cards, itinerary, month chart, none).
- Group topics into clusters with one pillar each. Check each topic against existing content to prevent two pages fighting for one keyword.
- Growth: 30 topics. Full: 100 topics. Rank them. Never write them all at once.

---

## 9. Article engine (quality contract)

Port `reference/seo-article-writer/`. **Do not weaken these numbers.**

**Length tiers** (default = pillar)

| Tier | Words | H2 sections | Min images | Min internal links | Max CTA boxes |
|---|---|---|---|---|---|
| standard | 2,000 to 3,000 | 6 to 9 | 4 | 5 | 2 |
| long | 4,000 to 6,000 | 10 to 15 | 6 | 8 | 2 |
| pillar | 7,000 to 12,000 | 15 to 25 | 10 | 12 | 3 |
| mega | 12,000+ | 25 to 40 | 15 | 20 | 3 |

H2 sections run 400 to 700 words (standard: 200 to 350). H3 sections 150 to 300. If the user says "too small", go up a tier. Length comes from covering more distinct questions, never padding. A section earns its place only if it answers a query nothing else answers and holds at least two specifics.

**Structure:** H1 with primary keyword; direct answer block of 40 to 60 words right under it; 3 to 5 key takeaways with real facts; table of contents with jump links (ids on every H2); question-style H2s where natural; comparison tables or step lists where they fit; a "common mistakes" section from the user's real notes; CTA box before the FAQ; FAQ of 5 to 8 real questions (30 to 60 words each, no repetition of the body) with FAQPage JSON-LD that matches the visible text exactly; Article JSON-LD (skip if an SEO plugin already outputs it); short ending with one next step, no recap.

**WordPress-style metadata for every article** (also useful elsewhere): SEO title max 60 characters; slug 3 to 5 words; meta description max 155 characters; excerpt 1 to 2 sentences; focus keyword; ONE category from the user's list; 4 to 8 tags; featured image (1200x630) with file name and alt; image plan table; internal link map; new post ideas; open `[VERIFY]` list.

**Images:** about one per 300 to 400 words, WebP, alt under 125 characters, width and height set, lazy-load all but the featured image.

**Internal links:** 5 to 8 for standard, more for bigger tiers. Descriptive anchors, never "click here". No duplicate target URL. Link a pillar if it exists. Never invent a URL; put missing targets in "new post ideas". Plan for old posts to link back (show as a diff for approval).

**Promotion of the user's services:** only where it solves the problem in that section. Four placements: a light mention in the first third, one contextual mention tied to a step, one CTA box before the FAQ, one low-pressure line in the ending. Say who it is NOT for. Point to a free tool or template before the paid service. Never invent results or testimonials. No hype words.

**Human-sounding writing**
- Start with the answer. No warm-up.
- At least one real experience detail per 1,000 words, taken from the user's material, plus clear opinions including what not to do.
- Vary sentence and paragraph length. Contractions. Plain words.
- No em dashes. No lists forced into threes. No rhetorical-question openers. No closing recap.
- Banned words and phrases: delve, dive into, deep dive, landscape, realm, tapestry, navigate, unlock, unleash, elevate, leverage, harness, seamless, robust, crucial, vital, essential, pivotal, game-changer, cutting-edge, state-of-the-art, comprehensive guide, ultimate guide, in conclusion, in summary, to sum up, it's important to note, it's worth noting, whether you're a, not just X but Y, look no further, embark, journey, bustling, nestled, vibrant, testament, in today's fast-paced world, ever-evolving, when it comes to, a myriad of, foster, empower, streamline, holistic, synergy, moreover, furthermore.
- **Never invent** statistics, quotes, studies, prices, distances, times, coordinates or results. Write `[VERIFY: what is needed]`.

**Workflow per article** (in `seo-me/articles/<slug>/`)
1. Brief and real material (ask; `[VERIFY]` if missing).
2. Research (what ranks, questions people ask). Save facts and source URLs to `facts.md`.
3. Cannibalization check.
4. Topic map, then outline (show it, get a choice: Looks good / Change sections / Add a block / Shorter).
5. Draft **one file per H2** in `sections/`, about 400 to 700 words each, at most about 1,500 words per write. After every 3 sections run `scripts/assemble.py --status` and read the running word count. Keep going until the tier minimum is reached. If the user's real material runs out, stop and ask for more. Don't pad.
6. Widgets (section 11) and images (section 10).
7. Assemble, lint (`scripts/lint_article.py`), fix every error, re-run.
8. **Review gate:** the article stops at `▲ Waiting for your OK. Nothing goes live without it.` Options: Approve and schedule / Approve and publish now / Edit first / Keep as draft.
9. **Drip publishing:** default 3 a week, user-adjustable. Never publish a whole wave at once. Scheduling means writing the publish date into the stack's front matter or CMS draft, not auto-pushing.

**Waves:** write in waves of 5 to 10. Each wave pauses for the user's real material first. Before each wave show a **rough usage and time estimate** and ask to continue. This is the safeguard against thin, mass-produced content.

**Lint:** port and extend `lint_article.py` with the tier numbers above. Errors block delivery: em dashes, banned phrases, missing alt, H1 keyword, invalid or mismatched JSON-LD, generic anchors, unscoped widget CSS, network calls in widgets, leftover `SAMPLE DATA`. Warnings are fixed or justified.

---

## 10. Images

Every article gets images. Use the **first source that works**, in this order:

1. The user's own files (`materials/`, `images/`).
2. Connected tools in the session: Canva, Adobe, or any image MCP. Detect what's available at setup. Don't configure what isn't there.
3. Made by code: charts, diagrams, map and widget screenshots, featured and social cards (headless browser or SVG to WebP).
4. Free stock APIs with the user's own key: Unsplash, Pexels, Pixabay.
5. An AI image API with the user's own key: abstract illustrations only.
6. Mark as missing: `[REAL IMAGE NEEDED: what to capture]` plus a short brief.

Rules:
- **Real places, products and people need real photos.** Never present AI or stock images as the actual place. Use a diagram or map instead. No photos of real people unless the user supplied them.
- **No random web images.** Only sources with a clear license. Log source and license in `seo-me/images/manifest.json`, with attribution where required.
- Process every image: WebP, resized (featured 1200x630, inline about 1200 wide), compressed, keyword-based file name, alt text, width and height, saved in the correct folder for the stack. For platforms that need uploads (WordPress and similar), print the exact upload steps, or use the platform CLI if available.
- Show image progress per article in the checklist (`Images 7/7`).

---

## 11. Interactive blocks

Port the widget library from the old skill: `gateway-map`, `compare-cards`, `calculator`, `itinerary-tabs`, plus `base.css`. The AI may build new block types when a topic needs one (month chart, decision finder, timeline).

- **Pick the block from the topic and intent** and record it in `topics.csv`. Propose it in the outline step, build it after approval. Often 1 to 3 per pillar article, 0 or 1 in a standard one.
- **Capability check at setup**, saved in `config.md`:

| Stack | Blocks |
|---|---|
| Static HTML, Astro, Next.js/React, Nuxt, SvelteKit, Hugo/Jekyll, plain PHP | Full |
| WordPress | Full, pasted into a Custom HTML block (user needs permission to add scripts) |
| Shopify, Wix, Squarespace | Limited; depends on custom-code support |

- **Fallback** when blocks aren't supported: static tables, accordions, an image of the map.
- **Widget rules:** self-contained (no CDN, no external fonts or images); CSS scoped to `.wgt-NAME`; script finds its root with `document.currentScript`; all data in one `var D = {...}` object; honest data only (distances, times and coordinates come from the user or a checked source, never computed or guessed); schematic maps say so on screen; mobile first; accessible (real buttons, `aria-pressed`, tab roles, visible focus, not colour-only); respects `prefers-reduced-motion`; under 25 KB; no storage, cookies, network calls or tracking; brand colours through CSS variables from `config.md`.
- **Every widget is followed by a plain-text version** (table or list) of its key facts, so crawlers and answer engines see the content.
- Test widgets in a simulated browser (jsdom or Playwright) in the plugin's tests.

---

## 12. CLI visual design (very important)

The plugin lives in a terminal. It must look designed, calm and consistent in both Claude Code and Codex. Write `references/ui-spec.md` with these rules, build `scripts/ui.py` to render them, and **snapshot-test every block**.

**Principles**
- **Looks good with no colour.** Never rely on colour. Model-written output is markdown in a monospace terminal, so design for plain text and a few Unicode symbols.
- **Few words.** At most 6 lines of prose outside blocks per message. No intros, no recaps, no lectures. Friendly short words: "Done.", "Quick one:", "Heads up:".
- **Always end with `Next:`** (one line) and, when a choice exists, numbered options.
- **Fits 78 columns.** Truncate notes with `…`. Never wide tables in the terminal.
- **One visual language everywhere.**

**Symbols** (with an ASCII fallback set, used when `SEO_ME_ASCII=1` or the locale isn't UTF-8)

| Meaning | Unicode | ASCII |
|---|---|---|
| done | `✔` | `[x]` |
| pending | `○` | `[ ]` |
| needs you | `▲` | `[!]` |
| skipped | `–` | `[-]` |
| working | `◐` | `[~]` |
| your answer | `›` | `>` |
| progress | `▰▰▰▰▰▱▱▱▱▱` | `#####-----` |

**Blocks to render** (exact shapes below). Put multi-line blocks in a fenced code block so alignment holds.

First-run banner:
```
SEO ME · by Shaheer · msxmd.com
Detected  Next.js · example.com
No checklist yet · first run
```

Resume card:
```
Welcome back · example.com
▰▰▰▰▰▰▰▱▱▱ 14/20 done · last run 2 days ago
▲ Waiting on you: Baidu Ziyuan · Baidu Tongji · Article 1 review
Next: pick one
```

Checklist (grouped, notes right-aligned):
```
SEO ME · example.com
▰▰▰▰▰▰▱▱▱▱ 11/20 done

INDEX FILES
✔ robots.txt            Googlebot · Yandex · Baidu · AI bots
✔ sitemap.xml           42 URLs · hreflang
SEARCH ENGINES
✔ Google Search Console verified
▲ Baidu Ziyuan          needs a Chinese phone
– Naver                 no Korea market
CONTENT
◐ Wave 1                1/10
```

Step result line: `✔ robots.txt  Googlebot · Yandex · Baidu · AI bots`

Needs-you block:
```
▲ Google Search Console · needs you
  Add this DNS TXT record:
  google-site-verification=aB3x…9Zq
Next: add it, then run `seo me`
```

Review gate:
```
Article ready  content/how-to-reach-wayanad.mdx
▲ Waiting for your OK. Nothing goes live without it.
```

Error block (one cause, one fix, options): `✖ Sitemap failed · no pages found in /content · 1) Pick the folder 2) Skip 3) Show details`

**Options:** numbered, max 4 plus the implicit "Other". Label at most 28 characters, description at most 40. Use the native multiple-choice tool in Claude Code (2 to 4 options per question, up to 4 questions). In Codex, or when the tool is missing, print a numbered menu and wait for a digit. The first option is the recommended one.

**Pinned list:** keep the host's native task list in sync (create at plan time, update on every step) AND write `CHECKLIST.md`.

**Tool output may be collapsed by the host.** So `scripts/ui.py` prints each block, and the skill must **repeat the block verbatim in its own reply**. Don't make the user expand tool output to see progress.

**`scripts/ui.py` interface:** `banner`, `resume`, `checklist [--group G]`, `line ok|warn|skip "label" "note"`, `needs-you ...`, `options ...`, `card ...`, `error ...`. Flags: `--ascii`, `--width N`, `--color auto|never|always` (honour `NO_COLOR`). Reads `seo-me/state.json`. Optional ANSI colour only when stdout is a TTY and colour is allowed; the plain output must be complete without it.

**Strings in one place:** `references/strings.md` (or a `strings.json`) so translations can be added later. English only in v1.

**Tone:** friendly, plain, confident. No apologies, no filler, no "I'd be happy to". Don't over-praise the user.

**Style tests:** snapshot tests for every block in Unicode and ASCII at widths 60 and 78; a test that fails if any line exceeds the width; a test that every message-template ends with a `Next:` line.

---

## 13. Stack adapters (`references/stacks.md`)

Detect the stack from the project: `package.json` (next, astro, nuxt, @sveltejs/kit, gatsby, vite), `composer.json`, `wp-config.php` or `wp-content/`, `Gemfile` (Jekyll), Hugo config, plain `index.html`, Shopify theme files. Unknown: ask. Confirm with the user, then save to `config.md`.

For each stack define: where `robots.txt`, `sitemap.xml`, `llms.txt` and the IndexNow key go (static file vs route handler); where meta tags, schema and analytics snippets go (layout or head); article output format (Markdown or MDX with front matter, plain HTML, WordPress-ready HTML for a Custom HTML block, or JSON for a headless CMS); image folder; how interactive blocks embed; and which steps degrade to **instructions only** (Shopify, Wix, Squarespace and similar hosted builders).

Edit files directly, show a diff, never commit. If a file's hash differs from what the plugin last wrote, ask before touching it.

---

## 14. Safety and honesty

- Never commit, push, publish or deploy. Scheduling writes a date; it doesn't ship.
- Dry-run mode for anything that edits files. Show diffs.
- Secrets only from environment variables; never written to any file or log. `doctor` reports which are set, never their values.
- Respect robots.txt and rate limits when fetching other sites. No scraping behind logins. No bulk ranking-API abuse.
- No black-hat tactics: no link schemes, no cloaking, no fake reviews, no doorway pages, no spun content.
- Never promise rankings or traffic. Say what was set up, not what it will achieve.
- Don't impersonate other organizations. Trust pages must use the user's real details only.
- **`/seo-me doctor`:** checks Python version, git status, network reachability, which API keys are set (yes/no), which connectors (Canva, Adobe and so on) are present, write permissions, and whether the stack is detected. Fails early with one clear fix per problem.

---

## 15. Repository layout

Adjust to what the current docs require for each tool.

```
seo-me/                         (repo root)
  .claude-plugin/plugin.json    Claude Code manifest (verify fields)
  .claude-plugin/marketplace.json
  <Codex manifest and marketplace files per current docs>
  skills/
    seo-me/SKILL.md             router: triggers, resume, menus
    seo-me-setup/SKILL.md       engines, index files, basics, analytics, local
    seo-me-audit/SKILL.md
    seo-me-keywords/SKILL.md
    seo-me-article/SKILL.md     article engine (ported)
    seo-me-images/SKILL.md
  commands/seo-me.md            /seo-me and subcommands (Claude Code)
  scripts/                      ui.py, state.py, detect_stack.py, reconcile.py, gen_robots.py,
                                gen_sitemap.py, gen_llms.py, indexnow.py, audit.py,
                                keywords.py, images.py, assemble.py, lint_article.py, doctor.py
  assets/widgets/               gateway-map, compare-cards, calculator, itinerary-tabs, base.css
  assets/templates/             config.md, state.json, trust pages, front-matter per stack
  references/                   engines.md, stacks.md, ui-spec.md, quality-contract.md,
                                humanizing.md, strings.md
  docs/                         verified.md, install.md
  tests/ and fixtures/          one small sample project per stack
  AGENTS.md  CLAUDE.md          short root instructions for each tool
  README.md  LICENSE  CHANGELOG.md
```

Keep each `SKILL.md` short. Move detail into `references/` and load it only when needed. Each skill's `description` must say clearly when to use it and when not to.

---

## 16. Install and docs

- **README (short):** what it is in one sentence; a 3-line install for Claude Code; a 3-line install for Codex (exact commands from the verified docs); "Run: `seo me`"; a folder map; credits footer with the author block.
- `docs/install.md`: manual install fallback for each tool (copy or symlink paths), upgrade, uninstall.
- Don't write essays. Screenshots or an ASCII demo of the checklist are welcome.

---

## 17. Tests and verification

- **Fixtures:** small projects for static HTML, Next.js, Astro, plain PHP, WordPress files.
- **Unit tests** (no network): stack detection, robots/sitemap/llms generators, IndexNow helper, state migration, reconcile (ticks flip back when a file is deleted), hash-guard (never overwrite edited files), assemble and lint (including every tier), `ui.py` snapshots (Unicode and ASCII, widths 60 and 78).
- **Widget tests** in a simulated browser: render each template, click filters and tabs, check no script errors, check scoped CSS, check no network calls.
- **End-to-end dry runs** on each fixture: first run, resume, article-only path.
- **Load test** the plugin in a real Claude Code session and a real Codex session using the documented local-install method. Record the result in `docs/verified.md`. If you can't run one of them, say so plainly. Don't claim it works.
- CI workflow (GitHub Actions) running the tests.

---

## 18. Build phases (your to-do list)

0. Research docs; write `docs/verified.md`; scaffold repo, manifests, `AGENTS.md`/`CLAUDE.md`.
1. Core: `state.py`, `reconcile.py`, `ui.py`, `detect_stack.py`, `seo-me/` folder creation, router skill and `/seo-me` command, menus, resume card. Snapshot tests.
2. Setup mode: engines (`engines.md`), robots, sitemap, llms.txt, IndexNow, schema, per-market flow, `needs-you` handling.
3. Site basics: trust pages, technical audit with diff-and-apply, analytics, local SEO detection.
4. Keywords and topic plan: data sources, `topics.csv`, clusters, internal link map.
5. Article engine: port skill, tiers, section files, assemble status, lint, review gate, drip scheduling, wave estimate.
6. Images pipeline and manifest.
7. Widgets: port, capability check, fallbacks, tests.
8. Docs: README, install, `references/`.
9. Full test pass, load tests in both tools, fix.
10. Final report: what works, what's `[VERIFY]`, what you couldn't test.

---

## 19. Acceptance criteria

- [ ] Typing `seo me` shows the right first-run or resume screen, with the two-step menu.
- [ ] A `seo-me/` folder is created and updated after every step. Closing and re-running resumes exactly, without re-asking answered questions.
- [ ] Deleting a generated file (for example `robots.txt`) makes the next run flip that tick back to pending.
- [ ] The checklist appears in the host's native task list and in `CHECKLIST.md`, with done, pending, needs-you and skipped states.
- [ ] Every message is short, ends with `Next:`, and offers numbered options. All UI blocks fit 78 columns and read fine with colour off and in ASCII mode.
- [ ] Article-only path works without running site setup.
- [ ] An article hits its tier minimums (words, H2s, images, internal links), passes `lint_article.py` with zero errors, has images with alt text and a license log, includes an interactive block when the stack supports it, and stops at the review gate.
- [ ] No invented facts: every missing fact appears as `[VERIFY]` in the final list.
- [ ] No secrets in any file; no commits, pushes or deploys by the plugin.
- [ ] Works on Windows, macOS and Linux (Python stdlib only).
- [ ] README has install steps for both tools, taken from verified docs, and the author credits.

---

## 20. Not in v1 (leave simple hooks, don't build)

Real localization per market (Russian and Chinese versions with local examples), monitoring and content refresh, AI-answer citation checks, social snippets per market (WeChat, VK, Telegram), link-building outreach plans, client-ready reports. Add TODO markers in `references/` and keep `state.json` flexible enough to add them later.

---

**Start now:** do phase 0, post a 15-line build plan, and continue through the phases without waiting unless you're blocked.
