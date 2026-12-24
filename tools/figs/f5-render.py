# Renders f5-standard.png and f5-agx.png: the same overexposed scene under two view transforms.
import bpy, os
from math import radians
here = os.path.dirname(os.path.abspath(__file__))
scene = bpy.context.scene
bpy.data.objects.remove(bpy.data.objects["Cube"])
bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1, location=(0, 0, 1))
bpy.ops.object.shade_smooth()
m = bpy.data.materials.new("Blue")
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.05, 0.25, 1.0, 1)
bpy.context.active_object.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=10)
light = bpy.data.objects["Light"]
light.location = (2, -2, 3)
light.data.energy = 4000
scene.camera.location, scene.camera.rotation_euler = (0, -5, 1.6), (radians(83), 0, 0)
scene.render.engine = 'CYCLES'
scene.cycles.samples = 32
scene.render.resolution_x, scene.render.resolution_y = 160, 120
for vt in ('Standard', 'AgX'):
    scene.view_settings.view_transform = vt
    scene.render.filepath = os.path.join(here, f"f5-{vt.lower()}.png")
    bpy.ops.render.render(write_still=True)
