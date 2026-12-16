"""O Kromo de cartola (pedido do usuário, 15/12/2026): corpo liso de boneco, sem nenhuma roupa 3D, cartola preta pequena,
gravata borboleta vermelha e o cabelo assentado embaixo da aba.

O corpo é de bloco arredondado nas medidas do Studio, nas cores chapadas do boneco clássico (tronco verde, pernas grafite,
braços e cabeça na cor da pele). Do boneco exportado ficam só as mãos e o cabelo.
"""
import copy
import math

import bpy
from mathutils import Matrix, Vector

import bonecos_studio as bs
import estilo

VERDE, GRAFITE, PRETO, VERMELHO = '#2fae3a', '#34363d', '#101013', '#d3121c'
INCLINA = Matrix.Rotation(math.radians(9), 4, 'Y') @ Matrix.Rotation(math.radians(-4), 4, 'X')
CARTOLA = 1.4                                         # 40% maior [usuário]
ABA_R, COPA_R, COPA_H, ABA_E = (x * CARTOLA for x in (0.42, 0.27, 0.40, 0.04))
# proporção da imagem do usuário (cerebro/biblia/referencias-r6/kromo-novo-ref.jpg): perna 39% da altura, tronco 35%,
# cabeça 25%, largura com os braços 55%. A altura total continua a mesma (uns 5,1).
LARG, PROF, CAB, PERNA = 1.19, 1.10, 1.30, 2.0
ABA_Z = 0.60 * CAB                                          # altura da aba acima do centro da cabeça


def _na_proporcao():
    """Devolve (medidas novas, função que leva um ponto do Studio para a proporção nova; `cab` = peça da cabeça)."""
    d = copy.deepcopy(bs.ESQ['Kromo'])
    cx = d['partes']['HumanoidRootPart']['p'][0]
    quadril, pesc = d['juntas']['Root'][1], d['juntas']['Neck'][1]
    desce = quadril - PERNA

    def leva(p, cab=False):
        if cab:
            return (cx + (p[0] - cx) * CAB, pesc - desce + (p[1] - pesc) * CAB, p[2] * CAB)
        y = p[1] * PERNA / quadril if p[1] < quadril else p[1] - desce
        return (cx + (p[0] - cx) * LARG, y, p[2] * PROF)
    maos = ('Hand', 'Arm')
    for grupo in ('juntas', 'ossos'):
        for k, p in d[grupo].items():
            d[grupo][k] = leva_mao(p, leva, desce) if any(m in k for m in maos + ('Elbow', 'Wrist', 'Shoulder')) else leva(p)
    for k, q in d['partes'].items():
        cab, (a, b, c) = k == 'Head', q['s']
        if any(m in k for m in maos):
            q['p'] = leva_mao(q['p'], leva, desce)
            q['s'] = [a * LARG, b, c * PROF]
        else:
            q['p'] = leva(q['p'], cab)
            q['s'] = [a * CAB, b * CAB, c * CAB] if cab else [a * LARG, b * (PERNA / quadril if 'Leg' in k or 'Foot' in k else 1), c * PROF]
    return d, leva, desce


def leva_mao(p, leva, desce):
    """Braço e mão descem junto com o tronco, sem encurtar (mesmo a ponta dos dedos, abaixo do quadril)."""
    q = leva(p)
    return (q[0], p[1] - desce, q[2])


def _bloco(nome, centro, tam, z0, z1, mat, arm, peso, canto=0.15, ponta=0.14, aneis=40):
    """Coluna de seção retangular arredondada de z0 a z1; `peso(z)` devolve {osso: valor}."""
    def secao(rec):
        hx, hy = tam[0] / 2 - rec, tam[1] / 2 - rec
        r = max(canto - rec * 0.5, 0.02)
        pts = []
        for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
            for k in range(9):
                a = math.pi / 2 * (q + k / 8)
                pts.append((centro[0] + sx * (hx - r) + r * math.cos(a), centro[1] + sy * (hy - r) + r * math.sin(a)))
        return pts
    niveis = [(z0 + ponta * (1 - math.sin(a)), ponta * (1 - math.cos(a)))
              for a in (math.pi / 2 * (1 - k / 7) for k in range(7))]
    niveis += [(z0 + ponta + (z1 - z0 - 2 * ponta) * k / aneis, 0.0) for k in range(aneis + 1)]
    niveis += [(z1 - ponta * (1 - math.sin(a)), ponta * (1 - math.cos(a)))
               for a in (math.pi / 2 * k / 7 for k in range(1, 8))]
    verts, faces = [], []
    for z, rec in niveis:
        verts += [(x, y, z) for x, y in secao(rec)]
    n = 36
    for i in range(len(niveis) - 1):
        for k in range(n):
            a, b = i * n + k, i * n + (k + 1) % n
            faces.append((a, b, b + n, a + n))
    faces += [tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))]
    me = bpy.data.meshes.new(nome)
    me.from_pydata(verts, [], faces)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.materials.append(mat)
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    o.parent = arm
    for i, p in enumerate(verts):
        for osso, x in peso(p[2]).items():
            if x > 0.001:
                g = o.vertex_groups.get(osso) or o.vertex_groups.new(name=osso)
                g.add([i], x, 'REPLACE')
    o.modifiers.new('esq', 'ARMATURE').object = arm
    return o


