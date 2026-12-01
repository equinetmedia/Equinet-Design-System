#!/usr/bin/env python3
"""Verify a built set.   python verify.py <out_dir>

Checks, in the order they bit us:  text fits its box (standalone SVGs) · every hotspot still works AFTER the entrance
cleanup · all role elements end opaque (desktop and phone) · reduced motion and no-JS leave nothing hidden ·
SVGs use the chosen font · the repo's own auditor (tools/check-built-page.py).  Prints the counts the layout skill
asks you to report.  Exit code 1 on any failure."""
import glob, json, os, re, subprocess, sys, tempfile
from eqg import REPO, FONT_NAME, fontface_css, DESKTOP_W, PHONE_W
from palette_audit import audit_text, contrast_table
from playwright.sync_api import sync_playwright
out = sys.argv[1]; fails = []
print('equinet-infographic skill version', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'VERSION')).read().strip())
def check(label, ok, extra=''):
    print(('PASS ' if ok else 'FAIL ') + label + (f'  {extra}' if extra else '')); (None if ok else fails.append(label))

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    # 1. every standalone SVG: text sits inside its card with clearance, nothing past the canvas edge
    for f in sorted(glob.glob(out + '/*.svg')):
        svg = open(f).read(); H = int(re.search(r'viewBox="0 0 \d+ (\d+)"', svg).group(1)); W = int(re.search(r'viewBox="0 0 (\d+)', svg).group(1))
        pg.set_viewport_size({'width': W, 'height': H}); pg.set_content(f'<style>{fontface_css()}</style><body style="margin:0">{svg}</body>'); pg.wait_for_timeout(120)
        bad = pg.evaluate('''() => { const o=[];
            const VB=document.querySelector('svg').viewBox.baseVal;
            document.querySelectorAll('svg [data-role=card],svg [data-role=accent]').forEach(g=>{
            const r=g.querySelector('rect.eqg-card,rect.eqg-point,rect.eqg-focus,rect.eqg-panel,rect.eqg-absent'); if(!r) return; const R=r.getBBox(); if(R.width>VB.width*0.6) return;
            g.querySelectorAll('text').forEach(t=>{const B=t.getBBox();
              if(B.x-R.x<19||R.x+R.width-B.x-B.width<19||B.y-R.y<16||R.y+R.height-B.y-B.height<16) o.push('tight: '+t.textContent.slice(0,28));});
            const col={}; g.querySelectorAll('text').forEach(t=>{const k=Math.round(t.getBBox().x/4); col[k]=(col[k]||0)+1;});
            if(Math.max(0,...Object.values(col))>=5) o.push('cramped, 5+ wrapped lines in one column: '+(g.querySelector('text')||{}).textContent);});
            const vb=document.querySelector('svg').viewBox.baseVal; document.querySelectorAll('svg text').forEach(t=>{const B=t.getBBox(); if(B.x<8||B.x+B.width>vb.width-8) o.push('CANVAS '+t.textContent.slice(0,28));
              const MIN=vb.width>=1000?20:14; if(parseFloat(getComputedStyle(t).fontSize)<MIN) o.push('text under '+MIN+'px: '+t.textContent.slice(0,20));}); return o;}''')
        gaps = pg.evaluate('''() => { const W=document.querySelector('svg').viewBox.baseVal.width; const bx=[...document.querySelectorAll('svg rect.eqg-card,svg rect.eqg-point,svg rect.eqg-focus,svg rect.eqg-panel,svg rect.eqg-absent,svg rect.eqg-container')]
              .map(r=>({b:r.getBBox(), c:r.classList.contains('eqg-container')||r.classList.contains('eqg-panel')})).filter(o=>o.b.width<W*0.6||o.c); const out=[];
            const has=(a,b)=>a.x<=b.x+1&&a.y<=b.y+1&&a.x+a.width>=b.x+b.width-1&&a.y+a.height>=b.y+b.height-1;
            for(let i=0;i<bx.length;i++)for(let j=i+1;j<bx.length;j++){const a=bx[i].b,b=bx[j].b; if(has(a,b)||has(b,a)) continue;
              const gx=Math.max(b.x-(a.x+a.width),a.x-(b.x+b.width)), gy=Math.max(b.y-(a.y+a.height),a.y-(b.y+b.height)); const d=Math.hypot(Math.max(0,gx),Math.max(0,gy));
              if(d<12) out.push(Math.round(d)+'px between boxes at ('+Math.round(a.x)+','+Math.round(a.y)+') and ('+Math.round(b.x)+','+Math.round(b.y)+')');} return out;}''')
        check('clear space ' + os.path.basename(f)[:52], not bad and not gaps, '; '.join((bad + gaps)[:3]))
        check('font ' + os.path.basename(f)[:60], FONT_NAME in svg and 'Open Sans' not in svg)
        want = PHONE_W if '-mobile-' in f else DESKTOP_W
        check(f'width exactly {want}px  ' + os.path.basename(f)[:50], W == want and re.search(r'<svg[^>]* width="%d"' % want, svg) is not None, f'viewBox width {W}')
        pal = audit_text(svg); check('palette (tokens only) ' + os.path.basename(f)[:50], not pal, '; '.join(pal[:4]))
    b.close()

