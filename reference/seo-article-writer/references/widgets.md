# Interactive widgets and rich elements

Use a widget when the reader needs to *do* something with the topic: get somewhere, choose, budget, plan, time it, check eligibility. Skip widgets for pure explainers. A widget that doesn't help the reader is decoration.

## Pick the widget from the topic

| Reader intent | Widget | Template |
|---|---|---|
| Get to a place (airports, stations, routes, distances) | Gateway map with filters and ranked cards | `assets/widgets/gateway-map.html` |
| Choose between options (hotels, plans, tools, providers, routes) | Filterable, sortable comparison cards | `assets/widgets/compare-cards.html` |
| Work out a cost, quantity or date | Calculator with live results | `assets/widgets/calculator.html` |
| Plan days or a schedule | Itinerary with day tabs | `assets/widgets/itinerary-tabs.html` |
| Best time / season | Month bars (build bespoke from the cards or calculator pattern) | none |
| "Which one suits me" | Short decision finder (3-5 questions, 1 result) | none |
| Prepare | Checklist, or `<details>` accordion | plain HTML |

The templates are starting points. Build a new widget when the topic calls for one (timeline, before/after, eligibility checker, price table with toggle), following the rules below. Don't use a widget just because the template exists.

## Using a template

1. Copy the template to `work/<slug>/sections/NN-<name>.html`.
2. Replace only the `var D = {...}` data block and the colour variables from the design tokens in `assets/company-facts.md`.
3. Put a text fallback directly after the widget (see rule 8).
4. Run the lint script. It checks scoping and external dependencies.

## Rules

1. **Self-contained.** One `<section class="wgt wgt-NAME">` holding an inline `<style>` and `<script>`. No CDN, no external fonts, no external images. Icons are inline SVG.
2. **Scoped.** Every CSS selector starts with `.wgt-NAME`. The script finds its root through `document.currentScript`. Several widgets can sit on one page. No globals.
3. **Data in one place.** All content lives in one `var D = {...}` object at the top of the script. Nothing hard-coded below it.
4. **Honest data.** Use only values from the user's notes or from sources you checked and can cite. If a value is unknown, put `[VERIFY: what]` in the data string. The lint script reports it, and it must be fixed before publishing.
5. **Schematic maps stay schematic.** Coordinates must be real (user-supplied or from a reliable source). The map draws straight or curved indicative routes, never fake roads, and says "Schematic map" in a visible note. Draw a region outline only if the user supplies its points. Distances and drive times are strings from the user's data, never computed by the widget.
6. **Mobile first.** Single column under 860px, tap targets at least 40px, nothing that only works on hover.
7. **Accessible.** Real `<button>` elements, `aria-pressed` on filters, `role="tablist"` pattern for tabs, visible `:focus-visible`, meaning never carried by colour alone, `prefers-reduced-motion` respected.
8. **Text fallback.** The key facts appear again as normal HTML (a table or list) right after the widget. Crawlers and answer engines don't reliably run widget scripts. Never hide the fallback with `display:none`.
9. **Light.** Under 25 KB per widget. No network calls, no timers, no layout shift (reserve height).
10. **On brand.** Colours, radius and heading font come from CSS variables on the widget root (`--wgt-accent`, `--wgt-dark`, `--wgt-bg`, `--wgt-line`, `--wgt-text`, `--wgt-muted`, `--wgt-radius`, `--wgt-head-font`). Body text inherits the theme font.
11. **No tracking.** No cookies, no localStorage, no analytics calls.
12. **Links.** Outbound links open in a new tab with `rel="noopener"`. Google Maps links are built from names or coordinates in the data.
13. **WordPress.** Paste widget blocks into a Custom HTML block (block editor). The classic editor's auto-paragraphing can break scripts. Some optimisation plugins (WP Rocket and similar) may need the page excluded from JS minify or delay. Users without the `unfiltered_html` capability may have scripts stripped.

## Plain-HTML rich elements (no JS)

Use these in any article. Class names only, styled by `assets/widgets/base.css` (paste into Appearance > Customize > Additional CSS):

- `.key-facts`: short box of the 4-6 facts that matter most
- `.callout`: tip or warning, one idea
- `.pros-cons`: two lists side by side
- `<details>` accordion for long FAQ or checklist items
- `<dl>` glossary
- `<table>` comparisons with `<th>` headers
- `<ol class="timeline">` for ordered stages

## Where widgets go

Propose them in the outline step: "Section 4: gateway map, because readers need to compare airports." Build after approval, or straight away if the user said to proceed. Usually 1-3 widgets in a pillar article, 0-1 in a standard one. Place each after the sentence or heading that makes the reader want it, not at the very top.
