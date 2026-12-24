---
id: infographic-style
status: current
read_when: >-
  Building, reviewing or rebuilding an Equinet infographic or diagram, or
  running the /equinet-infographic skill. The canonical style reference from
  2026-12-01; supersedes the 840 px skill style for desktop graphics.
depends_on: tokens.css
verified: 2026-12-01
---

# Infographic style — the 2026-12 reference set

Twenty-two finished infographics from Figma, added 2026-12-01. Unlike
`assets/marketing/` (audit trail only), **this folder is the style the
`/equinet-infographic` skill draws**: every measurement in the skill's
`eqg.py` and `references/visual-language.md` comes from these files. When the
style changes, change the files here first, then re-measure.

The files stay as Figma drew them, apart from the corrections logged at the
bottom. They are reference artwork, not module assets: they carry live text
but no `data-role` annotation, so place a *generated* graphic on a page, not
one of these.

## Canvas

**Desktop graphics are exactly 1200 px wide; height follows content.** Owner
decision 2026-12-01, replacing the 840 px rule of 2026-11-21. Phone versions
stay at **360 px** with the phone type scale below. Graphics are transparent:
the page section supplies the ground (all 22 files are; the full-size white
rects inside them are Figma clip paths, not backgrounds).

**Show them at 1200 CSS px.** The type sizes below are tokens only at 1:1. In
a 760 px article column, 24 px body text renders at about 15 px — and the
orange-on-pale-orange pairing (3.72:1) passes WCAG only as *large* text
(≥ 24 px). Below roughly 1100 px of container, use the phone version or
accept that pairing fails. This is the accessibility cost of the 1200 width.

## Type — every size is a token at 1:1

| Role | Desktop (1200) | Phone (360) | Weight | Colour |
| --- | --- | --- | --- | --- |
| Graphic title | 36 `fontsize-section-heading` | 20 `h5` | 600, `letterspacing-card-heading` | `color-heading` |
| Subtitle under the title | 24 `h4` | 16 `body` | 400 | `color-body` |
| Box name | 32 `h3` | 18 `h6` | 600 | `color-heading` |
| Compact name (strips, tables) | 24 `card-heading` | 16 `body` | 600 | `color-heading` |
| Description | 24 `h4` | 16 `body` | 400 | `color-diagram-text` |
| Small text, chips, footnotes | 20 `h5` | 14 `small` | 400 | `color-diagram-text` / `color-body` |
| Eyebrow (container header) | 20 `h5`, UPPERCASE, 0.14em | 14, 0.14em | 600 (phone 700) | `color-heading` |
| Badge numeral | 24 `h4` | 16 `body` | 400 | `color-orange--dark` (phone: `color-heading`) |

These are SVG text roles, not the HTML components: the infographic eyebrow
is `color-heading`, while README rule 10a's orange `.eq-eyebrow` governs
section labels on a page. Line boxes: 44 title, 40 name, 30 body, 26 small (desktop). Font: Source Sans
Pro. The 0.14em eyebrow tracking has no token (`kicker` is 0.2em,
`kicker--lg` 0.1em) — logged, not promoted.

## Colour roles

| Role | Token | Note |
| --- | --- | --- |
| Description text | `color-diagram-text` (`#515A74`) | New 2026-12-01. 6.30:1 on a card, 5.86:1 on the tint |
| Card fill | gradient `color-surface--alt` → `color-surface` | top to bottom |
| Card / chip / table outline | `color-border` 1 px | decorative (2.0:1) |
| Panel (solid group) | `color-charade-50` + 1 px `color-border` | e.g. "Production" |
| Container (dashed group) | `color-diagram-tint--pale` + 1 px dashed `color-diagram-line` | e.g. "Front office" |
| Absent / option box | `color-charade-50` + dashed `color-diagram-line` | something missing, or a choice not yet made |
| Focus — the problem, the starting point | `color-orange--pale` + 1 px dashed `color-orange--dark`; text `orange--dark` (desktop only) | phone text: heading / diagram-text |
| Point — the answer, the outcome, the hub | `color-navy`; name `color-surface`, description `color-diagram-tint--pale`, icon `color-orange--light` | at most one *kind* of point per graphic; parallel outcomes may repeat it |
| Connector line + arrowhead | `color-diagram-connector` (`charade-300`) | **decorative**; see Connectors |
| Port tab, node dot | `color-diagram-line` | 4.39:1 on a card ground: these carry the link |
| Card icon | `color-orange` (3.14:1); `orange--dark` on pale orange; `diagram-text` in a container | |
| Icon tile | `color-night-default`, icon `color-surface` | 80 px, radius 9 |

## Boxes and parts

