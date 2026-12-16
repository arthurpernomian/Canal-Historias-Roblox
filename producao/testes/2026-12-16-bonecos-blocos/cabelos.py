"""Três opções para a cabeça do Kromo (16/12/2026), pedidas com 3 imagens (cerebro/biblia/referencias-blocos/11 a 13):
solto(J) = castanho-escuro cheio, com franja; espetado(J) = preto, em pontas; panela(J) = panela de metal virada.

Cada cabelo é um feixe de mechas: uma curva que sai do couro cabeludo, larga no começo e em ponta no fim.
"""
import math
import random

import bpy
from mathutils import Vector

import blocos as B

estilo = B.estilo
CIMA = Vector((0, 0, 1))


def couro(az, el, folga=0.0):
    """Ponto na cabeça (relativo ao centro) e a direção para fora. az = 0 é a testa; positivo = lado esquerdo do boneco."""
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.cos(e) * math.sin(a), -math.cos(e) * math.cos(a), math.sin(e)))
    r = ((math.hypot(d.x, d.y) / 0.61) ** 6 + (abs(d.z) / 0.61) ** 6) ** (-1 / 6)
    return d * (r + folga), d


class Feixe:
    def __init__(self):
        self.v, self.f, self.uv = [], [], []

    def mecha(self, p0, d1, d2, comp, larg, gros=0.45, n=12, fora=None):
        """Sai de p0 na direção d1 e termina virando para d2."""
        d1, d2 = d1.normalized(), d2.normalized()
        p1, p2 = p0 + d1 * comp * 0.5, p0 + d1 * comp * 0.5 + d2 * comp * 0.5
        base = len(self.v)
        M = 10
        for i in range(n + 1):
            t = i / n
            p = p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t
            tg = ((p1 - p0) * (1 - t) + (p2 - p1) * t).normalized()
            nor = (fora or p0.normalized())
            nor = (nor - tg * nor.dot(tg))
            nor = nor.normalized() if nor.length > 1e-3 else tg.orthogonal().normalized()
            lado = tg.cross(nor)
            w = larg * (0.62 + 0.38 * math.sin(math.pi * min(1, t / 0.6) * 0.5)) * (1 - max(0.0, (t - 0.28) / 0.72) ** 1.5)
            w = max(w, 0.002)
            for k in range(M):
                a = 2 * math.pi * k / M
                c, s = math.cos(a), math.sin(a)
                crista = 1.0 + 0.25 * (s > 0) * (1 - abs(c))             # a costa da mecha tem uma quina leve
                self.v.append(p + lado * (w * c) + nor * (w * gros * s * crista))
                self.uv.append((k / M, t * comp))
        for i in range(n):
            for k in range(M):
                a, b = base + i * M + k, base + i * M + (k + 1) % M
                self.f.append((a, b, b + M, a + M))
        self.f.append(tuple(reversed(range(base, base + M))))
        self.f.append(tuple(range(base + n * M, base + n * M + M)))

    def objeto(self, J, nome, mat):
        c = J['cabeca'].matrix_world.translation
        me = bpy.data.meshes.new(nome)
        me.from_pydata([c + p for p in self.v], [], self.f)
        uv = me.uv_layers.new(name='uv')
        for lp in me.loops:
            uv.data[lp.index].uv = self.uv[lp.vertex_index]
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        me.materials.append(mat)
        me.validate()
        o = bpy.data.objects.new(nome, me)
        bpy.context.scene.collection.objects.link(o)
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        return o


