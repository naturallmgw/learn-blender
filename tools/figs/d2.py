from svg import *
f = Fig(900, 350)
f.text(20, 28, 'One atlas for a set of props: same texel density everywhere, islands packed tight', size=15, weight=700, mono=False)
def atlas(x, y, s, title, sub):
    f.text(x, y - 26, title, size=13, weight=700)
    f.text(x, y - 10, sub, size=11, fill='mute', mono=False)
    f.rect(x, y, s, s, fill='panel', stroke='line', r=0, sw=1.5)
    for k in range(1, 4):
        f.line(x + s * k / 4, y, x + s * k / 4, y + s, stroke='line', sw=.5)
        f.line(x, y + s * k / 4, x + s, y + s * k / 4, stroke='line', sw=.5)
def isl(x, y, w, h, col, label=None):
    f.rect(x, y, w, h, fill=col, stroke=col, r=2, op=.3, sw=1.4)
    if label: f.text(x + w / 2, y + h / 2 + 4, label, size=10, anchor='middle')
# left: uneven
x0, y0, S = 40, 90, 230
atlas(x0, y0, S, 'Before', 'each prop unwrapped alone, stacked')
isl(x0 + 10, y0 + 10, 60, 60, 'd', 'crate')
isl(x0 + 80, y0 + 10, 40, 40, 'b', 'barrel')
isl(x0 + 10, y0 + 90, 200, 120, 'h', 'bottle (huge)')
f.text(x0, y0 + S + 22, 'the bottle gets most of the pixels', size=11, fill='mute', mono=False)
f.arrow(290, 205, 345, 205, stroke='acc', sw=2.5)
f.text(318, 190, 'Average', size=10.5, fill='acc', anchor='middle')
f.text(318, 228, '+ Pack', size=10.5, fill='acc', anchor='middle')
# right: packed
x1 = 365
atlas(x1, y0, S, 'After', 'Average Islands Scale, then Pack Islands')
# crate: 6 squares 60
for i in range(3):
    for j in range(2):
        isl(x1 + 6 + i * 64, y0 + 6 + j * 64, 60, 60, 'd')
# barrel: side strip + 2 caps
isl(x1 + 6, y0 + 134, 200, 50, 'b')
f.circle(x1 + 220 - 0, y0 + 30, 0)
isl(x1 + 6, y0 + 188, 36, 36, 'b'); isl(x1 + 46, y0 + 188, 36, 36, 'b')
# bottle tiny
isl(x1 + 90, y0 + 190, 40, 12, 'h'); isl(x1 + 134, y0 + 190, 8, 8, 'h'); isl(x1 + 146, y0 + 190, 8, 8, 'h')
isl(x1 + 196, y0 + 6, 28, 122, 'mute')
f.text(x1, y0 + S + 22, 'grey: spare room', size=11, fill='mute', mono=False)
# right side notes
nx = 640
f.rect(nx - 15, 60, 260, 275, fill='panel', stroke='line', r=8)
f.text(nx, 84, 'Texel density', size=13, weight=700)
f.lines(nx, 108, ['pixels per metre of surface', '', '1024 px atlas, 9.6 m² of props,', '71% filled → about 280 px/m', '', 'a typical game target:', '  512 to 1024 px/m for props', '', 'same density = details', 'look the same size on', 'every prop'], size=11.5, mono=False)
f.save('d2-atlas')
