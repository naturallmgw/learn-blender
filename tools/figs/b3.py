from svg import *
import math
f = Fig(900, 400)
f.text(20, 28, 'Good topology: mostly quads, loops that follow the shape, normals all pointing out', size=15, weight=700, mono=False)
def grid(x0, y0, n, s, col='mute'):
    for i in range(n + 1):
        f.line(x0, y0 + i * s, x0 + n * s, y0 + i * s, stroke='ink', sw=1); f.line(x0 + i * s, y0, x0 + i * s, y0 + n * s, stroke='ink', sw=1)
# quad
f.rect(20, 46, 200, 210, fill='panel', stroke='line', r=8); f.text(120, 68, 'Quads (4 sides)', size=13, anchor='middle', weight=700)
grid(55, 90, 4, 32); f.poly([(55 + 32, 90 + 32), (55 + 64, 90 + 32), (55 + 64, 90 + 64), (55 + 32, 90 + 64)], fill='ok', stroke='ok', op=.35)
f.text(120, 240, 'loops flow; subdivide cleanly', size=11, anchor='middle', fill='ok')
# tri + ngon
f.rect(235, 46, 200, 210, fill='panel', stroke='line', r=8); f.text(335, 68, 'Triangles and n-gons', size=13, anchor='middle', weight=700)
f.poly([(265, 200), (325, 100), (385, 200)], fill='warn', stroke='ink', op=.3)
pts = [(335 + 40 * math.cos(a), 150 + 40 * math.sin(a)) for a in [i * 2 * math.pi / 7 for i in range(7)]]
f.poly([(x + 30, y + 10) for x, y in pts], fill='bad', stroke='ink', op=.25)
f.text(335, 240, 'fine on flat areas; pinch when curved', size=11, anchor='middle', fill='warn')
# poles
f.rect(450, 46, 200, 210, fill='panel', stroke='line', r=8); f.text(550, 68, 'Poles', size=13, anchor='middle', weight=700)
for k, (cx, n, col) in enumerate([(505, 3, 'c'), (600, 5, 'acc')]):
    for i in range(n):
        a = i * 2 * math.pi / n - math.pi / 2
        f.line(cx, 150, cx + 36 * math.cos(a), 150 + 36 * math.sin(a), stroke='ink', sw=1.5)
    f.circle(cx, 150, 5, fill=col, stroke='none')
    f.text(cx, 210, f'{n} edges', size=11.5, anchor='middle', fill=col)
f.text(550, 240, 'loops stop or turn here', size=11, anchor='middle', fill='mute')
# normals
f.rect(665, 46, 215, 210, fill='panel', stroke='line', r=8); f.text(772, 68, 'Face normals', size=13, anchor='middle', weight=700)
P = f.mesh(CUBE_V, CUBE_F, 772, 165, 45, 0.6, 0.5, col='mute', wire='ink', sw=1)
for fi, col in ((1, 'ok'), (2, 'ok'), (3, 'bad')):
    face = CUBE_F[fi]
    cx = sum(P[i][0] for i in face) / 4; cy = sum(P[i][1] for i in face) / 4
    nv = [sum(CUBE_V[i][k] for i in face) / 4 for k in range(3)]
    tip = proj([c * 1.9 for c in nv], 772, 165, 45, 0.6, 0.5)
    if col == 'bad': tip = (2 * cx - tip[0], 2 * cy - tip[1], 0)
    f.arrow(cx, cy, tip[0], tip[1], stroke=col, sw=2)
f.text(772, 240, 'red: flipped. Shift+N fixes', size=11, anchor='middle', fill='bad')
# bottom strip: shading
f.text(20, 292, 'Shading the same 16-sided cylinder', size=13, weight=700, mono=False)
for i, (t, s) in enumerate([('Shade Flat', 'every face shows as a facet'), ('Shade Smooth', 'normals blended: caps look smeared'), ('Smooth by Angle 30°', 'smooth sides, crisp rims: what you want')]):
    x = 20 + i * 290
    f.rect(x, 304, 280, 80, fill='panel', stroke='acc' if i == 2 else 'line', r=8, sw=2 if i == 2 else 1.5)
    f.text(x + 14, 332, t, size=13, weight=700); f.text(x + 14, 356, s, size=11.5, fill='mute')
f.save('b3-topology')
