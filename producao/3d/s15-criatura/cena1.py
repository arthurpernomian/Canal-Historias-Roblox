"""S15, primeira cena (0 a 9,6 s), em um plano só [usuário: "A primeira cena vai ser um zoom out da criatura até chegar na cidade"].

0-2 s: os olhos dela, enormes e parados, com névoa passando. 2-6 s: a câmera voa para trás rente à água; aparece o rosto, depois o corpo do
tamanho de uma montanha, com água pela cintura. 6-9,6 s: passa por cima da ilha e para atrás do Kromo, na janela, com ela pequena no meio.
Cenário realista e cheio de detalhes [usuário: "realismo é principalmente para cenários e paisagens"; "Coloque detalhes nos cenários"];
ela gigante [usuário: "Ela precisa ser gigante"]: uns 300 m. Unidade = a do S11 (1 unidade ~ 0,28 m).

Uso: blender -b --python cena1.py -- PASTA [--res 720x1280] [--amostras 32] [--quadros 1,60,120 | --de 1 --ate 288]
"""
import math
import os
import random
import sys

import bpy
from mathutils import Matrix, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's11-rolo'), os.path.join(AQUI, '..', '..', 'testes', '2026-12-16-bonecos-blocos')]
import criatura_scp as CR
import ilha_s15 as ILHA  # noqa: E402  # noqa: E402
import mundo_grande as MG  # noqa: E402

V = Vector
QPS, ULTIMO = 30, 288
ALTURA = 1700                     # ~480 m
LONGE = 4800                      # onde ela fica, no mar
JANELA = None                     # o meio da janela do Kromo (a parede dá para o mar, +y); calculado em monta()
rnd = random.Random(15)
VILA = 'adf2e5a787804ffcaaa1ad6d541278d5'


