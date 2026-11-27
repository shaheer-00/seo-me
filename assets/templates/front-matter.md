# Article output metadata

Use the site's actual schema and supported draft fields.

For Markdown or MDX, start with:

    ---
    title: "[VERIFY: editorial title]"
    description: "[VERIFY: search description]"
    slug: "[VERIFY: approved slug]"
    draft: true
    ---

For Jekyll or Hugo, adapt the filename and date or publishDate following the existing convention while keeping the draft private. For static HTML and PHP, keep the output in seo-me/articles/ until handoff. For WordPress supply the annotated Custom HTML and Media Library upload list. For a headless CMS, match its draft object model and preview a JSON diff. Keep date assignment local, with no auto-push.
