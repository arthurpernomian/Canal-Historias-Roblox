"""S19, "QUEM LEVA A GENTE TODA NOITE": teste do dono (o menino gigante), opção A, de blocos, para o usuário aprovar o rosto antes de tudo
[tarefa 007: "Primeiro, o menino gigante sozinho, fotografado, para o usuário aprovar o rosto. É de blocos, no estilo do canal, com cara de vale da
estranheza, feliz e empolgado, com espasmos e tiques (trancos curtos da cabeça, olho tremendo, boca repuxando)"].

Pelo motor dos bonecos (../s04-armario/motor.py). O lugar 'estudio' é só um pedaço de cidade de blocos para a foto (não é o cenário final).
Uso: blender -b --python teste_dono.py -- SAIDA --lugar estudio --tempos 0.5,1.2,... [--res 540x960 --amostras 12]
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's20-portas')]
import gente20 as G20  # noqa: E402
import motor as M  # noqa: E402
from motor import ator, caixa, forma, mat, plano  # noqa: E402

V, PI = Vector, math.pi
G, G10, B, rv = G20.G, G20.G10, M.B, M.rv
L = G.L

# ---------------------------------------------------------------- o rosto: feliz e empolgado demais, e por isso estranho
# olho arregalado sem piscar com a íris pequena e parada, um olho maior que o outro, sorriso largo demais com os dentes de cima e de baixo
# cerrados, bochecha corada. Os tiques: um olho aperta de repente e a boca repuxa para um lado; o olho treme.
_FELIZ = dict(cima=150, baixo=138, larg=116, red=0.55, iris=24, pup=0.72, dy=-2, cima_e=26, baixo_e=10, s_dentro=196, s_fora=206, s_curva=30,
              bw=238, btopo=-72, bbase=150, bred=0.5, dentes=1, dbaixo=1, cerra=1, rubor=0.9, brilho=0)
rv.POSES.update({
    'dono_feliz': rv._p(**_FELIZ),
    'dono_tique': rv._p(**{**_FELIZ, 'cima_e': -112, 'baixo_e': 40, 'btorta': 56, 'bx': 16, 's_sobe_e': -60, 'treme': 0.5}),
    'dono_tique2': rv._p(**{**_FELIZ, 'cima': 176, 'baixo': 160, 'dx': 22, 'btorta': -34, 'bx': -10, 'treme': 1.0}),
    'dono_dorme': rv._p(cima=-40, baixo=-46, s_dentro=130, s_fora=120, s_curva=20, bw=120, btopo=-40, bbase=60, dentes=0, rubor=0.6),
})


def dono(nome):
    """O dono: menino de uns 8 anos, de pijama de listras azul-claro e branco, gola e botões, meias; cabelo castanho natural (`curto`)."""
    F, p, az, br, meia = 0.32, '#f2c8a6', '#86b2e6', '#f6f8fc', '#eef0f4'
    J = G._tronco(nome, G.listras((az, br), 10), F, p, B._membro([(0.9, az), (1, p)], az, p, F), B._membro([(0.9, az), (1, meia)], az, meia, F))
    G10.curto(J, 'castanho')
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'punho_' + l, (1.10, 1.14, 0.22), (s * 1.516, 0, 2.33), '#2f5fa8', 'ombro_' + l, redondo=0.07)        # punho azul-escuro
        L.peca(J, 'barra_' + l, (1.08, 1.12, 0.22), (s * 0.505, 0, 0.62), '#2f5fa8', 'quadril_' + l, redondo=0.07)      # barra da calça
        L.peca(J, f'gola{s}', (0.56, 0.10, 0.22), (s * 0.33, -0.57, 3.88), '#2f5fa8', redondo=0.05, giro=(0, s * 0.30, 0))
        L.peca(J, f'bolso{s}', (0.5, 0.06, 0.46), (s * 0.62, -0.58, 3.30), '#2f5fa8', redondo=0.04) if s > 0 else None
    for z in (3.6, 3.15, 2.7, 2.3):
        L.botao(J, (0.0, -0.62, z), 0.07, '#ffffff')
    return J


QUEM = dict(G20.QUEM)
QUEM['dono'] = dono
M.MODELO['dono'] = ('castanho', ('classico', 'classica'))


def estudio(cena):
    """Um pedaço da cidade de brinquedo: rua, calçada e uma fileira de casinhas de blocos; o céu azul liso (antes da revelação nada do quarto)."""
    w = bpy.data.worlds.new('ceu19')
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.36, 0.62, 0.95, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.0
    cena.world = w
    caixa('rua', (300, 300, 0.2), (0, 40, -0.1), mat('asfalto19', '#4a4d55', 0.8), chanfro=0)
    for x in (-5.5, 5.5):
        caixa('calcada', (3.0, 120, 0.35), (x, 0, 0.17), mat('calcada19', '#d9d4ca', 0.7), chanfro=0.04)
    r = random.Random(19)
    cores = ('#f26b5b', '#ffd25a', '#7fd08a', '#8ab8f0', '#f4a3c8', '#fff3e0', '#c89af0')
    for lado in (-1, 1):
        for k, y in enumerate(range(-10, 40, 7)):
            h = r.uniform(5.5, 8.5)
            x = lado * 10.0
            caixa('casa', (6.0, 6.0, h), (x, y, h / 2), mat(f'casa19_{k}_{lado}', r.choice(cores), 0.6), chanfro=0.12)
            caixa('telhado', (6.6, 6.6, 0.8), (x, y, h + 0.4), mat('telhado19', '#b8423a', 0.6), chanfro=0.1)
            for dz in (2.0, 4.2):
                caixa('janela', (0.15, 1.4, 1.2), (x - lado * 3.02, y - 1.4, dz), mat('vidro19', '#bfe3ff', 0.15), chanfro=0.03)
                caixa('janela', (0.15, 1.4, 1.2), (x - lado * 3.02, y + 1.4, dz), mat('vidro19', '#bfe3ff', 0.15), chanfro=0.03)
            caixa('porta19', (0.15, 1.4, 2.6), (x - lado * 3.02, y, 1.3), mat('porta19', '#7a4a2a', 0.6), chanfro=0.03)
    # a fileira do fundo, atrás da qual ele espia
    for k, x in enumerate(range(-24, 26, 7)):
        h = r.uniform(6.0, 9.0)
        caixa('casa_f', (6.0, 6.0, h), (x, 46, h / 2), mat(f'casaf19_{k}', r.choice(cores), 0.6), chanfro=0.12)
        caixa('telhado', (6.6, 6.6, 0.8), (x, 46, h + 0.4), mat('telhado19', '#b8423a', 0.6), chanfro=0.1)
    luz = bpy.data.lights.new('sol19', 'SUN')
    luz.energy, luz.angle = 3.2, 0.08
    o = bpy.data.objects.new('sol19', luz)
    cena.collection.objects.link(o)
    o.rotation_euler = (0.9, 0.2, -0.6)


def tiques(t0, t1, semente, base='dono_feliz'):
    """Caras: a feliz parada, e de tempos em tempos um tique curto (0,15 s) de um olho apertando ou tremendo."""
    r = random.Random(semente)
    out, t = [(0, base)], t0 + r.uniform(0.3, 0.6)
    while t < t1:
        out += [(t, r.choice(('dono_tique', 'dono_tique2'))), (t + 0.15, base)]
        t += r.uniform(0.45, 1.1)
    return out


def trancos(t0, t1, semente, **pose):
    """A cabeça dá trancos curtos para o lado e volta (espasmo)."""
    r = random.Random(semente)
    out, t = [(-1, dict(pose))], t0 + r.uniform(0.2, 0.5)
    while t < t1:
        out += [(t, dict(pose, tomba=r.choice((-1, 1)) * r.uniform(0.25, 0.4), vira=r.uniform(-0.25, 0.25), cab=r.uniform(-0.15, 0.1))), (t + 0.1, dict(pose))]
        t += r.uniform(0.35, 0.9)
    return out


ESC = 7.0
ESC1 = 16.0                                                           # na primeira cena ele é maior: o rosto toma o fundo


def em(p, giro):
    return (p[0], p[1], giro)

H = [
    # 1. a primeira cena: a cidade de dia; metade do rosto dele espia do fundo, por cima das casas (aqui parado, para a foto)
    plano(0.0, 4.0, 'estudio', [(-2.0, -14.0, 3.0), (-2.0, -13.0, 3.2)], [(6.0, 60.0, 13.0), (6.0, 60.0, 13.0)], (22, 22), (0, 0), 220, 0, clima='dia',
          nome='A1 meio rosto no fundo', entra=False,
          quem=dict(dono=ator(em((16.0, 62.0), 0.3), z=-47.0, cara=tiques(0, 4, 1), gestos=trancos(0, 4, 2, cab=0.15)))),
    # 2. o rosto de frente, de perto, para aprovar
    plano(4.0, 8.0, 'perto', [(0.0, 20.0, 30.5), (0.0, 21.0, 30.5)], [(0.0, 54.0, 30.0), (0.0, 54.0, 30.0)], (40, 40), (0, 0), 220, 0, clima='dia',
          nome='A2 o rosto de perto', entra=False,
          quem=dict(dono=ator(em((0.0, 54.0), 0.0), z=0.0, cara=tiques(4, 8, 3), gestos=trancos(4, 8, 4)))),
]

def mostra(J, meus):
    if 'dono' in J:
        G.escala(J['dono'], ESC1 if any(p['nome'].startswith('A1') for p in meus) else ESC)                                         # o gigante: o mesmo boneco, 7 vezes maior


CENA = {'estudio': estudio, 'perto': estudio, 'quem': QUEM, 'mostra': mostra}

if __name__ == '__main__':
    M.roda(H, CENA)