def mat_cabelo(nome, escuro, claro, rug=0.38):
    """Fios: riscos finos no comprimento da mecha, na cor e no relevo."""
    m = estilo.mat_cor(nome, escuro, rug, relevo=False)
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    uv, mp, rz = (nt.nodes.new(k) for k in ('ShaderNodeUVMap', 'ShaderNodeMapping', 'ShaderNodeTexNoise'))
    mp.inputs['Scale'].default_value = (34, 1.6, 1)
    rz.inputs['Scale'].default_value, rz.inputs['Detail'].default_value = 1.0, 3
    rampa, bump = nt.nodes.new('ShaderNodeValToRGB'), nt.nodes.new('ShaderNodeBump')
    rampa.color_ramp.elements[0].position, rampa.color_ramp.elements[1].position = 0.38, 0.72
    rampa.color_ramp.elements[0].color = (*estilo.lin(escuro), 1)
    rampa.color_ramp.elements[1].color = (*estilo.lin(claro), 1)
    bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = 0.35, 0.02
    L = nt.links.new
    L(uv.outputs[0], mp.inputs[0])
    L(mp.outputs[0], rz.inputs['Vector'])
    L(rz.outputs['Fac'], rampa.inputs[0])
    L(rampa.outputs[0], b.inputs['Base Color'])
    L(rz.outputs['Fac'], bump.inputs['Height'])
    L(bump.outputs[0], b.inputs['Normal'])
    b.inputs['Coat Weight'].default_value = 0.2 if rug < 0.6 else 0.0
    b.inputs['Specular IOR Level'].default_value = 0.5 if rug < 0.6 else 0.1
    return m


def _touca(J, mat, frente, lado):
    """A base colada na cabeça, para não aparecer pele entre as mechas. frente/lado = altura da linha do cabelo."""
    c = J['cabeca'].matrix_world.translation
    vs, fs, A, E = [], [], 72, 22
    for i in range(E + 1):
        for k in range(A):
            az = 360 * k / A
            q = abs((az + 180) % 360 - 180)
            t = min(1.0, max(0.0, (q - 48) / 22))
            t = t * t * (3 - 2 * t)
            u = min(1.0, max(0.0, (q - 88) / 25))
            ini = (frente * (1 - t) + lado * t) * (1 - u) - 38 * u
            vs.append(c + couro(az, ini + (89.9 - ini) * i / E, 0.03)[0])
    for i in range(E):
        for k in range(A):
            a, b = i * A + k, i * A + (k + 1) % A
            fs.append((a, b, b + A, a + A))
    me = bpy.data.meshes.new('touca')
    me.from_pydata(vs, [], fs)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.materials.append(mat)
    o = bpy.data.objects.new(J['nome'] + '_touca', me)
    bpy.context.scene.collection.objects.link(o)
    return o


def espetado(J):
    rnd = random.Random(5)
    f, tras = Feixe(), Vector((0, 1, 0))
    for el, n, comp, larg in ((86, 5, 0.66, 0.17), (70, 9, 0.64, 0.17), (54, 14, 0.58, 0.165), (39, 18, 0.5, 0.155), (25, 20, 0.42, 0.16)):
        for k in range(n):
            az = -180 + 360 * (k + 0.5 * (el in (68, 36))) / n + rnd.uniform(-6, 6)
            q = abs(az)
            if (el < 45 and q < 62) or (el < 30 and q < 78):
                continue
            p, d = couro(az, el, -0.03)
            sai = d * 1.0 + CIMA * (0.55 if el > 30 else 0.1) + tras * 0.22 + Vector((rnd.uniform(-.2, .2), rnd.uniform(-.12, .12), 0))
            f.mecha(p, sai, sai + CIMA * 0.35 + tras * 0.15, comp * rnd.uniform(0.8, 1.2), larg * rnd.uniform(0.85, 1.15))
    for k in range(11):                                              # a frente: sobe da testa e abre para os lados
        az = -60 + 12 * k + rnd.uniform(-3, 3)
        p, d = couro(az, 44, -0.02)
        sai = d * 0.55 + CIMA * 1.0 + Vector((az / 130, 0, 0))
        f.mecha(p, sai, sai + tras * 0.5 + CIMA * 0.2, rnd.uniform(0.46, 0.66), 0.135)
    for el, n in ((14, 13), (-4, 11), (-22, 8)):                      # lados e nuca: para trás e para fora, curtos
        for lado in (-1, 1):
            for k in range(n):
                az = lado * (70 + 108 * k / (n - 1) + rnd.uniform(-4, 4))
                if (el < 0 and abs(az) < 92) or (el < -10 and abs(az) < 112):
                    continue
                p, d = couro(az, el, -0.02)
                sai = d * 0.55 + tras * 0.5 - CIMA * (0.15 if el > 10 else 0.55)
                f.mecha(p, sai, d * 0.45 + tras * 0.5 - CIMA * 0.5, rnd.uniform(0.3, 0.42), 0.12, 0.4)
    for lado in (-1, 1):                                             # costeletas
        for az, el in ((58, 30), (66, 20), (74, 8)):
            p, d = couro(lado * az, el, 0.0)
            f.mecha(p, -CIMA + d * 0.12, -CIMA - d * 0.05 + tras * 0.15, 0.36, 0.085, 0.35)
    m = mat_cabelo('kromo_espetado', '#0d0b10', '#3a3540', 0.34)
    B._prende(J, [_touca(J, mat_cabelo('touca_e', '#0d0b10', '#221f27', 0.9), 44, 10), f.objeto(J, 'kromo_cabelo_espetado', m)])


