"""A menina nova: dois testes (16/12/2026), cada um parecido com uma foto que o usuário mandou.

teste1 = referencias-blocos/18.jpg: cabelo castanho liso até a cintura, risca no meio, tiara branca, presilhas de estrela, colar,
blusa canelada branca e calça larga de moletom. teste2 = 19.jpg: cabelo loiro-mel ondulado, tiara com babado, blusa cinza com laço,
polainas brancas. O corpo é de blocos, mas afinado por afina(): ela é mulher. Diferença de propósito: nas fotos ela está de ombros e coxas de fora; aqui a
blusa cobre os ombros e o teste 2 usa um short (canal infantojuvenil).
"""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector

import blocos as B
import elenco as L
import estilos as E

cranio, polar = E.cranio, E.polar
E.CORES.update({'marrom': ('#140906', '#3d2218', '#8a5d48'), 'mel': ('#6b4428', '#bf8d63', '#f3d3ae')})
PELE = '#e6b588'


def _afunila(o, topo, base):
    """Muda a largura e a profundidade em cima e embaixo. topo/base = (esquerda, direita, frente, trás), em unidades a somar."""
    vs = o.data.vertices
    z0, z1 = min(v.co.z for v in vs), max(v.co.z for v in vs)
    for v in vs:
        k = (v.co.z - z0) / (z1 - z0)
        e, d, f, t = (b + (a - b) * k for a, b in zip(topo, base))
        v.co.x += d if v.co.x > 0 else -e
        v.co.y += t if v.co.y > 0 else -f
    return o


def _solto(o, pai):
    bpy.context.view_layer.update()
    o.parent = pai
    o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


def _tubo(pts, raio, mat, pai, achata=1.0, perfil=None):
    """Um cordão ou uma tiara: curva com grossura. perfil = raio em cada ponto."""
    c = bpy.data.curves.new('tubo', 'CURVE')
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.resolution_u, c.use_fill_caps = '3D', raio, 8, 6, True
    s = c.splines.new('NURBS')
    s.points.add(len(pts) - 1)
    for i, (p, q) in enumerate(zip(s.points, pts)):
        p.co = (*q, 1)
        p.radius = perfil[i] if perfil else 1
    s.use_endpoint_u, s.order_u = True, 4
    o = bpy.data.objects.new('tubo', c)
    bpy.context.scene.collection.objects.link(o)
    c.materials.append(mat)
    return _solto(o, pai)


def _estrela(J, pos, raio, giro, mat):
    """Presilha de estrela de quatro pontas, gordinha."""
    vs, n = [(0, -0.3, 0), (0, 0.3, 0)], 32
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 0.22 + 0.78 * abs(math.cos(2 * a)) ** 5
        vs.append((r * math.cos(a), 0, r * math.sin(a)))
    fs = [(k, 2 + i, 2 + (i + 1) % n) if k else (0, 2 + (i + 1) % n, 2 + i) for i in range(n) for k in (0, 1)]
    me = bpy.data.meshes.new('estrela')
    me.from_pydata(vs, [], fs)
    me.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new('estrela', me)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = J['cabeca'].matrix_world.translation + Vector(pos), giro, (raio,) * 3
    return _solto(o, J['cabeca'])


def _arco(vol, y, abre=100, n=25):
    """O caminho da tiara, de orelha a orelha, por cima do cabelo."""
    return [cranio(90 if a > 0 else -90, 90 - abs(a), vol) * np.array((1, 0, 1)) + np.array((0, y, 0)) for a in np.linspace(-abre, abre, n)]


# ---------------------------------------------------------------- cabelos

