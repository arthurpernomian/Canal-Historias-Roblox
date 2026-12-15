"""Estilo "boneco de vitrine" por cima do r6.py do teste de 15/12 (que fica intacto).

Pedido do usuário (15/12/2026, com 5 imagens em cerebro/biblia/referencias-r6/): "Os bonecos ainda estão muito
estranhos. Eu preciso que eles se pareçam com isso. O mais importante é a expressão dos personagens, movimentação
da camera, quero um vídeo sem cortes, movimentos fluidos, ritmo da edição."

O que as referências mostram [observado]:
- as mesmas medidas do R6, mas com bordas bem arredondadas e sombreamento liso;
- material de plástico ou vinil com um verniz leve e um relevo fino de tecido;
- rosto simples do Roblox, com traço limpo e sem serrilhado;
- luz de cinema: contraluz quente, fundo bem desfocado e chão molhado refletindo.

Este módulo troca as funções do r6 (bloco, materiais, tecido e cabeça). O r6.r6() já usa as novas, porque
procura os nomes no próprio módulo na hora de rodar.
O rosto passa a ter duas camadas que se animam separadas: 'olhos' (para piscar) e 'boca' (para falar).
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '2026-12-15-kromo-r6'))
import r6  # noqa: E402
from r6 import Image, ImageDraw, ImageFilter, lin, rgb, TMP, ORDEM, ligar  # noqa: E402,F401

# ---------------------------------------------------------------- materiais de plástico


def _verniz(b, rug):
    b.inputs['Roughness'].default_value = rug
    for nome, v in (('Coat Weight', 0.35), ('Coat Roughness', 0.18), ('Specular IOR Level', 0.55)):
        if nome in b.inputs:
            b.inputs[nome].default_value = v


def _relevo(nt, b, escala=60.0, forca=0.06):
    """Relevo fino (tecido ou plástico), que tira o aspecto de "caixa lisa de computador"."""
    rz = nt.nodes.new('ShaderNodeTexNoise')
    rz.inputs['Scale'].default_value = escala
    rz.inputs['Detail'].default_value = 6
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = forca
    nt.links.new(rz.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])


def mat_cor(nome, h, rug=0.45, metal=0.0, emissao=0.0, relevo=True):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(h), 1)
    b.inputs['Metallic'].default_value = metal
    _verniz(b, rug)
    if emissao:
        b.inputs['Emission Color'].default_value = (*lin(h), 1)
        b.inputs['Emission Strength'].default_value = emissao
    elif relevo:
        _relevo(nt, b)
    return m


def mat_imagem(nome, im, rug=0.5):
    arq = os.path.join(TMP, f'{nome}.png')
    im.save(arq)
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(arq)
    t.interpolation = 'Cubic'
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    _verniz(b, rug)
    _relevo(nt, b, 90.0, 0.08)
    return m


def tecido(base, w, h, facetas=False, semente=1, ruido=6):
    """Tecido liso com um degradê leve de cima para baixo (a luz de cima das referências), sem facetas."""
    im = Image.new('RGB', (w, h), rgb(base))
    d = ImageDraw.Draw(im)
    r, g, b_ = rgb(base)
    for y in range(h):
        k = 1.06 - 0.14 * y / h
        d.line((0, y, w, y), fill=(min(255, int(r * k)), min(255, int(g * k)), min(255, int(b_ * k))))
    return im


def bloco(nome, tam, centro, mats, pai=None, chanfro=0.025):
    """A caixa do r6 com bordas de brinquedo: o chanfro mínimo é 0,09 (as referências têm cantos bem macios)
    e as faces são lisas (sombreamento suave com normais endurecidas: o plano fica reto e a quina, redonda)."""
    o = r6._bloco_original(nome, tam, centro, mats, pai, 0)
    menor = min(tam)
    if chanfro:
        mod = o.modifiers.new('chanfro', 'BEVEL')
        mod.width = min(max(chanfro, 0.09), menor * 0.3)
        mod.segments = 5
        mod.harden_normals = True
        mod.miter_outer = 'MITER_ARC'
    for p in o.data.polygons:
        p.use_smooth = True
    return o


# ---------------------------------------------------------------- rosto em duas camadas (olhos e boca)

S = 1024                      # desenhado em 1024 e reduzido para 512 (traço sem serrilhado)
P = (20, 16, 16, 255)
BR = (255, 255, 255, 255)
BOCA_IN = (110, 28, 38, 255)
LINGUA = (226, 96, 104, 255)
OLHO_Y, OLHO_X = 455, (372, 652)
BOCA_Y = 690


def _reduzir(im):
    """Corta o miolo (760 px em volta de 512, 540) e reduz para 512: os traços ficam 1,35x maiores na cabeça.
    No 1º retrato (15/12) o rosto saiu pequeno demais para a cabeça; o Roblox usa olhos e boca maiores."""
    return im.crop((132, 160, 892, 920)).resize((512, 512), Image.LANCZOS)


def _sobrancelha(d, x, lado, tipo):
    """lado = -1 (olho da esquerda da imagem) ou +1. tipo: normal, brava, alta, preocupada."""
    y = OLHO_Y - 92
    if tipo == 'brava':          # desce para o meio (o olhar confiante do Kromo oficial)
        a, b = (x - 52 * lado, y - 14), (x + 46 * lado, y + 16)
    elif tipo == 'alta':
        a, b = (x - 50, y - 30), (x + 50, y - 30)
        d.arc((x - 56, y - 52, x + 56, y + 10), 200, 340, fill=P, width=20)
        return
    elif tipo == 'preocupada':   # sobe para o meio
        a, b = (x - 50 * lado, y + 10), (x + 44 * lado, y - 18)
    else:
        a, b = (x - 48, y - 4), (x + 48, y - 4)
    d.line((a, b), fill=P, width=22)
    for p_ in (a, b):
        d.ellipse((p_[0] - 11, p_[1] - 11, p_[0] + 11, p_[1] + 11), fill=P)


def olhos(tipo):
    """aberto, confiante (pálpebra de cima baixa, como na ref. 1), fechado (piscar), feliz (^ ^),
    arregalado (susto), medo (pupila pequena e tremida), lado (olhando para a esquerda da imagem)."""
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for lado, x in zip((-1, 1), OLHO_X):
        y = OLHO_Y
        if tipo in ('aberto', 'lado'):
            dx = -14 if tipo == 'lado' else 0
            d.ellipse((x - 33 + dx, y - 50, x + 33 + dx, y + 50), fill=P)
            d.ellipse((x - 6 + dx, y - 38, x + 16 + dx, y - 14), fill=BR)
            _sobrancelha(d, x, lado, 'normal')
        elif tipo == 'confiante':
            d.chord((x - 36, y - 50, x + 36, y + 50), 0, 180, fill=P)
            d.line((x - 44, y, x + 44, y - 6 * lado), fill=P, width=16)
            d.ellipse((x + 2, y + 6, x + 18, y + 22), fill=BR)
            _sobrancelha(d, x, lado, 'brava')
        elif tipo == 'fechado':
            d.arc((x - 40, y - 30, x + 40, y + 26), 20, 160, fill=P, width=16)
            _sobrancelha(d, x, lado, 'normal')
        elif tipo == 'feliz':
            d.arc((x - 42, y - 10, x + 42, y + 60), 200, 340, fill=P, width=18)
            _sobrancelha(d, x, lado, 'alta')
        elif tipo == 'arregalado':
            d.ellipse((x - 60, y - 68, x + 60, y + 68), fill=BR, outline=P, width=14)
            d.ellipse((x - 22, y - 24, x + 22, y + 24), fill=P)
            _sobrancelha(d, x, lado, 'alta')
        elif tipo == 'medo':
            d.ellipse((x - 52, y - 58, x + 52, y + 58), fill=BR, outline=P, width=14)
            d.ellipse((x - 14, y + 2, x + 14, y + 34), fill=P)
            _sobrancelha(d, x, lado, 'preocupada')
    return _reduzir(im)


def boca(tipo):
    """sorriso (arco fino, ref. 2), lado (sorriso de canto, ref. 1), grin (dentes, o Kromo oficial),
    aberta (falando alto), meia (falando), o (espanto), medo (dentes cerrados), reta."""
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, y = 512, BOCA_Y
    if tipo == 'sorriso':
        d.arc((c - 120, y - 90, c + 120, y + 40), 25, 155, fill=P, width=18)
    elif tipo == 'lado':
        d.arc((c - 110, y - 70, c + 150, y + 30), 15, 120, fill=P, width=18)
        d.line((c - 120, y - 4, c - 60, y + 22), fill=P, width=18)
    elif tipo == 'grin':
        d.chord((c - 150, y - 70, c + 150, y + 90), 0, 180, fill=BR, outline=P, width=16)
        d.line((c - 140, y + 18, c + 140, y + 18), fill=(70, 60, 60, 255), width=5)
        for x in (-70, 0, 70):
            d.line((c + x, y + 10, c + x, y + 70 - abs(x) // 4), fill=(70, 60, 60, 255), width=5)
    elif tipo == 'aberta':
        d.chord((c - 110, y - 60, c + 110, y + 110), 0, 180, fill=BOCA_IN, outline=P, width=16)
        d.chord((c - 60, y + 40, c + 60, y + 100), 0, 180, fill=LINGUA)
        d.rectangle((c - 90, y + 12, c + 90, y + 32), fill=BR)
    elif tipo == 'meia':
        d.chord((c - 90, y - 30, c + 90, y + 60), 0, 180, fill=BOCA_IN, outline=P, width=16)
        d.rectangle((c - 70, y + 12, c + 70, y + 26), fill=BR)
    elif tipo == 'o':
        d.ellipse((c - 44, y - 30, c + 44, y + 80), fill=BOCA_IN, outline=P, width=16)
    elif tipo == 'medo':
        d.rounded_rectangle((c - 120, y - 10, c + 120, y + 70), 30, fill=BR, outline=P, width=16)
        pts = [(c - 110 + i * 31, y + 30 + (12 if i % 2 else -12)) for i in range(8)]
        d.line(pts, fill=P, width=8)
    elif tipo == 'reta':
        d.line((c - 70, y + 20, c + 70, y + 20), fill=P, width=18)
    return _reduzir(im)


def sardas():
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x, y in ((280, 590), (318, 620), (250, 625), (744, 590), (706, 620), (774, 625)):
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(176, 96, 62, 255))
    return _reduzir(im)


OLHOS = ('aberto', 'confiante', 'fechado', 'feliz', 'arregalado', 'medo', 'lado')
BOCAS = ('sorriso', 'lado', 'grin', 'aberta', 'meia', 'o', 'medo', 'reta')


def cabeca(nome, pele, rostos, pai, centro):
    """Cabeça clássica (cilindro de 1,2) com borda mais firme que a do r6 (as referências: lados retos, quinas macias)
    e o rosto em camadas. `rostos` aqui é a lista de camadas fixas extras (ex.: sardas)."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.6, depth=1.2, location=centro)
    o = bpy.context.object
    o.name = nome
    mod = o.modifiers.new('arredonda', 'BEVEL')
    mod.width, mod.segments, mod.limit_method = 0.2, 8, 'ANGLE'
    bpy.ops.object.shade_smooth()
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    n, ln = nt.nodes, nt.links
    b = n['Principled BSDF']
    _verniz(b, 0.42)
    if 'Subsurface Weight' in b.inputs:
        b.inputs['Subsurface Weight'].default_value = 0.08
        b.inputs['Subsurface Radius'].default_value = (0.3, 0.12, 0.08)
    coord = n.new('ShaderNodeTexCoord')
    sep = n.new('ShaderNodeSeparateXYZ')
    ln.new(coord.outputs['Object'], sep.inputs[0])
    menos_y = n.new('ShaderNodeMath')
    menos_y.operation = 'MULTIPLY'
    menos_y.inputs[1].default_value = -1
    ln.new(sep.outputs['Y'], menos_y.inputs[0])
    ang = n.new('ShaderNodeMath')
    ang.operation = 'ARCTAN2'
    ln.new(sep.outputs['X'], ang.inputs[0])
    ln.new(menos_y.outputs[0], ang.inputs[1])
    u = n.new('ShaderNodeMath')
    u.operation = 'MULTIPLY_ADD'
    u.inputs[1].default_value = 1 / math.radians(130)
    u.inputs[2].default_value = 0.5
    ln.new(ang.outputs[0], u.inputs[0])
    v = n.new('ShaderNodeMath')
    v.operation = 'MULTIPLY_ADD'
    v.inputs[1].default_value = 1 / 1.2
    v.inputs[2].default_value = 0.5
    ln.new(sep.outputs['Z'], v.inputs[0])
    comb = n.new('ShaderNodeCombineXYZ')
    ln.new(u.outputs[0], comb.inputs[0])
    ln.new(v.outputs[0], comb.inputs[1])
    cor = n.new('ShaderNodeRGB')
    cor.outputs[0].default_value = (*lin(pele), 1)
    atual = cor.outputs[0]
    k = 0

    def camada(im, fator_socket=None):
        nonlocal atual, k
        arq = os.path.join(TMP, f'{nome}-camada{k}.png')
        k += 1
        im.save(arq)
        t = n.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(arq)
        t.extension = 'CLIP'
        t.interpolation = 'Cubic'
        ln.new(comb.outputs[0], t.inputs['Vector'])
        fator = t.outputs['Alpha']
        if fator_socket is not None:
            mul = n.new('ShaderNodeMath')
            mul.operation = 'MULTIPLY'
            ln.new(fator_socket, mul.inputs[0])
            ln.new(t.outputs['Alpha'], mul.inputs[1])
            fator = mul.outputs[0]
        mix = n.new('ShaderNodeMix')
        mix.data_type = 'RGBA'
        ln.new(fator, mix.inputs['Factor'])
        ln.new(atual, mix.inputs[6])
        ln.new(t.outputs['Color'], mix.inputs[7])
        atual = mix.outputs[2]

    for im in rostos:
        camada(im)
    for attr, lista, fn in (('olhos', OLHOS, olhos), ('boca', BOCAS, boca)):
        at = n.new('ShaderNodeAttribute')
        at.attribute_type = 'OBJECT'
        at.attribute_name = attr
        for i, tipo in enumerate(lista):
            igual = n.new('ShaderNodeMath')
            igual.operation = 'COMPARE'
            igual.inputs[1].default_value = i
            igual.inputs[2].default_value = 0.5
            ln.new(at.outputs['Fac'], igual.inputs[0])
            camada(fn(tipo), igual.outputs[0])
    ln.new(atual, b.inputs['Base Color'])
    o.data.materials.append(m)
    o['olhos'] = 0.0
    o['boca'] = 0.0
    o.parent = pai
    o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


