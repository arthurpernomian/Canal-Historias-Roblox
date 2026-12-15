"""Teste da identidade visual 3D: o Kromo de blocos andando num corredor de escola, no Blender.

Versão 1 (10/12/2026): 4 planos de 2,5 s, Cycles na CPU da nuvem.
Versão 2 (15/12/2026): itens 1 a 5 da parte 11 de `cerebro/3d/receita-3d.md` (câmera do Ryex,
enquadramento pelo topo do capuz, luz de janela com contraluz e névoa, AgX + pós no compositor, Eevee na
placa de vídeo, 1080x1920 a 60 qps, borrão de movimento e profundidade de campo). A pedido do usuário, a
cena passou de 10 para 30 s: depois do susto ele anda até o armário, estica a mão e a porta estoura em luz
verde (26 planos, ~52 cortes por minuto).

Tudo é feito por código (bpy): o personagem (R6, peças soltas presas em juntas), o cenário, a animação e as câmeras.
Uso (no PC com o Blender 5.x):
  blender -b --python cena_kromo_corredor.py -- SAIDA_DIR [--motor eevee|cycles] [--quadros 1-600]
          [--res 1080x1920] [--amostras 32] [--salvar cena.blend] [--conferir]
Rende PNGs de 16 bits em SAIDA_DIR (q0001.png...), pulando os que já existem (retoma se cair).
Junte com o ffmpeg a 60 qps (ver LEIAME.md). --conferir só mede o enquadramento, sem renderizar.
"""
import argparse
import math
import os
import sys

import bpy
import addon_utils  # noqa: E402 (só existe depois do bpy)
from mathutils import Vector

try:
    from PIL import Image, ImageDraw