def cabelo_liso(J):
    """Cortina lisa até a cintura, risca no meio; na frente, mechas por cima dos ombros e fios finos em volta do rosto."""
    h = E.Malha(61, 0.12, 0.42)
    r = h.r
    k = dict(ponta=5.0, inicio=0.6, raiz=0.75, N=40)
    for c, (vol, fim, n) in enumerate(((0.04, -2.45, 13), (0.085, -2.25, 12), (0.125, -2.0, 11))):                  # costas e lados
        for i in range(n):
            th = 74 + 212 * (i + 0.5 * (c % 2)) / (n - 0.5) + r.uniform(-2.5, 2.5)
            s = 1 if th < 180 else -1
            q = abs(th - 180)
            x = s * (0.02 + 1.03 * (q / 106) ** 0.9)
            y = 0.62 + vol + 0.05 * math.cos(math.radians(q))
            z = fim + 0.25 * (q / 106) ** 2 + r.uniform(-0.12, 0.12)
            h.tufo([(0.01 * s, 0.02 + 0.10 * c, 0.64 + vol * 0.6), cranio(th, 50, vol + 0.02), polar(th, 0.67 + vol, 0.15), (x * 0.86, max(0.58, y - 0.04), -0.55),
                    (x, y + 0.04, -1.35), (x * 0.93 + s * 0.03, y + 0.02, z)], 0.165 * r.uniform(0.88, 1.1), 2, 0.04, **k)
    for s in (-1, 1):                                                                                                   # a cortina da frente
        for j, (d, w, z, y) in enumerate(((0.00, 0.16, -2.15, -0.66), (0.14, 0.15, -2.35, -0.62), (0.25, 0.13, -2.2, -0.56), (-0.10, 0.10, -1.75, -0.68), (0.07, 0.13, -2.45, -0.70))):
            h.tufo([(s * 0.02, -0.22 + 0.06 * j, 0.71), (s * (0.40 + d * 0.5), -0.48 + d * 0.5, 0.60), (s * (0.69 + d * 0.35), -0.40 + d * 0.5, 0.15), (s * (0.73 + d * 0.5), -0.50 + d * 0.2, -0.45),
                    (s * (0.74 + d * 0.8), y - 0.02, -1.2), (s * (0.62 + d), y, z + r.uniform(-0.06, 0.06))], w, 2, 0.04, **k)
        for p, w in ((((s * 0.02, -0.34, 0.69), (s * 0.28, -0.64, 0.56), (s * 0.50, -0.63, 0.30), (s * 0.61, -0.56, -0.05), (s * 0.60, -0.57, -0.42)), 0.085),     # fios em volta do rosto
                     (((s * 0.02, -0.40, 0.67), (s * 0.20, -0.68, 0.55), (s * 0.43, -0.69, 0.33), (s * 0.56, -0.62, 0.08)), 0.06),
                     (((s * 0.02, -0.28, 0.71), (s * 0.34, -0.58, 0.60), (s * 0.60, -0.55, 0.30), (s * 0.67, -0.50, -0.20), (s * 0.50, -0.62, -0.62)), 0.05)):
            h.tufo(p, w, 2, 0.03, ponta=1.6, inicio=0.35, raiz=0.7)
    L._fecha(J, h, 'marrom', '_cabelo', (50, 0, 30))