def rosto(J, f, olhos=None, boca=None):
    """Troca olhos e/ou boca no quadro f (troca seca, sem passar pelas outras expressões)."""
    cab = J['cabeca']
    for attr, val, lista in (('olhos', olhos, OLHOS), ('boca', boca, BOCAS)):
        if val is None:
            continue
        cab[attr] = float(lista.index(val))
        cab.keyframe_insert(f'["{attr}"]', frame=f)
    for fc in r6.curvas(cab):
        for kp in fc.keyframe_points:
            if fc.data_path in ('["olhos"]', '["boca"]'):
                kp.interpolation = 'CONSTANT'


# ---------------------------------------------------------------- cabelos e capuz mais macios


def espeto(local, raio, altura, rot, mat, pai_lista):
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=raio, radius2=0.02, depth=altura, location=local, rotation=rot)
    o = bpy.context.object
    o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    pai_lista.append(o)
    return o


def capuz_zumbi(J, nome='kromo'):
    """O capuz do r6, mais liso (as referências não têm facetas) e com a franja espetada mais cheia."""
    pecas = r6.capuz_zumbi(J, nome)
    for o in pecas:
        if o.type == 'MESH':
            for p in o.data.polygons:
                p.use_smooth = True
    cap = pecas[0]
    sub = cap.modifiers.new('liso', 'SUBSURF')
    sub.levels = sub.render_levels = 2
    cap.modifiers.move(len(cap.modifiers) - 1, 0)      # suaviza antes de engrossar
    cab = J['cabeca']
    c = cab.matrix_world.translation
    cabelo = mat_cor(nome + '_cabelo2', '#1a1716', 0.35)
    novos = []
    for k, (x, z, gy, gz, r) in enumerate(((-0.42, 0.42, 200, -30, 0.2), (-0.18, 0.5, 210, -10, 0.22),
                                            (0.06, 0.52, 205, 8, 0.23), (0.3, 0.46, 210, 25, 0.21),
                                            (0.5, 0.36, 200, 40, 0.17), (-0.3, 0.3, 190, -20, 0.15),
                                            (0.18, 0.32, 192, 15, 0.15))):
        espeto((c.x + x, c.y - 0.5, c.z + z), r, 0.5, (math.radians(gy), math.radians(gz), 0), cabelo, novos)
    for o in novos:
        o.parent = cab
        o.matrix_parent_inverse = cab.matrix_world.inverted()
    return pecas + novos


def instalar():
    """Troca as funções do r6 pelas deste estilo (uma vez)."""
    if getattr(r6, '_estilo', False):
        return
    r6._bloco_original = r6.bloco
    r6.bloco = bloco
    r6.mat_cor = mat_cor
    r6.mat_imagem = mat_imagem
    r6.tecido = tecido
    r6.cabeca = cabeca
    r6._estilo = True
