"""Duas opções para cada objeto novo do S20 [regra do usuário, 25/12/2026]: feito em blocos por código (à esquerda) e modelo pronto grátis do Sketchfab
(à direita). Segunda rodada (26/12/2026): o relógio de bomba e o capitão de 3 m. Uso: blender -b --python comparar2.py -- SAIDA"""
import math
import os
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
saida = sys.argv[sys.argv.index('--') + 1]
SF = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'sketchfab')
MODELOS = {'bomba_a': '7d933d0430f34380817461879496bd35', 'bomba_b': '0f5deb2dcbd9416dac3b72a3fd85d054',
           'cap1': 'b9d94d0f088b4d32ad97d98ed74514ea', 'cap2': '5e53229f144c4768ab453dc61cc16543', 'cap3': 'b42a4b52865346ce84077b9e082c7a94',
           'cap4': '9a6591bc4fd64907956f7e2b175be27e', 'cap5': '69fa6d8aaaab4dc19f3c2cb5fcd498b1','porta': '8726b6c219a54ed585e096f267c2a35e', 'porta2': 'd880f319b85848fc8f7b45463fb9a86a', 'navio': 'bb782326932e4c179e34f3d6c8e36b86',
           'vara': '86c77e3d23d341cd90245c21402f68b9', 'sinal': '3057e6d0e14d47308c5681da0cf233b8', 'privada': '132a8ee2af3a40d39d270fbed3d3666c',
           'celular': '4ff99cf17b164e7b9790638c5d2ef4ce'}


def importa(chave, alt, pos, giro=0.0, eixo='z'):
    """Importa o glTF, põe a base no chão em pos e escala para a altura (ou comprimento, eixo='x') pedida."""
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(SF, MODELOS[chave], 'scene.gltf'))
    novos = [o for o in bpy.data.objects if o not in antes]
    raiz = bpy.data.objects.new('m_' + chave, None)
    bpy.context.scene.collection.objects.link(raiz)
    for o in novos:
        if not o.parent:
            o.parent = raiz
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ V(c) for o in novos if o.type == 'MESH' for c in o.bound_box]
    mn = V([min(p[i] for p in pts) for i in range(3)])
    mx = V([max(p[i] for p in pts) for i in range(3)])
    tam = mx - mn
    k = alt / (max(tam.x, tam.y) if eixo == 'x' else tam.z)
    raiz.scale = (k, k, k)
    raiz.location = V(pos) - V(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z)) * k
    raiz.rotation_euler.z = giro
    return raiz


def cena_base():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = 'GPU', 48, True
    sc.view_settings.view_transform = 'AgX'
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.55, 0.62, 0.75, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 0.7
    bpy.ops.mesh.primitive_plane_add(size=200)
    m = bpy.data.materials.new('chao')
    m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.5, 0.5, 0.55, 1)
    bpy.context.object.data.materials.append(m)
    s = bpy.data.lights.new('sol', 'SUN')
    s.energy, s.angle = 3.5, 0.1
    o = bpy.data.objects.new('sol', s)
    sc.collection.objects.link(o)
    o.rotation_euler = (math.radians(45), 0, math.radians(-30))
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    sc.collection.objects.link(cam)
    sc.camera = cam
    return sc, cam


def foto(sc, cam, nome, pos, alvo, lente=40, res=(1200, 800)):
    cam.location, cam.data.lens = pos, lente
    cam.rotation_euler = (V(alvo) - V(pos)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.filepath = os.path.join(saida, nome + '.png')
    bpy.ops.render.render(write_still=True)


import cenarios20 as C  # noqa: E402

os.makedirs(saida, exist_ok=True)
sc, cam = cena_base()
segs = C.bomba('b_cod', (-9, 0, 4.0), 0.0, 0.8)
C.conta(segs, [(0, 10), (10, 10)], 3)
importa('bomba_a', 4.5, (0, 0, 0))
importa('bomba_b', 4.5, (8, 0, 0))
sc.frame_set(1)
foto(sc, cam, 'f_bombas', (-0.5, -24, 4.5), (-0.5, 0, 3.0), 40, (1400, 700))
sc, cam = cena_base()
import gente20 as G20  # noqa: E402
J = G20.QUEM['kromo']('kromo')
J['raiz'].location = (-22, 0, 0)
for k, c in enumerate(('cap1', 'cap2', 'cap3', 'cap4', 'cap5')):
    importa(c, 12.0, (-14 + 9 * k, 0, 0))
foto(sc, cam, 'g_capitaes', (2, -62, 8), (2, 0, 6), 35, (1600, 800))
