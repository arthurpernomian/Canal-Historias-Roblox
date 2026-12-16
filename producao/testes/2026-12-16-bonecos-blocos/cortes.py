"""Mais cortes para o Kromo (16/12/2026: "Mande mais testes com outros cabelos"), com a técnica do fios.py:
meio, lado, tigela, topete, moicano e chama."""
import math

import numpy as np

import blocos as B
import fios as F

uni, rumo, couro, CIMA, TRAS = F.uni, F.rumo, F.couro, F.CIMA, F.TRAS


def casca(d, vol):
    d = uni(np.array(d, float))
    return couro(math.degrees(math.atan2(d[0], -d[1])), math.degrees(math.asin(d[2])), vol)


def arco(c, d0, d1, v0, v1, larg, vira=0.3, gros=0.34, fios=280, raiz=0.45, solta=0.2):
    """Mecha que vai de d0 a d1 rente à cabeça, com o volume indo de v0 a v1, e solta a ponta."""
    d0, d1 = uni(np.array(d0, float)), uni(np.array(d1, float))
    om = math.acos(max(-1, min(1, d0.dot(d1))))
    pts = []
    for s in np.linspace(0, 1, 6):
        d = (math.sin((1 - s) * om) * d0 + math.sin(s * om) * d1) / math.sin(om)
        pts.append(casca(d, v0 + (v1 - v0) * math.sin(math.pi / 2 * min(1, s * 1.7))))
    fora = uni(pts[-1] * np.array((1, 1, 0)))
    seg = uni(pts[-1] - pts[-2])
    pts.append(pts[-1] + solta / 2 * uni(seg + fora * vira * 0.6))
    pts.append(pts[-1] + solta / 2 * uni(seg * 0.6 + fora * vira))
    c.mecha(pts, larg * c.rnd.uniform(0.85, 1.15), gros, fios, raiz=raiz)


def raspado(c, n, dentro, comp=0.05):
    """Cabelo bem curto: fiozinhos rentes, penteados para trás e para baixo."""
    rnd, feito = c.rnd, 0
    while feito < n:
        az, el = rnd.uniform(-180, 180), math.degrees(math.asin(rnd.uniform(-0.55, 1)))
        if not dentro(abs(az), el):
            continue
        d = rumo(az, el)
        p = couro(az, el) + d * 0.031
        alvo = TRAS * 0.8 - CIMA * 0.6 + rnd.normal(0, 0.12, 3)
        fl = uni(alvo - d * alvo.dot(d))
        L = comp * rnd.uniform(0.7, 1.3)
        c.fios.append(np.array([p + (fl * s + d * 0.36 * s * (1 - 0.5 * s)) * L for s in np.linspace(0, 1, 5)]))
        c.tons.append(rnd.normal(-3.2, 0.5))
        feito += 1


def _linha(q):
    """Altura da linha do cabelo: testa, costeleta, orelha, nuca."""
    return np.interp(q, (0, 48, 62, 78, 92, 125, 180), (47, 45, 18, 2, 6, -18, -22))


def _fim(J, c, nome, frente=46, lado=6, nuca=22):
    B._prende(J, [F._touca(J, frente, lado, nuca), *c.objetos(J, nome)])


def meio(J):
    """Repartido ao meio, liso, abrindo como cortina dos dois lados da testa."""
    c = F.Cabelo(21)
    r = c.rnd
    for vol, n, alto, larg in ((0.02, 12, 0, 0.14), (0.07, 11, 7, 0.14), (0.11, 10, 17, 0.135)):
        for lado in (-1, 1):
            for k in range(n):
                u = k / (n - 1)
                az = np.interp(u, (0, 0.25, 0.5, 1), (54, 76, 108, 176)) + r.uniform(-4, 4)
                el = np.interp(u, (0, 0.2, 0.5, 1), (-2, -10, -14, -26)) + alto + r.uniform(-5, 5)
                arco(c, (lado * (0.05 + r.uniform(0, 0.03)), -0.62 + 1.1 * u, 0.80), rumo(lado * az, el), vol, vol + 0.05, larg, 0.45)
    for lado in (-1, 1):                                                 # a cortina da frente
        for az, el, v in ((40, 22, 0.13), (48, 10, 0.14), (56, 0, 0.15)):
            arco(c, (lado * 0.04, -0.70, 0.74), rumo(lado * az, el + r.uniform(-3, 3)), 0.07, v, 0.10, 0.25, fios=300)
    _fim(J, c, 'kromo_cabelo_meio')