| Part | Measured at 1200 |
| --- | --- |
| Radius | 7 (`radius-card`) on everything except chips (7.5) and tiles (9) |
| Card padding | 32 (`space-lg`); compact cards 24 (`space-md`) |
| Name → description | 12 (`space-xs`) |
| Container padding | 48 (`space-2xl`) |
| Sibling gap | 24 (`space-md`); 12 (`space-xs`) in strips and table rows |
| Gap carrying a connector | 72–88 measured; the skill uses 80 (`space-2xl` + `space-lg`) |
| Title → content | 48 (`space-2xl`) below the last title or subtitle baseline |
| Canvas sides / top | 24 (`space-md`) |
| Dash pattern | 22 22 (rounded shapes 42 42) |
| Number badge | 36 px square outline, 2.5–3 px stroke, numeral 24 — orange on the side that matters, `diagram-text` ("slate") on the reference side |
| Chip | 41 tall, 1 px `color-border`, 20 px text |
| Icons | Lucide at its **native stroke** (3 px at 36 px; 48 px for a centred hero icon) — see Open decisions |
| "•••" | three dots top right; the skill draws them only on a hotspot, where they mean "more" |

Shadows: top-level cards and point boxes take `shadow-card--hover`
(−4 34 34, .07) exactly; small items (chips, role pills) take `shadow-card`.
Focus, container and panel boxes are flat.

## Connectors

The direction is the reverse of the 2026-11 skill and of `illustrations/flows/`:

**port tab on the source edge → line → filled rounded arrowhead → node dot on
the target edge.** Tab 30 × 11 lying along the edge, dot r 11, line 3.5 px,
arrowhead about 15 × 17, rounded elbows r 20. A fan-out shares one tab; a
fan-in gives each source its own tab.

The line and arrowhead are `charade-300` at 2.0:1, below the 3:1 WCAG 1.4.11
asks of meaningful graphics. **Owner decision 2026-12-01: keep it.** The tab and
dot (`diagram-line`, 4.39:1) mark both ends of every link, so the link is
perceivable without the line. A connector therefore always has its tab and
dot; a bare line is never allowed. Indirect links ("relates to") are a dotted
`charade-300` line with a tab and no arrowhead or dot.

## Recipes — which file shows what

"eqg" means the skill builds it; "by hand" means draw it from the file with
eqg primitives and tokens.

| Recipe | Reference file | Built by |
| --- | --- | --- |
| Hub with dotted spokes | `infographic-perception-gap-commercial-system` | eqg (worked example) |
| Chain, then fan-out to outcomes | `infographic-perception-gap-difference-in-view` | eqg (worked example) |
| One question → several answers → one total | `infographic-perception-gap-good-opportunity` | eqg (worked example) |
| Same method in two settings | `infographic-perception-gap-test` | eqg (worked example) |
| Agree first, then fan out to choices | `infographic-perception-gap-picture-first` | eqg (worked example) |
| Two groups compared | `infographic-perception-gap-set-of-measures` | eqg |
| Question sheet for several roles | `infographic-perception-gap-questions` | eqg (chips, badges, container) |
| Ladder of claims | `infographic-commercial-positioning-each-rung-up` | eqg |
| Role table | `infographic-commercial-positioning-rule-a-supplier` | eqg, rules by hand |
| Journey strip with phase brackets | `infographic-commercial-positioning-shortlist-set` | eqg, brackets by hand |
| Two-axis quadrant with chips | `infographic-commercial-positioning-claims-cluster` | eqg |
| Cause → effect → named trap | `infographic-commoditisation-trap` | eqg |
| "vs" comparison | `infographic-feature-led-vs-truth-led` | eqg |
| Foundation feeding two kinds of work | `infographic-reactive-marketing-foundations` | eqg |
| Input → process → output | `infographic-reactive-marketing-request-queue` | eqg, brackets by hand |
| Loop with forces holding it | `infographic-reactive-marketing-dilemma-loop` | arcs by hand |
| Segmented wheel | `infographic-commercial-positioning-customer-profile` | by hand |
| Gauge stat row | `infographic-b2b-buyers-choosing-vendors` | by hand; figures need a source |
| Big-number stat cards | `infographic-commoditisation-trap-pricing-pays-off` | by hand |
| Numbered self-test cards | `infographic-commoditisation-trap-self-test` | by hand |
| Bar chart with delta bracket | `infographic-contract-manufacturing-market` | rebuild from data with its source (rule 14) |
| — | `infographic-reactive-marketing-journey` | **not a recipe**: 18 px text and orange chevrons, an earlier iteration |

## Open decisions

1. **Icon stroke. Ruled 2026-12-24.** Rule 8 now says every icon draws a true 1.5px
   line at every size. The 22 files still draw the native 3 px at 36 px, so their
   icons need reworking to 1.5 px (`vector-effect: non-scaling-stroke`).
2. **Contrast failures drawn with valid tokens, left as drawn.** Measured
   per text element:
   - `…pricing-pays-off`: the 18 px source lines in `charade-400` (2.97:1)
     and `diagram-line` (4.46:1) on the `charade-50` card.
   - `…each-rung-up`: two 20/600 eyebrows in `charade-400` on tints
     (2.7–3.0:1), and the 20/600 `orange--light` eyebrow on navy (4.15:1).
   - 18–20 px `orange--dark` text on pale orange (3.72:1, not large text):
     `…journey` (six labels), `…rule-a-supplier` ("where regulated"),
     `…reactive-marketing-foundations` (the eyebrow).

   The skill reproduces none of them: its eyebrows use `color-heading`,
   footnotes `color-body`, and orange text appears only at 24 px or more.
