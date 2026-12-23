from svg import *
import math
f = Fig(900, 420)
f.text(20, 28, 'Plan the campsite from above before modelling: what goes where, where the camera looks from', size=15, weight=700, mono=False)
f.circle(330, 230, 170, fill='j', stroke='j', op=.08)
f.note(180, 80, 'ground: a subdivided plane, bumped', size=14, fill='j')
# tent
f.poly([(250, 150), (330, 150), (290, 100)], fill='a', stroke='a', op=.35); f.rect(250, 150, 80, 50, fill='a', stroke='a', r=2, op=.2)
f.text(290, 220, 'tent', size=12, anchor='middle')
# fire with rock ring
for i in range(9):
    a = i / 9 * 2 * math.pi
    f.circle(380 + 30 * math.cos(a), 270 + 30 * math.sin(a), 7, fill='mute', stroke='ink', op=.5, sw=1)
f.poly([(372, 278), (380, 252), (388, 278)], fill='f', stroke='f', op=.8)
f.text(380, 322, 'fire + rocks', size=12, anchor='middle')
# logs
f.rect(430, 230, 60, 14, fill='k', stroke='k', r=6, op=.4); f.text(460, 222, 'log seat', size=11, anchor='middle')
# trees
for (x, y) in [(170, 170), (190, 300), (470, 130), (500, 320), (230, 360), (430, 380), (160, 240)]:
    f.circle(x, y, 22, fill='e', stroke='e', op=.35)
# camera
f.add('<g transform="translate(640 330) rotate(-150)"><rect x="-18" y="-10" width="28" height="20" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 -6 L22 -12 L22 12 L10 6 Z" fill="none" stroke="currentColor" stroke-width="2"/></g>')
f.line(620, 318, 300, 120, stroke='acc', dash='6 5'); f.line(620, 330, 330, 400, stroke='acc', dash='6 5')
f.note(600, 370, 'camera low, 35 mm', size=14, fill='acc')
# sun
f.circle(790, 120, 26, fill='warn', stroke='warn', op=.5)
f.arrow(760, 132, 560, 200, stroke='warn', dash='5 4')
f.note(700, 80, 'Sun low (5°): sunset', size=14, fill='warn')
f.note(700, 175, 'warm, long shadows', size=14, fill='warn')
f.save('a7-campsite')
