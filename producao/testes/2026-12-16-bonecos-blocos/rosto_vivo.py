"""Rosto vivo (16/12/2026): a expressão é um conjunto de números, redesenhado quadro a quadro.

Pedido: "O que eu mais preciso são de expressões faciais extremamente expressivas". O jeito antigo trocava entre desenhos
prontos, de uma vez; aqui a cara PASSA de uma expressão para a outra, estoura um pouco além e volta (elástico), pisca com a
pálpebra descendo, olha para os lados e mexe a boca com o volume da voz.

gerar(...) + desenhar_todos(...) gravam um PNG por quadro; aplicar(J, pasta, n) põe a sequência na cabeça do boneco.
"""
import glob
import hashlib
import json
import math
import os
import random
import shutil
import subprocess
import sys

import rostos as R
from rostos import BOCA, BR, LINGUA, OX, OY, BY, P, Image, ImageDraw

K = 2
R.K = K
# ---------------------------------------------------------------- os números de um rosto
BASE = dict(
    cima=66, baixo=44, larg=98, red=0.85, cai=0, iris=50, pup=0.46, dx=0, dy=-4,          # olhos (cima e baixo = quanto a pálpebra abre)
    cima_e=0, baixo_e=0,                                                                  # diferença só no olho da direita da imagem
    s_dentro=108, s_fora=122, s_curva=14, s_esp=32, s_sobe_e=0,                           # sobrancelhas (altura dos dois lados)
    bw=90, btopo=-30, bbase=30, by=0, bred=0.85, bx=0, btorta=0,                          # boca: largura, curva de cima, curva de baixo
    dentes=1.0, dbaixo=0.0, cerra=0.0, lingua=0.0, treme=0.0,                             # dentes em cima, embaixo, cerrados; língua; tremor
    suor=0, lagrima=0, pavor=0, veia=0, rubor=0, olheira=0, brilho=0, ruga=0)


def _p(**k):
    return {**BASE, **k}


POSES = {
    'neutro': _p(),
    'travesso': _p(cima=40, baixo=46, dx=26, s_dentro=70, s_fora=112, s_sobe_e=62, bw=142, btopo=-40, bbase=40, btorta=46, bx=18),
    'psiu': _p(cima=80, baixo=56, dx=40, s_dentro=150, s_fora=128, bw=38, btopo=18, bbase=26, bred=0.5, suor=0.6),
    'calma': _p(cima=52, baixo=40, s_dentro=92, s_fora=140, s_sobe_e=58, bw=150, btopo=-52, bbase=120, lingua=0.6),
    'empolgado': _p(cima=122, baixo=104, larg=122, red=0.6, iris=78, dy=-8, brilho=1, s_dentro=196, s_fora=176, s_curva=34, bw=186, btopo=-46, bbase=200, lingua=1, rubor=0.8),
    'riso': _p(cima=104, baixo=-74, larg=112, s_dentro=168, s_fora=150, s_curva=34, s_esp=34, bw=196, btopo=-40, bbase=205, lingua=1, rubor=1, dbaixo=0.5),
    'orgulho': _p(cima=88, baixo=-60, s_dentro=136, s_fora=168, s_sobe_e=20, bw=196, btopo=-50, bbase=128, cerra=1, rubor=0.4),
    'uau': _p(cima=140, baixo=128, larg=132, red=0.55, iris=52, dy=-34, s_dentro=216, s_fora=200, s_curva=36, bw=74, btopo=66, bbase=128, bred=0.5, dentes=0.3, lingua=0.7),
    'desconfiado': _p(cima=26, baixo=34, cima_e=44, baixo_e=14, dx=-30, s_dentro=52, s_fora=96, s_sobe_e=96, bw=78, btopo=22, bbase=-22, btorta=-34, bx=-22),
    'choque': _p(cima=176, baixo=164, larg=158, red=0.52, iris=30, pup=0.6, dy=0, s_dentro=236, s_fora=226, s_curva=30, s_esp=28, bw=118, btopo=70, bbase=205, bred=0.42, lingua=0.9, pavor=0.75, suor=1, treme=0.4),
    'panico': _p(cima=164, baixo=150, larg=150, red=0.55, iris=26, pup=0.62, dy=10, s_dentro=244, s_fora=150, s_curva=6, bw=188, btopo=34, bbase=116, bred=0.45, cerra=1, pavor=1, suor=1, treme=1, olheira=0.6),
    'grito': _p(cima=170, baixo=140, larg=150, red=0.55, iris=24, pup=0.62, s_dentro=250, s_fora=168, s_curva=8, s_esp=36, bw=186, btopo=52, bbase=215, bred=0.4, dbaixo=1, lingua=1, pavor=0.9, suor=1, treme=0.7, lagrima=0.5),
    'choro': _p(cima=132, baixo=120, larg=130, red=0.6, iris=86, pup=0.52, dy=14, brilho=1, s_dentro=224, s_fora=124, s_curva=6, s_esp=34, bw=142, btopo=98, bbase=-30, bred=0.7, treme=0.8, lagrima=1, rubor=0.6),
    'bravo': _p(cima=52, baixo=34, larg=104, cai=-26, iris=42, s_dentro=14, s_fora=152, s_curva=2, s_esp=50, bw=164, btopo=62, bbase=34, cerra=1, bred=0.5, veia=1, ruga=1),
    'cantarola': _p(cima=70, baixo=-40, s_dentro=124, s_fora=112, s_curva=24, bw=56, btopo=34, bbase=48, bred=0.5, dentes=0, lingua=0.4, rubor=0.5),
    'maldoso': _p(cima=34, baixo=30, larg=108, cai=-18, dx=0, iris=40, s_dentro=24, s_fora=146, s_curva=6, s_esp=44, bw=206, btopo=-74, bbase=150, cerra=1, btorta=24, ruga=0.5),
    'simpatico': _p(cima=84, baixo=-46, s_dentro=130, s_fora=118, s_curva=26, bw=150, btopo=-46, bbase=104, rubor=0.6),
}
# ---------------------------------------------------------------- desenho


