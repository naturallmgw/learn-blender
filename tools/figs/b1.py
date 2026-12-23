from svg import *
f = Fig(900, 420)
f.text(20, 28, 'Edit Mode: pick vertices (1), edges (2) or faces (3), then extrude, inset, merge or delete', size=15, weight=700, mono=False)
yaw, pitch = 0.62, 0.5
def panel(x, title, key):
    f.rect(x, 50, 200, 200, fill='panel', stroke='line', r=8)
    f.text(x + 100, 74, f'{title}', size=13, anchor='middle', weight=700)
    f.text(x + 100, 236, f'press {key}', size=11.5, anchor='middle', fill='mute')
for i, (t, k) in enumerate([('Vertex', '1'), ('Edge', '2'), ('Face', '3')]):
    panel(20 + i * 215, t, k)
    P = f.mesh(CUBE_V, CUBE_F, 120 + i * 215, 155, 42, yaw, pitch, col='mute', wire='ink', sw=1.2)
    if i == 0:
        for j in (4, 5, 6, 7):
            x, y, _ = P[j]; f.add(f'<rect x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" fill="var(--acc)"/>')
    if i == 1:
        a, b = P[4], P[5]; f.line(a[0], a[1], b[0], b[1], stroke='acc', sw=4)
    if i == 2:
        f.poly([P[j][:2] for j in (4, 5, 6, 7)], fill='acc', stroke='acc', op=.55, sw=2)
# extrude + inset on the right
f.rect(670, 50, 210, 200, fill='panel', stroke='line', r=8)
f.text(775, 74, 'E: extrude the top', size=13, anchor='middle', weight=700)
V = CUBE_V + [(x * .55, y * .55, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(x * .55, y * .55, 2) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
F = [[0,3,2,1],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],
     [4,5,9,8],[5,6,10,9],[6,7,11,10],[7,4,8,11],
     [8,9,13,12],[9,10,14,13],[10,11,15,14],[11,8,12,15],[12,13,14,15]]
f.mesh(V, F, 775, 178, 26, yaw, pitch, col='mute', wire='ink', sw=1, hi=(13,), hicol='acc')
f.text(775, 236, 'I (inset) first, then E', size=11.5, anchor='middle', fill='mute')
rows = [('E', 'extrude'), ('I', 'inset faces'), ('M', 'merge vertices'), ('F', 'fill: new face or edge'), ('X', 'delete / dissolve menu'), ('O', 'proportional editing'), ('Alt+Z', 'X-ray: select through'), ('Tab', 'back to Object Mode')]
for i, (k, t) in enumerate(rows):
    x = 40 + (i % 4) * 215; y = 290 + (i // 4) * 50
    f.rect(x, y, 60, 30, fill='acc', stroke='acc', r=6, op=.25); f.text(x + 30, y + 20, k, size=13, anchor='middle', weight=700)
    f.text(x + 70, y + 20, t, size=12)
f.save('b1-editmode')
