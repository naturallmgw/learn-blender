"""Tiny SVG helper for lesson figures. Run a figure script: python3 tools/figs/f2.py
Colours come from the page's CSS variables, so figures follow the light and dark themes:
  ink=currentColor, mute, dim, line, the scene colours a to l, gizmo colours x y z, ok, bad, acc.
Figures are saved to src/figs/<name>.svg and shown with <Fig name="..." caption="..." />."""
import html, pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / 'src/figs'
COL = {'ink': 'currentColor', 'mute': 'var(--mute)', 'dim': 'var(--dim)', 'line': 'var(--line2)',
       'a': 'var(--a)', 'b': 'var(--b)', 'c': 'var(--c)', 'd': 'var(--d)', 'e': 'var(--e)', 'f': 'var(--f)', 'g': 'var(--g)', 'h': 'var(--h)', 'i': 'var(--i)', 'j': 'var(--j)', 'k': 'var(--k)', 'l': 'var(--l)',
       'x': 'var(--x)', 'y': 'var(--y)', 'z': 'var(--z)', 'acc': 'var(--acc)', 'ok': 'var(--ok)', 'bad': 'var(--bad)', 'warn': 'var(--warn)',
       'panel': 'var(--panel2)', 'none': 'none', 'bg': 'var(--bg)'}
def c(x): return COL.get(x, x)
def e(t): return html.escape(str(t), quote=True)

import math
def proj(v, ox, oy, scale=60, yaw=0.6, pitch=0.5, persp=0):
    """Project a Blender point (Z up) to the page: spin about Z by yaw, tilt by pitch. Returns (x, y, depth)."""
    x, y, z = v
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    X = x * cy - y * sy; Y = x * sy + y * cy
    Y2 = Y * cp - z * sp; Z2 = Y * sp + z * cp
    d = 1 / (1 + Y2 * persp) if persp else 1
    return (ox + X * scale * d, oy - Z2 * scale * d, Y2)