def _curva(a, b, alt, e, n=24):
    return [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - alt * max(0.0, math.sin(math.pi * t)) ** e) for t in (i / n for i in range(n + 1))]


def _olho(im, q, s, x):
    e = s > 0
    cima, baixo = q['cima'] + (q['cima_e'] if e else 0), q['baixo'] + (q['baixo_e'] if e else 0)
    L, cai = q['larg'], q['cai']
    dentro, fora = (x - s * L, OY + 12 - cai), (x + s * L, OY - 6 + cai)
    sup, inf = _curva(dentro, fora, cima, q['red']), _curva(dentro, fora, -baixo, q['red'])
    aberto = cima + baixo
    if aberto > 14:
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).polygon(R._pts(sup + inf[::-1]), fill=255)
        c = Image.new('RGBA', im.size, BR)
        r = q['iris']
        R._iris(c, x + q['dx'], OY + q['dy'], r, q['pup'])
        if q['brilho'] > 0.05:                                                     # olho brilhando: reflexos extras
            b = q['brilho']
            R._oval(c, x + q['dx'] + r * 0.1, OY + q['dy'] - r * 0.55, r * 0.34 * b, r * 0.3 * b, BR)
            R._oval(c, x + q['dx'] - r * 0.45, OY + q['dy'] + r * 0.35, r * 0.2 * b, r * 0.2 * b, BR)
        if q['lagrima'] > 0.05:                                                    # água juntando embaixo
            ImageDraw.Draw(c).polygon(R._pts([(x - L, OY + baixo * (1.05 - 0.45 * q['lagrima'])), (x + L, OY + baixo * (1.05 - 0.45 * q['lagrima'])), (x + L, OY + 300), (x - L, OY + 300)]), fill=R.AGUA)
        so = Image.new('RGBA', im.size, (0, 0, 0, 0))
        R._traco(so, [(a, b + 12) for a, b in sup], 18, (60, 70, 100, 90))
        im.paste(Image.alpha_composite(c, so), (0, 0), m)
        R._traco(im, inf, lambda t: 6 + 6 * t)
    g = 11 if aberto > 14 else 20
    cilio = 14 * min(1, max(0, 1.4 - cima / 130))
    R._traco(im, sup + ([(fora[0] + s * 24, fora[1] - cilio)] if cilio > 2 else []), lambda t: g + 15 * math.sin(math.pi * min(1, t * 0.9)))
    sobe = q['s_sobe_e'] if e else 0
    R._sobr(im, x, s, q['s_dentro'] + sobe, q['s_fora'] + sobe, q['s_curva'], q['s_esp'])
    if q['ruga'] > 0.3:
        R._traco(im, [(x - s * 132, OY - 74), (x - s * 118, OY - 18)], R._fino(12 * q['ruga']))
    if q['olheira'] > 0.2:
        R._traco(im, _curva((x - 78, OY + baixo + 22), (x + 78, OY + baixo + 22), -18, 0.85), R._fino(10 * q['olheira']))


def _boca(im, q, fase):
    c, w = 500 + q['bx'], max(20, q['bw'])
    y = BY + q['by'] - max(0, BY + q['by'] + q['bbase'] - 900)                    # boca enorme sobe, para caber na cabeça
    tr = q['treme'] * 7
    jit = lambda i: tr * math.sin(i * 2.1 + fase * 1.7) if 2 < i < 22 else 0.0      # noqa: E731
    a, b = (c - w, y + q['btorta'] * 0.5), (c + w, y - q['btorta'] * 0.5)
    sup = [(px, py + jit(i)) for i, (px, py) in enumerate(_curva(a, b, q['btopo'], q['bred']))]
    inf = [(px, py + jit(i + 5)) for i, (px, py) in enumerate(_curva(a, b, -q['bbase'], q['bred']))]
    alt = q['btopo'] + q['bbase']
    if alt > 12:
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).polygon(R._pts(sup + inf[::-1]), fill=255)
        f = Image.new('RGBA', im.size, BOCA)
        meio = len(sup) // 2
        fundo = inf[meio][1]
        if q['lingua'] > 0.05:
            R._oval(f, c, fundo - alt * 0.02, w * 0.62, alt * 0.34 * q['lingua'], LINGUA)
            R._traco(f, [(c, fundo - alt * 0.28 * q['lingua']), (c, fundo)], 5, (176, 56, 70, 255))
        d = ImageDraw.Draw(f)
        faixa = alt * 0.24 * q['dentes'] * (1 - q['cerra']) + alt * 1.2 * q['cerra']
        if faixa > 3:
            d.polygon(R._pts(sup + [(px, py + faixa) for px, py in sup[::-1]]), fill=BR)
        if q['dbaixo'] > 0.05:
            h = alt * 0.15 * q['dbaixo']
            d.polygon(R._pts(inf + [(px, py - h) for px, py in inf[::-1]]), fill=BR)
        if q['cerra'] > 0.5:                                                       # a grade dos dentes cerrados
            cz = (84, 74, 80, 255)
            for i in range(3, 22, 3):
                R._traco(f, [sup[i], inf[i]], 5, cz)
            R._traco(f, [((p[0] + o[0]) / 2, (p[1] + o[1]) / 2) for p, o in zip(sup, inf)], 6, cz)
        im.paste(f, (0, 0), m)
        R._traco(im, sup + inf[::-1] + [sup[0]], 17)
    else:
        R._traco(im, [((p[0] + o[0]) / 2, (p[1] + o[1]) / 2) for p, o in zip(sup, inf)], R._fino(24, 0.45))
    if q['btopo'] < -20:                                                           # sorriso: covinha nos cantos
        for s, p in ((-1, a), (1, b)):
            R._traco(im, _curva((p[0] + s * 18, p[1] - 30), (p[0] - s * 2, p[1] + 20), -s * 4, 0.85), R._fino(14, 0.5))
    return y + q['bbase']


