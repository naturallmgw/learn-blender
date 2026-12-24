from svg import *
f = Fig(900, 340)
f.text(20, 28, 'Data flows left to right along the wires; a socket\'s colour says what kind of data it carries', size=15, weight=700, mono=False)
SOCK = {'vec': '#6363c7', 'flt': '#a1a1a1', 'col': '#c7c729', 'sh': '#63c763'}
def dot(x, y, k):
    f.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{SOCK[k]}" stroke="#000" stroke-opacity=".4"/>')
def pin_y(y0, i): return y0 + 34 + i * 17
# nodes
nodes = [
    (20, 80, 122, 'Texture Coordinate', ['Generated', 'Object', 'UV'], 'in', [], [('vec', 0), ('vec', 1), ('vec', 2)]),
    (170, 80, 100, 'Mapping', ['Vector', 'Rotation'], 'vec', [('vec', 0)], [('vec', 0)]),
    (298, 80, 112, 'Wave Texture', ['Vector', 'Scale 0.5', 'Color', 'Fac'], 'tex', [('vec', 0)], [('col', 2), ('flt', 3)]),
    (438, 80, 106, 'Math', ['Greater Than', 'Value', '0.5'], 'conv', [('flt', 1)], [('flt', 0)]),
    (572, 80, 104, 'Mix (Color)', ['Factor', 'A  white', 'B  red'], 'col', [('flt', 0)], [('col', 0)]),
    (704, 80, 176, 'Principled BSDF', ['Base Color', 'Roughness 0.2', 'BSDF'], 'sh', [('col', 0)], [('sh', 2)]),
]
pos = {}
for x, y, w, t, pins, kind, ins, outs in nodes:
    f.node(x, y, w, t, pins, kind=kind)
    for k, i in ins: dot(x, pin_y(y, i) - 4, k); pos[(t, 'in', i)] = (x, pin_y(y, i) - 4)
    for k, i in outs: dot(x + w, pin_y(y, i) - 4, k); pos[(t, 'out', i)] = (x + w, pin_y(y, i) - 4)
def link(a, ai, b, bi, k):
    (x1, y1), (x2, y2) = pos[(a, 'out', ai)], pos[(b, 'in', bi)]
    f.wire(x1, y1, x2, y2, stroke=SOCK[k], sw=2.2)
link('Texture Coordinate', 1, 'Mapping', 0, 'vec')
link('Mapping', 0, 'Wave Texture', 0, 'vec')
link('Wave Texture', 3, 'Math', 1, 'flt')
link('Math', 0, 'Mix (Color)', 0, 'flt')
link('Mix (Color)', 0, 'Principled BSDF', 0, 'col')
# legend
lx, ly = 40, 240
f.rect(lx - 10, ly - 18, 430, 80, fill='panel', stroke='line', r=8)
for i, (k, name, sub) in enumerate([('vec', 'Vector', 'positions, directions'), ('flt', 'Float', 'one number'), ('col', 'Color', 'RGBA'), ('sh', 'Shader', 'a surface or volume')]):
    x = lx + (i % 2) * 210; y = ly + (i // 2) * 30
    dot(x + 5, y, k)
    f.text(x + 18, y + 4, name, size=12, weight=700)
    f.text(x + 80, y + 4, sub, size=11, fill='mute', mono=False)
f.save('e2-nodes')