def cabelo_ondulado(J):
    """Loiro-mel, cheio, com ondas largas que fecham em cacho na ponta; franja aberta no meio."""
    h = E.Malha(73, 0.13, 0.50)
    r = h.r
    k = dict(ponta=3.4, inicio=0.6, raiz=0.75, N=56)

    def onda(x, y, z0, z1, s, fase, amp, n=6):
        """Descida ondulada de z0 a z1, com o cacho no fim."""
        P = []
        for i in range(n):
            u = i / (n - 1)
            a = fase + 2 * math.pi * 1.35 * u
            P.append((x + s * amp * (0.5 + 0.7 * u) * math.sin(a), y + 0.5 * amp * math.cos(a), z0 + (z1 - z0) * u))
        P.append((P[-1][0] - s * 0.13, P[-1][1] - 0.03, z1 + 0.06))
        return P
    for c, (vol, fim, n) in enumerate(((0.05, -1.75, 12), (0.10, -1.55, 11), (0.15, -1.25, 10))):
        for i in range(n):
            th = 76 + 208 * (i + 0.5 * (c % 2)) / (n - 0.5) + r.uniform(-3, 3)
            s = 1 if th < 180 else -1
            q = abs(th - 180)
            x, y = s * (0.02 + 1.00 * (q / 104) ** 0.9), 0.68 + vol
            h.tufo([(0.01 * s, 0.02 + 0.10 * c, 0.64 + vol * 0.6), cranio(th, 50, vol + 0.03), polar(th, 0.69 + vol, 0.12), *onda(x, y, -0.50, fim + r.uniform(-0.1, 0.1), s, r.uniform(0, 1.2) + c, 0.085)],
                   0.18 * r.uniform(0.9, 1.1), 2, 0.05, **k)
    for s in (-1, 1):
        for j, (x, y, w, z) in enumerate(((0.80, -0.66, 0.19, -1.45), (0.95, -0.58, 0.18, -1.62), (0.66, -0.70, 0.14, -1.20), (1.02, -0.44, 0.16, -1.40), (0.84, -0.78, 0.13, -1.60))):
            h.tufo([(s * 0.02, -0.20 + 0.05 * j, 0.71), (s * 0.44, -0.46 + 0.04 * j, 0.62), (s * 0.75, -0.36 + 0.03 * j, 0.15), *onda(s * x, y, -0.45, z, s, 0.5 * j, 0.11)], w, 2, 0.05, **k)
        for p, w in ((((s * 0.02, -0.36, 0.69), (s * 0.22, -0.66, 0.58), (s * 0.44, -0.69, 0.36), (s * 0.60, -0.60, 0.14), (s * 0.74, -0.52, 0.02)), 0.12),
                     (((s * 0.01, -0.42, 0.67), (s * 0.12, -0.69, 0.55), (s * 0.28, -0.73, 0.38), (s * 0.43, -0.68, 0.25)), 0.08),
                     (((s * 0.02, -0.28, 0.71), (s * 0.32, -0.58, 0.63), (s * 0.60, -0.55, 0.36), (s * 0.70, -0.50, -0.05), (s * 0.62, -0.60, -0.40)), 0.09)):
            h.tufo(p, w, 3, 0.04, ponta=1.6, inicio=0.35, raiz=0.7)
    L._fecha(J, h, 'mel', '_cabelo', (50, 0, 30))


def _segue_corpo(J, alto=-0.30, baixo=-1.15):
    """O cabelo comprido: em cima vira com a cabeça; dos ombros para baixo fica com o corpo (sem isso ele atravessa os braços)."""
    bpy.context.view_layer.update()
    o = bpy.data.objects[J['nome'] + '_cabelo']
    z0 = J['cabeca'].matrix_world.translation.z
    g = o.vertex_groups.new(name='cabeca')
    pesos = {}
    for v in o.data.vertices:
        u = min(1.0, max(0.0, ((o.matrix_world @ v.co).z - z0 - baixo) / (alto - baixo)))
        pesos.setdefault(round(u * u * (3 - 2 * u), 2), []).append(v.index)
    for p, ids in pesos.items():
        if p:
            g.add(ids, p, 'REPLACE')
    m = o.matrix_world.copy()
    o.parent = J['tronco']
    o.matrix_parent_inverse = J['tronco'].matrix_world.inverted()
    o.matrix_world = m
    k = o.modifiers.new('cabeca', 'HOOK')
    k.object, k.vertex_group = J['pescoco'], 'cabeca'
    k.matrix_inverse = J['pescoco'].matrix_world.inverted() @ m


# ---------------------------------------------------------------- corpo de mulher: mais fino ("tem que ser mais fina", 16/12/2026)

CABECA = (0.76, 0.77, 0.83)                                         # largura, profundidade e altura, contra a cabeça dos outros
LARGURA = ((0.0, 0.67), (2.0, 0.67), (2.35, 0.585), (2.75, 0.56), (3.4, 0.69), (4.1, 0.71))       # do tronco, por altura: quadril, cintura, ombro
BRACO, PERNA = (0.45, 0.54), (0.63, 0.70)                           # (largura, profundidade)