# ---------------------------------------------------------------- outros modelos (16/12/2026: "Quero testar outros modelos de boca e olhos")
# Usam os mesmos números das expressões, então qualquer modelo já anima, pisca, fala e chora.

MODELO_OLHOS, MODELO_BOCA = 'classico', 'classica'
OLHOS_MODELOS, BOCAS_MODELOS = ('classico', 'boneca', 'anime', 'botao', 'gibi', 'suave'), ('classica', 'delicada', 'anime', 'borracha', 'gibi', 'suave')


def modelo(olhos='classico', boca='classica'):
    global MODELO_OLHOS, MODELO_BOCA
    assert olhos in OLHOS_MODELOS and boca in BOCAS_MODELOS
    MODELO_OLHOS, MODELO_BOCA = olhos, boca


def _recorta(im, forma, cor, pinta):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon(R._pts(forma), fill=255)
    c = Image.new('RGBA', im.size, cor)
    pinta(c)
    im.paste(c, (0, 0), m)


def _iris_alta(c, x, y, r, pup, alto=1.3, brilho=0.0):
    """Íris alta, com degradê (escura em cima, clara embaixo) e reflexos grandes."""
    esc, cor, cl = R.IRIS_ESC, R.IRIS, R.IRIS_CL
    R._oval(c, x, y, r, r * alto, P)
    for i in range(12):
        u = i / 11
        a, b, w = (esc, cor, u * 2) if u < 0.5 else (cor, cl, u * 2 - 1)
        R._oval(c, x, y + r * alto * 0.5 * u * 0.8, r * (0.88 - 0.30 * u), r * alto * (0.90 - 0.48 * u), tuple(int(p + (q - p) * w) for p, q in zip(a, b)))
    R._oval(c, x, y - r * 0.05, r * pup, r * pup * alto, P)
    k = 1 + 0.35 * brilho
    R._oval(c, x - r * 0.34, y - r * alto * 0.42, r * 0.33 * k, r * 0.36 * k, BR)
    R._oval(c, x + r * 0.38, y + r * alto * 0.38, r * 0.17 * k, r * 0.17 * k, BR)