3. **Copy only the author can fix.** `…rule-a-supplier`: the Quality row's
   "What it weighs" repeats "Not yet buying, view still form" from the
   shortlist graphic. `…self-test`: card 3 repeats the title "The logo-swap
   test". `…feature-led-vs-truth-led`: "ISO 13485 certification cleanroom"
   probably means *certified*.

## Corrections made on arrival (2026-12-01)

Applied with the owner's approval ("fix copy errors and off-token colours, and
list every change"). Every file also gained `role="img"` and a `<title>`
naming it, and was renamed to the `<group>-<subject>` convention.

| File | Exported as | Changes |
| --- | --- | --- |
| `infographic-b2b-buyers-choosing-vendors.svg` | `B2B-buyers-choosing-vendors-graph.svg` | — |
| `infographic-contract-manufacturing-market.svg` | `Global-contract-manufacturing-market-2025-2030-graph.svg` | layer ids decoded |
| `infographic-commercial-positioning-customer-profile.svg` | `commercial-positioning-customer-profile_111826.svg` | layer ids decoded; 11× U+2028 removed |
| `infographic-commercial-positioning-each-rung-up.svg` | `commercial-positioning-each-rung-up_111926-1132.svg` | “Each rung up us harder” → “Each rung up is harder” |
| `infographic-commercial-positioning-rule-a-supplier.svg` | `commercial-positioning-rule-a-supplier_111826.svg` | — |
| `infographic-commercial-positioning-shortlist-set.svg` | `commercial-positioning-shortlist-set_111826.svg` | “view still form” → “views still forming” |
| `infographic-commercial-positioning-claims-cluster.svg` | `commercial-positioning-sit-in-a-clutter_111826.svg` | — |
| `infographic-commoditisation-trap-pricing-pays-off.svg` | `commoditisation-trap-pricing-pays-off_111926.svg` | “operating profit just a 1%” → “operating profit from just a 1%” |
| `infographic-commoditisation-trap-self-test.svg` | `does-the-commoditisation-trap-apply-to-you-stepchart.svg` | layer ids decoded; 2× U+2028 removed |
| `infographic-commoditisation-trap.svg` | `the-commoditisation-trap-diagram-2026.svg` | “commodinization” → “commoditisation” |
| `infographic-feature-led-vs-truth-led.svg` | `feature-led-vs-truth-led-comparison.svg` | “Truth Led” → “Truth-led”; “reduce  part count” → “reduce part count”; layer ids decoded; 1× U+2028 removed |
| `infographic-reactive-marketing-foundations.svg` | `foundations-feeding-diagram_113026.svg` | “FRQ responses” → “RFQ responses”; layer ids decoded; 4× U+2028 removed |
| `infographic-perception-gap-commercial-system.svg` | `perception-gap-commercial-system-diagram_112526.svg` | “Sees Live opportunities” → “Sees live opportunities”; glow `#FA6632`→`amber-default`; layer ids decoded; 2× U+2028 removed |
| `infographic-perception-gap-difference-in-view.svg` | `perception-gap-difference-in-view-diagram_112526.svg` | `#D04F15`→`amber-600`; layer ids decoded; 1× U+2028 removed |
| `infographic-perception-gap-good-opportunity.svg` | `perception-gap-good-opportunity-diagram_112526.svg` | layer ids decoded; 1× U+2028 removed |
| `infographic-perception-gap-picture-first.svg` | `perception-gap-picture-first-diagram_112526.svg` | “Agreed on the picture first” → “Agree on the picture first”; “seperately” → “separately”; “proplem” → “problem”; layer ids decoded; 1× U+2028 removed |
| `infographic-perception-gap-questions.svg` | `perception-gap-questions-diagram_112526.svg` | “In once sentence” → “In one sentence”; `#D04F15`→`amber-600`; layer ids decoded |
| `infographic-perception-gap-set-of-measures.svg` | `perception-gap-set-of-measures-diagram_112526.svg` | “The Front office reads four” → “The front office reads four”; layer ids decoded; 3× U+2028 removed |
| `infographic-perception-gap-test.svg` | `perception-gap-test-diagram_112526.svg` | `#D04F15`→`amber-600`; layer ids decoded; 1× U+2028 removed |
| `infographic-reactive-marketing-journey.svg` | `reactive-marketing-journey-diagram-113026.svg` | `#D04F15`→`amber-600` |
| `infographic-reactive-marketing-dilemma-loop.svg` | `the-dilemma-loop-diagram_113026.svg` | stray connector segment removed; layer ids decoded; 5× U+2028 removed |
| `infographic-reactive-marketing-request-queue.svg` | `the-request-queue-diagram_113026.svg` | layer ids decoded; 1× U+2028 removed |

"Layer ids decoded": Figma wrote curly quotes and line separators into layer
names as UTF-8 bytes (`&#226;&#128;&#168;`), which read as mojibake. "U+2028
removed": the same line separators left at the end of visible lines, which
some renderers draw as a box. Neither changes what the graphic shows.
