from svg import *
f = Fig(900, 400)
f.text(20, 28, 'Every object has an origin; G, R and S move, turn and size it, locked to an axis if you type one', size=15, weight=700, mono=False)
yaw, pitch = 0.6, 0.45
# ghost cube at start, solid cube after G X 2
V0 = [(x * .6 - 2.2, y * .6, z * .6 + .6) for x, y, z in CUBE_V]
V1 = [(x * .6 + 0.8, y * .6, z * .6 + .6) for x, y, z in CUBE_V]
f.mesh(V0, CUBE_F, 300, 250, 60, yaw, pitch, col='mute', wire='mute', sw=1)
f.mesh(V1, CUBE_F, 300, 250, 60, yaw, pitch, col='a', wire='acc', sw=1.6)
# floor grid lines
for g in range(-4, 5):
    a = proj((g, -3, 0), 300, 250, 60, yaw, pitch); b = proj((g, 3, 0), 300, 250, 60, yaw, pitch)
    f.line(a[0], a[1], b[0], b[1], stroke='line', sw=.6)
for g in range(-3, 4):
    a = proj((-4, g, 0), 300, 250, 60, yaw, pitch); b = proj((4, g, 0), 300, 250, 60, yaw, pitch)
    f.line(a[0], a[1], b[0], b[1], stroke='line', sw=.6)
xa = proj((-4.4, 0, 0), 300, 250, 60, yaw, pitch); xb = proj((4.4, 0, 0), 300, 250, 60, yaw, pitch)
f.line(xa[0], xa[1], xb[0], xb[1], stroke='x', sw=1.6)
o0 = proj((-2.2, 0, .6), 300, 250, 60, yaw, pitch); o1 = proj((0.8, 0, .6), 300, 250, 60, yaw, pitch)
f.arrow(o0[0], o0[1], o1[0] - 6, o1[1] - 2, stroke='x', sw=2.2)
f.circle(o1[0], o1[1], 4, fill='acc', stroke='ink', sw=1)
f.note(o1[0] + 8, o1[1] - 30, 'origin', size=15, fill='acc')
f.text(o0[0] - 40, o0[1] - 70, 'G  X  3  Enter', size=15, weight=700, fill='x')
# 3D cursor
cx, cy, _ = proj((0, 0, 0), 300, 250, 60, yaw, pitch)
f.circle(cx, cy, 11, fill='none', stroke='x', sw=2.5); f.circle(cx, cy, 11, fill='none', stroke='ink', sw=1.2)
f.line(cx - 18, cy, cx - 6, cy, stroke='ink'); f.line(cx + 6, cy, cx + 18, cy, stroke='ink'); f.line(cx, cy - 18, cx, cy - 6, stroke='ink'); f.line(cx, cy + 6, cx, cy + 18, stroke='ink')
f.note(cx - 110, cy + 48, '3D cursor at the world origin', size=15, fill='a')
f.axes(60, 360, n=28, yaw=yaw, pitch=pitch)
# key panel
f.rect(590, 60, 300, 300, fill='panel', stroke='line', r=8)
rows = [('G', 'grab (move)'), ('R', 'rotate'), ('S', 'scale'), ('then X / Y / Z', 'lock to that axis'), ('then Shift + Z', 'move in X and Y only'), ('then type 3', 'exact amount'), ('Enter / click', 'confirm'), ('Esc / right-click', 'cancel'), ('Alt + G / R / S', 'clear (reset)'), ('Ctrl + A', 'apply to the mesh'), ('Shift + S', 'snap pie: cursor, selection')]
for i, (k, t) in enumerate(rows):
    f.text(606, 88 + i * 25, k, size=12, weight=700, fill='acc')
    f.text(728, 88 + i * 25, t, size=11, fill='ink')
f.save('a3-transforms')