def afina(J):
    """Refaz as medidas do boneco de bloco: tronco com cintura, braços e pernas finos, cabeça menor. As juntas vão junto."""
    bpy.context.view_layer.update()
    b = J['raiz'].matrix_world.translation.copy()
    tudo = [o for o in J['raiz'].children_recursive if o.type in ('MESH', 'CURVE')]
    juntas = {J[k]: k for k in ('ombro_d', 'ombro_e', 'quadril_d', 'quadril_e', 'pescoco')}

    def dono(o):
        while o and o not in juntas and o != J['tronco']:
            o = o.parent
        return juntas.get(o, 'tronco')
    grupos = {o: dono(o) for o in tudo}
    ombro = 2.0 * 0.71 / 2 + BRACO[0] / 2 + 0.005
    quadril = PERNA[0] / 2 + 0.005

    def larg(z):
        zs, ks = zip(*LARGURA)
        return float(np.interp(z, zs, ks))

    def leva(p, g):
        x, y, z = p - b
        if g == 'cabelo':
            k = CABECA[2] if z > 4 else 1.0
            sobe = 0.07 * min(1.0, max(0.0, (z - 3.3) / 0.9))        # o mesmo tanto que a cabeça sobe por causa do pescoço
            return b + Vector((x * CABECA[0], y * CABECA[1], 4 + (z - 4) * k + sobe))
        if g.startswith('ombro'):
            s = -1 if g[-1] == 'd' else 1
            return b + Vector((s * ombro + (x - s * 1.506) * BRACO[0], y * BRACO[1], z))
        if g.startswith('quadril'):
            s = -1 if g[-1] == 'd' else 1
            return b + Vector((s * quadril + (x - s * 0.5) * PERNA[0], y * PERNA[1], z))
        return b + Vector((x * larg(z), y * 0.72, z))
    novos = {}
    for o in tudo:
        g = grupos[o]
        if o.name.startswith(J['nome'] + '_cabelo'):
            g = 'cabelo'
        elif g == 'pescoco':
            continue                                                # a cabeça e os enfeites dela mudam pela escala
        if o.type == 'MESH' and g == 'tronco' and o.dimensions.z > 0.4:                                  # mais pontos na altura, para a cintura fazer curva
            bm = bmesh.new()
            bm.from_mesh(o.data)
            em_pe = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co).normalized().z) > 0.9]
            bmesh.ops.subdivide_edges(bm, edges=em_pe, cuts=12, use_grid_fill=True)
            bm.to_mesh(o.data)
            bm.free()
        m = o.matrix_world.copy()
        pts = o.data.vertices if o.type == 'MESH' else [p for sp in o.data.splines for p in sp.points]
        novos[o] = (m, [leva(m @ Vector(p.co[:3]), g) for p in pts])
    for j, k in juntas.items():
        if k != 'pescoco':
            s = -1 if k[-1] == 'd' else 1
            j.location.x += s * ((ombro - 1.5) if 'ombro' in k else (quadril - 0.5))
    J['cabeca'].scale = CABECA
    J['cabeca'].location.z += 0.6 * CABECA[2] - 0.6
    bpy.context.view_layer.update()
    for o, (_, ps) in novos.items():
        inv = o.matrix_world.inverted()
        pts = o.data.vertices if o.type == 'MESH' else [p for sp in o.data.splines for p in sp.points]
        for p, q in zip(pts, ps):
            c = inv @ q
            p.co = c if o.type == 'MESH' else (*c, 1)
        if o.type == 'MESH':
            o.data.update()
    # pescoço: a cabeça menor não encosta mais no tronco inteiro
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.21, depth=0.22, location=b + Vector((0, 0.02, 4.05)))
    o = bpy.context.object
    o.name = J['nome'] + '_gola_pele'
    o.data.materials.append(B.estilo.mat_cor(J['nome'] + '_pele', PELE, 0.6))
    bpy.ops.object.shade_smooth()
    _solto(o, J['tronco'])
    J['cabeca'].location.z += 0.07
    return J


# ---------------------------------------------------------------- as duas

def _pernas_largas(J, cor, barra):
    """Calça larga de moletom: abre até o chão, com a barra dobrada."""
    for l, s in (('d', -1), ('e', 1)):
        o = L.peca(J, 'calca_' + l, (1.0, 1.10, 1.80), (s * 0.508, 0, 1.18), cor, 'quadril_' + l, redondo=0.07)
        fora, dentro = 0.30, 0.0
        _afunila(o, (0, 0, 0, 0), ((fora, dentro) if s < 0 else (dentro, fora)) + (0.17, 0.17))
        o = L.peca(J, 'barra_' + l, (1.30, 1.50, 0.22), (s * 0.665, 0, 0.36), barra, 'quadril_' + l, redondo=0.08)


