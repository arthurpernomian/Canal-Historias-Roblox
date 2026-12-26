"""S20: o olho gigante dentro da porta B, só na abertura [usuário, 26/12/2026: "Eu quero que a câmera comece dentro da porta B (que é a do meio) e
vá saindo. Quando sair a ponto de ver a porta, a porta vai fechar de repente e a câmera vai virar bruscamente para os meninos assustados. Dentro da
porta eu quero um olho gigante assustador se mexendo"; "um gigante tão grande que só dá para ver o olho dele. Ele tem que estar mexendo"; "Realista";
"As veias não estão certas [...] não quero carne viva ao redor. Tem que parecer um olho de um humano"].

Um olho humano de verdade, de um gigante: globo branco úmido com poucas veias finas que saem dos cantos; íris verde com dourado perto da pupila, em
raios, afundada atrás de uma córnea de vidro; pupila que abre e fecha. Em volta, pele humana (não carne): pálpebras com a borda arredondada, a dobra
da pálpebra de cima, cílios em cima e embaixo, poros e rugas finas.
"""
import math
import random

import bpy
from mathutils import Vector as V


def _mat(nome):
    m = bpy.data.materials.get(nome) or bpy.data.materials.new(nome)
    m.use_nodes = True
    m['vestido'] = True                                      # o texturas.vestir_cenario() do motor não troca
    return m, m.node_tree


def _rgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1,)


def _ramp(n, pares):
    cr = n.new('ShaderNodeValToRGB')
    els = cr.color_ramp.elements
    cor = lambda c: c if isinstance(c, tuple) else _rgb(c)
    els[0].position, els[0].color = pares[0][0], cor(pares[0][1])
    els[1].position, els[1].color = pares[1][0], cor(pares[1][1])
    for pos, c in pares[2:]:
        els.new(pos).color = cor(c)
    return cr


def _math(n, L, op, a, b=None, clamp=False):
    m = n.new('ShaderNodeMath')
    m.operation, m.use_clamp = op, clamp
    for i, x in enumerate((a, b)):
        if x is None:
            continue
        if isinstance(x, (int, float)):
            m.inputs[i].default_value = x
        else:
            L.new(x, m.inputs[i])
    return m.outputs[0]


def _veias(n, L, coord, escala, grossura, torce=0.5):
    """Veias finas e ramificadas: a borda das células de Voronoi, bem deformada por ruído. Saída 0..1 (1 = veia)."""
    rui = n.new('ShaderNodeTexNoise')
    rui.inputs['Scale'].default_value, rui.inputs['Detail'].default_value = escala * 0.5, 6.0
    mx = n.new('ShaderNodeMix')
    mx.data_type = 'VECTOR'
    mx.inputs['Factor'].default_value = torce
    L.new(coord, mx.inputs[4])
    L.new(rui.outputs['Color'], mx.inputs[5])
    vo = n.new('ShaderNodeTexVoronoi')
    vo.feature = 'DISTANCE_TO_EDGE'
    vo.inputs['Scale'].default_value = escala
    L.new(mx.outputs[1], vo.inputs['Vector'])
    cr = _ramp(n, [(0.0, (1, 1, 1, 1)), (grossura, (0, 0, 0, 1))])
    L.new(vo.outputs['Distance'], cr.inputs['Fac'])
    return cr.outputs['Color']


