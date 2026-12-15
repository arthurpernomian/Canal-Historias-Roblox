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
    # aba: virada para a direita dele e bem para a frente, mais grossa e inclinada para baixo na ponta
    # (prova 5, 15/12: a aba quase sumia de frente). Rotação XYZ: primeiro inclina, depois vira.
    ang = math.radians(-138)          # direção da aba (de cima): -X e para a frente (-Y)
    d = Vector((math.cos(ang), math.sin(ang), 0))
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.6, depth=0.1, location=c + d * 0.66 + Vector((0, 0, 0.25)))
    aba = bpy.context.object
    aba.name = nome + '_aba'
    aba.scale = (1.0, 0.72, 1.0)
    aba.rotation_mode = 'XYZ'
    aba.rotation_euler = (0, math.radians(11), ang)
    mod = aba.modifiers.new('arredonda', 'BEVEL')
    mod.width, mod.segments = 0.035, 3
    aba.data.materials.append(bone)
    bpy.ops.object.shade_smooth()
    _filho(aba, cab)
    _cilindro(nome + '_botao', 0.07, 0.06, c + Vector((0, 0.02, 0.83)), bone, cab)
    # cabelo castanho saindo POR BAIXO da faixa do boné (prova 5: as mechas furavam a copa e pareciam chifres).
    # Cada mecha nasce dentro da cabeça, logo abaixo da faixa (z 0,26), e sai para fora e para baixo.
    # (azimute em graus: -90 = frente, 0 = esquerda dele (+X), 180 = direita; inclinação para baixo; comprimento;
    #  raio da base)
    mechas = [
        # franja: curta, quase deitada na testa, puxada para o lado da aba
        (-118, 32, 0.40, 0.17), (-98, 28, 0.36, 0.16), (-78, 30, 0.34, 0.15), (-60, 36, 0.38, 0.16),
        # lados (por cima das orelhas) e atrás
        (-38, 48, 0.46, 0.19), (-12, 55, 0.5, 0.2), (15, 58, 0.5, 0.2), (45, 62, 0.5, 0.21),
        (80, 64, 0.52, 0.22), (115, 62, 0.5, 0.21), (150, 58, 0.48, 0.2), (178, 54, 0.46, 0.19),
        (-150, 48, 0.42, 0.18),
    ]
    for k, (az, incl, comp, r) in enumerate(mechas):
        a, b = math.radians(az), math.radians(incl)
        base_ = c + Vector((0.47 * math.cos(a), 0.47 * math.sin(a), 0.26))
        dirc = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), -math.sin(b)))
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=r, radius2=0.025, depth=comp,
                                        location=base_ + dirc * (comp / 2))
        o = bpy.context.object
        o.name = f'{nome}_mecha{k}'
        o.scale = (1.0, 0.55, 1.0)                       # mecha achatada, não espeto redondo
        o.rotation_mode = 'QUATERNION'
        q_ = dirc.to_track_quat('Z', 'Y')
        o.rotation_quaternion = q_
        o.data.materials.append(cabelo)
        bpy.ops.object.shade_smooth()
        _filho(o, cab)
    return J
