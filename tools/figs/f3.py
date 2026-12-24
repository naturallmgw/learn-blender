from svg import *
f = Fig(900, 330)
f.text(20, 28, 'EEVEE draws the scene like a game engine, then adds what light probes and screen tracing can fill in', size=15, weight=700, mono=False)
f.rect(15, 45, 520, 270, fill='panel', stroke='line', r=8)
f.text(30, 68, 'Light probes', size=13, weight=700)
# street cross-section
f.rect(40, 270, 470, 8, fill='mute', stroke='none', r=0, op=.6)
f.rect(40, 110, 40, 160, fill='h', stroke='none', r=0, op=.35)
f.rect(470, 110, 40, 160, fill='h', stroke='none', r=0, op=.35)
# volume grid
for i in range(5):
    for j in range(4):
        f.circle(120 + i * 75, 130 + j * 40, 4, fill='e', stroke='none')
f.rect(100, 112, 340, 156, fill='none', stroke='e', r=4, dash='5 4')
f.text(104, 106, 'Volume probe: a grid that stores bounce light', size=11, fill='e')
# sphere probe
f.circle(275, 200, 16, fill='b', stroke='b', op=.5)
f.add('<circle cx="275" cy="200" r="70" fill="none" stroke="var(--b)" stroke-width="1.5" stroke-dasharray="3 3"/>')
f.text(275, 154, 'Sphere: reflections', size=11, fill='b', anchor='middle')
# plane
f.line(100, 266, 440, 266, stroke='acc', sw=3)
f.text(270, 296, 'Plane probe: sharp reflections on the flat road', size=11, fill='acc', anchor='middle')
f.rect(550, 45, 335, 270, fill='panel', stroke='line', r=8)
f.text(565, 68, 'EEVEE or Cycles?', size=13, weight=700)
rows = [('EEVEE', 'acc', ['seconds per frame', 'stylised, motion graphics, previews', 'animation on a deadline', 'looks like a game engine']),
        ('Cycles', 'b', ['minutes per frame', 'photoreal light, glass, caustics', 'product and architecture stills', 'exact soft shadows and bounces'])]
for i, (n, col, lines) in enumerate(rows):
    y = 96 + i * 108
    f.text(565, y, n, size=13, weight=700, fill=col)
    f.lines(565, y + 22, lines, size=11.5, mono=False)
f.save('f3-eevee')
