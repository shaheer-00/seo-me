# WordPress output format

Deliver in this order. Put the metadata in a `.md` file and the article HTML in a separate `.html` file so the HTML can be pasted straight into WordPress.

## File 1: `<slug>-meta.md`

1. **SEO title**: max 60 characters, primary keyword near the front.
2. **Slug**: lowercase, hyphens, 3-5 words, no dates, no stop-word padding.
3. **Meta description**: max 155 characters, includes the keyword, written like a human, no pitch language.
4. **Excerpt**: 1-2 sentences for the WordPress excerpt field.
5. **Focus keyword**.
6. **Category**: ONE from the list in `assets/company-facts.md`. If none fit, suggest one new category and say why.
7. **Tags**: 4-8, lowercase, specific, not duplicating the category name.
8. **Featured image**: file name, alt text, caption.
9. **Image plan table**: placement, file name, alt text, asset needed.
10. **Internal link map**: anchor text, target URL, section.
11. **New post ideas** for the cluster, with the link each would give back.
12. **Open items**: every `[VERIFY]` and `[REAL IMAGE NEEDED]`.

## File 2: `<slug>.html`

Order inside the file:

1. Article body (`h1`, direct answer, key takeaways, TOC, sections, CTA box, closing next step)
2. FAQ section
3. FAQPage JSON-LD
4. Article JSON-LD (omit if the user's SEO plugin already outputs it)

### HTML rules

- Allowed tags: `h1 h2 h3 p ul ol li dl dt dd details summary table thead tbody tr th td figure img figcaption a strong em blockquote script`, plus `<div class="cta-box">`, plain-HTML classes from `assets/widgets/base.css`, and widget blocks (`<section class="wgt wgt-NAME">` with their own `<style>` and `<script>`).
- No inline `style` attributes outside widgets, no span wrappers, no empty paragraphs.
- Every widget is followed by a plain-text fallback (table or list) of its key facts.
- Every H2 has an `id` (lowercase-hyphens) used by the table of contents.
- Table of contents: `<ul>` of `<a href="#id">` links.
- Only one H1. WordPress themes usually render the post title as H1, so if the user says so, omit the H1 from the body and tell them.
- External links: `target="_blank" rel="noopener"`. Internal links: plain `<a href>`.
- Tables need `<th>` header cells.

### FAQ

```html
<h2 id="faq">Frequently asked questions</h2>
<h3>Question text?</h3>
<p>Answer, 30-60 words.</p>
```

### FAQPage JSON-LD

The questions and answers must match the visible FAQ text exactly.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Question text?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Answer text."
      }
    }
  ]
}
</script>
```

### Article JSON-LD

Use placeholders for anything unknown. Don't guess dates.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SEO title",
  "description": "Meta description",
  "image": "https://example.com/wp-content/uploads/featured-image.webp",
  "author": { "@type": "Person", "name": "AUTHOR NAME" },
  "publisher": { "@type": "Organization", "name": "SITE NAME" },
  "datePublished": "YYYY-MM-DD",
  "dateModified": "YYYY-MM-DD"
}
</script>
```

## Pasting into WordPress

- Block editor: add a Custom HTML block and paste the body. Or paste into the Code editor view.
- Classic editor: use the Text tab.
- Put the schema scripts in a Custom HTML block at the end of the post.
- Widgets also go in Custom HTML blocks. Add the `base.css` content to Appearance > Customize > Additional CSS once.
- Long articles: paste `article.html` in one Custom HTML block, or split at H2 boundaries into several blocks if the editor lags.
- If Rank Math or Yoast generates FAQ or Article schema, don't add the same type twice.
- Paste title, slug, meta description and focus keyword into the SEO plugin fields. Set category and tags in the sidebar. Upload images with the planned file names and alt text.
