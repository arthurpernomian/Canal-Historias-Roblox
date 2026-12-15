"""O Kromo novo (15/12/2026): "tire o capuz de zumbi do kromo. Ele vai mudar um pouquinho. quero que ele se pareça
com isso. Deixe de moletom verde e boné para o lado" [usuário], com a imagem em
cerebro/biblia/referencias-r6/kromo-novo-ref.jpg.

O que vem da referência [observado]: corpo R6 de brinquedo; moletom com o capuz abaixado nas costas, cordões
brancos, bolso canguru e punhos e barra canelados; mãos de verdade (não só a ponta do braço pintada); alças de
mochila; calça preta cargo com bolso na lateral; tênis preto de sola branca; cabelo castanho bagunçado saindo do
boné; rosto simples (olhos pretos e sorriso). Fica de fora: o texto "ROBLOX" do moletom (é marca, e as imagens do
canal não levam texto). Do Kromo de antes ficam o moletom verde e o nome.
As medidas continuam as do R6: 5,2 studs, juntas nos mesmos lugares; o braço é manga (1,4) + punho + mão, e a perna
é calça (1,5) + tênis, somando os mesmos 2 studs.
"""
import math

import bpy
from mathutils import Vector

import estilo

r6 = estilo.r6
VERDE, VERDE_ESC = '#5cc43a', '#3f9a2a'
PELE = '#e9bd94'


def _filho(o, pai):
    o.parent = pai
    o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


def _cilindro(nome, r, prof, loc, mat, pai, rot=(0, 0, 0), verts=16):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=prof, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = nome
    o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    return _filho(o, pai)


