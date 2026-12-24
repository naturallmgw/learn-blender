from svg import *
import math, random
random.seed(5)
f = Fig(900, 340)
f.text(20, 28, 'Mantaflow: a domain box holds the simulation; flow objects add to it, effectors block it', size=15, weight=700, mono=False)
# smoke domain
f.rect(60, 50, 260, 250, stroke='f', sw=1.6, r=2, dash='6 4')
f.text(70, 68, 'Domain (Gas)', size=12, fill='f')
for i in range(70):
    t = random.random()
    y = 270 - t * 200
    x = 190 + math.sin(t * 6 + random.random()) * 30 * t + random.gauss(0, 10 + 25 * t)
    r = 5 + 14 * t
    f.circle(x, y, r, fill='mute', stroke='none', op=.12)
for i in range(14):
    x = 190 + random.gauss(0, 12); y = 262 - random.random() * 35
    f.circle(x, y, 6, fill='acc', stroke='none', op=.5)
f.rect(160, 275, 60, 10, fill='d', stroke='d', r=2, op=.7)
f.text(228, 284, 'Flow: fire + smoke', size=11, mono=False)
# liquid domain
f.rect(520, 50, 300, 250, stroke='f', sw=1.6, r=2, dash='6 4')
f.text(530, 68, 'Domain (Liquid), Mesh on', size=12, fill='f')
f.circle(670, 85, 6, fill='b', stroke='b', op=.8)
f.text(684, 89, 'Flow: liquid, Inflow', size=11)
f.line(670, 92, 670, 220, stroke='b', sw=3)
gx, gy = 620, 180
f.path(f'M {gx} {gy} L {gx+6} 295 L {gx+94} 295 L {gx+100} {gy}', stroke='ink', sw=2.5)
f.path(f'M {gx+4} 240 L {gx+96} 240 L {gx+94} 293 L {gx+6} 293 Z', fill='b', stroke='none', op=.35)
f.text(gx - 10, 250, 'Effector:', size=11, anchor='end', mono=False)
f.text(gx - 10, 266, 'the glass', size=11, anchor='end', mono=False)
f.text(450, 330, 'Resolution sets the voxel size: 64 to try things, 128 to 256 for the final bake', size=11, fill='mute', anchor='middle', mono=False)
f.save('i4-fluids')
