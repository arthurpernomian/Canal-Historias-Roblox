"""A cena do armário "viva" (16/12/2026): rosto redesenhado a cada quadro, corpo com mola e câmera por planos com transição.

Pedido do usuário: "O que eu mais preciso são de expressões faciais extremamente expressivas, fluidez de movimento, movimentação
da câmera, transições nos pontos corretos e ângulos da câmera. Se precisar vamos desenvolver motions graphics."
- Rosto: `rosto_vivo.py` (passa de uma expressão para a outra, pisca, olha, fala com o volume da voz).
- Corpo: cada junta segue o alvo por uma mola (passa do ponto e volta); a cabeça chega antes, os braços depois.
- Câmera: um plano por ideia, com ângulo próprio e sempre andando (cerca de 1,4 s, o medido no Ryex). A troca é um chicote:
  a câmera gira depressa para fora de um plano e entra girando no outro, em cima da palavra. Nada de corte seco.
- `tela.json`: onde cada rosto e objeto está na tela, quadro a quadro, para os grafismos (`grafismos.py`).
Uso: igual ao `cena_armario.py`: blender -b --python cena_viva.py -- SAIDA [--colisao] [--previa] [--tempos ...] [--quadros ...]
"""
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Euler, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import cena_armario as ca  # noqa: E402
import acabamento  # noqa: E402
import rosto_vivo as rv  # noqa: E402

cpu, cs = ca.cpu, ca.cs
ARGS = list(sys.argv)                                              # --simples = sem o acabamento, para comparar
if '--simples' in sys.argv:
    sys.argv.remove('--simples')
V = Vector
BONECOS = {}
cpu.PROF[:] = [(13.4, 2.0, 5.0, 0.0), (16.5, 2.0, -9.0, 0.0)]
for _trilha, _fim in ((cpu.KROMO, 11.7), (cpu.NINA, 11.9)):            # dentro da sala, o corpo vira um pouco para onde está a câmera
    _i = next(i for i, k in enumerate(_trilha) if k[0] == _fim)
    _x, _y, _g = _trilha[_i][1:]
    _trilha[_i:_i + 1] = [(a, _x, _y, _g + b) for a, b in ((5.2, 0), (5.65, 0.22), (7.0, 0.22), (7.4, -0.3), (10.2, -0.3), (10.5, 0.15), (_fim, 0.15))]
cpu.KROMO[-1] = (cpu.KROMO[-1][0], -12.4, -1.4, cpu.KROMO[-1][3])
cpu.NINA[-1] = (cpu.NINA[-1][0], -14.6, 0.95, cpu.NINA[-1][3] + 0.15)     # no fim, um pouco atrás do Kromo: os dois rostos cabem em pé
MENINA = '1'                                                          # a de cabelo marrom substituiu a Nina (usuário, 16/12/2026)
if '--menina' in sys.argv:                                              # --menina 2 = a loira; 0 = a Nina antiga
    _i = sys.argv.index('--menina')
    MENINA = sys.argv[_i + 1].replace('0', '')
    del sys.argv[_i:_i + 2]
if MENINA:
    import menina
    cpu.personagens.nina = lambda: getattr(menina, 'teste' + MENINA)(nome='nina')
SUMIR = {'gervasio': (17.9, 29.0), 'professora': (13.4, 16.45)}

# ---------------------------------------------------------------- o corpo

CANAIS = ('ombro_d', 'ombro_e', 'abre_d', 'abre_e', 'quadril_d', 'quadril_e', 'tronco', 'lado', 'cab', 'vira', 'tomba', 'z')
MOLA = {'ombro_d': (2.9, 0.42), 'ombro_e': (2.6, 0.42), 'abre_d': (2.9, 0.45), 'abre_e': (2.6, 0.45), 'quadril_d': (9, 0.9), 'quadril_e': (9, 0.9),
        'tronco': (2.6, 0.55), 'lado': (2.4, 0.5), 'cab': (3.6, 0.5), 'vira': (3.4, 0.55), 'tomba': (2.8, 0.45), 'z': (14, 0.9)}   # (Hz, freio)
PADRAO = dict.fromkeys(CANAIS, 0.0)


def g(t, **k):
    return (t, {**PADRAO, **k})


