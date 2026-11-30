---
name: seo-me-audit
description: "Use for SEO ME technical audits and proposed fixes. Skip for article drafting."
---

Run scripts/audit.py on built HTML or checked-in HTML and inspect relevant source templates. Confirm production routes and inspect status, redirects and HTTPS only for public pages the user authorized. Report skipped tests and use a free public speed test when reachable. Check redirects, links, titles and descriptions, canonical, noindex, alt, large images, viewport, and site-wide basics.

Write seo-me/reports/audit-YYYY-MM-DD.md. On resume, use the latest report and saved Technical audit note to pick up outstanding repairs. Mark Technical audit needs_you while a decision is pending and record the report path and next action in its note. Preview a diff and ask Apply the fixes? Offer Apply selected fixes, Show details, Keep report. Use apply.py and hash guards for approved changes. Mark Technical audit done when approved fixes are complete or the user chooses to keep the report. Update state and native checklist. End with Next:.