def mat_esclera():
    """Branco úmido, um pouco mais rosado nos cantos; as veias só aparecem nos cantos e morrem antes da íris."""
    m, nt = _mat('olho_esclera2')
    n, L = nt.nodes, nt.links
    b = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord')
    sep = n.new('ShaderNodeSeparateXYZ')
    L.new(tc.outputs['Object'], sep.inputs[0])
    # o quanto o ponto está longe da íris (a frente é -Y): 0 na íris, 1 nos lados
    lado = n.new('ShaderNodeMapRange')
    lado.inputs['From Min'].default_value, lado.inputs['From Max'].default_value = -0.92, -0.35
    L.new(sep.outputs['Y'], lado.inputs['Value'])
    base = _ramp(n, [(0.0, '#ece4dc'), (0.5, '#e6d2c6'), (1.0, '#d8a090')])
    L.new(lado.outputs['Result'], base.inputs['Fac'])
    v1 = _veias(n, L, tc.outputs['Object'], 2.2, 0.03, 0.7)
    v2 = _veias(n, L, tc.outputs['Object'], 6.0, 0.022, 0.6)
    mask = _math(n, L, 'POWER', lado.outputs['Result'], 1.1)
    veia = _math(n, L, 'MULTIPLY', _math(n, L, 'ADD', v1, _math(n, L, 'MULTIPLY', v2, 0.6), clamp=True), mask)
    mx = n.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    mx.inputs[7].default_value = _rgb('#b3242c')
    L.new(base.outputs['Color'], mx.inputs[6])
    L.new(_math(n, L, 'MULTIPLY', veia, 1.0), mx.inputs['Factor'])
    L.new(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.05
    b.inputs['Subsurface Weight'].default_value = 0.06
    b.inputs['Subsurface Radius'].default_value = (0.5, 0.3, 0.25)
    return m


def mat_iris():
    """Verde com dourado perto da pupila, em raios finos que saem do centro; o anel escuro na borda."""
    m, nt = _mat('olho_iris2')
    n, L = nt.nodes, nt.links
    b = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord')
    sep = n.new('ShaderNodeSeparateXYZ')
    L.new(tc.outputs['Object'], sep.inputs[0])
    cxz = n.new('ShaderNodeCombineXYZ')
    L.new(sep.outputs['X'], cxz.inputs['X'])
    L.new(sep.outputs['Z'], cxz.inputs['Y'])
    rr = n.new('ShaderNodeVectorMath')
    rr.operation = 'LENGTH'
    L.new(cxz.outputs['Vector'], rr.inputs[0])
    raio = _math(n, L, 'DIVIDE', rr.outputs['Value'], RI_ATUAL[0])           # 0 no centro, 1 na borda
    ang = _math(n, L, 'ARCTAN2', sep.outputs['X'], sep.outputs['Z'])
    pol = n.new('ShaderNodeCombineXYZ')
    L.new(_math(n, L, 'MULTIPLY', ang, 16.0), pol.inputs['X'])
    L.new(_math(n, L, 'MULTIPLY', raio, 2.5), pol.inputs['Y'])
    rui = n.new('ShaderNodeTexNoise')
    rui.inputs['Scale'].default_value, rui.inputs['Detail'].default_value, rui.inputs['Roughness'].default_value = 2.4, 10.0, 0.7
    L.new(pol.outputs['Vector'], rui.inputs['Vector'])
    luz = _ramp(n, [(0.36, (0.3, 0.3, 0.3, 1)), (0.64, (1.4, 1.4, 1.4, 1))])
    L.new(rui.outputs['Fac'], luz.inputs['Fac'])
    cor = _ramp(n, [(0.0, '#020202'), (0.22, '#020202'), (0.26, '#a8841c'), (0.40, '#6e8a22'), (0.58, '#2f8f3c'), (0.86, '#1a5a2c'), (0.95, '#060a06'), (1.0, '#060a06')])
    L.new(raio, cor.inputs['Fac'])
    mx = n.new('ShaderNodeMix')
    mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
    mx.inputs['Factor'].default_value = 1.0
    L.new(cor.outputs['Color'], mx.inputs[6])
    L.new(luz.outputs['Color'], mx.inputs[7])
    L.new(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.45
    bp = n.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = 0.5
    L.new(rui.outputs['Fac'], bp.inputs['Height'])
    L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


RI_ATUAL = [1.0]


def mat_pele(nome='olho_pele2', borda=False):
    """Pele humana clara e quente, com subsuperfície, manchinhas, poros e um rubor perto do olho (borda=True: a borda úmida e rosada da pálpebra)."""
    m, nt = _mat(nome)
    n, L = nt.nodes, nt.links
    b = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord')
    rui = n.new('ShaderNodeTexNoise')
    rui.inputs['Scale'].default_value, rui.inputs['Detail'].default_value = 0.8, 8.0
    L.new(tc.outputs['Object'], rui.inputs['Vector'])
    cor = _ramp(n, [(0.30, '#c48c76' if not borda else '#c06c66'), (0.55, '#d4a08a' if not borda else '#cf8078'), (0.80, '#cc947e' if not borda else '#d88a80')])
    L.new(rui.outputs['Fac'], cor.inputs['Fac'])
    L.new(cor.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.18 if borda else 0.48
    b.inputs['Subsurface Weight'].default_value = 0.35
    b.inputs['Subsurface Radius'].default_value = (1.0, 0.35, 0.2)
    poro = n.new('ShaderNodeTexVoronoi')
    poro.inputs['Scale'].default_value = 140.0
    L.new(tc.outputs['Object'], poro.inputs['Vector'])
    fino = n.new('ShaderNodeTexNoise')
    fino.inputs['Scale'].default_value, fino.inputs['Detail'].default_value = 30.0, 6.0
    L.new(tc.outputs['Object'], fino.inputs['Vector'])
    alt = _math(n, L, 'ADD', _math(n, L, 'MULTIPLY', poro.outputs['Distance'], 0.5), fino.outputs['Fac'])
    bp = n.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value, bp.inputs['Distance'].default_value = 0.25, 0.05
    L.new(alt, bp.inputs['Height'])
    L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def _esfera(nome, raio, m, pai, loc=(0, 0, 0), seg=96):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=raio, segments=seg, ring_count=seg // 2, location=(0, 0, 0))
    o = bpy.context.object
    o.name = nome
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    o.parent, o.location = pai, loc
    return o


def _disco(nome, raio, m, pai, y):
    bpy.ops.mesh.primitive_circle_add(vertices=96, radius=raio, fill_type='NGON', location=(0, 0, 0), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object
    o.name = nome
    o.data.materials.append(m)
    bpy.ops.object.transform_apply(rotation=True)
    o.parent, o.location = pai, (0, y, 0)
    return o


def _amendoa(t, a, b, sobe=0.06):
    """Contorno de olho humano (amêndoa): t de 0 a 2π; o canto de fora um pouco mais alto, a pálpebra de cima mais curva."""
    x = a * math.cos(t)
    s = math.sin(t)
    z = (b * s * (1.0 if s > 0 else 0.72)) * (1 - 0.18 * math.cos(t) ** 4) + sobe * a * math.cos(t)
    return x, z


def olho(nome, centro, raio):
    """O olho em centro, olhando para -Y (a sala). Devolve {'globo': vazio que gira, 'pupila': o que escala, 'tudo': os objetos}."""
    tudo = []
    C = V(centro)
    raiz = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(raiz)
    raiz.location = C
    globo = bpy.data.objects.new(nome + '_globo', None)
    bpy.context.scene.collection.objects.link(globo)
    globo.parent, globo.rotation_mode = raiz, 'XYZ'
    tudo.append(_esfera(nome + '_esclera', raio, mat_esclera(), globo))
    ri = raio * 0.40
    RI_ATUAL[0] = ri
    yi = -math.sqrt(raio ** 2 - ri ** 2)

    def calota(nome_c, r_esf, r_borda, m, pai):
        """Um pedaço da frente de uma esfera (a íris e a pupila ficam na própria curva do globo, não atrás dela)."""
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r_esf, segments=128, ring_count=96, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0))
        o = bpy.context.object
        o.name = nome_c
        bpy.ops.object.transform_apply(rotation=True)
        limite = -math.sqrt(max(0.0, r_esf ** 2 - r_borda ** 2))
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > limite], context='VERTS')
        bm.to_mesh(o.data)
        bm.free()
        o.data.materials.append(m)
        bpy.ops.object.shade_smooth()
        o.parent = pai
        return o
    tudo.append(calota(nome + '_iris', raio * 1.003, ri, mat_iris(), globo))
    pupila = bpy.data.objects.new(nome + '_pupila_eixo', None)
    bpy.context.scene.collection.objects.link(pupila)
    pupila.parent = globo
    pm, pnt = _mat('olho_pupila2')
    pnt.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.003, 0.003, 0.003, 1)
    tudo.append(calota(nome + '_pupila', raio * 1.006, ri * 0.30, pm, pupila))
    # sem córnea de vidro (no Eevee ela vira uma bola cinza que esconde a íris): o brilho molhado vem do verniz (coat) da íris e do globo
    for o in tudo:
        for m in o.data.materials:
            bsdf = m.node_tree.nodes['Principled BSDF']
            bsdf.inputs['Coat Weight'].default_value, bsdf.inputs['Coat Roughness'].default_value = 1.0, 0.02
    # a pele do rosto: um plano à frente do centro do olho, com o buraco em amêndoa (as pálpebras); o globo aparece pelo buraco
    yp = -raio * 0.85
    A, Bz = raio * 0.52, raio * 0.31                          # meia largura e meia altura da abertura
    n = 120
    me = bpy.data.meshes.new(nome + '_pele')
    vs, fs = [], []
    aneis = [(1.0, 0.0), (1.04, -0.02), (1.10, -0.03), (1.2, -0.03), (1.35, -0.02), (1.6, 0.0), (2.0, 0.0), (2.6, 0.0), (3.4, 0.0), (5.0, 0.0), (8.0, 0.0)]   # (escala do contorno, quanto vem para a frente)
    for k, (e, fr) in enumerate(aneis):
        for i in range(n):
            x, z = _amendoa(2 * math.pi * i / n, A * e, Bz * (e if e < 2 else 1 + (e - 1) * 0.9))
            if e > 3.0:                                            # longe do olho o contorno vira quadrado: cobre o vão da porta inteiro
                x, z = x * 1.0, z * 1.0
            frente = -math.sqrt(max(0.0, (raio * 1.04) ** 2 - x * x - z * z)) if x * x + z * z < (raio * 1.04) ** 2 else 0.0
            vs.append((x, min(yp + fr * raio, frente - raio * 0.015), z))     # a pele envolve o globo (pálpebra), nunca fica atrás dele
    for k in range(len(aneis) - 1):
        for i in range(n):
            a0, a1 = k * n + i, k * n + (i + 1) % n
            fs.append((a0, a1, a1 + n, a0 + n))
    me.from_pydata(vs, [], fs)
    pele = bpy.data.objects.new(nome + '_pele', me)
    bpy.context.scene.collection.objects.link(pele)
    pele.parent = raiz
    pele.data.materials.append(mat_pele())
    for p in pele.data.polygons:
        p.use_smooth = True
    sub = pele.modifiers.new('liso', 'SUBSURF')
    sub.levels = sub.render_levels = 2
    tx = bpy.data.textures.new(nome + '_rugas', 'CLOUDS')
    tx.noise_scale = 0.35
    d = pele.modifiers.new('rugas', 'DISPLACE')
    d.texture, d.strength = tx, raio * 0.035
    so = pele.modifiers.new('grossura', 'SOLIDIFY')
    so.thickness, so.offset = raio * 0.06, 1.0
    tudo.append(pele)
    # a borda das pálpebras: um tubo arredondado e úmido, rosado, colado no contorno, encostando no globo
    curva = bpy.data.curves.new(nome + '_borda', 'CURVE')
    curva.dimensions, curva.bevel_depth, curva.bevel_resolution = '3D', raio * 0.022, 6
    sp = curva.splines.new('POLY')
    sp.points.add(n)
    for i in range(n + 1):
        x, z = _amendoa(2 * math.pi * i / n, A * 1.02, Bz * 1.02)
        yb = -math.sqrt(max(0.0, raio ** 2 - x * x - z * z)) - raio * 0.01
        sp.points[i].co = (x, yb, z, 1)
    bo = bpy.data.objects.new(nome + '_borda', curva)
    bpy.context.scene.collection.objects.link(bo)
    bo.parent = raiz
    bo.data.materials.append(mat_pele('olho_borda2', borda=True))
    tudo.append(bo)
    # os cílios: fios finos e curvos, mais compridos em cima, saindo da borda para fora
    cm2, cnt2 = _mat('olho_cilio')
    cnt2.nodes['Principled BSDF'].inputs['Base Color'].default_value = _rgb('#1a120c')
    cnt2.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.4
    cil = bpy.data.curves.new(nome + '_cilios', 'CURVE')
    cil.dimensions, cil.bevel_depth, cil.bevel_resolution = '3D', raio * 0.0032, 2
    r = random.Random(11)
    for cima, qtd, comp in ((True, 130, 0.17), (False, 50, 0.06)):
        for j in range(qtd):
            t = (0.08 + 0.84 * (j + r.uniform(-0.3, 0.3)) / qtd) * math.pi
            t = t if cima else -t
            x, z = _amendoa(t, A * 1.03, Bz * 1.03)
            y0 = -math.sqrt(max(0.0, raio ** 2 - x * x - z * z)) - raio * 0.04
            s = 1 if cima else -1
            L_ = raio * comp * (0.6 + 0.4 * math.sin(abs(t))) * r.uniform(0.8, 1.15)
            dx = r.uniform(-0.15, 0.15) * L_
            pts = [(x, y0, z), (x * 1.02 + dx * 0.5, y0 - L_ * 0.55, z + s * L_ * 0.30), (x * 1.04 + dx, y0 - L_ * r.uniform(0.65, 0.85), z + s * L_ * r.uniform(0.7, 0.95))]
            spl = cil.splines.new('POLY')
            spl.points.add(len(pts) - 1)
            for q, (px, py, pz) in enumerate(pts):
                spl.points[q].co = (px, py, pz, 1)
                spl.points[q].radius = 1.0 - 0.8 * q / (len(pts) - 1)
    co = bpy.data.objects.new(nome + '_cilios', cil)
    bpy.context.scene.collection.objects.link(co)
    co.parent = raiz
    co.data.materials.append(cm2)
    tudo.append(co)
    return dict(raiz=raiz, globo=globo, pupila=pupila, tudo=tudo, raio=raio)


