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
ALTURA, METADE, ESPESSURA = 330.0, 5000.0, 80.0          # o muro: uns 92 m; o alto aparece na cena 1 [usuário: "eu quero que a camera mostre que o muro tem um final"], a cidade não (fica abaixo do alto)
PEDRAS_X = 2400.0                                         # pedras de verdade de -2400 a 2400 (ao longo do muro); fora disso, só o anel
RAIO = 2600.0                                             # o muro é um círculo em volta da cidade [usuário, 22/12/2026: "eu quero que o muro tenha formado circualar"]
CENTRO = V((0.0, -ESPESSURA / 2 + RAIO))                  # a face de fora passa por (0, FACE_Y): perto da câmera nada muda


def polar(x, d):
    """(x ao longo do muro, d para fora da face) -> ponto no chão, e o giro de quem olha para o muro."""
    a = x / RAIO
    p = CENTRO + V((math.sin(a), -math.cos(a))) * (RAIO + d)
    return (p.x, p.y), a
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


TORRES = []
KIT_X = 1300.0                                              # o kit só onde a câmera da cena 1 enxerga (ela vê uns ±600)


def muro(mp, r):
    """Muro em anel feito com o kit "Desert Fortress" (Walls, Towers e Gates, Sketchfab, CC BY) [usuário, 22/12/2026: "Troque o muro
    pelo kit. 1,2,3"; "Quero que o muro tenha relevo, profundidade, sombra"; "Não renderize o que não vai estar no campo de visão"]:
    fileiras de blocos, muro alto e muro angulado empilhadas, torres e pilares saindo da parede e um portão, só no trecho que a câmera vê;
    atrás, o anel liso (nunca aparece)."""
    import bmesh
    bm = bmesh.new()
    n = 512
    ro, ri = RAIO - 70, RAIO - ESPESSURA - 70                             # o anel liso fica atrás das peças do kit (elas saem até 58 studs)
    vs = []
    for i in range(n):
        a = 2 * math.pi * i / n
        c, s_ = math.sin(a), -math.cos(a)
        vs.append([bm.verts.new((CENTRO.x + c * rr, CENTRO.y + s_ * rr, z)) for rr, z in ((ro, 0), (ro, ALTURA), (ri, ALTURA), (ri, 0))])
    for i in range(n):
        u, w = vs[i], vs[(i + 1) % n]
        for k in range(4):
            bm.faces.new((u[k], w[k], w[(k + 1) % 4], u[(k + 1) % 4]))
    me = bpy.data.meshes.new('muro_anel')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_cor('arenito', (0.42, 0.30, 0.18), 0.9))
    o = bpy.data.objects.new('muro', me)
    bpy.context.scene.collection.objects.link(o)
    arq = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 's16', 'kit_deserto.blend')
    with bpy.data.libraries.load(arq) as (de, para):
        para.meshes = [m for m in de.meshes if m.startswith('kit_')]
    K = {m.name: m for m in para.meshes}
    E = 9.0                                                      # 1 m do kit = 9 studs (o muro fica gigante, com o detalhe na mesma proporção)
    col = bpy.data.collections.new('kit_muro')
    bpy.context.scene.collection.children.link(col)

    def tam(nome):
        vs_ = [v.co for v in K[nome].vertices]
        return (max(v.x for v in vs_) - min(v.x for v in vs_)) * E, (max(v.z for v in vs_) - min(v.z for v in vs_)) * E

    def fundo(nome):
        return -min(v.co.y for v in K[nome].vertices) * E                  # quanto a peça sai para a frente

    def poe(nome, x, z, dfora=0.0, esc=1.0, gira=0.0):
        (px, py), a = polar(x, dfora)
        o = bpy.data.objects.new('kit', K[nome])
        o.location = (px, py, z)
        o.rotation_euler = (0, 0, a + gira)
        o.scale = (E * esc,) * 3
        col.objects.link(o)
        return o
    faixas = [('kit_WallBlock', 'kit_WallBlock'), ('kit_Wall_Angled', 'kit_Wall_Angled.001'), ('kit_Wall_Tall', 'kit_Wall_Tall')]
    z, k = 0.0, 0
    while z < ALTURA:
        nomes = faixas[k % 3] if z > 0 else faixas[0]
        w, h = tam(nomes[0])
        x = -KIT_X - r.uniform(0, w)
        while x < KIT_X:
            nm = r.choice(nomes)
            poe(nm, x + w / 2, z, r.uniform(-2, 0) - fundo(nm))             # a frente da peça fica na face do muro, sem engolir os monstros
            x += w * 0.97                                               # um pouco sobrepostas: sem fresta escura na curva
        z += h * 0.985
        k += 1
    tw, th = tam('kit_Tower_Medium')
    for x in (-1180, -720, -300, 300, 720, 1180):                    # torres saindo da parede (nenhuma no meio, onde eles cavam)
        TORRES.append(x)
        for andar in range(2):                                       # duas torres empilhadas passam um pouco do alto do muro
            poe('kit_Tower_Medium', x, andar * th * 0.98, tw * 0.5 - fundo('kit_Tower_Medium'))
        poe('kit_Tower_Medium.001', x, 2 * th * 0.98 - 4, tw * 0.5 - fundo('kit_Tower_Medium'), 1.25)   # a cúpula em cima
        for sx in (-1, 1):
            poe('kit_Pillar_Bulb', x + sx * (tw * 0.75 + 30), 0, 10 - fundo('kit_Pillar_Bulb'))
    poe('kit_Entrance_Frame', 760, 0, -fundo('kit_Entrance_Frame') * 0.5, 1.0)                          # um portão grande (fechado por trás pelo anel)
    print('pecas do kit', len(col.objects), flush=True)
    brecha([o for o in col.objects] + [bpy.data.objects['muro']], r)


BRECHA_X = -520.0                                           # a fenda por onde o Kromo entra [história do S16: "uma pequena brecha que nenhum monstro passaria"]