def mat(nome, cor, rug=0.6, metal=0.0, emite=None, forca=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m['vestido'] = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    b.inputs['Metallic'].default_value = metal
    if emite:
        b.inputs['Emission Color'].default_value = (*emite, 1)
        b.inputs['Emission Strength'].default_value = forca
    return m


def madeira(nome, cor=(0.30, 0.19, 0.11), tabuas=6.0, giro=False):
    """Madeira de tábuas: veios (onda) e tábuas separadas por frestas escuras."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m['vestido'] = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (0.15, tabuas / 10, 0.15) if not giro else (tabuas / 10, 0.15, 0.15)
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    ve = nt.nodes.new('ShaderNodeTexWave')
    ve.inputs['Scale'].default_value, ve.inputs['Distortion'].default_value, ve.inputs['Detail'].default_value = 2.0, 6.0, 4.0
    nt.links.new(mp.outputs[0], ve.inputs['Vector'])
    br = nt.nodes.new('ShaderNodeTexBrick')
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Mortar Size'].default_value = 0.015
    br.inputs['Brick Width'].default_value, br.inputs['Row Height'].default_value = 4.0, 0.5
    nt.links.new(mp.outputs[0], br.inputs['Vector'])
    br.inputs['Color1'].default_value = (*cor, 1)
    br.inputs['Color2'].default_value = (cor[0] * 0.8, cor[1] * 0.8, cor[2] * 0.8, 1)
    br.inputs['Mortar'].default_value = (0.03, 0.02, 0.015, 1)
    mi = nt.nodes.new('ShaderNodeMix')
    mi.data_type, mi.blend_type = 'RGBA', 'MULTIPLY'
    mi.inputs['Factor'].default_value = 0.35
    nt.links.new(br.outputs['Color'], mi.inputs[6])
    nt.links.new(ve.outputs['Color'], mi.inputs[7])
    nt.links.new(mi.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.7
    bu = nt.nodes.new('ShaderNodeBump')
    bu.inputs['Strength'].default_value = 0.25
    nt.links.new(br.outputs['Fac'], bu.inputs['Height'])
    nt.links.new(bu.outputs[0], b.inputs['Normal'])
    return m


def caixa(nome, tam, pos, m, giro=0.0, chanfro=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos, rotation=(0, 0, giro))
    o = bpy.context.object
    o.name, o.scale = nome, tam
    if chanfro:
        bv = o.modifiers.new('chanfro', 'BEVEL')
        bv.width, bv.segments = chanfro, 2
    o.data.materials.append(m)
    o['vestido'] = True
    return o


def textura_pa(nome, chave, escala=1.0):
    """Material com as texturas do Poly Haven (cor, normal e rugosidade), projetadas de cima."""
    P = MG.PHM.replace('modelos', '')
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m['vestido'] = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (escala, escala, escala)
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    for suf, ent, cor in (('diff', 'Base Color', True), ('rough', 'Roughness', False), ('nor_gl', None, False)):
        t = nt.nodes.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(os.path.join(P, f'{chave}_{suf}_2k.jpg'))
        t.projection = 'BOX'
        t.projection_blend = 0.3
        if not cor:
            t.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs[0], t.inputs['Vector'])
        if ent:
            nt.links.new(t.outputs['Color'], b.inputs[ent])
        else:
            nm = nt.nodes.new('ShaderNodeNormalMap')
            nt.links.new(t.outputs['Color'], nm.inputs['Color'])
            nt.links.new(nm.outputs[0], b.inputs['Normal'])
    return m


# ---------------------------------------------------------------- céu, luz e névoa (dia nublado, frio, cinza-azulado)

def ceu(cena):
    w = bpy.data.worlds.new('ceu_s15')
    cena.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    en = nt.nodes.new('ShaderNodeTexEnvironment')
    en.image = bpy.data.images.load(os.path.join(MG.PHM.replace('modelos', ''), 'kloofendal_48d_partly_cloudy_puresky_4k.hdr'))
    hs = nt.nodes.new('ShaderNodeHueSaturation')                        # o céu ensolarado vira nublado e frio
    hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = 0.25, 0.42
    nt.links.new(en.outputs['Color'], hs.inputs['Color'])
    mi = nt.nodes.new('ShaderNodeMix')
    mi.data_type, mi.blend_type = 'RGBA', 'MULTIPLY'
    mi.inputs['Factor'].default_value = 1.0
    mi.inputs[7].default_value = (0.55, 0.80, 0.74, 1)                  # verde-azulado, misterioso [usuário, 22/12/2026]
    nt.links.new(hs.outputs[0], mi.inputs[6])
    nt.links.new(mi.outputs[2], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 0.9
    sol = bpy.data.lights.new('sol_s15', 'SUN')
    sol.energy, sol.color, sol.angle = 1.2, (0.75, 0.95, 0.9), math.radians(12)
    o = bpy.data.objects.new('sol_s15', sol)
    cena.collection.objects.link(o)
    o.rotation_euler = (math.radians(58), 0, math.radians(200))       # luz de trás dela, rasante


def nevoa(cena):
    # névoa geral: a do S11 tinha o topo reto (aparecia uma faixa no céu); aqui a caixa é alta e a névoa some aos poucos subindo
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 4500))
    ar = bpy.context.object
    ar.name, ar.scale = 'nevoa_s15', (170000, 170000, 10000)
    ma = bpy.data.materials.new('nevoa_s15')
    ma.use_nodes, ma['vestido'] = True, True
    at = ma.node_tree
    for n in [n for n in at.nodes if n.type == 'BSDF_PRINCIPLED']:
        at.nodes.remove(n)
    va = at.nodes.new('ShaderNodeVolumePrincipled')
    va.inputs['Color'].default_value = (0.48, 0.64, 0.60, 1)
    va.inputs['Anisotropy'].default_value = 0.5
    ta = at.nodes.new('ShaderNodeTexCoord')
    za = at.nodes.new('ShaderNodeSeparateXYZ')
    at.links.new(ta.outputs['Object'], za.inputs[0])
    fa = at.nodes.new('ShaderNodeMapRange')                            # cheia até uns 3000 de altura, zero antes do topo (9500)
    fa.interpolation_type = 'SMOOTHERSTEP'
    at.links.new(za.outputs['Z'], fa.inputs[0])
    fa.inputs[1].default_value, fa.inputs[2].default_value = (3000 - 4500) / 10000, (8000 - 4500) / 10000
    fa.inputs[3].default_value, fa.inputs[4].default_value = 0.00009, 0.0
    at.links.new(fa.outputs[0], va.inputs['Density'])
    at.links.new(va.outputs['Volume'], next(n for n in at.nodes if n.type == 'OUTPUT_MATERIAL').inputs['Volume'])
    ar.data.materials.append(ma)
    ar.visible_shadow = False
    # névoa baixa sobre a água
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1000))
    cx = bpy.context.object
    cx.name, cx.scale = 'nevoa_baixa', (90000, 90000, 2000)       # a borda fica depois do horizonte; o topo some aos poucos
    m = bpy.data.materials.new('nevoa_baixa')
    m.use_nodes = True
    m['vestido'] = True
    nt = m.node_tree
    for n in [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED']:
        nt.nodes.remove(n)
    v = nt.nodes.new('ShaderNodeVolumePrincipled')
    v.inputs['Color'].default_value = (0.55, 0.70, 0.66, 1)
    ns = nt.nodes.new('ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 0.0006, 3
    tc = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    gz = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], gz.inputs[0])
    alto = nt.nodes.new('ShaderNodeMapRange')                          # mais densa rente à água
    nt.links.new(gz.outputs['Z'], alto.inputs[0])
    alto.inputs[1].default_value, alto.inputs[2].default_value, alto.inputs[3].default_value, alto.inputs[4].default_value = -0.5, -0.42, 0.0009, 0.0
    alto.interpolation_type = 'SMOOTHERSTEP'
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    nt.links.new(ns.outputs['Fac'], mul.inputs[0])
    nt.links.new(alto.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], v.inputs['Density'])
    nt.links.new(v.outputs['Volume'], next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL').inputs['Volume'])
    cx.data.materials.append(m)
    cx.visible_shadow = False


def nevoa_no_rosto(centro, raio):
    """Um véu de névoa que passa na frente dos olhos dela no começo (a textura anda de lado)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=centro + V((0, -raio * 2.2, 0)))
    cx = bpy.context.object
    cx.name, cx.scale = 'veu', (raio * 9, raio * 2.5, raio * 4)
    m = bpy.data.materials.new('veu')
    m.use_nodes = True
    m['vestido'] = True
    nt = m.node_tree
    for n in [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED']:
        nt.nodes.remove(n)
    v = nt.nodes.new('ShaderNodeVolumePrincipled')
    v.inputs['Color'].default_value = (0.8, 0.84, 0.88, 1)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    mp.inputs['Location'].default_value = (0, 0, 0)
    mp.inputs['Location'].keyframe_insert('default_value', frame=1)
    mp.inputs['Location'].default_value = (1.6, 0, 0.1)
    mp.inputs['Location'].keyframe_insert('default_value', frame=ULTIMO)
    ns = nt.nodes.new('ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 2.2, 4
    nt.links.new(mp.outputs[0], ns.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeMapRange')
    nt.links.new(ns.outputs['Fac'], rp.inputs[0])
    rp.inputs[1].default_value, rp.inputs[2].default_value, rp.inputs[3].default_value, rp.inputs[4].default_value = 0.45, 0.75, 0.0, 0.04 / raio
    gr = nt.nodes.new('ShaderNodeTexGradient')                         # some aos poucos nas bordas da caixa (sem faixa reta)
    gr.gradient_type = 'SPHERICAL'
    mp2 = nt.nodes.new('ShaderNodeMapping')
    mp2.inputs['Scale'].default_value = (2.0, 2.0, 2.0)
    nt.links.new(tc.outputs['Object'], mp2.inputs[0])
    nt.links.new(mp2.outputs[0], gr.inputs['Vector'])
    mu = nt.nodes.new('ShaderNodeMath')
    mu.operation = 'MULTIPLY'
    nt.links.new(rp.outputs[0], mu.inputs[0])
    nt.links.new(gr.outputs['Fac'], mu.inputs[1])
    nt.links.new(mu.outputs[0], v.inputs['Density'])
    nt.links.new(v.outputs['Volume'], next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL').inputs['Volume'])
    cx.data.materials.append(m)
    cx.visible_shadow = False


# ---------------------------------------------------------------- ela, gigante no mar

def gigante():
    qual = os.environ.get('S15_CRIATURA', 'vale')                      # S15 v2: o gigante no vale da estranheza [usuário, 24/12/2026]
    if qual in ('vale', 'ciclope'):
        import importlib
        md = importlib.import_module(qual)
        CR.espasmos, CR.olhar_para = md.espasmos, md.olhar_para
        return md.gigante(ALTURA, LONGE)
    antes = set(bpy.data.objects)
    CR.criar('mulher')
    novos = [o for o in bpy.data.objects if o not in antes]
    bpy.context.view_layer.update()
    raiz = bpy.data.objects.new('gigante', None)
    bpy.context.scene.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            mw = o.matrix_world.copy()
            o.parent = raiz
            o.matrix_world = mw
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in novos:
        if o.type == 'MESH':
            e = o.evaluated_get(dg)
            me = e.to_mesh()
            pts += [e.matrix_world @ me.vertices[i].co for i in range(0, len(me.vertices), 7)]
            e.to_mesh_clear()
    zmin, zmax = min(p.z for p in pts), max(p.z for p in pts)
    cx, cy = sum(p.x for p in pts) / len(pts), sum(p.y for p in pts) / len(pts)
    s = ALTURA / (zmax - zmin)
    arm = next(o for o in novos if o.type == 'ARMATURE')
    quadril = (arm.matrix_world @ arm.pose.bones['Hips_04'].head).z
    cab = arm.matrix_world @ arm.pose.bones['head_065'].head
    raiz.scale = (s, s, s)
    raiz.location = (-cx * s, LONGE - cy * s, -(quadril - zmin) * s * 1.0 - zmin * s + 0.0)  # a água bate na cintura
    bpy.context.view_layer.update()
    cabeca = raiz.matrix_world @ (cab + V((0, -0.0, 0.04)))
    return raiz, cabeca, s


# ---------------------------------------------------------------- a ilha (vila de pescadores, realista e cheia de detalhes)

def _peca_vila(col, nome):
    return next(o for o in col.all_objects if o.name.startswith(nome) and o.type == 'MESH')


def coloca(obj, pos, giro, altura):
    """Uma cópia do objeto, em pé no chão `pos`, girada e com a altura pedida."""
    o = obj.copy()
    bpy.context.scene.collection.objects.link(o)
    mw = obj.matrix_world.copy()
    o.parent = None
    R = mw.to_3x3().normalized().to_4x4()
    bb = [mw @ V(c) for c in obj.bound_box]
    h = max(p.z for p in bb) - min(p.z for p in bb)
    k = altura / max(h, 1e-6)
    base = V(((max(p.x for p in bb) + min(p.x for p in bb)) / 2, (max(p.y for p in bb) + min(p.y for p in bb)) / 2, min(p.z for p in bb)))
    loc = (mw.translation - base) * k
    o.matrix_world = Matrix.Translation(V(pos)) @ Matrix.Rotation(giro, 4, 'Z') @ Matrix.Translation(loc) @ Matrix.Scale(k, 4) @ R
    o['vestido'] = True
    return o


def chao(x, y):
    """Altura do chão da ilha: morro baixo, descendo até a beira (y = 520 é a beira do mar)."""
    d = math.hypot(x / 1.6, (y + 300) / 1.0)
    return max(-6.0, 26 * (1 - (d / 820) ** 2.2)) + 2.0 * math.sin(x * 0.02) * math.cos(y * 0.017)


def ilha():
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=220, y_subdivisions=160, size=1, location=(0, -300, 0))
    g = bpy.context.object
    g.name = 'ilha_chao'
    g.scale = (2800, 1800, 1)
    bpy.ops.object.transform_apply(scale=True)
    for v in g.data.vertices:
        w = g.matrix_world @ v.co
        v.co.z = chao(w.x, w.y)
    g.data.update()
    bpy.ops.object.shade_smooth()
    g.data.materials.append(textura_pa('ilha_grama', 'grass_path_2', 0.012))
    g['vestido'] = True
    # a beira: pedras e rochas da costa ao longo da água
    rochas = MG.pecas('coast_rocks_01')
    lista = list(rochas.values())
    for k in range(90):
        x = rnd.uniform(-1500, 1500)
        if abs(x) < 260:
            continue                                                      # a vista da janela do Kromo fica aberta
        y = 470 + 40 * math.sin(x * 0.004) + rnd.uniform(-25, 35)
        o = MG.so_uma('rocha', rnd.choice(lista), (x, y, -4), rnd.uniform(0, 6.3), rnd.uniform(2.0, 4.5))
    falesia = list(MG.pecas('coastal_cliff_01').values()) + list(MG.pecas('coastal_cliff_02').values())
    for k in range(10):
        x = rnd.choice((-1, 1)) * rnd.uniform(500, 1400)
        MG.so_uma('falesia', rnd.choice(falesia), (x, 500 + rnd.uniform(-20, 40), -10), rnd.uniform(-0.6, 0.6) + math.pi, rnd.uniform(3.5, 5.0))
    # casas coloridas de madeira, viradas para o mar, com postes de luz, barracas e árvores
    col = MG.importa_gltf(VILA)
    casas = [_peca_vila(col, n) for n in ('House_Blue', 'House_Red', 'House_Purple', 'House_2Story_Purple', 'House.003', 'Barn')]
    poste, barraca = _peca_vila(col, 'Streetlight'), _peca_vila(col, 'Market Stall Red')
    for fila, (y0, n) in enumerate(((250, 9), (120, 11), (-20, 12), (-170, 10))):
        for k in range(n):
            x = (k - (n - 1) / 2) * 150 + rnd.uniform(-30, 30) + (fila % 2) * 60
            if abs(x) < 70 and fila == 0:
                continue                                                  # o lugar da casa do Kromo
            y = y0 + rnd.uniform(-20, 20)
            coloca(rnd.choice(casas), (x, y, chao(x, y) - 1), math.pi + rnd.uniform(-0.25, 0.25), rnd.uniform(34, 48))
            if rnd.random() < 0.5:
                coloca(poste, (x + 45, y - 40, chao(x + 45, y - 40)), 0, 20)
            if rnd.random() < 0.25:
                coloca(barraca, (x - 40, y - 45, chao(x - 40, y - 45)), math.pi, 11)
    arv = [MG.kit('island_tree_01'), MG.kit('island_tree_02'), MG.kit('island_tree_03')]
    for k in range(45):
        x, y = rnd.uniform(-1300, 1300), rnd.uniform(-600, 300)
        MG.poe(rnd.choice(arv), (x, y, chao(x, y) - 1), rnd.uniform(0, 6.3), rnd.uniform(1.4, 2.4), 'arvore')
    for nome, esc in (('shrub_01', 3.0), ('shrub_02', 3.0), ('grass_medium_01', 3.5), ('grass_medium_02', 3.5)):
        kk = MG.kit(nome)
        for k in range(60):
            x, y = rnd.uniform(-1300, 1300), rnd.uniform(-500, 440)
            MG.poe(kk, (x, y, chao(x, y) - 0.5), rnd.uniform(0, 6.3), esc * rnd.uniform(0.8, 1.3), nome)


def porto():
    """Píer de madeira, barcos de pesca, boias, barris e caixotes, cordas e redes; e o farol nas pedras."""
    sec = list(MG.pecas('modular_wooden_pier').values())
    sec = next((o for o in sec if 'section' in o.name), sec[0])
    passo = sec.dimensions.y * MG.M2U * 2.0 * 0.98
    for x0 in (-260, 320):
        for k in range(12):
            MG.so_uma('pier', sec, (x0, 480 + k * passo, 2), 0.0, 2.0)
        for k in range(4):
            MG.poe(MG.kit('wooden_barrels_01'), (x0 + rnd.uniform(-6, 6), 500 + k * 40, 6), rnd.uniform(0, 6.3), 2.2, 'barris')
            MG.poe(MG.kit('wooden_crate_01'), (x0 + rnd.uniform(-8, 8), 520 + k * 45, 6), rnd.uniform(0, 6.3), 2.6, 'caixa')
            MG.poe(MG.kit('lifebuoy'), (x0 + 9, 540 + k * 50, 8), math.pi / 2, 2.4, 'boia_salva')
            MG.poe(MG.kit('wooden_lantern_01'), (x0 - 9, 515 + k * 55, 6), 0, 2.4, 'lanterna')
    barco = MG.kit('dutch_ship_medium')
    for x, y, g in ((-420, 760, 0.4), (180, 820, -0.3), (520, 700, 1.2), (-80, 1150, 2.0)):
        MG.poe(barco, (x, y, -2), g, 0.9, 'barco')
    for k in range(16):
        MG.poe(MG.kit('ocean_buoy'), (rnd.uniform(-1200, 1200), rnd.uniform(650, 2200), -1), rnd.uniform(0, 6.3), 2.4, 'boia')
    # o farol, nas pedras à direita
    base = V((760, 520, 4))
    br, vm = mat('farol_branco', (0.85, 0.85, 0.82), 0.5), mat('farol_vermelho', (0.55, 0.06, 0.05), 0.5)
    for k in range(6):
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=17 - 1.6 * k, radius2=17 - 1.6 * (k + 1), depth=16, location=base + V((0, 0, 8 + 16 * k)))
        o = bpy.context.object
        o.name = 'farol'
        o.data.materials.append(br if k % 2 == 0 else vm)
        bpy.ops.object.shade_smooth()
    caixa('farol_varanda', (16, 16, 1.2), base + V((0, 0, 97)), mat('ferro', (0.05, 0.05, 0.05), 0.4, 0.8))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=6.5, depth=10, location=base + V((0, 0, 103)))
    vidro = bpy.context.object
    vidro.data.materials.append(mat('farol_luz', (0.9, 0.85, 0.6), 0.1, emite=(1.0, 0.85, 0.5), forca=8.0))
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=8, radius2=0.5, depth=7, location=base + V((0, 0, 111.5)))
    bpy.context.object.data.materials.append(vm)
    for k in range(14):
        MG.so_uma('rocha_farol', rnd.choice(list(MG.pecas('coast_rocks_01').values())), base + V((rnd.uniform(-40, 40), rnd.uniform(-20, 40), -6)), rnd.uniform(0, 6.3), rnd.uniform(4, 7))


