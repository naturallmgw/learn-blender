from svg import *
f = Fig(900, 340)
f.text(20, 28, 'Big to small: get each level right before moving to the next', size=15, weight=700, mono=False)
def panel(x, title, sub, col):
    f.rect(x, 48, 280, 280, fill='panel', stroke='line', r=8)
    f.text(x + 14, 72, title, size=13.5, weight=700, fill=col)
    f.text(x + 14, 92, sub, size=11, fill='mute', mono=False)
# a head profile facing right, in local coordinates (0..1)
blocky = [(0.30,0.05),(0.62,0.08),(0.78,0.28),(0.80,0.42),(0.88,0.55),(0.80,0.62),(0.82,0.74),(0.72,0.88),(0.55,0.95),(0.48,1.10),(0.25,1.10),(0.22,0.80),(0.10,0.60),(0.12,0.25)]
def tr(pts, x, y, s=170):
    return [(x + px * s, y + py * s) for px, py in pts]
def smooth_path(pts):
    # Catmull-Rom through points, closed
    n = len(pts); d = f'M {pts[0][0]:.1f} {pts[0][1]:.1f} '
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1)%n], pts[(i+2)%n]
        c1 = (p1[0] + (p2[0]-p0[0])/6, p1[1] + (p2[1]-p0[1])/6)
        c2 = (p2[0] - (p3[0]-p1[0])/6, p2[1] - (p3[1]-p1[1])/6)
        d += f'C {c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f} '
    return d + 'Z'
formed = [(0.32,0.05),(0.60,0.07),(0.74,0.20),(0.79,0.36),(0.80,0.44),(0.90,0.56),(0.82,0.60),(0.84,0.66),(0.80,0.70),(0.83,0.75),(0.76,0.84),(0.62,0.92),(0.52,0.94),(0.48,1.10),(0.26,1.10),(0.22,0.82),(0.12,0.64),(0.10,0.40),(0.16,0.18)]
panel(15, 'Primary', 'big shapes: skull, jaw, neck, proportions', 'e')
f.poly(tr(blocky, 70, 105), fill='e', stroke='e', sw=2, op=.18)
f.text(155, 310, 'Grab, Clay Strips, big radius', size=11, fill='mute', anchor='middle')
panel(310, 'Secondary', 'forms: brow, nose, lips, cheeks, ears', 'c')
f.path(smooth_path(tr(formed, 365, 105)), stroke='c', sw=2, fill='c', op=.18)
f.add('<ellipse cx="415" cy="190" rx="16" ry="24" fill="none" stroke="var(--c)" stroke-width="2"/>')
f.text(450, 310, 'Clay Strips, Inflate, Smooth', size=11, fill='mute', anchor='middle')
panel(605, 'Tertiary', 'detail: wrinkles, pores, hair strands', 'h')
f.path(smooth_path(tr(formed, 660, 105)), stroke='h', sw=2, fill='h', op=.18)
f.add('<ellipse cx="710" cy="190" rx="16" ry="24" fill="none" stroke="var(--h)" stroke-width="2"/>')
for (x1, y1, x2, y2) in [(775,148,800,145),(772,156,797,154),(790,200,806,214),(780,222,798,236)]:
    f.line(x1, y1, x2, y2, stroke='h', sw=1.2)
for i in range(16):
    f.circle(735 + (i * 37) % 60, 225 + (i * 23) % 40, 1.4, fill='h', stroke='none')
for k in range(5):
    f.path(f'M {676+k*12} 128 Q {694+k*12} 112 {714+k*12} 122', stroke='h', sw=1.4)
f.text(745, 310, 'Crease, Draw, alphas; Multires', size=11, fill='mute', anchor='middle')
f.save('c4-levels')
