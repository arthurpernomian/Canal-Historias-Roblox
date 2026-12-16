"""Wolfcut do Kromo (16/12/2026): "A parte de cima do cabelo do Kromo está estranha. Faça um corte de cabelo que seja fluido.
O estilo do cabelo é tipo um wolfcut".

O que faz o corte: camadas curtas e soltas no alto, franja cortina repicada, laterais que afinam junto do rosto e a nuca mais
comprida, com a ponta para fora. Para ficar fluido, nada é sorteado mecha a mecha: todas nascem na risca e seguem o mesmo rumo,
que muda aos poucos de uma para a vizinha. As cores continuam: direita do boneco verde-limão, esquerda branca.
"""
import math

import numpy as np

import blocos as B
import estilos as E

cranio, polar = E.cranio, E.polar
CORES = ('limao', 'branco')


def _risca(v, s, alto=0.0):
    """A risca: da testa (v = 0) ao redemoinho (v = 1), em cima da cabeça."""
    y = -0.40 + 0.74 * v
    return np.array((s * 0.02, y, 0.64 + 0.07 * math.sin(math.pi * min(1, 0.15 + v * 0.95)) + alto))


def _fios(h):
    k = dict(N=40, inicio=0.42, raiz=0.62)

    def onda(u, j):
        """Variação lenta: vizinhas quase iguais, sem sorteio."""
        return math.sin(u * 7.3 + j * 1.9) * 0.6 + math.sin(u * 12.1 + j * 0.7) * 0.4

    for s in (-1, 1):
        # ---- 1. nuca: a parte comprida, afinando para o centro, com a ponta para fora
        for j, (n, fim, vol, w) in enumerate(((6, -0.96, 0.03, 0.10), (6, -0.74, 0.075, 0.11))):
            for i in range(n):
                u = (i + 0.5 * j) / (n - 0.5)
                th = 178 - 56 * u
                z = fim + 0.50 * u ** 1.3 + 0.07 * (-1) ** i
                h.tufo([cranio(s * th, 30, vol), cranio(s * th, 2, vol + 0.03), polar(s * (th + 1), 0.645 + vol, -0.34), polar(s * (th + 1 - 3 * u), 0.68 + vol, -0.34 + (z + 0.34) * 0.6),
                        polar(s * (th - 4 - 7 * u), 0.76 + vol + 0.06 * onda(u, j), z)], w, 2, 0.05, ponta=1.35, **k)
        # ---- 2. laterais curtas: param na altura da orelha e viram para trás
        for i, (th, z, w) in enumerate(((112, -0.34, 0.12), (99, -0.22, 0.12), (86, -0.27, 0.11), (73, -0.16, 0.09), (66, -0.34, 0.055))):
            h.tufo([cranio(s * (th + 4), 55, 0.06), cranio(s * (th + 1), 24, 0.09), polar(s * (th - 1), 0.71, 0.0), polar(s * (th + 1), 0.715, (z + 0.02) * 0.6), polar(s * (th + 9), 0.79, z)], w, 2, 0.05, ponta=1.35, **k)
        # ---- 3. camadas: saem da risca, sobem um pouco e caem em volta. O comprimento alterna, para a barra não virar degrau
        for j, (n, de, ate, fim, vol, w, chute) in enumerate(((12, 62, 175, -20, 0.10, 0.14, 0.08), (12, 58, 174, 2, 0.15, 0.145, 0.10), (11, 56, 172, 20, 0.19, 0.145, 0.11), (8, 60, 170, 38, 0.225, 0.13, 0.10))):
            for i in range(n):
                u = (i + 0.5 * (j % 2)) / (n - 0.5)
                th = de + (ate - de) * u
                o = onda(u, j)
                f = fim + (9 if (i + j) % 2 else -9) + 7 * o
                giro = 13 * (1 - 0.75 * u)                                     # varrem para trás, cada vez menos perto da nuca
                h.tufo([_risca(min(1, 0.02 + 1.02 * u), s, 0.03 * j), cranio(s * (th - giro * 0.9), 70, vol), cranio(s * (th - giro * 0.4), 52, vol + 0.015), cranio(s * th, (52 + f) / 2, vol + 0.005),
                        cranio(s * (th + giro + 4 * o), f, vol + chute * (0.75 + 0.35 * o))], w * (1 + 0.1 * o), 3, 0.07, ponta=1.35, **k)
        # ---- 4. franja: sai do alto, dobra e cai para o lado em mechas separadas; as do meio são curtas
        for p, w in (
                (((0.02, -0.12, 0.80), (0.26, -0.42, 0.86), (0.60, -0.50, 0.66), (0.74, -0.38, 0.34), (0.80, -0.32, 0.10)), 0.14),
                (((0.02, -0.22, 0.79), (0.22, -0.54, 0.82), (0.50, -0.66, 0.60), (0.65, -0.55, 0.32), (0.74, -0.48, 0.08)), 0.135),
                (((0.02, -0.30, 0.77), (0.17, -0.62, 0.77), (0.40, -0.74, 0.57), (0.55, -0.66, 0.30), (0.60, -0.58, 0.02)), 0.11),
                (((0.01, -0.36, 0.75), (0.11, -0.68, 0.71), (0.27, -0.77, 0.53), (0.38, -0.73, 0.35), (0.50, -0.67, 0.22)), 0.09),
                (((0.01, -0.40, 0.73), (0.05, -0.69, 0.67), (0.13, -0.77, 0.50), (0.19, -0.735, 0.34), (0.16, -0.69, 0.23)), 0.07),
                (((0.00, -0.40, 0.73), (0.01, -0.68, 0.65), (0.03, -0.755, 0.52), (0.07, -0.73, 0.41)), 0.055)):
            h.tufo([(s * x * (1.0 if s < 0 else 1.06), y, z + (0.02 if s > 0 else 0)) for x, y, z in p], w, 3, 0.06, ponta=1.4, **k)
        # ---- 5. fios soltos no alto: finos, no mesmo rumo, para o contorno não ficar de capacete
        for th, el, vol in ((64, 44, 0.27), (88, 50, 0.29), (116, 46, 0.29), (146, 48, 0.28), (168, 34, 0.26)):
            h.tufo([_risca(th / 180, s, 0.07), cranio(s * (th - 12), 72, 0.235), cranio(s * (th - 2), 58, 0.265), cranio(s * (th + 13), el, vol + 0.06)], 0.065, 2, 0.05, ponta=1.2, N=30, inicio=0.3)
        # ---- 6. a risca: mechas deitadas ao longo dela, para o alto ficar redondo e sem vão
        for i in range(7):
            v = i / 6
            th = 34 + 135 * v
            h.tufo([_risca(v, s, 0.07), _risca(v, s, 0.12) + np.array((s * 0.12, 0, 0)), cranio(s * th, 66, 0.225), cranio(s * (th + 8), 52, 0.21)], 0.12, 2, 0.03, ponta=1.5, **k)


def _baixa(p):
    """"ficou muito volumoso, deixe menos volume" (usuário): aproxima da cabeça o que sobra, num contorno redondo, sem virar caixa."""
    x, y, z = p
    d = math.hypot(x, y)
    if z > 0:
        n = (d ** 2.7 + z ** 2.7) ** (1 / 2.7)
        if n > 0.70:
            k = (0.70 + (n - 0.70) * 0.42) / n
            x, y, z = x * k, y * k, z * k
    elif d > 0.70:
        k = (0.70 + (d - 0.70) * (0.42 + 0.35 * min(1, -z / 0.5))) / d      # na nuca a ponta continua para fora
        x, y = x * k, y * k
    return np.array((x, y, z))


def wolf(J, cores=CORES):
    h = E.Malha(91, 0.11, 0.40)
    solta = h.mecha
    h.mecha = lambda pts, w, **k: solta([_baixa(p) for p in pts], w * 0.92, **k)
    _fios(h)
    nome = 'kromo_wolf'
    mats = [E.material(nome + c, c, True) for c in cores]
    B._prende(J, [E._base(J, cores, 46, 2, 22), *h.objetos(J, nome, mats)])
