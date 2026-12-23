from svg import *
f = Fig(900, 400)
f.text(20, 28, 'Measure the real thing, set the image to scale, model over it, check with the Measure tool', size=15, weight=700, mono=False)
s = 3.0  # px per cm
def chair_front(x0, y0):
    w = 42 * s
    f.rect(x0, y0 - 45 * s, w, 4 * s, fill='a', stroke='ink', r=2, op=.3)           # seat
    f.rect(x0, y0 - 45 * s, 3 * s, 45 * s, fill='a', stroke='ink', r=1, op=.3)       # legs
    f.rect(x0 + w - 3 * s, y0 - 45 * s, 3 * s, 45 * s, fill='a', stroke='ink', r=1, op=.3)
    f.rect(x0 + 3 * s, y0 - 85 * s, w - 6 * s, 30 * s, fill='a', stroke='ink', r=2, op=.15)
    f.rect(x0, y0 - 85 * s, 3 * s, 40 * s, fill='a', stroke='ink', r=1, op=.3); f.rect(x0 + w - 3 * s, y0 - 85 * s, 3 * s, 40 * s, fill='a', stroke='ink', r=1, op=.3)
    return w
gy = 360
f.rect(30, 50, 300, 330, fill='panel', stroke='line', r=8, dash='5 4'); f.note(40, 70, 'front.jpg (Numpad 1)', size=14, fill='mute')
w = chair_front(110, gy)
f.dim(110, gy + 12, 110 + w, gy + 12, '42 cm', off=20)
f.dim(90, gy, 90, gy - 45 * s, '45', off=0); f.dim(270, gy, 270, gy - 85 * s, '85 cm')
f.line(30, gy, 330, gy, stroke='ink', sw=1.5)
f.rect(360, 50, 260, 330, fill='panel', stroke='line', r=8, dash='5 4'); f.note(370, 70, 'side.jpg (Numpad 3)', size=14, fill='mute')
d = 40 * s; x0 = 420
f.rect(x0, gy - 45 * s, d, 4 * s, fill='a', stroke='ink', r=2, op=.3)
f.rect(x0, gy - 45 * s, 3 * s, 45 * s, fill='a', stroke='ink', op=.3, r=1); f.rect(x0 + d - 3 * s, gy - 45 * s, 3 * s, 45 * s, fill='a', stroke='ink', op=.3, r=1)
f.path(f'M {x0+d-3*s} {gy-45*s} L {x0+d+4*s} {gy-85*s} L {x0+d+7*s} {gy-85*s} L {x0+d} {gy-45*s} Z', fill='a', stroke='ink', op=.3)
f.dim(x0, gy + 12, x0 + d, gy + 12, '40 cm', off=20)
f.line(360, gy, 620, gy, stroke='ink', sw=1.5)
f.rect(645, 50, 240, 330, fill='panel', stroke='line', r=8)
f.lines(660, 82, ['Scene > Units: Metric,', 'Length: Centimeters', '', 'Sidebar (N) > Item >', 'Dimensions: 42 × 40 × 85 cm', '', 'Measure tool (Toolbar):', 'drag between two points;', 'Ctrl snaps to vertices', '', 'Snap: Increment 1 cm', 'Absolute Grid Snap'], size=11.5)
f.save('b7-scale')
