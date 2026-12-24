from svg import *
import math
f = Fig(900, 340)
f.text(20, 28, 'Three-point lighting from above, and the four light types', size=15, weight=700, mono=False)
f.rect(15, 45, 430, 280, fill='panel', stroke='line', r=8)
cx, cy = 230, 160
f.circle(cx, cy, 26, fill='e', stroke='e', op=.3)
f.text(cx, cy + 4, 'subject', size=10.5, anchor='middle')
def lamp(ang, dist, name, sub, power, col):
    x, y = cx + dist * math.cos(math.radians(ang)), cy - dist * math.sin(math.radians(ang))
    f.circle(x, y, 13, fill=col, stroke=col, op=.85)
    f.line(x, y, cx + 30 * math.cos(math.radians(ang)), cy - 30 * math.sin(math.radians(ang)), stroke=col, sw=1.6, arrow=True, dash='5 3')
    f.text(x, y - 20, name, size=12, weight=700, anchor='middle', fill=col)
    f.text(x + (0 if ang == 90 else (-0 if ang > 90 else 0)), y + 30, sub, size=10.5, anchor='middle', fill='mute', mono=False)
lamp(205, 150, 'Key', 'strongest, 45° to the side', '', 'acc')
lamp(340, 150, 'Fill', 'weaker, softens shadows', '', 'b')
lamp(90, 80, 'Rim', 'behind, outlines', '', 'h')
f.rect(cx - 16, 292, 32, 20, fill='ink', stroke='none', r=3, op=.7)
f.poly([(cx - 10, 292), (cx + 10, 292), (cx, 282)], fill='ink', stroke='none', op=.7)
f.text(cx + 26, 305, 'camera', size=11, fill='mute')
f.rect(460, 45, 425, 280, fill='panel', stroke='line', r=8)
f.text(475, 68, 'Light types', size=13, weight=700)
rows = [('Point', 'shines in all directions from a point', 'bulbs, candles; watts, Radius softens'),
        ('Sun', 'parallel rays from far away', 'daylight; strength in W/m², Angle softens'),
        ('Spot', 'a cone', 'torches, stage lights; Spot Size, Blend'),
        ('Area', 'a glowing rectangle or disc', 'windows, softboxes; Size softens')]
for i, (n, a, b) in enumerate(rows):
    y = 92 + i * 56
    f.text(475, y + 6, n, size=13, weight=700, fill='acc')
    f.text(540, y + 6, a, size=11.5, mono=False)
    f.text(540, y + 24, b, size=11, fill='mute', mono=False)
f.text(475, 312, 'Bigger light = softer shadow; further light = harder.', size=11, fill='mute', mono=False)
f.save('f1-lights')
