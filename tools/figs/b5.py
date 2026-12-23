from svg import *
f = Fig(900, 380)
f.text(20, 28, 'The non-destructive hard-surface stack: cut with booleans, then bevel, then fix the shading', size=15, weight=700, mono=False)
yaw, pitch = 0.62, 0.45
# base + cutter
f.rect(15, 46, 260, 300, fill='panel', stroke='line', r=8); f.text(145, 70, 'Base box + cutter', size=13, anchor='middle', weight=700)
B = [(x * 1.2, y * .8, z * .6) for x, y, z in CUBE_V]
f.mesh(B, CUBE_F, 145, 210, 60, yaw, pitch, col='mute', wire='ink', sw=1.2)
C = [(x * .5 + .2, y * 1.2, z * .4 + .6) for x, y, z in CUBE_V]
P = [proj(v, 145, 210, 60, yaw, pitch) for v in C]
for fc in CUBE_F:
    f.poly([P[i][:2] for i in fc], fill='none', stroke='acc', sw=1.2, dash='4 3')
f.text(145, 320, 'cutter: Display As Wire,', size=11, anchor='middle', fill='mute'); f.text(145, 336, 'hidden from renders', size=11, anchor='middle', fill='mute')
# stack
f.rect(295, 46, 290, 300, fill='panel', stroke='line', r=8); f.text(440, 70, 'Modifier stack (top runs first)', size=13, anchor='middle', weight=700)
for i, (t, s, col) in enumerate([('Boolean', 'Difference · Exact · Object: cutter', 'f'), ('Bevel', 'Angle 30° · Width 0.02 · 3 seg · Harden', 'b'), ('Weighted Normal', 'Keep Sharp · Face Influence', 'e'), ('Triangulate (games only)', 'Keep Normals', 'mute')]):
    f.box(310, 90 + i * 62, 260, 50, t, col=col, size=13, sub=s)
    if i: f.arrow(440, 90 + i * 62 - 12, 440, 90 + i * 62, stroke='mute')
# result
f.rect(605, 46, 280, 300, fill='panel', stroke='line', r=8); f.text(745, 70, 'Result', size=13, anchor='middle', weight=700)
R = [(-1.2,-.8,-.6),(1.2,-.8,-.6),(1.2,.8,-.6),(-1.2,.8,-.6),(-1.2,-.8,.6),(1.2,-.8,.6),(1.2,.8,.6),(-1.2,.8,.6),
     (-.3,-.8,.6),(.7,-.8,.6),(.7,.8,.6),(-.3,.8,.6),(-.3,-.8,.2),(.7,-.8,.2),(.7,.8,.2),(-.3,.8,.2)]
RF = [[0,3,2,1],[3,0,4,7],[1,2,6,5],[4,8,11,7],[9,5,6,10],[12,13,14,15],[8,12,15,11],[13,9,10,14],[0,1,5,9,13,12,8,4],[2,3,7,11,15,14,10,6]]
f.mesh(R, RF, 745, 210, 60, yaw, pitch, col='a', wire='ink', sw=1.2)
f.text(745, 320, 'clean slot, rounded edges,', size=11, anchor='middle', fill='mute'); f.text(745, 336, 'flat faces shade flat', size=11, anchor='middle', fill='mute')
f.save('b5-hardsurface')
