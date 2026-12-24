from svg import *
import math
f = Fig(900, 352)
f.text(20, 28, 'The four poses of a step; the next step is the same with left and right swapped', size=15, weight=700, mono=False)
L1 = L2 = 62
def leg(hip, foot, col):
    dx, dy = foot[0] - hip[0], foot[1] - hip[1]
    d = min(math.hypot(dx, dy), L1 + L2 - 0.5)
    a = math.atan2(dy, dx)
    k = math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))
    c1 = (hip[0] + L1 * math.cos(a - k), hip[1] + L1 * math.sin(a - k))
    c2 = (hip[0] + L1 * math.cos(a + k), hip[1] + L1 * math.sin(a + k))
    knee = min(c1, c2)                       # the knee bends forward: the character faces left
    f.path(f'M {hip[0]} {hip[1]} L {knee[0]:.1f} {knee[1]:.1f} L {foot[0]:.1f} {foot[1]:.1f} L {foot[0]-16:.1f} {foot[1]:.1f}', stroke=col, sw=3.2)
def figure(cx, drop, green, blue, name, frame):
    g = 270
    hip = (cx, g - 118 + drop)
    f.line(cx - 90, g, cx + 90, g, stroke='mute', sw=1)
    f.line(cx - 90, g - 118, cx + 90, g - 118, stroke='mute', sw=.8, dash='3 3')
    f.line(cx, hip[1], cx - 4, hip[1] - 62, stroke='ink', sw=2.5)
    f.circle(cx - 6, hip[1] - 76, 13, stroke='ink', sw=2)
    leg(hip, (cx + blue[0], g - blue[1]), 'b')
    leg(hip, (cx + green[0], g - green[1]), 'e')
    f.text(cx, g + 24, name, size=13, weight=700, anchor='middle')
    f.text(cx, g + 42, f'frame {frame}', size=11, fill='mute', anchor='middle')
figure(115, 4, (-55, 0), (50, 4), 'Contact', 1)
figure(335, 12, (-25, 0), (48, 14), 'Down', 4)
figure(555, 0, (2, 0), (-8, 30), 'Passing', 7)
figure(775, -6, (36, 8), (-42, 14), 'Up', 10)
f.text(450, 343, 'green: the leg in front at contact   blue: the other leg   dashed: hip height at passing', size=11, fill='mute', anchor='middle', mono=False)
f.save('h3-walk')