except ImportError:  # o Python do Blender não traz o Pillow: instalado à parte (ver LEIAME.md)
    sys.path.append(os.environ.get('KROMO_PYLIBS', os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-pylibs')))
    from PIL import Image, ImageDraw

QPS = 60
DUR = 30.0         # segundos de vídeo (15/12: o usuário pediu 30 s para avaliar)
N = round(DUR * QPS)
PAR = 6.4          # segundo em que ele para (cai no corte do close de susto)
VEL = 3.2          # unidades por segundo
Y0 = 12.0
Y_PARA = Y0 - VEL * PAR
ARMARIO_Y = round(Y_PARA - 6)
TREME = PAR - 0.9  # o armário começa a tremer e brilhar (aparece no plano 6)
VIRA = 7.5         # ele vira a cabeça para o armário
# a continuação (10 a 30 s): anda devagar até o armário, vira, chega perto, estica a mão, a porta estoura
ANDA2 = (10.0, 14.5)          # anda devagar (com medo)
Y2 = ARMARIO_Y - 1.5          # para aqui: a mão esquerda fica na frente do armário quando ele virar
GIRA = 15.0                   # vira o corpo para o armário (0,4 s)
ANDA3 = (15.6, 16.8)          # dois passos até o armário
X_FIN = -1.4                  # onde para (a mão esticada alcança a porta)
ALCANCA = 17.4                # começa a esticar o braço (1,2 s)
ABRE = 19.6                   # a porta estoura e ele pula para trás
TOPO = 6.5         # ponto mais alto do capuz (z) com ele em pé
OLHOS = 4.95       # altura dos olhos (z)


def q(seg):
    """Segundo -> quadro (o quadro 1 é o tempo 0)."""
    return round(seg * QPS) + 1


def ajustar(obj, **v):
    """Liga um ajuste se ele existir nesta versão do Blender (os nomes mudam entre versões)."""
    for k, val in v.items():
        try:
            setattr(obj, k, val)
        except (AttributeError, TypeError, ValueError) as e:
            print(f'  aviso: {type(obj).__name__}.{k} = {val!r} não deu ({e})', flush=True)


def mat(nome, cor, rug=0.55, emissao=None, forca=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    if emissao:
        b.inputs['Emission Color'].default_value = (*emissao, 1)
        b.inputs['Emission Strength'].default_value = forca
    return m


def hexa(h):
    h = h.lstrip('#')
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


def caixa(nome, tam, pos, m, pai=None, chanfro=0.0, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    o = bpy.context.object
    o.name = nome
    o.scale = tam
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot:
        o.rotation_euler = rot
    if chanfro:
        mod = o.modifiers.new('chanfro', 'BEVEL')
        mod.width, mod.segments = chanfro, 2
    o.data.materials.append(m)
    if pai:
        prender(o, pai)
    return o


def prender(o, pai):
    o.parent = pai
    o.matrix_parent_inverse = pai.matrix_world.inverted()


def junta(nome, pos, pai=None):
    e = bpy.data.objects.new(nome, None)
    e.location = pos
    bpy.context.collection.objects.link(e)
    bpy.context.view_layer.update()
    if pai:
        prender(e, pai)
    return e


def rosto(arq, tipo):
    """O rosto 2D do Kromo (como no Roblox: um desenho na frente da cabeça)."""
    L = 512
    im = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    preto, branco = (20, 16, 16, 255), (255, 255, 255, 255)
    if tipo == 'confiante':
        for x in (150, 362):
            d.ellipse((x - 34, 170, x + 34, 290), fill=preto)
            d.ellipse((x - 4, 186, x + 18, 212), fill=branco)
        d.line((92, 150, 200, 118), fill=preto, width=22)
        d.line((312, 128, 420, 128), fill=preto, width=22)
        d.chord((120, 250, 400, 450), 10, 170, fill=branco, outline=preto, width=14)
        for x in (190, 256, 322):
            d.line((x, 352, x, 440), fill=preto, width=6)
    else:  # susto
        for x in (150, 362):
            d.ellipse((x - 62, 120, x + 62, 270), fill=branco, outline=preto, width=14)
            d.ellipse((x - 20, 180, x + 20, 226), fill=preto)
        d.line((88, 92, 200, 70), fill=preto, width=20)
        d.line((312, 70, 424, 92), fill=preto, width=20)
        d.ellipse((200, 320, 312, 450), fill=(120, 30, 40, 255), outline=preto, width=14)
    im.save(arq)


def plano_rosto(nome, arq, pos, pai):
    bpy.ops.mesh.primitive_plane_add(size=1, location=pos, rotation=(math.radians(90), 0, 0))
    o = bpy.context.object
    o.name = nome
    o.scale = (1.5, 1.5, 1)
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(arq)
    nt.links.new(tex.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(tex.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.6
    o.data.materials.append(m)
    o.visible_shadow = False
    prender(o, pai)
    return o


def kromo(tmp):
    verde, verde_esc = hexa('#8fe01f'), hexa('#1f4a22')
    M = {'moletom': mat('moletom', verde), 'punho': mat('punho', verde_esc), 'pele': mat('pele', hexa('#f0a868')),
         'calca': mat('calca', hexa('#3a3a40'), 0.8), 'tenis': mat('tenis', hexa('#f2f2f2'), 0.4),
         'sola': mat('sola', hexa('#a6f03c'), 0.4), 'cabelo': mat('cabelo', hexa('#1c1a1a'), 0.7),
         'olho': mat('olho', hexa('#ffffff'), 0.3),
         'pupila': mat('pupila', hexa('#111111'), 0.3), 'curativo': mat('curativo', hexa('#f3b98a')),
         'cordao': mat('cordao', hexa('#1c1a1a'))}
    raiz = junta('kromo', (0, 0, 0))
    corpo = junta('corpo', (0, 0, 2.0), raiz)   # sobe e desce no passo
    J = {'raiz': raiz, 'corpo': corpo}
    caixa('tronco', (2.0, 1.05, 2.0), (0, 0, 3.0), M['moletom'], corpo, 0.06)
    caixa('bolso', (1.1, 0.12, 0.6), (0, -0.55, 2.45), M['moletom'], corpo, 0.04)
    for x in (-0.22, 0.22):
        caixa('cordao', (0.07, 0.07, 0.75), (x, -0.56, 3.5), M['cordao'], corpo)
    for lado, x in (('e', -0.5), ('d', 0.5)):
        q = junta('quadril_' + lado, (x, 0, 2.0), corpo)
        J['quadril_' + lado] = q
        caixa('perna', (0.98, 1.0, 1.75), (x, 0, 1.2), M['calca'], q, 0.05)
        caixa('tenis', (1.04, 1.45, 0.42), (x, -0.2, 0.3), M['tenis'], q, 0.1)
        caixa('sola', (1.1, 1.52, 0.13), (x, -0.2, 0.065), M['sola'], q, 0.03)
    for lado, x in (('e', -1.5), ('d', 1.5)):
        o = junta('ombro_' + lado, (x, 0, 3.85), corpo)
        J['ombro_' + lado] = o
        caixa('braco', (0.98, 1.0, 1.55), (x, 0, 3.22), M['moletom'], o, 0.06)
        caixa('punho', (1.06, 1.08, 0.32), (x, 0, 2.38), M['punho'], o, 0.04)
        caixa('mao', (0.86, 0.9, 0.36), (x, 0, 2.1), M['pele'], o, 0.08)
    pesc = junta('pescoco', (0, 0, 4.0), corpo)
    J['pescoco'] = pesc
    J['cabeca'] = caixa('cabeca', (1.7, 1.6, 1.6), (0, 0, 4.85), M['pele'], pesc, 0.22)
    # o capuz de zumbi: uma bola de poucas faces com a frente aberta
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.38, location=(0, 0.12, 5.0))
    capuz = bpy.context.object
    capuz.name = 'capuz'
    me = capuz.data
    tirar = [p.index for p in me.polygons if p.center.y < -0.62 and p.center.z < 0.72]
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in tirar], context='FACES')
    bm.to_mesh(me)
    bm.free()
    capuz.modifiers.new('grosso', 'SOLIDIFY').thickness = 0.1
    capuz.data.materials.append(M['moletom'])
    prender(capuz, pesc)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.36, segments=16, ring_count=8, location=(-0.52, -0.72, 6.02))
    olho = bpy.context.object
    olho.data.materials.append(M['olho'])
    prender(olho, pesc)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, segments=12, ring_count=6, location=(-0.5, -1.04, 5.98))
    pup = bpy.context.object
    pup.data.materials.append(M['pupila'])
    prender(pup, pesc)
    for g in (40, -40):
        caixa('curativo', (0.62, 0.06, 0.2), (0.55, -0.9, 5.9), M['curativo'], pesc, 0.03, rot=(math.radians(-38), math.radians(g), 0))
    for k, x in enumerate((-0.72, -0.42, -0.1, 0.22, 0.52, 0.78)):  # o cabelo espetado na testa
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.26, depth=0.6, location=(x, -0.78, 5.42 - 0.05 * (k % 2)),
                                        rotation=(math.radians(200), math.radians((x) * 25), 0))
        c = bpy.context.object
        c.data.materials.append(M['cabelo'])
        prender(c, pesc)
    caixa('cabelo_base', (1.72, 1.5, 0.35), (0, 0.05, 5.55), M['cabelo'], pesc, 0.1)
    rosto(os.path.join(tmp, 'rosto-confiante.png'), 'confiante')
    rosto(os.path.join(tmp, 'rosto-susto.png'), 'susto')
    J['rosto_a'] = plano_rosto('rosto_confiante', os.path.join(tmp, 'rosto-confiante.png'), (0, -0.815, 4.82), pesc)
    J['rosto_b'] = plano_rosto('rosto_susto', os.path.join(tmp, 'rosto-susto.png'), (0, -0.815, 4.82), pesc)
    return J


