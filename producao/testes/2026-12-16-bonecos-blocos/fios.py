"""Cabelo natural do Kromo (16/12/2026): "deixe com aspecto de cabelo natural assim como nas imagens do ryex. Deixe o cabelo verde".

Cada mecha escorre pela cabeça e só solta a ponta. Ela tem um miolo (malha escura, dá volume) coberto por fios de verdade
(Curves do Blender), que se juntam na ponta. O contorno preto passa só por fora do cabelo inteiro, não em cada mecha.
"""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector

import blocos as B

estilo = B.estilo
CIMA, TRAS = np.array((0, 0, 1.0)), np.array((0, 1.0, 0))
RAIZ, MEIO, PONTA = '#021a08', '#0b6a24', '#4cc850'


def uni(v):
    return v / max(1e-9, np.linalg.norm(v))


def rumo(az, el):
    a, e = math.radians(az), math.radians(el)
    return np.array((math.cos(e) * math.sin(a), -math.cos(e) * math.cos(a), math.sin(e)))


def couro(az, el, vol=0.0):
    """Ponto na cabeça, com vol de cabelo por cima. Quanto mais volume, mais redonda fica a forma."""
    d = rumo(az, el)
    h = math.hypot(d[0], d[1])
    r = ((h / 0.61) ** 6 + (abs(d[2]) / 0.61) ** 6) ** (-1 / 6)
    R, Z = 0.70 + vol, 0.69 + vol
    r2 = ((h / R) ** 2.3 + (abs(d[2]) / Z) ** 2.3) ** (-1 / 2.3)
    return d * (max(r + 0.02, r2) if vol > 0 else r)


def suave(pts, n):
    """Curva que passa perto dos pontos (B-spline), com n + 1 amostras."""
    P = np.array([2 * pts[0] - pts[1], *pts, 2 * pts[-1] - pts[-2]])
    m = len(P) - 3
    sai = []
    for i in range(n + 1):
        x = min(m - 1e-6, m * i / n)
        k, t = int(x), x - int(x)
        b = np.array(((1 - t) ** 3, 3 * t ** 3 - 6 * t * t + 4, -3 * t ** 3 + 3 * t * t + 3 * t + 1, t ** 3)) / 6
        sai.append(b @ P[k:k + 4])
    return np.array(sai)


