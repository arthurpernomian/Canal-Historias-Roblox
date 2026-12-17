"""Os personagens do Short S10 (O Labirinto, ep. 1): os três homens de capuz (estilo máfia), Tanque, Lia, os colegas e a professora com o relógio rosa.
Kromo, Ana e Juca já existem. Regras: topete e camiseta verde só do Kromo; capuz cinza sem rosto à mostra e sem armas."""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', 's09-ilha'), os.path.join(AQUI, '..', 's04-armario')]
import gente as G  # noqa: E402
import motor as M  # noqa: E402
from motor import B, caixa, forma, mat, prende, rv, texturas  # noqa: E402

V, L, L2, E, menina, Lg, OBJ = Vector, G.L, G.L2, G.E, G.menina, G.Lg, G.OBJ
E.CORES.update({'negro': ('#040404', '#17130f', '#4a3c30'), 'noite': ('#05060e', '#191c33', '#5f6da6'), 'tanque': ('#1a0d06', '#4a2a17', '#9a6a44')})       # preto-azulado e castanho quente
rv.POSES.update({
    'parado_fala': rv._p(cima=62, baixo=50, iris=52, dx=-30, s_dentro=120, s_fora=110, s_curva=18, bw=70, btopo=-8, bbase=50, bred=0.6),
    'parado_riso': rv._p(cima=-30, baixo=-40, s_dentro=130, s_fora=120, s_curva=26, bw=150, btopo=-40, bbase=120, lingua=1),
    'parado_bocejo': rv._p(cima=24, baixo=-30, s_dentro=176, s_fora=104, s_curva=26, bw=112, btopo=96, bbase=200, bred=0.4, lingua=1, dentes=0.6),
    'parado_tedio': rv._p(cima=12, baixo=46, dy=10, s_dentro=112, s_fora=84, s_curva=12, bw=60, btopo=8, bbase=-4, bred=0.5, dentes=0)})
PARADAS = ('parado_fala', 'parado_riso', 'parado_bocejo', 'parado_tedio')
_num, _alvo = rv.numeros, M._alvo
rv.numeros = lambda t, falas, pis, *a, **k: _num(900.0, falas, [-99.0], *a, **k) if falas[0][1] in PARADAS else _num(t, falas, pis, *a, **k)   # estátua não pisca
M._alvo = lambda a, t, *r: _alvo(a, 0.0 if a.get('parado') else t, *r)                                                                    # nem respira


def estatua(em, cara, gesto, z=0.0):
    return {**M.ator(em, cara=[(0, cara)], gestos=[(0, gesto)], z=z), 'parado': True}


def curto(J, cor):
    """Curto e cheio, penteado para a frente e para o lado (o Tanque). A mesma técnica do topete do Kromo: camadas de mechas largas,
    cada uma com lascas, vizinhas no mesmo rumo, e a nuca em camadas do redemoinho para baixo."""
    h = E.Malha(5, 0.16, 0.62)

    def p(x, y, v):
        R, d = 0.655 + v, math.hypot(x, y)
        return np.array((x, y, max(0.0, R ** 2.7 - min(d, R * 0.97) ** 2.7) ** (1 / 2.7)))
    k = dict(N=30, inicio=0.38, raiz=0.65, ponta=1.45)
    for f, (y0, comp, v, w) in enumerate(((-0.28, 0.36, 0.075, 0.125), (-0.06, 0.42, 0.105, 0.135), (0.16, 0.42, 0.125, 0.14), (0.36, 0.40, 0.125, 0.14))):      # da testa para trás; a de trás cobre a raiz da da frente
        for n in range(9):
            x = -0.50 + 0.125 * n + 0.04 * (f % 2)
            o = math.sin(n * 1.3 + f * 1.1)
            baixa, c = 1 - 0.5 * (x / 0.56) ** 2, comp * (1 + 0.10 * o)
            h.tufo([p(x - 0.03, y0 + 0.05, 0.0), p(x + 0.02, y0 - c * 0.25, v * 0.9 * baixa), p(x + 0.08, y0 - c * 0.62, v * 1.05 * baixa), p(x + 0.15, y0 - c, (v * 0.75 + 0.02 * o) * baixa)], w, 3, 0.05, **k)
    for n in range(8):                                                   # a franja curta, varrida para a esquerda dele
        x = -0.46 + 0.125 * n
        o = math.sin(n * 1.7)
        y = -0.60 + 0.34 * x * x
        h.tufo([(x - 0.05, y + 0.16, 0.60 - 0.22 * x * x), (x, y - 0.06, 0.66 - 0.25 * x * x), (x + 0.07, y - 0.12, 0.56 - 0.25 * x * x), (x + 0.15, y - 0.075, 0.41 - 0.22 * x * x + 0.02 * o)], 0.105, 3, 0.045, ponta=1.4, inicio=0.32, raiz=0.7)
    for l in (-1, 1):                                                    # lados: correm para trás e para baixo, rentes
        for el, v, w, n in ((12, 0.030, 0.10, 7), (28, 0.055, 0.115, 7), (44, 0.085, 0.13, 7)):
            for q in range(n):
                th = 56 + 13 * q + 4 * (el == 28)
                o = math.sin(q * 1.3 + el)
                h.tufo([E.cranio(l * (th - 8), el + 18, v * 0.5), E.cranio(l * (th - 1), el + 8, v), E.cranio(l * (th + 7), el - 5, v + 0.01), E.cranio(l * (th + 15), el - 18 + 3 * o, v * 0.7)], w, 3, 0.04, **k)
        h.tufo([E.polar(l * 66, 0.655, 0.20), E.polar(l * 65, 0.690, 0.05), E.polar(l * 63, 0.675, -0.08), E.polar(l * 60, 0.648, -0.20)], 0.085, 2, 0.015, ponta=1.2, inicio=0.2)
    h.r = np.random.default_rng(3)
    E._costas(h)
    L._fecha(J, h, cor, '_cabelo', (46, 4, 18))


