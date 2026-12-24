import bpy, numpy as np, json
from math import radians
scene=bpy.context.scene
bpy.data.objects.remove(bpy.data.objects["Cube"])
kinds=[('ShaderNodeTexNoise',{'Scale':3,'Detail':6,'Roughness':0.6},'Fac'),('ShaderNodeTexVoronoi',{'Scale':5},'Distance'),
       ('ShaderNodeTexWave',{'Scale':2,'Distortion':3},'Fac'),('ShaderNodeTexGradient',{},'Fac'),
       ('ShaderNodeTexMagic',{'Scale':3},'Fac'),('ShaderNodeTexBrick',{'Scale':2,'Mortar Size':0.04},'Color')]
bpy.ops.mesh.primitive_plane_add(size=2)
pl=bpy.context.active_object
mat=bpy.data.materials.new('m'); pl.data.materials.append(mat)
nt=mat.node_tree; N=nt.nodes; L=nt.links
for n in list(N):
    if n.type!='OUTPUT_MATERIAL': N.remove(n)
em=N.new('ShaderNodeEmission'); L.new(em.outputs[0], N['Material Output'].inputs['Surface'])
bpy.ops.object.camera_add(location=(0,0,5)); cam=bpy.context.active_object; scene.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=2
scene.render.engine='CYCLES'; scene.cycles.samples=4
scene.view_settings.view_transform='Standard'
R=64; scene.render.resolution_x=scene.render.resolution_y=R
out={}
for k,ins,o in kinds:
    t=N.new(k)
    for a,b in ins.items(): t.inputs[a].default_value=b
    if k=='ShaderNodeTexBrick': t.offset=0.5
    L.new(t.outputs[o], em.inputs['Color'])
    scene.render.filepath='/tmp/ts.png'; bpy.ops.render.render(write_still=True)
    px=np.array(bpy.data.images.load('/tmp/ts.png', check_existing=False).pixels[:]).reshape(R,R,4)[...,0]
    lo,hi=px.min(),px.max(); out[k]=np.clip((px[::-1]-lo)/max(hi-lo,1e-6),0,1).round(3).tolist()   # stretched to full contrast for the figure
    N.remove(t)
import os; json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'e3-data.json'),'w'))
