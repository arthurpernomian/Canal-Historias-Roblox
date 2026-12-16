"""Cabelo mecha por mecha e roupa com volume para o elenco (16/12/2026).

Pedidos: "A roupa que fica por cima de outra roupa precisar ter uma profundidade e volume", "Tire esse chapéu dela", "O cabelo
deles também não está natural", "Todas as aplicações que fizemos com o kromo coloque neles também. Exceto o contorno".
O cabelo usa a mesma mecha do Kromo (`estilos.Malha`); cada peça de roupa por cima é um bloco de verdade, com borda e sombra.
"""
import math

import bpy
import numpy as np
from mathutils import Vector

import blocos as B
import estilos as E

polar, cranio = E.polar, E.cranio
E.CORES.update({
    'preto': ('#07070b', '#211d29', '#6a6080'),
    'chocolate': ('#160903', '#4a2812', '#9a6233'),
    'grisalho': ('#6a6d78', '#b4b6c0', '#f2f3f6'),
})


def _fecha(J, h, cor, nome, base=None):
    pecas = h.objetos(J, J['nome'] + nome, E.material(J['nome'] + nome, cor, True))
    bpy.data.objects.remove(pecas.pop(), do_unlink=True)               # a casca é só do contorno do Kromo
    B._prende(J, pecas + ([E._base(J, cor, *base)] if base else []))


# ---------------------------------------------------------------- cabelos

def cabelo_longo(J, cor='preto'):
    """Liso e comprido, risca de lado, franja jogada, mechas caindo na frente dos ombros e nas costas."""
    h = E.Malha(21, 0.10, 0.50)
    r = h.r
    k = dict(ponta=2.6, inicio=0.55, raiz=0.75)
    rx = 0.14                                                          # onde fica a risca
    for c, (vol, alt, n) in enumerate(((0.05, -0.95, 13), (0.09, -0.80, 12), (0.125, -0.62, 11))):      # costas e lados, 3 camadas
        for i in range(n):
            th = 78 + 204 * (i + 0.5 * (c % 2)) / (n - 0.5) + r.uniform(-3, 3)
            q = abs(th - 180)
            fim = alt - (0.55 - 0.0045 * q if q < 62 else 0) + r.uniform(-0.07, 0.07)
            if q >= 62:
                fim = max(fim, -0.60)                                  # nos lados para em cima do ombro
            a, b = polar(th, 0.66 + vol, 0.25), polar(th, 0.65 + vol, -0.30)
            p = polar(th + r.uniform(-3, 3), 0.66 + vol, fim)
            if q < 62:
                b[1], p[1] = max(b[1], 0.56 + vol), 0.60 + vol + r.uniform(0, 0.03)                # por fora das costas
            h.tufo([(rx * 0.6, 0.02 + 0.1 * c, 0.64 + vol * 0.6), cranio(th, 52, vol + 0.02), a, b, p], 0.165 * r.uniform(0.85, 1.1), 2, 0.025, **k)
    for s in (-1, 1):                                                  # as duas mechas da frente, por cima do ombro
        for d, w, z in ((0.0, 0.12, -1.18), (0.10, 0.11, -1.02), (-0.06, 0.07, -0.92)):
            h.tufo([(rx, -0.20, 0.70), (s * (0.44 + d * 0.5) + rx * 0.3, -0.50, 0.60), (s * (0.69 + d * 0.5), -0.42 + d, 0.20), (s * (0.70 + d * 0.5), -0.46 + d, -0.35),
                    (s * (0.62 + d), -0.62 + d * 0.2, z + r.uniform(-0.05, 0.05))], w, 2, 0.02, **k)
    franja = [                                                         # a franja: do alto da risca para os lados
        (((rx, -0.30, 0.70), (-0.06, -0.62, 0.64), (-0.34, -0.72, 0.42), (-0.58, -0.58, 0.14)), 0.13),
        (((rx, -0.38, 0.68), (-0.02, -0.66, 0.58), (-0.24, -0.73, 0.40), (-0.46, -0.65, 0.18)), 0.10),
        (((rx, -0.16, 0.73), (-0.16, -0.54, 0.70), (-0.48, -0.60, 0.46), (-0.68, -0.44, 0.08)), 0.14),
        (((rx, -0.30, 0.70), (0.32, -0.62, 0.62), (0.52, -0.62, 0.40), (0.65, -0.50, 0.10)), 0.12),
        (((rx, -0.16, 0.73), (0.36, -0.52, 0.68), (0.62, -0.50, 0.44), (0.72, -0.36, 0.05)), 0.13),
        (((rx + 0.02, -0.40, 0.67), (0.26, -0.66, 0.56), (0.40, -0.69, 0.40), (0.48, -0.64, 0.24)), 0.07),
    ]
    for p, w in franja:
        h.tufo(p, w, 3, 0.03, ponta=1.7, inicio=0.35, raiz=0.7)
    _fecha(J, h, cor, '_cabelo', (46, 0, 30))


