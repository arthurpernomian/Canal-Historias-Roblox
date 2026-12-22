"""S16, o muro das múmias: o muro de pedra enorme e milhares de múmias com picareta cavando [usuário, 22/12/2026].

Unidade = 1 stud do boneco (o Kromo tem uns 5,2). O muro corre no eixo x, com a face de fora (a das múmias) virada para -y.
Render leve: as múmias da multidão são 4 coleções simples (bloco + braço com picareta) repetidas como instâncias, cada coleção
com a batida da picareta numa fase diferente; as múmias completas (gente16) só entram perto da câmera, nas cenas.

Prova: blender -b --python muro.py -- SAIDA [--res 720x1280] [--amostras 32] [--quadro 1]
"""
import argparse
import math
import os
import random
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
PH = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'polyhaven')
ALTURA, METADE, ESPESSURA = 260.0, 5000.0, 80.0          # o muro: uns 73 m de alto
PEDRAS_X = 2400.0                                         # pedras de verdade de -2400 a 2400; fora disso, a caixa
FACE_Y = -ESPESSURA / 2
QPS = 30
BATIDA = 36                                               # uma picaretada a cada 1,2 s


# ---------------------------------------------------------------- materiais

def _no(nt, tipo, **k):
    n = nt.nodes.new(tipo)
    for a, v in k.items():
        setattr(n, a, v)
    return n


def textura(nome, chave, escala, cor_mult=None):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc, mp = _no(nt, 'ShaderNodeTexCoord'), _no(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (escala,) * 3
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    saidas = {}
    for suf in ('diff', 'rough', 'nor_gl'):
        im = _no(nt, 'ShaderNodeTexImage')
        im.image = bpy.data.images.load(os.path.join(PH, f'{chave}_{suf}_2k.jpg'), check_existing=True)
        im.projection, im.projection_blend = 'BOX', 0.3
        if suf != 'diff':
            im.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs[0], im.inputs[0])
        saidas[suf] = im
    cor = saidas['diff'].outputs['Color']
    if cor_mult:
        mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
        mx.inputs['Factor'].default_value = 1.0
        mx.inputs[7].default_value = (*cor_mult, 1)
        nt.links.new(cor, mx.inputs[6])
        cor = mx.outputs[2]
    nt.links.new(cor, b.inputs['Base Color'])
    nt.links.new(saidas['rough'].outputs['Color'], b.inputs['Roughness'])
    nm = _no(nt, 'ShaderNodeNormalMap')
    nt.links.new(saidas['nor_gl'].outputs['Color'], nm.inputs['Color'])
    nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m, nt, b, cor


