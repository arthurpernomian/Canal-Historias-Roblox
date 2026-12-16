"""Bonecos de blocos clássicos (16/12/2026), no modelo de corpo das imagens do usuário (cerebro/biblia/referencias-blocos/).

Tronco 2 x 2 x 1, braços e pernas 1 x 2 x 1, quina quase viva, sem mãos: a roupa é pintada no bloco, com a sombra das
dobras e as bordas escurecidas. O Kromo leva borda preta forte e um contorno preto em volta, para se destacar dos outros.

kromo(), nina(), gervasio(), professora() devolvem o J de sempre (raiz, tronco, pescoco, cabeca, ombro_d/e, quadril_d/e).
'd' = direita do boneco (x negativo); ele olha para -Y. 1 unidade = 1 stud.
"""
import math
import os
import random
import sys

import bpy
import numpy as np
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', '2026-12-15-kromo-plano-unico')]
import estilo  # noqa: E402
import rostos  # noqa: E402
import tecidos  # noqa: E402

estilo.instalar()
estilo.olhos, estilo.boca, estilo.OLHOS, estilo.BOCAS = rostos.olhos, rostos.boca, rostos.OLHOS, rostos.BOCAS
r6 = estilo.r6
Image, ImageDraw, ImageFilter = estilo.Image, estilo.ImageDraw, estilo.ImageFilter
PX = 256                                            # pixels por stud
VERDE, PRETO, PELE = '#12a832', '#0b0b0d', '#e6b588'


# ---------------------------------------------------------------- pintura