def _olho_modelo(im, q, s, x):
    e = s > 0
    cima, baixo = q['cima'] + (q['cima_e'] if e else 0), q['baixo'] + (q['baixo_e'] if e else 0)
    sobe = q['s_sobe_e'] if e else 0
    L, cai, aberto, fechado = q['larg'], q['cai'], cima + baixo, cima + baixo < 34 or baixo < 0
    susto = q['iris'] < 35
    mo = MODELO_OLHOS

    def sobr(esp, cor=P, mais=0):
        a, b = (x - s * 88, OY - q['s_dentro'] - sobe - mais), (x + s * 100, OY - q['s_fora'] - sobe - mais)
        R._traco(im, R._arco(a, b, q['s_curva']), lambda t: esp * (1 - 0.6 * t), cor)
    if mo == 'boneca':                                              # olhão redondo e brilhante, cílios em leque, sobrancelha fina
        L, cima, baixo = L * 0.98, cima * 1.22 + 14, baixo * 1.2 + 10 if baixo > 0 else baixo
        dentro, fora = (x - s * L, OY + 16 - cai), (x + s * L, OY - 10 + cai)
        sup = _curva(dentro, fora, max(cima, 30), 0.62)
        if not fechado:
            inf = _curva(dentro, fora, -baixo, 0.6)
            r = q['iris'] * (1.0 if susto else 1.42)
            _recorta(im, sup + inf[::-1], BR, lambda c: (_iris_alta(c, x + q['dx'] * 0.8, OY + q['dy'] + 4, r, q['pup'], 1.12, q['brilho']), _agua(c, x, L, baixo, q)))
            R._traco(im, inf[6:], lambda t: 4 + 5 * t, (70, 40, 34, 255))
        R._traco(im, sup, lambda t: 12 + 16 * t)
        for t, c in ((1.0, 46), (0.88, 42), (0.74, 32)):            # os cílios
            p = sup[int(t * (len(sup) - 1))]
            R._traco(im, [p, (p[0] + s * c * 0.6, p[1] - c * 0.45), (p[0] + s * c * 0.85, p[1] - c * 0.95)], lambda u: 13 * (1 - 0.8 * u))
        sobr(17, (74, 46, 36, 255), 26)
    elif mo == 'suave':                                             # mulher: amêndoa, delineado com a ponta para cima, cílios curtos, dobra da pálpebra
        L, cima, baixo = L * 0.90, cima * 0.98 + 8, baixo * 0.92 + 4 if baixo > 0 else baixo
        dentro, fora = (x - s * L, OY + 16 - cai), (x + s * L, OY - 14 + cai)
        sup = _curva(dentro, fora, max(cima, 24), 0.8)
        if not fechado:
            inf = _curva(dentro, fora, -baixo, 0.8)
            r = q['iris'] * (1.0 if susto else 1.10)
            _recorta(im, sup + inf[::-1], (252, 250, 248, 255), lambda c: (_iris_alta(c, x + q['dx'] * 0.8, OY + q['dy'], r, q['pup'] * 0.95, 1.08, q['brilho']), _agua(c, x, L, baixo, q),
                                                                       R._traco(c, [(a, b + 11) for a, b in sup], 16, (96, 70, 84, 110))))
            R._traco(im, inf[8:], lambda t: 2 + 5 * t, (92, 54, 46, 255))
            if cima > 34:
                R._traco(im, [(a + s * 4, b - 20) for a, b in sup[6:21]], R._fino(7), (168, 104, 82, 255))
        R._traco(im, sup + [(fora[0] + s * 22, fora[1] - 20), (fora[0] + s * 36, fora[1] - 36)], lambda t: 7 + 15 * math.sin(math.pi * min(1, t * 0.95)) if t < 0.9 else 14 * (1 - t) / 0.1 + 2, (30, 18, 20, 255))
        for t, c in ((0.90, 25), (0.78, 22)):
            p = sup[int(t * 24)]
            R._traco(im, [p, (p[0] + s * c * 0.75, p[1] - c * 0.95)], lambda u: 9 * (1 - 0.75 * u), (30, 18, 20, 255))
        sobr(19, (92, 58, 44, 255), 2)
    elif mo == 'anime':                                             # olho alto, pálpebra de cima pesada, sem contorno embaixo
        L, cima, baixo = L * 0.86, cima * 1.34 + 10, min(165, baixo * 1.5 + 10) if baixo > 0 else baixo
        dentro, fora = (x - s * L, OY + 8 - cai), (x + s * L * 1.05, OY - 12 + cai)
        sup = _curva(dentro, fora, max(cima, 26), 0.5)
        if not fechado:
            inf = _curva(dentro, fora, -baixo, 0.42)
            r = q['iris'] * (0.9 if susto else 1.18)
            _recorta(im, sup + inf[::-1], BR, lambda c: (_iris_alta(c, x + q['dx'] * 0.8, OY + q['dy'] + 8, r, q['pup'] * 0.9, 1.1 if susto else 1.55, q['brilho']), _agua(c, x, L, baixo, q),
                                                         R._traco(c, [(a, b + 16) for a, b in sup], 24, (90, 96, 140, 255)) if not susto else None))
            R._traco(im, inf[9:16], lambda t: 8 * math.sin(math.pi * min(1, max(0, t))) + 2)
        R._traco(im, sup + [(fora[0] + s * 30, fora[1] - 26)], lambda t: 14 + 24 * math.sin(math.pi * min(1, t * 0.92)) if t < 0.9 else 30 * (1 - t) / 0.1 + 3)
        sobr(20, P, 30)
    elif mo == 'botao':                                             # olho de botão: oval preto com brilho; no susto, bola branca com pontinho
        if fechado:
            R._traco(im, _curva((x - 66, OY + 22), (x + 66, OY + 22), 60 if baixo < 0 else -24, 0.8), R._fino(27, 0.6))
        elif susto:
            R._oval(im, x, OY, 98, 112, BR, 17)
            R._oval(im, x + q['dx'] * 0.6, OY + q['dy'], 24, 28, P)
        else:
            h = min(112, 24 + aberto * 0.56)
            w = 44 + (8 if q['brilho'] else 0)
            R._oval(im, x + q['dx'] * 0.45, OY, w, h * 0.78, P)
            R._oval(im, x + q['dx'] * 0.45 - w * 0.28, OY - h * 0.30, w * 0.34, h * 0.2, BR)
            if q['brilho'] or q['lagrima'] > 0.2:
                R._oval(im, x + q['dx'] * 0.45 + w * 0.3, OY + h * 0.3, w * 0.22, h * 0.12, BR)
            if q['ruga'] > 0.3:                                     # raiva: a sobrancelha corta o olho
                ImageDraw.Draw(im).polygon(R._pts([(x - s * 80, OY - 130), (x + s * 80, OY - 130), (x + s * 80, OY - 74), (x - s * 80, OY + 2)]), fill=(0, 0, 0, 0))
        sobr(27, P, -4 if q['ruga'] > 0.3 else 8)
    else:                                                           # gibi: olhos grandes e juntos, pupila grossa, sem íris colorida
        L, cima, baixo = 104, cima * 1.15 + 34, min(150, baixo * 1.1 + 26) if baixo > 0 else baixo
        x -= s * 44
        if fechado:
            R._traco(im, _curva((x - 92, OY + 30), (x + 92, OY + 30), 88 if baixo < 0 else -30, 0.75), R._fino(26, 0.6))
        else:
            sup, inf = _curva((x - 98, OY), (x + 98, OY), cima, 0.5), _curva((x - 98, OY), (x + 98, OY), -baixo, 0.5)
            r = 22 if susto else 40
            px, py = x - s * 26 + q['dx'] * 0.9, OY + q['dy'] + 12
            _recorta(im, sup + inf[::-1], BR, lambda c: (R._oval(c, px, py, r, r * 1.35, P), R._oval(c, px - r * 0.3, py - r * 0.55, r * 0.34, r * 0.4, BR), _agua(c, x, 98, baixo, q)))
            R._traco(im, sup + inf[::-1] + [sup[0]], 16)
        sobr(36, P, 34)
    if q['ruga'] > 0.3 and mo != 'botao':
        R._traco(im, [(x - s * 130, OY - 74), (x - s * 118, OY - 20)], R._fino(11 * q['ruga']))


