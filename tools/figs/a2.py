from svg import *
f = Fig(900, 400)
f.text(20, 28, 'Getting around: the mouse for free looking, the numpad for exact views', size=15, weight=700, mono=False)
# mouse
f.rect(40, 70, 130, 210, fill='panel', stroke='line', r=60)
f.line(105, 70, 105, 150, stroke='line'); f.line(40, 150, 170, 150, stroke='line')
f.rect(97, 92, 16, 38, fill='acc', stroke='acc', r=8, op=.6)
f.text(105, 310, 'Middle mouse', size=12, anchor='middle', weight=700)
f.lines(200, 90, ['drag            orbit', 'Shift + drag    pan', 'Ctrl + drag     zoom', 'wheel           zoom', 'Alt + drag      snap to', '                45° views'], size=12.5)
f.note(200, 225, 'no middle button? Preferences >', size=14, fill='a')
f.note(200, 245, 'Input > Emulate 3 Button Mouse', size=14, fill='a')
f.note(200, 265, '(then Alt + left drag orbits)', size=14, fill='a')
# numpad
keys = [['Num', '/', '*', '−'], ['7', '8', '9', '+'], ['4', '5', '6', ''], ['1', '2', '3', 'Ent'], ['0', '', '.', '']]
lab = {'7': 'Top', '1': 'Front', '3': 'Right', '5': 'Persp/\nOrtho', '0': 'Camera', '.': 'Frame\nselected', '/': 'Local\nview', '8': 'orbit ↑', '2': 'orbit ↓', '4': 'orbit ←', '6': 'orbit →', '9': 'flip\nside', '+': 'zoom', '−': 'zoom'}
x0, y0, k = 470, 60, 62
for r, row in enumerate(keys):
    for c_, key in enumerate(row):
        if r == 4 and c_ == 1: continue
        if r == 2 and c_ == 3 or r == 4 and c_ == 3: continue
        w = k * 2 - 6 if (r == 4 and c_ == 0) else k - 6
        h = k * 2 - 6 if (c_ == 3 and r in (1, 3)) else k - 6
        main = key in ('7', '1', '3', '5', '0', '.')
        f.rect(x0 + c_ * k, y0 + r * k, w, h, fill='acc' if main else 'panel', stroke='line', r=7, op=.35 if main else 1)
        f.text(x0 + c_ * k + 10, y0 + r * k + 20, key, size=13, weight=700)
        for i, t in enumerate(lab.get(key, '').split('\n')):
            f.text(x0 + c_ * k + 10, y0 + r * k + 36 + i * 12, t, size=9.5, fill='mute')
f.lines(740, 90, ['Ctrl + 7 / 1 / 3:', 'the opposite view', '(bottom, back, left)', '', 'Home: frame all', '` (backtick):', 'view pie menu', '', 'Shift + `:', 'walk / fly'], size=11.5)
f.save('a2-navigation')