def lado(J):
    """Risca de um lado e tudo jogado para o outro, com a franja na diagonal."""
    c = F.Cabelo(22)
    r = c.rnd
    for vol, n, alto in ((0.02, 11, 0), (0.07, 10, 9), (0.11, 9, 20)):
        for k in range(n):                                               # lado comprido
            u = k / (n - 1)
            az = -np.interp(u, (0, 0.25, 0.5, 1), (66, 80, 110, 190)) + r.uniform(-4, 4)
            el = np.interp(u, (0, 0.3, 1), (-2, -8, -28)) + alto + r.uniform(-5, 5)
            arco(c, (0.40, -0.55 + 1.0 * u, 0.80), rumo(az, el), vol, vol + 0.06, 0.15, 0.6)
        for k in range(8):                                               # lado curto
            u = k / 7
            az = np.interp(u, (0, 0.3, 1), (64, 84, 172)) + r.uniform(-4, 4)
            arco(c, (0.46, -0.55 + 1.0 * u, 0.80), rumo(az, np.interp(u, (0, 0.3, 1), (6, -4, -26)) + alto + r.uniform(-5, 5)), vol, vol + 0.02, 0.125, 0.35)
    for az in (122, 131, 140, 149, 158, 168, 177, 187, 197, 207):                             # fecha a nuca, entre os dois lados
        for el, v in ((-28, 0.03), (-18, 0.07)):
            arco(c, (0.40, 0.42, 0.80), rumo(az + r.uniform(-3, 3), el + r.uniform(-4, 4)), v * 0.6, v, 0.14, 0.35)
    for az, el, v in ((2, 34, 0.10), (-10, 31, 0.12), (-22, 28, 0.12), (-33, 25, 0.14), (-43, 20, 0.14), (-52, 13, 0.16), (-61, 4, 0.16)):
        arco(c, (0.42, -0.62 + r.uniform(-0.04, 0.12), 0.78), rumo(az, el), 0.06, v, 0.125, 0.2, fios=320)
    _fim(J, c, 'kromo_cabelo_lado')


def tigela(J):
    """Corte tigela: liso, todo do mesmo comprimento, reto em volta."""
    c = F.Cabelo(23)
    r = c.rnd
    for vol, n, sobe, larg in ((0.03, 30, 0, 0.12), (0.09, 34, 1, 0.12), (0.13, 30, 5, 0.125)):
        for k in range(n):
            az = -180 + 360 * (k + 0.5 * (vol == 0.09)) / n + r.uniform(-2, 2)
            el = np.interp(abs(az), (0, 40, 62, 90, 180), (30, 28, 10, -2, -8)) + sobe + r.uniform(-1.5, 1.5)
            arco(c, rumo(az, 82), rumo(az + r.uniform(-3, 3), el), vol * 0.7, vol + 0.03, larg, -0.25, fios=260, raiz=0.35, solta=0.09)
    _fim(J, c, 'kromo_cabelo_tigela', nuca=14)


def _livre(c, p0, dirs, comp, larg, gros=0.45, fios=280, raiz=0.75):
    p = [np.array(p0)]
    for d in dirs:
        p.append(p[-1] + uni(np.array(d, float)) * comp / len(dirs))
    c.mecha(p, larg * c.rnd.uniform(0.85, 1.15), gros, fios, raiz=raiz)


def topete(J):
    """Lados curtos e o topo alto, que sobe da testa e vira para trás."""
    c = F.Cabelo(24)
    r = c.rnd
    raspado(c, 24000, lambda q, el: el > _linha(q), 0.075)
    for y, n, comp, alto in ((0.30, 6, 0.50, 0.35), (0.12, 7, 0.62, 0.5), (-0.06, 8, 0.74, 0.7), (-0.24, 8, 0.84, 0.95), (-0.40, 9, 0.92, 1.2), (-0.52, 9, 0.96, 1.5)):
        for k in range(n):
            x = -0.46 + 0.92 * k / (n - 1) + r.uniform(-0.03, 0.03)
            p0 = casca((x, y, 0.62), 0) * 0.97
            jx = x * 0.35 + 0.12 + r.uniform(-0.12, 0.12)
            frente = -0.45 if y < -0.3 else 0.1
            _livre(c, p0, ((jx, frente, alto), (jx, 0.25, alto * 0.9), (jx, 0.9, 0.45 * alto), (jx * 0.5, 1, -0.05)), comp * r.uniform(0.88, 1.1), 0.135)
    _fim(J, c, 'kromo_cabelo_topete')