def teste1(base=(0, 0, 0), nome='menina1'):
    F, br, cinza, barra = 0.32, '#f3f1f1', '#c7c8d1', '#b9bac5'
    J = B.corpo(nome, base, B.face(2, 2, [(1, br)], F), B.face(2, 2, [(1, br)], F), B.face(1, 2, [(1, br)], F), B.face(2, 1, [(1, br)], F),
                B._membro([(0.8, br), (1, PELE)], br, PELE, F), B._membro([(1, cinza)], cinza, '#fbfafa', F), PELE, F)
    cabelo_liso(J)
    _segue_corpo(J)
    for l, s in (('d', -1), ('e', 1)):                                                                                   # manga larga, franzida no punho
        _afunila(L.peca(J, 'manga_' + l, (1.04, 1.08, 1.62), (s * 1.531, 0, 3.215), br, 'ombro_' + l, redondo=0.08), (0, 0, 0, 0), (0.07, 0.07, 0.1, 0.1))
        L.peca(J, 'punho_' + l, (1.08, 1.12, 0.16), (s * 1.541, 0, 2.36), '#e2e0e2', 'ombro_' + l, redondo=0.06)
    L.peca(J, 'decote', (1.05, 0.06, 0.20), (0, -0.50, 3.92), PELE, redondo=0.03)
    L.peca(J, 'debrum', (1.12, 0.09, 0.07), (0, -0.52, 3.80), '#e2e0e2', redondo=0.03)
    L.peca(J, 'barra_blusa', (2.05, 1.12, 0.17), (0, 0, 2.28), '#e2e0e2', redondo=0.06)
    L.peca(J, 'cos', (2.02, 1.10, 0.24), (0, 0, 2.11), cinza, redondo=0.05)
    _pernas_largas(J, cinza, barra)
    b = J['raiz'].matrix_world.translation
    fio = B.estilo.mat_cor(nome + '_fio', '#eeeef2', 0.8)
    for s in (-1, 1):                                                                                                    # o cordão da calça
        _tubo([b + Vector(p) for p in ((s * 0.05, -0.57, 2.12), (s * 0.08, -0.62, 1.98), (s * 0.10, -0.64, 1.75), (s * 0.09, -0.66, 1.50))], 0.024, fio, J['tronco'])
    prata = B.estilo.mat_cor(nome + '_prata', '#e4e7ee', 0.16, metal=0.9, relevo=False)
    _tubo([b + Vector((0.40 * math.sin(a), -0.535 - 0.012 * math.cos(a), 3.99 - 0.20 * math.cos(a))) for a in np.linspace(-1.45, 1.45, 15)], 0.011, prata, J['tronco'])
    for s in (-1, 1):                                                                                                    # o pingente de coração
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045, location=b + Vector((s * 0.024, -0.56, 3.775)), rotation=(0, s * 0.7, 0))
        o = bpy.context.object
        o.scale = (0.75, 0.5, 1.15)
        o.data.materials.append(prata)
        bpy.ops.object.shade_smooth()
        _solto(o, J['tronco'])
    c = J['cabeca'].matrix_world.translation
    tiara = B.estilo.mat_cor(nome + '_tiara', '#f6f6f8', 0.35)
    _tubo([c + Vector(p) for p in _arco(0.185, -0.10)], 0.075, tiara, J['cabeca'], perfil=[0.5 + 0.5 * math.cos(a) for a in np.linspace(-1.3, 1.3, 25)])
    _estrela(J, (-0.64, -0.66, 0.36), 0.16, (0.1, 0.35, -0.7), prata)
    _estrela(J, (0.67, -0.50, 0.48), 0.15, (0.1, -0.3, 0.9), prata)
    L.calcado(J, '#fbfafa', '#c99b74', 0.34)
    return afina(J)