def liso_franja(J, cor, fim=-1.55):
    """Liso e comprido até o peito, com franja leve aberta no meio (a Lia e a colega): a mesma cortina da Ana, em camadas e com lascas, mais curta."""
    h = E.Malha(47, 0.12, 0.42)
    r = h.r
    k = dict(ponta=4.2, inicio=0.6, raiz=0.75, N=38)
    for c, (vol, z0, n) in enumerate(((0.04, fim, 13), (0.085, fim + 0.14, 12), (0.125, fim + 0.32, 11))):      # costas e lados
        for i in range(n):
            th = 74 + 212 * (i + 0.5 * (c % 2)) / (n - 0.5) + r.uniform(-2.5, 2.5)
            l = 1 if th < 180 else -1
            q = abs(th - 180)
            x, y = l * (0.02 + 0.98 * (q / 106) ** 0.9), 0.60 + vol + 0.05 * math.cos(math.radians(q))
            z = z0 + 0.20 * (q / 106) ** 2 + r.uniform(-0.08, 0.08)
            h.tufo([(0.01 * l, 0.02 + 0.10 * c, 0.64 + vol * 0.6), E.cranio(th, 50, vol + 0.02), E.polar(th, 0.67 + vol, 0.15), (x * 0.86, max(0.58, y - 0.04), -0.50), (x * 0.96, y + 0.03, -1.0), (x * 0.86, y - 0.03, z)], 0.165 * r.uniform(0.88, 1.1), 2, 0.04, **k)
    for l in (-1, 1):
        for q, (d, w, z, y) in enumerate(((0.00, 0.15, fim - 0.05, -0.64), (0.13, 0.145, fim + 0.02, -0.60), (0.23, 0.12, fim + 0.10, -0.54), (0.06, 0.12, fim - 0.12, -0.68))):      # a cortina da frente, com a ponta virada para dentro
            h.tufo([(l * 0.02, -0.18 + 0.06 * q, 0.72), (l * (0.42 + d * 0.5), -0.44 + d * 0.5, 0.60), (l * (0.70 + d * 0.35), -0.38 + d * 0.5, 0.15), (l * (0.73 + d * 0.5), -0.48 + d * 0.2, -0.42), (l * (0.71 + d * 0.8), y - 0.02, -0.98), (l * (0.54 + d * 0.8), y, z)], w, 2, 0.04, **k)
        for p, w, n in ((((l * 0.02, -0.30, 0.72), (l * 0.14, -0.64, 0.62), (l * 0.30, -0.73, 0.42), (l * 0.47, -0.66, 0.22), (l * 0.60, -0.56, 0.02)), 0.10, 3),      # a franja aberta no meio, em arco até a bochecha
                        (((l * 0.01, -0.36, 0.71), (l * 0.06, -0.67, 0.60), (l * 0.17, -0.735, 0.42), (l * 0.30, -0.70, 0.27)), 0.085, 3),
                        (((l * 0.01, -0.40, 0.70), (l * 0.02, -0.68, 0.57), (l * 0.07, -0.725, 0.42), (l * 0.15, -0.70, 0.30)), 0.055, 2),
                        (((l * 0.02, -0.26, 0.72), (l * 0.30, -0.60, 0.60), (l * 0.56, -0.58, 0.30), (l * 0.66, -0.50, -0.12), (l * 0.56, -0.57, -0.50)), 0.075, 2)):
            h.tufo(p, w, n, 0.035, ponta=1.6, inicio=0.35, raiz=0.7)
    L._fecha(J, h, cor, '_cabelo', (50, 0, 30))


