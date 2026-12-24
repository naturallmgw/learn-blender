from svg import *
import math, random
random.seed(11)
f = Fig(900, 340)
f.text(20, 28, 'Scatter: points spread over the faces, a mask keeps the path clear, each point gets a random object', size=15, weight=700, mono=False)
x0, y0, W, H = 30, 50, 520, 260
f.rect(x0, y0, W, H, fill='c', stroke='c', r=4, op=.08)
def path_y(x): return y0 + H / 2 + 40 * math.sin((x - x0) / 60)
d = 'M ' + ' L '.join(f'{x} {path_y(x) - 18:.1f}' for x in range(x0, x0 + W + 1, 10))
d2 = ' L '.join(f'{x} {path_y(x) + 18:.1f}' for x in range(x0 + W, x0 - 1, -10))
f.path(d + ' L ' + d2 + ' Z', fill='d', stroke='none', op=.25)
pts = []
tries = 0
while len(pts) < 230 and tries < 20000:
    tries += 1
    x, y = random.uniform(x0 + 6, x0 + W - 6), random.uniform(y0 + 6, y0 + H - 6)
    if all((x - a) ** 2 + (y - b) ** 2 > 14 ** 2 for a, b, _ in pts):
        r = random.random()
        pts.append((x, y, r))
for x, y, r in pts:
    if abs(y - path_y(x)) < 18:
        f.circle(x, y, 2, fill='mute', stroke='none', op=.5)
        continue
    if r < .15: f.circle(x, y, 5, fill='mute', stroke='mute', op=.8)
    elif r > .92: f.poly([(x, y - 9), (x - 7, y + 6), (x + 7, y + 6)], fill='g', stroke='g', op=.9)
    else: f.line(x, y + 3, x, y - 4, stroke='e', sw=2)
f.text(x0 + W / 2, y0 + H + 18, 'Poisson disk points (never too close); grey dots on the path get no instance', size=11, fill='mute', anchor='middle', mono=False)
lx = 590
f.text(lx, 80, 'ForestKit collection (hidden)', size=12, weight=700, mono=False)
f.line(lx + 6, 113, lx + 6, 102, stroke='e', sw=2)
f.text(lx + 22, 112, 'Grass   index 0   about 77%', size=12)
f.circle(lx + 6, 138, 5, fill='mute', stroke='mute')
f.text(lx + 22, 142, 'Rock    index 1   about 15%', size=12)
f.poly([(lx + 6, 160), (lx - 1, 175), (lx + 13, 175)], fill='g', stroke='g')
f.text(lx + 22, 172, 'Tree    index 2   about 8%', size=12)
f.text(lx, 214, 'Random Value per point picks the index,', size=11, fill='mute', mono=False)
f.text(lx, 230, 'the rotation around Z and the scale', size=11, fill='mute', mono=False)
f.text(lx, 262, 'Instances share data: thousands cost', size=11, fill='mute', mono=False)
f.text(lx, 278, 'little until Realize Instances', size=11, fill='mute', mono=False)
f.save('j3-scatter')
