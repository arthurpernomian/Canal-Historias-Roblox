"""Os dois cabelos das referências 16 e 17, mecha por mecha ("recrie exatamente esses dois estilos", 16/12/2026).

Medidas tiradas das fotos (1 unidade; a cabeça tem 1,2 de largura; x = lado, z = altura a partir do centro da cabeça).
A (ref. 16): dois andares. O de cima nasce na testa, sobe e faz gancho; a franja cai em garra, abrindo para os lados.
B (ref. 17): risca no meio, faixas largas que sobem em arco e caem em cortina; quase liso, com uma faixa de brilho.
"""
import math

import bmesh
import bpy
import numpy as np

import blocos as B
import fios as F

uni = F.uni
CORES = {  # fundo, corpo, risco claro
    'castanho': ('#060403', '#170f0a', '#4f3828'),
    'verde': ('#010f05', '#063f16', '#259a3c'),
    'claro1': ('#06300f', '#1c8a34', '#5fd468'),     # "quero um verde mais claro" (16/12/2026): três tons
    'claro2': ('#0b4a18', '#35b84a', '#92f08c'),
    'claro3': ('#2a5208', '#7cc926', '#ccf56a'),     # puxado para o limão
    'branco': ('#aab4c6', '#f6f8fc', '#ffffff'),     # sombra azulada e luz própria, senão vira prateado
    'limao': ('#2f7a00', '#74fa00', '#b4ff4a'),      # a cor da imagem que o usuário mandou (uns #77ff00, estimado a olho)
}


def passa(pts, n):
    """Curva que passa exatamente pelos pontos medidos (Catmull-Rom)."""
    P = np.array([2 * pts[0] - pts[1], *pts, 2 * pts[-1] - pts[-2]])
    m, sai = len(pts) - 1, []
    for i in range(n + 1):
        x = min(m - 1e-6, m * i / n)
        k, t = int(x), x - int(x)
        a, b, c, d = P[k:k + 4]
        sai.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(sai)


def polar(th, raio, z):
    """th em graus: 0 = testa, 90 = orelha esquerda do boneco, 180 = nuca."""
    a = math.radians(th)
    return np.array((raio * math.sin(a), -raio * math.cos(a), z))


def _aperta(p, lado, alto):
    """Traz o ponto para perto da cabeça: só encolhe o que passa dela."""
    x, y, z = p
    d = math.hypot(x, y)
    if d > 0.63:
        x, y = (v * (0.63 + (d - 0.63) * lado) / d for v in (x, y))
    return np.array((x, y, 0.62 + (z - 0.62) * alto if z > 0.62 else z))


def cranio(th, el, vol):
    """Ponto a uma distância vol da cabeça. th como em polar(); el: 90 = topo, 0 = altura da orelha, negativo = nuca."""
    e = math.radians(el)
    c, n = math.cos(e), math.sin(e)
    d = (abs(c / 0.61) ** 4 + abs(n / 0.60) ** 4) ** -0.25 + vol
    return polar(th, d * c, d * n) + np.array((0.03, 0.16, 0)) * max(0, n) ** 5         # o redemoinho fica atrás do topo


def _costas(h):
    """Trás: tudo sai do redemoinho e desce em camadas, da nuca para cima, com tamanho, rumo e largura variados."""
    r = h.r
    #       de, até, n, abertura, largura, volume no meio, volume na ponta
    for c, (de, ate, n, abre, w, vm, vp) in enumerate(((8, -31, 15, 78, 0.105, 0.045, 0.01), (30, -22, 12, 84, 0.14, 0.075, 0.04), (52, -9, 10, 90, 0.165, 0.11, 0.08),
                                                       (70, 8, 9, 98, 0.175, 0.135, 0.11), (87, 27, 8, 120, 0.18, 0.15, 0.14))):
        for k in range(n):
            u = 2 * (k + 0.5 * (c % 2)) / (n - 1) - 1                                # camadas desencontradas, como telhas
            th = 180 + abre * u + r.uniform(-4, 4)
            fim = ate + (7 if k % 2 else -6) + r.uniform(-4, 4) + (12 * abs(u) if c < 2 else 0)
            vira = (-9 * u if c < 2 else 9 * u + 7) + r.uniform(-7, 7)              # a nuca fecha no centro; em cima abre e gira um pouco
            onda = -0.12 * vira + r.uniform(-2.5, 2.5)                                   # curva leve: só a ponta vira
            solta = r.uniform(0.05, 0.08) if c in (1, 2, 3) and r.random() < 0.3 else 0.0
            P = [cranio(th, de, 0.0), cranio(th + 0.5 * onda, de + (fim - de) * 0.33, vm),
                 cranio(th + onda, de + (fim - de) * 0.68, vm * 1.05), cranio(th + vira, fim, vp + solta)]
            h.tufo(P, w * r.uniform(0.88, 1.12), 2, 0.06, ponta=1.4, inicio=0.4, raiz=0.6, gros=0.62)


