from svg import *
f = Fig(900, 330)
f.text(20, 28, 'Capstone 3: one layout scene, three cameras, cut together in the Video Sequencer', size=15, weight=700, mono=False)
# layout timeline with markers
x0, x1 = 120, 860
def fx(fr, a=1, b=360): return x0 + (fr - a) * (x1 - x0) / (b - a)
f.text(20, 78, 'Layout', size=13, weight=700, mono=False)
f.line(x0, 70, x1, 70, stroke='line', sw=2)
for name, fr, col in (('Wide', 1, 'a'), ('Follow', 61, 'b'), ('Close', 201, 'e')):
    f.poly([(fx(fr), 62), (fx(fr) - 6, 52), (fx(fr) + 6, 52)], fill=col, stroke=col)
    f.text(fx(fr) + 8, 54, f'{name} (frame {fr})', size=11, fill=col)
for fr in (1, 60, 120, 180, 240, 300, 360):
    f.text(fx(fr), 90, str(fr), size=10, fill='mute', anchor='middle')
f.text(20, 112, 'markers switch the camera', size=10, fill='mute', mono=False)
# edit
f.text(20, 170, 'Edit', size=13, weight=700, mono=False)
def ex(fr): return fx(fr, 1, 384)
f.rect(ex(1), 150, ex(25) - ex(1), 26, fill='mute', stroke='mute', r=3, op=.4)
f.text(ex(1) + 4, 168, 'Title', size=10)
f.rect(ex(1), 120, ex(25) - ex(1), 26, fill='k', stroke='k', r=3, op=.4)
f.text(ex(1) + 4, 138, 'HOP', size=10)
for name, a, b, ch, col in (('Wide', 25, 85, 0, 'a'), ('Follow', 85, 225, 1, 'b'), ('Close', 225, 385, 0, 'e')):
    y = 150 if ch == 0 else 120
    f.rect(ex(a), y, ex(b) - ex(a), 26, fill=col, stroke=col, r=3, op=.35)
    f.text(ex(a) + 6, y + 18, f'{name}', size=10.5)
for fr in (1, 25, 85, 225, 384):
    f.text(ex(fr), 196, str(fr), size=10, fill='mute', anchor='middle')
# stages
stages = ['Storyboard', 'Animatic', 'Layout', 'Animation', 'Lighting and FX', 'Render', 'Edit']
x = 20
for i, s in enumerate(stages):
    w = 112
    f.rect(x, 230, w, 40, fill='panel', stroke='line', r=6)
    f.text(x + w / 2, 254, s, size=10.5, anchor='middle', mono=False)
    if i < len(stages) - 1: f.line(x + w + 1, 250, x + w + 13, 250, stroke='mute', sw=1.3, arrow=True)
    x += w + 14
f.text(450, 222 + 0, 'Scene strips: each shows the Layout scene through its own camera', size=10, fill='mute', anchor='middle', mono=False)
f.text(450, 304, 'Each stage gets a version you can watch; fix problems at the earliest stage that shows them', size=11, fill='mute', anchor='middle', mono=False)
f.save('l3-short')
