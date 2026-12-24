from svg import *
f = Fig(900, 350)
f.text(20, 28, 'One node group, different sliders: the building rebuilds itself', size=15, weight=700, mono=False)
def building(x, base, w, floors, wins, pitched, label):
    fh = 26
    h = floors * fh
    f.rect(x, base - h, w, h, fill='d', stroke='d', r=0, op=.3)
    step = w / wins
    for fl in range(floors):
        for i in range(wins):
            cx = x + step * (i + .5); cy = base - fh * (fl + .5)
            f.rect(cx - step * .22, cy - 7, step * .44, 14, fill='b', stroke='b', r=1, op=.7)
    if pitched:
        f.poly([(x - 8, base - h), (x + w + 8, base - h), (x + w / 2, base - h - 34)], fill='h', stroke='h', op=.6)
    else:
        f.rect(x - 6, base - h - 7, w + 12, 7, fill='h', stroke='h', r=0, op=.6)
    f.line(x - 20, base, x + w + 20, base, stroke='mute')
    for k, t in enumerate(label):
        f.text(x + w / 2, base + 20 + k * 15, t, size=11, fill='mute' if k else 'ink', anchor='middle', mono=False)
building(70, 280, 130, 4, 4, True, ['Floors 4, Windows 4', 'Pitched Roof on'])
building(330, 280, 190, 8, 6, False, ['Floors 8, Windows 6', 'Pitched Roof off (Switch)'])
building(640, 280, 100, 2, 2, True, ['Floors 2, Windows 2', 'Width 4'])
f.text(450, 340, 'Body: rectangle curve → Fill Curve → Extrude Mesh. Windows: a grid of points stood on the facade → Instance on Points.', size=11, fill='mute', anchor='middle', mono=False)
f.save('j4-building')
