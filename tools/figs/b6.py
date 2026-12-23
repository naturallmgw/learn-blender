from svg import *
f = Fig(900, 360)
f.text(20, 28, 'A Bezier curve: points with handles. Give it depth and it becomes a tube', size=15, weight=700, mono=False)
f.rect(15, 46, 430, 295, fill='panel', stroke='line', r=8)
pts = [(60, 250), (200, 110), (360, 240)]
hs = [((20, 290), (100, 210)), ((130, 150), (270, 70)), ((310, 300), (410, 180))]
d = f'M {pts[0][0]} {pts[0][1]} C {hs[0][1][0]} {hs[0][1][1]}, {hs[1][0][0]} {hs[1][0][1]}, {pts[1][0]} {pts[1][1]} C {hs[1][1][0]} {hs[1][1][1]}, {hs[2][0][0]} {hs[2][0][1]}, {pts[2][0]} {pts[2][1]}'
f.path(d, stroke='ink', sw=2.5)
for p, (h1, h2) in zip(pts, hs):
    f.line(h1[0], h1[1], h2[0], h2[1], stroke='acc', sw=1.4)
    f.circle(h1[0], h1[1], 4, fill='acc', stroke='none'); f.circle(h2[0], h2[1], 4, fill='acc', stroke='none')
    f.rect(p[0] - 5, p[1] - 5, 10, 10, fill='ink', stroke='none', r=1)
f.note(150, 90, 'control point', size=14, fill='a'); f.note(260, 60, 'handle', size=14, fill='acc')
f.text(30, 320, 'V: handle type (Automatic, Vector, Aligned, Free)   E: extend', size=11, fill='mute')
# tube
f.rect(460, 46, 425, 295, fill='panel', stroke='line', r=8)
f.text(672, 70, 'Geometry > Bevel > Depth 0.1', size=13, anchor='middle', weight=700)
off = 440
d2 = f'M {pts[0][0]+off} {pts[0][1]} C {hs[0][1][0]+off} {hs[0][1][1]}, {hs[1][0][0]+off} {hs[1][0][1]}, {pts[1][0]+off} {pts[1][1]} C {hs[1][1][0]+off} {hs[1][1][1]}, {hs[2][0][0]+off} {hs[2][0][1]}, {pts[2][0]+off} {pts[2][1]}'
f.path(d2, stroke='b', sw=26); f.path(d2, stroke='bg', sw=18); f.path(d2, stroke='b', sw=18)
f.add(f'<path d="{d2}" fill="none" stroke="var(--bg)" stroke-width="4" stroke-opacity=".35" transform="translate(-3 -4)"/>')
f.text(672, 320, 'Resolution sets smoothness; Fill Caps closes the ends', size=11, anchor='middle', fill='mute')
f.save('b6-curves')