def moicano(J):
    """Lados raspados e uma crista do alto da testa até a nuca."""
    c = F.Cabelo(25)
    r = c.rnd
    raspado(c, 24000, lambda q, el: el > _linha(q), 0.06)
    for fila, n, comp in ((0, 24, 0.80), (-1, 21, 0.66), (1, 21, 0.66)):
        for k in range(n):
            a = math.radians(np.interp(k + r.uniform(-0.3, 0.3), (0, n - 1), (50, 196)))        # da testa, por cima, até a nuca
            d = np.array((fila * 0.16, -math.cos(a), math.sin(a)))
            p0 = casca(d, 0) * 0.97
            fora = uni(d * np.array((0.6, 1, 1)) + CIMA * 0.25)
            tr = np.array((0, math.sin(a), math.cos(a)))                 # ao longo da crista, para trás
            jx = np.array((r.normal(0, 0.06) + fila * 0.08, 0, 0))
            tam = comp * np.interp(math.degrees(a), (50, 80, 130, 196), (0.85, 1.1, 0.95, 0.5)) * r.uniform(0.85, 1.12)
            _livre(c, p0, (fora + jx, fora + tr * 0.25 + jx, fora + tr * 0.6 + jx), tam, 0.115, 0.6)
    _fim(J, c, 'kromo_cabelo_moicano')


def chama(J):
    """Todo para cima, fechando numa ponta, como uma chama."""
    c = F.Cabelo(26)
    r = c.rnd
    for el0, n, topo in ((0, 30, 1.25), (22, 30, 1.4), (44, 26, 1.52), (62, 16, 1.66), (78, 8, 1.78)):
        for k in range(n):
            az = -180 + 360 * (k + r.uniform(-0.25, 0.25)) / n
            q = abs((az + 180) % 360 - 180)
            base = _linha(q)
            el = max(el0 + (-14 if q > 120 and el0 < 40 else 0), base + 1) + r.uniform(0, 4)
            if el0 < 44 and q < 60:
                continue
            p0 = couro(az, el) * 0.97
            h = np.array((math.sin(math.radians(az)), -math.cos(math.radians(az)), 0))
            alt = topo * r.uniform(0.86, 1.1)
            gira = np.array((-h[1], h[0], 0)) * 0.10
            raio = np.interp(el0, (0, 44, 78), (0.72, 0.70, 0.25))
            p1 = h * raio + CIMA * (p0[2] + (alt - p0[2]) * 0.35) + gira * 0.4
            p2 = h * raio * 0.72 + CIMA * (p0[2] + (alt - p0[2]) * 0.7) + gira + np.array((0.04, 0, 0))
            p3 = h * raio * 0.34 + CIMA * alt + gira + np.array((0.12, 0, 0))
            c.mecha([p0, p1, p2, p3], 0.135 * r.uniform(0.85, 1.15), 0.4, 280, raiz=0.7)
    _fim(J, c, 'kromo_cabelo_chama', nuca=13)


# ---------------------------------------------------------------- curtos ("Faca cabelos curtos", 16/12/2026)

def _lados(c, comp=0.065, n=30000):
    c.base = -1.5                                                        # cabelo curto: a ponta não clareia tanto
    raspado(c, n, lambda q, el: el > _linha(q), comp)


def semeia(c, n, dentro, fluxo, comp, larg, lev, gros=0.45):
    """Mechas curtas espalhadas por igual (sem fileiras, para não parecer escama)."""
    r = c.rnd
    for i in range(n):
        z = 1 - 1.5 * (i + 0.5) / n
        az = (i * 137.508 + r.uniform(-5, 5) + 180) % 360 - 180
        el = math.degrees(math.asin(z)) + r.uniform(-2, 2)
        if not dentro(abs(az), el):
            continue
        d = rumo(az, el)
        alvo = np.array(fluxo(d, r), float)
        fl = uni(alvo - d * alvo.dot(d) + 1e-4)
        k = lev * r.uniform(0.75, 1.25)
        _livre(c, couro(az, el) - d * 0.02, (fl * 0.6 + d * (k + 0.35), fl + d * k, fl + d * k * 0.55 + r.normal(0, 0.12, 3)),
               comp * r.uniform(0.75, 1.25), larg, gros, 110, 0.9)


def raspadinho(J):
    c = F.Cabelo(31)
    _lados(c, 0.06, 60000)
    _fim(J, c, 'kromo_curto_raspado', nuca=17)


def franjinha(J):
    """Curto, penteado para a frente, com a franja reta no meio da testa."""
    c = F.Cabelo(32)
    r = c.rnd
    raspado(c, 22000, lambda q, el: _linha(q) < el < 30, 0.065)
    c.base = -0.9
    for vol, n, sobe in ((0.02, 40, 0), (0.04, 38, 5), (0.06, 36, 11), (0.085, 34, 18)):
        for k in range(n):
            az = -180 + 360 * (k + 0.5 * (vol in (0.04, 0.085))) / n + r.uniform(-4, 4)
            el = np.interp(abs(az), (0, 45, 62, 90, 180), (33, 31, 22, 10, -2)) + sobe * r.uniform(0.5, 1.5) + r.uniform(-3, 3)
            arco(c, rumo(az + r.uniform(-10, 10), 82), rumo(az, el), vol * 0.8, vol, 0.085, -0.15, fios=200, raiz=0.45, solta=0.08)
    _fim(J, c, 'kromo_curto_franjinha', nuca=17)


