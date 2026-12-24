from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'A field is a recipe evaluated once per point; an attribute is a value stored on each point', size=15, weight=700, mono=False)
# left: spreadsheet
x0, y0 = 20, 60
cols = ['index', 'position.x', 'position.z', 'height']
w = [52, 86, 86, 70]
xs = [x0]
for ww in w[:-1]: xs.append(xs[-1] + ww)
for cx, name, ww in zip(xs, cols, w):
    f.rect(cx, y0, ww, 24, fill='panel', stroke='line', r=0)
    f.text(cx + 6, y0 + 16, name, size=11, weight=700)
rows = [(0, -2.0, 0.08), (1, -1.95, 0.12), (2, -1.9, 0.16), (3, -1.85, 0.19), ('…', '…', '…'), (6399, 2.0, -0.05)]
for r, (i, x, z) in enumerate(rows):
    y = y0 + 24 + r * 22
    for cx, ww, v in zip(xs, w, (i, x, z, z)):
        f.rect(cx, y, ww, 22, stroke='line', r=0)
        f.text(cx + 6, y + 15, str(v), size=11, fill='h' if cx == xs[3] else 'ink')
f.text(x0, y0 + 24 + 6 * 22 + 22, 'The Spreadsheet: one row per point', size=11, fill='mute', mono=False)
f.text(x0, y0 + 24 + 6 * 22 + 38, '"height" was added by Store Named Attribute', size=11, fill='h', mono=False)
# right: wavy surface coloured by height
ox, oy = 560, 210
pts = []
for j in range(13):
    row = []
    for i in range(17):
        x = -2 + i * 0.25; y = -2 + j * 0.333
        z = 0.15 * (math.sin(3 * x) + math.sin(2.1 * y))
        sx = ox + (x - y) * 52
        sy = oy + (x + y) * 18 - z * 140
        row.append((sx, sy, z))
    pts.append(row)
def colr(z):
    t = max(0, min(1, (z + .3) / .6))
    r = int(5 + t * 237); g = int(20 + t * 184); b = int(89 + t * (102 - 89))
    return f'rgb({r},{g},{b})'
for j in range(12):
    for i in range(16):
        a, b, c2, d = pts[j][i], pts[j][i + 1], pts[j + 1][i + 1], pts[j + 1][i]
        z = (a[2] + b[2] + c2[2] + d[2]) / 4
        f.add(f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {d[0]:.1f},{d[1]:.1f}" fill="{colr(z)}" stroke="rgba(0,0,0,.15)" stroke-width=".5"/>')
f.text(ox + 20, 315, 'Material: Attribute "height" → Map Range → Color Ramp', size=11, fill='mute', anchor='middle', mono=False)
f.save('j2-fields')