def paredes(nome, y0, y1, larg, alt, objs, m=None):
    """Fecha o vão atrás da porta (lados, teto, chão): nada de vazio. m = material (pele, se não vier)."""
    m = m or mat_pele()
    for loc, tam in (((-larg / 2, (y0 + y1) / 2, alt / 2), (0.2, y1 - y0, alt)), ((larg / 2, (y0 + y1) / 2, alt / 2), (0.2, y1 - y0, alt)),
                     ((0, (y0 + y1) / 2, alt), (larg, y1 - y0, 0.2)), ((0, (y0 + y1) / 2, 0.02), (larg, y1 - y0, 0.04))):
        bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
        o = bpy.context.object
        o.name, o.scale = nome, tam
        o.data.materials.append(m)
        objs.append(o)


def anima(O, f0, f1, qps, olha_camera=None, semente=3):
    """O olho se mexe: olhadas rápidas para os lados (sacadas), tremor fino, a pupila respira; ao encarar a câmera (olha_camera = t) a pupila abre."""
    r = random.Random(semente)
    g, p = O['globo'], O['pupila']
    t, alvo = (f0 - 1) / qps, (0.15, -0.35)
    marcas = []
    while t < (f1 - 1) / qps:
        marcas.append((t, alvo))
        t += r.uniform(0.16, 0.34)
        alvo = (r.uniform(-0.22, 0.22), r.uniform(-0.38, 0.38))
    if olha_camera is not None:
        marcas = [m for m in marcas if m[0] < olha_camera] + [(olha_camera, (0.0, 0.0))]
    for f in range(f0, f1 + 1):
        t = (f - 1) / qps
        ant = [m for m in marcas if m[0] <= t] or marcas[:1]
        t0, a = ant[-1]
        prev = ant[-2][1] if len(ant) > 1 else a
        pr = min(1.0, (t - t0) / 0.05)                             # a sacada é rapidíssima; depois o olho fica parado, tremendo
        g.rotation_euler = (prev[0] + (a[0] - prev[0]) * pr + 0.008 * math.sin(t * 71), 0, prev[1] + (a[1] - prev[1]) * pr + 0.008 * math.sin(t * 53))
        g.keyframe_insert('rotation_euler', frame=f)
        d = 0.9 + 0.15 * math.sin(t * 5.3) + (0.7 if olha_camera is not None and t >= olha_camera else 0)
        p.scale = (d, 1.0, d)
        p.keyframe_insert('scale', frame=f)