# ---------------------------------------------------------------- o quarto do Kromo, com a janela para o mar

def _tri(nome, a, b, c, m):
    me = bpy.data.meshes.new(nome)
    me.from_pydata([a, b, c], [], [(0, 1, 2)])
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(m)
    o['vestido'] = True
    return o


def casa_kromo_fora(y, piso, L, Hj, jz):
    """A casa do Kromo por fora [usuário, 22/12/2026: "quero uma casa maior nesse mesmo estilo medieval. mas a dele vai ser mais bonita"].
    Maior que as vizinhas: o quarto no térreo e mais três andares que avançam sobre a frente, reboco claro com vigas de madeira aparentes
    (enxaimel), janelas com venezianas verdes e floreiras, lampiões na parede, telhado de ardósia com duas janelinhas e chaminé de pedra.
    Medidas no tamanho do quarto (a casa toda depois fica com 0,3)."""
    W, D, H = 130, 84, 34                                                # largura, fundo, altura de cada andar
    reboco = mat('kromo_reboco', (0.66, 0.60, 0.50), 0.9)
    viga = madeira('kromo_viga', (0.10, 0.06, 0.035), 3)
    verde = mat('kromo_veneziana', (0.06, 0.20, 0.09), 0.6)
    branco = mat('kromo_moldura', (0.80, 0.78, 0.72), 0.6)
    jan_m = mat('kromo_janela', (0.03, 0.03, 0.03), 0.1, emite=(1.0, 0.62, 0.28), forca=6.0)
    pedra = ILHA.mat_textura('kromo_pedra', 'rock_wall_08', 0.08)
    ard = ILHA.mat_telhado()
    flor = [mat('flor_vermelha', (0.55, 0.04, 0.05), 0.7), mat('flor_amarela', (0.7, 0.55, 0.08), 0.7), mat('folha', (0.06, 0.18, 0.05), 0.8)]
    luz = mat('kromo_lampiao', (1, 0.8, 0.5), 0.3, emite=(1.0, 0.65, 0.3), forca=14.0)
    fy = y + 1.6                                                         # a frente do térreo
    # térreo: base de pedra, fachada em volta da janela, vigas
    caixa('k_base', (W + 4, D + 4, 8), (0, fy - D / 2, piso - 3), pedra)
    lado = (W - L - 6) / 2
    for sx in (-1, 1):
        caixa('k_fach_l', (lado, 1.2, H), (sx * (L / 2 + 3 + lado / 2), fy, piso + H / 2), reboco)
    caixa('k_fach_b', (L + 6, 1.2, 15 - Hj / 2 - 1.2), (0, fy, piso + (15 - Hj / 2 - 1.2) / 2), reboco)
    caixa('k_fach_c', (L + 6, 1.2, H - 15 - Hj / 2 - 1.2), (0, fy, piso + 15 + Hj / 2 + 1.2 + (H - 15 - Hj / 2 - 1.2) / 2), reboco)
    for sx in (-1, 1):                                                   # paredes de lado e de trás do térreo
        caixa('k_lado', (1.2, D, H), (sx * W / 2, fy - D / 2, piso + H / 2), reboco)
    caixa('k_tras', (W, 1.2, H), (0, fy - D, piso + H / 2), reboco)

    def vigas(z0, frente, larg, h):
        caixa('k_viga_h', (larg + 2, 2.4, 2.6), (0, frente + 0.9, z0 + 1.3), viga)
        caixa('k_viga_h', (larg + 2, 2.4, 2.6), (0, frente + 0.9, z0 + h - 1.3), viga)
        n = 8
        for i in range(n + 1):
            x = -larg / 2 + larg * i / n
            if abs(x) < L / 2 + 5 and z0 == piso:
                continue                                                 # a janela do Kromo fica livre
            caixa('k_viga_v', (2.2, 2.4, h), (x, frente + 0.9, z0 + h / 2), viga)
            if i < n and i % 2 == 0 and not (z0 == piso and abs(x + larg / n / 2) < L / 2 + 10):
                d = caixa('k_viga_d', (2.0, 2.2, math.hypot(larg / n, h) - 3), (x + larg / n / 2, frente + 0.9, z0 + h / 2), viga)
                d.rotation_euler.y = math.atan2(larg / n, h) * (1 if (i // 2) % 2 else -1)

    vigas(piso, fy, W, H)
    # três andares, cada um avança 4 para a frente
    for k in range(1, 4):
        z0 = piso + H * k
        frente = fy + 4 * k
        caixa('k_andar', (W + 2 * k, D + 4 * k, H), (0, frente - (D + 4 * k) / 2, z0 + H / 2), reboco)
        caixa('k_mao_francesa', (W + 2 * k + 3, 3, 3), (0, frente - 1, z0 - 1), viga)   # a viga que segura o andar que avança
        vigas(z0, frente, W + 2 * k, H)
        for xi, x in enumerate((-48, -16, 16, 48)):
            zc = z0 + H * 0.52
            caixa('k_janela', (10, 1, 15), (x, frente + 0.8, zc), jan_m)
            caixa('k_moldura', (12.5, 1.6, 1.4), (x, frente + 1.0, zc + 8), branco)
            caixa('k_moldura', (12.5, 1.6, 1.4), (x, frente + 1.0, zc - 8), branco)
            caixa('k_moldura', (1.2, 1.4, 15), (x, frente + 1.2, zc), branco)
            for sx in (-1, 1):
                v = caixa('k_veneziana', (5, 0.8, 15.5), (x + sx * 8.8, frente + 1.4, zc), verde)
                v.rotation_euler.z = sx * math.radians(18)
            caixa('k_floreira', (12, 3.5, 3), (x, frente + 2.6, zc - 10), viga)
            for f in range(7):
                bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rnd.uniform(1.0, 1.6),
                                                      location=(x - 5 + f * 1.7, frente + 2.6 + rnd.uniform(-0.8, 0.8), zc - 8 + rnd.uniform(0, 1.2)))
                bpy.context.object.data.materials.append(flor[(f + xi + k) % 3])
    # lampiões de parede dos dois lados da janela do Kromo
    for sx in (-1, 1):
        caixa('k_lampiao_braco', (1, 5, 1), (sx * (L / 2 + 12), fy + 2.5, piso + 27), viga)
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=1.8, depth=4.5, location=(sx * (L / 2 + 12), fy + 5, piso + 24.5))
        bpy.context.object.data.materials.append(luz)
    # telhado: duas águas bem inclinadas, cumeeira ao longo da frente
    topo = piso + H * 4
    fr, tr = fy + 12, fy - D - 12
    sub = 58
    meio = (fr + tr) / 2
    meia = (fr - tr) / 2 + 6
    ang = math.atan2(sub, meia)
    for sy in (-1, 1):
        t = caixa('k_telhado', (W + 22, math.hypot(meia, sub) + 4, 2.2), (0, meio + sy * meia / 2, topo + sub / 2), ard)
        t.rotation_euler.x = -sy * ang
    for sx in (-1, 1):                                                   # as empenas
        _tri('k_empena', (sx * (W / 2 + 3), fr - 4, topo), (sx * (W / 2 + 3), tr + 4, topo), (sx * (W / 2 + 3), meio, topo + sub - 3), reboco)
    for x in (-34, 34):                                                  # duas janelinhas no telhado (água da frente)
        zc = topo + 16
        yc = fr - 16
        caixa('k_agua_furtada', (16, 16, 16), (x, yc, zc), reboco)
        caixa('k_jan_tel', (8, 1, 9), (x, yc + 8.2, zc), jan_m)
        for sx in (-1, 1):
            t = caixa('k_tel_agua', (13, 22, 1.6), (x + sx * 5.5, yc - 2, zc + 11), ard)
            t.rotation_euler.y = sx * math.radians(42)
    caixa('k_chamine', (10, 10, 50), (W / 2 - 22, meio - 10, topo + sub - 5), pedra)
    caixa('k_chamine_topo', (13, 13, 3), (W / 2 - 22, meio - 10, topo + sub + 21), pedra)


