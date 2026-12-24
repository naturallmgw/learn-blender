from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'Two constraints share the work: Follow Path moves the camera, Track To aims it', size=15, weight=700, mono=False)
cx, cy, rx, ry = 230, 185, 170, 95
f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c("f")}" stroke-width="2" stroke-dasharray="6 5"/>')
f.text(cx, cy + ry + 26, 'CameraPath (Bezier circle, 120 frames)', size=12, fill='f', anchor='middle')
f.circle(cx, cy, 16, fill='h', stroke='h', op=.5)
f.text(cx, cy + 4, 'subject', size=10, anchor='middle')
for i, a in enumerate((200, 260, 320, 20, 80)):
    t = math.radians(a)
    px, py = cx + rx * math.cos(t), cy + ry * math.sin(t)
    dx, dy = cx - px, cy - py
    d = math.hypot(dx, dy); dx, dy = dx / d, dy / d
    f.rect(px - 11, py - 8, 22, 16, fill='b', stroke='b', r=3, op=.6)
    f.line(px + dx * 14, py + dy * 14, px + dx * 50, py + dy * 50, stroke='ink', sw=1.4, arrow=True)
f.text(cx + rx * math.cos(math.radians(200)) - 8, cy + ry * math.sin(math.radians(200)) - 16, 'frame 1', size=11, fill='mute', anchor='end')
# right: child of
x0 = 520
f.text(x0, 70, 'Child Of: the hand picks up the cup', size=13, weight=700, mono=False)
f.line(x0, 270, 870, 270, stroke='mute', sw=1)
pts = [(560, 190), (650, 250), (650, 140), (800, 110)]
f.path('M ' + ' L '.join(f'{x} {y}' for x, y in pts), stroke='acc', sw=1.8, dash='5 4')
for (x, y), lab in zip(pts, ('frame 1', 'frame 20: grab', 'frame 40', 'frame 60')):
    f.circle(x, y, 5, fill='acc', stroke='acc')
    f.text(x + 10, y - 8, lab, size=11)
f.rect(638, 252, 24, 18, fill='d', stroke='d', r=3, op=.5)
f.rect(638, 146, 24, 18, fill='d', stroke='d', r=3, op=.5)
f.rect(788, 116, 24, 18, fill='d', stroke='d', r=3, op=.5)
f.text(x0, 298, 'Influence: 0 at frame 19, 1 at frame 20 (Constant keys)', size=11, fill='mute', mono=False)
f.text(x0, 316, 'The cup stays put until the grab, then travels with the hand', size=11, fill='mute', mono=False)
f.save('h5-camera')
