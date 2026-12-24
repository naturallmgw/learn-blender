from svg import *
f = Fig(900, 330)
f.text(20, 28, 'An extension is a folder (zipped) with a manifest and Python that registers classes', size=15, weight=700, mono=False)
x, y = 30, 70
f.text(x, y, 'game_asset_exporter/', size=13, weight=700)
for i, (name, note) in enumerate((('blender_manifest.toml', 'id, version, name, type, permissions'), ('__init__.py', 'register() and unregister()'))):
    yy = y + 30 + i * 38
    f.path(f'M {x + 8} {yy - 20} V {yy - 4} H {x + 22}', stroke='line', sw=1.2)
    f.text(x + 28, yy, name, size=13)
    f.text(x + 28, yy + 15, note, size=10.5, fill='mute', mono=False)
f.text(x, 200, 'Inside __init__.py:', size=12, weight=700, mono=False)
for i, (cls, what, col) in enumerate((('PropertyGroup', 'settings saved in the file', 'b'), ('Operator', 'the action: bpy.ops.game_export.batch()', 'e'), ('Panel', 'buttons in the sidebar', 'k'))):
    f.rect(x, 212 + i * 34, 380, 28, fill=col, stroke=col, r=6, op=.15)
    f.text(x + 10, 231 + i * 34, cls, size=12, weight=700, fill=col)
    f.text(x + 130, 231 + i * 34, what, size=11.5, mono=False)
# panel mockup
px, py = 520, 70
f.rect(px, py, 340, 220, fill='panel', stroke='line', r=8)
f.rect(px, py, 340, 30, fill='line', stroke='line', r=8, op=.4)
f.poly([(px + 12, py + 11), (px + 22, py + 11), (px + 17, py + 18)], fill='ink', stroke='ink', sw=1)
f.text(px + 30, py + 20, 'Game Export', size=13, weight=700, mono=False)
rows = [('Folder', '//export/'), ('Engine', 'Unity'), ('Only SM_ names', '')]
for i, (k, v) in enumerate(rows):
    yy = py + 64 + i * 36
    f.text(px + 16, yy, k, size=12, mono=False)
    f.rect(px + 150, yy - 18, 170, 26, stroke='line', r=5)
    f.text(px + 160, yy, v, size=12)
    if k == 'Engine': f.poly([(px + 296, yy - 9), (px + 306, yy - 9), (px + 301, yy - 3)], fill='ink', stroke='ink', sw=1)
    if not v: f.rect(px + 160, yy - 13, 16, 16, fill='b', stroke='b', r=3, op=.8); f.path(f'M {px + 163} {yy - 5} l 4 4 l 7 -8', stroke='ink', sw=2)
f.rect(px + 16, py + 168, 304, 32, fill='e', stroke='e', r=6, op=.3)
f.text(px + 168, py + 189, 'Export Selected Assets', size=13, anchor='middle', weight=700, mono=False)
f.text(px + 170, py + 240, 'The panel, in the 3D viewport sidebar (N)', size=11, fill='mute', anchor='middle', mono=False)
f.save('k5-addon')
