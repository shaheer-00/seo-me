---
name: seo-me-setup
description: "Use for SEO ME site setup or continuation. Skip for article-only work."
---

Read the plugin's references/engines.md and references/stacks.md. Ask only for missing market, language, AI crawler policy and required brand settings. Detect existing tools, routes and block permissions, and save the options in config.md. Mark unsupported steps skipped with a reason.

1. Inventory real indexable URLs with dates, language alternates and image URLs when known. Write the approved inventory (origin, title, summary, ai_policy, engines, pages, optional public_dir) to seo-me/.local/ and use scripts/setup_index.py to preview and apply robots.txt, sitemap.xml and llms.txt. Preserve existing crawl restrictions. Generate llms-full.txt only if useful. Avoid implying search-engine reliance on llms.txt.
2. Generate a public IndexNow key and key file only for opted-in participating engines. Use indexnow.py to preview changed-URL submissions, then submit only on request after checking the live key.
3. Use scripts/gen_schema.py with confirmed facts to generate Organization, WebSite and truthful BreadcrumbList where appropriate. LocalBusiness needs a real address. Check canonical, Open Graph, Twitter, favicon and 404. Use scripts/apply.py to preview or apply generated assets and preserve existing files.
4. For each enabled engine, write an engines/ note and scoped checklist step with `state.py add LABEL "SEARCH ENGINES"` with verification method, dates and sitemap status. Use the portal-provided public value, format it as the approved tag, file or DNS TXT, and prompt via ui.py needs-you for login, DNS or ownership approval. When verified, use documented sitemap API if connected or give the exact portal steps. Stop at the first user dependency.
5. For Growth/Full, draft About, Contact, Privacy and Author with assets/templates/trust.md and real details. Route technical fixes through seo-me-audit. Ask for analytics IDs for GA4 and Clarity globally, Metrica in Russia/CIS, Tongji in China. Check consent needs and stack placement before enabling tags.
6. If you find a genuine address or service area, prepare name, address and phone with user confirmation. Prepare market-specific profile steps for Google Business Profile, Bing Places, Yandex Business, Baidu Maps or Naver Place and pause for user-owned creation. Otherwise mark Local SEO skipped.
7. Continue to keyword planning and then the first three articles for Growth, or internal link map and approved waves for Full.

Mirror task status and file hashes after each step. Show a diff before edits, save status, repeat UI blocks, and end with numbered options and Next:.