def quarto(com_kromo=True):
    """Parede de tábuas com a janela (moldura, vidro e cortinas), cama, prateleira, luminária; o Kromo de costas, olhando o mar."""
    antes = set(bpy.data.objects)
    j = V((0, 0, 0))
    pa, ch = madeira('parede_quarto', (0.36, 0.24, 0.15), 9), madeira('assoalho', (0.25, 0.16, 0.09), 7, giro=True)
    mold = madeira('moldura', (0.85, 0.83, 0.78), 3)
    piso = j.z - 15
    y = j.y
    L, Hj = 20, 22                                                    # a janela
    caixa('parede_esq', (40, 2, 34), (-L / 2 - 20, y, piso + 17), pa)
    caixa('parede_dir', (40, 2, 34), (L / 2 + 20, y, piso + 17), pa)
    caixa('parede_baixo', (L, 2, 15 - Hj / 2 + 0.01), (0, y, piso + (15 - Hj / 2) / 2), pa)
    caixa('parede_cima', (L, 2, 34 - 15 - Hj / 2), (0, y, piso + 15 + Hj / 2 + (34 - 15 - Hj / 2) / 2), pa)
    caixa('chao_quarto', (80, 60, 1), (0, y - 30, piso - 0.5), ch)
    caixa('teto', (80, 60, 1), (0, y - 30, piso + 34.5), pa)
    caixa('parede_lado_e', (2, 60, 34), (-40, y - 30, piso + 17), pa)
    caixa('parede_lado_d', (2, 60, 34), (40, y - 30, piso + 17), pa)
    for nome, tam, pos in (('mold_b', (L + 3, 3.4, 1.4), (0, y - 0.6, j.z - Hj / 2 - 0.4)), ('mold_c', (L + 3, 3, 1.2), (0, y - 0.4, j.z + Hj / 2 + 0.6)),
                           ('mold_e', (1.2, 3, Hj + 2), (-L / 2 - 0.6, y - 0.4, j.z)), ('mold_d', (1.2, 3, Hj + 2), (L / 2 + 0.6, y - 0.4, j.z)),
                           ('mold_meio', (0.6, 1.2, Hj), (0, y, j.z)), ('mold_tr', (L, 1.2, 0.6), (0, y, j.z + 1.5))):
        caixa(nome, tam, pos, mold, chanfro=0.15)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, y + 0.3, j.z), rotation=(math.pi / 2, 0, 0))
    v = bpy.context.object
    v.name, v.scale = 'vidro', (L, Hj, 1)
    mv = bpy.data.materials.new('vidro')
    mv.use_nodes = True
    mv['vestido'] = True
    b = mv.node_tree.nodes['Principled BSDF']
    b.inputs['Transmission Weight'].default_value, b.inputs['Roughness'].default_value, b.inputs['IOR'].default_value = 1.0, 0.02, 1.05
    v.data.materials.append(mv)
    bpy.data.objects.remove(v)                                         # janela aberta: o vidro refletia a lâmpada como uma bola branca
    cort = mat('cortina', (0.42, 0.10, 0.10), 0.9)
    for s in (-1, 1):                                                 # cortinas abertas, com dobras
        for k in range(7):
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.9, depth=22, location=(s * (L / 2 + 1.5 + k * 1.2), y - 2.5 - 0.4 * (k % 2), j.z - 1))
            bpy.context.object.data.materials.append(cort)
    caixa('varao', (L + 16, 0.5, 0.5), (0, y - 2.5, j.z + Hj / 2 + 3), mat('latao', (0.6, 0.45, 0.2), 0.3, 1.0))
    # móveis
    caixa('cama', (16, 26, 5), (-26, y - 32, piso + 2.5), madeira('cama', (0.4, 0.25, 0.15)))
    caixa('colchao', (15, 25, 3), (-26, y - 32, piso + 6.5), mat('lencol', (0.75, 0.78, 0.82), 0.9), chanfro=0.8)
    caixa('coberta', (15.4, 14, 1.2), (-26, y - 37, piso + 8.4), mat('coberta', (0.15, 0.4, 0.2), 0.95), chanfro=0.5)
    caixa('travesseiro', (11, 5, 2.4), (-26, y - 22, piso + 9), mat('fronha', (0.9, 0.9, 0.88), 0.9), chanfro=1.0)
    caixa('prateleira', (16, 4, 0.8), (28, y - 1.5, piso + 24), madeira('prat', (0.45, 0.3, 0.18)))
    for k in range(7):
        caixa('livro', (1.2, 3, rnd.uniform(3.5, 5)), (22 + k * 1.5, y - 1.6, piso + 26.5), mat(f'livro{k}', (rnd.random() * 0.6, rnd.random() * 0.5, rnd.random() * 0.4), 0.7))
    caixa('mesinha', (8, 6, 7), (-26, y - 14, piso + 3.5), madeira('mesinha', (0.4, 0.26, 0.15)))
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=2.6, radius2=1.4, depth=3, location=(-26, y - 14, piso + 11))
    bpy.context.object.data.materials.append(mat('abajur', (0.95, 0.85, 0.6), 0.6, emite=(1.0, 0.75, 0.45), forca=4.0))
    caixa('tapete', (24, 16, 0.2), (0, y - 14, piso + 0.1), mat('tapete', (0.35, 0.18, 0.12), 0.95))
    for nome, pos, en, cor in (('luz_quarto', V((-20, y - 25, piso + 30)), 2600, (1.0, 0.75, 0.5)), ('luz_abajur', V((-26, y - 14, piso + 13)), 300, (1.0, 0.7, 0.4)), ('luz_kromo', V((14, y - 40, piso + 24)), 1400, (1.0, 0.82, 0.62))):
        l = bpy.data.lights.new(nome, 'POINT')
        l.energy, l.color, l.shadow_soft_size = en, cor, 3
        o = bpy.data.objects.new(nome, l)
        bpy.context.scene.collection.objects.link(o)
        o.location = pos
        o.visible_camera = False                                       # a lâmpada não aparece como bola branca
    casa_kromo_fora(y, piso, L, Hj, j.z)
    novos = [o for o in bpy.data.objects if o not in antes]
    caixa_q = bpy.data.objects.new('quarto', None)
    bpy.context.scene.collection.objects.link(caixa_q)
    for o in novos:
        if o.parent is None:
            o.parent = caixa_q
    caixa_q.scale = (0.3, 0.3, 0.3)                                   # o quarto na escala do Kromo (janela na altura dos olhos)
    caixa_q.location = JANELA
    # o Kromo, de costas, olhando pela janela
    if com_kromo:                                                      # nos outros planos (historia15.py) o Kromo vem do motor
        import blocos as B
        J = B.kromo(base=(JANELA.x - 1.2, JANELA.y - 2.0, JANELA.z - 4.5), nome='kromo')   # um pouco de lado: a câmera passa por cima do ombro
        J['raiz'].rotation_euler.z = math.pi                               # de frente para +y (o mar)
        _contorno_so_na_camera()
    return JANELA.z - 4.5


