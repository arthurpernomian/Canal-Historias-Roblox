"""Prova dos 4 bonecos do Roblox Studio no Blender, em luz de estúdio neutra (para ver forma e cor, não o clima).
Gera: grupo.png (de frente), grupo34.png (3/4), kromo34.png (close 3/4), aponta.png (Kromo apontando, de lado)
e rostos.png (os 4 rostos de perto, um ao lado do outro).
Uso: blender -b --python conferir.py -- SAIDA_DIR [--res 540x960]"""
import math
import os
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', '2026-12-15-kromo-plano-unico')]
import estilo  # noqa: E402

estilo.instalar()
import bonecos_studio as bs  # noqa: E402

r6 = estilo.r6


def luz(nome, tipo, pos, alvo, energia, cor, tam=1.0):
    bpy.ops.object.light_add(type=tipo, location=pos)
    o = bpy.context.object
    o.name = nome
    o.data.energy, o.data.color = energia, cor
    if tipo == 'AREA':
        o.data.size = tam
    o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    return o


def main():
    argv = sys.argv[sys.argv.index('--') + 1:]
    saida = os.path.abspath(argv[0])
    res = argv[argv.index('--res') + 1] if '--res' in argv else '540x960'
    os.makedirs(saida, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cena = bpy.context.scene
    cena.render.engine = 'BLENDER_EEVEE'
    for k, v in (('taa_render_samples', 32), ('use_raytracing', True), ('use_shadows', True)):
        try:
            setattr(cena.eevee, k, v)
        except (AttributeError, TypeError):
            pass
    cena.view_settings.view_transform = 'AgX'
    L, A = (int(x) for x in res.split('x'))
    cena.render.resolution_x, cena.render.resolution_y = L, A
    w = bpy.data.worlds.new('estudio')
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.6, 0.62, 0.66, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
    cena.world = w
    bpy.ops.mesh.primitive_plane_add(size=200)
    chao = bpy.context.object
    chao.data.materials.append(estilo.mat_cor('chao', '#9a9ca2', 0.6, relevo=False))
    K = bs.importar('kromo', base=(-4.8, 0, 0))
    N = bs.importar('nina', base=(-1.5, 0, 0))
    G = bs.importar('gervasio', base=(1.7, 0, 0))
    P = bs.importar('professora', base=(5.2, 0, 0))
    for J in (K, N, G, P):
        r6.pose(J, 1, ombro_d=0.05, ombro_e=0.05)
        bs.dedos(J, 1, 'd', 'solta')
        bs.dedos(J, 1, 'e', 'solta')
        estilo.rosto(J, 1, 'aberto', 'sorriso')
    estilo.rosto(N, 1, 'feliz', 'lado')
    estilo.rosto(G, 1, 'aberto', 'meia')
    luz('chave', 'AREA', (-8, -10, 10), (0, 0, 3), 2500, (1.0, 0.95, 0.9), 6)
    luz('preench', 'AREA', (9, -8, 4), (0, 0, 3), 900, (0.9, 0.95, 1.0), 8)
    luz('aro', 'AREA', (0, 8, 10), (0, 0, 4), 1500, (1.0, 1.0, 1.0), 6)
    cd = bpy.data.cameras.new('cam')
    cd.sensor_fit, cd.sensor_width = 'VERTICAL', 36
    cam = bpy.data.objects.new('cam', cd)
    cena.collection.objects.link(cam)
    cena.camera = cam

    def foto(nome, loc, alvo, lente, larg=None):
        if larg:
            cena.render.resolution_x, cena.render.resolution_y = larg
        else:
            cena.render.resolution_x, cena.render.resolution_y = L, A
        cd.lens = lente
        cam.location = loc
        cam.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cena.render.filepath = os.path.join(saida, nome + '.png')
        bpy.ops.render.render(write_still=True)

    paisagem = (A, L)
    foto('grupo', (0, -26, 3.2), (0, 0, 2.9), 62, paisagem)
    foto('grupo34', (-14, -22, 6), (0, 0, 2.8), 62, paisagem)
    foto('rostos', (0, -30, 4.7), (0, 0, 4.7), 120, (A, int(L * 0.45)))
    foto('kromo34', (-7.4, -5.0, 5.0), (-4.5, 0, 4.5), 50)
    # prova da dobra: o Kromo aponta com o cotovelo e anda com o joelho; os outros também dobram
    r6.pose(K, 2, ombro_d=1.45, ombro_e=-0.4, quadril_d=0.5, quadril_e=-0.4, tronco=0.1)
    bs.dobra(K, 2, cotovelo_d=0.1, cotovelo_e=0.5, joelho_d=0.2, joelho_e=0.6)
    bs.dedos(K, 2, 'd', 'aponta')
    estilo.rosto(K, 2, 'confiante', 'lado')
    for J in (N, G, P):
        r6.pose(J, 2, ombro_d=1.2, ombro_e=-0.4, quadril_d=0.5, quadril_e=-0.4, tronco=0.1)
        bs.dobra(J, 2, cotovelo_d=0.7, cotovelo_e=0.5, joelho_d=0.2, joelho_e=0.6)
        bs.dedos(J, 2, 'd', 'punho')
        estilo.rosto(J, 2, 'arregalado', 'o')
    cena.frame_set(2)
    foto('aponta', (-15.0, -6.5, 4.6), (-4.8, -1.2, 3.4), 50)
    foto('dobra', (-14, -22, 6), (0, 0, 2.8), 62, paisagem)


main()
