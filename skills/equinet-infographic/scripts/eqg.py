"""eqg.py — build Equinet infographics in the 2026-12 house style.

Every number here was measured from the reference set in the design-system repo, assets/infographics/ (22 Figma
exports, 1200 px wide, added 2026-12-01). ../references/visual-language.md says where each value comes from.

Setup once:  python scripts/setup_fonts.py                 # Source Sans Pro statics (only if scripts/fonts is missing)
             export EQUINET_REPO=/path/to/Equinet-Design-System   # or clone it into the working directory
"""
import base64, glob, math, os, re
from PIL import ImageFont

# ---- locating the repo and fonts ---------------------------------------------------------
def _find_repo():
    here = os.path.dirname(os.path.abspath(__file__))
    inside = os.path.abspath(os.path.join(here, '..', '..', '..'))     # skills/<skill>/scripts -> repo root; from .claude/skills/<skill>/scripts its parent is
    for p in (os.environ.get('EQUINET_REPO'), inside, os.path.join(inside, '..'), './Equinet-Design-System',
              os.path.expanduser('~/Equinet-Design-System'), '/home/claude/Equinet-Design-System'):
        if p and os.path.isdir(os.path.join(p, 'assets', 'icons', 'lucide')):
            return os.path.abspath(p)
    raise SystemExit('Design-system repo not found.  git clone https://github.com/equinetmedia/Equinet-Design-System.git '
                     'and set EQUINET_REPO.  Do not rely on an installed equinet-layout skill: it can be far behind the repo.')
REPO = _find_repo()
if not os.path.isdir(REPO + '/assets/infographics'):
    raise SystemExit('This repo has no assets/infographics/ (the 2026-12-01 reference set). Pull the latest repo: this skill '
                     'version draws the 1200-wide style measured from those files.')
LUC = REPO + '/assets/icons/lucide/'
FONT_NAME = os.environ.get('EQG_FONT', 'Source Sans Pro')       # Paul's instruction for infographics, 2026-11-20
FONT_DIR = os.environ.get('EQG_FONT_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts'))

def _font_file(w):
    p = os.path.join(FONT_DIR, f'SourceSansPro-{w}.ttf')
    if os.path.exists(p): return p, None
    for h in glob.glob('/usr/share/fonts/**/SourceSans3*wght*.ttf', recursive=True):   # fall back: Source Sans 3 variable
        if 'Italic' not in h: return h, w
    raise SystemExit('No Source Sans font found for measuring text. Run scripts/setup_fonts.py first.')

def fontface_css():
    """@font-face for preview and PDF pages only. Never inside an SVG: it would redeclare once per graphic."""
    out = ''
    for w in (400, 600, 700):
        f = os.path.join(FONT_DIR, f'SourceSansPro-{w}.woff2')
        if os.path.exists(f):
            out += "@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}" % (
                FONT_NAME, w, base64.b64encode(open(f, 'rb').read()).decode())
    return out

# ---- text measurement: used only to wrap lines so nothing overflows -----------------------------
_fc = {}
def tw(text, size=24, weight=400, track=0.0):
    key = (size, weight)
    if key not in _fc:
        w = 400 if weight < 500 else (600 if weight < 650 else 700)
        path, var = _font_file(w)
        _fc[key] = ImageFont.truetype(path, size)
        if var: _fc[key].set_variation_by_axes([var])
    return _fc[key].getlength(text) + track * size * max(len(text) - 1, 0)

def _greedy(para, maxw, size, weight):
    out, cur = [], ''
    for w in para.split(' '):
        t = (cur + ' ' + w).strip()
        if tw(t, size, weight) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w
    out.append(cur)
    return out

def wrap(text, maxw, size=24, weight=400, balance=True):
    """Greedy wrap, then narrow the measure until the line count would change: no widows."""
    out = []
    for para in text.split('\n'):
        g = _greedy(para, maxw, size, weight)
        if balance and len(g) > 1:
            lo, hi = max(tw(w, size, weight) for w in para.split(' ')), maxw
            for _ in range(14):
                mid = (lo + hi) / 2
                if len(_greedy(para, mid, size, weight)) <= len(g): hi = mid
                else: lo = mid
            g = _greedy(para, hi, size, weight)
        out += g
    return out

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