def so_entre(objs, f0, f1):
    """Mostra os objetos só entre os quadros f0 e f1."""
    for o in objs:
        for f, h in ((1, f0 > 1), (f0, False), (f1 + 1, True)):
            o.hide_render = h
            o.keyframe_insert('hide_render', frame=f)


def gigante_modelo(uid, cabeca, alt_cabeca=4.6, frac_cabeca=0.13):
    """Outro gigante na porta B, para comparar [usuário, 26/12/2026: "Mande outros modelos de gigante velho"]: importa um modelo grátis já baixado
    (cache do Sketchfab), põe de frente para a sala e escala para a cabeça (o pedaço de cima, frac_cabeca da altura) ter alt_cabeca e ficar em cabeca."""
    import os
    arq = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-cache', 'sketchfab', uid, 'scene.gltf')
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=arq)
    novos = [o for o in bpy.data.objects if o not in antes]
    raiz = bpy.data.objects.new('gigante_' + uid[:6], None)
    bpy.context.scene.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            o.parent = raiz
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ V(c) for o in novos if o.type == 'MESH' for c in o.bound_box]
    zmin, zmax = min(p.z for p in pts), max(p.z for p in pts)
    cx, cy = sum(p.x for p in pts) / len(pts), sum(p.y for p in pts) / len(pts)
    h = zmax - zmin
    s = alt_cabeca / (frac_cabeca * h)
    raiz.scale = (s, s, s)
    zc = zmax - frac_cabeca * h * 0.5
    raiz.location = V(cabeca) - V((cx * s, cy * s, zc * s))
    bpy.context.view_layer.update()
    return raiz, [o for o in novos if o.type == 'MESH']


