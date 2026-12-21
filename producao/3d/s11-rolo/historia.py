"""S11, "A ILHA DO ROLO GIGANTE" (Kromo Lore + Mundo Grande): os planos, em segundos da narração `roteiros/s11-ilha-do-rolo/narracao/`.

Mundo realista (céu e texturas do Poly Haven, mar, ilha de grama e terra) com os bonecos de blocos aprovados em 16/12 (skill kromo-blocos-3d).
O rolo gira preso no centro da ilha como ponteiro de relógio; a multidão gira junto (todos à mesma velocidade de giro), então nesta referência
ninguém se aproxima do rolo: é o segredo da história, que a câmera do começo não entrega.

Uso: blender -b --python historia.py -- SAIDA --lugar ilha [--tempos 1,5,9] [--res 720x1280] [--amostras 24] (ver ../s04-armario/motor.py)
"""
import math
import os
import random
import sys

import bpy
import bmesh
from mathutils import Euler, Matrix, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's09-ilha'), os.path.join(AQUI, '..', 's04-armario')]
import gente as G  # noqa: E402
import motor as M  # noqa: E402
import objetos as Ob  # noqa: E402
import mundo_grande as MG  # noqa: E402
import solo_e_ponta as SP  # noqa: E402
from motor import ator, caixa, chave, forma, mat, plano  # noqa: E402

V = Vector
NARR = os.path.join(M.RAIZ, 'roteiros', 's11-ilha-do-rolo', 'narracao')
VOZ_DIR = os.environ.get('VOZ_S11', 'kile-v4-rapida')              # a voz que vale: Kile no v4 [usuário, 18/12], mais rápida [usuário, 20/12]
M.VOZ = os.path.join(NARR, VOZ_DIR, 'narracao.mp3')


def _tempos():
    """Os planos foram escritos nos tempos da gravação huss (narracao/palavras.json). T() leva um tempo de lá para a voz em uso, palavra por palavra."""
    import json
    a = [p[0] for p in json.load(open(os.path.join(NARR, 'palavras.json'), encoding='utf-8'))['palavras']]
    b = [p[0] for p in json.load(open(os.path.join(NARR, VOZ_DIR, 'palavras.json'), encoding='utf-8'))['palavras']]
    n = min(len(a), len(b))
    return a[:n], b[:n]


_TA, _TB = _tempos()


def T(x):
    if x <= _TA[0]:
        return x
    for i in range(1, len(_TA)):
        if x <= _TA[i]:
            u = (x - _TA[i - 1]) / max(1e-6, _TA[i] - _TA[i - 1])
            return _TB[i - 1] + u * (_TB[i] - _TB[i - 1])
    return _TB[-1] + (x - _TA[-1])
PH = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'polyhaven')

# ---------------------------------------------------------------- o mundo em números (1 unidade ~ 0,28 m; o Kromo tem ~5,3)

R_ILHA = 2400.0           # raio da ilha (dobrou em 18/12: o rolo ficou gigante, 'mesma proporção do filme ou mais' [usuário])
RHO = 90.0                # raio dos braços: 180 de altura, ~34 vezes o Kromo (~50 m) [usuário: 'Ele precisa ser enorme']
K_ROLO = RHO / 35.0       # quanto o rolo cresceu desde o 1º desenho
R0_ROLO = 95.0            # o rolo começa na torre do centro e vai até a beira
VEL = 16.0                # velocidade de corrida do Kromo (~4,5 m/s)
R_PISTA = 2240.0          # a pista de terra batida; dela para fora, o anel vivo (árvores, barracas, lampiões)
R_K = 2150.0               # raio da volta do Kromo: perto da beira da pista, para o fundo ter vida
W_GIRO = VEL / R_K        # giro do rolo e da multidão (rad/s)
S_K = RHO + 17.0          # o Kromo corre 17 unidades à frente da parede de pedra
FI0 = math.pi - S_K / R_K - W_GIRO * 10.0    # aos 10 s o Kromo passa pelo ângulo pi (correndo para -Y)


T_PARA0, T_PARA1 = 101.0, 102.9           # "o chão foi parando, parando... e parou" (tempos da voz rápida)


def fi(t):
    """Ângulo do rolo (e da multidão) no tempo t. Gira igual até T_PARA0 e freia até parar em T_PARA1."""
    if t <= T_PARA0:
        return FI0 + W_GIRO * t
    u = min(1.0, (t - T_PARA0) / (T_PARA1 - T_PARA0))
    return FI0 + W_GIRO * T_PARA0 + W_GIRO * (T_PARA1 - T_PARA0) * (u - u * u / 2)


def mundo_de(t, s, r, z=0.0):
    """Um ponto da referência que gira junto (s = arco à frente do eixo do rolo, r = raio) para o mundo."""
    a = fi(t) + s / r
    return V((r * math.cos(a), r * math.sin(a), z))


def giro_de(t, s, r):
    """O giro do boneco (motor: 0 = olhando para -Y) para quem corre na volta, no sentido do rolo."""
    a = fi(t) + s / r
    return a + math.pi


def corre(s, r, t0=0.0, t1=40.0, passo=1 / 30, vel=VEL, ds=0.0):
    """A trilha de quem corre junto com a multidão (s fixo na referência que gira). vel != VEL: anda na fila (ds por segundo)."""
    out, t = [], t0
    while t <= t1 + 1e-6:
        ss = s + ds * (t - t0)
        p = mundo_de(t, ss, r)
        out.append((t, p.x, p.y, giro_de(t, ss, r)))
        t += passo
    return out


def local(t, ds, dr, dz):
    """Um deslocamento na referência de quem corre (ds = para a frente, dr = para fora da ilha) em eixos do mundo."""
    a = fi(t) + S_K / R_K
    fr, fora = V((-math.sin(a), math.cos(a), 0)), V((math.cos(a), math.sin(a), 0))
    return fr * ds + fora * dr + V((0, 0, dz))


# ---------------------------------------------------------------- materiais realistas (Poly Haven, CC0)

def _img(nt, arq, cor=True):
    n = nt.nodes.new('ShaderNodeTexImage')
    n.image = bpy.data.images.load(os.path.join(PH, arq), check_existing=True)
    if not cor:
        n.image.colorspace_settings.name = 'Non-Color'
    n.projection = 'BOX'
    n.projection_blend = 0.25
    return n


