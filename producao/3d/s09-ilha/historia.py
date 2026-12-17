"""O Short S09, "NÃO DURMA NESSA ILHA", em 3D: os planos, em segundos da narração 01-kromo-3d.

Uso: blender -b --python historia.py -- SAIDA --lugar lago|ilha|praca|padaria|vidas|portao [--tempos 5.6,8.2] [--res 720x1280] (ver ../s04-armario/motor.py)
"""
import math
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import gente as G  # noqa: E402
import lugares_ilha as Li  # noqa: E402
import motor as M  # noqa: E402
import objetos as Ob  # noqa: E402
from lugares_ilha import CAMA, CAMPO, ESCOLA, GRUPOS, ILHA, LUA, PALCO, PARQUE, PRAIA, QUINTAL  # noqa: E402
from motor import FR, FX, W, ator, chave, plano  # noqa: E402

M.VOZ = os.path.join(M.RAIZ, 'roteiros', 's09-ilha-dos-sonhos', 'narracao', '01-kromo-3d', 'narracao.mp3')
O, suave = G.OBJ, M.cs.suave
SENTA = dict(quadril_d=1.45, quadril_e=1.45)
FORA = (500, 500, -50)


def g(t, **k):
    return (t, k)


def s(t, **k):
    return (t, {**SENTA, **k})


def poe(o, pos, f, giro=None, esc=None):
    o.location = pos
    chave(o, 'location', f)
    if giro is not None:
        o.rotation_euler = giro
        chave(o, 'rotation_euler', f)
    if esc is not None:
        o.scale = (max(0.001, esc),) * 3
        chave(o, 'scale', f)


def elastico(u):
    return max(0.0, G.rv.elastico(min(1.0, u), 2.2)) if u > 0 else 0.0


def junto(*fs):
    return lambda ctx, f, t: [x(ctx, f, t) for x in fs]


# ---------------------------------------------------------------- o que se mexe

def lugar_no_barco(tr, lado, y=0.55):
    """O caminho de quem vai sentado no pedalinho. lado = -1 (direita dele) ou 1."""
    out = []
    for t, x, yy, a in tr:
        dx, dy = 1.15 * lado, y
        out.append((t, x + dx * math.cos(a) - dy * math.sin(a), yy + dx * math.sin(a) + dy * math.cos(a), a))
    return out


def barco(tr, quem=(), pedala=0.0, ronca=False, base=-0.7):
    """O pedalinho segue o caminho, balança na água e leva junto quem está sentado."""
    def fz(ctx, f, t):
        x, y, a = M.cs.trilha(t, tr)
        b = 0.10 * math.sin(t * 2.7) + 0.04 * math.sin(t * 5.1)
        poe(O['cisne'], (x, y, base + b), f, (0.025 * math.sin(t * 2.2), 0.03 * math.sin(t * 1.9 + 1), a))
        if ronca:
            o = O['cisne_cabeca']
            poe(o, (0, -3.8, 1.6), f, (0.16 + 0.10 * math.sin(t * 5.2), 0.05 * math.sin(t * 2.6), 0))
        for n in quem:
            J = ctx['J'][n]
            J['raiz'].location.z = QUADRIL[n] + b
            p = M.cs.trilha(t, lugar_no_barco(tr, LADO[n]))
            J['raiz'].location.x, J['raiz'].location.y = p[0], p[1]
            chave(J['raiz'], 'location', f)
            if pedala:
                for k, l in enumerate('de'):
                    J['quadril_' + l].rotation_euler.x = -(1.36 + 0.26 * math.sin(t * pedala + math.pi * k))
                    chave(J['quadril_' + l], 'rotation_euler', f)
    return fz


QUADRIL = {'kromo': -0.37, 'tito': -0.27, 'zeca': -0.37, 'marcao': -0.57}
LADO = {'kromo': -1, 'tito': 1, 'zeca': -1, 'marcao': 1}


def respinga(x, y, t0, z=-0.6):
    def fz(ctx, f, t):
        for k, o in enumerate(O['respingo']):
            r = random.Random(k)
            u = t - t0
            a, v = r.uniform(0, 6.28), r.uniform(1.5, 5.0)
            zz = z + r.uniform(5, 11) * u - 13 * u * u
            poe(o, (x + (2.6 + v * u) * math.cos(a), y + (3.2 + v * u) * math.sin(a), zz) if u > 0 and zz > z - 0.4 else FORA, f)
    return fz


def jatos(*olhos):
    """Choro de desenho: dois jatos de lágrima por pessoa. olhos = [(x, y, z do rosto, giro, quando começa)]."""
    def fz(ctx, f, t):
        n = len(O['gotas']) // (2 * len(olhos))
        i = 0
        for x, y, z, a, t0 in olhos:
            for l in (-1, 1):
                for k in range(n):
                    o = O['gotas'][i]
                    i += 1
                    u = ((t - t0) * 1.25 + k / n) % 1.0
                    if t - t0 < u / 1.25:
                        poe(o, FORA, f)
                        continue
                    lx, ly = l * (0.44 + 2.0 * u), -0.60 - 0.9 * u
                    poe(o, (x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a), z + 0.02 + 1.9 * u - 5.2 * u * u), f, esc=0.34 + 0.60 * u)
    return fz


def rabo(nome, vel=20, amp=0.6):
    def fz(ctx, f, t):
        o = O['rabo_' + nome]
        o.rotation_euler = (0, 0, amp * math.sin(t * vel))
        chave(o, 'rotation_euler', f)
    return fz


def gira_rosquinha(nome, pos, v=1.4, esc=1.0, a0=0.0):
    def fz(ctx, f, t):
        poe(O[nome], (pos[0], pos[1], pos[2] + 0.07 * math.sin(t * 3)), f, (0, 0, a0 + 0.5 * math.sin(t * v)), esc)
    return fz


def bolhas(x, y, z, raio=3.2, cresce=0.0, v=0.5):
    """As vidas em bolhas, numa roda em volta dele (de pé, atrás do rosto, para não tapar ninguém)."""
    def fz(ctx, f, t):
        for k, o in enumerate(O['bolhas']):
            a = 2 * math.pi * k / 12 + t * v
            r = raio + 0.5 * math.sin(k * 1.7)
            e = 0.85 + 0.2 * math.sin(k * 3.3)
            e *= elastico((t - cresce - 0.07 * k) / 0.35) if cresce else 1
            poe(o, (x + r * math.cos(a), y + 0.9 + 0.5 * math.sin(k * 2.3), z - 0.3 + r * 1.15 * math.sin(a)), f, (0, 0, 0.5 * math.sin(t + k)), e)
    return fz


def cheiro(x0, y0, z0, x1, y1, z1):
    """Fios dourados de cheiro que vêm até o nariz dele."""
    def fz(ctx, f, t):
        n = len(O['cheiro'])
        for k, o in enumerate(O['cheiro']):
            u = (t * 0.42 + k / n) % 1.0
            onda = math.sin(u * 9 + t * 2) * (1 - u) * 0.8 + 0.25 * (k % 2)
            poe(o, (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, z0 + (z1 - z0) * u + onda), f, esc=0.5 + 0.9 * math.sin(math.pi * u))
    return fz


def nuvem_do_pao(x, y, z, t0):
    def fz(ctx, f, t):
        poe(O['nuvem_pao'], (x, y, z + 0.15 * math.sin(t * 2)), f, (0, 0, 0.12 * math.sin(t * 1.3)), 1.15 * elastico((t - t0) / 0.45))
    return fz


def nuvens_atras(y0, v, t0):
    """As nuvens de sonho descem e correm atrás dos dois."""
    def fz(ctx, f, t):
        for k, o in enumerate(O['nuvens']):
            x = (-5.5, 5.8, 0.4, -10, 10, -2.5)[k]
            poe(o, (x + 0.7 * math.sin(t * 3 + k), y0 - v * (t - t0) + (3, 4, 7, 5, 6, 10)[k], (5.2, 5.6, 8.5, 8, 7.6, 11)[k] + 0.5 * math.sin(t * 5 + k)), f, esc=0.9 + 0.08 * math.sin(t * 9 + k))
    return fz


def rede_aparece(t0):
    def fz(ctx, f, t):
        e = elastico((t - t0) / 0.40)
        o = O['rede2']
        o.location, o.scale = (0, 0, 3.2 - 0.6 * (1 - min(1, e))), (max(0.001, e), max(0.001, e), max(0.001, e))
        chave(o, 'location', f)
        chave(o, 'scale', f)
    return fz


def mobile(x, y, z, t0):
    def fz(ctx, f, t):
        poe(O['mobile'], (x, y, z + 5 * (1 - suave((t - t0) / 0.5)) + 0.1 * math.sin(t * 2)), f, (0.06 * math.sin(t * 2), 0.06 * math.cos(t * 2), t * 1.7))
    return fz


def chuva_travesseiros(t0):
    """Os travesseiros voam por trás deles em direção à câmera, por cima e dos lados."""
    def fz(ctx, f, t):
        for k, o in enumerate(O['trav']):
            r = random.Random(k * 3 + 1)
            u = (t - t0 - 0.055 * k) / 0.95
            if not 0 < u < 1:
                poe(o, FORA, f)
                continue
            l = -1 if k % 2 else 1
            x = l * r.uniform(1.4, 4.6) if k % 4 else l * r.uniform(0.2, 1.2)
            z = r.uniform(1.8, 6.2) if k % 4 else r.uniform(6.0, 7.2)
            poe(o, (x * (0.5 + 0.6 * u), 16 - 24 * u, z + 1.8 * math.sin(math.pi * u) - 0.8), f, (t * 7 + k, t * 5, k), 1.2)
    return fz


def rolo_cai(x, y, t0, z0=3.0):
    """O rolo escapa da mão, bate no chão em t0, quica e rola."""
    def fz(ctx, f, t):
        u = t - t0
        if u < 0:
            z = min(z0, 0.30 + 0.5 * 34 * u * u)
            p, gi = (x, y, z), (0.5 * min(1, -u * 3), -u * 2.0, 0.35)
        else:
            z = 0.30 + abs(math.sin(u * 8.5)) * 0.85 * math.exp(-u * 4.2)
            p, gi = (x - 1.5 * (1 - math.exp(-1.9 * u)), y, z), (0.35 * math.exp(-u * 5) * math.sin(u * 17), -3.4 * (1 - math.exp(-1.9 * u)), 0.35 + 0.3 * u)
        poe(O['rolo_cai'], p, f, gi)
    return fz


def confete(lista, x, y, z=11, larg=7, t0=0.0):
    def fz(ctx, f, t):
        for k, o in enumerate(O[lista]):
            r = random.Random(k + 5)
            u = (t - t0) * r.uniform(1.8, 3.2) + r.uniform(0, 9)
            poe(o, (x + r.uniform(-larg, larg) + 0.4 * math.sin(t * 3 + k), y + r.uniform(-3.2, 4), z - (u % 10)), f, (t * 5 + k, t * 4, k))
    return fz


def chute(ctx, f, t):
    """A bola sai do pé (46,55 s) e cresce para cima da câmera."""
    u = t - 46.55
    if u < 0:
        p = (CAMPO - 0.6, -1.9, 0.72)
    else:
        p = (CAMPO - 0.6 + 4.3 * u, -1.9 - 13 * u, 0.72 + 9.2 * u - 6 * u * u)
    poe(O['bola_j'], p, f, (t * 9 if u > 0 else 0, 0, 0), 1.5)
    ola(ctx, f, t)


