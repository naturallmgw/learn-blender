from svg import *
f = Fig(900, 330)
f.text(20, 28, 'The NLA editor: each track holds strips of actions; tracks higher up are applied on top', size=15, weight=700, mono=False)
x0, x1 = 190, 860
def frame_x(fr): return x0 + (fr - 1) * (x1 - x0) / 60
# frame ruler
for fr in (1, 13, 25, 37, 49, 61):
    f.line(frame_x(fr), 52, frame_x(fr), 280, stroke='mute', sw=.5, dash='2 4')
    f.text(frame_x(fr), 296, str(fr), size=11, fill='mute', anchor='middle')
f.text(x0 - 10, 296, 'frame', size=11, fill='mute', anchor='end')
rows = [('Lean layer', 'Add', [(1, 25, 'Lean', 'a')]),
        ('Jump', 'muted', [(1, 31, 'Jump', 'mute')]),
        ('Run', 'muted', [(1, 17, 'Run', 'mute')]),
        ('Walk', '', [(1, 25, 'Walk', 'e')]),
        ('Idle', 'muted', [(1, 49, 'Idle', 'mute')])]
y = 60
for name, note, strips in rows:
    f.rect(20, y, x1 - 20, 38, fill='none', stroke='line', r=4)
    f.text(32, y + 24, name, size=13, weight=700)
    if note: f.text(150, y + 24, note, size=11, fill='mute', anchor='end')
    for a, b, label, col in strips:
        f.rect(frame_x(a), y + 6, frame_x(b) - frame_x(a), 26, fill=col, op=.25 if col == 'mute' else .35, stroke=col, r=4)
        f.text(frame_x(a) + 8, y + 24, label + ('  (blend: Add)' if label == 'Lean' else ''), size=12)
    y += 44
f.text(450, 318, 'With the FBX exporter\'s All Actions option on, every action becomes its own clip in the engine', size=11, fill='mute', anchor='middle', mono=False)
f.save('h4-nla')
