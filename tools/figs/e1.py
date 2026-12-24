from svg import *
f = Fig(900, 350)
f.text(20, 28, 'Two inputs do most of the work: Metallic (is it metal?) and Roughness (how blurry are reflections?)', size=15, weight=700, mono=False)
f.add('<defs>' + ''.join(
    f'<radialGradient id="hl{i}" cx="0.35" cy="0.3" r="{0.18 + 0.35 * i / 4:.2f}"><stop offset="0" stop-color="#fff" stop-opacity="{0.95 - 0.75 * i / 4:.2f}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    for i in range(5)) +
    '<radialGradient id="shade" cx="0.4" cy="0.35" r="0.75"><stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient></defs>')
f.rect(15, 45, 560, 290, fill='panel', stroke='line', r=8)
labels = ['0', '0.25', '0.5', '0.75', '1']
for i, l in enumerate(labels):
    f.text(150 + i * 95, 318, l, size=11.5, anchor='middle', fill='mute')
f.text(340, 336 - 4, '', size=1)
f.text(30, 318, 'Roughness →', size=11.5, fill='mute')
rows = [('Metallic 0', 'blue plastic', '#2f5fb3', 130), ('Metallic 1', 'gold', '#d9b056', 235)]
for name, sub, colr, y in rows:
    f.text(30, y - 6, name, size=12.5, weight=700)
    f.text(30, y + 12, sub, size=11, fill='mute', mono=False)
    for i in range(5):
        x = 150 + i * 95
        f.add(f'<circle cx="{x}" cy="{y}" r="38" fill="{colr}"/>')
        f.add(f'<circle cx="{x}" cy="{y}" r="38" fill="url(#shade)"/>')
        f.add(f'<circle cx="{x}" cy="{y}" r="38" fill="url(#hl{i})"/>')
f.rect(590, 45, 295, 290, fill='panel', stroke='line', r=8)
f.text(605, 68, 'Real Base Colors (linear)', size=13, weight=700)
sw = [('Gold', '#ffc356', '1.0, 0.77, 0.34', 'metal'), ('Silver', '#fcfaf5', '0.97, 0.96, 0.92', 'metal'),
      ('Copper', '#faab8c', '0.96, 0.64, 0.54', 'metal'), ('Iron', '#c4c7c7', '0.56, 0.57, 0.58', 'metal'),
      ('Charcoal', '#323232', '0.02 to 0.04', 'non-metal'), ('Fresh snow', '#f3f3f3', '0.85 to 0.9', 'non-metal'),
      ('Car paint', '', 'any colour + Coat 1', 'non-metal')]
for i, (n, colr, v, kind) in enumerate(sw):
    y = 88 + i * 34
    if colr: f.add(f'<rect x="605" y="{y}" width="26" height="22" rx="4" fill="{colr}" stroke="var(--line)"/>')
    else: f.rect(605, y, 26, 22, fill='none', stroke='line', r=4, dash='3 2')
    f.text(642, y + 15, n, size=12, weight=700, mono=False)
    f.text(870, y + 15, v, size=10.5, fill='mute', anchor='end')
f.save('e1-pbr')
