from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'Focal length sets how much you see; f-stop sets how much is sharp', size=15, weight=700, mono=False)
f.rect(15, 45, 430, 270, fill='panel', stroke='line', r=8)
f.text(30, 68, 'Field of view (36 mm sensor)', size=13, weight=700)
cx, cy = 230, 290
for lens, col, lab, L in [(24, 'e', '24 mm: 74°', 150), (50, 'b', '50 mm: 40°', 185), (85, 'acc', '85 mm: 24°', 215)]:
    half = math.atan(18 / lens)
    pts = [(cx, cy), (cx - L * math.sin(half), cy - L * math.cos(half)), (cx + L * math.sin(half), cy - L * math.cos(half))]
    f.poly(pts, fill=col, stroke=col, op=.12, sw=1.5)
    f.text(cx + L * math.sin(half) + 8, cy - L * math.cos(half) + 4, lab, size=11.5, fill=col)
f.rect(cx - 12, cy - 6, 24, 14, fill='ink', stroke='none', r=3)
f.text(30, 306 - 0, 'wide: more scene, more distortion; long: flatter, closer-looking', size=11, fill='mute', mono=False)
f.rect(460, 45, 425, 270, fill='panel', stroke='line', r=8)
f.text(475, 68, 'Depth of field', size=13, weight=700)
y = 165
f.rect(490, y - 10, 24, 20, fill='ink', stroke='none', r=3)
f.line(514, y, 870, y, stroke='mute', sw=1, dash='4 4')
f.rect(640, y - 55, 70, 110, fill='e', stroke='none', r=0, op=.14)
f.line(675, y - 62, 675, y + 62, stroke='e', sw=2)
f.text(675, y - 70, 'focus distance', size=11, fill='e', anchor='middle')
f.text(675, y + 78, 'sharp zone', size=11, fill='e', anchor='middle')
for x, r, lab in [(580, 7, 'blurred'), (675, 2.5, ''), (800, 9, 'blurred')]:
    f.circle(x, y, r, fill='acc', stroke='none', op=.7 if r < 5 else .35)
    if lab: f.text(x, y + 30, lab, size=11, fill='mute', anchor='middle')
f.text(475, 290, 'f/1.4 to f/2.8: thin sharp zone, creamy background', size=11, fill='mute', mono=False)
f.text(475, 306, 'f/8 to f/16: almost everything sharp', size=11, fill='mute', mono=False)
f.save('f2-camera')