def kromo(base=(0, 0, 0), nome='kromo'):
    """Sobre a base definitiva (boneco.py): moletom verde com punho canelado, mãos, calça preta e tênis."""
    import boneco
    x0, y0, z0 = base
    bloco, mat_cor = r6.bloco, estilo.mat_cor
    verde = mat_cor(nome + '_moletom', VERDE, 0.6)
    verde_e = mat_cor(nome + '_canelado', VERDE_ESC, 0.65)
    mochila = mat_cor(nome + '_mochila', '#141416', 0.5)
    cabelo = mat_cor(nome + '_cabelo', '#6a3a1c', 0.45)
    bone = mat_cor(nome + '_bone', '#131315', 0.4)
    preto = mat_cor(nome + '_calca', '#1d1e22', 0.65)
    J, pele = boneco.boneco(nome, PELE, verde, verde, verde_e, preto, '#151517', '#f1f0ec', base)
    tronco = J['tronco']
    bloco(nome + '_barra', (2.05, 1.05, 0.26), (x0, y0, z0 + 2.13), {'frente': verde_e}, tronco, chanfro=0.1)
    bloco(nome + '_bolso', (1.3, 0.08, 0.55), (x0, y0 - 0.51, z0 + 2.58), {'frente': verde}, tronco, chanfro=0.04)
    bloco(nome + '_capuz', (1.5, 0.6, 0.5), (x0, y0 + 0.32, z0 + 4.02), {'frente': verde}, tronco, chanfro=0.22)
    bloco(nome + '_gola', (1.1, 0.3, 0.16), (x0, y0 - 0.32, z0 + 3.98), {'frente': verde}, tronco, chanfro=0.07)
    corda = mat_cor(nome + '_corda', '#f4f4f2', 0.5)
    for sx in (-1, 1):
        _cilindro(nome + '_cordao', 0.03, 0.6, (x0 + 0.22 * sx, y0 - 0.53, z0 + 3.62), corda, tronco)
        _cilindro(nome + '_ponta', 0.045, 0.1, (x0 + 0.22 * sx, y0 - 0.53, z0 + 3.28), corda, tronco)
        bloco(nome + '_cargo', (0.08, 0.55, 0.5), (x0 + 0.99 * sx, y0, z0 + 1.3), {'frente': preto},
              J['quadril_' + ('d' if sx < 0 else 'e')], chanfro=0.03)
    bloco(nome + '_mochila', (1.6, 0.55, 1.6), (x0, y0 + 0.78, z0 + 3.05), {'frente': mochila}, tronco, chanfro=0.2)
    for sx in (-1, 1):
        bloco(nome + '_alca', (0.2, 0.06, 1.75), (x0 + 0.68 * sx, y0 - 0.53, z0 + 3.1), {'frente': mochila}, tronco,
              chanfro=0.02)
        bloco(nome + '_alca_c', (0.2, 1.15, 0.07), (x0 + 0.68 * sx, y0 + 0.05, z0 + 4.03), {'frente': mochila}, tronco,
              chanfro=0.02)
    cab = boneco.cabeca(J, PELE)
    c = cab.matrix_world.translation.copy()
    # boné virado para o lado: copa em domo, aba oval apontando para a direita dele e um pouco para a frente
    # (1º retrato, 15/12: a copa larga parecia capacete e a aba fina de lado sumia de frente)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.635, segments=32, ring_count=16, location=c + Vector((0, 0.02, 0.36)))
    copa = bpy.context.object
    copa.scale = (1.0, 1.0, 0.74)
    copa.data.materials.append(bone)
    bpy.ops.object.shade_smooth()
    _filho(copa, cab)
    _cilindro(nome + '_faixa', 0.63, 0.14, c + Vector((0, 0.02, 0.3)), bone, cab, verts=40)
    ang = math.radians(-160)          # direção da aba (de cima): -X e um pouco para a frente (-Y)
    d = Vector((math.cos(ang), math.sin(ang), 0))
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.56, depth=0.07, location=c + d * 0.62 + Vector((0, 0, 0.27)))
    aba = bpy.context.object
    aba.scale = (1.0, 0.7, 1.0)
    aba.rotation_euler = (0, 0, ang)
    aba.rotation_mode = 'ZYX'
    aba.rotation_euler = (0, math.radians(8), ang)
    aba.data.materials.append(bone)
    bpy.ops.object.shade_smooth()
    _filho(aba, cab)
    _cilindro(nome + '_botao', 0.07, 0.06, c + Vector((0, 0.02, 0.83)), bone, cab)
    # cabelo castanho bagunçado saindo do boné: franja grossa na testa, mechas cheias nos lados e atrás
    mechas = [  # (x, y, z) relativos ao centro da cabeça, raio, comprimento, rotação (graus)
        (-0.42, -0.5, 0.3, 0.22, 0.42, (128, 0, -40)), (0.02, -0.6, 0.36, 0.18, 0.3, (118, 0, 6)),
        (0.42, -0.48, 0.3, 0.22, 0.46, (128, 0, 48)), (0.56, -0.18, 0.22, 0.25, 0.62, (130, 0, 75)),
        # a franja fica só na testa e nas têmporas (antes tampava os olhos)
        (0.6, 0.18, 0.2, 0.26, 0.62, (125, 0, 105)), (0.42, 0.46, 0.2, 0.26, 0.62, (125, 0, 145)),
        (0.0, 0.6, 0.2, 0.28, 0.62, (125, 0, 180)), (-0.42, 0.46, 0.2, 0.26, 0.62, (125, 0, -145)),
        (-0.6, 0.12, 0.16, 0.22, 0.5, (130, 0, -100)), (-0.48, -0.3, 0.22, 0.22, 0.5, (135, 0, -55)),
    ]
    for k, (x, y, z, r, comp, rot) in enumerate(mechas):
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=r, radius2=0.02, depth=comp,
                                        location=c + Vector((x, y, z)),
                                        rotation=tuple(math.radians(a) for a in rot))
        o = bpy.context.object
        o.name = f'{nome}_mecha{k}'
        o.data.materials.append(cabelo)
        bpy.ops.object.shade_smooth()
        _filho(o, cab)
    return J