GESTOS = {
    'kromo': [
        g(0, tronco=0.20, cab=-0.12, vira=0.35), g(0.75, tronco=0.20, cab=-0.12, vira=-0.5), g(1.3, tronco=0.1, vira=0.3), g(1.9, tronco=0.16),
        g(3.15, ombro_d=0.5, ombro_e=0.5), g(3.28, ombro_d=1.7, ombro_e=1.7, abre_d=0.12, abre_e=0.0, cab=0.05, tronco=0.06),     # "Calma"
        g(3.83, ombro_d=0.95, ombro_e=0.95, vira=0.42, cab=0.02), g(4.03, ombro_d=0.95, ombro_e=0.95, vira=-0.42), g(4.25, ombro_d=0.8, ombro_e=0.2, vira=0.3, tomba=0.1),
        g(4.67, ombro_d=0.5, ombro_e=0.1, abre_d=0.5, tomba=-0.12, cab=0.06), g(5.2, ombro_d=0.2, ombro_e=0.2, tronco=0.1, cab=0.12),    # agacha para saltar
        g(5.55, abre_d=1.45, abre_e=0.0, tronco=-0.10, cab=-0.12, vira=0.45), g(6.5, ombro_d=0.4, abre_d=1.1, abre_e=0.0, vira=0.6, tomba=0.12),
        g(7.1, ombro_d=0.3, abre_d=0.8, abre_e=0.5, vira=0.35, tomba=-0.1), g(8.2, abre_d=0.4, abre_e=0.4, vira=-0.5, cab=-0.1),
        g(8.8, abre_d=1.3, abre_e=0.5, cab=-0.35, vira=-0.6), g(9.6, abre_d=1.0, abre_e=0.5, cab=-0.4, vira=-0.2),
        g(10.35, ombro_d=2.5, abre_d=0.2, cab=-0.28, tronco=-0.08), g(11.15, ombro_d=2.2, ombro_e=0.2, cab=-0.45, vira=0.7), g(11.9, tronco=0.12),
        g(12.8, tronco=0.18, cab=-0.1, vira=0.25), g(13.8, tronco=0.2, cab=-0.05, vira=-0.15, tomba=0.12), g(15.5, tronco=0.16, vira=0.5, cab=-0.05),
        g(16.36, tronco=0.18, ombro_d=0.5, ombro_e=0.5, vira=0.1, tomba=-0.14), g(17.42, tronco=0.26, cab=0.15, ombro_d=0.2, ombro_e=0.2),                # encolhe...
        g(17.55, ombro_d=2.35, ombro_e=0.3, abre_d=0.25, tronco=-0.14, cab=-0.12),                                                       # ... e o susto
        g(18.5, ombro_d=0.8, ombro_e=0.8, tronco=0.14, vira=0.5), g(19.6, ombro_d=0.8, ombro_e=0.3, tronco=0.05, vira=-0.2, cab=-0.1),
        g(20.35, ombro_d=1.2, ombro_e=0.2, tronco=-0.1), g(21.0, ombro_d=1.3, ombro_e=0.4), g(23.66, ombro_d=0.6, ombro_e=0.6, cab=-0.1, vira=0.3, tronco=0.08),
        g(25.5, ombro_d=0.7, ombro_e=0.5, vira=-0.4, cab=-0.15), g(27.2, ombro_d=0.8, ombro_e=0.1, vira=0.2, tronco=0.08),
        g(28.02, ombro_d=0.5, ombro_e=-0.1, vira=1.0, tronco=0.05), g(28.45, ombro_d=2.5, ombro_e=-0.45, abre_d=0.3, cab=-0.12, tronco=-0.1)],
    'nina': [
        g(0, tronco=0.18, cab=-0.1, vira=-0.3), g(0.9, ombro_e=1.3, tronco=0.05), g(1.3, ombro_e=0.2, vira=-0.6), g(1.7, tronco=0.15),
        g(3.2, vira=-0.3), g(4.2, vira=-0.5, tomba=0.15), g(5.2, tronco=0.1, cab=0.1), g(5.6, ombro_d=0.1, ombro_e=2.6, abre_e=0.3, tronco=-0.1, cab=-0.1),
        g(6.3, ombro_d=0.1, ombro_e=0.6, abre_e=0.4, vira=0.35, tomba=-0.15), g(7.1, ombro_e=0.4, vira=-0.4, tomba=0.14), g(8.8, cab=-0.35, vira=-0.5, ombro_e=0.6, abre_e=0.5),
        g(9.7, cab=-0.4, vira=-0.15, abre_e=0.7), g(10.45, cab=-0.25, ombro_e=0.8, ombro_d=0.3), g(11.3, cab=-0.4, vira=0.5), g(12.0, tronco=0.12),
        g(12.9, tronco=0.18, vira=-0.3, cab=-0.08), g(14.0, tronco=0.18, vira=0.1, tomba=-0.12), g(16.4, tronco=0.15, vira=-0.45, tomba=0.12), g(17.5, tronco=0.24, cab=0.14),
        g(17.64, ombro_e=2.4, ombro_d=0.1, abre_e=0.2, tronco=-0.15, cab=-0.12), g(18.6, ombro_e=0.9, tronco=0.1, vira=-0.5), g(19.8, ombro_e=0.9, vira=0.1),
        g(20.4, ombro_e=1.0, tronco=-0.08), g(23.7, ombro_e=0.6, ombro_d=0.6, vira=-0.4, tronco=0.1), g(25.6, ombro_e=0.5, ombro_d=0.7, vira=0.3),
        g(27.2, ombro_e=0.8, ombro_d=0.8, vira=-0.2, tronco=0.08), g(28.05, vira=-1.0, ombro_e=0.4, ombro_d=0.4), g(28.5, ombro_d=0.1, ombro_e=2.5, abre_e=0.3, cab=-0.12, tronco=-0.1)],
    'gervasio': [
        g(0), g(18.0, tomba=0.14, vira=0.2), g(18.5, tomba=-0.14, vira=-0.15), g(19.0, tomba=0.14, vira=0.15), g(19.45, tomba=-0.1), g(20.1, ombro_d=0.4, ombro_e=0.4, tronco=-0.08),
        g(20.28, ombro_d=1.5, ombro_e=1.5, tronco=0.14, vira=0.35), g(20.6, ombro_d=0.5, ombro_e=0.3), g(20.8, ombro_d=0.5, ombro_e=1.35, cab=0.2, tronco=0.05), g(22.08, ombro_e=1.15, ombro_d=0.5, cab=0.16),
        g(22.2, ombro_e=1.45, ombro_d=0.5, cab=0.28, tronco=0.08), g(22.6, cab=-0.08, tomba=0.12), g(23.1, tomba=-0.15, abre_d=0.15, abre_e=0.15), g(23.5, tomba=0.15), g(23.9, tomba=-0.15), g(24.3, tomba=0.15), g(24.8)],
    'professora': [g(0, ombro_d=1.35, ombro_e=1.35)] + [g(13.4 + 0.42 * i, ombro_d=1.35, ombro_e=1.35, tomba=0.16 * (-1) ** i, vira=0.2 * (-1) ** i, cab=-0.06) for i in range(8)],
}
PULOS = {'kromo': [(5.5, 0.42, 1.0), (17.57, 0.36, 0.9), (28.47, 0.3, 0.5)], 'nina': [(5.62, 0.4, 0.9), (6.1, 0.3, 0.45), (17.66, 0.36, 0.8), (28.52, 0.3, 0.5)],
         'gervasio': [(22.5, 0.28, 0.3)], 'professora': []}                                                                                 # (início, duração, altura)


