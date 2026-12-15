"""Personagens R6 no padrão exato do Roblox, por código (Blender 5.x + Pillow).

Medidas do R6 (em studs; 1 unidade do Blender = 1 stud):
  pernas 1 x 2 x 1 (largura x altura x fundo), tronco 2 x 2 x 1, braços 1 x 2 x 1,
  cabeça clássica ~1,2 de diâmetro x 1,2 de altura (a peça de 2 x 1 x 1 com a malha da cabeça em escala 1,25).
  Altura total: 5,2 studs. Ombro no tronco a (±1,5; 0; +0,5) do centro, quadril a (±0,5; 0; -1), pescoço no topo.
Isso é o que o Ryex mostra em todos os planos [observado, 15/12/2026] e o padrão do Roblox [documentado].

A roupa é textura 2D pintada nos blocos (como a "Shirt" e a "Pants" clássicas do Roblox): bolso, cordão, punho,
mão, sapato e meia ficam desenhados, não modelados. Rosto = decalque na frente da cabeça (com troca de expressão).
Cabelo, capuz, boné e bigode são acessórios (malhas presas à cabeça), como no catálogo do Roblox.
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Vector

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    sys.path.append(os.environ.get('KROMO_PYLIBS', os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-pylibs')))
    from PIL import Image, ImageDraw, ImageFilter

PX = 128            # pixels por stud nas texturas
ORDEM = ('frente', 'tras', 'xneg', 'xpos', 'cima', 'baixo')   # o personagem olha para -Y (frente)
TMP = os.path.join(os.environ.get('TEMP', '/tmp'), 'kromo-r6-tex')
os.makedirs(TMP, exist_ok=True)


# ---------------------------------------------------------------- utilidades

def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lin(h):
    """#rrggbb -> cor linear do Blender."""
    return tuple((c / 255) ** 2.2 for c in rgb(h))


def ligar(o, pai=None):
    bpy.context.scene.collection.objects.link(o)
    if pai:
        o.parent = pai
        o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


def vazio(nome, pos, pai=None):
    e = bpy.data.objects.new(nome, None)
    e.location = pos
    ligar(e)
    bpy.context.view_layer.update()
    if pai:
        e.parent = pai
        e.matrix_parent_inverse = pai.matrix_world.inverted()
    return e


def mat_cor(nome, h, rug=0.6, metal=0.0, emissao=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(h), 1)
    b.inputs['Roughness'].default_value = rug
    b.inputs['Metallic'].default_value = metal
    if emissao:
        b.inputs['Emission Color'].default_value = (*lin(h), 1)
        b.inputs['Emission Strength'].default_value = emissao
    return m


def mat_imagem(nome, im, rug=0.7):
    arq = os.path.join(TMP, f'{nome}.png')
    im.save(arq)
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(arq)
    t.interpolation = 'Linear'
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rug
    return m


def bloco(nome, tam, centro, mats, pai=None, chanfro=0.025):
    """Caixa com UV por face e um material por face (dict com as chaves de ORDEM; falta = 'frente')."""
    me = bpy.data.meshes.new(nome)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=tam, verts=bm.verts)
    uv = bm.loops.layers.uv.new('UVMap')
    w, d, h = tam
    for f in bm.faces:
        n = f.normal
        if n.y < -0.5:
            k = 'frente'
        elif n.y > 0.5:
            k = 'tras'
        elif n.x < -0.5:
            k = 'xneg'
        elif n.x > 0.5:
            k = 'xpos'
        elif n.z > 0.5:
            k = 'cima'
        else:
            k = 'baixo'
        f.material_index = ORDEM.index(k)
        for lp in f.loops:
            x, y, z = lp.vert.co
            u = {'frente': (x + w / 2) / w, 'tras': (w / 2 - x) / w, 'xneg': (d / 2 - y) / d, 'xpos': (y + d / 2) / d,
                 'cima': (x + w / 2) / w, 'baixo': (x + w / 2) / w}[k]
            v = {'cima': (y + d / 2) / d, 'baixo': (d / 2 - y) / d}.get(k, (z + h / 2) / h)
            lp[uv].uv = (u, v)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    o.location = centro
    for k in ORDEM:
        me.materials.append(mats.get(k) or mats.get('lado') or mats['frente'])
    if chanfro:
        mod = o.modifiers.new('chanfro', 'BEVEL')
        mod.width, mod.segments = chanfro, 2
        mod.harden_normals = True
    for p in me.polygons:
        p.use_smooth = False
    ligar(o)
    bpy.context.view_layer.update()
    if pai:
        o.parent = pai
        o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


