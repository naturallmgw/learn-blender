from svg import *
import math
f = Fig(900, 340)
f.text(20, 28, 'Baking: rays from the low-poly surface read the high-poly detail and store it in an image', size=15, weight=700, mono=False)
f.rect(15, 45, 470, 280, fill='panel', stroke='line', r=8)
f.text(30, 68, 'Side view of a surface', size=13, weight=700)
# high poly bumpy line, low poly straight-ish
x0, x1, base = 40, 460, 160
high = []
for i in range(0, 181):
    x = x0 + (x1 - x0) * i / 180
    y = base - 18 * max(0, math.sin(i / 180 * math.pi * 5)) ** 3 - 6 * math.sin(i * 0.9) * 0.5
    high.append((x, y))
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in high), stroke='e', sw=2.2)
f.line(x0, base + 6, x1, base + 6, stroke='c', sw=2.5)
f.line(x0, base - 34, x1, base - 34, stroke='acc', sw=1.3, dash='5 4')
for i in range(1, 12):
    x = x0 + (x1 - x0) * i / 12
    hy = min(high, key=lambda p: abs(p[0] - x))[1]
    f.line(x, base - 34, x, hy - 3, stroke='mute', sw=1, arrow=True)
f.text(x1 - 4, base - 40, 'cage: low mesh pushed out (Extrusion)', size=11, fill='acc', anchor='end')
f.text(x0, base + 30, 'low poly (Active)', size=11.5, fill='c')
f.text(x0 + 150, base + 30, 'high poly (Selected)', size=11.5, fill='e')
f.text(30, 222, 'the baked normal map along that line:', size=11, fill='mute', mono=False)
for i in range(1, len(high)):
    (xa, ya), (xb, yb) = high[i - 1], high[i]
    nx = -(yb - ya) / max(1e-6, math.hypot(xb - xa, yb - ya))
    r = int(255 * (0.5 + 0.5 * nx * 1.6))
    r = max(0, min(255, r))
    f.rect(round(xa, 1), 232, round(xb - xa + 0.6, 1), 26, fill=f'#{r:02x}80ff', stroke='none', r=0)
f.text(30, 300, 'each ray starts on the cage, travels inward, and records', size=11, fill='mute', mono=False)
f.text(30, 316, 'the direction of the high-poly surface it hits', size=11, fill='mute', mono=False)
# results
f.rect(500, 45, 385, 280, fill='panel', stroke='line', r=8)
f.text(515, 68, 'What you can bake', size=13, weight=700)
rows = [('Normal', 'surface direction as RGB; flat is (0.5, 0.5, 1)', 'b'), ('Ambient occlusion', 'how hidden each spot is from the sky', 'mute'),
        ('Diffuse / Roughness', 'a procedural material turned into images', 'h'), ('Combined', 'lighting and all, for unlit games', 'acc')]
for i, (t, sub, col) in enumerate(rows):
    y = 84 + i * 58
    f.rect(515, y, 355, 48, fill=col, stroke=col, r=6, op=.12)
    f.text(528, y + 20, t, size=12.5, weight=700, fill=col)
    f.text(528, y + 38, sub, size=11, mono=False)
f.save('d4-bake')