def coque(J, cor='chocolate'):
    """Cabelo puxado para trás, fio por fio, até um coque enrolado; duas mechinhas soltas no rosto."""
    h = E.Malha(33, 0.14, 0.42)
    r = h.r
    alvo = np.array((0.0, 0.40, 0.66))
    for i in range(30):
        th = -180 + 360 * i / 30 + r.uniform(-2, 2)
        q = abs(th)
        t = min(1, max(0, (q - 46) / 34))
        el = 40 * (1 - t) + 4 * t if q < 100 else 4 - 30 * min(1, (q - 100) / 35)
        topo = 78 if q < 100 else 45
        vol = 0.085 if q < 60 else 0.06
        h.tufo([cranio(th, el, 0.012), cranio(th * 0.99, el + (topo - el) * 0.35, vol), cranio(th * 0.97 if q < 100 else th, el + (topo - el) * 0.8, vol + 0.01),
                alvo + 0.12 * polar(th, 1, 0)], 0.135 * r.uniform(0.9, 1.1), 2, 0.0, ponta=6.0, inicio=0.6, raiz=0.75)
    c = np.array((0.0, 0.44, 0.90))                                    # o coque: mechas torcidas em volta de uma bola
    for i in range(11):
        a0 = 360 * i / 11
        P = []
        for j in range(6):
            el, az = -62 + 135 * j / 5, a0 + 150 * j / 5
            e = math.radians(el)
            P.append(c + polar(az, 0.29 * math.cos(e), 0.25 * math.sin(e)))
        h.mecha(P, 0.125 * r.uniform(0.9, 1.1), ponta=4.0, inicio=0.6, raiz=0.8, centro=tuple(c))
    for s in (-1, 1):
        h.tufo([(s * 0.40, -0.42, 0.56), (s * 0.60, -0.50, 0.40), (s * 0.67, -0.44, 0.08), (s * 0.62, -0.47, -0.20)], 0.06, 2, 0.02, ponta=1.4, inicio=0.3)
    _fecha(J, h, cor, '_cabelo', (54, 8, 22))


def calvo_com_bigode(J, cor='grisalho'):
    """Só os lados e a nuca, bem curtos, e um bigodão penteado para os lados."""
    h = E.Malha(44, 0.15, 0.55)
    r = h.r
    for de, ate, n, vol in ((2, -30, 19, 0.03), (16, -14, 18, 0.06), (27, 3, 17, 0.065)):
        for i in range(n):
            th = 84 + 192 * i / (n - 1) + r.uniform(-3, 3)
            v = (th - 180) / 96 * 8 + r.uniform(-6, 6)
            h.tufo([cranio(th, de, 0.0), cranio(th + v * 0.4, de + (ate - de) * 0.4, vol), cranio(th + v, ate + r.uniform(-4, 4), vol + r.uniform(0, 0.035))], 0.095, 2, 0.03,
                   ponta=1.6, inicio=0.3, raiz=0.6)
    for s in (-1, 1):
        for i in range(7):
            u = i / 6
            h.tufo([(s * 0.015, -0.615, -0.055 - 0.05 * u), (s * (0.10 + 0.03 * u), -0.70, -0.075 - 0.09 * u), (s * (0.27 - 0.08 * u), -0.655, -0.115 - 0.11 * u),
                    (s * (0.40 - 0.16 * u), -0.565 - 0.05 * u, -0.085 - 0.13 * u)], 0.058, 2, 0.015, ponta=1.5, inicio=0.35, raiz=0.7, centro=(0, 0, -0.1))
    _fecha(J, h, cor, '_cabelo')


