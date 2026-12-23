from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'Four tools that add the right edges in the right places', size=15, weight=700, mono=False)
yaw, pitch = 0.5, 0.42
def cyl(n=12, r=1, z0=-1, z1=1, rings=(), ox=0):
    zs = [z0] + list(rings) + [z1]
    V = [(ox + r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for z in zs for i in range(n)]
    F = []
    for k in range(len(zs) - 1):
        for i in range(n):
            a, b = k * n + i, k * n + (i + 1) % n
            F.append([a, b, b + n, a + n])
    F.append([i + (len(zs) - 1) * n for i in range(n)]); F.append([i for i in range(n)][::-1])
    return V, F
def panel(x, t, key):
    f.rect(x, 46, 205, 270, fill='panel', stroke='line', r=8)
    f.text(x + 102, 70, t, size=13, anchor='middle', weight=700); f.text(x + 102, 302, key, size=12, anchor='middle', fill='acc', weight=700)
# loop cut
panel(15, 'Loop cut', 'Ctrl+R')
V, F = cyl(rings=(0.2,))
P = f.mesh(V, F, 117, 190, 48, yaw, pitch, col='mute', wire='ink', sw=1)
ring = [P[12 + i][:2] for i in range(12)]
for i in range(12):
    a, b = ring[i], ring[(i + 1) % 12]
    if (P[12 + i][2] + P[12 + (i + 1) % 12][2]) < 0.6: f.line(a[0], a[1], b[0], b[1], stroke='acc', sw=3)
# bevel profile
panel(235, 'Bevel', 'Ctrl+B')
f.path('M 270 250 L 270 130 L 400 130', stroke='mute', sw=2, dash='5 4')
pts = [(270 + 40 * (1 - math.cos(a)), 130 + 40 * (1 - math.sin(a))) for a in [i * math.pi / 2 / 4 for i in range(5)]]
pts = [(270, 250)] + [(270 + 40 - 40 * math.cos(a), 170 - 40 * math.sin(a)) for a in [i * math.pi / 8 for i in range(5)]] + [(400, 130)]
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke='acc', sw=3)
for x, y in pts[1:-1]: f.circle(x, y, 3, fill='acc', stroke='none')
f.text(330, 210, '4 segments:', size=11.5, fill='mute'); f.text(330, 226, 'scroll the wheel', size=11.5, fill='mute')
f.text(330, 260, 'Ctrl+Shift+B: vertices', size=11, fill='mute')
# knife
panel(455, 'Knife', 'K')
f.rect(480, 110, 155, 150, fill='mute', stroke='ink', r=0, op=.25, sw=1.2)
f.path('M 480 150 L 560 200 L 635 175', stroke='acc', sw=3, dash='7 4')
for x, y in [(480, 150), (560, 200), (635, 175)]: f.circle(x, y, 4, fill='acc', stroke='none')
f.text(557, 285 - 30, 'click points, Enter', size=11.5, anchor='middle', fill='mute')
# bridge
panel(675, 'Bridge loops', 'Edge > Bridge')
V1, F1 = cyl(n=10, r=.6, z0=-1.4, z1=-0.6)
V2, F2 = cyl(n=10, r=.6, z0=0.6, z1=1.4)
f.mesh(V1, F1[:-2], 777, 190, 42, yaw, pitch, col='mute', wire='ink', sw=1, cull=False)
P2 = f.mesh(V2, F2[:-2], 777, 190, 42, yaw, pitch, col='mute', wire='ink', sw=1, cull=False)
V3, F3 = cyl(n=10, r=.6, z0=-0.6, z1=0.6)
f.mesh(V3, F3[:-2], 777, 190, 42, yaw, pitch, col='acc', wire='acc', sw=1, cull=False)
f.save('b2-tools')
