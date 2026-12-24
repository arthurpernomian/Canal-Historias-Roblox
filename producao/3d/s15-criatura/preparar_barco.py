"""O barco do avô (S15): "Old Rowboat" de TooManyDemons (Sketchfab, CC BY). Importa o glTF, junta as peças, põe o fundo em z=0, o meio em x=y=0
e a proa para +y, e guarda em %LOCALAPPDATA%/kromo3d-cache/s15/barco.blend (objeto 'barco_remo', em metros).
Uso: blender -b --python preparar_barco.py"""
import glob
import os

import bpy
from mathutils import Vector

B = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache')
UID = '9922d5678af84adeb1c9b479856446ca'
bpy.ops.wm.read_factory_settings(use_empty=True)
g = glob.glob(os.path.join(B, 'sketchfab', UID, '**', '*.gltf'), recursive=True) + glob.glob(os.path.join(B, 'sketchfab', UID, '**', '*.glb'), recursive=True)
bpy.ops.import_scene.gltf(filepath=g[0])
ms = [o for o in bpy.data.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for o in ms:
    o.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.join()
o = bpy.context.object
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for x in [x for x in bpy.data.objects if x != o]:
    bpy.data.objects.remove(x)
ps = [o.matrix_world @ Vector(c) for c in o.bound_box]
mn = Vector([min(p[i] for p in ps) for i in range(3)])
mx = Vector([max(p[i] for p in ps) for i in range(3)])
d = mx - mn
print('medidas', [round(v, 2) for v in d], 'faces', len(o.data.polygons), flush=True)
if d.x > d.y:                                                         # o comprido vai para y
    o.rotation_euler.z = 1.5707963
    bpy.ops.object.transform_apply(rotation=True)
    ps = [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = Vector([min(p[i] for p in ps) for i in range(3)])
    mx = Vector([max(p[i] for p in ps) for i in range(3)])
c = (mn + mx) / 2
o.data.transform(__import__('mathutils').Matrix.Translation(-Vector((c.x, c.y, mn.z))))
o.location = (0, 0, 0)
o.name = 'barco_remo'
print('final', [round(v, 2) for v in (mx - mn)], flush=True)
os.makedirs(os.path.join(B, 's15'), exist_ok=True)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(B, 's15', 'barco.blend'))