def pele_de_pano(nome, aneis, m, J, pai, grossura=0.06, fecha=False):
    """Pano contínuo entre anéis de pontos (em volta do boneco, relativos ao chão dele)."""
    n = len(aneis[0])
    vs = [tuple(p) for a in aneis for p in a]
    fs = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(aneis) - 1) for i in range(n)]
    if fecha:
        fs.append(tuple(range((len(aneis) - 1) * n, len(aneis) * n)))
    me = bpy.data.meshes.new(nome)
    me.from_pydata(vs, [], fs)
    me.materials.append(m)
    me.polygons.foreach_set('use_smooth', [True] * len(fs))
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    o.location = J['raiz'].matrix_world.translation
    if grossura:
        o.modifiers.new('s', 'SOLIDIFY').thickness = grossura
    return prende(o, J[pai])


def _risca_de_giz(im, d, W, H):
    """Risca de giz: listras finas e claras, de cima a baixo."""
    passo = 26
    for x in range(passo // 2, int(W), passo):
        d.line((x, 0, x, H), fill=(122, 126, 140), width=2)


def capuz(nome, relogio_=False, porte=(1.12, 1.06, 1.15)):
    """Sequestrador de estilo máfia [usuário, 17/12/2026]: terno preto risca de giz, gravata vermelha, sobretudo, luvas de couro e chapéu de
    feltro por cima do capuz cinza (a narração diz "capuz cinza"). O rosto é só sombra, com óculos escuros de lentes vermelhas acesas."""
    F, pt, pt2, br, cz, lv = 0.32, '#1b1c24', '#0e0f14', '#f4f2ee', '#4d515b', '#101014'
    ve = '#b3152a'
    J = G._tronco(nome, br, F, lv, B._membro([(0.82, pt), (1, lv)], pt, lv, F), B._membro([(0.9, pt), (1, lv)], pt, lv, F))
    for l, x in (('d', -1), ('e', 1)):
        curta = relogio_ and l == 'e'                                    # no último, a manga esquerda é mais curta e deixa ver o pulso
        a = 1.30 if curta else 1.55
        L.peca(J, 'manga_' + l, (1.06, 1.10, a), (x * 1.53, 0, 4.03 - a / 2), pt, 'ombro_' + l, _risca_de_giz, 0.08)
        L.peca(J, 'punho_' + l, (1.04, 1.08, 0.12), (x * 1.53, 0, 4.03 - a - 0.05), br, 'ombro_' + l, redondo=0.04)
        L.peca(J, 'luva_' + l, (1.03, 1.06, 0.10), (x * 1.515, 0, 2.28), '#26262e', 'ombro_' + l, redondo=0.04)
        L.peca(J, 'calca_' + l, (1.02, 1.12, 1.72), (x * 0.512, 0, 1.22), pt, 'quadril_' + l, _risca_de_giz, 0.06)
        L.peca(J, 'polaina_' + l, (1.03, 1.15, 0.20), (x * 0.512, -0.01, 0.44), br, 'quadril_' + l, redondo=0.05)
        L.botao(J, (x * 0.80, -0.60, 0.44), 0.035, '#1b1c24', 'quadril_' + l)
        L.peca(J, f'paleto{x}', (0.78, 0.13, 1.98), (x * 0.62, -0.535, 3.00), pt, desenho=_risca_de_giz, redondo=0.05)
        L.peca(J, f'lapela{x}', (0.36, 0.12, 1.00), (x * 0.36, -0.60, 3.48), pt2, redondo=0.05, giro=(0, x * 0.24, 0))
        L.peca(J, f'lapela_b{x}', (0.46, 0.12, 0.24), (x * 0.52, -0.60, 3.80), pt2, redondo=0.05, giro=(0, -x * 0.30, 0))
        for z in (2.86, 2.50):
            L.botao(J, (x * 0.40, -0.625, z), 0.065, '#d9b04a')
        # o sobretudo aberto, por cima do terno
        L.peca(J, f'casacao{x}', (0.42, 1.30, 2.95), (x * 0.92, 0.02, 2.58), '#2b2d36', redondo=0.09)
        L.peca(J, f'casacao_g{x}', (0.50, 0.30, 0.95), (x * 0.80, -0.62, 3.58), '#3a3d48', redondo=0.10, giro=(0, x * 0.16, 0))
        L.peca(J, f'ombro_c_{l}', (1.14, 1.20, 0.34), (x * 1.50, 0, 3.92), '#2b2d36', 'ombro_' + l, redondo=0.13)
    L.peca(J, 'paleto_c', (2.04, 0.12, 1.98), (0, 0.53, 3.00), pt, desenho=_risca_de_giz, redondo=0.05)
    L.peca(J, 'casacao_t', (2.26, 0.18, 2.95), (0, 0.62, 2.58), '#2b2d36', redondo=0.08)
    L.peca(J, 'casacao_gt', (2.10, 0.30, 0.42), (0, 0.50, 4.04), '#3a3d48', redondo=0.12)
    L.peca(J, 'grav_no', (0.25, 0.14, 0.20), (0, -0.60, 3.80), ve, redondo=0.05)
    L.peca(J, 'grav', (0.27, 0.09, 0.95), (0, -0.59, 3.26), ve, redondo=0.03)
    L.peca(J, 'lenco', (0.26, 0.06, 0.15), (0.78, -0.625, 3.36), ve, redondo=0.03, giro=(0, 0.12, 0))
    L.calcado(J, lv, '#000000', 0.34)

    def cabeca(p):
        esc, pano, feltro = mat('liso_sombra', '#020203', 1.0), mat('lona_capuz', cz, 0.95), mat('lona_feltro', '#17181e', 0.9)
        for m in (esc, pano, feltro):
            b = m.node_tree.nodes['Principled BSDF']
            b.inputs['Coat Weight'].default_value, b.inputs['Specular IOR Level'].default_value = 0.0, 0.0 if m is esc else 0.15
        forma(nome + '_sombra', 'cilindro', p, esc, vertices=48, radius=0.66, depth=1.26)
        d, n = p - J['raiz'].matrix_world.translation, 72

        def em(anel):
            return [(x + d.x, y + d.y, z + d.z) for x, y, z in anel]

        def oval(k, y, topo=0.60, base=-0.72, larg=0.79):
            """Contorno do capuz, justo na cabeça."""
            out = []
            for i in range(n):
                a = 2 * math.pi * i / n
                c, t = math.cos(a), math.sin(a)
                q = (abs(c) ** 2.6 + abs(t) ** 2.6) ** (-1 / 2.6) * (1 + 0.012 * math.sin(a * 8))
                out.append((larg * k * q * c, y, (topo if t > 0 else -base) * k * q * t))
            return out
        pele_de_pano(nome + '_capuz', [em(oval(k, y)) for k, y in ((0.86, -0.62), (0.97, -0.74), (1.02, -0.60), (1.05, -0.20), (1.04, 0.25), (0.94, 0.58), (0.62, 0.80), (0.08, 0.86))], pano, J, 'pescoco', 0.06, True)
        pele_de_pano(nome + '_fundo', [em(oval(0.95, -0.625)), em(oval(0.5, -0.668)), em(oval(0.02, -0.67))], esc, J, 'pescoco', 0, True)

        def roda(r, z, frente=0.0, lados=0.0, quad=2.2, vinco=0.0):
            """Anel do chapéu: a aba desce na frente e sobe dos lados; vinco = a copa afundada no meio."""
            out = []
            for i in range(n):
                a = 2 * math.pi * i / n
                c, t = math.cos(a), math.sin(a)
                q = (abs(c) ** quad + abs(t) ** quad) ** (-1 / quad)
                out.append((r * q * c, r * 1.06 * q * t + 0.03, z - frente * max(0, -t) ** 2 - 0.5 * frente * max(0, t) ** 2 + lados * c * c - vinco * (1 - abs(c)) ** 2))
            return out
        z = 0.42
        pele_de_pano(nome + '_aba', [em(roda(0.80, z)), em(roda(0.98, z - 0.01, 0.05, 0.02)), em(roda(1.16, z - 0.01, 0.13, 0.07)), em(roda(1.30, z, 0.22, 0.14))], feltro, J, 'pescoco', 0.06)
        pele_de_pano(nome + '_copa', [em(roda(0.86, z - 0.02)), em(roda(0.85, z + 0.28)), em(roda(0.79, z + 0.58)), em(roda(0.68, z + 0.72, vinco=0.05)), em(roda(0.44, z + 0.74, vinco=0.12)), em(roda(0.16, z + 0.64)), em(roda(0.02, z + 0.62))], feltro, J, 'pescoco', 0.04, True)
        pele_de_pano(nome + '_fita', [em(roda(0.885, z + 0.02)), em(roda(0.90, z + 0.10)), em(roda(0.89, z + 0.22))], mat('lona_fita_ch', '#8e1022', 0.95), J, 'pescoco', 0.03)
        vidro, aro = mat('oculos_luz', '#ff2414', 0.2, emissao=9.0, relevo=False), mat('plast_aro', '#050506', 0.25)
        for k in (-1, 1):                                                # óculos escuros de lente reta, um pouco inclinados
            gi = (0, -k * 0.14, 0)
            caixa(nome + '_aro', (0.46, 0.07, 0.27), p + V((k * 0.265, -0.71, 0.06)), aro, gi, chanfro=0.06)
            caixa(nome + '_oculos', (0.36, 0.05, 0.10), p + V((k * 0.265, -0.745, 0.06)), vidro, gi, chanfro=0.04)
        caixa(nome + '_ponte', (0.14, 0.06, 0.06), p + V((0, -0.71, 0.09)), aro, chanfro=0.02)
    G.na_cabeca(J, cabeca)
    if relogio_:
        relogio(J)
    return G.escala(J, *porte)


def relogio(J):
    """O relógio rosa de florzinha, no pulso esquerdo (igual na professora e no último homem de capuz)."""
    L.peca(J, 'rel', (1.12, 1.16, 0.20), (1.52, 0, 2.34), '#ff6fae', 'ombro_e', redondo=0.07)
    base = J['raiz'].matrix_world.translation
    ros, am, br = mat('plast_rel_p', '#ff9cc8', 0.35), mat('plast_rel_m', '#ffd23a', 0.3), mat('plast_rel_b', '#fff7fb', 0.3)
    for lado in (0, 1):                                                 # a florzinha na parte de fora e na de cima do pulso
        d, q, n = (V((1, 0, 0)), V((0, 1, 0)), 0.60) if not lado else (V((0, -1, 0)), V((1, 0, 0)), 0.62)
        c = base + V((1.52, 0, 2.34)) + d * n
        gi = (0, math.pi / 2, 0) if not lado else (math.pi / 2, 0, 0)
        for k in range(6):
            a = 2 * math.pi * k / 6
            prende(forma(J['nome'] + '_petala', 'esfera', c + q * 0.20 * math.cos(a) + V((0, 0, 0.20 * math.sin(a))), ros, (0.35, 1, 1) if not lado else (1, 0.35, 1), radius=0.135, segments=18, ring_count=10), J['ombro_e'])
        prende(forma(J['nome'] + '_mostra', 'cilindro', c + d * 0.04, br, giro=gi, vertices=32, radius=0.165, depth=0.07), J['ombro_e'])
        prende(forma(J['nome'] + '_meio', 'cilindro', c + d * 0.075, am, giro=gi, vertices=20, radius=0.035, depth=0.03), J['ombro_e'])
        for a, t in ((0.5, 0.11), (2.4, 0.08)):
            o = caixa(J['nome'] + '_pont', (0.03, 0.03, t), c + d * 0.08 + (q * math.cos(a) + V((0, 0, math.sin(a)))) * t / 2, mat('plast_preto', '#17181c', 0.5), chanfro=0)
            o.rotation_euler = (math.pi / 2 - a, 0, 0) if not lado else (0, math.pi / 2 - a, 0)
            prende(o, J['ombro_e'])


def professora(nome):
    J = B.professora(nome=nome)
    relogio(J)
    return J


def tanque(nome, pele='#d99a6c'):
    """Enorme, cabelo curto castanho, jaqueta de time vermelha e creme, camiseta branca, bermuda e meias."""
    F, v, v2, b = 0.32, '#c8342c', '#f1ead9', '#34405c'
    J = G._tronco(nome, '#f7f5f3', F, pele, B._membro([(0.82, v), (1, pele)], v, pele, F), B._membro([(0.5, b), (0.72, pele), (0.90, '#f7f5f3'), (1, '#e8b23a')], b, '#e8b23a', F))
    curto(J, 'tanque')
    jaqueta(J, v, '#f3ead8', '#f0b93a')
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'berm_' + l, (1.02, 1.14, 1.10), (s * 0.515, 0, 1.48), b, 'quadril_' + l, redondo=0.06)
    L.calcado(J, '#e8b23a', '#f7f5f3', 0.42, (250, 250, 250))
    return G.escala(J, 1.42, 1.34, 1.24)


