from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'Weights say how much each bone moves each vertex; a smooth hand-over makes a smooth bend', size=15, weight=700, mono=False)
def wcol(t):
    # Blender's weight colours: blue (0) through green and yellow to red (1)
    stops = [(0, (0, 0, 255)), (0.25, (0, 255, 255)), (0.5, (0, 255, 0)), (0.75, (255, 255, 0)), (1, (255, 0, 0))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if t <= b:
            u = (t - a) / (b - a)
            return '#%02x%02x%02x' % tuple(int(ca[i] + (cb[i] - ca[i]) * u) for i in range(3))
    return '#ff0000'
f.rect(15, 45, 430, 270, fill='panel', stroke='line', r=8)
f.text(30, 68, 'Weight of the forearm bone along the arm', size=13, weight=700)
for row, (label, blend) in enumerate([('hard: one bone or the other', 0.0), ('blended over 1 m', 1.0)]):
    y = 100 + row * 95
    for i in range(48):
        x = i / 48 * 3
        t = float(x > 1.5) if blend == 0 else min(max((x - 1.0) / 1.0, 0), 1)
        f.rect(40 + i * 8, y, 8.5, 34, fill=wcol(t), stroke='none', r=0)
    f.text(40, y + 54, label, size=11.5, fill='mute', mono=False)
f.line(232, 88, 232, 236, stroke='ink', sw=1.2, dash='4 3')
f.text(236, 248, 'elbow', size=11, fill='ink')
f.text(40, 292, 'blue 0 (not moved by this bone) … red 1 (moved fully)', size=11, fill='mute', mono=False)
f.rect(460, 45, 425, 270, fill='panel', stroke='line', r=8)
f.text(475, 68, 'Bent 90°: plain blending versus Preserve Volume', size=13, weight=700)
def bent(cx, cy, w_scale, title, sub, col):
    r_out, r_in = 70, 30
    pts_o, pts_i = [], []
    for k in range(0, 11):
        a = math.radians(90 * k / 10)
        mid = 1 - abs(k - 5) / 5
        s = 1 - (1 - w_scale) * mid
        rc = 50; half = 20 * s
        pts_o.append((cx + (rc + half) * math.sin(a), cy - (rc + half) * math.cos(a)))
        pts_i.append((cx + (rc - half) * math.sin(a), cy - (rc - half) * math.cos(a)))
    upper = [(cx - 95, cy - 70), (cx, cy - 70)]
    lower_o = [(cx + 70, cy), (cx + 70, cy + 100)]
    pts = [(cx - 95, cy - 70)] + pts_o + [(cx + 70, cy + 100), (cx + 30, cy + 100)] + pts_i[::-1] + [(cx - 95, cy - 30)]
    f.poly(pts, fill=col, stroke=col, op=.25, sw=1.6)
    f.text(cx - 60, cy + 125, title, size=12.5, weight=700, fill=col)
    f.text(cx - 60, cy + 143, sub, size=11, fill='mute', mono=False)
bent(590, 150, 0.7, 'Plain', 'elbow pinches to 0.28 m', 'h')
bent(790, 150, 1.0, 'Preserve Volume', 'keeps 0.40 m', 'e')
f.save('g2-weights')
