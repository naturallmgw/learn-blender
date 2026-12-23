from svg import *
f = Fig(900, 400)
f.text(20, 28, 'A first render, seen from the side: backdrop, subjects, light, camera, then F12', size=15, weight=700, mono=False)
# floor + curved backdrop (side profile)
f.path('M 60 300 L 470 300 Q 560 300 560 210 L 560 70', stroke='ink', sw=3)
f.note(570, 120, 'backdrop: a plane with the back', size=14, fill='a'); f.note(570, 138, 'edge extruded up and bevelled', size=14, fill='a')
# subjects
f.circle(330, 270, 30, fill='b', stroke='ink', op=.5); f.rect(380, 250, 48, 50, fill='e', stroke='ink', r=3, op=.4)
f.path('M 270 300 L 290 240 L 310 300 Z', fill='c', stroke='ink', op=.5)
# camera
f.add('<g transform="translate(80 210) rotate(10)"><rect x="-30" y="-16" width="46" height="32" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 -10 L36 -20 L36 20 L16 10 Z" fill="none" stroke="currentColor" stroke-width="2"/></g>')
f.line(118, 210, 470, 160, stroke='acc', dash='6 5'); f.line(118, 222, 470, 310, stroke='acc', dash='6 5')
f.note(40, 170, 'Camera: Numpad 0 to look through it', size=14, fill='acc')
# area light
f.add('<g transform="translate(250 90) rotate(35)"><rect x="-40" y="-6" width="80" height="12" fill="var(--acc2)" fill-opacity=".5" stroke="var(--acc2)" stroke-width="2"/></g>')
for dx in (-20, 0, 20): f.arrow(250 + dx, 110, 300 + dx, 200, stroke='warn', dash='4 4')
f.note(305, 72, 'Area light, big and soft', size=14, fill='warn')
# pipeline boxes
for i, (t, s) in enumerate([('Render engine', 'EEVEE or Cycles'), ('F12', 'Render Image'), ('Image > Save As', 'PNG')]):
    f.box(600 + 0, 200 + i * 60, 260, 44, t, col='f', size=13, sub=s)
    if i: f.arrow(730, 200 + i * 60 - 16, 730, 200 + i * 60, stroke='f')
f.save('a6-render')
