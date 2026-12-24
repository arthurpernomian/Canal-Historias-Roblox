"""O tapete do S15: "Persian Rug" de Nicholas Record (Sketchfab, CC BY). Importa o glTF, junta, põe no chão (z=0) e no meio, dá uma espessura
de tapete de verdade (1,5 cm, borda caída) e guarda em %LOCALAPPDATA%/kromo3d-cache/s15/tapete.blend (objeto 'tapete_persa', em metros, comprido em y).
Uso: blender -b --python preparar_tapete.py"""
import glob
import math
import os

import bpy
from mathutils import Matrix, Vector

B = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache')
UID = 'fe13eecfc9b8405dab1fe76c5dd28a4c'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glob.glob(os.path.join(B, 'sketchfab', UID, '**', '*.gltf'), recursive=True)[0])
ms = [o for o in bpy.data.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for o in ms:
    o.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
if len(ms) > 1:
    bpy.ops.object.join()
o = bpy.context.object
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for x in [x for x in bpy.data.objects if x != o]:
    bpy.data.objects.remove(x)
ps = [Vector(v.co) for v in o.data.vertices]
d = Vector([max(p[i] for p in ps) - min(p[i] for p in ps) for i in range(3)])
print('medidas', [round(v, 3) for v in d], flush=True)
if d.z > d.y and d.z > 0.2:                                           # em pé: deita
    o.data.transform(Matrix.Rotation(math.pi / 2, 4, 'X'))
ps = [Vector(v.co) for v in o.data.vertices]
d = Vector([max(p[i] for p in ps) - min(p[i] for p in ps) for i in range(3)])
if d.x > d.y:
    o.data.transform(Matrix.Rotation(math.pi / 2, 4, 'Z'))
ps = [Vector(v.co) for v in o.data.vertices]
mn = Vector([min(p[i] for p in ps) for i in range(3)])
mx = Vector([max(p[i] for p in ps) for i in range(3)])
c = (mn + mx) / 2
o.data.transform(Matrix.Translation(-Vector((c.x, c.y, mn.z))))
k = 2.0 / max(mx.y - mn.y, 1e-6)                                      # 2 m de comprimento
o.data.transform(Matrix.Scale(k, 4))
s = o.modifiers.new('grossura', 'SOLIDIFY')
s.thickness, s.offset = 0.015, 1.0
o.name = 'tapete_persa'
print('final', [round(v, 3) for v in o.dimensions], flush=True)
os.makedirs(os.path.join(B, 's15'), exist_ok=True)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(B, 's15', 'tapete.blend'))