def alvo(nome, t, dist, vel):
    q = dict([p for s, p in GESTOS[nome] if s <= t][-1])
    a = (0.95 if nome in ('kromo', 'nina') else 0.75) * min(1.0, vel / 5.0)
    s = math.sin(dist / 3.0 * math.pi)
    if nome != 'professora':
        livre = [1 - min(1.0, abs(q['ombro_' + l]) / 1.0) for l in 'de']
        q['ombro_d'] += a * s * livre[0]
        q['ombro_e'] -= a * s * livre[1]
    q['quadril_d'], q['quadril_e'] = -a * 0.85 * s, a * 0.85 * s
    q['lado'] += 0.05 * a * s
    q['tronco'] += 0.05 * a + 0.012 * math.sin(t * 2.6 + len(nome))                                       # a respiração
    q['z'] = 0.22 * a * abs(math.cos(dist / 3.0 * math.pi))
    for t0, d, h in PULOS[nome]:
        u = (t - t0) / d
        if 0 < u < 1:
            q['z'] += 4 * h * u * (1 - u)
            q['quadril_d'], q['quadril_e'] = 0.35 * math.sin(math.pi * u), -0.35 * math.sin(math.pi * u)
    if nome in ('kromo', 'nina') and (17.9 <= t <= 20.35 or t >= 23.7):                                   # treme de medo
        k = 0.035 if t < 23 else 0.05
        q['vira'] += k * math.sin(t * 52 + len(nome))
        q['lado'] += k * 0.5 * math.sin(t * 47)
    return q


