from svg import *
f = Fig(900, 420)
f.text(20, 28, 'Objects point at data. Shift+D copies the data too; Alt+D shares it', size=15, weight=700, mono=False)
# outliner
f.rect(20, 50, 300, 350, fill='panel', stroke='line', r=8)
f.text(34, 72, 'Outliner', size=12, weight=700)
rows = [(0, '▾ Scene Collection', 'ink'), (1, '▾ Furniture', 'a'), (2, '◦ Table', 'ink'), (2, '◦ Chair', 'ink'), (2, '◦ Chair.001  (Alt+D)', 'ink'), (2, '◦ Chair.002  (Alt+D)', 'ink'), (2, '◦ Stool      (Shift+D)', 'ink'),
        (1, '▾ Lights', 'b'), (2, '◦ Lamp', 'ink'), (1, '▸ Cutters   (excluded ☐)', 'mute'), (1, '◦ Camera', 'ink')]
for i, (ind, t, col) in enumerate(rows):
    f.text(34 + ind * 16, 100 + i * 25, t, size=12, fill=col)
f.note(40, 385, 'tick = include in view layer', size=14, fill='a')
# objects -> data
objs = [('Chair', 90), ('Chair.001', 150), ('Chair.002', 210), ('Stool', 300)]
for name, y in objs:
    f.box(380, y, 150, 40, name, col='a', size=12.5, sub='object')
f.box(660, 140, 190, 60, 'Mesh "Chair"', col='e', size=13, sub='3 users')
f.box(660, 290, 190, 60, 'Mesh "Chair.003"', col='e', size=13, sub='1 user (its own copy)')
for name, y in objs[:3]:
    f.arrow(530, y + 20, 658, 170, stroke='e')
f.arrow(530, 320, 658, 320, stroke='e')
f.note(560, 255, 'edit one chair in Edit Mode:', size=14, fill='acc')
f.note(560, 272, 'all three change', size=14, fill='acc')
f.text(380, 385, 'Object: location, rotation, scale, modifiers, parent', size=11, fill='mute')
f.text(380, 402, 'Mesh data: vertices, edges, faces, UVs, materials (by default)', size=11, fill='mute')
f.save('a4-data')
