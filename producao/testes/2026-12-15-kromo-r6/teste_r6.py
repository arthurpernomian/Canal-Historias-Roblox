"""Foto de conferência dos personagens R6 (lado a lado, com régua de studs).
Uso: blender -b --python teste_r6.py -- SAIDA.png [--res 960x540]"""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r6  # noqa: E402

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
saida = os.path.abspath(argv[0] if argv else 'teste_r6.png')
res = argv[argv.index('--res') + 1] if '--res' in argv else '1280x720'

bpy.ops.wm.read_factory_settings(use_empty=True)
cena = bpy.context.scene
cena.render.engine = 'BLENDER_EEVEE'
cena.eevee.taa_render_samples = 32
cena.view_settings.view_transform = 'AgX'
L, A = (int(v) for v in res.split('x'))
cena.render.resolution_x, cena.render.resolution_y = L, A

kromo = r6.r6('kromo', r6.roupa_kromo(), '#f0a868', [r6.rosto('travesso'), r6.rosto('susto')], base=(-4.5, 0, 0))
r6.capuz_zumbi(kromo)
nina = r6.r6('nina', r6.roupa_nina(), '#f0b080', [r6.rosto('travesso', 'sardas')], base=(-1.5, 0, 0))
r6.cabelo_nina(nina)
ger = r6.r6('gervasio', r6.roupa_gervasio(), '#e8a878', [r6.rosto('cantando')], base=(1.5, 0, 0))
r6.cabelo_gervasio(ger)
prof = r6.r6('prof', r6.roupa_professora(), '#c98a5a', [r6.rosto('sorriso')], base=(4.5, 0, 0))
r6.coque(prof)
r6.pose(nina, 1, ombro_d=0.6, ombro_e=-0.3)
r6.pose(ger, 1, ombro_d=1.2)
cena.frame_set(1)

piso = r6.bloco('piso', (40, 40, 0.2), (0, 0, -0.1), {'frente': r6.mat_cor('piso', '#d8d4ea', 0.4)}, chanfro=0)
for z in range(0, 7):   # régua de studs atrás deles
    r6.bloco(f'regua{z}', (12, 0.05, 0.04), (0, 2.5, z), {'frente': r6.mat_cor(f'r{z}', '#ff3030', 0.5)}, chanfro=0)

mundo = bpy.data.worlds.new('m')
mundo.use_nodes = True
mundo.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.65, 0.85, 1)
mundo.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.8
cena.world = mundo
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-30)))
bpy.context.object.data.energy = 3.5
cd = bpy.data.cameras.new('cam')
cd.lens = 50
cam = bpy.data.objects.new('cam', cd)
cena.collection.objects.link(cam)
cam.location = (0, -22, 3.2)
cam.rotation_euler = (math.radians(88), 0, 0)
cena.camera = cam
cena.render.filepath = saida
bpy.ops.render.render(write_still=True)
print('ok', saida)
