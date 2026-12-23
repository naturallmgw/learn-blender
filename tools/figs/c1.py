from svg import *
import math
f = Fig(900, 360)
f.text(20, 28, 'The stack runs top to bottom; the same two modifiers in another order give another result', size=15, weight=700, mono=False)
def stack(x, y, items, title):
    f.rect(x, y, 230, 40 + 48 * len(items), fill='panel', stroke='line', r=8)
    f.text(x + 14, y + 24, title, size=12.5, weight=700)
    for i, (t, sub, col) in enumerate(items):
        f.box(x + 12, y + 36 + i * 48, 206, 40, t, col=col, size=12.5, sub=sub)
stack(15, 50, [('Array', 'Count 12, Relative Offset X 1.1', 'c'), ('Curve', 'Curve: the path, Deform Axis X', 'b')], 'Order A')
stack(15, 210, [('Curve', 'Curve: the path, Deform Axis X', 'b'), ('Array', 'Count 12, Relative Offset X 1.1', 'c')], 'Order B')
# result A: links follow an arc
cx, cy, R = 470, 260, 150
for i in range(12):
    a = math.pi + i * math.pi / 11
    x, y = cx + R * math.cos(a), cy + R * math.sin(a) * 0.9
    f.add(f'<rect x="{x-11:.1f}" y="{y-6:.1f}" width="22" height="12" rx="6" fill="none" stroke="var(--c)" stroke-width="3" transform="rotate({math.degrees(a)+90:.1f} {x:.1f} {y:.1f})"/>')
f.path(f'M {cx-R} {cy} A {R} {R*0.9} 0 0 1 {cx+R} {cy}', stroke='b', sw=1.2, dash='4 4')
f.note(380, 90, "A: the whole row bends along the path", size=14, fill="c")
f.arrow(250, 100, 320, 160, stroke='mute')
# result B: straight row of bent pieces
for i in range(8):
    x = 660 + i * 26
    f.path(f"M {x} 305 Q {x+10} 289 {x+20} 305", stroke="c", sw=3)
f.note(600, 335, "B: each piece bends, then repeats", size=14, fill="c")
f.arrow(250, 300, 640, 300, stroke="mute", dash="5 4")
f.save('c1-stack')
