from svg import *
import math
f = Fig(900, 330)
f.text(20, 28, 'In the Graph Editor a bounce is a curve: it should hit the ground in sharp points, not soft dips', size=15, weight=700, mono=False)
def panel(x, title, sub, col, bad):
    f.rect(x, 45, 425, 270, fill='panel', stroke='line', r=8)
    f.text(x + 15, 68, title, size=13, weight=700, fill=col)
    f.text(x + 15, 86, sub, size=11, fill='mute', mono=False)
    x0, y0, W, H = x + 30, 270, 370, 150
    f.line(x0, y0, x0 + W, y0, stroke='mute', sw=1)
    f.line(x0, y0, x0, y0 - H - 10, stroke='mute', sw=1)
    f.text(x0 - 6, y0 - H, 'Z', size=11, fill='mute', anchor='end')
    f.text(x0 + W, y0 + 18, 'frame', size=11, fill='mute', anchor='end')
    pts = []
    for i in range(0, 361):
        t = i / 360 * 3            # three bounces
        u = t % 1
        if bad:
            v = 0.5 + 0.5 * math.cos(2 * math.pi * u)     # smooth everywhere: eases into the ground
        else:
            v = 1 - (2 * u - 1) ** 2                       # parabola: sharp at the ground
            v = 1 - abs(2 * u - 1) ** 2 if False else (1 - (2 * ((u + 0.5) % 1) - 1) ** 2)
        pts.append((x0 + W * i / 360, y0 - H * v))
    f.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in pts), stroke=col, sw=2.4)
    for k in range(4):
        px = x0 + W * k / 3
        py = y0 - H * (1 if bad else 1) if False else None
    return x0, y0, W, H
panel(15, 'Default (Bezier, auto handles)', 'eases into and out of the ground: floaty, rubbery', 'h', True)
x0, y0, W, H = panel(460, 'Fixed: Vector handles at contact', 'falls fast into a sharp point, slows only at the top', 'e', False)
f.save('h2-curves')
