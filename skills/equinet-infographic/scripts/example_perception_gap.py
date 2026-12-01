"""Worked example: five of the perception-gap graphics, rebuilt with eqg in the 2026-12 style, desktop (1200) and
phone (360). Each one is the generated twin of a reference file in the repo's assets/infographics/, so compare them
side by side after a change:  G1 commercial-system · G3 good-opportunity · G4 difference-in-view · G5 test ·
G7 picture-first.  Every recipe in SKILL.md that has a builder appears here.
"""
from eqg import *

T = {
 'G1': ('Four people, four partial views of one commercial system',
        'The CEO, Commercial Director, sales, and marketing each look at the same commercial system from a different position, through revenue and forecast, key accounts and pricing, live opportunities, and enquiries.'),
 'G3': ('One question, three definitions of a good opportunity',
        'Asked what a good opportunity looks like, marketing points to fit with a target sector, sales to size, timing, and the buyer’s authority, and the Commercial Director to likely profitability and strategic value. The same pipeline total is read three ways.'),
 'G4': ('How a difference in view turns into a cost',
        'Each leader holds a different picture of the problem, so each argues for a different fix. The decision follows the most senior or most persuasive view, and activity is aimed at a problem the team never agreed on. Initiatives stall, and buyers see the inconsistency.'),
 'G5': ('The same test, applied to the front office',
        'In quality, several appraisers measure the same part independently, compare the results, and find whether the variation sits in the measurement. In the front office, leaders answer the same questions about the same commercial system independently, compare the answers, and treat the divergence as the finding.'),
 'G7': ('Agree on the picture first, then choose the fix',
        'Each leader’s view is captured separately and brought together into one shared picture of the problem. From there, the business chooses where to start: positioning, the systems that carry it, the data that connects teams, or how the business reaches its market.'),
}
SLUG = {'G1': 'four-views-one-commercial-system', 'G3': 'three-definitions-good-opportunity', 'G4': 'difference-in-view-to-cost',
        'G5': 'gauge-rr-front-office', 'G7': 'shared-picture-then-starting-point'}
PANEL = {   # lifted from the article; flag for confirmation in the hand-off
 'G1hub': 'Each person is describing the same commercial system. Each is drawing on real data and real experience, and each view holds together on its own terms. Each is also partial, because everyone sees the system from where they sit.',
 'G4s1': 'People form their picture from the data they work with every day. When the data is divided, the pictures divide with it.',
 'G4s2': 'Suppose marketing believes the problem is lead volume, sales believes it is lead quality, and the CEO believes it is sales capacity. Each will argue for a different fix.',
 'G4s3': 'The decision usually goes to the most senior view, or the most persuasive one, and neither guarantees it addresses the real constraint.',
 'G4s4': 'What tends to follow is more activity aimed at a problem the team never agreed on.',
 'G4o1': 'A new CRM process, a positioning project, or a website rebuild needs every function to agree on what it is for. When each function holds a different picture of the problem, each judges the solution against a different standard.',
 'G4o2': 'Differences in view rarely stay inside the business. They surface in how the business describes itself across its website, its sales conversations, its technical documentation, and its RFQ responses.',
}
def mk(k, mobile=False):
    return Canvas.phone(SLUG[k] + '-mobile', *T[k]) if mobile else Canvas.desktop(SLUG[k], *T[k])

# ---------------------------------------------------------------- G4: chain, then a fan-out to two outcomes
STEPS4 = [('Each leader holds a different picture', 'shaped by their own data, KPIs, and language'),
          ('Each picture points to a different fix', 'lead volume, lead quality, or sales capacity'),
          ('The decision follows the most senior view', 'or the most persuasive one'),
          ('Activity is aimed at an unagreed problem', 'and may miss the real constraint')]
OUT4 = [('Initiatives stall', 'each function judges the fix differently'),
        ('Buyers see the inconsistency', 'the story changes between touchpoints')]

