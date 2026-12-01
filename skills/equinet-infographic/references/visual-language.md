---
id: infographic-visual-language
status: current
read_when: >-
  Building or checking an infographic with eqg.py: the measured sizes, role-to-token table, contrast and connector anatomy of the 2026-12 style.
depends_on: assets/infographics/README.md, tokens.css
verified: 2026-12-01
---

# Equinet infographic vocabulary — 2026-12, measured, with sources

Every number here was measured from `assets/infographics/` in the design-system repo (22 Figma exports, 1200 px,
added 2026-12-01). The repo's `assets/infographics/README.md` is the source of truth; this file is the builder's view
of it. Re-measure when those files change. The 2026-11 vocabulary (840 px, dot-to-tab connectors, orange accent box)
is retired.

## Canvas

| | Desktop | Phone | A4 worksheet |
| --- | --- | --- | --- |
| Width | **1200**, exactly | **360**, exactly | 1123 × 794 |
| Sides / top | 24 / 24 | 16 / 16 | desktop scale |
| Below the lowest shadowed box | 56 | 48 | — |

Owner decision 2026-12-01 (it was 840 from 2026-11-21). Show desktop graphics at 1200 CSS px; see SKILL.md on narrower
columns.

## Type (every size is a token at 1:1)

| Role | Desktop | Phone | Weight | Colour | Line box |
| --- | --- | --- | --- | --- | --- |
| Title | `section-heading` 36 | `h5` 20 | 600, `letterspacing-card-heading` | heading | 44 / 26 |
| Subtitle | `h4` 24 | `body` 16 | 400 | body | 30 / 22 |
| Box name | `h3` 32 | `h6` 18 | 600 | heading | 40 / 22 |
| Compact name | `card-heading` 24 | `body` 16 | 600 | heading | 30 / 22 |
| Description | `h4` 24 | `body` 16 | 400 | diagram-text | 30 / 22 |
| Small, chips, footnote | `h5` 20 | `small` 14 | 400 | diagram-text / body | 26 / 20 |
| Eyebrow | `h5` 20, 0.14em, UPPERCASE | `small` 14 | 600 / 700 | heading | — |
| Badge numeral | `h4` 24 | `body` 16 | 400 | orange--dark (phone: heading) | — |

The reference set also uses 18 px (footnotes, the journey graphic) and 96 px (stat figures); the builder does not go
below 20 on desktop. The 0.14em eyebrow tracking has no token; it is written as a literal and logged in the repo README.

## Palette: role → token, with contrast

