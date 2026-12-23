from svg import *
f = Fig(900, 470)
f.text(20, 28, "Blender's default screen: one window cut into areas, each showing an editor", size=15, weight=700, mono=False)
# top bar
f.rect(20, 44, 860, 30, fill='panel', stroke='line', r=4)
f.text(32, 64, 'File  Edit  Render  Window  Help', size=12)
for i, t in enumerate(['Layout', 'Modeling', 'Sculpting', 'UV Editing', 'Shading', 'Animation', '…']):
    f.rect(300 + i * 74, 49, 70, 20, fill='acc' if i == 0 else 'none', stroke='line', r=4, op=.35 if i == 0 else 1)
    f.text(335 + i * 74, 63, t, size=10.5, anchor='middle')
# viewport
f.rect(20, 80, 620, 290, fill='bg', stroke='a', r=4, sw=2)
f.rect(20, 80, 620, 24, fill='panel', stroke='line', r=4)
f.text(30, 96, 'Object Mode ▾   View  Select  Add  Object        Global ▾   Viewport Shading', size=11)
f.rect(26, 112, 30, 170, fill='panel', stroke='line', r=4)
for i in range(7): f.rect(31, 118 + i * 23, 20, 18, fill='none', stroke='mute', r=3, sw=1)
f.rect(520, 112, 114, 150, fill='panel', stroke='line', r=4)
f.lines(528, 130, ['Item  Tool  View', 'Location', ' X  0 m', ' Y  0 m', ' Z  0 m', 'Rotation …'], size=10.5)
f.mesh(CUBE_V, CUBE_F, 330, 230, scale=48, col='mute', hi=(1,), hicol='acc')
f.axes(80, 345, n=26)
f.note(70, 140, 'Toolbar (T)', size=15, fill='a')
f.note(420, 290, 'Sidebar (N) →', size=15, fill='a')
f.note(210, 160, '3D Viewport', size=18, fill='a')
# outliner and properties
f.rect(646, 80, 234, 110, fill='panel', stroke='b', r=4, sw=2)
f.lines(656, 100, ['Outliner', '▾ Scene Collection', '  ▾ Collection', '     ◦ Camera', '     ◦ Cube', '     ◦ Light'], size=11)
f.rect(646, 196, 234, 174, fill='panel', stroke='c', r=4, sw=2)
f.text(656, 216, 'Properties', size=11, weight=700)
for i, col in enumerate(['mute', 'mute', 'mute', 'acc', 'mute', 'mute', 'mute']):
    f.rect(652, 226 + i * 19, 16, 15, fill=col, stroke='none', r=3, op=.6)
f.lines(678, 240, ['Render, Output, View Layer,', 'Scene, World, Object,', 'Modifiers, Physics,', 'Constraints, Data,', 'Material … tabs down', 'the left edge'], size=10.5, fill='mute')
# timeline + status
f.rect(20, 376, 860, 48, fill='panel', stroke='d', r=4, sw=2)
f.text(30, 394, 'Timeline   |◀  ▶|    Start 1   End 250', size=11)
f.line(30, 410, 870, 410, stroke='line')
for i in range(0, 26): f.line(30 + i * 33.6, 406, 30 + i * 33.6, 414, stroke='mute', sw=1)
f.rect(20, 430, 860, 22, fill='panel', stroke='line', r=4)
f.text(30, 445, 'Status bar: what the mouse buttons do right now · scene statistics · version', size=10.5, fill='mute')
f.save('a1-screen')
