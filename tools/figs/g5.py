from svg import *
f = Fig(900, 320)
f.text(20, 28, 'Shape keys store moved versions of a mesh; a value from 0 to 1 blends each one in', size=15, weight=700, mono=False)
def face(cx, cy, smile, blink, label):
    f.circle(cx, cy, 62, fill='k', stroke='k', op=.22, sw=1.8)
    for sx in (-1, 1):
        ex = cx + sx * 22
        f.add(f'<ellipse cx="{ex}" cy="{cy - 14}" rx="9" ry="{max(1, 9 * (1 - blink)):.1f}" fill="var(--ink)"/>')
        if blink > 0: f.line(ex - 11, cy - 14, ex + 11, cy - 14, stroke='ink', sw=2)
    y = cy + 24
    f.path(f'M {cx-28} {y - 14*smile:.1f} Q {cx} {y + 16*smile:.1f} {cx+28} {y - 14*smile:.1f}', stroke='ink', sw=2.5)
    f.text(cx, cy + 92, label, size=11.5, fill='mute', anchor='middle')
face(100, 130, 0, 0, 'Basis')
face(250, 130, 1, 0, 'Smile = 1')
face(400, 130, 0.5, 0.0, 'Smile = 0.5')
face(550, 130, 1, 1, 'Smile 1 + Blink 1')
f.rect(640, 50, 245, 250, fill='panel', stroke='line', r=8)
f.text(655, 74, 'Driven by sliders', size=13, weight=700)
for i, (n, v) in enumerate([('smile', 1.0), ('blink', 0.85)]):
    y = 108 + i * 54
    f.text(655, y, f'Face_Controls["{n}"]', size=11)
    f.rect(655, y + 10, 215, 10, fill='line', stroke='none', r=5)
    f.rect(655, y + 10, 215 * v, 10, fill='acc', stroke='none', r=5)
    f.text(870, y, f'{v:.2f}', size=11, fill='acc', anchor='end')
f.lines(655, 236, ['a driver reads each slider and', 'sets a shape key\'s value;', 'blink uses min(1, v × 1.2)'], size=11, mono=False)
f.save('g5-shapekeys')
