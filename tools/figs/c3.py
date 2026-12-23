from svg import *
import math
f = Fig(900, 340)
f.text(20, 28, 'A brush moves vertices under its circle: most at the centre, none at the edge', size=15, weight=700, mono=False)
# left: profile of a surface under a Draw dab
f.rect(15, 45, 420, 280, fill='panel', stroke='line', r=8)
f.text(30, 68, 'Draw brush, side view', size=13, weight=700)
x0, x1, base = 40, 410, 230
pts0, pts1 = [], []
for i in range(0, 61):
    x = x0 + (x1 - x0) * i / 60
    d = abs(x - 225) / 90
    t = max(0.0, 1 - d)
    fall = t * t * (3 - 2 * t)
    pts0.append((x, base)); pts1.append((x, base - 55 * fall))
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts0), stroke='mute', sw=1.2, dash='4 4')
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts1) + f' L {x1} 300 L {x0} 300 Z', stroke='c', sw=2, fill='c', op=.18)
for x, y in pts1[::4]:
    f.circle(x, y, 2.3, fill='ink', stroke='none')
f.add('<ellipse cx="225" cy="128" rx="90" ry="14" fill="none" stroke="var(--acc)" stroke-width="2"/>')
f.line(225, 142, 225, 172, stroke='acc', sw=1.5, arrow=True)
f.dim(135, 112, 315, 112, 'Radius  F', off=-10)
f.text(330, 160, 'Strength  Shift+F', size=11.5, fill='acc')
f.text(30, 318, 'Ctrl: the opposite (dig in)    Shift: Smooth', size=11.5, fill='mute')
# right: three ways to get detail
f.rect(455, 45, 430, 280, fill='panel', stroke='line', r=8)
f.text(470, 68, 'Three ways to get enough vertices', size=13, weight=700)
rows = [('Voxel Remesh', 'Ctrl+R', 'rebuild as even quads; quick blocking out; repeat as the form changes', 'e'),
        ('Dyntopo', 'Ctrl+D', 'adds triangles only where the brush goes; free-form, messy topology', 'h'),
        ('Multires', 'modifier', 'subdivide a clean mesh; sculpt detail in levels; bakes to a normal map', 'c')]
for i, (t, k, sub, col) in enumerate(rows):
    y = 86 + i * 78
    f.box(470, y, 400, 64, '', col=col)
    f.text(484, y + 24, t, size=13.5, weight=700, fill=col)
    f.text(855, y + 24, k, size=11.5, fill='mute', anchor='end')
    f.text(484, y + 46, sub, size=11, fill='ink', mono=False)
f.save('c3-brush')
