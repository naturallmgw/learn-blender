from svg import *
f = Fig(900, 330)
f.text(20, 28, 'Two settings decide whether a texture set looks right: colour space and normal map style', size=15, weight=700, mono=False)
f.rect(15, 45, 440, 270, fill='panel', stroke='line', r=8)
f.text(30, 68, 'Color Space on each Image Texture node', size=13, weight=700)
rows = [('_diff / _albedo / _basecolor', 'sRGB', 'k'), ('_rough / _roughness', 'Non-Color', 'mute'), ('_nor_gl / _normal', 'Non-Color', 'b'),
        ('_metal / _metallic', 'Non-Color', 'mute'), ('_ao', 'Non-Color', 'mute'), ('_disp / _height', 'Non-Color', 'mute')]
for i, (n, cs, col) in enumerate(rows):
    y = 84 + i * 34
    f.rect(30, y, 410, 28, fill=col, stroke='none', r=5, op=.12)
    f.text(42, y + 19, n, size=12)
    f.text(428, y + 19, cs, size=12, weight=700, fill='k' if cs == 'sRGB' else 'b', anchor='end')
f.text(30, 306, 'Only colours people see are sRGB; everything that is data is Non-Color.', size=11, fill='mute', mono=False)
f.rect(470, 45, 415, 270, fill='panel', stroke='line', r=8)
f.text(485, 68, 'Normal map styles: the green channel', size=13, weight=700)
def bumpicon(x, y, up, title, sub):
    f.add(f'<circle cx="{x}" cy="{y}" r="44" fill="#8080ff"/>')
    f.add(f'<path d="M {x-44} {y} A 44 44 0 0 1 {x+44} {y} Z" fill="{"#80c0ff" if up else "#8040ff"}"/>')
    f.add(f'<path d="M {x-44} {y} A 44 44 0 0 0 {x+44} {y} Z" fill="{"#8040ff" if up else "#80c0ff"}"/>')
    f.text(x, y + 66, title, size=12.5, weight=700, anchor='middle')
    f.text(x, y + 84, sub, size=11, fill='mute', anchor='middle', mono=False)
    f.line(x + 60, y + 20 if up else y - 20, x + 60, y - 20 if up else y + 20, stroke='e', sw=2.5, arrow=True)
    f.text(x + 68, y + 4, 'G', size=12, fill='e', weight=700)
bumpicon(560, 150, True, 'OpenGL (Y+)', 'Blender, Unity, glTF')
bumpicon(770, 150, False, 'DirectX (Y−)', 'Unreal, some downloads')
f.text(485, 290, 'Wrong style = bumps look like dents. Fix: invert green', size=11, fill='mute', mono=False)
f.text(485, 306, '(Separate Color → 1 − G → Combine Color), or use the _gl file.', size=11, fill='mute', mono=False)
f.save('e4-colorspace')