def g4(mobile=False):
    g = mk('G4', mobile); st = g.st; y = title_lines(g, T['G4'][0])
    W = g.content_w if mobile else 960; x = (g.W - W) / 2
    for i, (n, d) in enumerate(STEPS4):
        kind = 'focus' if i == 0 else 'card'
        h = measure(g, W, n, [d], badge=True)['h']
        g.begin_hot(f's{i}', n, 'tab', (x, y, W, h), PANEL[f'G4s{i+1}'])
        box(g, x, y, W, h, n, [d], kind=kind, badge=i + 1, shadow=None if kind == 'focus' else 'md', more=True)
        g.end_hot()
        if i < 3:
            flow(g, [(x + W/2, y + h), (x + W/2, y + h + st['flow_gap'])])
        last = (y, h); y += h + st['flow_gap']
    ly, lh = last
    if not mobile:   # two outcomes side by side, one tab each
        ow = (W - st['gap'] * 2) / 2
        hs = [measure(g, ow, n, [d], icon='triangle-alert')['h'] for n, d in OUT4]; oh = max(hs)
        for j, (n, d) in enumerate(OUT4):
            ox = x + j * (ow + st['gap'] * 2)
            flow(g, [(ox + ow/2, ly + lh), (ox + ow/2, y)])
            g.begin_hot(f'o{j}', n, 'tab', (ox, y, ow, oh), PANEL[f'G4o{j+1}'])
            box(g, ox, y, ow, oh, n, [d], icon='triangle-alert', kind='point', shadow='md'); g.end_hot()
    else:            # phone: a left rail feeds both outcomes
        rail = x + 20; ox = x + 44; ow = x + W - ox
        for j, (n, d) in enumerate(OUT4):
            oh = measure(g, ow, n, [d], icon='triangle-alert')['h']
            flow(g, [(rail, ly + lh), (rail, y + oh/2), (ox, y + oh/2)], src_tab=(j == 0))
            g.begin_hot(f'o{j}', n, 'tab', (ox, y, ow, oh), PANEL[f'G4o{j+1}'])
            box(g, ox, y, ow, oh, n, [d], icon='triangle-alert', kind='point', shadow='md'); g.end_hot()
            y += oh + st['gap']
    return g

# ---------------------------------------------------------------- G1: hub with dotted spokes
ROLES1 = [('CEO', 'Sees revenue, forecast, and board conversations', 'user'),
          ('Commercial Director', 'Sees key accounts and pricing', 'briefcase'),
          ('Sales', 'Sees live opportunities and objectives', 'handshake'),
          ('Marketing', 'Sees enquiries, engagement, and requests for sales', 'users')]