def corredor():
    piso = bpy.data.materials.new('piso')
    piso.use_nodes = True
    nt = piso.node_tree
    xad = nt.nodes.new('ShaderNodeTexChecker')
    xad.inputs['Scale'].default_value = 30
    xad.inputs['Color1'].default_value = (*hexa('#f4f1fb'), 1)
    xad.inputs['Color2'].default_value = (*hexa('#b9b3e6'), 1)
    coord = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(coord.outputs['Object'], xad.inputs['Vector'])
    b = nt.nodes['Principled BSDF']
    nt.links.new(xad.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.25
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0))
    ch = bpy.context.object
    ch.scale = (8, 60, 1)
    ch.data.materials.append(piso)
    amarelo, laranja = mat('parede', hexa('#ffc928'), 0.7), mat('faixa', hexa('#ff8a1e'), 0.7)
    azul, azul_esc = mat('armario', hexa('#2f7de1'), 0.35), mat('armario_det', hexa('#1c56a8'), 0.4)
    teto = mat('teto', hexa('#f6efe2'), 0.9)
    for x in (-4.05, 4.05):
        caixa('parede', (0.1, 60, 9), (x, 0, 4.5), amarelo)
        caixa('faixa', (0.14, 60, 0.6), (x, 0, 6.6), laranja)
        caixa('rodape', (0.16, 60, 0.35), (x, 0, 0.17), laranja)
    caixa('teto', (8.2, 60, 0.1), (0, 0, 9.05), teto)
    caixa('fundo', (8.2, 0.1, 9), (0, -30, 4.5), amarelo)
    caixa('porta_fundo', (3.2, 0.14, 6.2), (0, -29.95, 3.1), mat('porta_azul', hexa('#2f7de1'), 0.4))
    # receita B (parte 3): o fim do corredor (atrás do Kromo) tem uma janela grande; o sol baixo de fim
    # de tarde entra por ela, risca a névoa e acende o contorno. A parede é montada em volta do vão.
    caixa('fundo2_esq', (1.5, 0.1, 9), (-3.35, 30, 4.5), amarelo)
    caixa('fundo2_dir', (1.5, 0.1, 9), (3.35, 30, 4.5), amarelo)
    caixa('fundo2_baixo', (5.2, 0.1, 2.0), (0, 30, 1.0), amarelo)
    caixa('fundo2_cima', (5.2, 0.1, 2.0), (0, 30, 8.0), amarelo)
    caixilho = mat('caixilho', hexa('#3b3530'), 0.6)
    caixa('caixilho_v', (0.16, 0.16, 5.0), (0, 30, 4.5), caixilho)
    caixa('caixilho_h', (5.2, 0.16, 0.16), (0, 30, 4.6), caixilho)
    bpy.ops.object.light_add(type='SUN', location=(0, 40, 9))
    sol = bpy.context.object
    sol.name = 'sol'
    sol.data.energy, sol.data.color, sol.data.angle = 6.0, (1.0, 0.78, 0.52), math.radians(2.5)
    direcao = Vector((0.18, -1.0, -math.tan(math.radians(12))))  # vem de +y, baixo (12°), um pouco de lado
    sol.rotation_euler = direcao.to_track_quat('-Z', 'Y').to_euler()
    # teto: menos luz que na versão 1 (10 x 130 W) e com sobra de escuro entre as luminárias
    luz = mat('luz', (1, 1, 1), 0.5, emissao=(1, 0.86, 0.66), forca=9.0)
    for y in range(-24, 30, 12):
        caixa('luminaria', (2.6, 1.2, 0.12), (0, y, 8.95), luz)
        bpy.ops.object.light_add(type='AREA', location=(0, y, 8.7))
        a = bpy.context.object
        a.data.shape, a.data.size, a.data.size_y = 'RECTANGLE', 2.6, 1.2
        a.data.energy, a.data.color = 90, (1, 0.82, 0.6)
    especial = None
    for y in range(-28, 29):  # os armários na parede da esquerda
        if y % 9 == 4 and y != ARMARIO_Y:  # os vãos entre os armários (nunca no armário da história)
            continue
        o = caixa('armario', (0.6, 0.94, 5.4), (-3.7, y, 2.7), azul, chanfro=0.04)
        if y == ARMARIO_Y:  # o armário da história ganha uma porta que abre (dobradiça no lado -y)
            especial = o
            dobradica = junta('dobradica', (-3.36, y - 0.46, 2.7), especial)
            porta_mat = mat('porta_armario', hexa('#2f7de1'), 0.35, emissao=(0.3, 1.0, 0.25), forca=0.0)
            caixa('porta_armario', (0.05, 0.92, 5.3), (-3.36, y, 2.7), porta_mat, dobradica, 0.02)
            caixa('grade', (0.04, 0.5, 0.5), (-3.33, y, 4.5), azul_esc, dobradica)
            caixa('puxador', (0.08, 0.1, 0.3), (-3.31, y + 0.3, 2.8), bpy.data.materials['metal'], dobradica)
            continue
        caixa('grade', (0.04, 0.5, 0.5), (-3.39, y, 4.5), azul_esc)
        caixa('puxador', (0.08, 0.1, 0.3), (-3.37, y + 0.3, 2.8), mat('metal', (0.6, 0.6, 0.65), 0.3) if y == -28 else bpy.data.materials['metal'])
    # o vidro das salas brilha quente: luz prática saindo das salas (receita B)
    porta, vidro = mat('porta', hexa('#f07818'), 0.5), mat('vidro', (0.9, 0.75, 0.55), 0.1, emissao=(1.0, 0.72, 0.42), forca=1.6)
    for y in range(-24, 28, 12):  # portas e janelas na parede da direita
        caixa('porta', (0.14, 2.6, 6.0), (3.98, y, 3.0), porta, chanfro=0.03)
        caixa('visor', (0.16, 0.9, 1.2), (3.97, y, 4.6), vidro)
        caixa('janela', (0.14, 3.6, 2.6), (3.98, y + 6, 4.6), vidro)
        caixa('moldura', (0.12, 3.9, 0.2), (3.97, y + 6, 3.2), mat('branco', (0.9, 0.9, 0.9)) if y == -24 else bpy.data.materials['branco'])
    # a luz verde que sai do armário
    bpy.ops.object.light_add(type='POINT', location=(-3.1, ARMARIO_Y, 2.8))
    lv = bpy.context.object
    lv.data.color, lv.data.energy, lv.data.shadow_soft_size = (0.3, 1.0, 0.25), 0, 0.4
    brilho = caixa('brilho', (0.06, 1.02, 5.46), (-3.42, ARMARIO_Y, 2.7), mat('brilho', (0, 0, 0), 0.5, emissao=(0.3, 1.0, 0.25), forca=0.0))
    return especial, lv, brilho, dobradica, porta_mat


def chave(o, quadro, **v):
    for k, val in v.items():
        setattr(o, k, val)
        o.keyframe_insert(k, frame=quadro)


def linear(u):
    return u


def ease_out(u):
    return 1 - (1 - u) ** 2


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def kp(t):
    """Onde o Kromo está: (x, y, giro em z). Ele olha para -y; girado -90°, olha para -x (o armário)."""
    if t < PAR:
        return 0.0, Y0 - VEL * t, 0.0
    if t < ANDA2[0]:
        return 0.0, Y_PARA, 0.0
    if t < ANDA2[1]:
        return 0.0, Y_PARA + (Y2 - Y_PARA) * (t - ANDA2[0]) / (ANDA2[1] - ANDA2[0]), 0.0
    giro = -math.radians(90) * ease_out(min(1.0, max(0.0, (t - GIRA) / 0.4)))
    x = X_FIN * min(1.0, max(0.0, (t - ANDA3[0]) / (ANDA3[1] - ANDA3[0])))
    if t >= ABRE:  # o tranco para trás
        x = X_FIN + (0.2 - X_FIN) * ease_out(min(1.0, (t - ABRE) / 0.4))
    return x, Y2, giro


