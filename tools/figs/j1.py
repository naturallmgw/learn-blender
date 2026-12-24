from svg import *
f = Fig(900, 350)
f.text(20, 28, 'The fence generator: sliders flow in from Group Input, geometry flows out to Group Output', size=15, weight=700, mono=False)
SOCK = {'geo': '#00d6a3', 'flt': '#a1a1a1', 'int': '#598c5c', 'vec': '#6363c7'}
def dot(x, y, k):
    f.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{SOCK[k]}" stroke="#000" stroke-opacity=".4"/>')
def pin_y(y0, i): return y0 + 34 + i * 17
nodes = [
    (20, 70, 118, 'Group Input', ['Length', 'Post Spacing', 'Height', 'Rails'], 'grp', [], [('flt', 0), ('flt', 1), ('flt', 2), ('int', 3)]),
    (180, 50, 120, 'Mesh Line', ['End Points', 'Count', 'End'], 'geo', [('int', 1), ('vec', 2)], [('geo', 0)]),
    (180, 175, 120, 'Mesh Line', ['End Points', 'Count', 'Start, End'], 'geo', [('int', 1), ('vec', 2)], [('geo', 0)]),
    (345, 50, 140, 'Instance on Points', ['Points', 'Instance: post'], 'geo', [('geo', 0), ('geo', 1)], [('geo', 0)]),
    (345, 175, 140, 'Instance on Points', ['Points', 'Instance: rail'], 'geo', [('geo', 0), ('geo', 1)], [('geo', 0)]),
    (520, 110, 110, 'Join Geometry', ['Geometry'], 'geo', [('geo', 0)], [('geo', 0)]),
    (655, 110, 120, 'Realize Instances', ['Geometry'], 'geo', [('geo', 0)], [('geo', 0)]),
    (795, 110, 100, 'Group Output', ['Geometry'], 'grp', [('geo', 0)], []),
]
pos = {}
for idx, (x, y, w, t, pins, kind, ins, outs) in enumerate(nodes):
    f.node(x, y, w, t, pins, kind=kind)
    for k, i in ins: dot(x, pin_y(y, i) - 4, k); pos[(idx, 'in', i)] = (x, pin_y(y, i) - 4)
    for k, i in outs: dot(x + w, pin_y(y, i) - 4, k); pos[(idx, 'out', i)] = (x + w, pin_y(y, i) - 4)
def link(a, ai, b, bi, k):
    (x1, y1), (x2, y2) = pos[(a, 'out', ai)], pos[(b, 'in', bi)]
    f.wire(x1, y1, x2, y2, stroke=SOCK[k], sw=2)
link(0, 1, 1, 1, 'flt'); link(0, 0, 1, 2, 'flt'); link(0, 3, 2, 1, 'int'); link(0, 2, 2, 2, 'flt')
link(1, 0, 3, 0, 'geo'); link(2, 0, 4, 0, 'geo')
link(3, 0, 5, 0, 'geo'); link(4, 0, 5, 0, 'geo'); link(5, 0, 6, 0, 'geo'); link(6, 0, 7, 0, 'geo')
f.text(20, 300, 'Count = ceil(Length ÷ Post Spacing) + 1, so both ends get a post. Small Math, Combine XYZ, Cube and', size=11, fill='mute', mono=False)
f.text(20, 318, 'Transform Geometry nodes (not drawn) build the numbers and the boxes. Change a slider: the fence rebuilds.', size=11, fill='mute', mono=False)
f.save('j1-fence')