def baguncado(J):
    """O cabelo solto em versão curta: mechas em camadas, cada uma para um lado, com pontas viradas."""
    c = F.Cabelo(33)
    r = c.rnd
    raspado(c, 22000, lambda q, el: _linha(q) < el < 30, 0.07)
    c.base = -0.6
    for vol, n, sobe, vira in ((0.03, 25, 0, 0.35), (0.075, 24, 9, 0.6), (0.115, 20, 22, 0.8), (0.14, 12, 38, 0.9)):
        for k in range(n):
            az = -180 + 360 * (k + 0.5 * (vol in (0.075, 0.14))) / n + r.uniform(-6, 6)
            el = np.interp(abs(az), (0, 45, 62, 90, 180), (38, 35, 22, 12, 2)) + sobe + r.uniform(-7, 6)
            gira = r.choice((-1, 1)) * r.uniform(8, 34)
            arco(c, rumo(az + gira, 84), rumo(az - gira * 0.4, min(el, 76)), vol * 0.7, vol, 0.105, vira, 0.4, 240, 0.45, 0.15)
    _fim(J, c, 'kromo_curto_baguncado', nuca=17)


def arrepiado(J):
    """Curtinho, com pontinhas para cima."""
    c = F.Cabelo(34)
    _lados(c)
    semeia(c, 1500, lambda q, el: el > max(36 if q > 62 else 44, _linha(q)), lambda d, r: CIMA * 0.8 + TRAS * 0.45 + r.normal(0, 0.22, 3), 0.27, 0.042, 1.2, 0.7)
    _fim(J, c, 'kromo_curto_arrepiado', nuca=17)


def ladinho(J):
    """Curto, com risca e penteado para o lado."""
    c = F.Cabelo(35)
    r = c.rnd
    _lados(c)
    for vol, n, sobe in ((0.01, 14, 0), (0.045, 13, 10), (0.07, 11, 22)):
        for k in range(n):
            u = k / (n - 1)
            az = -np.interp(u, (0, 0.2, 0.5, 1), (36, 62, 100, 168)) + r.uniform(-4, 4)
            el = np.interp(u, (0, 0.2, 0.5, 1), (44, 30, 24, 20)) + sobe * (0.3 if u < 0.15 else 1) + r.uniform(-3, 3)
            arco(c, (0.36, -0.60 + 1.0 * u, 0.80), rumo(az, el), vol, vol + 0.035, 0.115, 0.15, raiz=0.6, solta=0.10)
    _fim(J, c, 'kromo_curto_ladinho', nuca=17)


def topetinho(J):
    """Lados raspados e um topete baixo, só na frente."""
    c = F.Cabelo(36)
    r = c.rnd
    _lados(c)
    for y, n, comp, alto in ((0.36, 7, 0.28, 0.2), (0.20, 8, 0.32, 0.25), (0.04, 8, 0.36, 0.35), (-0.12, 9, 0.42, 0.5), (-0.28, 9, 0.48, 0.8), (-0.42, 10, 0.52, 1.2), (-0.53, 10, 0.54, 1.6)):
        for k in range(n):
            x = -0.47 + 0.94 * k / (n - 1) + r.uniform(-0.03, 0.03)
            jx = x * 0.25 + 0.1 + r.uniform(-0.15, 0.15)
            _livre(c, casca((x, y, 0.62), 0) * 0.97, ((jx, -0.3 if y < -0.3 else 0.1, alto), (jx, 0.35, alto * 0.8), (jx, 1, 0.25 * alto)), comp * r.uniform(0.85, 1.15), 0.105)
    _fim(J, c, 'kromo_curto_topetinho', nuca=17)


CORTES = {'c-raspadinho': raspadinho, 'c-franjinha': franjinha, 'c-baguncado': baguncado, 'c-arrepiado': arrepiado,
          'c-ladinho': ladinho, 'c-topetinho': topetinho,
          'n-meio': meio, 'n-lado': lado, 'n-tigela': tigela, 'n-topete': topete, 'n-moicano': moicano, 'n-chama': chama}
ROSTOS = {'c-raspadinho': ('confiante', 'lado'), 'c-franjinha': ('aberto', 'sorriso'), 'c-baguncado': ('feliz', 'grin'), 'c-arrepiado': ('arregalado', 'o'),
          'c-ladinho': ('confiante', 'sorriso'), 'c-topetinho': ('confiante', 'grin'),
          'n-meio': ('confiante', 'lado'), 'n-lado': ('aberto', 'sorriso'), 'n-tigela': ('arregalado', 'o'), 'n-topete': ('confiante', 'grin'),
          'n-moicano': ('bravo', 'brava'), 'n-chama': ('gargalhada', 'gargalhada')}