# ---------------------------------------------------------------- roupa por cima

def peca(J, nome, tam, centro, cor, pai='tronco', desenho=None, redondo=0.035, liso=None, giro=None):
    """Uma peça de roupa de verdade: bloco com tecido, quina macia e sombra. centro = relativo ao chão do boneco."""
    b = J['raiz'].matrix_world.translation
    w, d, hh = tam
    F = 1.0 if J['nome'] == 'kromo' else 0.32
    if liso:
        mats = {'frente': B.estilo.mat_cor(f"{J['nome']}_{nome}", cor, *liso)}
    else:
        def f(a, c, des=None):
            return B.face(max(a, 0.12), max(c, 0.12), [(1, cor)] if isinstance(cor, str) else cor, F, 0, len(nome), des)
        n = f"{J['nome']}_{nome}"
        mats = {'frente': B._mat(n + 'f', f(w, hh, desenho)), 'tras': B._mat(n + 't', f(w, hh)), 'lado': B._mat(n + 'l', f(d, hh)), 'cima': B._mat(n + 'c', f(w, d))}
        mats['baixo'] = mats['cima']
    bpy.context.view_layer.update()
    o = B._caixa(f"{J['nome']}_{nome}", tam, tuple(b + Vector(centro)), mats, J[pai])
    m = o.modifiers['chanfro']
    m.width, m.segments = min(redondo, min(tam) * 0.45), 4
    if giro:
        o.rotation_euler = giro
    return o


def mangas(J, cor, ate, punho=None):
    """A manga mais larga que o braço. ate = onde ela acaba (z); punho = cor da barra dobrada."""
    for l, s in (('d', -1), ('e', 1)):
        peca(J, 'manga_' + l, (1.035, 1.09, 4.025 - ate), (s * 1.531, 0, (4.025 + ate) / 2), cor, 'ombro_' + l, redondo=0.05)
        if punho:
            peca(J, 'punho_' + l, (1.055, 1.15, 0.13), (s * 1.541, 0, ate + 0.05), punho, 'ombro_' + l, redondo=0.045)


def calcado(J, cor, sola, alto=0.5, cadarco=None):
    def laco(im, d, W, H):
        for k in range(3):
            y = H * (0.28 + 0.2 * k)
            d.line((W * 0.3, y, W * 0.7, y), fill=cadarco, width=12)
    for l, s in (('d', -1), ('e', 1)):
        peca(J, 'tenis_' + l, (1.0, 1.12, alto), (s * 0.508, -0.035, alto / 2 + 0.05), cor, 'quadril_' + l, laco if cadarco else None, 0.06)
        peca(J, 'sola_' + l, (1.01, 1.19, 0.13), (s * 0.513, -0.045, 0.068), sola, 'quadril_' + l, None, 0.04)


def botao(J, pos, raio=0.07, cor='#f0c846', pai='tronco'):
    b = J['raiz'].matrix_world.translation
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=raio, depth=0.05, location=b + Vector(pos), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object
    m = o.modifiers.new('r', 'BEVEL')
    m.width, m.segments = 0.018, 3
    bpy.ops.object.shade_smooth()
    o.data.materials.append(B.estilo.mat_cor(f"{J['nome']}_botao", cor, 0.28, metal=0.85, relevo=False))
    o.parent = J[pai]
    o.matrix_parent_inverse = J[pai].matrix_world.inverted()
    return o


def _pesponto(cor, *margens):
    """Costura tracejada em volta da peça."""
    def f(im, d, W, H):
        for m in margens:
            for i in range(0, int(W - 2 * m), 22):
                for y in (m, H - m):
                    d.line((m + i, y, min(W - m, m + i + 13), y), fill=cor, width=4)
            for i in range(0, int(H - 2 * m), 22):
                for x in (m, W - m):
                    d.line((x, m + i, x, min(H - m, m + i + 13)), fill=cor, width=4)
    return f


