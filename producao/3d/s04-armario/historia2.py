"""S04 em 3D, de 76,35 s ao fim (segundos da narração `02-ana`; com outra voz, o ritmo.py ajusta): as horas trancados, a fuga e a segunda."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import historia as H1  # noqa: E402
import lugares2 as L2  # noqa: E402
import lugares as Lg  # noqa: E402
import motor as M  # noqa: E402
from historia import g  # noqa: E402
from motor import FR, FX, W, ator, chave, plano  # noqa: E402

O = Lg.OBJ
SENTA = dict(quadril_d=1.45, quadril_e=1.45)
suave = M.cs.suave


def s(t, **k):
    """Gesto sentado."""
    return (t, {**SENTA, **k})


def poe(o, pos, f, giro=None, esc=None):
    o.location = pos
    chave(o, 'location', f)
    if giro is not None:
        o.rotation_euler = giro
        chave(o, 'rotation_euler', f)
    if esc is not None:
        o.scale = (esc,) * 3
        chave(o, 'scale', f)


# ---------------------------------------------------------------- o que se mexe

def empurra(ctx, f, t):
    e = O['porta_dentro']
    e.rotation_euler = (0, 0, math.radians(0.7 * max(0, math.sin((t - 84.5) * 11)) * (84.5 < t < 86.0)))
    chave(e, 'rotation_euler', f)


def bola(ctx, f, t):
    """A bola cai na cabeça do Kromo (88,65 s), quica e sai."""
    t0 = 88.65
    if t < t0:
        p = (-13.2, -0.4, 5.75 + 34 * max(0.0, t0 - t) ** 2 + 4.0 * max(0.0, t0 - t))
    else:
        u = t - t0
        p = (-13.2 + 2.2 * u, -0.4 - 2.6 * u, max(0.62, 5.75 + 4.2 * u - 15 * u * u))
    poe(O['bola_cai'], p, f, (t * 5, t * 3, 0))


def bate_de_fora(ctx, f, t):
    """Alguma coisa bate na porta: três batidas e um tremor."""
    q = sum(math.exp(-((t - b) / 0.06) ** 2) for b in (99.9, 100.5, 100.8, 101.4, 101.7))
    e = O['porta_dentro']
    e.rotation_euler = (0, 0, math.radians(1.5 * q * math.sin(t * 60)))
    chave(e, 'rotation_euler', f)


def robo(ctx, f, t):
    """O Turbinho vai e volta, batendo na porta do armário."""
    c = 0.5 + 0.5 * math.sin((t - 105.0) * 5.6)
    x = -6.35 + 1.5 * c ** 1.4 + 0.5 * suave((t - 105.9) / 0.5)
    poe(O['turbinho'], (x, -0.4 + 0.25 * math.sin(t * 2.3), 0), f, (0, 0, 0.16 * math.sin(t * 2.3) + 2.35 * suave((t - 105.9) / 0.5)))
    for k, o in enumerate(O['escovas']):
        o.rotation_euler = (0, 0, t * 16 * (1 if k else -1))
        chave(o, 'rotation_euler', f)


def folheia(ctx, f, t):
    """Ela abre o caderno: as folhas viram uma a uma."""
    for k, o in enumerate(O['folhas'][::-1]):
        u = suave((t - (134.35 + 1.25 * k)) / 0.65)
        o.rotation_euler = (math.radians((179 - 3 * k) * u), 0, 0)
        chave(o, 'rotation_euler', f)


def pinos(ctx, f, t):
    """Ela empurra os pinos: cada um sobe e pula fora."""
    for o, t0 in zip(O['pinos'], (146.35, 147.3, 148.5)):
        u = t - t0
        z = o['z'] + (0.9 * suave(u / 0.35) if u > 0 else 0)
        y, x = 2.25, -8.36
        if u > 0.35:
            v = u - 0.35
            x, y, z = -8.36 - 2.4 * v, 2.25 - 0.8 * v, max(0.1, z + 3.0 * v - 12 * v * v)
        poe(o, (x, y, z), f, (0, 9 * max(0, u - 0.35), 0))


def porta_cai(ctx, f, t):
    """A porta inteira tomba para o corredor, com o cadeado pendurado, e quica."""
    u = max(0.0, (t - 150.15) / 0.95)
    a = 90 * min(1.0, u) ** 2.2
    if u > 1:
        v = (t - 151.1)
        a = 90 - 7 * abs(math.sin(v * 9)) * math.exp(-v * 5)
    d = O['dobradica']
    poe(d, (-8.0 + 0.3 * min(1, u), 2.25, 0.12 * min(1, u)), f, (0, math.radians(a), 0))


def vapor(ctx, f, t):
    e = O['bandeja']
    poe(e, (3.2, 4.6 - 1.1 * suave((t - 155.7) / 0.7), 3.75), f)
    for k, o in enumerate(O['vapor']):
        u = ((t * 0.55 + k / 7) % 1.0)
        r = random.Random(k)
        poe(o, (2.1 + 2.2 * r.random() + 0.15 * math.sin(t * 3 + k), 3.4 + 0.8 * r.random(), 4.1 + 2.1 * u), f, esc=max(0.01, 0.9 * math.sin(math.pi * u)))


def chega_carro(ctx, f, t):
    u = suave((t - 171.0) / 2.9)
    x = -24 + 21 * u
    poe(O['carro'], (x, -9.4, 0.06 * abs(math.sin(x * 1.6)) * (1 - u)), f, (0, math.radians(1.6 * math.exp(-((t - 174.0) / 0.25) ** 2)), 0))
    for k, o in enumerate(O['fumaca']):
        v = (t * 1.1 + k / 6) % 1.0
        poe(o, (x - 4.6 - 2.2 * v, -9.0 + 0.4 * math.sin(k * 2), 0.8 + 1.3 * v), f, esc=max(0.01, (0.4 + 1.1 * v) * (1 - v) * 1.6))


def abre_prof(ctx, f, t):
    a = 95 * suave((t - 181.5) / 0.8)
    poe(O['porta_prof'], (7.9, 2.1, 0), f, (0, 0, math.radians(a)))
    if t > 181.7:
        cascata(ctx, f, t)


def livre(t):
    """(y da câmera, y do ator) em cada plano dos balões."""
    if t < 182.65:
        return -60, -60
    if t < 185.65:
        return -60, -60
    if t < 190.1:
        y = 14 - 37 * (t - 185.0) / 5.6
        return y - 9.2, y + 1.5
    return -13.0, -4.0


def cascata(ctx, f, t):
    """Os mil balões saem pela porta da sala e descem o corredor, para o lado da câmera (-Y)."""
    for k, o in enumerate(O['cascata']):
        r = random.Random(k * 13 + 1)
        t0 = 181.75 + 2.6 * (k / len(O['cascata'])) ** 0.8
        u = t - t0
        if u <= 0:
            poe(o, (500, 500, 0), f)
            continue
        v = 1 - math.exp(-1.9 * u)
        x = 7.6 - (7.6 - r.uniform(-6.4, 6.4)) * v
        y = r.uniform(-1.6, 1.6) - (r.uniform(1.0, 26) if k % 5 else r.uniform(-14, 0)) * (1 - math.exp(-0.8 * u))
        base, sobe = r.uniform(0.8, 7.0), r.uniform(0.8, 10.4)
        z = base + (sobe - base) * v + 0.55 * abs(math.sin(u * r.uniform(2.0, 3.6) + k)) * math.exp(-0.35 * u) + 0.15 * math.sin(t * 1.4 + k)
        cy, ay = livre(t)                                                                   # o caminho entre a câmera e quem está em cena fica livre
        w = suave((y - cy + 3) / 3) * suave((ay + 3.5 - y) / 2) * (abs(x) < 5)
        if z < 8.2:
            z += (8.2 + 0.9 * r.random() - z) * w
        o.scale = (max(0.01, suave((abs(y - cy) - 0.6) / 3)) * (0.7 + 0.4 * r.random()),) * 3
        chave(o, 'scale', f)
        poe(o, (x + 0.2 * math.sin(t * 1.1 + k), y, z), f, (0.4 * math.sin(t + k), 0.4 * math.cos(t * 0.8 + k), k))


def coberto(ctx, f, t):
    """Balões grudados no Seu Gervásio e boiando em volta."""
    cascata(ctx, f, t)
    for k, o in enumerate(O['cobre']):
        r = random.Random(k * 5 + 2)
        a, h = k * 2.4, r.uniform(0.6, 5.3)
        d = 1.75 if 2.0 < h < 4.2 else 1.15
        if -0.9 < (a % (2 * math.pi)) - 4.71 < 0.9 and h > 3.4:                  # deixa o rosto livre
            h -= 2.0
        poe(o, (0.0 + d * math.cos(a), -4.0 + 0.85 * d * math.sin(a), h + 0.05 * math.sin(t * 3 + k)), f, (0, 0, k), esc=r.uniform(0.5, 0.75))


def ronco(ctx, f, t):
    pass


def placar_muda(ctx, f, t):
    """Ela pinta: o 147 vira 148 quando a fala diz."""
    for n, o in O['placar'].items():
        o.hide_render = (n == 148) != (t > 208.75)
        chave(o, 'hide_render', f)


# ---------------------------------------------------------------- os planos

K0, A0 = (-14.0, -1.75), (-14.0, 1.45)                               # onde os dois sentam, de frente para a porta
HISTORIA = [
    # ---- abertura [usuário, 16/12/2026]: os rostos dos dois de perto, envergonhados
    plano(0.0, 1.42, 'armario', [(-8.4, 0.0, 4.7), (-8.6, 0.0, 4.65)], [(-14.2, -0.02, 4.6), (-14.2, -0.02, 4.65)], (34, 35), (-4, 2), 190, 1, clima='lampada', curva='bate', nome='envergonhados',
          quem=dict(kromo=ator((-14.9, -1.0, FX + 0.12), cara=[(0, 'vergonha')], olha=[(0.5, 60, 0), (1.0, -50, 20)], gestos=[g(-1, tomba=0.06, cab=0.05), g(0.45, vira=0.3, tomba=-0.04), g(0.95, vira=-0.2, cab=0.14)]),
                    ana=ator((-13.9, 0.95, FX - 0.12), cara=[(0, 'vergonha')], olha=[(0.6, -60, 0), (1.0, 50, 20)], gestos=[g(-1, tomba=-0.06, cab=0.05), g(0.55, vira=-0.3, tomba=0.04), g(1.0, vira=0.2, cab=0.14)]))),
    plano(1.42, 2.33, 'armario', [(-10.6, -0.5, 4.5), (-11.1, -0.6, 4.6)], [(-14.0, -1.2, 4.75), (-14.0, -1.2, 4.8)], (34, 38), (3, -2), 150, 1, clima='lampada', nome='kromo vermelho',
          quem=dict(kromo=ator((-14.0, -1.2, FX + 0.12), cara=[(0, 'vergonha')], olha=[(1.9, 60, 0)], gestos=[g(1, vira=-0.15, cab=0.1), g(1.85, vira=0.25, cab=0.04, tomba=0.08)]))),
    plano(2.33, 3.25, 'armario', [(-11.4, 0.5, 4.5), (-11.9, 0.6, 4.55)], [(-14.9, 1.15, 4.65), (-14.9, 1.15, 4.65)], (36, 41), (-3, 2), 150, 1, clima='lampada', soco=[(2.72, 0.07)], nome='ana vermelha',
          quem=dict(ana=ator((-14.9, 1.15, FX - 0.12), cara=[(0, 'vergonha')], olha=[(2.75, -60, 0)], gestos=[g(2, vira=0.15, cab=0.1), g(2.7, vira=-0.25, cab=0.04, tomba=-0.08)]))),
    # ---- as mães
    plano(76.35, 78.0, 'rua', [(0.2, 2.4, 6.2), (0.0, 3.4, 5.4)], [(0, 9.6, 3.9), (0, 9.6, 4.1)], (20, 22), (6, 2), 320, 1, nome='maes de costas',
          quem=dict(mae_kromo=ator((-1.75, 9.6, -1.1), cara=[(0, 'simpatico'), (77.3, 'bravo')], gestos=[g(76, ombro_d=0.6, ombro_e=0.6), g(77.4, ombro_d=0.95, ombro_e=0.95, cab=-0.15, vira=0.1)]),
                    mae_ana=ator((1.75, 9.6, 1.1), cara=[(0, 'simpatico'), (77.35, 'bravo')], gestos=[g(76, ombro_d=0.6, ombro_e=0.6), g(77.45, ombro_d=0.95, ombro_e=0.95, cab=-0.15, vira=-0.1)]))),
    plano(78.0, 80.6, 'rua', [(-1.6, 2.6, 5.8), (1.6, 2.8, 5.9)], [(-0.5, 9.6, 3.9), (0.5, 9.6, 4.0)], (23, 25), (-5, 4), 280, 1, nome='mangueira', soco=[(79.8, 0.07)],
          quem=dict(mae_kromo=ator((-1.75, 9.6, -0.75), cara=[(0, 'bravo')], gestos=[g(77, ombro_d=0.95, ombro_e=0.95, cab=-0.1), g(78.6, ombro_d=0.95, ombro_e=0.95, vira=0.5, cab=-0.2), g(79.9, ombro_d=0.95, ombro_e=0.95, vira=-0.2, cab=-0.25)]),
                    mae_ana=ator((1.75, 9.6, 0.75), cara=[(0, 'bravo'), (79.6, 'desconfiado')], gestos=[g(77, ombro_d=0.95, ombro_e=0.95, cab=-0.1), g(79.3, ombro_d=0.95, ombro_e=0.95, vira=-0.5, cab=-0.2), g(80.1, ombro_d=0.95, ombro_e=0.95, vira=0.2, cab=-0.25)]))),
    plano(80.6, 83.25, 'rua', [(0.0, 1.8, 8.4), (0.0, 0.6, 9.8)], [(0, 9.0, 3.2), (0, 9.6, 3.0)], (19, 18), (0, -5), 320, 1, clima='tarde', nome='cada uma no seu quintal',
          quem=dict(mae_kromo=ator((-3.2, 8.6, -0.1), cara=[(0, 'cantarola'), (82.2, 'simpatico')], gestos=[g(80, ombro_d=1.0, tomba=0.12), g(81.5, ombro_d=0.7, tomba=-0.12), g(82.3, vira=0.7, ombro_e=1.2)]),
                    mae_ana=ator((3.2, 8.6, 0.1), cara=[(0, 'cantarola'), (82.4, 'simpatico')], gestos=[g(80, ombro_e=1.0, tomba=-0.12), g(81.4, ombro_e=0.7, tomba=0.12), g(82.5, vira=-0.7, ombro_d=1.2)]))),
    # ---- hora 1: empurrar a porta; a bola
    plano(83.25, 86.2, 'armario', [(-15.6, -4.2, 2.4), (-13.4, -4.6, 3.2)], [(-9.6, 0.2, 3.8), (-9.4, 0.2, 4.0)], (19, 23), (-7, 3), 300, 1, clima='lampada', acao=empurra, soco=[(84.65, 0.06), (85.2, 0.06)], nome='empurra',
          quem=dict(kromo=ator((-10.2, -1.2, FX - 0.1), cara=[(0, 'travesso'), (84.5, 'bravo')], gestos=[g(83, ombro_d=0.5, ombro_e=0.5), g(84.4, ombro_d=1.45, ombro_e=1.45, tronco=0.30, quadril_d=-0.3, quadril_e=0.2, vira=-0.5), g(85.1, ombro_d=1.45, ombro_e=1.45, tronco=0.22, quadril_d=-0.3, quadril_e=0.2, vira=-0.5), g(85.35, ombro_d=1.45, ombro_e=1.45, tronco=0.34, quadril_d=-0.3, quadril_e=0.2, vira=-0.5)], treme=0.02),
                    ana=ator((-10.2, 1.8, FX), cara=[(0, 'travesso'), (84.5, 'bravo')], gestos=[g(83, ombro_d=0.5), g(84.45, ombro_d=1.45, ombro_e=1.45, tronco=0.30, quadril_d=-0.3, vira=-0.6), g(85.4, ombro_d=1.45, ombro_e=1.45, tronco=0.2, quadril_d=-0.3, vira=-0.6)], treme=0.015))),
    plano(86.2, 87.3, 'armario', [(-9.0, 0.6, 3.2), (-9.2, 0.4, 3.6)], [(-13.4, 0.2, 4.1), (-13.4, 0.2, 4.2)], (19, 20), (5, 2), 230, 1, clima='lampada', nome='nada',
          quem=dict(kromo=ator((-13.4, -1.6, FX + 0.15), cara=[(0, 'desconfiado')], gestos=[g(86, tronco=0.25, cab=0.25), g(86.8, tronco=0.32, cab=0.3, tomba=0.1)]), ana=ator((-13.6, 1.6, FX - 0.1), cara=[(0, 'desconfiado')], gestos=[g(86, abre_d=0.5), g(86.7, vira=-0.5, cab=0.05)]))),
    plano(87.3, 90.15, 'armario', [(-8.9, -1.0, 2.9), (-9.6, -0.8, 3.6)], [(-13.2, -0.2, 4.7), (-13.2, -0.1, 4.4)], (19, 22), (-6, 4), 240, 1, clima='lampada', acao=bola, soco=[(88.65, 0.12)], nome='bola',
          quem=dict(kromo=ator((-13.2, -0.4, FX), cara=[(0, 'desconfiado'), (88.62, 'choque'), (89.4, 'tonto')], gestos=[g(87, cab=0.05), g(88.63, cab=0.35, tronco=0.2), g(88.9, cab=-0.1, tomba=0.35, tronco=-0.05), g(89.4, tomba=-0.3), g(89.8, tomba=0.25)]),
                    ana=ator((-15.6, 2.5, FX - 0.25), cara=[(0, 'neutro'), (88.8, 'riso')], gestos=[g(87, vira=-0.3), g(88.9, ombro_d=1.0, ombro_e=1.0, tronco=0.2, vira=-0.3)]))),
    # ---- hora 3: o grito e o eco
    plano(90.15, 93.85, 'armario', [(-8.8, 0.3, 4.6), (-9.3, 0.1, 4.0)], [(-13.2, 0.1, 4.0), (-13.2, 0.1, 4.3)], (18, 23), (6, -6), 240, 1, clima='lampada', soco=[(91.95, 0.06), (92.75, 0.10)], nome='socorro',
          quem=dict(kromo=ator((-13.2, -1.55, FX + 0.1), cara=[(0, 'panico'), (91.85, 'berro')], gestos=[g(90, tronco=-0.12, cab=-0.1), g(91.85, ombro_d=0.8, ombro_e=0.6, tronco=0.25, cab=-0.15), g(93.4, ombro_d=0.8, ombro_e=0.6, tronco=0.1)], treme=0.03),
                    ana=ator((-13.3, 1.6, FX - 0.1), cara=[(0, 'neutro'), (91.9, 'berro')], gestos=[g(90, tronco=-0.1), g(91.9, ombro_d=0.6, ombro_e=0.8, tronco=0.25, cab=-0.15), g(93.4, tronco=0.1)], treme=0.02))),
    plano(93.85, 95.65, 'corredor', [(1.5, -13.0, 5.0), (0.8, -6.0, 4.4)], [(-1.5, 10, 5.0), (-1.0, 14, 5.0)], (18, 20), (-6, 5), 40, 1, clima='noite_c', nome='eco', quem={}),
    plano(95.65, 97.3, 'armario', [(-8.9, 1.2, 3.6), (-9.3, 1.0, 3.9)], [(-13.2, 0.3, 4.1), (-13.2, 0.4, 4.2)], (20, 23), (4, 0), 220, 1, clima='lampada', nome='concordou',
          quem=dict(kromo=ator((-13.3, -1.6, FX + 0.2), cara=[(0, 'orgulho')], gestos=[g(95, abre_d=0.9, abre_e=0.5, ombro_d=0.4, ombro_e=0.4, vira=0.3), g(96.7, abre_d=0.5, abre_e=0.2, vira=0.6, tomba=0.1)]), ana=ator((-13.2, 1.6, FX - 0.15), cara=[(0, 'desconfiado')], gestos=[g(95, vira=-0.6), g(96.4, vira=0.15, cab=0.08)]))),
    # ---- hora 10: alguma coisa na porta
    plano(97.3, 99.3, 'armario', [(-8.9, 0.2, 1.4), (-9.6, 0.1, 2.2)], [(-13.6, 0, 2.9), (-13.6, 0, 3.0)], (18, 21), (-6, 2), 100, 1, clima='lanterna', nome='tres da manha',
          quem=dict(kromo=ator((*K0, FX + 0.12), z=-1.5, cara=[(0, 'dorme'), (98.9, 'psiu')], gestos=[s(97, cab=0.2, tomba=0.12), s(98.9, cab=-0.05)]), ana=ator((*A0, FX - 0.1), z=-1.5, cara=[(0, 'dorme'), (99.0, 'psiu')], gestos=[s(97, cab=0.2, tomba=-0.12), s(99.0, cab=-0.05)]))),
    plano(99.3, 102.45, 'armario', [(-15.0, 1.6, 2.2), (-12.0, 0.9, 2.8)], [(-8.3, 0, 3.6), (-8.3, 0, 3.4)], (20, 25), (7, -6), 90, 1, clima='lanterna', acao=bate_de_fora, soco=[(99.9, 0.06), (100.5, 0.06), (101.4, 0.09)], treme=0.003, nome='batidas', quem={}),
    plano(102.45, 105.05, 'armario', [(-9.0, 0.2, 2.0), (-9.8, 0.0, 2.6)], [(-13.5, -0.1, 3.0), (-13.5, -0.1, 3.1)], (20, 26), (-7, 5), 130, 1, clima='lanterna', soco=[(103.1, 0.08)], treme=0.004, nome='abraco',
          quem=dict(kromo=ator((-13.9, -1.15, FX + 0.75), z=-1.5, cara=[(0, 'choque'), (103.3, 'panico')], gestos=[s(102, tronco=-0.1), s(102.9, ombro_e=1.2, ombro_d=0.9, vira=0.25, tomba=0.14)], treme=0.07), ana=ator((-13.9, 0.95, FX - 0.75), z=-1.5, cara=[(0, 'choque'), (103.4, 'panico')], gestos=[s(102, tronco=-0.1), s(102.95, ombro_d=1.2, ombro_e=0.9, vira=-0.2, tomba=-0.14)], treme=0.06))),
    plano(105.05, 108.2, 'corredor', [(-0.6, -5.0, 1.0), (-2.2, -3.8, 1.5)], [(-6.4, -0.4, 1.3), (-6.2, -0.4, 1.1)], (22, 28), (5, -4), 120, 1, clima='noite_c', acao=robo, soco=[(105.45, 0.08)], nome='turbinho', quem={}),
    plano(108.2, 111.5, 'armario', [(-9.0, -2.4, 2.4), (-9.6, -1.9, 3.2)], [(-13.2, -0.8, 4.3), (-13.2, -0.8, 4.4)], (21, 25), (6, -3), 200, 1, clima='lanterna', nome='eu sabia',
          quem=dict(kromo=ator((-13.2, -1.2, FX - 0.2), cara=[(0, 'orgulho')], fala=(108.3, 110.95), gestos=[g(108, abre_d=0.7, abre_e=0.7, cab=-0.15, tronco=-0.1), g(109.6, ombro_d=1.5, cab=-0.1, vira=0.2), g(110.6, abre_d=0.7, abre_e=0.7, cab=-0.2, tronco=-0.12)]),
                    ana=ator((-14.8, 1.9, FX - 0.3), cara=[(0, 'desconfiado')], gestos=[g(108, vira=-0.4), g(110, vira=-0.5, cab=0.1)]))),
    plano(111.5, 113.7, 'armario', [(-9.2, 2.0, 2.6), (-9.8, 1.8, 3.3)], [(-13.2, 1.0, 4.1), (-13.2, 1.1, 4.3)], (24, 29), (-6, 2), 190, 1, clima='lanterna', soco=[(112.35, 0.07)], nome='mais fino',
          quem=dict(ana=ator((-13.2, 1.3, FX + 0.05), cara=[(0, 'maldoso'), (113.0, 'riso')], fala=(111.6, 113.0), gestos=[g(111, ombro_d=1.3, tomba=0.1), g(112.4, ombro_d=1.5, tomba=-0.14), g(113.1, ombro_d=0.6, ombro_e=0.6, tronco=0.2)], pulos=[(113.15, 0.3, 0.2)]), kromo=ator((-14.0, -2.0, FX + 0.3), cara=[(0, 'orgulho'), (112.4, 'vergonha')], gestos=[g(111, abre_d=0.6), g(112.5, cab=0.2, vira=-0.3)]))),
    # ---- hora 15: bolacha e banheiro
    plano(113.7, 117.85, 'armario', [(-8.9, -0.6, 4.4), (-9.9, 0.2, 2.7)], [(-12.2, 0, 1.6), (-11.6, 0, 1.0)], (19, 26), (6, -4), 190, 1, clima='lampada', soco=[(115.8, 0.06), (117.05, 0.08)], nome='bolacha',
          quem=dict(kromo=ator((-14.2, -1.75, FX + 0.12), z=-1.5, cara=[(0, 'uau'), (116.4, 'desconfiado')], gestos=[s(113, cab=0.25, tronco=0.12), s(116.4, cab=0.3, tronco=0.22, ombro_e=0.9)]), ana=ator((-14.2, 1.45, FX - 0.1), z=-1.5, cara=[(0, 'empolgado'), (116.3, 'desconfiado')], gestos=[s(113, cab=0.25, tronco=0.12), s(116.5, cab=0.3, tronco=0.22, ombro_d=1.0)]))),
    plano(117.85, 121.5, 'armario', [(-9.3, 0.0, 2.3), (-10.3, 0.0, 2.7)], [(-14.0, -0.1, 3.0), (-14.0, -0.1, 3.1)], (19, 24), (0, 0), 200, 1, clima='lampada', nome='banheiro',
          quem=dict(kromo=ator((*K0, FX + 0.05), z=-1.5, cara=[(0, 'neutro'), (118.3, 'vergonha')], olha=[(118.4, -60, 0), (119.6, 60, 0), (120.4, 0, 0)], gestos=[s(117), s(118.5, vira=-0.35, cab=0.05), s(120.4, vira=0.0, cab=0.16)]), ana=ator((*A0, FX - 0.05), z=-1.5, cara=[(0, 'neutro'), (118.4, 'vergonha')], olha=[(118.5, 60, 0), (119.7, -60, 0), (120.5, 0, 0)], gestos=[s(117), s(118.6, vira=0.35, cab=0.05), s(120.5, vira=0.0, cab=0.16)]))),
    plano(121.5, 123.45, 'armario', [(-9.6, 1.4, 1.6), (-10.2, 0.8, 2.3)], [(-14.0, 0, 3.0), (-14.0, 0, 3.1)], (20, 23), (-6, 3), 130, 1, clima='lanterna', nome='parou de brigar',
          quem=dict(kromo=ator((*K0, FX + 0.35), z=-1.5, cara=[(0, 'riso')], gestos=[s(121, vira=0.2, ombro_d=0.9), s(122.3, vira=0.3, tronco=0.18, ombro_d=0.9, ombro_e=0.5), s(122.8, vira=0.2, tronco=-0.06)]), ana=ator((*A0, FX - 0.35), z=-1.5, cara=[(0, 'riso')], gestos=[s(121, vira=-0.15, ombro_e=0.8), s(122.1, vira=-0.2, tronco=-0.08), s(122.6, vira=-0.2, tronco=0.18)]))),
    # ---- hora 20: ela dorme no ombro
    plano(123.45, 126.05, 'armario', [(-9.2, -1.4, 2.8), (-10.3, -0.8, 2.9)], [(-14.0, -0.3, 3.0), (-14.0, -0.2, 3.2)], (20, 25), (5, 0), 130, 1, clima='lanterna', nome='ombro',
          quem=dict(kromo=ator((-14.0, -1.45, FX + 0.05), z=-1.5, cara=[(0, 'simpatico'), (125.2, 'choque')], gestos=[s(123), s(125.25, vira=0.4)]), ana=ator((-14.05, 1.05, FX - 0.12), z=-1.5, cara=[(0, 'neutro'), (124.6, 'dorme')], gestos=[s(123, cab=0.05), s(124.7, cab=0.12, tomba=0.15), s(125.0, cab=0.1, tomba=0.42, lado=0.14)]))),
    plano(126.05, 129.0, 'armario', [(-10.2, -2.6, 2.7), (-10.9, -2.0, 2.9)], [(-14.0, -1.2, 3.1), (-14.0, -1.1, 3.2)], (27, 36), (-3, 3), 110, 1, clima='lanterna', nome='sem mexer', treme=0.001,
          quem=dict(kromo=ator((-14.0, -1.45, FX + 0.05), z=-1.5, cara=[(0, 'panico')], olha=[(126.6, 60, 0), (127.2, 0, 0), (128.0, 60, 0), (128.5, 0, 0)], gestos=[s(126, cab=-0.08)], treme=0.012), ana=ator((-14.05, 1.05, FX - 0.12), z=-1.5, cara=[(0, 'dorme')], gestos=[s(126, cab=0.1, tomba=0.42, lado=0.14)]))),
    # ---- hora 23: o caderno
    plano(129.0, 132.0, 'armario', [(-9.0, 2.6, 2.6), (-9.9, 1.8, 2.8)], [(-13.6, 0.9, 2.5), (-13.6, 0.8, 2.7)], (21, 26), (4, -4), 190, 1, clima='lampada', soco=[(131.3, 0.07)], nome='achou o caderno',
          quem=dict(ana=ator((-14.0, 1.2, FX), z=-1.5, cara=[(0, 'neutro'), (130.4, 'uau'), (131.4, 'travesso')], gestos=[s(128, vira=0.4), s(130.4, ombro_d=0.9, ombro_e=0.9, cab=0.2, tronco=0.08), s(131.4, ombro_d=0.95, ombro_e=0.95, cab=0.22, tronco=0.12)]), kromo=ator((-14.1, -2.5, FX + 0.4), z=-1.5, cara=[(0, 'dorme'), (131.5, 'choque')], gestos=[s(128, cab=0.2, tomba=0.2), s(131.5, cab=-0.1)]))),
    plano(132.0, 133.05, 'armario', [(-8.9, -0.6, 3.0), (-9.9, -0.5, 3.7)], [(-13.0, -0.6, 4.2), (-13.0, -0.6, 4.4)], (18, 27), (-10, -6), 230, 1, clima='lampada', curva='bate', soco=[(132.5, 0.12)], treme=0.004, nome='nao abre',
          quem=dict(kromo=ator(trilha=[(131.9, -14.0, -0.7, FX), (132.5, -13.0, -0.6, FX)], cara=[(0, 'grito')], fala=(132.05, 132.95), gestos=[g(131.9, ombro_d=0.9, ombro_e=0.9, tronco=0.2), g(132.4, abre_d=1.7, abre_e=1.7, tronco=0.05, cab=-0.1)], treme=0.04))),
    plano(133.05, 137.35, 'armario', [(-9.9, 0.4, 5.4), (-10.5, -0.1, 6.0)], [(-12.95, 0.0, 1.0), (-12.95, 0.0, 1.0)], (24, 28), (-4, 3), 130, 1, clima='lampada', acao=folheia, nome='desenhos', quem={}),
    plano(137.35, 140.2, 'armario', [(-9.4, 2.2, 2.8), (-10.0, 1.8, 3.0)], [(-13.8, 1.1, 2.9), (-13.8, 1.1, 3.0)], (25, 31), (3, -2), 170, 1, clima='lampada', nome='vermelha',
          quem=dict(ana=ator(trilha=[(137, -14.0, 1.2, FX), (138.5, -14.0, 1.2, FX), (139.0, -14.0, 1.2, FX + 0.3)], z=-1.5, cara=[(0, 'uau'), (137.75, 'vergonha')], olha=[(138.4, 50, 0)], gestos=[s(137, cab=0.2, ombro_d=0.8, ombro_e=0.8), s(138.4, cab=0.12, ombro_d=1.0, ombro_e=1.0, tomba=0.12), s(138.9, vira=0.2, cab=0.1, ombro_d=0.6)]))),
    plano(140.2, 141.75, 'armario', [(-9.6, 2.9, 3.0), (-10.8, 2.4, 3.1)], [(-13.6, 1.2, 3.0), (-13.6, 1.2, 3.1)], (28, 42), (-5, 4), 150, 1, clima='lampada', curva='bate', soco=[(141.05, 0.10)], nome='ela viu',
          quem=dict(ana=ator((-13.8, 1.2, FX + 0.3), z=-1.5, cara=[(0, 'vergonha'), (141.0, 'choque2')], gestos=[s(140, cab=0.1), s(141.0, cab=-0.12, tronco=0.12)]))),
    plano(141.75, 146.05, 'armario', [(-12.8, 0.3, 3.2), (-10.3, 1.5, 4.3)], [(-8.3, 1.2, 3.6), (-8.35, 2.1, 4.1)], (22, 38), (6, -3), 130, 1, clima='lampada', soco=[(143.35, 0.08), (144.95, 0.06)], nome='dobradicas', quem={}),
    plano(146.05, 149.65, 'armario', [(-13.4, -2.2, 3.2), (-12.8, -1.8, 3.9)], [(-9.0, 2.9, 4.0), (-9.0, 2.9, 4.3)], (20, 24), (-6, 4), 230, 1, clima='lampada', acao=pinos, soco=[(146.6, 0.05), (147.55, 0.05), (148.8, 0.09)], nome='pinos',
          quem=dict(ana=ator((-10.3, 4.3, 0.55), cara=[(0, 'maldoso'), (148.8, 'orgulho')], gestos=[g(146, ombro_e=1.0), g(146.5, ombro_e=1.6), g(147.0, ombro_e=1.2), g(147.5, ombro_e=1.9), g(148.1, ombro_e=1.6), g(148.7, ombro_e=2.5, vira=-0.5)]))),
    # ---- 24 horas: livres
    plano(149.65, 152.6, 'corredor', [(2.0, -4.6, 2.4), (-1.6, -2.6, 3.6)], [(-7.6, -0.2, 4.0), (-9.6, 0.0, 3.9)], (19, 23), (6, -4), 900, 1, clima='noite_c', acao=porta_cai, soco=[(151.1, 0.12)], nome='a porta saiu',
          quem=dict(kromo=ator((-10.6, -1.6, FX - 0.1), cara=[(0, 'bravo'), (151.0, 'uau')], gestos=[g(149, ombro_d=1.4, ombro_e=1.4, tronco=0.2), g(150.2, ombro_d=1.5, ombro_e=1.5, tronco=0.35), g(151.1, ombro_d=0.5, ombro_e=0.5, tronco=-0.05)]), ana=ator((-10.6, 1.6, FX - 0.15), cara=[(0, 'bravo'), (151.0, 'orgulho')], gestos=[g(149, ombro_d=1.4, ombro_e=1.4, tronco=0.2), g(150.2, ombro_d=1.5, ombro_e=1.5, tronco=0.35), g(151.1, abre_d=0.6, abre_e=0.6)]))),
    plano(152.6, 155.65, 'corredor', [(1.8, -8.4, 2.0), (0.6, -7.2, 2.9)], [(-2.2, -0.6, 4.3), (-1.1, -0.8, 4.7)], (18, 19), (-7, 5), 330, 1, clima='noite_c', soco=[(153.55, 0.07), (154.9, 0.08)], nome='livres',
          quem=dict(kromo=ator(trilha=[(152.4, -6.6, -1.4, 0.9), (153.8, -2.9, -1.6, 0.3), (156, -2.9, -1.6, 0.25)], cara=[(0, 'empolgado'), (154.7, 'riso')], gestos=[g(152), g(154.0, tronco=0.2), g(154.45, ombro_d=3.0, ombro_e=3.0)], pulos=[(154.55, 0.5, 1.5), (155.1, 0.45, 1.0)]), ana=ator(trilha=[(152.4, -5.4, 0.6, 0.9), (153.9, 0.7, -1.0, -0.1), (156, 0.7, -1.0, -0.15)], cara=[(0, 'riso'), (154.6, 'empolgado')], gestos=[g(152), g(154.1, tronco=0.2), g(154.55, ombro_d=3.0, ombro_e=3.0)], pulos=[(154.65, 0.5, 1.5), (155.2, 0.45, 1.0)]))),
    plano(155.65, 158.1, 'cantina', [(2.8, -7.4, 4.4), (3.0, -5.8, 4.7)], [(3.0, 3.0, 3.9), (3.1, 3.0, 3.9)], (20, 22), (5, -3), 230, 1, clima='noite_i', acao=vapor, soco=[(156.5, 0.07)], nome='pao de queijo',
          quem=dict(kromo=ator((0.2, 1.6, 0.55), cara=[(0, 'uau'), (156.6, 'empolgado')], gestos=[g(155, tronco=0.1, vira=0.35), g(156.6, ombro_d=0.9, ombro_e=0.9, tronco=0.22, vira=0.35)], pulos=[(156.7, 0.3, 0.3)]), ana=ator((5.9, 1.6, -0.55), cara=[(0, 'empolgado'), (157.2, 'riso')], gestos=[g(155, tronco=0.1, vira=-0.35), g(156.8, ombro_d=0.9, ombro_e=0.9, tronco=0.2, vira=-0.35)], pulos=[(156.85, 0.3, 0.3)]))),
    plano(158.1, 160.4, 'corredor', [(3.2, -8.8, 1.7), (1.6, -8.0, 2.6)], [(2.2, 0.6, 3.9), (2.2, 0.6, 4.2)], (18, 20), (8, -6), 360, 'cima', clima='noite_c', segue='kromo', nome='corrida de meia',
          quem=dict(kromo=ator(trilha=[(157.6, -2.2, 30, 0), (160.8, -2.2, -14, 0)], passo=0.15, cara=[(0, 'grito2'), (159.3, 'riso')], gestos=[g(157, abre_d=1.5, abre_e=1.5, tronco=-0.12, quadril_d=0.25, quadril_e=-0.25, lado=0.1), g(158.9, abre_d=1.2, abre_e=1.7, tronco=-0.16, quadril_d=0.25, quadril_e=-0.25, lado=-0.14), g(159.6, abre_d=1.7, abre_e=1.2, tronco=-0.1, quadril_d=0.25, quadril_e=-0.25, lado=0.12)]),
                    ana=ator(trilha=[(157.6, 2.3, 31.5, 0), (160.8, 2.3, -12.6, 0)], passo=0.15, cara=[(0, 'riso'), (159.2, 'empolgado')], gestos=[g(157, abre_d=1.3, abre_e=1.3, tronco=-0.1, quadril_d=-0.25, quadril_e=0.25, lado=-0.1), g(158.8, abre_d=1.7, abre_e=1.1, tronco=-0.15, quadril_d=-0.25, quadril_e=0.25, lado=0.14), g(159.7, abre_d=1.1, abre_e=1.7, quadril_d=-0.25, quadril_e=0.25, lado=-0.1)]))),
    # ---- a quadra, à noite
    plano(160.4, 162.5, 'quadra', [(0.6, -7.6, 15.0), (0.1, -2.6, 9.4)], [(0.0, 1.4, 0.4), (0.0, 2.4, 0.5)], (19, 22), (-14, 4), 420, 'cima', clima='noite', nome='estrelas',
          quem=dict(kromo=ator((-2.2, -1.2, 0.08), deita=-math.pi / 2, z=0.56, cara=[(0, 'uau'), (162.6, 'simpatico')], gestos=[g(160, abre_d=0.5, abre_e=0.35), g(162.4, abre_d=0.6, abre_e=0.45)]), ana=ator((1.9, -1.2, -0.08), deita=-math.pi / 2, z=0.45, cara=[(0, 'uau'), (162.8, 'simpatico')], gestos=[g(160, abre_d=0.35, abre_e=0.5), g(162.4, abre_d=0.45, abre_e=0.6)]))),
    plano(162.5, 164.15, 'quadra', [(0, -4, 1.0), (0, -4, 1.2)], [(-10, 60, 62), (14, 80, 66)], (26, 24), (-5, 5), 0, 1, clima='noite', nome='o ceu', quem={}),
    plano(164.15, 167.55, 'quadra', [(0.4, 0.6, 5.4), (1.0, 1.4, 4.4)], [(1.7, 3.2, 0.8), (1.75, 3.3, 0.8)], (24, 32), (5, -4), 190, 1, clima='noite', nome='olhar pro muro',
          quem=dict(ana=ator((1.9, -1.2, -0.08), deita=-math.pi / 2, z=0.45, cara=[(0, 'simpatico'), (166.6, 'vergonha')], fala=(164.9, 167.1), gestos=[g(164, vira=0.1), g(165.2, vira=-0.45), g(166.8, vira=-0.1)]), kromo=ator((-2.2, -1.2, 0.08), deita=-math.pi / 2, z=0.56, cara=[(0, 'uau')], gestos=[g(164, vira=0.5)]))),
    plano(167.55, 170.1, 'quadra', [(-0.6, 0.6, 5.2), (-1.2, 1.4, 4.4)], [(-2.0, 3.2, 0.9), (-2.05, 3.3, 0.9)], (24, 31), (-5, 4), 190, 1, clima='noite', nome='eu olhava',
          quem=dict(kromo=ator((-2.2, -1.2, 0.08), deita=-math.pi / 2, z=0.56, cara=[(0, 'simpatico'), (168.5, 'apaixonado')], fala=(167.7, 169.55), gestos=[g(167, vira=0.45), g(168.7, vira=0.1)]), ana=ator((1.9, -1.2, -0.08), deita=-math.pi / 2, z=0.45, cara=[(0, 'simpatico')], gestos=[g(167, vira=-0.5)]))),
    # ---- segunda, seis da manhã
    plano(170.1, 175.75, 'portao', [(6.4, -20.5, 2.6), (2.6, -19.0, 3.4)], [(-7.0, -8.0, 3.2), (-1.4, -6.5, 3.6)], (20, 23), (-5, 3), 200, 1, clima='manha', acao=chega_carro, soco=[(174.15, 0.08)], nome='o carro', quem={}),
    plano(175.75, 179.2, 'corredor', [(0.6, -6.0, 3.0), (-0.6, -5.0, 3.6)], [(-4.4, 0.4, 4.1), (-4.4, 0.2, 4.2)], (20, 24), (7, -4), 300, 1, clima='manha_c', soco=[(177.1, 0.06), (178.5, 0.09)], nome='frito',
          quem=dict(kromo=ator((-5.6, -0.6, 0.75), cara=[(0, 'panico'), (178.4, 'grito2')], gestos=[g(175, ombro_d=0.6, ombro_e=0.6), g(176.7, vira=-0.8, ombro_e=1.3), g(177.7, vira=0.1, ombro_d=0.8, ombro_e=0.8), g(178.4, ombro_d=2.3, ombro_e=0.3, tronco=-0.1)], treme=0.03), ana=ator((-2.2, 0.8, 0.2), cara=[(0, 'choque'), (177.4, 'panico')], gestos=[g(175, ombro_e=0.9), g(176.8, vira=-0.7), g(177.8, ombro_d=0.3, ombro_e=1.6, abre_e=0.2, vira=0)], treme=0.03))),
    plano(179.2, 182.65, 'corredor', [(-3.4, -6.8, 2.2), (-1.6, -5.4, 2.8)], [(5.2, 0.0, 4.0), (6.2, 0.0, 4.1)], (20, 23), (-6, 4), 320, 1, clima='manha_c', acao=abre_prof, nome='abre a sala',
          quem=dict(gervasio=ator(trilha=[(178.8, -0.4, 0.6, FX), (181.0, 4.3, 0.3, FX), (183, 4.3, 0.3, FX)], cara=[(0, 'cantarola'), (182.0, 'choque')], gestos=[g(178, tomba=0.1), g(180, tomba=-0.1), g(181.2, ombro_d=1.4, vira=-0.4), g(182.0, ombro_d=2.0, ombro_e=2.0, tronco=-0.15, vira=-0.5)]))),
    plano(182.65, 185.65, 'corredor', [(0.8, -17.0, 3.0), (0.4, -18.5, 4.4)], [(1.5, -2.0, 4.6), (0.4, -2.0, 4.8)], (19, 21), (5, -5), 130, 1, clima='manha_c', acao=cascata, soco=[(183.1, 0.08)], treme=0.002, nome='cascata',
          quem=dict(gervasio=ator(trilha=[(182, 3.4, -0.6, 0.2), (185.6, 1.2, -5.0, 0.1)], cara=[(0, 'grito')], gestos=[g(182, ombro_d=2.5, ombro_e=2.5, abre_d=0.4, abre_e=0.4), g(184, ombro_d=2.3, ombro_e=2.6, abre_d=0.6, abre_e=0.2)], treme=0.05))),
    plano(185.65, 190.1, 'corredor', [(2.8, -9.4, 1.7), (1.6, -8.8, 2.4)], [(2.2, 0.6, 3.8), (2.2, 0.6, 4.2)], (18, 20), (-8, 6), 360, 1, clima='manha_c', acao=cascata, segue='kromo', soco=[(187.0, 0.06)], nome='escorrega',
          quem=dict(kromo=ator(trilha=[(185.0, -2.2, 14, 0), (190.6, -2.2, -23, 0)], passo=0.15, cara=[(0, 'panico'), (187.0, 'empolgado')], gestos=[g(185, abre_d=1.4, abre_e=1.4, tronco=0.22, quadril_d=0.5, quadril_e=-0.3), g(187.3, abre_d=1.7, abre_e=1.1, tronco=0.28, quadril_d=0.5, quadril_e=-0.3, lado=0.14), g(188.8, abre_d=1.1, abre_e=1.7, tronco=0.2, quadril_d=0.5, quadril_e=-0.3, lado=-0.12)]),
                    ana=ator(trilha=[(185.0, 2.3, 15.4, 0), (190.6, 2.3, -21.6, 0)], passo=0.15, cara=[(0, 'riso')], gestos=[g(185, abre_d=1.3, abre_e=1.5, tronco=0.2, quadril_d=-0.3, quadril_e=0.5), g(187.2, abre_d=1.1, abre_e=1.7, tronco=0.26, quadril_d=-0.3, quadril_e=0.5, lado=-0.14), g(188.9, abre_d=1.6, abre_e=1.2, tronco=0.2, quadril_d=-0.3, quadril_e=0.5, lado=0.1)]))),
    plano(190.1, 194.5, 'portao', [(0.8, -14.0, 2.6), (0.2, -11.6, 3.6)], [(0, -3.4, 3.9), (0, -3.4, 4.2)], (20, 23), (4, -2), 300, 1, clima='manha', soco=[(192.6, 0.06)], nome='na fila',
          quem=dict(kromo=ator(trilha=[(189.6, -8.5, -3.8, FX), (191.7, -2.0, -4.2, 0.3), (195, -2.0, -4.2, 0.1)], cara=[(0, 'panico'), (192.4, 'cantarola')], olha=[(192.6, 50, -20), (193.6, -50, -20)], gestos=[g(189), g(192.0, tronco=-0.08), g(192.8, vira=0.4, cab=-0.12, tomba=0.1), g(193.7, vira=-0.35, cab=-0.12, tomba=-0.1)]),
                    ana=ator(trilha=[(189.6, -5.2, -3.4, FX), (191.6, 1.7, -4.2, 0.1), (195, 1.7, -4.2, -0.1)], cara=[(0, 'riso'), (192.4, 'cantarola')], olha=[(192.6, -50, -20), (193.6, 50, -20)], gestos=[g(189), g(192.0, tronco=-0.08), g(192.9, vira=-0.4, cab=-0.12, tomba=-0.1), g(193.8, vira=0.35, cab=-0.12, tomba=0.1)]),
                    aluno1=ator((-6.2, -0.6, 0.35), cara=[(0, 'neutro')], gestos=[g(189, vira=0.2), g(192, vira=0.6)]), aluno2=ator((5.6, -1.0, -0.3), cara=[(0, 'simpatico')], gestos=[g(189, vira=-0.2), g(192.2, vira=-0.6)]),
                    aluno3=ator((0.1, 2.4, 0.05), cara=[(0, 'desconfiado')], gestos=[g(189, tomba=0.1), g(193, tomba=-0.1)]), aluno4=ator((4.0, 3.6, -0.1), cara=[(0, 'neutro')], gestos=[g(189, vira=0.3)]))),
    plano(194.5, 200.65, 'corredor', [(1.2, -13.4, 3.0), (0.2, -10.2, 4.0)], [(0, -4.0, 3.9), (0, -4.0, 4.5)], (20, 27), (-5, 3), 300, 1, clima='manha_c', acao=coberto, soco=[(197.45, 0.06), (199.1, 0.07)], nome='foi fantasma',
          quem=dict(gervasio=ator((0, -4.0, 0.05), cara=[(0, 'tonto'), (197.3, 'choque'), (198.8, 'desconfiado')], fala=(197.4, 200.45), gestos=[g(194, tomba=0.15), g(196, tomba=-0.15), g(197.4, ombro_d=1.7, abre_d=0.2, vira=0.1), g(198.9, ombro_d=0.5, ombro_e=0.5, abre_d=0.9, abre_e=0.9, tomba=0.12)]))),
    # ---- o fim: dormir, o placar e "Normal."
    plano(200.65, 203.75, 'sala_aula', [(0.8, -11.0, 5.4), (0.0, -9.2, 4.4)], [(0, -1.6, 3.2), (0, -1.8, 3.2)], (20, 24), (5, -2), 300, 1, clima='dentro', nome='dormiu',
          quem=dict(kromo=ator((-1.9, -1.75, 0.05), z=-0.35, cara=[(0, 'dorme')], gestos=[s(200, ombro_d=1.1, ombro_e=1.1, tronco=0.32, cab=0.3, tomba=0.35), s(202.2, ombro_d=1.1, ombro_e=1.1, tronco=0.36, cab=0.3, tomba=0.35)]), ana=ator((1.9, -1.75, -0.05), z=-0.35, cara=[(0, 'dorme')], gestos=[s(200, ombro_d=1.1, ombro_e=1.1, tronco=0.32, cab=0.3, tomba=-0.35), s(202.5, ombro_d=1.1, ombro_e=1.1, tronco=0.28, cab=0.3, tomba=-0.35)]),
                    aluno1=ator((-5.6, 3.85, 0.2), z=-0.35, cara=[(0, 'desconfiado')], gestos=[s(200, vira=0.5), s(202, vira=0.3)]), aluno2=ator((-1.9, 3.85, 0), z=-0.35, cara=[(0, 'riso')], gestos=[s(200, ombro_d=1.2, vira=0.2)]), aluno3=ator((1.9, 3.85, 0), z=-0.35, cara=[(0, 'choque')], gestos=[s(200, vira=-0.2), s(202, vira=0.2)]), aluno4=ator((5.6, 3.85, -0.2), z=-0.35, cara=[(0, 'riso')], gestos=[s(200, vira=-0.5, ombro_e=1.2)]))),
    plano(203.75, 206.8, 'rua', [(-9.4, -10.4, 2.4), (-5.0, -10.6, 3.2)], [(-5.6, -2.6, 3.9), (-1.2, -2.6, 4.0)], (21, 23), (-4, 3), 330, 1, clima='tarde', nome='na volta',
          quem=dict(kromo=ator(trilha=[(203.2, -8.6, -2.0, FX - 0.65), (207.0, -2.2, -2.0, FX - 0.65)], passo=0.7, cara=[(0, 'simpatico')], olha=[(204.6, 60, 0), (205.5, 0, 0)], gestos=[g(203, cab=0.08), g(204.6, vira=-0.2), g(205.7, vira=-0.5, cab=0.1)]), ana=ator(trilha=[(203.2, -5.4, -3.6, FX - 0.65), (207.0, 1.0, -3.6, FX - 0.65)], passo=0.7, cara=[(0, 'simpatico')], olha=[(204.9, -60, 0), (205.8, 0, 0)], gestos=[g(203, cab=0.08), g(205.0, vira=-0.9), g(206.0, vira=-0.3, cab=0.1)]))),
    plano(206.8, 212.3, 'rua', [(5.2, -10.6, 3.0), (1.2, -10.8, 3.0)], [(0.0, 0, 2.6), (-0.9, 0, 2.6)], (21, 22), (5, -3), 320, 1, clima='tarde', acao=placar_muda, soco=[(208.8, 0.10), (210.15, 0.06), (211.35, 0.06)], nome='pinta o placar',
          quem=dict(ana=ator((1.9, -1.9, FR - 0.5), cara=[(0, 'travesso'), (209.2, 'orgulho')], gestos=[g(206, ombro_d=1.2, vira=0.4), g(207.4, ombro_d=1.6, vira=0.3), g(207.9, ombro_d=1.2, vira=0.3), g(208.4, ombro_d=1.6, vira=0.3), g(208.9, ombro_d=0.4, vira=0.9)]), kromo=ator((-3.4, -2.2, 0.8), cara=[(0, 'desconfiado'), (208.9, 'uau'), (210.4, 'apaixonado')], gestos=[g(206, vira=0.5), g(208.9, vira=0.3, ombro_d=1.0, ombro_e=1.0)]))),
    plano(212.3, 213.5, 'rua', [(0.4, -10.4, 3.2), (0.1, -9.8, 3.8)], [(0, -2.4, 4.0), (0, -2.4, 4.1)], (22, 24), (-4, 0), 300, 1, clima='tarde', soco=[(212.45, 0.09)], nome='empate',
          quem=dict(kromo=ator((-1.9, -2.4, 0.2), cara=[(0, 'orgulho')], gestos=[g(212, ombro_e=1.2), g(212.5, ombro_e=2.5, abre_e=0.1)]), ana=ator((1.7, -2.4, -0.2), cara=[(0, 'riso')], gestos=[g(212, ombro_d=1.2), g(212.5, ombro_d=2.5, abre_d=0.1)]))),
    plano(213.5, 217.65, 'rua', [(-4.6, -9.4, 3.2), (-5.6, -8.6, 3.9)], [(-8.2, -1.0, 4.0), (-8.1, -1.0, 4.2)], (21, 25), (4, -3), 310, 1, clima='tarde', soco=[(216.2, 0.06)], nome='mae do kromo',
          quem=dict(mae_kromo=ator((-6.9, -1.3, -0.2), cara=[(0, 'simpatico'), (215.9, 'desconfiado')], fala=(216.05, 217.5), gestos=[g(213, abre_e=0.5), g(215.0, vira=-0.5, tomba=0.12), g(216.2, ombro_d=0.9, vira=-0.5, tomba=-0.1)]), kromo=ator((-9.9, -2.2, 0.75), cara=[(0, 'neutro'), (216.4, 'panico')], gestos=[g(213, vira=0.3), g(216.4, vira=0.0, tronco=-0.08)]))),
    plano(217.65, 220.5, 'rua', [(4.6, -9.4, 3.2), (5.6, -8.6, 3.9)], [(8.2, -1.0, 4.0), (8.1, -1.0, 4.2)], (21, 25), (-4, 3), 310, 1, clima='tarde', nome='mae da ana',
          quem=dict(mae_ana=ator((6.9, -1.3, 0.2), cara=[(0, 'desconfiado')], gestos=[g(217, abre_d=0.5), g(218.4, vira=0.5, tomba=-0.12), g(219.3, ombro_e=0.9, vira=0.5, tomba=0.1)]), ana=ator((9.9, -2.2, -0.7), cara=[(0, 'neutro'), (219.2, 'panico')], gestos=[g(217, vira=-0.3), g(219.2, vira=0.0, tronco=-0.08)]))),
    plano(220.5, 222.45, 'rua', [(0.0, -13.4, 4.2), (0.0, -11.2, 4.4)], [(0, -2.0, 3.6), (0, -2.0, 3.9)], (19, 20), (0, 0), 360, 1, clima='tarde', nome='juntos no fim',
          quem=dict(kromo=ator((-3.6, -2.4, 0.5), cara=[(0, 'psiu')], gestos=[g(220, vira=0.5), g(221.5, vira=0.55, cab=0.05)]), ana=ator((3.4, -2.4, -0.5), cara=[(0, 'psiu')], gestos=[g(220, vira=-0.5), g(221.6, vira=-0.55, cab=0.05)]), mae_kromo=ator((-7.0, -1.2, 0.4), cara=[(0, 'desconfiado')], gestos=[g(220, vira=0.4)]), mae_ana=ator((7.0, -1.2, -0.4), cara=[(0, 'desconfiado')], gestos=[g(220, vira=-0.4)]))),
    plano(222.45, 226.4, 'rua', [(0.0, -9.6, 3.6), (0.0, -8.6, 4.1)], [(-0.1, -2.6, 4.2), (-0.1, -2.6, 4.35)], (21, 24), (-3, 0), 300, 1, clima='tarde', curva='bate', soco=[(222.55, 0.07)], nome='normal',
          quem=dict(kromo=ator((-1.85, -2.6, 0.15), cara=[(0, 'orgulho'), (223.2, 'travesso')], fala=(222.45, 223.05), gestos=[g(222, abre_d=0.2, abre_e=0.2), g(223.2, vira=0.35, tomba=0.12), g(224.6, vira=0.1, tomba=-0.1), g(225.4, vira=0.35, tomba=0.1)]), ana=ator((1.6, -2.6, -0.15), cara=[(0, 'simpatico'), (223.2, 'travesso')], fala=(222.45, 223.05), gestos=[g(222, abre_d=0.2, abre_e=0.2), g(223.2, vira=-0.35, tomba=-0.12)]))),
]
MOSTRA = {'tres da manha': ['lanterna'], 'batidas': ['lanterna'], 'abraco': ['lanterna'], 'eu sabia': ['lanterna'], 'mais fino': ['lanterna'], 'parou de brigar': ['lanterna'], 'ombro': ['lanterna'], 'sem mexer': ['lanterna'],
          'bolacha': ['lanche'], 'achou o caderno': ['caderno'], 'desenhos': ['caderno_ab'], 'na fila': ['mochila_k', 'mochila_a'], 'na volta': ['mochila_k', 'mochila_a'], 'pinta o placar': ['mochila_k', 'mochila_a'], 'empate': ['mochila_k', 'mochila_a'], 'mae do kromo': ['mochila_k'], 'mae da ana': ['mochila_a'],
          'juntos no fim': ['mochila_k', 'mochila_a'], 'normal': ['mochila_k', 'mochila_a']}
PORTA = {'a porta saiu': None, 'presos': None, 'olhos': None, 'livres': 'caida', 'corrida de meia': 'caida', 'frito': 'sumiu', 'abre a sala': 'sumiu', 'cascata': 'sumiu', 'escorrega': 'sumiu', 'foi fantasma': 'sumiu'}


def _filhos(o):
    return [o, *o.children_recursive]


def mostra(J, meus):
    import bpy
    H1.mostra(J, meus)
    grupos = {}

    def novo(nome, fz):
        antes = set(bpy.data.objects)
        fz()
        grupos[nome] = [o for o in bpy.data.objects if o not in antes]
    if 'lanche' in O:
        grupos['lanche'] = O['lanche']
        grupos['lanterna'] = _filhos(bpy.data.objects['lanterna'])
        novo('caderno_ab', L2.caderno_aberto)
        if 'ana' in J:
            novo('caderno', lambda: Lg.caderno(J['ana']))
    for n, cor in (('kromo', '#2a2d3a'), ('ana', '#8a4fc8')):
        if n in J and any(p['lugar'] in ('portao', 'rua') for p in meus):
            novo('mochila_' + n[0], lambda: L2.mochila(J[n], cor))
    if 'porta_dentro' in O:
        bpy.context.view_layer.update()
        frente = [o for o in bpy.data.objects if o.type == 'MESH' and o.matrix_world.translation.x > -8.75 and o.matrix_world.translation.x < 50 and o.dimensions.x < 2]
        gente = {o for j in J.values() for o in _filhos(j['raiz'])}
        frente = [o for o in frente if o not in gente]
        print('NAFRENTE', [(o.name, [round(c, 1) for c in o.matrix_world.translation]) for o in bpy.data.objects if o.type == 'MESH' and -11.5 < o.matrix_world.translation.x < -8.8 and o not in gente])
        for p in meus:
            for o in frente:
                o.hide_render = p['dentro']
                chave(o, 'hide_render', p['f'][0])
    if 'carro' in O:
        for p in meus:
            if p['nome'] != 'o carro':
                for o in (O['carro'], *O['fumaca']):
                    poe(o, (500, 500, 0), p['f'][0])
    for nome, objs in grupos.items():
        for p in meus:
            for o in objs:
                o.hide_render = nome not in MOSTRA.get(p['nome'], [])
                chave(o, 'hide_render', p['f'][0])
    for p in meus:
        f = p['f'][0]
        if 'turbinho' in O:
            est = PORTA.get(p['nome'], 'fechada')
            if est is not None:
                poe(O['dobradica'], {'fechada': (-8.0, 2.25, 0), 'caida': (-7.7, 2.25, 0.12), 'sumiu': (-8, 2.25, -60)}[est], f, (0, math.pi / 2 if est == 'caida' else 0, 0))
            elif p['nome'] != 'a porta saiu':
                poe(O['dobradica'], (-8.0, 2.25, 0), f)
            if p['nome'] != 'turbinho':
                poe(O['turbinho'], (500, 500, 0), f)
            if p['nome'] not in ('abre a sala',):
                poe(O['porta_prof'], (7.9, 2.1, 0), f, (0, 0, math.radians(95 if p['nome'] in ('cascata', 'escorrega', 'foi fantasma') else 0)))
            if p['nome'] not in ('abre a sala', 'cascata', 'escorrega', 'foi fantasma'):
                for o in O['cascata']:
                    poe(o, (500, 500, 0), f)
            if p['nome'] != 'foi fantasma':
                for o in O['cobre']:
                    poe(o, (500, 500, 0), f)
        if 'porta_dentro' in O and p['nome'] != 'bola':
            poe(O['bola_cai'], (500, 500, 0), f)


# a parede da porta some quando a câmera olha para dentro: ela recua e os dois cabem na tela em pé
PERTO = ('desenhos', 'ela viu', 'vermelha', 'sem mexer', 'nao abre', 'achou o caderno', 'bolacha', 'envergonhados', 'kromo vermelho', 'ana vermelha')
TUDO = [*HISTORIA[:3], *H1.HISTORIA[2:], *HISTORIA[3:]]                # a abertura antiga (corredor) saiu
for _p in TUDO:
    _p['dentro'] = _p['lugar'] == 'armario' and _p['cam'][0].x > _p['mira'][0].x
    if _p['dentro'] and _p['nome'] not in PERTO:
        for _v in _p['cam']:
            _v.x += 2.5 if len(_p['quem']) == 2 and _p['nome'] not in ('bola', 'eu sabia', 'mais fino') else 1.5
    elif _p['nome'] in ('bolacha', 'nao abre'):
        for _v in _p['cam']:
            _v.x += 0.9


if __name__ == '__main__':
    Lg.LUGARES['mostra'] = mostra
    M.roda(TUDO, Lg.LUGARES)