# ---- tokens: EVERY value is read from the repo's tokens.css -----------------------------------------
# v(name) returns var(--equinet-name, <value read from tokens.css>) so a standalone SVG still renders and the fallback
# can never drift from the token. A name tokens.css does not define stops the build: never invent a colour or a size.
def _load_tokens():
    defs = dict(re.findall(r'(--equinet-[a-z0-9-]+)\s*:\s*([^;]+);', open(REPO + '/tokens.css').read()))
    def res(x, depth=0):
        x = re.sub(r'\s*/\*.*', '', x.strip(), flags=re.S).strip()
        m = re.fullmatch(r'var\((--[a-z0-9-]+)(?:\s*,\s*([^)]*))?\)', x)
        if m and depth < 10:
            return res(defs[m.group(1)], depth + 1) if m.group(1) in defs else (m.group(2) or '')
        return x
    return defs, {k: res(x) for k, x in defs.items()}
_DEFS, TOKENS = _load_tokens()

def tok(name):
    """The resolved value of --equinet-<name>, e.g. tok('color-orange') -> '#E06730'."""
    key = '--equinet-' + name
    if key not in TOKENS:
        raise SystemExit(f'--equinet-{name} is not defined in tokens.css. Do not invent a value: pick an existing token '
                         f'(there is no white token: use color-surface) or ask for tokens.css to be updated first.')
    return TOKENS[key]

def v(name, fb=None):
    """var(--equinet-<name>, <tokens.css value>).  If a fallback is passed it must equal tokens.css, or the build stops."""
    val = tok(name)
    if fb is not None and fb.strip().upper() != val.strip().upper():
        raise SystemExit(f'Fallback {fb} for --equinet-{name} disagrees with tokens.css ({val}).')
    return f'var(--equinet-{name}, {val})'

FF = f"'{FONT_NAME}', {v('font-body')}"
# role -> token (references/visual-language.md has the contrast of every pairing; palette_audit.py computes them)
C_HEAD, C_BODY, C_TEXT = v('color-heading'), v('color-body'), v('color-diagram-text')
C_LINE = v('color-diagram-line')            # node dot, port tab, dashed outlines: 4.78:1, carries the link
C_CONN = v('color-diagram-connector')       # connector line + arrowhead: DECORATIVE 2.0:1, never on its own
C_BORD = v('color-border')                  # card outline, chips, table rules: decorative
C_PALE, C_FAINT = v('color-diagram-tint--pale'), v('color-charade-50')
C_OR, C_ORD, C_ORP, C_ORL = v('color-orange'), v('color-orange--dark'), v('color-orange--pale'), v('color-orange--light')
C_NAVY, C_NIGHT = v('color-navy'), v('color-night-default')
C_SURF, C_SURFALT = v('color-surface'), v('color-surface--alt')   # "white" is --equinet-color-surface
C_BLACK = v('color-black')                                          # the shadow tokens' colour
C_ONNAVY = v('color-diagram-tint--pale')                            # description text on navy (9.0:1)

def _shadow(name):
    m = re.fullmatch(r'(-?[\d.]+)px\s+(-?[\d.]+)px\s+([\d.]+)px(?:\s+[\d.]+px)?\s+rgba\((\d+),\s*(\d+),\s*(\d+),\s*([\d.]+)\)', tok(name))
    if not m: raise SystemExit(f'Cannot parse the {name} shadow token: {tok(name)}')
    dx, dy, blur, r, g, b, a = m.groups()
    assert (int(r), int(g), int(b)) == (0, 0, 0), 'shadow colour is no longer the black token; revisit C_BLACK'
    return float(dx), float(dy), float(blur) / 2, float(a)       # sigma = blur / 2

def sp(name):
    """--equinet-space-<name> in px, read from tokens.css."""
    return int(float(tok('space-' + name).replace('px', '')))
def fs(name):
    """--equinet-fontsize-<name> in px, read from tokens.css."""
    return int(float(tok('fontsize-' + name).replace('px', '')))

