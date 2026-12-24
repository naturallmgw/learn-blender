from svg import *
f = Fig(900, 320)
f.text(20, 28, 'A bone has a head, a tail and a roll; a chain of bones is a skeleton', size=15, weight=700, mono=False)
def bone(x1, y1, x2, y2, col='g', w=14):
    import math
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    m = (x1 + ux * L * 0.18, y1 + uy * L * 0.18)
    pts = [(x1, y1), (m[0] + px * w, m[1] + py * w), (x2, y2), (m[0] - px * w, m[1] - py * w)]
    f.poly(pts, fill=col, stroke=col, op=.25, sw=1.6)
    f.circle(x1, y1, 6, fill='panel', stroke=col, sw=1.6); f.circle(x2, y2, 4, fill='panel', stroke=col, sw=1.6)
f.rect(15, 45, 330, 260, fill='panel', stroke='line', r=8)
f.text(30, 68, 'One bone', size=13, weight=700)
bone(70, 200, 290, 130, col='g', w=20)
f.text(55, 230, 'head (pivot)', size=11.5, fill='g')
f.text(250, 118, 'tail', size=11.5, fill='g')
f.add('<path d="M 175 120 A 40 18 0 1 1 210 190" fill="none" stroke="var(--acc)" stroke-width="1.6" marker-end="url(#ah)"/>')
f.text(40, 105, 'roll: spin around its own length', size=11, fill='acc', mono=False)
f.text(30, 290, 'It rotates around its head, like a joint.', size=11, fill='mute', mono=False)
f.rect(360, 45, 525, 260, fill='panel', stroke='line', r=8)
f.text(375, 68, 'Arms named .L and .R, made with Symmetrize', size=13, weight=700)
cx = 622
f.line(cx, 85, cx, 245, stroke='mute', dash='4 4')
f.text(cx + 6, 98, 'X = 0', size=10.5, fill='mute')
chain = [(0, 175), (95, 175), (175, 175), (210, 175)]
labels = ['upper_arm', 'forearm', 'hand']
for side, sgn, col in (('L', 1, 'g'), ('R', -1, 'b')):
    for i in range(3):
        x1, y1 = cx + sgn * (20 + chain[i][0]), chain[i][1]
        x2, y2 = cx + sgn * (20 + chain[i + 1][0]), chain[i + 1][1]
        bone(x1, y1, x2, y2, col=col, w=11)
        f.text((x1 + x2) / 2, 210 + (i % 2) * 16, f'{labels[i]}.{side}', size=10.5, fill=col, anchor='middle')
f.text(375, 270, 'Name the left side .L, select it, Armature > Symmetrize: the right side', size=11, fill='mute', mono=False)
f.text(375, 288, 'appears with .R names, and poses can be copied and mirrored.', size=11, fill='mute', mono=False)
f.save('g1-bones')