def _losangos(im, d, W, H):
    """Tricô de losangos na frente do colete: claros por cima da cor dele."""
    q = W / 3
    for i in range(-1, 4):
        for k in range(-1, int(H / q) + 2):
            cx, cy = (i + 0.5) * q, (k + 0.5) * q
            if (i + k) % 2 == 0:
                d.polygon([(cx, cy - q * 0.46), (cx + q * 0.40, cy), (cx, cy + q * 0.46), (cx - q * 0.40, cy)], fill=(252, 240, 244))
            d.line((cx - q, cy - q, cx + q, cy + q), fill=(255, 236, 226), width=2)
            d.line((cx + q, cy - q, cx - q, cy + q), fill=(255, 236, 226), width=2)


def _laco(J, nome, centro, pai, cor, esc=1.0, giro=(0, 0, 0), fitas=True):
    """Laço de fita gordinho: duas alças, o nó e as pontas caindo. centro = posição no mundo."""
    e = M.r6.vazio(J['nome'] + nome, (0, 0, 0))
    m, m2 = mat('lona_laco' + cor, cor, 0.6), mat('lona_laco2' + cor, cor, 0.7)
    for l in (-1, 1):
        n, vs = 28, []                                                   # a alça: fita que sai do nó, abre e volta, com a ponta larga
        for q in range(n):
            a = 2 * math.pi * q / n
            x = 0.185 * (1 - math.cos(a))
            z = 0.145 * math.sin(a) * (0.25 + 0.75 * (x / 0.37) ** 0.8)
            for y in (-0.075, 0.075):
                vs.append((l * x, y * (0.45 + 0.55 * x / 0.37), z + 0.14 * x))
        me = bpy.data.meshes.new('alca')
        me.from_pydata(vs, [], [(2 * q, 2 * q + 1, 2 * ((q + 1) % n) + 1, 2 * ((q + 1) % n)) for q in range(n)])
        me.materials.append(m)
        me.polygons.foreach_set('use_smooth', [True] * n)
        o = bpy.data.objects.new(J['nome'] + nome + '_a', me)
        bpy.context.scene.collection.objects.link(o)
        o.modifiers.new('s', 'SOLIDIFY').thickness = 0.035
        o.parent = e
        forma(J['nome'] + nome + '_f', 'esfera', (l * 0.20, 0.01, 0.028), m2, (1.0, 0.30, 0.62), giro=(0, -l * 0.14, 0), pai=e, radius=0.155, segments=24, ring_count=12)
        if fitas:
            caixa(J['nome'] + nome + '_p', (0.11, 0.05, 0.34), (l * 0.09, 0, -0.20), m, (0, -l * 0.30, 0), pai=e, chanfro=0.03)
    forma(J['nome'] + nome + '_n', 'esfera', (0, -0.04, 0.01), m2, (0.8, 0.8, 1.0), pai=e, radius=0.075)
    e.location, e.rotation_euler, e.scale = centro, giro, (esc,) * 3
    return prende(e, J[pai])