# ---------------------------------------------------------------- a câmera (um plano só)

def camera(cena, cabeca, s):
    cam_d = bpy.data.cameras.new('cam')
    cam = bpy.data.objects.new('cam', cam_d)
    cena.collection.objects.link(cam)
    cena.camera = cam
    cam_d.clip_start, cam_d.clip_end = 0.5, 60000
    mira = bpy.data.objects.new('mira', None)
    cena.collection.objects.link(mira)
    tr = cam.constraints.new('TRACK_TO')
    tr.target, tr.track_axis, tr.up_axis = mira, 'TRACK_NEGATIVE_Z', 'UP_Y'
    olhos = cabeca + V((0, -0.12 * s, -0.02 * s))
    peito = V((cabeca.x, cabeca.y, ALTURA * 0.28))
    fim = JANELA + V((1.0, -8.5, -0.7))
    chaves = [  # quadro, posição, mira, lente
        (1, olhos + V((0, -0.55 * s, 0.02 * s)), olhos, 45),
        (40, olhos + V((0, -0.95 * s, 0.0)), olhos, 40),               # um pouco mais rápida no começo [usuário, 22/12/2026]
        (85, V((cabeca.x * 0.6, LONGE - 900, 120)), cabeca, 30),
        (180, V((0, 2400, 22)), peito + V((0, 0, 150)), 24),
        (232, V((0, 900, 60)), peito + V((0, 0, 260)), 26),
        (258, JANELA + V((1.0, 40, -0.4)), peito + V((0, 0, 260)), 26),   # passa pela abertura da janela, de costas
        (ULTIMO, fim, peito + V((-150, 0, 300)), 28)]
    for f, p, m, l in chaves:
        cam.location, mira.location, cam_d.lens = p, m, l
        cam.keyframe_insert('location', frame=f)
        mira.keyframe_insert('location', frame=f)
        cam_d.keyframe_insert('lens', frame=f)
    for o in (cam, mira, cam_d):
        for fc in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(o.animation_data.action, 'layers') else o.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = 'BEZIER'
                k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
    cam_d.dof.use_dof, cam_d.dof.focus_object, cam_d.dof.aperture_fstop = True, mira, 8
    return cam


