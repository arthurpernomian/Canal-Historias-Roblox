"""S17: prepara uma vez o gigante de gelo pronto [usuário, 23/12/2026: "A armadura de gelo tem que parecer gelo mesmo. assim está transparente.
veja se tem modelos prontos"; escolheu o 2 da folha]: "Icy Snow Golem with Frozen Spikes" (Pigcraft, Sketchfab, CC BY; crédito na descrição).
Junta as peças, deixa a malha mais leve (1 milhão -> ~250 mil faces), põe a base em z = 0, o meio em x = y = 0, a frente para -y, e salva em
kromo3d-cache/s17/golem.blend (o gigante_gelo.golem() usa esse arquivo).
Uso: blender -b --python preparar_golem.py -- 6   (ou 2)"""
import os
import bpy
from mathutils import Matrix, Vector as V

C = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache')
import sys
# o 2 da folha (primeira escolha) e o 6 ("mude para o gelem 6" [usuário, 23/12/2026]): "Massive Deformed Snow Ice Golem With Long Arms" (Pigcraft, CC BY)
MODELOS = {'2': 'dbd70da3d151415cbf5d16b428569336', '6': '07430945a2fa4933a2362ea19ab64c7d'}
QUAL = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else '6'
UID = MODELOS[QUAL]
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
bpy.ops.import_scene.gltf(filepath=os.path.join(C, 'sketchfab', UID, 'scene.gltf'))
ms = [o for o in bpy.data.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for o in ms:
    o.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
if len(ms) > 1:
    bpy.ops.object.join()
o = bpy.context.object
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for x in [x for x in bpy.data.objects if x != o]:
    bpy.data.objects.remove(x)
print('FACES', len(o.data.polygons))
d = o.modifiers.new('leve', 'DECIMATE')
d.ratio = 250000 / max(1, len(o.data.polygons))
bpy.ops.object.modifier_apply(modifier='leve')
me = o.data
xs = [v.co for v in me.vertices]
mn = V((min(v.x for v in xs), min(v.y for v in xs), min(v.z for v in xs)))
mx = V((max(v.x for v in xs), max(v.y for v in xs), max(v.z for v in xs)))
print('FACES depois', len(me.polygons), 'caixa', mn, mx)
me.transform(Matrix.Translation(V((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z))))
o.name = me.name = 'golem_gelo'
for m in bpy.data.materials:
    m.name = 'golem_' + m.name
os.makedirs(os.path.join(C, 's17'), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 's17', 'golem.blend'))
