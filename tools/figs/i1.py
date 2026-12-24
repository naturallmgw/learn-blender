from svg import *
import math
f = Fig(900, 320)
f.text(20, 28, 'Active bodies are moved by the simulation; passive bodies only get in the way', size=15, weight=700, mono=False)
g = 250
f.line(30, g, 870, g, stroke='c', sw=3)
f.text(40, g + 22, 'Floor: Passive (collides, never moves)', size=12, fill='c', mono=False)
# dominoes falling
for i in range(9):
    x = 80 + i * 42
    ang = max(0, 70 - i * 14)
    a = math.radians(ang)
    w, h = 9, 72
    pts = [(0, 0), (w, 0), (w, -h), (0, -h)]
    rot = [(x + px * math.cos(a) - py * math.sin(a), g + px * math.sin(a) + py * math.cos(a)) for px, py in pts]
    f.poly(rot, fill='a', stroke='a', op=.6 if ang else .35)
f.text(240, 140, 'Active dominoes: the first is tipped,', size=12, anchor='middle', mono=False)
f.text(240, 158, 'each knocks over the next', size=12, anchor='middle', mono=False)
# wall
for r in range(5):
    for cidx in range(4):
        x = 640 + cidx * 40 + (20 if r % 2 else 0)
        y = g - 24 - r * 24
        f.rect(x, y, 38, 22, fill='d', stroke='d', r=2, op=.45)
f.circle(560, g - 34, 32, fill='b', stroke='b', op=.5)
f.line(510, g - 34, 470, g - 34, stroke='b', sw=2)
f.line(510, g - 22, 478, g - 22, stroke='b', sw=1.4)
f.line(510, g - 46, 478, g - 46, stroke='b', sw=1.4)
f.text(560, g - 104, 'Ball: Animated for 8 frames,', size=12, anchor='middle', mono=False)
f.text(560, g - 86, 'then handed to the simulation', size=12, anchor='middle', mono=False)
f.text(730, 100, 'Brick wall: 30 active bodies', size=12, anchor='middle', mono=False)
f.text(450, 300, 'Mass, friction and bounciness (restitution) are set per body; the world sets gravity and substeps', size=11, fill='mute', anchor='middle', mono=False)
f.save('i1-rigid')