CUBE_V = [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]
CUBE_F = [[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]

class Fig:
    def __init__(s, w, h): s.w, s.h, s.el = w, h, []
    def add(s, x): s.el.append(x); return s
    def rect(s, x, y, w, h, fill='none', stroke='line', r=8, sw=1.5, op=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c(fill)}" fill-opacity="{op}" stroke="{c(stroke)}" stroke-width="{sw}"{d}/>')
    def text(s, x, y, t, size=13, fill='ink', anchor='start', weight=400, mono=True, italic=False):
        fam = '' if mono else ' font-family="DM Sans,system-ui,sans-serif"'
        it = ' font-style="italic"' if italic else ''
        return s.add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c(fill)}" text-anchor="{anchor}" font-weight="{weight}"{fam}{it} xml:space="preserve">{e(t)}</text>')
    def lines(s, x, y, rows, size=13, gap=None, **k):
        gap = gap or size * 1.45
        for i, t in enumerate(rows): s.text(x, y + i * gap, t, size=size, **k)
        return s
    def line(s, x1, y1, x2, y2, stroke='line', sw=1.5, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        m = ' marker-end="url(#ah)"' if arrow else ''
        return s.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c(stroke)}" stroke-width="{sw}"{d}{m}/>')
    def path(s, d, stroke='line', sw=1.5, fill='none', arrow=False, dash=None, op=1):
        m = ' marker-end="url(#ah)"' if arrow else ''
        dd = f' stroke-dasharray="{dash}"' if dash else ''
        return s.add(f'<path d="{d}" fill="{c(fill)}" fill-opacity="{op}" stroke="{c(stroke)}" stroke-width="{sw}"{m}{dd}/>')
    def circle(s, x, y, r, fill='none', stroke='line', sw=1.5, op=1):
        return s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c(fill)}" fill-opacity="{op}" stroke="{c(stroke)}" stroke-width="{sw}"/>')
    def box(s, x, y, w, h, label, col='c', size=13, sub=None, fill_op=.12, weight=700):
        s.rect(x, y, w, h, fill=col, stroke=col, op=fill_op)
        ty = y + h / 2 + size * .35 - (size * .7 if sub else 0)
        s.text(x + w / 2, ty, label, size=size, anchor='middle', weight=weight)
        if sub: s.text(x + w / 2, ty + size * 1.4, sub, size=size - 2, anchor='middle', fill='mute')
        return s
    def cells(s, x, y, vals, w=44, h=34, col='c', labels=None, size=13, hi=()):
        for i, v in enumerate(vals):
            s.rect(x + i * w, y, w, h, fill=col, stroke=col, op=.28 if i in hi else .08, r=4)
            s.text(x + i * w + w / 2, y + h / 2 + size * .35, v, size=size, anchor='middle')
            if labels: s.text(x + i * w + w / 2, y + h + 15, labels[i], size=11, anchor='middle', fill='mute')
        return s
    def arrow(s, x1, y1, x2, y2, stroke='mute', sw=1.5, dash=None):
        return s.line(x1, y1, x2, y2, stroke=stroke, sw=sw, dash=dash, arrow=True)
    def note(s, x, y, t, size=15, fill='acc', anchor='start'):
        """A hand-lettered annotation, like a note on a storyboard."""
        return s.add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c(fill)}" text-anchor="{anchor}" font-family="Kalam,cursive" xml:space="preserve">{e(t)}</text>')
    def dim(s, x1, y1, x2, y2, label, stroke='mute', off=0, size=11):
        """A dimension line with end ticks and a label in the middle."""
        s.line(x1, y1, x2, y2, stroke=stroke, sw=1)
        import math
        a = math.atan2(y2 - y1, x2 - x1) + math.pi / 2
        for (x, y) in ((x1, y1), (x2, y2)):
            s.line(x - 5 * math.cos(a), y - 5 * math.sin(a), x + 5 * math.cos(a), y + 5 * math.sin(a), stroke=stroke, sw=1.2)
        return s.text((x1 + x2) / 2, (y1 + y2) / 2 - 5 + off, label, size=size, anchor='middle', fill=stroke)
    def node(s, x, y, w, title, pins=(), kind='fn', size=11.5):
        """A Blender node: coloured header and a list of sockets."""
        hc = {'in': '#8f3048', 'sh': '#2b6b3a', 'tex': '#8a4f1d', 'col': '#77701f', 'vec': '#4b3f94', 'conv': '#24628a', 'out': '#6b1f2d', 'geo': '#1f7a66', 'grp': '#3d6b6b', 'util': '#55585e', 'zone': '#7a3f8a', 'fn': '#24628a'}[kind]
        h = 22 + 17 * len(pins) + (6 if pins else 0)
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="var(--node)" stroke="var(--line2)" stroke-width="1.2"/>')
        s.add(f'<path d="M{x} {y + 20} V{y + 6} Q{x} {y} {x + 6} {y} H{x + w - 6} Q{x + w} {y} {x + w} {y + 6} V{y + 20} Z" fill="{hc}"/>')
        s.add(f'<text x="{x + 9}" y="{y + 15}" font-size="{size}" fill="#fff" font-weight="600">{e(title)}</text>')
        for i, p in enumerate(pins):
            s.text(x + 9, y + 38 + i * 17, p, size=size - 1)
        return h
    def wire(s, x1, y1, x2, y2, stroke='ink', sw=2, data=False):
        mx = (x1 + x2) / 2
        return s.path(f'M{x1} {y1} C{mx} {y1}, {mx} {y2}, {x2} {y2}', stroke=stroke, sw=sw, dash='5 4' if data else None)
    def poly(s, pts, fill='none', stroke='line', sw=1.5, op=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        P = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        return s.add(f'<polygon points="{P}" fill="{c(fill)}" fill-opacity="{op}" stroke="{c(stroke)}" stroke-width="{sw}" stroke-linejoin="round"{d}/>')
    def mesh(s, V, F, ox, oy, scale=60, yaw=0.6, pitch=0.5, col='a', wire='ink', sw=1.2, cull=True, hi=(), hicol='acc', verts=False, persp=0):
        """Draw a 3D mesh (Blender axes: Z up) with flat shading. V: list of (x,y,z); F: list of index lists.
        hi: indices of faces to highlight. Returns the projected points so labels can be placed."""
        P = [proj(v, ox, oy, scale, yaw, pitch, persp) for v in V]
        L = (-0.4, -0.55, 0.75)
        order = []
        for fi, f in enumerate(F):
            q = [V[i] for i in f]
            u = [q[1][k] - q[0][k] for k in range(3)]; w = [q[-1][k] - q[0][k] for k in range(3)]
            n = (u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0])
            ln = sum(x*x for x in n) ** .5 or 1
            lit = max(0, sum(n[k]*L[k] for k in range(3)) / ln)
            pts = [P[i][:2] for i in f]
            area = sum(pts[k][0]*pts[(k+1)%len(pts)][1] - pts[(k+1)%len(pts)][0]*pts[k][1] for k in range(len(pts)))
            if cull and area > 0: continue
            order.append((sum(P[i][2] for i in f) / len(f), fi, pts, lit))
        for _, fi, pts, lit in sorted(order, reverse=True):
            s.poly(pts, fill=hicol if fi in hi else col, stroke=wire, sw=sw, op=(.55 if fi in hi else .12 + .4 * lit))
        if verts:
            for x, y, _ in P: s.add(f'<rect x="{x-2.5:.1f}" y="{y-2.5:.1f}" width="5" height="5" fill="{c(wire)}"/>')
        return P
    def axes(s, ox, oy, n=40, yaw=0.6, pitch=0.5, labels=True):
        """Blender's axis tripod: X red, Y green, Z blue."""
        for v, col, t in (((1, 0, 0), 'x', 'X'), ((0, 1, 0), 'y', 'Y'), ((0, 0, 1), 'z', 'Z')):
            x, y, _ = proj(v, ox, oy, n, yaw, pitch)
            s.line(ox, oy, x, y, stroke=col, sw=2.2, arrow=True)
            if labels: s.text(x + (x - ox) * .25, y + (y - oy) * .25 + 4, t, size=12, fill=col, anchor='middle', weight=700)
        return s
    def save(s, name):
        defs = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" font-family="JetBrains Mono,ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{defs}' + ''.join(s.el) + '</svg>\n'
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f'{name}.svg').write_text(svg)
        print('wrote', name)

