from svg import *
f = Fig(900, 300)
f.text(20, 28, 'Capstone 1: one prop through the whole game-asset pipeline', size=15, weight=700, mono=False)
steps = [('Plan', 'reference, size,\nbudget', 'a', '2-7'), ('Model', 'blockout, low poly,\nbevels, hinge pivot', 'b', '2-1 to 2-8'),
         ('UV', 'seams, islands,\ntexel density', 'c', '4-1, 4-2'), ('Bake', 'normals from the\nhigh poly, AO', 'd', '4-4'),
         ('Texture', 'PBR: base colour,\nroughness, metal', 'e', '4-3, 4-5, 5-1'), ('Game-ready', 'LODs, UCX,\nnames, origin', 'f', '11-1'),
         ('Export', 'FBX for Unity\nand Unreal', 'g', '11-2, 11-3')]
w, gap, x = 112, 14, 20
for i, (t, sub, col, shots) in enumerate(steps):
    f.rect(x, 70, w, 150, fill=col, stroke=col, r=10, op=.12)
    f.rect(x, 70, w, 150, stroke=col, r=10, sw=1.4)
    f.text(x + w / 2, 98, t, size=14, weight=700, fill=col, anchor='middle', mono=False)
    for k, line in enumerate(sub.split('\n')):
        f.text(x + w / 2, 128 + k * 17, line, size=11, anchor='middle', mono=False)
    f.text(x + w / 2, 200, 'shot ' + shots, size=10, fill='mute', anchor='middle')
    if i < len(steps) - 1:
        f.line(x + w + 2, 145, x + w + gap - 2, 145, stroke='mute', sw=1.5, arrow=True)
    x += w + gap
f.text(450, 262, 'Then open it in Unity or Unreal: right size, standing on the floor, lid swinging on its hinge, collision working', size=11, fill='mute', anchor='middle', mono=False)
f.save('l1-pipeline')