def teste2(base=(0, 0, 0), nome='menina2'):
    F, cz, claro, br = 0.32, '#a3a7ae', '#c3c6cc', '#f7f5f3'
    J = B.corpo(nome, base, B.face(2, 2, [(1, cz)], F), B.face(2, 2, [(1, cz)], F), B.face(1, 2, [(1, cz)], F), B.face(2, 1, [(1, cz)], F),
                B._membro([(0.8, cz), (1, PELE)], cz, PELE, F), B._membro([(0.4, '#8f939b'), (0.55, PELE), (0.9, br), (1, '#c99b74')], cz, '#c99b74', F), PELE, F, 'azul')
    cabelo_ondulado(J)
    _segue_corpo(J)
    L.mangas(J, cz, 2.42, claro)
    L.peca(J, 'decote', (0.92, 0.06, 0.24), (0, -0.50, 3.90), PELE, redondo=0.03)
    for i in range(11):                                                                                                  # a renda do decote
        a = math.pi * i / 10
        L.peca(J, f'renda{i}', (0.12, 0.08, 0.09), (-0.48 * math.cos(a), -0.535, 3.98 - 0.22 * math.sin(a) ** 0.5), br, redondo=0.035)
    L.peca(J, 'barra_blusa', (2.05, 1.12, 0.20), (0, 0, 2.12), claro, redondo=0.06)
    for l, s in (('d', -1), ('e', 1)):
        _afunila(L.peca(J, 'short_' + l, (1.0, 1.10, 0.78), (s * 0.508, 0, 1.60), '#8f939b', 'quadril_' + l, redondo=0.06), (0, 0, 0, 0), (0.03, 0.03, 0.05, 0.05))
        _afunila(L.peca(J, 'polaina_' + l, (0.99, 1.08, 0.78), (s * 0.508, 0, 0.58), br, 'quadril_' + l, redondo=0.07), (0, 0, 0, 0), (0.02, 0.06, 0.07, 0.07) if s > 0 else (0.06, 0.02, 0.07, 0.07))
        for k in range(7):                                                                                                # o babado da polaina
            L.peca(J, f'babado{k}_' + l, (0.15, 1.16, 0.12), (s * 0.508 + (k - 3) * 0.143, 0, 0.98 + 0.02 * (k % 2)), br, 'quadril_' + l, redondo=0.05)
    L.calcado(J, '#c99b74', '#8a5f40', 0.2)
    b = J['raiz'].matrix_world.translation
    laco = B.estilo.mat_cor(nome + '_laco', '#fbfafa', 0.5)
    for s in (-1, 1):                                                                                                    # o lacinho no peito
        for pos, esc, g in (((s * 0.11, -0.575, 3.50), (0.12, 0.05, 0.075), -s * 0.35), ((s * 0.05, -0.565, 3.37), (0.032, 0.03, 0.10), -s * 0.3)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=b + Vector(pos), rotation=(0, g, 0))
            o = bpy.context.object
            o.scale = esc
            o.data.materials.append(laco)
            bpy.ops.object.shade_smooth()
            _solto(o, J['tronco'])
    L.botao(J, (0, -0.60, 3.49), 0.045, '#fbfafa')
    c = J['cabeca'].matrix_world.translation
    tiara = B.estilo.mat_cor(nome + '_tiara', '#f6f4f4', 0.6)
    _tubo([c + Vector(p) for p in _arco(0.175, -0.06)], 0.07, tiara, J['cabeca'], perfil=[0.55 + 0.45 * math.cos(a) for a in np.linspace(-1.3, 1.3, 25)])
    arco = _arco(0.255, -0.06, 92, 38)
    for i, p in enumerate(arco):                                                                                         # o babado da tiara
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085, segments=20, ring_count=10, location=c + Vector(p) + Vector((0, 0.045 * (-1) ** i, 0)))
        o = bpy.context.object
        o.scale = (0.42, 1.35, 1.0)
        o.rotation_euler = (0, math.atan2(p[0], p[2]), 0.5 * (-1) ** i)
        o.data.materials.append(tiara)
        bpy.ops.object.shade_smooth()
        _solto(o, J['cabeca'])
    return afina(J)


def ana(base=(0, 0, 0), nome='ana'):
    """A Ana: o teste 1, escolhido pelo usuário em 16/12/2026 para o lugar da Nina ("A menina se chama Ana").
    Na cena aprovada (cena_viva.py) ela continua com o nome interno 'nina'."""
    return teste1(base, nome)