class Cabelo:
    N = 18

    def __init__(self, semente):
        self.rnd = np.random.default_rng(semente)
        self.fios, self.tons, self.v, self.vc, self.f = [], [], [], [], []
        self.base = 0.0                                                  # tom geral: negativo = mais escuro

    def mecha(self, pts, larg, gros=0.34, fios=280, ponta=0.015, raiz=0.45):
        rnd, N = self.rnd, self.N
        c = suave(pts, N)
        t = np.linspace(0, 1, N + 1)
        tg = np.gradient(c, axis=0)
        tg /= np.linalg.norm(tg, axis=1)[:, None]
        nor = np.array([uni(p) for p in c])
        for i in range(N + 1):                                          # a normal segue a mecha sem virar de repente
            base = nor[i] if i < 3 else 0.35 * nor[i] + 0.65 * nor[i - 1]
            nor[i] = uni(base - tg[i] * base.dot(tg[i]))
        lado = np.cross(tg, nor)
        w = larg * (raiz + (1 - raiz) * np.sin(np.minimum(1, t / 0.35) * math.pi / 2)) * (1 - np.clip((t - 0.2) / 0.8, 0, 1) ** 1.45 * (1 - ponta))
        tom = rnd.uniform(-1, 1)
        # miolo
        M, b0 = 10, len(self.v)
        for i in range(N + 1):
            for k in range(M):
                a = 2 * math.pi * k / M
                self.v.append(c[i] + 0.86 * w[i] * (lado[i] * math.cos(a) + nor[i] * gros * math.sin(a)))
                wc, hc = max(0.95 * w[i], 0.004), max(0.95 * w[i] * gros, 0.004)      # na casca a ponta não some
                self.vc.append(c[i] + lado[i] * wc * math.cos(a) + nor[i] * hc * math.sin(a))
        for i in range(N):
            for k in range(M):
                a, b = b0 + i * M + k, b0 + i * M + (k + 1) % M
                self.f.append((a, b, b + M, a + M))
        self.f += [tuple(range(b0, b0 + M)), tuple(range(b0 + N * M, b0 + N * M + M))]
        # fios: quase todos na casca de fora, alguns soltos
        for _ in range(fios):
            a = rnd.uniform(-0.15, 1.15) * math.pi if rnd.random() < 0.85 else rnd.uniform(0, 2 * math.pi)
            r = rnd.uniform(0.86, 1.02)
            solto = rnd.random() < 0.018
            u, v = r * math.cos(a), r * math.sin(a) * gros
            fim = 1 - 0.10 * rnd.random() ** 2
            s = np.linspace(0, fim, 13)
            g = lambda A: np.stack([np.interp(s, t, A[:, j]) for j in range(3)], 1)
            ww = np.interp(s, t, w)
            # cada fio cruza um pouco para o lado e os finais se juntam em pontinhas
            u2 = u + (rnd.normal(0, 0.07) + 0.08 * np.sin(s * rnd.uniform(2, 5) + rnd.uniform(0, 6))) * s
            p = g(c) + g(lado) * (ww * u2)[:, None] + g(nor) * (ww * v + 0.003)[:, None]
            if solto:
                p += (g(nor) * rnd.uniform(0.0, 0.03) + g(lado) * rnd.normal(0, 0.03)) * (s ** 2)[:, None]
            self.fios.append(p)
            self.tons.append(self.base + tom * 0.5 + rnd.normal(0, 0.45))

    def objetos(self, J, nome, raio=0.003):
        cen = np.array(J['cabeca'].matrix_world.translation)
        def malha(sufixo, vs):
            me = bpy.data.meshes.new(nome + sufixo)
            me.from_pydata([tuple(cen + p) for p in vs], [], self.f)
            bm = bmesh.new()
            bm.from_mesh(me)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            bm.to_mesh(me)
            bm.free()
            me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
            return me
        me = malha('_miolo', self.v)
        me.materials.append(_fosco(nome + '_fundo', '#06451a'))
        miolo = bpy.data.objects.new(nome + '_miolo', me)
        miolo['sem_contorno'] = True
        # casca: só para o contorno; blocos.contorno a afasta da câmera, e a linha passa só por fora do cabelo
        casca = bpy.data.objects.new(nome + '_casca', malha('_casca', self.vc))
        casca['so_contorno'] = True
        casca.hide_render = True
        cu = bpy.data.hair_curves.new(nome)
        cu.add_curves([len(p) for p in self.fios])
        cu.attributes['position'].data.foreach_set('vector', (np.concatenate(self.fios) + cen).astype('f').ravel())
        ra = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT')
        ra.data.foreach_set('value', np.concatenate([raio * (1 - 0.75 * np.linspace(0, 1, len(p)) ** 2) for p in self.fios]).astype('f'))
        cu.attributes.new('tom', 'FLOAT', 'CURVE').data.foreach_set('value', np.array(self.tons, 'f'))
        cu.materials.append(mat_fios(nome))
        o = bpy.data.objects.new(nome, cu)
        for x in (miolo, casca, o):
            bpy.context.scene.collection.objects.link(x)
        return [miolo, casca, o]