def treme_tudo(raiz, f0, f1, qps, semente=4):
    """Espasmos no modelo inteiro (trancos curtos de lado e de inclinação), para os que não têm esqueleto do rosto."""
    r = random.Random(semente)
    base = raiz.rotation_euler.copy()
    t, marcas = (f0 - 1) / qps, []
    while t < (f1 - 1) / qps:
        marcas.append(t)
        t += r.uniform(0.3, 0.8)
    for f in range(f0, f1 + 1):
        t = (f - 1) / qps
        k = max([m for m in marcas if m <= t] or [-9])
        u = max(0.0, 1 - (t - k) / 0.12)
        rr = random.Random(int(k * 1000))
        raiz.rotation_euler = (base.x + 0.05 * u * rr.uniform(-1, 1), base.y + 0.22 + 0.12 * u * rr.choice((-1, 1)), base.z + 0.06 * u * rr.uniform(-1, 1))
        raiz.keyframe_insert('rotation_euler', frame=f)


def _globo(nome, centro, raio, pai):
    """Um olho de verdade para pôr na órbita de um modelo: globo úmido com veias, íris verde e dourada e pupila, tudo na curva do globo."""
    import bmesh
    globo = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(globo)
    globo.parent, globo.rotation_mode = pai, 'XYZ'
    globo.matrix_world = __import__('mathutils').Matrix.Translation(V(centro))
    objs = [_esfera(nome + '_esclera', raio, mat_esclera(), globo)]
    ri = raio * 0.42
    RI_ATUAL[0] = ri

    def calota(n_, r_esf, r_borda, m):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r_esf, segments=96, ring_count=64, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0))
        o = bpy.context.object
        o.name = n_
        bpy.ops.object.transform_apply(rotation=True)
        lim = -math.sqrt(max(0.0, r_esf ** 2 - r_borda ** 2))
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > lim], context='VERTS')
        bm.to_mesh(o.data)
        bm.free()
        o.data.materials.append(m)
        bpy.ops.object.shade_smooth()
        o.parent = globo
        return o
    objs.append(calota(nome + '_iris', raio * 1.004, ri, mat_iris()))
    pm, pnt = _mat('olho_pupila2')
    pnt.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.003, 0.003, 0.003, 1)
    objs.append(calota(nome + '_pupila', raio * 1.008, ri * 0.26, pm))
    for o in objs:
        for m in o.data.materials:
            b = m.node_tree.nodes['Principled BSDF']
            b.inputs['Coat Weight'].default_value, b.inputs['Coat Roughness'].default_value = 1.0, 0.02
    return globo, objs


