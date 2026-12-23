---
name: "equinet-infographic"
description: 'Build Equinet-brand infographics and diagrams (chains, hub-and-spoke, fan-outs, side-by-side comparisons, containers, ladders, quadrants, question sheets) as inline SVG in the 2026-12 house style — 1200 px desktop and 360 px phone layouts, tab-set or disclosure panels, entrance motion, and a printable PDF — drawn strictly from the design system''s assets/infographics/ reference set and ONLY colours and sizes that exist in tokens.css: navy point boxes, dashed pale-orange focus boxes, port-tab → arrowhead → node-dot connectors, square number badges, dark icon tiles, Source Sans Pro. Use this whenever the user wants an Equinet infographic, diagram, process graphic, worksheet graphic or "graphics from the design system", asks to turn wireframes or article copy into brand graphics, or complains that connectors, shadows, boxes, padding or fonts look off-system — even if they never say "SVG" or "skill".'
---

# Equinet infographic

Turns content (an article, a wireframe set, a brief) into finished Equinet graphics that look like the files in the
design system's `assets/infographics/`. The failure this skill exists to prevent: graphics that follow the written
rules but are visibly off-system, because nobody measured the real artwork.

**Skill version 2026-12-01** (`scripts/VERSION`): the 1200 px style measured from `assets/infographics/`, reversed
connectors, navy point and orange focus boxes. **Start your first message by stating this version** so the user can
tell whether their installed copy is current. `eqg.py` refuses to run against a repo without `assets/infographics/`.

## Palette rule (hard)

Use only colours that exist in the repo's `tokens.css`. Never type a hex, `rgb()`, `hsl()` or colour keyword, never
mix, tint or apply opacity to make a "new" colour, and never import a colour from a screenshot. There is no white token
(use `color-surface`); the shadow colour is `color-black`. If a design needs a colour no token provides, stop: choose
the nearest existing token and say so, or ask for `tokens.css` to be updated first. `eqg.py` reads every colour and size
from `tokens.css`; an undefined name stops the build, and `scripts/palette_audit.py` (run by `verify.py`) fails any
graphic holding a colour that is not a token reference. The role-to-token table is in `references/visual-language.md`.

## Canvas (hard rule)

Every desktop graphic is **exactly 1200 px wide** (`Canvas.desktop`); height follows content. Phone graphics are
exactly **360 px** (`Canvas.phone`); the A4 worksheet is 1123 × 794 (`Canvas.a4`). Owner decision 2026-12-01, replacing
840. `package_page.build` refuses other widths and `verify.py` fails them. Content width is `g.content_w` (1152).
A graphic that needs less width is centred on the 1200 canvas, not given its own.

Type on desktop is 36 / 32 / 24 / 20 — every size a token — **only when the graphic is shown at 1200 CSS px**. In a
760 px column, 24 px body renders at about 15 px and orange-on-pale-orange text (3.72:1, passes only as large text)
fails. Embed at natural width (the preview does: `max-width` = viewBox width) and serve the phone version below that.
Say this in the hand-off whenever the target container is narrower than 1200.

Graphics stay **transparent**: never paint a background; the page section supplies the ground. Contrast is checked
on `surface`, `surface--alt`, `charade-50`, the container tint and navy. Not for dark sections.

## Clear space and readability (hard rules)

Spacing comes from the spacing tokens, exactly as colour comes from the colour tokens. Measured from the reference set:

| Where | Desktop | Phone |
| --- | --- | --- |
| Card padding | 32 `space-lg` (compact cards 24) | 20 |
| Name → description | 12 `space-xs` | 8 |
| Between sibling boxes | 24 `space-md`; 12 in strips and table rows | 24 |
| Container padding | 48 `space-2xl` | 16 |
| Gap carrying a connector | 80 (`2xl` + `lg`; artwork 72–88) | 56 |
| Title → content | 48 `space-2xl` | 32 |
| Canvas sides / top / below the lowest shadow | 24 / 24 / 56 | 16 / 16 / 48 |

Nothing under 20 px on desktop (14 on phone). A text column narrower than 240 px (phone 150) wraps into slivers, and no
column wraps to 5+ lines: **change the layout** (fewer per row, stack, phone rail), never squeeze the padding. `box()`
warns on slivers and short boxes, `flow()` on connectors with too little line; `verify.py` fails text clearance, boxes
closer than 12 px, small text and cramped columns. Cards in a row top-align their text so names share a baseline.

