from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'IK: move the foot control and the leg works out how to bend; the pole aims the knee', size=15, weight=700, mono=False)
def bone(x1, y1, x2, y2, col='g', w=10):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    m = (x1 + ux * L * 0.18, y1 + uy * L * 0.18)
    f.poly([(x1, y1), (m[0] + px * w, m[1] + py * w), (x2, y2), (m[0] - px * w, m[1] - py * w)], fill=col, stroke=col, op=.25, sw=1.6)
    f.circle(x1, y1, 5, fill='panel', stroke=col, sw=1.6)
f.rect(15, 45, 440, 270, fill='panel', stroke='line', r=8)
f.text(30, 68, 'Side view (character faces left)', size=13, weight=700)
hip, knee, ankle = (260, 90), (200, 185), (250, 270)
bone(*hip, *knee); bone(*knee, *ankle); bone(ankle[0], ankle[1], 200, 285, col='g', w=6)
f.text(270, 140, 'thigh', size=11, fill='g'); f.text(240, 232, 'shin', size=11, fill='g')
f.circle(250, 275, 26, stroke='acc', sw=2.2)
f.text(290, 282, 'foot_ik (control)', size=11.5, fill='acc')
f.circle(90, 185, 9, fill='b', stroke='b', op=.6)
f.text(70, 210, 'knee_pole', size=11.5, fill='b')
f.line(190, 185, 104, 185, stroke='b', sw=1.4, dash='4 3', arrow=True)
f.text(300, 100, 'IK on the shin,', size=11, fill='mute', mono=False)
f.text(300, 116, 'chain length 2', size=11, fill='mute', mono=False)
f.rect(470, 45, 415, 270, fill='panel', stroke='line', r=8)
f.text(485, 68, 'FK or IK?', size=13, weight=700)
rows = [('FK (forward kinematics)', 'rotate each bone yourself, hip to toe', 'arms swinging, tails, waving'),
        ('IK (inverse kinematics)', 'place the end; the chain follows', 'feet planted on the ground, hands on a table')]
for i, (t, a, b) in enumerate(rows):
    y = 100 + i * 80
    f.text(485, y, t, size=12.5, weight=700, fill='acc' if i else 'g')
    f.text(485, y + 20, a, size=11.5, mono=False)
    f.text(485, y + 38, 'good for: ' + b, size=11, fill='mute', mono=False)
f.text(485, 280, 'Good rigs offer both, with a switch (Rigify, shot 7-4).', size=11, fill='mute', mono=False)
f.save('g3-ik')