def mat_muro():
    """Pedra do Poly Haven com os blocos grandes do muro por cima (juntas fundas e cada bloco num tom)."""
    m, nt, b, cor = textura('muro_pedra', 'rock_wall_08', 0.022, (0.92, 0.82, 0.68))
    tc = _no(nt, 'ShaderNodeTexCoord')
    br = _no(nt, 'ShaderNodeTexBrick')
    br.offset, br.squash = 0.5, 1.0
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Brick Width'].default_value = 34.0
    br.inputs['Row Height'].default_value = 15.0
    br.inputs['Mortar Size'].default_value = 0.7
    br.inputs['Mortar Smooth'].default_value = 0.3
    br.inputs['Color1'].default_value = (1.0, 1.0, 1.0, 1)
    br.inputs['Color2'].default_value = (0.72, 0.66, 0.58, 1)
    br.inputs['Mortar'].default_value = (0.25, 0.22, 0.2, 1)
    # x ao longo do muro e z para cima: as faces da frente usam (x, z)
    sep, com = _no(nt, 'ShaderNodeSeparateXYZ'), _no(nt, 'ShaderNodeCombineXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs[0])
    nt.links.new(sep.outputs['X'], com.inputs['X'])
    nt.links.new(sep.outputs['Z'], com.inputs['Y'])
    nt.links.new(com.outputs[0], br.inputs['Vector'])
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    nt.links.new(cor, mx.inputs[6])
    nt.links.new(br.outputs['Color'], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    bump = _no(nt, 'ShaderNodeBump')
    bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = 0.8, 1.5
    nt.links.new(br.outputs['Fac'], bump.inputs['Height'])
    nm = next(n for n in nt.nodes if n.type == 'NORMAL_MAP')
    nt.links.new(nm.outputs['Normal'], bump.inputs['Normal'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_cor(nome, cor, rug=0.8, emite=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    if emite:
        b.inputs['Emission Color'].default_value = (*cor, 1)
        b.inputs['Emission Strength'].default_value = emite
    return m


def mat_faixas(nome, tom):
    """Pano de faixas para as múmias de longe: listras finas tortas em dois tons."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = _no(nt, 'ShaderNodeTexCoord')
    w = _no(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='Z')
    w.inputs['Scale'].default_value = 2.2
    w.inputs['Distortion'].default_value = 3.0
    w.inputs['Detail'].default_value = 1.0
    nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
    r = _no(nt, 'ShaderNodeValToRGB')
    r.color_ramp.elements[0].color = (tom[0] * 0.62, tom[1] * 0.6, tom[2] * 0.55, 1)
    r.color_ramp.elements[0].position = 0.12
    r.color_ramp.elements[1].color = (*tom, 1)
    r.color_ramp.elements[1].position = 0.3
    nt.links.new(w.outputs['Fac'], r.inputs['Fac'])
    nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.95
    return m


# ---------------------------------------------------------------- peças

def caixa(nome, tam, centro, m, col=None, giro=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=centro, rotation=giro)
    o = bpy.context.object
    o.name, o.scale = nome, tam
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(m)
    if col:
        for c in o.users_collection:
            c.objects.unlink(o)
        col.objects.link(o)
    return o


def _pedra_malha(nome, r):
    """Um molde de pedra natural: bloco arredondado e meio torto (cubo subdividido, puxado para uma forma de seixo, com calombos)."""
    import bmesh
    from mathutils import noise
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=2.0)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=4, use_grid_fill=True)
    sem = V((r.uniform(0, 50), r.uniform(0, 50), r.uniform(0, 50)))
    k = r.uniform(2.6, 3.6)                                              # quanto mais baixo, mais redonda
    for v in bm.verts:
        c = v.co
        n = (abs(c.x) ** k + abs(c.y) ** k + abs(c.z) ** k) ** (1 / k)
        c2 = c / max(n, 1e-4)
        c2 *= 1 + 0.10 * noise.noise(c2 * 1.4 + sem) + 0.04 * noise.noise(c2 * 4 + sem)
        c2.x *= 1 + 0.08 * c2.z * r.uniform(-1, 1)                      # um lado mais largo que o outro
        v.co = c2 * 0.5
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    return me


def mat_pedra():
    """Pedra cinza-areia: textura de rocha do Poly Haven, cada pedra num tom (Object Info) e num pedaço diferente da textura."""
    m, nt, b, cor = textura('pedra_natural', 'rock_wall_08', 0.11, (0.78, 0.74, 0.66))
    mp = next(n for n in nt.nodes if n.type == 'MAPPING')
    info = _no(nt, 'ShaderNodeObjectInfo')
    desl = _no(nt, 'ShaderNodeVectorMath', operation='SCALE')
    desl.inputs['Scale'].default_value = 37.0
    nt.links.new(info.outputs['Random'], desl.inputs[0])
    nt.links.new(desl.outputs[0], mp.inputs['Location'])
    tom = _no(nt, 'ShaderNodeValToRGB')
    tom.color_ramp.elements[0].color = (0.55, 0.53, 0.50, 1)
    tom.color_ramp.elements[1].color = (1.0, 0.95, 0.86, 1)
    nt.links.new(info.outputs['Random'], tom.inputs['Fac'])
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    nt.links.new(cor, mx.inputs[6])
    nt.links.new(tom.outputs['Color'], mx.inputs[7])
    # areia assentada em cima de cada pedra e na parte de baixo do muro
    geo, sep = _no(nt, 'ShaderNodeNewGeometry'), _no(nt, 'ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Normal'], sep.inputs[0])
    rmp = _no(nt, 'ShaderNodeMapRange')
    rmp.inputs['From Min'].default_value, rmp.inputs['From Max'].default_value = 0.55, 0.9
    nt.links.new(sep.outputs['Z'], rmp.inputs['Value'])
    areia = _no(nt, 'ShaderNodeMix', data_type='RGBA')
    areia.inputs[7].default_value = (0.62, 0.36, 0.15, 1)
    nt.links.new(rmp.outputs['Result'], areia.inputs['Factor'])
    nt.links.new(mx.outputs[2], areia.inputs[6])
    nt.links.new(areia.outputs[2], b.inputs['Base Color'])
    return m


def muro(mp, r):
    """Muro de pedra natural [usuário, 22/12/2026, foto de referência]: fiadas tortas de pedras grandes e arredondadas, juntas fundas
    e escuras, topo irregular. Pedras de verdade só no trecho que a câmera vê de perto; o resto do muro é a caixa com a mesma pedra."""
    nucleo = caixa('muro', (2 * METADE, ESPESSURA, ALTURA), (0, 0, ALTURA / 2), mat_cor('junta', (0.035, 0.03, 0.026), 1.0))
    moldes = [_pedra_malha(f'pedra{k}', r) for k in range(10)]
    pedra = mat_pedra()
    for me in moldes:
        me.materials.append(pedra)
    longe = caixa('muro_longe', (2 * METADE, ESPESSURA, ALTURA), (0, 0.6, ALTURA / 2), mp)   # fica para trás das pedras de verdade
    col = bpy.data.collections.new('pedras')
    bpy.context.scene.collection.children.link(col)
    n = 0
    z = 0.0
    while z < ALTURA:
        h = r.uniform(12, 22)
        x = -PEDRAS_X - r.uniform(0, 30)
        while x < PEDRAS_X:
            w = r.uniform(16, 38)
            for face_y, sinal in ((FACE_Y, -1), (-FACE_Y, 1)):
                if sinal > 0 and abs(x) > 600:
                    continue                                              # o lado de dentro só perto da brecha
                o = bpy.data.objects.new('pedra', moldes[r.randrange(len(moldes))])
                o.location = (x + w / 2, face_y + sinal * r.uniform(3, 7), z + h / 2 + r.uniform(-1.2, 1.2))
                o.scale = (w * r.uniform(1.02, 1.12), r.uniform(14, 20), h * r.uniform(1.04, 1.16))   # o molde mede 1: encostam umas nas outras
                o.rotation_euler = (r.uniform(-0.05, 0.05), r.uniform(-0.08, 0.08), r.uniform(-0.03, 0.03))
                col.objects.link(o)
                n += 1
            x += w + r.uniform(0.6, 2.2)
        z += h + r.uniform(0.5, 1.6)
    for x in range(int(-PEDRAS_X), int(PEDRAS_X), 26):                    # o topo: pedras soltas em cima, contorno irregular
        if r.random() < 0.8:
            o = bpy.data.objects.new('pedra_topo', moldes[r.randrange(len(moldes))])
            s = r.uniform(10, 18)
            o.location = (x + r.uniform(-4, 4), r.uniform(-20, 20), ALTURA + s * 0.45)
            o.scale = (2 * s * r.uniform(0.9, 1.4), 2 * s * r.uniform(0.9, 1.3), 2 * s * r.uniform(0.7, 1.0))
            o.rotation_euler = (0, 0, r.uniform(0, 3.14))
            col.objects.link(o)
    print('pedras', n, flush=True)
    return nucleo, longe


def buracos(r, pedra):
    """Marcas das escavações na base: buracos (a junta escura aparece onde as pedras de baixo saíram) e pedra solta no chão."""
    tirar = []
    for i in range(140):
        tirar.append((r.uniform(-PEDRAS_X, PEDRAS_X), r.uniform(14, 40), r.uniform(10, 34)))
    for o in [o for o in bpy.data.objects if o.name.startswith('pedra.') or o.name == 'pedra']:
        x, y, z = o.location
        if y < 0 and any(abs(x - bx) < bw / 2 and z < bh for bx, bw, bh in tirar):
            bpy.data.objects.remove(o)
    import bmesh
    entulho = bpy.data.meshes.new('entulho')
    bm = bmesh.new()
    for bx, bw, bh in tirar:
        for i in range(int(bw * bh / 30)):
            s = r.uniform(0.8, 3.6)
            rr = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s)
            x, y = bx + r.gauss(0, bw * 0.6), FACE_Y - 6 - abs(r.gauss(0, 16))
            for v in rr['verts']:
                v.co = V((v.co.x * r.uniform(0.8, 1.4) + x, v.co.y + y, v.co.z * 0.7 + s * 0.3))
    bm.to_mesh(entulho)
    o = bpy.data.objects.new('entulho', entulho)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(pedra)


def mat_areia():
    """Areia de deserto como na referência do usuário ("If You Fall The Sand Takes You"): dourada e alaranjada, lisa, com as
    marquinhas do vento (ondas finas) e pegadas redondas espalhadas; mais escura e mais lisa nas sombras das dunas."""
    m = bpy.data.materials.new('areia')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = _no(nt, 'ShaderNodeTexCoord')
    # ondas do vento
    onda = _no(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X')
    onda.inputs['Scale'].default_value = 0.055
    onda.inputs['Distortion'].default_value = 6.0
    onda.inputs['Detail'].default_value = 2.0
    onda.inputs['Detail Scale'].default_value = 1.2
    nt.links.new(tc.outputs['Object'], onda.inputs['Vector'])
    # pegadas e covinhas redondas
    vor = _no(nt, 'ShaderNodeTexVoronoi')
    vor.inputs['Scale'].default_value = 0.09
    vor.inputs['Randomness'].default_value = 1.0
    nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
    cova = _no(nt, 'ShaderNodeMapRange')
    cova.inputs['From Min'].default_value, cova.inputs['From Max'].default_value = 0.0, 0.32
    cova.inputs['To Min'].default_value, cova.inputs['To Max'].default_value = -1.0, 0.0
    nt.links.new(vor.outputs['Distance'], cova.inputs['Value'])
    mancha = _no(nt, 'ShaderNodeTexNoise')
    mancha.inputs['Scale'].default_value = 0.0035
    mancha.inputs['Detail'].default_value = 4.0
    nt.links.new(tc.outputs['Object'], mancha.inputs['Vector'])
    tem_cova = _no(nt, 'ShaderNodeMapRange')
    tem_cova.inputs['From Min'].default_value, tem_cova.inputs['From Max'].default_value = 0.5, 0.58
    nt.links.new(mancha.outputs['Fac'], tem_cova.inputs['Value'])
    covas = _no(nt, 'ShaderNodeMath', operation='MULTIPLY')
    nt.links.new(cova.outputs['Result'], covas.inputs[0])
    nt.links.new(tem_cova.outputs['Result'], covas.inputs[1])
    alt = _no(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD')
    nt.links.new(onda.outputs['Fac'], alt.inputs[0])
    alt.inputs[1].default_value = 0.35
    nt.links.new(covas.outputs[0], alt.inputs[2])
    bump = _no(nt, 'ShaderNodeBump')
    bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = 0.6, 0.6
    nt.links.new(alt.outputs[0], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    # cor: dourado com variação grande e grãos
    grao = _no(nt, 'ShaderNodeTexNoise')
    grao.inputs['Scale'].default_value = 2.5
    nt.links.new(tc.outputs['Object'], grao.inputs['Vector'])
    rmp = _no(nt, 'ShaderNodeValToRGB')
    rmp.color_ramp.elements[0].color = (0.34, 0.13, 0.03, 1)
    rmp.color_ramp.elements[1].color = (0.58, 0.27, 0.08, 1)
    soma = _no(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD')
    nt.links.new(mancha.outputs['Fac'], soma.inputs[0])
    soma.inputs[1].default_value = 0.8
    nt.links.new(grao.outputs['Fac'], soma.inputs[2])
    meio = _no(nt, 'ShaderNodeMath', operation='SUBTRACT')
    nt.links.new(soma.outputs[0], meio.inputs[0])
    meio.inputs[1].default_value = 0.35
    nt.links.new(meio.outputs[0], rmp.inputs['Fac'])
    nt.links.new(rmp.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.92
    b.inputs['Sheen Weight'].default_value = 0.2
    return m


def chao():
    """Areia: perto do muro, chão quase plano e pisado; longe, dunas que sobem devagar."""
    import bmesh
    from mathutils import noise
    m = mat_areia()
    me = bpy.data.meshes.new('areia')
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=360, y_segments=260, size=0.5)
    for v in bm.verts:
        x, y = v.co.x * 16000, -40 - (v.co.y + 0.5) * 11000
        d = -y - 40
        sobe = min(1.0, max(0.0, (d - 500) / 1800)) ** 1.5
        h = sobe * (90 * noise.noise(V((x * 0.00045, y * 0.0007, 0.3))) + 60 + 25 * noise.noise(V((x * 0.0013, y * 0.0013, 2.0))))
        h += 2.5 * noise.noise(V((x * 0.004, y * 0.004, 5.0)))
        v.co = V((x, y, max(h, 0) if d > 0 else 0))
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new('areia', me)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 4000, 0.2))      # o lado de dentro
    bpy.context.object.scale = (20000, 8000, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.context.object.data.materials.append(m)


# ---------------------------------------------------------------- multidão

def molde_mumia(k, tons, ferro, cabo):
    """Múmia simples (de longe): corpo inteiro numa malha e o braço com a picareta em outro objeto, que bate."""
    col = bpy.data.collections.new(f'mumia_simples{k}')
    bpy.context.scene.collection.children.link(col)
    pano = mat_faixas(f'faixa_longe{k}', tons[k % len(tons)])
    partes = [((2, 1, 2), (0, 0, 3)), ((1, 1, 2), (-0.5, 0, 1)), ((1, 1, 2), (0.5, 0, 1)), ((1, 1, 2), (1.5, 0, 3)), ((1.15, 1.15, 1.15), (0, 0, 4.6))]
    objs = [caixa(f'm{k}_p', t, c, pano, col) for t, c in partes]
    for o in objs[1:]:
        o.select_set(True)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    corpo = bpy.context.object
    corpo.name = f'm{k}_corpo'
    # o braço direito (x negativo) gira no ombro
    om = bpy.data.objects.new(f'm{k}_ombro', None)
    col.objects.link(om)
    om.location = (-1.5, 0, 3.9)
    pecas = [caixa(f'm{k}_braco', (1, 1, 2), (-1.5, 0, 3), pano, col),
             caixa(f'm{k}_cabo', (0.16, 0.16, 3.0), (-1.5, -1.1, 2.15), cabo, col, (math.radians(90), 0, 0)),
             caixa(f'm{k}_ferro', (0.18, 0.2, 1.7), (-1.5, -2.5, 2.15), ferro, col)]
    for p in pecas:
        p.parent = om
        p.matrix_parent_inverse = om.matrix_world.inverted()
    # batida: levanta devagar e desce rápido
    fase = k * BATIDA // 4
    om.rotation_mode = 'XYZ'
    for ciclo in range(-1, 40):
        f0 = ciclo * BATIDA + fase
        for df, ang in ((0, -55), (int(BATIDA * 0.65), -175), (int(BATIDA * 0.82), -178), (BATIDA, -55)):
            om.rotation_euler.x = math.radians(ang)
            om.keyframe_insert('rotation_euler', index=0, frame=f0 + df)
    bpy.context.view_layer.layer_collection.children[col.name].exclude = True   # o molde fica fora da cena; só as instâncias aparecem
    return col


def molde_completo(k, pasta):
    """A múmia do padrão aprovado (gente16: faixas, rosto cansado, chifres, picareta) como molde da multidão: rosto parado
    desenhado uma vez, o braço da picareta batendo numa fase própria."""
    import gente16 as G16
    rv = G16.rv
    nome = f'mc{k}'
    antes = set(bpy.data.objects)
    portes = [(1.0, 1.0, 1.06), (1.1, 1.05, 1.12), (0.95, 1.0, 0.98)]
    J = G16.mumia(nome, G16.TONS[k % 3], k + 1, portes[k % 3], pega=150)
    rv.modelo('classico', 'classica')
    rv.R.cor_dos_olhos('castanho')
    arq = os.path.join(pasta, f'{nome}_0001.png')
    rv.desenhar(rv.POSES['cansado' if k % 2 == 0 else 'cansado_fala'], 0).resize((640, 640)).save(arq)
    rv.aplicar(J, pasta, nome, 1)
    for n in J['cabeca'].data.materials[0].node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image.source = 'FILE'
    col = bpy.data.collections.new(f'mumia_completa{k}')
    bpy.context.scene.collection.children.link(col)
    for o in set(bpy.data.objects) - antes:
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)
    om = J['ombro_d']
    om.rotation_mode = 'XYZ'
    fase = (k * BATIDA * 5) // 12
    for ciclo in range(-1, 40):
        f0 = ciclo * BATIDA + fase
        for df, ang in ((0, -60), (int(BATIDA * 0.62), -175), (int(BATIDA * 0.8), -178), (BATIDA, -60)):
            om.rotation_euler.x = math.radians(ang)
            om.keyframe_insert('rotation_euler', index=0, frame=f0 + df)
    bpy.context.view_layer.layer_collection.children[col.name].exclude = True
    return col


def multidao(r, moldes, n=9000):
    alvo = bpy.data.collections.new('multidao')
    bpy.context.scene.collection.children.link(alvo)
    cams = [V(v[0]) for v in VISTAS.values()]
    for i in range(n):
        x = r.uniform(-1800, 1800) if r.random() < 0.85 else r.uniform(-4000, 4000)
        d = 28 + abs(r.gauss(0, 1)) * 180 if r.random() < 0.8 else r.uniform(60, 1600)
        if any((V((x, FACE_Y - d, 0)) - V((c.x, c.y, 0))).length < 14 for c in cams):
            continue                                              # nenhuma múmia em cima da câmera
        e = bpy.data.objects.new('mumia', None)
        e.instance_type, e.instance_collection = 'COLLECTION', r.choice(moldes)
        e.location = (x, FACE_Y - d, 0)
        perto = d < 120
        e.rotation_euler.z = math.pi + (r.uniform(-0.35, 0.35) if perto else r.uniform(-1.2, 1.2))   # perto do muro, de frente para ele
        s = r.uniform(0.92, 1.12)
        e.scale = (s, s, s * r.uniform(0.95, 1.08))
        alvo.objects.link(e)
    return alvo


# ---------------------------------------------------------------- luz e câmera

def ceu(cena):
    w = bpy.data.worlds.new('ceu16')
    cena.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    env = _no(nt, 'ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(os.path.join(PH, 'kloofendal_48d_partly_cloudy_puresky_4k.hdr'), check_existing=True)
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    mx.inputs[7].default_value = (0.92, 0.97, 1.08, 1)                  # céu azul de deserto, como na referência
    nt.links.new(env.outputs['Color'], mx.inputs[6])
    nt.links.new(mx.outputs[2], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 1.0
    sol = bpy.data.lights.new('sol', 'SUN')
    sol.energy, sol.color, sol.angle = 5.0, (1.0, 0.90, 0.76), math.radians(1.5)
    o = bpy.data.objects.new('sol', sol)
    cena.collection.objects.link(o)
    o.rotation_euler = (math.radians(55), 0, math.radians(-38))         # sol alto de lado: sombras duras e compridas, como na referência
    # poeira: névoa fina que deixa o fundo da multidão e o muro longe mais claros
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -3000, 550))
    nv = bpy.context.object
    nv.name, nv.scale = 'poeira', (16000, 12000, 1300)       # a base fica abaixo do chão: borda de volume no chão escurece
    m = bpy.data.materials.new('poeira')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    vol = _no(nt, 'ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value = (0.80, 0.86, 0.95, 1)
    vol.inputs['Density'].default_value = 0.00007
    nt.links.new(vol.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    nv.data.materials.append(m)
    nv.visible_shadow = False


def camera(cena, pos, mira, lente):
    c = bpy.data.cameras.new('cam')
    c.lens, c.clip_end = lente, 40000
    o = bpy.data.objects.new('cam', c)
    cena.collection.objects.link(o)
    o.location = pos
    d = V(mira) - V(pos)
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cena.camera = o
    return o


VISTAS = {
    '1-geral': ((-160, -560, 10), (90, 0, 170), 20),
    '2-base': ((40, -150, 7), (-30, FACE_Y, 60), 20),
    '3-de-cima': ((-900, -900, 520), (200, -60, 60), 28),
    '4-multidao': ((-80, -130, 16), (500, -50, 70), 24),
}


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    r = random.Random(16)
    mp = mat_muro()
    muro(mp, r)
    buracos(r, bpy.data.materials['pedra_natural'])
    chao()
    ferro, cabo = mat_cor('ferro', (0.06, 0.06, 0.065), 0.45), mat_cor('cabo', (0.22, 0.12, 0.05), 0.7)
    tons = [(0.31, 0.26, 0.18), (0.27, 0.24, 0.19), (0.32, 0.25, 0.16), (0.29, 0.245, 0.18)]
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s16')
    os.makedirs(pasta, exist_ok=True)
    moldes = [molde_completo(k, pasta) for k in range(6)]      # o padrão aprovado; o molde simples ficou só de reserva
    multidao(r, moldes)
    ceu(cena)
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'GPU'
    cena.cycles.use_denoising = True
    cena.cycles.max_bounces, cena.cycles.volume_bounces = 6, 0
    cena.render.fps = QPS
    cena.view_settings.view_transform = 'AgX'
    cena.view_settings.look = 'AgX - Medium High Contrast'
    pref = bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type = 'OPTIX'
    pref.get_devices()
    for d in pref.devices:
        d.use = d.type == 'OPTIX'
    return cena


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--res', default='720x1280')
    ap.add_argument('--amostras', type=int, default=32)
    ap.add_argument('--quadro', type=int, default=20)
    ap.add_argument('--vistas', default=','.join(VISTAS))
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    cena = monta()
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    cena.frame_set(a.quadro)
    os.makedirs(a.saida, exist_ok=True)
    for nome in a.vistas.split(','):
        camera(cena, *VISTAS[nome])
        cena.render.filepath = os.path.join(a.saida, nome + '.png')
        bpy.ops.render.render(write_still=True)
        print('FOTO', nome, flush=True)
