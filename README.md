# SEO ME — SEO plugin for Claude Code and Codex

**Your site, found everywhere.** Type `seo me` to set up website SEO, audit an existing site, or plan and draft content. SEO ME gives you a checklist and saves your progress in your project so you can pick up where you left off.

![SEO ME terminal demo showing first run, the setup checklist, and a resumed session](docs/images/seo-me-terminal.gif)

## What can I do with it?

- **Set up website SEO.** Prepare `robots.txt`, XML sitemaps, `llms.txt`, structured data, and IndexNow. Get guided setup for search engines relevant to your market.
- **Audit an existing site.** Find issues such as broken local links, missing titles or canonical tags, and images without alt text. Review proposed changes as a diff.
- **Plan content.** Use your own search data when available, group keywords into topics, and spot overlap with existing pages.
- **Draft an article.** Start with a topic and your source material. Build an outline, add licensed images and optional interactive blocks, and review the finished draft before it goes live.

SEO ME recognizes static HTML, WordPress, Next.js, Astro, Nuxt, SvelteKit, Gatsby, Vite, Hugo, Jekyll, PHP, and Shopify themes. The workflow uses the files and publishing conventions in your project. Hosted site builders may need dashboard steps.

## Install SEO ME

You’ll need **Python 3.10+** available in your host’s shell.

```sh
git clone https://github.com/shaheer-00/seo-me.git
cd seo-me
```

### Claude Code

1. From the checkout, register the local marketplace with `/plugin marketplace add /absolute/path/to/seo-me`, then run `/plugin install seo-me@seo-me-local` inside Claude Code.
2. Open your website project and type **`seo me`** or run `/seo-me:seo-me`.

For a one-session test, use `claude --plugin-dir /absolute/path/to/seo-me`. The standalone installer adds the bare `/seo-me` command. [Claude Code installation details](docs/install.md#claude-code)

### Codex

1. From the checkout, run `codex plugin marketplace add .`.
2. Restart the desktop app and install **SEO ME** from **seo-me-local**.
3. Open your website project and type **`seo me`** or select **`$seo-me`**.

[Codex installation details](docs/install.md#codex)

## Pick a starting point

- **Basic** prepares indexing files, site schema, and search-engine setup.
- **Growth** adds a technical audit, trust pages, analytics setup, and a 30-topic plan.
- **Full** adds a 100-topic plan, an internal link map, and article batches with review between drafts.

You can also choose **Write an article** or **Audit and fix** from the first menu. The `seo-me/` folder holds your settings, checklist, notes, and drafts. Keep API credentials in environment variables. Publishing stays in your hands.

## Project links

[Supported stack paths](references/stacks.md) · [Verification notes](docs/verified.md) · [Release notes](CHANGELOG.md) · [MIT license](LICENSE)

**Shaheer**

[![Website](https://img.shields.io/badge/msxmd.com-334155?logo=googlechrome&logoColor=white)](https://msxmd.com)
[![Instagram](https://img.shields.io/badge/Instagram-C13584?logo=instagram&logoColor=white)](https://www.instagram.com/shaheer0.0/)
[![GitHub](https://img.shields.io/badge/GitHub-24292F?logo=github&logoColor=white)](https://github.com/shaheer-00/)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/shaheer0.0)
