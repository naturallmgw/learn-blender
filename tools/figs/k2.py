from svg import *
f = Fig(900, 320)
f.text(20, 28, 'Blender is Z-up and right-handed; Unity is Y-up and left-handed. The exporter converts.', size=15, weight=700, mono=False)
def axes(cx, cy, up, fwd, right, title, fdir):
    f.text(cx, 64, title, size=14, weight=700, anchor='middle')
    for (dx, dy), (lab, col), (lx, ly) in (((0, -90), up, (0, -104)), (fdir, fwd, (fdir[0] * 1.3, fdir[1] * 1.3 + 4)), ((70, 0), right, (60, -14))):
        f.line(cx, cy, cx + dx, cy + dy, stroke=col, sw=3, arrow=True)
        f.text(cx + lx, cy + ly, lab, size=13, fill=col, anchor='middle', weight=700)
axes(140, 210, ('Z up', 'z'), ('−Y forward', 'y'), ('X right', 'x'), 'Blender', (-55, 45))
axes(730, 210, ('Y up', 'y'), ('Z forward', 'z'), ('X right', 'x'), 'Unity', (50, -40))
x0 = 330
f.rect(x0, 80, 240, 190, fill='panel', stroke='line', r=8)
f.text(x0 + 14, 104, 'FBX export for Unity', size=13, weight=700, mono=False)
rows = ['Apply Scalings: FBX All', 'Forward: −Z   Up: Y', 'Apply Transform: on', 'Apply Modifiers: on', 'Add Leaf Bones: off', 'Bake Animation: on, All Actions']
for i, r in enumerate(rows):
    f.text(x0 + 14, 132 + i * 22, r, size=12)
f.line(260, 200, 320, 200, stroke='mute', sw=2, arrow=True)
f.line(580, 200, 640, 200, stroke='mute', sw=2, arrow=True)
f.text(450, 302, 'Result in Unity: scale 1, rotation 0, the crate standing on its base, clips named Robot|Wave', size=11, fill='mute', anchor='middle', mono=False)
f.save('k2-unity')