def ky(t):
    return kp(t)[1]


# trechos em que ele anda: (início, fim, duração do passo em s, força do balanço)
PASSOS = [(0.0, PAR, 0.62, 1.0), (ANDA2[0], ANDA2[1], 0.9, 0.6), (ANDA3[0], ANDA3[1], 0.9, 0.6)]


def passo(t):
    """(fase, amplitude) do ciclo de andar; a amplitude sobe e desce em 0,13 s nas pontas."""
    for ini, fim, per, forca in PASSOS:
        if ini <= t < fim + 0.13:
            sobe = 1.0 if ini == 0 else min(1.0, (t - ini) / 0.13)
            desce = 1.0 if t < fim else max(0.0, 1 - (t - fim) / 0.13)
            return 2 * math.pi * t / per, forca * sobe * desce
    return 0.0, 0.0


def animar(J, especial, lv, brilho, dobradica, porta_mat):
    """A ação em segundos (vale para qualquer qps). Um quadro a mais no fim: o borrão de movimento olha adiante."""
    emissao_porta = porta_mat.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    emissao_brilho = brilho.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for f in range(1, N + 2):
        t = (f - 1) / QPS
        x, y, giro = kp(t)
        fase, amp = passo(t)
        pulo = 0.0
        if PAR <= t < PAR + 0.3:  # o pulinho de susto (18 quadros a 60 qps)
            pulo = 0.45 * math.sin(math.pi * (t - PAR) / 0.3)
        if ABRE <= t < ABRE + 0.4:  # o pulo para trás quando a porta estoura
            pulo = 0.6 * math.sin(math.pi * (t - ABRE) / 0.4)
        chave(J['raiz'], f, location=(x, y, pulo), rotation_euler=(0, 0, giro))
        chave(J['corpo'], f, location=(0, 0, 2.0 + 0.09 * abs(math.sin(fase)) * amp),
              rotation_euler=(math.radians(-4) * amp, 0, math.radians(3) * math.sin(fase) * amp))
        g = math.radians(38) * math.sin(fase) * amp
        chave(J['quadril_e'], f, rotation_euler=(g, 0, 0))
        chave(J['quadril_d'], f, rotation_euler=(-g, 0, 0))
        # braços: abertos de susto depois que ele para; meio abertos andando com medo; bem abertos no estouro
        abre = 0.0 if t < PAR else min(1.0, (t - PAR) / 0.12)
        if t >= ANDA2[0] and amp > 0:
            abre *= 0.5
        if t >= ABRE:
            abre = 1.0 + 0.8 * min(1.0, (t - ABRE) / 0.1)
        estica = 0.0  # o braço esquerdo vai até a porta (gira no ombro, sem cotovelo)
        if ALCANCA <= t < ABRE:
            estica = -math.radians(85) * suave((t - ALCANCA) / 1.2)
        elif ABRE <= t < ABRE + 0.1:
            estica = -math.radians(85) * (1 - (t - ABRE) / 0.1)
        balanco = 1 - min(1.0, abre)
        chave(J['ombro_e'], f, rotation_euler=(-g * 0.9 * balanco + estica, math.radians(-28) * abre * (0.3 if estica else 1), 0))
        chave(J['ombro_d'], f, rotation_euler=(g * 0.9 * balanco, math.radians(28) * abre, 0))
        vira = 0.0  # a cabeça vira para o armário em 0,12 s; volta quando o corpo gira
        if t > VIRA:
            vira = -math.radians(32) * ease_out(min(1.0, (t - VIRA) / 0.12))
            if t > GIRA:
                vira *= 1 - ease_out(min(1.0, (t - GIRA) / 0.4))
        chave(J['pescoco'], f, rotation_euler=(math.radians(3) * math.sin(fase * 2) * amp, 0,
                                               vira - math.radians(4) * math.sin(fase) * amp))
        for nome, some in (('rosto_a', t >= PAR), ('rosto_b', t < PAR)):
            J[nome].hide_render = some
            J[nome].keyframe_insert('hide_render', frame=f)
        # o armário: treme e brilha (mais forte perto do estouro); a porta abre em 0,25 s; a luz explode e fica
        if t >= TREME:
            k = (t - TREME) * 30  # a tremida foi afinada a 30 qps
            forca = 0.5 + 0.5 * math.sin(k * 1.3)
            tr = 1.0 + max(0.0, min(1.0, (t - 17.0) / (ABRE - 17.0))) if t < ABRE else 0.25
            chave(especial, f, rotation_euler=(0, math.radians(1.6) * tr * math.sin(k * 2.9), math.radians(2.2) * tr * math.sin(k * 2.3)))
            if t < ABRE:
                lv.data.energy = 900 * (0.5 + 0.5 * forca) * (1 + 0.6 * (tr - 1))
                emissao_brilho.default_value = 3 + 5 * forca
                emissao_porta.default_value = 0.4 + 1.0 * forca
                porta = 0.0
            else:
                lv.data.energy = 2500 + 5500 * math.exp(-(t - ABRE) / 0.35) + 500 * forca
                emissao_brilho.default_value = 14 + 4 * forca
                emissao_porta.default_value = 0.0
                porta = -math.radians(110) * ease_out(min(1.0, (t - ABRE) / 0.25))
        else:
            chave(especial, f, rotation_euler=(0, 0, 0))
            lv.data.energy = 0
            emissao_brilho.default_value = 0
            emissao_porta.default_value = 0
            porta = 0.0
        lv.data.keyframe_insert('energy', frame=f)
        emissao_brilho.keyframe_insert('default_value', frame=f)
        emissao_porta.keyframe_insert('default_value', frame=f)
        chave(dobradica, f, rotation_euler=(0, 0, porta))


def luz_no_ponto(nome, tipo, pos, alvo, energia, cor, tam=1.0, pai=None):
    bpy.ops.object.light_add(type=tipo, location=pos)
    o = bpy.context.object
    o.name = nome
    o.data.energy, o.data.color = energia, cor
    if tipo == 'AREA':
        o.data.size = tam
    o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    if pai:
        prender(o, pai)
    return o