def g1(mobile=False):
    g = mk('G1', mobile); st = g.st; y0 = title_lines(g, T['G1'][0])
    if not mobile:
        cw = 464; hw, gap_v = 514, 84
        ch = max(measure(g, cw, n, [d], icon=i, stack_icon=False)['h'] for n, d, i in ROLES1)
        hh = measure(g, hw, 'The Commercial System', ['Seen from four seats'], icon='server')['h'] + st['tile'] - st['icon']
        xs = [g.side, g.W - g.side - cw]; hx = (g.W - hw) / 2
        ys = [y0, y0 + ch + gap_v + hh + gap_v]; hy = y0 + ch + gap_v
        for k, (n, d, ic) in enumerate(ROLES1):
            cx, cy = xs[k % 2], ys[k // 2]
            box(g, cx, cy, cw, ch, n, [d], icon=ic, stack_icon=False, shadow='md')
            top = k < 2; ex = cx + (cw * 0.5 if k % 2 == 0 else cw * 0.5)      # tab at the card's inner half
            ex = cx + cw * (0.5 if k % 2 == 0 else 0.5)
            tx = hx + (hw * 0.19 if k % 2 == 0 else hw * 0.81)
            sy = cy + ch if top else cy; ty = hy if top else hy + hh; mid = (sy + ty) / 2
            dotted(g, [(ex, sy), (ex, mid), (tx, mid), (tx, ty)])
        g.begin_hot('hub', 'The Commercial System', 'button', (hx, hy, hw, hh), PANEL['G1hub'])
        g.add(f'<g data-role="accent"><rect class="eqg-point" x="{hx:g}" y="{hy:g}" width="{hw}" height="{hh}" rx="{st["radius"]}" filter="url(#{g.slug}-md)"/></g>')
        ty = hy + st['pad']
        g.add(f'<g data-role="accent"><rect x="{hx + hw/2 - st["tile"]/2:g}" y="{ty:g}" width="{st["tile"]}" height="{st["tile"]}" rx="9" fill="{C_ORL}"/>'
              + lucide('server', hx + hw/2 - st['tile']/4, ty + st['tile']/4, st['tile']/2, C_SURF) + '</g>')
        ny = ty + st['tile'] + st['pad_sm']
        g.text(hx + hw/2, ny + 30, 'The Commercial System', 'name', 'middle', C_SURF)
        g.text(hx + hw/2, ny + 30 + st['name_gap'] + 30, 'Seen from four seats', 'body', 'middle', C_ONNAVY)
        g.end_hot(); g.note(0, hy + hh, True)
        footer(g, ys[1] + ch + st['gap'], 'Each view is accurate. None of them shows the whole system.')
    else:
        x = g.side; W = g.content_w; y = y0
        hh = measure(g, W, 'The Commercial System', ['Seen from four seats'], icon='server')['h']
        g.begin_hot('hub', 'The Commercial System', 'button', (x, y, W, hh), PANEL['G1hub'])
        box(g, x, y, W, hh, 'The Commercial System', ['Seen from four seats'], icon='server', kind='point', align='center', shadow='md')
        g.end_hot(); y += hh + st['flow_gap'] * 0.6
        hub_bottom = y - st['flow_gap'] * 0.6; rail = x + 20; cx0 = x + 44; cw = W - 44
        for k, (n, d, ic) in enumerate(ROLES1):
            ch = measure(g, cw, n, [d], icon=ic, stack_icon=False)['h']
            box(g, cx0, y, cw, ch, n, [d], icon=ic, stack_icon=False, shadow='md')
            dotted(g, [(cx0, y + ch/2), (rail, y + ch/2), (rail, hub_bottom)], src_tab=True)
            y += ch + st['gap']
        footer(g, y, 'Each view is accurate. None of them shows the whole system.')
    return g

# ---------------------------------------------------------------- G3: fan-out from one question, fan-in to one total
DEF3 = [('Marketing', 'Fit with a target sector', 'users'), ('Sales', 'Size, timing, and the buyer’s authority', 'handshake'),
        ('Commercial Director', 'Likely profitability and strategic value', 'briefcase')]

def g3(mobile=False):
    g = mk('G3', mobile); st = g.st; y = title_lines(g, T['G3'][0])
    q = 'What does a good opportunity look like?'
    if not mobile:
        qw = 620; qx = (g.W - qw) / 2; qh = measure(g, qw, q, icon='circle-help', icon_size=48)['h']
        box(g, qx, y, qw, qh, q, icon='circle-help', kind='focus', align='center', role='accent')
        cw = (g.content_w - 2 * st['gap'] * 2) / 3; ch = max(measure(g, cw, n, [d], icon=i)['h'] for n, d, i in DEF3)
        cy = y + qh + st['flow_gap'] * 1.4; bus = y + qh + st['flow_gap'] * 0.7
        cxs = [g.side + k * (cw + 2 * st['gap']) for k in range(3)]
        for k, (n, d, ic) in enumerate(DEF3):
            box(g, cxs[k], cy, cw, ch, n, [d], icon=ic, shadow='md')
            mx = cxs[k] + cw / 2
            flow(g, [(g.W/2, y + qh), (g.W/2, bus), (mx, bus), (mx, cy)] if k != 1 else [(g.W/2, y + qh), (g.W/2, cy)], src_tab=(k == 0))
        py = cy + ch + st['flow_gap']
        ph = measure(g, g.content_w, 'One pipeline total, read three ways', icon='chart-line', icon_size=48)['h']
        box(g, g.side, py, g.content_w, ph, 'One pipeline total, read three ways', icon='chart-line', kind='container', align='center')
        for k in range(3):
            mx = cxs[k] + cw / 2; flow(g, [(mx, cy + ch), (mx, py)])
    else:
        x = g.side; W = g.content_w
        qh = measure(g, W, q, icon='circle-help')['h']
        box(g, x, y, W, qh, q, icon='circle-help', kind='focus', role='accent'); top = y + qh; y = top + st['gap']
        rail = x + 20; cx0 = x + 44; cw = W - 44
        for k, (n, d, ic) in enumerate(DEF3):
            ch = measure(g, cw, n, [d], icon=ic, stack_icon=False)['h']
            box(g, cx0, y, cw, ch, n, [d], icon=ic, stack_icon=False, shadow='md')
            flow(g, [(rail, top), (rail, y + ch/2), (cx0, y + ch/2)], src_tab=(k == 0))
            y += ch + st['gap']
        ph = measure(g, W, 'One pipeline total, read three ways', icon='chart-line')['h']
        y += st['flow_gap'] - st['gap']
        flow(g, [(x + W/2, y - st['flow_gap']), (x + W/2, y)])
        box(g, x, y, W, ph, 'One pipeline total, read three ways', icon='chart-line', kind='container', align='center')
    return g

# ---------------------------------------------------------------- G5: the same method in two settings
SIDE5 = [('Production', 'factory', 'panel', ['The same part', 'Several appraisers measure it independently', 'Compare the results', 'Variation sits in the measurement']),
         ('Front office', 'building-2', 'container', ['The same commercial system', 'Leaders answer the same questions independently', 'Compare the answers', 'The divergence is the finding'])]

def g5(mobile=False):
    g = mk('G5', mobile); st = g.st; y0 = title_lines(g, T['G5'][0]); P = st['container_pad']
    def column(x, y, W, label, icon, kind, steps, last_focus):
        iw = W - 2 * P; hs = [measure(g, iw, s, badge=True, plain=True)['h'] for s in steps]; h = max(hs)
        total = header_height(g) + 4 * h + 3 * st['flow_gap'] + P
        box(g, x, y, W, total, kind=kind)
        yy = y + header(g, x, y, label, icon)
        for i, s in enumerate(steps):
            k = 'focus' if (last_focus and i == 3) else 'card'
            box(g, x + P, yy, iw, h, s, plain=True, valign='middle', badge=i + 1, badge_tone='orange' if last_focus else 'slate',
                kind=k, shadow=None if k == 'focus' else 'sm', role='accent' if k == 'focus' else None)
            if i < 3: flow(g, [(x + W/2, yy + h), (x + W/2, yy + h + st['flow_gap'])])
            yy += h + st['flow_gap']
        return total
    if not mobile:
        W = (g.content_w - 2 * st['gap']) / 2
        for k, (label, icon, kind, steps) in enumerate(SIDE5):
            column(g.side + k * (W + 2 * st['gap']), y0, W, label, icon, kind, steps, k == 1)
    else:
        y = y0
        for k, (label, icon, kind, steps) in enumerate(SIDE5):
            y += column(g.side, y, g.content_w, label, icon, kind, steps, k == 1) + st['gap']
    return g

# ---------------------------------------------------------------- G7: agree first, then a fan-out to choices
OPT7 = [('Positioning', 'target'), ('The systems that carry it', 'server'), ('The data that connects teams', 'unplug'),
        ('How the business reaches its market', 'chart-line')]

def g7(mobile=False):
    g = mk('G7', mobile); st = g.st; y0 = title_lines(g, T['G7'][0])
    if not mobile:
        ow = 300; ox = g.W - g.side - ow
        oh = max(measure(g, ow, n, [], ic, size='sm', tiled=True)['h'] for n, ic in OPT7)
        badge(g, ox, y0 - 8, 2, 'slate'); g.text(ox + st['badge'] + 12, y0 + 18, 'Then choose where to start', 'small')
        oy0 = y0 + st['badge'] + st['gap']; mids = []
        for k, (n, ic) in enumerate(OPT7):
            oy = oy0 + k * (oh + st['gap'])
            box(g, ox, oy, ow, oh, n, icon=ic, size='sm', tiled=True, kind='absent')
            mids.append(oy + oh / 2)
        cy = (mids[0] + mids[-1]) / 2
        aw = bw = 330; ax = g.side; bx = ax + aw + st['flow_gap']
        h = max(measure(g, aw, 'Each leader’s view', ['captured separately'], icon='user-plus')['h'],
                measure(g, bw, 'One shared picture', ['of the problem'], icon='group')['h'])
        box(g, ax, cy - h/2, aw, h, 'Each leader’s view', ['captured separately'], icon='user-plus', shadow='md')
        box(g, bx, cy - h/2, bw, h, 'One shared picture', ['of the problem'], icon='group', kind='focus', role='accent')
        flow(g, [(ax + aw, cy), (bx, cy)])
        jx = (bx + bw + ox) / 2
        for k, m in enumerate(mids):
            flow(g, [(bx + bw, cy), (jx, cy), (jx, m), (ox, m)], src_tab=(k == 0))
        fy = cy + h/2 + st['gap']
        badge(g, ax, fy, 1, 'slate'); g.text(ax + st['badge'] + 12, fy + 26, 'The right starting point depends on the business', 'small')
        g.note(0, fy + st['badge'])
    else:
        x = g.side; W = g.content_w; y = y0
        ah = measure(g, W, 'Each leader’s view', ['captured separately'], icon='user-plus', stack_icon=False)['h']
        box(g, x, y, W, ah, 'Each leader’s view', ['captured separately'], icon='user-plus', stack_icon=False, shadow='md')
        y += ah; flow(g, [(x + W/2, y), (x + W/2, y + st['flow_gap'])]); y += st['flow_gap']
        bh = measure(g, W, 'One shared picture', ['of the problem'], icon='group', stack_icon=False)['h']
        box(g, x, y, W, bh, 'One shared picture', ['of the problem'], icon='group', stack_icon=False, kind='focus', role='accent')
        top = y + bh; y = top + st['gap']
        badge(g, x + 44, y, 2, 'slate'); g.text(x + 44 + st['badge'] + 10, y + 17, 'Then choose where to start', 'small'); y += st['badge'] + st['gap_strip']
        rail = x + 20; cx0 = x + 44; cw = W - 44
        for k, (n, ic) in enumerate(OPT7):
            oh = measure(g, cw, n, [], ic, size='sm', tiled=True, stack_icon=False)['h']
            box(g, cx0, y, cw, oh, n, icon=ic, size='sm', tiled=True, stack_icon=False, kind='absent', valign='middle')
            flow(g, [(rail, top), (rail, y + oh/2), (cx0, y + oh/2)], src_tab=(k == 0))
            y += oh + st['gap']
        badge(g, x, y, 1, 'slate'); g.text(x + st['badge'] + 10, y + 17, 'The right starting point depends on the business', 'small')
        g.note(0, y + st['badge'])
    return g

GRAPHICS = {'G1': g1, 'G3': g3, 'G4': g4, 'G5': g5, 'G7': g7}
