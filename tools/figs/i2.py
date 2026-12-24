from svg import *
import math
f = Fig(900, 320)
f.text(20, 28, 'Cloth: a mesh that bends but doesn\'t stretch much, pinned where it\'s held', size=15, weight=700, mono=False)
# flag
px = 110
f.line(px, 60, px, 290, stroke='ink', sw=4)
rows = 7
for r in range(rows + 1):
    y0 = 70 + r * 18
    d = 'M ' + ' L '.join(f'{px + i * 16:.1f} {y0 + 8 * math.sin(i * .55 + r * .2) * (i / 16) + i * 1.2:.1f}' for i in range(17))
    f.path(d, stroke='b', sw=1.2)
for i in range(17):
    pts = [(px + i * 16, 70 + r * 18 + 8 * math.sin(i * .55 + r * .2) * (i / 16) + i * 1.2) for r in range(rows + 1)]
    f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke='b', sw=1.2)
for r in range(rows + 1):
    f.circle(px, 70 + r * 18, 4, fill='acc', stroke='acc')
f.text(px - 8, 225, 'pinned', size=11, fill='acc', anchor='end')
f.text(px - 8, 240, 'vertices', size=11, fill='acc', anchor='end')
f.line(px + 60, 50, px + 200, 50, stroke='mute', sw=1.5, arrow=True)
f.text(px + 40, 54, 'wind', size=12, fill='mute', anchor='end')
f.text(270, 300, 'Flag: Pin Group + Wind force field', size=12, anchor='middle', mono=False)
# tablecloth
tx, ty = 690, 200
f.rect(tx - 110, ty, 220, 90, fill='d', stroke='d', r=2, op=.35)
d = f'M {tx-150} {ty+70} C {tx-150} {ty+20}, {tx-130} {ty-4}, {tx-110} {ty-4} L {tx+110} {ty-4} C {tx+130} {ty-4}, {tx+150} {ty+20}, {tx+150} {ty+75}'
f.path(d, stroke='h', sw=3)
for k in range(4):
    x = tx - 150 + k * 4
    f.path(f'M {x} {ty+70} q 6 8 12 0', stroke='h', sw=1.5)
f.text(tx, ty - 58, 'Tablecloth: falls under gravity,', size=12, anchor='middle', mono=False)
f.text(tx, 300, 'table has a Collision modifier; self-collision stops folds passing through', size=11, fill='mute', anchor='middle', mono=False)
f.text(tx, ty - 40, 'drapes over the table', size=12, anchor='middle', mono=False)
f.save('i2-cloth')