# ---------------------------------------------------------------- pintura das texturas (PIL)

def tecido(base, w, h, facetas=True, semente=1, ruido=10):
    """Tecido com sombreamento em facetas (o moletom low-poly do Kromo oficial) ou só granulado."""
    rnd = random.Random(semente)
    im = Image.new('RGB', (w, h), rgb(base))
    d = ImageDraw.Draw(im)
    if facetas:
        passo = PX // 2
        for y in range(-passo, h + passo, passo):
            for x in range(-passo, w + passo, passo):
                for tri in (((x, y), (x + passo, y), (x, y + passo)),
                            ((x + passo, y), (x + passo, y + passo), (x, y + passo))):
                    k = rnd.uniform(-1, 1) * ruido
                    c = tuple(max(0, min(255, int(v + k))) for v in rgb(base))
                    d.polygon([(px + rnd.randint(-6, 6), py + rnd.randint(-6, 6)) for px, py in tri], fill=c)
    return im


def escurecer(h, f):
    return '#%02x%02x%02x' % tuple(int(c * f) for c in rgb(h))


def faixa(im, y0, y1, cor):
    ImageDraw.Draw(im).rectangle((0, y0, im.width, y1), fill=rgb(cor))


def sombra_dobras(im, n=4, semente=3, cor=(0, 0, 0), alfa=40):
    """Dobras de tecido (riscos suaves), como as das roupas clássicas que o Ryex usa."""
    rnd = random.Random(semente)
    cam = Image.new('L', im.size, 0)
    d = ImageDraw.Draw(cam)
    for _ in range(n):
        x = rnd.randint(0, im.width)
        y = rnd.randint(0, im.height)
        d.line((x, y, x + rnd.randint(-40, 40), y + rnd.randint(30, 90)), fill=alfa, width=rnd.randint(6, 14))
    cam = cam.filter(ImageFilter.GaussianBlur(6))
    escuro = Image.new('RGB', im.size, cor)
    return Image.composite(escuro, im, cam)


# ---------------------------------------------------------------- rostos (decalques)

def rosto(tipo, extra=None):
    """Decalque de rosto 512x512 transparente, no estilo dos rostos do Roblox: traço preto grosso."""
    L = 512
    im = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    P, B = (22, 18, 18, 255), (255, 255, 255, 255)
    olho_y = 215
    if tipo in ('sorriso', 'travesso', 'explica'):
        for i, x in enumerate((180, 332)):
            d.ellipse((x - 26, olho_y - 40, x + 26, olho_y + 40), fill=P)
            d.ellipse((x - 6, olho_y - 28, x + 12, olho_y - 8), fill=B)
        if tipo == 'travesso':   # uma sobrancelha levantada, sorriso de lado
            d.line((140, 150, 215, 165), fill=P, width=16)
            d.line((297, 150, 372, 128), fill=P, width=16)
            d.chord((190, 270, 380, 400), 0, 180, fill=B, outline=P, width=12)
        elif tipo == 'explica':  # boca aberta falando
            d.line((140, 150, 215, 140), fill=P, width=16)
            d.line((297, 140, 372, 150), fill=P, width=16)
            d.ellipse((215, 300, 300, 380), fill=(120, 30, 40, 255), outline=P, width=12)
        else:
            d.chord((160, 250, 352, 400), 0, 180, fill=B, outline=P, width=12)
            for x in (210, 256, 302):
                d.line((x, 326, x, 395), fill=P, width=5)
    elif tipo == 'susto':
        for x in (180, 332):
            d.ellipse((x - 55, olho_y - 60, x + 55, olho_y + 60), fill=B, outline=P, width=12)
            d.ellipse((x - 16, olho_y - 18, x + 16, olho_y + 18), fill=P)
        d.line((125, 115, 210, 100), fill=P, width=14)
        d.line((302, 100, 387, 115), fill=P, width=14)
        d.ellipse((220, 320, 292, 420), fill=(120, 30, 40, 255), outline=P, width=12)
    elif tipo == 'medo':     # olhos tremendo, boca em zigue-zague
        for x in (180, 332):
            d.ellipse((x - 48, olho_y - 52, x + 48, olho_y + 52), fill=B, outline=P, width=12)
            d.ellipse((x - 12, olho_y - 6, x + 12, olho_y + 26), fill=P)
        d.line((130, 140, 215, 115), fill=P, width=14)
        d.line((297, 115, 382, 140), fill=P, width=14)
        pts = [(180 + i * 25, 360 + (12 if i % 2 else -12)) for i in range(7)]
        d.line(pts, fill=P, width=10)
    elif tipo == 'cantando':  # olhos fechados, boca aberta (o Seu Gervásio cantarolando)
        for x in (180, 332):
            d.arc((x - 40, olho_y - 20, x + 40, olho_y + 40), 200, 340, fill=P, width=12)
        d.ellipse((210, 300, 300, 390), fill=(120, 30, 40, 255), outline=P, width=12)
    if extra == 'sardas':
        for x, y in ((130, 290), (150, 305), (115, 310), (380, 290), (360, 305), (395, 310)):
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(170, 95, 60, 255))
    if extra == 'bigode':
        d.chord((150, 255, 362, 345), 180, 360, fill=(165, 165, 170, 255), outline=(110, 110, 115, 255), width=6)
    return im


