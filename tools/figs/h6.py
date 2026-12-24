from svg import *
import math
f = Fig(900, 320)
f.text(20, 28, 'Grease Pencil: strokes in 3D space, drawn by hand or made from geometry by Line Art', size=15, weight=700, mono=False)
def waver(cx, base, arm, col='ink', op=1, sw=2.4):
    s = 70
    def P(x, y): return (cx + x * s, base - y * s)
    hx, hy = P(0, 1.7)
    f.circle(hx, hy, .25 * s, fill='d' if op == 1 else 'none', stroke=col, sw=sw, op=op)
    for pts in ([(0, 1.45), (0, .8)], [(-.3, 0), (0, .8), (.3, 0)], [(0, 1.3), (-.45, .95)]):
        q = [P(*p) for p in pts]
        f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in q), stroke=col, sw=sw, op=op)
    a = math.radians(arm); e = (.35, 1.45)
    q = [P(0, 1.3), P(*e), P(e[0] + .4 * math.cos(a), e[1] + .4 * math.sin(a))]
    f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in q), stroke=col, sw=sw, op=op)
# left: onion skin
waver(150, 270, 60, col='b', op=.45, sw=1.6)
waver(150, 270, 100)
f.text(150, 298, 'frame 5, with the frame-1 drawing as a ghost', size=11, fill='mute', anchor='middle', mono=False)
# middle: frames row
x = 300
for fr, arm in ((1, 60), (5, 100), (9, 60)):
    f.rect(x, 70, 80, 30, fill='e' if fr == 5 else 'none', stroke='e', r=4, op=.35 if fr == 5 else 1)
    f.text(x + 40, 90, f'frame {fr}', size=12, anchor='middle')
    x += 90
f.text(430, 125, 'one drawing every 4 frames ("on fours");', size=11, fill='mute', anchor='middle', mono=False)
f.text(430, 142, 'each holds until the next', size=11, fill='mute', anchor='middle', mono=False)
f.text(430, 200, 'Layers: Ink, Colour, Background', size=12, anchor='middle')
f.text(430, 220, 'Materials: stroke and/or fill', size=12, anchor='middle')
# right: line art
import json
cx, cy = 745, 185
pts = [(-70,-60),(70,-60),(70,60),(-70,60)]
f.poly([(cx + x, cy + y) for x, y in pts], stroke='ink', sw=2.4)
f.poly([(cx - 70, cy - 60), (cx - 30, cy - 95), (cx + 110, cy - 95), (cx + 70, cy - 60)], stroke='ink', sw=2.4)
f.poly([(cx + 70, cy - 60), (cx + 110, cy - 95), (cx + 110, cy + 25), (cx + 70, cy + 60)], stroke='ink', sw=2.4)
f.text(cx + 20, 298, 'Line Art: outlines and edges of a 3D cube', size=11, fill='mute', anchor='middle', mono=False)
f.save('h6-gpencil')
