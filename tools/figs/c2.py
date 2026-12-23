from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'Deform modifiers move the vertices that are there; they need enough geometry to bend', size=15, weight=700, mono=False)

def column(n=10, w=0.35, h=3.0):
    V, F = [], []
    for k in range(n + 1):
        z = -h / 2 + h * k / n
        for (x, y) in [(-w, -w), (w, -w), (w, w), (-w, w)]:
            V.append([x, y, z])
    for k in range(n):
        for i in range(4):
            a, b = k * 4 + i, k * 4 + (i + 1) % 4
            F.append([a, b, b + 4, a + 4])
    F.append([3, 2, 1, 0]); F.append([n * 4, n * 4 + 1, n * 4 + 2, n * 4 + 3])
    return V, F

panels = [(20, 'Simple Deform: Twist', 'Angle 90°, axis Z'), (240, 'Simple Deform: Bend', 'Angle 60°, axis Y'),
          (460, 'Lattice', 'a 2 × 2 × 3 cage moved'), (680, 'Displace', 'a noise texture, strength 0.5')]
for x, t, sub in panels:
    f.rect(x, 50, 200, 265, fill='panel', stroke='line', r=8)
    f.text(x + 12, 72, t, size=13, weight=700)
    f.text(x + 12, 90, sub, size=11, fill='mute')

# twist
V, F = column()
for v in V:
    a = math.radians(90) * (v[2] + 1.5) / 3
    x, y = v[0], v[1]
    v[0], v[1] = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
f.mesh(V, F, 120, 205, scale=55, col='c')
# bend
V, F = column(12)
R = 3.0 / math.radians(60)
for v in V:
    th = (v[2] + 1.5) / R
    x = v[0]
    v[0], v[2] = (R + x) * math.cos(th) - R, (R + x) * math.sin(th) - 1.3
f.mesh(V, F, 350, 210, scale=55, col='c')
# lattice: column bulged in the middle, cage drawn around it
V, F = column()
for v in V:
    s = 1 + 0.9 * math.sin(math.pi * (v[2] + 1.5) / 3)
    v[0] *= s; v[1] *= s
f.mesh(V, F, 560, 205, scale=55, col='c')
cage = []
for z in (-1.5, 0, 1.5):
    s = 1.9 if z == 0 else 1.0
    cage.append([proj((x * 0.45 * s, y * 0.45 * s, z), 560, 205, 55)[:2] for (x, y) in [(-1, -1), (1, -1), (1, 1), (-1, 1)]])
for ring in cage:
    f.poly(ring, stroke='e', sw=1.3, dash='4 3')
for i in range(4):
    f.path('M ' + ' L '.join(f'{r[i][0]:.1f} {r[i][1]:.1f}' for r in cage), stroke='e', sw=1.3, dash='4 3')
# displace: a grid with bumps
n = 14
V = []
for j in range(n + 1):
    for i in range(n + 1):
        x, y = -1.5 + 3 * i / n, -1.5 + 3 * j / n
        z = 0.35 * math.sin(x * 2.1) * math.cos(y * 1.7) + 0.25 * math.sin(x * 4.3 + y * 3.1) * 0.6
        V.append((x, y, z))
F = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(n) for i in range(n)]
f.mesh(V, F, 780, 215, scale=45, col='h', cull=False, sw=0.7)
f.save('c2-deform')