def animar(J, chaves, ini, fim, extra=None, sumir=None, passo=3.0, amp=0.6):
    nome = J['nome']
    BONECOS[nome] = J
    sumir = SUMIR.get(nome)
    x, v = None, dict.fromkeys(CANAIS, 0.0)
    dist, ant, dt = 0.0, None, 1 / cs.QPS
    for f in range(1, cs.N + 2):
        t = (f - 1) * dt
        px, py, giro = cs.trilha(t, chaves)
        vel = math.hypot(px - ant[0], py - ant[1]) / dt if ant else 0.0
        ant = (px, py)
        dist += vel * dt
        alv = alvo(nome, t, dist, vel)
        x = x or dict(alv)
        for c in CANAIS:
            w, z = 2 * math.pi * MOLA[c][0], MOLA[c][1]
            for _ in range(4):
                v[c] += (w * w * (alv[c] - x[c]) - 2 * z * w * v[c]) * dt / 4
                x[c] += v[c] * dt / 4
        if sumir and not sumir[0] <= t <= sumir[1]:
            px = py = 500.0
        for l, s in (('d', 1), ('e', -1)):
            J['ombro_' + l].rotation_euler = (-x['ombro_' + l], s * max(0.0, x['abre_' + l]), 0)
            J['quadril_' + l].rotation_euler = (-x['quadril_' + l], 0, 0)
        J['pescoco'].rotation_euler = (x['cab'], x['tomba'], x['vira'])
        J['tronco'].rotation_euler = (x['tronco'], x['lado'], 0)
        J['raiz'].location = (px, py, max(0.0, x['z']))
        J['raiz'].rotation_euler = (0, 0, giro)
        J['raiz'].keyframe_insert('location', frame=f)
        for o in ('raiz', 'tronco', 'pescoco', 'ombro_d', 'ombro_e', 'quadril_d', 'quadril_e'):
            J[o].keyframe_insert('rotation_euler', frame=f)


# ---------------------------------------------------------------- os rostos

CARAS = {
    'kromo': dict(iris='azul', semente=11, falas=[
        (0, 'psiu', 0.2), (1.35, 'travesso', 0.22), (3.2, 'calma', 0.2), (5.52, 'empolgado', 0.24), (7.1, 'orgulho', 0.22), (8.8, 'uau', 0.26), (11.9, 'travesso', 0.25),
        (12.9, 'desconfiado', 0.22), (14.3, 'maldoso', 0.25), (16.36, 'travesso', 0.25), (17.55, 'choque', 0.2), (18.8, 'panico', 0.2), (20.35, 'choro', 0.2), (23.66, 'panico', 0.2), (28.43, 'grito', 0.16)],
        olhares=[(0, -70, 0), (0.75, 10, 0), (1.35, 0, 0), (12.9, 0, 0), (13.6, 50, 0), (14.2, 0, 0), (18.9, 22, 0), (19.5, -18, 0), (20.0, 0, 0), (27.4, -20, 0), (27.8, 30, 0), (28.4, 0, 0)]),
    'nina': dict(semente=23, falas=[
        (0, 'riso', 0.2), (1.3, 'psiu', 0.2), (3.2, 'simpatico', 0.22), (5.6, 'riso', 0.22), (7.1, 'empolgado', 0.24), (8.8, 'uau', 0.26), (10.5, 'empolgado', 0.25), (12.9, 'psiu', 0.22),
        (14.2, 'travesso', 0.25), (16.4, 'riso', 0.25), (17.64, 'choque', 0.2), (18.9, 'panico', 0.2), (20.4, 'choro', 0.2), (28.48, 'grito', 0.16)],
        olhares=[(0, 0, 0), (13.0, -70, 0), (13.7, 0, 0), (19.2, -20, 0), (19.8, 0, 0)]),
    'gervasio': dict(semente=5, ver=(17.9, 25.0), falas=[(0, 'cantarola', 0.2), (19.3, 'simpatico', 0.2), (20.3, 'neutro', 0.2), (22.2, 'orgulho', 0.2), (23.1, 'cantarola', 0.2)]),
    'professora': dict(semente=7, ver=(13.4, 16.5), falas=[(0, 'empolgado', 0.2), (15.3, 'riso', 0.22)]),
}