def solto(J):
    rnd = random.Random(11)
    f, tras = Feixe(), Vector((0, 1, 0))
    for el, n in ((-16, 8), (3, 13), (22, 17)):                   # lados e nuca caindo, com a ponta para fora
        for k in range(n):
            ini = {-16: 128, 3: 86, 22: 66}[el]                  # curto nos lados, só a nuca desce
            az = ini + (360 - 2 * ini) * k / (n - 1) + rnd.uniform(-4, 4)
            p, d = couro(az, el, 0.0)
            f.mecha(p, d * 0.65 - CIMA * 0.7, d * 0.5 - CIMA * 0.75 + Vector((rnd.uniform(-.25, .25), 0, 0)),
                    rnd.uniform(0.34, 0.46), 0.15 * rnd.uniform(0.9, 1.15), 0.5)
    for el, n, comp in ((36, 17, 0.6), (50, 14, 0.72), (66, 10, 0.78), (82, 6, 0.7)):                      # o volume de cima, ondulando para fora
        for k in range(n):
            az = -180 + 360 * (k + 0.5 * (el in (50, 82))) / n + rnd.uniform(-7, 7)
            p, d = couro(az, el, 0.0)
            gira = Vector((-d.y, d.x, 0)) * rnd.choice((-0.5, 0.5, 0.3))
            chao = Vector((d.x, d.y, 0)).normalized()
            frente = abs(az) < 50
            if el == 36 and abs(az) < 62:
                continue
            if abs(az) > 98:                                         # atrás o volume cai sobre a nuca, sem enrolar
                f.mecha(p, d * 0.75 + CIMA * 0.25 + chao * 0.2, chao * 0.3 - CIMA + gira * 0.5, comp * rnd.uniform(1.0, 1.25),
                        0.18 * rnd.uniform(0.9, 1.15), 0.5)
                continue
            f.mecha(p, d * 0.8 + CIMA * (1.0 if frente else 0.8) + gira * 0.5,
                    chao * (0.35 if frente else 0.8) - CIMA * (-0.1 if frente else 0.35) + gira,
                    comp * rnd.uniform(0.85, 1.15), 0.185 * rnd.uniform(0.9, 1.15), 0.5)
    for k in range(9):                                               # o topete: sobe da testa e vira para trás
        az = -48 + 12 * k + rnd.uniform(-3, 3)
        p, d = couro(az, 47, 0.0)
        f.mecha(p, d * 0.6 + CIMA * 0.95 + Vector((az / 100, 0, 0)), tras * 0.75 + CIMA * 0.35 + Vector((az / 70, 0, 0)),
                rnd.uniform(0.66, 0.84), 0.165, 0.5)
    for az, alvo, comp in ((-70, -70, 0.86), (-57, -64, 0.8), (-45, -52, 0.7), (-33, -44, 0.6), (-20, -12, 0.5), (-6, -16, 0.4),
                           (10, 20, 0.46), (22, 36, 0.62), (35, 45, 0.68), (48, 56, 0.76), (61, 64, 0.84), (72, 72, 0.9)):      # franja
        p, d = couro(az, 50, 0.03)
        q, e = couro(alvo, 8, 0.05)
        desce = (q - p).normalized()
        f.mecha(p, d * 0.75 + desce * 0.75, desce + d * 0.05, comp, 0.1, 0.42, fora=d)
    m = mat_cabelo('kromo_solto', '#1d120c', '#5d4130', 0.36)
    B._prende(J, [_touca(J, mat_cabelo('touca_s', '#1d120c', '#33221a', 0.9), 46, 6), f.objeto(J, 'kromo_cabelo_solto', m)])