# ---- the two scales -------------------------------------------------------------------------------
# Desktop (1200) is measured from assets/infographics: title 36/600, names 32/600, body 24/400, small 20/400.
# Each of those sizes IS a token, so the scale is read from tokens.css, never typed. Phone (360) keeps the 2026-11
# phone scale (body 16): 24 px text on a 360 canvas would leave about ten words a line.
DESKTOP_W, PHONE_W = 1200, 360
_md, _sm = _shadow('shadow-card--hover'), _shadow('shadow-card')
STYLE = {
 'desktop': dict(
    side=sp('md'), top=sp('md'), bottom=sp('3xl'),                    # 24 / 24 / 56 below the lowest shadow
    title=(fs('section-heading'), 600, 44), sub=(fs('h4'), 400, 30),   # 36 / 24
    name=(fs('h3'), 600, 40), name_sm=(fs('card-heading'), 600, 30),   # 32 / 24
    body=(fs('h4'), 400, 30), small=(fs('h5'), 400, 26), eyebrow=(fs('h5'), 600, 26),   # 24 / 20 / 20
    pad=sp('lg'), pad_sm=sp('md'), name_gap=sp('xs'),                  # 32 / 24 / 12
    gap=sp('md'), gap_strip=sp('xs'), container_pad=sp('2xl'),         # 24 / 12 / 48
    flow_gap=sp('2xl') + sp('lg'), title_gap=sp('2xl'),                # 80 (reference 72-88) / 48
    icon=36, icon_gap=sp('sm'), tile=80, badge=36, badge_stroke=2.5,
    stroke=1, dash='22 22', radius=7,
    tab=(30, 11), node_r=11, line_w=3.5, arrow=(15, 9), elbow=20, dot_dash='4 4',
    shadow={'md': _md, 'sm': _sm},
    min_text=fs('h6'), min_col=240,
    tok=dict(title='section-heading', sub='h4', name='h3', name_sm='card-heading', body='h4', small='h5', eyebrow='h5')),
 'phone': dict(
    side=sp('sm'), top=sp('sm'), bottom=sp('2xl'),
    title=(fs('h5'), 600, 26), sub=(fs('body'), 400, 22),
    name=(fs('h6'), 600, 22), name_sm=(fs('body'), 600, 22),
    body=(fs('body'), 400, 22), small=(fs('small'), 400, 20), eyebrow=(fs('small'), 700, 20),
    pad=sp('md') - sp('3xs'), pad_sm=sp('sm'), name_gap=sp('2xs'),    # 20 / 16 / 8
    gap=sp('md'), gap_strip=sp('xs'), container_pad=sp('sm'),
    flow_gap=sp('3xl'), title_gap=sp('lg'),
    icon=28, icon_gap=sp('xs'), tile=48, badge=24, badge_stroke=1.5,
    stroke=1, dash='12 12', radius=7,
    tab=(21, 8), node_r=8, line_w=2.5, arrow=(11, 6.5), elbow=14, dot_dash='3 3',
    shadow={'md': (_md[0] / 2, _md[1] / 2, _md[2] / 2, _md[3]), 'sm': _sm},
    min_text=fs('small'), min_col=150,
    tok=dict(title='h5', sub='body', name='h6', name_sm='body', body='body', small='small', eyebrow='small')),
}

for _k, _st in STYLE.items():
    for _r, _t in _st['tok'].items():
        assert _st[_r][0] == fs(_t), (_k, _r, _t)

# ---- icons: Lucide from the repo's vendored folder, never drawn from memory --------------------
def lucide(name, x, y, size=36, color=C_OR, stroke=2):
    """Lucide at its native 2-unit stroke (3 px at 36 px, as the reference set draws it)."""
    s = open(LUC + name + '.svg').read()
    inner = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
    inner = re.sub(r'\s+', ' ', inner).replace(' />', '/>').strip()
    # <line> inside an icon reads as a bare connector to the repo auditor (check-built-page.py): draw it as a path
    def _ln(m):
        a = dict(re.findall(r'(x1|y1|x2|y2)="([^"]+)"', m.group(0)))
        return f'<path d="M{a["x1"]} {a["y1"]}L{a["x2"]} {a["y2"]}"/>'
    inner = re.sub(r'<line\b[^>]*/>', _ln, inner)
    return (f'<!-- lucide/{name} --><g transform="translate({x:g} {y:g}) scale({size/24:.4g})" fill="none" '
            f'stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">{inner}</g>')