if MENINA:
    CARAS['nina'].update({'1': dict(iris='castanho', mod=('suave', 'suave')), '2': dict(iris='mel', mod=('suave', 'suave'))}[MENINA])


def rostos_vivos():
    pasta = os.path.join(bpy.app.tempdir if '--colisao' in sys.argv else os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache'), 'rostos')
    os.makedirs(pasta, exist_ok=True)
    so = None
    if '--tempos' in sys.argv:
        so = {round(float(x) * cs.QPS) + 1 for x in sys.argv[sys.argv.index('--tempos') + 1].split(',')}
    lista = []
    for nome, c in CARAS.items():
        for a in os.listdir(pasta):
            if a.startswith(nome + '_'):
                os.remove(os.path.join(pasta, a))
        voz = (3.25, 5.5, cpu.envelope_voz(3.25, 5.5)) if nome == 'kromo' else None
        lista += rv.gerar(pasta, nome, cs.N, cs.QPS, voz=voz, so=so, **c)
    rv.desenhar_todos(lista, pasta)
    for nome in CARAS:
        rv.aplicar(BONECOS[nome], pasta, nome, cs.N)


# ---------------------------------------------------------------- a câmera

KR, NI, GE, PR = (lambda t: cpu.pos(cpu.KROMO, t)), (lambda t: cpu.pos(cpu.NINA, t)), (lambda t: cpu.pos(cpu.GER, t)), (lambda t: cpu.pos(cpu.PROF, t))
CAD = cpu.CAD


def dois(t):
    return (KR(t) + NI(t)) / 2


def P(t0, pos, mira, lente, giro=(0, 0), luz=0, sai=1, segue=None, curva='suave'):
    """Um plano. pos, mira e lente = (começo, fim); segue(t) = somado aos dois; giro = câmera inclinada, em graus;
    sai = para que lado o chicote vai (-1, 1) ou 'cima'; luz = a luz de rosto que anda com a câmera."""
    return dict(t0=t0, pos=[V(p) for p in pos], mira=[V(p) for p in mira], lente=lente, giro=giro, luz=luz, sai=sai, segue=segue, curva=curva)


PLANOS = [
    P(0.0, [(0.9, 9.8, 1.7), (0.2, 8.2, 2.2)], [(0, 0, 4.0), (0, 0, 4.3)], (21, 24), (6, 3), 500, 1, dois),                    # correm para a câmera, de baixo
    P(1.58, [(2.6, -8.5, 7.6), (-1.4, -6.6, 6.0)], [(-6.6, -0.6, 3.6), (-8.6, 0.0, 3.8)], (21, 24), (-5, 0), 0, 1),             # "no armário da frente"
    P(2.55, [(-17.6, -0.2, 7.8), (-17.4, -0.2, 7.2)], [(-9.4, 0.2, 3.6), (-10.6, 0.2, 4.0)], (19, 21), (0, 4), 600, -1),        # entram, vistos do fundo da sala
    P(3.22, [(-8.9, -2.0, 4.2), (-9.5, -1.8, 4.4)], [(-12.5, -1.3, 4.45), (-12.5, -1.25, 4.6)], (23, 29), (-3, 2), 150, 1),    # "Calma"
    P(5.52, [(-8.9, 5.0, 2.6), (-8.9, 4.3, 3.0)], [(-13.4, 0.75, 4.7), (-13.4, 0.75, 4.6)], (18, 20), (7, -3), 260, -1),          # apresentam a sala, de baixo
    P(7.08, [(-15.7, -3.8, 6.4), (-15.7, 3.2, 5.2)], [(-19.4, -3.2, 5.6), (-19.4, 3.8, 5.0)], (20, 20), (-4, 4), 60, 1),         # passeio pela prateleira
    P(8.78, [(-9.4, -4.6, 8.4), (-9.4, -5.0, 9.6)], [(-13.8, 0.2, 3.6), (-14.4, 0.6, 2.4)], (20, 16), (5, 0), 300, 'cima'),     # "do tamanho de um quarto": abre
    P(10.36, [(-8.8, 2.3, 4.0), (-8.9, 2.1, 4.2)], [(-13.5, 0.45, 5.5), (-13.5, 0.45, 5.9)], (16, 17), (-6, -2), 200, 1),        # "luz", de baixo
    P(11.18, [(-12.6, 0.8, 6.9), (-11.2, 2.4, 7.8)], [(-8.4, 3.3, 8.8), (-8.4, 3.5, 9.0)], (24, 32), (4, 0), 40, 1),             # "ventilação"
    P(12.86, [(-4.4, -2.9, 3.3), (-5.0, -2.5, 3.7)], [(-10.6, -0.5, 4.6), (-10.6, -0.5, 4.7)], (23, 26), (-5, -2), 230, 1),      # espiando
    P(14.3, [(-2.0, -8.6, 2.0), (1.6, -7.2, 2.8)], [(0, 0, 4.1), (0, 0, 4.4)], (24, 27), (5, -4), 420, -1, PR),                 # a professora com a pizza
    P(16.32, [(-5.4, -1.9, 5.4), (-6.2, -1.7, 5.0)], [(-10.4, -0.5, 4.7), (-10.4, -0.5, 4.75)], (24, 26), (3, 5), 130, 1),       # "e a reunião foi..."
    P(17.5, [(-3.8, -2.1, 5.6), (-5.4, -1.9, 6.5)], [(-10.4, -0.4, 4.9), (-10.7, -0.2, 4.6)], (19, 25), (-9, -5), 260, 1, curva='bate'),   # "cancelada": bate
    P(18.32, [(2.2, 7.6, 1.5), (0.6, 7.0, 2.6)], [(0, 0, 4.0), (0, 0, 4.3)], (23, 25), (7, -2), 420, 1, GE),                    # o zelador, gigante, de baixo
    P(20.2, [(-4.3, -9.4, 3.2), (-4.5, -8.0, 3.8)], [(-4.5, -0.6, 4.2), (-5.6, -0.6, 4.2)], (23, 26), (-4, 0), 200, 1),          # a porta bate
    P(21.1, [(-4.0, -5.6, 5.0), (-5.0, -4.7, 4.3)], [CAD, CAD], (27, 46), (5, 0), 60, -1),                                       # o cadeado
    P(22.72, [(1.0, -8.6, 2.2), (0.4, -8.0, 2.8)], [(0, 0, 4.2), (0, 0, 4.4)], (25, 26), (-5, 3), 300, 1, GE),                  # vai embora cantarolando; apaga
    P(24.64, [(-2.6, -6.4, 5.4), (-4.4, -3.4, 7.2)], [(-7.7, 0.0, 9.0), (-7.7, 0.0, 9.5)], (21, 30), (10, -4), 0, 'cima', curva='bate'),    # o alarme
    dict(t0=26.14, giro=(6, 0), luz=110, sai=1, voo=[                                                                             # voa pela ventilação até os rostos
        (26.14, (-1.6, -3.0, 7.2), (-8.2, 3.2, 8.9), 22), (26.85, (-5.2, 3.0, 9.0), (-9.5, 3.5, 9.0), 21), (27.2, (-8.2, 3.46, 8.95), (-11.6, 2.4, 7.4), 21),
        (27.55, (-9.2, 3.4, 7.6), (-13.2, 0.2, 4.7), 20), (28.1, (-8.8, 1.9, 5.3), (-13.6, -0.45, 4.5), 18), (29.1, (-8.9, 1.75, 4.8), (-13.6, -0.5, 4.65), 18.5)]),
]
SAI, ENTRA, GRAUS = 0.10, 0.17, 34                                                                                              # o chicote


def camera(cena):
    cd = bpy.data.cameras.new('cam')
    cd.sensor_fit, cd.sensor_width, cd.sensor_height = 'VERTICAL', 36, 36
    cd.clip_start, cd.clip_end = 0.05, 300
    cd.dof.use_dof, cd.dof.aperture_fstop = True, 4.0
    cam = bpy.data.objects.new('cam', cd)
    cena.collection.objects.link(cam)
    cena.camera = cam
    ld = bpy.data.lights.new('rosto_camera', 'AREA')
    ld.size, ld.color, ld.use_shadow = 2.4, (1.0, 0.93, 0.84), False
    ld.volume_factor = 0.0                                          # fora da névoa: iluminava o ar e fazia uma trama na imagem
    lo = bpy.data.objects.new('rosto_camera', ld)
    cena.collection.objects.link(lo)
    lo.parent, lo.location = cam, (0.5, 1.1, 0.2)
    for o in bpy.data.objects:                                      # as outras luzes de rosto: mesmo defeito na névoa
        if o.type == 'LIGHT' and o.name.startswith('rosto'):
            o.data.volume_factor = 0.0
    pref = bpy.context.preferences.edit
    pref.keyframe_new_interpolation_type = 'LINEAR'
    cena.render.motion_blur_shutter = 0.5 * cs.QPS / 30 * (0.95 if cs.QPS > 30 else 1)                                       # o mesmo borrão da prévia, a 60 quadros também
    cena.render.motion_blur_position = 'START'                                                                                # o borrão não mistura dois planos
    trocas, cinema = [], '--simples' not in ARGS
    onde = {'cam': {}}
    for k, p in enumerate(PLANOS):
        fim = PLANOS[k + 1]['t0'] if k + 1 < len(PLANOS) else cs.DUR + 0.1
        f0, f1 = round(p['t0'] * cs.QPS) + 1, min(cs.N + 1, round(fim * cs.QPS))
        ant = None
        for f in range(f0, f1 + 1):
            t = (f - 1) / cs.QPS
            u = min(1.0, (t - p['t0']) / (fim - p['t0']))
            if 'voo' in p:
                ts = [c[0] for c in p['voo']]
                loc, mira = (cpu.hermite(ts, [V(c[i]) for c in p['voo']], t) for i in (1, 2))
                lente = cpu.hermite(ts, [V((c[3], 0, 0)) for c in p['voo']], t).x
                e = u
            else:
                e = 0.82 * (1 - (1 - min(1.0, u / 0.3)) ** 3) + 0.18 * u if p['curva'] == 'bate' else 0.35 * u + 0.65 * cs.suave(u)
                b = p['segue'](t) if p['segue'] else V()
                loc, mira = b + p['pos'][0].lerp(p['pos'][1], e), b + p['mira'][0].lerp(p['mira'][1], e)
                lente = p['lente'][0] + (p['lente'][1] - p['lente'][0]) * e
            gx = gy = 0.0                                                                                                      # o chicote: sai acelerando, entra freando
            if k + 1 < len(PLANOS) and fim - t < SAI:
                a = math.radians(GRAUS) * (1 - (fim - t) / SAI) ** 2
                gx, gy = (a, 0) if p['sai'] == 'cima' else (0, -p['sai'] * a)
            if k and t - p['t0'] < ENTRA:
                a = math.radians(GRAUS) * (1 - (t - p['t0']) / ENTRA) ** 3
                s = PLANOS[k - 1]['sai']
                gx, gy = (-a, 0) if s == 'cima' else (0, s * a)
            tp, ty = cs.tremor(t, 0.35)
            medo = 0.004 if t > 23.7 or 17.57 < t < 18.3 else 0.0
            rolo = math.radians(p['giro'][0] + (p['giro'][1] - p['giro'][0]) * e)
            m = cs.mirar(loc, mira).to_matrix() @ Euler((gx + tp + medo * math.sin(t * 61), gy + ty + medo * math.sin(t * 53), rolo)).to_matrix()
            rot = m.to_euler('XYZ', ant) if ant else m.to_euler('XYZ')
            ant = rot.copy()
            cam.location, cam.rotation_euler = loc, rot
            cd.lens = lente * (1 + cpu.soco(t))
            cd.dof.focus_distance = (mira - loc).length - (0.75 if p['t0'] == 3.22 else 0) if not p.get('segue') else (p['segue'](t) + V((0, 0, 4)) - loc).length
            ld.energy = p['luz'] * (0.45 if t > cs.APAGA and 'voo' not in p else 1.0)
            onde['cam'][f] = (loc.copy(), rot.to_matrix())
            onde[f] = (p['segue'](t) + V((0, 0, 4.2)) if p.get('segue') else mira.copy(), ld.energy)
            if cinema:
                ld.energy *= 0.38                                   # vira só preenchimento: quem modela o rosto é a principal
            for o, c in ((cam, 'location'), (cam, 'rotation_euler'), (cd, 'lens'), (cd.dof, 'focus_distance'), (ld, 'energy')):
                o.keyframe_insert(c, frame=f)
        trocas.append(f1)
    extras = acabamento.ligar_tudo(cena, cs.N, cs.QPS, cs.APAGA, onde) if cinema and '--tela' not in ARGS else []
    for dono in (cam, cd, ld, *extras):
        for fc in cs.r6.curvas(dono):
            for kp in fc.keyframe_points:
                if round(kp.co.x) in trocas:
                    kp.interpolation = 'CONSTANT'
    pref.keyframe_new_interpolation_type = 'BEZIER'
    rostos_vivos()
    if cinema:
        for J in BONECOS.values():
            acabamento.pele_e_olhos(J)
    return cam


def tela(cena, arq):
    """Onde estão os rostos e os objetos na tela (0 a 1, de cima para baixo), para os grafismos."""
    fixos = {'vent': V((-8.4, 3.5, 9.0)), 'vent_lado': V((-8.4, 4.55, 9.0)), 'lampada': V((-14, 0, 9.4)), 'cadeado': CAD, 'alarme': V((-7.75, 0, 9.6))}
    out = {}
    for f in range(1, cs.N + 1):
        cena.frame_set(f)
        pts = {n: J['cabeca'].matrix_world.translation for n, J in BONECOS.items()}
        d = {}
        for n, p in {**pts, **fixos}.items():
            c = world_to_camera_view(cena, cena.camera, p)
            alto = world_to_camera_view(cena, cena.camera, p + cena.camera.matrix_world.to_quaternion() @ V((0, 0.6, 0)))
            if c.z > 0 and -0.3 < c.x < 1.3 and -0.3 < c.y < 1.3:
                d[n] = [round(c.x, 4), round(1 - c.y, 4), round(abs(alto.y - c.y), 4)]                                         # x, y, meia altura da cabeça
        out[f] = d
    json.dump({'qps': cs.QPS, 'planos': [p['t0'] for p in PLANOS], 'quadros': out}, open(arq, 'w'))


pos_antes = cs.pos


def pos(cena):
    pos_antes(cena)
    if '--simples' not in ARGS:
        acabamento.tratamento(cena)
    if os.environ.get('KROMO_VOZ'):
        no_ritmo(cena)
        os._exit(0)


def no_ritmo(cena):
    """A cena dentro do Short S04: cada quadro da voz nova pega o momento certo da cena (KROMO_VOZ = pasta da gravação, KROMO_QPS)."""
    import bisect
    sys.path.insert(0, os.path.join(AQUI, '..', '..', '3d', 's04-armario'))
    import ritmo
    narr, qps = os.path.join(AQUI, '..', '..', '..', 'roteiros', 's04-preso-no-armario', 'narracao'), int(os.environ.get('KROMO_QPS', 30))
    r = ritmo.Ritmo(os.path.join(narr, '02-ana', 'palavras.json'), os.path.join(narr, os.environ['KROMO_VOZ'], 'palavras.json'))
    saida = os.path.abspath(sys.argv[sys.argv.index('--') + 1])
    cortes = [round(p['t0'] * cs.QPS) + 1 for p in PLANOS[1:]] + [10 ** 6]
    for n in range(round(r.novo(48.2) * qps) + 1, round(r.novo(76.35) * qps) + 1):
        arq = os.path.join(saida, f'q{n:05d}.png')
        if os.path.exists(arq) and os.path.getsize(arq):
            continue
        a, b = (max(0.0, r.velho((n - 1 + k) / qps) - 48.2) * cs.QPS + 1 for k in (0, 1))
        prox = cortes[bisect.bisect_right(cortes, a)]
        cena.render.motion_blur_shutter = max(0.01, min(0.5 * (b - a), 0.95 * (prox - a)))         # o borrão não passa do corte
        cena.frame_set(int(a), subframe=a - int(a))
        cena.render.filepath = arq
        bpy.ops.render.render(write_still=True)
    print('ritmo: cena do armário pronta', flush=True)


cs.animar_r6, cs.pos = animar, pos
cpu.rostos = lambda *a, **k: None
cpu.camera = camera
cpu.SOCOS[:] = [(3.30, 0.06), (5.6, 0.05), (9.53, 0.05), (14.98, 0.06), (17.57, 0.08), (20.42, 0.07), (22.22, 0.16), (23.66, 0.07), (24.73, 0.08), (28.47, 0.12)]

if __name__ == '__main__':
    if '--colisao' in sys.argv:
        sys.argv.remove('--colisao')
        cpu.camera = lambda c: None
        cs.pos = lambda c: (ca.colisao(), os._exit(0))
    elif '--tela' in sys.argv:
        i = sys.argv.index('--tela')
        destino = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        rostos_vivos = lambda: None                                                                                          # noqa: E731
        cs.pos = lambda c: (tela(c, destino), os._exit(0))
    cpu.main()