def jardineira(J, cor='#3d6fb5'):
    linha = (232, 170, 70)
    peca(J, 'cos', (2.016, 1.15, 0.80), (0, 0, 2.39), cor, redondo=0.05)                                         # a parte da cintura
    peca(J, 'peitilho', (1.30, 0.10, 0.82), (0, -0.565, 3.12), cor, desenho=_pesponto(linha, 18), redondo=0.045)
    peca(J, 'bolso', (0.68, 0.06, 0.46), (0, -0.635, 3.08), cor, desenho=_pesponto(linha, 14), redondo=0.028)
    peca(J, 'costas', (1.10, 0.08, 0.55), (0, 0.555, 3.00), cor, redondo=0.035)
    for s in (-1, 1):
        x = s * 0.53
        peca(J, f'alca_f{s}', (0.24, 0.075, 0.66), (x, -0.545, 3.73), cor, redondo=0.03)
        peca(J, f'alca_c{s}', (0.24, 1.16, 0.075), (x, 0, 4.035), cor, redondo=0.03)
        peca(J, f'alca_t{s}', (0.24, 0.075, 0.85), (x, 0.545, 3.62), cor, redondo=0.03)
        botao(J, (x, -0.625, 3.44), 0.095)
    for l, s in (('d', -1), ('e', 1)):
        peca(J, 'short_' + l, (1.0, 1.11, 0.80), (s * 0.508, 0, 1.61), cor, 'quadril_' + l, redondo=0.05)
        peca(J, 'barra_' + l, (1.015, 1.17, 0.16), (s * 0.515, 0, 1.22), '#6f9bd6', 'quadril_' + l, redondo=0.05)


def macacao(J, az='#2f57b8', esc='#1c2f6e'):
    peca(J, 'cinto', (2.02, 1.10, 0.19), (0, 0, 2.32), esc, redondo=0.03)
    peca(J, 'fivela', (0.30, 0.07, 0.25), (0, -0.575, 2.32), '#deb646', liso=(0.25, 0.9), redondo=0.025)
    peca(J, 'ziper', (0.13, 0.05, 1.22), (0, -0.515, 3.03), esc, redondo=0.02)
    for s in (-1, 1):
        peca(J, f'bolso{s}', (0.54, 0.08, 0.46), (s * 0.5, -0.53, 3.18), az, desenho=_pesponto((150, 178, 236), 14), redondo=0.03)
        peca(J, f'aba{s}', (0.60, 0.10, 0.16), (s * 0.5, -0.545, 3.42), az, redondo=0.035)
        botao(J, (s * 0.5, -0.61, 3.41), 0.04)
        peca(J, f'gola{s}', (0.44, 0.10, 0.22), (s * 0.27, -0.54, 3.90), az, redondo=0.04, giro=(0, s * 0.62, 0))


def casaco(J, rx='#8a4fc8'):
    for s in (-1, 1):
        peca(J, f'frente{s}', (0.62, 0.11, 2.02), (s * 0.70, -0.535, 2.99), rx, redondo=0.05)
        peca(J, f'barra_frente{s}', (0.13, 0.15, 2.04), (s * 0.43, -0.545, 2.99), '#a56be0', redondo=0.05)   # a tira grossa da borda
    peca(J, 'casaco_costas', (2.02, 0.09, 2.02), (0, 0.53, 2.99), rx, redondo=0.04)
    peca(J, 'gola_blusa', (0.62, 0.09, 0.15), (0, -0.53, 3.93), '#ffffff', redondo=0.04)
    for z in (3.62, 3.22, 2.82, 2.42):
        botao(J, (0, -0.52, z), 0.045)
    for l, s in (('d', -1), ('e', 1)):
        peca(J, 'saia_' + l, (1.0, 1.12, 1.05), (s * 0.508, 0, 1.49), '#3a3550', 'quadril_' + l, redondo=0.045)
