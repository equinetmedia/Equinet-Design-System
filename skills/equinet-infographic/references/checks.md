---
id: infographic-checks
status: current
read_when: >-
  Verifying or handing off an infographic build: palette and contrast rules, motion and hotspot contracts, the pitfalls log and the close-out lists.
depends_on: assets/infographics/README.md, tokens.css
verified: 2026-12-01
---

# Checks, contracts and the pitfalls that already cost us a round

## Palette and contrast: computed, never eyeballed
`python scripts/palette_audit.py --contrast` computes every role pairing from `tokens.css` (text ≥4.5, meaningful
graphics ≥3). `verify.py` runs it and fails the build on any shortfall; `palette_audit.py <dir>` fails any graphic that
contains a colour which is not a token reference. Both read `tokens.css` from the repo, so they stay correct when the
tokens change. `color-border` is 2.0:1 on white: card outlines, chips and table rules only. `color-diagram-connector` (the same grey)
is the connector line and arrowhead by owner decision 2026-12-01, accepted ONLY because the port tab and node dot
(`diagram-line`, 4.39:1) mark every link: never draw a connector without both. Orange text on pale orange (3.72:1) is
allowed only at 24 px or more, i.e. desktop at 1:1. A failing pair is fixed by choosing another existing token.

## Motion contract (`components/motion.js`)
- `data-asset` on the SVG root; `data-role` (panel, card, connector, node, accent) on groups holding every drawn element.
  Put text INSIDE the role group of its box, or it appears before the box does.
- Connectors draw on only if `stroke` and `fill="none"` are ATTRIBUTES (the script reads attributes, not CSS) and the path
  is not dashed. Dotted/dashed connectors and filled arrowheads fade instead. That is fine.
- Accent arrives last. Navy `point` boxes are the accent; a graphic with no point gives its focus box `role='accent'`.
  Parallel outcomes may share the accent role; two different kinds of accent may not. Do not highlight with opacity or transform (the script owns both on `[data-role]`).
- Do not annotate icons; the script skips anything ≤64 px anyway.
- Inline every SVG. `<img>` cannot animate and cannot use page fonts.

## Hotspots (tab sets and disclosures)
Markup per part, inside the SVG: `<g class="eq-graphic__hotspot" role="tab|button" id aria-controls><title>name</title>
<rect data-role="hit" …/> …artwork… </g>`. **The hit rect goes FIRST (under the artwork)**: its selected state is an opaque
fill and would cover everything if it were on top. `eqg` outsets it 6 px so the ring shows outside the part.
Panels are HTML after the SVG, `class="eq-graphic__panel"`, written VISIBLE (only the script hides them). The SVG root
role is `tablist` for tab sets and `group` for disclosures-only: `role="img"` would hide the hotspots from assistive tech.
A tab set needs ≥2 parts that each have something worth revealing. A lone part is a disclosure (`role="button"`); the repo's
auditor still lists those as flat, so say so rather than invent a second panel.
**Panel text comes only from the supplied content** (quote or lightly trim the article). Flag placement for confirmation.
**Repo bug:** `motion.js` `cleanup()` replaces the finished SVG with a clone and kills hotspot handlers ~2 s after the
entrance. `package_page.py` patches the inlined copy and writes `motion-hotspot-fix.diff`; offer it upstream.

## Pitfalls we hit (each one looked fine in a screenshot)
1. **Stale installed skill.** The installed equinet-layout was 205 lines; the repo's was 539 and held the connector
   rules, Phase 3 and the hotspot contract. Read the repo's `skills/equinet-layout/SKILL.md`, never the installed copy.
2. **Style bleed.** `<style>` in an inline SVG is page-global. Scope every selector to `svg[data-asset="slug"]`, put
   `filter`/`fill:url()` per-SVG with unique ids, and never share class rules between graphics.