def brecha(alvos, r):
    """Fenda estreita e torta atravessando o muro: um cortador em zigue-zague (Boolean) nas peças daquele trecho e no anel; lá dentro, a luz
    quente da cidade. Larga só para um boneco de lado (uns 4 studs), alta uns 30."""
    import bmesh
    (px, py), a = polar(BRECHA_X, 0)
    bm = bmesh.new()
    pts = []
    for i in range(9):                                              # o contorno: borda esquerda subindo, borda direita descendo
        z = i * 2.8                                                  # menor [usuário, 22/12/2026: "tem que ser menor a fenda"]: uns 2,5 de largura e 22 de altura
        pts.append((-1.1 - r.uniform(0, 0.5) + 0.4 * math.sin(i * 1.3), z))
    for i in reversed(range(9)):
        z = i * 2.8
        pts.append((1.1 + r.uniform(0, 0.5) + 0.4 * math.sin(i * 1.3 + 1), z))
    pts[8] = (0.0, 23.0)
    frente = [bm.verts.new((x, -60, z - 1)) for x, z in pts]
    tras = [bm.verts.new((x, 260, z - 1)) for x, z in pts]
    bm.faces.new(frente)
    bm.faces.new(list(reversed(tras)))
    n = len(pts)
    for i in range(n):
        bm.faces.new((frente[i], frente[(i + 1) % n], tras[(i + 1) % n], tras[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new('cortador_brecha')
    bm.to_mesh(me)
    bm.free()
    cort = bpy.data.objects.new('cortador_brecha', me)
    bpy.context.scene.collection.objects.link(cort)
    cort.location = (px, py, 0)
    cort.rotation_euler.z = a
    cort.hide_render = True
    cort.display_type = 'WIRE'
    bpy.context.view_layer.update()
    c = V((px, py))
    for o in alvos:
        if (V(o.matrix_world.translation.xy) - c).length < 160 or o.name == 'muro':
            if o.data.users > 1:
                o.data = o.data.copy()                               # só esta peça leva o corte
            m = o.modifiers.new('brecha', 'BOOLEAN')
            m.operation, m.object, m.solver = 'DIFFERENCE', cort, 'EXACT'
            print('corte na peca', o.name, flush=True)
    for d_, en in ((-25, 900), (-80, 1500), (-150, 3000)):           # luz quente dentro da fenda, mais forte no fundo (a cidade)
        l = bpy.data.lights.new('luz_brecha', 'POINT')
        l.energy, l.color, l.shadow_soft_size = en, (1.0, 0.72, 0.42), 1.5
        lo = bpy.data.objects.new('luz_brecha', l)
        (bx, by), _ = polar(BRECHA_X, d_)
        lo.location = (bx, by, 12)
        bpy.context.scene.collection.objects.link(lo)
    (bx, by), _ = polar(BRECHA_X, -52)                               # o fundo da fenda: o claro da cidade do outro lado
    bpy.ops.mesh.primitive_plane_add(size=1, location=(bx, by, 16), rotation=(math.pi / 2, 0, a))
    fim = bpy.context.object
    fim.scale = (8, 26, 1)
    fim.data.materials.append(mat_cor('claro_cidade', (1.0, 0.78, 0.5), 1.0, emite=12.0))


def buracos(r, pedra):
    """Marcas das escavações na base: buracos (a junta escura aparece onde as pedras de baixo saíram) e pedra solta no chão."""
    tirar = []
    for i in range(140):
        tirar.append((r.uniform(-PEDRAS_X, PEDRAS_X), r.uniform(14, 40), r.uniform(10, 34)))
    import bmesh
    entulho = bpy.data.meshes.new('entulho')
    bm = bmesh.new()
    for bx, bw, bh in tirar:
        for i in range(int(bw * bh / 22)):                              # pedras soltas de verdade (antes eram placas chatas)
            s = r.uniform(0.35, 1.5)
            rr = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s)
            (x, y), _ = polar(bx + r.gauss(0, bw * 0.6), 4 + abs(r.gauss(0, 14)))
            sx, sy, sz = r.uniform(0.8, 1.3), r.uniform(0.8, 1.3), r.uniform(0.75, 1.0)
            for v in rr['verts']:
                j = r.uniform(0.85, 1.15)                                   # quina irregular
                v.co = V((v.co.x * sx * j + x, v.co.y * sy * j + y, v.co.z * sz * j + s * 0.55 + altura(x, y)))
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
    onda.inputs['Scale'].default_value = 0.22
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
    bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = 0.9, 0.9
    nt.links.new(alt.outputs[0], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    # cor: dourado com variação grande e grãos
    grao = _no(nt, 'ShaderNodeTexNoise')
    grao.inputs['Scale'].default_value = 2.5
    nt.links.new(tc.outputs['Object'], grao.inputs['Vector'])
    rmp = _no(nt, 'ShaderNodeValToRGB')
    rmp.color_ramp.elements[0].color = (0.42, 0.15, 0.025, 1)
    rmp.color_ramp.elements[1].color = (0.70, 0.33, 0.06, 1)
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


def altura(x, y):
    """Altura da areia [usuário, 22/12/2026: "Faça umas dunas pequenas"; "Não deixe nesse estilo liso"]: dunas pequenas de crista
    (1 a 2 m) em todo lugar, que somem rente ao muro; longe, as dunas grandes."""
    from mathutils import noise
    d = (V((x, y)) - CENTRO).length - RAIO
    if d < 0:
        return 0.0
    sobe = min(1.0, max(0.0, (d - 500) / 1800)) ** 1.5
    h = sobe * (90 * noise.noise(V((x * 0.00045, y * 0.0007, 0.3))) + 60 + 25 * noise.noise(V((x * 0.0013, y * 0.0013, 2.0))))
    crista = (1 - abs(noise.noise(V((x * 0.0065 + 0.37 * noise.noise(V((x * 0.002, y * 0.002, 9.0))), y * 0.011, 3.0))))) ** 2.2
    miuda = noise.noise(V((x * 0.02, y * 0.03, 5.0)))
    perto = min(1.0, max(0.0, (d - 15) / 90))                           # rente ao muro, chão pisado e plano
    return max(h, 0.0) + perto * (6.5 * crista + 1.4 * miuda)


def _grade(nome, cx, cy, lx, ly, nx, ny, desce=0.0):
    import bmesh
    me = bpy.data.meshes.new(nome)
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=nx, y_segments=ny, size=0.5)
    for v in bm.verts:
        x, y = cx + v.co.x * lx, cy + v.co.y * ly
        v.co = V((x, y, altura(x, y) - desce))
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def chao():
    """Areia: uma grade fina onde a câmera passa (as dunas pequenas aparecem de verdade) e uma grossa até o horizonte."""
    m = mat_areia()
    perto = _grade('areia_perto', 0, -1150, 2600, 2300, 520, 460)            # 5 studs por quadradinho
    longe = _grade('areia', CENTRO.x, CENTRO.y, 70000, 70000, 700, 700, desce=1.5)   # fica um pouco abaixo da fina, para não brigar
    for o in (perto, longe):
        o.data.materials.append(m)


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


# ---------------------------------------------------------------- o que cada um faz [usuário, 23/12/2026: "nas cenas que eles estão cavando,
# não deixe todos os monstros cavando na cena. coloque alguns levando as pedras também, outros só andando na cena"]

def _fcurvas(o):
    ad = o.animation_data
    if not ad or not ad.action:
        return []
    acao = ad.action
    if hasattr(acao, 'fcurves'):
        return list(acao.fcurves)
    out = []
    for cam in getattr(acao, 'layers', []):
        for st in cam.strips:
            for cb in st.channelbags:
                out += list(cb.fcurves)
    return out


def tira_chaves(objs, f0, f1):
    """Apaga as chaves entre f0 e f1 (para trocar um trecho da animação por outro)."""
    for o in objs:
        for fc in _fcurvas(o):
            for k in [k for k in fc.keyframe_points if f0 <= k.co.x <= f1][::-1]:
                fc.keyframe_points.remove(k)


def _ferros(J):
    return [o for o in bpy.data.objects if o.name.startswith(J['nome'] + '_ferro')]


def ponta_local(J, quadro):
    """Onde está a ponta da picareta no quadro dado, nas coordenadas da raiz do boneco (y negativo = para a frente)."""
    cena = bpy.context.scene
    cena.frame_set(quadro)
    bpy.context.view_layer.update()
    inv = J['raiz'].matrix_world.inverted()
    pts = [inv @ (o.matrix_world @ V(c)) for o in _ferros(J) for c in o.bound_box]
    return min(pts, key=lambda p: p.y) if pts else None


def poeira_picareta(J, bates, col=None, semente=1):
    """Na batida, sai da parede onde a picareta bate um jato de grãos de areia e lasquinhas de pedra, que caem."""
    if len(bates) < 2:
        return
    p = ponta_local(J, bates[1])
    if p is None:
        return
    r = random.Random(semente)
    po = bpy.data.materials.get('po_batida') or mat_cor('po_batida', (0.55, 0.40, 0.24), 1.0)
    lasca = bpy.data.materials.get('lasca_batida') or mat_cor('lasca_batida', (0.30, 0.25, 0.19), 0.9)
    raiz = J['raiz']
    for i in range(12):
        e_lasca = i >= 8
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.12 if e_lasca else 0.07)
        o = bpy.context.object
        o.name = f'{J["nome"]}_po{i}'
        o.data.materials.append(lasca if e_lasca else po)
        if col:
            for c in list(o.users_collection):
                c.objects.unlink(o)
            col.objects.link(o)
        o.parent = raiz
        o.matrix_parent_inverse.identity()
        sai = V((r.uniform(-0.9, 0.9), r.uniform(0.4, 1.3), r.uniform(0.1, 1.0))) * (2.2 if e_lasca else 1.4)
        cai = V((0, 0, -p.z + 0.05))
        for b in bates:
            for df, pos, esc in ((-1, p, 0.0), (0, p, 0.6), (5, p + sai * 0.7, 1.0), (10, p + sai + V((0, 0, -0.6)), 0.9),
                                 (16, p + sai * 1.15 + cai * (0.8 if e_lasca else 0.5), 0.0)):
                o.location, o.scale = pos, (esc,) * 3
                o.keyframe_insert('location', frame=b + df)
                o.keyframe_insert('scale', frame=b + df)


def tira_picareta(J):
    for o in [o for o in bpy.data.objects if o.name.startswith(J['nome'] + '_cabo') or o.name.startswith(J['nome'] + '_ferro')]:
        bpy.data.objects.remove(o)


def anima_anda(J, fase=0, passo=28, ate=520, carrega=False):
    """Andar: pernas e braços alternando, o corpo sobe um pouco a cada passo. Carregando: braços para a frente segurando a pedra."""
    for n in ('quadril_d', 'quadril_e', 'ombro_d', 'ombro_e', 'tronco'):
        J[n].rotation_mode = 'XYZ'
    tr = J['tronco']
    z0 = tr.location.z
    for c in range(-1, ate // passo + 2):
        f0 = c * passo + fase
        for df, s in ((0, 1), (passo // 2, -1)):
            J['quadril_d'].rotation_euler.x = math.radians(24 * s)
            J['quadril_e'].rotation_euler.x = math.radians(-24 * s)
            J['quadril_d'].keyframe_insert('rotation_euler', index=0, frame=f0 + df)
            J['quadril_e'].keyframe_insert('rotation_euler', index=0, frame=f0 + df)
            for l, sl in (('d', -1), ('e', 1)):
                J['ombro_' + l].rotation_euler.x = math.radians(-76 + 3 * s) if carrega else math.radians(20 * s * sl)
                J['ombro_' + l].keyframe_insert('rotation_euler', index=0, frame=f0 + df)
        for df, dz in ((0, 0.0), (passo // 4, 0.14), (passo // 2, 0.0), (3 * passo // 4, 0.14)):
            tr.location.z = z0 + dz
            tr.keyframe_insert('location', index=2, frame=f0 + df)
        tr.rotation_euler.x = math.radians(6 if carrega else 3)              # inclinado para a frente (o peso)
    tr.keyframe_insert('rotation_euler', index=0, frame=0)
    if carrega:
        pedra = bpy.data.materials.get('pedra_natural') or mat_cor('pedra_carregada', (0.42, 0.36, 0.28), 0.9)
        bpy.context.view_layer.update()
        base = J['raiz'].matrix_world.translation
        o = caixa(J['nome'] + '_pedra', (2.1, 1.3, 1.3), base + V((0, -1.9, 2.9)), pedra, None, (0.1, 0.05, 0.12))
        o.parent = tr
        o.matrix_parent_inverse = tr.matrix_world.inverted()


def anima_parado(J, fase=0, ate=520):
    """Parado, apoiado na picareta (a ponta no chão), respirando e de cabeça baixa: cansado."""
    for n in ('ombro_d', 'ombro_e', 'tronco', 'pescoco'):
        J[n].rotation_mode = 'XYZ'
    J['ombro_d'].rotation_euler.x = math.radians(-14)
    J['ombro_e'].rotation_euler.x = math.radians(-22)
    J['pescoco'].rotation_euler.x = math.radians(10)
    for n in ('ombro_d', 'ombro_e', 'pescoco'):
        J[n].keyframe_insert('rotation_euler', index=0, frame=0)
    for c in range(-1, ate // 90 + 2):
        for df, a in ((0, 0.0), (45, 2.0)):
            J['tronco'].rotation_euler.x = math.radians(a)
            J['tronco'].keyframe_insert('rotation_euler', index=0, frame=c * 90 + fase + df)


# o elenco da horda [usuário, 22/12/2026: "vamos manter os mosntros estilo roblox, mas colocar zumbis e mumias"]: (nome, construtor, rosto, olhos, bate)
ELENCO = [
    ('mc_m1', lambda G, n: G.mumia(n, G.TONS[0], 1, (1.0, 1.0, 1.06), pega=150), 'mumia_olhar', 'vermelho', True),
    ('mc_m2', lambda G, n: G.mumia(n, G.TONS[1], 2, (1.1, 1.05, 1.12), pega=150), 'mumia_olhar', 'amarelo', True),
    ('mc_m3', lambda G, n: G.mumia(n, G.TONS[2], 3, (0.95, 1.0, 0.98), pega=150), 'mumia_olhar', 'vermelho', True),
    ('mc_z1', lambda G, n: G.zumbi(n, '#5b6b7a', '#3a3f48', '#7f9a7a', 4, pega=150), 'zumbi', 'castanho', True),
    ('mc_z2', lambda G, n: G.zumbi(n, '#7a6a52', '#2f3a4a', '#8aa088', 5, (1.05, 1.0, 1.03), pega=150), 'zumbi', 'castanho', True),
    ('mc_z3', lambda G, n: G.zumbi(n, '#6b3a3a', '#3b3b30', '#7c967a', 7, pega=150), 'zumbi', 'castanho', True),
]
GIGANTES = [
    ('mc_gm', lambda G, n: G.gigante(n, 'mumia', 9, 'mao', pega=150), 'mumia_olhar', 'amarelo', True),
    ('mc_gz', lambda G, n: G.gigante(n, 'zumbi', 6, 'costas'), 'zumbi', 'castanho', False),
]
ALTURA_COMUM = 6.07 / 5.3                                   # 1,70 m (1 stud = 0,28 m); o boneco mede uns 5,3 studs


def molde_completo(k, item, pasta, modo='cava'):
    """Um boneco do elenco como molde da multidão: rosto desenhado uma vez e o que ele faz (`modo`): 'cava' (encostado na parede, a
    picareta bate na pedra e solta pó), 'parado' (apoiado na picareta), 'anda' (sem picareta) ou 'carrega' (levando uma pedra)."""
    import gente16 as G16
    rv = G16.rv
    nome0, faz, cara, olhos, bate = item
    nome = f'{nome0}_{modo}'
    antes = set(bpy.data.objects)
    J = faz(G16, nome)
    rv.modelo('classico', 'classica')
    rv.R.cor_dos_olhos(olhos)
    arq = os.path.join(pasta, f'{nome}_0001.png')
    rv.desenhar(rv.POSES[cara], 0).resize((640, 640)).save(arq)
    rv.aplicar(J, pasta, nome, 1)
    for n in J['cabeca'].data.materials[0].node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image.source = 'FILE'
    col = bpy.data.collections.new(f'molde_{nome}')
    bpy.context.scene.collection.children.link(col)
    fase = (k * BATIDA * 5) // 12
    if modo == 'cava' and bate:
        bates = G16.anima_cava(J, fase, BATIDA)
        poeira_picareta(J, bates, None, k)
    elif modo in ('anda', 'carrega'):
        tira_picareta(J)
        anima_anda(J, fase=k * 7, carrega=(modo == 'carrega'))
    else:
        anima_parado(J, fase=k * 23)
    for o in set(bpy.data.objects) - antes:
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)
    bpy.context.view_layer.layer_collection.children[col.name].exclude = True
    return col


ALCANCE = 4.6                                               # da raiz do boneco até a ponta da picareta na batida (medido: 4,08 x 1,145)
FILA_D = ALCANCE - 1.7                                      # a face do muro fica em d = -1 a -3: a fila que cava fica aqui


# versões simples de longe [usuário, 22/12/2026: "De longe use modelos ruins para não pesar o render que tenham so o corpo no formato
# correto [...] quando for aproximando coloque os detalhes"]: blocos com as cores certas, sem rosto, cabelo de mechas nem faixas soltas.
# (cabeça, tronco, braço, perna, extra): extra = 'chifre' (múmia) ou 'cabelo' (zumbi)
SIMPLES = [('#cfc3a6', '#d8ccb0', '#cfc3a6', '#c4b796', 'chifre'), ('#c6bdaa', '#cfc6b4', '#c6bdaa', '#bbb19c', 'chifre'),
           ('#cdbd94', '#d9c9a0', '#cdbd94', '#c0ad80', 'chifre'), ('#7f9a7a', '#5b6b7a', '#7f9a7a', '#3a3f48', 'cabelo'),
           ('#8aa088', '#7a6a52', '#8aa088', '#2f3a4a', 'cabelo'), ('#7c967a', '#6b3a3a', '#7c967a', '#3b3b30', 'cabelo')]
SIMPLES_G = [('#cdbd94', '#d9c9a0', '#cdbd94', '#c0ad80', 'chifre'), ('#7a9474', '#4b5a3c', '#7a9474', '#2e3238', 'cabelo')]


def _hex(h):
    return tuple(((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (1, 3, 5))


def molde_simples(k, cores, gigante=False, bate=True):
    import bmesh
    cab, tro, bra, per, extra = cores
    col = bpy.data.collections.new(f'simples{k}{"g" if gigante else ""}')
    bpy.context.scene.collection.children.link(col)
    mats = [mat_cor(f's{k}{gigante}_{i}', _hex(c), 0.9) for i, c in enumerate((cab, tro, bra, per))] + [mat_cor('s_escuro', (0.02, 0.02, 0.02), 0.9)]
    g = 1.25 if gigante else 1.0                                        # gigante: braços e ombros mais grossos

    def malha(nome, partes):
        bm = bmesh.new()
        for t, c, mi in partes:
            r_ = bmesh.ops.create_cube(bm, size=1.0)
            for v in r_['verts']:
                v.co = V((c[0] + v.co.x * t[0], c[1] + v.co.y * t[1], c[2] + v.co.z * t[2]))
            for f in {f for v in r_['verts'] for f in v.link_faces}:
                f.material_index = mi
        me = bpy.data.meshes.new(nome)
        bm.to_mesh(me)
        bm.free()
        for m in mats:
            me.materials.append(m)
        o = bpy.data.objects.new(nome, me)
        col.objects.link(o)
        return o
    partes = [((2, 1, 2), (0, 0, 3), 1), ((1, 1, 2), (-0.5, 0, 1), 3), ((1, 1, 2), (0.5, 0, 1), 3), ((g, g, 2), (1.5, 0, 3), 2),
              ((1.2, 1.2, 1.2), (0, 0, 4.6), 0)]
    if extra == 'cabelo':
        partes.append(((1.3, 1.3, 0.45), (0, 0.05, 5.25), 4))
    else:
        for sx in (-1, 1):
            partes += [((0.7, 0.3, 0.3), (sx * 0.9, 0, 4.9), 0), ((0.3, 0.3, 0.6), (sx * 1.15, 0, 5.3), 0)]
    malha(f's{k}_corpo', partes)
    om = bpy.data.objects.new(f's{k}_ombro', None)
    col.objects.link(om)
    om.location = (-1.5, 0, 3.9)
    braco = malha(f's{k}_braco', [((g, g, 2), (-1.5, 0, 3), 2)])
    braco.parent = om
    braco.matrix_parent_inverse = om.matrix_world.inverted()
    if bate:
        e = 1.7 if gigante else 1.0
        for nome, t, c in (('cabo', (0.16 * e, 0.16 * e, 3.0 * e), (-1.5, -1.1 * e, 2.15)), ('ferro', (0.18 * e, 0.2 * e, 1.6 * e), (-1.5, -2.5 * e, 2.15))):
            o = caixa(f's{k}_{nome}', t, c, bpy.data.materials.get('cabo') if nome == 'cabo' else bpy.data.materials.get('ferro'), col,
                      (math.radians(90), 0, 0) if nome == 'cabo' else (0, 0, 0))
            o.parent = om
            o.matrix_parent_inverse = om.matrix_world.inverted()
        fase = (k * BATIDA * 5) // 12
        om.rotation_mode = 'XYZ'
        for ciclo in range(-1, 40):
            f0 = ciclo * BATIDA + fase
            for df, ang in ((0, -60), (int(BATIDA * 0.62), -175), (int(BATIDA * 0.8), -178), (BATIDA, -60)):
                om.rotation_euler.x = math.radians(ang)
                om.keyframe_insert('rotation_euler', index=0, frame=f0 + df)
    if gigante:
        for o in col.objects:
            if o.parent is None:
                o.scale = (2.45, 2.4, 2.35)
        om.location = V((-1.5 * 2.45, 0, 3.9 * 2.35))
    bpy.context.view_layer.layer_collection.children[col.name].exclude = True
    return col


PERTO = 240                                                 # a menos disso do fim do caminho da câmera ou de uma vista, boneco completo


def _perto(p, pontos):
    return any((V((p[0], p[1], 0)) - V((c.x, c.y, 0))).length < PERTO for c in pontos)


def _seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-9)))
    return (a + ab * t - p).length


ANDA_QUADROS = 230                                          # os que andam: o caminho cobre a cena mais longa (cena 1: 190 quadros)


def multidao(r, moldes, gigantes, n=9000, simples=None, simples_g=None):
    """moldes / simples: dicionários modo -> lista de coleções ('cava', 'parado', 'anda', 'carrega'; os simples só 'cava' e 'parado').
    Uma fila encostada na parede cava; atrás dela uns levam pedras para longe do muro, outros andam, e o resto da horda espera parado."""
    alvo = bpy.data.collections.new('multidao')
    bpy.context.scene.collection.children.link(alvo)
    cams = [V(v[0]) for v in VISTAS.values()] + [V(a).lerp(V(b), t / 8) for (_, a, _, _), (_, b, _, _) in zip(CENA1, CENA1[1:]) for t in range(9)]
    for ch in (c_ for c_ in CENAS.values() if c_):
        cams += [V(c[1]) for c in ch]
    pontos_perto = [V(v[0]) for v in VISTAS.values()] + [V(CENA1[0][1]), V(CENA1[1][1])] + \
        [V(a).lerp(V(b), t / 8) for (_, a, _, _), (_, b, _, _) in zip(CENA1[3:], CENA1[4:]) for t in range(9)]
    conta = {'completos': 0, 'simples': 0, 'fila': 0, 'andam': 0, 'carregam': 0}

    def livre(x, d):
        p = polar(x, d)[0]
        if os.environ.get('S16_KROMO') and (V(p) - V(KROMO_POS)).length < 13:
            return False
        if abs(x - BRECHA_X) < 30 and d < 140 or (V(p) - V(VISTAS['8-brecha'][0][:2])).length < 18:
            return False                                            # o caminho até a brecha fica livre
        return not any(abs(x - tx) < 70 and d < 60 for tx in TORRES)

    def longe_da_camera(x, d, folga=14):
        q = V((*polar(x, d)[0], 0))
        return all((q - V((c.x, c.y, 0))).length >= folga for c in cams)

    def molde(p, modo, gig=False):
        perto = _perto(p, pontos_perto)
        if gig:
            return r.choice(gigantes if (perto or not simples_g) else simples_g), perto
        if perto or simples is None:
            return r.choice(moldes[modo]), perto
        return r.choice(simples['cava' if modo == 'cava' else 'parado']), perto

    itens = []                                                       # (x, d, giro, modo, gigante, direção ou None)
    # 1) a fila que cava, encostada na parede
    x = -1800.0
    while x < 1800:
        x += r.uniform(4.3, 5.6)
        d = FILA_D + r.uniform(-0.2, 0.2)
        if livre(x, d) and longe_da_camera(x, d, 6):
            itens.append((x, d, r.uniform(-0.06, 0.06), 'cava', False, None))
    # 2) a horda que espera atrás (as mesmas manchas de antes)
    tras = []
    for i in range(n):
        xx = r.uniform(-1800, 1800) if r.random() < 0.85 else r.uniform(-4000, 4000)
        d = 28 + abs(r.gauss(0, 1)) * 180 if r.random() < 0.8 else r.uniform(60, 1600)
        tras.append((xx, d))
    for i in range(7000):                                            # a mancha da horda à esquerda da vista de cima
        tras.append((r.gauss(-650, 230), 26 + abs(r.gauss(0, 1)) * 260))
    for i in range(9000):                                            # a horda que a cena 1 atravessa
        tras.append((r.uniform(-900, 900), 26 + 1600 * r.random() ** 1.6))
    for xx, d in tras:
        if livre(xx, d) and longe_da_camera(xx, d, 14):
            itens.append((xx, d, r.uniform(-0.8, 0.8), 'parado', r.random() < 0.05, None))
    # 3) os que levam pedras (do pé do muro para longe) e os que andam, só perto das câmeras (de longe ninguém veria)
    movem = []
    for i in range(1400):
        xx, d = r.uniform(-1000, 1000), r.uniform(8, 120)
        if not (livre(xx, d) and _perto(polar(xx, d)[0], pontos_perto) and longe_da_camera(xx, d, 10)):
            continue
        a = xx / RAIO
        fora, lado = V((math.sin(a), -math.cos(a))), V((math.cos(a), math.sin(a)))
        if r.random() < 0.55:
            modo, dirv, vel = 'carrega', (fora + lado * r.uniform(-0.35, 0.35)).normalized(), 0.085
        else:
            modo, dirv, vel = 'anda', (lado * r.choice((-1, 1)) + fora * r.uniform(-0.4, 0.4)).normalized(), 0.11
        p0 = V(polar(xx, d)[0])
        movem.append((xx, d, modo, dirv, vel, p0, p0 + dirv * vel * ANDA_QUADROS))
    # quem anda não atravessa ninguém: tira os parados do caminho e os que andam passam longe das câmeras
    movem = [m for m in movem if all(_seg_dist(V((c.x, c.y)), m[5], m[6]) > 9 for c in cams)]
    grade = {}
    for m in movem:
        for t in range(0, 11):
            q = m[5].lerp(m[6], t / 10)
            grade.setdefault((int(q.x // 10), int(q.y // 10)), []).append(m)
    filtrado = []
    for it in itens:
        if it[3] == 'cava':
            filtrado.append(it)
            continue
        q = V(polar(it[0], it[1])[0])
        perto_de = grade.get((int(q.x // 10), int(q.y // 10)), [])
        if all(_seg_dist(q, m[5], m[6]) > 3.2 for m in perto_de):
            filtrado.append(it)
    itens = filtrado
    for xx, d, modo, dirv, vel, p0, p1 in movem:
        itens.append((xx, d, 0.0, modo, False, (dirv, vel)))
    for xx, d, giro, modo, gig, anda in itens:
        e = bpy.data.objects.new('mumia', None)
        (px, py), ang = polar(xx, d)
        col, perto = molde((px, py), modo, gig)
        e.instance_type, e.instance_collection = 'COLLECTION', col
        conta['completos' if perto else 'simples'] += 1
        s = r.uniform(0.95, 1.06) * ALTURA_COMUM
        e.scale = (s, s, s)
        if anda:
            dirv, vel = anda
            e.rotation_euler.z = math.atan2(dirv.x, -dirv.y)
            for f in range(-10, ANDA_QUADROS + 11, 20):
                q = V((px, py)) + dirv * vel * f
                e.location = (q.x, q.y, altura(q.x, q.y) - 0.3)
                e.keyframe_insert('location', frame=f)
            for fc in _fcurvas(e):
                for k in fc.keyframe_points:
                    k.interpolation = 'LINEAR'
            conta['carregam' if modo == 'carrega' else 'andam'] += 1
        else:
            e.location = (px, py, altura(px, py) - 0.3)
            e.rotation_euler.z = math.pi + ang + giro                # de frente para o muro
            if modo == 'cava':
                conta['fila'] += 1
        alvo.objects.link(e)
    e = bpy.data.objects.new('gigante_inicio', None)                # o zumbi gigante do começo da cena 1 (completo)
    e.instance_type, e.instance_collection = 'COLLECTION', gigantes[1]
    e.location = (*GIGANTE_INICIO, altura(*GIGANTE_INICIO) - 0.3)
    e.rotation_euler.z = math.pi - 1.15                            # de perfil para a câmera
    e.scale = (ALTURA_COMUM,) * 3
    alvo.objects.link(e)
    e = bpy.data.objects.new('gigante_perto', None)                 # o gigante do fim da cena 1
    e.instance_type, e.instance_collection = 'COLLECTION', gigantes[0]
    e.location = (*GIGANTE_PERTO, altura(*GIGANTE_PERTO) - 0.3)
    e.rotation_euler.z = math.pi - 0.25
    e.scale = (ALTURA_COMUM,) * 3
    alvo.objects.link(e)
    print('multidão', conta, flush=True)
    return alvo


# ---------------------------------------------------------------- a cidade do outro lado

def mat_adobe():
    """Barro/reboco de cidade de deserto: cada casa num tom (areia, ocre, terracota, branco gasto), com manchas e relevo leve."""
    m = bpy.data.materials.new('adobe')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    info = _no(nt, 'ShaderNodeObjectInfo')
    tom = _no(nt, 'ShaderNodeValToRGB')
    el = tom.color_ramp.elements
    el[0].color, el[0].position = (0.62, 0.42, 0.24, 1), 0.0
    el[1].color, el[1].position = (0.86, 0.74, 0.56, 1), 1.0
    for pos, cor in ((0.35, (0.55, 0.28, 0.14, 1)), (0.7, (0.80, 0.58, 0.36, 1))):
        e = el.new(pos)
        e.color = cor
    nt.links.new(info.outputs['Random'], tom.inputs['Fac'])
    tc, ru = _no(nt, 'ShaderNodeTexCoord'), _no(nt, 'ShaderNodeTexNoise')
    ru.inputs['Scale'].default_value = 0.15
    nt.links.new(tc.outputs['Object'], ru.inputs['Vector'])
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 0.35
    nt.links.new(tom.outputs['Color'], mx.inputs[6])
    nt.links.new(ru.outputs['Color'], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.95
    return m


def _molde_casa(nome, w, d, h, cupula, torre, mats):
    """Casa de deserto em uma malha: caixa, mureta no teto, janelinhas escuras, às vezes cúpula ou torre."""
    import bmesh
    bm = bmesh.new()

    def bloco(c, t, mi):
        r = bmesh.ops.create_cube(bm, size=1.0)
        for v in r['verts']:
            v.co = V((c[0] + v.co.x * t[0], c[1] + v.co.y * t[1], c[2] + v.co.z * t[2]))
        for f in {f for v in r['verts'] for f in v.link_faces}:
            f.material_index = mi
    bloco((0, 0, h / 2), (w, d, h), 0)
    for sx, sy, tw, td in ((0, d / 2, w, 1), (0, -d / 2, w, 1), (w / 2, 0, 1, d), (-w / 2, 0, 1, d)):   # mureta do terraço
        bloco((sx, sy, h + 1.2), (tw, td, 2.4), 0)
    andares = max(1, int(h / 14))
    for k in range(andares):                                             # janelinhas escuras na frente e atrás
        for i in range(max(1, int(w / 12))):
            x = -w / 2 + (i + 0.5) * w / max(1, int(w / 12))
            for y in (-d / 2 - 0.2, d / 2 + 0.2):
                bloco((x, y, 7 + k * 14), (3, 0.6, 4.5), 1)
    if cupula:
        r = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=min(w, d) * 0.32)
        for v in r['verts']:
            v.co.z = max(v.co.z, 0) * 1.15 + h
        for f in {f for v in r['verts'] for f in v.link_faces}:
            f.material_index = 2
    if torre:
        bloco((w * 0.3, d * 0.2, h + 14), (5, 5, 28), 0)
        r = bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=6, radius=3.4)
        for v in r['verts']:
            v.co = V((v.co.x + w * 0.3, v.co.y + d * 0.2, max(v.co.z, 0) * 1.4 + h + 28))
        for f in {f for v in r['verts'] for f in v.link_faces}:
            f.material_index = 2
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    return me


def cidade(r):
    """A cidade falsa do lado de dentro [usuário, 22/12/2026: "do outro lado do muro, faça uma cidade falsa. nem coloque muitos detalhes.
    é só para prencher. use uma cidade estilo deserto"]: 10 moldes de casa repetidos (malha compartilhada), mais altos no meio."""
    mats = [mat_adobe(), mat_cor('janela_escura', (0.03, 0.025, 0.02), 1.0), mat_cor('cupula', (0.78, 0.62, 0.36), 0.5)]
    moldes = [_molde_casa(f'casa_deserto{k}', r.uniform(24, 46), r.uniform(22, 40), r.choice((14, 28, 28, 42)), k % 4 == 1, k % 5 == 3, mats) for k in range(10)]
    col = bpy.data.collections.new('cidade')
    bpy.context.scene.collection.children.link(col)
    n = 0
    y = ESPESSURA / 2 + 60
    while y < CENTRO.y + RAIO:
        x = -RAIO + r.uniform(0, 30)
        while x < RAIO:
            if r.random() < 0.88 and (V((x, y)) - CENTRO).length < RAIO - ESPESSURA - 70:
                o = bpy.data.objects.new('casa', r.choice(moldes))
                meio = max(0.0, 1 - (V((x, y)) - CENTRO).length / RAIO)
                s = r.uniform(0.9, 1.15)
                o.location = (x + r.uniform(-6, 6), y + r.uniform(-6, 6), 0)
                o.rotation_euler.z = r.choice((0, math.pi / 2, math.pi, -math.pi / 2)) + r.uniform(-0.05, 0.05)
                o.scale = (s, s, s * (1 + meio * r.uniform(0, 1.6)))
                col.objects.link(o)
                n += 1
            x += r.uniform(46, 62)
        y += r.uniform(48, 64)
    for k in range(7):                                                   # uns palácios com cúpula grande, para a silhueta
        o = bpy.data.objects.new('palacio', moldes[1])
        o.location = (*(CENTRO + V((r.uniform(-900, 900), r.uniform(-900, 900)))), 0)
        o.scale = (3.2, 3.2, 3.0)
        col.objects.link(o)
    print('casas', n, flush=True)


# ---------------------------------------------------------------- luz e câmera

def noite(cena):
    """A mesma cena de noite (P25): céu azul-escuro, a lua no lugar do sol, a poeira quase sumida; o brilho da cidade na fenda fica forte."""
    bg = cena.world.node_tree.nodes['Background']
    bg.inputs['Strength'].default_value = 0.12
    for n in cena.world.node_tree.nodes:
        if n.type == 'MIX':
            n.inputs[7].default_value = (0.35, 0.5, 1.0, 1)
    sol = bpy.data.objects['sol']
    sol.data.energy, sol.data.color = 0.9, (0.6, 0.72, 1.0)
    sol.rotation_euler = (math.radians(35), 0, math.radians(30))
    if 'poeira' in bpy.data.materials:
        for n in bpy.data.materials['poeira'].node_tree.nodes:
            if n.type == 'PRINCIPLED_VOLUME':
                n.inputs['Density'].default_value = 0.00002
    for o in bpy.data.objects:
        if o.name.startswith('luz_brecha'):
            o.data.energy *= 2.5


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
    sol.energy, sol.color, sol.angle = 4.2, (1.0, 0.86, 0.68), math.radians(1.5)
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
    '5-anel': ((-1400, -2600, 1900), (0, 2300, 0), 24),
    '6-kromo': ((-189, -114, 8.0), (-200, -96, 7.0), 30),
    '7-kromo-longe': ((-178, -140, 12), (-200, -96, 8), 26),
    '8-brecha': ((-505, -150, 9), (-520, -40, 14), 28),
    '9-brecha-perto': ((-513, -50, 7), (-517, -5, 9), 32),
}


# cena 1 [usuário, 22/12/2026]: "mostrar a horda [...] com a camera de longe, ai a camera vai chegando perto indo em direcao ao muro.
# Coloque umas [...] fortes no meio também [...] e depois vai aproximando para elas cavando a parede."  (quadro, posição, mira, lente)
CENA1 = [(1, (-58, -716, 2.5), (-24, -620, -4), 22),           # [usuário: "ela começa a sair de baixo. do lado de um zumbi gigante. ai ela sobe um pouco,
         (45, (-58, -706, 40), (-10, -300, 40), 22),          #  vai mostra a horda, o muro e depois ela já desse indo nos zumbis e mumias cavando a parede"]
         (95, (-40, -560, 150), (0, -40, 105), 24),
         (150, (-26, -220, 32), (10, FACE_Y - 20, 25), 26),
         (190, (-22, -118, 9), (6, FACE_Y - 8, 14), 28)]
GIGANTE_INICIO = (-47, -699)                               # o zumbi gigante do lado da câmera no começo
GIGANTE_PERTO = (14, FACE_Y - 46)                          # um gigante bem no fim do caminho da câmera


# plano do Kromo infiltrado [história do S16: "eu sou infiltrado nos monstros e fico vigiando eles o dia todo [...] aviso todo mundo de lá
# por um rádio"]: a câmera chega devagar nele, no meio dos monstros que cavam (4 s)
CENA_KROMO = [(1, (-176, -146, 10), (-200, -96, 7.5), 28),
              (120, (-189, -116, 7.6), (-200, -96, 7.0), 32)]
CENAS = {'cena1': None, 'kromo': CENA_KROMO,
         # planos do S16 (roteiros/s16-muro-dos-monstros/planos.md); (quadro, posição, mira, lente), z a partir da areia
         'cavando': [(1, (36, -100, 4.5), (18, -52, 9), 30), (44, (30, -94, 5.5), (16, -52, 9), 32)],                     # P02
         'kromo2': [(1, (-208, -103, 5.5), (-200, -96, 7), 26), (90, (-206, -106, 6), (-200, -96, 7), 28)],             # P04 (dentro do espaço livre do Kromo)
         'radio': [(1, (-196.5, -103.5, 8.4), (-200, -96, 7.6), 45), (179, (-194.5, -104.5, 8.0), (-200, -96, 7.5), 50)],  # P05
         'cavando2': [(1, (-120, -330, 22), (-20, -40, 40), 24), (107, (-70, -300, 18), (0, -40, 40), 24)],            # P09
         'gigante': [(1, (14, -138, 6), (14, -86, 16), 30), (88, (14, -118, 8), (14, -86, 18), 40)],                   # P11
         'fracos': [(1, (60, -420, 30), (0, -40, 30), 24), (73, (40, -400, 26), (0, -40, 30), 24)],                    # P15
         'fenda': [(1, (-505, -150, 9), (-520, -30, 12), 28), (162, (-514, -62, 7), (-517, -5, 9), 32)],               # P19
         'muro': [(1, (-300, -900, 60), (0, -40, 160), 22), (114, (-260, -860, 70), (0, -40, 170), 22)],               # P24
         'noite': [(1, (-511, -62, 6), (-517, -8, 6), 34), (61, (-514, -40, 5.5), (-517, -6, 5.5), 38)]}               # P25 (S16_NOITE + S16_KROMO)


def camera_cena1(cena, chaves=None):
    chaves = chaves or CENA1
    c = bpy.data.cameras.new('cam_cena1')
    c.clip_end = 40000
    o = bpy.data.objects.new('cam_cena1', c)
    cena.collection.objects.link(o)
    for f, pos, mira, lente in chaves:
        pos = (pos[0], pos[1], pos[2] + altura(pos[0], pos[1]))             # a altura é medida a partir da areia (as dunas não engolem a câmera)
        mira = (mira[0], mira[1], mira[2] + altura(mira[0], mira[1]))
        o.location = pos
        o.rotation_euler = (V(mira) - V(pos)).to_track_quat('-Z', 'Y').to_euler()
        c.lens = lente
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_euler', frame=f)
        c.keyframe_insert('lens', frame=f)
    cena.camera = o
    cena.frame_start, cena.frame_end = 1, chaves[-1][0]
    return o


KROMO_POS = (-200, -96)                                     # o Kromo no meio da horda, perto do muro


def kromo_infiltrado(pasta):
    """O Kromo no meio dos monstros falando escondido no rádio [história do S16]."""
    import gente16 as G16
    rv = G16.rv
    antes = set(bpy.data.objects)
    J = G16.B.kromo(nome='kromo')
    G16.radio(J)
    rv.modelo('classico', 'classica')
    rv.R.cor_dos_olhos('azul')
    arq = os.path.join(pasta, 'kromo_0001.png')
    rv.desenhar(rv.POSES['psiu'], 0).resize((640, 640)).save(arq)
    rv.aplicar(J, pasta, 'kromo', 1)
    for n in J['cabeca'].data.materials[0].node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image.source = 'FILE'
    if os.environ.get('S16_NOITE'):                                  # de noite, o Kromo está entrando de lado na fenda
        (px, py), a = polar(BRECHA_X, 1.2)
        J['raiz'].location = (px, py, altura(px, py))
        J['raiz'].scale = (ALTURA_COMUM,) * 3
        J['raiz'].rotation_euler.z = a + math.pi / 2 + 0.2
        G16.B  # noqa
        return J
    J['raiz'].location = (*KROMO_POS, altura(*KROMO_POS))
    J['raiz'].scale = (ALTURA_COMUM,) * 3
    J['raiz'].rotation_euler.z = 0.15                                # de três quartos para a câmera: rosto e rádio à mostra
    return J


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    r = random.Random(16)
    mp = mat_muro()
    muro(mp, r)
    buracos(r, mat_pedra())
    chao()
    cidade(r)
    ferro, cabo = mat_cor('ferro', (0.06, 0.06, 0.065), 0.45), mat_cor('cabo', (0.22, 0.12, 0.05), 0.7)
    tons = [(0.31, 0.26, 0.18), (0.27, 0.24, 0.19), (0.32, 0.25, 0.16), (0.29, 0.245, 0.18)]
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s16')
    os.makedirs(pasta, exist_ok=True)
    moldes = {'cava': [molde_completo(k, it, pasta, 'cava') for k, it in enumerate(ELENCO)],
              'parado': [molde_completo(k, it, pasta, 'parado') for k, it in enumerate(ELENCO)],
              'anda': [molde_completo(k, it, pasta, 'anda') for k, it in enumerate(ELENCO) if k in (0, 3, 4)],
              'carrega': [molde_completo(k, it, pasta, 'carrega') for k, it in enumerate(ELENCO) if k in (1, 2, 5)]}
    gigantes = [molde_completo(k + 3, it, pasta, 'parado') for k, it in enumerate(GIGANTES)]
    simples = {'cava': [molde_simples(k, c) for k, c in enumerate(SIMPLES)],
               'parado': [molde_simples(k + 10, c, bate=False) for k, c in enumerate(SIMPLES)]}
    simples_g = [molde_simples(k, c, True, bate=False) for k, c in enumerate(SIMPLES_G)]
    multidao(r, moldes, gigantes, simples=simples, simples_g=simples_g)
    if os.environ.get('S16_KROMO'):
        kromo_infiltrado(pasta)
    ceu(cena)
    if os.environ.get('S16_NOITE'):
        noite(cena)
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'GPU'
    cena.cycles.use_denoising = True
    cena.cycles.max_bounces, cena.cycles.volume_bounces = 6, 0
    cena.render.fps = QPS
    cena.view_settings.view_transform = 'AgX'
    cena.view_settings.look = 'AgX - Punchy'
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
    ap.add_argument('--cena1', action='store_true', help='renderiza a cena 1 em quadros q0001.png...')
    ap.add_argument('--cena', default='', help='outro plano com câmera andando: ' + ', '.join(CENAS))
    ap.add_argument('--quadros', default='', help='lista (1,60,120) ou faixa (1-90)')
    ap.add_argument('--salva', default='', help='guarda a cena montada neste .blend e sai (os testes abrem pronta, sem remontar)')
    ap.add_argument('--abre', default='', help='abre a cena já montada deste .blend em vez de montar')
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if a.abre:
        bpy.ops.wm.open_mainfile(filepath=a.abre)                   # a cena pronta: segundos em vez de minutos de processador
        cena = bpy.context.scene
        pref = bpy.context.preferences.addons['cycles'].preferences
        pref.compute_device_type = 'OPTIX'
        pref.get_devices()
        for d in pref.devices:
            d.use = d.type == 'OPTIX'
    else:
        cena = monta()
    if a.salva:
        if os.environ.get('S16_KROMO') is None:
            pass
        bpy.ops.file.pack_all()
        bpy.ops.wm.save_as_mainfile(filepath=a.salva, compress=False)
        print('CENA SALVA', a.salva, flush=True)
        sys.exit(0)
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    os.makedirs(a.saida, exist_ok=True)
    if a.cena1 or a.cena:
        chaves = CENAS.get(a.cena) if a.cena else None
        camera_cena1(cena, chaves)
        fim_ = (chaves or CENA1)[-1][0]
        if '-' in a.quadros:
            i, j = map(int, a.quadros.split('-'))
            lista = range(i, j + 1)
        else:
            lista = [int(x) for x in a.quadros.split(',')] if a.quadros else range(1, fim_ + 1)
        for f in lista:
            arq = os.path.join(a.saida, f'q{f:04d}.png')
            if os.path.exists(arq):
                continue
            cena.frame_set(f)
            cena.render.filepath = arq
            bpy.ops.render.render(write_still=True)
            print('OK', f, flush=True)
        sys.exit(0)
    cena.frame_set(a.quadro)
    for nome in a.vistas.split(','):
        camera(cena, *VISTAS[nome])
        cena.render.filepath = os.path.join(a.saida, nome + '.png')
        bpy.ops.render.render(write_still=True)
        print('FOTO', nome, flush=True)