def _passa(z, z_junta, larg):
    t = max(0.0, min(1.0, (z - z_junta) / larg + 0.5))
    return t * t * (3 - 2 * t)


def _preso(o, pai, pos, giro=None):
    o.parent = pai
    o.matrix_parent_inverse = Matrix()
    o.matrix_basis = Matrix.Translation(pos) @ (giro or Matrix())
    return o


def _torno(nome, perfil, mat):
    """Peça redonda a partir do perfil (raio, altura)."""
    n, verts, faces = 64, [], []
    for r, z in perfil:
        verts += [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for k in range(n)]
    for i in range(len(perfil) - 1):
        for k in range(n):
            a, b = i * n + k, i * n + (k + 1) % n
            faces.append((a, b, b + n, a + n))
    faces += [tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))]
    me = bpy.data.meshes.new(nome)
    me.from_pydata(verts, [], faces)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.materials.append(mat)
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    m = o.modifiers.new('quina', 'BEVEL')
    m.width, m.segments, m.limit_method, m.angle_limit = 0.014, 4, 'ANGLE', math.radians(40)
    return o


def _cartola(J, centro_cab):
    preto = estilo.mat_cor('cartola', PRETO, 0.5, relevo=False)
    fita = estilo.mat_cor('cartola_fita', '#1d1d22', 0.22, relevo=False)
    pos = centro_cab + Vector((0, 0.02, ABA_Z))
    aba = [(0.02, 0), (ABA_R - 0.03, 0.0), (ABA_R, 0.02), (ABA_R, 0.02 + ABA_E), (ABA_R - 0.03, ABA_E), (COPA_R, ABA_E)]
    copa = [(COPA_R - 0.01, ABA_E + COPA_H * 0.45), (COPA_R + 0.025, ABA_E + COPA_H), (0.02, ABA_E + COPA_H)]
    _preso(_torno('kromo_cartola', aba + copa, preto), J['pescoco'], pos, INCLINA)
    f = [(COPA_R - 0.02, ABA_E), (COPA_R + 0.014, ABA_E), (COPA_R + 0.010, ABA_E + 0.11), (COPA_R - 0.02, ABA_E + 0.11)]
    _preso(_torno('kromo_cartola_fita', f, fita), J['pescoco'], pos, INCLINA)
    return Matrix.Translation(pos) @ INCLINA


def _assenta_cabelo(o, chapeu, pescoco):
    """Nenhum fio passa da parte de baixo da aba; fora dela o cabelo cai aos poucos."""
    M = Matrix.Translation(pescoco) @ chapeu
    inv = M.inverted()
    for v in o.data.vertices:
        p = inv @ v.co
        r = math.hypot(p.x, p.y)
        teto = -0.008 - max(0.0, r - 0.34 * CARTOLA) * 0.24
        if p.z > teto - 0.05:                          # amassa em vez de cortar, para as mechas não virarem uma chapa
            p.z = teto - 0.05 * math.exp(-(p.z - teto + 0.05) / 0.05)
            v.co = M @ p
    o.data.update()


def _gravata(J, pos):
    verm = estilo.mat_cor('gravata', VERMELHO, 0.38, relevo=False)
    k_ = 1.25
    cols = [tuple(k_ * v for v in c) for c in [(0.05, 0.055, 0.045), (0.12, 0.10, 0.07), (0.22, 0.145, 0.075), (0.285, 0.155, 0.055),
            (0.30, 0.14, 0.035)]]   # x, meia altura, meia prof.
    for s in (-1, 1):
        verts, faces = [], []
        n = 16
        for x, h, d in cols:
            for k in range(n):
                a = 2 * math.pi * k / n
                ca, sa = math.cos(a), math.sin(a)
                verts.append((s * x, d * math.copysign(abs(ca) ** 0.7, ca), h * math.copysign(abs(sa) ** 0.6, sa)))
        for i in range(len(cols) - 1):
            for k in range(n):
                a, b = i * n + k, i * n + (k + 1) % n
                q = (a, b, b + n, a + n)
                faces.append(q if s < 0 else tuple(reversed(q)))
        faces += [tuple(range(n)), tuple(reversed(range(len(verts) - n, len(verts))))]
        me = bpy.data.meshes.new('kromo_gravata')
        me.from_pydata(verts, [], faces)
        me.validate()
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        me.materials.append(verm)
        o = bpy.data.objects.new('kromo_gravata', me)
        bpy.context.scene.collection.objects.link(o)
        _preso(o, J['tronco'], pos)
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name, o.scale = 'kromo_gravata_no', (0.16, 0.16, 0.19)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    m = o.modifiers.new('quina', 'BEVEL')
    m.width, m.segments = 0.04, 5
    bpy.ops.object.shade_smooth()
    o.data.materials.append(verm)
    _preso(o, J['tronco'], pos + Vector((0, -0.012, 0)))