3. **Judging from the rules instead of the artwork.** Render 4–6 reference SVGs and look; measure with a script.
4. **Numbers pass, picture wrong.** Always view every graphic, both layouts, plus the no-JS render.
5. **Hit rect on top** hid the selected row's text (see Hotspots).
6. **Shadow region.** The filter needs `y=-40% height=260%` or the 34 px offset clips.
7. **Font tables.** Open Sans is a variable font whose axes are `[Weight, Width]`; passing them reversed measured the
   wrong weight and let titles overflow. Verify text fit in Chromium, not only in the measuring code.
8. **Font loading.** SVGs carry only the family name; the page must load the font. Do not embed `@font-face` per SVG.
9. **`mkdir -p a/{b,c}` fails in `sh`.** Use bash or separate arguments, and confirm the folder exists before writing.
10. **Raw white and black.** `#fff` for numerals and fields, `#000` for the shadow flood: invisible in a screenshot, and
    off-palette. There is no white token (use `color-surface`); the shadow colour is `color-black`. The builder now reads
    every colour from `tokens.css` and the audit fails raw values.
11. **Orange on a container.** `color-orange` is 3.41:1 on white but 2.92:1 on `diagram-tint--pale`. The 2026-12 style
    avoids it: focus outlines and badges are `orange--dark`, container icons `diagram-text` (`eqg._fills()` chooses).
12. **Typed fallbacks drift.** Hand-typing a token's hex as the `var()` fallback invites errors; `v()` reads the value
    from `tokens.css` and refuses a fallback that disagrees.

## Close-out (the repo's Phase 2/3 report)
State the counts `verify.py` prints, answer the sixteen Phase 3 questions that apply to graphics (hover only on things that
act; every target ≥24×24; works with no JS/pointer/motion; every figure sourced; absence marked), then three lists:
components newly built; data gaps (no invented figures: panels and labels come from the content); needs confirmation
(panel placement, any invented wording, deviations above).
13. **Cramped by the system's own standard.** Card padding 1.0em and sibling gaps 1.0em, against the artwork's 1.33em and
    more. Measure the reference artwork's spacing before choosing padding; take it from the spacing tokens.
14. **Slivers.** Four steps in a row left ~110 px text columns wrapping to 3–4 lines. Padding cannot fix that; the layout
    was wrong. Change the layout (aligned columns, stacked icon, stack on a phone) and let `box()`'s sliver warning and
    `verify.py`'s cramped-column check catch the next one.
15. **Stretched graphics.** An SVG scaled to its container shows its text larger or smaller than the next graphic's. Embed
    at natural width (`max-width` = viewBox width).
16. **Painted ground.** Do not add a background to the SVG. Graphics stay transparent so they sit on the page section's
    own token ground; check contrast for that ground (`palette_audit.py --contrast` includes `surface--alt`).
17. **Mixed canvas widths.** Graphics built at 620, 680 and 840 px rendered their text at different sizes on one page. All
    desktop graphics share one width: **1200 px since 2026-12-01** (840 from 2026-11-21; phone 360). `Canvas.desktop`,
    `build()` and `verify.py` enforce it. Change `DESKTOP_W` only when the owner says so.
18. **Narrow content on a fixed canvas.** A chain that needs 960 px is centred on the 1200 canvas, not given its own width;
    a row that leaves text columns under 240 px is re-laid out (see pitfall 14).
19. **Class rules beat fill attributes.** A `fill="…"` attribute on a `<text>` carrying an `eqg-` class is overridden by the
    class rule, so navy boxes rendered dark text on navy. Per-element colours go in `style="fill:…"`; `eqg` does this.
20. **Measuring one size, drawing another.** A centred hero icon drew at 48 px while `measure()` assumed 36, so boxes came
    out 12 px short. Pass the same `icon_size`/`tiled`/`plain` to `measure()` as to `box()`.
21. **Icon `<line>` elements read as bare connectors** to the repo auditor. `lucide()` now writes them as paths.
22. **Clip paths are not backgrounds.** Figma exports a full-size white `<rect>` inside `<clipPath>`; deleting it blanks the
    graphic. Check the parent element before calling a rect a painted ground.
