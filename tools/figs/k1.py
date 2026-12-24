from svg import *
import math
f = Fig(900, 340)
f.text(20, 28, 'One prop, ready for an engine: LODs, a collision hull, a socket, the origin at the base', size=15, weight=700, mono=False)
def barrel(cx, base, sides, col, label, tris):
    h, w = 150, 52
    rings = max(3, sides // 3)
    pts_l, pts_r = [], []
    for r in range(rings + 1):
        t = r / rings
        rad = w * (0.87 + 0.13 * math.sin(math.pi * t))
        y = base - h * t
        pts_l.append((cx - rad, y)); pts_r.append((cx + rad, y))
    f.poly(pts_l + pts_r[::-1], fill=col, stroke=col, op=.25)
    for (x1, y1), (x2, y2) in zip(pts_l, pts_r):
        f.line(x1, y1, x2, y2, stroke=col, sw=.8)
    for k in range(1, sides // 2):
        a = math.pi * k / (sides // 2)
        pts = [(cx - w * (0.87 + 0.13 * math.sin(math.pi * (r / rings))) * math.cos(a), base - h * r / rings) for r in range(rings + 1)]
        f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke=col, sw=.8)
    f.text(cx, base + 22, label, size=12, weight=700, anchor='middle')
    f.text(cx, base + 38, f'{tris} triangles', size=11, fill='mute', anchor='middle')
barrel(100, 260, 24, 'd', 'LOD0', 428)
barrel(240, 260, 12, 'd', 'LOD1', 214)
barrel(380, 260, 6, 'd', 'LOD2', 84)
# collision
cx = 560
barrel(cx, 260, 24, 'd', 'Collision', 28)
f.poly([(cx - 60, 260), (cx + 60, 260), (cx + 60, 110), (cx - 60, 110)], stroke='acc', sw=2, dash='5 4')
f.text(cx, 100, 'UCX_ convex hull', size=11, fill='acc', anchor='middle')
# socket + origin
cx = 760
barrel(cx, 260, 24, 'd', 'Socket and origin', 428)
f.line(cx, 110, cx, 82, stroke='z', sw=2, arrow=True); f.line(cx, 110, cx + 26, 110, stroke='x', sw=2, arrow=True)
f.text(cx + 30, 92, 'SOCKET_Lid', size=11)
f.circle(cx, 260, 6, fill='acc', stroke='acc')
f.text(cx + 64, 264, 'origin', size=11, fill='acc')
f.text(450, 328, 'The engine swaps LOD0 → LOD1 → LOD2 as the barrel gets smaller on screen, so the player never notices', size=11, fill='mute', anchor='middle', mono=False)
f.save('k1-gameready')