def _agua(c, x, L, baixo, q):
    if q['lagrima'] > 0.05:
        y = OY + baixo * (1.05 - 0.45 * q['lagrima'])
        ImageDraw.Draw(c).polygon(R._pts([(x - L, y), (x + L, y), (x + L, OY + 400), (x - L, OY + 400)]), fill=R.AGUA)


def _boca_suave(im, q, fase):
    """Lábios de verdade, pequenos e mais perto dos olhos: o de cima com arco, o de baixo mais cheio."""
    ROSA, ESC, LUZ = (204, 98, 98, 255), (136, 52, 58, 255), (236, 152, 146, 255)
    k = 0.60
    c, w = 500 + q['bx'] * k, max(30, q['bw'] * 0.66)
    bt, bb, tort = q['btopo'] * k, q['bbase'] * k, q['btorta'] * k
    y = BY - 34 + q['by']
    tr = q['treme'] * 4
    a, b = (c - w, y + tort * 0.5), (c + w, y - tort * 0.5)
    sup, inf = _curva(a, b, bt, 0.8), _curva(a, b, -bb, 0.8)
    sup = [(px, py + (tr * math.sin(i * 2.1 + fase * 1.7) if 2 < i < 22 else 0)) for i, (px, py) in enumerate(sup)]
    alt = bt + bb
    if alt <= 16:                                                   # fechada: uma linha só no meio
        meio = [((p[0] + o[0]) / 2, (p[1] + o[1]) / 2) for p, o in zip(sup, inf)]
        sup = inf = meio
    n = len(sup) - 1
    cheio = 1 - 0.35 * min(1, w / 120)
    de_cima = [(px, py - (19 * math.sin(math.pi * i / n) ** 0.7 - 7 * math.exp(-((i / n - 0.5) / 0.07) ** 2)) * cheio) for i, (px, py) in enumerate(sup)]
    de_baixo = [(px, py + 25 * math.sin(math.pi * i / n) ** 0.9 * cheio) for i, (px, py) in enumerate(inf)]
    _recorta(im, de_cima + de_baixo[::-1], ROSA, lambda f: R._oval(f, c - w * 0.12, inf[n // 2][1] + 13 * cheio, w * 0.34, 5, LUZ))
    if alt > 16:
        def pinta(f):
            d = ImageDraw.Draw(f)
            if q['lingua'] > 0.05:
                R._oval(f, c, inf[n // 2][1], w * 0.6, alt * 0.34 * q['lingua'], (226, 104, 112, 255))
            h = alt * (1.2 if q['cerra'] > 0.5 else 0.26 * q['dentes'])
            if h > 3:
                d.polygon(R._pts(sup + [(px, py + h) for px, py in sup[::-1]]), fill=(252, 250, 248, 255))
            if q['cerra'] > 0.5:
                R._traco(f, [((p[0] + o[0]) / 2, (p[1] + o[1]) / 2) for p, o in zip(sup, inf)], 5, (170, 150, 150, 255))
        _recorta(im, sup + inf[::-1], (104, 26, 38, 255), pinta)
        R._traco(im, sup + inf[::-1] + [sup[0]], 6, ESC)
    else:
        R._traco(im, sup, R._fino(9, 0.5), ESC)


def _boca_modelo(im, q, fase):
    if MODELO_BOCA == 'suave':
        return _boca_suave(im, q, fase)
    mo = MODELO_BOCA
    larg, esp = {'delicada': (0.60, 11), 'anime': (0.80, 10), 'borracha': (1.12, 24), 'gibi': (1.0, 18)}[mo]
    k = {'delicada': 0.68, 'anime': 0.95, 'borracha': 1.0, 'gibi': 1.05}[mo]
    c, w = 500 + q['bx'] * larg, max(18, q['bw'] * larg)
    bt, bb, tort = q['btopo'] * k, q['bbase'] * k, q['btorta'] * k
    y = BY + q['by'] - (14 if mo == 'delicada' else 0) - max(0, BY + bb - 895)
    tr = q['treme'] * 6
    jit = lambda i: tr * math.sin(i * 2.1 + fase * 1.7) if 2 < i < 22 else 0.0      # noqa: E731
    a, b = (c - w, y + tort * 0.5), (c + w, y - tort * 0.5)
    red = {'delicada': q['bred'], 'anime': min(1.0, q['bred'] + 0.2), 'borracha': max(0.36, q['bred'] - 0.22), 'gibi': q['bred']}[mo]
    sup = [(px, py + jit(i)) for i, (px, py) in enumerate(_curva(a, b, bt, red))]
    inf = [(px, py + jit(i + 5)) for i, (px, py) in enumerate(_curva(a, b, -bb, red))]
    alt = bt + bb
    if mo == 'gibi' and alt <= 12:                                  # fechada: um risco torto para o lado
        inf = [(px + 14, py) for px, py in inf]
    if alt > 12:
        fundo_cor = {'delicada': (150, 44, 58, 255), 'anime': (196, 62, 70, 255), 'borracha': (70, 10, 20, 255), 'gibi': (34, 8, 14, 255)}[mo]
        meio = inf[len(inf) // 2][1]

        def pinta(f):
            d = ImageDraw.Draw(f)
            if q['lingua'] > 0.05:
                R._oval(f, c, meio, w * 0.66, alt * 0.36 * q['lingua'], (238, 120, 128, 255) if mo != 'gibi' else (222, 70, 80, 255))
            if q['cerra'] > 0.5:
                d.polygon(R._pts(sup + [(px, py + alt * 1.2) for px, py in sup[::-1]]), fill=BR)
                if mo == 'gibi':                                    # dentões separados
                    for i in range(4, 22, 4):
                        R._traco(f, [sup[i], inf[i]], 9, P)
                elif mo != 'delicada':
                    R._traco(f, [((p[0] + o[0]) / 2, (p[1] + o[1]) / 2) for p, o in zip(sup, inf)], 8, (84, 74, 80, 255))
            elif mo in ('delicada', 'gibi') and q['dentes'] > 0.4:
                h = alt * (0.2 if mo == 'delicada' else 0.32)
                d.polygon(R._pts(sup[4:21] + [(px, py + h) for px, py in sup[4:21][::-1]]), fill=BR)
                if mo == 'gibi':
                    R._traco(f, [(c, sup[12][1]), (c, sup[12][1] + h)], 8, P)
                    R._traco(f, [(px, py + h) for px, py in sup[4:21]], 8, P)
            elif mo == 'borracha' and q['dentes'] > 0.4:            # um dentão de cima, inteiriço
                d.polygon(R._pts(sup[2:23] + [(px, py + alt * 0.3) for px, py in sup[2:23][::-1]]), fill=BR)
            elif mo == 'anime' and bt < 0:                          # o caninozinho
                px, py = sup[18]
                d.polygon(R._pts([(px - 16, py - 6), (px + 16, py - 10), (px + 2, py + 30)]), fill=BR)
        _recorta(im, sup + inf[::-1], fundo_cor, pinta)
        R._traco(im, sup + inf[::-1] + [sup[0]], esp)
    else:
        R._traco(im, [((p[0] + o[0]) / 2, (p[1] + o[1]) / 2) for p, o in zip(sup, inf)], R._fino(esp * 1.35, 0.5))
    if mo == 'delicada':                                            # lábio de baixo: só uma sombrinha rosada
        yy = inf[len(inf) // 2][1] + 24
        R._traco(im, _curva((c - w * 0.34, yy), (c + w * 0.34, yy), -8, 0.85), R._fino(11), (206, 104, 100, 255))
    if bt < -20 and mo in ('borracha', 'gibi'):                     # bochecha apertada nos cantos
        for s, p in ((-1, a), (1, b)):
            R._traco(im, _curva((p[0] + s * 16, p[1] - 34), (p[0] - s * 2, p[1] + 22), -s * 8, 0.85), R._fino(esp * 0.8, 0.5))


def desenhar(q, fase=0):
    im = R._tela()
    if q['pavor'] > 0.03:                                                          # sombra azul descendo da testa, com riscos
        g = Image.new('L', (1, 1000))
        g.putdata([int(150 * q['pavor'] * max(0.0, 1 - max(0, y - 80) / 430) ** 1.1) for y in range(1000)])
        im.paste(Image.new('RGBA', im.size, (58, 72, 150, 255)), (0, 0), g.resize(im.size))
        im.putalpha(g.resize(im.size))
        for i in range(9):
            x = 150 + i * 88
            R._traco(im, [(x, 60), (x, 60 + (150 + 50 * math.sin(i * 2.4)) * q['pavor'])], R._fino(9, 0.4), (38, 44, 104, 255))
    if q['rubor'] > 0.03:
        so = Image.new('RGBA', im.size, (0, 0, 0, 0))
        for s, x in zip((-1, 1), OX):
            R._oval(so, x + s * 62, OY + 162, 74, 42, (240, 88, 84, int(105 * q['rubor'])))
            for k in (-1, 0, 1):
                R._traco(so, [(x + s * 62 + k * 34 + 9, OY + 146), (x + s * 62 + k * 34 - 9, OY + 178)], 8, (214, 62, 62, int(190 * q['rubor'])))
        im = Image.alpha_composite(im, so)
    for s, x in zip((-1, 1), OX):
        (_olho if MODELO_OLHOS == 'classico' else _olho_modelo)(im, q, s, x)
    (_boca if MODELO_BOCA == 'classica' else _boca_modelo)(im, q, fase)
    if q['lagrima'] > 0.2:                                                         # rios de lágrima, com gotas descendo
        for s, x in zip((-1, 1), OX):
            xx, y0 = x + s * 62, OY + q['baixo'] - 6
            R._traco(im, [(xx, y0), (xx + s * 16, y0 + 130), (xx + s * 14, y0 + 130 + 240 * q['lagrima'])], lambda t: 26 + 12 * t, R.AGUA)
            R._traco(im, [(xx - 6, y0 + 10), (xx + s * 16 - 6, y0 + 130)], 7, R.AGUA_CL)
            R._gota(im, xx + s * 16, y0 + 170 + (fase * 9 + (70 if s > 0 else 0)) % 190, 24)
    if q['suor'] > 0.1:
        k = q['suor']
        R._gota(im, 868, 300 + (fase * 2.2) % 70, 34 * k)
        if k > 0.8:
            R._gota(im, 128, 420 + (fase * 2.8) % 80, 27 * k)
    if q['veia'] > 0.2:                                                            # a veia saltada da raiva
        cx, cy, v = 800, 190, 40 * q['veia']
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            R._traco(im, [(cx + sx * v * 0.35, cy + sy * v * 1.15), (cx + sx * v * 0.42, cy + sy * v * 0.42), (cx + sx * v * 1.15, cy + sy * v * 0.35)], 13, (196, 30, 34, 255))
    return R._fim(im)


# ---------------------------------------------------------------- tempo

def elastico(u, passa=1.9):
    """0 a 1, passando um pouco do ponto e voltando."""
    if u >= 1:
        return 1.0
    u = max(0.0, u) - 1
    return 1 + (passa + 1) * u ** 3 + passa * u ** 2


def numeros(t, falas, piscadas, olhares, voz=None, qps=30):
    """falas = [(tempo, pose, duração da passagem)]."""
    i = max(k for k in range(len(falas)) if falas[k][0] <= t)
    t0, nome, dur = falas[i]
    b = POSES[nome]
    q = dict(b)
    if i:                                                                          # antes de mudar, a cara anterior; a passagem é elástica
        a, e = POSES[falas[i - 1][1]], elastico((t - t0) / dur)
        q = {k: a[k] + (b[k] - a[k]) * e for k in b}
    for k in ('suor', 'lagrima', 'pavor', 'veia', 'rubor', 'olheira', 'brilho', 'ruga', 'dentes', 'dbaixo', 'cerra', 'lingua', 'treme'):
        q[k] = min(1.0, max(0.0, q[k]))
    q['red'], q['bred'], q['pup'] = max(0.4, q['red']), max(0.36, q['bred']), min(0.7, max(0.3, q['pup']))
    if i + 1 < len(falas) and 0 < falas[i + 1][0] - t < 0.1:                         # antecipação: aperta os olhos um instante antes
        q['cima'] *= 0.72
    for p in piscadas:                                                             # a pálpebra desce em 0,07 s e sobe em 0,13 s
        u = (t - p) / 0.07 if t < p + 0.07 else 1 - (t - p - 0.07) / 0.13
        if 0 < u <= 1 and q['baixo'] > 0:
            q['cima'] += (-q['baixo'] * 0.9 - q['cima']) * u
            q['s_dentro'] -= 12 * u
            q['s_fora'] -= 12 * u
    for (ta, dx, dy), (tb, *_r) in zip(olhares, olhares[1:] + [(1e9, 0, 0)]):
        if ta <= t < tb:
            e = elastico((t - ta) / 0.12, 0.8)
            q['dx'] += dx * e
            q['dy'] += dy * e
    if voz and voz[0] <= t < voz[1]:                                                # fala: a boca abre com o volume e muda de forma com a sílaba
        v = voz[2][min(len(voz[2]) - 1, int((t - voz[0]) * qps))]
        sil = 0.5 + 0.5 * math.sin((t - voz[0]) * 21)
        q['btopo'] = -44 + 30 * v * sil
        q['bbase'] = 50 + 190 * v
        q['bw'] = 150 - 62 * v * sil
        q['bred'] = 0.85 - 0.35 * v * sil
        q['lingua'], q['cerra'] = min(1.0, v * 1.3), 0.0
        q['s_dentro'] += 34 * v
        q['s_fora'] += 24 * v
    return {k: round(v, 2 if abs(v) < 2 else 0) for k, v in q.items()}


def _um(a):
    q, fase, iris, arq, *mod = a
    if mod:
        modelo(*mod[0])
    if not os.path.exists(arq):
        R.cor_dos_olhos(iris)
        desenhar(q, fase).resize((640, 640), Image.LANCZOS).save(arq + '.tmp', 'PNG', compress_level=1)
        os.replace(arq + '.tmp', arq)


def gerar(pasta, nome, n, qps, falas, semente=1, olhares=(), voz=None, iris='castanho', ver=None, so=None, mod=('classico', 'classica')):
    """A lista de desenhos de um boneco: [(números, fase, cor, arquivo)], um por quadro. O desenho repetido sai uma vez só.
    ver = (t0, t1): fora disso repete a primeira ou a última cara. so = só estes quadros."""
    rnd = random.Random(semente)
    pis, t = [], rnd.uniform(0.5, 1.6)
    while t < n / qps:
        pis.append(t)
        t += rnd.choice((0.22, rnd.uniform(1.8, 3.6), rnd.uniform(1.8, 3.6)))
    guarda = os.path.join(pasta, 'guarda')
    os.makedirs(guarda, exist_ok=True)
    fonte = b''.join(open(a, 'rb').read() for a in (os.path.abspath(__file__), os.path.abspath(R.__file__)))
    lista = []
    for f in range(1, n + 2):
        if so and f not in so:
            continue
        t = (f - 1) / qps
        if ver:
            t = min(max(t, ver[0]), ver[1])
        q = numeros(t, falas, pis, list(olhares), voz, qps)
        fase = int(t * 15) if q['treme'] > 0.1 or q['lagrima'] > 0.2 or q['suor'] > 0.1 else 0
        h = hashlib.md5(fonte + repr((sorted(q.items()), fase, iris, mod)).encode()).hexdigest()
        lista.append((f, (q, fase, iris, os.path.join(guarda, h + '.png'), mod), os.path.join(pasta, f'{nome}_{f:04d}.png')))
    return lista


def desenhar_todos(lista, pasta):
    """Desenha em paralelo (fora do Blender: cada processo é um Python) e põe um arquivo por quadro."""
    unicos = list({a[3]: a for _, a, _ in lista if not os.path.exists(a[3])}.values())
    if unicos:
        arq = os.path.join(pasta, 'pedidos.json')
        json.dump(unicos, open(arq, 'w'))
        py = os.path.join(sys.prefix, 'bin', 'python.exe')
        subprocess.run([py, os.path.abspath(__file__), '--pedidos', arq], check=True)
    for _, a, destino in lista:
        shutil.copyfile(a[3], destino)
    print(f'rostos: {len(lista)} quadros, {len(unicos)} desenhos novos', flush=True)


def aplicar(J, pasta, nome, n):
    """Troca as camadas fixas da cabeça por uma sequência de imagens (uma por quadro)."""
    import bpy
    nt = J['cabeca'].data.materials[0].node_tree
    no, L = nt.nodes, nt.links
    uv = next(x for x in no if x.type == 'COMBXYZ')
    pele = next(x for x in no if x.type == 'RGB')
    for x in [x for x in no if x.type in ('TEX_IMAGE', 'MIX', 'ATTRIBUTE') or (x.type == 'MATH' and x.operation in ('COMPARE', 'MULTIPLY') and not x.inputs[1].default_value == -1)]:
        no.remove(x)
    t = no.new('ShaderNodeTexImage')
    im = bpy.data.images.load(sorted(glob.glob(os.path.join(pasta, f'{nome}_[0-9]*.png')))[0])
    im.source = 'SEQUENCE'
    t.image, t.extension, t.interpolation = im, 'CLIP', 'Cubic'
    t.image_user.frame_duration, t.image_user.frame_start, t.image_user.frame_offset = n + 1, 1, 0
    t.image_user.use_auto_refresh = True
    m = no.new('ShaderNodeMix')
    m.data_type = 'RGBA'
    L.new(uv.outputs[0], t.inputs['Vector'])
    L.new(t.outputs['Alpha'], m.inputs['Factor'])
    L.new(pele.outputs[0], m.inputs[6])
    L.new(t.outputs['Color'], m.inputs[7])
    L.new(m.outputs[2], no['Principled BSDF'].inputs['Base Color'])


if __name__ == '__main__':                                                         # folha com todas as expressões
    if sys.argv[1] == '--pedidos':
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max(2, (os.cpu_count() or 4) - 2)) as ex:
            list(ex.map(_um, json.load(open(sys.argv[2])), chunksize=8))
        sys.exit()
    if sys.argv[1] == '--modelos':                                                 # folha: cada linha um modelo, cada coluna uma expressão
        col = ('neutro', 'travesso', 'empolgado', 'riso', 'choque', 'bravo', 'choro')
        from PIL import ImageFont
        f = Image.new('RGB', (len(col) * 260 + 110, 6 * 260), (233, 186, 140))
        for j, (o, b) in enumerate(zip(OLHOS_MODELOS, BOCAS_MODELOS)):
            modelo(o, b)
            ImageDraw.Draw(f).text((34, j * 260 + 80), str(j + 1), fill=(40, 24, 20), font=ImageFont.load_default(size=84))
            R.cor_dos_olhos(('azul', 'mel', 'verde', 'castanho', 'azul', 'castanho')[j])
            for i, n in enumerate(col):
                im = desenhar(POSES[n], 4).resize((250, 250), Image.LANCZOS)
                f.paste(im, (i * 260 + 115, j * 260 + 5), im)
        f.save(sys.argv[2])
        sys.exit()
    nomes = list(POSES)
    f = Image.new('RGB', (6 * 320, 3 * 320), (233, 186, 140))
    for i, o in enumerate(nomes[:18]):
        im = desenhar(POSES[o], 4).resize((320, 320), Image.LANCZOS)
        f.paste(im, (i % 6 * 320, i // 6 * 320), im)
    f.save(sys.argv[1])
