---
id: claude
status: current
read_when: >-
  Always — Claude Code loads this file at the start of every session in this
  repo. The entry point: what to read for a task, what never to edit by hand,
  and the checks that must pass before a commit.
depends_on: README.md, VERSION
verified: 2026-12-01
---

# Equinet design system — working rules for Claude

The design system for Equinet Media's HubSpot CMS modules, pages and graphics. Version: `VERSION` (a date). Echo it in
anything you build from this repo, so a result can be traced to the files that made it.

## Read first, then only what the task needs

1. `README.md`, "Rules at a glance" — the binding rules. They win over every other document.
2. Then the file for the task. Every document's frontmatter has a `read_when` line; read that, not the whole file.

| Task | Read |
| --- | --- |
| Any value: colour, size, space, radius, shadow | `tokens.css` (the only source of truth) |
| Sizing text, heading levels | `TYPE-ROLES.md` |
| A page or layout from content | `skills/equinet-layout/SKILL.md` |
| An infographic or diagram | `skills/equinet-infographic/SKILL.md`, `assets/infographics/README.md` |
| Choosing or reworking an asset | `assets/manifest.json`, `assets/REWORKING.md`, `assets/illustrations/INDEX.md` |
| Icons | `assets/icons/README.md`, `assets/icons/lucide/INDEX.md` (never draw a glyph from memory) |
| Components and motion | `components/bundle.css`, `components/motion.js`, README "Component CSS" and "Graphic motion" |
| A page for Claude Design | `PROMPT-TEMPLATE.md`, `HANDOFF.md` |
| Why a rule exists | `METHODOLOGY.md`; history in `CHANGELOG.md` (never read a current rule from it) |
| What is broken or undecided | `MAINTENANCE.md` sections 3–4, README "Open decisions" |

Not in this repo: `PROMPT.md`, the Figma-to-HubSpot module-generation prompt. It lives in the Equinet Module Development
project. Do not treat `PROMPT-TEMPLATE.md` as a substitute for it.

## Never edit by hand

- `tokens.json` and `tools/tokens-unrepresentable.md` — run `python tools/build-tokens-json.py`.
- `assets/manifest.json` — run `python tools/build-manifest.py`.
- `CHANGELOG.md` entries already written — add a new dated entry at the top instead.
- `assets/icons/lucide/` — run `python tools/vendor-lucide.py`.
- `README.md` must never contain a `---` line or YAML frontmatter (the design-system format would treat everything below
  it as regenerable).

## When you change something

| Change | Also do |
| --- | --- |
| `tokens.css` | Rebuild `tokens.json`; never change an existing value without saying so — deployed modules render on it |
| An asset | Rebuild the manifest; give it a `<group>-<subject>.svg` name; audit its colours against `tokens.css` first |
| A document | Keep its frontmatter (`id`, `status`, `read_when`, `verified`); update `verified` |
| A skill | Keep `name` equal to the folder and the `description` single-quoted and under 1024 characters |
| Anything | A `CHANGELOG.md` entry; bump `VERSION` to today's date |

## Checks before every commit (CI runs the same: `.github/workflows/checks.yml`)

```bash
python tools/check-docs.py                 # prose, tokens and manifest agree
python tools/build-tokens-json.py --check  # tokens.json is current
python tools/package-skills.py             # skills load; writes dist/*.skill for claude.ai
for t in tests/*.py; do python "$t"; done  # five browser suites (needs: pip install playwright pillow)
```

A failure is fixed, not reported. Before deploying `tokens.css` to HubSpot run `python tools/check-deployed-tokens.py`.

## Skills

The skills folder is the one committed copy. `tools/install-skills.sh` links them into `.claude/skills/` (git-ignored) so Claude
Code loads them as project skills; `tools/package-skills.py` builds `dist/<name>.skill` for claude.ai upload.

## Hard limits

- No colour, size or font that is not in `tokens.css`. If one is needed, stop and say so.
- WCAG 2.1 AA, measured. Accepted exceptions are listed in README; do not add one silently.
- No invented figures: every number comes from supplied content or `assets/charts/data.json`, with its source.
- Never commit credentials. `.env` is ignored; `.env.example` holds names only.
