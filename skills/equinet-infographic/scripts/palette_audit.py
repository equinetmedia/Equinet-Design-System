#!/usr/bin/env python3
"""Palette audit: every colour in a graphic must be a token from tokens.css.

    python palette_audit.py out_dir_or_files…        # fail on any colour that is not a token reference
    python palette_audit.py --contrast               # contrast of every role pairing, computed from tokens.css

Allowed: var(--equinet-color-*, <the value tokens.css gives it>) and none / transparent / url(#gradient).
Flagged: a raw hex or rgb()/hsl() anywhere, a colour keyword (white, black…), a var() whose name tokens.css does not
define, and a var() whose fallback differs from tokens.css.  If a colour you want is not a token, do not add it:
choose the nearest existing token, or ask for tokens.css to be updated first."""
import glob, os, re, sys
from eqg import TOKENS, tok

COLOUR_PROP = r'(?:fill|stroke|stop-color|flood-color|color|background(?:-color)?)'
ALLOWED_WORDS = {'none', 'transparent', 'inherit', 'currentcolor'}

def audit_text(text):
    issues = []
    for name, fb in re.findall(r'var\((--equinet-[a-z0-9-]+),\s*([^)]*)\)', text):
        if name not in TOKENS: issues.append(f'undefined token {name}')
        elif name.startswith('--equinet-color-') and TOKENS[name].upper() != fb.strip().upper():
            issues.append(f'{name}: fallback {fb.strip()} but tokens.css says {TOKENS[name]}')
    bare = re.sub(r'var\(--equinet-[a-z0-9-]+,\s*[^)]*\)', 'TOKEN', text)
    bare = re.sub(r'url\([^)]*\)', 'URL', bare)
    for hx in sorted(set(re.findall(r'#[0-9A-Fa-f]{3,8}\b', bare))):
        issues.append(f'raw hex {hx}' + (' (this value IS a token: reference it)' if hx.upper() in {x.upper() for k, x in TOKENS.items() if k.startswith('--equinet-color-')} else ' (not in tokens.css)'))
    for fn in sorted(set(re.findall(r'\b(?:rgba?|hsla?)\([^)]*\)', bare))): issues.append(f'raw colour function {fn}')
    for w in sorted(set(re.findall(COLOUR_PROP + r'\s*[:=]\s*"?([a-zA-Z]+)', bare))):
        if w.lower() not in ALLOWED_WORDS and w not in ('TOKEN', 'URL'): issues.append(f'colour keyword "{w}"')
    return issues

def lum(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    f = lambda x: x/12.92 if x <= .03928 else ((x+.055)/1.055)**2.4
    return .2126*f(c[0]) + .7152*f(c[1]) + .0722*f(c[2])
def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + .05) / (lb + .05)

PAIRS = [  # (what, foreground token, background token, needed). 2026-12 roles; eqg._fills() chooses text colours from these.
    ('title / box name (heading) on card, top of gradient', 'color-heading', 'color-surface--alt', 4.5),
    ('box name (heading) on container / absent tint', 'color-heading', 'color-diagram-tint--pale', 4.5),
    ('description (diagram-text) on card, top of gradient', 'color-diagram-text', 'color-surface--alt', 4.5),
    ('description (diagram-text) on card, bottom of gradient', 'color-diagram-text', 'color-surface', 4.5),
    ('description (diagram-text) on panel (charade-50)', 'color-diagram-text', 'color-charade-50', 4.5),
    ('description (diagram-text) on container tint', 'color-diagram-text', 'color-diagram-tint--pale', 4.5),
    ('phone focus box: name / description on orange--pale', 'color-diagram-text', 'color-orange--pale', 4.5),
    ('desktop focus box: amber-600 text on orange--pale (LARGE TEXT ONLY, >=24px at 1:1)', 'color-orange--dark', 'color-orange--pale', 3),
    ('point box: name (surface) on navy', 'color-surface', 'color-navy', 4.5),
    ('point box: description (tint--pale) on navy', 'color-diagram-tint--pale', 'color-navy', 4.5),
    ('point box: icon (orange--light) on navy', 'color-orange--light', 'color-navy', 3),
    ('card icon (orange) on card, top of gradient', 'color-orange', 'color-surface--alt', 3),
    ('focus icon / border / badge (amber-600) on orange--pale', 'color-orange--dark', 'color-orange--pale', 3),
    ('container icon (diagram-text) on tint', 'color-diagram-text', 'color-diagram-tint--pale', 3),
    ('tile icon (surface) on night tile', 'color-surface', 'color-night-default', 3),
    ('orange badge (amber-600, 24px numeral) on card', 'color-orange--dark', 'color-surface--alt', 3),
    ('orange badge (amber-600) on container tint', 'color-orange--dark', 'color-diagram-tint--pale', 3),
    ('slate badge (diagram-text) on card', 'color-diagram-text', 'color-surface--alt', 4.5),
    ('node dot / port tab on card ground (surface--alt)', 'color-diagram-line', 'color-surface--alt', 3),
    ('node dot / port tab on container tint', 'color-diagram-line', 'color-diagram-tint--pale', 3),
    ('dashed container outline on surface--alt section', 'color-diagram-line', 'color-surface--alt', 3),
    ('focus outline on surface--alt section', 'color-orange--dark', 'color-surface--alt', 3),
    ('on a surface--alt section: footer (body)', 'color-body', 'color-surface--alt', 4.5),
    ('connector line + arrowhead (DECORATIVE: tab and dot carry the link)', 'color-diagram-connector', 'color-surface', 0),
    ('card outline / chip / table rule (decorative)', 'color-border', 'color-surface', 0),
]
# Not supported: dark sections (--equinet-color-surface--dark / navy). Heading, body and connector tokens are all dark-on-light.
def contrast_table():
    rows = []
    for what, fg, bg, need in PAIRS:
        r = ratio(tok(fg), tok(bg)); rows.append((what, fg, bg, r, need, r >= need))
    return rows

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--contrast' in args:
        bad = 0
        for what, fg, bg, r, need, ok in contrast_table():
            print(f'{"PASS" if ok else "FAIL"} {r:5.2f}:1 (need {need:g})  {what}   [{fg} on {bg}]'); bad += (not ok)
        sys.exit(1 if bad else 0)
    files = []
    for a in args: files += glob.glob(os.path.join(a, '*.svg')) if os.path.isdir(a) else [a]
    total = 0
    for f in sorted(files):
        iss = audit_text(open(f).read()); total += len(iss)
        print(('PASS ' if not iss else 'FAIL ') + os.path.basename(f) + ('' if not iss else '  ' + '; '.join(iss)))
    sys.exit(1 if total else 0)