for what, fg, bg, r, need, ok in contrast_table():
    if not ok: check(f'contrast {r:.2f}:1 < {need:g}: {what}', False)
html = out + '/preview.html'
with sync_playwright() as p:
    b = p.chromium.launch()
    for label, vw in (('desktop 1400px', 1400), ('phone 390px', 390)):
        ctx = b.new_context(viewport={'width': vw, 'height': 900}, reduced_motion='no-preference'); pg = ctx.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + os.path.abspath(html)); pg.wait_for_timeout(500)
        names = pg.evaluate("[...document.querySelectorAll('svg[data-asset]')].filter(s=>s.getBoundingClientRect().width>0).map(s=>s.dataset.asset)")
        counts = pg.evaluate('''() => { const s=[...document.querySelectorAll('svg[data-asset]')].filter(s=>s.getBoundingClientRect().width>0);
            const d=s.flatMap(x=>[...x.querySelectorAll('rect,circle,path,line')]).filter(e=>!e.closest('defs')&&!e.closest('[data-role=hit]')&&e.getAttribute('data-role')!=='hit');
            return {shown:s.length, drawn:d.length, insideRole:d.filter(e=>e.closest('[data-role]')).length, accents:s.map(x=>x.querySelectorAll('[data-role=accent]').length),
                    bodyPx:s.map(x=>+(x.getBoundingClientRect().width/x.viewBox.baseVal.width*(x.viewBox.baseVal.width>=1000?24:16)).toFixed(1)), reveal:document.querySelectorAll('[data-reveal]').length}}''')
        print(f'[{label}]', json.dumps(counts))
        check(f'{label}: every graphic has its accent (the point or focus that arrives last)', all(a >= 1 for a in counts['accents']), str(counts['accents']))
        for a in names:                                    # hotspots, tested AFTER the cleanup step (2s after entrance)
            sel = f'svg[data-asset="{a}"]'
            pg.evaluate(f'document.querySelector(\'{sel}\').scrollIntoView({{block:"center"}})'); pg.wait_for_timeout(3300)
            tabs, btn = pg.locator(sel + ' [role=tab]'), pg.locator(sel + ' [role=button]'); ok = True
            for i in range(tabs.count()):
                tabs.nth(i).click(); pg.wait_for_timeout(70)
                st = pg.evaluate(f'''() => [...document.querySelectorAll('{sel} [role=tab]')].map(x=>[x.getAttribute('aria-selected'), document.getElementById(x.getAttribute('aria-controls')).hasAttribute('hidden')])''')
                ok &= st[i][0] == 'true' and sum(s[0] == 'true' for s in st) == 1 and all((s[0] == 'true') == (not s[1]) for s in st)
            if btn.count():
                btn.first.click(); pg.wait_for_timeout(80)
                ok &= pg.evaluate(f"document.querySelector('{sel} [role=button]').getAttribute('aria-expanded')") == 'true'
            if tabs.count() or btn.count(): check(f'{label}: hotspots work after entrance  {a}', ok)
        op = pg.evaluate('''() => [...document.querySelectorAll('svg[data-asset]')].filter(s=>s.getBoundingClientRect().width>0).flatMap(s=>[...s.querySelectorAll('[data-role]:not([data-role=hit])')]).filter(e=>getComputedStyle(e).opacity!=='1').length''')
        check(f'{label}: all role elements opaque after entrance', op == 0, f'{op} not opaque' if op else '')
        check(f'{label}: no script errors', not errs, str(errs[:2]) if errs else ''); ctx.close()
    ctx = b.new_context(viewport={'width': 1000, 'height': 800}, reduced_motion='reduce'); pg = ctx.new_page(); pg.goto('file://' + os.path.abspath(html)); pg.wait_for_timeout(400)
    check('reduced motion: nothing armed or hidden', pg.evaluate("document.querySelectorAll('svg.eq-motion').length") == 0 and
          pg.evaluate("[...document.querySelectorAll('svg [data-role]:not([data-role=hit])')].filter(e=>getComputedStyle(e).opacity!=='1').length") == 0); ctx.close()
    ctx = b.new_context(viewport={'width': 1000, 'height': 800}, java_script_enabled=False); pg = ctx.new_page(); pg.goto('file://' + os.path.abspath(html)); pg.wait_for_timeout(300)
    check('no JS: every panel readable, nothing hidden', pg.evaluate("[...document.querySelectorAll('.eq-graphic__panel')].filter(p=>p.hidden).length") == 0 and
          pg.evaluate("[...document.querySelectorAll('svg [data-role]:not([data-role=hit])')].filter(e=>getComputedStyle(e).opacity!=='1').length") == 0)
    pg.locator('.pv-sec').first.screenshot(path=os.path.join(tempfile.gettempdir(), 'eqg-nojs-first-section.png')); ctx.close(); b.close()
print('\n--- the repo auditor (tools/check-built-page.py)')
r = subprocess.run([sys.executable, REPO + '/tools/check-built-page.py', html], capture_output=True, text=True); print(r.stdout[-1800:])
print('NOTE: also LOOK at', os.path.join(tempfile.gettempdir(), 'eqg-nojs-first-section.png'), 'and at a screenshot of every graphic. Numbers pass screenshots that are wrong.')
sys.exit(1 if fails else 0)