def _dobras(im, n, semente, alfa):
    """Dobras largas e macias da camisa: sombra e, ao lado, um brilho leve."""
    rnd = random.Random(semente)
    W, H = im.size
    for cor, dx, a in (((0, 0, 0), 0, alfa), ((255, 255, 255), 16, alfa // 5)):
        r2 = random.Random(semente)
        m = Image.new('L', im.size, 0)
        d = ImageDraw.Draw(m)
        for _ in range(n):
            lado = r2.choice((-1, 1))
            x0 = W * (0.5 - lado * 0.5)
            y0 = r2.uniform(0.12, 0.95) * H
            comp, cai = r2.uniform(0.25, 0.5) * W, r2.uniform(-0.1, 0.16) * H
            pts = [(x0 + lado * comp * t, y0 + dx + cai * t + 10 * math.sin(3 * t + y0)) for t in (i / 10 for i in range(11))]
            for i in range(10):
                d.line((*pts[i], *pts[i + 1]), fill=int(a * (1 - i / 10)), width=int(26 * (1 - i / 14)))
        m = m.filter(ImageFilter.GaussianBlur(15))
        im = Image.composite(Image.new('RGB', im.size, cor), im, m)
    return im


def _bordas(im, forte):
    """Escurece as bordas da face. forte = 1: linha preta e sombra larga (o Kromo); 0,35: só uma sombra leve."""
    W, H = im.size
    for larg, borra, alfa in ((30, 24, 0.62 * forte), (9, 3.0, 0.95 * max(0.0, forte - 0.3) / 0.7)):
        if alfa <= 0:
            continue
        m = Image.new('L', (W + 160, H + 160), 255)
        ImageDraw.Draw(m).rectangle((80 + larg, 80 + larg, 79 + W - larg, 79 + H - larg), fill=0)
        m = m.filter(ImageFilter.GaussianBlur(borra)).crop((80, 80, 80 + W, 80 + H)).point(lambda v: int(v * alfa))
        im = Image.composite(Image.new('RGB', im.size, (6, 4, 4)), im, m)
    return im


def face(w, h, faixas, forte, dobras=0, semente=1, desenho=None):
    """Uma face do bloco (w x h em studs). faixas = [(até, cor)], de cima (0) para baixo (1)."""
    im = Image.new('RGB', (int(w * PX), int(h * PX)))
    d = ImageDraw.Draw(im)
    W, H = im.size
    y = 0
    for ate, cor in faixas:
        d.rectangle((0, y, W, ate * H), fill=r6.rgb(cor))
        y = ate * H
    liso = np.asarray(im).copy()
    if desenho:
        desenho(im, d, W, H)
    chapado = np.asarray(im).copy()
    por_cima = np.any(chapado != liso, axis=-1) if forte < 0.5 else np.zeros((H, W), bool)
    if forte < 0.5 and not dobras:
        dobras = round(2 + 1.2 * w * h)
    if dobras:
        im = _dobras(im, dobras, semente, int(78 * forte) if forte > 0.5 else 44)
    cores = {'#%02x%02x%02x' % tuple(c) for c in np.unique(chapado.reshape(-1, 3)[::7], axis=0)}
    cor, altura = tecidos.vestir(chapado, np.asarray(im), cores, por_cima, forte, semente, r6.rgb)
    im = Image.fromarray(cor)
    for ate, _ in faixas[:-1]:                                     # a barra da manga e do tênis
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).rectangle((0, ate * H - 5, W, ate * H + 12), fill=int(200 * forte))
        im = Image.composite(Image.new('RGB', im.size, (6, 4, 4)), im, m.filter(ImageFilter.GaussianBlur(4)))
        m = Image.new('L', im.size, 0)                             # a sombra que a manga e a barra jogam embaixo
        ImageDraw.Draw(m).rectangle((0, ate * H, W, ate * H + 26), fill=95)
        m = m.filter(ImageFilter.GaussianBlur(14))
        ImageDraw.Draw(m).rectangle((0, 0, W, ate * H), fill=0)
        im = Image.composite(Image.new('RGB', im.size, (70, 22, 20)), im, m)
    im = _bordas(im, forte) if forte > 0.5 else im
    im.altura = Image.fromarray(altura)
    return im


def _mat(nome, im):
    m = estilo.mat_imagem(nome, im, 0.6)
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Coat Weight'].default_value = 0.12
    b.inputs['Specular IOR Level'].default_value = 0.35
    for l in list(b.inputs['Normal'].links):
        nt.links.remove(l)
    if getattr(im, 'altura', None):                                 # o relevo do tecido
        arq = os.path.join(estilo.TMP, nome + '_relevo.png')
        im.altura.save(arq)
        x, bp = nt.nodes.new('ShaderNodeTexImage'), nt.nodes.new('ShaderNodeBump')
        x.image = bpy.data.images.load(arq)
        x.image.colorspace_settings.name = 'Non-Color'
        bp.inputs['Strength'].default_value, bp.inputs['Distance'].default_value = 0.55, 0.02
        nt.links.new(x.outputs['Color'], bp.inputs['Height'])
        nt.links.new(bp.outputs[0], b.inputs['Normal'])
    b.inputs['Roughness'].default_value, b.inputs['Coat Weight'].default_value = 0.78, 0.0
    b.inputs['Sheen Weight'].default_value = 0.15                   # a penugem do pano na contraluz
    return m


def _caixa(nome, tam, centro, mats, pai):
    o = r6._bloco_original(nome, tam, centro, mats, pai, 0)
    mod = o.modifiers.new('chanfro', 'BEVEL')
    mod.width, mod.segments, mod.harden_normals = 0.035, 3, True
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def corpo(nome, base, tronco_f, tronco_t, tronco_l, tronco_c, braco, perna, pele, forte, iris='castanho'):
    """braco/perna = função(face) -> imagem, com face em 'frente', 'lado' ('cima' e 'baixo' são cores)."""
    x0, y0, z0 = base
    v = r6.vazio
    raiz = v(nome, base)
    tr = v(nome + '_tronco', (x0, y0, z0 + 3), raiz)
    J = {'raiz': raiz, 'tronco': tr, 'nome': nome, 'blocos': True}
    M = {k: _mat(f'{nome}_{k}', im) for k, im in dict(
        tf=tronco_f, tt=tronco_t, tl=tronco_l, tc=tronco_c, bf=braco('frente'), bl=braco('lado'), bc=braco('cima'),
        bb=braco('baixo'), pf=perna('frente'), pl=perna('lado'), pc=perna('cima'), pb=perna('baixo')).items()}
    _caixa(nome + '_torso', (2, 1, 2), (x0, y0, z0 + 3),
           {'frente': M['tf'], 'tras': M['tt'], 'lado': M['tl'], 'cima': M['tc'], 'baixo': M['tc']}, tr)
    for l, sx in (('d', -1), ('e', 1)):                              # 0,012 de folga: as faces não brigam entre si
        om = v(f'{nome}_ombro_{l}', (x0 + 1.5 * sx, y0, z0 + 3.5), tr)
        _caixa(f'{nome}_braco_{l}', (0.988, 0.99, 1.99), (x0 + 1.506 * sx, y0, z0 + 3),
               {'frente': M['bf'], 'tras': M['bf'], 'lado': M['bl'], 'cima': M['bc'], 'baixo': M['bb']}, om)
        q = v(f'{nome}_quadril_{l}', (x0 + 0.5 * sx, y0, z0 + 2), tr)
        _caixa(f'{nome}_perna_{l}', (0.985, 0.985, 1.99), (x0 + 0.5 * sx, y0, z0 + 0.995),
               {'frente': M['pf'], 'tras': M['pl'], 'lado': M['pl'], 'cima': M['pc'], 'baixo': M['pb']}, q)
        J['ombro_' + l], J['quadril_' + l] = om, q
    J['pescoco'] = v(nome + '_pescoco', (x0, y0, z0 + 4), tr)
    rostos.cor_dos_olhos(iris)
    cab = estilo.cabeca(nome + '_cabeca', pele, [], J['pescoco'], (x0, y0, z0 + 4.6))
    cab = cab or bpy.data.objects[nome + '_cabeca']
    b = cab.data.materials[0].node_tree.nodes['Principled BSDF']
    b.inputs['Coat Weight'].default_value, b.inputs['Roughness'].default_value = 0.12, 0.55
    J['cabeca'] = cab
    return J


# ---------------------------------------------------------------- contorno preto

def _para_o_fundo(dist=0.45):
    """Afasta cada ponto da câmera na própria linha de visão: na imagem nada muda de lugar, mas a casca fica atrás do cabelo."""
    g = bpy.data.node_groups.get('para_o_fundo')
    if g:
        return g
    g = bpy.data.node_groups.new('para_o_fundo', 'GeometryNodeTree')
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    n, L = g.nodes.new, g.links.new
    ent, sai, cam, inf = n('NodeGroupInput'), n('NodeGroupOutput'), n('GeometryNodeInputActiveCamera'), n('GeometryNodeObjectInfo')
    pos, dif, nor, esc, mov = n('GeometryNodeInputPosition'), n('ShaderNodeVectorMath'), n('ShaderNodeVectorMath'), n('ShaderNodeVectorMath'), n('GeometryNodeSetPosition')
    inf.transform_space = 'RELATIVE'
    dif.operation, nor.operation, esc.operation = 'SUBTRACT', 'NORMALIZE', 'SCALE'
    esc.inputs['Scale'].default_value = dist
    L(cam.outputs[0], inf.inputs['Object'])
    L(pos.outputs[0], dif.inputs[0])
    L(inf.outputs['Location'], dif.inputs[1])
    L(dif.outputs[0], nor.inputs[0])
    L(nor.outputs[0], esc.inputs[0])
    L(ent.outputs[0], mov.inputs['Geometry'])
    L(esc.outputs[0], mov.inputs['Offset'])
    L(mov.outputs[0], sai.inputs[0])
    return g


def contorno(J, esp=0.022):
    """Casca preta um pouco maior, visível só pelas costas: a linha preta em volta da silhueta."""
    m = bpy.data.materials.new(J['nome'] + '_contorno')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    n = nt.nodes.new
    sai, mix, geo = n('ShaderNodeOutputMaterial'), n('ShaderNodeMixShader'), n('ShaderNodeNewGeometry')
    trans, preto = n('ShaderNodeBsdfTransparent'), n('ShaderNodeEmission')
    preto.inputs['Color'].default_value = (0.002, 0.002, 0.002, 1)
    nt.links.new(geo.outputs['Backfacing'], mix.inputs[0])
    nt.links.new(trans.outputs[0], mix.inputs[1])
    nt.links.new(preto.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], sai.inputs['Surface'])
    for o in [o for o in J['raiz'].children_recursive if o.type == 'MESH' and not o.get('sem_contorno')]:
        c = o.copy()
        c.hide_render = False                            # 'so_contorno' (o cabelo fundido): a peça some, a casca dela fica
        c.data = o.data.copy()
        c.name = o.name + '_contorno'
        c.data.materials.clear()
        c.data.materials.append(m)
        c.data.polygons.foreach_set('material_index', [0] * len(c.data.polygons))
        bpy.context.scene.collection.objects.link(c)
        d = c.modifiers.new('casca', 'DISPLACE')
        d.mid_level, d.strength = 0.0, esp / max(0.2, sum(abs(s) for s in o.scale) / 3)
        c.visible_shadow = False
        if o.get('so_contorno'):
            d.strength = esp * 0.8
            c.modifiers.new('fundo', 'NODES').node_group = _para_o_fundo()
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- peças da cabeça