def velho(uid, cabeca, alt_rosto=5.6):
    """O gigante velho na porta B [usuário, 26/12/2026: "Free old man head"; "Principalmente o olho dele vidrado e mexendo. Não rápido. Só um espasmos e
    movimento leves"]: a cabeça "Free Old Man Head" (dayinji, CC BY) no estilo vale da estranheza do S15: pele pálida de cera, sorriso fechado largo
    demais (forma feita aqui nos cantos da boca), olhos de verdade (as órbitas do modelo vêm vazias), cabeça inclinada."""
    import os
    arq = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-cache', 'sketchfab', uid, 'scene.gltf')
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=arq)
    novos = [o for o in bpy.data.objects if o not in antes]
    malhas = [o for o in novos if o.type == 'MESH']
    rosto = max(malhas, key=lambda o: len(o.data.vertices))
    iris = [o for o in malhas if o is not rosto]
    raiz = bpy.data.objects.new('velho_raiz', None)
    bpy.context.scene.collection.objects.link(raiz)
    gira = bpy.data.objects.new('velho_gira', None)                        # o pivô no pescoço: inclina e dá os trancos
    bpy.context.scene.collection.objects.link(gira)
    gira.parent = raiz
    gira.rotation_mode = 'XYZ'
    for o in novos:
        if o.parent is None:
            o.parent = gira
    bpy.context.view_layer.update()
    pts = [rosto.matrix_world @ v.co for v in rosto.data.vertices]
    zmin, zmax = min(p.z for p in pts), max(p.z for p in pts)
    h = zmax - zmin
    olhos = [sum((o.matrix_world @ V(c) for c in o.bound_box), V()) / 8 for o in iris]
    for o in iris:
        o.hide_render = True                                              # as íris pretas do modelo saem: entram olhos de verdade (só no render: escondida na vista, a posição não atualiza)
    # o sorriso de vale da estranheza: os cantos da boca vão para cima, para fora e para trás, e as bochechas sobem um pouco
    ez = sum(p.z for p in olhos) / len(olhos)
    ymin = min(p.y for p in pts)
    bz = ez - 0.235 * h
    cantos = [V((s * 0.37 * h / 3.85, ymin + 0.45 * h / 3.85, bz)) for s in (-1, 1)]       # os cantos da boca (medidos na foto de frente)
    inv = rosto.matrix_world.inverted()
    if not rosto.data.shape_keys:
        rosto.shape_key_add(name='base')
    sk = rosto.shape_key_add(name='sorriso_vale')
    sg = 0.13 * h / 3.85
    for i, v in enumerate(rosto.data.vertices):
        p = pts[i]
        d = V()
        for s, c in zip((-1, 1), cantos):
            w = math.exp(-((p - c).length / sg) ** 2)
            sobe = 0.19 if s > 0 else 0.15                                     # macabro [usuário: "com sorriso mais macabro"]: alto, largo e torto
            d += V((s * 0.10, 0.05, sobe)) * (h / 3.85) * w
            w2 = math.exp(-((p - (c + V((-s * 0.12, -0.02, -0.01)) * (h / 3.85))).length / sg) ** 2)   # o lábio esticado até perto do meio
            d += V((s * 0.03, 0.01, sobe * 0.45)) * (h / 3.85) * w2
            wb = math.exp(-((p - (c + V((s * 0.05, 0.02, 0.22)) * (h / 3.85))).length / (sg * 1.6)) ** 2)   # a bochecha
            d += V((0, -0.03, 0.07)) * (h / 3.85) * wb
        sk.data[i].co = inv @ (p + d) if d.length > 1e-6 else v.co
    sk.value = 1.0
    # o sorriso de boca fechada, o macabro [usuário, 26/12/2026: "Fecha a boca dele mano!!!!! Use o sorriso que vc tenha feito antes com a boca fechada"]
    sk.value = 1.0
    # e, de repente, ele abre a boca escura, sem dentes [usuário, 26/12/2026: "Sabe aquele sorriso sem dente. Quero que ele mude de expressão
    # rapidamente para ela e que os espasmos dele sejam mais fortes"]: a boca aberta é feita aqui e trocada no tempo por velho_anima()
    boca_objs = _boca_aberta(rosto, gira, ez, bz, h, 1.0)
    boca_objs += _fio_gancho(rosto, gira, pts, h)
    # pele de cera: menos saturada e um pouco mais clara
    for m in rosto.data.materials:
        nt = m.node_tree
        bs = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if bs and bs.inputs['Base Color'].links:
            lk = bs.inputs['Base Color'].links[0]
            hs = nt.nodes.new('ShaderNodeHueSaturation')
            hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = 0.55, 1.12
            nt.links.new(lk.from_socket, hs.inputs['Color'])
            nt.links.new(hs.outputs['Color'], bs.inputs['Base Color'])
            bs.inputs['Subsurface Weight'].default_value = 0.3
    # tamanho e lugar: o rosto (do queixo ao alto da cabeça, uns 72% da peça) com alt_rosto, centrado em cabeca
    s = alt_rosto / (0.72 * h)
    raiz.scale = (s, s, s)
    cx, cy = sum(p.x for p in pts) / len(pts), sum(p.y for p in pts) / len(pts)
    zc = zmax - 0.36 * h
    gira.location = (-cx, -cy, -zc)
    raiz.location = V(cabeca)
    bpy.context.view_layer.update()
    globos, objs = [], []
    for k, c in enumerate(olhos):
        cw = raiz.matrix_world @ (gira.matrix_local @ (V(c)))  # já em mundo? c foi medido antes de mover: refaz pela matriz
        globos.append(None)
    # os olhos: medidos de novo depois de escalar e mover (o centro das íris pretas, um pouco para trás)
    bpy.context.view_layer.update()
    for k, o in enumerate(iris):
        c = sum((o.matrix_world @ V(cc) for cc in o.bound_box), V()) / 8
        r_olho = 0.056 * h * s
        g, ob = _globo(f'velho_olho{k}', c + V((0, r_olho * 0.55, 0)), r_olho, gira)
        globos[k] = g
        objs += ob
    kb = rosto.data.shape_keys.key_blocks
    return dict(raiz=raiz, gira=gira, globos=globos, tudo=[rosto] + objs, boca=boca_objs, sk_fechado=kb['sorriso_vale'], sk_aberto=kb['boca_aberta'])


