"""O Short S04, "preso no armário com a minha crush", em 3D: os planos, em segundos da narração com a Ana.

Parte 1: 0 a 48,2 s. O trecho de 48,2 a 77,2 s é a cena do armário já aprovada (producao/testes/2026-12-16-bonecos-blocos/cena_viva.py).
Uso: ver motor.py. Lugares da parte 1: corredor, rua, quarto, sala_prof.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lugares as Lg  # noqa: E402
import motor as M  # noqa: E402
from motor import FR, FX, W, ator, chave, plano  # noqa: E402

O = Lg.OBJ


def g(t, **k):
    return (t, k)


# ---------------------------------------------------------------- o que se mexe no cenário

def pum(ctx, f, t):
    """A campainha afunda e solta a nuvem verde."""
    t0 = 12.55
    b = O['campainha']
    b.location.y = -0.40 + (0.07 if 12.4 < t < 13.2 else 0.0)
    chave(b, 'location', f)
    for k, o in enumerate(O['pum']):
        u = (t - t0 - 0.03 * k) / 1.0
        if u <= 0:
            o.location = (500, 500, 0)
        else:
            a, e, r = k * 2.4, 1 - (1 - min(1, u)) ** 3, (k / 8) ** 0.5
            o.location = (5.7 + 0.85 * r * e * math.cos(a), -0.7 - 0.9 * e, 2.6 + 1.0 * e + 0.6 * r * e * math.sin(a))
            o.scale = (max(0.02, (0.3 + 1.2 * e) * (1 - max(0, u - 0.75) * 1.6)),) * 3
        chave(o, 'location', f)
        chave(o, 'scale', f)


def flutua(ctx, f, t):
    """Os balões sobem e balançam, cada um no seu tempo."""
    for k, o in enumerate(O['baloes'] + O['baloes_perto']):
        x, y, z = o['p']
        o.location = (x + 0.22 * math.sin(t * 1.1 + k), y + 0.18 * math.sin(t * 0.9 + k * 1.7), z + 0.28 * math.sin(t * 1.3 + k * 0.7))
        chave(o, 'location', f)


def sopra(ctx, f, t):
    flutua(ctx, f, t)
    for nome, fase, t0 in (('balao_k', 0.0, 40.9), ('balao_a', 0.35, 40.9)):
        u = max(0.0, min(1.0, (t - t0) / 1.5))
        e = 0.32 + 0.42 * u + 0.06 * math.sin((t + fase) * 14)
        o = O[nome]
        o.scale = (e, e, e * 1.08)
        chave(o, 'scale', f)


def relogio(ctx, f, t):
    flutua(ctx, f, t)
    m = min(60.0, 58.6 + 1.4 * M.cs.suave((t - 42.6) / 0.8))
    for nome, a in (('ponteiro_minuto', m * 6), ('ponteiro_hora', 120 + m * 0.5)):
        O[nome].rotation_euler = (0, -math.radians(a), 0)
        chave(O[nome], 'rotation_euler', f)


def bate_porta(ctx, f, t):
    """A porta do armário treme um pouquinho: tem gente dentro."""
    O['dobradica'].rotation_euler = (0, 0, math.radians(20 + 1.6 * math.sin(t * 9) * math.exp(-((t - 1.0) / 0.9) ** 2)))
    chave(O['dobradica'], 'rotation_euler', f)


def objetos(J):
    """Objetos de mão: {nome: [objetos]}. Só aparecem nos planos que pedem."""
    import bpy
    out = {}

    def novo(nome, fz):
        antes = set(bpy.data.objects)
        fz()
        out[nome] = [o for o in bpy.data.objects if o not in antes]
    if 'kromo' in J:
        novo('caderno', lambda: Lg.caderno(J['kromo']))
        novo('balao_k', lambda: Lg.balao_na_boca(J['kromo'], '#ffcf1f', 'balao_k'))
    if 'ana' in J:
        novo('balao_a', lambda: Lg.balao_na_boca(J['ana'], '#f0302a', 'balao_a'))
    return out


# ---------------------------------------------------------------- os planos

PRESOS = dict(kromo=ator((-10.7, 0.1, 1.07), z=-0.45, cara=[(0, 'psiu'), (1.0, 'panico'), (2.3, 'travesso')], olha=[(0, 0, 0), (0.7, 50, 0), (1.2, -40, 0), (1.9, 0, 0)], gestos=[g(0, tomba=0.12), g(1.8, tomba=-0.12), g(2.6, tomba=0.1)]),
              ana=ator((-11.7, 0.5, 1.07), z=1.2, cara=[(0, 'choque'), (1.3, 'psiu'), (2.3, 'riso')], olha=[(0, 0, 0), (0.9, -40, 0), (1.7, 30, 0)], gestos=[g(0, tomba=-0.14), g(1.7, tomba=0.14), g(2.5, tomba=-0.1)]))

HISTORIA = [
    # ---- 0 a 5 s: a situação
    plano(0.0, 1.85, 'corredor', [(1.6, -8.4, 4.9), (-2.6, -4.7, 4.4)], [(-7.8, -1.4, 4.4), (-9.0, -1.2, 4.3)], (22, 28), (-5, -2), 200, 1, clima='dentro', quem=PRESOS, acao=bate_porta, nome='presos'),
    plano(1.85, 3.25, 'corredor', [(-4.2, -3.7, 4.9), (-4.7, -3.4, 5.0)], [(-10.8, 0.15, 4.9), (-10.8, 0.15, 4.95)], (30, 35), (3, -2), 110, 1, clima='dentro', quem=PRESOS, acao=bate_porta, soco=[(2.72, 0.07)], nome='olhos'),
    plano(3.25, 5.05, 'rua', [(0.5, -8.4, 3.9), (-0.2, -7.8, 4.2)], [(-1.0, -3.2, 4.5), (-1.0, -3.2, 4.6)], (27, 32), (4, -3), 230, 1, foco=0.6, soco=[(4.45, 0.07)], nome='culpa',
          quem=dict(kromo=ator((-1.0, -3.2, 0.1), cara=[(0, 'travesso'), (3.9, 'orgulho')], gestos=[g(3.2, cab=0.1), g(3.55, abre_d=1.0, abre_e=1.0, ombro_d=0.5, ombro_e=0.5, tomba=0.16), g(4.4, abre_d=0.3, abre_e=0.3, tomba=-0.14, cab=0.06)]))),
    # ---- 5 a 24 s: a vizinha rival
    plano(5.05, 8.0, 'rua', [(-6.2, 4.2, 2.6), (-1.6, 4.6, 7.4)], [(-0.4, 9.0, 2.6), (4.8, 10.0, 3.8)], (20, 23), (-4, 2), 300, 1, nome='muro',
          quem=dict(ana=ator((4.8, 10.2, -0.85), cara=[(0, 'travesso'), (6.8, 'riso')], gestos=[g(5, ombro_d=0.2), g(6.4, ombro_d=2.7, abre_d=0.2), g(6.8, ombro_d=2.7, abre_d=0.6), g(7.1, ombro_d=2.7, abre_d=0.1), g(7.4, ombro_d=2.7, abre_d=0.6)], pulos=[(6.5, 0.4, 0.5), (7.2, 0.4, 0.4)]))),
    plano(8.0, 10.4, 'rua', [(0.0, -1.6, 5.6), (0.0, -0.4, 5.2)], [(0, 8, 4.4), (0, 8, 4.4)], (20, 22), (-6, 6), 320, 'cima', soco=[(8.85, 0.06)], nome='rivais',
          quem=dict(kromo=ator((-2.75, 7.4, 0.35), cara=[(0, 'bravo'), (9.3, 'desconfiado')], gestos=[g(8, tronco=0.16, vira=0.1), g(8.8, tronco=0.22, vira=0.3, tomba=0.12), g(9.6, tronco=0.05, vira=-0.1)]),
                    ana=ator((2.3, 7.4, -0.3), cara=[(0, 'bravo'), (9.2, 'maldoso')], gestos=[g(8, tronco=0.16, vira=-0.05), g(8.9, tronco=0.22, vira=-0.2, tomba=-0.12), g(9.6, tronco=0.05, vira=0.15, tomba=0.15)]))),
    plano(10.4, 13.55, 'rua', [(9.8, -9.4, 3.0), (9.0, -8.2, 3.6)], [(4.7, -0.9, 3.7), (4.9, -0.8, 3.9)], (21, 23), (5, -3), 330, 1, acao=pum, soco=[(12.9, 0.10)], nome='campainha',
          quem=dict(kromo=ator((3.3, -1.9, 2.0), cara=[(0, 'travesso'), (12.0, 'maldoso'), (12.75, 'riso')], gestos=[g(10, vira=-0.5, tronco=0.1), g(11.2, vira=-0.9, ombro_e=0.6), g(12.2, vira=-0.2, ombro_e=1.0), g(12.4, ombro_e=1.5, vira=-0.2, tronco=0.12), g(12.85, vira=-1.0, ombro_e=0.5, ombro_d=0.9, tronco=0.25), g(13.2, vira=-1.0, ombro_e=0.5, ombro_d=0.9, tronco=0.0)], pulos=[(12.9, 0.35, 0.35)]),
                    ana=ator((7.5, 2.4, 0.1), cara=[(0, 'cantarola'), (12.75, 'choque')], gestos=[g(10, vira=0.3), g(12.75, ombro_d=2.2, ombro_e=2.2, tronco=-0.15)], pulos=[(12.8, 0.4, 0.5)]))),
    plano(13.55, 16.25, 'quarto', [(5.2, -6.6, 2.8), (3.2, -5.2, 3.4)], [(0.6, 4.0, 3.7), (-0.1, 4.0, 4.1)], (20, 23), (-6, 3), 260, 1, soco=[(15.3, 0.08)], nome='porta virada',
          quem=dict(kromo=ator(trilha=[(13.5, -0.4, 1.2, FR), (14.7, -0.4, 1.2, FR), (15.1, -0.5, 0.6, 0.5)], cara=[(0, 'desconfiado'), (14.9, 'choque')], gestos=[g(13.5, cab=-0.2, tomba=0.2), g(14.2, ombro_d=2.4, tomba=-0.3), g(14.75, tronco=0.15), g(15.0, ombro_d=2.3, ombro_e=2.3, abre_d=0.3, abre_e=0.3, tronco=-0.1)], pulos=[(15.05, 0.35, 0.6)]),
                    ana=ator((3.6, 3.4, 0.15), cara=[(0, 'travesso'), (14.9, 'riso')], gestos=[g(13.5, ombro_e=0.7, tomba=0.1), g(15.0, ombro_d=0.9, ombro_e=0.9, tronco=0.25), g(15.4, ombro_d=0.9, ombro_e=0.9, tronco=0.0)], pulos=[(15.2, 0.3, 0.25)]))),
    plano(16.25, 18.35, 'quarto', [(1.6, -2.4, 3.8), (2.5, -1.6, 4.2)], [(3.6, 3.4, 4.2), (3.6, 3.4, 4.3)], (28, 34), (5, -2), 170, 1, foco=0.4, soco=[(17.15, 0.06)], nome='marceneiro',
          quem=dict(ana=ator((3.5, 3.4, -0.2), cara=[(0, 'orgulho'), (17.3, 'travesso')], gestos=[g(16, abre_d=0.6, abre_e=0.6, tomba=0.12, cab=-0.1), g(17.1, ombro_d=1.9, tomba=-0.14, cab=-0.05), g(17.8, ombro_d=1.2, tomba=0.1)]))),
    plano(18.35, 20.5, 'rua', [(0.4, -15.0, 4.6), (0.0, -12.2, 3.4)], [(0, 0, 3.0), (0, 0, 2.9)], (20, 21), (3, 0), 380, 1, nome='placar', curva='bate',
          quem=dict(kromo=ator((-4.1, -1.2, 0.35), cara=[(0, 'desconfiado')], gestos=[g(18, vira=0.5), g(19.2, vira=0.8, ombro_e=0.9), g(20, vira=0.2)]), ana=ator((4.0, -1.2, -0.3), cara=[(0, 'orgulho')], gestos=[g(18, vira=-0.5), g(19, ombro_d=1.6, vira=-0.7), g(19.8, ombro_d=0.4, abre_e=0.5)]))),
    plano(20.5, 23.35, 'rua', [(-2.9, -5.0, 1.9), (2.5, -4.6, 1.8)], [(-1.9, 0, 1.65), (1.75, 0, 1.6)], (23, 26), (-5, 4), 190, 1, soco=[(21.55, 0.06), (22.75, 0.09)], nome='numeros', quem={}),
    plano(23.35, 24.4, 'rua', [(-3.0, -8.0, 3.4), (-2.6, -7.4, 3.8)], [(-0.9, -2.4, 4.0), (-0.8, -2.4, 4.2)], (24, 26), (-7, -4), 260, 1, foco=0.8, nome='pra ela', curva='bate',
          quem=dict(kromo=ator((-2.2, -3.2, -0.1), cara=[(0, 'bravo')], gestos=[g(23, ombro_d=0.9, ombro_e=0.9, cab=0.12), g(23.8, ombro_d=0.9, ombro_e=0.9, cab=0.2, vira=0.15)]), ana=ator((2.0, -1.8, -0.2), cara=[(0, 'riso')], gestos=[g(23, ombro_d=2.6, ombro_e=2.6, abre_d=0.2, abre_e=0.2)], pulos=[(23.35, 0.4, 0.8), (23.85, 0.4, 0.8)]))),
    plano(24.4, 26.0, 'rua', [(0.2, -7.8, 4.1), (-0.5, -7.0, 4.4)], [(-1.0, -3.2, 4.5), (-1.0, -3.2, 4.6)], (29, 33), (4, 1), 220, 1, foco=0.6, nome='o pior',
          quem=dict(kromo=ator((-1.0, -3.2, 0.2), cara=[(0, 'bravo'), (25.0, 'psiu')], olha=[(24, 0, 0), (25.1, 60, 0), (25.6, 0, 0)], gestos=[g(24, cab=0.12), g(25.0, ombro_e=1.9, abre_e=0.1, vira=0.3, tomba=0.12, tronco=0.14)]))),
    plano(26.0, 28.05, 'rua', [(1.2, -8.6, 1.9), (4.6, -8.0, 2.6)], [(3.0, -2.9, 3.9), (2.6, -2.6, 4.2)], (25, 29), (-6, 5), 300, 1, clima='tarde', nome='mais legal',
          quem=dict(ana=ator(trilha=[(25.6, 1.4, -2.9, 0.9), (26.6, 3.0, -3.0, 0.05), (28.2, 3.2, -3.0, -0.15)], cara=[(0, 'simpatico'), (26.9, 'empolgado')], gestos=[g(25.5, vira=-0.6), g(26.6, vira=0.2, tomba=0.16, ombro_d=0.3), g(27.2, ombro_d=2.4, abre_d=0.3, tomba=-0.12)], pulos=[(27.2, 0.4, 0.4)]),
                    kromo=ator((-0.6, 1.9, 0.4), cara=[(0, 'uau'), (27.0, 'simpatico')], gestos=[g(25.5, tomba=0.2, vira=0.3), g(27, tomba=-0.2, vira=0.4)]))),
    plano(28.05, 31.05, 'rua', [(-10.4, -8.4, 3.2), (-7.0, -7.6, 4.0)], [(-8.0, -2.8, 3.9), (-8.0, -2.8, 4.2)], (25, 30), (5, -4), 240, 1, clima='tarde', foco=0.6, nome='caderno',
          quem=dict(kromo=ator((-8.0, -2.8, -0.1), cara=[(0, 'psiu'), (29.4, 'panico'), (30.3, 'simpatico')], olha=[(28, 0, 0), (28.7, -70, 0), (29.2, 70, 0), (29.8, 0, 0)],
                               gestos=[g(28, ombro_d=0.95, ombro_e=0.95, tronco=0.1), g(28.7, ombro_d=0.95, ombro_e=0.95, vira=-0.7, tronco=0.14), g(29.2, ombro_d=0.95, ombro_e=0.95, vira=0.7, tronco=0.14), g(29.9, ombro_d=1.05, ombro_e=1.05, cab=0.2, tomba=0.14)]))),
    # ---- 31 a 48 s: a trégua
    plano(31.05, 34.45, 'rua', [(-9.6, 4.6, 2.2), (-8.4, 5.2, 3.2)], [(-0.5, 9.6, 4.0), (-3.0, 9.6, 3.9)], (20, 22), (-6, 3), 330, 1, soco=[(33.9, 0.08)], nome='pula o muro',
          quem=dict(ana=ator(trilha=[(31.0, 7.5, 9.6, W), (32.6, 3.0, 9.6, W), (33.75, -3.3, 9.6, W), (34.2, -3.6, 9.4, -1.0)], cara=[(0, 'empolgado'), (33.8, 'orgulho')], pulos=[(32.6, 1.15, 5.0)], gestos=[g(31, tronco=0.1), g(32.4, tronco=0.3), g(32.7, ombro_d=2.6, ombro_e=2.6, abre_d=0.4, abre_e=0.4), g(33.75, tronco=0.35, ombro_d=0.6, ombro_e=0.6), g(34.1, abre_d=0.7, abre_e=0.7)]),
                    kromo=ator((-2.7, 12.6, 0.8), cara=[(0, 'neutro'), (32.7, 'choque')], gestos=[g(31, vira=0.2), g(32.75, ombro_d=2.2, ombro_e=2.2, tronco=-0.15)], pulos=[(32.8, 0.4, 0.5)]))),
    plano(34.45, 35.65, 'rua', [(-7.2, 6.0, 3.9), (-6.6, 6.5, 4.2)], [(-3.6, 9.4, 4.2), (-3.6, 9.4, 4.35)], (29, 33), (4, 1), 190, 1, foco=0.4, nome='tregua',
          quem=dict(ana=ator((-3.6, 9.4, -0.9), cara=[(0, 'travesso')], fala=(34.55, 35.35), gestos=[g(34, abre_d=0.5), g(34.6, ombro_d=1.45, tomba=0.12), g(35.3, ombro_d=1.45, tomba=-0.08)]))),
    plano(35.65, 37.45, 'rua', [(-5.6, 2.6, 3.0), (-5.1, 3.6, 3.5)], [(-5.1, 9.8, 3.7), (-5.1, 9.8, 3.9)], (23, 25), (-4, 3), 300, 1, nome='juntos',
          quem=dict(ana=ator((-3.2, 9.8, -1.25), cara=[(0, 'simpatico'), (36.5, 'riso')], fala=(35.68, 37.0), gestos=[g(35, ombro_d=1.3, vira=0.5), g(36.5, ombro_d=1.55, vira=0.8), g(36.8, ombro_d=1.1, vira=0.8), g(37.1, ombro_d=1.55, vira=0.8)]),
                    kromo=ator((-7.0, 9.8, 1.25), cara=[(0, 'desconfiado'), (36.6, 'orgulho')], gestos=[g(35, vira=0.1), g(36.1, ombro_e=1.3, vira=-0.3), g(36.5, ombro_e=1.55, vira=-0.7), g(36.8, ombro_e=1.1, vira=-0.7), g(37.1, ombro_e=1.55, vira=-0.7)]))),
    plano(37.45, 39.65, 'rua', [(-4.6, 4.6, 2.6), (-4.4, 5.6, 3.5)], [(-3.9, 9.5, 4.1), (-3.9, 9.5, 4.3)], (25, 31), (-8, -3), 230, 'cima', foco=0.4, soco=[(38.15, 0.10)], curva='bate', nome='a maior',
          quem=dict(ana=ator((-3.7, 9.5, -0.2), cara=[(0, 'maldoso')], fala=(37.45, 38.75), gestos=[g(37, ombro_d=0.6, ombro_e=0.6), g(38.0, abre_d=2.1, abre_e=2.1, cab=-0.1), g(38.9, ombro_d=0.8, ombro_e=0.8, cab=0.12)]))),
    plano(39.65, 41.0, 'sala_prof', [(0.6, -6.6, 2.4), (-0.2, -4.6, 5.0)], [(0, 6, 5.4), (0, 8, 4.8)], (17, 19), (6, 0), 160, 1, clima='dentro', acao=flutua, nome='mil baloes', curva='bate', quem={}),
    plano(41.0, 42.55, 'sala_prof', [(1.2, -6.6, 3.2), (0.4, -5.8, 3.7)], [(0, 0.2, 4.1), (0, 0.2, 4.2)], (22, 24), (-5, 2), 260, 1, clima='dentro', acao=sopra, nome='soprando',
          quem=dict(kromo=ator((-2.0, 0.2, 0.25), cara=[(0, 'cantarola'), (41.9, 'panico')], gestos=[g(41, ombro_d=0.9, ombro_e=0.9, cab=-0.05), g(41.5, ombro_d=0.9, ombro_e=0.9, tronco=-0.1), g(41.9, ombro_d=0.9, ombro_e=0.9, tronco=0.1)]),
                    ana=ator((1.9, 0.2, -0.25), cara=[(0, 'cantarola')], gestos=[g(41, ombro_d=0.9, ombro_e=0.9), g(41.7, ombro_d=0.9, ombro_e=0.9, tronco=-0.1), g(42.1, ombro_d=0.9, ombro_e=0.9, tronco=0.1)]))),
    plano(42.55, 44.0, 'sala_prof', [(-2.2, -2.4, 5.4), (-3.6, -4.4, 6.2)], [(-4.5, -7.7, 6.5), (-4.6, -7.7, 6.6)], (26, 32), (-5, 2), 60, 1, clima='dentro', acao=relogio, soco=[(43.2, 0.08)], nome='relogio', quem={}),
    plano(44.0, 45.7, 'sala_prof', [(1.2, -0.8, 4.8), (2.0, -2.2, 4.4)], [(2.5, -7.8, 4.2), (2.6, -7.8, 4.0)], (22, 25), (5, -2), 90, 1, clima='dentro', acao=flutua, soco=[(45.0, 0.06)], nome='porta', quem={}),
    plano(45.7, 48.2, 'sala_prof', [(1.4, -6.2, 2.6), (0.2, -5.7, 3.4)], [(-0.2, 0.2, 4.2), (-0.2, 0.2, 4.4)], (22, 25), (-7, 3), 240, 1, clima='dentro', acao=flutua, foco=0.5, soco=[(47.1, 0.07)], nome='a cara deles',
          quem=dict(kromo=ator((-1.9, 0.4, 0.25), cara=[(0, 'maldoso'), (46.9, 'riso')], gestos=[g(45.5, ombro_d=1.0, ombro_e=1.0, vira=0.5), g(46.4, ombro_d=1.1, ombro_e=0.9, vira=0.2), g(47.0, ombro_d=0.5, ombro_e=0.5, tronco=0.2), g(47.4, ombro_d=0.5, ombro_e=0.5, tronco=-0.08)], pulos=[(47.1, 0.3, 0.25)]),
                    ana=ator((1.7, 0.4, -0.25), cara=[(0, 'travesso'), (47.0, 'riso')], gestos=[g(45.5, vira=-0.5, ombro_d=0.4), g(46.5, vira=-0.1), g(47.1, ombro_e=0.8, tronco=0.2), g(47.5, ombro_e=0.8, tronco=-0.05)], pulos=[(47.2, 0.3, 0.25)]))),
]
MOSTRA = {'caderno': ['caderno'], 'soprando': ['balao_k', 'balao_a']}     # nome do plano -> objetos de mão que aparecem


EMPATE = ('empate', 'mae do kromo', 'mae da ana', 'juntos no fim', 'normal')      # pelo nome: o tempo já vem na voz nova


def mostra(J, meus):
    """Esconde os objetos de mão fora dos planos deles; o placar só vira 148 a 148 no fim."""
    for n, o in O.get('placar', {}).items():
        for p in meus:
            o.hide_render = (n == 148) != (p['nome'] in EMPATE)
            chave(o, 'hide_render', p['f'][0])
    for o in O.get('pum', []):                                         # a nuvem só existe no plano da campainha
        for p in meus:
            if p['nome'] != 'campainha':
                o.location = (500, 500, 0)
                chave(o, 'location', p['f'][0])
    for nome, objs in objetos(J).items():
        for p in meus:
            for o in objs:
                o.hide_render = nome not in MOSTRA.get(p['nome'], [])
                chave(o, 'hide_render', p['f'][0])


if __name__ == '__main__':
    Lg.LUGARES['mostra'] = mostra
    M.roda(HISTORIA, Lg.LUGARES)
