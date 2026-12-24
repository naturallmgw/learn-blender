# f4-*.png are real Cycles renders made by the lesson's script (80 x 60 px).
from svg import *
import base64, os
here = os.path.dirname(os.path.abspath(__file__))
f = Fig(900, 330)
f.text(20, 28, 'Cycles traces light paths; few samples is noisy, the denoiser cleans it up', size=15, weight=700, mono=False)
for i, (n, title, sub) in enumerate([('noisy', '16 samples', 'error 0.035'), ('denoised', '16 samples + denoiser', 'error 0.016'), ('reference', '512 samples', 'the reference')]):
    x = 25 + i * 292
    data = base64.b64encode(open(os.path.join(here, f'f4-{n}.png'), 'rb').read()).decode()
    f.add(f'<image x="{x}" y="50" width="264" height="198" href="data:image/png;base64,{data}" style="image-rendering:pixelated"/>')
    f.rect(x, 50, 264, 198, fill='none', stroke='line', r=0)
    f.text(x, 272, title, size=13, weight=700)
    f.text(x, 290, sub, size=11, fill='mute', mono=False)
f.text(25, 318, 'Real renders from this page\'s script, at 80 × 60 pixels, enlarged. Error is the average difference from the reference.', size=11, fill='mute', mono=False)
f.save('f4-noise')
