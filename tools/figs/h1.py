from svg import *
f = Fig(900, 330)
f.text(20, 28, 'Keyframes are the poses you set; Blender fills in every frame between them', size=15, weight=700, mono=False)
poses = [(1, 0, 3.5), (13, 2, 0.5), (23, 3.6, 2.3), (31, 5, 0.5), (38, 6, 1.4), (44, 7, 0.5), (49, 7.6, 0.9), (53, 8, 0.5), (72, 9, 0.5)]
X = lambda x: 60 + x * 85
Z = lambda z: 215 - z * 42
f.line(30, Z(0.5) + 14, 870, Z(0.5) + 14, stroke='mute', sw=1.5)
import math
# smooth path through key points (simple curve)
d = f'M {X(0)} {Z(3.5)}'
for (f1, x1, z1), (f2, x2, z2) in zip(poses, poses[1:]):
    d += f' Q {(X(x1)+X(x2))/2:.1f} {min(Z(z1), Z(z2)) - (0 if z2 < z1 else 0):.1f} {X(x2):.1f} {Z(z2):.1f}'
f.path(d, stroke='mute', sw=1, dash='3 3')
for fr, x, z in poses:
    f.circle(X(x), Z(z) - 0, 14, fill='e', stroke='e', op=.35)
    f.text(X(x), Z(z) - 22, str(fr), size=11, anchor='middle', fill='e')
# timeline
y = 268
f.rect(30, y - 14, 840, 28, fill='panel', stroke='line', r=4)
for fr in range(0, 73, 6):
    xx = 40 + fr * 11.4
    f.line(xx, y + 14, xx, y + 20, stroke='mute')
    f.text(xx, y + 34, str(fr), size=10, fill='mute', anchor='middle')
for fr, x, z in poses:
    xx = 40 + fr * 11.4
    f.poly([(xx, y - 7), (xx + 7, y), (xx, y + 7), (xx - 7, y)], fill='acc', stroke='none')
f.text(30, y - 22, 'Timeline: a diamond per keyframe (frame numbers above the balls)', size=11, fill='mute', mono=False)
f.save('h1-keys')
