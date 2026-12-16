"""O acabamento que separa a animação profissional da amadora (16/12/2026).

Pedido: "O que uma animação profissional tem de parte visual (texturas, luz, sombra, profundidade...) que uma animação amadora não
tem? adicione essas caracteristicas no nosso projeto". A lista, com o que cada item faz aqui, está em `ACABAMENTO.md`.
"""
import math
import random

import bpy
from mathutils import Vector

import blocos as B

V = Vector
mat_cor = B.estilo.mat_cor


# ---------------------------------------------------------------- luz: principal de lado (com sombra), preenchimento fraco e contraluz

def luzes_de_cinema(N, qps, apaga, onde):
    """Luzes que acompanham o assunto de cada plano. onde[f] = (ponto, força); onde['cam'][f] = (posição, giro)."""
    feitas = {}
    for nome, tam, sombra in (('cine_principal', 1.8, True), ('cine_contraluz', 1.4, False)):
        d = bpy.data.lights.new(nome, 'AREA')
        d.size, d.use_shadow, d.volume_factor = tam, sombra, 0.0
        o = bpy.data.objects.new(nome, d)
        bpy.context.scene.collection.objects.link(o)
        feitas[nome] = o
    cores = {'cine_principal': ((1.0, 0.86, 0.68), (0.5, 0.64, 1.0)), 'cine_contraluz': ((0.62, 0.80, 1.0), (1.0, 0.25, 0.2))}   # dia, noite
    ant = {}
    for f in range(1, N + 2):
        p, forca = onde[f]
        _, rot = onde['cam'][f]
        dr, ci, tr = rot @ V((1, 0, 0)), V((0, 0, 1)), rot @ V((0, 0, 1))        # direita, cima e "para trás" (rumo à câmera)
        tr = V((tr.x, tr.y, 0)).normalized()
        noite = (f - 1) / qps > apaga
        for nome, desl, e in (('cine_principal', -dr * 2.6 + ci * 2.3 + tr * 2.4, 1.7), ('cine_contraluz', dr * 2.2 + ci * 2.6 - tr * 2.6, 2.4)):
            o = feitas[nome]
            o.location = p + desl
            qt = (-desl).to_track_quat('-Z', 'Y')
            o.rotation_euler = qt.to_euler('XYZ', ant[nome]) if nome in ant else qt.to_euler()
            ant[nome] = o.rotation_euler.copy()
            o.data.energy = forca * e * (0.5 if noite else 1.0)
            o.data.color = cores[nome][noite]
            o.keyframe_insert('location', frame=f)
            o.keyframe_insert('rotation_euler', frame=f)
            o.data.keyframe_insert('energy', frame=f)
            o.data.keyframe_insert('color', frame=f)
    return [x for o in feitas.values() for x in (o, o.data)]


# ---------------------------------------------------------------- profundidade: poeira no ar

def poeira(N, qps):
    """Pontinhos de poeira flutuando na luz: dão escala e camada na frente e atrás (desfocam com a lente)."""
    m = mat_cor('poeira', '#fff0d0', 0.9, emissao=0.9)
    r = random.Random(4)
    for k, (caixa, n) in enumerate((((-19.5, -8.8, -5.6, 5.6, 1.0, 10.5), 110), ((-7.5, 7.5, -16, 8, 1.0, 12), 150))):
        vs, fs = [], []
        for _ in range(n):
            c = V((r.uniform(*caixa[:2]), r.uniform(*caixa[2:4]), r.uniform(*caixa[4:])))
            t, b = r.uniform(0.005, 0.013), len(vs)
            vs += [c + V(d) * t for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
            fs += [(b + i, b + j, b + z) for i, j in ((0, 2), (2, 1), (1, 3), (3, 0)) for z in (4, 5)]
        me = bpy.data.meshes.new('poeira')
        me.from_pydata(vs, [], fs)
        me.materials.append(m)
        o = bpy.data.objects.new(f'poeira{k}', me)
        bpy.context.scene.collection.objects.link(o)
        o.visible_shadow = False
        for f in range(1, N + 2, 15):
            t = f / qps
            o.location = (0.25 * math.sin(t * 0.35 + k), 0.25 * math.sin(t * 0.27 + 1), 0.18 * math.sin(t * 0.22) + 0.02 * t)
            o.keyframe_insert('location', frame=f)


# ---------------------------------------------------------------- cenário vivido: objetos que contam onde estamos

def _cartaz(nome, fundo, desenho):
    im = B.Image.new('RGB', (384, 512), B.r6.rgb(fundo))
    d = B.ImageDraw.Draw(im)
    desenho(d)
    d.rectangle((0, 0, 383, 511), outline=(245, 242, 232), width=16)
    return B.estilo.mat_imagem(nome, im, 0.6)


def _corda(pts, raio, mat, fecha=False):
    c = bpy.data.curves.new('corda', 'CURVE')
    c.dimensions, c.bevel_depth, c.bevel_resolution = '3D', raio, 5
    s = c.splines.new('NURBS')
    s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts):
        p.co = (*q, 1)
    s.use_cyclic_u, s.use_endpoint_u, s.order_u = fecha, not fecha, 4
    o = bpy.data.objects.new('corda', c)
    bpy.context.scene.collection.objects.link(o)
    c.materials.append(mat)
    return o


