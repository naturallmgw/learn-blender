from svg import *
f = Fig(900, 320)
f.text(20, 28, 'Four doors into Blender from Python', size=15, weight=700, mono=False)
boxes = [
    (20, 'bpy.data', 'k', ['Everything in the file:', 'objects, meshes, materials,', 'actions, images...', '', "bpy.data.objects['Cube']"]),
    (240, 'bpy.context', 'b', ['What the user is doing now:', 'active object, selection,', 'mode, scene, area', '', 'bpy.context.active_object']),
    (460, 'bpy.ops', 'e', ['The menu commands:', 'same as clicking them;', 'need the right context', '', 'bpy.ops.object.delete()']),
    (680, 'bmesh', 'g', ['Edit mesh data directly:', 'verts, edges, faces;', 'fast for lots of geometry', '', 'bmesh.ops.create_cube(bm)']),
]
for x, title, col, lines in boxes:
    f.rect(x, 60, 200, 190, fill=col, stroke=col, r=10, op=.10)
    f.rect(x, 60, 200, 190, stroke=col, r=10, sw=1.4)
    f.text(x + 14, 86, title, size=15, weight=700, fill=col)
    for i, l in enumerate(lines):
        f.text(x + 14, 116 + i * 20, l, size=11.5 if i == 4 else 12, mono=(i == 4), fill='mute' if i == 4 else 'ink')
f.text(450, 290, 'Tip: turn on Python Tooltips (Preferences > Interface) to see each button\'s Python; the Info editor logs every operator you run', size=11, fill='mute', anchor='middle', mono=False)
f.save('k4-python')