def _fio_gancho(rosto, gira, pts, h):
    """Um único fio de cabelo grosso no alto da careca, enrolado em gancho (espiral), no estilo da referência do usuário (26/12/2026: "Coloque também
    apenas um único fio de cabelo grosso que parece um gancho. Um fio enrolado nesse estilo"). Cinza-escuro, com brilho, afinando na ponta."""
    k = h / 3.85
    zmax = max(p.z for p in pts)
    alto = [p for p in pts if p.z > zmax - 0.12 * k and abs(p.x) < 0.15 * k]
    topo = min(alto, key=lambda p: p.y)                                      # o alto da cabeça mais para a frente (de frente, nasce na careca)
    base = V((topo.x, topo.y + 0.03 * k, topo.z - 0.03 * k))
    cu = bpy.data.curves.new('velho_fio', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', 0.075 * k, 8
    cu.use_fill_caps = True
    sp = cu.splines.new('NURBS')
    pontos = [base, base + V((0.01, 0, 0.18)) * k, base + V((0.05, 0, 0.40)) * k]
    R0 = 0.27 * k
    c = base + V((-0.22, 0, 0.55)) * k                                       # o centro do caracol, um pouco para a esquerda e acima
    a0 = math.atan2((pontos[-1] - c).z, (pontos[-1] - c).x)
    n = 22
    for j in range(1, n + 1):
        u = j / n
        a = a0 + u * 2.35 * math.pi                                            # enrola no sentido anti-horário, quase uma volta e meia
        R = R0 * (1 - 0.68 * u)
        pontos.append(c + V((math.cos(a) * R, -0.03 * k * u, math.sin(a) * R)))
    sp.points.add(len(pontos) - 1)
    for j, q in enumerate(pontos):
        sp.points[j].co = (q.x, q.y, q.z, 1)
        u = j / (len(pontos) - 1)
        sp.points[j].radius = (1.25 - 0.95 * u) if u > 0.08 else 1.25          # grosso na raiz, afinando até a ponta
    sp.use_endpoint_u, sp.order_u = True, 4
    o = bpy.data.objects.new('velho_fio', cu)
    bpy.context.scene.collection.objects.link(o)
    m, nt = _mat('velho_fio_cabelo')
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = _rgb('#2b2622'), 0.32
    b.inputs['Coat Weight'].default_value, b.inputs['Coat Roughness'].default_value = 0.5, 0.15
    cu.materials.append(m)
    o.parent = gira
    return [o]


def _boca_aberta(rosto, gira, ez, bz, h, s):
    """O sorriso bem aberto [usuário, 26/12/2026: "Quero um sorriso bem aberto"]: os lábios se afastam (forma na malha) e por dentro entra uma boca
    escura com gengiva e duas fileiras de dentes de velho (amarelados, alguns faltando), presa à cabeça. Medido na cabeça já no lugar."""
    import os
    from mathutils.bvhtree import BVHTree
    k = h / 3.85
    W = 0.47 * k                                                             # meia largura da boca aberta (passa um pouco dos cantos do sorriso)

    def linha(u):                                                           # u de -1 a 1: o centro do sorriso e a meia abertura
        zc = bz + (0.03 + 0.17 * u * u + (0.025 * u if u > 0 else 0.0)) * k
        a = 0.15 * k * max(0.0, 1 - u * u) ** 0.6
        return zc + a * 0.30, zc - a * 0.70                                   # lábio de cima, lábio de baixo (o queixo desce mais)
    # 1) os lábios se afastam: os pontos perto da linha da boca vão para cima (acima dela) ou para baixo, com queda suave
    inv = rosto.matrix_world.inverted()
    sk = rosto.shape_key_add(name='boca_aberta', from_mix=True)
    mw = rosto.matrix_world
    for i, kb in enumerate(sk.data):
        p = mw @ kb.co
        u = p.x / W
        if abs(u) > 1.25 or p.y > (min(v.co.y for v in rosto.data.vertices[:1]) if False else 1e9):
            continue
        uu = max(-1.0, min(1.0, u))
        zs, zi = linha(uu)
        zc = (zs + zi) / 2
        dz = p.z - zc
        larg = 0.16 * k
        w = math.exp(-(dz / larg) ** 2) * max(0.0, 1 - max(0.0, abs(u) - 1.0) / 0.25)
        meio = (zs - zi) / 2
        mov = (meio * 1.15) * (1 if dz >= 0 else -1) * w
        kb.co = inv @ (p + V((0, 0.02 * k * w, mov)))
    sk.value = 1.0
    rosto.data.shape_keys.key_blocks['sorriso_vale'].value = 0.0          # esta forma já leva o sorriso dentro (from_mix)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ev = rosto.evaluated_get(dg)
    me = ev.to_mesh()
    bvh = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(pl.vertices) for pl in me.polygons])
    ev.to_mesh_clear()

    def na_pele(x, z, atras=0.0):
        hit = bvh.ray_cast(V((x, -1e4, z)), V((0, 1, 0)))
        y = hit[0].y if hit[0] is not None else (mw.translation.y)
        return V((x, y + atras, z))
    # 2) a boca por dentro: uma faixa escura entre os lábios, um pouco atrás da pele
    n = 40
    vs, fs = [], []
    for j in range(n + 1):
        u = -1 + 2 * j / n
        zs, zi = linha(u)
        x = u * W
        vs += [na_pele(x, zs, -0.016 * k), na_pele(x, zi, -0.016 * k)]          # por cima da pele esticada entre os lábios
    for j in range(n):
        fs.append((2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1))
    m_boca = bpy.data.meshes.new('velho_boca')
    m_boca.from_pydata(vs, [], fs)
    boca = bpy.data.objects.new('velho_boca', m_boca)
    bpy.context.scene.collection.objects.link(boca)
    mb, nb = _mat('velho_boca_dentro')
    bb = nb.nodes['Principled BSDF']
    bb.inputs['Base Color'].default_value, bb.inputs['Roughness'].default_value = _rgb('#0e0304'), 0.5
    m_boca.materials.append(mb)
    objs = [boca]
    # 3) gengiva e dentes: fileira de cima colada no lábio de cima, de baixo no de baixo; amarelados, de tamanhos diferentes, alguns faltando
    mg, ng = _mat('velho_gengiva')
    ng.nodes['Principled BSDF'].inputs['Base Color'].default_value = _rgb('#9a3a40')
    ng.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.25
    md, nd = _mat('velho_dente')
    bd = nd.nodes['Principled BSDF']
    bd.inputs['Base Color'].default_value, bd.inputs['Roughness'].default_value = _rgb('#e2d3ae'), 0.22
    bd.inputs['Coat Weight'].default_value = 0.6
    r = random.Random(13)
    DENTES = os.environ.get('S20_DENTES', '0') == '1'                       # sem dentes nem gengiva: só a boca escura
    for cima, qtd, alt in (((True, 14, 0.085), (False, 12, 0.065)) if DENTES else ()):
        for j in range(qtd):
            u = -0.88 + 1.76 * (j + 0.5) / qtd
            if r.random() < 0.12:
                continue                                                      # um dente faltando
            zs, zi = linha(u)
            x = u * W
            larg = 1.76 * W / qtd * r.uniform(0.78, 0.92)
            a = alt * k * (1 - 0.35 * abs(u)) * r.uniform(0.85, 1.1)
            zb = zs if cima else zi
            zm = zb - a / 2 if cima else zb + a / 2
            c = na_pele(x, zm, -0.006 * k)
            bpy.ops.mesh.primitive_cube_add(size=1, location=c)
            d = bpy.context.object
            d.name = 'velho_dente'
            d.scale = (larg, 0.03 * k, a)
            d.rotation_euler = (0, -math.atan(0.34 * k * 2 * u / W * (W / 1.0) / 1.0 * 0.0 + 0.34 * 2 * u * k / W) + r.uniform(-0.08, 0.08), 0)
            bv = d.modifiers.new('r', 'BEVEL')
            bv.width, bv.segments = min(larg, a) * 0.35, 3
            d.data.materials.append(md)
            bpy.ops.object.shade_smooth()
            objs.append(d)
        gz = [linha(-0.9 + 1.8 * j / 20) for j in range(21)]
        for j in range(20):
            u0, u1 = -0.9 + 1.8 * j / 20, -0.9 + 1.8 * (j + 1) / 20
            zb0 = gz[j][0] if cima else gz[j][1]
            zb1 = gz[j + 1][0] if cima else gz[j + 1][1]
            c = na_pele((u0 + u1) / 2 * W, (zb0 + zb1) / 2 - (0.008 if cima else -0.008) * k, -0.005 * k)
            bpy.ops.mesh.primitive_cube_add(size=1, location=c)
            g_ = bpy.context.object
            g_.name = 'velho_gengiva'
            g_.scale = ((u1 - u0) * W * 1.08, 0.03 * k, 0.03 * k)
            g_.rotation_euler = (0, -math.atan(0.34 * (u0 + u1) * k / W), 0)
            g_.data.materials.append(mg)
            objs.append(g_)
    bpy.context.view_layer.update()
    for o in objs:
        mwo = o.matrix_world.copy()
        o.parent = gira
        o.matrix_world = mwo
    return objs


