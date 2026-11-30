# Agent instructions

Use reference/BUILD.md as the product specification. Keep shared skills in skills/. Run python -m unittest discover -s tests before shipping.

## Releases

Every push must include an annotated version tag (for example, `v0.2.0`) on the commit being pushed. Keep version metadata and the changelog in sync.

## Vercel

Use only the connected GitHub repository, checks and deployment integration. Deploy through a GitHub push or merge. Never invoke the local Vercel CLI or use its local settings or tokens. Verify public results over HTTPS. Report integration blockers.
