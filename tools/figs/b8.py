from svg import *
f = Fig(900, 330)
f.text(20, 28, 'Check the set as silhouettes: each prop should read at a glance, and sizes should agree', size=15, weight=700, mono=False)
g = 290; s = 2.0   # px per cm
f.line(20, g, 880, g, stroke='ink', sw=1.5)
def sil(pts, x0, label, h):
    f.poly([(x0 + x * s, g - y * s) for x, y in pts], fill='ink', stroke='ink', op=.85)
    f.text(x0 + (max(p[0] for p in pts) * s) / 2, g + 22, label, size=12, anchor='middle', weight=700)
    f.text(x0 + (max(p[0] for p in pts) * s) / 2, g + 38, h, size=11, anchor='middle', fill='mute')
# barrel (bulge)
sil([(4, 0), (0, 30), (2, 60), (6, 90), (54, 90), (58, 60), (60, 30), (56, 0)], 40, 'Barrel', '90 cm')
# table
sil([(0, 72), (0, 76), (120, 76), (120, 72), (112, 72), (112, 0), (106, 0), (106, 72), (14, 72), (14, 0), (8, 0), (8, 72)], 200, 'Table', '76 cm')
# stool
sil([(0, 44), (0, 48), (36, 48), (36, 44), (32, 44), (34, 0), (30, 0), (28, 44), (8, 44), (6, 0), (2, 0), (4, 44)], 480, 'Stool', '48 cm')
# lantern
sil([(6, 0), (6, 4), (2, 4), (2, 26), (6, 30), (8, 34), (10, 40), (12, 34), (14, 30), (18, 26), (18, 4), (14, 4), (14, 0)], 600, 'Lantern', '40 cm')
# mug
sil([(0, 0), (0, 12), (10, 12), (10, 10), (13, 10), (14, 6), (13, 3), (10, 3), (10, 0)], 700, 'Mug', '12 cm')
f.note(560, 80, 'same bevel width, same chunky', size=14, fill='acc'); f.note(560, 98, 'proportions, one palette', size=14, fill='acc')
f.save('b8-propset')
