# Long-form and pillar articles

## Length tiers

| Tier | Words | H2 sections | Use when |
|---|---|---|---|
| standard | 2,000-3,000 | 6-9 | narrow question, low competition |
| long | 4,000-6,000 | 10-15 | most commercial and how-to topics |
| pillar | 7,000-12,000 | 15-25 | the main page for a topic, default for this site |
| mega | 12,000+ | 25-40 | the user asks for "super huge", "everything about X" |

Default is **pillar** unless the user names a size. If they say "bigger", go up a tier. The lint script takes `--tier`.

## Why articles come out small

A model writes in one pass, then wraps up. Fix it with structure: a topic map first, one file per section, a running word count, and no closing section until the count is reached.

## Step 1: topic map (before the outline)

List every distinct question a reader has about the topic. Group them by angle:

- Basics: what it is, who it's for, how it works
- Step-by-step: each step gets its own H2 or H3
- Options and comparison: each option gets its own H3 with specifics
- Costs: ranges, what changes the price, hidden costs, how to save
- Time and timing: best season, how long it takes, deadlines
- Location and logistics: where, how to get there, local transport, accessibility
- Requirements: documents, permits, rules, eligibility
- Preparation: checklist, what to bring or ask
- Mistakes and myths
- Alternatives, and when not to do it
- Tools, templates and resources, including the site's own
- Real examples and cases from the user
- Safety, risk, legal or compliance points
- Glossary of terms readers will meet
- Troubleshooting: what if it goes wrong
- What readers read next (these become internal links or new post ideas)

Sources for the map: headings of the pages that currently rank, People Also Ask, related searches, forum and community questions, the user's notes, questions the user's customers actually ask.

Each map item is one distinct query. If two items answer the same thing, merge them.

## Step 2: outline from the map

- Turn map items into H2s (and H3s where an H2 splits). Pillar: 15-25 H2s. Mega: 25-40.
- H2 sections run 400-700 words. H3 sections run 150-300.
- Order by reader journey, not by importance to you: understand, decide, prepare, do, fix, go further.
- Decide per section: plain text, table, list, or widget (see `widgets.md`).

## Step 3: depth per section

Each section follows this shape, varied so it doesn't read as a template:

1. Answer in the first two or three sentences.
2. Explain with specifics: numbers, names, steps, conditions.
3. A real detail from the user's notes, or a sourced fact.
4. A decision aid where one exists: table, list, rule of thumb.
5. A mistake or tip.
6. An internal link, a widget or a service mention only where it genuinely fits.

## Step 4: build in files

Work in `work/<slug>/` so no single output gets too long:

```
work/<slug>/
  facts.md          every fact, number, source URL, and open [VERIFY]
  outline.md
  sections/
    00-intro.html   h1, direct answer, key takeaways, <!--TOC-->
    01-<name>.html  one H2 section each, 400-700 words
    ...
    90-cta.html
    95-faq.html
    99-schema.html
  article.html      built by scripts/assemble.py
```

- Write one section file at a time. Don't emit more than about 1,500 words per Write call.
- After every 3 sections run `python scripts/assemble.py work/<slug> --status --tier pillar` and read the running total.
- Keep writing until the status shows the tier minimum. A shortfall means going back to the topic map for the next uncovered angle. It does not mean stretching sentences or repeating points.
- Don't write 90-cta, 95-faq or 99-schema until the body is done.
- If the real material runs dry (you'd be guessing or generalising), stop and ask the user for more notes, screenshots, numbers or cases. Don't pad.

## Step 5: navigation for huge articles

- Table of contents at the top, built by the assemble script from H2 ids (and H3 ids where present).
- A key-facts table or "quick answers" box near the top.
- "Jump to" lines for different readers, e.g. "Planning a first visit? Go to [section]."
- Optional "Back to top" link after every 3-4 sections: `<p><a href="#top">Back to top</a></p>` with `id="top"` on the H1.
- Glossary near the end as a `<dl>` if the topic has jargon.

## The padding test

A section earns its place only if it:
1. answers a query nothing else in the article answers, and
2. contains at least two specifics (numbers, names, steps, conditions, examples).

Length comes from coverage, never from longer sentences, repeated points, or generic filler.

## Very large pieces

Above about 12,000 words, tell the user which sections could become their own cluster posts (and link back to the pillar). Still write the huge version if that's what they asked for.