def _fibra(m, cor, escala=(16, 16, 1.2), claro=1.9, relevo=0.5):
    """Riscos finos e relevo em cima de uma cor: fios de cabelo (compridos em z) ou pano (escala igual nos três eixos)."""
    nt = m.node_tree
    n, L, b = nt.nodes.new, nt.links.new, nt.nodes['Principled BSDF']
    tc, mp, rz, rp, bp = n('ShaderNodeTexCoord'), n('ShaderNodeMapping'), n('ShaderNodeTexNoise'), n('ShaderNodeValToRGB'), n('ShaderNodeBump')
    mp.inputs['Scale'].default_value = escala
    rz.inputs['Scale'].default_value, rz.inputs['Detail'].default_value = 1.6, 5
    c = estilo.lin(cor)
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.36, (*(v * 0.45 for v in c), 1)
    e[1].position, e[1].color = 0.68, (*(min(1, v * claro + 0.012) for v in c), 1)
    L(tc.outputs['Object'], mp.inputs[0])
    L(mp.outputs[0], rz.inputs['Vector'])
    L(rz.outputs['Fac'], rp.inputs[0])
    L(rp.outputs[0], b.inputs['Base Color'])
    L(rz.outputs['Fac'], bp.inputs['Height'])
    bp.inputs['Strength'].default_value, bp.inputs['Distance'].default_value = relevo, 0.03
    L(bp.outputs[0], b.inputs['Normal'])
    b.inputs['Coat Weight'].default_value = 0.0
    return m


