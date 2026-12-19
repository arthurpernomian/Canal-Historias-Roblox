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
from motor import ator, caixa, chave, forma, mat, plano  # noqa: E402

V = Vector
NARR = os.path.join(M.RAIZ, 'roteiros', 's11-ilha-do-rolo', 'narracao')
VOZ_DIR = os.environ.get('VOZ_S11', 'kile-v4')                     # a voz que vale (18/12: Kile no v4 [usuário])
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


def fi(t):
    """Ângulo do rolo (e da multidão) no tempo t."""
    return FI0 + W_GIRO * t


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
    espuma = mat_cor('espuma_s11', '#e8eef0', 0.9)
    an = forma('espuma_s11', 'anel', (0, 0, -40.5), espuma, major_radius=R_ILHA + 22, minor_radius=14, major_segments=256, minor_segments=6)
    an.scale.z = 0.05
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
    for b in range(BRACOS):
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
    N = int(os.environ.get('MULTIDAO', '150000'))
    N2 = int(os.environ.get('MULTIDAO_FAIXA', '45000'))         # mais gente na faixa do Kromo (a câmera vive ali)
    while len(pts) < N + N2:
        r = math.sqrt(rnd.uniform(140 ** 2, (R_PISTA - 6) ** 2)) if len(pts) < N else rnd.uniform(R_K - 160, R_PISTA - 5)
        s = rnd.uniform(0, 2 * math.pi * r)
        a = s / r
        sv = s if s < math.pi * r else s - 2 * math.pi * r   # arco com sinal, em relação ao braço 0 do rolo
        perto = False
        for b in range(BRACOS):                             # cada braço e a faixa vazia atrás dele
            sb = (a - b * 2 * math.pi / BRACOS + math.pi) % (2 * math.pi) - math.pi
            if -260 < sb * r < 40 + 12 * rnd.random():
                perto = True
        if perto or r < R_CUBO + 15:
            continue
        if any(math.hypot(sv - es, r - er) < raio for es, er, raio in excluir):
            continue
        pts.append((r * math.cos(a), r * math.sin(a), a + math.pi / 2 - math.pi / 2, rnd.randrange(NV), rnd.randrange(NP)))
    me = bpy.data.meshes.new('multidao_pts')
    me.from_pydata([(x, y, 0) for x, y, *_ in pts], [], [])
    at_g = me.attributes.new('giro', 'FLOAT', 'POINT')
    at_v = me.attributes.new('var', 'INT', 'POINT')
    at_f = me.attributes.new('fase', 'INT', 'POINT')
    for i, (_, _, g, v, f) in enumerate(pts):
        at_g.data[i].value, at_v.data[i].value, at_f.data[i].value = g, v, f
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
    pose = op('FLOORED_MODULO', passo, val=float(NP))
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
    # longe dos atores que a câmera mostra
    multidao([(S_K, R_K, 10), (S_K + 4, R_K + 14, 8), (S_K + 30, R_K, 16), (S_K + 60, R_K, 18), (S_K - 8, R_K - 10, 8), (S_K + 2, R_K - 16, 10),
              (S_K + 70, R_K - 30, 12), (S_K - 30, R_K - 6, 14)])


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
    cena.world = w
    cd = cena.camera.data
    cd.clip_start, cd.clip_end = 0.3, 40000
    if os.environ.get('MOTOR', 'cycles') == 'cycles':
        MG.cycles(cena, int(os.environ.get('AMOSTRAS_C', '96')))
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
        g.rotation_euler = (-W_GIRO * x * t / RHO, 0, 0)
        chave(g, 'rotation_euler', f)
    OBJ['multidao'].rotation_euler = (0, 0, fi(t))
    chave(OBJ['multidao'], 'rotation_euler', f)
    for nome, t0, t1 in (('sanduiche', T(11.4), T(12.7)), ('escova', T(12.7), T(13.85)), ('bolo', T(15.9), T(19.4))):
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
    C = [(0.0, S_K + 3.4, R_K - 0.3, 4.55, S_K, R_K, 4.45, 34),         # colado no rosto do Kromo, em desespero (pedido do usuário)
         (1.0, S_K + 4.6, R_K - 0.6, 4.7, S_K, R_K, 4.5, 30),
         (2.2, S_K + 10, R_K - 2.5, 4.4, S_K - 4, R_K, 6.5, 20),           # afasta: o rolo aparece atrás dele
         (3.5, S_K + 18 * K_ROLO, R_K - 8 * K_ROLO, 8.0 * K_ROLO, S_K - 20 * K_ROLO, R_K + 2 * K_ROLO, 22.0 * K_ROLO, 16),
         (5.3, S_K + 48 * K_ROLO, R_K - 22 * K_ROLO, 30.0 * K_ROLO, S_K - 25 * K_ROLO, R_K + 8 * K_ROLO, 26.0 * K_ROLO, 18),
         (6.8, S_K + 70 * K_ROLO, R_K - 40 * K_ROLO, 60.0 * K_ROLO, S_K - 8, R_K + 10, 6.0, 20)]
    C = [(T(c[0]), *c[1:]) for c in C]
    t68 = T(6.8)
    if t <= t68:
        ts = [c[0] for c in C]
        i = max(k for k in range(len(ts)) if ts[k] <= t) if t < ts[-1] else len(ts) - 2
        i = min(i, len(ts) - 2)
        u = (t - ts[i]) / (ts[i + 1] - ts[i])
        u = 0.5 - 0.5 * math.cos(math.pi * u)
        g = (i + u) / (len(ts) - 1)
        pc = _catmull([V((c[1], c[2], c[3])) for c in C], g)
        pm = _catmull([V((c[4], c[5], c[6])) for c in C], g)
        lente = C[i][7] + (C[i + 1][7] - C[i][7]) * u
        loc, mira = mundo_de(t, pc.x, pc.y, pc.z), mundo_de(t, pm.x, pm.y, pm.z)
    else:
        u = min(1.0, (t - t68) / (T(8.85) - t68))
        e = u * u * (3 - 2 * u)
        a0 = fi(t) + (S_K - 8) / (R_K + 10)
        alvo0 = V(((R_K + 10) * math.cos(a0), (R_K + 10) * math.sin(a0), 6.0))
        alvo1 = V((0, 0, 0))
        mira = alvo0.lerp(alvo1, e)
        p0 = mundo_de(t, S_K + 70 * K_ROLO, R_K - 40 * K_ROLO, 60.0 * K_ROLO)
        d0 = p0 - alvo0
        ang = fi(t) + 0.55                                     # a vista do alto fica de frente para a cidade
        d1 = V((math.cos(ang) * 0.9, math.sin(ang) * 0.9, 0.42)).normalized() * 5600
        dist = math.exp(math.log(d0.length) + (math.log(d1.length) - math.log(d0.length)) * e)
        dirc = d0.normalized().slerp(d1.normalized(), e) if hasattr(d0, 'slerp') else d0.normalized().lerp(d1.normalized(), e).normalized()
        loc = mira + dirc * dist
        lente = 20 + 4 * e
    m = M.cs.mirar(loc, mira).to_matrix()
    ant = cam.get('ant')
    rot = m.to_euler('XYZ', Euler(ant)) if ant else m.to_euler('XYZ')
    cam['ant'] = list(rot)
    cam.location, cam.rotation_euler = loc, rot
    cam.data.lens = lente
    cam.data.dof.focus_distance = (mira - loc).length
    cam.data.dof.aperture_fstop = 2.8 if t < T(1.5) else 5.6 if t < t68 else 22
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
CENA = {'rolo': lugar_ilha, 'quem': dict(G.Lg.QUEM), 'mostra': props}
CENA['quem']['juca'] = lambda nome: G.escala(G.juca(nome), 0.45)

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