def _contorno_so_na_camera():
    """No Cycles a casca preta do contorno fazia sombra no próprio Kromo (ele saía todo preto, 22/12/2026): a casca só vale para o raio da câmera."""
    for m in bpy.data.materials:
        if not m.name.endswith('_contorno') or not m.use_nodes:
            continue
        nt = m.node_tree
        mix = next(n for n in nt.nodes if n.type == 'MIX_SHADER')
        geo = next(n for n in nt.nodes if n.type == 'NEW_GEOMETRY')
        lp, vezes = nt.nodes.new('ShaderNodeLightPath'), nt.nodes.new('ShaderNodeMath')
        vezes.operation = 'MULTIPLY'
        nt.links.new(geo.outputs['Backfacing'], vezes.inputs[0])
        nt.links.new(lp.outputs['Is Camera Ray'], vezes.inputs[1])
        nt.links.new(vezes.outputs[0], mix.inputs[0])


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    cena.frame_start, cena.frame_end, cena.render.fps = 1, ULTIMO, QPS
    MG.cycles(cena, 32)
    cena.render.use_motion_blur = False
    ceu(cena)
    if not os.environ.get("S15_SEM_NEVOA"):
        nevoa(cena)
    global JANELA
    JANELA = V((0, 400, ILHA.chao(0, 400) + 5.2))
    MG.oceano(cena, 600, z=0.0)
    raiz, cabeca, s = gigante()
    ILHA.monta((0, 400), [(-38, 38, 380, 1200), (-27, 27, 352, 412)])   # a ilha nova, no arranjo das imagens do usuário
    quarto()
    cam = camera(cena, cabeca, s)
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    CR.espasmos(arm, 1, 150, QPS)                                       # tiques e espasmos no começo [usuário, 22/12/2026]
    CR.olhar_para([o for o in bpy.data.objects if o.name.startswith('olhar')], cam)   # ela observa a câmera
    for o in bpy.data.objects:                                         # nenhuma lâmpada aparece como bola branca na câmera
        if o.type == 'LIGHT' and o.data.type != 'SUN':
            o.visible_camera = False
    return cena


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    pasta = os.path.abspath(a[0])
    os.makedirs(pasta, exist_ok=True)
    cena = monta()
    if os.environ.get('S15_SEM_NEVOA'):                                # S15 v2: névoa pintada no lugar da de volume [usuário, 25/12/2026: "Névoa pintada"]
        import nevoa_pintada as NP
        NP.aplica(cena)
    r = a[a.index('--res') + 1].split('x') if '--res' in a else ('720', '1280')
    cena.render.resolution_x, cena.render.resolution_y = int(r[0]), int(r[1])
    cena.cycles.samples = int(a[a.index('--amostras') + 1]) if '--amostras' in a else 32
    cena.render.use_persistent_data = True
    if '--quadros' in a:
        qs = [int(x) for x in a[a.index('--quadros') + 1].split(',')]
    else:
        qs = range(int(a[a.index('--de') + 1]) if '--de' in a else 1, (int(a[a.index('--ate') + 1]) if '--ate' in a else ULTIMO) + 1)
    if '--salva' in a:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(pasta, 'cena1.blend'))
    for f in qs:
        arq = os.path.join(pasta, f'q{f:04d}.png')
        if os.path.exists(arq):
            continue
        cena.frame_set(f)
        cena.render.filepath = arq
        bpy.ops.render.render(write_still=True)
        print('OK', f, flush=True)