def _prende(J, pecas):
    cab = J['cabeca']
    bpy.context.view_layer.update()
    for o in pecas:
        o.parent = cab
        o.matrix_parent_inverse = cab.matrix_world.inverted()


def _bola(pos, raio, esc, mat, giro=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=raio, segments=40, ring_count=20, location=pos, rotation=giro)
    o = bpy.context.object
    o.scale = esc
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    return o


def pintinho(J):
    """O pintinho amarelo sentado no alto da cabeça, olhando para a frente."""
    c = J['cabeca'].matrix_world.translation + Vector((0, 0.04, 0.6))

    def cor(n, h, rug=0.6):
        return estilo.mat_cor('pinto_' + n, h, rug, relevo=False)
    am, am2, lar, pr, br = (cor('amarelo', '#ffd21c'), cor('asa', '#f7b90c'), cor('bico', '#ff7a12', 0.45),
                            cor('olho', '#0c0a0a', 0.2), cor('brilho', '#ffffff', 0.3))
    ros = cor('bochecha', '#ff9a4a')
    V = Vector
    p = [_bola(c + V((0, 0.05, 0.2)), 0.3, (1.0, 1.08, 0.8), am),                 # corpo
         _bola(c + V((0, -0.1, 0.5)), 0.235, (1, 1, 0.96), am),                   # cabeça
         _bola(c + V((0, 0.38, 0.3)), 0.11, (0.8, 1.2, 0.6), am, (-0.7, 0, 0))]   # rabinho
    for s in (-1, 1):
        p.append(_bola(c + V((s * 0.285, 0.08, 0.22)), 0.17, (0.35, 1.1, 0.75), am2, (0.35, 0, s * 0.12)))
        p.append(_bola(c + V((s * 0.105, -0.298, 0.545)), 0.042, (0.9, 0.6, 1.15), pr))
        p.append(_bola(c + V((s * 0.105 - 0.012, -0.323, 0.563)), 0.014, (1, 0.6, 1), br))
        p.append(_bola(c + V((s * 0.155, -0.262, 0.465)), 0.036, (1, 0.5, 0.7), ros))
        for k in (-1, 0, 1):
            p.append(_bola(c + V((s * 0.12 + k * 0.035, -0.28, 0.012)), 0.03, (0.8, 2.0, 0.7), lar, (0, 0, k * 0.35)))
    for k, (gx, gy) in enumerate(((0.5, -0.45), (0.25, 0.0), (0.5, 0.45))):            # topete
        p.append(_bola(c + V((gy * 0.12, -0.09, 0.755)), 0.06, (0.4, 0.4, 1.3), am, (gx - 0.4, gy, 0)))
    for z, r, gx in ((0.5, 0.07, 1.45), (0.472, 0.052, 1.75)):                            # bico
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, radius2=0.008, depth=0.15, location=c + V((0, -0.375, z)),
                                        rotation=(gx, 0, 0))
        o = bpy.context.object
        o.scale = (1.15, 0.65, 1)
        bpy.ops.object.shade_smooth()
        o.data.materials.append(lar)
        p.append(o)
    _prende(J, p)
    return p