def mat_ph(nome, base, escala, tinta=None, rug_mult=1.0, mistura=None, limiar=(0.45, 0.62)):
    """Material com cor, normal e rugosidade de uma textura do Poly Haven, em projeção de caixa (não precisa de UV)."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m['vestido'] = True                                  # o texturas.vestir_cenario() do motor não mexe
    nt = m.node_tree
    bsdf = nt.nodes['Principled BSDF']
    tc, mp = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (escala,) * 3
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    d, n, r = _img(nt, base + '_diff_2k.jpg'), _img(nt, base + '_nor_gl_2k.jpg', False), _img(nt, base + '_rough_2k.jpg', False)
    for x in (d, n, r):
        nt.links.new(mp.outputs['Vector'], x.inputs['Vector'])
    cor = d.outputs['Color']
    if tinta:
        mx = nt.nodes.new('ShaderNodeMix')
        mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
        mx.inputs['Factor'].default_value = 1.0
        nt.links.new(cor, mx.inputs[6])
        mx.inputs[7].default_value = (*tinta, 1)
        cor = mx.outputs[2]
    if mistura:                                         # manchas de terra batida (o caminho dos corredores)
        ns = nt.nodes.new('ShaderNodeTexNoise')
        ns.inputs['Scale'].default_value = mistura[0]
        nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
        rp = nt.nodes.new('ShaderNodeMapRange')
        rp.inputs['From Min'].default_value, rp.inputs['From Max'].default_value = limiar
        nt.links.new(ns.outputs['Fac'], rp.inputs['Value'])
        mx2 = nt.nodes.new('ShaderNodeMix')
        mx2.data_type = 'RGBA'
        nt.links.new(rp.outputs[0], mx2.inputs['Factor'])
        nt.links.new(cor, mx2.inputs[6])
        mx2.inputs[7].default_value = (*mistura[1], 1)
        cor = mx2.outputs[2]
    nt.links.new(cor, bsdf.inputs['Base Color'])
    nm = nt.nodes.new('ShaderNodeNormalMap')
    nm.inputs['Strength'].default_value = 1.0
    nt.links.new(n.outputs['Color'], nm.inputs['Color'])
    nt.links.new(nm.outputs['Normal'], bsdf.inputs['Normal'])
    if rug_mult != 1.0:
        mm = nt.nodes.new('ShaderNodeMath')
        mm.operation, mm.inputs[1].default_value = 'MULTIPLY', rug_mult
        nt.links.new(r.outputs['Color'], mm.inputs[0])
        nt.links.new(mm.outputs[0], bsdf.inputs['Roughness'])
    else:
        nt.links.new(r.outputs['Color'], bsdf.inputs['Roughness'])
    return m


def mat_mar():
    m = bpy.data.materials.new('mar_s11')
    m.use_nodes = True
    m['vestido'] = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.012, 0.055, 0.07, 1)
    b.inputs['Roughness'].default_value = 0.16
    tc = nt.nodes.new('ShaderNodeTexCoord')
    ondas = []
    for esc, forca in ((0.012, 0.6), (0.05, 0.25)):
        ns = nt.nodes.new('ShaderNodeTexNoise')
        ns.noise_dimensions = '4D'
        ns.inputs['Scale'].default_value = esc
        ns.inputs['Detail'].default_value = 6
        ns.inputs['W'].default_value = 0.0
        ns.inputs['W'].keyframe_insert('default_value', frame=1)
        ns.inputs['W'].default_value = 3.0
        ns.inputs['W'].keyframe_insert('default_value', frame=1 + 30 * 30)
        nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
        bp = nt.nodes.new('ShaderNodeBump')
        bp.inputs['Strength'].default_value = forca
        nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
        ondas.append(bp)
    nt.links.new(ondas[0].outputs['Normal'], ondas[1].inputs['Normal'])
    nt.links.new(ondas[1].outputs['Normal'], b.inputs['Normal'])
    for fc in nt.animation_data.action.fcurves if nt.animation_data and hasattr(nt.animation_data.action, 'fcurves') else []:
        for k in fc.keyframe_points:
            k.interpolation = 'LINEAR'
    return m


def mat_cor(nome, cor, rug=0.6, emite=0.0):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m['vestido'] = True                                  # o texturas.vestir_cenario() do motor não mexe
    b = m.node_tree.nodes['Principled BSDF']
    c = tuple(int(cor[i:i + 2], 16) / 255 for i in (1, 3, 5))
    c = tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
    b.inputs['Base Color'].default_value = (*c, 1)
    b.inputs['Roughness'].default_value = rug
    if emite:
        b.inputs['Emission Color'].default_value = (*c, 1)
        b.inputs['Emission Strength'].default_value = emite
    return m


# ---------------------------------------------------------------- peças do mundo

OBJ = {}


def _malha(nome, bm, m, pai=None):
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    if isinstance(m, (list, tuple)):
        for x in m:
            me.materials.append(x)
    else:
        me.materials.append(m)
    if pai:
        o.parent = pai
    return o


def ilha():
    """O disco de grama gasta e terra, com a beira de rocha caindo no mar."""
    chao = mat_ph('chao_s11', 'grass_path_2', 0.03, tinta=(1.0, 1.0, 0.95), mistura=(0.0035, (0.26, 0.19, 0.12)))
    grama = mat_ph('grama_s11', 'grass_path_3', 0.03, tinta=(0.95, 1.05, 0.85))
    rocha = mat_ph('rocha_s11', 'rock_wall_08', 0.03, tinta=(0.85, 0.82, 0.78))
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=256, radius=R_ILHA)
    for f in bm.faces:
        f.material_index = 0
    ext = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])
    vs = [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=vs, vec=(0, 0, -60))
    bm.normal_update()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    for f in bm.faces:
        f.material_index = 0 if f.calc_center_median().z > -1 and abs(f.normal.z) > 0.9 else 1
    o = _malha('ilha_s11', bm, [chao, rocha])
    b2 = bmesh.new()
    fora = bmesh.ops.create_circle(b2, segments=512, radius=R_ILHA - 1)['verts']
    dentro = bmesh.ops.create_circle(b2, segments=512, radius=R_PISTA + 8)['verts']
    bmesh.ops.bridge_loops(b2, edges=b2.edges[:])
    an = _malha('anel_grama_s11', b2, grama)
    an.location.z = 0.03
    o.location.z = -0.02
    # a beira: rochas soltas e uma faixa de espuma no mar
    rnd = random.Random(11)
    pedra = forma('pedra_base', 'esfera', (0, 0, -500), rocha, segments=12, ring_count=8, radius=1)
    for k in range(140):
        a = rnd.uniform(0, 2 * math.pi)
        r = R_ILHA + rnd.uniform(-4, 30)
        c = pedra.copy()
        bpy.context.scene.collection.objects.link(c)
        c.location = (r * math.cos(a), r * math.sin(a), rnd.uniform(-45, -25))
        c.scale = (rnd.uniform(10, 26), rnd.uniform(10, 26), rnd.uniform(8, 22))
        c.rotation_euler = (rnd.random(), rnd.random(), rnd.random())
    return o


def mar():
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=60000)
    o = _malha('mar_s11', bm, mat_mar())
    o.location.z = -41
    return o


BRACOS = 3                # o rolo tem três braços, como os raios de uma roda (pedido do usuário, 18/12/2026: "Faça o rolo se parecer com isso")
R_CUBO0 = 125.0           # o cubo esculpido, no tamanho do desenho (depois cresce K_ROLO vezes)
R_CUBO = R_CUBO0 * K_ROLO


def _gasta(o, forca=1.4, escala=9.0, sub=2):
    """Pedra gasta: subdivide e empurra a superfície com um ruído (bordas comidas, gomos tortos)."""
    sd = o.modifiers.new('sub', 'SUBSURF')
    sd.levels = sd.render_levels = sub
    tx = bpy.data.textures.get('gasta_s11') or bpy.data.textures.new('gasta_s11', 'CLOUDS')
    tx.noise_scale, tx.noise_depth = escala, 3
    d = o.modifiers.new('gasta', 'DISPLACE')
    d.texture, d.strength, d.mid_level = tx, forca, 0.5
    d.texture_coords = 'OBJECT'


def rolo():
    """O rolo: um cubo de pedra esculpida no centro e três braços de pedra em gomos gastos, deitados como raios de roda.
    Cada gomo rola na velocidade certa para o seu raio. Os entalhes são desenho nosso (rosáceas e anéis), não a cara esculpida do filme."""
    pedra = mat_ph('pedra_rolo_s11', 'rock_wall_08', 0.012, tinta=(0.40, 0.42, 0.40), mistura=(0.008, (0.07, 0.09, 0.06)), limiar=(0.5, 0.7))   # escura, com musgo quase preto: assusta
    pedra_lisa = mat_ph('pedra_cubo_s11', 'rock_wall_08', 0.012, tinta=(0.44, 0.47, 0.44), mistura=(0.01, (0.08, 0.1, 0.07)), limiar=(0.5, 0.72))
    junta = mat_cor('junta_rolo_s11', '#1a1c1c', 0.95)
    terra_esmagada = mat_ph('terra_esmagada_s11', 'grass_path_2', 0.03, tinta=(0.45, 0.38, 0.32))
    pivo = bpy.data.objects.new('rolo_pivo', None)
    bpy.context.scene.collection.objects.link(pivo)
    OBJ['pivo'], OBJ['gomos'] = pivo, []
    rnd = random.Random(4)
    n = max(8, round((R_PISTA - R_CUBO) / (1.25 * RHO)))
    larg = (R_PISTA - R_CUBO) / n
    for b in range(int(os.environ.get('BRACOS_VIS', '1'))):
        braco = bpy.data.objects.new(f'braco_{b}', None)
        bpy.context.scene.collection.objects.link(braco)
        braco.parent, braco.rotation_euler = pivo, (0, 0, b * 2 * math.pi / BRACOS)
        for i in range(n):
            x = R_CUBO + larg * (i + 0.5)
            g = bpy.data.objects.new(f'gomo_{b}_{i:02d}', None)
            bpy.context.scene.collection.objects.link(g)
            g.parent, g.location = braco, (x, 0, RHO)
            raio = RHO * rnd.uniform(0.93, 1.0)
            c = forma(f'gomo_p{b}{i:02d}', 'cilindro', (0, 0, 0), pedra, giro=(0, math.pi / 2, 0), vertices=40, radius=raio, depth=larg - 2.6)
            c.modifiers['r'].width, c.modifiers['r'].segments = 4.5 * K_ROLO, 3          # gomo abaulado: borda bem arredondada
            _gasta(c, forca=1.6 * K_ROLO, escala=9.0 * K_ROLO)
            c.parent = g
            d = forma(f'gomo_j{b}{i:02d}', 'cilindro', (larg / 2, 0, 0), junta, giro=(0, math.pi / 2, 0), vertices=40, radius=raio * 0.86, depth=2.8)
            d.parent = g
            OBJ['gomos'].append((g, x))
        rastro = caixa(f'rastro_{b}', (R_PISTA - R_CUBO, 300, 0.3), ((R_PISTA + R_CUBO) / 2, -150 - RHO * 0.6, 0.12), terra_esmagada, chanfro=0.1)
        rastro.parent = braco
    esc = bpy.data.objects.new('cubo_escala', None)
    bpy.context.scene.collection.objects.link(esc)
    esc.parent, esc.scale = pivo, (K_ROLO,) * 3
    antes_cubo = set(bpy.data.objects)
    # o cubo do centro: base larga, faixa com rosáceas em relevo, segundo andar e tampo com anéis entalhados
    forma('cubo_base_s11', 'cilindro', (0, 0, 34), pedra_lisa, vertices=96, radius=R_CUBO0, depth=68, pai=pivo)
    _gasta(bpy.data.objects['cubo_base_s11'], forca=2.2, escala=14, sub=1)
    for k in range(16):                                                       # rosáceas na faixa
        a = k * 2 * math.pi / 16
        p = (math.cos(a) * (R_CUBO0 + 1), math.sin(a) * (R_CUBO0 + 1), 36)
        ro = forma(f'rosacea_{k}', 'anel', p, pedra_lisa, giro=(math.pi / 2, 0, a + math.pi / 2), major_radius=11, minor_radius=3.2, major_segments=32, minor_segments=10)
        ro.parent = pivo
        mi = forma(f'miolo_{k}', 'esfera', p, pedra_lisa, segments=16, ring_count=10, radius=6.5)
        mi.scale.y = 0.6
        mi.parent = pivo
        for q in range(8):                                                     # pétalas
            aa = q * math.pi / 4
            off = (math.cos(a) * 1.5, math.sin(a) * 1.5, 0)
            pp = (p[0] + off[0] - math.sin(a) * math.cos(aa) * 17, p[1] + off[1] + math.cos(a) * math.cos(aa) * 17, p[2] + math.sin(aa) * 17)
            pe = forma(f'petala_{k}_{q}', 'esfera', pp, pedra_lisa, segments=12, ring_count=8, radius=4.2)
            pe.parent = pivo
    for z, r in ((6, R_CUBO0 + 5), (66, R_CUBO0 + 3)):                          # frisos em cima e embaixo da faixa
        an = forma(f'friso_{z}', 'anel', (0, 0, z), pedra_lisa, major_radius=r, minor_radius=4.5, major_segments=128, minor_segments=12)
        an.parent = pivo
    forma('cubo_meio_s11', 'cilindro', (0, 0, 80), pedra_lisa, vertices=96, radius=R_CUBO0 - 14, depth=24, pai=pivo)
    _gasta(bpy.data.objects['cubo_meio_s11'], forca=1.6, escala=10, sub=1)
    forma('cubo_tampo_s11', 'cilindro', (0, 0, 93.5), pedra_lisa, vertices=96, radius=R_CUBO0 - 18, depth=3, pai=pivo)
    for k, r in enumerate((R_CUBO0 - 22, R_CUBO0 - 40, R_CUBO0 - 62, R_CUBO0 - 84)):   # anéis entalhados no tampo
        an = forma(f'tampo_anel_{k}', 'anel', (0, 0, 95.2), pedra_lisa, major_radius=r, minor_radius=2.2, major_segments=128, minor_segments=8)
        an.scale.z = 0.5
        an.parent = pivo
    for k in range(24):                                                        # raios entalhados entre os anéis
        a = k * 2 * math.pi / 24
        rr = R_CUBO0 - 51
        cx = caixa(f'tampo_raio_{k}', (18, 2.2, 1.6), (math.cos(a) * rr, math.sin(a) * rr, 95.4), pedra_lisa, giro=a, chanfro=0.5)
        cx.parent = pivo
    for o in set(bpy.data.objects) - antes_cubo:
        if o.parent == pivo:
            o.parent = esc
            o.matrix_parent_inverse.identity()
    poltrona(pivo)
    return pivo


def poltrona(pai):
    """A poltrona do prefeito no alto da torre, de costas para o centro, olhando o rolo; guarda-sol listrado."""
    vel, ouro = mat_cor('veludo_s11', '#9c1a28', 0.75), mat_cor('ouro_s11', '#8a6a2a', 0.35)
    e = bpy.data.objects.new('poltrona_s11', None)
    bpy.context.scene.collection.objects.link(e)
    e.parent, e.location, e.rotation_euler = pai, (60 * K_ROLO, 0, 95.5 * K_ROLO), (0, 0, math.pi / 2)
    OBJ['poltrona'] = e
    for nome, tam, c in (('assento', (5.2, 4.4, 1.6), (0, 0, 1.4)), ('encosto', (5.2, 1.2, 5.4), (0, 2.0, 4.0)), ('braco_d', (0.9, 4.4, 2.2), (-2.6, 0, 2.6)),
                         ('braco_e', (0.9, 4.4, 2.2), (2.6, 0, 2.6))):
        o = caixa('polt_' + nome, tam, c, vel, chanfro=0.35)
        o.parent = e
    for sx in (-2.2, 2.2):
        for sy in (-1.8, 1.8):
            o = forma('polt_pe', 'cilindro', (sx, sy, 0.3), ouro, vertices=12, radius=0.3, depth=0.6)
            o.parent = e
    haste = forma('gsol_haste', 'cilindro', (3.6, 2.6, 7), ouro, vertices=12, radius=0.18, depth=14)
    haste.parent = e
    o = forma('gsol', 'cone', (3.6, 2.6, 13.6), mat_cor('gsol_vermelho', '#c8202c', 0.6), vertices=16, radius1=7, radius2=0.2, depth=2.2)
    o.parent = e


def cidade():
    """A cidade mais iluminada do mundo, do outro lado do mar, um pouco apagada pela distância."""
    rnd = random.Random(7)
    vid = bpy.data.materials.new('janelas_s11')
    vid.use_nodes = True
    vid['vestido'] = True
    nt = vid.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.13, 0.16, 0.21, 1)
    b.inputs['Roughness'].default_value = 0.12
    b.inputs['Metallic'].default_value = 0.7
    b.inputs['Emission Color'].default_value = (1.0, 0.78, 0.42, 1)
    tc, br = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeTexBrick')
    br.inputs['Scale'].default_value = 0.4
    br.inputs['Mortar Size'].default_value = 0.35
    br.inputs['Color1'].default_value, br.inputs['Color2'].default_value = (1, 1, 1, 1), (0.15, 0.15, 0.15, 1)
    nt.links.new(tc.outputs['Object'], br.inputs['Vector'])
    mm = nt.nodes.new('ShaderNodeMath')
    mm.operation, mm.inputs[1].default_value = 'MULTIPLY', 0.15
    nt.links.new(br.outputs['Fac'], mm.inputs[0])
    nt.links.new(mm.outputs[0], b.inputs['Emission Strength'])
    OBJ['janelas'] = mm.inputs[1]
    base = V((math.cos(0.41), math.sin(0.41), 0)) * 7000   # do lado oposto à vista do alto do fim da abertura
    for k in range(70):
        lado = V((-base.y, base.x, 0)).normalized()
        p = base + lado * rnd.uniform(-2600, 2600) + base.normalized() * rnd.uniform(-300, 500)
        alt = rnd.uniform(160, 900) * (1.3 if abs((p - base).dot(lado)) < 700 else 0.8)
        caixa(f'predio_{k}', (rnd.uniform(90, 220), rnd.uniform(90, 220), alt), (p.x, p.y, alt / 2 - 40), vid, chanfro=1.0)
    terra = mat_cor('terra_cidade_s11', '#3a4a3a', 0.9)
    caixa('costa_s11', (1400, 6400, 40), (base.x, base.y, -30), terra, giro=math.atan2(base.y, base.x), chanfro=1.0)


# ---------------------------------------------------------------- a multidão: milhares de bonecos de blocos (cópias, sem rosto)

PELES = ('#f1c7a5', '#e0a77e', '#c68a62', '#a86c48', '#7d4a2e', '#5a3420')
CAMISAS = ('#d8343c', '#2f62c8', '#f0c030', '#7a48c8', '#f0702a', '#f4f0e8', '#3a3c44', '#e86aa6', '#2aa0b8', '#8a5a34')   # verde é só do Kromo
CALCAS = ('#23262e', '#35619f', '#5a4a3a', '#3a3c44', '#7a6a58')
CABELOS = ('#1d1b20', '#4a2e1c', '#8a5a34', '#d8b25a', '#2a2420')
NV, NP = 12, 4


def corredor(nome, v, pose):
    """Um boneco de blocos correndo, de frente para +Y, na pose 0..3 do passo."""
    rnd = random.Random(v * 13 + 1)
    pele, cam, cal, cab = (mat_cor('mp_' + c, c, 0.55) for c in (rnd.choice(PELES), rnd.choice(CAMISAS), rnd.choice(CALCAS), rnd.choice(CABELOS)))
    tenis = mat_cor('mp_tenis', '#eceae6', 0.5)
    bm = bmesh.new()
    ang = (0.75, 0.0, -0.75, 0.0)[pose]
    pulo = (0.25, 0.0, 0.25, 0.0)[pose]

    def bloco(tam, centro, mi, giro=0.0, eixo=V((0, 0, 0))):
        r = bmesh.ops.create_cube(bm, size=1.0)
        vs = r['verts']
        bmesh.ops.scale(bm, vec=tam, verts=vs)
        bmesh.ops.translate(bm, vec=centro, verts=vs)
        if giro:
            bmesh.ops.rotate(bm, cent=eixo, matrix=Matrix.Rotation(giro, 3, 'X'), verts=vs)
        for f in {f for vv in vs for f in vv.link_faces}:
            f.material_index = mi
    z0 = pulo
    for s, a in ((-1, ang), (1, -ang)):                         # pernas (calça e tênis)
        bloco(V((0.95, 1.0, 1.7)), V((s * 0.5, 0, z0 + 1.15)), 2, a, V((0, 0, z0 + 2.0)))
        bloco(V((0.97, 1.15, 0.35)), V((s * 0.5, 0.08, z0 + 0.18)), 4, a, V((0, 0, z0 + 2.0)))
    bloco(V((2.0, 1.0, 2.0)), V((0, 0.12, z0 + 3.0)), 1, -0.12, V((0, 0, z0 + 2.0)))     # tronco, inclinado para a frente
    for s, a in ((-1, -ang * 1.1), (1, ang * 1.1)):            # braços
        bloco(V((0.95, 0.95, 1.4)), V((s * 1.48, 0.12, z0 + 3.2)), 1, a, V((0, 0, z0 + 3.85)))
        bloco(V((0.9, 0.9, 0.6)), V((s * 1.48, 0.12, z0 + 2.2)), 0, a, V((0, 0, z0 + 3.85)))
    bloco(V((1.25, 1.25, 1.25)), V((0, 0.2, z0 + 4.65)), 0)                              # cabeça
    for sx in (-0.26, 0.26):                                                              # olhos
        bloco(V((0.16, 0.06, 0.26)), V((sx, 0.85, z0 + 4.78)), 5)
    bloco(V((0.5, 0.06, 0.09)), V((0, 0.85, z0 + 4.38)), 5)                               # boca
    for sx in (-0.29, 0.29):
        bloco(V((0.09, 0.06, 0.12)), V((sx, 0.85, z0 + 4.45)), 5)
    bloco(V((1.35, 1.35, 0.45)), V((0, 0.12, z0 + 5.35)), 3)                             # cabelo
    for ed in bm.edges:
        ed.smooth = False
    o = _malha(nome, bm, [pele, cam, cal, cab, tenis, mat_cor('mp_rosto', '#141414', 0.4)])
    bv = o.modifiers.new('b', 'BEVEL')
    bv.width, bv.segments = 0.06, 1
    return o


ELENCO_MULTIDAO = ('tito', 'cida', 'marcao', 'juca', 'gervasio', 'professora')   # sem o chapéu de cozinheiro e a coroa: viravam a maioria
POSES_CORRIDA = (dict(ombro_d=1.0, ombro_e=-0.8, quadril_d=-0.8, quadril_e=0.7, z=0.35), dict(ombro_d=0.2, ombro_e=-0.1, quadril_d=-0.1, quadril_e=0.15, z=0.0),
                 dict(ombro_d=-0.8, ombro_e=1.0, quadril_d=0.7, quadril_e=-0.8, z=0.35), dict(ombro_d=-0.1, ombro_e=0.2, quadril_d=0.15, quadril_e=-0.1, z=0.0))


def _assa(J, nome, pose):
    """Congela o boneco numa pose de corrida e junta tudo numa malha só, olhando para +Y (como os pontos da multidão)."""
    for l in 'de':
        J['ombro_' + l].rotation_euler = (-pose['ombro_' + l], 0, 0)
        J['quadril_' + l].rotation_euler = (-pose['quadril_' + l], 0, 0)
    J['tronco'].rotation_euler = (0.22, 0, 0)
    J['pescoco'].rotation_euler = (-0.08, 0, 0)
    raiz = J['raiz']
    raiz.location, raiz.rotation_euler = (0, 0, pose['z']), (0, 0, math.pi)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    pecas = []

    def desce(o):
        for c in o.children:
            if c.type in ('MESH', 'CURVE') and not c.hide_render:
                pecas.append(c)
            desce(c)
    desce(raiz)
    novos = []
    for o in pecas:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        me.transform(o.matrix_world)
        x = bpy.data.objects.new(nome + '_p', me)
        bpy.context.scene.collection.objects.link(x)
        novos.append(x)
    bpy.ops.object.select_all(action='DESELECT')
    for x in novos:
        x.select_set(True)
    bpy.context.view_layer.objects.active = novos[0]
    bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active
    o.name = nome
    return o


def elenco_corredores():
    """A multidão feita do elenco (cabelo, roupa e rosto de verdade), em 4 poses de corrida. Troca os bonecos de bloco liso (pedido de 18/12/2026)."""
    global NV
    M.cenario(True)                                   # o motor guarda peças numa coleção desligada; aqui tudo precisa estar à vista para juntar
    guarda, M.MONTANDO['sim'] = M.MONTANDO['sim'], False
    col = bpy.data.collections.new('corredores_s11')
    feitos = 0
    for v, nome in enumerate(ELENCO_MULTIDAO):
        for p, pose in enumerate(POSES_CORRIDA):
            antes = set(bpy.data.objects)
            J = G.Lg.QUEM[nome](nome=f'mul_{nome}_{p}')
            o = _assa(J, f'cr_{v:02d}_{p}', pose)
            for x in [x for x in bpy.data.objects if x not in antes and x != o]:
                bpy.data.objects.remove(x, do_unlink=True)
            for c in list(o.users_collection):
                c.objects.unlink(o)
            col.objects.link(o)
            o['vestido'] = True
            feitos += 1
    NV = len(ELENCO_MULTIDAO)
    M.MONTANDO['sim'] = guarda
    print(f'multidão do elenco: {feitos} bonecos-modelo', flush=True)
    return col


def multidao(excluir):
    """Pontos na referência que gira, com 'giro' (para onde olha), 'var' (cor) e 'fase' (passo). excluir = [(s, r, raio)]."""
    col = elenco_corredores() if os.environ.get('MULTIDAO_BLOCOS') != '1' else None
    if col is None:
        col = bpy.data.collections.new('corredores_s11')
        for v in range(NV):
            for p in range(NP):
                o = corredor(f'cr_{v:02d}_{p}', v, p)
                bpy.context.scene.collection.objects.unlink(o)
                col.objects.link(o)
    rnd = random.Random(21)
    pts = []
    N = int(os.environ.get('MULTIDAO', '12000'))
    N2 = int(os.environ.get('MULTIDAO_FAIXA', '5000'))          # mais gente na faixa do Kromo (a câmera vive ali)
    S1 = float(os.environ.get('JANELA_S', '900'))              # só na frente do braço 0, até S1 de arco: é o que a câmera vê (pedido de 20/12)
    while len(pts) < N + N2:
        r = math.sqrt(rnd.uniform((R_CUBO + 15) ** 2, (R_PISTA - 6) ** 2)) if len(pts) < N else rnd.uniform(R_K - 160, R_PISTA - 5)
        s = rnd.uniform(40 + 12 * rnd.random(), min(S1, 0.6 * r))
        a = s / r
        if any(math.hypot(s - es, r - er) < raio for es, er, raio in excluir):
            continue
        perto_k = math.hypot(s - S_K, r - R_K)
        para = 98.6 + 1.9 * min(1.0, perto_k / 700.0) + rnd.uniform(-0.25, 0.25)   # "dez pessoas, cem, dez mil": param de perto para longe
        pts.append((r * math.cos(a), r * math.sin(a), a, rnd.randrange(NV), rnd.randrange(NP), para))
    me = bpy.data.meshes.new('multidao_pts')
    me.from_pydata([(x, y, 0) for x, y, *_ in pts], [], [])
    at_g = me.attributes.new('giro', 'FLOAT', 'POINT')
    at_v = me.attributes.new('var', 'INT', 'POINT')
    at_f = me.attributes.new('fase', 'INT', 'POINT')
    at_p = me.attributes.new('para', 'FLOAT', 'POINT')
    for i, (_, _, g, v, f, pa) in enumerate(pts):
        at_g.data[i].value, at_v.data[i].value, at_f.data[i].value, at_p.data[i].value = g, v, f, pa * 30 + 1
    o = bpy.data.objects.new('multidao_s11', me)
    bpy.context.scene.collection.objects.link(o)
    o.modifiers.new('gn', 'NODES').node_group = _nos_multidao(col)
    OBJ['multidao'] = o
    print(f'multidão: {len(pts)} bonecos', flush=True)
    return o


def _nos_multidao(col):
    ng = bpy.data.node_groups.new('multidao_s11', 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    n, L = ng.nodes.new, ng.links.new
    ent, sai = n('NodeGroupInput'), n('NodeGroupOutput')
    ci = n('GeometryNodeCollectionInfo')
    ci.inputs['Collection'].default_value = col
    ci.inputs['Separate Children'].default_value = True
    ci.inputs['Reset Children'].default_value = True
    iop = n('GeometryNodeInstanceOnPoints')
    tempo = n('GeometryNodeInputSceneTime')

    def attr(nome, tipo):
        a = n('GeometryNodeInputNamedAttribute')
        a.data_type = tipo
        a.inputs['Name'].default_value = nome
        return a
    giro, var, fase = attr('giro', 'FLOAT'), attr('var', 'INT'), attr('fase', 'INT')

    def op(o, a, b=None, val=None):
        m = n('ShaderNodeMath')
        m.operation = o
        L(a, m.inputs[0])
        if b is not None:
            L(b, m.inputs[1])
        elif val is not None:
            m.inputs[1].default_value = val
        return m.outputs[0]
    passo = op('FLOOR', op('ADD', op('DIVIDE', tempo.outputs['Frame'], val=3.0), fase.outputs['Attribute']))
    pose0 = op('FLOORED_MODULO', passo, val=float(NP))
    parou = op('GREATER_THAN', tempo.outputs['Frame'], attr('para', 'FLOAT').outputs['Attribute'])   # 1 depois que parou: fica na pose 1 (quase em pé)
    pose = op('ADD', pose0, op('MULTIPLY', parou, op('SUBTRACT', op('MULTIPLY', pose0, val=0.0), op('SUBTRACT', pose0, val=1.0))))
    idx = op('ADD', op('MULTIPLY', var.outputs['Attribute'], val=float(NP)), pose)
    cxyz = n('ShaderNodeCombineXYZ')
    L(giro.outputs['Attribute'], cxyz.inputs['Z'])
    L(ent.outputs[0], iop.inputs['Points'])
    L(ci.outputs[0], iop.inputs['Instance'])
    iop.inputs['Pick Instance'].default_value = True
    L(idx, iop.inputs['Instance Index'])
    L(cxyz.outputs[0], iop.inputs['Rotation'])
    L(iop.outputs[0], sai.inputs[0])
    return ng


# ---------------------------------------------------------------- o lugar

PROPS = {}


def lugar_ilha(cena):
    ilha()
    MG.oceano(cena, R_ILHA)
    rolo()
    SP.melhora(fi(0) - 0.05, fi(T_PARA1) + 0.2)
    MG.beira(R_ILHA)
    MG.anel_vivo(R_PISTA, R_ILHA, densidade=float(os.environ.get('DENSO', '1.0')))
    MG.tralha_dos_costumes(R_PISTA)
    MG.pier_e_barcos(R_ILHA, 0.41)
    MG.cidade_porto((14500 * math.cos(0.41), 14500 * math.sin(0.41)), largura=11000, giro=0.41 + math.pi / 2)
    sol = bpy.data.lights.new('sol_s11', 'SUN')
    sol.energy, sol.angle, sol.color = 4.5, math.radians(1.5), (1.0, 0.86, 0.68)   # sol quente de fim de manhã
    s = bpy.data.objects.new('sol_s11', sol)
    cena.collection.objects.link(s)
    s.rotation_euler = (math.radians(42), 0, math.radians(-35))
    OBJ['sol'] = sol
    extras()
    # longe dos atores que a câmera mostra
    multidao([(S_K, R_K, 10), (S_K + 4, R_K + 14, 8), (S_K + 30, R_K, 16), (S_K + 60, R_K, 18), (S_K - 8, R_K - 10, 8), (S_K + 2, R_K - 16, 10),
              (S_K + 70, R_K - 30, 12), (S_K - 30, R_K - 6, 14), (S_K - 3, R_K + 22, 7)]
             + [(ss, RV - 2, 9) for ss in range(30, 125, 8)]                      # o caminho do vovô até o rolo e o pulo do Kromo
             + [(S_K + 2, R_K + 6 + k * 6, 9) for k in range(13)]                 # a volta para casa, andando
             + [(ss, R_K - 12, 6) for ss in range(int(S_K) - 34, int(S_K) + 24, 6)] + [(S_K - 6, R_K - 4, 6)])   # o tio correndo dormindo; o Tito


def sobe_mundo():
    """Troca o céu do motor (degradê de estúdio) pelo céu de verdade do Poly Haven, e deixa a câmera ver até o horizonte."""
    cena = bpy.context.scene
    w = bpy.data.worlds.new('ceu_s11')
    w.use_nodes = True
    nt = w.node_tree
    env = nt.nodes.new('ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(os.path.join(PH, 'kloofendal_48d_partly_cloudy_puresky_4k.hdr'), check_existing=True)
    tc, mp = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value = (0, 0, math.radians(150))
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
    nt.links.new(env.outputs['Color'], nt.nodes['Background'].inputs['Color'])
    nt.nodes['Background'].inputs['Strength'].default_value = 1.0
    OBJ['ceu'] = nt.nodes['Background'].inputs['Strength']
    cena.world = w
    cd = cena.camera.data
    cd.clip_start, cd.clip_end = 0.3, 40000
    if os.environ.get('MOTOR', 'cycles') == 'cycles':
        MG.cycles(cena, int(os.environ.get('AMOSTRAS_C', '96')))
    if os.environ.get('NEVOA', '0') == '1':                     # a caixa de névoa deixava uma faixa no céu e pesava o render (tirada em 20/12)
        MG.ar(cena)
    cena.eevee.use_shadows = True if hasattr(cena.eevee, 'use_shadows') else None


# ---------------------------------------------------------------- objetos de mão

def props(J, meus):
    if 'kromo' in J:
        k = J['kromo']
        pao = M.r6.vazio('sanduiche', (0, 0, 0))
        for i, (c, h) in enumerate((('#d9a05a', 0.32), ('#5aa83a', 0.1), ('#c0392b', 0.12), ('#f0c030', 0.08), ('#d9a05a', 0.32))):
            o = caixa(f'sand_{i}', (1.15, 0.85, h), (0, 0, 0.18 * i + h / 2), mat_cor('sand_' + c, c, 0.7), chanfro=0.08)
            o.parent = pao
        PROPS['sanduiche'] = Ob.poe_em(pao, k, 'pescoco', (0.25, -1.05, 3.75), (0, math.radians(20), 0))
        esc = M.r6.vazio('escova', (0, 0, 0))
        o = forma('esc_cabo', 'cilindro', (-0.9, 0, 0), mat_cor('esc_azul', '#2aa0b8', 0.35), giro=(0, math.pi / 2, 0), vertices=12, radius=0.09, depth=1.8)
        o.parent = esc
        rnd = random.Random(3)
        for i in range(7):
            o = forma(f'esc_esp{i}', 'esfera', (rnd.uniform(-0.1, 0.25), rnd.uniform(-0.15, 0.1), rnd.uniform(-0.2, 0.15)), mat_cor('espuma_boca', '#f7f9fb', 0.4), segments=10, ring_count=6, radius=rnd.uniform(0.12, 0.2))
            o.parent = esc
        PROPS['escova'] = Ob.poe_em(esc, k, 'pescoco', (0.05, -1.0, 3.7), (0, 0, math.radians(-10)))
    if 'cida' in J:
        c = J['cida']
        bolo = M.r6.vazio('bolo', (0, 0, 0))
        forma('bolo_m', 'cilindro', (0, 0, 0.35), mat_cor('bolo_rosa', '#f6b8c8', 0.6), vertices=32, radius=0.85, depth=0.7).parent = bolo
        forma('bolo_c', 'cilindro', (0, 0, 0.74), mat_cor('bolo_cob', '#fdf3f0', 0.4), vertices=32, radius=0.88, depth=0.1).parent = bolo
        forma('bolo_vela', 'cilindro', (0, 0, 1.05), mat_cor('vela_az', '#2f62c8', 0.5), vertices=10, radius=0.06, depth=0.55).parent = bolo
        ch = forma('bolo_chama', 'esfera', (0, 0, 1.45), mat_cor('chama', '#ffb030', 0.3, emite=18.0), segments=10, ring_count=6, radius=0.12)
        ch.scale.z = 1.8
        ch.parent = bolo
        PROPS['chama'] = ch
        PROPS['bolo'] = Ob.poe_em(bolo, c, 'tronco', (0, -1.35, 2.55))
    if 'prefeito' in J:
        tel = caixa('telefone', (0.32, 0.18, 0.95), (0, 0, 0), mat_cor('telefone_preto', '#16171a', 0.3), chanfro=0.06)
        PROPS['telefone'] = Ob.poe_em(tel, J['prefeito'], 'pescoco', (-1.0, -0.15, 4.0), (0, 0, 0))
    if 'juca' in J:                                   # o bebê: fralda e chupeta
        b = J['juca']
        caixa('fralda', (2.15 * 0.45, 1.15 * 0.45, 1.0 * 0.45), (0, 0, 0), mat_cor('fralda', '#f7f9fb', 0.8), chanfro=0.1).parent = None
        f = bpy.data.objects['fralda']
        Ob.poe_em(f, b, 'raiz', (0, 0, 2.05))
        ch = forma('chupeta', 'cilindro', (0, 0, 0), mat_cor('chupeta', '#4aa8e8', 0.3), giro=(math.pi / 2, 0, 0), vertices=16, radius=0.13, depth=0.06)
        Ob.poe_em(ch, b, 'pescoco', (0, -0.98, 3.85), (math.pi / 2, 0, 0))


# ---------------------------------------------------------------- o que se mexe em todo quadro

def gira_mundo(ctx, f, t):
    """O rolo, cada gomo rolando no seu raio, e a multidão: tudo no ângulo fi(t)."""
    OBJ['pivo'].rotation_euler = (0, 0, fi(t))
    chave(OBJ['pivo'], 'rotation_euler', f)
    for g, x in OBJ['gomos']:
        g.rotation_euler = (-(fi(t) - FI0) * x / RHO, 0, 0)
        chave(g, 'rotation_euler', f)
    OBJ['multidao'].rotation_euler = (0, 0, fi(t))
    chave(OBJ['multidao'], 'rotation_euler', f)
    dia_e_noite(f, t)
    for nome, t0, t1 in (('sanduiche', T(11.4), T(12.7)), ('escova', T(12.7), T(13.85)), ('bolo', T(15.9), T(19.4)), ('telefone', 66.9, 72.0)):
        o = PROPS.get(nome)
        if o is not None:
            o.scale = (1.0 if t0 <= t < t1 else 0.001,) * 3
            chave(o, 'scale', f)


def mostra_so(nome, t0, t1):
    def f(ctx, fr, t):
        o = PROPS.get(nome)
        if o is None:
            return
        esc = 1.0 if t0 <= t < t1 else 0.001
        o.scale = (esc,) * 3
        chave(o, 'scale', fr)
    return f


def apaga_vela(t_sopro):
    def f(ctx, fr, t):
        o = PROPS.get('chama')
        if o is None:
            return
        u = min(1.0, max(0.0, (t - t_sopro) / 0.12))
        o.scale = (1 - u + 0.001, 1 - u + 0.001, (1 - u) * 1.8 + 0.001)
        chave(o, 'scale', fr)
    return f


def junto(*fs):
    return lambda ctx, f, t: [x(ctx, f, t) for x in fs if x]


def _catmull(ps, u):
    n = len(ps) - 1
    i = min(n - 1, int(u * n))
    s = u * n - i
    p0, p1, p2, p3 = ps[max(0, i - 1)], ps[i], ps[i + 1], ps[min(n, i + 2)]
    return 0.5 * ((2 * p1) + (-p0 + p2) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s * s + (-p0 + 3 * p1 - 3 * p2 + p3) * s ** 3)


def abertura(ctx, f, t):
    """A câmera do primeiro plano (pedido do usuário): na frente do Kromo, com o rolo atrás; sobe mostrando o rolo inteiro; a panqueca;
    e um zoom para trás até ver a ilha inteira, os milhares correndo, o mar e a cidade. Na referência que gira, depois passada para o mundo."""
    cam = ctx['cena'].camera
    # (t, s à frente do eixo do rolo, r, z) da câmera e da mira, e a lente
    C = [(0.0, S_K + 4.2, R_K - 1.2, 2.4, S_K - 20, R_K + 1, 22, 17),     # de baixo, colado no rosto em desespero, e o rolo enorme atrás dele
         (1.3, S_K + 5.2, R_K - 1.9, 2.3, S_K - 22, R_K + 1, 26, 16),
         (2.9, S_K + 13, R_K - 6, 2.0, S_K - 30, R_K, 48, 14),            # "vem o rolo": o rolo inteiro de pé, o Kromo pequeno
         (4.0, S_K + 18 * K_ROLO, R_K - 8 * K_ROLO, 8.0 * K_ROLO, S_K - 20 * K_ROLO, R_K + 2 * K_ROLO, 22.0 * K_ROLO, 16),
         (5.3, S_K + 48 * K_ROLO, R_K - 22 * K_ROLO, 30.0 * K_ROLO, S_K - 25 * K_ROLO, R_K + 8 * K_ROLO, 26.0 * K_ROLO, 18),
         (6.8, S_K + 70 * K_ROLO, R_K - 40 * K_ROLO, 60.0 * K_ROLO, S_K - 8, R_K + 10, 6.0, 20),
         (8.9, S_K + 260, R_K - 520, 430, S_K + 80, R_K - 260, 0, 20)]     # "a gente é dez mil": do alto, a multidão na frente do braço
    C = [(T(c[0]), *c[1:]) for c in C]
    ts = [c[0] for c in C]
    i = min(len(ts) - 2, max(k for k in range(len(ts)) if ts[k] <= t)) if t > ts[0] else 0
    u = min(1.0, max(0.0, (t - ts[i]) / (ts[i + 1] - ts[i])))
    u = 0.5 - 0.5 * math.cos(math.pi * u)
    gg = (i + u) / (len(ts) - 1)
    pc = _catmull([V((c[1], c[2], c[3])) for c in C], gg)
    pm = _catmull([V((c[4], c[5], c[6])) for c in C], gg)
    lente = C[i][7] + (C[i + 1][7] - C[i][7]) * u
    loc, mira = mundo_de(t, pc.x, pc.y, pc.z), mundo_de(t, pm.x, pm.y, pm.z)
    t68 = T(6.8)
    m = M.cs.mirar(loc, mira).to_matrix()
    ant = cam.get('ant')
    rot = m.to_euler('XYZ', Euler(ant)) if ant else m.to_euler('XYZ')
    cam['ant'] = list(rot)
    cam.location, cam.rotation_euler = loc, rot
    cam.data.lens = lente
    cam.data.dof.focus_distance = (mira - loc).length
    cam.data.dof.aperture_fstop = 4.0 if t < T(1.5) else 5.6 if t < t68 else 22
    for o, c in ((cam, 'location'), (cam, 'rotation_euler'), (cam.data, 'lens'), (cam.data.dof, 'focus_distance'), (cam.data.dof, 'aperture_fstop')):
        chave(o, c, f)


def tropeco(ctx, f, t):
    """O Tito tropeça aos 5,4 s, fica parado no chão e o rolo passa por cima: vira panqueca."""
    J = ctx['J'].get('tito')
    if not J:
        return
    s_para = S_K + 8 + VEL * 0.0
    contato = 5.4 + (s_para - 14.2 - 0.0) / VEL - (S_K + 8 - S_K) / VEL     # quando a parede do rolo chega nele
    toque = math.sqrt(RHO ** 2 - (RHO - 3) ** 2)
    contato = T(5.4) + (8 + S_K - toque - (S_K - 0.0)) / VEL + 0.25
    u = min(1.0, max(0.0, (t - contato) / 0.12))
    J['raiz'].scale = (1.0 + 0.6 * u, 1.0 + 0.6 * u, 1.0 - 0.95 * u)
    chave(J['raiz'], 'scale', f)


def trilha_tropeco():
    """Corre junto até 5,4 s; depois fica parado no mesmo ponto do chão (o mundo continua girando)."""
    tr = corre(S_K + 8, R_K + 13, 0.0, T(5.4))
    t, x, y, g = tr[-1]
    tr.append((T(5.4) + 0.2, x - 0.6 * math.sin(g + math.pi), y + 0.6 * math.cos(g + math.pi), g))
    tr.append((T(9.0), tr[-1][1], tr[-1][2], g))
    return tr


# ---------------------------------------------------------------- os planos

def g(t, **k):
    return (t, k)


CORRE = dict(tronco=0.22)


def cam_local(t, ds, dr, dz):
    return tuple(local(T(t), ds, dr, dz))


HISTORIA = [
    # 1. a regra, num plano só (0 a 8,9 s)
    plano(0.0, 8.90, 'rolo', [(0, 0, 0), (0, 0, 0)], [(0, 0, 1), (0, 0, 1)], (17, 17), (0, 0), 0, 1, nome='a regra', acao=junto(gira_mundo, abertura, tropeco),
          quem=dict(kromo=ator(trilha=corre(S_K, R_K), cara=[(0, 'panico'), (5.5, 'choque'), (6.5, 'panico')], olha=[(0, 0, 0), (5.45, -70, 10), (6.4, 0, 0)], treme=0.01,
                               gestos=[g(-1, **CORRE), g(5.45, tronco=0.12, vira=0.9), g(6.3, **CORRE)]),
                    tito=ator(trilha=trilha_tropeco(), cara=[(0, 'empolgado'), (5.35, 'grito')], gestos=[g(-1, **CORRE), g(5.4, tronco=1.25, ombro_d=2.6, ombro_e=2.6)]),
                    marcao=ator(trilha=corre(S_K + 1, R_K - 12), cara=[(0, 'dorme')], gestos=[g(-1, **CORRE)]),
                    cida=ator(trilha=corre(S_K - 3, R_K + 22), cara=[(0, 'simpatico')], gestos=[g(-1, **CORRE)]))),
    # 2. o bebê de tênis (8,9 a 11,45)
    plano(8.90, 11.45, 'rolo', [cam_local(10.2, 9, -4, 1.6), cam_local(10.2, 6.5, -3.2, 1.3)], [cam_local(10.2, 0, 0, 1.2), cam_local(10.2, 0, 0, 1.0)], (24, 28), (-5, 3), 160, 1,
          segue='juca', soco=[(10.5, 0.07)], nome='bebe de tenis', acao=gira_mundo,
          quem=dict(juca=ator(trilha=corre(S_K + 70, R_K - 30), escala=0.45, cara=[(0, 'bravo'), (10.5, 'orgulho')], gestos=[g(-1, tronco=0.3)], passo=1.1))),
    # 3. almoça e escova os dentes correndo (11,45 a 13,8)
    plano(11.45, 13.80, 'rolo', [cam_local(12.6, 7.5, -8.5, 4.6), cam_local(12.6, 5.5, -9.0, 4.4)], [cam_local(12.6, 0, 0, 4.0), cam_local(12.6, 0, 0, 4.1)], (30, 32), (6, -3), 220, 1,
          segue='kromo', soco=[(12.72, 0.06)], nome='almoca e escova', acao=gira_mundo,
          quem=dict(kromo=ator(trilha=corre(S_K, R_K), cara=[(0, 'riso'), (12.7, 'calma')], gestos=[g(-1, tronco=0.2, ombro_d=2.2, abre_d=0.2), g(12.7, tronco=0.2, ombro_d=2.3, abre_d=0.15)]),
                    tito=ator(trilha=corre(S_K - 6, R_K - 10), cara=[(0, 'simpatico')], gestos=[g(-1, **CORRE)]))),
    # 4. o tio dorme correndo (13,8 a 16,0)
    plano(13.80, 16.00, 'rolo', [cam_local(14.9, 10, 3, 5.0), cam_local(14.9, 8, 2.2, 5.2)], [cam_local(14.9, 0, 0, 4.4), cam_local(14.9, 0, 0, 4.5)], (26, 30), (-4, 2), 200, 1,
          segue='marcao', soco=[(15.1, 0.08)], nome='tio dorme',
          acao=gira_mundo, quem=dict(marcao=ator(trilha=corre(S_K + 1, R_K - 12), cara=[(0, 'dorme')], gestos=[g(-1, tronco=0.18, cab=0.25, tomba=0.2), g(15.1, tronco=0.18, cab=0.35, tomba=-0.15)]))),
    # 5. o aniversário de um segundo (16,0 a 19,3)
    plano(16.00, 19.30, 'rolo', [cam_local(17.6, 7, -9, 4.4), cam_local(17.6, 5, -8.4, 4.2)], [cam_local(17.6, 0, 1.5, 4.0), cam_local(17.6, 0, 1.5, 4.0)], (26, 28), (5, -2), 220, 1,
          segue='kromo', soco=[(18.2, 0.07)], nome='aniversario', acao=junto(gira_mundo, apaga_vela(T(18.25))),
          quem=dict(kromo=ator(trilha=corre(S_K, R_K), cara=[(0, 'neutro'), (16.5, 'empolgado'), (18.1, 'psiu'), (18.5, 'riso'), (19.0, 'choque')], olha=[(16.4, 40, 0), (18.9, 70, 0)],
                               gestos=[g(-1, **CORRE), g(18.1, tronco=0.25, vira=0.55), g(18.6, **CORRE)]),
                    cida=ator(trilha=corre(S_K - 14, R_K + 3.2, T(16.0), T(19.3), ds=9.0 * 3.3 / (T(19.3) - T(16.0))), cara=[(0, 'empolgado'), (18.3, 'cantarola')], gestos=[g(-1, tronco=0.15)]))),
    # 6. só um homem não corre: o prefeito (19,3 a 21,1)
    plano(19.30, 21.10, 'rolo', [(0, 0, 0), (0, 0, 0)], [(0, 0, 0), (0, 0, 0)], (30, 34), (-3, 2), 180, 1, nome='o prefeito', soco=[(20.4, 0.08)], acao=None,
          quem=dict(prefeito=ator((0, 0, 0), cara=[(0, 'orgulho'), (20.4, 'simpatico')], gestos=[g(-1, quadril_d=1.45, quadril_e=1.45, ombro_d=0.4)]))),
]


def prefeito_no_topo(historia):
    """O prefeito vai sentado na poltrona do alto da torre, que gira com o rolo; a câmera olha de baixo, da multidão."""
    p = historia[-1]
    tr, cam, mira = [], [], []
    tt = p['t'][0]
    while tt <= p['t'][1] + 0.3:
        a = fi(tt)
        c, s_ = math.cos(a), math.sin(a)
        x, y = 60 * K_ROLO * c, 60 * K_ROLO * s_                                   # a poltrona: (60, 0) no pivô, olhando para fora
        tr.append((tt, x, y, a + math.pi / 2))
        tt += 0.1
    p['quem']['prefeito']['trilha'] = tr
    p['quem']['prefeito']['z'] = 95.5 * K_ROLO + 1.4
    t0, t1 = p['t']
    a = fi(t0)
    f_ = V((math.cos(a), math.sin(a), 0))
    lado = V((-math.sin(a), math.cos(a), 0))
    base = V((60 * K_ROLO * math.cos(a), 60 * K_ROLO * math.sin(a), 0))
    p['cam'] = [base + f_ * 13 + lado * 6 + V((0, 0, 95.5 * K_ROLO + 2.2)), base + f_ * 9.5 + lado * 4 + V((0, 0, 95.5 * K_ROLO + 2.6))]   # em cima da torre, perto dele: a torre cresceu com o rolo e a câmera de antes ficava dentro da pedra
    p['mira'] = [base + V((0, 0, 95.5 * K_ROLO + 4.5)), base + V((0, 0, 95.5 * K_ROLO + 4.5))]
    p['acao'] = gira_mundo


# ================================================================ do 21 s ao fim (20/12/2026): a história inteira, na voz rápida (tempos da voz, sem T())

Z_TOPO = 95.0 * K_ROLO                    # o tampo da torre do centro
Z_POLT = 95.5 * K_ROLO
R_POLT = 60 * K_ROLO
SV, RV = S_K + 3.5, R_K + 6.5             # o vovô corre do lado do Kromo
CID = V((14500 * math.cos(0.41), 14500 * math.sin(0.41), 0))
LADO_CID = V((-math.sin(0.41), math.cos(0.41), 0))


def _pedra(n):
    """As duas pedras rachadas: ficam paradas no chão, onde o pé do Kromo (1) e a multidão (2) passam."""
    t, ss, r = (47.4, S_K + 0.4, R_K) if n == 1 else (83.6, 180.0, R_K)
    a = fi(t) + ss / r
    return a, V((r * math.cos(a), r * math.sin(a), 0))


def PEDRAS_P(n, dfr, dfora, z):
    """Um ponto perto da pedra n: dfr para a frente da corrida, dfora para fora da ilha."""
    a, p = _pedra(n)
    return p + V((-math.sin(a), math.cos(a), 0)) * dfr + V((math.cos(a), math.sin(a), 0)) * dfora + V((0, 0, z))


def pedra_rachada(nome, pos):
    """A pedra rachada do chão: mais clara que a terra, com uma rachadura escura atravessando."""
    clara = mat_ph('pedra_rachada_s11', 'rock_wall_08', 0.05, tinta=(1.25, 1.2, 1.1))
    o = forma(nome, 'cilindro', (pos.x, pos.y, 0.05), clara, vertices=24, radius=1.6, depth=0.22)
    o.scale = (1.35, 1.0, 1.0)
    o.rotation_euler.z = math.atan2(pos.y, pos.x)
    _gasta(o, forca=0.25, escala=1.2, sub=2)
    r = caixa(nome + '_racha', (3.8, 0.32, 0.12), (pos.x, pos.y, 0.2), mat_cor('racha_s11', '#141414', 0.9), giro=math.atan2(pos.y, pos.x) + 0.5, chanfro=0.04)
    return o


def extras():
    """O que a segunda metade da história pede: as pedras rachadas, o cabo gigante até a cidade, as luzes da cidade e os fogos da festa."""
    for n in (1, 2):
        pedra_rachada(f'pedra_rachada_{n}', _pedra(n)[1])
    # o cabo: sai de um eixo no meio da torre, atrás da poltrona, e vai pelo alto até a cidade
    metal = mat_cor('eixo_s11', '#2a2c30', 0.35)
    forma('eixo_s11', 'cilindro', (0, 0, Z_TOPO + 14), metal, vertices=48, radius=11, depth=28)
    forma('eixo_anel_s11', 'anel', (0, 0, Z_TOPO + 22), mat_cor('cobre_s11', '#b8662a', 0.3), major_radius=11.5, minor_radius=1.6, major_segments=48, minor_segments=8)
    cu = bpy.data.curves.new('cabo_s11', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', 9.0, 4
    sp = cu.splines.new('BEZIER')
    pts = [V((0, 0, Z_TOPO + 26)), V((0, 0, Z_TOPO + 26)).lerp(CID, 0.08) + V((0, 0, 60)), V((0, 0, 0)).lerp(CID, 0.5) + V((0, 0, 380)), CID + V((0, 0, 420))]
    sp.bezier_points.add(len(pts) - 1)
    for bp, q in zip(sp.bezier_points, pts):
        bp.co, bp.handle_left_type, bp.handle_right_type = q, 'AUTO', 'AUTO'
    ob = bpy.data.objects.new('cabo_s11', cu)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(mat_cor('cabo_borracha_s11', '#101113', 0.55))
    OBJ['cabo'] = pts
    # as luzes da cidade, em quatro grupos que apagam um depois do outro
    rnd = random.Random(31)
    OBJ['luzes'] = []
    for k in range(4):
        m = mat_cor(f'luz_cidade_{k}', '#ffc870', 0.4, emite=60.0)
        OBJ['luzes'].append(next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Strength'])
    quant = (220, 110, 90, 60)
    for k, q in enumerate(quant):
        base = forma(f'luz_base_{k}', 'esfera', (0, 0, -900), bpy.data.materials[f'luz_cidade_{k}'], segments=8, ring_count=6, radius=1)
        for j in range(q):
            c = base.copy()
            bpy.context.scene.collection.objects.link(c)
            p = CID + LADO_CID * rnd.uniform(-4200, 4200) + (CID.normalized()) * rnd.uniform(-1200, 900)
            c.location = (p.x, p.y, rnd.uniform(20, 600))
            c.scale = (rnd.uniform(9, 16),) * 3
    # os fogos da festa: bolas de pontos de luz que abrem no céu da cidade
    OBJ['fogos'] = []
    cores = ('#ff4060', '#40c8ff', '#ffd040', '#a060ff', '#60ff90')
    for k, tf in enumerate((50.2, 50.75, 51.3, 51.65, 52.05, 52.55, 54.15, 54.55, 54.95, 55.3)):
        e = bpy.data.objects.new(f'fogo_{k}', None)
        bpy.context.scene.collection.objects.link(e)
        p = CID + LADO_CID * rnd.uniform(-3200, 3200) + V((0, 0, rnd.uniform(900, 1700)))
        e.location = p
        m = mat_cor(f'fogo_cor_{k}', cores[k % len(cores)], 0.4, emite=90.0)
        for j in range(40):
            z = rnd.uniform(-1, 1)
            ang = rnd.uniform(0, 2 * math.pi)
            q = V((math.sqrt(1 - z * z) * math.cos(ang), math.sqrt(1 - z * z) * math.sin(ang), z))
            b = forma(f'fogo_{k}_{j}', 'esfera', tuple(q), m, segments=8, ring_count=6, radius=0.05)
            b.parent = e
        e.scale = (0.001,) * 3
        OBJ['fogos'].append((e, tf))


def dia_e_noite(f, t):
    """Dia até a cidade apagar; o fim da tarde quando ela apaga; a noite no fim. E os fogos e as luzes da cidade."""
    if t < 103.2:
        ceu, sol, cor = 1.0, 4.5, (1.0, 0.86, 0.68)
    elif t < 108.15:
        ceu, sol, cor = 0.16, 1.1, (1.0, 0.48, 0.28)
    else:
        ceu, sol, cor = 0.035, 0.22, (0.55, 0.65, 1.0)
    if 'ceu' in OBJ:
        OBJ['ceu'].default_value = ceu
        OBJ['ceu'].keyframe_insert('default_value', frame=f)
    if 'sol' in OBJ:
        OBJ['sol'].energy, OBJ['sol'].color = sol, cor
        chave(OBJ['sol'], 'energy', f)
        chave(OBJ['sol'], 'color', f)
    for k, (e, tf) in enumerate(OBJ.get('fogos', ())):
        d = t - tf
        esc = 0.001 if d < 0 or d > 1.3 else 420 * (1 - (1 - min(1.0, d / 0.45)) ** 3)
        e.scale = (esc,) * 3
        chave(e, 'scale', f)
    apaga = (105.62, 106.32, 106.88, 107.68)          # "apagou. Uma luz. Dez luzes. Todas."
    for k, ent in enumerate(OBJ.get('luzes', ())):
        festa = 1.0 + 0.8 * (49.9 < t < 56.6) * (0.5 + 0.5 * math.sin(t * 9 + k))
        ent.default_value = 0.0 if t >= apaga[k] else 60.0 * festa * (2.5 if t >= 103.2 else 1.0)
        ent.keyframe_insert('default_value', frame=f)


def R(t, s, r, z):
    return tuple(mundo_de(t, s, r, z))


def _pt(t, p):
    return tuple(p) if isinstance(p, Vector) else R(t, *p)


def pl(t0, t1, nome, cam, mira, lente=(24, 26), giro=(0, 0), luz=200, sai=1, quem=None, acao=None, **k):
    """Um plano com câmera e mira na referência que gira (s, r, z) ou em pontos do mundo (Vector), no começo e no fim."""
    return plano(t0, t1, 'rolo', [_pt(t0, cam[0]), _pt(t1, cam[1])], [_pt(t0, mira[0]), _pt(t1, mira[1])], lente, giro, luz, sai, nome=nome, quem=quem,
                 acao=junto(gira_mundo, acao), **k)


def fica(s, r, t0, t1, vira=0.0, ds=0.0, dr=0.0):
    """Parado (ou andando ds, dr por segundo) na referência que gira; vira = quanto gira o corpo (pi: de costas para onde corre)."""
    out, t = [], t0
    while t <= t1 + 1e-6:
        ss, rr = s + ds * (t - t0), r + dr * (t - t0)
        p = mundo_de(t, ss, rr)
        out.append((t, p.x, p.y, giro_de(t, ss, rr) + vira))
        t += 1 / 30
    return out


def trilha_prefeito(t0, t1):
    out, t = [], t0
    while t <= t1 + 1e-6:
        a = fi(t)
        out.append((t, R_POLT * math.cos(a), R_POLT * math.sin(a), a + math.pi / 2))
        t += 1 / 30
    return out


SENTA = dict(quadril_d=1.45, quadril_e=1.45)
FONE = dict(quadril_d=1.45, quadril_e=1.45, ombro_e=2.5, abre_e=0.3)


def prefeito_s(t0, t1, cara, gestos=None, fala=None, olha=()):
    return ator(trilha=trilha_prefeito(t0 - 0.4, t1 + 0.4), z=Z_POLT + 1.4, cara=cara, gestos=gestos or [g(-1, ombro_d=0.4, **SENTA)], fala=fala, olha=olha, passo=0.0)


def kromo_c(t0, t1, **k):
    return ator(trilha=corre(S_K, R_K, t0 - 0.4, t1 + 0.4), **k)


def vovo_c(t0, t1, **k):
    return ator(trilha=corre(SV, RV, t0 - 0.4, t1 + 0.4), **k)


def no_topo(t0, t1, s=14, r=150, vira=math.pi, **k):
    """O Kromo em pé no tampo da torre, perto da poltrona."""
    return ator(trilha=fica(s, r, t0 - 0.4, t1 + 0.4, vira=vira), z=Z_TOPO, passo=0.0, **k)


def s_parede(z):
    """Onde fica a parede do rolo (arco à frente do eixo) na altura z."""
    return math.sqrt(max(0.0, RHO ** 2 - (RHO - z) ** 2))


def escalada(t0, t1, z0, z1, r):
    """O Kromo subindo a parede do rolo: a trilha colada na pedra e a altura em degraus, um braço de cada vez."""
    tr, gs, t, k = [], [], t0 - 0.4, 0
    while t <= t1 + 0.4:
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        z = z0 + (z1 - z0) * u
        zc = min(z + 5.0, RHO) if z < RHO else z            # abaixo do eixo a parede avança por cima da cabeça; acima, o pé é o mais largo
        ss = s_parede(zc) + 1.8
        p = mundo_de(t, ss, r)
        tr.append((t, p.x, p.y, giro_de(t, ss, r) + math.pi))
        t += 1 / 30
    t = t0
    while t <= t1 + 0.2:
        u = min(1.0, (t - t0) / (t1 - t0))
        z = z0 + (z1 - z0) * u
        gs.append(g(t, z=z, tronco=-0.15, ombro_d=2.9 if k % 2 else 1.6, ombro_e=1.6 if k % 2 else 2.9, quadril_d=0.6 if k % 2 else -0.2, quadril_e=-0.2 if k % 2 else 0.6))
        t += 0.2
        k += 1
    return tr, gs


def cam_subida(t):
    """A câmera da subida anda junto com o Kromo, de lado e um pouco para fora da pedra: (câmera, mira, lente). Longe, ele sumia no rolo."""
    baixo = t < 65.43
    t0, t1, z0, z1 = (64.18, 65.40, 9.0, 48.0) if baixo else (65.44, 66.70, 118.0, 178.0)
    u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    z = z0 + (z1 - z0) * u
    ss = s_parede(min(z + 5.0, RHO) if z < RHO else z) + 1.8
    k = mundo_de(t, ss, RV - 3, z)
    a = fi(t) + ss / (RV - 3)
    fr, fora = V((-math.sin(a), math.cos(a), 0)), V((math.cos(a), math.sin(a), 0))
    d = (fr * 13 - fora * (13 - 4 * u) + V((0, 0, -5 + 3 * u))) if baixo else (fr * (15 - 3 * u) - fora * (12 - 3 * u) + V((0, 0, 3 + 4 * u)))
    return k + V((0, 0, 3)) + d, k + V((0, 0, 3.4)), 27.0 + 3 * u


def filma_subida(ctx, f, t):
    cam = ctx['cena'].camera
    loc, mira, lente = cam_subida(t)
    cam.location, cam.rotation_euler = loc, M.cs.mirar(loc, mira)
    cam.data.lens, cam.data.dof.focus_distance = lente, (mira - loc).length
    for o, c in ((cam, 'location'), (cam, 'rotation_euler'), (cam.data, 'lens'), (cam.data.dof, 'focus_distance')):
        chave(o, c, f)

def _anda(s, r, t0, t1, vel=4.0, fora=True):
    """Andando no chão parado (depois que tudo parou), para fora da ilha."""
    out, t = [], t0
    while t <= t1 + 1e-6:
        rr = r + vel * (t - t0)
        a = fi(t) + s / rr
        out.append((t, rr * math.cos(a), rr * math.sin(a), a + math.pi / 2))
        t += 1 / 30
    return out


def corre_parado_chao(s, r, t0, t1):
    """O tio: continua correndo no chão que parou (anda VEL por segundo na volta)."""
    return corre(s, r, t0, t1, ds=VEL)


def cabo(u):
    p = OBJ.get('cabo') or [V((0, 0, Z_TOPO + 26)), V((0, 0, 0)).lerp(CID, 0.5) + V((0, 0, 380)), CID + V((0, 0, 420))]
    return p[0].lerp(p[-1], u) + V((0, 0, 60 * math.sin(math.pi * u)))


_t21 = T(21.10)
_e1 = escalada(64.18, 65.40, 9.0, 48.0, RV - 3)
_e2 = escalada(65.44, 66.70, 118.0, 178.0, RV - 3)
TOPO_K = (14, 150)
PRE = (0, R_POLT, Z_POLT + 5.4)              # a cabeça do prefeito sentado


def tito_inteiro(ctx, f, t):
    """O Tito vira panqueca no começo; nos planos seguintes ele volta inteiro."""
    J = ctx['J'].get('tito')
    if J:
        J['raiz'].scale = (1, 1, 1)
        chave(J['raiz'], 'scale', f)


def pulo_trilha(t0, t1):
    """O Kromo volta correndo até o vovô e pula na parede (de frente para o rolo), sem entrar na pedra."""
    out, t = [], t0
    while t <= t1 + 1e-6:
        ss = max(44.0, 60 - 14 * max(0.0, t - 62.5))
        p = mundo_de(t, ss, RV - 3)
        out.append((t, p.x, p.y, giro_de(t, ss, RV - 3) + math.pi))
        t += 1 / 30
    return out

RESTO = [
    # 7. ele mora lá em cima do rolo, numa poltrona
    pl(_t21, 23.70, 'mora la em cima', [(22, R_POLT + 55, Z_TOPO + 14), (12, R_POLT + 32, Z_TOPO + 9)], [PRE, PRE], (26, 30), (-4, 2), 220, -1, soco=[(23.16, 0.06)],
       quem=dict(prefeito=prefeito_s(_t21, 23.7, [(0, 'orgulho'), (22.4, 'simpatico')]))),
    # 8. subir no rolo é proibido
    pl(23.74, 25.32, 'proibido', [(S_K + 6, R_K - 2.6, 1.6), (S_K + 5.2, R_K - 2.2, 1.3)], [(S_K - 10, R_K + 0.5, 12), (S_K - 12, R_K, 17)], (18, 17), (5, -2), 200, 1, soco=[(24.7, 0.08)],
       quem=dict(kromo=kromo_c(23.74, 25.32, cara=[(0, 'desconfiado'), (24.6, 'bravo')], olha=[(0, -40, 25)], gestos=[g(-1, **CORRE)]))),
    # 9. do outro lado da ilha, a cidade mais bonita do mundo
    pl(25.36, 29.12, 'a cidade', [(S_K - 2, R_K + 8, 5.2), (S_K + 10, R_K + 70, 330)], [(S_K, R_K, 4.4), CID + V((0, 0, 300))], (22, 30), (0, 0), 220, -1,
       quem=dict(kromo=kromo_c(25.36, 29.12, cara=[(0, 'uau'), (28.3, 'apaixonado')], olha=[(0, 0, 10)], gestos=[g(-1, **CORRE)]))),
    # 10. é pra lá que a gente corre, a vida inteira
    pl(29.16, 31.40, 'a vida inteira', [(S_K + 2, R_K - 9, 3.0), (S_K + 4, R_K - 8, 3.4)], [(S_K, R_K, 3.8), (S_K + 1, R_K, 3.8)], (28, 30), (3, -1), 200, 1, acao=tito_inteiro,
       quem=dict(kromo=kromo_c(29.16, 31.40, cara=[(0, 'calma'), (30.5, 'choro')], gestos=[g(-1, **CORRE)]),
                 tito=ator(trilha=corre(S_K - 6, R_K - 4, 28.8, 31.8), cara=[(0, 'calma')], gestos=[g(-1, **CORRE)]))),
    # 11. meu avô corre há oitenta anos; o mais rápido; o mais teimoso
    pl(31.42, 35.32, 'o avo', [(SV + 8, RV + 3, 4.0), (SV + 5.5, RV + 2.2, 4.5)], [(SV, RV, 4.4), (SV, RV, 4.4)], (26, 32), (-4, 2), 200, -1, soco=[(33.44, 0.06), (34.74, 0.08)],
       quem=dict(vovo=vovo_c(31.42, 35.32, cara=[(0, 'simpatico'), (33.1, 'orgulho'), (34.5, 'bravo')], gestos=[g(-1, **CORRE), g(33.2, tronco=0.3, ombro_d=0.9, ombro_e=0.9)]),
                 kromo=kromo_c(31.42, 35.32, cara=[(0, 'riso')], gestos=[g(-1, **CORRE)]))),
    # 12. um dia, ele me disse uma coisa estranha
    pl(35.36, 37.20, 'coisa estranha', [(S_K + 12, R_K + 3, 4.8), (S_K + 10, R_K + 3.2, 4.6)], [(S_K + 1.5, R_K + 3.2, 4.2), (S_K + 1.5, R_K + 3.2, 4.2)], (26, 28), (4, -2), 200, 1,
       quem=dict(vovo=vovo_c(35.36, 37.2, cara=[(0, 'desconfiado')], olha=[(0, -50, 0)], gestos=[g(-1, **CORRE)]),
                 kromo=kromo_c(35.36, 37.2, cara=[(0, 'simpatico')], olha=[(0, 50, 0)], gestos=[g(-1, **CORRE)]))),
    # 13. "Kromo, em oitenta anos, a cidade nunca chegou mais perto. E o rolo também não."
    pl(37.24, 41.42, 'fala do avo', [(SV + 4.8, RV + 0.8, 4.7), (SV + 4.2, RV + 0.6, 4.6)], [(SV, RV, 4.5), (SV, RV, 4.5)], (32, 36), (-3, 1), 200, -1, soco=[(41.12, 0.08)],
       quem=dict(vovo=vovo_c(37.24, 41.42, cara=[(0, 'desconfiado'), (40.4, 'calma')], fala=(37.24, 41.3), olha=[(0, -40, 0), (40.4, 30, 15)], gestos=[g(-1, **CORRE)]))),
    # 14. eu ri, ele riu, mas ficou olhando pro rolo
    pl(41.46, 43.72, 'riram', [(S_K + 3, R_K + 16, 4.5), (S_K + 2, R_K + 14, 4.6)], [(S_K + 1.5, R_K + 3, 4.2), (S_K + 1, R_K + 3.5, 4.4)], (26, 30), (2, -2), 200, 1,
       quem=dict(kromo=kromo_c(41.46, 43.72, cara=[(0, 'riso')], gestos=[g(-1, **CORRE)]),
                 vovo=vovo_c(41.46, 43.72, cara=[(0, 'calma'), (41.98, 'riso'), (42.6, 'desconfiado')], olha=[(0, -40, 0), (42.6, 80, 10)], gestos=[g(-1, **CORRE), g(42.6, tronco=0.15, vira=0.8)]))),
    # 15. no chão tem uma pedra rachada
    plano(43.74, 46.26, 'rolo', [tuple(PEDRAS_P(1, 6.5, -2.4, 1.1)), tuple(PEDRAS_P(1, 4.5, -1.8, 0.8))], [tuple(PEDRAS_P(1, 0, 0, 0.2)), tuple(PEDRAS_P(1, 0, 0, 0.2))], (30, 34), (3, -1), 160, -1,
          nome='pedra rachada', soco=[(45.68, 0.08)], acao=gira_mundo, quem=dict()),
    # 16. toda manhã ela passa debaixo do meu pé; a mesma pedra
    plano(46.28, 49.92, 'rolo', [tuple(PEDRAS_P(1, 3.5, -5.5, 1.3)), tuple(PEDRAS_P(1, 2.5, -4.8, 1.0))], [tuple(PEDRAS_P(1, 0, 0, 0.6)), tuple(PEDRAS_P(1, 0, 0, 0.4))], (24, 30), (-2, 2), 180, 1,
          nome='mesma pedra', soco=[(47.98, 0.07)], acao=gira_mundo,
          quem=dict(kromo=kromo_c(46.28, 49.92, cara=[(0, 'desconfiado'), (48.9, 'choque')], olha=[(0, 0, -35)], gestos=[g(-1, **CORRE)]))),
    # 17. um dia a cidade fez festa: fogos, luzes, música
    pl(49.94, 53.06, 'festa', [(S_K + 30, R_K + 40, 700), (S_K + 40, R_K + 40, 720)], [CID + V((0, 0, 750)), CID + V((0, 0, 800))], (85, 95), (0, 0), 200, -1, quem=dict()),
    # 18. e o rolo acelerou
    pl(53.08, 54.02, 'acelerou', [(S_K + 5, R_K - 1.6, 3.0), (S_K + 4.4, R_K - 1.3, 2.7)], [(S_K - 15, R_K + 0.5, 14), (S_K - 15, R_K + 0.5, 16)], (18, 16), (6, -6), 220, 1, curva='bate', treme=0.025,
       soco=[(53.48, 0.1)], quem=dict(kromo=kromo_c(53.08, 54.02, cara=[(0, 'panico')], treme=0.015, gestos=[g(-1, tronco=0.35)]))),
    # 19. no outro dia, outra festa
    pl(54.06, 55.52, 'outra festa', [(S_K + 60, R_K + 30, 700), (S_K + 64, R_K + 30, 710)], [CID + LADO_CID * 1500 + V((0, 0, 900)), CID + LADO_CID * 1300 + V((0, 0, 950))], (110, 120), (0, 0), 200, -1,
       quem=dict()),
    # 20. o rolo acelerou de novo
    pl(55.54, 56.66, 'acelerou de novo', [(S_K + 42, R_K - 30, 2.0), (S_K + 36, R_K - 28, 2.4)], [(S_K - 10, R_K - 10, 60), (S_K - 10, R_K - 10, 66)], (16, 15), (-5, 5), 220, 1, curva='bate', treme=0.03,
       soco=[(55.9, 0.1)], quem=dict(kromo=kromo_c(55.54, 56.66, cara=[(0, 'panico')], gestos=[g(-1, tronco=0.4)]))),
    # 21. no terceiro dia, o vovô começou a ficar pra trás
    pl(56.68, 59.16, 'vovo cansa', [(S_K - 2, R_K + 19, 4.2), (S_K - 5, R_K + 17, 4.4)], [(S_K - 2, R_K + 5, 4.0), (S_K - 8, R_K + 5, 4.0)], (28, 30), (3, -2), 200, -1,
       quem=dict(vovo=ator(trilha=corre(SV, RV, 56.3, 59.6, ds=-4.0), cara=[(0, 'calma'), (57.8, 'choro')], gestos=[g(-1, **CORRE), g(57.8, tronco=0.45, cab=0.3)]),
                 kromo=kromo_c(56.68, 59.16, cara=[(0, 'calma'), (58.7, 'choque')], olha=[(58.6, -70, 0)], gestos=[g(-1, **CORRE), g(58.6, tronco=0.15, vira=0.7)]))),
    # 22. um passo, dois passos; o rolo encostando no calcanhar dele
    pl(59.20, 62.46, 'calcanhar', [(58, RV - 8, 1.6), (47, RV - 7, 1.2)], [(46, RV, 6), (33, RV, 9)], (20, 18), (-4, 3), 520, 1, soco=[(59.34, 0.05), (60.02, 0.06), (61.74, 0.1)],
       quem=dict(vovo=ator(trilha=corre(48, RV, 58.8, 62.9, ds=-(48 - 33) / 3.0), cara=[(0, 'choro'), (61.0, 'panico')],
                           gestos=[g(-1, tronco=0.5, cab=0.3), g(61.0, tronco=0.6, cab=0.4, ombro_d=0.6, ombro_e=0.6)]))),
    # 23. eu não pensei; eu pulei no rolo
    pl(62.50, 64.16, 'pulei', [(64, RV - 14, 6.0), (60, RV - 12, 9.0)], [(44, RV - 3, 7), (42, RV - 3, 13)], (20, 22), (4, -3), 220, -1, curva='bate', soco=[(63.34, 0.1)],
       quem=dict(kromo=ator(trilha=pulo_trilha(62.1, 64.6), cara=[(0, 'bravo'), (63.3, 'berro')],
                            gestos=[g(-1, tronco=0.4, ombro_d=-0.6, ombro_e=0.6), g(63.2, tronco=-0.1, ombro_d=2.9, ombro_e=2.9, z=9.0)]),
                 vovo=ator(trilha=fica(33, RV, 62.1, 64.6), passo=0.6, cara=[(0, 'panico'), (63.5, 'choque2')], gestos=[g(-1, tronco=0.6, cab=0.4)]))),
    # 24. o proibido. subi, subi
    pl(64.18, 65.42, 'subi', [(62, R_PISTA + 90, 40), (72, R_PISTA + 90, 56)], [(s_parede(14) + 2, RV - 3, 14), (s_parede(50) + 2, RV - 3, 50)], (30, 32), (-3, 3), 650, 1, acao=filma_subida,
       quem=dict(kromo=ator(trilha=_e1[0], gestos=_e1[1], cara=[(0, 'bravo')], olha=[(0, 0, 30)], passo=0.0),
                 vovo=ator(trilha=fica(33, RV, 63.8, 65.8), passo=0.0, cara=[(0, 'choque')], olha=[(0, 0, 40)], gestos=[g(-1, cab=-0.4)]))),
    # 25. subi até o topo
    pl(65.44, 66.96, 'ate o topo', [(70, R_PISTA + 90, 150), (40, R_PISTA + 80, 196)], [(s_parede(120) + 2, RV - 3, 125), (4, RV - 3, 181)], (30, 30), (3, -3), 650, -1, acao=filma_subida, soco=[(66.58, 0.08)],
       quem=dict(kromo=ator(trilha=_e2[0], gestos=_e2[1], cara=[(0, 'bravo'), (66.5, 'uau')], olha=[(0, 0, 30)], passo=0.0))),
    # 26. lá em cima, o prefeito tava no telefone
    pl(66.98, 68.82, 'no telefone', [(20, 146.5, Z_TOPO + 6.2), (18.5, 147.5, Z_TOPO + 6.0)], [PRE, PRE], (30, 34), (-3, 1), 200, 1,
       quem=dict(prefeito=prefeito_s(66.98, 68.82, [(0, 'simpatico')], gestos=[g(-1, **FONE)]),
                 kromo=no_topo(66.98, 68.82, cara=[(0, 'desconfiado')], gestos=[g(-1, tronco=0.35, ombro_d=0.3, ombro_e=0.3)]))),
    # 27. "Pode ligar as luzes da festa. Os corredores tão rápidos hoje."
    pl(68.86, 71.72, 'pode ligar', [(3.2, R_POLT + 9, Z_POLT + 5.6), (2.4, R_POLT + 7.4, Z_POLT + 5.4)], [PRE, PRE], (32, 36), (3, -2), 200, -1, soco=[(70.94, 0.07)],
       quem=dict(prefeito=prefeito_s(68.86, 71.72, [(0, 'maldoso'), (70.4, 'riso')], gestos=[g(-1, **FONE)], fala=(68.86, 71.6)))),
    # 28. atrás da poltrona, um cabo gigante; ia direto até a cidade
    pl(71.76, 74.96, 'cabo gigante', [V((0, 0, Z_TOPO + 34)) - LADO_CID * 70 - CID.normalized() * 45, V((0, 0, Z_TOPO + 60)) - LADO_CID * 110 - CID.normalized() * 80], [V((0, 0, Z_TOPO + 24)), cabo(0.25)], (24, 30), (0, 0), 200, 1, soco=[(73.16, 0.08)],
       quem=dict(prefeito=prefeito_s(71.76, 74.96, [(0, 'maldoso')], gestos=[g(-1, **FONE)]))),
    # 29. ele não era prefeito de ninguém: era o homem mais rico da cidade
    pl(74.98, 77.74, 'mais rico', [(-4, R_POLT + 6, Z_POLT + 2.6), (-3, R_POLT + 5, Z_POLT + 3.0)], [PRE, PRE], (26, 30), (-5, 2), 200, -1, soco=[(76.92, 0.08)],
       quem=dict(prefeito=prefeito_s(74.98, 77.74, [(0, 'maldoso'), (76.6, 'riso')], gestos=[g(-1, ombro_d=0.5, ombro_e=0.5, abre_d=0.6, abre_e=0.6, **SENTA)]))),
    # 30. e a gente era a bateria dele
    pl(77.78, 79.32, 'bateria', [(9.5, 150.6, Z_TOPO + 4.6), (10.3, 150.4, Z_TOPO + 4.5)], [(14, 150, Z_TOPO + 4.4), (14, 150, Z_TOPO + 4.4)], (32, 36), (4, -3), 200, 1, soco=[(78.74, 0.1)],
       quem=dict(kromo=no_topo(77.78, 79.32, cara=[(0, 'choque'), (78.7, 'choque2')], gestos=[g(-1, tronco=-0.1, ombro_d=0.4, ombro_e=0.4)]))),
    # 31. aí eu juntei tudo: a cidade nunca chega, o rolo nunca chega
    pl(79.34, 82.96, 'juntei tudo', [(10.5, 147, Z_TOPO + 4.8), (12.5, 154, Z_TOPO + 5.0)], [(14, 150, Z_TOPO + 4.4), (14, 150, Z_TOPO + 4.4)], (30, 34), (-6, 6), 200, -1,
       soco=[(81.2, 0.06), (82.48, 0.07)], quem=dict(kromo=no_topo(79.34, 82.96, cara=[(0, 'desconfiado'), (80.6, 'calma'), (82.1, 'desconfiado')], olha=[(0, 30, 10), (81.7, -30, -10)]))),
    # 32. a pedra sempre volta
    plano(82.98, 84.30, 'rolo', [tuple(PEDRAS_P(2, 5.0, -3.0, 1.1)), tuple(PEDRAS_P(2, 4.0, -2.4, 0.8))], [tuple(PEDRAS_P(2, 0, 0, 0.2)), tuple(PEDRAS_P(2, 0, 0, 0.2))], (32, 36), (2, -2), 160, 1,
          nome='pedra volta', soco=[(83.82, 0.08)], acao=gira_mundo, quem=dict()),
    # 33. o rolo nunca correu atrás da gente
    pl(84.32, 86.12, 'nunca correu', [(S_K + 24, R_K - 42, 6), (S_K + 20, R_K - 36, 9)], [(0, R_K - 20, 60), (0, R_K - 20, 70)], (18, 18), (-3, 3), 220, -1, quem=dict()),
    # 34. quem gira é o chão; e quem gira o chão somos nós
    pl(86.14, 89.06, 'quem gira', [(45, R_K - 170, 230), (52, R_K - 170, 236)], [(120, R_K - 60, 0), (140, R_K - 60, 0)], (24, 26), (0, 0), 220, 1, soco=[(86.98, 0.08), (88.6, 0.1)], quem=dict()),
    # 35. eu gritei: PAREM DE CORRER!
    pl(89.08, 90.46, 'parem', [(22, 150, Z_TOPO + 1.4), (21.4, 150, Z_TOPO + 1.2)], [(14, 150, Z_TOPO + 4.8), (14, 150, Z_TOPO + 5.0)], (20, 18), (6, -4), 220, -1, curva='bate', treme=0.02,
       soco=[(89.72, 0.12)], quem=dict(kromo=no_topo(89.08, 90.46, vira=0.0, cara=[(0, 'bravo'), (89.7, 'berro')], gestos=[g(-1, tronco=-0.2, ombro_d=2.6, ombro_e=2.6, abre_d=0.6, abre_e=0.6)]))),
    # 36. "Tá maluco? Vai todo mundo virar panqueca!"
    pl(90.50, 93.72, 'ta maluco', [(S_K + 14, R_K + 11, 4.3), (S_K + 13, R_K + 12, 4.5)], [(S_K + 8, R_K + 13, 4.6), (S_K + 8, R_K + 13, 4.6)], (28, 32), (-4, 3), 200, 1, soco=[(93.12, 0.1)], acao=tito_inteiro,
       quem=dict(tito=ator(trilha=corre(S_K + 8, R_K + 13, 90.1, 94.1), cara=[(0, 'bravo'), (91.6, 'grito')], fala=(91.62, 93.6), olha=[(0, 0, 30)], gestos=[g(-1, **CORRE), g(92.3, tronco=0.1, ombro_d=2.0)]))),
    # 37. o primeiro a parar foi o vovô
    pl(93.76, 95.16, 'vovo parou', [(SV + 9, RV + 2, 4.0), (SV + 8, RV + 1.6, 4.2)], [(SV, RV, 4.2), (SV, RV, 4.2)], (26, 30), (3, -2), 200, -1, soco=[(94.82, 0.08)],
       quem=dict(vovo=vovo_c(93.76, 95.16, cara=[(0, 'calma'), (94.6, 'orgulho')], gestos=[g(-1, **CORRE), g(94.6, tronco=-0.1, ombro_d=0.1, ombro_e=0.1)]))),
    # 38. o rolo não andou um centímetro
    pl(95.18, 96.92, 'nem um centimetro', [(SV + 10, RV - 6, 3.0), (SV + 9, RV - 5.5, 3.2)], [(SV - 14, RV, 9), (SV - 14, RV, 9)], (20, 22), (0, 0), 200, 1, soco=[(96.2, 0.08)],
       quem=dict(vovo=ator(trilha=corre(SV, RV, 94.8, 97.4), passo=0.0, cara=[(0, 'orgulho')], gestos=[g(-1, ombro_d=0.1, ombro_e=0.1)]))),
    # 39. depois parou a minha mãe
    pl(96.96, 98.12, 'mae parou', [(S_K + 4, R_K + 20, 4.4), (S_K + 3.6, R_K + 20.4, 4.5)], [(S_K - 3, R_K + 22, 4.3), (S_K - 3, R_K + 22, 4.3)], (28, 30), (-3, 2), 200, -1,
       quem=dict(cida=ator(trilha=corre(S_K - 3, R_K + 22, 96.6, 98.5), passo=0.0, cara=[(0, 'calma'), (97.6, 'simpatico')], gestos=[g(-1, ombro_d=0.1, ombro_e=0.1)]))),
    # 40. dez pessoas, cem, dez mil
    pl(98.14, 100.82, 'dez mil param', [(S_K + 10, R_K - 2, 10), (S_K + 70, R_K - 90, 170)], [(S_K + 40, R_K - 30, 2), (S_K + 140, R_K - 160, 0)], (24, 22), (0, 0), 220, 1, soco=[(100.38, 0.08)],
       quem=dict()),
    # 41. o chão foi parando, parando... e parou
    pl(100.86, 103.24, 'chao parou', [(S_K + 30, R_K - 20, 2.4), (S_K + 31, R_K - 20, 2.3)], [(S_K + 60, R_K - 22, 1.0), (S_K + 60, R_K - 22, 1.0)], (24, 26), (0, 0), 200, -1, soco=[(102.86, 0.1)],
       quem=dict()),
    # 42. e lá longe, a cidade mais iluminada do mundo apagou
    pl(103.28, 106.26, 'cidade apagou', [(S_K - 40, R_K - 260, 360), (S_K - 40, R_K - 270, 362)], [CID + V((0, 0, 200)), CID + V((0, 0, 190))], (40, 46), (0, 0), 200, 1, soco=[(105.6, 0.08)], quem=dict()),
    # 43. uma luz, dez luzes, todas
    pl(106.30, 108.14, 'todas', [(S_K - 40, R_K - 270, 362), (S_K - 40, R_K - 272, 362)], [CID + LADO_CID * 800 + V((0, 0, 140)), CID + LADO_CID * 700 + V((0, 0, 140))], (85, 95), (0, 0), 200, -1,
       soco=[(106.4, 0.06), (107.1, 0.07), (107.66, 0.1)], quem=dict()),
    # 44. o prefeito ficou lá em cima, sozinho, no escuro; sentado, como sempre
    pl(108.18, 111.92, 'sozinho', [(3, R_POLT + 8, Z_POLT + 5.4), (40, R_POLT + 120, Z_POLT + 40)], [PRE, PRE], (30, 24), (0, 0), 120, 1,
       quem=dict(prefeito=prefeito_s(108.18, 111.92, [(0, 'bravo'), (109.6, 'choro'), (110.8, 'calma')]))),
    # 45. naquela noite, a gente atravessou a ilha andando
    pl(111.96, 114.30, 'andando', [(S_K + 2, R_K + 30, 3.6), (S_K + 2, R_K + 38, 4.0)], [(S_K + 1, R_K + 14, 4.0), (S_K + 1, R_K + 22, 4.0)], (24, 26), (0, 0), 260, -1,
       quem=dict(kromo=ator(trilha=_anda(S_K, R_K + 6, 111.6, 114.7), cara=[(0, 'simpatico')]), vovo=ator(trilha=_anda(S_K + 4, R_K + 8, 111.6, 114.7), cara=[(0, 'orgulho')]),
                 cida=ator(trilha=_anda(S_K - 3, R_K + 4, 111.6, 114.7), cara=[(0, 'simpatico')]))),
    # 46. meu tio continua correndo; mas ele tá dormindo
    plano(114.32, 116.52, 'rolo', [R(114.32, S_K - 30 + 8, R_K - 18, 4.6), R(116.52, S_K - 30 + 8 + VEL * 2.2, R_K - 18, 4.8)],
          [R(114.32, S_K - 30, R_K - 12, 4.4), R(116.52, S_K - 30 + VEL * 2.2, R_K - 12, 4.4)], (26, 28), (0, 0), 320, 1, nome='tio dormindo', soco=[(116.02, 0.08)], acao=gira_mundo,
          quem=dict(marcao=ator(trilha=corre_parado_chao(S_K - 30 - VEL * 0.42, R_K - 12, 113.9, 116.9), cara=[(0, 'dorme')], gestos=[g(-1, tronco=0.18, cab=0.3, tomba=0.2)]))),
    # 47. o vovô levou 80 anos correndo pra chegar na cidade
    pl(116.54, 119.38, 'oitenta anos', [(S_K + 8, R_K + 52, 4.2), (S_K + 6, R_K + 58, 4.4)], [(S_K + 3, R_K + 44, 4.3), (S_K + 3, R_K + 50, 4.3)], (28, 30), (-2, 2), 260, -1,
       quem=dict(kromo=ator(trilha=_anda(S_K, R_K + 36, 116.2, 119.8), cara=[(0, 'simpatico')], olha=[(0, 40, 0)]),
                 vovo=ator(trilha=_anda(S_K + 4, R_K + 38, 116.2, 119.8), cara=[(0, 'calma'), (118.1, 'orgulho')], olha=[(0, -40, 0)]))),
    # 48. andando, levou dez minutos
    pl(119.40, 121.60, 'dez minutos', [(S_K + 1, R_K + 78, 3.6), (S_K - 4, R_K + 96, 8)], [(S_K + 2, R_K + 64, 4.2), (S_K + 2, R_K + 72, 4.2)], (26, 22), (0, 0), 260, 1, soco=[(120.24, 0.08)],
       quem=dict(kromo=ator(trilha=_anda(S_K, R_K + 60, 119.0, 122.0), cara=[(0, 'riso')]), vovo=ator(trilha=_anda(S_K + 4, R_K + 62, 119.0, 122.0), cara=[(0, 'riso')]))),
]


def remapeia(historia):
    """Passa os tempos de cada plano (corte, caras, olhares, gestos, socos) da gravação huss para a voz em uso. Trilhas e câmeras já são funções do tempo."""
    for p in historia:
        p['t'] = (T(p['t'][0]), T(p['t'][1]))
        p['soco'] = [(T(a), b) for a, b in p['soco']]
        for a in p['quem'].values():
            a['cara'] = [(T(t) if t > 0 else t, c) for t, c in a['cara']]
            a['olha'] = [(T(t) if t > 0 else t, *r) for t, *r in a['olha']]
            a['gestos'] = [(T(t) if t > 0 else t, q) for t, q in a['gestos']]
            a['pulos'] = [(T(t), d, h) for t, d, h in a['pulos']]
            if a['fala']:
                a['fala'] = (T(a['fala'][0]), T(a['fala'][1]))


remapeia(HISTORIA)
prefeito_no_topo(HISTORIA)
HISTORIA += RESTO
CENA = {'rolo': lugar_ilha, 'quem': dict(G.Lg.QUEM), 'mostra': props}
CENA['quem']['juca'] = lambda nome: G.escala(G.juca(nome), 0.45)
CENA['quem']['vovo'] = lambda nome: G.Lg.QUEM['gervasio'](nome=nome)          # o vovô: o grisalho de bigode

_camera, _climas = M.camera, M.climas


def _camera_s11(cena, historia, meus, qps):
    c = _camera(cena, historia, meus, qps)
    c.data.clip_end = 200000
    return c


def _climas_s11(cena, meus, w):
    _climas(cena, meus, w)
    sobe_mundo()


M.camera, M.climas = _camera_s11, _climas_s11
_trat = M.acabamento.tratamento


def _trat_s11(cena):
    _trat(cena)
    if os.environ.get('SALVA'):                                  # guarda a cena pronta, para testar o render sem montar de novo
        bpy.ops.wm.save_as_mainfile(filepath=os.environ['SALVA'], compress=False)
        print('cena salva:', os.environ['SALVA'], flush=True)
        if os.environ.get('SO_SALVA'):
            raise SystemExit(0)


M.acabamento.tratamento = _trat_s11

if __name__ == '__main__':
    M.roda(HISTORIA, CENA)