def luzes_do_kromo(J):
    """Contraluz atrás e acima da cabeça (receita B), um preenchimento suave na frente (sem ele o Kromo vira
    silhueta preta: visto na 1ª prévia de 15/12) e a luz de rosto, que só acende nos closes."""
    luz_no_ponto('contraluz', 'AREA', (0.4, 2.6, 7.6), (0, 0, 4.9), 450, (1.0, 0.8, 0.55), 2.0, J['raiz'])
    luz_no_ponto('preenchimento', 'AREA', (0.8, -6.0, 4.5), (0, 0, 3.4), 260, (0.85, 0.9, 1.0), 4.0, J['raiz'])
    lado = math.radians(35)
    return luz_no_ponto('luz_rosto', 'AREA', (3.5 * math.sin(lado), -3.5 * math.cos(lado), 5.3), (0, 0, 4.9), 0,
                        (1.0, 0.92, 0.82), 1.0, J['raiz'])


# ---------------------------------------------------------------- câmera (parte 4 da receita)

def mirar(loc, ponto, v_topo, lente, u_esq=0.5):
    """Rotação que põe `ponto` a v_topo da altura (0 = topo) e a u_esq da largura (0 = esquerda).
    Sensor vertical de 36 mm; na horizontal (9:16) são 20,25 mm."""
    d = Vector(ponto) - Vector(loc)
    horiz = math.hypot(d.x, d.y)
    pitch = math.atan2(d.z, horiz) - math.atan((0.5 - v_topo) * 36 / lente)
    yaw = math.atan2(-d.x, d.y) + math.atan((u_esq - 0.5) * 20.25 / lente)
    return [math.radians(90) + pitch, 0.0, yaw]


def tremor(t, graus):
    """Tremor de mão (o modificador Noise da receita, escala de ~1 s), em radianos (pitch, yaw)."""
    a = math.radians(graus)
    return (a * (0.6 * math.sin(2 * math.pi * 0.9 * t + 1.3) + 0.4 * math.sin(2 * math.pi * 2.3 * t + 0.4)),
            a * (0.6 * math.sin(2 * math.pi * 0.7 * t + 2.1) + 0.4 * math.sin(2 * math.pi * 1.9 * t + 3.3)))


def junto(t, lx, ly, z):
    """Um ponto preso ao Kromo: lx de lado, ly para trás (-ly = para a frente dele), z de altura."""
    x, y, giro = kp(t)
    c, s = math.cos(giro), math.sin(giro)
    return (x + lx * c - ly * s, y + lx * s + ly * c, z)