def lagrimas(J, ligadas=True):
    """Gotas de verdade escorrendo no rosto (para o choro)."""
    c = J['cabeca'].matrix_world.translation
    m = estilo.mat_cor(J['nome'] + '_lagrima', '#58bdf2', 0.12, relevo=False)
    p = [_bola(c + Vector((x, -math.sqrt(max(0.0, 0.62 ** 2 - x * x)), z)), r, (1, 0.8, 1.1), m)
         for x, z, r in ((-0.36, -0.17, 0.06), (-0.29, -0.36, 0.05), (0.35, -0.12, 0.055), (0.4, -0.31, 0.062), (0.27, -0.45, 0.045))]
    for o in p:
        o.hide_render = not ligadas
    _prende(J, p)
    J['lagrimas'] = p
    return p


# ---------------------------------------------------------------- os personagens

def _membro(faixas, cima, baixo, forte, frente=None, dobras=0):
    def f(qual):
        if qual in ('cima', 'baixo'):
            return face(1, 1, [(1, cima if qual == 'cima' else baixo)], forte)
        return face(1, 2, faixas, forte, dobras, 5 if qual == 'frente' else 8, frente if qual == 'frente' else None)
    return f


def kromo(base=(0, 0, 0), nome='kromo', topo=None):
    """Camisa e tênis verdes, calça preta, cabelo metade verde-limão e metade branco, contorno preto."""
    F = 1.0

    def gola(im, d, W, H):
        d.ellipse((W * 0.31, -H * 0.12, W * 0.69, H * 0.115), outline=(6, 6, 6), width=13)
        d.ellipse((W * 0.335, -H * 0.12, W * 0.665, H * 0.092), fill=r6.rgb(PELE))
        for i in range(34):                                            # costura da barra
            d.line((W * i / 34 + 4, H * 0.93, W * i / 34 + 10, H * 0.93), fill=(70, 214, 100), width=3)

    def tenis(im, d, W, H):
        for k in range(3):
            y = H * (0.79 + 0.035 * k)
            d.line((W * 0.3, y, W * 0.7, y), fill=(150, 240, 165), width=9)
    J = corpo(nome, base, face(2, 2, [(1, VERDE)], F, 9, 3, gola), face(2, 2, [(1, VERDE)], F, 8, 6),
              face(1, 2, [(1, VERDE)], F, 5, 9), face(2, 1, [(1, VERDE)], F),
              _membro([(0.46, VERDE), (1, PELE)], VERDE, PELE, F, dobras=0),
              _membro([(0.73, PRETO), (0.92, VERDE), (1, '#f1efe8')], PRETO, '#d8d6ce', F, tenis), PELE, F, 'azul')
    if topo is None:                                 # o cabelo oficial: metade verde-limão, metade branco
        import estilos
        topo = estilos.oficial
    topo(J)                                          # outros testes de cabeça: cabelos.py
    contorno(J)
    return J


