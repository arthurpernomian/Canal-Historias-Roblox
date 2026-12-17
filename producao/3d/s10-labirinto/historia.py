"""O Short S10, "O LABIRINTO", episódio 1, em 3D: os planos, em segundos da narração 01-kromo-3d.

Uso: blender -b --python historia.py -- SAIDA --lugar sala_t|branco [--planos a,b] [--tempos 5.6,8.2] [--res 720x1280] (ver ../s04-armario/motor.py)
"""
import math
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import gente10 as G10  # noqa: E402
import lugares10 as Li  # noqa: E402
import motor as M  # noqa: E402
from lugares10 import BREU, GRUPOS, LOUSA, PORTA_Y, PY, TELA, V  # noqa: E402
from motor import FR, FX, W, ator, caixa, chave, forma, mat, plano, prende  # noqa: E402

M.VOZ = os.path.join(M.RAIZ, 'roteiros', 's10-labirinto-ep1', 'narracao', '01-kromo-3d', 'narracao.mp3')
O, suave, est = G10.OBJ, M.cs.suave, G10.estatua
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
        o.scale = (max(0.001, esc),) * 3 if isinstance(esc, (int, float)) else esc
        chave(o, 'scale', f)


def junto(*fs):
    return lambda ctx, f, t: [x(ctx, f, t) for x in fs]


def passa(t, a, b):
    return suave(min(1.0, max(0.0, (t - a) / (b - a))))


# ---------------------------------------------------------------- o que se mexe

def bracos(nome, chaves):
    """Braços em posições que os gestos não fazem (cruzados, abraçando o joelho, mãos no rosto). chaves = [(t, (subida_d, para_dentro_d), (subida_e, para_dentro_e))]."""
    def fz(ctx, f, t):
        ant = [c for c in chaves if c[0] <= t] or [chaves[0]]
        i = chaves.index(ant[-1])
        a, b = chaves[i - 1] if i else chaves[0], chaves[i]
        u = passa(t, b[0], b[0] + 0.28)
        for j, l, sn in ((1, 'd', 1), (2, 'e', -1)):
            x, z = (a[j][q] + (b[j][q] - a[j][q]) * u for q in (0, 1))
            o = ctx['J'][nome]['ombro_' + l]
            o.rotation_euler = (-x + 0.02 * math.sin(t * 2.6), 0, sn * z)
            chave(o, 'rotation_euler', f)
    return fz


CRUZA = ((1.28, 1.02), (1.02, 1.02))
ABRACA = ((1.15, 0.42), (1.15, 0.42))
TAPA = ((2.42, 0.36), (2.42, 0.36))


def gira_x(nome, chaves):
    """Deita e levanta o corpo inteiro: chaves = [(t, giro em X, altura)]."""
    def fz(ctx, f, t):
        ant = [c for c in chaves if c[0] <= t] or [chaves[0]]
        i = chaves.index(ant[-1])
        a, b = chaves[i], chaves[min(i + 1, len(chaves) - 1)]
        u = min(1.0, max(0.0, (t - a[0]) / (b[0] - a[0]))) ** 1.7 if b[0] > a[0] else 1.0
        r = ctx['J'][nome]['raiz']
        r.rotation_euler.x, r.location.z = a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
        r.keyframe_insert('rotation_euler', index=0, frame=f)
        r.keyframe_insert('location', index=2, frame=f)
    return fz


GIZ_P = V((1.75, -12.05, 5.05))                                       # onde o giz fica parado no ar


def giz(t0=None):
    """O giz escapa da mão e para no meio da queda em t0; t0 = None: já está parado."""
    def fz(ctx, f, t):
        u = min(0.0, t - t0) if t0 else 0.0
        poe(O['giz'], GIZ_P + V((0.35 * u, 0, -1.9 * u + 0.9 * u * u)), f, (0.4 + 6 * u, 0.5 + 9 * u, 0.3), 1.0)
        for k, o in enumerate(O['po']):
            r = random.Random(k)
            poe(o, GIZ_P + V((r.uniform(-0.8, 0.5), r.uniform(-0.3, 0.3), r.uniform(-0.2, 1.1) - 0.8 * u)), f)
    return fz


def relogio_para(ctx, f, t):
    """O ponteiro vermelho anda aos trancos, treme e para em 7,08 s."""
    n = 0.0 if t >= 7.08 else math.ceil((7.08 - t) / 0.16)
    a = 1.0 - 0.105 * 2.0 * n
    if 0 <= t - 7.08 < 0.4:
        a += 0.10 * math.exp(-(t - 7.08) * 9) * math.sin((t - 7.08) * 70)
    O['p_seg'].rotation_euler = (0, a, 0)
    chave(O['p_seg'], 'rotation_euler', f)


def mosca(ctx, f, t):
    u = min(t, 8.40) - 8.40
    vivo = 1.0 if t < 8.40 else 0.0
    poe(O['mosca'], (-9.4 + 1.9 * math.sin(u * 5.2), -6.4 + 2.2 * math.sin(u * 3.7), 6.5 + 1.1 * math.sin(u * 8.1) + 0.06 * vivo * math.sin(t * 90)), f, (0.15 * math.sin(u * 9), 0.3 * math.sin(u * 7), 0.75 + 1.4 * math.sin(u * 4.4)), 1.25)


def porta_s(t0):
    def fz(ctx, f, t):
        O['porta_s'].rotation_euler = (0, 0, -1.75 * passa(t, t0, t0 + 0.5))
        chave(O['porta_s'], 'rotation_euler', f)
    return fz


