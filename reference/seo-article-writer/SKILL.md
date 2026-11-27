---
name: seo-article-writer
description: Write long-form, pillar-scale, human-sounding SEO and AEO articles for a WordPress site, with title, slug, meta, category, tags, images, internal links, FAQ, JSON-LD schema, natural promotion of the site's own services, and interactive widgets (route maps, comparison cards, calculators, itineraries) where the topic needs them. Use when the user asks for a blog post, article, pillar page, or a refresh of an existing post. Do not use for product descriptions, ad copy, social posts, or unrelated code tasks.
---

# SEO article writer (WordPress)

Write like a practitioner explaining something to a smart reader. The goal is an article that ranks, gets quoted by answer engines, is as complete as the topic deserves, and doesn't read like generated filler.

## Files in this skill

- `assets/company-facts.md`: services, features, URLs, tone, design tokens, categories, existing posts. Read it first. Placeholder fields mean unknown: ask or mark `[VERIFY]`, never invent.
- `references/expansion.md`: length tiers, topic map, section-file workflow, padding test.
- `references/article-structure.md`: section layout, AEO rules, images, links, promotion rules.
- `references/widgets.md`: when and how to build interactive widgets; plain-HTML rich elements.
- `references/humanizing.md`: banned words, rhythm rules, rewrite pass.
- `references/wordpress-output.md`: exact output format, HTML rules, schema templates.
- `assets/widgets/`: `gateway-map.html`, `compare-cards.html`, `calculator.html`, `itinerary-tabs.html`, `base.css`.
- `scripts/assemble.py`: joins section files, builds the TOC, reports word count against the tier.
- `scripts/lint_article.py`: checks the finished article. Always run it before delivering.

## Length

Default tier is **pillar** (7,000-12,000 words, 15-25 H2s). Tiers: standard 2,000+, long 4,000+, pillar 7,000+, mega 12,000+. If the user says the article is too small or asks for "huge", go up a tier. Length must come from coverage of distinct questions, not padding. Read `references/expansion.md`.

## Workflow

Follow in order. Don't skip the brief, don't write the article in one pass.

1. **Brief.** Read `assets/company-facts.md`. Confirm or ask for: topic, primary keyword, 3-6 secondary keywords, audience, search intent, tier, and the user's real material (experience, numbers, mistakes, cases, screenshots, source links). If they have no real material, ask for at least one real example. If still none, proceed but mark each gap `[VERIFY: ...]`.
2. **Research.** If web search is available, check what currently ranks, People Also Ask, related searches and community questions for the keyword. Save facts and source URLs to `work/<slug>/facts.md`. Don't copy competitors' structure or wording.
3. **Cannibalization check.** Compare against the existing posts list. If a post already targets this keyword, say so and suggest updating it or a different angle.
4. **Topic map.** List every distinct reader question grouped by angle (see `expansion.md`).
5. **Outline.** From the map: SEO title, slug, H1, H2/H3 structure for the tier, image plan, internal link plan, promotion placements, and a **rich-elements plan**: for each section, text / table / list / widget. Propose widgets here with a one-line reason each. Show the outline and wait for approval unless the user said to go ahead.
6. **Draft in section files.** One file per H2 in `work/<slug>/sections/`, about 400-700 words each, max about 1,500 words per Write call. Apply `humanizing.md` while writing. After every 3 sections run `python scripts/assemble.py work/<slug> --status --tier <tier>`. Keep going until the tier minimum is reached. Don't write the CTA, FAQ and schema files until the body is done. If real material runs out, stop and ask for more instead of padding.
7. **Widgets.** Build approved widgets from `assets/widgets/` (or bespoke, following `widgets.md`). Each gets a plain-text fallback directly after it.
8. **Assemble.** `python scripts/assemble.py work/<slug>` writes `article.html` with the TOC built in. Create the metadata file per `wordpress-output.md`.
9. **Lint.** `python scripts/lint_article.py work/<slug>/article.html --keyword "<primary keyword>" --tier <tier> --domain <site domain>`. Fix every error and re-run until clean. Fix or justify warnings.
10. **Deliver** `article.html`, the meta file, and the list of `[VERIFY]` and `[REAL IMAGE NEEDED]` items. Keep the closing message short.

## Hard rules

- Never invent statistics, quotes, studies, prices, distances, times, coordinates, rankings, testimonials or client results. Missing fact: `[VERIFY: what's needed]`.
- Every section carries something specific: a number, name, step, cost, example or mistake. If a paragraph fits any site on the internet, rewrite or delete it.
- At least one experience detail from the user per 1,000 words, and clear opinions including what not to do. Experience details come from the user's notes, never from imagination.
- The article must be useful on its own. Promotion comes from the problem being solved in that section.
- No em dashes. No banned words (see `humanizing.md`).
- Final output is clean HTML. Allowed extras: `<div class="cta-box">` and widget blocks (`<section class="wgt wgt-NAME">`). No inline styles outside widgets.
- Widgets: self-contained, scoped, honest data, text fallback present. See `widgets.md`.

## Refresh mode

If the user supplies an existing post to update: keep the URL, keep what already ranks, update stale facts, add the direct answer block, FAQ and schema, add new sections from the topic map, add new internal links and widgets where useful, and report what changed. Don't rewrite sections that work.

## Delivery note

Tell the user if Rank Math or Yoast already outputs Article schema (skip Article JSON-LD and keep FAQ only, to avoid duplicates), and that widget blocks go into a Custom HTML block.