def _cabelo_liso(J, cor, comprido=True, rabos=False):
    """Cabelo liso de brinquedo: calota, franja para o lado e a parte de trás caindo reta."""
    c = J['cabeca'].matrix_world.translation
    m = _fibra(estilo.mat_cor(J['nome'] + '_cabelo', cor, 0.42, relevo=False), cor)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.665, depth=1.0, location=c + Vector((0, 0.03, 0.2)))
    o = bpy.context.object
    b = o.modifiers.new('arredonda', 'BEVEL')
    b.width, b.segments, b.limit_method = 0.3, 10, 'ANGLE'
    bpy.ops.object.modifier_apply(modifier='arredonda')
    for v in o.data.vertices:                                         # abre o rosto: a frente sobe em curva
        if v.co.z < 0.3 and v.co.y < -0.12:
            k = min(1.0, (-0.12 - v.co.y) / 0.2)
            alvo = 0.16 + 0.12 * (v.co.x + 0.2)
            v.co.z += (max(v.co.z, alvo) - v.co.z) * k
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    p = [o]
    if comprido:
        t = r6._bloco_original(J['nome'] + '_tras', (1.22, 0.34, 1.75), c + Vector((0, 0.56, -0.5)), {'frente': m}, None, 0)
        b = t.modifiers.new('r', 'BEVEL')
        b.width, b.segments = 0.15, 6
        for q in t.data.polygons:
            q.use_smooth = True
        p.append(t)
        for s in (-1, 1):
            t = r6._bloco_original(J['nome'] + '_lado', (0.2, 0.4, 1.35), c + Vector((s * 0.62, -0.02, -0.32)), {'frente': m}, None, 0)
            b = t.modifiers.new('r', 'BEVEL')
            b.width, b.segments = 0.09, 5
            for q in t.data.polygons:
                q.use_smooth = True
            p.append(t)
    _prende(J, p)
    return m


def nina(base=(0, 0, 0), nome='nina'):
    """Camiseta laranja, jardineira jeans, meias listradas, tênis roxo, boné vermelho para trás e cabelo preto liso."""
    F, lar, jeans, pele = 0.32, '#ff7a1a', '#3d6fb5', '#f0b88c'

    def peito(im, d, W, H):
        d.rectangle((W * 0.17, H * 0.32, W * 0.83, H), fill=r6.rgb(jeans))
        for x in (0.17, 0.72):
            d.rectangle((W * x, 0, W * (x + 0.11), H * 0.34), fill=r6.rgb(jeans))
            d.ellipse((W * (x + 0.02), H * 0.3, W * (x + 0.09), H * 0.37), fill=(240, 200, 70))
        d.rounded_rectangle((W * 0.34, H * 0.48, W * 0.66, H * 0.74), 16, outline=(42, 85, 144), width=9)

    def costas(im, d, W, H):
        d.rectangle((W * 0.17, H * 0.5, W * 0.83, H), fill=r6.rgb(jeans))
    meias = [(0.4, jeans), (0.52, pele)] + [(0.52 + 0.08 * (i + 1), ('#7a3fc0', '#ffd23a')[i % 2]) for i in range(4)]
    J = corpo(nome, base, face(2, 2, [(1, lar)], F, 0, 1, peito), face(2, 2, [(1, lar)], F, 0, 1, costas),
              face(1, 2, [(0.55, lar), (1, jeans)], F), face(2, 1, [(1, lar)], F),
              _membro([(0.42, lar), (1, pele)], lar, pele, F),
              _membro(meias + [(0.94, '#6a2fb4'), (1, '#f2f2f2')], jeans, '#e8e8e8', F), pele, F)
    _cabelo_liso(J, '#17141b')
    c = J['cabeca'].matrix_world.translation
    vm = _fibra(estilo.mat_cor(nome + '_bone', '#e02424', 0.75, relevo=False), '#e02424', (34, 34, 34), 1.15, 0.35)
    copa = _bola(c + Vector((0, 0.04, 0.42)), 0.71, (1, 1, 0.78), vm)
    for v in copa.data.vertices:                                      # achata embaixo: vira copa de boné, não boina
        z = v.co.z
        v.co.z = max(z, -0.04)
        k = 0.71 / max(0.5, math.hypot(v.co.x, v.co.y)) if 0.0 > z else 1.0
        if z < 0 and math.hypot(v.co.x, v.co.y) > 0.5:
            v.co.x *= k
            v.co.y *= k
    aba = _bola(c + Vector((0, 0.9, 0.42)), 0.46, (1.15, 0.95, 0.1), vm, (-0.15, 0, 0))
    botao = _bola(c + Vector((0, 0.04, 0.98)), 0.06, (1, 1, 0.5), vm)
    branco = estilo.mat_cor(nome + '_bone_fita', '#1c1a20', 0.5, relevo=False)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.705, minor_radius=0.035, major_segments=64, location=c + Vector((0, 0.04, 0.42)))
    fita = bpy.context.object
    bpy.ops.object.shade_smooth()
    fita.data.materials.append(branco)
    _prende(J, [copa, aba, botao, fita])
    return J