def catmull_clark(V, F):
    """One Catmull-Clark subdivision step on a closed quad mesh (what the Subdivision Surface modifier does)."""
    avg = lambda pts: tuple(sum(p[k] for p in pts) / len(pts) for k in range(3))
    fp = [avg([V[i] for i in f]) for f in F]
    edges, vf, ve = {}, [[] for _ in V], [[] for _ in V]
    key = lambda a, b: (min(a, b), max(a, b))
    for fi, f in enumerate(F):
        for k, a in enumerate(f):
            b = f[(k + 1) % len(f)]
            edges.setdefault(key(a, b), []).append(fi)
            vf[a].append(fp[fi])
    nv, ep = [], {}
    for (a, b), fs in edges.items():
        ep[(a, b)] = len(nv)
        nv.append(avg([V[a], V[b]] + [fp[i] for i in fs]))
        mid = avg([V[a], V[b]]); ve[a].append(mid); ve[b].append(mid)
    base = len(nv)
    for i, p in enumerate(V):
        n = len(vf[i]); Fa, Ra = avg(vf[i]), avg(ve[i])
        nv.append(tuple((Fa[k] + 2 * Ra[k] + (n - 3) * p[k]) / n for k in range(3)))
    fbase = len(nv); nv += fp
    nf = []
    for fi, f in enumerate(F):
        n = len(f)
        for k, a in enumerate(f):
            b, z = f[(k + 1) % n], f[(k - 1) % n]
            nf.append([base + a, ep[key(a, b)], fbase + fi, ep[key(z, a)]])
    return nv, nf

def box_grid(cs):
    """A closed box whose every face is a grid cut at the coordinates cs (e.g. [-1, -0.8, 0.8, 1])."""
    V, F, idx = [], [], {}
    def vid(p):
        if p not in idx: idx[p] = len(V); V.append(p)
        return idx[p]
    n = len(cs)
    for axis in range(3):
        for side in (cs[0], cs[-1]):
            for i in range(n - 1):
                for j in range(n - 1):
                    def pt(u, v):
                        p = [0, 0, 0]; p[axis] = side; p[(axis + 1) % 3] = cs[u]; p[(axis + 2) % 3] = cs[v]
                        return vid(tuple(p))
                    q = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]
                    F.append(q if side > 0 else q[::-1])
    return V, F
