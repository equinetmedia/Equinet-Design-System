# Equinet

## Rules at a glance

The binding rules, in one place. Each links to the section that explains it.
If you read nothing else here, read this. Full detail in **Instructions for
AI-generated design**.

| # | Rule |
| --- | --- |
| 1 | **Tokens only.** Every colour, size, weight, tracking, spacing, radius and shadow comes from `tokens.css`. A value not in there is a defect, not a choice. |
| 2 | **No invented hues.** The palette is complete for UI. Distinguish items by position, weight, icon or an existing tint pairing — never a new colour. Two named exceptions: the chart and diagram categories, for marketing artwork only. |
| 3 | **Three typefaces, no fourth.** Open Sans headings, Source Sans Pro body, Playfair Display as an optional accent. **`Source Sans 3` must never be used** (owner instruction, Paul, 2026-12-17): not as a primary face, a fallback or an import. |
| 4 | **Section headings**: `--equinet-fontsize-section-heading` (36px), uppercase, with `--equinet-shadow-heading`. Weight follows family — 800 Open Sans, 900 body family. Not `--equinet-fontsize-h2` (48px, canonical but applied nowhere). |
| 5 | **Padding and background are the editor's.** Never hardcoded past override. Exposed in Module Style settings, injected at render. |
| 6 | **Full-bleed background image ⇒ parallax**, via `IntersectionObserver` + `requestAnimationFrame`. Never `background-attachment: fixed`. |
| 7 | **Every page is interactive and moves — by default.** Interaction states on every control and linked card (`.btn-*`, `.eq-card`); entrance motion via `components/motion.js` (inline SVGs with `data-asset` + `data-role`, `data-reveal` on blocks); an FAQ accordion (`.eq-faq` on native `<details>`, with matching FAQPage JSON-LD). Multi-part graphics are **navigable**: `.eq-graphic--tabs` with `.eq-graphic__hotspot[role="tab"]` revealing a detail panel each — one tab stop, arrow keys between parts, panels written visible so they survive with no JS. Every hotspot needs a `data-role="hit"` rect (≥24×24) and an accessible name. Motion needs both halves — declared under `prefers-reduced-motion: no-preference`, withdrawn under `reduce`. No looping motion, and no response on a graphic that does nothing. |
| 8 | **Icons — use them generously.** Inline SVG only. Equinet's own first; otherwise **Lucide**, with a `<!-- lucide/name -->` source comment. **Every icon draws a true 1.5px line at every size** (`stroke-width: calc(var(--equinet-icon-stroke, 1.5) * 1px)` with `vector-effect: non-scaling-stroke`), ruled 2026-12-24. Nothing over **48px**. Fetch paths from the library; never draw a glyph by hand. *Open:* the reference set in `assets/infographics/` draws Lucide at its native stroke; see its README. |
| 9 | **Illustrations are reference, not sealed artwork.** Recompose freely — crop, scale, overlap, extract, rearrange. Colour, typography and iconography still follow the system. |
| 10 | **Every section gets a visual.** Place a whole illustration when its subject matches (`assets/illustrations/INDEX.md`); otherwise **compose** a bespoke graphic from the set's structural primitives — cards, connectors, nodes, panels. Never a mismatched whole illustration, never a bare section. Comps are layout blueprints; **`assets/infographics/` is the infographic style reference** (1200 px, 2026-12-01; `assets/marketing/` is the older audit trail). |
| 11 | **Backgrounds:** `scenes/` are opaque **dark** (navy gradient); `sectors/` are opaque **light** (`#F6F5F5`→white); `systems/`, `flows/` are transparent and need a surface; `pictonodes/` are square and never sit in a 16:9 row. |
| 10h | **Unlinked content still moves.** Pointer-responsive motion is a promise and belongs only to things that act; **progress-responsive motion is a report** and belongs to anything. An unlinked card, graphic or infographic gets entrance, `[data-progress]`/`[data-step]` emphasis as it is read, and its own content transitions — never a hover lift or a cursor change. Reached is permanent; an unreached step never drops below 0.6. |
| 10d | **Pointer response:** `.eq-card--spotlight` / `.eq-card--edge` track the cursor, for **one card per group** — the one carrying the decision. In 120ms, out 0.6s, transform and opacity only, fine pointers only, keyboard focus gets the same emphasis centred. Nothing lives only in hover. |
| 10e | **Heading level and type size are independent.** `<h1>`–`<h6>` is document structure — descending, never skipping, one `<h1>` per page, a WCAG requirement. Size comes from a **role** token. Never reach for `--equinet-fontsize-h3` because the element is an `<h3>`. See `TYPE-ROLES.md`. |
| 10k | **Included, approved or achieved is marked with a check** — `.eq-check`, `.eq-list--check`, a chart annotation. A signal, never decoration. Absence is `.eq-check--none`, never a blank cell. The ground picks the variant (a dark surface forces the fill form; a card on one resets to light). A check that is the only indicator carries `role="img"` and an `aria-label`. |
| 10l | **A card with a stroke on one edge is square on that edge.** Where a rounded card carries a stroke along one side — an accent rule, a callout bar, a left or top border — the two corners on that side are `0`; the other two keep the card radius. Never a rounded corner curling off the end of a straight rule. Applies to every card, panel, callout and quote, in CSS, in Figma and in infographic SVGs. A stroke around all four sides keeps all four corners rounded (a tag or pill, `.eq-tag`, is the case). See **Cards**. |
| 10m | **A tinted panel takes its ground and its lines from one ramp.** Ground is the 100 step, rules and dividers inside it are the 300 step: teal for what is proven or in place, amber for what is new or changing. Never a grey line on a tint. See **Tinted panels** under Colour. |
| 10j | **A headline figure is `.eq-price`** — 48px/900 **Source Sans** at -0.05em, its own shadow, **old-style proportional figures**, and **always a `<p>`**. Never an `<hN>`: the price is a role, not an outline level. The price belongs to the reading tier, not the display tier. |
| 10c | **Typography** is `.eq-h1`…`.eq-body`, measured from `assets/type/`. Open Sans 800 at -0.07em, line height 0.91, uppercase for h1/h2/h3-section; Source Sans Pro for h3-card, h4, lead, body. `--light` (weight 300) is the contrast variant for h2 and h3-section and carries **no shadow** — that is the variant. |
| 10b | **A card with an image, stats, source links and a read-more** is `.eq-card--stacked` — full-bleed 16:9 media, padding on the body not the card, 1px-ruled stat rows, and the read-more as the card's one `.eq-card__link`. |
| 10g | **Every build runs Phase 3 before handing back** — sixteen yes/no questions grouped by NN/g (how it is read), IxDF (what things look like they do, and meaning that isn't visual) and Baymard (whether it earns the next step). A no is fixed, not reported. See the layout skill. |
| 10i | **A fact about an item is a `.eq-tag`** — sentence case, grey, 4px — not an eyebrow, which is UPPERCASE and names a section. Seven variants — pale (`.eq-tag`, `--outline`, `--amber`) and filled (`--solid`, `--teal`, `--amber-solid`, `--blue`); at most one **filled** per group. A tag has a stroke on all four sides, so it keeps all four 4px corners (10l does not apply). A tag is not a control. Variants, Figma mapping and contrast: `assets/components/README.md`. |
| 10f | **Every section opens with an eyebrow**, and carries an **icon** wherever it has a subject an icon can show — `.eq-eyebrow__icon` before the label, `assets/icons/` first, then **any of the 2159 Lucide glyphs vendored in `assets/icons/lucide/`** (shortlist at the top of its `INDEX.md`) — inline the file, never recall path data from memory. Cards, stat panels and steps take icons too. The limit is meaning, not quantity. |
| 10a | **The eyebrow** is `.eq-eyebrow`, **`#242630`** (`--equinet-color-eyebrow`, Figma 2026-12-17). `--solid` (the pale pill) is for hero banners, CTA banners and modules of exceptional value only, and **takes no icon, plain text only**. `--on-dark` is the form for dark grounds. |
| 10n | **An eyebrow on a light amber ground is amber** — `--equinet-color-orange--dark` (`amber-600`, `#D04F14`), on `.eq-eyebrow--solid` or any amber-100 panel. 3.72:1, below AA for 12px text: an owner-accepted exception. `--solid-safe` (`#242630`) is the compliant form. Other grounds keep `#242630`. |
| 10o | **Card content gets clear space on all four sides** (IxDF whitespace and proximity). One padding value, held in a custom property: **40px** (`--equinet-space-xl`) for 3-up and tablet, **32px** (`--equinet-space-lg`) for a 4-up desktop row and phones. A corner icon follows it — `top` = padding − 8px (on the number row), `right` = padding − 5px (ink edge meets the text edge). Related items stay close and groups apart: **12px** (`--equinet-space-xs`) between a step number and its title. A fourth card drops the column count or the padding step, never below 32px. |
| 10p | **A card carries four tiers of information, in this order:** identity (logo and name) → one short description (two lines) → supporting detail (tags, at most one status label) → one action. Past four, the extras compete with the action (NN/g progressive disclosure, IxDF chunking). A fact the section already states once is not repeated loudly on every card: the card gets a quiet cue at most. Supporting detail is quiet — a `.eq-tag` pill, or plain text with middle-dot separators where a group of cards repeats it. See **Client story cards** under Cards. |
| 10q | **Infographic and diagram cards pad by hierarchy, not by one value.** The outermost box takes the most padding and gaps shrink as elements group tighter: a navy hub 32px (40px at the bottom), a node card 24px top and sides with 32px at the bottom (20px and 24px on phones), icon to name 16px, name to description 8px (name and description read as one unit). The bottom is always deeper than the top so text never sits tight on the bottom edge. The 24px node card is deliberate: rule 10o's 32px floor governs content cards, not diagram nodes, and a 5-up fan-out cannot hold 32. Wrap before squeezing a gap. |
| 10r | **A summary or callout beside a long list is a sticky companion column.** Its heading takes the list eyebrow's style (kicker: Open Sans 700 12/20, 0.2em, uppercase, teal-600) and sits on the same line as that eyebrow, so the card's top padding is added above the list; the card keeps at least 48px under its last line. It then sticks with `top: var(--equinet-space-4xl)` (96px) to clear the auto-hiding header, and releases when the list ends. Not vertically centred. Static once the columns stack. It stops sticking under any ancestor with `overflow: hidden`. |
| 10s | **No orphan words.** No block of text ends on a single-word last line. `text-wrap: balance` on headings, names, labels and short accent lines; `text-wrap: pretty` on paragraphs; where `pretty` is unsupported, a non-breaking space between the last two words. Check at 1440, 1024, 768 and 390px. |
| 11b | **Radial surfaces:** `.eq-surface` — an off-centre white pool falling to `surface--alt`, built in CSS not placed as an SVG. Four positions; siblings rotate through them automatically, an explicit variant always wins, and a module exposes the choice with a `flat` option. Hold the 2:1 axis ratio, keep the centre off 50% 50%, and never pick one at random — a background must render the same tomorrow. `--dark` is a separate signature (inverted polarity, 2.385:1), used sparingly and never automatically; on it, orange fails at 3.08:1 and teal is the one accent that passes. |
| 11c | **Every page carries the draughtsman's line work on 2–3 sections** — hero, a process section, a reach/results section — matched by subject. Not one, not every one. Copy in the open side of the frame; never behind a stat or chart. |
| 11d | **Every module's Style tab offers one standard background control set.** Flat colour, linear gradient or radial gradient (default `#F6F5F5` to `#FFFFFF`), an adjustable radial blur and size, an optional image with opacity and scroll parallax (reduced motion off, light images only unless the text colours are editable). Padding stays editor-controlled. See **Editor-controlled styling**. |
| 11a | **Module backgrounds:** `assets/backgrounds/` is draughtsman's line work, placed as a CSS `background-image` — never inlined, never annotated with `data-asset` or `data-role`. Set copy in the open side of the frame; never behind a stat, a chart, or anything to decode. |
| 12 | **WCAG 2.1 AA**, measured not estimated. One signed-off exception: the primary button's white label. |
| 13 | **Rework assets by role, from the manifest.** Choose from `assets/manifest.json`; edit via `data-role` (card, node, connector, glyph, accent…), per `assets/REWORKING.md`. Illustrations have no live text — labels go in HTML, never in the SVG. |
| 14 | **Never invent data.** Every figure on a page comes from supplied content or from `assets/charts/data.json`, with its source shown. Chart figures are outlined in the SVGs — rebuild charts live from `data.json`, never retype from the artwork, and don't quote a `not-quotable` value. |
| 15 | **Third-party marks are never altered.** HubSpot's logo is used only in its own colours (`#FF7A59`) or its white reversed version — never recoloured, distorted, or swapped for a Lucide glyph. Its trademark guidelines forbid changing the logo's colour. Same for any partner mark. |
| 16 | **Say so rather than approximate.** If a rule can't be met — no matching illustration, no icon geometry, no token for a value — state it plainly instead of filling the gap with something plausible. |

> **Working with Claude:** Claude Code reads `CLAUDE.md` first — the read
> order by task, what is generated, and the checks CI runs on every push.
> The version of this system is in `VERSION`.

> **Do not add a `---` horizontal rule to this file.** The design-system
> format treats the first `---` as the boundary between author text and
> generated sections, and rewrites everything below it on save. A stray rule
> would mark the whole brand book as regenerable. Use a heading to separate
> sections instead.

## About this system

A design system for HubSpot CMS modules, first built on 2026-09-22 from six
standing directive documents, `/modules/tokens.css`, and the CSS of
`cim-methodology` and `plain_hero_banner` (the only two modules with real CSS
available at that point). It was extended the same day once `cagr-four-column`,
`sector-three-column-case-study`, `pencil_testimonial` and `workshop_one_column`
were read in full — see **Component inventory** for exactly which of the
fourteen shipped modules are verified against real CSS versus named from
build history only. Every value here is traced to a Figma export, a
directive, or a shipped module — nothing is approximated.

The system serves one thing: drag-and-drop modules an editor can place, restyle
and reorder without breaking the design. That constraint — and the fact that
the "user" of most of these rules is a content editor, not a developer — shapes
almost everything below.

## How it is consumed

Modules load `/modules/tokens.css` on line 1 of `module.html` and read every
value through a custom property:

```html
{{ require_css(get_asset_url('/modules/tokens.css')) }}
```

```css
background: var(--equinet-btn-fill--primary, #E06730);
```

The fallback is not decoration. If the token file is ever unreachable the module
still renders at its exact intended value.

**Which is also why drift between this repo and the deployed file is
invisible.** A module whose token is missing from `/modules/tokens.css`
renders perfectly on its fallback — so you cannot see the gap on any page.
You find it when you change a token, expect the modules to follow, and
nothing moves. `tools/check-deployed-tokens.py` diffs the two; run it before
deploying `tokens.css` and after any module build that promotes a token.

Three rules hold this together:

- `tokens.css` owns the only `:root` block in the system. A module never
  declares one. **It is the sole source of truth for token names and
  values.** `tokens.json` is generated from it by
  `tools/build-tokens-json.py` — never hand-edit the JSON; edit the CSS and
  regenerate. The JSON owns one thing the CSS can't: the hand-written
  `usage` prose on each token, which the generator carries forward by name.
  Claude Design's schema cannot express every category — typography,
  easing curves and unitless values have no token form — so
  `tools/tokens-unrepresentable.md` lists what is left out and why. A token
  absent from the JSON is not a token the system lacks.
- Names are `--equinet-<category>-<role>`, with modifiers after a double
  hyphen — `--equinet-color-orange--dark`. Lowercase throughout.
- Semantic roles alias the palette rather than repeating a hex, so each literal
  is defined in exactly one place.

## Colour

Navy and orange carry the brand. Navy is structural — navigation buttons, card
borders, focus rings. Orange is the accent that marks anything the reader is
meant to act on: the primary button, the eyebrow, the arrow on a textual link.

The greys are near-black rather than true grey: headings at `#242630`, body at
`#3B3F51`. Surfaces are white, with `equinet-color-surface--alt` as the second
stop of a subtle module gradient.

Choose by role, never by appearance. A card background takes the surface token
even where it happens to match the page.

**This is the complete palette for UI. Nothing outside it — ever.** Where
content needs several items visually told apart — categories in a card grid,
states in a comparison, anything editors will place and restyle — the
distinction comes from position, iconography, typographic weight, or a tint
pairing already in the system (navy fill against orange fill, or a pale/surface
tint against a full-strength one), never from an invented hue. A generated
module using a UI colour not listed above is a defect, not a stylistic
choice, however well it reads.

**One narrow, named exception: data visualization.** See below. It exists
because real marketing content already used it, not because the rule above
loosened — the exception is scoped to charts specifically and does not
license a designer or an AI reaching for a new hue anywhere else.

### Tinted panels

A panel with a tinted ground draws its rules, dividers and borders from the same
ramp as the ground. A grey line on a tint reads as a different layer laid over it.

| Panel says | Ground | Lines |
| --- | --- | --- |
| Proven, in place | `--equinet-color-teal-100` | `--equinet-color-teal-300` |
| New, changing | `--equinet-color-amber-100` | `--equinet-color-amber-300` |

- Two panels that are compared use the same structure, padding and radius, so the
  ramp is the only difference.
- A heading or label names each panel. Colour is never the only signal.
- Text stays on the neutral and navy tokens (`#3B3F51`, `#242630`, `#00426C`),
  all above 8:1 on both grounds. Ramp colours are for grounds and lines, not text.
- The lines are decorative separators, so they carry no contrast minimum. A
  control's boundary is not covered by this rule.

`--equinet-color-amber-300` was added as a button hover; this is its second use.

**Anchor colours need pinning.** A theme-level anchor rule will win on at least
one state unless the override is applied with `!important` across base, `:hover`,
`:focus-visible`, `:active` and `:visited`. Half-pinned links flicker colour
between states.

## Data visualization

**New charts use navy, orange and teal** — `equinet-color-navy`,
`equinet-color-amber-400`, `equinet-color-teal-default` — ruled 2026-10-13 on
the evidence of all seven charts in `assets/charts/`. The `chart-blue` family
below is kept, but is no longer the default; reach for it only when matching
the one infographic it came from.

A separate, small palette for charts and data graphics only — never for UI,
buttons, text, or anything a content editor places in a module. Sanctioned
2026-09-23, sourced from a published marketing infographic
("Equinet-Media-ABM-underpinned-by-Loop-Marketing-in-HubSpot"), not from a
shipped module — the first token category in this system to come from
marketing collateral rather than product code.

| Token | Value | Role |
| --- | --- | --- |
| `equinet-color-chart-blue-light` | `#81ACD7` | Gradient, lightest stop |
| `equinet-color-chart-blue-mid` | `#5688BA` | Gradient, middle stop |
| `equinet-color-chart-blue-dark` | `#3D71A5` | Gradient, darkest stop |

This is a genuinely different blue family from `equinet-color-navy` — lighter,
more muted, not a tint or shade of it. Deliberately so: navy is a UI colour
with jobs (navigation, borders, focus rings), and mixing the two families in
the same element would blur what's chart versus what's interface.

**Unresolved discrepancy, logged not fixed:** the same infographic uses
`#ECEAEA` for a panel background — close to but not identical to
`equinet-color-surface--alt` (`#F6F5F5`). Not promoted as its own token.
Could be a deliberate second, more muted grey for data-viz contexts
specifically, or could just be drift that should use the existing surface
token instead. Needs a decision, not an assumption either way.

**Source: `assets/marketing/`.** Reference material — infographics and
marketing graphics, not reusable module assets — kept for exactly this kind
of audit trail. Every file in it is checked for real colour/font values
against this file before anything from it is trusted; see that folder's own
`README.md` for the process and its index of what's contributed what.

## Diagram illustration

A second, small marketing-only palette — illustration line colours and
background tints used across diagram-style infographics. Sanctioned
2026-09-23 from an initial batch of seven marketing graphics, then extended
the same day once a second batch of nine brought the total to seventeen
files audited.

| Token | Value | Role | Evidence |
| --- | --- | --- | --- |
| `equinet-color-diagram-line` | `#68728F` | Illustration line and icon colour, blue-tinted — used as both `fill` and `stroke` | 7 of 7 files (first batch) |
| `equinet-color-diagram-line--neutral` | `#6C7074` | Same role, neutral-grey variant with no blue cast | 5 of 17 files, fill and stroke both |
| `equinet-color-diagram-tint` | `#D6D8E1` | Light panel/shape tint | 3 of 7 files |
| `equinet-color-diagram-tint--pale` | `#ECEDF2` | Palest background tint | 7 of 7 files |
| `equinet-color-diagram-text` | `#515A74` | Description text in infographics (6.30:1 on a card, 5.86:1 on the tint) | 17 of 22 files in `assets/infographics/`, 2026-12-01 |
| `equinet-color-diagram-connector` | → `charade-300` `#B1B7C8` | Connector line and arrowhead. **Decorative** (2.0:1): the port tab and node dot in `diagram-line` carry the link, so a connector never appears without them | every connector in `assets/infographics/`, 2026-12-01 |

**Infographic style, 2026-12-01.** The 22 files in `assets/infographics/` are
the current style for composed infographics and what `/equinet-infographic`
draws: 1200 px wide, type at 36 / 32 / 24 / 20 (all tokens at 1:1), navy for
the point of a graphic, dashed pale orange for the problem or starting point,
and connectors that run port tab → arrowhead → node dot. Measurements, recipes,
the corrections made on arrival and three open decisions (icon stroke against
rule 8, contrast failures left as drawn, copy for the author) are in
`assets/infographics/README.md`.

Same boundary as data-viz: marketing illustration only, never UI, never a
module. Neither `diagram-line` variant is a tint of `equinet-color-body` or
`equinet-color-border` — they're distinct mid-tones that exist to be a
diagram's default ink colour, one with a blue cast and one without.

**Resolved 2026-09-23: `#FFE6DB` is `equinet-color-orange--pale`, not a
separate colour.** It showed up in 3 files (7 occurrences total — matching
`orange--pale`'s own usage count exactly), which moved it from "near-miss
worth logging" to "used as deliberately as an actual token." Folded in
rather than kept as a parallel value; any future sighting of `#FFE6DB` should
be treated as this token.

**Still unresolved — a cluster, not a one-off:** `#ECEAEA` and `#F3F2F2`
(both in the ABM infographic — the latter missed in that file's first audit
pass) and `#F3F3F4` (`marketing-brand-ops-agent.svg`) are three near-identical,
very pale, cool-toned near-whites. None matches `equinet-color-surface--alt`
or `equinet-color-diagram-tint--pale` exactly, and none matches each other
exactly either. Reads less like three isolated choices and more like nobody
has one settled near-white to reach for. Not promoted; needs a decision
rather than a guess at which (if any) should become the real value.

**Still logged, not promoted — too weak a signal so far:** `#444A60`,
`#E3EFFC`, `#CFE0F4` (single file each, first batch); `#FF4800`, `#FBDDD2`,
`#A4A4A4`, `#343330`, `#F6F7F9`, `#8790A9` (single file each, second batch);
`#F49E78` (now 2 of 17 files — climbing, still not strong enough to sanction
on its own).

## Type

Three families, each with a fixed job. Open Sans sets headings. Source Sans Pro
sets body, UI text and button labels. Playfair Display is an optional italic
accent line, used to offset a heavy Open Sans heading beneath it.

**Myriad Pro is gone from the stack as of 2026-09-23**, not just deprioritized.
It was originally kept first as a placeholder for a licensed embed that never
arrived — Myriad Pro is an Adobe face and never rendered in a browser. Claude
Design hit this same wall independently while building from this system,
asked for a font file, got none, and substituted another face.
`tokens.css` matches that since 2026-12-17: `'Source Sans Pro',
sans-serif`, no Myriad Pro reference at all. If a licensed embed ever does arrive, it goes back in as a
deliberate re-addition, not a silent restoration of dead weight.

This is a web-rendering fact, not a claim about brand intent — the second
marketing batch (nine files, same day) has real `<text>` elements explicitly
declaring `font-family="Myriad Pro"`, unlike every other marketing SVG
audited, where text is outlined to paths with nothing recoverable. Myriad Pro
is genuinely the brand's intended typeface at the design level; it just can't
ship in a browser without a licence the system doesn't have.

All three load from Google Fonts. There are no font files in this system.

Display headings run at `line-height: 1` with negative tracking —
`-0.05em` at 56px, `-0.07em` at 60px, both now tokens. The eyebrow runs the
other way: `0.2em` at 12px, `0.1em` at 16px, uppercase, with a matching
`text-indent` so the trailing letter-space does not push the label off centre
inside its pill. All four values were read from live-text comps on
2026-09-24; before that the category had no tokens at all and every module
hardcoded its own.

**h2 is a firm requirement, confirmed 2026-09-23: uppercase, with the heading
drop shadow.** `text-transform: uppercase` (`--equinet-text-transform-h2`)
and `text-shadow: -2px 2px 4px rgba(0, 0, 0, 0.15)` (`--equinet-shadow-heading`
— the same token display headings already use) apply to every h2, no
exceptions. Both tokens existed already from the Figma import; this makes
them mandatory rather than descriptive metadata sitting unused. Note the
separate, still-open discrepancy: canonical Figma specifies h2 at 48px, but
`cagr-four-column` ships it at 36px — the uppercase/shadow requirement holds
regardless of which size wins that argument.

**Size resolved 2026-09-24: use `--equinet-fontsize-section-heading` (36px),
not `--equinet-fontsize-h2` (48px).** The live-text comps settled it — both
comps carrying a section heading set 36px at weight 900, matching what
`cagr-four-column` ships. The 48px Figma variable is kept as the canonical
definition but is applied nowhere, so it's the exception, not the default.

**Weight is family-dependent, and always was.** Open Sans headings take 800
(`--equinet-fontweight-display`), Source Sans Pro headings take 900
(`--equinet-fontweight-black`). The long-standing "cagr uses 800 but sector
hardcodes 900" open item was comparing two different families, not catching
drift.

**This requirement can't be fully expressed in `tokens.json`.** Claude
Design's actual token schema has no `textTransform` or `textShadow` field on
a type style — checked directly against its documented grammar, 2026-09-23.
An earlier attempt to add both to the h2 entry was silently ignored; removed,
and the h2 sample text is now written in caps as the closest structural hint
the schema allows. The requirement itself still lives here and in
`tokens.css` (`--equinet-text-transform-h2`, applied directly in module CSS);
anything reading only `tokens.json` for type styles won't see it.

**Lead text — use `.eq-lead`.** Corrected 2026-09-26. Lead paragraphs weren't
rendering because the lead tokens existed with nothing consuming them; there's
now an `.eq-lead` component in `components/bundle.css`. The live-text comps
settle its values: every lead is italic, 20px (22px only in the methodology
module, `.eq-lead--lg`), in one of two colours on light grounds — body grey
`#3B3F51` (default) or navy `#00426C` (`.eq-lead--accent`). On navy or dark
grounds use `.eq-lead--on-dark` (white): the default grey is 1.01:1 on navy,
which is why an earlier fix that fell back to it still rendered invisible
there. All variants measure 9.6:1 or better on their intended grounds.

`text-wrap` is split by role: `pretty` on body copy and card descriptions to pull
down single-word orphans, `balance` on display headings and short accent lines
where an even two-line wrap matters more than the exact break. Rule 10s makes this binding: no text block ends on a
single-word last line, with a non-breaking-space fallback where `pretty` is unsupported.

Sizes and line heights are computed, never eyeballed — sizes from SVG coordinate
arithmetic, vertical metrics from the TTF binary.

## Spacing

Two kinds of value, and only one of them is a token.

**Rhythm** repeats across modules and sits on a 4px grid: `equinet-space-md`
(24px) is the workhorse — gutter, grid gap, card interior, modal padding.
`equinet-space-4xl` (96px) is the section rhythm top and bottom, clamped to
`equinet-space-3xl` (56px) on mobile.

**Measured** values are component internals derived from SVG coordinates and
deliberately off-grid: 9, 15, 22, 26, 27, 30, 44, 68, 94. They stay literal, each
annotated with the arithmetic that produced it. Rounding them onto the grid would
falsify the comp.

Container widths are per-module, set by the comp — 1716px for a five-card row,
1120px for a hero. They are not a shared scale.

**Padding belongs to the editor.** No module hardcodes it. It is exposed in the
Module Style settings and injected through a module-scoped custom property, so a
mobile clamp can still apply over the editor's value:

```css
padding-top: min(var(--cim-pad-top, 96px), 56px);
```

Background colour and background gradient are editor-controlled on the same
principle.

## Breakpoints

| Band | Query |
| --- | --- |
| Mobile | `max-width: 767px` |
| Tablet | `min-width: 768px` and `max-width: 1023px` |
| Laptop | `min-width: 1024px` and `max-width: 1439px` |
| Desktop | `min-width: 1440px` |

Mobile and tablet appear in every module. Laptop and desktop only where a
multi-column grid needs an intermediate step.

Mobile overrides are resolved by matching selector weight, not `!important`.
Media queries add no specificity, so a mobile rule at `(0,1,0)` loses to a
desktop rule at `(0,2,0)` regardless of source order.

## Motion

Two durations anchor the system: **0.3s ease-in-out** for anything that
scales or moves, **200ms ease** for colour, shadow and small icon shifts.
Two more exist for specific effects: **0.6s** for a card or image settling
back after a hover ends, and **0.45s** for the one reveal-wipe transition in
`sector-three-column-case-study`. Don't introduce a fifth without promoting
it to a token.

| Effect | Value |
| --- | --- |
| Primary button grow | `scale(1.03)`, origin centre |
| Primary button press | `scale(0.99)` |
| Button radius on hover | 7px → 8px |
| Card hover lift | `translateY(-6px)` — **canonical**, per `cagr-four-column`'s own code comment, attributed to `growth_cards` |
| Card image zoom + desaturate | `scale(1.06)`, `grayscale(0%)` |
| Textual button arrow | `translateX(16px)` — **resolved 2026-09-23** from the Figma exports |
| Card emphasis grow | `scale(1.04)` — `cim-methodology` only, a pinned "elevated" state, not a hover default |

The button grow is capped at 1.03 so it cannot reflow neighbours or overflow a
grid cell. The radius grows with it — both Figma hover exports show this.

**Reduced motion: do both halves.** The correct pattern, confirmed by the two
most disciplined modules read so far (`cagr-four-column`,
`sector-three-column-case-study`), is to declare entrance motion inside
`@media (prefers-reduced-motion: no-preference)` *and* back it with an
unconditional `@media (prefers-reduced-motion: reduce)` block that force-kills
any transition or transform left running. `cim-methodology` and
`plain_hero_banner` only carry the second half — that's a gap in those two
modules, not a second valid pattern to choose between.

```css
@media (prefers-reduced-motion: no-preference) {
  .eq-card:hover { transform: translateY(-6px); transition: transform 0.3s ease-in-out; }
}
@media (prefers-reduced-motion: reduce) {
  .eq-card { transition: none !important; }
  .eq-card:hover { transform: none; }
}
```

Motion values are not tokenised. The durations and the button scale are; the
arrow travel, press and card grow are not yet.

## Buttons

Three variants of one component, separated only by tokens. The primary variant
is governed by three standing directives, folded in here in full because they
constrain every future button build, not just the ones already shipped.

**Figma mapping.** A layer whose `id` is formatted `primary_button_(name)` maps
to the `.btn-primary` class or component. The `(name)` segment identifies the
instance — a second checkout button, a hero CTA — and does not earn its own
styling; it is still `.btn-primary`.

**Universal inclusion.** The primary button ships in every module without
exception, even where the current design does not place one. This is an
absolute rule as written, though it is also an open question in this system —
see **Open decisions** — because it means a purely informational module still
carries a button nobody asked for.

**State styling and fallback.** All four states — `.btn-primary`,
`.btn-primary:hover`, `.btn-primary:active`, `.btn-primary:focus-visible` — are
coded exactly as `tokens.css` defines them. If `tokens.css` is not reachable in
the target environment, the exact standard token values are hardcoded directly
into the module rather than improvised. 56px tall as `min-height`, not `height`,
so an editor-entered label can wrap without clipping.

**Interactive animation.** Hover applies a subtle grow via `transform: scale()`
— capped at 1.03 so it cannot reflow neighbours or overflow a grid cell — eased
with `transition: transform 0.3s ease-in-out`. This is the only animation the
directive specifies for the button; the radius growing alongside it (7px → 8px)
and the 0.99 press scale are both observed in shipped modules but are not yet
promoted to a written rule.

**SVG hover theming.** Where a module's Figma export supplies both a light and
a dark SVG for the hover state, `fields.json` gains a *Toggle Dark or Light*
field, and the template selects the asset from it — light SVG on dark
backgrounds, dark SVG on light backgrounds — so contrast holds after an editor
changes the module background. Where only one SVG state exists, the toggle is
omitted rather than offering a choice with no second asset behind it. Two hover
*fills* exist for the same reason: `--hover-light` on dark module backgrounds,
`--hover-dark` on light ones, each with its own shadow token tinted to its fill.
The toggle must be set whenever the background changes.

**Navigation** swaps to the navy fill and switches its label to
`equinet-btn-label--navigation--hover` on hover.

**Textual** drops the fill entirely, takes the text-colour label, and slides its
arrow 8px on hover.

The focus ring is never removed. `:focus-visible` is styled separately from
`:hover` so keyboard users get an indicator pointer users do not see, and it is
drawn in navy — an orange ring on an orange fill is invisible.

**The "transposed shadow tokens" question is resolved, and it wasn't a token
problem.** `cagr-four-column` correctly references
`var(--equinet-shadow-btn--primary, …)`. `cim-methodology` and
`plain_hero_banner` hardcode a literal `box-shadow` value instead of using the
variable at all, and that literal doesn't match what's in `tokens.css`. Fix
those two modules to reference the token; the token itself is correct as
written.

## Cards

Cards clip with `overflow: clip`, never `overflow: hidden`: `clip` does not
create a scroll container, so it will not swallow a focus ring or trap a sticky
child.

**A stroke on one edge squares that edge.** A card with a rule down one side
(`.eq-graphic__panel`, `.eq-quote`, a callout, an accent-bar card) has no radius
on the two corners that rule touches; the opposite two keep
`--equinet-radius-card`. A rounded corner at the end of a straight stroke leaves
a notch where the stroke should meet the corner, and the stroke looks bolted on.

| Stroke on | `border-radius` (card radius = `--equinet-radius-card`) |
| --- | --- |
| Left | `0 R R 0` |
| Right | `R 0 0 R` |
| Top | `0 0 R R` |
| Bottom | `R R 0 0` |
| All four sides | `R` (all corners stay rounded) |
| Two opposite sides (left and right, top and bottom) | `0` |
| Two adjacent sides (for example top and left) | `0` on the corner they share and the two corners they touch, `R` only on the far corner |

- **CSS:** write the four-value shorthand with the token, for example
  `border-left: var(--equinet-border-width-lg, 4px) solid var(--equinet-color-navy);
  border-radius: 0 var(--equinet-radius-card, 7px) var(--equinet-radius-card, 7px) 0;`.
  A rule drawn as a gradient or pseudo-element bar (as `.eq-quote` does) follows the same table.
- **Figma:** set per-corner radius, not a single radius, and name the stroke layer for its side.
  The stroke is the card's own edge, not a separate rectangle laid over a rounded card.
- **Infographic SVGs:** draw the card as a `<path>` with the square corners on the stroke side;
  a single `rx` cannot do this, so a card with a one-edge stroke is never a plain `<rect rx>`.
- **Clickable cards:** the overlay anchor's `border-radius: inherit` picks this up with no extra work.
- **Does not apply** to a full outline (`border: 1px solid` all round), to a divider *between*
  cards or rows, or to a shadow. Those do not sit on one edge of the card.

A clickable card is a link or a button in the markup, not a `div` with a handler.
The reference approach is a stretched overlay anchor at `inset: 0` with
`border-radius: inherit`, so the whole card is the target and the focus ring
follows the card's corners.

Where cards sit in a row and must share baselines, the gap is held by a
`min-height` zone on the element above, not by a margin — each zone sized to
absorb one wrapped line. At mobile the zones collapse to `0` and an explicit
margin takes over; a fixed zone in a single-column stack just leaves a hole.

**Hover is a lift.** `translateY(-6px)` is canonical — `cagr-four-column`
names it as such in its own code comment, tracing it back to `growth_cards`.
`cim-methodology`'s border-and-shadow "elevate," with no movement, is the
outlier: it's how one module happens to work, not an equally valid second
pattern to choose between.

**Two opt-in card behaviours (2026-12-22, from `client_stories`, owner ruling).** Neither is on by default, so no existing card
changes. `.eq-card--tint-hover` gives a **linked** card the `teal-50` ground on hover and keyboard focus, in place of the default
white and over any gradient it carries — useful on a pale ground, where white is invisible. `.eq-card-group--focus`, on the
**container** of a set of cards, fades the other cards to 0.4 while one linked card is hovered or focused; fine pointers only
(touch has no hover), skipped where `:has()` is unsupported, opacity only. Both keep the "only a linked card responds" promise,
and both take effect under reduced motion (tint and fade are feedback, not movement). Use them together on a group of linked
cards; neither replaces the `translateY(-6px)` lift, which stays the default (the `client_stories` module's own grow-on-hover is
its one-off exception).

**Card shadow blur is 5px, not 10px.** `tokens.css` and `cagr-four-column`
both use `1px 1px 5px 0px rgba(0,0,0,.13)`, correctly bound through
`var(--equinet-shadow-card, …)`. `cim-methodology`'s `10px` blur is a
hardcoded literal, not a token reference — it drifted, rather than
representing a second correct value. Fix it to reference the token.

**Where a card carries a photo, the image does the moving, not always the
card.** `cagr-four-column`: the image zooms and desaturates-to-colour on
hover, layered on top of the card's own lift. `sector-three-column-case-study`
takes this further: two accent-bar pseudo-elements cross-fade colour (navy at
rest, orange on hover) with **no transform at all** — deliberately, per its
own comment, because lateral movement over a photo pulls the eye away from
the content, and three of these firing in a grid reads as restless. Whether
this card's root also lifts alongside the crossfade is still open — worth
checking against the module directly rather than assuming either way.

**Zero-specificity reset, declared first.** Both of the properly-tokenized
modules read so far open with a `:where()` block resetting margins, list
styles and media sizing at zero specificity, before anything else:

```css
:where(.your-module) :where(p, h1, h2, h3, h4, h5, h6, ul, ol, dl, dt, dd, figure, blockquote) { margin: 0; }
:where(.your-module) :where(ul, ol) { padding: 0; list-style: none; }
:where(.your-module) :where(img, picture, svg) { max-width: 100%; }
```

This lets every subsequent measured value win outright, with no specificity
arithmetic against a theme's element rules. `cim-methodology` and
`plain_hero_banner` predate this pattern and don't have it — worth retrofitting
rather than treating as optional going forward.

## Client story cards

Added 2026-12-22 from the `client_stories` module (Paul, owner instructions across the build). A sector group is **one card per
sector** — a common region — headed by a solid navy band that carries a 20px icon and the sector name in eyebrow style (white,
`--on-dark`). Each sector holds two client cards, so "which sector is this client in?" is answered by enclosure, not by a label to
hunt for.

- **Client card order** follows rule 10p: logo (transparent ground, no border, centred, 64px tall) → category eyebrow →
  company name → two-line description → tags → one link. Company name, category and tags sit in separate groups: eyebrow and
  name 8px apart (one heading group), name to description 12px, description to tags 20px (pills) or 12px (plain text),
  tags to link 24px.
- **The company name is an `<h4>`** (it sits under the sector `<h3>`) **styled as the card heading** (`.eq-card__title` recipe:
  Source Sans Pro 24px/600, `--equinet-lineheight-card-heading`, `--equinet-letterspacing-card-heading`,
  `--equinet-shadow-heading--h3`). It has no editor field, so every property carries `!important` on the heading and on the
  anchor inside it — a theme's `<a>` rule would otherwise thin it (rule 10e: level and size are independent). Two lines are reserved
  for the name and two for the description so the tags and links line up across a row.
- **Ground:** each client card has its own gradient, `surface--alt` (`#F6F5F5`) to `surface` (`#FFFFFF`) only, in a direction the
  editor picks; the second client in a sector takes the opposite direction. No tint outside those two colours.
- **Hover and focus:** the card ground becomes `teal-50` (replacing the gradient), the sector grows `scale(1.02)` and takes
  `--equinet-shadow-card--hover`, and the link label and arrow turn `amber-600` (about 4.1:1 on teal-50) with an underline as the
  non-colour cue. On pointer devices the other sectors fade to 0.4 while one is hovered or holds focus (`:has()`; skipped where
  unsupported). Reduced motion removes the transform and the transitions.
- **Shared CSS:** the teal-50 hover ground and the sector fade-out are the opt-in classes `.eq-card--tint-hover` and
  `.eq-card-group--focus` (see above). The module's own CSS still carries its copy, scoped under its root.
- **Tokens (2026-12-22):** the 1px card, note-bar and divider line is `--equinet-color-border--soft` (`#E4E5EA`); the resting
  drop shadow of a bordered card or list is `--equinet-shadow-card--raised` (`0 10px 24px`, navy-tinted at 10%). Both were
  promoted from the module's local values.
- **Tags** are `.eq-tag` pills by default (grey or amber per tag, rule 10i). The module also offers **plain text** — "Strategy ·
  Website", highlighted tags in bold — for a calmer card.
- **A "before this" status label** (here "Before the Engine") shows on the card only on hover or keyboard focus, top left, aligned to
  the card's text edge. It is faded, not removed, so screen readers still announce it; the same statement is visible at section
  level in a note bar. Both the note bar and the label are editor-controlled.

**Where this module differs from a rule — owner-ruled exceptions, not new rules.** The card lift is `translateY(-6px)` (Cards, above);
this module grows the card instead. Rule 10o's padding floor is 32px; this module uses 24px between 1120–1199px and on phones to
keep a usable text width. Rule 10d says nothing lives only in hover; the status label does, with the section-level note bar as
the visible equivalent. All three were ruled one-off exceptions to this module on 2026-12-22 (see **Open decisions**); other modules follow the rules.

## Backgrounds and parallax

Any module whose background image is configured to cover the entire module or
container gets a dynamic parallax effect — this is a standing requirement, not
a per-design decision. The background image moves at a distinct, offset speed
relative to the page scroll and the foreground content.

`background-attachment: fixed` is not used to achieve this: it does not
function on iOS Safari. The implementation is an `IntersectionObserver` that
starts and stops the effect as the module enters and leaves the viewport,
driving a `requestAnimationFrame` loop, the whole thing gated behind
`prefers-reduced-motion`. No scroll listener runs while the module is
off-screen, and none attaches at all when reduced motion is requested.

## Editor-controlled styling

Two properties are never hardcoded in a way that overrides the person placing
the module, on the same principle in both cases: the value is exposed in the
Module Style settings, and the module's code reads it dynamically at render so
an editor's change is reflected immediately.

**Padding.** No module fixes top, right, bottom or left padding in its core CSS
or inline styles in a way that overrides editor preference. It is exposed and
fully editable in the Style settings, and injected at render — see **Spacing**
for the mobile-clamp pattern this implies.

**Background.** Background colour and background gradient are both directly
linked and fully editable in the Style settings or configuration file, on the
same terms. A module that also offers a background image still offers the
colour and gradient fields, because the image may be removed.

**The standard control set (rule 11d, ruled 2026-12-23).** A module's Style tab offers `background_style` (flat, gradient
or radial), `background_color`, `background_gradient`, `radial_outer_color` and `radial_inner_color` (defaults `#F6F5F5`
and `#FFFFFF`), `radial_blur` (0 to 200, default 80), `radial_size`, `radial_position`, `background_image` with
`background_image_opacity`, `background_parallax` (default on) and its strength, and `section_padding`. Fields show only
while their `background_style` is selected. Fixed text colours assume a light ground: the image field's help text says so.
Reference implementation: `modules/sovereign-design-system.module`.

## Icons

Inline SVG only. No icon fonts, no `{% icon %}` tags, no `{% cta %}` tags.

An SVG lifted from a Figma export is re-based to a local `viewBox` before
embedding so it scales from its own coordinate space. Decorative icons take
`aria-hidden="true"` and `focusable="false"`; an icon carrying meaning alone gets
an accessible name. Icons inherit colour through `currentColor` wherever the
design allows, so one state change recolours text and icon together.

**Stroke (ruled 2026-12-24, Paul).** Every icon, Equinet's own or a substitute, is drawn as a true 1.5px line at every
rendered size: 1.5px at 16px, 1.5px at 36px, 1.5px at 48px. Use `stroke-width: calc(var(--equinet-icon-stroke, 1.5) * 1px)`
and `vector-effect: non-scaling-stroke` on each shape (the property is not inherited), and never a per-icon override.
Inline SVGs also carry `stroke-width="1.5"` so an unstyled context draws the same weight at 24px; a library file that declares
Lucide's native 2 is overridden by that CSS. History: 2026-09-24 Equinet's own 2, substituted 1; 2026-12-23 2 for all, briefly
proportional (3px on a 36px icon); 2026-12-24 1.5, after the live render showed 2px heavier than the `built-for-growth-cards`
icons. `--equinet-icon-stroke--substitute` equals `--equinet-icon-stroke` and is kept only so deployed modules that
reference it keep working.

Nothing is invented. If an element is not in the source comp, it does not appear
in the build.

**Shared assets: `assets/icons/`.** Every module currently carries its own
copy of the icons it uses — the arrow, the checkmark, the close glyph — inline
in its own `module.html`. That folder is the intended shared home for them
instead, so a module references one canonical file rather than repeating
markup. It's empty of real SVGs as of 2026-09-22: see its own `README.md` for
the inventory of what's known and why the arrow specifically needs a decision
before it can be centralized — it isn't one shape today.

## Component CSS

`components/bundle.css` is the pure-CSS component layer — no build step, no
preprocessor, no JavaScript. It loads after `tokens.css`, and every value
resolves to a token with its SVG-measured literal as the fallback, so a module
renders correctly even if the token file is unreachable.

It covers all three button variants in every state, measured from the Figma
exports on 2026-09-23:

| Variant | Geometry | Radius on hover | Icon |
| --- | --- | --- | --- |
| `.btn-primary` | 232 × 56, `rx 7` | 7 → 8 | `arrow-solid` (15.63 × 13.13) |
| `.btn-primary--video` | 235 × 56, `rx 7` | 7 → 8 | `play-circle` (26 × 26) |
| `.btn-navigation` | 243 × **54**, `rx 7` | **stays 7** | `arrow-chevron` (24 × 24) |
| `.btn-textual` | 24 tall, no fill | — | `arrow-chevron` (24 × 24) |

Two things the exports corrected. The navigation button is **54px tall, not
56** — it does not share `--equinet-btn-height` — and its radius does **not**
grow on hover, unlike the primary's 7 → 8. Both were assumed uniform before
the real exports existed.

The classes there are unscoped, for Claude Design previews and reference.
Inside a HubSpot module every selector is namespaced under that module's root
class — see **Engineering contract**, "CSS scoping".

## Illustrations

`assets/illustrations/` holds 36 standalone graphics in six subgroups:
`pictonodes/` (8, square 118 × 118), `scenes/` (12, 16:9 service and process
illustrations), `sectors/` (4, 16:9 vertical pictographs), `systems/`
(5, 16:9 commercial-systems process diagrams), `flows/` (3, 16:9
horizontal four-step sequences) and `heroes/` (4, near-square service-page
heroes, whose card labels are baked into the artwork). All are
multi-colour and stand alone, distinct from the single-ink glyphs in
`assets/icons/`. Every colour across all 36 resolves to an existing token —
but to the marketing and chart palettes, not the UI one, which is itself the
clue that they're collateral rather than interface. Full per-group breakdown,
palette mapping and usage rules in that folder's own `README.md`.

**One file there has an accessibility defect:**
`sectors/sector-built-environment-animated.svg` carries an
embedded `2s linear infinite` CSS animation with no `prefers-reduced-motion`
guard — the one thing the motion rule above exists to prevent. Use its static
twin until that's fixed.

The dividing line, since it will come up again: if flattening a graphic to one
ink would ruin it, it's an illustration, not an icon. Icons inherit
`currentColor` from the control around them; illustrations can't.

## Staggered content blocks

`components/bundle.css` carries `.eq-stagger`, an alternating media/text row
pattern built to the real illustration ratios. Media leads on odd rows, text
on even ones, driven by `:nth-child` rather than a modifier class — an editor
adding a row can't break the rhythm, and the DOM order stays the reading order
for screen readers and keyboard focus.

```html
<div class="eq-stagger">
  <div class="eq-stagger__row">
    <div class="eq-stagger__media eq-stagger__media--scene">
      <img src="assets/illustrations/scenes/…-wireframing-v1.svg" alt="">
    </div>
    <div class="eq-stagger__body">
      <p class="eq-stagger__eyebrow">Website design</p>
      <h2 class="eq-stagger__heading">Wireframing</h2>
      <p class="eq-stagger__text">…</p>
    </div>
  </div>
</div>
```

**Pick the media modifier by folder — this is the part that goes wrong
silently:**

| Folder | Modifier | Why |
| --- | --- | --- |
| `scenes/` | `--scene` | Opaque navy gradient, full artboard. Fills the frame edge to edge; adding padding would expose page colour around a hard dark rectangle |
| `sectors/` | `--opaque` | Carries its own light gradient (`#F6F5F5` → white) across the full artboard. Fills the frame edge to edge; don't add a surface or padding, and keep it off dark sections |
| `systems/`, `flows/` | `--transparent` | Line work with no background — needs a surface behind it or it floats on the page |
| `pictonodes/` | use `__row--compact` | 118 × 118 is too small to hold half a row; it sits inline beside the text at native size |

The three 16:9 groups are interchangeable in one row (1.776–1.781, the same
ratio within rounding). `pictonodes/` are square and are not — don't mix them.

Below 768px every row stacks media-first, including the even ones: alternation
in a single column reads as a mistake rather than rhythm.

Choosing *which* illustration is a separate question — see
`assets/illustrations/INDEX.md`. Where no whole illustration matches the
subject, compose one from structural primitives rather than leaving the row
without media.

## Module comps

`assets/comps/` holds five Figma exports, all 1920px wide: four complete
modules — `2-column-hero-banner`, `5_column_block_methodology`,
`2-column-comparison` and `sector-three-column-case-study` — plus
`Global-Navigation`, the site header. They are the design source of record
those modules were built from.

**Use them as layout blueprints — rebuild, don't paste.** Each is a real,
shipped Equinet composition, so reproducing its structure and hierarchy with
live components is the fastest route to a page that looks right. Never embed
one as a flat image: each pictures a whole rendered module, its own headings
and buttons included. They also serve parity QA, token provenance, and
settling disputes between a shipped module and a token, the way the button
exports settled the arrow-travel distance.

Re-exported 2026-09-24 with live `<text>` elements rather than outlined paths,
and a fourth comp added. Between them they declare 60 text runs with real
family, size, weight and tracking — which settled the h2 size, the heading
weight question, and the whole letter-spacing token category that had been
flagged missing since the first reconciliation.

## Layout skill — `skills/equinet-layout/`

A skill that turns content into an Equinet page in two phases: a
section-by-section **layout brief** (which format each piece of content
becomes, which asset, which HubSpot element carries the reader's next step),
then — only after approval — the **build** against this design system.

It builds visually rich pages from the full asset kit: whole illustrations
where the subject matches, bespoke infographics composed from the
illustrations' structural primitives where it doesn't, comps as layout
blueprints, marketing infographics as the style reference, and Lucide icons
used generously. Every section gets a visual. The one hard limit is data: it
never invents a figure to fill a stat block. It flags any component it builds
new — charts, stat rows, tables, flowcharts and FAQs have no component yet.

It lives in this repo so Claude Design reads it with the rest of the system.
For Claude chat, the same folder is packaged as `equinet-layout.skill` and
installed from the file card. **This repo copy is canonical:** after editing
the folder, re-package and reinstall, or the chat copy drifts behind.

## Assets — manifest, roles and reworking

Three files make the asset folders usable by a model, not just a person:

- **`assets/manifest.json`** — one entry per asset, generated from the
  files by **`tools/build-manifest.py`**: category, dimensions, background (opaque dark / opaque light /
  transparent / dark tile), live-text count, the roles it contains, and its
  palette mapped to tokens. Colours that aren't tokens are marked
  `unsanctioned` with a `nearest_token` to substitute. Illustrations and tiles
  also carry what they depict and the topics they suit; charts link to their
  figures and sources. Run `python tools/build-manifest.py` after any asset
  change; never hand-edit.
- **`assets/charts/`** — seven sourced data charts, with every figure
  transcribed into **`data.json`** alongside its source and a verified /
  transcribed / not-quotable status. The SVGs' figures are outlined and
  unreadable, so charts are rebuilt live from `data.json`. See the charts
  README for errors found in the artwork — one chart isn't drawn to scale.
- **`data-role` on every drawn element** of the reworkable assets
  (illustrations, service tiles, nodes), plus `data-asset` / `data-group` on
  each root. Assigned from colour tokens and proven non-destructive: stripping
  them reproduces each original byte-for-byte.
- **`assets/REWORKING.md`** — how to adapt an asset to the data: which
  categories may be edited, what each role is for, per-group recipes, and a
  measured worked example.

Filenames follow one convention — lowercase kebab-case, group-prefixed,
globally unique — except `buttons/` and `comps/`, which keep their Figma
layer-ID names. `assets/RENAMES.md` maps every old name to its new one.

## Interactive components — card, FAQ, reveal

Added 2026-10-02 and part of every build by default — see the digest rule
*"Every page is interactive and moves"*.

**`.eq-card`** — the card lift documented under **Cards** had never been built
as a component; now it is. It lifts `translateY(-6px)` (in 0.3s, out 0.6s) and
deepens to `--equinet-shadow-card--hover` — but only when it contains
`.eq-card__link`, which stretches the link over the whole card so hover and
keyboard focus behave identically. A card with no link doesn't lift.

**`.eq-faq`** — an accordion built on native `<details>`/`<summary>`. No
JavaScript, keyboard operable, announced as expanded/collapsed, and every
answer stays in the document when closed so answer engines can still read it.
It eases open where the browser supports `::details-content`, and opens
instantly elsewhere. Pair it with `FAQPage` JSON-LD matching the visible
questions word for word. Google no longer shows FAQ rich results, so the
markup's value is as clean machine-readable Q&A, not a search snippet.

**`[data-reveal]`** — entrance motion for HTML blocks, handled by
`motion.js` alongside graphics. Siblings arrive in sequence; the reveal
classes are removed afterwards so a revealed card's hover has no lag.

Verified by `tests/components-test.py` (19 checks) in a real browser,
including assistive-technology state and reduced motion.

## Graphic motion

`components/motion.js` plus the "GRAPHIC MOTION" section of `bundle.css` give
every annotated graphic an entrance: ground first, then cards, data, lines,
nodes and glyphs, with the orange accent arriving last. Stroked connectors
draw on; everything else fades, rises or scales into place. It plays once,
when the graphic scrolls into view, and stops.

To use it: **inline the SVG** (CSS can't reach inside an `<img>`, which simply
stays static) and load `motion.js`. No per-graphic code — it works from
`data-role`, so any annotated asset animates, including reworked ones.

Six rules it follows, each one a bug found and fixed while testing it:

- **Progressive.** Nothing is hidden unless the script has armed the graphic.
  No JS, a script error, or reduced motion leaves the static artwork fully
  visible.
- **Never overrides an SVG `transform` attribute.** 44 annotated elements
  carry one, some mirrored. A CSS transform replaces it — even
  `transform: none` — so those elements fade only.
- **Two connector kinds.** 41 are true strokes and draw on; 76 are filled
  outline shapes, where `stroke-dashoffset` does nothing, so they fade.
- **Arms without transitions.** Measuring a path forces a style pass, so
  arming with transitions live would *animate into* the hidden state — the
  graphic flickers out before coming back. Transitions are off while arming.
- **Leaves self-animating artwork alone.**
  `sector-built-environment-animated` runs its own keyframe loop.
- **Rests exactly.** Afterwards the graphic is swapped for a fresh copy,
  because Chrome otherwise keeps the raster it painted while lines were
  dashed.

Verified in a real browser by `tests/motion-test.py` (14 checks). The resting
state matches the static artwork to within 4/255 — two graphics identical, two
differing by 1–4 levels on under 0.1% of pixels, below perception. Motion uses
the system's tokens: `--equinet-motion-ease--enter` (reused from a shipped
module's reveal wipe) and `--equinet-motion-stagger` (60ms, capped at 480ms
total so a dense diagram never makes anyone wait).

## Brand mark

`assets/brand/` holds the Equinet Media wordmark, two ready-made variants —
`wordmark-light.svg` (white fill, for navy or dark grounds) and
`wordmark-dark.svg` (`equinet-color-text` fill, for light grounds). Same
artwork, same light/dark toggle logic already used for button hover states,
picked by background contrast rather than habit. Full usage rules in that
folder's own `README.md`.

## Instructions for AI-generated design

For Claude Design, or any other tool generating a mockup, page, or component
from this system. Every rule below is a requirement, not a preference — the
same standard the colour rule already holds generated output to. Each links
back to the section that defines the actual values, so this isn't a restatement
of them, just the mandate to use them.

**Assets — use the whole kit, and never invent facts.**
- Every folder is usable: illustrations (placed whole or recomposed), icons
  (Equinet's own, then Lucide), comps (as layout blueprints) and marketing
  infographics (as the style reference). A page of headings and paragraphs is
  a failed build.
- Illustrations: read `assets/illustrations/INDEX.md`. Place a whole
  illustration when its subject matches. When none does — the common case for
  topics outside Equinet's service lines — **compose** a bespoke graphic from
  the structural primitives (cards, connectors, nodes, panels, one orange
  accent) rather than forcing a near-miss or leaving the section bare. See
  `skills/equinet-layout/references/visual-kit.md`.
- The 12 files in `scenes/` have an opaque navy gradient baked into the full
  artboard. They are media panels and card headers, not transparent spot art;
  dropping one on a white surface leaves a hard dark rectangle.
- **Illustrations are artistic and styling reference, not sealed artwork.**
  Place a file whole, crop into a detail, scale it, overlap it, or pull
  elements out and recombine them into a new composition — arrangement and
  formation are free. Three things are not, and must survive any
  recomposition: **colour** (token values only, and the illustration-side
  categories at that), **typography** (the `tokens.css` scale and families),
  and **iconography** (`assets/icons/`, with `ICON-REFERENCE.md` for a
  substitute). Rearranging is licence to compose, never licence to invent a
  hue, a typeface or a glyph. Two traps when extracting: an element loses the
  ground it was drawn against, so re-check contrast; and several colours in
  these files are logged-but-unsanctioned, so sample from `tokens.css` rather
  than from the artwork. Full rules in `assets/illustrations/INDEX.md`.
- Wordmark: `assets/brand/wordmark-light.svg` or `wordmark-dark.svg`, picked
  by background contrast (see **Brand mark**). Never render the name as
  styled text standing in for the logo.
- `MAINTENANCE.md` — the state of the build to date, how a change actually
  travels, the thirteen gaps that make the system hard to maintain, and the
  open decisions. Read it before deciding what to work on next.
- `METHODOLOGY.md` — how this system thinks about layout, motion,
  interaction and conversion, synthesised from NN/g, Baymard and IxDF. The
  reasoning behind the digest; read it when a rule needs applying to a case it
  doesn't cover.
- `TYPE-ROLES.md` — the role contract: which token sizes what, the h2
  ruling (40px opens a section, 36px is a sub-heading inside one, 48px is
  retired as a heading and survives only as `--equinet-fontsize-price`), the
  spacing ladder, and the known gaps.
- Type specs: `assets/type/` holds the ten Figma typography exports — the
  canonical hierarchy, and the source of record where a token disagrees. See
  `assets/type/README.md`.
- Component sources: `assets/components/` holds the Figma exports a component
  was measured from — `eyebrow-plain` and `eyebrow-solid`, both 115 × 32.
  Never placed on a page; they carry live text. See
  `assets/components/README.md`.
- Status icons: `assets/icons/status/` holds four exports of a check in a
  circle — the reference geometry for `.eq-check`, the system's touch of teal.
  See `assets/icons/status/README.md`.
- Backgrounds: `assets/backgrounds/` holds three draughtsman's line-work
  frames at 1619 wide — hero banner, process flow, market amplification. One
  ink each (`charade-400` or `charade-500`), transparent, decorative only.
  See `assets/backgrounds/README.md` for placement and the contrast limits.
- Icons: `assets/icons/` holds four groups — three control icons at the root
  that take `currentColor`, five 43 × 43 concept marks (`nodes/`), eight
  65 × 65 service tiles (`service-tiles/`) and five 69 × 69 service-line
  marks (`service-marks/`). `assets/manifest.json` is the live count. Read that folder's `README.md`
  first: only the three root icons recolour with their control; the nodes
  hardcode their ink; and the tiles are white-on-navy artwork that must not be
  recoloured — though the **glyph inside a tile is substitutable**, and may be
  swapped for a context-appropriate Lucide icon keeping the rect, gradient and
  radius untouched (rule set 2026-09-24; `ICON-REFERENCE.md` has the contract
  and a per-service mapping). **Use Lucide freely** for
  every icon Equinet has no geometry for — cards, lists, stats, steps and
  service rows should carry icons wherever they help scanning. A Lucide icon
  draws a true 1.5px stroke (`stroke-width="1.5"`, the same as Equinet's own),
  sits on a 24 × 24 canvas, never exceeds 48px, carries a one-line source
  comment (`<!-- lucide/name -->`), and has its path fetched from the library
  rather than drawn from memory. See `assets/icons/ICON-REFERENCE.md`. Never
  draw a custom glyph by hand.

**Spacing and frame — token values only, nothing arbitrary.**
- Padding and gaps: the `equinet-space-*` scale (see **Spacing**). A raw
  pixel value not on that scale is a promotion candidate, not a free choice.
- Corners: `equinet-radius-card` (7px) or `equinet-btn-radius` (7px, growing
  to 8px on primary hover only) — both defined in `tokens.css`.
  Where a card has a stroke on one edge, that edge's two corners are square (rule 10l).
- Elevation: `equinet-shadow-*`, matched to the resolved card-lift pattern
  (see **Cards**) — not a new shadow invented to taste.
- Borders and dividers: `equinet-color-border` for UI; the `diagram-line`
  tokens only for marketing/illustration content, never for UI (see
  **Diagram illustration**).

**Typography — the two families, the real scale, nothing else.**
Open Sans for headings, Source Sans Pro for body, Playfair Display only as the
already-established optional accent (see **Type**). No third typeface. No
size outside `equinet-fontsize-*`. Section headings are
`--equinet-fontsize-section-heading` (36px), not `--equinet-fontsize-h2`
(48px, the canonical Figma variable, applied in no comp). Weight follows the
family: 800 for Open Sans, 900 for the body family. Every h2 is uppercase with
the heading drop shadow, no exceptions — see **Type** for the exact values.

**Where tokens don't dictate an answer, general UI practice fills the gap —
it doesn't license invention:**
- Contrast: WCAG 2.1 AA, measured rather than eyeballed (see
  **Accessibility**) — except the one signed-off exception already on
  record for the primary button.
- Alignment: repeated elements — cards in a row, icons in a list — share a
  baseline or edge, not independently placed.
- Hierarchy: one clear focal point per section; heading level follows
  document order, never chosen for its visual size (see **Type**).
- Density: the button's 56px height and the spacing scale's rhythm exist so
  interactive targets and gaps don't need re-deriving per design — use them
  rather than judging by eye whether something looks crowded.

**Layout — start from the pattern, then vary it.**
`.eq-stagger` in `components/bundle.css` handles alternating media/text rows,
sized to the real illustration ratios and already carrying the right media
modifier per folder. Vary the rhythm where the content earns it — regroup,
break the alternation for a full-width moment — but keep spacing on the
`--equinet-space-*` scale, and don't put square `pictonodes/` in a 16:9 row.

**Say so rather than approximate.**
If something here can't be satisfied — no illustration matches the subject, a
needed icon has no geometry, a token doesn't exist for a value the design
wants — state that plainly in the output instead of filling the gap with
something plausible. A near-miss illustration, an invented hue or a fabricated
glyph is worse than an honest omission, because it looks finished and hides
the problem. This applies to every rule above.

## Accessibility

WCAG 2.1 AA is the floor, and conformance is measured rather than assumed.
Contrast is calculated from the token values or sampled from rendered pixels —
gradients and text over images at their worst point, not their average.

Native elements first: `<button>` for actions, `<a>` for navigation, real heading
levels in document order. ARIA only where no native element carries the
semantics.

**One accepted exception.** The white primary-button label measures 3.4:1 at
rest, 2.5:1 on the light hover and 4.4:1 on the dark hover — below the 4.5:1
minimum for 16px text. The client accepted this on 2026-09-21. It is not to be
compensated for with a text shadow or stroke, and it does not extend to any other
component. Raising the label to 18.66px at weight 700 would bring the default and
dark-hover fills into the large-text threshold; the light hover would still fail.

**One unresolved.** Orange eyebrow text on the pale orange pill measures
2.90:1 — and on white 3.41:1, on `surface--alt` 3.14:1, on navy 3.08:1. At
12px / 700 none of those is large text, so the threshold is 4.5:1 and every
ground fails. As of 2026-10-16 this is no longer hypothetical: the eyebrow
ships as `.eq-eyebrow` with the Figma source in `assets/components/`. Still
not raised with the client. `.eq-eyebrow--solid-safe` (label in
`--equinet-color-text`, 12.93:1) and `.eq-eyebrow--on-dark` are the compliant
forms in the meantime — though from 2026-10-17 `--on-dark` is
`--equinet-color-orange--light` at **4.15:1**, chosen over the compliant pale
amber because the pale read as off-white rather than as the accent. It misses
4.5:1 by 0.35. `#F69160`, 4% lighter, clears 4.58:1 and is visually
indistinguishable if a compliant form is ever wanted. `.eq-card--stacked` makes it three: its stat values
(18px/600) and read-more (16px/600) are both 3.41:1 on white, with
`.eq-card__stat--aa` and `.eq-card__action--aa` as the compliant forms. Those
two drop the orange entirely, because no orange here reaches 4.5:1 on white —
`--equinet-color-orange--dark` is nearest at 4.37:1. The 2026-09-21 button
exception was scoped so it does not extend to another component, so all three
need their own ruling.

## Engineering contract

This system is consumed as HubSpot CMS modules, not as a component bundle, so
the constraints that keep an implementation on-system live here as prose
rather than as code. A build is not finished until it passes:

- **Fields.json.** Padding, background colour and background gradient are
  style-group fields with `module.styles.*` accessors — a bare `module.*`
  path silently resolves to empty. `controlling_field_path`, not
  `controlling_field`, drives visibility. Repeaters set
  `occurrence.sorting_label_field: null`. Field names are unique across the
  whole file, including inside groups and repeaters.
- **HubL.** Link fields are read as `field.url.href`, guarded before
  `escape_url` is applied to avoid breaking the anchor on an empty value. Only
  `\"` and `\\` are valid escapes in a HubL string — `\s` fails the upload
  lexer where `\\s` succeeds.
- **Forbidden strings.** No FontAwesome, `{% icon %}` or `{% cta %}` — icons
  are inline SVG, links are native anchors and buttons.
- **CSS scoping.** No `:root` block outside `tokens.css`. `overflow: clip`,
  not `overflow: hidden`, so a clipped container cannot swallow a focus ring.
  A `transition` list lives on the component that animates, never in a shared
  hover block a later rule can silently override.
- **Measurement, not estimation.** Font metrics come from the TTF binary
  (`sTypoAscender`, `sTypoDescender`, `USE_TYPO_METRICS`), not an approximation.
  Contrast is computed from sampled pixels (sRGB-linearised, Pillow), not
  judged by eye.
- **Debugging order.** A hover effect that does not fire is, more often than
  not, a missing or misnamed class in the rendered DOM — checked before the
  CSS rule is suspected.

## Component inventory

Fifteen modules have shipped on this system. New work is checked against this
list before a new pattern is proposed, so the system does not accumulate two
components that do the same job:

`sector-three-column-case-study` · `cagr-four-column` · `pencil_testimonial` ·
`EQNewsletterSubscription` · `2-column-comparison` · `plain_hero_banner` ·
`workshop_one_column` · `2_column_intelligence_engine_steps` ·
`2_column_commercial_diagnostics` · `tabbed_navigation` / `tabbed_navigation_v2`
· `5_column_block_process` · `growth_cards` · `EQ Workshop Hero Banner` ·
`cim-methodology` (Commercial Intelligence Methodology) ·
`client_stories` (sector-grouped client cards, 2026-12-22)

**Verified against actual CSS, as of 2026-09-22:** `cim-methodology`,
`plain_hero_banner`, `sector-three-column-case-study`, `cagr-four-column`,
`pencil_testimonial`, `workshop_one_column`, `2_column_intelligence_engine_steps`
(confirmed intentionally empty). The remaining seven are named from build
history only — nobody has read their CSS. `growth_cards` in particular is
cited by name as the origin of the card-lift pattern without its file ever
having been seen directly.

**Two integrity problems, not new modules:**
- A file uploaded as `5-column-block-process.css` is a byte-for-byte
  duplicate of `cim-methodology`'s CSS. The actual five-column module's
  styling has never been provided under any filename.
- `new_header_module_2026_v3.css` doesn't conform to this system at all — an
  off-brand green palette, its own `:root` block, FontAwesome glyphs, no
  `--equinet-*` token usage anywhere. Excluded from this compilation rather
  than treated as a fifteenth module; worth confirming whether it's meant to
  be on-brand before it ships.

**Also surfaced, out of scope for this system:** `single_narrow_text_column`
is an ESCATEC module (`--escatec-*` prefix), structurally near-identical to
`plain_hero_banner`'s button pattern with the client swapped. Good sign the
patterns generalize past Equinet; its tokens don't belong in this file.

## Open decisions

- **Ruled 2026-12-24 (Paul): every icon draws a true 1.5px stroke at every size.** Replaces the 2026-12-23 ruling (2px, after a
  brief "scale proportionally"), which in turn replaced the 2026-09-24 rule (Equinet's own 2, substituted 1). `tokens.css`:
  `--equinet-icon-stroke` 2 to 1.5 and `--equinet-icon-stroke--substitute` 2 to 1.5. Icons that read the tokens
  (`components/bundle.css`, `built-for-growth-cards`, `sovereign-design-system`) render at 1.5px once `tokens.css` is uploaded;
  against the previous 2px that is lighter, against the old substituted 1px it is heavier. The 22 files in
  `assets/infographics/` still draw Lucide's native 3px at 36px and need reworking to 1.5px.

- **Ruled 2026-12-23 (Paul): every icon draws a true 2px stroke at every size (first ruled as 2 scaling proportionally, changed the same day).** Replaces the 2026-09-24 rule that substituted
  icons declare 1. `--equinet-icon-stroke--substitute` changed from 1 to 2 in `tokens.css`, which also changes `.eq-icon` and
  `.eq-eyebrow__icon` in `components/bundle.css` and `built-for-growth-cards` (it reads the token). Deployed modules that
  reference the token render icons at double weight on their next `tokens.css` upload; check them before uploading. The
  `assets/infographics/` reference set's native-stroke note (rule 8 open item) is superseded.
- **Ruled 2026-12-23 (Paul): `sovereign-design-system` keeps its card hover as a module-specific exception.** The card lifts
  2px instead of the canonical `translateY(-6px)`. It does not become a rule and is not to be copied into another module.
- **Ruled 2026-12-23 (Paul): rules 10q, 10r, 10s and 11d added, and the hub-to-rail responsive infographic pattern recorded
  in `skills/equinet-infographic/SKILL.md`.** Raised by `sovereign-design-system`. Token `--equinet-shadow-callout--teal` added the same day for
  the callout's two-layer teal shadow (no existing value matched). Still undecided from that build: the orange eyebrow on `#F6F5F5` (3.14:1 against the signed-off 3.41:1 on white).

- **Ruled 2026-12-22 (Paul): `client_stories` keeps three differences as one-off exceptions, scoped to that module.** They do not
  become rules and are not to be copied into another module: (1) hover grows the card (`scale(1.02)`) instead of the canonical
  `translateY(-6px)` lift; (2) 24px card padding between 1120 and 1199px and on phones, under rule 10o's 32px floor; (3) the
  "Before the Engine" label shows only on hover and keyboard focus, against rule 10d's "nothing lives only in hover" — it stays in
  the accessibility tree for screen readers and the same statement is visible in the section's note bar. The sector fade-out
  and the teal-50 hover ground were ruled shared component CSS the same day: `.eq-card-group--focus` and `.eq-card--tint-hover` in
  `components/bundle.css` (see **Cards**).
- Whether the primary button's universal-inclusion rule should stay absolute
  or narrow to modules whose design includes a CTA. `cagr-four-column` ships
  `.btn-primary` styling with **no button layer anywhere in its Figma comp**,
  specifically so a future rich-text-inserted button inherits the component —
  a deliberate case for keeping the rule absolute, not just an oversight.
- **Resolved 2026-09-23: arrow travel is 16px.** The Figma exports settle it —
  `button_textual_default.svg` places the chevron at x190,
  `button_textual-Hover.svg` at x206, and the artboard widens by exactly 16.
  `sector-three-column-case-study` was right; `plain_hero_banner` and
  `cim-methodology` ship 8px and have drifted. Token:
  `--equinet-motion-travel--arrow`.
- **New: two button class families coexist.** `.btn-primary` throughout, but
  `sector-three-column-case-study` also carries `.button_primary_large` and
  `.button_textual` as parallel selectors on the same rules. Worth deciding
  whether these are sanctioned aliases or naming drift to retire.
- **New: heading weight and family are inconsistent.** `cagr-four-column` uses
  `--equinet-fontweight-display` (800) via `--equinet-font-heading`.
  `sector-three-column-case-study` hardcodes `font-weight: 900 !important`
  and `font-family: "Open Sans" !important` directly, bypassing both tokens.
- Whether Playfair Display is a system face or a per-module accent.
- Line heights below `lead`, which are currently untokenised.
- Whether `equinet-color-heading` and `equinet-color-text` should merge.