class Malha:
    def __init__(self, semente, sulco, gros):
        self.r = np.random.default_rng(semente)
        self.sulco, self.gros = sulco, gros
        self.v, self.f, self.uv, self.n = [], [], [], 0
        self.metade, self.lado_x = [], None      # de que metade é cada face (cabelo de duas cores)
        self.junto = None       # (lado, alto): quanto do volume fica; None = como na referência

    def mecha(self, pts, w, ponta=1.6, inicio=0.25, raiz=0.7, N=26, gros=None, giro=0.0, centro=(0, 0, 0.1)):
        """Faixa curva de seção em lente, com sulcos no comprimento. ponta: maior = afina mais tarde (ponta mais cheia)."""
        M, r = 36, self.r
        if self.junto:
            pts, w = [_aperta(p, *self.junto) for p in pts], w * 0.92
        gros = gros or self.gros
        c = passa([np.array(p, float) for p in pts], N)
        t = np.linspace(0, 1, N + 1)
        tg = np.gradient(c, axis=0)
        tg /= np.linalg.norm(tg, axis=1)[:, None]
        nor = np.zeros_like(c)
        for i in range(N + 1):
            b = uni(c[i] - np.array(centro))
            b = b if i == 0 else 0.3 * b + 0.7 * nor[i - 1]
            nor[i] = uni(b - tg[i] * b.dot(tg[i]))
        lado = np.cross(tg, nor)
        W = w * (raiz + (1 - raiz) * np.sin(np.minimum(1, t / 0.4) * math.pi / 2)) * (1 - np.clip((t - inicio) / (1 - inicio), 0, 1) ** ponta)
        W = np.maximum(W, 0.0025)
        fa = r.uniform(0, 6.28, 3)
        fr = (9, 14, 23)
        b0, sid = len(self.v), r.uniform(0, 50)
        for i in range(N + 1):
            for k in range(M):
                a = 2 * math.pi * k / M
                x, y = math.cos(a), math.sin(a)
                s = 1 - self.sulco * (0.5 * abs(math.sin(fr[0] * x / 2 + fa[0])) + 0.3 * abs(math.sin(fr[1] * x / 2 + fa[1])) + 0.2 * abs(math.sin(fr[2] * x / 2 + fa[2]))) * (y > 0)
                h = gros if y > 0 else gros * 0.45
                q = giro * t[i]
                dl, dn = W[i] * x, W[i] * h * abs(y) ** 0.8 * np.sign(y) * s
                self.v.append(c[i] + lado[i] * (dl * math.cos(q) - dn * math.sin(q)) + nor[i] * (dl * math.sin(q) + dn * math.cos(q)))
                self.uv.append((x * w * 8 + sid, t[i]))
        for i in range(N):
            for k in range(M):
                a, b = b0 + i * M + k, b0 + i * M + (k + 1) % M
                self.f.append((a, b, b + M, a + M))
        x = self.lado_x if self.lado_x is not None else float(np.mean([p[0] for p in pts]))
        self.metade += [int(x > 0)] * (N * M + 2)                 # 1 = esquerda do boneco
        self.f += [tuple(range(b0, b0 + M)), tuple(range(b0 + N * M, b0 + (N + 1) * M))]

    def tufo(self, pts, w, lascas=3, abre=0.05, **k):
        """Uma mecha grande com lascas por cima: é o que divide a ponta em várias."""
        r = self.r
        P = [np.array(p, float) for p in pts]
        self.lado_x = float(np.mean([p[0] for p in P]))         # a mecha inteira fica de uma cor só
        self.mecha(P, w, **k)
        for j in range(lascas):
            u = (j + 0.5) / lascas * 2 - 1 + r.uniform(-0.15, 0.15)
            tg = uni(P[-1] - P[0])
            lado = uni(np.cross(tg, uni(P[len(P) // 2] - np.array((0, 0, 0.1)))))
            fora = uni(P[len(P) // 2] - np.array((0, 0, 0.1)))
            Q = []
            for i, p in enumerate(P):
                s = i / (len(P) - 1)
                Q.append(p + lado * (u * w * 0.62 * (1 - 0.35 * s) + u * abre * s * s) + fora * w * self.gros * 0.45 * (1 - abs(u) * 0.6) * (1 - 0.5 * s))
            Q[-1] = Q[-1] + (Q[-1] - Q[-2]) * r.uniform(-0.30, 0.12)
            self.mecha(Q, w * r.uniform(0.42, 0.6), **k)
        self.lado_x = None

    def objetos(self, J, nome, mat):
        cen = np.array(J['cabeca'].matrix_world.translation)
        me = bpy.data.meshes.new(nome)
        me.from_pydata([tuple(cen + p) for p in self.v], [], self.f)
        uv = me.uv_layers.new(name='uv')
        for lp in me.loops:
            uv.data[lp.index].uv = self.uv[lp.vertex_index]
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        for x in mat if isinstance(mat, (list, tuple)) else (mat,):
            me.materials.append(x)
        if isinstance(mat, (list, tuple)):
            me.polygons.foreach_set('material_index', self.metade)
        o, casca = bpy.data.objects.new(nome, me), bpy.data.objects.new(nome + '_casca', me.copy())
        o['sem_contorno'], casca['so_contorno'], casca.hide_render = True, True, True
        for x in (o, casca):
            bpy.context.scene.collection.objects.link(x)
        return [o, casca]


def material(nome, cor, riscos):
    """riscos=True: fios claros e finos (A). False: liso, com uma faixa larga de brilho pintada no arco (B)."""
    fundo, corpo, claro = (B.estilo.lin(c) for c in CORES[cor])
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b, n, L = nt.nodes['Principled BSDF'], nt.nodes.new, nt.links.new
    uv, sep = n('ShaderNodeUVMap'), n('ShaderNodeSeparateXYZ')
    L(uv.outputs[0], sep.inputs[0])

    def ruido(ex, ey, det):
        mp, rz = n('ShaderNodeMapping'), n('ShaderNodeTexNoise')
        mp.inputs['Scale'].default_value = (ex, ey, 1)
        rz.inputs['Scale'].default_value, rz.inputs['Detail'].default_value = 1, det
        L(uv.outputs[0], mp.inputs[0])
        L(mp.outputs[0], rz.inputs['Vector'])
        return rz.outputs['Fac']

    def rampa(ent, *pts):
        rp = n('ShaderNodeValToRGB')
        e = rp.color_ramp.elements
        while len(e) < len(pts):
            e.new(0.5)
        for el, (p, c) in zip(e, pts):
            el.position, el.color = p, (*c, 1) if len(c) == 3 else c
        L(ent, rp.inputs[0])
        return rp.outputs[0]

    def mistura(fac, a, c, modo='MIX'):
        mx = n('ShaderNodeMix')
        mx.data_type, mx.blend_type = 'RGBA', modo
        if hasattr(fac, 'links'):
            L(fac, mx.inputs['Factor'])
        else:
            mx.inputs['Factor'].default_value = fac
        L(a, mx.inputs['A'])
        L(c, mx.inputs['B'])
        return mx.outputs['Result']
    preto, branco = (0, 0, 0), (1, 1, 1)
    if riscos:
        fino, medio = ruido(22, 1.3, 4), ruido(3.2, 1.0, 2)
        cor1 = rampa(fino, (0.36, fundo), (0.50, corpo), (0.70, claro))
        cor2 = rampa(medio, (0.35, (0.55 if cor == 'branco' else 0.35,) * 3), (0.65, (1.25,) * 3))
        final = mistura(1.0, cor1, cor2, 'MULTIPLY')
        sombra = rampa(sep.outputs['Y'], (0.0, (0.30,) * 3), (0.30, (0.9,) * 3), (1.0, (1.0,) * 3))
        final = mistura(1.0, final, sombra, 'MULTIPLY')
        bump = n('ShaderNodeBump')
        bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = 0.6, 0.02
        L(fino, bump.inputs['Height'])
        L(bump.outputs[0], b.inputs['Normal'])
        b.inputs['Roughness'].default_value, b.inputs['Specular IOR Level'].default_value = 0.55, 0.14
    else:
        # a faixa de brilho tem a borda recortada: o ruído empurra o começo e o fim dela
        rz, soma = ruido(1.7, 0.4, 2), n('ShaderNodeMath')
        soma.operation, soma.inputs[1].default_value = 'MULTIPLY_ADD', 0.42
        L(rz, soma.inputs[0])
        L(sep.outputs['Y'], soma.inputs[2])
        faixa = rampa(soma.outputs[0], (0.40, preto), (0.47, branco), (0.60, branco), (0.70, preto))
        base = rampa(sep.outputs['Y'], (0.0, fundo), (0.22, corpo), (1.0, corpo))
        alto = rampa(sep.outputs['Y'], (0.0, claro), (1.0, claro))
        meio = n('ShaderNodeMath')
        meio.operation, meio.inputs[1].default_value = 'MULTIPLY', 0.6
        L(faixa, meio.inputs[0])
        final = mistura(meio.outputs[0], base, alto)
        b.inputs['Roughness'].default_value, b.inputs['Specular IOR Level'].default_value = 0.66, 0.16
    L(final, b.inputs['Base Color'])
    if cor == 'branco':
        L(final, b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = 0.14
    return m


def _base(J, cor, frente, lado, nuca):
    import cabelos
    cor, outra = cor if isinstance(cor, tuple) else (cor, None)
    o = cabelos._touca(J, F._fosco('couro_' + cor, CORES[cor][1]), frente, lado, nuca)
    if outra:
        o.data.materials.append(F._fosco('couro_' + outra, CORES[outra][1]))
        x0 = J['cabeca'].matrix_world.translation.x
        for p in o.data.polygons:
            p.material_index = int(p.center.x > x0)
    o['sem_contorno'] = True
    return o


def _topo_fluido(h):
    """O alto do topete, refeito (16/12/2026): "quero o kromo 1, do cabelo para cima. Mas arrume a parte de cima".
    Fileiras de mechas que nascem perto da testa e correm para trás, todas no mesmo rumo, cada fileira por cima do começo da seguinte."""
    def alto(x, y, v):
        R, d = 0.655 + v, math.hypot(x, y)
        return (max(0.0, R ** 2.7 - min(d, R * 0.97) ** 2.7)) ** (1 / 2.7)

    def p(x, y, v):
        return np.array((x, y, alto(x, y, v)))
    k = dict(N=34, inicio=0.40, raiz=0.62, ponta=1.45)
    for s in (-1, 1):
        # de trás para a frente: a da frente fica por cima e termina com a ponta levantada
        for f, (y0, comp, pico, ponta, w) in enumerate(((0.16, 0.44, 0.10, 0.06, 0.135), (-0.06, 0.46, 0.15, 0.12, 0.135), (-0.27, 0.44, 0.19, 0.20, 0.13), (-0.44, 0.40, 0.21, 0.29, 0.12))):
            for i in range(5):
                x = 0.045 + 0.118 * i + 0.03 * (f % 2)
                o = math.sin(i * 1.7 + f * 1.1)                                # vizinhas parecidas: muda devagar
                c = comp * (1 + 0.10 * o)
                ab = 1 + 0.10 * i / 4
                baixa = 1 - 0.45 * (i / 4) ** 2                                # para os lados, mais deitada
                h.tufo([p(s * x * 0.92, y0 - 0.05, 0.0), p(s * x, y0 + c * 0.22, pico * 0.85 * baixa), p(s * x * ab, y0 + c * 0.58, pico * baixa), p(s * x * ab * 1.04, y0 + c, (ponta + 0.025 * o) * baixa)], w, 3, 0.05, **k)
        # lados: a mesma corrente, descendo em curva da têmpora para trás da orelha
        for f, (el, v, w) in enumerate(((30, 0.085, 0.13), (46, 0.115, 0.135))):
            for i in range(6):
                th = 58 + 17 * i + 8 * f
                o = math.sin(i * 1.3 + f)
                h.tufo([cranio(s * (th - 10), el + 24, v * 0.5), cranio(s * (th - 2), el + 13, v), cranio(s * (th + 9), el, v + 0.015), cranio(s * (th + 21), el - 17 + 4 * o, v + 0.045)], w, 3, 0.05, **k)


def _a(cor, leve=False, fluido=False):
    """leve=True: menos volume e a parte de trás em camadas (pedido do usuário, 16/12/2026)."""
    def faz(J):
        h = Malha(5, 0.16, 0.62)
        h.junto = (0.50, 0.68) if leve else None
        r = h.r
        # ---- andar de cima, frente: (raiz, meio, ..., ponta), meia largura
        cima = [
            (((0.02, -0.57, 0.50), (0.00, -0.66, 0.72), (0.02, -0.58, 0.92), (0.16, -0.40, 1.10)), 0.13),          # fecha o vão do meio
            (((0.08, -0.60, 0.40), (0.09, -0.75, 0.60), (0.26, -0.72, 0.84), (0.32, -0.52, 1.13)), 0.135),         # o topete grande do centro
            (((-0.04, -0.60, 0.46), (-0.18, -0.76, 0.66), (-0.20, -0.68, 0.88), (0.05, -0.52, 1.14)), 0.135),
            (((-0.24, -0.59, 0.46), (-0.42, -0.72, 0.62), (-0.50, -0.64, 0.82), (-0.34, -0.50, 1.05)), 0.12),       # gancho da esquerda
            (((-0.42, -0.54, 0.46), (-0.62, -0.60, 0.57), (-0.70, -0.52, 0.73), (-0.60, -0.42, 0.93)), 0.105),
            (((0.26, -0.60, 0.46), (0.44, -0.73, 0.64), (0.45, -0.62, 0.86), (0.27, -0.48, 1.12)), 0.12),
            (((0.40, -0.56, 0.46), (0.62, -0.64, 0.60), (0.64, -0.54, 0.80), (0.48, -0.42, 1.01)), 0.115),
            (((0.50, -0.46, 0.44), (0.76, -0.46, 0.56), (0.78, -0.38, 0.70), (0.66, -0.30, 0.86)), 0.11),
            (((-0.52, -0.42, 0.44), (-0.77, -0.38, 0.54), (-0.80, -0.30, 0.68), (-0.70, -0.22, 0.86)), 0.11),
        ]
        for p, w in cima:
            h.tufo(p, w * 1.06, 3, 0.09, ponta=1.45, inicio=0.35, raiz=0.75)
        # ---- ombros do cabelo: ganchos que arredondam os lados
        for lado in (-1, 1):
            for th, z, w in ((62, 0.42, 0.12), (78, 0.46, 0.13), (95, 0.44, 0.13), (112, 0.46, 0.13)):
                z += r.uniform(-0.03, 0.03)
                if not fluido:
                    h.tufo((polar(lado * th, 0.60, z), polar(lado * (th + 3), 0.82, z + 0.08), polar(lado * (th + 8), 0.84, z + 0.26), polar(lado * (th + 12), 0.70 + r.uniform(0, 0.08), z + (0.36 if leve else 0.44))), w, 3, 0.07, ponta=1.45, inicio=0.35)
                h.tufo((polar(lado * th, 0.60, z + 0.02), polar(lado * th, 0.80, z - 0.04), polar(lado * (th - 4), 0.84, z - 0.20), polar(lado * (th - 10), 0.90 + r.uniform(0, 0.08), z - 0.36)), w, 2, 0.05, ponta=1.45, inicio=0.35)
        # ---- topo, atrás da primeira fila: mechas jogadas para trás, com a ponta levantada
        for y, n, z in ((-0.36, 6, 1.06), (-0.12, 7, 1.06), (0.12, 6, 1.00))[:0 if fluido else 2 if leve else 3]:
            for k in range(n):
                x = -0.52 + 1.04 * k / (n - 1) + r.uniform(-0.04, 0.04)
                zz = z - (1.15 if leve else 0.75) * abs(x) ** 2.2
                g = r.uniform(-0.14, 0.14)
                h.tufo(((x * 0.85, y, 0.52), (x * 1.12 + g * 0.3, y - 0.04, zz - 0.14), (x * 1.18 + g, y + 0.14, zz), (x * 1.08 + g * 1.5, y + 0.34, zz + (r.uniform(-0.12, 0.03) if leve else r.uniform(0.02, 0.14)))),
                       0.13 * r.uniform(0.9, 1.1), 3, 0.06, ponta=1.5, inicio=0.3)
        # ---- franja em garra
        franja = [
            (((-0.14, -0.58, 0.54), (-0.36, -0.74, 0.50), (-0.46, -0.74, 0.30), (-0.36, -0.68, 0.06)), 0.10),
            (((-0.34, -0.55, 0.50), (-0.58, -0.64, 0.42), (-0.66, -0.58, 0.22), (-0.56, -0.56, -0.02)), 0.095),
            (((0.00, -0.60, 0.50), (-0.14, -0.73, 0.46), (-0.20, -0.73, 0.33), (-0.12, -0.68, 0.16)), 0.058),
            (((0.16, -0.60, 0.46), (0.29, -0.72, 0.44), (0.35, -0.72, 0.33), (0.27, -0.68, 0.19)), 0.05),
            (((0.20, -0.58, 0.52), (0.46, -0.74, 0.49), (0.55, -0.72, 0.28), (0.41, -0.68, 0.05)), 0.10),
            (((0.42, -0.52, 0.48), (0.66, -0.60, 0.38), (0.71, -0.53, 0.20), (0.58, -0.54, -0.04)), 0.095),
        ]
        franja += [                                                      # preenchem a têmpora
            (((-0.44, -0.46, 0.50), (-0.68, -0.48, 0.38), (-0.73, -0.42, 0.16), (-0.63, -0.42, -0.10)), 0.10),
            (((0.48, -0.44, 0.50), (0.71, -0.46, 0.36), (0.75, -0.40, 0.14), (0.65, -0.42, -0.12)), 0.10),
            (((-0.22, -0.58, 0.54), (-0.46, -0.71, 0.49), (-0.56, -0.67, 0.30), (-0.46, -0.64, 0.10)), 0.085),
            (((0.30, -0.57, 0.52), (0.55, -0.69, 0.46), (0.63, -0.64, 0.28), (0.50, -0.62, 0.06)), 0.085),
        ]
        for p, w in franja:
            h.tufo(p, w * 1.12, 2, 0.012, ponta=1.5, inicio=0.3, raiz=0.65)
        # ---- lados e nuca em volta da cabeça: descem e viram a ponta para fora, na altura da orelha
        for n, ini, w, pts in ((13, 112, 0.15, ((0.36, 0.84), (0.70, 0.82), (0.86, 0.54), (0.86, 0.27))),
                               (19, 58, 0.125, ((0.56, 0.50), (0.80, 0.40), (0.79, 0.14), (0.93, 0.02))),
                               (20, 66, 0.11, ((0.58, 0.18), (0.71, 0.06), (0.68, -0.12), (0.73, -0.27))))[1 if leve else 0:]:
            for k in range(n):
                th = ini + (360 - 2 * ini) * k / (n - 1) + r.uniform(-3, 3)
                g, dz, q = r.uniform(-9, 9), r.uniform(-0.05, 0.05), abs(th - 180)
                if leve and q < 72:
                    continue
                P = [polar(th + g * i / 3, a, z + dz * i / 2) for i, (a, z) in enumerate(pts)]
                if w < 0.12 and q > 75:
                    P[-1][2] += 0.12
                if w == 0.125 and q < 70:                                # na nuca não vira tanto para fora
                    P[-1] = polar(th + g, 0.82, -0.06 + dz)
                if leve and w == 0.125:                                  # a pontinha virada para fora continua
                    P[-1] = polar(th + g, 1.06, 0.06 + dz)
                h.tufo(P, w, 2, 0.05, ponta=1.6, inicio=0.3)
        if leve:
            h.junto, h.r = None, np.random.default_rng(3)
            _costas(h)
            if fluido:
                _topo_fluido(h)
            for lado in (-1, 1):                                         # fecha o vão entre os lados e o topo
                for th in () if fluido else (66, 80, 94, 108, 122):
                    h.tufo([cranio(lado * (th + 14), 74, 0.05), cranio(lado * (th + 6), 58, 0.17), cranio(lado * th, 44, 0.17), cranio(lado * (th - 6), 28, 0.11)], 0.15, 2, 0.04, ponta=1.5, inicio=0.35)
            for lado in (-1, 1):                                         # costeleta fina e pontuda
                h.tufo([polar(lado * 66, 0.66, 0.16), polar(lado * 65, 0.705, -0.02), polar(lado * 62, 0.69, -0.19), polar(lado * 57, 0.655, -0.36)], 0.10, 2, 0.015, ponta=1.15, inicio=0.2)
        nome = 'kromo_estilo_a' + ('2' if leve else '')
        B._prende(J, [_base(J, cor, 44, 4, 18), *h.objetos(J, nome, [material(nome + c, c, True) for c in cor] if isinstance(cor, tuple) else material(nome + cor, cor, True))])
    return faz


def _b(cor):
    def faz(J):
        h = Malha(8, 0.06, 0.42)
        r = h.r
        k = dict(ponta=4.0, inicio=0.35, raiz=0.6)
        # ---- cortina: do centro para fora, cada faixa nasce na risca, sobe, dobra e cai
        esq = [
            (((0.00, -0.60, 0.88), (-0.11, -0.75, 0.88), (-0.24, -0.79, 0.68), (-0.29, -0.76, 0.44), (-0.24, -0.70, 0.22)), 0.16),
            (((-0.01, -0.50, 1.00), (-0.20, -0.69, 1.02), (-0.43, -0.79, 0.78), (-0.50, -0.75, 0.46), (-0.44, -0.69, 0.16)), 0.20),
            (((-0.01, -0.34, 1.04), (-0.25, -0.52, 1.09), (-0.58, -0.66, 0.82), (-0.70, -0.62, 0.45), (-0.64, -0.60, 0.09)), 0.20),
        ]
        dire = [
            (((0.00, -0.60, 0.88), (0.15, -0.75, 0.88), (0.31, -0.79, 0.68), (0.41, -0.75, 0.45), (0.47, -0.69, 0.24)), 0.16),
            (((0.01, -0.50, 1.00), (0.25, -0.69, 1.03), (0.50, -0.78, 0.78), (0.61, -0.71, 0.46), (0.64, -0.64, 0.14)), 0.20),
            (((0.01, -0.34, 1.04), (0.30, -0.52, 1.10), (0.66, -0.61, 0.82), (0.78, -0.55, 0.44), (0.77, -0.49, 0.06)), 0.20),
        ]
        for x, dx, z in ((-0.22, -0.05, 0.54), (-0.15, -0.04, 0.50), (-0.09, -0.04, 0.46), (-0.04, -0.01, 0.49), (0.01, 0.01, 0.44), (0.06, 0.02, 0.48), (0.12, 0.03, 0.47), (0.18, 0.04, 0.51), (0.25, 0.05, 0.55)):
            h.mecha(((x * 0.6, -0.48, 0.84), (x * 0.9, -0.66, 0.74), (x + dx, -0.625, z)), 0.085, ponta=1.2, inicio=0.45)      # fiapos no bico da testa
        for p, w in esq + dire:
            h.tufo(p, w, 3, 0.05, **k)
        for lado in (-1, 1):
            for k2 in range(7):
                u = k2 / 6
                th, yp = lado * (64 + 110 * u), -0.22 + 0.52 * u
                z1 = 0.07 - 0.17 * u + r.uniform(-0.03, 0.03)
                P = [np.array((0.035 + lado * 0.015, yp, 1.03)), 0.5 * np.array((0.035, yp, 0)) + 0.5 * polar(th, 0.76, 0) + np.array((0, 0, 1.09 - 0.04 * u)),
                     polar(th, 0.79, 0.80), polar(th, 0.87, 0.45), polar(th + lado * 2, 0.83, z1)]
                h.tufo(P, 0.20, 3, 0.05, **k)
            for k2 in range(10):                                         # camada de baixo, mais curta: recorta a barra
                th = lado * (58 + 120 * k2 / 9)
                h.mecha((polar(th, 0.60, 0.50), polar(th, 0.77, 0.36), polar(th, 0.77, 0.12), polar(th + r.uniform(-4, 4), 0.69, -0.02 - 0.02 * k2 + r.uniform(-0.03, 0.03))), 0.115, **k)
        nome = 'kromo_estilo_b'
        B._prende(J, [_base(J, cor, 56, 0, 14), *h.objetos(J, nome, material(nome + cor, cor, False))])
    return faz


ESTILOS = {f'ref-{e}-{c}': f(c) for e, f in (('a', _a), ('b', _b)) for c in CORES}
ESTILOS |= {f'ref-a2-{c}': _a(c, leve=True) for c in CORES}
# O CABELO OFICIAL do Kromo no 3D (usuário, 16/12/2026): metade verde-limão, metade branco.
# A primeira cor fica na direita do boneco (esquerda de quem olha de frente).
oficial = ESTILOS['oficial'] = _a(('limao', 'branco'), leve=True)
# O mesmo topete com o alto em mechas corridas para trás: é o que vale (usuário, 16/12/2026). O wolfcut foi testado e não ficou.
topete = ESTILOS['topete'] = _a(('limao', 'branco'), leve=True, fluido=True)