def _cesta(d):
    d.ellipse((92, 150, 292, 350), fill=(240, 120, 30), outline=(30, 20, 20), width=8)
    d.line((192, 150, 192, 350), fill=(30, 20, 20), width=7)
    d.line((92, 250, 292, 250), fill=(30, 20, 20), width=7)


def _foguete(d):
    d.polygon([(192, 80), (250, 200), (250, 340), (134, 340), (134, 200)], fill=(244, 244, 250))
    d.polygon([(134, 260), (84, 370), (134, 340)], fill=(226, 60, 60))
    d.polygon([(250, 260), (300, 370), (250, 340)], fill=(226, 60, 60))
    d.ellipse((162, 180, 222, 240), fill=(80, 170, 240), outline=(40, 50, 80), width=8)
    d.polygon([(150, 345), (234, 345), (192, 450)], fill=(255, 170, 40))
    for x, y in ((60, 90), (320, 140), (330, 420), (50, 460), (300, 60)):
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 240, 180))


def _planta(d):
    d.polygon([(130, 360), (254, 360), (236, 460), (148, 460)], fill=(206, 104, 60))
    d.line((192, 360, 192, 200), fill=(40, 120, 60), width=12)
    for c in ((90, 220, 190, 290), (194, 180, 300, 255), (130, 90, 254, 210)):
        d.ellipse(c, fill=(84, 184, 92), outline=(40, 120, 60), width=7)


def decorar():
    bl = B.estilo.bloco
    # sala: bambolês encostados, cordas no gancho, caixas no canto e um troféu
    for k, (x, r, cor) in enumerate(((-10.6, 1.5, '#ff4f9a'), (-11.1, 1.35, '#25c7b7'), (-11.7, 1.45, '#ffd02e'))):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.07, major_segments=64, location=(x, 5.55 - 0.1 * k, r + 0.05), rotation=(math.radians(83), 0, 0))
        bpy.context.object.data.materials.append(mat_cor(f'cone_bambole{k}', cor, 0.35))
        bpy.ops.object.shade_smooth()
    metal = mat_cor('metal_gancho', '#b9bec8', 0.3, metal=1.0)
    for x, cor in ((-10.4, '#f2efe4'), (-11.6, '#e2453a')):
        m = mat_cor('cone_corda', cor, 0.8)
        bl('gancho', (0.12, 0.3, 0.12), (x, -5.84, 7.3), {'frente': metal}, chanfro=0.02)
        for q in range(3):
            _corda([(x + (0.34 + 0.05 * q) * math.sin(a), -5.76 + 0.05 * q, 6.4 + 0.95 * math.cos(a) - 0.05 * q) for a in (2 * math.pi * i / 12 for i in range(12))], 0.045, m, True)
    papel, fita = mat_cor('caixa_papelao', '#b98a55', 0.8), mat_cor('caixa_fita', '#dcc9a0', 0.5)
    for x, y, z, t, g in ((-9.6, -5.1, 0.75, 1.5, 0.1), (-11.3, -5.2, 0.65, 1.3, -0.15), (-9.7, -5.15, 2.05, 1.1, 0.3)):
        for tam, m in (((t, t, t), papel), ((t * 0.16, t * 1.012, t * 1.012), fita)):
            bl('caixa', tam, (x, y, z), {'frente': m}, chanfro=0.02).rotation_euler = (0, 0, g)
    ouro = mat_cor('metal_trofeu', '#f0b92e', 0.2, metal=1.0)
    for r0, r1, h, z in ((0.34, 0.28, 0.2, 8.25), (0.07, 0.07, 0.4, 8.55), (0.12, 0.36, 0.55, 9.0)):
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=r0, radius2=r1, depth=h, location=(-18.9, 0.0, z))
        bpy.context.object.data.materials.append(ouro)
        bpy.ops.object.shade_smooth()
    # corredor: cartazes sem texto, extintor e lixeira
    for nome, fundo, des, x, y, z, g in (('cartaz1', '#2c6ed5', _cesta, 7.9, -3.2, 5.8, 0.03), ('cartaz2', '#26305f', _foguete, 7.9, 3.2, 5.6, -0.04), ('cartaz3', '#f3dc8a', _planta, -7.92, 4.2, 5.2, 0.03)):
        o = bl(nome, (0.05, 1.5, 2.0), (x, y, z), {'xpos' if x < 0 else 'xneg': _cartaz(nome, fundo, des), 'frente': mat_cor(nome + '_b', '#f5f2e8', 0.8)}, chanfro=0)
        o.rotation_euler = (g, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.32, depth=1.3, location=(7.55, -3.2, 2.9))
    o = bpy.context.object
    mod = o.modifiers.new('r', 'BEVEL')
    mod.width, mod.segments = 0.14, 5
    o.data.materials.append(mat_cor('cone_extintor', '#d81f1f', 0.3))
    bpy.ops.object.shade_smooth()
    _corda([(7.5, -3.2, 3.65), (7.3, -3.05, 3.7), (7.15, -2.8, 3.3), (7.2, -2.75, 2.7)], 0.05, mat_cor('cone_mangueira', '#17171a', 0.5))
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.55, radius2=0.72, depth=1.7, location=(7.0, 3.2, 0.86))
    bpy.context.object.data.materials.append(mat_cor('cone_lixeira', '#3b8f5a', 0.45))
    bpy.ops.object.shade_smooth()