def panela(J):
    """Panela de metal de cabeça para baixo: 14 lados, borda virada, cabo preto atrás."""
    c = J['cabeca'].matrix_world.translation
    m = estilo.mat_cor('panela', '#70727c', 0.3, 0.85, relevo=False)
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    rz, rampa = nt.nodes.new('ShaderNodeTexNoise'), nt.nodes.new('ShaderNodeValToRGB')      # metal usado: manchas e riscos
    rz.inputs['Scale'].default_value, rz.inputs['Detail'].default_value = 5, 9
    rampa.color_ramp.elements[0].position, rampa.color_ramp.elements[1].position = 0.3, 0.75
    rampa.color_ramp.elements[0].color, rampa.color_ramp.elements[1].color = (0.4,) * 3 + (1,), (0.62,) * 3 + (1,)
    nt.links.new(rz.outputs['Fac'], rampa.inputs[0])
    nt.links.new(rampa.outputs[0], b.inputs['Roughness'])
    preto = estilo.mat_cor('panela_cabo', '#141317', 0.45, relevo=False)
    N = 14
    perfil = [(0.79, 0.0), (0.79, 0.035), (0.725, 0.07), (0.675, 0.60), (0.64, 0.64)]
    dentro = [(0.62, 0.60), (0.685, 0.05), (0.76, 0.0)]
    vs, fs = [], []
    for r, z in perfil + dentro:
        vs += [Vector((max(r, 0.001) * math.sin(2 * math.pi * (k + 0.5) / N), -max(r, 0.001) * math.cos(2 * math.pi * (k + 0.5) / N), z))
               for k in range(N)]
    T = len(perfil + dentro)
    L1 = len(perfil)                                                # o fundo fecha por fora e por dentro
    fs += [tuple(range((L1 - 1) * N, L1 * N)), tuple(reversed(range(L1 * N, (L1 + 1) * N)))]
    for i in range(T):
        if i == L1 - 1:
            continue
        for k in range(N):
            a, a2, j = i * N + k, i * N + (k + 1) % N, (i + 1) % T
            fs.append((a, a2, j * N + (k + 1) % N, j * N + k))
    me = bpy.data.meshes.new('panela')
    me.from_pydata(vs, [], fs)
    me.materials.append(m)
    o = bpy.data.objects.new('kromo_panela', me)
    bpy.context.scene.collection.objects.link(o)
    q = o.modifiers.new('quina', 'BEVEL')
    q.width, q.segments, q.limit_method, q.angle_limit = 0.012, 2, 'ANGLE', math.radians(15)
    o.location = c + Vector((0, 0.03, 0.31))
    o.rotation_euler = (math.radians(-5), math.radians(4), 0)
    pecas = [o]
    for tam, dist, mat in (((0.15, 0.16, 0.1), 0.78, m), ((0.2, 0.72, 0.15), 1.18, preto)):        # cabo, para trás e para o lado
        h = B.r6._bloco_original('kromo_panela_cabo', tam, (0, 0, 0), {'frente': mat}, None, 0)
        g = h.modifiers.new('quina', 'BEVEL')
        g.width, g.segments = 0.045, 4
        a = math.radians(128)
        h.location = c + Vector((-math.sin(a) * dist, -math.cos(a) * dist, 0.5))
        h.rotation_euler = (0, 0, math.atan2(-math.cos(a), -math.sin(a)) - math.pi / 2)
        pecas.append(h)
    B._prende(J, pecas)


TOPOS = {'pintinho': B.pintinho, 'solto': solto, 'espetado': espetado, 'panela': panela}
