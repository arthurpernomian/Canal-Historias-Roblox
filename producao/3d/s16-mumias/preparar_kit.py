"""Prepara o kit "Desert Fortress" (Walls, Towers e Gates, Sketchfab, CC BY) uma vez: cada peça com a frente para -y, a base em z = 0,
o meio em x = 0 e a parte de trás em y = 0; salva em kromo3d-cache/s16/kit_deserto.blend (o muro.py usa esse arquivo).
Uso: blender -b --python preparar_kit.py"""
import os
import bpy
from mathutils import Matrix, Vector as V

C = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache')
KITS = ['72deaff2bf1b49f295b43bfd7e4ef570', '368813c939494eb0b0d63fa634b03589', '80c81ec3d3ed41f3bf12aa9a9370d774']
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
for u in KITS:
    bpy.ops.import_scene.gltf(filepath=os.path.join(C, 'sketchfab', u, 'scene.gltf'))
bpy.context.view_layer.update()
pecas = [o for o in bpy.data.objects if o.type == 'MESH']
for o in pecas:
    me = o.data.copy()
    me.transform(o.matrix_world)
    nome = o.name.replace('DesertTemple_', '').split('_0')[0][:40]
    # a frente: o lado com mais área virada (só no plano do chão)
    n = V()
    for p in me.polygons:
        if abs(p.normal.z) < 0.5:
            n += V((p.normal.x, p.normal.y, 0)) * p.area
    if n.length > 1e-6 and 'Tower' not in nome and 'Pillar' not in nome and 'Dome' not in nome:
        n.normalize()
        me.transform(n.to_track_quat('-Y', 'Z').to_matrix().to_4x4().inverted() if False else n.rotation_difference(V((0, -1, 0))).to_matrix().to_4x4())
    vs = [v.co for v in me.vertices]
    mn = V((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    mx = V((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    me.transform(Matrix.Translation(V((-(mn.x + mx.x) / 2, -mx.y, -mn.z))))
    me.name = 'kit_' + nome
    me.use_fake_user = True
    print('PECA', me.name, 'tam', tuple(round(v, 1) for v in (mx - mn)), 'faces', len(me.polygons))
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
os.makedirs(os.path.join(C, 's16'), exist_ok=True)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 's16', 'kit_deserto.blend'))
print('SALVO')
