from svg import *
import math, random
random.seed(3)
f = Fig(900, 320)
f.text(20, 28, 'Particles are born, live and die; hair curves are strands that grow from a surface', size=15, weight=700, mono=False)
# emitter
f.rect(60, 60, 300, 12, fill='g', stroke='g', r=2, op=.5)
f.text(210, 54, 'Emitter: born frames 1 to 60, lifetime 300', size=11, fill='g', anchor='middle', mono=False)
for i in range(28):
    x = random.uniform(70, 350); y = random.uniform(90, 270)
    a = random.uniform(0, 180)
    f.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="3.5" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="{c("e")}" opacity=".75"/>')
f.line(30, 285, 390, 285, stroke='c', sw=2.5)
f.text(210, 305, 'Ground: Collision modifier, so leaves land on it', size=11, fill='mute', anchor='middle', mono=False)
f.path('M 395 120 c 15 -15 30 15 15 30 c -15 15 -30 -15 -15 -30', stroke='mute', sw=1.2)
f.text(400, 170, 'Turbulence', size=11, fill='mute', anchor='middle', mono=False)
# hair
cx, cy, r = 680, 180, 70
f.circle(cx, cy, r, fill='h', stroke='h', op=.35)
for i in range(70):
    a = i / 70 * 2 * math.pi
    x0, y0 = cx + r * math.cos(a), cy + r * math.sin(a)
    x1, y1 = cx + (r + 28) * math.cos(a), cy + (r + 28) * math.sin(a) + 6
    xm, ym = cx + (r + 16) * math.cos(a), cy + (r + 16) * math.sin(a) + 1
    f.path(f'M {x0:.1f} {y0:.1f} Q {xm:.1f} {ym:.1f} {x1:.1f} {y1:.1f}', stroke='h', sw=1.1)
f.circle(cx + r, cy, 4, fill='acc', stroke='acc')
f.circle(cx + r + 28, cy + 6, 4, fill='ink', stroke='ink')
f.text(cx + r + 40, cy - 14, 'root on the surface', size=11, fill='acc')
f.text(cx + r + 40, cy + 26, 'tip, thinner', size=11)
f.text(cx, 305, 'Fur: 3000 hair curves, 5 points each', size=11, fill='mute', anchor='middle', mono=False)
f.save('i3-particles')