def planos():
    """Os 26 planos dos 30 s (mediana ~1,1 s; o Ryex: 1,0 s). Cada um tem UM movimento.
    Cada função recebe (t, u) — o tempo e quanto do plano já passou (0 a 1) — e devolve
    (posição da câmera, ponto mirado, v_topo, u_esq, ponto de foco ou None)."""
    armario = Vector((-3.4, ARMARIO_Y, 3.1))
    dentro = Vector((-3.6, ARMARIO_Y, 3.1))
    mao = Vector((-3.1, ARMARIO_Y, 3.6))

    def olhos(t):
        x, y, _ = kp(t)
        return (x, y, OLHOS)

    def para(alvo, ini, fator):  # dolly: aproxima (fator > 1) ou afasta (fator < 1) do alvo
        return tuple(alvo + (Vector(ini) - alvo) / fator)

    # --- 0 a 10 s: ele anda, para, leva o susto e olha o armário
    def p1(t, u):  # aberto, rente ao chão, dolly para dentro 20%/s; contraluz da janela atrás dele
        d = 13.0 / (1 + 0.20 * 1.3 * u)
        return (1.2, ky(t) - d, 1.1), (0, ky(t), 3.3), 0.5, 0.5, None

    def p2(t, u):  # médio (corpo inteiro), a câmera recua na frente dele na mesma velocidade
        return (0.5, ky(t) - 7.0, 3.0), olhos(t), 0.27, 0.5, olhos(t)

    def p3(t, u):  # detalhe dos tênis, travelling de lado
        pe = (0.5, ky(t) - 0.3, 0.3)
        return (3.6 - 1.3 * u, ky(t) - 3.6, 0.6), pe, 0.6, 0.5, pe

    def p4(t, u):  # médio em órbita: de -25° a +5° em 1,2 s (25°/s)
        a = math.radians(-25 + 30 * u)
        return (7.0 * math.sin(a), ky(t) - 7.0 * math.cos(a), 3.0), olhos(t), 0.27, 0.5, olhos(t)

    def p5(t, u):  # close, dolly para dentro, termina no rosto (ease out); câmera abaixo dos olhos
        d = 5.6 / (1 + 0.22 * 1.1 * ease_out(u))
        return (0.35, ky(t) - d, 4.2), olhos(t), 0.34, 0.5, olhos(t)

    def p6(t, u):  # detalhe do armário tremendo (revelação), dolly para dentro 20%/s
        return para(armario, (1.8, ARMARIO_Y - 4.5, 3.0), 1 + 0.2 * u), armario, 0.5, 0.5, armario

    def p7(t, u):  # close do susto (ele para e pula no corte), dolly para fora 20%/s
        d = 5.6 * (1 + 0.20 * 0.9 * u)
        return (0.35, Y_PARA - d, 4.2), (0, Y_PARA, OLHOS), 0.36, 0.5, (0, Y_PARA, OLHOS)

    def p8(t, u):  # por cima do ombro direito dele, olhando o armário; dolly para dentro 15%/s, ease out
        return para(armario, (-1.5, Y_PARA + 4.0, 5.6), 1 + 0.18 * ease_out(u)), armario, 0.5, 0.68, armario

    def p9(t, u):  # aberto de cima (o teto está a 9), grua descendo 1 unidade/s
        return (3.0, -4.0, 8.5 - 1.5 * u), (-1.7, (Y_PARA + ARMARIO_Y) / 2, 2.2), 0.5, 0.5, None

    # --- 10 a 19,6 s: anda devagar até o armário, vira, chega perto, estica a mão
    def p10(t, u):  # de costas, acompanhando (o armário brilhando lá na frente)
        return junto(t, 0.8, 6.5, 4.0), olhos(t), 0.3, 0.5, olhos(t)

    def p11(t, u):  # close de frente, dolly para dentro, ease out
        d = 5.6 / (1 + 0.22 * 1.1 * ease_out(u))
        return junto(t, 0.35, -d, 4.2), olhos(t), 0.34, 0.5, olhos(t)

    def p12(t, u):  # os tênis andando devagar, travelling de lado
        pe = junto(t, 0.5, -0.3, 0.3)
        return junto(t, 3.6 - 1.3 * u, -3.6, 0.6), pe, 0.6, 0.5, pe

    def p13(t, u):  # aberto rente ao chão, de frente, dolly para dentro
        return junto(t, 1.5, -12.0 / (1 + 0.2 * 1.4 * u), 1.2), junto(t, 0, 0, 3.3), 0.5, 0.5, None

    def p14(t, u):  # órbita enquanto ele gira para o armário
        x, y, _ = kp(t)
        a = math.radians(-10 + 35 * u)
        return (x + 7.0 * math.sin(a), y - 7.0 * math.cos(a), 3.0), olhos(t), 0.27, 0.5, olhos(t)

    def p15(t, u):  # de lado, a câmera vai junto enquanto ele dá os passos até o armário
        x, y, _ = kp(t)
        return (x - 0.6, y - 7.0, 3.2), olhos(t), 0.28, 0.5, olhos(t)

    def p16(t, u):  # por cima do ombro esquerdo, o armário na frente; dolly para dentro, ease out
        x, y, _ = kp(t)
        return para(armario, (x + 3.6, y + 1.4, 5.6), 1 + 0.15 * ease_out(u)), armario, 0.5, 0.6, armario

    def p17(t, u):  # close de 3/4, dolly para dentro 20%/s, ease out
        f = 1 + 0.2 * ease_out(u)
        return junto(t, -4.5 / f, -2.0 / f, 4.3), olhos(t), 0.34, 0.5, olhos(t)

    def p18(t, u):  # detalhe: a mão chegando na porta, dolly para dentro
        return para(mao, (-1.8, ARMARIO_Y - 3.4, 3.9), 1 + 0.2 * u), mao, 0.5, 0.5, mao

    # --- 19,6 a 30 s: a porta estoura, ele pula para trás, a luz verde toma o corredor
    def p19(t, u):  # o estouro: médio aberto, dolly para fora, câmera tremendo
        alvo = Vector((-1.6, ARMARIO_Y, 3.6))
        return para(alvo, (2.6, ARMARIO_Y - 6.8, 3.4), 1 / (1 + 0.2 * u)), alvo, 0.45, 0.5, None

    def p20(t, u):  # close do susto de 3/4, dolly para fora
        f = 1 + 0.2 * u
        return junto(t, -3.6 * f, -2.4 * f, 4.3), olhos(t), 0.36, 0.5, olhos(t)

    def p21(t, u):  # a porta aberta e a luz saindo, dolly para dentro (pelo lado +y, a porta abriu para o -y)
        return para(dentro, (0.8, ARMARIO_Y + 4.2, 3.0), 1 + 0.2 * 1.4 * u), dentro, 0.5, 0.5, dentro

    def p22(t, u):  # por cima do ombro, olhando a luz; dolly para dentro, ease out
        x, y, _ = kp(t)
        return para(dentro, (x + 3.4, y + 1.5, 5.6), 1 + 0.15 * 1.2 * ease_out(u)), dentro, 0.5, 0.6, dentro

    def p23(t, u):  # órbita aberta: ele de perfil, a luz verde no fundo
        x, y, _ = kp(t)
        a = math.radians(10 + 30 * u)
        return (x + 8.0 * math.sin(a), y - 8.0 * math.cos(a), 3.4), olhos(t), 0.3, 0.5, olhos(t)

    def p24(t, u):  # close de 3/4, dolly para dentro, ease out
        f = 1 + 0.15 * 1.2 * ease_out(u)
        return junto(t, -3.9 / f, -2.6 / f, 4.3), olhos(t), 0.34, 0.5, olhos(t)

    def p25(t, u):  # grua subindo atrás dele
        x, y, _ = kp(t)
        return (3.0, y + 4.5, 3.0 + 2.0 * u), (-2.2, ARMARIO_Y, 3.2), 0.5, 0.5, None

    def p26(t, u):  # o fim: aberto de cima, afastando
        return (2.8, ARMARIO_Y - 3.5 - 2.0 * u, 8.3), (-1.6, ARMARIO_Y, 2.0), 0.5, 0.5, None

    # (início, fim, função, lente, f/, soco no corte, luz de rosto, tremor de susto)
    return [(0.0, 1.3, p1, 20, 0, False, False, False),
            (1.3, 2.3, p2, 26, 4.0, False, False, False),
            (2.3, 3.1, p3, 35, 2.8, False, False, False),
            (3.1, 4.3, p4, 26, 4.0, False, False, False),
            (4.3, 5.4, p5, 32, 2.0, False, True, False),
            (5.4, PAR, p6, 35, 2.8, True, False, False),
            (PAR, 7.3, p7, 32, 2.0, True, True, True),
            (7.3, 8.5, p8, 24, 2.8, False, False, False),
            (8.5, 10.0, p9, 18, 0, False, False, False),
            (10.0, 11.2, p10, 26, 4.0, False, False, False),
            (11.2, 12.3, p11, 32, 2.0, False, True, False),
            (12.3, 13.1, p12, 35, 2.8, False, False, False),
            (13.1, 14.5, p13, 20, 0, False, False, False),
            (14.5, 15.6, p14, 26, 4.0, False, False, False),
            (15.6, 16.8, p15, 28, 4.0, False, False, False),
            (16.8, 17.8, p16, 26, 2.8, False, False, False),
            (17.8, 18.8, p17, 26, 2.0, False, True, False),
            (18.8, ABRE, p18, 35, 2.8, False, False, False),
            (ABRE, 20.6, p19, 22, 0, True, False, True),
            (20.6, 21.6, p20, 26, 2.0, True, True, True),
            (21.6, 23.0, p21, 30, 2.8, True, False, False),
            (23.0, 24.2, p22, 24, 2.8, False, False, False),
            (24.2, 25.6, p23, 22, 4.0, False, False, False),
            (25.6, 26.8, p24, 26, 2.0, False, True, False),
            (26.8, 28.2, p25, 22, 0, False, False, False),
            (28.2, DUR, p26, 18, 0, False, False, False)]