class Canvas:
    @classmethod
    def desktop(cls, slug, title, desc):
        """Every desktop infographic: viewBox width exactly 1200. Content width is 1152 (24 px sides)."""
        return cls(slug, DESKTOP_W, title, desc, 'desktop')
    @classmethod
    def phone(cls, slug, title, desc):
        return cls(slug, PHONE_W, title, desc, 'phone')
    @classmethod
    def a4(cls, slug, title, desc):
        """A4 landscape worksheet (1123 x 794), drawn at the desktop scale. Set g.H = 794 before render()."""
        return cls(slug, 1123, title, desc, 'desktop')
    @property
    def content_w(s): return s.W - 2 * s.side
    def __init__(s, slug, W, title, desc, scale):
        s.slug, s.W, s.H, s.title, s.desc, s.scale = slug, W, 0, title, desc, scale
        s.st = STYLE[scale]; s.side = s.st['side']
        s.parts, s.warn, s.hot, s.bottom, s.shadowed_bottom = [], [], [], 0, 0
    def add(s, x): s.parts.append(x)
    def text(s, x, y, t, cls, anchor=None, fill=None):
        a = f' text-anchor="{anchor}"' if anchor else ''
        f = f' style="fill:{fill}"' if fill else ''     # style, not an attribute: the class rule would win
        s.add(f'<text x="{x:g}" y="{y:.1f}" class="eqg-{cls}"{a}{f}>{esc(t)}</text>')
    def note(s, x, y, shadow=False):
        s.bottom = max(s.bottom, y)
        if shadow: s.shadowed_bottom = max(s.shadowed_bottom, y)
    # --- hotspots: wrap whatever is added between begin/end in an Equinet hotspot group
    def begin_hot(s, key, name, role, box, panel):
        s._hs = (len(s.parts), key, name, role, box, panel)
    def end_hot(s):
        i, key, name, role, (x, y, w, h), panel = s._hs
        n = len(s.hot) + 1
        tid, pid = f'{s.slug}-t{n}', f'{s.slug}-p{n}'
        inner = ''.join(s.parts[i:])
        attrs = f'class="eq-graphic__hotspot" role="{role}" id="{tid}" aria-controls="{pid}"'
        o = 6   # the hit rect sits UNDER the artwork (repo pattern), outset so the hover/selected ring shows outside
        s.parts[i:] = [f'<g {attrs}><title>{esc(name)}</title>'
                       f'<rect data-role="hit" x="{x-o:g}" y="{y-o:g}" width="{w+2*o:g}" height="{h+2*o:g}" rx="{s.st["radius"]+o}"/>{inner}</g>']
        s.hot.append({'tab': tid, 'panel': pid, 'name': name, 'text': panel, 'role': role})
    def render(s):
        sl, st = s.slug, s.st
        H = s.H or math.ceil(max(s.bottom + st['side'], s.shadowed_bottom + st['bottom']))
        defs = (f'<defs><linearGradient id="{sl}-g" x1="0" y1="0" x2="0" y2="1">'
                f'<stop offset="0" style="stop-color:{C_SURFALT}"/><stop offset="1" style="stop-color:{C_SURF}"/></linearGradient>'
                + ''.join(f'<filter id="{sl}-{k}" x="-25%" y="-40%" width="150%" height="260%" color-interpolation-filters="sRGB">'
                          f'<feDropShadow dx="{dx:g}" dy="{dy:g}" stdDeviation="{sd:g}" flood-color="{C_BLACK}" flood-opacity="{a:g}"/></filter>'
                          for k, (dx, dy, sd, a) in st['shadow'].items()) + '</defs>')
        sel = f'svg[data-asset="{sl}"]'
        def font(key, fill, extra=''):
            size, wt, _ = st[key]
            return f"font-family:{FF};font-size:{v('fontsize-' + st['tok'][key])};font-weight:{wt};fill:{fill}{extra}"
        sw, dash = st['stroke'], st['dash']
        css = f"""
{sel} .eqg-title{{{font('title', C_HEAD, ';letter-spacing:' + v('letterspacing-card-heading'))}}}
{sel} .eqg-subtitle{{{font('sub', C_BODY)}}}
{sel} .eqg-name{{{font('name', C_HEAD, ';letter-spacing:' + v('letterspacing-card-heading'))}}}
{sel} .eqg-name-sm{{{font('name_sm', C_HEAD)}}}
{sel} .eqg-body{{{font('body', C_TEXT)}}}
{sel} .eqg-small{{{font('small', C_TEXT)}}}
{sel} .eqg-foot{{{font('small', C_BODY)}}}
{sel} .eqg-eyebrow{{{font('eyebrow', C_HEAD, ';letter-spacing:0.14em')}}}
{sel} .eqg-num{{{font('body', C_ORD)}}}
{sel} .eqg-card{{fill:url(#{sl}-g);stroke:{C_BORD};stroke-width:{sw}}}
{sel} .eqg-panel{{fill:{C_FAINT};stroke:{C_BORD};stroke-width:{sw}}}
{sel} .eqg-container{{fill:{C_PALE};stroke:{C_LINE};stroke-width:{sw};stroke-dasharray:{dash}}}
{sel} .eqg-absent{{fill:{C_FAINT};stroke:{C_LINE};stroke-width:{sw};stroke-dasharray:{dash}}}
{sel} .eqg-focus{{fill:{C_ORP};stroke:{C_ORD};stroke-width:{sw};stroke-dasharray:{dash}}}
{sel} .eqg-point{{fill:{C_NAVY}}}
{sel} .eqg-chip{{fill:none;stroke:{C_BORD};stroke-width:{sw}}}
{sel} .eqg-tile{{fill:{C_NIGHT}}}
{sel} .eqg-node,{sel} .eqg-tab{{fill:{C_LINE}}}
{sel} .eqg-rule{{fill:{C_BORD}}}
"""
        role = 'tablist' if any(h['role'] == 'tab' for h in s.hot) else ('group' if s.hot else 'img')
        lab = f'aria-label="{esc(s.title)}"' if role == 'tablist' else f'aria-labelledby="{sl}-t {sl}-d"'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {H}" width="{s.W}" height="{H}" '
                f'role="{role}" {lab} data-asset="{sl}" data-group="infographic" fill="none">'
                f'<title id="{sl}-t">{esc(s.title)}</title><desc id="{sl}-d">{esc(s.desc)}</desc>'
                f'<style>{css}</style>{defs}' + ''.join(s.parts) + '</svg>\n')

