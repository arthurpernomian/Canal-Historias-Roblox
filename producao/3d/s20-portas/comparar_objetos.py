"""Duas opções para cada objeto novo do S20 [regra do usuário, 25/12/2026]: feito em blocos por código (à esquerda) e modelo pronto grátis do Sketchfab
(à direita). Uso: blender -b --python comparar_objetos.py -- SAIDA"""
import math
import os
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
saida = sys.argv[sys.argv.index('--') + 1]
SF = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'sketchfab')
MODELOS = {'porta': '8726b6c219a54ed585e096f267c2a35e', 'porta2': 'd880f319b85848fc8f7b45463fb9a86a', 'navio': 'bb782326932e4c179e34f3d6c8e36b86',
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
# portas: a minha (amarela), e os dois modelos prontos
sc, cam = cena_base()
C.porta('p_cod', (-6, 0, 0), 0.0, '#f6cf2a')
importa('porta', 7.0, (0, 0, 0))
importa('porta2', 7.0, (6, 0, 0))
foto(sc, cam, 'a_portas', (0, -20, 4.5), (0, 0, 3.4), 40)
# sinal, privada, celular, vara: a minha à esquerda, o modelo à direita
sc, cam = cena_base()
C.sinal('s_cod', (-1.2, 0, 1.0))
importa('sinal', 1.2, (1.2, 0, 0.4))
foto(sc, cam, 'b_sinal', (0, -5, 1.2), (0, 0, 1.0), 50, (900, 700))
sc, cam = cena_base()
C.OBJ.clear()
import motor as M  # noqa: E402
porc = M.mat('plast_porcelana', '#f6f6f2', 0.12)
M.caixa('privada_base', (1.2, 1.6, 1.4), (-2.0, 0, 0.7), porc, chanfro=0.25)
M.caixa('privada_tampa', (1.5, 1.9, 0.18), (-2.0, -0.1, 1.5), porc, chanfro=0.08)
M.caixa('privada_caixa', (2.0, 0.8, 2.0), (-2.0, 1.0, 2.4), porc, chanfro=0.15)
importa('privada', 3.4, (2.0, 0, 0), math.pi)
foto(sc, cam, 'c_privada', (0, -9, 3.0), (0, 0, 1.5), 45, (900, 700))
sc, cam = cena_base()
importa('vara', 6.0, (0, 0, 0.5), 0.0, 'x')
importa('celular', 1.2, (4.5, 0, 0.0))
foto(sc, cam, 'd_vara_celular', (2, -9, 3.0), (2, 0, 1.0), 40, (1200, 700))
sc, cam = cena_base()
importa('navio', 60.0, (0, 0, 0), 0.0, 'x')
foto(sc, cam, 'e_navio', (45, -45, 18), (0, 0, 6), 35, (1200, 700))