def cameras(cena, luz_rosto):
    lista = planos()
    for i, (ini, fim, fn, lente, fstop, soco, rosto_on, susto) in enumerate(lista, 1):
        cd = bpy.data.cameras.new(f'c{i}')
        cd.sensor_fit, cd.sensor_width, cd.sensor_height = 'VERTICAL', 36, 36
        cd.clip_start, cd.clip_end = 0.1, 200
        cd.dof.use_dof = fstop > 0
        if fstop:
            cd.dof.aperture_fstop = fstop
        cam = bpy.data.objects.new(f'c{i}', cd)
        cena.collection.objects.link(cam)
        fi, ff = q(ini), q(fim) - 1
        for f in range(max(1, fi - 1), min(N + 1, ff + 1) + 1):  # 1 quadro de folga de cada lado (borrão)
            t = (f - 1) / QPS
            u = min(1.0, max(0.0, (t - ini) / (fim - ini)))
            loc, alvo, v, uesq, foco = fn(t, u)
            rot = mirar(loc, alvo, v, lente, uesq)
            tp, ty = tremor(t, 0.3)
            if susto and t - ini < 0.33:
                sp, sy = tremor(t * 4, 1.5)
                tp, ty = tp + sp, ty + sy
            rot[0] += tp
            rot[2] += ty
            cam.location, cam.rotation_euler = loc, rot
            cam.keyframe_insert('location', frame=f)
            cam.keyframe_insert('rotation_euler', frame=f)
            # soco (só nos cortes de susto e revelação): começa 3% mais aberto e volta em 8 quadros
            cd.lens = lente / (1 + 0.03 * max(0.0, 1 - (t - ini) / 0.133)) if soco and f >= fi else lente  # 8 quadros a 60 qps
            cd.keyframe_insert('lens', frame=f)
            if foco is not None:
                cd.dof.focus_distance = (Vector(foco) - Vector(loc)).length
                cd.dof.keyframe_insert('focus_distance', frame=f)
        mk = cena.timeline_markers.new(cam.name, frame=fi)
        mk.camera = cam
    for f in range(1, N + 2):  # a luz de rosto só nos closes
        t = (f - 1) / QPS
        luz_rosto.data.energy = 110 if any(p[6] and p[0] <= t < p[1] for p in lista) else 0
        luz_rosto.data.keyframe_insert('energy', frame=f)
    return lista


def conferir(cena, J, lista):
    """Mede, plano a plano, a folga acima do capuz e a altura dos olhos (parte 4: folga >= 3%, rosto entre 15% e 55%)."""
    from bpy_extras.object_utils import world_to_camera_view
    ok = True
    for i, p in enumerate(lista, 1):
        folgas, olhos = [], []
        for f in range(q(p[0]), q(p[1]), 6):
            cena.frame_set(f)
            cab = J['cabeca'].matrix_world.translation
            topo = world_to_camera_view(cena, cena.camera, cab + Vector((0, 0, TOPO - 4.85)))
            olho = world_to_camera_view(cena, cena.camera, cab + Vector((0, 0, OLHOS - 4.85)))
            if 0 <= olho.x <= 1 and olho.z > 0 and 0 <= olho.y <= 1:
                folgas.append(1 - topo.y)
                olhos.append(1 - olho.y)
        if p[2].__name__ in ('p8', 'p16', 'p22'):  # por cima do ombro: o capuz dele cortado na frente é de propósito
            print(f'plano {i} ({p[0]:.1f}-{p[1]:.1f} s): por cima do ombro (não confere o capuz)', flush=True)
        elif folgas:
            ruim = min(folgas) < 0.03 or not (0.15 <= min(olhos) and max(olhos) <= 0.55)
            ok &= not ruim
            print(f'plano {i} ({p[0]:.1f}-{p[1]:.1f} s): folga acima do capuz {min(folgas):.1%} a {max(folgas):.1%}; '
                  f'olhos a {min(olhos):.1%}-{max(olhos):.1%} do topo {"<-- AJUSTAR" if ruim else "ok"}', flush=True)
        else:
            print(f'plano {i} ({p[0]:.1f}-{p[1]:.1f} s): o rosto do Kromo não aparece (plano de detalhe ou de costas)', flush=True)
    return ok


# ---------------------------------------------------------------- motor, cor e pós (partes 1, 2 e 8)

def motor(cena, nome, amostras):
    if nome == 'eevee':
        ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
        cena.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in ids else 'BLENDER_EEVEE_NEXT'
        e = cena.eevee
        ajustar(e, taa_render_samples=amostras, use_raytracing=True, ray_tracing_method='SCREEN', use_fast_gi=True,
                fast_gi_distance=1.5, use_shadows=True, shadow_resolution_scale=1.0, volumetric_tile_size='4',
                volumetric_samples=64, volumetric_end=150.0, use_volumetric_shadows=True)
        ajustar(e.ray_tracing_options, resolution_scale='2')
    else:
        addon_utils.enable('cycles')
        cena.render.engine = 'CYCLES'
        pref = bpy.context.preferences.addons['cycles'].preferences
        pref.compute_device_type = 'OPTIX'
        pref.get_devices()
        for d in pref.devices:
            d.use = d.type == 'OPTIX'
        cena.cycles.device = 'GPU'
        ajustar(cena.cycles, samples=amostras, use_adaptive_sampling=True, use_denoising=True, denoiser='OPENIMAGEDENOISE',
                use_light_tree=True)
    cena.render.use_motion_blur = True
    cena.render.motion_blur_shutter = 0.5
    ajustar(cena.render, motion_blur_position='START')  # o borrão não atravessa o corte para o plano anterior
    cena.render.use_persistent_data = True


def cor(cena):
    cena.view_settings.view_transform = 'AgX'
    for look in ('AgX - Punchy', 'Punchy'):
        try:
            cena.view_settings.look = look
            break
        except TypeError:
            continue
    print(f'  cor: {cena.view_settings.view_transform}, look {cena.view_settings.look!r}', flush=True)
    cena.view_settings.exposure = 0.3


def entrada(no, nome, tipo=None):
    for s in no.inputs:
        if s.name == nome and (tipo is None or s.type == tipo):
            return s
    raise KeyError(f'{no.bl_idname} sem a entrada {nome} {tipo or ""}')


