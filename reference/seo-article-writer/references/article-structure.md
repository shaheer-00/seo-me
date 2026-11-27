# Article structure

## Layout (in order)

1. **H1** with the primary keyword. Natural, not stuffed.
2. **Direct answer block**, 40-60 words, immediately under the H1. A plain answer to the main query. No scene-setting, no "In today's world". This is what featured snippets and answer engines lift.
3. **Key takeaways**, 3-5 bullets. Each carries a specific fact, not a vague summary.
4. **Table of contents** with jump links. Every H2 gets an `id`.
5. **Body**, H2 sections sized by the tier in `expansion.md` (standard: 6-9 sections of 200-350 words; pillar: 15-25 sections of 400-700 words).
   - Phrase H2s as real search questions where natural. Answer in the first sentence or two, then explain.
   - H3 only when a section genuinely splits.
   - Include at least one comparison table or numbered step list where the content calls for it.
6. **Mistakes / what I'd avoid** section built from the user's real notes.
7. **CTA box** (see promotion rules) before the FAQ.
8. **FAQ**, 5-8 questions in People Also Ask style. 30-60 words per answer. Don't repeat the body. Questions must be ones people actually search.
9. **Ending**: one concrete next step. No recap, no motivational close.

## AEO (answer engine) rules

- Lead each section with the answer, then support it.
- Use short, self-contained sentences that can be quoted alone.
- Use definitions in the form "X is Y that does Z" where a term needs defining.
- Name entities precisely: tools, places, laws, versions, prices, with dates where they matter.
- Cite a real source for any claim a reader might doubt. Link to the primary source, not an aggregator.
- Show authorship: author name, role, and a line of real experience. Don't write a fake bio.
- Tables for comparisons, ordered lists for processes, plain paragraphs for everything else.
- Add a visible "Last updated" line if the user's site shows dates. Use a placeholder, don't guess the date.

## Images

- Plan 5-8 images: one featured (1200x630) plus roughly one per 300-400 words.
- For each: placement (after which heading), type (real photo / screenshot / diagram / chart / graphic), what it shows, file name (lowercase-hyphens, .webp), alt text (under 125 characters, descriptive, no "image of"), caption where useful.
- Prefer real screenshots, charts, diagrams and photos. If the user hasn't supplied the asset, mark `[REAL IMAGE NEEDED: what to capture]` and give a short prompt for a clean fallback illustration.
- Primary keyword appears in the featured image alt text and file name, naturally. Other alts describe the image, not the keyword.
- HTML: `<figure><img src="" width="" height="" loading="lazy" alt=""><figcaption></figcaption></figure>`. Featured image is not lazy-loaded.

## Internal and external links

- 5-8 internal links from the existing posts list in `assets/company-facts.md`, placed where the reader would want the next piece. Descriptive anchor text, never "click here" or "read more".
- Link one pillar or hub page if it exists. Don't link the same URL twice. Spread links through the article.
- 1-3 external links to authoritative sources the user supplied or that you are certain exist. Add `target="_blank" rel="noopener"`.
- If an internal link target doesn't exist in the list, don't invent a URL. Put it in the "new post ideas" list instead.
- End with 3-5 new post ideas that would strengthen the cluster, each with the internal link it would send back to this article.

## Promotion of the site's own services and features

- Promote only where the service or feature solves the exact problem being discussed in that section.
- Say what it does, who it suits, and one real proof point from `company-facts.md`. Say who it is NOT for.
- Four placements total: one light mention in the first third, one contextual mention mid-article tied to a specific step, one CTA box before the FAQ, one low-pressure line in the ending.
- If a free tool, template or resource fits, point to that before the paid service.
- No hype or pressure: no "best in class", "revolutionary", "act now", "limited time".
- Never invent results, case studies or testimonials.
- CTA box format:

```html
<div class="cta-box">
  <h3>Short plain heading</h3>
  <p>One or two sentences on the problem and what the service does about it.</p>
  <p><a href="URL">Descriptive button text</a></p>
</div>
```

## Length

Set by the tier in `expansion.md` (standard, long, pillar, mega). Default is pillar. Don't pad to hit a number: add distinct sections from the topic map instead. For anything above standard, the layout above scales by adding H2 sections, not by lengthening each one.