def oculos(t0):
    """Os óculos acendem em t0, com um estouro."""
    def fz(ctx, f, t):
        m = M.bpy.data.materials['oculos_luz'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        u = t - t0
        m.default_value = 1.2 if u < 0 else 9.0 + 26.0 * math.exp(-u * 5)
        m.keyframe_insert('default_value', frame=f)
    return fz


def saco(chaves, balanca=0.0):
    """O saco segue uma lista [(t, x, y, z, inclinação)]."""
    def fz(ctx, f, t):
        for a, b in zip(chaves, chaves[1:] + chaves[-1:]):
            if t <= b[0] or a is b:
                u = passa(t, a[0], b[0]) if b[0] > a[0] else 1.0
                break
        p = [a[i] + (b[i] - a[i]) * u for i in range(1, 5)]
        poe(O['saco'], (p[0] + balanca * math.sin(t * 23), p[1], p[2] + 0.02 * math.sin(t * 7)), f, (p[3], balanca * 1.5 * math.sin(t * 19), 0.2 * math.sin(t * 2)), 1.12)
    return fz


def saco_na_cabeca(nome, ate=1e9, some=None):
    """Na cabeça dele, acompanhando; em `ate` é arrancado e voa para o lado."""
    def fz(ctx, f, t):
        ctx['cena'].frame_set(f)
        c = ctx['J'][nome]['cabeca'].matrix_world.translation.copy()
        if t < ate:
            O['saco']['ult'] = tuple(c)
            poe(O['saco'], c + V((0, 0, 0.08)), f, (0.04 * math.sin(t * 11), 0.05 * math.sin(t * 9), 0), 1.12)
        else:
            u = t - ate
            q = V(O['saco']['ult'])
            poe(O['saco'], q + V((-5.5 * u, -1.5 * u, 10.5 * u - 9.0 * u * u)), f, (-5 * u, -6 * u, 2 * u), 1.0)
    return fz


def apaga(t0, t1):
    def fz(ctx, f, t):
        d = O['luz_breu'].data
        d.energy = 5200 * (1 - passa(t, t0, t1)) * (0.85 + 0.15 * math.sin(t * 31))
        chave(d, 'energy', f)
    return fz


def coracao(nome, t0, vel=2.6):
    """O coração pula na frente da boca dele, como em desenho."""
    def fz(ctx, f, t):
        J = ctx['J'][nome]
        ctx['cena'].frame_set(f)
        c, a = J['cabeca'].matrix_world.translation.copy(), J['raiz'].rotation_euler.z
        u = max(0.0, t - t0)
        b = abs(math.sin(u * vel * math.pi)) ** 0.6
        d = 0.75 + 0.95 * b
        e = min(1.0, u / 0.15) * (0.72 + 0.50 * b)
        poe(O['coracao'], (c.x + d * math.sin(a), c.y - d * math.cos(a), c.z - 0.30 - 0.12 * b) if u > 0 else FORA, f, (0, 0, a), e)
    return fz


def escreve(nome='lia', v=26):
    """A mão do lápis corre em cima do caderninho."""
    def fz(ctx, f, t):
        o = ctx['J'][nome]['ombro_d']
        o.rotation_euler = (-1.22 - 0.05 * math.sin(t * v), 0, 0.52 + 0.10 * math.sin(t * v * 0.37) + 0.04 * math.sin(t * v))
        chave(o, 'rotation_euler', f)
        e = ctx['J'][nome]['ombro_e']
        e.rotation_euler = (-1.12, 0, -0.38)
        chave(e, 'rotation_euler', f)
    return fz


def lapis_cai(x, y, z, t0):
    def fz(ctx, f, t):
        u = max(0.0, t - t0)
        zz = max(0.14, z - 13 * u * u)
        q = max(0.0, u - math.sqrt((z - 0.14) / 13))
        poe(O['lapis_cai'], (x + 0.5 * min(q, 0.5), y - 0.25 * u, zz + 0.45 * abs(math.sin(q * 11)) * math.exp(-q * 6)), f, (4 * u if q == 0 else 0, 0, 0.6 + 2.5 * min(q, 0.5)), 1.25)
    return fz


def bicho(t0, v=5.0):
    """Uma coisa enorme passa atrás da fresta."""
    def fz(ctx, f, t):
        u = t - t0
        p = u * v + 0.5 * math.sin(u * 6)
        poe(O['bicho'], (-7.0 + p, PY + 1.2, 0.02 + 0.12 * abs(math.sin(u * 6))), f, None, 1.0)
    return fz


def porta_b(t0=None, dur=1.9):
    """A porta do quarto: None = fechada; senão abre devagar, aos trancos, a partir de t0."""
    def fz(ctx, f, t):
        u = min(1.0, max(0.0, (t - t0) / dur)) if t0 is not None else 0.0
        a = 1.78 * (suave(u) + 0.015 * math.sin(u * 24) * (1 - u))
        O['porta_b'].rotation_euler = (0, 0, a)
        chave(O['porta_b'], 'rotation_euler', f)
    return fz


def tela_acende(t0):
    def fz(ctx, f, t):
        u = t - t0
        liga = u > 0 and not (0.07 < u < 0.13 or 0.20 < u < 0.24)
        for o in GRUPOS['tela']:
            o.hide_render = not liga
            chave(o, 'hide_render', f)
        sombra()(ctx, f, t)
    return fz


def sombra(falas=(), esc=1.0):
    """A sombra respira; enquanto fala, pulsa e a imagem falha."""
    def fz(ctx, f, t):
        fala = any(a <= t < b for a, b in falas)
        p = TELA + V((0.18, 0, -2.42))
        b = 0.05 * math.sin(t * 1.7) + (0.10 * math.sin(t * 13) * math.sin(t * 4.1) if fala else 0)
        falha = 0.35 * (1 if int(t * 15) % 7 == 0 else 0) * (-1) ** int(t * 15) if fala else 0
        e = esc * (1 + (0.05 * abs(math.sin(t * 11)) if fala else 0.012 * math.sin(t * 2)))
        poe(O['sombra'], (p.x, p.y + b + falha, p.z), f, (0.05 * math.sin(t * 2.2 if not fala else t * 5), 0, 0), e)
        for k, o in enumerate(O['linhas']):
            poe(o, (TELA.x + 0.13, TELA.y, TELA.z - 2.4 + (0.35 * k + t * 0.8) % 4.85), f)
    return fz


def chia(t0):
    """O alto-falante treme com o chiado."""
    def fz(ctx, f, t):
        e = 1 + (0.06 * math.sin(t * 95) if t > t0 else 0)
        O['cone_af'].scale = (e, e, 1 + (0.9 * abs(math.sin(t * 61)) if t > t0 else 0))
        chave(O['cone_af'], 'scale', f)
    return fz


def nuvens(v=2.4):
    def fz(ctx, f, t):
        for k, o in enumerate(O['nuvens_l']):
            x, y, z = o['p']
            poe(o, (x + (-1) ** k * v * (t - 111.0) * (0.7 + 0.1 * k), y, z + 0.3 * math.sin(t + k)), f)
    return fz


def pedras(t0, y0=18.0):
    """O passo gigante solta pedrinhas do alto."""
    def fz(ctx, f, t):
        for k, o in enumerate(O['pedras_c']):
            r = random.Random(k + 3)
            u = t - t0 - r.uniform(0, 0.25)
            x, y, z = (-1) ** k * r.uniform(4.0, 8.2), y0 + r.uniform(-4, 22), r.uniform(9, 20)
            zz = z - 14 * u * u
            poe(o, (x, y, max(0.15, zz)) if u > 0 else FORA, f, (u * 5 + k, u * 4, k))
    return fz


# ---------------------------------------------------------------- os planos

CORRE = dict(tronco=0.22, cab=-0.12)
K0 = (1.9, -2.0, 0.0)                                                 # a carteira do Kromo
CAD = dict(ombro_d=0.75, ombro_e=0.75)
TURMA = dict(juca=est((-1.9, -2, 0.0), 'parado_bocejo', {**SENTA, 'ombro_d': 0.8, 'ombro_e': 2.3, 'cab': -0.18, 'tomba': 0.16}, 0.05), colega1=est((-5.7, -2, 0.0), 'parado_tedio', {**SENTA, 'ombro_d': 0.8, 'ombro_e': 1.2, 'tomba': 0.28}, 0.05),
             colega2=est((5.7, -2, 0.0), 'parado_riso', {**SENTA, 'ombro_d': 1.9, 'ombro_e': 0.8, 'vira': 0.5, 'cab': -0.1}, 0.05), colega3=est((-1.9, 4.6, 0.0), 'parado_riso', {**SENTA, 'ombro_d': 2.5, 'ombro_e': 0.8, 'tomba': -0.1}, 0.05),
             colega4=est((1.9, 4.6, 0.0), 'parado_fala', {**SENTA, 'ombro_d': 0.8, 'ombro_e': 1.0, 'vira': 0.7, 'tomba': 0.1}, 0.05))
PROF_P = (0.55, -10.55, 1.1)
PROF = dict(professora=est(PROF_P, 'parado_fala', dict(ombro_d=2.15, ombro_e=1.3, cab=-0.08), 0.0))
PROF_VIVA = dict(professora=ator(PROF_P, cara=[(0, 'simpatico')], gestos=[g(3 + 0.2 * k, ombro_d=2.15 + 0.2 * (-1) ** k, ombro_e=1.3, cab=-0.08) for k in range(15)]))


def so(*n):
    return {k: TURMA[k] for k in n}


# as posições no quarto branco
CANTO_K, CANTO_T, LIA_P, ANA_P = (-6.9, 6.9, 0.75), (6.4, 6.3, -0.75), (7.1, -0.6, W), (-7.0, -1.0, FX)
R4 = dict(kromo=(-2.9, -0.9, 0.30), ana=(-0.75, 0.9, 0.10), lia=(1.35, 0.7, -0.12), tanque=(2.6, 3.4, -0.15))
P4 = dict(kromo=(-2.6, 1.4, FR + 0.15), ana=(-0.5, 2.2, FR), lia=(1.4, 1.4, FR - 0.1), tanque=(3.6, 3.4, FR - 0.2))      # de costas para a câmera, de frente para a porta


def os4(pos=R4, **k):
    """Os quatro no lugar de sempre; k = {nome: dict(cara=, gestos=, ...)}."""
    pad = dict(kromo='desconfiado', ana='desconfiado', lia='desconfiado', tanque='choro')
    return {n: ator(p, **{**dict(cara=[(0, pad[n])], gestos=[g(0)]), **k.get(n, {})}) for n, p in pos.items()}


HISTORIA = [
    # ---- 0 a 14,6 s: o tempo para na sala
    plano(0.0, 2.42, 'sala_t', [(1.3, -12.6, 2.6), (1.8, -12.2, 3.4)], [(1.9, -5.6, 4.3), (1.9, -5.6, 4.5)], (16.5, 18), (-7, 4), 300, 1, curva='bate', clima='parado', soco=[(0.34, 0.10), (1.46, 0.07)], treme=0.004, nome='sequestrado', acao=oculos(0.0),
          quem=dict(so('juca', 'colega2'), kromo=ator((1.9, -6.0, 0.05), z=1.0, cara=[(0, 'panico'), (1.45, 'choque2')], gestos=[g(0.22 * k - 0.4, abre_d=0.55, abre_e=0.55, quadril_d=0.8 * (-1) ** k, quadril_e=-0.8 * (-1) ** k, tomba=0.12 * (-1) ** k, cab=-0.1) for k in range(14)], treme=0.02),
                    capuz1=ator((-1.15, -6.3, 0.75), gestos=[g(0, ombro_e=1.35, ombro_d=1.2, tronco=0.08)]), capuz2=ator((4.95, -6.3, -0.75), gestos=[g(0, ombro_d=1.35, ombro_e=1.2, tronco=0.08)]))),
    plano(2.42, 3.90, 'sala_t', [(-6.6, -9.6, 4.4), (-4.6, -9.4, 4.2)], [(-2.2, -1, 3.6), (-1.4, -1, 3.8)], (23, 25), (5, -3), 300, 1, clima='parado', soco=[(3.34, 0.08)], nome='ninguem percebeu', quem=so('juca', 'colega1', 'colega3', 'colega4')),
    plano(3.90, 5.40, 'sala_t', [(7.2, -6.6, 4.4), (6.0, -7.8, 4.9)], [(0.7, -11.0, 4.4), (0.9, -11.2, 4.8)], (24, 28), (-5, 3), 260, 1, clima='aula', nome='professora escrevendo', quem=PROF_VIVA),
    plano(5.40, 6.62, 'sala_t', [(4.2, -8.6, 5.6), (3.1, -10.0, 5.3)], [(1.6, -12.0, 5.2), (1.65, -12.0, 5.1)], (30, 36), (6, -2), 170, 1, clima='parado', curva='bate', soco=[(5.98, 0.12)], nome='o giz parou', acao=giz(5.98), quem=PROF),
    plano(6.62, 7.46, 'sala_t', [(-6.8, -9.0, 6.4), (-7.8, -10.2, 7.2)], [(-9.0, -12.8, 8.0), (-9.0, -12.8, 8.0)], (27, 32), (-8, 3), 140, 1, clima='parado', curva='bate', soco=[(7.08, 0.12)], nome='o relogio', acao=relogio_para, quem={}),
    plano(7.46, 9.28, 'sala_t', [(-5.2, -10.2, 6.0), (-7.4, -8.6, 6.3)], [(-9.4, -6.4, 6.5), (-9.4, -6.4, 6.5)], (24, 31), (5, -4), 130, 1, clima='parado', soco=[(8.40, 0.12)], nome='a mosca', acao=mosca, quem={}),
    plano(9.28, 10.82, 'sala_t', [(-7.6, -9.8, 4.8), (3.4, -10.2, 4.4)], [(-4.8, -1, 3.7), (3.6, -1, 3.9)], (23, 24), (4, -4), 320, 1, clima='parado', soco=[(10.18, 0.08)], nome='estatuas', quem=dict(TURMA, kromo=ator(K0, z=0.05, cara=[(0, 'choque')], olha=[(9.6, -60, 0), (10.3, 60, 0)], gestos=[s(9, **CAD, vira=-0.5), s(10.2, **CAD, vira=0.5)]))),
    plano(10.82, 12.20, 'sala_t', [(0.6, -9.4, 3.2), (-0.1, -8.2, 4.0)], [(0.6, -2.6, 3.9), (0.1, -2.4, 4.2)], (25, 28), (-5, 5), 280, 1, clima='parado', nome='so eu me mexia',
          quem=dict(so('juca', 'colega3', 'colega4'), kromo=ator((1.55, -1.2, -0.5), z=0.35, cara=[(0, 'desconfiado'), (11.5, 'uau')], gestos=[g(10, tronco=0.1, tomba=0.15)] + [g(11.1 + 0.16 * k, ombro_d=1.75, abre_d=0.35 + 0.4 * (k % 2), tronco=0.12, tomba=0.15) for k in range(8)]))),
    plano(12.20, 13.62, 'sala_t', [(2.4, -12.0, 1.8), (2.9, -10.8, 2.7)], [(3.2, -6.4, 4.5), (3.2, -6.4, 4.8)], (25, 31), (7, -5), 280, 1, curva='bate', clima='parado', soco=[(12.84, 0.13)], treme=0.003, nome='professora!',
          quem=dict(so('juca', 'colega2'), kromo=ator((3.2, -6.4, -0.12), cara=[(0, 'panico'), (12.78, 'grito')], gestos=[g(12, cab=0.14, tronco=0.1), g(12.8, abre_d=2.1, abre_e=2.1, cab=-0.12, tronco=0.08)], pulos=[(12.8, 0.3, 0.4)]))),
    plano(13.62, 14.58, 'sala_t', [(5.8, -8.0, 4.7), (4.9, -8.6, 4.9)], [(0.4, -10.3, 4.6), (0.3, -10.3, 4.7)], (26, 30), (-4, 3), 190, 1, clima='parado', soco=[(14.10, 0.09)], nome='nem piscou', acao=giz(),
          quem=dict(PROF, kromo=ator((-2.6, -9.9, 1.25), cara=[(0, 'choque')], gestos=[g(13.5 + 0.14 * k, ombro_e=2.0, abre_e=0.1 + 0.4 * (k % 2), tronco=0.15) for k in range(8)]))),
    # ---- 14,6 a 26,4 s: os homens de capuz
    plano(14.58, 16.30, 'sala_t', [(0.2, -9.4, 2.0), (1.6, -9.0, 2.6)], [(12, -7.5, 4.2), (11, -7.5, 4.4)], (25, 28), (-6, 4), 260, 1, clima='parado', nome='a porta abriu', soco=[(15.04, 0.08), (15.9, 0.05)], acao=junto(porta_s(14.80), oculos(0.0)),
          quem=dict(capuz1=ator(trilha=[(14.6, 18, -7.6, W), (16.6, 7.8, -7.6, W)], passo=0.55, gestos=[g(0, cab=0.06)]), capuz2=ator(trilha=[(14.9, 21, -7.2, W), (16.9, 11.5, -7.4, W)], passo=0.55, gestos=[g(0, cab=0.06)]),
                    capuz3=ator(trilha=[(15.2, 23.5, -7.6, W), (17.2, 15.0, -7.6, W)], passo=0.55, gestos=[g(0, cab=0.06)]))),
    plano(16.30, 18.36, 'sala_t', [(-4.6, -8.4, 1.5), (-3.2, -8.2, 2.0)], [(7, -7.6, 4.3), (7, -7.6, 4.7)], (22, 25), (5, -4), 330, 1, clima='parado', soco=[(17.36, 0.12)], treme=0.002, nome='tres capuzes', acao=junto(porta_s(0), oculos(17.36)),
          quem=dict(capuz1=ator(trilha=[(16, 8.2, -7.6, W), (17.1, 5.8, -7.6, W)], passo=0.5, gestos=[g(0, cab=0.16), g(17.3, cab=-0.04)]), capuz2=ator(trilha=[(16, 10.4, -9.0, W), (17.1, 7.9, -10.6, W)], passo=0.5, gestos=[g(0, cab=0.16), g(17.35, cab=-0.04)]),
                    capuz3=ator(trilha=[(16, 10.6, -7.2, W), (17.2, 8.8, -5.3, W)], passo=0.5, gestos=[g(0, cab=0.16), g(17.4, cab=-0.04)]))),
    plano(18.36, 19.42, 'sala_t', [(0.8, -7.0, 5.0), (2.2, -7.2, 5.1)], [(5.8, -7.6, 5.2), (5.8, -7.6, 5.2)], (30, 36), (-3, 2), 150, 1, clima='parado', nome='nada', acao=junto(porta_s(0), oculos(0)), quem=dict(capuz1=ator((5.8, -7.6, W), gestos=[g(0), g(18.7, tomba=0.22)]), capuz2=ator((7.9, -10.6, W)), capuz3=ator((8.8, -5.3, W)))),
    plano(19.42, 20.50, 'sala_t', [(-2.8, -11.8, 3.0), (-2.0, -11.6, 3.5)], [(5.6, -7.7, 4.3), (5.6, -7.7, 4.5)], (21, 24), (6, -3), 320, 1, curva='bate', clima='parado', soco=[(19.62, 0.14)], treme=0.003, nome='apontaram', acao=junto(porta_s(0), oculos(19.6)),
          quem=dict(capuz1=ator((5.8, -7.6, W), gestos=[g(0), g(19.56, ombro_d=1.5)]), capuz2=ator((7.9, -10.6, W + 0.12), gestos=[g(0), g(19.62, ombro_d=1.5)]), capuz3=ator((8.8, -5.3, W - 0.12), gestos=[g(0), g(19.68, ombro_e=1.5)]))),
    plano(20.50, 21.40, 'sala_t', [(-3.6, -4.4, 2.2), (-3.2, -4.0, 2.9)], [(0.4, 0, 4.2), (0.5, 0, 4.3)], (22, 24), (-8, 5), 300, 1, clima='parado', segue='kromo', treme=0.004, nome='eu corri', acao=junto(porta_s(0), oculos(0)),
          quem=dict(kromo=ator(trilha=[(20.3, 4.6, -7.4, W), (21.7, -3.4, -7.0, W)], passo=1.3, cara=[(0, 'panico'), (20.9, 'grito')], gestos=[g(20, **CORRE), g(20.9, vira=0.5, **CORRE)]),
                    capuz1=ator(trilha=[(20.3, 10.0, -7.6, W), (21.7, 2.4, -7.4, W)], passo=1.0, gestos=[g(20, ombro_d=1.4, ombro_e=1.4)]), capuz2=ator(trilha=[(20.3, 12.5, -9.8, W), (21.7, 5.0, -10.0, W)], passo=1.0, gestos=[g(20, ombro_d=1.4, ombro_e=1.2)]))),
    plano(21.40, 22.20, 'sala_t', [(-5.8, -10.6, 1.0), (-5.2, -9.8, 0.9)], [(-3.6, -6.6, 1.0), (-3.8, -6.6, 1.1)], (27, 32), (5, -6), 220, 1, curva='bate', clima='parado', soco=[(21.80, 0.13)], nome='a mochila', quem=dict(kromo=ator(trilha=[(21.2, 0.0, -6.5, W), (21.85, -2.7, -6.5, W), (22.3, -3.4, -6.5, W)], passo=1.3, cara=[(0, 'choque')], gestos=[g(21, **CORRE), g(21.82, tronco=0.6, ombro_d=2.2, ombro_e=2.2)]))),
    plano(22.20, 23.36, 'sala_t', [(-7.6, -12.6, 1.4), (-9.3, -12.4, 1.3)], [(-7.4, -7.0, 2.6), (-8.7, -7.0, 1.2)], (19, 22), (-6, 4), 260, 1, curva='bate', clima='parado', soco=[(22.68, 0.16)], treme=0.003, nome='cai de cara', acao=gira_x('kromo', [(22.0, 0.45, 0.35), (22.66, math.pi / 2, 0.55), (22.80, math.pi / 2 - 0.10, 0.75), (22.95, math.pi / 2, 0.55)]),
          quem=dict(kromo=ator(trilha=[(22.0, -4.4, -7.0, W), (22.66, -5.2, -7.0, W)], cara=[(0, 'grito'), (22.66, 'tonto')], gestos=[g(22, ombro_d=2.5, ombro_e=0.9, quadril_d=-0.3, vira=0.6), g(22.7, ombro_d=2.9, ombro_e=-0.25, abre_d=0.9, abre_e=0.15, cab=-0.25, vira=1.05)]))),
    plano(23.36, 25.22, 'sala_t', [(-7.4, -12.4, 4.6), (-8.0, -12.2, 5.2)], [(-8.4, -7.6, 3.7), (-8.4, -7.6, 3.9)], (23, 26), (4, -4), 260, 1, clima='parado', soco=[(24.2, 0.07), (24.74, 0.10)], nome='o saco',
          acao=junto(oculos(0), saco([(23.4, -8.4, -7.8, 6.3, 0.1), (24.15, -8.4, -7.85, 6.0, 0.0), (24.55, -8.4, -8.1, 3.36, 0.0)], 0.02)),
          quem=dict(kromo=ator((-8.4, -8.1, 0.10), z=-1.45, cara=[(0, 'tonto'), (23.9, 'choque2')], olha=[(23.9, 0, -60)], gestos=[s(23, ombro_d=0.4, ombro_e=0.4, cab=0.2), s(23.85, ombro_d=0.5, ombro_e=0.5, cab=-0.32), s(24.5, ombro_d=1.5, ombro_e=1.5, cab=0.0)]),
                    capuz1=ator((-8.4, -5.9, 0.0), gestos=[g(23, ombro_d=2.15, ombro_e=2.15, cab=0.0), g(24.18, ombro_d=0.95, ombro_e=0.95, tronco=0.12, cab=-0.22)]))),
    plano(25.22, 26.46, 'branco', [BREU + V((1.6, -9.0, 3.4)), BREU + V((1.0, -7.8, 3.2))], [BREU + V((0, 0, 2.6)), BREU + V((0, 0, 2.8))], (25, 29), (-3, 3), 40, 1, clima='breu', nome='tudo escuro', acao=junto(saco_na_cabeca('kromo'), apaga(25.55, 26.15)),
          quem=dict(kromo=ator((300, 0, 0.15), z=-1.45, cara=[(0, 'panico')], gestos=[s(25, ombro_d=0.3, ombro_e=0.3, cab=0.1), s(25.5, ombro_d=0.4, ombro_e=0.4, vira=0.5), s(25.9, vira=-0.5, ombro_d=0.4, ombro_e=0.4)], treme=0.03))),
    # ---- 26,4 a 54 s: o quarto branco e quem está nele
    plano(26.46, 27.74, 'branco', [(-1.2, -9.6, 3.4), (-1.8, -8.2, 3.7)], [(-2.5, -2, 3.2), (-2.5, -2, 3.5)], (25, 30), (6, -3), 230, 1, curva='bate', clima='branco', soco=[(26.98, 0.12)], nome='arranquei o saco', acao=junto(saco_na_cabeca('kromo', 26.98), porta_b()),
          quem=dict(kromo=ator((-2.5, -2, 0.12), z=-1.45, cara=[(0, 'panico'), (27.0, 'choque2')], olha=[(27.3, -50, 0), (27.55, 50, 0)], gestos=[s(26, ombro_d=2.3, ombro_e=2.3, cab=0.15), s(26.94, ombro_d=2.9, ombro_e=2.9, cab=-0.1), s(27.25, ombro_d=0.4, ombro_e=0.4, cab=-0.05)]))),
    plano(27.74, 29.78, 'branco', [(2.2, -8.4, 1.2), (1.6, -7.6, 1.5)], [(-3.4, 2.0, 4.4), (-4.2, 2.0, 5.2)], (19, 20), (-6, 6), 260, 1, clima='branco', nome='quarto branco', soco=[(28.46, 0.07)], acao=porta_b(),
          quem=dict(kromo=ator((-2.5, -2, 0.45), cara=[(0, 'choque')], olha=[(28.2, -60, -20), (28.9, 60, -30)], gestos=[g(27, vira=0.5, cab=-0.15), g(28.4, vira=-0.6, cab=-0.3), g(29.1, vira=0.7, cab=-0.25)]))),
    plano(29.78, 30.92, 'branco', [(4.4, -6.6, 2.4), (3.8, -5.8, 2.9)], [(0, 0, 3.9), (0, 0, 4.1)], (23, 25), (5, -3), 260, 1, clima='branco', segue='kromo', nome='recuei', acao=porta_b(),
          quem=dict(kromo=ator(trilha=[(29.6, -3.2, 0.8, 0.6), (31.1, -6.9, 6.9, 0.75)], passo=1.1, cara=[(0, 'panico')], gestos=[g(29, ombro_d=1.1, ombro_e=1.1, tronco=-0.16, cab=0.1)], treme=0.015))),
    plano(30.92, 32.34, 'branco', [(-3.4, 2.0, 4.6), (-4.1, 2.9, 4.9)], [(-6.75, 6.7, 4.4), (-6.75, 6.7, 4.5)], (28, 32), (-5, 4), 190, 1, curva='bate', clima='branco', soco=[(31.64, 0.08)], nome='coracao', acao=junto(porta_b(), coracao('kromo', 31.10)),
          quem=dict(kromo=ator(CANTO_K, cara=[(0, 'grito')], gestos=[g(30, abre_d=0.7, abre_e=0.7, cab=-0.1)], treme=0.03))),
    plano(32.34, 33.36, 'branco', [(-4.0, 1.8, 4.2), (-4.6, 3.0, 4.6)], [(-6.8, 6.7, 4.7), (-6.8, 6.7, 4.7)], (31, 38), (3, -2), 170, 1, clima='branco', soco=[(32.86, 0.10)], nome='nao tava sozinho', acao=porta_b(),
          quem=dict(kromo=ator(CANTO_K, cara=[(0, 'panico'), (32.82, 'choque')], olha=[(32.5, 70, 0)], gestos=[g(32, cab=0.05), g(32.8, vira=0.45, cab=-0.05)], treme=0.012))),
    plano(33.36, 35.42, 'branco', [(1.2, -4.2, 5.0), (2.4, -1.2, 4.0)], [(6.2, 6.0, 3.0), (6.2, 6.0, 3.3)], (22, 26), (5, -4), 300, 1, clima='branco', soco=[(33.9, 0.07)], nome='tanque no canto', acao=junto(porta_b(), bracos('tanque', [(33, *ABRACA)])),
          quem=dict(tanque=ator(CANTO_T, z=-1.84, cara=[(0, 'choro')], gestos=[g(33, quadril_d=1.95, quadril_e=1.95, cab=0.35, tronco=0.15)], treme=0.02))),
    plano(35.42, 37.74, 'branco', [(2.4, 1.0, 2.6), (3.2, 2.2, 3.2)], [(6.1, 5.9, 3.7), (6.1, 5.9, 3.9)], (27, 32), (-5, 3), 220, 1, clima='branco', soco=[(37.30, 0.08)], nome='chorando baixinho', acao=junto(porta_b(), bracos('tanque', [(33, *ABRACA)])),
          quem=dict(tanque=ator(CANTO_T, z=-1.84, cara=[(0, 'choro'), (36.5, 'triste')], gestos=[g(33, quadril_d=1.95, quadril_e=1.95, cab=0.22, tronco=0.12), g(36.5, quadril_d=1.95, quadril_e=1.95, cab=-0.1, tronco=0.1, tomba=0.12)], treme=0.015))),
    plano(37.74, 39.40, 'branco', [(5.0, 0.4, 5.4), (4.8, 1.6, 4.6)], [(6.1, 6.0, 3.6), (6.1, 6.0, 3.8)], (26, 30), (6, -2), 220, 1, clima='branco', soco=[(38.86, 0.10)], nome='medo de escuro', acao=junto(porta_b(), bracos('tanque', [(37, *ABRACA), (38.0, *TAPA), (38.78, (2.1, -0.05), (2.1, -0.05))])),
          quem=dict(tanque=ator(CANTO_T, z=-1.84, cara=[(0, 'triste'), (38.78, 'panico')], gestos=[g(33, quadril_d=1.95, quadril_e=1.95, cab=0.0, tronco=0.1), g(38.0, quadril_d=1.95, quadril_e=1.95, cab=0.2, tronco=0.15), g(38.8, quadril_d=1.95, quadril_e=1.95, cab=-0.08)], treme=0.03))),
    plano(39.40, 41.12, 'branco', [(0.6, -5.2, 3.6), (1.8, -4.0, 3.5)], [(6.7, -0.7, 2.6), (6.7, -0.7, 2.8)], (25, 29), (-5, 3), 230, 1, clima='branco', nome='lia anotando', acao=junto(porta_b(), escreve()),
          quem=dict(lia=ator(LIA_P, z=-1.45, cara=[(0, 'desconfiado')], olha=[(39.5, 0, 40)], gestos=[s(39, cab=0.28), s(40.5, cab=0.24, tomba=0.14)]))),
    plano(41.12, 42.74, 'branco', [(3.2, -3.2, 2.4), (3.6, -2.4, 2.9)], [(6.7, -0.7, 3.1), (6.7, -0.7, 3.2)], (29, 34), (4, -4), 180, 1, clima='branco', soco=[(42.30, 0.08)], nome='a lia', acao=junto(porta_b(), escreve(v=34)),
          quem=dict(lia=ator(LIA_P, z=-1.45, cara=[(0, 'desconfiado'), (42.2, 'orgulho')], olha=[(41, 0, 40), (42.2, 0, 0)], gestos=[s(41, cab=0.26), s(42.2, cab=-0.06, tomba=-0.12)]))),
    plano(42.74, 45.06, 'branco', [(-0.8, -6.2, 2.6), (-1.6, -4.8, 3.6)], [(-6.8, -1.0, 3.2), (-6.8, -1.0, 3.8)], (23, 26), (-6, 4), 280, 1, clima='branco', soco=[(44.5, 0.06)], nome='a ana', acao=junto(porta_b(), bracos('ana', [(42, *CRUZA)])),
          quem=dict(ana=ator(ANA_P, cara=[(0, 'desconfiado')], gestos=[g(42, vira=-0.2, tomba=0.08), g(44.2, vira=-0.35, tomba=-0.1, cab=-0.06)]))),
    plano(45.06, 46.26, 'branco', [(-2.6, -2.6, 4.5), (-3.5, -2.2, 4.6)], [(-6.8, -1.0, 4.5), (-6.8, -1.0, 4.55)], (30, 35), (3, -3), 170, 1, clima='branco', soco=[(45.90, 0.08)], nome='me olhando', acao=junto(porta_b(), bracos('ana', [(42, *CRUZA)])),
          quem=dict(ana=ator(ANA_P, cara=[(0, 'desconfiado'), (45.85, 'travesso')], gestos=[g(45, vira=-0.1, cab=0.05), g(45.85, tomba=0.16, vira=-0.15)]))),
    plano(46.26, 47.86, 'branco', [(-3.8, 2.2, 4.6), (-4.4, 3.0, 4.8)], [(-6.8, 6.8, 4.7), (-6.8, 6.8, 4.75)], (29, 33), (-4, 4), 180, 1, clima='branco', nome='minha vizinha', acao=porta_b(),
          quem=dict(kromo=ator(CANTO_K, cara=[(0, 'choque'), (46.5, 'apaixonado'), (47.2, 'vergonha')], gestos=[g(46, vira=0.3), g(46.5, tomba=0.16, vira=0.2), g(47.2, ombro_d=2.5, abre_d=0.2, tomba=-0.12, cab=0.08)]))),
    plano(47.86, 49.86, 'branco', [(-3.0, -5.4, 4.0), (-3.4, -4.2, 4.3)], [(-5.9, 0.6, 4.3), (-5.9, 0.6, 4.4)], (26, 30), (4, -3), 220, 1, clima='branco', soco=[(47.94, 0.07), (49.06, 0.05)], nome='kromo?', acao=porta_b(),
          quem=dict(ana=ator((-5.9, 0.4, 0.45), cara=[(0, 'uau'), (48.45, 'desconfiado')], fala=(47.9, 49.82), gestos=[g(47, tronco=0.08), g(48.4, ombro_d=1.0, abre_d=0.5, tomba=0.1), g(49.1, ombro_d=1.1, ombro_e=1.1, abre_d=0.6, abre_e=0.6, tomba=-0.1)]))),
    plano(49.86, 51.32, 'branco', [(1.6, -12.4, 5.2), (0.5, -11.4, 4.6)], [(0.0, 1, 3.9), (0.0, 1, 4.1)], (24, 27), (-4, 3), 380, 1, clima='branco', soco=[(50.5, 0.06)], nome='sala de todo mundo', acao=porta_b(),
          quem=os4(kromo=dict(cara=[(0, 'choque')], gestos=[g(49, vira=-0.5)]), ana=dict(cara=[(0, 'uau')], gestos=[g(49, vira=0.4)]), lia=dict(cara=[(0, 'choque')], gestos=[g(49, vira=-0.3)]), tanque=dict(cara=[(0, 'choque')], gestos=[g(49, vira=0.5, cab=0.1)]))),
    plano(51.32, 52.80, 'branco', [(-3.4, -7.0, 4.4), (2.2, -6.0, 5.0)], [(-2.7, 0, 4.4), (2.2, 1, 5.0)], (25, 25), (4, -4), 300, 1, clima='branco', nome='escola diferente', acao=porta_b(), quem=os4(kromo=dict(gestos=[g(51, vira=-0.4), g(51.6, ombro_d=1.2)]), ana=dict(cara=[(0, 'uau')], gestos=[g(51), g(51.8, ombro_e=1.2, tomba=0.1)]), lia=dict(gestos=[g(51, cab=0.1)]), tanque=dict(cara=[(0, 'triste')], gestos=[g(51), g(52.2, ombro_d=1.3, tomba=0.15)]))),
    plano(52.80, 53.68, 'branco', [(0.3, -7.6, 10.2), (0.3, -5.6, 10.4)], [(0.4, 0.6, 2.6), (0.4, 0.8, 2.8)], (21, 24), (-8, 6), 360, 'cima', curva='bate', clima='branco', soco=[(53.30, 0.09)], nome='mesma hora', acao=porta_b(), quem=os4(**{n: dict(cara=[(0, 'choque2')], gestos=[g(52, cab=-0.35)]) for n in R4})),
    # ---- 53,7 a 69,4 s: três tentativas de abrir a porta
    plano(53.68, 55.58, 'branco', [(2.6, -5.2, 3.4), (2.0, -4.2, 4.0)], [(1.2, 0.7, 4.0), (1.2, 0.7, 4.3)], (26, 30), (5, -3), 220, 1, clima='branco', nome='quatro paredes', acao=porta_b(),
          quem=os4(lia=dict(cara=[(0, 'orgulho'), (54.8, 'psiu')], olha=[(54.8, -60, 0), (55.1, 60, 0)], gestos=[g(53, ombro_e=1.1), g(54.75, ombro_d=1.5, abre_d=0.9, ombro_e=1.1, vira=-0.5), g(55.05, ombro_d=1.9, abre_d=0.2, ombro_e=1.1, vira=0.5)]), ana=dict(gestos=[g(53, vira=-0.5)]))),
    plano(55.58, 57.24, 'branco', [(-1.6, -2.4, 3.0), (-0.8, -0.2, 3.8)], [(0.9, 9, 4.1), (0.9, 9, 4.1)], (20, 23), (-4, 2), 260, 1, clima='branco', soco=[(56.28, 0.09)], nome='nenhuma macaneta', acao=porta_b(), quem=dict(lia=ator((3.6, 6.2, 2.35), cara=[(0, 'desconfiado')], gestos=[g(55, ombro_e=1.1), g(55.8, ombro_d=1.45, ombro_e=1.1, vira=-0.6)]))),
    plano(57.24, 59.16, 'branco', [(-7.4, -1.6, 3.0), (-6.6, 2.2, 3.4)], [(0.4, -2.4, 4.2), (0.4, 7.2, 4.4)], (19, 22), (6, -5), 320, 1, clima='branco', soco=[(58.66, 0.16)], treme=0.002, nome='o tranco', acao=porta_b(),
          quem=dict(tanque=ator(trilha=[(57.2, 0.4, -3.0, FR), (57.85, 0.4, -3.2, FR), (58.64, 0.4, 7.15, FR - 0.9), (58.9, 0.4, 6.7, FR - 0.9)], passo=1.2, cara=[(0, 'bravo'), (58.6, 'ai')], gestos=[g(57, tronco=0.1), g(57.8, tronco=0.35, ombro_d=0.6), g(58.6, tronco=0.12, lado=0.2, ombro_d=0.5)]),
                    lia=ator((6.6, 5.6, 2.0), cara=[(0, 'choque')]))),
    plano(59.16, 60.24, 'branco', [(-1.6, 0.8, 3.9), (-1.2, 1.6, 4.4)], [(0.6, 7.6, 4.8), (0.6, 7.6, 4.9)], (25, 29), (-5, 3), 240, 1, clima='branco', nome='nem tremeu', acao=porta_b(), quem=dict(tanque=ator((0.9, 6.9, 0.25), cara=[(0, 'ai'), (59.7, 'desconfiado')], olha=[(59.8, -60, 0)], gestos=[g(59, tronco=-0.05, ombro_e=1.5, cab=0.1), g(59.75, vira=-0.7, ombro_e=1.2)]))),
    plano(60.24, 61.18, 'branco', [(0.0, 0.8, 4.4), (0.2, 1.8, 4.8)], [(0.9, 6.9, 4.9), (0.9, 6.9, 5.0)], (28, 32), (4, -4), 220, 1, curva='bate', clima='branco', soco=[(60.76, 0.08)], nome='o tanque tremeu', acao=porta_b(), quem=dict(tanque=ator((0.9, 6.9, -0.05), cara=[(0, 'tonto')], gestos=[g(60, abre_d=0.45, abre_e=0.45)], treme=0.10))),
    plano(61.18, 63.00, 'branco', [(5.4, 8.1, 4.5), (4.7, 8.0, 4.6)], [(0.5, 6.8, 4.1), (0.6, 6.9, 4.2)], (25, 29), (-4, 4), 230, 1, clima='branco', nome='o grampo', acao=porta_b(),
          quem=dict(ana=ator((0.4, 6.2, FR - 0.45), cara=[(0, 'travesso')], olha=[(61.2, -30, 10)], gestos=[g(61, ombro_d=0.5)] + [g(61.6 + 0.17 * k, ombro_d=1.45 + 0.10 * (-1) ** k, tronco=0.12, tomba=0.10) for k in range(9)]))),
    plano(63.00, 64.46, 'branco', [(-1.6, 0.8, 4.0), (-1.0, 1.8, 4.3)], [(0.3, 6.5, 4.2), (0.3, 6.5, 4.3)], (26, 30), (5, -3), 220, 1, clima='branco', soco=[(63.5, 0.08)], nome='sem fechadura', acao=porta_b(), quem=dict(ana=ator((0.4, 6.4, 0.25), cara=[(0, 'desconfiado'), (63.9, 'triste')], gestos=[g(62, ombro_d=1.3), g(63.45, ombro_d=1.0, ombro_e=1.0, abre_d=0.95, abre_e=0.95, tomba=0.18)]))),
    plano(64.46, 66.62, 'branco', [(2.6, 8.5, 1.1), (1.5, 8.4, 0.5)], [(0.3, 5.2, 0.9), (0.2, 6.4, 1.0)], (22, 26), (6, -4), 170, 1, clima='branco', nome='deitei no chao', acao=junto(porta_b(), gira_x('kromo', [(64.3, 0.2, 0.0), (64.95, math.pi / 2, 0.55)])),
          quem=dict(kromo=ator((0.2, 2.2, FR), cara=[(0, 'desconfiado'), (65.4, 'psiu')], gestos=[g(64, ombro_d=2.2, ombro_e=2.2, cab=-0.4), g(65.0, ombro_d=2.5, ombro_e=2.5, abre_d=0.7, abre_e=0.7, cab=-0.95)]), tanque=ator((4.6, -3.6, FR), cara=[(0, 'choro')]), ana=ator((-3.4, -2.6, FR), cara=[(0, 'desconfiado')], gestos=[g(64, tronco=0.12)]), lia=ator((0.6, -5.2, FR), cara=[(0, 'choque')]))),
    plano(66.62, 68.68, 'branco', [(0.2, 4.9, 0.72), (0.1, 6.0, 0.52)], [(0, 9.2, 0.42), (0, 9.2, 0.32)], (22, 26), (-2, 2), 24, 1, clima='branco', soco=[(67.78, 0.08)], treme=0.002, nome='se mexia', acao=junto(porta_b(), bicho(67.0)), quem={}),
    plano(68.68, 69.48, 'branco', [(1.5, 8.3, 0.75), (1.2, 8.2, 0.8)], [(0.2, 6.8, 0.95), (0.2, 6.8, 0.95)], (19, 23), (4, -2), 60, 'cima', curva='bate', clima='branco', soco=[(68.98, 0.12)], treme=0.003, nome='era grande', acao=junto(porta_b(), gira_x('kromo', [(64.3, math.pi / 2, 0.55), (64.95, math.pi / 2, 0.55)])),
          quem=dict(kromo=ator((0.2, 2.2, FR), cara=[(0, 'choque2')], gestos=[g(65.0, ombro_d=2.5, ombro_e=2.5, abre_d=0.7, abre_e=0.7, cab=-0.95)], treme=0.02))),
    # ---- 69,5 a 80,9 s: o tapete e o giz amarelo
    plano(69.48, 72.00, 'branco', [(0.4, -5.4, 9.6), (0, -2.8, 10.6)], [(0, -1.5, 0), (0, -1.42, 0)], (21, 22), (-14, 4), 260, 1, clima='branco', soco=[(71.44, 0.06)], nome='o tapete', acao=porta_b(), quem={}),
    plano(72.00, 74.68, 'branco', [(1.2, -8.4, 4.2), (2.5, -7.6, 2.8)], [(2.2, -3.4, 0), (3.1, -4.4, 0)], (24, 30), (8, -3), 190, 1, clima='branco', nome='um numero de giz', acao=porta_b(), quem={}),
    plano(74.68, 75.72, 'branco', [(3.3, -6.8, 3.0), (3.25, -6.1, 2.6)], [(3.15, -4.5, 0.1), (3.15, -4.5, 0.1)], (27, 33), (-5, 5), 130, 1, curva='bate', clima='branco', soco=[(74.78, 0.10), (75.30, 0.14)], nome='quatro', acao=porta_b(), quem={}),
    plano(75.72, 77.20, 'branco', [(1.2, -6.6, 0.4), (1.1, -6.0, 0.6)], [(0.7, 0.6, 4.2), (0.7, 0.6, 4.5)], (15.5, 17), (-5, 5), 330, 1, clima='branco', nome='gente no quarto', acao=porta_b(),
          quem=dict(kromo=ator((-2.3, -0.8, 0.3), cara=[(0, 'choque')], olha=[(75, 0, 50)], gestos=[g(75, tronco=0.2, cab=0.28)]), ana=ator((-0.1, 0.7, 0.1), cara=[(0, 'uau')], olha=[(75, 0, 50)], gestos=[g(75, tronco=0.2, cab=0.28)]), lia=ator((2.0, 0.5, -0.05), cara=[(0, 'desconfiado')], olha=[(75, 0, 50)], gestos=[g(75, tronco=0.18, cab=0.28, ombro_e=1.1)]),
                    tanque=ator((3.6, 3.0, -0.2), cara=[(0, 'choque')], olha=[(75, 0, 50)], gestos=[g(75, tronco=0.18, cab=0.28)]))),
    plano(77.20, 78.46, 'branco', [(0.0, -8.2, 2.6), (0.8, -7.6, 2.3)], [(3.6, -3.0, 2.0), (3.5, -3.2, 2.0)], (24, 27), (4, -4), 220, 1, clima='branco', nome='o dedo no giz', acao=porta_b(),
          quem=dict(kromo=ator((4.5, -1.9, -0.15), z=-1.30, cara=[(0, 'desconfiado')], olha=[(77, -20, 50)], gestos=[s(77, ombro_d=0.95, tronco=0.35, cab=0.25), s(77.6, ombro_d=0.72, tronco=0.48, cab=0.25), s(77.9, ombro_d=0.95, tronco=0.42, cab=0.25), s(78.15, ombro_d=0.72, tronco=0.48, cab=0.25)]))),
    plano(78.46, 79.14, 'branco', [(2.2, -9.0, 4.2), (2.6, -8.4, 4.2)], [(3.7, -2.6, 3.1), (3.7, -2.6, 3.2)], (27, 31), (-5, 2), 180, 1, curva='bate', clima='branco', soco=[(78.60, 0.10)], nome='era amarelo', acao=porta_b(), quem=dict(kromo=ator((4.5, -1.9, -0.25), z=-1.30, cara=[(0, 'choque')], olha=[(78.5, -50, 10)], gestos=[s(78, ombro_d=1.35, cab=0.05, vira=-0.2)]))),
    plano(79.14, 80.90, 'sala_t', [(4.6, -8.8, 5.7), (3.4, -9.9, 5.4)], [(1.5, -11.9, 5.1), (1.55, -11.9, 5.1)], (28, 34), (5, -3), 180, 1, clima='parado', soco=[(79.9, 0.08)], nome='igual ao da professora', acao=giz(), quem=PROF),
    # ---- 80,9 a 106,8 s: a voz
    plano(80.90, 82.34, 'branco', [(0.4, -11.6, 3.0), (0.4, -10.2, 3.6)], [(0.6, 1, 4.6), (0.6, 1, 5.0)], (23, 26), (-6, 5), 260, 1, curva='bate', clima='vermelho', soco=[(81.5, 0.10)], nome='luzes vermelhas', acao=porta_b(), quem=os4(**{n: dict(cara=[(0, 'choque2')], gestos=[g(80, cab=-0.05), g(81.3, cab=-0.35, vira=0.3 * (-1) ** i)], pulos=[(81.02, 0.25, 0.3)]) for i, n in enumerate(R4)})),
    plano(82.34, 83.80, 'branco', [(4.4, -4.2, 3.0), (2.6, -3.0, 3.8)], [(-8.8, 0.4, 5.6), (-8.8, 0.5, 5.8)], (23, 25), (5, -2), 120, 1, clima='vermelho', soco=[(82.86, 0.10)], nome='a tela acendeu', acao=junto(porta_b(), tela_acende(82.84)),
          quem=dict(kromo=ator((-3.8, 1.9, W + 0.1), cara=[(0, 'choque')], gestos=[g(82, cab=-0.1)]), ana=ator((-3.6, -1.6, W - 0.1), cara=[(0, 'choque')], gestos=[g(82, cab=-0.1)]))),
    plano(83.80, 85.42, 'branco', [(-1.4, -1.0, 5.0), (-3.2, -0.2, 5.5)], [(-8.8, 0.5, 5.9), (-8.8, 0.5, 6.0)], (26, 29), (-3, 3), 20, 1, clima='vermelho', nome='sem rosto', acao=junto(porta_b(), sombra()), quem={}),
    plano(85.42, 87.04, 'branco', [(1.0, -4.6, 5.4), (1.9, -3.4, 6.6)], [(3.7, -0.4, 11.0), (3.7, -0.4, 11.0)], (24, 30), (7, -4), 60, 1, clima='vermelho', soco=[(86.66, 0.12)], nome='alto-falante', acao=junto(porta_b(), sombra(), chia(86.60)), quem={}),
    plano(87.04, 88.42, 'branco', [(2.2, -7.8, 4.0), (2.1, -6.8, 4.6)], [(2.0, 1.6, 4.9), (2.0, 1.6, 5.1)], (25, 28), (5, -5), 240, 1, clima='vermelho', nome='voz enrolada', acao=junto(porta_b(), sombra()), quem=os4(lia=dict(cara=[(0, 'ai')], gestos=[g(86), g(87.2, abre_d=0.15, abre_e=0.15, ombro_d=2.7, ombro_e=2.7, cab=0.12)]), tanque=dict(cara=[(0, 'panico')], gestos=[g(86), g(87.3, ombro_d=2.7, ombro_e=2.7, cab=0.2, tronco=0.1)], treme=0.03))),
    plano(88.42, 90.22, 'branco', [(-2.4, 2.8, 5.0), (-3.6, 1.6, 5.4)], [(-8.8, 0.5, 5.9), (-8.8, 0.5, 5.9)], (27, 30), (-6, 4), 20, 1, clima='vermelho', nome='gente e robo', acao=junto(porta_b(), sombra([(88.5, 90.2)])), quem={}),
    plano(90.22, 91.52, 'branco', [(-3.2, -0.4, 5.6), (-4.2, 0.2, 5.8)], [(-8.8, 0.5, 5.9), (-8.8, 0.5, 5.9)], (22, 25), (3, -3), 20, 1, curva='bate', clima='vermelho', soco=[(90.34, 0.08), (90.98, 0.06)], nome='nao e um teste', acao=junto(porta_b(), sombra([(90.3, 91.45)], 1.04)), quem={}),
    plano(91.52, 92.28, 'branco', [(-0.2, -9.6, 2.8), (-0.2, -8.6, 3.3)], [(-0.2, 1, 4.5), (-0.2, 1, 4.6)], (22, 25), (-7, 5), 260, 1, curva='bate', clima='vermelho', soco=[(91.60, 0.16)], treme=0.004, nome='sobrevivam', acao=junto(porta_b(), sombra()), quem=os4(**{n: dict(cara=[(0, 'choque2' if n in ('ana', 'lia') else 'grito')], gestos=[g(91, abre_d=0.5, abre_e=0.5, cab=-0.12, vira=-0.2)], treme=0.02) for n in R4})),
    plano(92.28, 93.28, 'branco', [(-0.8, -1.6, 3.2), (-0.3, 0.8, 3.8)], [(0, 9, 4.0), (0, 9, 4.0)], (24, 28), (5, -3), 160, 1, clima='vermelho', soco=[(92.9, 0.10)], nome='atras dessa porta', acao=junto(porta_b(), sombra()), quem={}),
    plano(93.28, 94.94, 'branco', [(-2.6, 1.8, 4.8), (-3.8, 1.0, 5.4)], [(-8.8, 0.5, 5.9), (-8.8, 0.5, 5.9)], (21, 25), (-4, 4), 20, 1, clima='vermelho', soco=[(93.34, 0.07)], nome='o labirinto espera', acao=junto(porta_b(), sombra([(93.28, 94.8)], 1.06)), quem={}),
    plano(94.94, 96.08, 'branco', [(-1.6, -2.0, 4.6), (-2.6, -1.0, 5.2)], [(-8.8, 0.5, 5.6), (-8.8, 0.5, 5.7)], (25, 28), (4, -2), 20, 1, curva='bate', clima='vermelho', soco=[(95.7, 0.10)], nome='uma hora', acao=junto(porta_b(), sombra([(94.96, 96.0)], 1.08)), quem={}),
    plano(96.08, 96.90, 'branco', [(-3.6, 0.2, 5.6), (-4.8, 0.5, 5.8)], [(-8.8, 0.5, 6.0), (-8.8, 0.5, 6.0)], (22, 26), (-2, 2), 20, 1, clima='vermelho', nome='quem nao sair', acao=junto(porta_b(), sombra([(96.1, 96.8)], 1.12)), quem={}),
    plano(96.90, 98.36, 'branco', [(-1.8, -7.8, 3.8), (-1.9, -6.6, 4.3)], [(-1.7, 0, 4.4), (-1.7, 0, 4.6)], (25, 31), (5, -4), 250, 1, clima='vermelho', soco=[(96.96, 0.10), (97.88, 0.10)], nome='nunca mais', acao=junto(porta_b(), sombra()), quem=os4(kromo=dict(cara=[(0, 'choque2'), (97.8, 'emocionado')], gestos=[g(96, cab=-0.05), g(97.8, cab=0.14)]), ana=dict(cara=[(0, 'choque2'), (97.8, 'triste')], gestos=[g(96), g(97.8, cab=0.12, vira=0.3)]))),
    plano(98.36, 99.46, 'branco', [(-0.2, -4.4, 2.6), (0.2, -3.8, 2.0)], [(1.2, 0.2, 2.8), (1.0, -0.6, 1.3)], (26, 29), (-5, 4), 210, 1, clima='vermelho', soco=[(99.0, 0.06)], nome='parou de escrever', acao=junto(porta_b(), sombra(), lapis_cai(0.45, -1.2, 2.8, 98.46)), quem=os4(lia=dict(cara=[(0, 'triste')], gestos=[g(98, ombro_d=0.9, ombro_e=1.1, cab=0.1)]))),
    plano(99.46, 101.34, 'branco', [(0.4, -5.8, 4.2), (0.7, -4.8, 4.4)], [(1.35, 0.7, 4.2), (1.35, 0.7, 4.3)], (28, 33), (4, -3), 200, 1, clima='vermelho', soco=[(100.98, 0.07)], nome='nem pra ver minha mae', acao=junto(porta_b(), sombra()), quem=os4(lia=dict(cara=[(0, 'triste'), (100.35, 'choro')], gestos=[g(99, ombro_e=0.9), g(100.4, ombro_e=0.7, cab=0.08, tomba=0.14)]))),
    plano(101.34, 102.54, 'branco', [(1.6, -3.8, 5.2), (2.0, -2.8, 5.7)], [(2.6, 3.4, 5.4), (2.6, 3.4, 5.6)], (26, 30), (-5, 3), 220, 1, clima='vermelho', nome='parou de chorar', acao=junto(porta_b(), sombra()), quem=dict(tanque=ator(R4['tanque'], cara=[(0, 'choro'), (101.85, 'choque2')], gestos=[g(101, cab=0.2, tomba=0.1), g(101.85, cab=-0.05)]))),
    plano(102.54, 104.02, 'branco', [(2.0, -2.2, 5.6), (2.2, -1.4, 5.8)], [(2.6, 3.4, 5.6), (2.6, 3.4, 5.7)], (27, 33), (4, -4), 150, 1, curva='bate', clima='branco', soco=[(102.9, 0.12)], nome='ficou branco', acao=porta_b(), quem=dict(tanque_b=ator(R4['tanque'], cara=[(0, 'choque2')], gestos=[g(102, abre_d=0.15, abre_e=0.15)], treme=0.025))),
    plano(104.02, 105.14, 'branco', [(-0.6, -7.2, 5.4), (-0.8, -6.4, 5.2)], [(-1.3, -1.0, 3.2), (-1.35, -1.2, 3.1)], (24, 28), (-4, 3), 220, 1, clima='vermelho', soco=[(104.4, 0.08)], nome='segurou a minha mao', acao=junto(porta_b(), sombra(), bracos('ana', [(103, (0.0, 0.0), (0.0, 0.0)), (104.3, (1.34, -0.42), (0.0, 0.0))])),
          quem=dict(kromo=ator((-3.0, 0, 0.0), cara=[(0, 'choque2')], gestos=[g(103), g(104.35, ombro_e=0.66)]), ana=ator((0.25, 0, 0.0), cara=[(0, 'calma')], gestos=[g(103)]))),
    plano(105.14, 106.88, 'branco', [(-2.2, -6.4, 4.4), (-1.8, -5.2, 4.6)], [(-1.35, 0, 4.4), (-1.35, 0, 4.5)], (19, 21), (5, -3), 230, 1, clima='vermelho', soco=[(106.24, 0.08)], nome='fingiu que nao', acao=junto(porta_b(), sombra()),
          quem=dict(kromo=ator((-3.0, 0, 0.1), cara=[(0, 'apaixonado'), (106.3, 'vergonha')], gestos=[g(105, vira=0.5, tomba=0.12), g(106.3, vira=0.25, tomba=-0.1)]), ana=ator((0.25, 0, -0.1), cara=[(0, 'vergonha'), (105.85, 'cantarola')], olha=[(105.9, 60, -30)], gestos=[g(105, vira=-0.35), g(105.85, vira=0.2, cab=-0.16, tomba=0.14)]))),
    # ---- 106,9 a 125,6 s: a porta abre
    plano(106.88, 108.72, 'branco', [(0.8, -9.4, 3.2), (0.6, -7.8, 3.8)], [(0.6, 9, 4.2), (0.6, 9, 4.4)], (24, 26), (-4, 3), 220, 1, clima='labirinto', nome='a porta abriu sozinha', acao=junto(porta_b(106.95, 1.75), sombra(), nuvens()), quem=os4(P4)),
    plano(108.72, 110.94, 'branco', [(0, 4.8, 2.4), (0, 11.0, 2.6)], [(0, 40, 9), (0, 46, 40)], (20, 18), (3, -3), 60, 1, clima='labirinto', nome='paredes de pedra', acao=junto(porta_b(0), nuvens()), quem={}),
    plano(110.94, 112.66, 'branco', [(-3.5, 22, 2.0), (-1.5, 25, 3.0)], [(1, 46, 30), (0, 54, 46)], (19, 21), (-10, 8), 0, 1, clima='labirinto', nome='as nuvens', acao=junto(porta_b(0), nuvens(4.5)), quem={}),
    plano(112.66, 115.10, 'branco', [(0.6, 20.4, 2.4), (0.4, 18.6, 3.2)], [(0.2, 9.6, 4.0), (0.2, 9.6, 4.3)], (23, 26), (4, -4), 330, 1, clima='labirinto', soco=[(114.22, 0.10), (114.66, 0.08)], treme=0.003, nome='arrastou um passo', acao=junto(porta_b(0), pedras(114.25, 12)),
          quem=dict(kromo=ator((-0.7, 7.7, FR), cara=[(0, 'desconfiado'), (114.22, 'choque2')], olha=[(113, 40, -10)], gestos=[g(112, tronco=0.2, vira=0.2), g(114.22, tronco=-0.12, ombro_d=1.0, ombro_e=1.0)], pulos=[(114.22, 0.25, 0.3)], treme=0.01), ana=ator((1.75, 6.9, FR), cara=[(0, 'desconfiado'), (114.22, 'choque')], gestos=[g(112, tronco=0.15), g(114.24, tronco=-0.1)], pulos=[(114.24, 0.25, 0.3)]),
                    lia=ator((-1.9, 4.6, FR), cara=[(0, 'choque')], pulos=[(114.26, 0.25, 0.3)]), tanque=ator((0.6, 2.6, FR), cara=[(0, 'choro')], gestos=[g(112), g(114.25, ombro_d=2.3, ombro_e=2.3)], treme=0.04))),
    plano(115.10, 117.30, 'branco', [(-0.8, 26.5, 5.6), (-0.4, 25.0, 5.2)], [(0.1, 12.5, 3.4), (0.1, 13.0, 3.6)], (22, 24), (-6, 5), 380, 1, clima='labirinto', soco=[(116.04, 0.10)], treme=0.003, nome='empurraram a gente', acao=junto(porta_b(0), oculos(0), nuvens()),
          quem=dict(kromo=ator(trilha=[(115.6, -0.7, 9.6, FR), (116.8, -3.5, 17.2, FR + 0.2)], passo=1.0, cara=[(0, 'panico'), (116.0, 'grito')], gestos=[g(115), g(116.0, ombro_d=1.9, ombro_e=1.9, tronco=0.3, cab=-0.2)]), ana=ator(trilha=[(115.65, 1.65, 8.8, FR), (116.9, 2.9, 17.0, FR - 0.2)], passo=1.0, cara=[(0, 'choque')], gestos=[g(115), g(116.05, ombro_d=1.7, ombro_e=1.7, tronco=0.28)]),
                    lia=ator(trilha=[(115.9, -0.6, 6.6, FR), (117.2, -4.4, 13.0, FR + 0.2)], passo=1.0, cara=[(0, 'choque')], gestos=[g(115), g(116.3, tronco=0.25, ombro_e=1.2)]), tanque=ator(trilha=[(115.9, 1.4, 4.6, FR), (117.2, 5.2, 13.2, FR - 0.2)], passo=1.0, cara=[(0, 'choro')], gestos=[g(115), g(116.3, tronco=0.25, ombro_d=1.9, ombro_e=1.9)]),
                    capuz1=ator(trilha=[(115.6, -1.6, 3.0, FR), (116.8, -1.2, 9.4, FR)], passo=0.7, gestos=[g(115, ombro_d=1.5, ombro_e=1.5, tronco=0.15)]), capuz2=ator(trilha=[(115.7, 1.8, 0.6, FR), (116.9, 1.5, 9.2, FR)], passo=0.7, gestos=[g(115, ombro_d=1.5, ombro_e=1.5, tronco=0.15)]))),
    plano(117.30, 119.70, 'branco', [(-3.6, 23.6, 3.8), (-3.5, 21.6, 4.6)], [(-3.3, 16.4, 4.6), (-3.3, 16.4, 4.8)], (27, 36), (3, -3), 230, 1, clima='labirinto', soco=[(118.10, 0.07), (118.80, 0.07)], nome='eu vi uma coisa', acao=junto(porta_b(0), nuvens()),
          quem=dict(kromo=ator((-3.3, 16.4, FR + 0.1), cara=[(0, 'panico'), (117.95, 'desconfiado'), (118.75, 'choque2')], olha=[(117.9, 50, 20)], gestos=[g(117, tronco=0.12), g(117.95, vira=0.35, cab=0.1), g(118.75, vira=0.2, cab=-0.08)]))),
    plano(119.70, 121.48, 'branco', [(-0.4, 17.4, 5.0), (-0.7, 16.2, 5.6)], [(0.2, 9.0, 4.2), (-0.3, 9.8, 4.1)], (24, 30), (5, -4), 130, 1, clima='labirinto', soco=[(120.5, 0.06)], nome='no pulso', acao=junto(porta_b(0), oculos(0)), quem=dict(capuz3=ator((0.4, 8.2, FR - 0.35), gestos=[g(119, ombro_d=0.3, ombro_e=1.35, tronco=0.06), g(120.6, ombro_d=0.2, ombro_e=1.15)]))),
    plano(121.48, 123.16, 'branco', [(-1.5, 13.6, 7.2), (-1.4, 13.0, 6.9)], [(-0.75, 10.4, 4.1), (-0.75, 10.4, 4.1)], (31, 38), (-4, 4), 45, 1, curva='bate', clima='labirinto', soco=[(121.78, 0.08), (122.56, 0.08)], nome='relogio rosa', acao=junto(porta_b(0), oculos(0)), quem=dict(capuz3=ator((0.4, 8.2, FR - 0.35), gestos=[g(119, ombro_d=0.2, ombro_e=1.15)]))),
    plano(123.16, 125.60, 'sala_t', [(5.6, -6.6, 4.6), (4.7, -7.3, 4.9)], [(1.9, -9.9, 2.9), (1.5, -10.1, 3.2)], (25, 28), (4, -4), 190, 1, clima='parado', soco=[(123.88, 0.08)], nome='da minha professora', acao=giz(), quem=PROF),
]

PAREDE_F = ('deitei no chao', 'era grande', 'arrastou um passo', 'empurraram a gente', 'eu vi uma coisa', 'no pulso', 'relogio rosa')


# ---------------------------------------------------------------- objetos de mão e o que aparece em cada plano

def na_mao(J, lado, fz, dy=-0.62, dz=-1.92, giro=(0, 0, 0)):
    """Prende na mão (braço solto, para baixo) o que fz montar em volta da origem. Com o braço à frente, -Y vira para cima e -Z para a frente."""
    M.bpy.context.view_layer.update()
    o = J['ombro_' + lado].matrix_world.translation
    e = M.r6.vazio(J['nome'] + '_mao_' + lado, (0, 0, 0))
    fz(e)
    M.bpy.context.view_layer.update()
    e.location, e.rotation_euler = o + V((0, dy, dz)), giro
    return [x for x in prende(e, J['ombro_' + lado]).children_recursive]


def caderninho(e):
    caixa('cadl_c', (1.15, 0.10, 1.45), (0, 0, 0), mat('plast_cad_l', '#2f9ad8', 0.5), pai=e, chanfro=0.03)
    caixa('cadl_f', (1.05, 0.05, 1.36), (0, -0.07, 0), mat('caixa_folhas', '#fbf8ee', 0.8), pai=e, chanfro=0)
    for k in range(6):
        caixa('cadl_l', (0.75 - 0.2 * (k % 3 == 2), 0.012, 0.035), (-0.08, -0.10, 0.48 - 0.19 * k), mat('liso_tinta', '#4a5fa8', 0.8), pai=e, chanfro=0)
    for k in range(8):
        forma('cadl_e', 'anel', (-0.45 + 0.13 * k, -0.03, 0.72), mat('metal_espiral', '#c9ccd2', 0.3, metal=1.0), giro=(0, math.pi / 2, 0), pai=e, major_radius=0.08, minor_radius=0.015, major_segments=16, minor_segments=6)


def grampo(e):
    m = mat('metal_grampo', '#ffd23a', 0.2, metal=1.0)
    for s_ in (-1, 1):
        forma('grampo', 'cilindro', (s_ * 0.06, 0, -0.35), m, pai=e, vertices=10, radius=0.03, depth=0.8)
    forma('grampo', 'esfera', (0, 0, 0.06), mat('plast_gr_f', '#ff6fae', 0.3), pai=e, radius=0.15)


def dedo_de_giz(e):
    forma('dedo', 'esfera', (0, 0, 0), mat('giz_am', '#ffd83a', 0.95), (1.5, 0.35, 1.0), pai=e, radius=0.22)


def mostra(J, meus):
    """Esconde o que não é do plano e devolve ao lugar tudo o que outro plano mexeu."""
    mao = {}
    if 'lia' in J:
        mao['caderno'] = na_mao(J['lia'], 'e', caderninho)
        mao['lapis'] = na_mao(J['lia'], 'd', Li.lapis, -0.45, -1.9, (2.1, 0, 0))
    if 'ana' in J:
        mao['grampo'] = na_mao(J['ana'], 'd', grampo, -0.1, -1.85)
    if 'kromo' in J:
        mao['dedo'] = na_mao(J['kromo'], 'd', dedo_de_giz, -0.50, -1.80)
    grupos = dict(GRUPOS)
    if 'lab' in grupos and all(p['t'][0] < 106 for p in meus):          # porta fechada nesta rodada: o labirinto fica fora da conta
        for o in grupos.pop('lab'):
            o.hide_render = True
    for p in meus:
        f, n, t = p['f'][0], p['nome'], p['t'][0]
        ve = {'caderno', 'lapis'} if t < 98.8 else {'caderno'}
        if n == 'parou de escrever':
            ve = {'caderno'}
        ve |= {'grampo'} if n in ('o grampo', 'sem fechadura') else set()
        ve |= {'dedo'} if n == 'era amarelo' else set()
        ve |= {'parede_f'} if n in PAREDE_F else set()
        ve |= {'fresta'} if n in ('se mexia', 'deitei no chao', 'era grande') else set()
        ve |= {'tela'} if t > 82 else set()
        ve |= {'lab'} if t > 106 else set()
        for nome, objs in {**mao, **grupos}.items():
            for o in objs:
                o.hide_render = nome not in ve
                chave(o, 'hide_render', f)
        for k in ('giz', 'mosca', 'saco', 'coracao', 'lapis_cai', 'bicho'):
            if k in O:
                O[k].location = FORA
                chave(O[k], 'location', f)
        for k in ('po', 'pedras_c'):
            for o in O.get(k, []):
                o.location = FORA
                chave(o, 'location', f)
        for k, z in (('porta_s', 0.0), ('porta_b', 1.78 if t > 108.7 else 0.0)):
            if k in O:
                O[k].rotation_euler = (0, 0, z)
                chave(O[k], 'rotation_euler', f)
        if 'p_seg' in O:
            O['p_seg'].rotation_euler = (0, 1.0, 0)
            chave(O['p_seg'], 'rotation_euler', f)


G10.Lg.LUGARES['mostra'] = mostra
if __name__ == '__main__':
    M.roda(HISTORIA, G10.Lg.LUGARES)