# ---------------------------------------------------------------- imagem: cor e lente

def tratamento(cena):
    """Sombras frias e luzes quentes, um pouco de contraste e a dispersão leve da lente nas bordas."""
    g = cena.compositing_node_group
    n, L = g.nodes, g.links
    saida = next(x for x in n if x.bl_idname == 'NodeGroupOutput')
    ult = saida.inputs[0].links[0].from_socket
    try:
        cv = n.new('CompositorNodeCurveRGB')
    except RuntimeError:
        cv = n.new('ShaderNodeRGBCurve')
    for canal, pts in ((0, ((0.25, 0.232), (0.75, 0.768))), (2, ((0.25, 0.268), (0.75, 0.735))), (3, ((0.2, 0.178), (0.5, 0.505), (0.8, 0.825)))):
        for p in pts:
            cv.mapping.curves[canal].points.new(*p)
    cv.mapping.update()
    L.new(ult, next(i for i in cv.inputs if i.type == 'RGBA' and i.name in ('Image', 'Color')))
    ult = cv.outputs[0]
    try:
        ld = n.new('CompositorNodeLensdist')
        ld.inputs['Dispersion'].default_value = 0.010
        L.new(ult, ld.inputs['Image'])
        ult = ld.outputs[0]
    except (RuntimeError, KeyError) as e:
        print('sem dispersão de lente:', e)
    L.new(ult, saida.inputs[0])


def pele_e_olhos(J):
    """A luz entra um pouco na pele, e os olhos e os dentes brilham mais do que a pele em volta."""
    for o in J['raiz'].children_recursive:
        if o.type == 'MESH' and '_cabeca' in o.name and 'contorno' not in o.name:
            for m in o.data.materials:
                b = m and m.use_nodes and m.node_tree.nodes.get('Principled BSDF')
                if b:
                    b.inputs['Subsurface Weight'].default_value = 0.16
                    b.inputs['Subsurface Radius'].default_value = (0.30, 0.11, 0.06)
    nt = J['cabeca'].data.materials[0].node_tree
    t = next((x for x in nt.nodes if x.type == 'TEX_IMAGE'), None)
    if t:
        r = nt.nodes.new('ShaderNodeMapRange')
        r.inputs['To Min'].default_value, r.inputs['To Max'].default_value = 0.55, 0.16
        nt.links.new(t.outputs['Alpha'], r.inputs['Value'])
        nt.links.new(r.outputs[0], nt.nodes['Principled BSDF'].inputs['Roughness'])


def rebatida(qps, apaga):
    """A luz que bate no chão e volta para o teto e para baixo dos queixos: sem ela o teto fica preto."""
    for nome, pos, tx, ty, e, cor in (('rebate_corredor', (0, -2, 0.25), 13, 44, 1500, (1.0, 0.90, 0.80)), ('rebate_sala', (-14, 0, 0.25), 10, 10, 170, (1.0, 0.86, 0.70))):
        d = bpy.data.lights.new(nome, 'AREA')
        d.shape, d.size, d.size_y, d.color, d.use_shadow, d.volume_factor, d.specular_factor = 'RECTANGLE', tx, ty, cor, False, 0.0, 0.0
        o = bpy.data.objects.new(nome, d)
        bpy.context.scene.collection.objects.link(o)
        o.location, o.rotation_euler = pos, (math.pi, 0, 0)
        for t, v in ((0, e), (apaga - 0.02, e), (apaga + 0.35, e * 0.03)):
            d.energy = v
            d.keyframe_insert('energy', frame=round(t * qps) + 1)


def ligar_tudo(cena, N, qps, apaga, onde):
    import texturas
    decorar()
    texturas.vestir_cenario()
    poeira(N, qps)
    rebatida(qps, apaga)
    e = cena.eevee
    for k, v in (('fast_gi_distance', 4.0), ('shadow_ray_count', 2), ('shadow_step_count', 8), ('shadow_pool_size', '1024')):
        if hasattr(e, k):
            setattr(e, k, v)
    return luzes_de_cinema(N, qps, apaga, onde)