# ---- geometry helpers ------------------------------------------------------------
def rpath(pts, r=20):
    """Polyline with rounded corners (the system's elbows are rounded, never mitred)."""
    d = f'M{pts[0][0]:g} {pts[0][1]:g}'
    for i in range(1, len(pts) - 1):
        p0, p1, p2 = pts[i-1], pts[i], pts[i+1]
        v1 = (p1[0]-p0[0], p1[1]-p0[1]); v2 = (p2[0]-p1[0], p2[1]-p1[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2); rr = min(r, l1/2, l2/2)
        a = (p1[0]-v1[0]/l1*rr, p1[1]-v1[1]/l1*rr); b = (p1[0]+v2[0]/l2*rr, p1[1]+v2[1]/l2*rr)
        d += f'L{a[0]:.2f} {a[1]:.2f}Q{p1[0]:g} {p1[1]:g} {b[0]:.2f} {b[1]:.2f}'
    return d + f'L{pts[-1][0]:g} {pts[-1][1]:g}'

def _dir(a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dy); return dx/l, dy/l

def tab(g, p, d):
    """Port tab: a flat bar lying ALONG the edge it sits on, centred on it (reference: 30 x 11 at 1200).
    d is the direction the connector leaves in."""
    L, T = g.st['tab']
    w, h = (T, L) if abs(d[0]) > abs(d[1]) else (L, T)
    g.add(f'<rect data-role="connector" class="eqg-tab" x="{p[0]-w/2:g}" y="{p[1]-h/2:g}" width="{w}" height="{h}"/>')

def node(g, p):
    g.add(f'<circle data-role="node" class="eqg-node" cx="{p[0]:g}" cy="{p[1]:g}" r="{g.st["node_r"]}"/>')

def flow(g, pts, src_tab=True):
    """Direct link, as the reference set draws it: port TAB on the source edge (pts[0]), line, FILLED arrowhead, node DOT
    on the target edge (pts[-1]). Line and arrowhead are --equinet-color-diagram-connector (decorative 2.0:1); the tab and
    the dot are --equinet-color-diagram-line and carry the 3:1 the link needs. src_tab=False for the 2nd+ branch of a
    fan-out, which shares the first branch's tab."""
    st = g.st; d = _dir(pts[-2], pts[-1]); last = pts[-1]
    AL, AW = st['arrow']; R = st['node_r']; T = st['tab'][1]
    run = sum(math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(pts, pts[1:]))
    visible = run - (T/2 if src_tab else 0) - R - 2 - AL
    if visible < st['line_w'] * 6:
        g.warn.append(f'{g.slug}: a connector leaves only {visible:.0f}px of visible line: leave at least flow_gap ({st["flow_gap"]}px) between the boxes')
    tip = (last[0]-d[0]*(R+2), last[1]-d[1]*(R+2))
    base = (tip[0]-d[0]*AL, tip[1]-d[1]*AL)
    n = (-d[1], d[0])
    b1, b2 = (base[0]+n[0]*AW, base[1]+n[1]*AW), (base[0]-n[0]*AW, base[1]-n[1]*AW)
    g.add(f'<path data-role="connector" d="{rpath(list(pts[:-1]) + [base], st["elbow"])}" fill="none" stroke="{C_CONN}" '
          f'stroke-width="{st["line_w"]}" stroke-linejoin="round"/>')
    g.add(f'<path data-role="connector" d="M{tip[0]:.2f} {tip[1]:.2f}L{b1[0]:.2f} {b1[1]:.2f}L{b2[0]:.2f} {b2[1]:.2f}Z" '
          f'fill="{C_CONN}" stroke="{C_CONN}" stroke-width="2" stroke-linejoin="round"/>')
    node(g, last)
    if src_tab: tab(g, pts[0], _dir(pts[0], pts[1]))

def dotted(g, pts, src_tab=True):
    """Indirect link ("relates to", a partial line of sight): port tab on the source, dotted line, no arrowhead, no dot."""
    st = g.st
    g.add(f'<path data-role="connector" d="{rpath(pts, st["elbow"])}" fill="none" stroke="{C_CONN}" '
          f'stroke-width="{st["line_w"]*0.86:g}" stroke-dasharray="{st["dot_dash"]}"/>')
    if src_tab: tab(g, pts[0], _dir(pts[0], pts[1]))

# ---- boxes -------------------------------------------------------------------------
KINDS = ('card', 'panel', 'container', 'absent', 'focus', 'point')

def _fills(g, kind):
    """(name fill, body fill, icon colour) inside a box of this kind, chosen so every pairing passes WCAG 2.1 AA.
    Orange text on orange--pale is 3.72:1, so it is used only where all text is large (>= 24 px): desktop."""
    big = g.scale == 'desktop'
    if kind == 'point':  return C_SURF, C_ONNAVY, C_ORL             # 10.5 / 9.0 / 4.15 on navy
    if kind == 'focus':  return (C_ORD, C_ORD, C_ORD) if big else (C_HEAD, C_TEXT, C_ORD)
    if kind in ('container', 'absent'): return C_HEAD, C_TEXT, C_TEXT  # a container's icon is grey in the reference set (5.86:1)
    return C_HEAD, C_TEXT, C_OR                                     # card / panel: orange 3.14 on surface--alt

def measure(g, w, name, subs=(), icon=None, pad_x=None, size='lg', stack_icon=True, reserve=0, reserve_name=0, badge=False,
            icon_size=None, plain=False, tiled=False):
    st = g.st; pad = st['pad'] if size == 'lg' else st['pad_sm']; pad_x = pad if pad_x is None else pad_x
    nk = 'name' if size == 'lg' else 'name_sm'; bk = 'body' if size == 'lg' else 'small'
    nsz, nwt, nlh = st[nk]; bsz, _, blh = st[bk]
    if plain: nsz, nwt, nlh = st[bk]
    isz = icon_size or ((56 if g.scale == 'desktop' else 40) if tiled else st['icon'])
    lead = (st['badge'] + st['icon_gap'] * 1.5) if badge else ((isz + st['icon_gap']) if (icon and not stack_icon) else 0)
    availw = w - 2 * pad_x
    nl = wrap(name, availw - lead, nsz, nwt) if name else []
    sl = [l for s in subs for l in wrap(s, availw - (lead if badge else 0), bsz)]
    row1 = max(isz if (icon and not stack_icon) else 0, st['badge'] if badge else 0, nlh * max(len(nl), reserve_name)) if name else 0
    icon_h = (isz + st['icon_gap'] * 1.5) if (icon and stack_icon) else 0
    content = icon_h + row1 + (st['name_gap'] if (name and (sl or reserve)) else 0) + blh * max(len(sl), reserve)
    return dict(nl=nl, sl=sl, row1=row1, icon_h=icon_h, content=content, lead=lead, h=content + 2 * pad,
                avail=availw - lead, pad_x=pad_x, pad=pad, nlh=nlh, blh=blh, isz=isz)

def box(g, x, y, w, h, name=None, subs=(), icon=None, kind='card', shadow=None, pad_x=None, size='lg',
        stack_icon=True, reserve=0, reserve_name=0, badge=None, badge_tone='orange', role=None, align='left', more=False,
        valign=None, icon_size=None, plain=False, tiled=False):
    """kind: card | panel | container | absent | focus | point.   shadow: 'md' | 'sm' | None.  h=None sizes to content.
    size='lg' (names 32 / body 24 on desktop) or 'sm' (24 / 20: strips, table cells).  badge=n draws the square number
    before the name.  Text is top-aligned (so names line up across a row) unless valign='middle'; align='center'
    centres it both ways.  plain=True sets the name at body size and weight (the test graphic's step text).
    icon_size: 48 suits a centred hero icon.  more=True draws the reference set's '•••' mark (only on a hotspot, where it means something).
    Returns the height used."""
    assert kind in KINDS, f'kind must be one of {KINDS}'
    st = g.st
    if icon_size is None and align == 'center' and stack_icon and icon: icon_size = 48 if g.scale == 'desktop' else None
    m = measure(g, w, name, subs, icon, pad_x, size, stack_icon, reserve, reserve_name, badge is not None, icon_size, plain, tiled)
    if h is None: h = m['h']
    txt = (name or '') + ' '.join(subs)
    if kind != 'container' and len(txt) > 24 and m['avail'] < st['min_col']:
        g.warn.append(f'{g.slug}: "{txt[:30]}…" has a {m["avail"]:.0f}px text column (<{st["min_col"]}): it will wrap into slivers; widen the box or re-layout')
    if m['h'] > h + 0.5: g.warn.append(f'{g.slug}: "{name or subs}" needs h>={m["h"]:.0f}, has {h:.0f}')
    nf, bf, ic = _fills(g, kind)
    role = role or ('accent' if kind == 'point' else 'card')
    flt = f' filter="url(#{g.slug}-{shadow})"' if shadow else ''
    out = [f'<g data-role="{role}"><rect class="eqg-{kind}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{st["radius"]}"{flt}/>']
    left = x + m['pad_x']; cx = x + w / 2
    valign = valign or ('middle' if align == 'center' else 'top')
    top = y + ((h - m['content']) / 2 if valign == 'middle' else m['pad'])
    isz = m['isz']
    anchor = ' text-anchor="middle"' if align == 'center' else ''
    tx = (lambda lx: cx) if align == 'center' else (lambda lx: lx)
    if icon:
        draw = (lambda ix, iy, s: _tile_svg(icon, ix, iy, s)) if tiled else (lambda ix, iy, s: lucide(icon, ix, iy, s, ic))
        if m['icon_h']:
            out.append(draw((cx - isz / 2) if align == 'center' else left, top, isz))
        else:
            out.append(draw(left, top + (m['row1'] - isz) / 2, isz))
    ty = top + m['icon_h']
    if badge is not None:
        out.append(_badge_svg(g, left, ty + (m['row1'] - st['badge']) / 2, badge, badge_tone))
    if name:
        base = ty + (m['row1'] - m['nlh'] * len(m['nl'])) / 2
        cls = ('body' if size == 'lg' else 'small') if plain else ('name' if size == 'lg' else 'name-sm')
        if plain and kind not in ('focus', 'point'): nf = C_TEXT
        for i, ln in enumerate(m['nl']):
            out.append(f'<text x="{tx(left + m["lead"]):g}" y="{base + m["nlh"]*0.76 + m["nlh"]*i:.1f}" class="eqg-{cls}" style="fill:{nf}"{anchor}>{esc(ln)}</text>')
        ty += m['row1'] + (st['name_gap'] if (m['sl'] or reserve) else 0)
    bx = left + (m['lead'] if badge is not None else 0)
    cls = 'body' if size == 'lg' else 'small'
    for i, ln in enumerate(m['sl']):
        out.append(f'<text x="{tx(bx):g}" y="{ty + m["blh"]*0.76 + m["blh"]*i:.1f}" class="eqg-{cls}" style="fill:{bf}"{anchor}>{esc(ln)}</text>')
    if more:
        r = 2.6 if g.scale == 'desktop' else 2; mx = x + w - m['pad_x'] - 6 * r; my = y + m['pad_x'] + 6
        out.append(''.join(f'<circle cx="{mx + i*3*r:g}" cy="{my:g}" r="{r}" fill="{C_TEXT if kind != "point" else C_ONNAVY}"/>' for i in range(3)))
    out.append('</g>'); g.add(''.join(out)); g.note(x, y + h, shadow is not None)
    return h

def _badge_svg(g, x, y, n, tone='orange'):
    """Square outlined number (reference: 32 px, 2 px amber-600 stroke, numeral 24/400). tone='slate' for the
    reference side of a comparison (diagram-text)."""
    st = g.st; s = st['badge']; c = C_ORD if tone == 'orange' else C_TEXT; sz = st['body'][0]
    # amber-600 is 4.01:1 on a card: fine for the 24 px desktop numeral (large text), not for the 16 px phone one
    nc = c if (g.scale == 'desktop' or tone != 'orange') else C_HEAD
    return (f'<g data-role="node"><rect x="{x+1:g}" y="{y+1:g}" width="{s-2}" height="{s-2}" rx="2" fill="none" stroke="{c}" stroke-width="{st["badge_stroke"]}"/>'
            f'<text x="{x+s/2:g}" y="{y+s/2+sz*0.36:.1f}" text-anchor="middle" class="eqg-num" style="fill:{nc}">{n}</text></g>')

def badge(g, x, y, n, tone='orange'):
    g.add(_badge_svg(g, x, y, n, tone))

def _tile_svg(icon, x, y, s):
    isz = s * 0.5
    return (f'<rect class="eqg-tile" x="{x:g}" y="{y:g}" width="{s}" height="{s}" rx="{s*0.11:.1f}"/>'
            + lucide(icon, x + (s - isz) / 2, y + (s - isz) / 2, isz, C_SURF))

def tile(g, x, y, icon, size=None):
    """Dark icon tile (night-default, radius 9 at 80 px) with a surface-coloured Lucide icon. Returns its size.
    In a box, pass tiled=True instead (option cards in the picture-first graphic)."""
    s = size or g.st['tile']
    g.add(f'<g data-role="card">{_tile_svg(icon, x, y, s)}</g>')
    return s

def chip_w(g, label):
    sz = g.st['small'][0]; return round(tw(label, sz) + 2 * round(sz * 0.8))

def chip(g, x, y, label):
    """Outlined chip (reference: 41 tall, radius 7.5, 1 px border, 20 px text). Returns its width."""
    st = g.st; sz = st['small'][0]; h = round(sz * 2.05); px = round(sz * 0.8); w = chip_w(g, label)
    g.add(f'<g data-role="card"><rect class="eqg-chip" x="{x:g}" y="{y:g}" width="{w}" height="{h}" rx="{st["radius"]+0.5}"/>'
          f'<text x="{x+px:g}" y="{y+h/2+sz*0.36:.1f}" class="eqg-small">{esc(label)}</text></g>')
    return w

def header(g, x, y, label, icon, pad=None):
    """Container header: dark icon tile + EYEBROW label (uppercase, 0.14em), `pad` in from the corner.
    Returns the header height; content starts at y + that height."""
    st = g.st; pad = st['container_pad'] if pad is None else pad; s = st['tile']
    tile(g, x + pad, y + pad, icon)
    esz = st['eyebrow'][0]
    g.add(f'<g data-role="card"><text x="{x+pad+s+st["pad_sm"]:g}" y="{y+pad+s/2+esz*0.36:.1f}" class="eqg-eyebrow">{esc(label.upper())}</text></g>')
    return pad + s + st['pad_sm']

def header_height(g, pad=None):
    st = g.st; pad = st['container_pad'] if pad is None else pad
    return pad + st['tile'] + st['pad_sm']

def eyebrow(g, x, y, text, anchor=None, fill=None):
    g.text(x, y, text.upper(), 'eyebrow', anchor, fill)

def title_lines(g, text, width=None, subtitle=None):
    """Graphic title (36/600 desktop) and optional subtitle (24/400). Returns where content starts."""
    st = g.st; width = width or g.content_w
    sz, wt, lh = st['title']
    lines = wrap(text, width, sz, wt, balance=False)
    y = st['top'] + sz * 0.67
    for i, l in enumerate(lines): g.text(g.side, y + lh * i, l, 'title')
    y += lh * (len(lines) - 1)
    if subtitle:
        ssz, _, slh = st['sub']; sl = wrap(subtitle, width, ssz)
        y += slh + st['name_gap']
        for i, l in enumerate(sl): g.text(g.side, y + slh * i, l, 'subtitle')
        y += slh * (len(sl) - 1)
    g.note(0, y)
    return y + st['title_gap']

def footer(g, y, text, width=None, anchor=None):
    """Footnote / source line (20/400 desktop, color-body). Returns its height."""
    st = g.st; width = width or g.content_w; sz, _, lh = st['small']
    lines = wrap(text, width, sz)
    x = g.side if anchor is None else g.W / 2
    for i, l in enumerate(lines): g.text(x, y + sz * 0.8 + lh * i, l, 'foot', anchor)
    g.note(0, y + lh * len(lines))
    return lh * len(lines)
