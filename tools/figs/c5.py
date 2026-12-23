from svg import *
import math, random
random.seed(4)
f = Fig(900, 340)
f.text(20, 28, 'Same shape, three meshes: only the right-hand one animates and textures well', size=15, weight=700, mono=False)
def panel(x, t, sub, col):
    f.rect(x, 48, 280, 280, fill='panel', stroke='line', r=8)
    f.text(x + 14, 72, t, size=13.5, weight=700, fill=col)
    f.text(x + 14, 92, sub, size=11, fill='mute', mono=False)
def inside(px, py, cx, cy):
    return ((px - cx) / 95) ** 2 + ((py - cy) / 110) ** 2 <= 1
# 1 dense
panel(15, 'Sculpt', 'about 500,000 faces, even and tiny', 'e')
cx, cy = 155, 210
f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="95" ry="110" fill="var(--e)" fill-opacity=".14" stroke="var(--e)" stroke-width="2"/>')
f.add(f'<clipPath id="hc"><ellipse cx="{cx}" cy="{cy}" rx="95" ry="110"/></clipPath>')
g = ''.join(f'<line x1="{x}" y1="100" x2="{x}" y2="320" />' for x in range(60, 252, 6)) + ''.join(f'<line x1="60" y1="{y}" x2="252" y2="{y}" />' for y in range(100, 322, 6))
f.add(f'<g clip-path="url(#hc)" stroke="var(--e)" stroke-opacity=".45" stroke-width=".6">{g}</g>')
# 2 decimated
panel(310, 'Decimated', 'few faces, but random triangles', 'h')
cx2 = 450
f.add(f'<ellipse cx="{cx2}" cy="{cy}" rx="95" ry="110" fill="var(--h)" fill-opacity=".14" stroke="var(--h)" stroke-width="2"/>')
nx, ny = 9, 10
P = {}
for j in range(ny + 1):
    for i in range(nx + 1):
        x = 350 + 200 * i / nx + (random.uniform(-9, 9) if 0 < i < nx else 0)
        y = 100 + 220 * j / ny + (random.uniform(-9, 9) if 0 < j < ny else 0)
        P[i, j] = (x, y)
tri = ''
for j in range(ny):
    for i in range(nx):
        a_, b_, c_, d_ = P[i, j], P[i+1, j], P[i+1, j+1], P[i, j+1]
        for t in ((a_, b_, c_), (a_, c_, d_)) if random.random() < .5 else ((a_, b_, d_), (b_, c_, d_)):
            tri += '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in t) + '"/>'
f.add(f'<clipPath id="dc"><ellipse cx="{cx2}" cy="{cy}" rx="95" ry="110"/></clipPath>')
f.add(f'<g clip-path="url(#dc)" fill="none" stroke="var(--h)" stroke-width=".9">{tri}</g>')
# 3 retopo
panel(605, 'Retopology', 'clean quads; loops around eyes and mouth', 'c')
cx3 = 745
f.add(f'<ellipse cx="{cx3}" cy="{cy}" rx="95" ry="110" fill="var(--c)" fill-opacity=".14" stroke="var(--c)" stroke-width="2"/>')
def loops(x, y, rx, ry, n, spokes):
    for k in range(1, n + 1):
        f.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx*k/n:.1f}" ry="{ry*k/n:.1f}" fill="none" stroke="var(--c)" stroke-width="1.1"/>')
    for i in range(spokes):
        a = 2 * math.pi * i / spokes
        f.line(x + rx / n * math.cos(a), y + ry / n * math.sin(a), x + rx * math.cos(a), y + ry * math.sin(a), stroke='c', sw=1)
for sx in (-1, 1):
    loops(cx3 + 36 * sx, 180, 28, 20, 3, 8)
loops(cx3, 262, 40, 20, 3, 10)
f.line(cx3, 120, cx3, 320, stroke='c', sw=1, dash='3 3')
f.save('c5-retopo')