def ola(ctx, f, t):
    for k, o in enumerate(O['torcida']):
        x, y, z = o['p']
        poe(o, (x, y, z + 0.7 * max(0, math.sin(t * 9 - x * 0.22 + (k // 2) % 3))), f)


def roda_gigante(ctx, f, t):
    a = t * 0.35
    O['roda'].rotation_euler = (0, -a, 0)
    chave(O['roda'], 'rotation_euler', f)
    for o in O['cabines']:
        b = o['a'] + a
        poe(o, (PARQUE - 9 + 14 * math.cos(b), 34, 17 + 14 * math.sin(b) - 1.4), f)
    for k, o in enumerate(O['balao_pq']):
        x, y, z = o['p']
        poe(o, (x + 0.4 * math.sin(t + k), y, z + ((t - 44.2) * 1.3)), f)


def leds(ctx, f, t):
    for k, o in enumerate(O['leds']):
        e = 0.5 + 0.75 * max(0, math.sin(t * 11 + k * 1.3))
        o.scale = (e,) * 3
        chave(o, 'scale', f)


def osso(ctx, f, t):
    """O osso voa e ele pega no pulo, em 50,0 s."""
    u = min(1.0, (t - 49.0) / 1.0)
    if u < 1:
        poe(O['osso'], (QUINTAL + 2.6 - 3.0 * u, -1.6 - 1.2 * u, 2.2 + 7.5 * u - 6.0 * u * u), f, (0, t * 11, 0.3))
    else:
        poe(O['osso'], FORA, f)


def cama_boia(ctx, f, t):
    J = ctx['J']['kromo']
    b = 0.22 * math.sin(t * 2.1)
    poe(O['cama'], (CAMA, 0, b), f, (0.03 * math.sin(t * 1.7), 0.04 * math.sin(t * 1.4), 0))
    J['raiz'].location.z = 1.6 + b
    chave(J['raiz'], 'location', f)
    for k, o in enumerate(O['bolhas_c']):
        a = 2 * math.pi * k / 6 + t * 0.8
        poe(o, (CAMA + 4.3 * math.cos(a), 1.5 + 3.4 * math.sin(a), 4.2 + 1.0 * math.sin(k * 2.2 + t)), f, (0, 0, 0.4 * math.sin(t + k)), 0.95)


def rosquinha_final(ctx, f, t):
    """A rosquinha gira: primeiro de lado, depois mostra a mordida."""
    a = 1.75 * (1 - suave((t - 124.75) / 0.75))
    poe(O['final_m'], (0.1, -6.2, 4.3 + 0.05 * math.sin(t * 4)), f, (0, 0, a), 1.0)


def patas(nome, v=16, a=0.9, salto=(49.62, 0.5, 1.2)):
    """Galope: as patas da frente e as de trás vão em pares."""
    def fz(ctx, f, t):
        J = ctx['J'][nome]
        for j, fase in (('ombro_d', 0), ('ombro_e', 0.5), ('quadril_d', math.pi), ('quadril_e', math.pi + 0.5)):
            J[j].rotation_euler.x = a * math.sin(t * v + fase)
            chave(J[j], 'rotation_euler', f)
        u = (t - salto[0]) / salto[1]
        J['raiz'].location.z = 0.28 * abs(math.sin(t * v / 2)) + (4 * salto[2] * u * (1 - u) if 0 < u < 1 else 0)
        J['raiz'].keyframe_insert('location', index=2, frame=f)
    return fz


# ---------------------------------------------------------------- os planos

CORRE = dict(tronco=0.22, cab=-0.12)
B27, B28 = [(38, 10, 23, FR), (39.75, 10, 24.5, FR)], [(39.6, 9, 29, FR), (41.1, 6, 45, FR + 0.12)]
B3, B29 = [(2.5, 0, 19, 0), (4.5, 0, 12, 0)], [(40.9, 1.6, 60, FR + 0.1), (41.8, 0.6, 67, FR + 0.1)]
B73, B74 = [(100.0, 0, 60, 0), (101.8, 0, 49, 0)], [(101.4, 0, 48, 0), (103, 0, 41, 0)]
B75 = [(102.4, -8.4, 50, 0), (104.8, -5.6, 30, 0)]

HISTORIA = [
    # ---- 0 a 23 s: a ilha e quem já dormiu lá
    plano(0.0, 1.42, 'lago', [(0.2, -13.2, 3.4), (-0.1, -12.0, 4.0)], [(-0.75, 0, 5.4), (-0.65, 0, 5.7)], (31, 33), (-4, 2), 260, 1, curva='bate', nome='a ilha', soco=[(1.14, 0.06)],
          quem=dict(kromo=ator((-1.9, -1.6, 0.15), cara=[(0, 'psiu'), (0.9, 'uau')], olha=[(0.3, 60, -10), (0.75, 0, 0)], gestos=[g(-1, tronco=0.1, tomba=0.08), g(0.25, abre_e=1.5, vira=0.5, tomba=-0.08), g(0.85, abre_e=1.65, vira=0.1, cab=-0.05)]))),
    plano(1.42, 2.70, 'lago', [(-9, 34, 7), (-4, 56, 12)], [(0, 92, 15), (0, 92, 19)], (24, 25), (7, -3), 0, 1, soco=[(2.18, 0.09)], nome='proibido dormir', quem={}),
    plano(2.70, 4.30, 'lago', [(-5.0, 5.4, 6.4), (-4.4, 2.6, 5.8)], [(-0.1, 17, 3.6), (0.0, 12.4, 3.7)], (25, 28), (-6, 4), 420, 1, soco=[(3.72, 0.08)], nome='volta chorando', acao=junto(barco(B3, ('zeca', 'marcao')), jatos((-1.15, 14.2, 4.35, 0, 3.0), (1.15, 14.2, 4.8, 0, 3.1))),
          quem=dict(zeca=ator(trilha=lugar_no_barco(B3, -1), z=-0.37, cara=[(0, 'choro'), (3.1, 'berreiro')], gestos=[s(2, cab=0.1), s(3.1, cab=-0.18, tomba=0.14, ombro_d=0.5), s(3.8, cab=-0.1, tomba=-0.1, ombro_d=0.9)]),
                    marcao=ator(trilha=lugar_no_barco(B3, 1), z=-0.57, cara=[(0, 'choro'), (3.25, 'berreiro')], gestos=[s(2), s(3.2, cab=-0.15, tomba=-0.14), s(3.8, cab=-0.05, tomba=0.1)]))),
    plano(4.30, 5.95, 'praca', [(-7.4, -8.0, 3.2), (-8.0, -6.6, 4.2)], [(-9.0, -1.9, 4.7), (-9.0, -1.9, 5.0)], (25, 29), (5, -2), 240, 1, nome='seu zeca', quem=dict(zeca=ator((-9, -1.7, 0.08), z=0.4, cara=[(0, 'simpatico'), (5.2, 'sono'), (5.75, 'orgulho')], gestos=[s(4, ombro_d=1.1, tomba=0.08), s(5.2, ombro_d=1.1, tomba=0.24, cab=0.12), s(5.75, ombro_d=1.1, cab=-0.08)]))),
    plano(5.95, 8.25, 'praca', [(-7.2, -12.6, 1.5), (-7.8, -11.2, 2.4)], [(-7.9, -2.0, 3.9), (-8.0, -2.0, 4.5)], (21, 23), (-7, 4), 340, 1, soco=[(6.94, 0.08)], nome='foi rei',
          quem=dict(zeca=ator((-9, -1.7, 0.1), z=0.4, cara=[(0, 'orgulho'), (6.9, 'riso'), (7.6, 'orgulho')], gestos=[s(5, ombro_d=1.1), s(6.85, ombro_d=2.5, cab=-0.12), s(7.3, ombro_d=1.6), s(7.7, ombro_d=2.5, ombro_e=0.9, cab=-0.15)]),
                    kromo=ator((-5.5, -3.2, -0.35), cara=[(0, 'desconfiado')], olha=[(6.4, -50, 0), (7.4, 30, 0)], gestos=[g(5, vira=-0.5), g(6.9, tronco=0.25, vira=-0.7), g(7.5, tronco=0.05, vira=0.15, tomba=0.12)]))),
    plano(8.25, 9.40, 'praca', [(8.4, -10.0, 3.3), (7.6, -9.2, 4.0)], [(5.6, -5.0, 4.2), (5.6, -5.0, 4.4)], (27, 32), (4, -2), 200, 1, foco=0.4, nome='dona cida', quem=dict(cida=ator((5.4, -5.0, 0.45), cara=[(0, 'simpatico'), (8.9, 'empolgado')], gestos=[g(8, tomba=0.1), g(8.9, ombro_d=0.8, ombro_e=0.8, tomba=-0.12, tronco=0.08)]))),
    plano(9.40, 11.0, 'praca', [(5.8, -11.6, 2.0), (6.6, -10.8, 2.6)], [(6.9, -3.6, 3.0), (7.3, -3.2, 3.1)], (22, 25), (-6, 3), 300, 1, soco=[(10.3, 0.07)], nome='vossa majestade', acao=rabo('cao', 18),
          quem=dict(cida=ator((5.2, -4.4, 1.15), cara=[(0, 'empolgado'), (10.2, 'cantarola')], gestos=[g(9, ombro_d=0.4), g(9.95, tronco=0.75, ombro_d=0.9, ombro_e=0.9, cab=-0.25), g(10.75, tronco=0.55, ombro_d=0.9, ombro_e=0.9, cab=-0.35)]),
                    cao=ator((9.2, -3.0, -0.45), z=0.9, cara=[(0, 'orgulho'), (10.4, 'maldoso')], gestos=[g(9, cab=-0.12), g(10.1, cab=-0.25, vira=-0.25), g(10.6, cab=-0.12, tomba=0.16)]))),
    plano(11.0, 12.90, 'praca', [(-15.2, -13.4, 2.6), (-16.2, -12.0, 3.8)], [(-17.2, -6.6, 4.2), (-17.2, -6.6, 4.6)], (24, 28), (5, -4), 260, 1, nome='marcao conversa',
          quem=dict(marcao=ator((-17.2, -6.4, 0.1), cara=[(0, 'cantarola'), (11.9, 'riso'), (12.5, 'psiu')], gestos=[g(10, ombro_d=1.2, ombro_e=1.2, cab=0.14, tomba=0.14), g(11.7, ombro_d=1.3, ombro_e=1.3, cab=0.10, tomba=-0.14), g(12.45, ombro_d=1.25, ombro_e=1.25, cab=0.2, tomba=0.12)]))),
    plano(12.90, 14.40, 'praca', [(-18.8, -13.2, 1.5), (-17.8, -12.4, 2.2)], [(-17.2, -6.4, 4.6), (-17.2, -6.4, 5.0)], (21, 23), (-6, 5), 300, 1, soco=[(13.94, 0.08)], nome='era arvore',
          quem=dict(marcao=ator((-17.2, -6.4, 0.0), cara=[(0, 'calma'), (13.9, 'uau')], olha=[(13.9, 0, -20)], gestos=[g(12, abre_d=1.5, abre_e=1.5, lado=0.08), g(13.4, abre_d=1.9, abre_e=1.3, lado=-0.12, tomba=0.1), g(13.95, abre_d=1.4, abre_e=1.9, lado=0.12, tomba=-0.1)]))),
    plano(14.40, 16.15, 'portao', [(1.4, -6.4, 1.6), (0.9, -6.8, 2.6)], [(0, 0, 3.6), (0, 0, 3.9)], (23, 26), (5, -3), 300, 1, clima='manha', segue='juca', nome='juca pinguim', soco=[(15.62, 0.07)],
          quem=dict(juca=ator(trilha=[(14.3, 0.6, 10, 0), (16.3, 0.0, 3.4, 0)], passo=0.35, cara=[(0, 'orgulho'), (15.5, 'riso')], gestos=[g(14 + 0.22 * k, abre_d=0.75, abre_e=0.75, lado=0.24 * (-1) ** k, tomba=-0.18 * (-1) ** k, cab=-0.08) for k in range(11)]))),
    plano(16.15, 17.20, 'portao', [(3.2, -6.0, 2.2), (2.6, -6.2, 3.2)], [(-0.8, 1.2, 3.4), (-0.8, 1.2, 3.6)], (22, 24), (-6, 3), 330, 1, clima='manha', segue='juca', nome='anda assim',
          quem=dict(juca=ator(trilha=[(16.1, 0, 4.4, 0), (17.3, 0, 0.6, 0)], passo=0.35, cara=[(0, 'cantarola')], gestos=[g(16 + 0.22 * k, abre_d=0.75, abre_e=0.75, lado=0.26 * (-1) ** k, tomba=-0.2 * (-1) ** k, vira=0.5) for k in range(7)]),
                    kromo=ator((-3.2, 5.2, 0.5), cara=[(0, 'desconfiado'), (16.7, 'caido')], gestos=[g(16, tomba=0.12), g(16.7, tomba=-0.12, ombro_d=0.4)]))),
    plano(17.20, 18.95, 'praca', [(0.6, -15.4, 2.6), (0.2, -14.2, 3.6)], [(0, -8, 4.0), (0.1, -8, 4.2)], (21, 24), (4, -3), 330, 1, nome='alguem pergunta',
          quem=dict(kromo=ator((-1.95, -8, 0.85), cara=[(0, 'travesso'), (18.2, 'uau')], gestos=[g(17, ombro_d=0.5), g(17.6, ombro_d=1.5, vira=0.15, tronco=0.1), g(18.6, ombro_d=1.6, vira=0.2, tronco=0.18)]),
                    zeca=ator((2.0, -8, -0.75), cara=[(0, 'simpatico'), (18.3, 'triste')], gestos=[g(17, vira=-0.1), g(18.3, cab=0.14, vira=0.1), g(18.8, cab=0.2)]))),
    plano(18.95, 20.40, 'praca', [(0.9, -13.4, 3.9), (1.5, -12.2, 4.4)], [(1.9, -8, 4.5), (1.95, -8, 4.5)], (28, 34), (-5, 5), 200, 1, curva='bate', soco=[(19.54, 0.12)], treme=0.003, nome='comeca a chorar', acao=jatos((2.0, -8, 4.7, -0.2, 19.45)),
          quem=dict(zeca=ator((2.0, -8, -0.2), cara=[(0, 'triste'), (19.48, 'berreiro')], gestos=[g(18, cab=0.2), g(19.4, cab=0.28, tronco=0.12), g(19.55, cab=-0.22, tronco=-0.1, abre_d=0.7, abre_e=0.7), g(20.1, cab=-0.1, tomba=0.14, abre_d=0.5, abre_e=0.5)], treme=0.04))),
    plano(20.40, 21.65, 'lago', [(-3.4, -8.4, 4.6), (-2.6, -7.4, 4.3)], [(0.9, 0, 4.8), (1.2, 0, 5.1)], (23, 26), (5, -2), 250, 1, nome='o segredo',
          quem=dict(kromo=ator((1.6, -2.0, -0.35), cara=[(0, 'desconfiado'), (21.1, 'psiu')], olha=[(20.5, 50, 0), (20.9, -50, 0), (21.2, 0, 0)], gestos=[g(20, vira=0.4), g(20.85, vira=-0.45), g(21.1, vira=0.0, tronco=0.18, ombro_d=0.5, cab=-0.1)]))),
    plano(21.65, 23.20, 'lago', [(1.2, -6.6, 2.4), (0.4, -6.0, 3.6)], [(0.2, -1.5, 4.2), (0.1, -1.5, 4.7)], (25, 30), (-6, 2), 220, 1, soco=[(22.0, 0.07)], nome='nunca',
          quem=dict(kromo=ator((-0.4, -1.4, 0.15), cara=[(0, 'orgulho'), (22.6, 'desconfiado')], gestos=[g(21, abre_d=0.5, abre_e=0.5), g(21.95, ombro_d=1.6, vira=0.3), g(22.15, ombro_d=1.6, vira=-0.3), g(22.35, ombro_d=1.6, vira=0.3), g(22.55, ombro_d=1.0, vira=-0.15, cab=0.08)]))),
    # ---- 23 a 42 s: a rosquinha, a fuga e o sono
    plano(23.20, 24.42, 'praca', [(2.6, 43.4, 2.6), (1.6, 43.6, 3.9)], [(0, 37.5, 4.0), (0, 38.6, 4.5)], (23, 26), (-5, 3), 280, 1, nome='num sabado',
          quem=dict(kromo=ator(trilha=[(23.0, 0.4, 33.0, FR), (24.15, 0.1, 38.6, FR), (24.6, 0.1, 38.6, FR)], cara=[(0, 'cantarola'), (24.05, 'uau')], gestos=[g(23, tomba=0.08), g(24.1, tronco=0.16, cab=-0.1, abre_d=0.4, abre_e=0.4)], pulos=[(24.12, 0.28, 0.35)]))),
    plano(24.42, 25.30, 'padaria', [(-0.5, 7.0, 7.9), (0.2, 6.0, 7.4)], [(0, -0.4, 3.9), (0, -0.4, 4.1)], (26, 31), (6, -2), 230, 1, clima='padaria', soco=[(24.86, 0.06)], nome='a vitrine', acao=gira_rosquinha('rosq_v', (0, 1.75, 3.72), 2.2, 0.80, FR),
          quem=dict(kromo=ator((0.0, -0.35, FR), cara=[(0, 'uau'), (24.8, 'apaixonado')], gestos=[g(24, tronco=0.12, cab=-0.08), g(24.8, tronco=0.2, cab=-0.12, ombro_d=0.8, ombro_e=0.8)]))),
    plano(25.30, 26.35, 'padaria', [(1.8, -9.2, 3.4), (1.2, -8.2, 4.1)], [(0.1, -3, 4.3), (0.1, -3, 4.5)], (26, 30), (-4, 3), 230, 1, clima='padaria', nome='mordeu', soco=[(25.38, 0.07)],
          quem=dict(kromo=ator((0, -3, 0.15), cara=[(0, 'cheio')], gestos=[g(25, ombro_d=1.2, ombro_e=1.2, cab=0.12), g(25.4, ombro_d=1.35, ombro_e=1.35, cab=-0.06), g(25.75, ombro_d=1.3, ombro_e=1.3, cab=0.08, tomba=0.1), g(26.1, ombro_d=1.3, ombro_e=1.3, cab=-0.03, tomba=-0.1)]))),
    plano(26.35, 27.65, 'padaria', [(-2.0, -10.2, 2.4), (-1.4, -9.2, 3.6)], [(0, -3, 4.2), (-0.1, -3, 4.5)], (23, 26), (6, -3), 260, 1, clima='padaria', soco=[(27.12, 0.06)], nome='amostra gratis',
          quem=dict(kromo=ator((0, -3, -0.1), cara=[(0, 'cantarola'), (27.0, 'riso')], gestos=[g(26, ombro_d=1.3), g(26.8, ombro_d=1.5, abre_d=0.25, tomba=0.12), g(27.1, ombro_d=1.7, abre_d=0.35, tomba=-0.12, ombro_e=0.5)]),
                    bento=ator(trilha=[(26, 4.6, 5.4, -0.3), (26.7, 2.7, 5.2, -0.3), (27.6, 2.5, 4.9, -0.35)], z=0, cara=[(0, 'severo')], gestos=[g(26, cab=0.1), g(27.0, tronco=0.12, cab=0.14)]))),
    plano(27.65, 28.28, 'padaria', [(0.7, -7.0, 4.5), (0.4, -6.2, 4.6)], [(0, -3, 4.6), (0, -3, 4.6)], (33, 38), (0, -6), 170, 1, clima='padaria', curva='bate', soco=[(27.75, 0.08)], nome='nao era',
          quem=dict(kromo=ator((0, -3, 0.0), cara=[(0, 'riso'), (27.72, 'panico')], olha=[(27.95, 70, 0)], gestos=[g(27, cab=0.0), g(27.75, cab=-0.08, tronco=-0.06)], treme=0.03))),
    plano(28.28, 29.42, 'padaria', [(-1.9, -10.6, 1.5), (-1.5, -9.8, 2.1)], [(-0.2, -2.8, 4.7), (-0.2, -2.6, 5.0)], (21, 24), (-8, 5), 330, 1, clima='padaria', curva='bate', soco=[(28.46, 0.10), (28.9, 0.07)], treme=0.004, nome='da vitrine',
          quem=dict(kromo=ator((-2.1, -4.4, 0.15), cara=[(0, 'choque'), (28.9, 'panico')], olha=[(28.5, 60, -30)], gestos=[g(28, cab=-0.1), g(28.5, vira=0.5, cab=-0.15), g(28.95, vira=0.1, ombro_d=1.9, ombro_e=0.35, abre_e=0.1)], treme=0.05),
                    bento=ator(trilha=[(28.1, 1.5, -1.2, -0.2), (28.7, 1.4, -1.9, -0.25)], cara=[(0, 'bravo')], gestos=[g(28, ombro_d=1.6, tronco=0.12), g(28.6, ombro_d=2.5, abre_d=0.2, tronco=0.2, cab=0.12)], treme=0.015))),
    plano(29.42, 31.90, 'praca', [(1.7, -8.6, 1.9), (-0.6, -7.8, 3.1)], [(0.3, 1.0, 4.1), (0.5, 1.5, 4.5)], (20, 23), (-7, 6), 380, 1, segue='kromo', soco=[(30.12, 0.06), (31.12, 0.08)], treme=0.003, nome='correndo atras',
          quem=dict(kromo=ator(trilha=[(28.9, -1.0, 41, 0), (32.4, -1.0, 4, 0)], passo=1.25, cara=[(0, 'panico'), (30.6, 'grito')], gestos=[g(29, ombro_d=1.35, **CORRE), g(30.5, ombro_d=1.35, vira=0.6, **CORRE), g(31.2, ombro_d=1.35, **CORRE)]),
                    bento=ator(trilha=[(28.9, 2.3, 45.6, 0), (32.4, 2.0, 8.2, 0)], passo=1.1, cara=[(0, 'bravo')], gestos=[g(29, ombro_d=2.3, tronco=0.2), g(30.1, ombro_d=1.7, ombro_e=1.2, tronco=0.24), g(30.6, ombro_d=2.6, ombro_e=1.2, tronco=0.2), g(31.2, ombro_d=1.6, ombro_e=1.2, tronco=0.24), g(31.6, ombro_d=2.5, tronco=0.2)]))),
    plano(31.90, 33.22, 'padaria', [(0.4, -1.4, 4.6), (0.9, -0.2, 5.2)], [(1.4, 5.6, 5.2), (1.4, 5.6, 5.4)], (28, 35), (3, -2), 170, 1, clima='padaria', foco=0.5, soco=[(32.8, 0.06)], nome='nunca sorri',
          quem=dict(bento=ator((1.4, 5.6, 0.05), cara=[(0, 'severo')], olha=[(32.6, 30, 0)], gestos=[g(31, ombro_d=0.2), g(32.5, cab=0.08, vira=-0.12)]))),
    plano(33.22, 36.18, 'padaria', [(0.2, -0.2, 5.0), (1.0, 2.0, 5.9)], [(1.2, 9.0, 5.7), (1.5, 9.4, 6.1)], (23, 29), (-4, 2), 150, 1, clima='padaria', soco=[(35.36, 0.05)], nome='vinte anos atras',
          quem=dict(bento=ator((-0.5, 7.2, 1.55), cara=[(0, 'severo'), (34.2, 'triste')], gestos=[g(33, cab=0.0), g(34.3, cab=-0.06, vira=0.15), g(35.4, cab=0.22, vira=0.1)]))),
    plano(36.18, 37.12, 'praca', [(-6.4, -5.0, 1.6), (-5.2, -6.4, 2.6)], [(0, 1.2, 3.6), (0, 1.0, 4.0)], (20, 22), (9, -2), 380, 1, segue='kromo', nome='pela praca',
          quem=dict(kromo=ator(trilha=[(35.8, 1.5, 17, 0), (37.4, 1.5, -1, 0)], passo=1.25, cara=[(0, 'grito')], gestos=[g(35, ombro_d=1.35, ombro_e=2.0, vira=-0.2, **CORRE)], pulos=[(36.55, 0.4, 1.0)]),
                    bento=ator(trilha=[(35.8, 3.2, 22, 0), (37.4, 3.2, 4, 0)], passo=1.1, cara=[(0, 'bravo')], gestos=[g(35, ombro_d=2.5, ombro_e=1.2, tronco=0.2), g(36.6, ombro_d=1.6, ombro_e=1.2, tronco=0.2)]))),
    plano(37.12, 37.70, 'praca', [(2.8, -7.4, 4.6), (1.6, -7.8, 3.4)], [(1.2, 1.0, 3.8), (1.3, 1.0, 4.1)], (20, 22), (-8, 2), 380, -1, segue='kromo', nome='pela feira',
          quem=dict(kromo=ator(trilha=[(36.8, 3.9, 31, 0), (38.0, 3.9, 17, 0)], passo=1.25, cara=[(0, 'panico')], gestos=[g(36, ombro_d=1.35, vira=0.2, **CORRE)]),
                    bento=ator(trilha=[(36.8, 6.1, 35.5, 0), (38.0, 6.1, 21.5, 0)], passo=1.1, cara=[(0, 'bravo')], gestos=[g(36, ombro_d=2.5, ombro_e=1.2, tronco=0.2), g(37.4, ombro_d=1.7, ombro_e=1.2, tronco=0.2)]))),
    plano(37.70, 38.42, 'lago', [(-3.4, 8.0, 1.9), (-2.0, 8.6, 3.0)], [(0.1, -1, 3.8), (0.1, -1, 4.1)], (20, 22), (6, -3), 380, 1, segue='kromo', nome='pelo cais',
          quem=dict(kromo=ator(trilha=[(37.4, 9.5, -4.5, FR), (38.5, 9.5, 8.5, FR)], z=0.39, passo=1.25, cara=[(0, 'grito')], gestos=[g(37, ombro_d=1.35, ombro_e=2.0, **CORRE)]),
                    bento=ator(trilha=[(37.4, 10.6, -10, FR), (38.5, 10.6, 3.0, FR)], z=0.39, passo=1.1, cara=[(0, 'bravo')], gestos=[g(37, ombro_d=2.4, ombro_e=1.2, tronco=0.2)]))),
    plano(38.42, 39.70, 'lago', [(0.4, 25.0, 2.6), (1.6, 26.6, 3.3)], [(10, 19.8, 3.6), (10, 23.0, 3.2)], (20, 23), (-7, 4), 420, 1, soco=[(38.95, 0.10)], nome='pulou no pedalinho', acao=junto(barco(B27), respinga(10, 23, 38.93)),
          quem=dict(kromo=ator(trilha=[(38.3, 11.0, 14.2, FR), (38.48, 11.0, 15.9, FR), (38.95, 11.15, 22.45, FR), (39.8, 11.15, 23.9, FR)], z=0.39, passo=0.9, cara=[(0, 'grito'), (39.15, 'riso')], gestos=[g(38, ombro_d=1.5, ombro_e=0.5, tronco=0.1, vira=0.5), g(38.55, ombro_d=2.4, ombro_e=0.3, quadril_d=0.7, quadril_e=-0.4, vira=0.8), g(38.98, ombro_d=1.5, ombro_e=0.5, tronco=0.25, vira=0.8), g(39.35, ombro_d=2.3, ombro_e=0.3, vira=0.95)], pulos=[(38.48, 0.48, 2.9)]))),
    plano(39.70, 41.0, 'lago', [(4.4, 8.6, 2.2), (3.6, 9.4, 3.2)], [(-0.5, -0.6, 3.5), (-0.4, -0.6, 3.8)], (21, 24), (5, -4), 420, 1, segue='kromo', nome='pedalei', acao=barco(B28, ('kromo',), 15),
          quem=dict(kromo=ator(trilha=lugar_no_barco(B28, -1), z=-0.37, passo=0, cara=[(0, 'orgulho'), (40.4, 'riso')], gestos=[s(39, tronco=0.1, vira=-0.2, ombro_d=1.3), s(40.3, tronco=0.18, ombro_d=1.3, ombro_e=0.9, vira=-0.25)]),
                    bento=ator((10.0, 16.8, FR), z=0.39, cara=[(0, 'bravo')], gestos=[g(39, ombro_d=2.6), g(40.0, ombro_d=1.9, tronco=0.14), g(40.35, ombro_d=2.7), g(40.7, ombro_d=1.9, tronco=0.14)]))),
    plano(41.0, 41.68, 'lago', [(-7, 44, 3.6), (-5.5, 49, 5.0)], [(1.5, 92, 13), (1, 92, 17)], (21, 23), (-4, 2), 0, 'cima', clima='noite_l', nome='escureceu', acao=barco(B29, ('kromo',), 12), quem=dict(kromo=ator(trilha=lugar_no_barco(B29, -1), z=-0.37, passo=0, cara=[(0, 'sono')], gestos=[s(40)]))),
    plano(41.68, 42.28, 'ilha', [(1.0, 0.2, 8.6), (1.3, 1.6, 8.0)], [(0.9, 7, 3.0), (1.3, 7, 2.9)], (22, 26), (12, 6), 150, 1, clima='sonho', nome='dormi', quem=dict(kromo=ator((-2.6, 7, W), deita=-math.pi / 2, z=2.72, cara=[(0, 'bocejo'), (41.95, 'dorme')], gestos=[g(41, abre_d=0.0), g(42, tomba=0.15)]))),
    # ---- 42 a 62 s: as vidas
    plano(42.28, 43.50, 'vidas', [(1.8, -8.2, 1.2), (1.2, -7.2, 2.2)], [(-0.2, 0, 4.6), (-0.2, 0, 5.2)], (20, 22), (-7, 5), 520, 1, clima='lua', curva='bate', soco=[(42.68, 0.07)], nome='astronauta',
          quem=dict(astro=ator((LUA, 0, 0.15), cara=[(0, 'dorme'), (42.5, 'uau'), (43.0, 'empolgado')], gestos=[g(42, cab=0.2), g(42.5, abre_d=1.1, abre_e=1.1, cab=-0.1), g(43.0, abre_d=1.5, abre_e=1.3, tomba=0.12)], pulos=[(42.55, 1.15, 2.0)]))),
    plano(43.50, 44.22, 'vidas', [(-3.4, -7.2, 3.8), (-2.8, -6.6, 4.2)], [(-0.2, 0, 4.6), (-0.1, 0, 4.8)], (25, 29), (10, 4), 440, 'cima', clima='lua', nome='dormi de novo',
          quem=dict(astro=ator(trilha=[(43.3, -0.4, 0.6, -0.3), (44.4, 0.2, 0.2, -0.1)], z=1.3, passo=0, deita=-0.45, cara=[(0, 'bocejo'), (43.85, 'dorme')], gestos=[g(43, abre_d=0.5, abre_e=0.5, quadril_d=0.3), g(43.8, abre_d=0.7, abre_e=0.3, tomba=0.25, quadril_e=0.35)]))),
    plano(44.22, 46.12, 'vidas', [(PARQUE + 2.2, -9.4, 1.3), (PARQUE + 0.9, -8.4, 2.9)], [(PARQUE - 0.6, 2, 5.4), (PARQUE - 0.5, 2, 6.1)], (19, 21), (-6, 4), 340, 1, clima='parque_c', soco=[(45.12, 0.07)], nome='parque', acao=roda_gigante,
          quem=dict(parque=ator((PARQUE, 0, 0.1), cara=[(0, 'uau'), (44.7, 'orgulho'), (45.5, 'empolgado')], gestos=[g(44, ombro_d=0.4), g(44.75, abre_d=1.7, abre_e=1.7, cab=-0.12), g(45.4, abre_d=2.2, abre_e=2.2, cab=-0.18, tomba=0.12)], pulos=[(45.4, 0.45, 0.7)]))),
    plano(46.12, 47.06, 'vidas', [(CAMPO + 1.9, -8.6, 1.1), (CAMPO + 1.4, -7.8, 1.8)], [(CAMPO - 0.2, 0, 3.9), (CAMPO, 0, 4.3)], (21, 23), (7, -5), 330, 1, clima='campo_c', curva='bate', soco=[(46.56, 0.08)], nome='jogador', acao=chute,
          quem=dict(jogador=ator(trilha=[(45.9, CAMPO + 0.2, 2.2, 0), (46.5, CAMPO, 0, 0), (47.2, CAMPO, -0.2, 0)], passo=1.1, cara=[(0, 'bravo'), (46.55, 'grito2')], gestos=[g(45.8, quadril_d=-0.7, abre_e=0.7), g(46.48, quadril_d=1.5, abre_d=0.9, abre_e=1.0, ombro_e=0.8, tronco=-0.12), g(46.8, quadril_d=0.6, ombro_d=2.6, ombro_e=2.6)], pulos=[(46.75, 0.4, 0.8)]))),
    plano(47.06, 47.60, 'vidas', [(PALCO - 1.6, -7.6, 1.6), (PALCO - 1.2, -6.8, 2.6)], [(PALCO, 0, 4.0), (PALCO, 0, 4.4)], (22, 25), (-9, 4), 820, -1, clima='palco_c', curva='bate', soco=[(47.1, 0.08)], nome='cantor', acao=leds,
          quem=dict(cantor=ator((PALCO, 0, 0.1), cara=[(0, 'berro')], gestos=[g(46.8, ombro_d=1.9, abre_e=1.7, cab=-0.15, tomba=0.12), g(47.35, ombro_d=1.9, abre_e=2.2, cab=-0.2, tomba=-0.1)]))),
    plano(47.60, 48.76, 'vidas', [(ESCOLA + 1.8, -7.4, 3.0), (ESCOLA + 0.9, -5.4, 4.4)], [(ESCOLA, 2, 5.0), (ESCOLA, 2, 5.3)], (22, 26), (4, -3), 320, 1, clima='posse', soco=[(48.2, 0.06)], nome='presidente', acao=confete('confete_v', ESCOLA, 0),
          quem=dict(presidente=ator((ESCOLA, 2.6, 0.0), z=1.0, cara=[(0, 'orgulho'), (48.3, 'riso')], gestos=[g(47, ombro_e=1.0), g(47.9, ombro_d=2.7, ombro_e=1.0, cab=-0.08), g(48.35, ombro_d=2.7, ombro_e=2.7, abre_d=0.3, abre_e=0.3, cab=-0.1)]))),
    plano(48.76, 50.46, 'vidas', [(QUINTAL + 1.6, -7.8, 1.1), (QUINTAL + 0.8, -7.4, 1.8)], [(QUINTAL + 0.9, 2, 2.6), (QUINTAL, -0.6, 2.7)], (22, 25), (-6, 4), 280, 1, clima='quintal_c', soco=[(49.12, 0.08), (49.98, 0.08)], nome='cachorro', acao=junto(patas('caokromo'), rabo('caokromo', 26), osso),
          quem=dict(caokromo=ator(trilha=[(48.5, QUINTAL + 5, 11, -0.45), (49.7, QUINTAL + 0.3, -0.4, -0.1), (50.6, QUINTAL - 0.2, -1.2, 0.1)], passo=0, cara=[(0, 'empolgado'), (49.8, 'riso')], gestos=[g(48, cab=-0.1), g(49.6, cab=-0.35), g(50.05, cab=0.0, tomba=0.18)], pulos=[(49.62, 0.5, 1.2)]))),
    plano(50.46, 51.70, 'vidas', [(QUINTAL - 1.8, -6.6, 2.4), (QUINTAL - 1.1, -5.6, 2.9)], [(QUINTAL, -0.6, 2.7), (QUINTAL, -0.6, 2.8)], (26, 31), (6, -4), 220, 'cima', clima='quintal_c', soco=[(50.66, 0.07)], nome='a melhor de todas', acao=rabo('caokromo', 30, 0.8),
          quem=dict(caokromo=ator((QUINTAL, 0, -0.1), cara=[(0, 'riso'), (51.0, 'empolgado')], gestos=[g(50, tomba=0.22), g(50.8, tomba=-0.22), g(51.2, tomba=0.2, cab=-0.1)], pulos=[(50.7, 0.3, 0.4), (51.1, 0.3, 0.4)]))),
    plano(51.70, 53.42, 'vidas', [(CAMA + 3.4, -4.2, 8.0), (CAMA + 1.0, -1.8, 7.0)], [(CAMA, 2.2, 1.6), (CAMA, 2.8, 1.8)], (21, 24), (-12, 6), 200, 'cima', clima='cama_c', soco=[(52.8, 0.05)], nome='cada sono', acao=cama_boia,
          quem=dict(kromo=ator((CAMA, -1.4, 0), deita=-math.pi / 2, z=1.6, cara=[(0, 'dorme')], gestos=[g(51, tomba=0.15), g(52.6, tomba=-0.15)]))),
    plano(53.42, 55.0, 'ilha', [(0.9, -12.6, 5.4), (-0.5, -11.6, 6.0)], [(0, -2, 3.7), (0, -2, 3.9)], (21, 23), (-8, 6), 300, 1, clima='sonho', soco=[(53.78, 0.08)], nome='vida cinquenta',
          quem=dict(kromo=ator((0, -3.6, 0), cara=[(0, 'desconfiado'), (53.9, 'panico')], olha=[(53.6, -70, 0), (54.0, 70, 0), (54.4, -70, 0), (54.8, 60, 0)], gestos=[g(53, vira=-0.6), g(53.95, vira=0.7, ombro_d=0.6, ombro_e=0.6), g(54.4, vira=-0.7, ombro_d=1.2, ombro_e=1.2), g(54.8, vira=0.4, ombro_d=2.0, ombro_e=2.0)], treme=0.015),
                    astro=ator(trilha=[(53, -4.4, 0.6, 0.35), (55.2, -3.5, -0.4, 0.4)], passo=0.5, cara=[(0, 'riso')], gestos=[g(53, ombro_d=2.4, abre_d=0.3)]), parque=ator(trilha=[(53, 2.6, 4.6, -0.15), (55.2, 2.1, 3.4, -0.15)], passo=0.5, cara=[(0, 'empolgado')], gestos=[g(53, abre_d=1.5, abre_e=1.5)]),
                    jogador=ator(trilha=[(53, 4.4, 0.4, -0.4), (55.2, 3.5, -0.6, -0.4)], passo=0.5, cara=[(0, 'grito2')], gestos=[g(53, ombro_d=2.5, ombro_e=2.5)]), presidente=ator(trilha=[(53, -2.6, 4.6, 0.1), (55.2, -2.1, 3.2, 0.15)], passo=0.5, cara=[(0, 'orgulho')], gestos=[g(53, ombro_e=2.5)]),
                    caokromo=ator(trilha=[(53, 2.0, -6.0, -0.3), (55.2, 1.6, -6.2, -0.2)], passo=0.3, cara=[(0, 'empolgado')], gestos=[g(53, tomba=0.2), g(54, tomba=-0.2)]))),
    plano(55.0, 56.06, 'ilha', [(-0.9, -7.8, 4.9), (0.6, -7.4, 4.5)], [(0, -3.6, 4.6), (0, -3.6, 4.6)], (27, 33), (-14, 12), 170, 1, clima='sonho', nome='o que era verdade', acao=bolhas(0, -3.0, 4.8, 3.0, v=1.8),
          quem=dict(kromo=ator((0, -3.6, 0), cara=[(0, 'tonto')], gestos=[g(54, tomba=0.25, ombro_d=2.3, ombro_e=2.3, abre_d=0.2, abre_e=0.2), g(55.4, tomba=-0.25, ombro_d=2.3, ombro_e=2.3, abre_d=0.2, abre_e=0.2), g(55.8, tomba=0.2, ombro_d=2.3, ombro_e=2.3, abre_d=0.2, abre_e=0.2)]))),
    plano(56.06, 57.18, 'ilha', [(1.8, -9.8, 3.0), (1.2, -8.8, 3.8)], [(0, -3.6, 4.2), (0, -3.6, 4.5)], (24, 28), (4, -3), 230, 1, clima='sonho', soco=[(56.56, 0.08)], nome='lembrei',
          quem=dict(kromo=ator((0, -3.6, 0.12), cara=[(0, 'desconfiado'), (56.28, 'uau'), (56.85, 'empolgado')], gestos=[g(55, cab=0.12), g(56.25, ombro_d=2.7, cab=-0.12), g(56.8, ombro_d=2.5, cab=-0.05, tomba=0.1)], pulos=[(56.28, 0.3, 0.4)]))),
    plano(57.18, 58.84, 'ilha', [(0.8, -9.0, 5.6), (-0.2, -8.0, 5.1)], [(0, -3.2, 4.9), (0, -3.2, 4.9)], (24, 29), (-6, 5), 150, 1, clima='sonho', soco=[(58.3, 0.08)], nome='sempre inteira', acao=gira_rosquinha('rosq_i', (0, -3.2, 4.9), 2.0), quem={}),
    plano(58.84, 60.46, 'ilha', [(-1.2, -8.6, 4.4), (0.5, -6.6, 5.2)], [(0.1, -3.2, 4.6), (0.15, -3.2, 4.7)], (22, 25), (6, -5), 170, 1, clima='sonho', curva='bate', soco=[(59.9, 0.10)], nome='a minha mordida', acao=gira_rosquinha('rosq_m', (0, -3.2, 4.9), 1.3), quem={}),
    plano(60.46, 61.86, 'ilha', [(-2.3, -10.2, 3.3), (-1.7, -9.0, 4.2)], [(-0.5, -3.6, 4.0), (-0.4, -3.6, 4.4)], (25, 29), (-4, 3), 230, 1, clima='sonho', soco=[(61.3, 0.08)], nome='tinha a mordida',
          quem=dict(kromo=ator((0, -3.6, -0.1), cara=[(0, 'desconfiado'), (61.2, 'uau')], olha=[(60.6, -50, 20)], gestos=[g(60, ombro_d=1.1, vira=-0.25), g(60.6, ombro_d=1.4, vira=-0.35, cab=0.08), g(61.25, ombro_d=1.55, vira=-0.2, cab=-0.1)]))),
    plano(61.86, 62.74, 'ilha', [(1.4, -9.6, 1.7), (0.9, -8.8, 2.8)], [(0, -3.6, 4.3), (0, -3.6, 4.8)], (23, 26), (7, -3), 260, 1, clima='sonho', curva='bate', nome='acordado',
          quem=dict(kromo=ator((0, -3.6, 0.0), cara=[(0, 'riso')], gestos=[g(61, tronco=0.2), g(62.0, ombro_d=2.8, ombro_e=2.8, abre_e=0.3, tronco=-0.05)], pulos=[(62.0, 0.45, 1.2)]))),
    # ---- 62 a 87 s: o Tito
    plano(62.74, 64.0, 'ilha', [(2.0, -7.4, 4.6), (1.4, -5.8, 4.4)], [(-0.4, 5, 3.8), (-0.8, 5, 3.9)], (22, 26), (-4, 2), 260, 1, clima='sonho', soco=[(63.56, 0.08)], nome='achei o tito',
          quem=dict(kromo=ator((3.0, -1.0, FR + 0.6), cara=[(0, 'uau')], gestos=[g(62, tronco=-0.05), g(63.3, abre_e=0.5, abre_d=0.5, tronco=-0.12)]), tito=ator(trilha=[(62.5, -2.4, 9.5, 0.3), (63.9, -1.2, 5.0, 0.2)], passo=0.7, cara=[(0, 'perdido')], gestos=[g(62, tomba=0.15), g(63.4, tomba=-0.1)]))),
    plano(64.0, 66.22, 'ilha', [(-1.6, -5.6, 1.0), (0.2, -3.4, 4.0)], [(-0.2, 2, 0.9), (0, 2, 4.2)], (25, 30), (5, -3), 230, 1, clima='sonho', soco=[(65.16, 0.05)], nome='roupa antiga',
          quem=dict(tito=ator((0, 2, 0.1), cara=[(0, 'perdido'), (65.5, 'sono')], gestos=[g(63), g(65.0, tomba=0.14, abre_d=0.2, abre_e=0.2), g(65.8, tomba=-0.1, cab=0.08)]))),
    plano(66.22, 68.32, 'ilha', [(5.6, -7.2, 2.4), (6.8, -6.4, 4.4)], [(7.7, 2.4, 3.4), (7.9, 2.4, 4.6)], (22, 24), (-5, 4), 260, 1, clima='sonho', soco=[(67.54, 0.07)], nome='vinte anos riscados',
          quem=dict(tito=ator((6.0, 1.4, 1.5), cara=[(0, 'perdido')], gestos=[g(66, vira=0.1), g(67.0, ombro_d=1.9, vira=-0.35, cab=-0.1), g(67.9, ombro_d=1.5, vira=-0.5)]))),
    plano(68.32, 69.94, 'ilha', [(0.9, -5.0, 2.6), (0.3, -3.8, 3.5)], [(0, 2, 3.3), (0, 2, 3.6)], (26, 30), (4, -2), 210, 1, clima='sonho', soco=[(69.22, 0.06)], nome='ninguem envelhece',
          quem=dict(tito=ator((0, 2, 0.0), cara=[(0, 'perdido'), (69.1, 'neutro')], gestos=[g(68, ombro_d=1.35, ombro_e=1.35, cab=0.15), g(69.1, ombro_d=1.4, ombro_e=1.4, cab=-0.02)]))),
    plano(69.94, 72.06, 'ilha', [(2.0, -7.4, 2.4), (-0.6, -6.4, 4.4)], [(0, 2, 4.4), (0, 2, 4.8)], (19, 21), (-9, 7), 260, 1, clima='sonho', soco=[(71.2, 0.08)], nome='tres mil vidas', acao=bolhas(0, 2, 4.8, 3.2, 70.4, v=0.9),
          quem=dict(tito=ator((0, 2, 0.0), cara=[(0, 'perdido'), (71.0, 'tonto')], gestos=[g(69, vira=0.4), g(70.8, vira=-0.5, cab=-0.1), g(71.5, vira=0.4, cab=-0.15, abre_d=0.6, abre_e=0.6)]))),
    plano(72.06, 73.48, 'ilha', [(-1.0, -2.8, 4.4), (-0.4, -2.0, 4.3)], [(0, 2, 4.25), (0, 2, 4.25)], (30, 36), (4, -4), 150, 1, clima='sonho', nome='nao lembrava', acao=bolhas(0, 2.4, 4.6, 2.6, v=0.7),
          quem=dict(tito=ator((0, 2, 0.0), cara=[(0, 'perdido'), (72.6, 'triste')], gestos=[g(71, cab=0.05), g(72.6, tomba=0.16, cab=0.1, vira=0.1)]))),
    plano(73.48, 74.70, 'ilha', [(1.6, -4.4, 3.2), (1.9, -3.6, 3.8)], [(0.7, 2, 4.4), (0.8, 2, 4.6)], (25, 29), (-5, 3), 200, 1, clima='sonho', nome='um cheiro', acao=cheiro(5.0, 0.5, 6.4, 0.35, 1.2, 4.2),
          quem=dict(tito=ator((0, 2, 0.75), cara=[(0, 'triste'), (73.9, 'cantarola')], gestos=[g(73, cab=0.1), g(73.9, cab=-0.28, vira=0.25, tronco=0.08)]))),
    plano(74.70, 76.32, 'ilha', [(1.4, -7.0, 1.6), (0.8, -6.0, 2.4)], [(0.2, 2, 5.6), (0.1, 2, 6.1)], (20, 22), (5, -4), 260, 1, clima='sonho', soco=[(74.94, 0.07)], nome='pao quentinho', acao=junto(nuvem_do_pao(0.2, 2.6, 8.0, 74.72), cheiro(0.5, 2.4, 7.2, 1.15, 1.9, 4.5)),
          quem=dict(tito=ator((0, 2, 0.1), cara=[(0, 'cantarola'), (75.5, 'apaixonado')], gestos=[g(74, cab=-0.2), g(75.4, cab=-0.3, ombro_d=0.7, ombro_e=0.7)]))),
    plano(76.32, 78.62, 'ilha', [(-2.4, -18.4, 2.2), (-0.8, -16.8, 3.8)], [(0, -9, 4.0), (0, -9, 4.4)], (21, 24), (-5, 3), 330, 1, clima='sonho', soco=[(78.2, 0.07)], nome='pra sair da ilha',
          quem=dict(kromo=ator((-1.9, -9, 0.35), cara=[(0, 'desconfiado'), (77.4, 'psiu')], fala=None, gestos=[g(76, ombro_e=0.4), g(76.9, ombro_e=1.6, vira=0.4), g(78.1, ombro_e=2.2, vira=0.2, cab=-0.05)]), tito=ator((1.9, -9, -0.3), cara=[(0, 'perdido')], gestos=[g(76, vira=-0.3), g(77.8, vira=-0.2, tomba=0.15)]))),
    plano(78.62, 80.12, 'ilha', [(3.8, -14.8, 3.6), (3.0, -13.8, 4.2)], [(1.9, -9, 4.0), (1.9, -9, 4.2)], (27, 32), (5, -5), 190, 1, clima='sonho', nome='certeza de nada', acao=bolhas(1.9, -8.6, 4.5, 2.7, v=-0.9),
          quem=dict(tito=ator((1.9, -9, 0.1), cara=[(0, 'triste'), (79.2, 'tonto')], gestos=[g(78, ombro_d=0.9, ombro_e=0.9, cab=0.25), g(79.1, ombro_d=1.1, ombro_e=1.1, vira=0.35, cab=0.0), g(79.6, abre_d=0.6, abre_e=0.6, vira=-0.35)]))),
    plano(80.12, 81.64, 'ilha', [(0.5, -16.8, 3.2), (0.2, -15.6, 4.0)], [(-0.1, -9, 3.9), (0.0, -9, 4.1)], (21, 23), (-3, 3), 320, 1, clima='sonho', soco=[(80.72, 0.06)], nome='dei a rosquinha',
          quem=dict(kromo=ator((-2.0, -8.7, 0.75), cara=[(0, 'simpatico')], gestos=[g(79, ombro_d=0.3), g(80.4, ombro_d=1.45, vira=-0.1, tronco=0.12)]), tito=ator((2.1, -9, -0.7), cara=[(0, 'triste'), (80.85, 'uau')], gestos=[g(79, cab=0.14), g(80.8, cab=0.0, tronco=0.12, ombro_e=0.6, ombro_d=0.6)]))),
    plano(81.64, 82.44, 'ilha', [(3.2, -14.2, 3.9), (2.8, -13.4, 4.2)], [(1.9, -9, 4.1), (1.9, -9, 4.2)], (29, 33), (4, -2), 190, 1, clima='sonho', soco=[(81.82, 0.10)], nome='ele mordeu',
          quem=dict(tito=ator((1.9, -9, 0.1), cara=[(0, 'cheio')], gestos=[g(81, ombro_d=1.2, ombro_e=1.2, cab=0.1), g(81.85, ombro_d=1.35, ombro_e=1.35, cab=-0.05), g(82.2, ombro_d=1.3, ombro_e=1.3, cab=0.06)]))),
    plano(82.44, 83.30, 'ilha', [(1.0, -13.2, 4.5), (1.4, -12.4, 4.4)], [(1.9, -9, 4.25), (1.9, -9, 4.25)], (32, 39), (-4, 0), 150, 1, clima='sonho', nome='comecou a chorar',
          quem=dict(tito=ator((1.9, -9, -0.1), cara=[(0, 'cheio'), (82.5, 'emocionado')], gestos=[g(82, ombro_d=0.8, cab=0.0), g(82.9, ombro_d=0.8, cab=-0.08, tomba=0.08)], treme=0.01))),
    plano(83.30, 85.18, 'ilha', [(3.2, -14.0, 3.2), (2.5, -12.6, 4.0)], [(1.8, -9, 4.0), (1.9, -9, 4.2)], (27, 34), (5, -3), 180, 1, clima='sonho', soco=[(84.74, 0.07)], nome='o gosto da padaria',
          quem=dict(tito=ator((1.9, -9, 0.12), cara=[(0, 'choro')], fala=(83.3, 85.1), gestos=[g(83, ombro_d=1.3, cab=0.05), g(84.1, ombro_d=1.5, cab=-0.08, tomba=0.1), g(84.75, ombro_d=1.3, cab=-0.12, tomba=-0.08)], treme=0.012))),
    plano(85.18, 87.04, 'ilha', [(-3.6, -14.4, 3.0), (-2.4, -12.4, 4.3)], [(-1.9, -9, 4.3), (-1.9, -9, 4.5)], (24, 36), (-7, 4), 200, 1, clima='sonho', soco=[(86.4, 0.12)], nome='filho do seu bento',
          quem=dict(kromo=ator((-1.9, -9, 0.05), cara=[(0, 'uau'), (85.9, 'choque'), (86.4, 'caido')], gestos=[g(85, vira=0.2), g(85.8, vira=0.0, cab=-0.05), g(86.38, cab=0.12, tronco=0.1), g(86.5, ombro_d=2.3, ombro_e=2.3, abre_d=0.15, abre_e=0.15, cab=-0.12)], pulos=[(86.42, 0.35, 0.5)]))),
    # ---- 87 a 103 s: a ilha tenta fazer os dois dormirem
    plano(87.04, 88.30, 'ilha', [(0.6, -8.8, 1.6), (-1.4, -8.4, 2.8)], [(-1.9, 1, 3.8), (-1.95, 1, 4.1)], (20, 22), (-6, 5), 360, 1, clima='sonho', segue='tito', nome='correu pro pedalinho',
          quem=dict(kromo=ator(trilha=[(86.8, -2.6, 15.5, 0), (88.5, -2.4, 3, 0)], passo=1.25, cara=[(0, 'empolgado'), (87.8, 'riso')], gestos=[g(86, ombro_e=1.3, **CORRE)]), tito=ator(trilha=[(86.8, 1.5, 16, 0), (88.5, 1.4, 3.4, 0)], passo=1.25, cara=[(0, 'choro_feliz')], gestos=[g(86, **CORRE)]))),
    plano(88.30, 89.78, 'ilha', [(-3.8, -9.0, 1.4), (-2.0, -8.4, 2.4)], [(-1.9, 1, 4.3), (-1.95, 1, 4.9)], (18, 20), (7, -6), 380, 1, clima='sonho', segue='tito', soco=[(88.42, 0.08)], treme=0.003, nome='a ilha tentou', acao=nuvens_atras(15.5, 7.2, 88.2),
          quem=dict(kromo=ator(trilha=[(88.0, -2.6, 13, 0), (90.0, -2.4, -1, 0)], passo=1.25, cara=[(0, 'panico')], gestos=[g(87, ombro_e=1.7, ombro_d=1.7, **CORRE), g(88.8, ombro_e=2.2, ombro_d=2.2, vira=0.7, **CORRE), g(89.4, ombro_e=1.7, ombro_d=2.2, **CORRE)]), tito=ator(trilha=[(88.0, 1.5, 13.4, 0), (90.0, 1.4, -0.4, 0)], passo=1.25, cara=[(0, 'choque')], gestos=[g(87, ombro_e=1.6, ombro_d=1.2, **CORRE), g(89.0, ombro_e=2.2, vira=-0.6, **CORRE)]))),
    plano(89.78, 91.22, 'ilha', [(1.8, -9.0, 4.6), (0.8, -8.2, 5.0)], [(0, 2, 3.2), (0, 2, 3.4)], (20, 22), (-5, 4), 340, 1, clima='sonho', soco=[(90.24, 0.10)], nome='uma rede', acao=rede_aparece(90.2),
          quem=dict(kromo=ator(trilha=[(89.6, -1.6, 9, 0), (90.35, -1.7, 3.3, 0), (91.4, -1.7, 3.6, 0)], passo=1.1, cara=[(0, 'grito2'), (90.25, 'choque')], gestos=[g(89, ombro_e=1.5, **CORRE), g(90.25, ombro_d=2.5, ombro_e=2.5, abre_d=0.3, abre_e=0.3, tronco=-0.22), g(90.9, ombro_d=1.2, ombro_e=1.2, tronco=0.1)], pulos=[(90.3, 0.3, 0.5)]),
                    tito=ator(trilha=[(89.6, 1.6, 9.4, 0), (90.4, 1.7, 3.4, 0), (91.4, 1.7, 3.7, 0)], passo=1.1, cara=[(0, 'grito2'), (90.3, 'choque')], gestos=[g(89, **CORRE), g(90.3, ombro_d=2.4, ombro_e=2.4, abre_d=0.3, abre_e=0.3, tronco=-0.2), g(90.95, ombro_d=0.8, ombro_e=0.8)], pulos=[(90.35, 0.3, 0.5)]))),
    plano(91.22, 92.76, 'ilha', [(-1.4, -13.0, 2.2), (-0.4, -12.0, 3.2)], [(0, -5, 5.2), (0, -5, 5.3)], (21, 23), (6, -6), 300, 1, clima='sonho', nome='musica de ninar', acao=mobile(0, -5.2, 8.3, 91.2),
          quem=dict(kromo=ator((-1.75, -5, 0.15), cara=[(0, 'choque'), (91.75, 'sono')], gestos=[g(91, cab=-0.2), g(91.8, cab=0.1, lado=0.1, tomba=0.2), g(92.3, cab=0.18, lado=-0.1, tomba=-0.2)]), tito=ator((1.75, -5, -0.15), cara=[(0, 'choque'), (91.85, 'sono')], gestos=[g(91, cab=-0.2), g(91.85, cab=0.12, lado=0.12, tomba=0.2), g(92.35, cab=0.2, lado=-0.12, tomba=-0.2)]))),
    plano(92.76, 94.32, 'ilha', [(1.0, -12.4, 2.0), (-0.4, -11.6, 3.0)], [(0, -3, 4.0), (0, -3, 4.3)], (19, 21), (-7, 6), 360, 1, clima='sonho', soco=[(93.22, 0.08)], treme=0.003, nome='travesseiros', acao=chuva_travesseiros(92.75),
          quem=dict(kromo=ator(trilha=[(92.5, -2.0, 0.4, 0), (94.5, -1.8, -4.6, 0)], passo=1.5, cara=[(0, 'panico'), (93.6, 'grito')], gestos=[g(92, tronco=0.2), g(93.1, ombro_d=2.7, ombro_e=2.7, tronco=0.35, cab=-0.2), g(93.8, ombro_d=2.5, ombro_e=2.7, tronco=0.25, cab=-0.2)]), tito=ator(trilha=[(92.5, 2.0, 0.8, 0), (94.5, 1.8, -4.4, 0)], passo=1.5, cara=[(0, 'grito2')], gestos=[g(92, tronco=0.2), g(93.2, ombro_d=2.7, ombro_e=2.7, tronco=0.35, cab=-0.2)]))),
    plano(94.32, 96.02, 'ilha', [(1.6, -30.6, 2.4), (2.6, -29.6, 3.6)], [(4.6, -20, 3.8), (4.6, -20, 4.2)], (23, 28), (5, -4), 360, 1, clima='sonho', soco=[(95.12, 0.06)], nome='o pedalinho ronca', acao=barco([(94, 4.5, PRAIA - 7.5, 0)], ronca=True),
          quem=dict(kromo=ator((0.4, -11.6, 0.35), z=-0.1, cara=[(0, 'caido')], gestos=[g(94, ombro_d=0.6, ombro_e=0.6), g(95.1, ombro_d=2.2, ombro_e=2.2)]), tito=ator((9.2, -11.6, -0.5), z=-0.1, cara=[(0, 'sono')], gestos=[g(94, tomba=0.15), g(95.2, tomba=-0.15, cab=0.15)]))),
    plano(96.02, 96.96, 'ilha', [(2.6, -13.6, 3.6), (2.2, -13.0, 4.1)], [(1.5, -9, 4.1), (1.5, -9, 4.3)], (28, 33), (-5, 3), 190, 1, clima='sonho', nome='bocejou', quem=dict(tito=ator((1.5, -9, 0.1), cara=[(0, 'sono'), (96.3, 'bocejo')], gestos=[g(95, cab=0.14), g(96.3, cab=-0.25, ombro_d=0.8, tronco=-0.06), g(96.8, cab=-0.15, ombro_d=0.8)]))),
    plano(96.96, 97.84, 'ilha', [(-0.6, -15.6, 3.0), (-0.2, -14.8, 3.7)], [(0.0, -9, 3.8), (0.0, -9, 4.1)], (21, 23), (5, -3), 290, 1, clima='sonho', curva='bate', soco=[(97.1, 0.10)], nome='belisquei',
          quem=dict(kromo=ator((-1.95, -9, 0.55), cara=[(0, 'maldoso')], gestos=[g(96, ombro_e=0.9, vira=0.2), g(97.02, ombro_e=1.55, tronco=0.16, vira=0.25), g(97.4, ombro_e=1.4, tronco=0.1, vira=0.25)]), tito=ator((1.65, -9, -0.15), cara=[(0, 'sono'), (97.12, 'ai')], gestos=[g(96, cab=0.2, tomba=0.15), g(97.12, abre_d=1.0, abre_e=1.0, tomba=-0.2, cab=-0.1)], pulos=[(97.12, 0.35, 0.8)]))),
    plano(97.84, 98.42, 'ilha', [(-2.8, -13.6, 3.8), (-2.5, -13.0, 4.2)], [(-2.0, -9, 4.4), (-2.0, -9, 4.5)], (30, 33), (-4, 2), 180, 1, clima='sonho', nome='doeu?', quem=dict(kromo=ator((-2.0, -9, 0.2), cara=[(0, 'uau')], fala=(97.86, 98.36), gestos=[g(97, tronco=0.12), g(97.9, tronco=0.16, cab=-0.06, tomba=0.12)]))),
    plano(98.42, 99.06, 'ilha', [(2.9, -13.4, 3.6), (2.6, -12.8, 4.0)], [(2.0, -9, 4.2), (2.0, -9, 4.3)], (29, 33), (4, -4), 180, -1, clima='sonho', curva='bate', soco=[(98.46, 0.10)], nome='doeu!', quem=dict(tito=ator((2.0, -9, -0.1), cara=[(0, 'berro')], fala=(98.4, 99.0), gestos=[g(98, tronco=-0.05), g(98.45, tronco=0.18, ombro_d=0.8, ombro_e=0.8, cab=-0.1)], treme=0.02))),
    plano(99.06, 100.18, 'ilha', [(0.6, -16.4, 1.8), (0.2, -15.6, 2.9)], [(0, -9, 4.1), (0, -9, 4.7)], (20, 21), (-5, 4), 320, 1, clima='sonho', soco=[(99.46, 0.09)], nome='e de verdade',
          quem=dict(kromo=ator((-1.75, -9, 0.25), cara=[(0, 'empolgado')], fala=(99.08, 99.95), gestos=[g(98, tronco=0.12), g(99.45, ombro_d=2.8, ombro_e=2.8, tronco=-0.05)], pulos=[(99.45, 0.42, 1.2)]), tito=ator((1.75, -9, -0.25), cara=[(0, 'riso')], gestos=[g(98, tronco=0.1), g(99.5, ombro_d=2.8, ombro_e=2.8)], pulos=[(99.5, 0.42, 1.2)]))),
    plano(100.18, 101.62, 'lago', [(-4.4, -10.4, 2.6), (-3.6, -10.0, 4.0)], [(0.9, 0.6, 3.9), (0.9, 1.0, 4.4)], (22, 24), (5, -3), 760, 1, clima='noite_l', segue='kromo', nome='a noite inteira', acao=barco(B73, ('kromo', 'tito'), 14),
          quem=dict(kromo=ator(trilha=lugar_no_barco(B73, -1), z=-0.37, passo=0, cara=[(0, 'bravo')], gestos=[s(100, tronco=0.12), s(100.9, tronco=0.2)]), tito=ator(trilha=lugar_no_barco(B73, 1), z=-0.27, passo=0, cara=[(0, 'sono'), (101.1, 'bravo')], gestos=[s(100, tomba=0.15), s(101.1, tronco=0.18)]))),
    plano(101.62, 102.72, 'lago', [(-2.2, -7.0, 4.6), (-1.6, -6.6, 4.8)], [(1.0, 0, 4.0), (1.05, 0, 4.1)], (26, 29), (-6, 4), 560, 1, clima='noite_l', segue='kromo', soco=[(101.76, 0.08), (102.25, 0.07)], nome='beliscando', acao=barco(B74, ('kromo', 'tito'), 14),
          quem=dict(kromo=ator(trilha=lugar_no_barco(B74, -1), z=-0.37, passo=0, cara=[(0, 'maldoso'), (102.22, 'ai')], gestos=[s(101, vira=0.4), s(101.75, ombro_e=0.9, vira=0.5), s(102.22, vira=0.2, tomba=0.22)]), tito=ator(trilha=lugar_no_barco(B74, 1), z=-0.27, passo=0, cara=[(0, 'sono'), (101.78, 'ai'), (102.2, 'maldoso')], gestos=[s(101, vira=-0.2), s(101.8, tomba=-0.2, vira=-0.2), s(102.2, ombro_d=0.9, vira=-0.5)]))),
    # ---- 103 a 114 s: o Seu Bento na margem
    plano(102.72, 104.62, 'lago', [(3.0, -9.6, 5.2), (2.4, -8.2, 5.0)], [(0.4, 8, 4.4), (0.2, 8, 4.6)], (22, 24), (-3, 2), 260, 1, clima='aurora', nome='de manha', acao=barco(B75, ('kromo', 'tito'), 9),
          quem=dict(bento=ator((3.3, -1.4, FR + 0.12), cara=[(0, 'triste')], gestos=[g(102, cab=0.18), g(103.8, cab=0.08, vira=0.1)]), kromo=ator(trilha=lugar_no_barco(B75, -1), z=-0.37, passo=0, cara=[(0, 'neutro')], gestos=[s(102)]), tito=ator(trilha=lugar_no_barco(B75, 1), z=-0.27, passo=0, cara=[(0, 'neutro')], gestos=[s(102)]))),
    plano(104.62, 105.58, 'lago', [(0.4, 6.4, 3.2), (0.9, 5.6, 4.3)], [(2.2, -1.4, 4.7), (2.2, -1.4, 5.0)], (23, 26), (5, -2), 260, 1, clima='aurora', nome='com o rolo', quem=dict(bento=ator((2.2, -1.4, FR - 0.1), cara=[(0, 'severo'), (105.1, 'triste')], gestos=[g(104, ombro_d=0.5, cab=0.1), g(105.0, ombro_d=0.4, cab=0.16, tomba=0.06)]))),
    plano(105.58, 106.46, 'lago', [(3.4, 5.2, 5.0), (2.9, 3.8, 5.2)], [(2.2, -1.4, 5.2), (2.2, -1.4, 5.25)], (30, 42), (-3, 2), 190, 1, clima='aurora', curva='bate', soco=[(105.98, 0.08)], nome='ele viu o tito', quem=dict(bento=ator((2.2, -1.4, FR + 0.05), cara=[(0, 'triste'), (105.8, 'choque2'), (106.2, 'emocionado')], gestos=[g(105, cab=0.14), g(105.8, cab=-0.06, tronco=-0.05)], treme=0.008))),
    plano(106.46, 107.52, 'lago', [(-1.8, -5.4, 1.3), (-1.2, -4.8, 1.0)], [(2.4, -2.0, 1.5), (2.0, -2.1, 0.7)], (25, 28), (6, -4), 200, 1, clima='aurora', soco=[(106.84, 0.09)], nome='o rolo caiu', acao=rolo_cai(3.0, -2.9, 106.82, 3.2), quem=dict(bento=ator((3.1, -1.0, FR + 0.4), cara=[(0, 'emocionado')], gestos=[g(106, ombro_d=0.3), g(106.6, ombro_d=0.1)]))),
    plano(107.52, 108.12, 'lago', [(1.0, 4.4, 4.2), (1.5, 3.6, 4.6)], [(2.2, -1.4, 5.1), (2.2, -1.4, 5.2)], (27, 31), (-5, 3), 210, 1, clima='aurora', curva='bate', soco=[(107.68, 0.10)], nome='ele chorou', acao=jatos((2.2, -1.4, 5.3, FR, 107.62)), quem=dict(bento=ator((2.2, -1.4, FR), cara=[(0, 'emocionado'), (107.64, 'berreiro')], gestos=[g(107), g(107.66, cab=-0.18, abre_d=0.9, abre_e=0.9)], treme=0.03))),
    plano(108.12, 109.02, 'lago', [(1.6, -7.0, 2.4), (1.0, -7.2, 3.2)], [(0, 0, 3.8), (0, 0, 4.0)], (23, 26), (5, -3), 280, -1, clima='aurora', segue='tito', nome='o tito chorou', quem=dict(tito=ator(trilha=[(107.9, -1.4, 3.4, 0.1), (109.2, -0.6, -2.8, 0.1)], z=-0.1, passo=1.2, cara=[(0, 'choro_feliz'), (108.55, 'berreiro')], gestos=[g(107, ombro_d=1.6, ombro_e=1.6, abre_d=0.4, abre_e=0.4, tronco=0.15)]))),
    plano(109.02, 109.68, 'lago', [(-1.6, -6.2, 3.6), (-1.2, -5.6, 4.2)], [(-2.2, -1, 4.5), (-2.2, -1, 4.6)], (29, 33), (-5, 3), 190, 1, clima='aurora', curva='bate', soco=[(109.24, 0.10)], nome='eu chorei', acao=jatos((-2.2, -1, 4.7, 0.1, 109.2)), quem=dict(kromo=ator((-2.2, -1, 0.1), cara=[(0, 'emocionado'), (109.2, 'berreiro')], gestos=[g(108), g(109.22, cab=-0.2, abre_d=0.8, abre_e=0.8)], treme=0.03))),
    plano(109.68, 112.46, 'lago', [(-3.0, -9.4, 3.4), (-1.8, -8.6, 4.8)], [(0.7, -1.2, 4.2), (0.9, -1.2, 4.6)], (23, 28), (-5, 3), 330, 1, clima='aurora', nome='o abraco',
          quem=dict(bento=ator((2.2, -1.5, W + 0.12), cara=[(0, 'choro_feliz')], gestos=[g(109, ombro_d=1.25, ombro_e=1.25, abre_d=0.12, abre_e=0.12, cab=0.12, vira=0.7), g(111, ombro_d=1.3, ombro_e=1.3, abre_d=0.08, abre_e=0.08, lado=0.05, tomba=0.12, cab=0.16, vira=0.7), g(111.8, ombro_d=1.3, ombro_e=1.3, abre_d=0.08, abre_e=0.08, lado=-0.05, cab=0.12, vira=0.7)]),
                    tito=ator((0.90, -1.5, FX), z=0.0, cara=[(0, 'choro_feliz')], gestos=[g(109, abre_d=0.45, abre_e=0.45, ombro_d=0.5, ombro_e=0.5, vira=-1.0), g(111, abre_d=0.5, abre_e=0.5, ombro_d=0.6, ombro_e=0.6, vira=-1.05, tomba=0.12)]),
                    kromo=ator((-0.9, 2.0, 0.15), z=-0.2, cara=[(0, 'choro'), (110.7, 'emocionado')], gestos=[g(109, cab=0.1), g(110.6, vira=-0.2, ombro_e=0.3)]))),
    plano(112.46, 113.82, 'lago', [(-2.4, -6.4, 3.8), (-2.0, -5.4, 4.3)], [(-2.6, -0.8, 4.4), (-2.6, -0.8, 4.5)], (28, 35), (4, -2), 170, 1, clima='aurora', nome='saudade de casa', quem=dict(kromo=ator((-2.6, -0.8, 0.05), cara=[(0, 'emocionado'), (113.0, 'choro_feliz')], gestos=[g(112, vira=0.2), g(112.9, vira=0.0, tomba=0.12, cab=-0.04)]))),
    # ---- 114 a 128 s: o prêmio e o arrepio
    plano(113.82, 114.58, 'praca', [(1.4, -6.4, 2.6), (0.9, -5.6, 3.6)], [(0.2, 3.4, 4.8), (0.1, 3.4, 5.0)], (21, 23), (-4, 2), 340, 1, nome='o prefeito', acao=confete('confete', 0, 2.5),
          quem=dict(prefeito=ator((2.0, 3.4, -0.75), z=0.7, cara=[(0, 'orgulho')], gestos=[g(113, ombro_d=1.2), g(114.2, ombro_d=1.5)]), kromo=ator((-2.1, 3.2, 0.5), z=0.7, cara=[(0, 'uau')], gestos=[g(113, cab=-0.05), g(114.3, tronco=0.12)]), cida=ator((4.9, 5.8, -0.3), z=0.7, cara=[(0, 'riso')], gestos=[g(113, ombro_d=1.3, ombro_e=1.3)]), marcao=ator((-4.9, 5.8, 0.3), z=0.7, cara=[(0, 'riso')], gestos=[g(113, ombro_d=2.5, ombro_e=2.5)]))),
    plano(114.58, 115.22, 'praca', [(-1.0, -4.8, 2.4), (-0.8, -4.2, 3.2)], [(-0.2, 3.2, 4.9), (-0.2, 3.2, 5.2)], (22, 25), (6, -3), 320, 1, curva='bate', soco=[(114.66, 0.08)], nome='uma medalha', acao=confete('confete', 0, 2.5),
          quem=dict(prefeito=ator((3.0, 4.0, -0.5), z=0.7, cara=[(0, 'riso')], gestos=[g(113, ombro_d=1.2, ombro_e=1.2), g(114.8, ombro_d=1.5, ombro_e=1.5, abre_d=0.2, abre_e=0.2)]), kromo=ator((-0.6, 2.8, 0.1), z=0.7, cara=[(0, 'riso')], gestos=[g(114), g(114.66, ombro_d=2.8, ombro_e=2.8, abre_d=0.2, abre_e=0.2)], pulos=[(114.66, 0.42, 1.0)]), cida=ator((4.9, 6.0, -0.3), z=0.7, cara=[(0, 'riso')], gestos=[g(113, ombro_d=1.3, ombro_e=1.3)]), marcao=ator((-4.4, 5.8, 0.3), z=0.7, cara=[(0, 'empolgado')], gestos=[g(113, ombro_d=2.5, ombro_e=2.5)], pulos=[(114.7, 0.4, 0.5)]))),
    plano(115.22, 116.38, 'ilha', [(-3.6, -21.0, 2.0), (-1.4, -18.4, 2.8)], [(0, -8, 3.0), (0, -8, 3.0)], (19, 21), (-5, 3), 260, 1, clima='dia_i', soco=[(115.66, 0.09)], nome='interditada', quem={}),
    plano(116.38, 118.72, 'padaria', [(1.6, -12.8, 3.0), (-0.2, -11.6, 4.3)], [(0, -3.4, 4.2), (0, -3.4, 4.6)], (21, 23), (4, -2), 330, 1, clima='padaria', soco=[(117.14, 0.06)], nome='rosquinha gratis',
          quem=dict(bento=ator((1.9, -2.6, -0.25), cara=[(0, 'simpatico'), (117.1, 'riso')], gestos=[g(116, ombro_d=1.3, ombro_e=1.3), g(117.1, ombro_d=1.4, ombro_e=1.4, vira=-0.35, tronco=0.06), g(118.2, ombro_d=1.35, ombro_e=1.35, vira=-0.15, tomba=0.08)]), kromo=ator((-2.4, -4.6, 0.65), cara=[(0, 'uau'), (117.5, 'empolgado')], gestos=[g(116, vira=0.2), g(117.4, ombro_d=0.9, ombro_e=0.9, vira=0.1)], pulos=[(117.5, 0.35, 0.5), (118.0, 0.35, 0.5)]), tito=ator((-0.5, 0.2, 0.1), z=1.5, cara=[(0, 'riso')], gestos=[g(116, ombro_e=2.4), g(117.3, ombro_e=2.4, ombro_d=2.4)]))),
    plano(118.72, 120.92, 'lago', [(6.6, 8.6, 5.4), (7.6, 10.2, 5.0)], [(7.0, 40, 9.5), (6.4, 40, 10.5)], (22, 25), (4, -3), 200, 1, clima='tarde', nome='ate hoje', quem=dict(kromo=ator((8.9, 16.8, FR + 0.25), z=0.39, cara=[(0, 'neutro')], gestos=[g(118, vira=0.2), g(120, vira=0.35, tomba=0.08)]))),
    plano(120.92, 122.50, 'lago', [(6, 40, 13), (3, 58, 22)], [(0, 92, 19), (0, 92, 27)], (22, 25), (-6, 4), 0, 1, clima='noite_l', soco=[(121.94, 0.07)], nome='viver os sonhos', quem={}),
    plano(122.50, 124.50, 'padaria', [(-2.6, -10.4, 2.8), (-1.6, -9.2, 4.0)], [(-0.9, -3.2, 4.1), (-0.9, -3.2, 4.4)], (23, 26), (-4, 3), 250, 1, clima='padaria', soco=[(124.0, 0.05)], nome='toda rosquinha', quem=dict(kromo=ator((0, -3.2, -0.15), cara=[(0, 'simpatico'), (123.7, 'empolgado')], olha=[(123.6, -50, 20)], gestos=[g(122, ombro_d=0.5), g(123.5, ombro_d=1.4, vira=-0.25, tomba=0.1), g(124.1, ombro_d=1.5, vira=-0.3, cab=0.1)]))),
    plano(124.50, 125.98, 'padaria', [(0.5, -11.4, 4.6), (0.2, -10.2, 4.4)], [(0.1, -6.2, 4.0), (0.1, -6.2, 4.05)], (24, 28), (5, -4), 130, 1, clima='padaria', soco=[(125.58, 0.12)], nome='ja vem mordida', acao=rosquinha_final, quem={}),
    plano(125.98, 128.1, 'padaria', [(-2.6, -10.0, 3.8), (-1.6, -8.8, 4.4)], [(-1.0, -3.2, 4.2), (-0.8, -3.2, 4.4)], (24, 31), (-7, 4), 200, 1, clima='padaria', curva='bate', soco=[(126.05, 0.10)], treme=0.002, nome='arrepio', quem=dict(kromo=ator((0, -3.2, -0.05), cara=[(0, 'empolgado'), (126.02, 'choque'), (127.0, 'psiu')], olha=[(126.5, -70, 0), (126.9, 70, 0), (127.3, 0, 0)], gestos=[g(125, ombro_d=1.4, vira=-0.2), g(126.05, ombro_d=1.35, cab=-0.1, tronco=-0.08), g(127.0, ombro_d=1.35, cab=0.06, tronco=0.1)], treme=0.02))),
]

for p_ in HISTORIA:                                                       # de dia, com sol, a luz de perto clareava demais os rostos
    if p_['lugar'] == 'praca':
        p_['luz'] *= 0.68
    if p_['lugar'] == 'ilha':
        p_['luz'] *= 1.25

# nome do plano -> o que aparece nele (objetos de mão e grupos do cenário)
_fuga = ['rosq_km', 'rolo_b']
MOSTRA = {
    'a ilha': [], 'volta chorando': ['cisne_acordado'], 'seu zeca': ['cetro', 'trono'], 'foi rei': ['cetro', 'trono'], 'vossa majestade': ['almofada'], 'dona cida': [], 'marcao conversa': ['vaso_m', 'canteiro'], 'era arvore': ['folhas_m', 'canteiro'],
    'alguem pergunta': ['microfone'], 'mordeu': ['rosq_boca'], 'amostra gratis': ['rosq_km', 'rolo_b'], 'nao era': [], 'da vitrine': ['rosq_km', 'rolo_b'], 'correndo atras': _fuga, 'pela praca': _fuga, 'pela feira': _fuga, 'pelo cais': _fuga, 'pulou no pedalinho': ['rosq_km', 'cisne_acordado'],
    'pedalei': ['rosq_km', 'rolo_b', 'cisne_acordado'], 'escureceu': ['cisne_acordado'], 'dormi': ['rede'], 'cantor': ['mic_c'], 'tinha a mordida': ['rosq_km'], 'acordado': ['rosq_km'], 'ninguem envelhece': ['foto_t'], 'dei a rosquinha': ['rosq_km'], 'ele mordeu': ['rosq_tboca'], 'o gosto da padaria': ['rosq_tm'],
    'o pedalinho ronca': ['cisne_dormindo'], 'a noite inteira': ['cisne_acordado'], 'beliscando': ['cisne_acordado'], 'de manha': ['cisne_acordado', 'rolo_b'], 'com o rolo': ['rolo_b'], 'ele viu o tito': ['rolo_b'], 'o prefeito': ['festa', 'medalha_p'], 'uma medalha': ['festa', 'medalha'], 'interditada': ['interdita'],
    'rosquinha gratis': ['bandeja_b', 'touca_t', 'medalha'], 'toda rosquinha': ['rosq_k'], 'arrepio': ['rosq_km']}


CEU_DE_ESTRELAS = ('noite_l', 'sonho', 'lua', 'cama_c')


def balanca(o, forca, escala, semente):
    """Balanço sem fim, por ruído na curva: não precisa de uma chave por quadro."""
    for fc in M.r6.curvas(o):
        if fc.data_path == 'location':
            m = fc.modifiers.new('NOISE')
            m.strength, m.scale, m.phase = forca, escala, semente * 13 + fc.array_index * 50


CENARIO_DO_CLIMA = {'lua': 'LUA', 'parque_c': 'PARQUE', 'campo_c': 'CAMPO', 'palco_c': 'PALCO', 'posse': 'ESCOLA', 'quintal_c': 'QUINTAL', 'cama_c': 'CAMA'}


def so_o_cenario(J, meus):
    """Nas `vidas` há 7 cenários lado a lado. Esconde os que nenhum plano desta rodada usa (eram recalculados em todo quadro)."""
    if not all(p['clima'] in CENARIO_DO_CLIMA for p in meus):
        return
    import bpy
    from lugares_ilha import __dict__ as Lu
    centros = {c: Lu[n] for c, n in CENARIO_DO_CLIMA.items()}
    usados = {centros[p['clima']] for p in meus}
    M.cenario(True)
    bpy.context.view_layer.update()
    gente = {x for j in J.values() for x in (j['raiz'], *j['raiz'].children_recursive)}
    n = 0
    for o in bpy.data.objects:
        if o in gente or o.type not in ('MESH', 'CURVE', 'FONT'):
            continue
        v = o.matrix_world.translation
        if abs(v.y - 500) < 60 or min(centros.values(), key=lambda c: abs(c - v.x)) in usados:
            continue
        if o.animation_data:
            o.animation_data_clear()
        o.hide_render = True
        n += 1
    print(f'cenários escondidos: {n} peças', flush=True)


def mostra(J, meus):
    """Esconde o que não é do plano e devolve ao lugar tudo o que outro plano mexeu."""
    m = M.mat('agua_lagrima', '#8fdcff', 0.06, emissao=0.25, relevo=False)
    O['gotas'] = [M.forma('gota_choro', 'esfera', FORA, m, (1, 1, 1.25), radius=0.15, segments=12, ring_count=8) for _ in range(72)]
    todos = {**Ob.objetos(J), **GRUPOS}
    for p in meus:
        f = p['f'][0]
        mostra_ = MOSTRA.get(p['nome'], [])
        for nome, objs in todos.items():
            for o in objs:
                o.hide_render = nome not in mostra_ and not (nome == 'noite' and p['clima'] in CEU_DE_ESTRELAS)
                chave(o, 'hide_render', f)
        for n in ('cisne', 'rolo_cai', 'mobile', 'nuvem_pao', 'rosq_i', 'rosq_m', 'rosq_v', 'rosq_p', 'final_m', 'bola_j', 'osso', 'rede2'):
            if n in O:
                O[n].location = FORA
                chave(O[n], 'location', f)
        for n in ('gotas', 'respingo', 'bolhas', 'trav', 'cheiro', 'confete', 'confete_v', 'bolhas_c'):
            for o in O.get(n, []):
                o.location = FORA
                chave(o, 'location', f)
        for o in O.get('brilhos', []):                                  # nenhuma luzinha entre a câmera e o rosto
            if p['segue']:
                break
            b, perto = M.V(o['p']), False
            for i in (0, 1):
                eixo = p['mira'][i] - p['cam'][i]
                u = min(1.0, max(0.0, (b - p['cam'][i]).dot(eixo) / eixo.length_squared))
                perto |= (b - p['cam'][i] - eixo * u).length < 2.0
            o.hide_render = perto
            chave(o, 'hide_render', f)
        for n in ('nuvens', 'nuvens_c'):
            for o in O.get(n, []):
                o.location, o.scale = o['p'], (1, 1, 1)
                chave(o, 'location', f)
                chave(o, 'scale', f)
    so_o_cenario(J, meus)
    qps = M.cs.QPS
    for k, o in enumerate(O.get('brilhos', [])):
        chave(o, 'location', 1)
        balanca(o, 1.6, 2.2 * qps, k)
    if 'nuvem_ilha' in O:
        chave(O['nuvem_ilha'], 'location', 1)
        balanca(O['nuvem_ilha'], 2.5, 3.0 * qps, 3)


if __name__ == '__main__':
    G.Lg.LUGARES['mostra'] = mostra
    M.roda(HISTORIA, G.Lg.LUGARES)