def velho_anima(V_, f0, f1, qps, semente=8, t_abre=0.75):
    """Olhar vidrado que anda devagar (nada de olhadas rápidas): a cada 0,9 a 1,5 s os dois olhos deslizam juntos para outro ponto em 0,5 s; o corpo
    respira de leve, a cabeça fica inclinada e de vez em quando dá um espasmo curto e pequeno."""
    r = random.Random(semente)
    marcas, t = [], (f0 - 1) / qps
    alvo = (0.0, 0.0)
    while t < (f1 - 1) / qps + 1:
        marcas.append((t, alvo))
        t += r.uniform(0.9, 1.5)
        alvo = (r.uniform(-0.12, 0.12), r.uniform(-0.25, 0.25))
    esp, t = [], (f0 - 1) / qps + r.uniform(0.4, 0.8)
    while t < (f1 - 1) / qps:
        esp.append((t, r.choice((-1, 1))))
        t += r.uniform(0.35, 0.8)
    g = V_['gira']
    import os
    if os.environ.get('S20_ABRE_BOCA', '0') != '1':                          # sem a boca aberta [usuário, 26/12/2026: "tire esse sorriso bangela"]
        t_abre = 999.0
    fa = int(round(t_abre * qps)) + 1                                        # a boca abre em 3 quadros
    for f in range(f0, f1 + 1):
        u = min(1.0, max(0.0, (f - fa) / 3.0))
        V_['sk_fechado'].value, V_['sk_aberto'].value = 1.0 - u, u
        V_['sk_fechado'].keyframe_insert('value', frame=f)
        V_['sk_aberto'].keyframe_insert('value', frame=f)
    for o in V_['boca']:
        for f, h_ in ((1, True), (fa + 1, False), (f1 + 1, True)):
            o.hide_render = h_
            o.keyframe_insert('hide_render', frame=f)
    for f in range(f0, f1 + 1):
        t = (f - 1) / qps
        ant = [m for m in marcas if m[0] <= t] or marcas[:1]
        t0, a = ant[-1]
        prev = ant[-2][1] if len(ant) > 1 else a
        u = min(1.0, (t - t0) / 0.5)
        u = u * u * (3 - 2 * u)
        x, z = prev[0] + (a[0] - prev[0]) * u, prev[1] + (a[1] - prev[1]) * u
        for gl in V_['globos']:
            gl.rotation_euler = (x + 0.004 * math.sin(t * 37), 0, z + 0.004 * math.sin(t * 29))
            gl.keyframe_insert('rotation_euler', frame=f)
        e = 0.0
        sgn = 1
        for te, sg in esp:
            if 0 <= t - te < 0.12:
                e, sgn = 1 - (t - te) / 0.12, sg
        g.rotation_euler = (0.02 * math.sin(t * 1.7) + 0.10 * e, 0.20 + 0.20 * e * sgn, 0.015 * math.sin(t * 1.1) + 0.11 * e * sgn)     # mais fortes [usuário]
        g.keyframe_insert('rotation_euler', frame=f)
