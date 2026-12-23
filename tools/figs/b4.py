from svg import *
f = Fig(900, 380)
f.text(20, 28, 'Subdivision smooths the cage. Support loops near an edge keep it tight', size=15, weight=700, mono=False)
yaw, pitch = 0.62, 0.45
def show(x, V, F, title, sub, cage=None, col='mute'):
    f.rect(x, 46, 205, 300, fill='panel', stroke='line', r=8)
    f.text(x + 102, 70, title, size=13, anchor='middle', weight=700)
    f.mesh(V, F, x + 102, 200, 48, yaw, pitch, col=col, wire='ink', sw=.6)
    if cage:
        cv, cf = cage
        P = [proj(v, x + 102, 200, 48, yaw, pitch) for v in cv]
        es = set()
        for fc in cf:
            for k in range(len(fc)):
                a, b = fc[k], fc[(k + 1) % len(fc)]
                if (b, a) in es: continue
                es.add((a, b)); f.line(P[a][0], P[a][1], P[b][0], P[b][1], stroke='acc', sw=1.2, dash='4 3')
    f.text(x + 102, 320, sub, size=11, anchor='middle', fill='mute')
V0, F0 = CUBE_V, CUBE_F
V1, F1 = catmull_clark(V0, F0); V2, F2 = catmull_clark(V1, F1)
show(15, V0, F0, 'Cage: 8 vertices', 'what you actually edit')
show(235, V2, F2, 'Subdivided, level 2', 'a blob: no support', cage=(V0, F0))
S0, SF = box_grid([-1, -0.82, 0.82, 1])
S1, SF1 = catmull_clark(S0, SF); S2, SF2 = catmull_clark(S1, SF1)
show(455, S0, SF, 'Cage + support loops', 'loops 0.18 from each edge', col='a')
show(675, S2, SF2, 'Subdivided, level 2', 'a rounded box', col='a')
f.save('b4-subdivision')
