# Stack adapter paths

Confirm the actual paths in the project. In all cases inspect existing SEO tooling and avoid duplicate output.
| Stack | Root index assets | Head and analytics | Article and images | Blocks |
| --- | --- | --- | --- | --- |
| Next.js/React | public/ or existing metadata routes | app/layout and route metadata or pages/_document | Existing MDX/content pipeline, public/images | Component or isolated HTML |
| Astro | public/ or existing integration | Shared layout | Existing content collections, public/images | HTML or isolated component |
| Nuxt | public/ | useHead in layout or page | Existing content collection, public/images | Component |
| SvelteKit | static/ | +layout and svelte:head | Content routes, static/images | Isolated component |
| Gatsby | static/ | Head export or shared SEO component | Existing Markdown/MDX, static/images | Component |
| Vite | public/ | index.html and route SEO | Existing content system, public/images | HTML or component |
| Hugo | static/ | layouts/partials | content/ Markdown, static/images | Approved shortcode |
| Jekyll | Site root | _includes/head.html | _posts/ Markdown, assets/images | HTML include |
| WordPress | Web root or existing SEO plugin routes | SEO plugin, child theme, or wp_head hook | Custom HTML draft and Media Library | HTML block with unfiltered HTML permissions |
| PHP | Document root | Shared PHP head include | HTML/PHP drafts and public image folder | Self-contained HTML |
| Static HTML | Served root | Shared template or page head | HTML and images/ | Self-contained HTML |
| Headless CMS | Frontend route/static root | Frontend layout | CMS draft JSON and approved asset backend | Inspect frontend |
| Shopify, Wix, Squarespace | Instructions via supported controls | Theme or approved dashboard custom code | Draft content and platform media | Limited, use static fallback |

Use the actual public URLs, canonical paths, assets and sitemap routes. Never infer production URLs from an ambiguous source tree.