def aluna(nome, cabelo, cor_cabelo, ro, ro2, saia, laco, oculos_=False, iris='castanho'):
    """Blusa branca de manga fofa, colete de tricô de losangos, laço no pescoço, saia de pregas, meia-calça e sapato boneca. Barriga e pernas cobertas.
    "Quero sempre personagens bonitos e com roupas bonitas" [usuário, 17/12/2026]."""
    F, P, br, meia = 0.32, menina.PELE, '#fbf9f7', '#f6eef0'
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, br)], F), f(2, 2, [(1, br)], F), f(1, 2, [(1, br)], F), f(2, 1, [(1, br)], F), B._membro([(0.86, br), (1, P)], br, P, F), B._membro([(0.84, meia), (1, '#2a2433')], meia, '#2a2433', F), P, F)
    cabelo(J, cor_cabelo)
    menina._segue_corpo(J, -0.30, -1.05)
    for l, s in (('d', -1), ('e', 1)):
        menina._afunila(L.peca(J, 'fofa_' + l, (1.06, 1.12, 0.86), (s * 1.531, 0, 3.60), br, 'ombro_' + l, redondo=0.20), (0.02, 0.02, 0.02, 0.02), (0.12, 0.12, 0.14, 0.14))      # manga fofa em cima, justa embaixo
        L.peca(J, 'manga_' + l, (1.04, 1.06, 0.95), (s * 1.516, 0, 2.80), br, 'ombro_' + l, redondo=0.07)
        menina._afunila(L.peca(J, 'punho_' + l, (1.10, 1.14, 0.22), (s * 1.516, 0, 2.33), br, 'ombro_' + l, redondo=0.07), (0, 0, 0, 0), (0.07, 0.07, 0.07, 0.07))
        L.peca(J, 'fita_' + l, (1.10, 1.13, 0.07), (s * 1.516, 0, 2.45), ro, 'ombro_' + l, redondo=0.03)
        L.botao(J, (s * 1.52, -0.60, 2.34), 0.045, '#f0c846', 'ombro_' + l)
        for k in range(5):                                              # a saia de pregas: cada prega é uma peça, abrindo para baixo
            x = s * (0.10 + 0.205 * k)
            menina._afunila(L.peca(J, f'prega{k}_{l}', (0.235, 1.16 + 0.07 * (k % 2), 1.06), (x, 0, 1.62), saia, 'quadril_' + l, redondo=0.03), (0, 0, 0, 0), (0.035, 0.035, 0.20, 0.20))
        L.peca(J, 'saia_b_' + l, (1.12, 1.62, 0.07), (s * 0.53, 0, 1.11), ro, 'quadril_' + l, redondo=0.03)
        L.peca(J, 'meia_' + l, (1.0, 1.06, 0.80), (s * 0.505, 0, 0.72), meia, 'quadril_' + l, redondo=0.06)
        L.peca(J, 'tira_' + l, (1.03, 0.30, 0.12), (s * 0.508, -0.40, 0.42), '#2a2433', 'quadril_' + l, redondo=0.04)
        L.botao(J, (s * 0.80, -0.575, 0.42), 0.06, '#f0c846', 'quadril_' + l)
    L.peca(J, 'colete', (2.06, 1.14, 1.52), (0, 0, 2.94), ro, desenho=_losangos, redondo=0.07)
    L.peca(J, 'colete_b', (2.10, 1.20, 0.26), (0, 0, 2.20), ro2, redondo=0.08)
    for s in (-1, 1):                                                    # o decote em V do colete e a gola da blusa
        L.peca(J, f'decote_v{s}', (0.16, 0.12, 0.98), (s * 0.30, -0.575, 3.52), ro2, redondo=0.05, giro=(0, s * 0.60, 0))
        L.peca(J, f'cava{s}', (0.12, 1.20, 1.30), (s * 1.00, 0, 3.20), ro2, redondo=0.05)
        L.peca(J, f'gola{s}', (0.62, 0.14, 0.30), (s * 0.34, -0.56, 3.93), '#ffffff', redondo=0.08, giro=(0, s * 0.30, 0))
    L.peca(J, 'peito', (0.62, 0.07, 0.42), (0, -0.55, 3.76), br, redondo=0.03)
    L.calcado(J, '#2a2433', '#15121c', 0.32)
    J = menina.afina(J)
    b, c = J['raiz'].matrix_world.translation, J['cabeca'].matrix_world.translation
    _laco(J, '_gravata', b + V((0, -0.50, 3.66)), 'tronco', laco, 0.95)
    _laco(J, '_laco', c + V((-0.46, -0.30, 0.50)), 'cabeca', laco, 1.25, (0.15, -0.60, -0.45))

    def oculos(c):
        m = mat('metal_oculos_l', '#e8b84a', 0.18, metal=1.0)
        for s in (-1, 1):
            forma(nome + '_lente', 'anel', c + V((s * 0.185, -0.52, 0.04)), m, giro=(math.pi / 2, 0, s * 0.30), major_radius=0.165, minor_radius=0.015, major_segments=40, minor_segments=8)
        forma(nome + '_ponte', 'cilindro', c + V((0, -0.555, 0.06)), m, giro=(0, math.pi / 2, 0), vertices=10, radius=0.014, depth=0.07)
    if oculos_:
        G.na_cabeca(J, oculos)
    return J


