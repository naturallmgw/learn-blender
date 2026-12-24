from svg import *
f = Fig(900, 330)
f.text(20, 28, 'What Unreal makes from each FBX: the names in Blender decide it', size=15, weight=700, mono=False)
def tree(x, y, title, rows, col):
    f.text(x, y, title, size=13, weight=700, fill=col, mono=False)
    for i, (indent, name, note) in enumerate(rows):
        yy = y + 30 + i * 28
        if indent: f.path(f'M {x + 10 + (indent - 1) * 22} {yy - 20} V {yy - 4} H {x + 4 + indent * 22}', stroke='line', sw=1.2)
        f.text(x + 8 + indent * 22, yy, name, size=13)
        f.text(x + 300, yy, note, size=11, fill='mute', mono=False)
tree(20, 60, 'SM_Crate.fbx → Static Mesh', [
    (0, 'SM_Crate', 'the visible mesh'),
    (1, 'SOCKET_Top', 'a socket, child of the mesh'),
    (0, 'UCX_SM_Crate_00', 'simple collision (convex)')], 'd')
tree(20, 190, 'SK_Dummy.fbx → Skeletal Mesh + Skeleton + Animation', [
    (0, 'Armature (object)', 'skipped by Unreal: no extra bone'),
    (1, 'root', 'first bone, at 0,0,0'),
    (2, 'pelvis → spine_01', 'deform bones only'),
    ], 'g')
f.text(450, 320, 'Units: Blender metres, Unreal centimetres. With unit scale 1.0 the importer converts: a 1 m crate is 100 cm.', size=11, fill='mute', anchor='middle', mono=False)
f.save('k3-unreal')
