"""Fotos de prova. Uso: blender -b --python conferir.py -- SAIDA [kromo|rostos|grupo|cabelos ...]"""
import os
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
saida, *quais = sys.argv[sys.argv.index('--') + 1:]
quais = quais or ['kromo', 'rostos', 'grupo']
bpy.ops.wm.read_factory_settings(use_empty=True)
import blocos as B  # noqa: E402

estilo, r6 = B.estilo, B.r6
cena = bpy.context.scene
cena.render.engine = 'BLENDER_EEVEE'
cena.eevee.taa_render_samples, cena.eevee.use_raytracing, cena.eevee.use_shadows = 48, True, True
cena.view_settings.view_transform = 'Standard'
w = bpy.data.worlds.new('ceu')
w.use_nodes = True
nt = w.node_tree
bg = nt.nodes['Background']
gr, tc, sp = nt.nodes.new('ShaderNodeValToRGB'), nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeSeparateXYZ')
gr.color_ramp.elements[0].color, gr.color_ramp.elements[1].color = (1.0, 0.72, 0.45, 1), (0.1, 0.33, 0.75, 1)
gr.color_ramp.elements[1].position = 0.45
nt.links.new(tc.outputs['Generated'], sp.inputs[0])
nt.links.new(sp.outputs['Z'], gr.inputs[0])
nt.links.new(gr.outputs[0], bg.inputs['Color'])
bg.inputs['Strength'].default_value = 0.75
cena.world = w
bpy.ops.mesh.primitive_plane_add(size=300)
bpy.context.object.data.materials.append(estilo.mat_cor('chao', '#5f8fb0', 0.6, relevo=False))


def luz(tipo, pos, alvo, energia, cor, tam):
    bpy.ops.object.light_add(type=tipo, location=pos)
    o = bpy.context.object
    o.data.energy, o.data.color = energia, cor
    if tipo == 'AREA':
        o.data.size = tam
    else:
        o.data.angle = tam
    o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()


luz('SUN', (-6, -9, 9), (0, 0, 3), 2.9, (1.0, 0.92, 0.8), 0.06)
luz('AREA', (8, -9, 4), (0, 0, 3), 260, (0.75, 0.87, 1.0), 8)
luz('AREA', (3, 8, 9), (0, 0, 4), 900, (1.0, 0.85, 0.65), 4)
cd = bpy.data.cameras.new('cam')
cd.sensor_fit, cd.sensor_height = 'VERTICAL', 36
cam = bpy.data.objects.new('cam', cd)
cena.collection.objects.link(cam)
cena.camera = cam


def foto(nome, loc, alvo, lente, res):
    cena.render.resolution_x, cena.render.resolution_y = res
    cd.lens, cam.location = lente, loc
    cam.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cena.render.filepath = os.path.join(os.path.abspath(saida), nome + '.png')
    bpy.ops.render.render(write_still=True)


V = (810, 1080)
if 'cabelos' in quais:
    import cabelos
    for n in [k for k in cabelos.TOPOS if k in quais] or ('solto', 'espetado', 'panela'):
        K = B.kromo(topo=cabelos.TOPOS[n])
        r6.pose(K, 1)
        estilo.rosto(K, 1, 'confiante', 'lado')
        if n == 'panela':
            estilo.rosto(K, 1, 'arregalado', 'o')
        elif '-espetado' in n or n == 'touca-solto':
            estilo.rosto(K, 1, 'feliz', 'grin')
        if n in cabelos.cortes.ROSTOS:
            estilo.rosto(K, 1, *cabelos.cortes.ROSTOS[n])
        foto(n + '1', (0, -17, 3.6), (0, 0, 3.0), 72, V)
        foto(n + '2', (-3.4, -8.2, 5.4), (0, 0, 4.75), 84, V)
        foto(n + '3', (6, 7.5, 6.2), (0, 0, 4.75), 84, V)
        if n.startswith('ref-') or n == 'oficial':                                         # mesma câmera das referências, para comparar
            if not n.startswith('ref-b'):
                foto(n + '4', (-0.3, -8.5, 4.35), (0, 0, 4.75), 105, (900, 900))
                foto(n + '5', (0, 9, 5.6), (0, 0, 4.75), 100, (900, 900))
            else:
                foto(n + '4', (1.6, -8.0, 5.0), (0, 0, 4.72), 100, (900, 900))
        for o in [K['raiz'], *K['raiz'].children_recursive]:
            bpy.data.objects.remove(o, do_unlink=True)
K = B.kromo()
if 'kromo' in quais:
    estilo.rosto(K, 1, 'aberto', 'reta')
    foto('k1frente', (0, -17, 3.6), (0, 0, 3.0), 72, V)
    foto('k2tres', (-9, -13, 5), (0, 0, 3.0), 72, V)
    foto('k3costas', (8, 13, 5.5), (0, 0, 3.0), 72, V)
    r6.pose(K, 2, ombro_d=1.9, ombro_e=-0.5, quadril_d=-0.6, quadril_e=0.6, cabeca=(0.0, -0.3))
    estilo.rosto(K, 2, 'gargalhada', 'gargalhada')
    cena.frame_set(2)
    foto('k4corre', (-8, -13, 3.2), (0, 0, 3.0), 68, V)
if 'rostos' in quais:
    r6.pose(K, 3)
    pares = [('aberto', 'reta'), ('confiante', 'lado'), ('gargalhada', 'gargalhada'), ('bravo', 'brava'), ('triste', 'triste'),
             ('arregalado', 'o'), ('medo', 'medo'), ('feliz', 'grin')]
    gotas = B.lagrimas(K, False)
    for i, (o, b) in enumerate(pares):
        estilo.rosto(K, 3 + i, o, b)
        cena.frame_set(3 + i)
        for g in gotas:
            g.hide_render = o != 'triste'
        foto(f'r{i}', (-1.2, -7.2, 4.9), (0, 0, 4.72), 92, (480, 480))
    for g in gotas:
        g.hide_render = True
if 'grupo' in quais:
    r6.pose(K, 20)
    estilo.rosto(K, 20, 'confiante', 'lado')
    K['raiz'].location.x = -6.3
    N, G, P = B.nina((-2.1, 0, 0)), B.gervasio((2.1, 0, 0)), B.professora((6.3, 0, 0))
    estilo.rosto(N, 20, 'feliz', 'grin')
    estilo.rosto(G, 20, 'aberto', 'sorriso')
    estilo.rosto(P, 20, 'bravo', 'brava')
    cena.frame_set(20)
    foto('g1', (0, -27, 4.4), (0, 0, 3.0), 108, (1600, 800))
    foto('g2', (-14, -22, 6.5), (0, 0, 3.0), 108, (1600, 800))
    for i, x in enumerate((-6.3, -2.1, 2.1, 6.3)):                       # de perto, um por um
        foto(f'g3{i}', (x - 4.2, -9.5, 5.2), (x, 0, 3.35), 72, (800, 1000))
