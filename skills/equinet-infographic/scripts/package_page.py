#!/usr/bin/env python3
"""Write the deliverables for a set of graphics: standalone SVGs (desktop + phone), a preview page with everything
inlined the way the design system requires, an optional A4 PDF, and the motion.js fix as a diff.

    from package_page import build
    build([dict(key='G1', desktop=g1(), mobile=m1(), file='four-views-diagram', placement='After "…"')],
          out_dir, date='2026-11-20', title='…')
"""
import difflib, os, re
from eqg import REPO, esc, fontface_css, C_SURF, DESKTOP_W, PHONE_W

# Repo bug (motion.js cleanup): once an entrance finishes, cleanup() swaps the SVG for a clone, which discards the
# click/keydown handlers on every .eq-graphic__hotspot inside it. Skip the clone for hotspot graphics.
_OLD = "if (svg.parentNode) svg.parentNode.replaceChild(svg.cloneNode(true), svg);"
_NEW = "if (svg.parentNode && !svg.querySelector('.eq-graphic__hotspot')) svg.parentNode.replaceChild(svg.cloneNode(true), svg);"

def patched_motion():
    orig = open(REPO + '/components/motion.js').read()
    if orig.count(_OLD) != 1:        # the repo has been fixed upstream (or changed): use it as is
        return orig, orig
    return orig, orig.replace(_OLD, _NEW)

def _wrapper(g, svg, cls):
    tabs = any(h['role'] == 'tab' for h in g.hot)
    panels = ''.join(f'<div class="eq-graphic__panel" id="{h["panel"]}"><p>{esc(h["text"])}</p></div>' for h in g.hot)
    # natural width: desktop text is 24px (phone 16px) only at 1:1, so never stretch a graphic wider than its viewBox
    return f'<div class="{"eq-graphic eq-graphic--tabs" if tabs else "eq-graphic"} {cls}" style="max-width:{g.W}px;margin-inline:auto">{svg}{panels}</div>'

def build(items, out_dir, date, title='Infographic set (preview)', lead=''):
    os.makedirs(out_dir, exist_ok=True)
    secs = ''
    for it in items:
        gd, gm = it['desktop'], it['mobile']
        assert not gd.warn and not gm.warn, (gd.warn, gm.warn)
        assert gd.W == DESKTOP_W, f'{gd.slug}: desktop graphics are exactly {DESKTOP_W}px wide, not {gd.W}'
        assert gm.W == PHONE_W, f'{gm.slug}: phone graphics are {PHONE_W}px wide, not {gm.W}'
        sd, sm = gd.render(), gm.render()
        open(f'{out_dir}/{it["file"]}-{date}.svg', 'w').write(sd)
        open(f'{out_dir}/{it["file"]}-mobile-{date}.svg', 'w').write(sm)
        secs += (f'<section class="pv-sec"><h2 class="pv-h">{esc(it["key"])} · {esc(gd.title)}</h2>'
                 f'<p class="pv-meta"><strong>Placement:</strong> {esc(it.get("placement", ""))}<br>'
                 f'<strong>File:</strong> {it["file"]}-{date}.svg · {it["file"]}-mobile-{date}.svg</p>'
                 f'<figure class="pv-fig" data-reveal>{_wrapper(gd, sd, "pv-desktop")}{_wrapper(gm, sm, "pv-mobile")}</figure></section>\n')
    tokens = re.sub(r"@import url\([^)]*\);", '', open(REPO + '/tokens.css').read())
    bundle = open(REPO + '/components/bundle.css').read()
    orig, motion = patched_motion()
    if orig != motion:
        open(f'{out_dir}/motion-hotspot-fix.diff', 'w').write(''.join(difflib.unified_diff(
            orig.splitlines(True), motion.splitlines(True), 'a/components/motion.js', 'b/components/motion.js', n=4)))
    face = fontface_css()
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>{face}</style>
<style>{tokens}</style>
<style>{bundle}</style>
<style>
body{{margin:0;background:var(--equinet-color-surface--alt);color:var(--equinet-color-body);font-family:'Source Sans Pro',var(--equinet-font-body);font-size:var(--equinet-fontsize-body);line-height:var(--equinet-lineheight-body)}}
main{{max-width:1296px;margin:0 auto;padding:var(--equinet-space-2xl) var(--equinet-space-md) var(--equinet-space-4xl)}}
h1,.pv-h{{font-family:'Source Sans Pro',var(--equinet-font-body);font-weight:var(--equinet-fontweight-bold);line-height:1.3;color:var(--equinet-color-heading);margin:0 0 var(--equinet-space-2xs)}}
h1{{font-size:var(--equinet-fontsize-h3)}} .pv-h{{font-size:var(--equinet-fontsize-h5)}}
.pv-lead{{margin:0 0 var(--equinet-space-2xl)}} .pv-sec{{margin:0 0 var(--equinet-space-4xl)}}
.pv-meta{{font-size:var(--equinet-fontsize-small);margin:0 0 var(--equinet-space-sm)}}
.pv-fig{{margin:0;padding:var(--equinet-space-md);background:var(--equinet-color-surface);border-radius:var(--equinet-radius-card);box-shadow:var(--equinet-shadow-card)}}
.pv-mobile{{display:none}}
@media (max-width:640px){{.pv-desktop{{display:none}}.pv-mobile{{display:block}}main{{padding-inline:var(--equinet-space-sm)}}.pv-fig{{padding:0}}}}
</style></head><body><main><h1>{esc(title)}</h1><p class="pv-lead">{esc(lead)}</p>
{secs}</main><script>{motion}</script></body></html>'''
    open(f'{out_dir}/preview.html', 'w').write(page)
    return f'{out_dir}/preview.html'

def print_pdf(canvas, path, a4=True):
    """Render one Canvas (already sized 1123x794 for A4 landscape) to a tagged PDF with the font embedded."""
    from playwright.sync_api import sync_playwright
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(canvas.title)}</title><style>{fontface_css()}</style>'
            f'<style>@page{{size:A4 landscape;margin:0}}html,body{{margin:0;background:{C_SURF}}}svg{{display:block;width:297mm;height:210mm}}</style></head>'
            f'<body>{canvas.render()}</body></html>')
    tmp = path + '.html'; open(tmp, 'w').write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1123, 'height': 794})
        pg.goto('file://' + os.path.abspath(tmp)); pg.wait_for_timeout(300)
        pg.pdf(path=path, width='297mm', height='210mm', print_background=True, tagged=True); b.close()
    os.remove(tmp)