def importar(base=(0, 0, 0)):
    dados, leva, desce = _na_proporcao()
    antigo, ler = bs.ESQ['Kromo'], bs._ler_obj

    def ler_novo(arq):
        v, vt, vn, grupos = ler(arq)
        y_pesc = antigo['juntas']['Neck'][1]
        novo_v = list(v)
        for g in grupos:
            idx = {c[0] - 1 for f in g['faces'] for c in f}
            if not idx:
                continue
            meio = sum(v[i][1] for i in idx) / len(idx)
            cab = g['nome'] in ('Handle6', 'Handle7') or meio > y_pesc
            for i in idx:
                novo_v[i] = leva(v[i], True) if cab else leva_mao(v[i], leva, desce)
        return novo_v, vt, vn, grupos
    bs.ESQ['Kromo'], bs._ler_obj = dados, ler_novo
    try:
        J = bs.importar('kromo', base)
    finally:
        bs.ESQ['Kromo'], bs._ler_obj = antigo, ler
    arm = J['esqueleto']
    cx = dados['partes']['HumanoidRootPart']['p'][0]

    def P(p):
        return Vector((cx - p[0], p[2], p[1]))
    jt = {k: P(p) for k, p in dados['juntas'].items()}
    pele = estilo.mat_cor('kromo_pele', bs.PELES['kromo'], 0.42, relevo=False)
    verde = estilo.mat_cor('kromo_verde', VERDE, 0.42, relevo=False)
    grafite = estilo.mat_cor('kromo_grafite', GRAFITE, 0.42, relevo=False)
    cabelo, ficam = None, []
    for o in J['malhas']:
        grupos = {g.name for g in o.vertex_groups}
        if o.name.startswith('kromo_Handle6'):
            cabelo = o
        elif any(g.startswith('dedo_') for g in grupos):
            o.data.materials.clear()
            o.data.materials.append(pele)
        else:
            bpy.data.objects.remove(o, do_unlink=True)
            continue
        ficam.append(o)
    J['malhas'] = ficam

    def novo(*a, **k):
        J['malhas'].append(_bloco(*a, arm=arm, **k))
    cintura = jt['Waist'].z
    novo('kromo_tronco', (0, 0), (1.18 * LARG, 0.68 * PROF), jt['Root'].z, jt['Neck'].z, verde,
         peso=lambda z: {'tronco': _passa(z, cintura, 0.5), 'bacia': 1 - _passa(z, cintura, 0.5)})
    for l, L in bs.LADOS:
        sup, inf = dados['partes'][L + 'UpperArm'], dados['partes'][L + 'LowerArm']
        c, zc = P(sup['p']), jt[L + 'Elbow'].z
        novo('kromo_braco_' + l, (c.x, 0), (0.585 * LARG, 0.655 * PROF), inf['p'][1] - inf['s'][1] / 2 - 0.06,
             sup['p'][1] + sup['s'][1] / 2, pele,
             peso=lambda z, l=l, zc=zc: {'ombro_' + l: _passa(z, zc, 0.5), 'cotovelo_' + l: 1 - _passa(z, zc, 0.5)})
        c, zj, zp = P(dados['partes'][L + 'UpperLeg']['p']), jt[L + 'Knee'].z, jt[L + 'Ankle'].z

        def perna(z, l=l, zj=zj, zp=zp):
            a, b = _passa(z, zj, 0.55), _passa(z, zp, 0.15)
            return {'quadril_' + l: a, 'joelho_' + l: (1 - a) * b, 'pe_' + l: (1 - a) * (1 - b)}
        novo('kromo_perna_' + l, (c.x, 0), (0.575 * LARG, 0.655 * PROF), 0.0, PERNA + 0.17, grafite, peso=perna, ponta=0.07)
    pesc = jt['Neck']
    centro_cab = P(dados['partes']['Head']['p']) - pesc
    _assenta_cabelo(cabelo, _cartola(J, centro_cab), pesc)
    _gravata(J, Vector((0, -0.46, pesc.z - 0.21)) - jt['Waist'])
    bpy.context.view_layer.update()
    return J
