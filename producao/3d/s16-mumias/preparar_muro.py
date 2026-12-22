"""Prepara o muro escaneado "Stone Wall Nr.1" (3DandVR, Sketchfab, CC BY) uma vez: junta os 13 pedaços, deixa a malha mais leve,
centraliza, vira a frente para -y e salva em kromo3d-cache/s16/muro_pedra.blend (o muro.py usa esse arquivo).
Uso: blender -b --python preparar_muro.py"""
import os
import bpy
from mathutils import Vector as V, Matrix

C = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache')
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
bpy.ops.import_scene.gltf(filepath=os.path.join(C, 'sketchfab', 'db78ea96a1804e9598fab1021f4f1d89', 'scene.gltf'))
ms = [o for o in bpy.data.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for o in ms:
    o.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
bpy.ops.object.join()
o = bpy.context.object
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for x in [x for x in bpy.data.objects if x != o]:
    bpy.data.objects.remove(x)
me = o.data
n = V()
for p in me.polygons:
    n += p.normal * p.area
n.normalize()
print('NORMAL MEDIA', tuple(round(v, 3) for v in n))
# gira para a normal média virar -y
q = n.rotation_difference(V((0, -1, 0)))
me.transform(q.to_matrix().to_4x4())
bb = [V(c) for c in o.bound_box]
mn = V((min(b.x for b in bb), min(b.y for b in bb), min(b.z for b in bb)))
mx = V((max(b.x for b in bb), max(b.y for b in bb), max(b.z for b in bb)))
cen = (mn + mx) / 2
me.transform(Matrix.Translation(V((-cen.x, -mx.y, -cen.z))))         # a parte de trás fica em y = 0, a frente vai para -y
print('TAMANHO', tuple(round(v, 2) for v in (mx - mn)), 'faces', len(me.polygons))
d = o.modifiers.new('leve', 'DECIMATE')
d.ratio = 0.3
bpy.ops.object.modifier_apply(modifier='leve')
print('faces depois', len(me.polygons))
o.name = me.name = 'muro_pedra'
os.makedirs(os.path.join(C, 's16'), exist_ok=True)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 's16', 'muro_pedra.blend'))
print('SALVO')