def gervasio(base=(0, 0, 0), nome='gervasio'):
    """O zelador: macacão azul com zíper, bolsos e cinto, botina marrom, cabelo grisalho dos lados e bigode."""
    F, az, esc, pele = 0.32, '#2f57b8', '#1c2f6e', '#e8a878'

    def peito(im, d, W, H):
        d.polygon([(W * 0.38, 0), (W * 0.62, 0), (W * 0.5, H * 0.16)], fill=(244, 244, 244))
        d.line((W * 0.5, H * 0.16, W * 0.5, H), fill=r6.rgb(esc), width=9)
        for x in (0.13, 0.61):
            d.rectangle((W * x, H * 0.27, W * (x + 0.26), H * 0.47), outline=r6.rgb(esc), width=9)
        d.rectangle((0, H * 0.8, W, H * 0.88), fill=r6.rgb(esc))
        d.rectangle((W * 0.44, H * 0.79, W * 0.56, H * 0.89), fill=(222, 182, 70))
    cinto = [(0.8, az), (0.88, esc), (1, az)]
    J = corpo(nome, base, face(2, 2, [(1, az)], F, 0, 1, peito), face(2, 2, cinto, F), face(1, 2, cinto, F),
              face(2, 1, [(1, az)], F), _membro([(0.72, az), (0.78, esc), (1, pele)], az, pele, F),
              _membro([(0.8, az), (0.94, '#6b4024'), (1, '#3c2414')], az, '#3c2414', F), pele, F)
    c = J['cabeca'].matrix_world.translation
    m = _fibra(estilo.mat_cor(nome + '_cabelo', '#b4b4bb', 0.6, relevo=False), '#b4b4bb', (22, 22, 2), 1.4)
    p = [_bola(c + Vector((0, 0.12, -0.02)), 0.69, (1, 0.96, 0.5), m)]
    for v in p[0].data.vertices:                                      # só a faixa dos lados e da nuca
        if v.co.y < -0.02:
            v.co.y = -0.02
    for s in (-1, 1):
        p.append(_bola(c + Vector((s * 0.13, -0.6, -0.13)), 0.16, (1.15, 0.55, 0.55), m, (0, s * 0.25, 0)))
    _prende(J, p)
    return J


def professora(base=(0, 0, 0), nome='professora'):
    """Blusa clara, casaco roxo aberto, saia escura, sapato preto e cabelo castanho preso em coque."""
    F, rx, saia, pele = 0.32, '#8a4fc8', '#3a3550', '#c98a5a'

    def peito(im, d, W, H):
        d.rectangle((W * 0.29, 0, W * 0.71, H), fill=r6.rgb('#f4f0e8'))
        for y in (0.2, 0.42, 0.64, 0.86):
            d.ellipse((W * 0.485, H * y, W * 0.515, H * (y + 0.03)), fill=(240, 200, 70))
    J = corpo(nome, base, face(2, 2, [(1, rx)], F, 0, 1, peito), face(2, 2, [(1, rx)], F), face(1, 2, [(1, rx)], F),
              face(2, 1, [(1, rx)], F), _membro([(0.78, rx), (1, pele)], rx, pele, F),
              _membro([(0.5, saia), (0.86, pele), (1, '#1d1b20')], saia, '#1d1b20', F), pele, F)
    m = _cabelo_liso(J, '#4a2a18', comprido=False)
    c = J['cabeca'].matrix_world.translation
    _prende(J, [_bola(c + Vector((0, 0.5, 0.72)), 0.34, (1, 1, 0.9), m)])
    return J
