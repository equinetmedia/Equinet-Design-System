#!/usr/bin/env python3
"""Fetch Source Sans Pro (400/600/700, latin) from npm's @fontsource package and write TTF (for measuring and
for installing locally) and WOFF2 (for the preview/PDF pages) into scripts/fonts/.  Run once."""
import os, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, 'fonts'); os.makedirs(out, exist_ok=True)
try:
    from fontTools.ttLib import TTFont
except ImportError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'fonttools', 'brotli', '--break-system-packages', '-q'])
    from fontTools.ttLib import TTFont
tmp = tempfile.mkdtemp()
subprocess.check_call(['npm', 'init', '-y'], cwd=tmp, stdout=subprocess.DEVNULL)
subprocess.check_call(['npm', 'install', '@fontsource/source-sans-pro'], cwd=tmp, stdout=subprocess.DEVNULL)
src = os.path.join(tmp, 'node_modules/@fontsource/source-sans-pro/files')
for w in (400, 600, 700):
    f = TTFont(os.path.join(src, f'source-sans-pro-latin-{w}-normal.woff')); f.flavor = None
    f.save(os.path.join(out, f'SourceSansPro-{w}.ttf'))
    shutil.copy(os.path.join(src, f'source-sans-pro-latin-{w}-normal.woff2'), os.path.join(out, f'SourceSansPro-{w}.woff2'))
print('Source Sans Pro written to', out)
print('For headless Chromium checks, @font-face is injected by the preview/verify scripts; no system install is needed.')
