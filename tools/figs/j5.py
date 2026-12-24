from svg import *
f = Fig(900, 330)
f.text(20, 28, 'Three zones: Simulation remembers last frame, Repeat loops now, For Each works one element at a time', size=15, weight=700, mono=False)
def zone(x, y, w, h, title, col):
    f.rect(x, y, w, h, fill=col, stroke=col, r=10, op=.10)
    f.rect(x, y, w, h, stroke=col, r=10, sw=1.4)
    f.text(x + 12, y + 20, title, size=13, weight=700, fill=col)
zone(20, 50, 270, 200, 'Simulation zone', 'a')
f.text(34, 88, 'state: Geometry (+ any values)', size=11)
f.text(34, 108, 'each frame: state + Delta Time × rate', size=11)
for k, (x, h) in enumerate(((60, 6), (130, 18), (200, 34))):
    f.rect(x, 225 - h, 50, h, fill='d', stroke='d', r=2, op=.6)
    f.line(x - 6, 225, x + 56, 225, stroke='mute')
    f.text(x + 25, 240, ['frame 1', 'frame 25', 'frame 49'][k], size=10, fill='mute', anchor='middle')
f.text(155, 278, 'Needs playing in order; bake to keep', size=11, fill='mute', anchor='middle', mono=False)
zone(315, 50, 270, 200, 'Repeat zone', 'g')
f.text(329, 88, 'state: Geometry + Tip selection', size=11)
f.text(329, 108, 'Iterations: 12, all in one evaluation', size=11)
pts = [(450, 235)]
import math
for i in range(1, 13):
    pts.append((450 + 18 * math.sin(i * .7), 235 - i * 9.5))
for i in range(12):
    (x1, y1), (x2, y2) = pts[i], pts[i + 1]
    f.line(x1, y1, x2, y2, stroke='g', sw=9 * .92 ** i)
f.text(450, 278, 'Extrude the tip, again and again', size=11, fill='mute', anchor='middle', mono=False)
zone(610, 50, 270, 200, 'For Each Element zone', 'b')
f.text(624, 88, 'one run per point (or face...)', size=11)
f.text(624, 108, 'Index and Element of this one', size=11)
for k in range(4):
    cx = 660 + k * 58
    f.circle(cx, 190, 20, fill='b', stroke='b', op=.25)
    for r in range(1, k + 3):
        yy = 190 - 20 + r * 40 / (k + 3)
        hw = (400 - (yy - 190) ** 2) ** .5
        f.line(cx - hw, yy, cx + hw, yy, stroke='b', sw=.8)
    f.text(cx, 228, f'index {k}', size=10, fill='mute', anchor='middle')
f.text(745, 278, 'Generates different geometry for each', size=11, fill='mute', anchor='middle', mono=False)
f.text(450, 318, 'Each zone is a pair of nodes; whatever sits between them runs per frame, per iteration or per element', size=11, fill='mute', anchor='middle', mono=False)
f.save('j5-zones')
