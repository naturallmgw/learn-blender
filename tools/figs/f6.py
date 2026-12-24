from svg import *
f = Fig(900, 320)
f.text(20, 28, 'Render in layers and passes, then put the picture together in the Compositor', size=15, weight=700, mono=False)
def card(x, y, w, h, t, sub, col):
    f.rect(x, y, w, h, fill=col, stroke=col, r=6, op=.14)
    f.text(x + 10, y + 20, t, size=12.5, weight=700, fill=col)
    if sub: f.text(x + 10, y + 38, sub, size=10.5, fill='mute', mono=False)
card(20, 55, 200, 50, 'View layer: Hero', 'orb + pedestal, transparent', 'e')
card(20, 115, 200, 50, 'View layer: Background', 'wall + floor', 'h')
card(20, 190, 200, 110, 'Passes (per layer)', '', 'b')
f.lines(30, 232, ['Combined, Alpha', 'Diffuse, Glossy, Emission', 'Mist (depth), Normal', 'Cryptomatte (IDs)'], size=11, mono=False)
nodes = [(260, 'Color Balance', 'grade the background'), (420, 'Alpha Over', 'hero over background'), (580, 'Glare (Bloom)', 'glow on bright pixels'), (740, 'Group Output', 'the final image')]
for x, t, sub in nodes:
    card(x, 110, 140, 56, t, sub, 'acc' if t != 'Group Output' else 'mute')
f.line(220, 140, 260, 138, stroke='h', sw=2, arrow=True)
f.path('M 220 80 C 330 80 360 60 430 110', stroke='e', sw=2, arrow=True)
for x in (400, 560, 720):
    f.line(x, 138, x + 20, 138, stroke='acc', sw=2, arrow=True)
f.text(260, 210, 'Nothing is rendered again: change the grade or the glow', size=11.5, fill='mute', mono=False)
f.text(260, 228, 'and the Compositor recalculates in seconds.', size=11.5, fill='mute', mono=False)
f.text(260, 262, 'In Blender 5 the compositor is a node group the scene uses;', size=11.5, fill='mute', mono=False)
f.text(260, 280, 'its Group Output replaces the old Composite node.', size=11.5, fill='mute', mono=False)
f.save('f6-compositor')
