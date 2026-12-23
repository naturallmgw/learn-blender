from svg import *
f = Fig(900, 340)
f.text(20, 28, 'You paint on the model; the colour is stored in the image, wherever the UVs point', size=15, weight=700, mono=False)
f.rect(15, 45, 330, 280, fill='panel', stroke='line', r=8)
f.text(30, 68, '3D viewport, Texture Paint mode', size=13, weight=700)
# sword front view, pointing up
cx = 180
f.poly([(cx-16, 250), (cx+16, 250), (cx+16, 105), (cx, 82), (cx-16, 105)], fill='b', stroke='ink', sw=1.4, op=.55)
f.poly([(cx-4, 250), (cx+4, 250), (cx+4, 108), (cx, 92), (cx-4, 108)], fill='ink', stroke='none', op=.35)
f.rect(cx-55, 250, 110, 12, fill='k', stroke='ink', r=3, op=.6)
f.rect(cx-8, 262, 16, 40, fill='h', stroke='ink', r=3, op=.6)
f.circle(cx, 308, 8, fill='k', stroke='ink', op=.6)
f.circle(cx+12, 150, 20, stroke='acc', sw=2)
f.circle(cx+12, 150, 2, fill='acc', stroke='none')
f.text(cx+38, 146, 'brush', size=11.5, fill='acc')
f.text(30, 88, 'F radius   Shift+F strength   S sample colour', size=11, fill='mute')
f.arrow(352, 185, 405, 185, stroke='acc', sw=2.5)
# image
x0, y0, S = 430, 80, 230
f.text(x0, 68, 'Image Editor: Sword_BaseColor', size=13, weight=700)
f.rect(x0, y0, S, S, fill='panel', stroke='line', r=0)
def isl(x, y, w, h, col):
    f.rect(x0 + x, y0 + y, w, h, fill=col, stroke=col, r=1, op=.35, sw=1.2)
isl(8, 8, 26, 200, 'b'); isl(40, 8, 26, 200, 'b'); isl(72, 8, 8, 200, 'b'); isl(84, 8, 8, 200, 'b')
isl(100, 8, 110, 14, 'k'); isl(100, 26, 110, 14, 'k'); isl(100, 46, 30, 60, 'h'); isl(136, 46, 30, 60, 'h'); isl(172, 46, 30, 30, 'k')
f.rect(x0 + 8, y0 + 8, 26, 200, fill='none', stroke='ink', r=0, sw=3)
f.circle(x0 + 24, y0 + 62, 12, stroke='acc', sw=2)
f.text(x0, y0 + S + 20, 'blade sides, edges, guard, grip, pommel', size=11, fill='mute', mono=False)
f.rect(690, 80, 195, 230, fill='panel', stroke='line', r=8)
f.text(705, 104, 'Remember', size=13, weight=700)
f.lines(705, 128, ['The image lives in memory', 'until you save it:', 'Image > Save (Alt+S)', '', 'An asterisk in the Image', 'menu means unsaved paint', '', 'Pack it to keep it', 'inside the .blend'], size=11.5, mono=False)
f.save('d3-paint')
