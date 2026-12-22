"""Os personagens do S16, o muro das múmias (22/12/2026). Múmia de blocos enrolada em faixas, cansada e triste [usuário: "eles sempre pareciam
cansados e estavam sempre tristes"], com picareta. Público infantil: nada de pele podre, osso ou sangue; só pano velho e sujo."""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', 's10-labirinto'), os.path.join(AQUI, '..', 's09-ilha'), os.path.join(AQUI, '..', 's04-armario')]
import gente as G  # noqa: E402
import motor as M  # noqa: E402
from motor import B, caixa, forma, mat, prende, rv  # noqa: E402

V, L, Lg = Vector, G.L, G.Lg
rv.POSES.update({
    'cansado': rv._p(cima=30, baixo=46, iris=58, dy=18, s_dentro=170, s_fora=80, s_curva=10, s_esp=34, bw=70, btopo=20, bbase=-24, bred=0.5, dentes=0, olheira=1),
    'cansado_fala': rv._p(cima=40, baixo=48, iris=58, dy=14, s_dentro=176, s_fora=84, s_curva=10, s_esp=34, bw=72, btopo=30, bbase=40, bred=0.5, dentes=0.3, olheira=1)})

TONS = [('#d8ccb0', '#bfb08f', '#a8987a'), ('#cfc6b4', '#b4aa94', '#958a74'), ('#d9c9a0', '#c0ad80', '#9c8a62')]


def _panos(tons, semente):
    """Desenho de faixas enroladas: tiras quase retas, cada uma com um tom, borda clara em cima e sombra embaixo; umas cruzam na diagonal."""
    def des(im, d, W, H):
        r = random.Random(semente * 31 + W + H)
        h = W / 4.2
        y = -h * r.random()
        while y < H:
            hh, a = h * r.uniform(0.8, 1.25), r.uniform(-0.18, 0.18) * W
            cor = r.choice(tons[:2])
            d.polygon([(0, y), (W, y + a), (W, y + a + hh), (0, y + hh)], fill=cor)
            d.line((0, y + hh, W, y + a + hh), fill=tons[2], width=max(3, int(W / 60)))
            d.line((0, y + 2, W, y + a + 2), fill='#ece3cc', width=max(2, int(W / 110)))
            y += hh * r.uniform(0.72, 0.9)
        for _ in range(r.randint(0, 2)):                                 # uma faixa cruzada
            x0, y0 = r.uniform(0, W), r.uniform(0, H)
            d.line((x0 - W, y0 - W * 0.8, x0 + W, y0 + W * 0.8), fill=tons[1], width=int(h * 0.8))
            d.line((x0 - W, y0 - W * 0.8 + h * 0.42, x0 + W, y0 + W * 0.8 + h * 0.42), fill=tons[2], width=max(3, int(W / 60)))
    return des


def _face(w, h, tons, semente, F=0.32):
    return B.face(w, h, [(1, tons[0])], F, 0, semente, _panos(tons, semente))


def mumia(nome, tons=TONS[0], semente=1, porte=(1.0, 1.0, 1.06), picareta_=True):
    F = 0.32

    def membro(n):
        return lambda q: B.face(1, 2, [(1, tons[0])], F, 0, semente + n, _panos(tons, semente + n)) if q in ('frente', 'lado') else B.face(1, 1, [(1, tons[1])], F)
    J = B.corpo(nome, (0, 0, 0), _face(2, 2, tons, semente), _face(2, 2, tons, semente + 5), _face(1, 2, tons, semente + 6), _face(2, 1, tons, semente + 7),
                membro(1), membro(2), tons[1], F, 'castanho')
    # faixas em volta da cabeça, por cima e por baixo da faixa dos olhos e da boca
    bpy.context.view_layer.update()
    c = J['cabeca'].matrix_world.translation.copy()
    r = random.Random(semente)
    pano = [mat(f'pano_{nome}_{k}', t, 0.95) for k, t in enumerate(tons)]
    for k, (z, inc) in enumerate(((0.56, 0.08), (0.46, -0.12), (0.36, 0.10), (-0.40, -0.07), (-0.05, 0.62))):
        o = forma(f'{nome}_volta{k}', 'anel', c + V((0, 0, z)), pano[k % 3], (1.0, 1.0, 0.75), (inc, r.uniform(-0.1, 0.1), r.uniform(0, 6.3)),
                  major_radius=0.6 - (0.07 if z > 0.5 else 0), minor_radius=0.07, major_segments=40, minor_segments=8)
        prende(o, J['cabeca'])
    pon = caixa(f'{nome}_ponta', (0.12, 0.03, 0.55), c + V((0.45, 0.38, -0.25)), pano[1], (0.15, 0, 0.6), chanfro=0.005)
    prende(pon, J['cabeca'])
    for l, s in (('d', -1), ('e', 1)):                                   # pontas de faixa soltas nos pulsos
        o = caixa(f'{nome}_solta_{l}', (0.14, 0.03, 0.5), V((s * 1.55, 0.42, 1.9)) + J['raiz'].matrix_world.translation, pano[2], (0.25, 0, 0), chanfro=0.005)
        prende(o, J['ombro_' + l])
    if picareta_:
        picareta(J)
    return G.escala(J, *porte)


def picareta(J, lado='d'):
    """Cabo de madeira saindo da mão para cima e para a frente; ferro curvo atravessado no alto."""
    b = J['raiz'].matrix_world.translation
    s = -1 if lado == 'd' else 1
    mao = b + V((s * 1.52, -0.62, 2.15))
    mad, fer = mat('picareta_cabo', '#6b4a2b', 0.7), mat('picareta_ferro', '#3d3f44', 0.4, metal=1.0)
    th = math.radians(16)
    eixo = V((0, -math.sin(th), math.cos(th)))
    cabo = forma(J['nome'] + '_cabo', 'cilindro', mao + eixo * 1.2, mad, giro=(th, 0, 0), vertices=12, radius=0.08, depth=3.0)
    prende(cabo, J['ombro_' + lado])
    topo = mao + eixo * 2.65
    lado_y = V((0, math.cos(th), math.sin(th)))                            # perpendicular ao cabo, no plano dele
    for i in range(-3, 4):
        t = i / 3
        p = topo + lado_y * (0.34 * i) - eixo * (0.28 * t * t)
        o = caixa(J['nome'] + '_ferro', (0.13, 0.36, 0.17 - 0.05 * abs(t)), p, fer, (th - 0.5 * t, 0, 0), chanfro=0.02)
        prende(o, J['ombro_' + lado])


for _n in ('mumia1', 'mumia2', 'mumia3'):
    M.MODELO[_n] = ('castanho', ('classico', 'classica'))
Lg.QUEM.update({
    'mumia1': lambda nome: mumia(nome, TONS[0], 1),
    'mumia2': lambda nome: mumia(nome, TONS[1], 2, (1.1, 1.05, 1.12)),
    'mumia3': lambda nome: mumia(nome, TONS[2], 3, (0.95, 1.0, 0.98))})
