# f5-standard.png and f5-agx.png come from f5-render.py (real Cycles renders).
from svg import *
import base64, os
here = os.path.dirname(os.path.abspath(__file__))
f = Fig(900, 320)
f.text(20, 28, 'The view transform decides how bright light becomes screen colour', size=15, weight=700, mono=False)
for i, (n, title, sub) in enumerate([('standard', 'Standard', 'bright blue clips to flat cyan-white'), ('agx', 'AgX (the default)', 'bright areas roll off towards white gracefully')]):
    x = 25 + i * 300
    data = base64.b64encode(open(os.path.join(here, f'f5-{n}.png'), 'rb').read()).decode()
    f.add(f'<image x="{x}" y="50" width="280" height="210" href="data:image/png;base64,{data}"/>')
    f.rect(x, 50, 280, 210, fill='none', stroke='line', r=0)
    f.text(x, 282, title, size=13, weight=700)
    f.text(x, 300, sub, size=11, fill='mute', mono=False)
f.rect(630, 50, 255, 250, fill='panel', stroke='line', r=8)
f.text(645, 74, 'Which to use', size=13, weight=700)
f.lines(645, 98, ['AgX: renders of real lighting', '(scenes, products, characters)', '', 'Standard: flat colours that', 'must match exactly (UI art,', 'logos, pixel art)', '', 'Same scene, same light: only', 'the view transform differs.'], size=11.5, mono=False)
f.save('f5-viewtransform')