def cabeca(nome, pele, rostos, pai, centro):
    """Cabeça clássica do Roblox: cilindro de 1,2 x 1,2 de bordas bem arredondadas, com o rosto projetado na frente.
    `rostos` = lista de imagens (expressões); a expressão é a propriedade 'expr' do objeto (0, 1, 2...)."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.6, depth=1.2, location=centro)
    o = bpy.context.object
    o.name = nome
    mod = o.modifiers.new('arredonda', 'BEVEL')
    mod.width, mod.segments, mod.limit_method = 0.3, 6, 'ANGLE'
    bpy.ops.object.shade_smooth()
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    n, ln = nt.nodes, nt.links
    b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.55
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
    u.inputs[1].default_value = 1 / math.radians(130)   # o rosto cobre 130° da volta da cabeça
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
    expr = n.new('ShaderNodeAttribute')     # a expressão vem da propriedade 'expr' do objeto (animável)
    expr.attribute_type = 'OBJECT'
    expr.attribute_name = 'expr'
    cor = n.new('ShaderNodeRGB')
    cor.outputs[0].default_value = (*lin(pele), 1)
    atual = cor.outputs[0]
    for i, im in enumerate(rostos):
        arq = os.path.join(TMP, f'{nome}-rosto{i}.png')
        im.save(arq)
        t = n.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(arq)
        t.extension = 'CLIP'
        ln.new(comb.outputs[0], t.inputs['Vector'])
        igual = n.new('ShaderNodeMath')
        igual.operation = 'COMPARE'
        igual.inputs[1].default_value = i
        igual.inputs[2].default_value = 0.5
        ln.new(expr.outputs['Fac'], igual.inputs[0])
        fator = n.new('ShaderNodeMath')
        fator.operation = 'MULTIPLY'
        ln.new(igual.outputs[0], fator.inputs[0])
        ln.new(t.outputs['Alpha'], fator.inputs[1])
        mix = n.new('ShaderNodeMix')
        mix.data_type = 'RGBA'
        ln.new(fator.outputs[0], mix.inputs['Factor'])
        ln.new(atual, mix.inputs[6])
        ln.new(t.outputs['Color'], mix.inputs[7])
        atual = mix.outputs[2]
    ln.new(atual, b.inputs['Base Color'])
    o.data.materials.append(m)
    o['expr'] = 0.0
    o.parent = pai
    o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


# ---------------------------------------------------------------- o corpo R6

def r6(nome, roupa, pele, rostos, base=(0, 0, 0)):
    """Monta um R6. `roupa` = dict com as imagens: tronco_frente, tronco_tras, tronco_lado, tronco_cima,
    braco_frente, braco_lado, perna_frente, perna_lado (PIL), cada uma já com mão/sapato desenhados.
    Devolve as juntas: raiz, tronco, pescoco, ombro_e/d, quadril_e/d, cabeca."""
    raiz = vazio(nome, base)
    x0, y0, z0 = base
    tronco = vazio(nome + '_tronco', (x0, y0, z0 + 3.0), raiz)
    M = {k: mat_imagem(f'{nome}_{k}', im) for k, im in roupa.items()}
    pele_m = mat_cor(nome + '_pele', pele)
    bloco(nome + '_torso', (2, 1, 2), (x0, y0, z0 + 3.0),
          {'frente': M['tronco_frente'], 'tras': M['tronco_tras'], 'lado': M['tronco_lado'],
           'cima': M['tronco_cima'], 'baixo': M['tronco_cima']}, tronco)
    J = {'raiz': raiz, 'tronco': tronco}
    for lado, sx in (('d', -1), ('e', 1)):       # 'd' = direita do personagem (x negativo, ele olha para -Y)
        om = vazio(f'{nome}_ombro_{lado}', (x0 + 1.5 * sx, y0, z0 + 3.5), tronco)
        bloco(f'{nome}_braco_{lado}', (1, 1, 2), (x0 + 1.5 * sx, y0, z0 + 3.0),
              {'frente': M['braco_frente'], 'tras': M['braco_frente'], 'lado': M['braco_lado'],
               'cima': M['braco_cima'], 'baixo': pele_m}, om)
        qd = vazio(f'{nome}_quadril_{lado}', (x0 + 0.5 * sx, y0, z0 + 2.0), tronco)
        bloco(f'{nome}_perna_{lado}', (1, 1, 2), (x0 + 0.5 * sx, y0, z0 + 1.0),
              {'frente': M['perna_frente'], 'tras': M['perna_tras'], 'lado': M['perna_lado'],
               'cima': M['perna_cima'], 'baixo': M['sola']}, qd)
        J['ombro_' + lado], J['quadril_' + lado] = om, qd
    pesc = vazio(nome + '_pescoco', (x0, y0, z0 + 4.0), tronco)
    J['pescoco'] = pesc
    J['cabeca'] = cabeca(nome + '_cabeca', pele, rostos, pesc, (x0, y0, z0 + 4.6))
    return J


def membro(cor_cima, cor_meio=None, cor_ponta=None, ponta=0.0, meio=(0.0, 0.0), w=PX, h=2 * PX, facetas=True, semente=1,
           listras=None):
    """Textura de braço ou perna: cor de cima, uma faixa no meio (punho, barra) e a ponta (mão, sapato).
    ponta e meio em frações da altura, de baixo para cima."""
    im = tecido(cor_cima, w, h, facetas, semente)
    if meio[1] > meio[0]:
        faixa(im, int(h * (1 - meio[1])), int(h * (1 - meio[0])), cor_meio)
    if listras:   # meias listradas: (de, até, cor1, cor2, n)
        a, b_, c1, c2, nl = listras
        y1, y2 = h * (1 - b_), h * (1 - a)
        for i in range(nl):
            faixa(im, int(y1 + (y2 - y1) * i / nl), int(y1 + (y2 - y1) * (i + 1) / nl), c1 if i % 2 == 0 else c2)
    if ponta:
        faixa(im, int(h * (1 - ponta)), h, cor_ponta)
    return im


# ---------------------------------------------------------------- os personagens

def roupa_kromo():
    verde, verde_esc, cinza = '#8fe01f', '#1f4a22', '#3a3a42'
    frente = sombra_dobras(tecido(verde, 2 * PX, 2 * PX, semente=11), 5, 4)
    d = ImageDraw.Draw(frente)
    d.rounded_rectangle((60, 150, 196, 225), 10, outline=rgb(escurecer(verde, 0.7)), width=6)   # bolso canguru
    for x in (108, 148):                                                                      # cordão do capuz
        d.line((x, 0, x, 105), fill=rgb('#1c1a1a'), width=7)
        d.rectangle((x - 6, 100, x + 6, 118), fill=rgb('#1c1a1a'))
    d.polygon([(96, 0), (160, 0), (128, 40)], fill=rgb(escurecer(verde, 0.75)))                   # gola em V
    faixa(frente, 232, 256, escurecer(verde, 0.8))                                              # barra
    tras = sombra_dobras(tecido(verde, 2 * PX, 2 * PX, semente=12), 4, 5)
    faixa(tras, 232, 256, escurecer(verde, 0.8))
    lado = tecido(verde, PX, 2 * PX, semente=13)
    faixa(lado, 232, 256, escurecer(verde, 0.8))
    braco = membro(verde, verde_esc, '#f0a868', ponta=0.18, meio=(0.18, 0.34), semente=14)
    braco_l = membro(verde, verde_esc, '#f0a868', ponta=0.18, meio=(0.18, 0.34), semente=15)
    perna = membro(cinza, '#f2f2f2', '#a6f03c', ponta=0.06, meio=(0.06, 0.3), semente=16)   # tênis branco, sola lima
    ImageDraw.Draw(perna).line((20, int(2 * PX * 0.76), 108, int(2 * PX * 0.76)), fill=rgb('#cfcfcf'), width=4)
    perna_l = membro(cinza, '#f2f2f2', '#a6f03c', ponta=0.06, meio=(0.06, 0.3), semente=17)
    return {'tronco_frente': frente, 'tronco_tras': tras, 'tronco_lado': lado,
            'tronco_cima': tecido(verde, 2 * PX, PX, semente=18), 'braco_frente': braco, 'braco_lado': braco_l,
            'braco_cima': tecido(verde, PX, PX, semente=19), 'perna_frente': perna, 'perna_tras': perna,
            'perna_lado': perna_l, 'perna_cima': tecido(cinza, PX, PX, semente=20),
            'sola': tecido('#a6f03c', PX, PX, facetas=False)}


def roupa_nina():
    laranja, jeans, pele = '#ff7a1a', '#3d6fb5', '#f0b080'
    frente = tecido(laranja, 2 * PX, 2 * PX, facetas=False)
    d = ImageDraw.Draw(frente)
    d.rectangle((40, 70, 216, 256), fill=rgb(jeans))                    # peito da jardineira
    for x in (40, 196):
        d.rectangle((x, 0, x + 20, 75), fill=rgb(jeans))                  # alças
        d.ellipse((x + 2, 62, x + 18, 78), fill=rgb('#e8c040'))           # botões
    d.rounded_rectangle((88, 110, 168, 170), 8, outline=rgb('#2a5590'), width=5)
    frente = sombra_dobras(frente, 4, 7)
    tras = tecido(laranja, 2 * PX, 2 * PX, facetas=False)
    ImageDraw.Draw(tras).rectangle((40, 120, 216, 256), fill=rgb(jeans))
    lado = tecido(laranja, PX, 2 * PX, facetas=False)
    faixa(lado, 140, 256, jeans)
    braco = membro(laranja, laranja, pele, ponta=0.62, facetas=False)
    perna = membro(jeans, pele, '#7a3fc0', ponta=0.16, meio=(0.16, 0.62), facetas=False,
                   listras=(0.16, 0.48, '#7a3fc0', '#ffd23a', 6))
    faixa(perna, 0, int(2 * PX * 0.38), jeans)                         # o short vai até 38% da perna
    return {'tronco_frente': frente, 'tronco_tras': tras, 'tronco_lado': lado,
            'tronco_cima': tecido(laranja, 2 * PX, PX, facetas=False), 'braco_frente': braco, 'braco_lado': braco,
            'braco_cima': tecido(laranja, PX, PX, facetas=False), 'perna_frente': perna, 'perna_tras': perna,
            'perna_lado': perna, 'perna_cima': tecido(jeans, PX, PX, facetas=False),
            'sola': tecido('#f2f2f2', PX, PX, facetas=False)}


def roupa_gervasio():
    azul, pele = '#2b3fa8', '#e8a878'
    frente = tecido(azul, 2 * PX, 2 * PX, facetas=False)
    d = ImageDraw.Draw(frente)
    d.polygon([(100, 0), (156, 0), (128, 38)], fill=rgb('#f4f4f4'))      # camiseta branca na gola
    d.line((128, 38, 128, 256), fill=rgb('#1c2a78'), width=5)             # zíper
    for x in (40, 150):
        d.rectangle((x, 60, x + 66, 110), outline=rgb('#1c2a78'), width=5)  # bolsos do peito
    faixa(frente, 196, 212, '#1c2a78')                                    # cinto
    frente = sombra_dobras(frente, 5, 9, alfa=55)
    tras = sombra_dobras(tecido(azul, 2 * PX, 2 * PX, facetas=False), 4, 10)
    lado = tecido(azul, PX, 2 * PX, facetas=False)
    braco = membro(azul, '#1c2a78', pele, ponta=0.16, meio=(0.16, 0.24), facetas=False)
    perna = membro(azul, '#1c2a78', '#6b4024', ponta=0.18, meio=(0.18, 0.26), facetas=False)
    return {'tronco_frente': frente, 'tronco_tras': tras, 'tronco_lado': lado,
            'tronco_cima': tecido(azul, 2 * PX, PX, facetas=False), 'braco_frente': braco, 'braco_lado': braco,
            'braco_cima': tecido(azul, PX, PX, facetas=False), 'perna_frente': perna, 'perna_tras': perna,
            'perna_lado': perna, 'perna_cima': tecido(azul, PX, PX, facetas=False),
            'sola': tecido('#4a2c18', PX, PX, facetas=False)}


def roupa_professora():
    roxo, saia, pele = '#8a4fc8', '#3a3550', '#c98a5a'
    frente = tecido('#f4f0e8', 2 * PX, 2 * PX, facetas=False)
    d = ImageDraw.Draw(frente)
    d.rectangle((0, 0, 70, 256), fill=rgb(roxo))
    d.rectangle((186, 0, 256, 256), fill=rgb(roxo))
    lado = tecido(roxo, PX, 2 * PX, facetas=False)
    braco = membro(roxo, roxo, pele, ponta=0.15, facetas=False)
    perna = membro(saia, pele, '#222222', ponta=0.1, meio=(0.1, 0.55), facetas=False)
    return {'tronco_frente': frente, 'tronco_tras': tecido(roxo, 2 * PX, 2 * PX, facetas=False), 'tronco_lado': lado,
            'tronco_cima': tecido(roxo, 2 * PX, PX, facetas=False), 'braco_frente': braco, 'braco_lado': braco,
            'braco_cima': tecido(roxo, PX, PX, facetas=False), 'perna_frente': perna, 'perna_tras': perna,
            'perna_lado': perna, 'perna_cima': tecido(saia, PX, PX, facetas=False),
            'sola': tecido('#222222', PX, PX, facetas=False)}


# ---------------------------------------------------------------- acessórios

def facetado(o):
    for p in o.data.polygons:
        p.use_smooth = False


def capuz_zumbi(J, nome='kromo'):
    """O capuz de cabeça de zumbi do Kromo como acessório: casca low-poly em volta da cabeça, aberta na frente,
    com o olho de cima meio fechado, os dentes na borda, os pontos de costura e o curativo em X."""
    cab = J['cabeca']
    c = cab.matrix_world.translation
    verde, verde_esc = '#8fe01f', '#1f4a22'
    m = mat_cor(nome + '_capuz', verde, 0.65)
    R, CZ = 0.98, 0.14          # raio do capuz e quanto o centro fica acima do centro da cabeça
    centro = Vector((c.x, c.y + 0.1, c.z + CZ))
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=R, location=centro)
    cap = bpy.context.object
    cap.name = nome + '_capuz'
    cap.scale = (1.0, 1.0, 1.1)
    bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new()
    bm.from_mesh(cap.data)
    tirar = [f for f in bm.faces if (f.calc_center_median() - centro).y < -0.3 and (f.calc_center_median() - centro).z < 0.42
             and abs((f.calc_center_median() - centro).x) < 0.72]
    bmesh.ops.delete(bm, geom=tirar, context='FACES')
    bm.to_mesh(cap.data)
    bm.free()
    cap.modifiers.new('grosso', 'SOLIDIFY').thickness = 0.08
    cap.data.materials.append(m)
    facetado(cap)
    pecas = [cap]

    def na_casca(x, elev):
        """Ponto na superfície da frente do capuz: x de lado, elev = ângulo acima do centro."""
        y = -math.sqrt(max(0.0, R * R - x * x)) * math.cos(math.radians(elev))
        return Vector((centro.x + x, centro.y + y, centro.z + R * 1.1 * math.sin(math.radians(elev))))

    branco, preto = mat_cor(nome + '_olhoz', '#ffffff', 0.35), mat_cor(nome + '_pupz', '#151515', 0.3)
    p_olho = na_casca(-0.34, 42)          # o olho grande do zumbi (o da esquerda de quem olha), meio fechado
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, segments=16, ring_count=8, location=p_olho)
    o = bpy.context.object
    o.data.materials.append(branco)
    pecas.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, segments=12, ring_count=6, location=p_olho + Vector((0.04, -0.27, -0.05)))
    o = bpy.context.object
    o.data.materials.append(preto)
    pecas.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.31, segments=16, ring_count=8, location=p_olho + Vector((0, -0.01, 0.04)))
    o = bpy.context.object                 # pálpebra: meia esfera verde por cima
    o.scale = (1.02, 1.02, 0.62)
    o.location.z += 0.1
    o.data.materials.append(m)
    pecas.append(o)
    dente = mat_cor(nome + '_dente', '#f6eedc', 0.5)
    for k in range(7):         # os dentes na borda de cima da abertura
        a = math.radians(-66 + k * 22)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(centro.x + 0.7 * math.sin(a), centro.y - 0.7,
                                                          centro.z - 0.1 + 0.55 * math.cos(a)))
        o = bpy.context.object
        o.scale = (0.1, 0.07, 0.12)
        o.rotation_euler = (0, -a, 0)
        o.data.materials.append(dente)
        pecas.append(o)
    costura = mat_cor(nome + '_costura', verde_esc)
    for x, elev in ((0.05, 50), (0.62, 18)):
        pc = na_casca(x, elev)
        bpy.ops.mesh.primitive_cube_add(size=1, location=pc)
        o = bpy.context.object
        o.scale = (0.05, 0.05, 0.34)
        o.data.materials.append(costura)
        pecas.append(o)
        for dz in (-0.09, 0.05):
            bpy.ops.mesh.primitive_cube_add(size=1, location=pc + Vector((0, -0.02, dz)))
            o = bpy.context.object
            o.scale = (0.2, 0.05, 0.05)
            o.data.materials.append(costura)
            pecas.append(o)
    curativo = mat_cor(nome + '_curativo', '#f3b98a', 0.6)
    pb = na_casca(0.4, 40)
    for g in (40, -40):
        bpy.ops.mesh.primitive_cube_add(size=1, location=pb)
        o = bpy.context.object
        o.scale = (0.4, 0.05, 0.13)
        o.rotation_euler = (math.radians(-35), math.radians(g), math.radians(20))
        o.data.materials.append(curativo)
        pecas.append(o)
    cabelo = mat_cor(nome + '_cabelo', '#1c1a1a', 0.5)
    for k, x in enumerate((-0.4, -0.2, 0.0, 0.2, 0.4)):   # a franja espetada aparecendo no capuz
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.16, depth=0.4,
                                        location=(c.x + x, c.y - 0.52, c.z + 0.46 - 0.04 * (k % 2)),
                                        rotation=(math.radians(205), math.radians(x * 40), 0))
        o = bpy.context.object
        o.data.materials.append(cabelo)
        pecas.append(o)
    for o in pecas:
        facetado(o)
        o.parent = cab
        o.matrix_parent_inverse = cab.matrix_world.inverted()
    return pecas


def cabelo_nina(J, nome='nina'):
    cab = J['cabeca']
    c = cab.matrix_world.translation
    preto, vermelho = mat_cor(nome + '_cabelo', '#141218', 0.35), mat_cor(nome + '_bone', '#e02424', 0.6)
    pecas = [
        bloco(nome + '_cabelo_tras', (1.36, 0.5, 1.55), (c.x, c.y + 0.42, c.z - 0.3), {'frente': preto}, chanfro=0.08),
        bloco(nome + '_cabelo_e', (0.2, 0.95, 1.35), (c.x + 0.64, c.y + 0.05, c.z - 0.2), {'frente': preto}, chanfro=0.06),
        bloco(nome + '_cabelo_d', (0.2, 0.95, 1.35), (c.x - 0.64, c.y + 0.05, c.z - 0.2), {'frente': preto}, chanfro=0.06),
        bloco(nome + '_franja', (1.24, 0.22, 0.32), (c.x, c.y - 0.55, c.z + 0.42), {'frente': preto}, chanfro=0.06),
    ]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.68, segments=24, ring_count=12, location=(c.x, c.y + 0.02, c.z + 0.52))
    copa = bpy.context.object
    copa.scale = (1.0, 1.0, 0.6)
    copa.data.materials.append(vermelho)
    bpy.ops.object.shade_smooth()
    pecas += [copa, bloco(nome + '_aba', (0.95, 0.7, 0.07), (c.x, c.y + 0.85, c.z + 0.48), {'frente': vermelho},
                          chanfro=0.03)]
    for o in pecas:
        o.parent = cab
        o.matrix_parent_inverse = cab.matrix_world.inverted()
    return pecas


def cabelo_gervasio(J, nome='gervasio'):
    cab = J['cabeca']
    c = cab.matrix_world.translation
    cinza = mat_cor(nome + '_cabelo', '#a9a9b0', 0.8)
    pecas = []
    for sx in (-1, 1):
        for dy, dz, r in ((0.05, 0.05, 0.27), (0.3, 0.12, 0.25), (0.15, -0.18, 0.22), (0.45, -0.1, 0.22)):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r, location=(c.x + sx * 0.62, c.y + dy, c.z + dz))
            o = bpy.context.object
            bpy.ops.object.shade_smooth()
            o.data.materials.append(cinza)
            pecas.append(o)
    bigode = bloco(nome + '_bigode', (0.72, 0.16, 0.2), (c.x, c.y - 0.62, c.z - 0.1), {'frente': cinza}, chanfro=0.07)
    pecas.append(bigode)
    for o in pecas:
        o.parent = cab
        o.matrix_parent_inverse = cab.matrix_world.inverted()
    return pecas


def coque(J, nome='prof'):
    cab = J['cabeca']
    c = cab.matrix_world.translation
    m = mat_cor(nome + '_cabelo', '#4a2a18', 0.5)
    pecas = [bloco(nome + '_cabelo', (1.3, 1.3, 0.5), (c.x, c.y + 0.08, c.z + 0.5), {'frente': m}, chanfro=0.15)]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.32, location=(c.x, c.y + 0.6, c.z + 0.55))
    pecas.append(bpy.context.object)
    pecas[-1].data.materials.append(m)
    for o in pecas:
        o.parent = cab
        o.matrix_parent_inverse = cab.matrix_world.inverted()
    return pecas


# ---------------------------------------------------------------- pose e animação (o jeito do R6)

def pose(J, f, ombro_d=0.0, ombro_e=0.0, quadril_d=0.0, quadril_e=0.0, cabeca=(0.0, 0.0), tronco=0.0,
         ombro_d_lado=0.0, ombro_e_lado=0.0):
    """Ângulos em radianos (positivo = para a frente). O R6 só gira em X nos membros, como no Roblox."""
    for k, a, lado in (('ombro_d', ombro_d, ombro_d_lado), ('ombro_e', ombro_e, ombro_e_lado),
                       ('quadril_d', quadril_d, 0.0), ('quadril_e', quadril_e, 0.0)):
        J[k].rotation_euler = (-a, lado, 0)
        J[k].keyframe_insert('rotation_euler', frame=f)
    J['pescoco'].rotation_euler = (cabeca[0], 0, cabeca[1])
    J['pescoco'].keyframe_insert('rotation_euler', frame=f)
    J['tronco'].rotation_euler = (tronco, 0, 0)
    J['tronco'].keyframe_insert('rotation_euler', frame=f)


def curvas(obj):
    """As F-curves de um objeto (Blender 4 e 5: no 5 a ação tem camadas e "channelbags")."""
    ad = obj.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, 'fcurves'):
        try:
            return list(act.fcurves)
        except (AttributeError, RuntimeError):
            pass
    out = []
    for ly in getattr(act, 'layers', []):
        for st in ly.strips:
            for cb in getattr(st, 'channelbags', []):
                out += list(cb.fcurves)
    return out


def expressao(J, f, i):
    """Troca a expressão do rosto no quadro f (fica fixa até a próxima troca: curva constante).
    Na prévia de 15/12 a curva saía linear e o rosto passava por outras expressões no caminho."""
    cab = J['cabeca']
    cab['expr'] = float(i)
    cab.keyframe_insert('["expr"]', frame=f)
    for fc in curvas(cab):
        if fc.data_path == '["expr"]':
            for kp in fc.keyframe_points:
                kp.interpolation = 'CONSTANT'


def lugar(J, f, x, y, giro=0.0):
    """Põe o personagem em (x, y) olhando na direção `giro` (0 = para -Y, a câmera padrão)."""
    J['raiz'].location = (x, y, 0)
    J['raiz'].rotation_euler = (0, 0, giro)
    J['raiz'].keyframe_insert('location', frame=f)
    J['raiz'].keyframe_insert('rotation_euler', frame=f)