| Role | Token | Contrast |
| --- | --- | --- |
| Title, names | `color-heading` | 13.83 on a card top |
| Description, small text | `color-diagram-text` (#515A74, new 2026-12-01) | 6.30 card · 6.39 panel · 5.86 tint · 5.83 pale orange |
| Footnote / source | `color-body` | 9.57 on surface--alt |
| Card fill / outline | gradient `surface--alt` → `surface` / 1 px `color-border` | outline decorative |
| Panel | `color-charade-50` + 1 px `color-border` | — |
| Container | `color-diagram-tint--pale` + 1 px dashed `color-diagram-line` | outline 4.09 on the tint |
| Absent / option | `color-charade-50` + 1 px dashed `color-diagram-line` | — |
| Focus | `color-orange--pale` + 1 px dashed `color-orange--dark` | outline 4.01 on surface--alt |
| Focus text, desktop | `color-orange--dark` | **3.72: large text only (≥24 px at 1:1)** |
| Focus text, phone | heading / diagram-text | 5.83+ |
| Point | `color-navy`; name `surface` 10.52, description `diagram-tint--pale` 9.00, icon `orange--light` 4.15 | |
| Card icon | `color-orange` | 3.14 on a card top |
| Focus icon / badge | `color-orange--dark` | 3.72 on pale orange, 4.01 on a card |
| Container icon | `color-diagram-text` | 5.86 |
| Icon tile | `color-night-default`, icon `color-surface` | 15.05 |
| Connector line, arrowhead | `color-diagram-connector` (→ charade-300) | **2.0, decorative** (see Connectors) |
| Port tab, node dot | `color-diagram-line` | 4.39 on surface--alt, 4.09 on the tint |
| Shadow colour | `color-black` at the token's alpha | — |

`python scripts/palette_audit.py --contrast` recomputes all of these from `tokens.css`.

## Boxes

| `kind` | Fill | Border | Shadow | Use |
| --- | --- | --- | --- | --- |
| `card` | gradient | 1 px border | `md` (top level), `sm` nested | a content item |
| `panel` | charade-50 | 1 px border | none | a solid group ("Production") |
| `container` | tint--pale | 1 px dashed diagram-line, 22 22 | none | a dashed group ("Front office"), a total |
| `absent` | charade-50 | 1 px dashed diagram-line | none | something missing; an option not chosen |
| `focus` | orange--pale | 1 px dashed orange--dark | none | the problem, the question, the starting point |
| `point` | navy | none | `md` | the answer, the outcome, the hub |

Radius 7 (`radius-card`) everywhere; chips 7.5, tiles 9 at 80 px, round shapes use dashes 42 42. Card padding 32
(compact 24), name → description 12, container padding 48, siblings 24 (12 in strips). Text top-aligns in a row.

## Parts

- **Number badge**: 36 px square outline, 2.5 px stroke, numeral 24/400 centred. Orange on the side that matters,
  `diagram-text` ("slate") on the reference side (`perception-gap-test`).
- **Icon tile**: 80 px `night-default`, radius 9, surface icon at half size. 56 px inside option boxes (`tiled=True`).
- **Container header**: tile 48 px in from the corner, eyebrow 24 px right of it.
- **Chip**: 41 tall, 1 px border, 20 px text, 16 px side padding.
- **Icons**: Lucide at its native 2-unit stroke: 36 px in a card (3 px stroke), 48 px centred hero. The repo's rule 8
  says `stroke-width="1"`; the reference set disagrees, and the decision is open in the repo README.
- **"•••"**: three 2.6 px dots top right. Only on hotspots.

## Connectors (the thing that makes a diagram look finished)

| Part | Desktop | Phone | Token |
| --- | --- | --- | --- |
| Port tab, on the **source** edge, lying along it | 30 × 11 | 21 × 8 | diagram-line |
| Line | 3.5 px | 2.5 px | diagram-connector |
| Arrowhead, filled, rounded joins | 15 long × 18 wide | 11 × 13 | diagram-connector |
| Node dot, centred on the **target** edge; tip stops 2 px short of it | r 11 | r 8 | diagram-line |
| Elbow radius | 20 | 14 | — |
| Dotted (indirect) | 3 px, 4 4, tab only | 2 px, 3 3 | diagram-connector |

Reversed from `illustrations/flows/` and from the 2026-11 skill. A fan-out shares one tab; a fan-in gives each source a
tab. The line is decorative at 2.0:1 by owner decision (2026-12-01): the tab and dot carry the link, so neither may be
dropped. Never a bare `<line>`, a stroked chevron or `marker-end`.

## Shadows

`md` = `--equinet-shadow-card--hover` exactly (−4 34, σ 17, α .07); `sm` = `--equinet-shadow-card` (1 1, σ 2.5,
α .13). Phone `md` is half. Focus, panel, container and absent boxes are flat.

## Deviations from the reference artwork (state them in the hand-off)

1. Eyebrows are `color-heading`, never `charade-400` or `orange--light` (both fail at 20 px in the artwork).
2. Footnotes and sources are `color-body` 20 px, not 18 px `charade-400` / `diagram-line`.
3. Phone focus boxes use heading / diagram-text, not orange: at 16–18 px orange fails.
4. Phone orange badges draw the numeral in heading (amber-600 is 4.01 on a card, under 4.5 at 16 px).
5. Connector gap 80, between the artwork's 72 and 88.
6. The artwork's hub tile glow and radial card gradients are not reproduced.