def mat_fios(nome):
    """Raiz escura, ponta clara, cada fio com um tom um pouco diferente; brilho macio, sem cara de plástico."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b, n, L = nt.nodes['Principled BSDF'], nt.nodes.new, nt.links.new
    inf, at, soma, rampa = n('ShaderNodeHairInfo'), n('ShaderNodeAttribute'), n('ShaderNodeMath'), n('ShaderNodeValToRGB')
    at.attribute_name = 'tom'
    soma.operation, soma.inputs[1].default_value = 'MULTIPLY_ADD', 0.16
    L(at.outputs['Fac'], soma.inputs[0])
    L(inf.outputs['Intercept'], soma.inputs[2])
    L(soma.outputs[0], rampa.inputs[0])
    e = rampa.color_ramp.elements
    e[0].position, e[0].color = 0.0, (*estilo.lin(RAIZ), 1)
    e[1].position, e[1].color = 1.0, (*estilo.lin(PONTA), 1)
    k = e.new(0.5)
    k.color = (*estilo.lin(MEIO), 1)
    L(rampa.outputs[0], b.inputs['Base Color'])
    b.inputs['Coat Weight'].default_value = 0.0
    b.inputs['Roughness'].default_value, b.inputs['Specular IOR Level'].default_value = 0.6, 0.1
    return m


def _fosco(nome, cor):
    m = estilo.mat_cor(nome, cor, 0.95, relevo=False)
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Specular IOR Level'].default_value = b.inputs['Coat Weight'].default_value = 0.0
    return m


def _touca(J, frente, lado, nuca=38):
    import cabelos
    o = cabelos._touca(J, _fosco('kromo_couro', '#063a14'), frente, lado, nuca)
    o['sem_contorno'] = True
    return o


def _voltas(n, ini, rnd, meio=0.0):
    """n ângulos em volta da cabeça, pulando o rosto (|az| < ini)."""
    for k in range(n):
        yield ini + (360 - 2 * ini) * (k + meio) / (n - 1 + 2 * meio) + rnd.uniform(-3, 3)


def solto(J):
    """Nasce no redemoinho, escorre em camadas até a orelha e a nuca, com franja e pontas viradas para fora."""
    c = Cabelo(7)
    rnd = c.rnd

    def desce(az, e0, e1, vol, larg, vira, gira=0.0, fios=280):
        q = abs((az + 180) % 360 - 180)
        pts = []
        for j in range(5):
            s = j / 4
            pts.append(couro(az + gira * s ** 1.5, e0 + (e1 - e0) * s, vol * (0.3 + 0.7 * math.sin(math.pi / 2 * min(1, s * 1.8 + 0.1)))))
        fora = uni(pts[-1] * np.array((1, 1, 0)))
        lado = np.array((-fora[1], fora[0], 0)) * math.copysign(1, gira or 1)
        seg = uni(pts[-1] - pts[-2])
        pts.append(pts[-1] + 0.10 * uni(seg + fora * vira * 0.6) + lado * 0.02)
        pts.append(pts[-1] + 0.10 * uni(seg * 0.5 + fora * vira + lado * 0.5))
        c.mecha(pts, larg * rnd.uniform(0.85, 1.15), fios=fios)

    for az in _voltas(24, 68, rnd):                                      # camada de baixo: orelha e nuca
        q = abs(az - 180)
        desce(az, 46, (-34 if q < 62 else -8) + rnd.uniform(-6, 6), 0.03, 0.135, 0.5, rnd.uniform(-14, 14))
    for az in _voltas(22, 56, rnd):                                      # do meio
        q = abs(az - 180)
        desce(az, 66, (-8 if q < 70 else 2) + rnd.uniform(-7, 7), 0.09, 0.145, 0.75, rnd.uniform(-18, 18))
    for az in _voltas(17, 40, rnd):                                      # de cima
        desce(az, 86, 24 + rnd.uniform(-8, 8), 0.15, 0.15, 0.85, rnd.uniform(-24, 24))
    for az, fim, e1 in ((-60, -66, 0), (-46, -58, 6), (-34, -44, 15), (-22, -33, 23), (-11, -20, 28), (2, -6, 31),
                        (12, 10, 25), (22, 27, 24), (33, 43, 20), (46, 60, 12), (59, 69, 2)):                   # franja
        desce(az, 84, e1 + 5, 0.12 + rnd.uniform(0, 0.035), 0.105, 0.12, fim - az, 300)
    for k in range(9):                                                   # o redemoinho, por cima das raízes
        az = 360 * k / 9 + rnd.uniform(-10, 10)
        desce(az, 87, 40 + rnd.uniform(-9, 9), 0.165, 0.12, 0.45, 38, 260)
    B._prende(J, [_touca(J, 46, 6), *c.objetos(J, 'kromo_cabelo_solto')])


def espetado(J):
    """Testa livre: sai da linha do cabelo, sobe e vai para trás; nos lados escorre para trás e na nuca desce."""
    c = Cabelo(3)
    rnd = c.rnd

    def sai(az, el, comp, larg, fios=280):
        d = rumo(az, el)
        b = max(0.0, uni(d * np.array((1, 1, 0)))[1]) ** 1.5             # 0 = frente e lados; 1 = atrás
        sobe = (1 - b) * np.interp(el, (-20, 8, 28, 46), (-0.9, -0.45, 0.1, 1.2)) + b * np.interp(el, (-20, 48, 66), (-1, -0.9, 0.9))
        lev = np.interp(el, (-20, 15, 35, 50, 85), (0.06, 0.14, 0.32, 0.75, 0.95))
        jeito = np.array((rnd.normal(0, 0.13), rnd.normal(0, 0.08), rnd.normal(0, 0.07)))
        alvo = TRAS * (1 - b * (el < 55)) * 0.8 + CIMA * sobe + jeito
        fl = uni(alvo - d * alvo.dot(d) + 1e-4)                          # o fluxo, rente à cabeça
        d2 = uni(d + CIMA * 0.5 * (el > 40))
        p0 = couro(az, el) - d * 0.03
        p1 = p0 + comp * 0.30 * uni(fl * 0.8 + d2 * lev * 1.1)
        p2 = p1 + comp * 0.34 * uni(fl + d2 * lev * 0.9)
        p3 = p2 + comp * 0.36 * uni(fl + d2 * lev * 0.45 + TRAS * 0.35 * (el > 40) + jeito * 1.5)      # a ponta curva para trás
        c.mecha([p0, p1, p2, p3], larg * rnd.uniform(0.8, 1.2), 0.5, fios, 0.01, 0.75)

    for el, n, ini, comp, larg in ((-18, 16, 112, 0.36, 0.10), (-5, 18, 94, 0.44, 0.105), (8, 21, 80, 0.50, 0.11), (20, 23, 70, 0.54, 0.115),
                                   (31, 24, 63, 0.60, 0.12), (41, 24, 58, 0.66, 0.12), (52, 13, 100, 0.66, 0.12)):
        for az in _voltas(n, ini, rnd):
            sai(az, el + rnd.uniform(-4, 4), comp * rnd.uniform(0.8, 1.2), larg)
    for k in range(17):                                                  # a linha da testa
        sai(-64 + 8 * k + rnd.uniform(-3, 3), 46 + rnd.uniform(-1.5, 3), 0.66 * rnd.uniform(0.75, 1.2), 0.105)
    for el, n, comp, larg in ((56, 18, 0.78, 0.12), (66, 15, 0.84, 0.125), (77, 10, 0.86, 0.13), (87, 5, 0.82, 0.13)):
        for k in range(n):
            sai(360 * (k + 0.5 * (el in (56, 77))) / n + rnd.uniform(-7, 7), el + rnd.uniform(-2, 3), comp * rnd.uniform(0.75, 1.2), larg)
    for lado in (-1, 1):                                                 # costeletas finas, descendo
        for az, el, comp in ((60, 40, 0.46), (64, 33, 0.48), (69, 25, 0.46), (75, 16, 0.42), (81, 8, 0.36)):
            p = [couro(lado * (az + 7 * j), el - comp * 22 * j, 0.0) * 1.035 for j in range(4)]
            c.mecha(p, 0.085, 0.3, 220, 0.02, 0.8)
    B._prende(J, [_touca(J, 45, 8, 22), *c.objetos(J, 'kromo_cabelo_espetado')])
