from svg import *
f = Fig(900, 350)
f.text(20, 28, 'Seams are where the surface is cut so it can lie flat, like a cardboard box opened out', size=15, weight=700, mono=False)
f.rect(15, 45, 330, 290, fill='panel', stroke='line', r=8)
f.text(30, 68, '3D: seams marked in red', size=13, weight=700)
ox, oy, sc = 180, 205, 62
f.mesh(CUBE_V, CUBE_F, ox, oy, scale=sc, col='d')
P = lambda i: proj(CUBE_V[i], ox, oy, sc)[:2]
# seams: 4 verticals + top edges except the front (-y) one
seams = [(0,4),(1,5),(2,6),(3,7),(5,6),(6,7),(7,4)]
def visible_face(F):
    cx = [sum(CUBE_V[i][k] for i in F) / 4 for k in range(3)]
    n = [c * 0.5 for c in cx]
    d0 = proj(cx, 0, 0, 1)[2]; d1 = proj([cx[k] + n[k] for k in range(3)], 0, 0, 1)[2]
    return d1 < d0
vis = [F for F in CUBE_F if visible_face(F)]
def edge_visible(a, b):
    return any(a in F and b in F for F in vis)
for a, b in seams:
    (x1, y1), (x2, y2) = P(a), P(b)
    f.line(x1, y1, x2, y2, stroke='h', sw=3.2 if edge_visible(a, b) else 1.6, dash=None if edge_visible(a, b) else '5 4')
(x1, y1), (x2, y2) = P(4), P(5)
f.line(x1, y1, x2, y2, stroke='e', sw=3.2)
f.text(30, 318, 'red: seam (dashed behind)    green: lid hinge', size=11.5, fill='mute')
f.arrow(355, 190, 405, 190, stroke='acc', sw=2.5)
f.text(380, 178, 'Unwrap', size=12, fill='acc', anchor='middle')
# net
f.rect(415, 45, 470, 290, fill='panel', stroke='line', r=8)
f.text(430, 68, 'UV Editor: the net, with a checker on it', size=13, weight=700)
s = 54
cells = {'bottom': (1, 2), 'front': (1, 1), 'lid': (1, 0), 'back': (1, 3), 'left': (0, 2), 'right': (2, 2)}
x0, y0 = 520, 82
def sq(c, r, label):
    x, y = x0 + c * s, y0 + r * s * 0.82 if False else y0 + r * s
    for i in range(4):
        for j in range(4):
            if (i + j) % 2 == 0:
                f.rect(x + i * s / 4, y + j * s / 4, s / 4, s / 4, fill='d', stroke='none', r=0, op=.35)
    f.rect(x, y, s, s, fill='none', stroke='d', r=0, sw=1.6)
    f.text(x + s / 2, y + s / 2 + 4, label, size=10.5, anchor='middle')
for k, (c, r) in cells.items():
    sq(c, r - 0.0 if r < 3 else 3, k)
f.line(x0 + s, y0 + s, x0 + 2 * s, y0 + s, stroke='e', sw=3)
f.text(735, 120, 'squares stay square:', size=11.5, fill='mute')
f.text(735, 138, 'no stretching', size=11.5, fill='mute')
f.save('d1-seams')
