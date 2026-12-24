"""Perfil com medo [usuário, 24/12/2026: "quero uma imagem dele com medo e alguma coisa assustadora atrás"]: o Kromo apavorado na frente e a criatura do S15
atrás dele, no escuro, com a cabeça por cima do ombro e os olhos acesos.
Uso: blender -b --python perfil_medo.py -- SAIDA --lugar medo --tempos 0.5 --res 1600x1600 --amostras 64"""
import math
import os
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', '3d', 's04-armario'), os.path.join(AQUI, '..', '3d', 's15-criatura'), os.path.join(AQUI, '..', '3d', 's11-rolo'),
                os.path.join(AQUI, '..', 'testes', '2026-12-16-bonecos-blocos')]
import motor as M  # noqa: E402
from motor import ator, luz, plano  # noqa: E402

ALTURA = 15.0


def criatura():
    import criatura_scp as CR
    antes = set(bpy.data.objects)
    CR.criar('mulher')
    novos = [o for o in bpy.data.objects if o not in antes]
    bpy.context.view_layer.update()
    raiz = bpy.data.objects.new('ela', None)
    bpy.context.scene.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            mw = o.matrix_world.copy()
            o.parent = raiz
            o.matrix_world = mw
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in novos:
        if o.type == 'MESH':
            e = o.evaluated_get(dg)
            me = e.to_mesh()
            pts += [e.matrix_world @ me.vertices[i].co for i in range(0, len(me.vertices), 9)]
            e.to_mesh_clear()
    zmin, zmax = min(p.z for p in pts), max(p.z for p in pts)
    cx, cy = sum(p.x for p in pts) / len(pts), sum(p.y for p in pts) / len(pts)
    s = ALTURA / (zmax - zmin)
    raiz.scale = (s, s, s)
    raiz.location = (-cx * s + 3.2, -cy * s + 7.5, -zmin * s - 6.8)        # atrás, à direita do Kromo; a cabeça um pouco acima da dele
    bpy.context.view_layer.update()
    olhos = [o for o in bpy.data.objects if o.name.startswith('olhar')]
    CR.olhar_para(olhos, bpy.context.scene.camera) if bpy.context.scene.camera else None
    m = bpy.data.materials.new('olho_brilho_perfil')
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Emission Color'].default_value = (0.75, 0.92, 1.0, 1)
    b.inputs['Emission Strength'].default_value = 35.0
    for o in olhos:
        r = o.get('raio', 0.05)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * s * 1.05, location=o.matrix_world.translation)
        g = bpy.context.object
        g.data.materials.append(m)
        g.parent = o
        g.matrix_parent_inverse = o.matrix_world.inverted()


def medo(cena):
    criatura()
    luz('chave', 'AREA', (-5, -9, 7), (0, 0, 4.5), 5, {'noite': (420, (0.55, 0.65, 1.0))})
    luz('recorte_ela', 'AREA', (7, 4, 12), (3, 7, 7), 6, {'noite': (900, (0.4, 0.8, 0.85))}, sombra=False)
    luz('baixo', 'AREA', (0, -6, 1), (0, 0, 4.5), 4, {'noite': (160, (0.3, 0.9, 0.6))}, sombra=False)
    M.CEU['noite'] = ((0.03, 0.07, 0.09), (0.01, 0.02, 0.03), 0.6, 0.02)


H = [plano(0, 1, 'medo', [(-0.6, -8.0, 4.9)] * 2, [(0.6, 0, 5.4)] * 2, (40,) * 2, luz=150, clima='noite', nome='medo', entra=False,
           quem={'kromo': ator((0, 0, -0.2), cara=[(0, 'panico')], gestos=[(0, dict(ombro_d=0.6, ombro_e=0.6, abre_d=1.9, abre_e=1.9, tronco=-0.05, tomba=0.08))],
                              olha=[(0, 35, 0)], treme=0.0)})]

if __name__ == '__main__':
    M.roda(H, {'medo': medo, 'quem': {'kromo': lambda nome: M.B.kromo(nome=nome)}})
