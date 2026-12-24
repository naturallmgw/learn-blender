from svg import *
import random
random.seed(3)
f = Fig(900, 320)
f.text(20, 28, 'Four ways light can behave besides bouncing off a surface', size=15, weight=700, mono=False)
def panel(x, t, sub, col):
    f.rect(x, 45, 205, 260, fill='panel', stroke='line', r=8)
    f.text(x + 12, 68, t, size=13.5, weight=700, fill=col)
    f.text(x + 12, 86, sub, size=11, fill='mute', mono=False)
# glass
x = 15; panel(x, 'Transmission', 'glass, water: light bends through', 'b')
f.rect(x + 70, 110, 60, 150, fill='b', stroke='b', r=4, op=.15)
f.path(f'M {x+15} 130 L {x+70} 170 L {x+130} 190 L {x+190} 230', stroke='acc', sw=2)
f.text(x + 12, 292, 'IOR 1.5, Roughness 0', size=11, fill='mute')
# emission
x = 235; panel(x, 'Emission', 'lamps, screens: gives off light', 'e')
f.circle(x + 100, 185, 30, fill='e', stroke='e', op=.4)
for i in range(10):
    import math
    a = i * math.pi / 5
    f.line(x + 100 + 36 * math.cos(a), 185 + 36 * math.sin(a), x + 100 + 70 * math.cos(a), 185 + 70 * math.sin(a), stroke='e', sw=1.6, arrow=True)
f.text(x + 12, 292, 'Emission Strength', size=11, fill='mute')
# subsurface
x = 455; panel(x, 'Subsurface', 'skin, wax, milk: light scatters inside', 'k')
f.path(f'M {x+15} 150 Q {x+100} 135 {x+190} 150 L {x+190} 270 L {x+15} 270 Z', stroke='k', fill='k', op=.15, sw=1.5)
pts = [(x + 60, 147)]
for _ in range(7):
    px, py = pts[-1]
    pts.append((px + random.uniform(-10, 22), min(255, max(160, py + random.uniform(-6, 26)))))
pts.append((x + 140, 143))
f.line(x + 35, 110, x + 60, 147, stroke='acc', sw=2, arrow=True)
f.path('M ' + ' L '.join(f'{a:.0f} {b:.0f}' for a, b in pts), stroke='acc', sw=1.6, dash='3 2')
f.line(x + 140, 143, x + 165, 108, stroke='acc', sw=2, arrow=True)
f.text(x + 12, 292, 'Subsurface Weight, Radius', size=11, fill='mute')
# volume
x = 675; panel(x, 'Volume', 'fog, smoke: light scatters in the air', 'mute')
f.poly([(x + 30, 100), (x + 50, 100), (x + 190, 270), (x + 110, 270)], fill='acc', stroke='none', op=.18)
for _ in range(60):
    f.circle(x + random.uniform(15, 195), random.uniform(100, 280), 1.3, fill='ink', stroke='none', op=.5)
f.text(x + 12, 292, 'Principled Volume, Density', size=11, fill='mute')
f.save('e5-light')
