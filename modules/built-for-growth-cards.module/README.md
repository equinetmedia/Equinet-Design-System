---
id: module-built-for-growth-cards-readme
status: current
read_when: >-
  Editing or extending the built-for-growth-cards HubSpot module: its fields, tokens consumed, classes and breakpoints.
verified: 2026-12-21
---

# built-for-growth-cards

New module (replaces nothing). Section with heading, lead, a three-column card grid (cards optionally linked) and a CTA button. Built from the audited `built-for-growth` module with new field names and CSS class names, so it can sit beside the original without collisions.

| | |
|---|---|
| Module key / meta label | `built-for-growth-cards` |
| CSS root class | `.built-for-growth-cards` (BEM: `__heading`, `__lead`, `__grid`, `__card`, `__card-image`, `__card-body`, `__card-number`, `__card-title`, `__card-text`, `__card-icon`, `__title-icon`, `__card-link`, `__cta`, `__cta-link`, `__overlay`, `__inner`, `__sr-only`; modifiers `--bg-*`, `__card--no-image`) |
| Host template types | `["PAGE"]` |
| Client / prefix | Equinet / `--equinet-` |
| tokens.css | `require_css(get_asset_url("/modules/tokens.css"))` |
| Last audited | 2026-12-21 — PASS WITH CONDITIONS (0 blockers) |

## Fields
**Content:** `show_section`, `section_id`, `show_eyebrow`, `eyebrow` (pencil eyebrow above the heading, default "Our process"), `show_heading`, `heading_bold`, `heading_light` (bold line first, light line under it; either can be empty), `show_lead`, `lead`, `cards` (3 by default: `card_show_image`, `card_image`, `card_show_number`, `card_number`, `card_title`, `card_icon_svg`, `card_description`, `card_link`), `show_button`, `button_group` (`button_label`, `button_link`; hidden while no link).
**Styles (`style`):** `section_padding_desktop`, `section_padding_mobile`, `background_choice` (the fill behind the image: colour / linear gradient / radial gradient), `background_color`, `background_gradient`, `radial_gradient`, `show_background_image` (on), `background_image`, `background_parallax` (on), `background_parallax_strength` (subtle / medium / strong), `background_gradient`, `radial_gradient` (`position`, `radial_color_first`, `radial_color_second`), `background_overlay` (0% by default), `lead_color`, `card_number_color` (both default to Equinet navy #00426C).

## Notes
- Card grid: 3 per row on desktop. With exactly four cards, they sit in one aligned row from 1100px up (container widens to 1240px); 2 x 2 from 768-1099px; one column at 767px and below.
- Hover/focus: number turns amber-300 (5.0:1 on navy), corner and title icons amber-400.
- Parallax: `module.js` shifts the background layer on scroll (rAF, IntersectionObserver). Off for reduced motion and on phones (background image is hidden at 767px and below).
- Accessibility: `<section>` named by the H2, H3 card titles, one named link per card, matching hover and focus states, `prefers-reduced-motion` respected, CTA #242630 on #F5844D = 5.94:1.
- Cards 2 and 3 default to placeholder copy; edit `cards.default` in fields.json.
- Not verified: live render, theme side padding (module has its own), contrast of editor-chosen colours.

<!-- notes: hand-maintained below this line -->

## Card marker (revision 5)
- Module field `card_marker`: **Number** (default), **Icon**, or **Icon + number**. Per-card `card_marker_icon` picks one of 16 built-in Lucide icons (v1.59.0, ISC, vendored in the design system), or **Automatic**, which assigns search, person, flask, rising line, target, compass, layers, lightbulb by card position.
- Icons are inlined by a HubL macro in `module.html` (no upload, no extra request), 24px, a true 1.5px stroke from `--equinet-icon-stroke` (was 1 via `--equinet-icon-stroke--substitute` until the 2026-12-23 ruling, 2 for a day), `aria-hidden` (the card title names the card). Colour follows the number colour and turns amber on hover and focus, like the number.
- The icon shares the number's row height, so the corner dots stay aligned with the marker in all three modes.