## 0. Get the real instructions first (do not skip)

1. The skill lives in the repo at `skills/equinet-infographic/` and finds the repo root itself when run from there (or
   from `.claude/skills/` after `tools/install-skills.sh`). Run from anywhere else, clone the repo
   (`git clone https://github.com/equinetmedia/Equinet-Design-System.git`) and set `EQUINET_REPO`.
2. Read `assets/infographics/README.md` (style, recipes, open decisions), the repo's `README.md` "Rules at a glance",
   and `skills/equinet-layout/SKILL.md`. An installed copy of equinet-layout can be far behind the repo's.
3. **Render and look at** the reference files for the recipes you will use, and open `references/visual-language.md`.
4. Source Sans Pro statics are bundled in `scripts/fonts/` (`setup_fonts.py` only if missing). Chromium via
   Playwright is needed for `verify.py` and PDFs.
5. Wireframes in a doc or artifact: read every tab and embedded wireframe. Approved structure and copy are final;
   rebuild with design-system parts, do not trace their styling. Claude Doc links are read with the Docs tools.

## 1. Plan each graphic

Pick a recipe from the content's shape. Each has a reference file; the five marked ★ have worked builders in
`scripts/example_perception_gap.py` (desktop and phone).

| Shape | Recipe | Reference (`assets/infographics/infographic-…`) |
| --- | --- | --- |
| One thing seen from several seats | ★ Hub, dotted spokes; navy hub | `perception-gap-commercial-system` |
| Ordered cause and effect | ★ Chain of badge cards, fan-out to navy outcomes | `perception-gap-difference-in-view` |
| One question, several answers, one total | ★ Focus question → fan-out → cards → fan-in to a container | `perception-gap-good-opportunity` |
| Same method in two settings | ★ Panel beside dashed container, step n against step n; focus on the last step | `perception-gap-test` |
| A choice after a shared picture | ★ Card → focus → fan-out to tiled option boxes | `perception-gap-picture-first` |
| Two sides compared | Panel and container side by side; absence as an `absent` box | `perception-gap-set-of-measures` |
| Questions for several roles | Container, role chips, badge rows | `perception-gap-questions` |
| Rising value or difficulty | Ladder: absent base → panel → navy top, arrow beside | `commercial-positioning-each-rung-up` |
| Roles × criteria | Table rows, focus row, navy summary bar | `commercial-positioning-rule-a-supplier` |
| Stages over time | Strip of compact cards, navy current stage, phase brackets | `commercial-positioning-shortlist-set` |
| Two dimensions | Quadrant of boxes with chips; navy = ground you hold | `commercial-positioning-claims-cluster` |
| A trap or consequence | Cause → effect cards, navy named outcome bar | `commoditisation-trap` |
| Two claims compared | Two cards with "vs" | `feature-led-vs-truth-led` |
| One base serving two uses | Focus container of focus cards, flows up into two boxes | `reactive-marketing-foundations` |
| Inputs consumed by a process | Chips in → card → chips out, focus residue below | `reactive-marketing-request-queue` |
| A self-reinforcing loop | Three cards on a ring around a focus circle, forces below (arcs by hand) | `reactive-marketing-dilemma-loop` |

Stats, gauges, wheels, bar charts and self-test cards exist in the set too; draw them by hand from the reference with
eqg primitives, and never invent a figure (every number needs its source). `reactive-marketing-journey` is an earlier
iteration: do not copy it.

Rules that decide most calls: **navy `point`** is the answer, the outcome or the hub — one kind per graphic, repeated
only for parallel outcomes · **dashed orange `focus`** is the problem or starting point · cards carry the shadow;
focus, panels and containers are flat · containers group, they do not decorate · connect only what relates · every
label and panel comes from the supplied content · every graphic gets a phone layout (stack, and replace fan-outs with a
left rail, as the worked examples do).

## 2. Build

Import `scripts/eqg.py`. The API, in full:

```python
from eqg import *
g = Canvas.desktop('slug', 'Alt-text title', 'Alt-text description')   # 1200 wide; Canvas.phone(...) 360; Canvas.a4(...)
st = g.st                                                              # the active scale: st['gap'], st['flow_gap'], st['pad'] …
y = title_lines(g, 'Title', subtitle=None)                             # returns where content starts
box(g, x, y, w, h, name, [desc], icon, kind='card', shadow='md', size='lg', badge=None, badge_tone='orange',
    stack_icon=True, align='left', valign=None, icon_size=None, tiled=False, plain=False, more=False, role=None)
#   kind: card | panel | container | absent | focus | point          h=None sizes to content; returns h
#   size='sm' compact (24/20); badge=n square number; tiled=True icon in a dark tile; plain=True name at body weight
#   point boxes are data-role="accent"; give a focus box role='accent' when the graphic has no point
measure(g, w, name, [desc], icon, ...)['h']                            # same arguments: pre-compute heights
header(g, x, y, 'Label', 'factory') / header_height(g)                 # container header: tile + EYEBROW
flow(g, [(x0,y0), …, (xn,yn)], src_tab=True)                           # tab on source edge → arrowhead → dot on target edge
dotted(g, pts)                                                         # indirect link: tab, dotted line, no head
badge(g, x, y, n, tone) · tile(g, x, y, icon) · chip(g, x, y, text) / chip_w(g, text) · eyebrow(g, x, y, text)
footer(g, y, text)                                                     # footnote / source, color-body
g.begin_hot(key, 'Name', 'tab'|'button', (x,y,w,h), 'panel text'); …draw the part…; g.end_hot()
svg = g.render()
```

Geometry: connector end points are box edge points; draw boxes first and connectors after; a fan-out shares one tab
(`src_tab=False` on the 2nd+ branch); compute heights with `measure()` and fix every `g.warn` before rendering. Lucide
names come from the repo's `assets/icons/lucide/` (`INDEX.md` shortlist first), one meaning per icon, drawn at Lucide's
stroke 2 on the 24 grid, scaling with the icon (README 8, ruled 2026-12-23). Padding follows README 10q: hub 32, node card 24 (20 on phones), icon to name 16, name to description 8.

**Responsive hub fan-out (HTML build, `modules/sovereign-design-system.module`).** At 1100px and wider the hub sits above a five-column row joined by a trunk, branches, port tab, arrowhead and node dot. At 1099px and below the same cards stack in one column beside a left rail: a T branch per card and a rounded elbow into the last one, the arrowhead rotated -90 degrees. Connector geometry lives in module-local custom properties, not tokens.

Hotspots: tab sets for ≥2 parts that each reveal something real; a lone detail is a disclosure (`'button'`). Panel text
is lifted from the source content and flagged for confirmation. Use `more=True` (the "•••") only on hotspots.

## 3. Package and verify

```python
from package_page import build, print_pdf
build([dict(key='G1', desktop=…, mobile=…, file='four-views-diagram', placement='After "…"')], out_dir, date, title, lead)
print_pdf(canvas_a4, f'{out_dir}/worksheet-a4.pdf')      # only for a worksheet; g.H = 794
```
`python scripts/build_examples.py <out>` builds the worked examples end to end. Then `python scripts/verify.py <out_dir>`:
fit, font, width, palette (tokens only), the contrast of every role pairing, accents, hotspots after the entrance
cleanup, opacity, reduced motion, no-JS, and the repo's auditor. **Then look at every graphic in both layouts, beside its
reference file, and at the no-JS screenshot.** Fix, don't report, any failure.

## 4. Hand-off

Present the files, state the counts from `verify.py`, and close with the three lists from `references/checks.md` (new
components, data gaps, needs confirmation). Name every deviation from the reference artwork, the display-width caveat if
the target column is under 1200, and offer `motion-hotspot-fix.diff` for the repo. Say plainly what you did not verify.

## Where things live
`references/visual-language.md` measured values, role → token, contrast · `references/checks.md` motion and hotspot
contracts, pitfalls, close-out · `scripts/eqg.py` primitives · `scripts/example_perception_gap.py` five worked graphics,
desktop and phone · `scripts/build_examples.py` the end-to-end build · `scripts/package_page.py` outputs ·
`scripts/verify.py` checks · `scripts/palette_audit.py` token audit and contrast table.
