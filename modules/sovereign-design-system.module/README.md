---
id: module-sovereign-design-system-readme
status: current
read_when: >-
  Editing or extending the sovereign-design-system HubSpot module: its fields, behaviour, tokens, breakpoints and open items.
verified: 2026-12-23
---

# sovereign-design-system

New module. Section with eyebrow, heading, lead, a hub-and-five-cards infographic, a "what it gives you" benefits list beside a sticky callout. Built from Figma node 1301:3883 (`section__sovereign-design-system`, desktop 1440) of the EQ Design System file.

| | |
|---|---|
| Module key / meta label | `sovereign-design-system` |
| CSS root class | `.sovereign-design-system` (BEM: `__bg`, `__bg-glow`, `__bg-image`, `__inner`, `__header`, `__eyebrow`, `__heading`, `__lead`, `__diagram`, `__hub`, `__cards`, `__card-item`, `__card`, `__columns`, `__benefits`, `__benefit`, `__callout`, `__cta`) |
| Host template types | `["PAGE"]` |
| Client / prefix | Equinet / `--equinet-` |
| tokens.css | `require_css(get_asset_url("/modules/tokens.css"))`, line 1 of module.html |
| Design-system version built against | `VERSION` 2026-12-22 |
| Last audited | Not audited. Run the `hubspot-module-audit` skill before sign-off |
| Rendered in HubSpot | No. Tested in headless Chromium against a Jinja stand-in for the HubL |

## Fields
**Content:** `eyebrow_text`, `heading`, `heading_level` (h1 to h6, default h2; the look is always the locked h2), `lead`, group `hub` (`hub_name`, `hub_description`), repeater `cards` (exactly 5; `cards_icon` one of layout-template, presentation, file-pen-line, file-text, megaphone; `cards_name`; `cards_description`), `benefits_eyebrow`, `show_benefits_eyebrow`, repeater `benefits` (1 to 8, default 5; `benefits_lead_in`, `benefits_body`), group `callout` (`callout_heading`, `callout_body` rich text limited to bold, italic, link, lists; `callout_cta_text`, `callout_cta_link`).
**Styles (`styles`):** `background_style` (flat / gradient / radial), `background_color` (#F6F5F5), `background_gradient` (#F6F5F5 to #FFFFFF), `radial_outer_color` (#F6F5F5), `radial_inner_color` (#FFFFFF), `radial_blur` (0 to 200, default 80), `radial_size` (20 to 150, default 70), `radial_position` (center / top / bottom), `background_image` (light images only), `background_image_opacity`, `background_parallax` (on), `background_parallax_strength` (5 to 40), `section_padding` (96 / 96 / 0 / 0).

## Notes
- **Heading:** canonical locked h2 (Open Sans 800, 40px, line-height 0.91, letter-spacing -0.07em, uppercase, heading shadow, all `!important`). The live tokens supersede the Figma comp's older -4% tracking and 1.0 line-height. Phones use `--equinet-fontsize-h3` (32px) with the same lock.
- **Infographic:** at 1100px and wider the five cards fan out under the hub (trunk, branches, port tab, arrowhead, node dot). At 1099px and below it becomes a left rail tree. Connector geometry lives in module-local custom properties.
- **Card hover** lifts 2px, not the canonical 6px: a module-specific exception (ruled 2026-12-23, not a rule).
- **Card spacing hierarchy (README 10q):** hub padding 32 (40 at the bottom), card padding 24 with 32 at the bottom (20 and 24 on phones), icon to name 16, name to description 8. The comp used 24 and 12 throughout; changed 2026-12-23 so outer padding outranks inner gaps.
- **Columns:** benefits and callout sit in a two-column grid (`minmax(0,415fr) minmax(0,481fr)`, gap 64, 40 from 768 to 1023) that stacks at 767px and below. The callout heading uses the eyebrow style and sits on the same line as "What it gives you" (the benefits column takes the callout's top padding); the callout has 48px under its link (40 on phones). The callout ground is teal-50 at 80% (`color-mix`, solid teal-50 where unsupported; text stays opaque), so the page ground and any background image show through. Teal-600 heading contrast: 4.69:1 over #F6F5F5, 4.78:1 over white, 4.34:1 over a mid-grey (200) image, so keep images light, as the image field's help text says. The callout is `position: sticky` with `top: var(--equinet-space-4xl, 96px)` to clear the auto-hiding site header, and is static when stacked. A theme wrapper with `overflow: hidden` would stop it sticking.
- **Last benefit** has no divider or bottom padding.
- **Orphans:** `text-wrap: balance` on headings, names and the link label; `text-wrap: pretty` on paragraphs. `module.js` joins the last two words with a non-breaking space where `pretty` is unsupported.
- **Motion:** card hover or focus lifts 2px with `--equinet-shadow-card--hover`; below-the-fold items fade up on a stagger (IntersectionObserver); optional background parallax (rAF-throttled, translate only). All off for `prefers-reduced-motion`.
- **Icons:** vendored Lucide plus `status/CheckCircle-Fill.svg` and `arrow-solid.svg`, inlined, a true 1.5px stroke at every size (`--equinet-icon-stroke` with `vector-effect: non-scaling-stroke`, README 8).
- **Accessibility:** section named by the heading, figure with list semantics, decorative icons `aria-hidden`, new-tab links announce "(opens in a new tab)", visible focus, reduced motion respected.

## Open items
- **Token promoted 2026-12-23:** the callout's teal two-layer shadow is now `--equinet-shadow-callout--teal` in `tokens.css`. Upload `tokens.css` to the theme before this module, or the CSS fallback carries the same value.
- **Contrast:** the orange eyebrow measures 3.14:1 on #F6F5F5 (3.41:1 on white, the signed-off figure). Needs the grey-ground exception confirmed.
- **Link label wrap:** when the callout link wraps on tablet or phone, the arrow sits at the far right of the label.
- **Fixed minimum card height** (194px at 1100px and wider) leaves empty space in cards with short copy.
- **Dark background images** make the fixed dark text unreadable; the image field's help text warns about it. An overlay or dark switch is not built.
- **Sticky offset** is a fixed 96px, not an editable field.
- **Fonts:** Source Sans 3 stood in for Source Sans Pro in test renders, so wraps may differ in HubSpot.
- **Not yet done:** upload and Step 4 parity check against a live render (desktop, about 1000px, phone); audit; the equinet-layout skill update, held until the design is approved.