def lia(nome):
    """Cabelo preto-azulado liso com franja aberta, óculos finos dourados, uniforme rosa com azul-marinho e laço vermelho."""
    return aluna(nome, liso_franja, 'noite', '#ee7f9f', '#d65c7e', '#3f4278', '#d8283e', True)


def jaqueta(J, cor, manga, detalhe, camiseta='#f7f5f3'):
    """Jaqueta de time, aberta: mangas de outra cor, punho e barra listrados, botões e o emblema no peito."""
    L.mangas(J, manga, 2.42, cor)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'punho2_' + l, (1.13, 1.16, 0.07), (s * 1.51, 0, 2.48), detalhe, 'ombro_' + l, redondo=0.03)
        L.peca(J, f'frente{s}', (0.66, 0.15, 1.86), (s * 0.69, -0.55, 3.06), cor, redondo=0.07)
        L.peca(J, f'barra_j{s}', (0.70, 0.19, 0.26), (s * 0.69, -0.55, 2.18), detalhe, redondo=0.07)
        L.peca(J, f'debrum_j{s}', (0.09, 0.19, 1.86), (s * 0.39, -0.56, 3.06), detalhe, redondo=0.04)
        L.peca(J, f'gola_j{s}', (0.52, 0.22, 0.30), (s * 0.40, -0.52, 3.96), cor, redondo=0.09, giro=(0, s * 0.42, 0))
        L.peca(J, f'bolso_j{s}', (0.34, 0.06, 0.10), (s * 0.72, -0.64, 2.72), detalhe, redondo=0.03, giro=(0, s * 0.5, 0))
    L.peca(J, 'costas_j', (2.06, 0.15, 1.86), (0, 0.53, 3.06), cor, redondo=0.07)
    L.peca(J, 'barra_jc', (2.08, 0.19, 0.26), (0, 0.53, 2.18), detalhe, redondo=0.07)
    for z in (3.55, 3.15, 2.75, 2.35):
        L.botao(J, (0.50, -0.64, z), 0.055)
    b = J['raiz'].matrix_world.translation
    prende(forma(J['nome'] + '_emblema', 'cilindro', b + V((0.80, -0.645, 3.42)), mat('lona_emb' + detalhe, detalhe, 0.8), giro=(math.pi / 2, 0, 0), vertices=5, radius=0.17, depth=0.05), J['tronco'])