def pos(cena):
    """Bloom, vinheta e balanço de cor no compositor (parte 8). No Blender 5 o compositor é um node group."""
    g = bpy.data.node_groups.new('pos_kromo', 'CompositorNodeTree')
    g.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    n, ln = g.nodes, g.links
    rl = n.new('CompositorNodeRLayers')
    glare = n.new('CompositorNodeGlare')
    ajustar(entrada(glare, 'Type'), default_value='Bloom')
    ajustar(entrada(glare, 'Threshold'), default_value=1.0)
    ajustar(entrada(glare, 'Strength'), default_value=0.6)
    ajustar(entrada(glare, 'Size'), default_value=0.6)
    elipse = n.new('CompositorNodeEllipseMask')
    ajustar(entrada(elipse, 'Size'), default_value=(0.9, 0.9))
    borra = n.new('CompositorNodeBlur')
    ajustar(entrada(borra, 'Size'), default_value=(300, 300))
    ajustar(entrada(borra, 'Type'), default_value='Gaussian')
    vinheta = n.new('ShaderNodeMix')
    vinheta.data_type, vinheta.blend_type = 'RGBA', 'MULTIPLY'
    ajustar(entrada(vinheta, 'Factor', 'VALUE'), default_value=0.42)
    balanco = n.new('CompositorNodeColorBalance')
    ajustar(entrada(balanco, 'Lift', 'RGBA'), default_value=(0.95, 1.0, 1.04, 1))   # sombras ao verde-azulado
    ajustar(entrada(balanco, 'Gain', 'RGBA'), default_value=(1.06, 1.0, 0.92, 1))   # luzes ao laranja
    sat = n.new('CompositorNodeHueSat')
    ajustar(entrada(sat, 'Saturation'), default_value=1.2)
    saida = n.new('NodeGroupOutput')
    ln.new(rl.outputs['Image'], entrada(glare, 'Image'))
    ln.new(glare.outputs['Image'], entrada(vinheta, 'A', 'RGBA'))
    ln.new(elipse.outputs['Mask'], entrada(borra, 'Image'))
    ln.new(borra.outputs['Image'], entrada(vinheta, 'B', 'RGBA'))
    ln.new(vinheta.outputs[2], entrada(balanco, 'Image'))  # a saída "Result" de cor
    ln.new(balanco.outputs['Image'], entrada(sat, 'Image'))
    ln.new(sat.outputs['Image'], saida.inputs[0])
    cena.compositing_node_group = g


def mundo_com_nevoa(cena):
    """O céu de fim de tarde (visto pela janela) e a névoa quente no ar (parte 3)."""
    mundo = bpy.data.worlds.new('mundo')
    mundo.use_nodes = True
    nt = mundo.node_tree
    fundo = nt.nodes['Background']
    fundo.inputs['Color'].default_value = (1.0, 0.62, 0.32, 1)
    fundo.inputs['Strength'].default_value = 1.4
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value = (1.0, 0.9, 0.78, 1)
    vol.inputs['Density'].default_value = 0.004
    vol.inputs['Anisotropy'].default_value = 0.4
    nt.links.new(vol.outputs['Volume'], nt.nodes['World Output'].inputs['Volume'])
    cena.world = mundo


def main():
    global QPS, N
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    p = argparse.ArgumentParser()
    p.add_argument('saida')
    p.add_argument('--motor', choices=('eevee', 'cycles'), default='eevee')
    p.add_argument('--quadros', help='"1-1800" (padrão: todos) ou uma lista: "40,110,300-302"')
    p.add_argument('--previa', action='store_true',
                   help='rodada de ajuste rápida: 30 qps, 540x960 e 16 amostras (o padrão é a versão final)')
    p.add_argument('--qps', type=int)
    p.add_argument('--res')
    p.add_argument('--amostras', type=int)
    p.add_argument('--salvar')
    p.add_argument('--conferir', action='store_true', help='só mede o enquadramento dos planos, sem renderizar')
    a = p.parse_args(argv)
    QPS = a.qps or (30 if a.previa else 60)  # tudo na cena é em segundos: o qps só muda a quantidade de quadros
    N = round(DUR * QPS)
    a.res = a.res or ('540x960' if a.previa else '1080x1920')
    a.amostras = a.amostras or (16 if a.previa else 32)
    a.quadros = a.quadros or f'1-{N}'
    print(f'  {QPS} qps, {a.res}, {a.amostras} amostras, quadros {a.quadros}', flush=True)
    os.makedirs(a.saida, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cena = bpy.context.scene
    motor(cena, a.motor, a.amostras)
    L, A = (int(x) for x in a.res.split('x'))
    cena.render.resolution_x, cena.render.resolution_y, cena.render.resolution_percentage = L, A, 100
    cena.render.fps = QPS
    cena.frame_start, cena.frame_end = 1, N
    ajustar(cena.render.image_settings, file_format='PNG', color_mode='RGB', color_depth='16')
    cor(cena)
    mundo_com_nevoa(cena)
    J = kromo(a.saida)
    especial, lv, brilho, dobradica, porta_mat = corredor()
    luz_rosto = luzes_do_kromo(J)
    for o in bpy.data.objects:
        if o.type == 'MESH':
            for pol in o.data.polygons:
                pol.use_smooth = False
    animar(J, especial, lv, brilho, dobradica, porta_mat)
    lista = cameras(cena, luz_rosto)
    pos(cena)
    bom = conferir(cena, J, lista)
    if a.salvar:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.salvar))
    if a.conferir:
        print('enquadramento ' + ('ok' if bom else 'com planos a ajustar'), flush=True)
        return
    import time
    t_ini = time.time()
    if ',' not in a.quadros:
        # um trecho seguido: o modo animação do Blender, que mantém a placa ocupada (quadro a quadro, ela ficava
        # parada metade do tempo: medido em 15/12, uso alternando entre 0% e 85%). Pula os quadros que já existem.
        ini, _, fim = a.quadros.partition('-')
        cena.frame_start, cena.frame_end = int(ini), int(fim or ini)
        cena.render.filepath = os.path.join(os.path.abspath(a.saida), 'q')  # vira q0001.png, q0002.png...
        cena.render.use_overwrite, cena.render.use_placeholder = False, True
        bpy.ops.render.render(animation=True)
        n = cena.frame_end - cena.frame_start + 1
        print(f'total: {time.time() - t_ini:.0f} s ({(time.time() - t_ini) / n:.2f} s por quadro)', flush=True)
        return
    quadros = []  # uma lista: "40,110,300-302", quadro a quadro
    for pedaco in a.quadros.split(','):
        ini, _, fim = pedaco.partition('-')
        quadros += range(int(ini), int(fim or ini) + 1)
    for f in quadros:
        arq = os.path.join(a.saida, f'q{f:04d}.png')
        if os.path.exists(arq):
            continue
        t0 = time.time()
        cena.frame_set(f)
        cena.render.filepath = arq
        bpy.ops.render.render(write_still=True)
        print(f'quadro {f}: {time.time() - t0:.2f} s', flush=True)
    print(f'total: {time.time() - t_ini:.0f} s', flush=True)


if __name__ == '__main__':
    main()