def colega(nome, blusa, calca, cabelo, cor, pele):
    F, b = 0.32, B.face
    J = G._tronco(nome, '#f7f5f3', F, pele, B._membro([(0.82, blusa), (1, pele)], blusa, pele, F), B._membro([(0.85, calca), (1, '#f2f2f2')], calca, '#e8e8e8', F))
    cabelo(J, cor)
    jaqueta(J, blusa, '#f7f5f3', '#f0c030')
    L.calcado(J, '#f2f2f2', '#c7c8d1', 0.4, (90, 96, 120))
    return J


for _n in ('capuz1', 'capuz2', 'capuz3', 'tanque', 'tanque_b', 'colega1', 'colega2', 'colega3', 'colega4', 'juca'):
    M.MODELO[_n] = ('castanho', ('classico', 'classica'))
for _n in ('lia', 'professora', 'colega2', 'colega4'):
    M.MODELO[_n] = ('castanho', ('suave', 'suave'))
Lg.QUEM.update({
    'capuz1': capuz, 'capuz2': lambda nome: capuz(nome, porte=(1.26, 1.14, 1.10)), 'capuz3': lambda nome: capuz(nome, True, (1.0, 0.98, 1.10)), 'professora': professora, 'lia': lia,
    'tanque': tanque, 'tanque_b': lambda nome: tanque(nome, '#f4f1ee'),
    'colega1': lambda nome: colega(nome, '#2f7de1', '#34405c', curto, 'negro', '#c98a5a'),
    'colega2': lambda nome: aluna(nome, liso_franja, 'chocolate', '#6fa8ea', '#3f78c8', '#3a3d5c', '#ffc93a'),
    'colega3': lambda nome: colega(nome, '#f7c62f', '#8a5a34', G.tigela, 'castanho', '#e8a878'),
    'colega4': lambda nome: aluna(nome, liso_franja, 'loiro', '#a884e4', '#7a55c0', '#3a3560', '#ff7aa8')})
