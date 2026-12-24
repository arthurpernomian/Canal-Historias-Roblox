"""Rostos bem expressivos (16/12/2026), desenhados aqui: olhos com contorno, íris e brilho; boca de traço grosso.

Pedido do usuário: "O que eu gosto: Expressão faciais muito expressivas, o formato dos olhos, boca".
Desenho em 1000 x 1000 (a frente da cabeça), com o dobro da resolução e redução no fim. Duas camadas: olhos e boca.
"""
import math
import os
import sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    sys.path.append(os.environ.get('KROMO_PYLIBS', os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-pylibs')))
    from PIL import Image, ImageDraw

K = 2
P, BR = (14, 11, 12, 255), (255, 255, 255, 255)
IRIS, IRIS_ESC, IRIS_CL = (64, 150, 224, 255), (16, 54, 110, 255), (150, 214, 255, 255)
IRIS_TODAS = ((IRIS, IRIS_ESC, IRIS_CL), ((140, 84, 42, 255), (62, 32, 14, 255), (206, 146, 84, 255)))
BOCA, LINGUA = (92, 16, 28, 255), (226, 88, 98, 255)
AGUA, AGUA_CL = (92, 190, 245, 235), (214, 242, 255, 255)
OX, OY, BY = (338, 662), 430, 735                # centro dos olhos e da boca

OLHOS = ('aberto', 'confiante', 'fechado', 'feliz', 'arregalado', 'medo', 'lado', 'bravo', 'triste', 'gargalhada')
BOCAS = ('sorriso', 'lado', 'grin', 'aberta', 'meia', 'o', 'medo', 'reta', 'triste', 'brava', 'gargalhada')


def _tela():
    return Image.new('RGBA', (1000 * K, 1000 * K), (0, 0, 0, 0))


def _fim(im):
    m = 80 * K                                     # corta a margem: o rosto fica 19% maior na cabeça
    return im.crop((m, m + 20 * K, 1000 * K - m, 1000 * K - m + 20 * K)).resize((1000, 1000), Image.LANCZOS)


CORES = {'azul': IRIS_TODAS[0], 'castanho': IRIS_TODAS[1], 'mel': ((206, 138, 48, 255), (104, 58, 14, 255), (255, 208, 112, 255)),
         'verde': ((70, 178, 92, 255), (14, 80, 40, 255), (164, 236, 150, 255)),
         'vermelho': ((236, 28, 18, 255), (120, 0, 0, 255), (255, 150, 120, 255)),      # olhos das múmias do S16 [usuário, 22/12/2026]
         'branco': ((236, 240, 245, 255), (200, 206, 214, 255), (255, 255, 255, 255)),   # olho todo branco: o Davi hipnotizado do S15 (24/12/2026)
         'amarelo': ((255, 206, 20, 255), (160, 96, 0, 255), (255, 244, 150, 255))}


def cor_dos_olhos(nome):
    global IRIS, IRIS_ESC, IRIS_CL
    IRIS, IRIS_ESC, IRIS_CL = CORES[nome]


def _pts(pts):
    return [(x * K, y * K) for x, y in pts]


def _traco(im, pts, esp, cor=P):
    """Linha de espessura variável: `esp` = número ou função de t (0 a 1)."""
    d = ImageDraw.Draw(im)
    f = esp if callable(esp) else (lambda t: esp)
    n = len(pts)
    ant = None
    for i in range((n - 1) * 12 + 1):
        a, u = min(i // 12, n - 2), i / 12 - min(i // 12, n - 2)
        x = (pts[a][0] * (1 - u) + pts[a + 1][0] * u) * K
        y = (pts[a][1] * (1 - u) + pts[a + 1][1] * u) * K
        r = f(i / ((n - 1) * 12)) * K / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=cor)
        if ant:
            d.line((*ant, x, y), fill=cor, width=max(1, round(2 * r)))
        ant = (x, y)


def _arco(a, b, alt, n=24):
    """Curva de a até b que sobe `alt` no meio."""
    return [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - alt * math.sin(math.pi * t) ** 0.85)
            for t in (i / n for i in range(n + 1))]


def _fino(m, lo=0.3):
    return lambda t: m * (lo + (1 - lo) * math.sin(math.pi * min(1, max(0, t))))


def _oval(im, x, y, rx, ry, cor, borda=0):
    ImageDraw.Draw(im).ellipse(((x - rx) * K, (y - ry) * K, (x + rx) * K, (y + ry) * K), fill=cor,
                               outline=P if borda else None, width=borda * K)


def _iris(im, x, y, r, pup=0.46, brilho=True):
    _oval(im, x, y, r, r * 1.06, P)
    _oval(im, x, y, r * 0.88, r * 0.93, IRIS_ESC)
    _oval(im, x, y + r * 0.12, r * 0.78, r * 0.78, IRIS)
    _oval(im, x, y + r * 0.42, r * 0.5, r * 0.38, IRIS_CL)
    _oval(im, x, y, r * pup, r * pup * 1.1, P)
    if brilho:
        _oval(im, x - r * 0.34, y - r * 0.38, r * 0.27, r * 0.27, BR)
        _oval(im, x + r * 0.36, y + r * 0.36, r * 0.13, r * 0.13, BR)


def _amendoa(im, x, s, larg, alto, baixo, r, dx=0, dy=0, cai=0):
    """Olho amendoado: pálpebra de cima grossa, com a pontinha para fora. s = -1 (esquerda da imagem) ou +1."""
    dentro, fora = (x - s * larg, OY + 12 - cai), (x + s * larg, OY - 6 + cai)
    cima, sob = _arco(dentro, fora, alto), _arco(dentro, fora, -baixo)
    forma = cima + sob[::-1]
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon(_pts(forma), fill=255)
    c = Image.new('RGBA', im.size, BR)
    _iris(c, x + dx, OY + dy, r)
    sombra = Image.new('RGBA', im.size, (0, 0, 0, 0))           # a pálpebra faz sombra no branco do olho
    _traco(sombra, [(a, b + 12) for a, b in cima], 18, (60, 70, 100, 90))
    c = Image.alpha_composite(c, sombra)
    im.paste(c, (0, 0), m)
    _traco(im, cima + [(fora[0] + s * 24, fora[1] - 14)], lambda t: 11 + 17 * t if t < 0.88 else 27 * (1 - t) / 0.12 + 3)
    _traco(im, sob, lambda t: 4 + 6 * t)


def _sobr(im, x, s, dentro, fora, curva=14, esp=32):
    """Sobrancelha grossa; `dentro` e `fora` = altura de cada ponta acima do centro do olho."""
    a, b = (x - s * 92, OY - dentro), (x + s * 108, OY - fora)
    _traco(im, _arco(a, b, curva), lambda t: esp * (1 - 0.62 * t))


def _redondo(im, x, r, ri, dx=0, dy=0, pup=0.46):
    _oval(im, x, OY, r, r * 1.04, BR, 15)
    _iris(im, x + dx, OY + dy, ri, pup)


def _gota(im, x, y, r):
    d = ImageDraw.Draw(im)
    d.polygon(_pts([(x, y - r * 2.2), (x + r * 0.92, y - r * 0.3), (x - r * 0.92, y - r * 0.3)]), fill=AGUA)
    _oval(im, x, y, r, r, AGUA)
    _oval(im, x - r * 0.3, y - r * 0.2, r * 0.28, r * 0.4, AGUA_CL)


def olhos(tipo):
    im = _tela()
    for s, x in zip((-1, 1), OX):
        if tipo in ('aberto', 'lado'):
            _amendoa(im, x, s, 98, 66, 44, 50, dx=-34 if tipo == 'lado' else 0, dy=-4)
            _sobr(im, x, s, 108, 122)
        elif tipo == 'confiante':
            _amendoa(im, x, s, 98, 34, 40, 48, dx=18, dy=-6)
            _sobr(im, x, s, *((74, 108) if s < 0 else (126, 150)))
        elif tipo == 'bravo':
            _amendoa(im, x, s, 98, 40, 36, 44, dx=-s * 10, dy=-2, cai=-20)
            _sobr(im, x, s, 34, 136, 4, 44)
            _traco(im, [(x - s * 130, OY - 70), (x - s * 118, OY - 20)], _fino(10))
            _traco(im, _arco((x - s * 70, OY + 74), (x + s * 40, OY + 84), -12), _fino(9))
        elif tipo == 'fechado':
            _traco(im, _arco((x - 92, OY), (x + 92, OY), -36), _fino(22, 0.5))
            _sobr(im, x, s, 92, 104)
        elif tipo == 'feliz':
            _traco(im, _arco((x - 94, OY + 34), (x + 94, OY + 34), 92), _fino(28, 0.5))
            _sobr(im, x, s, 138, 130, 26)
        elif tipo == 'gargalhada':
            a, m, b = (x + s * 96, OY - 62), (x - s * 76, OY + 8), (x + s * 92, OY + 66)
            _traco(im, [a, m, b], 25)
            _sobr(im, x, s, 112, 152, 10)
            _gota(im, x + s * 122, OY + 34, 22)
        elif tipo == 'arregalado':
            _redondo(im, x, 136, 46, pup=0.5)
            _sobr(im, x, s, 190, 184, 30, 30)
        elif tipo == 'medo':
            _redondo(im, x, 124, 34, dx=-s * 8, dy=16, pup=0.55)
            _sobr(im, x, s, 196, 132, 6, 32)
            _traco(im, _arco((x - 66, OY + 146), (x + 66, OY + 146), -16), _fino(9))
        elif tipo == 'triste':
            _redondo(im, x, 132, 86, dy=14, pup=0.52)
            _oval(im, x + 30, OY - 22, 17, 17, BR)
            m = Image.new('L', im.size, 0)                        # água juntando na parte de baixo do olho
            ImageDraw.Draw(m).chord(((x - 118) * K, (OY - 122) * K, (x + 118) * K, (OY + 122) * K), 38, 142, fill=200)
            im.paste(Image.new('RGBA', im.size, AGUA), (0, 0), m)
            _sobr(im, x, s, 214, 132, 8, 34)
            _gota(im, x + s * 66, OY + 196, 30)
    return _fim(im)


def _aberta(im, w, h, dentes=True, lingua=True, sobe=26):
    """Boca aberta em D: canto levantado, dentes em cima e língua embaixo."""
    c = 500
    cima = _arco((c - w, BY - sobe), (c + w, BY - sobe), -sobe)
    baixo = [(c + w * math.cos(a), BY - sobe + h * math.sin(a) ** 0.9) for a in (math.pi * i / 40 for i in range(41))]
    forma = cima + baixo
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon(_pts(forma), fill=255)
    f = Image.new('RGBA', im.size, BOCA)
    if lingua:
        _oval(f, c, BY - sobe + h * 0.98, w * 0.56, h * 0.4, LINGUA)
    if dentes:
        ImageDraw.Draw(f).polygon(_pts(cima + [(x, y + h * 0.26) for x, y in cima[::-1]]), fill=BR)
    im.paste(f, (0, 0), m)
    _traco(im, forma + [forma[0]], 17)
    for s in (-1, 1):
        _traco(im, _arco((c + s * (w + 22), BY - sobe - 24), (c + s * (w - 6), BY - sobe + 22), -s * 4), _fino(13, 0.5))


def boca(tipo):
    im = _tela()
    c = 500
    if tipo == 'sorriso':
        _traco(im, _arco((c - 124, BY - 22), (c + 124, BY - 22), -62), _fino(22, 0.45))
        for s in (-1, 1):
            _traco(im, [(c + s * 138, BY - 42), (c + s * 112, BY - 12)], 12)
    elif tipo == 'lado':
        _traco(im, [(c - 98, BY + 8), (c - 30, BY + 22), (c + 48, BY + 12), (c + 112, BY - 30)], _fino(22, 0.5))
        _traco(im, _arco((c + 100, BY - 54), (c + 130, BY - 8), 4), _fino(14, 0.5))
        _traco(im, _arco((c - 30, BY + 58), (c + 40, BY + 56), -8), _fino(9))
    elif tipo == 'grin':
        w, h = 178, 104
        cima = _arco((c - w, BY - 58), (c + w, BY - 58), -34)
        baixo = _arco((c + w, BY - 58), (c - w, BY - 58), -h - 22)
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).polygon(_pts(cima + baixo), fill=255)
        f = Image.new('RGBA', im.size, BR)
        for i in range(-3, 4):
            _traco(f, [(c + i * 46, BY - 70), (c + i * 40, BY + 110)], 5, (70, 62, 66, 255))
        _traco(f, _arco((c - w, BY - 44), (c + w, BY - 44), -78), 6, (70, 62, 66, 255))
        im.paste(f, (0, 0), m)
        _traco(im, cima + baixo, 17)
        for s in (-1, 1):
            _traco(im, _arco((c + s * (w + 20), BY - 88), (c + s * (w + 2), BY - 32), -s * 4), _fino(14, 0.5))
    elif tipo == 'gargalhada':
        _aberta(im, 172, 206, sobe=70)
    elif tipo == 'aberta':
        _aberta(im, 122, 138, sobe=34)
    elif tipo == 'meia':
        _aberta(im, 100, 74, lingua=False, sobe=16)
    elif tipo == 'o':
        _oval(im, c, BY + 26, 62, 84, BOCA, 17)
        m = Image.new('L', im.size, 0)
        _d = ImageDraw.Draw(m)
        _d.ellipse(((c - 46) * K, (BY - 42) * K, (c + 46) * K, (BY + 94) * K), fill=255)
        f = Image.new('RGBA', im.size, (0, 0, 0, 0))
        _oval(f, c, BY + 92, 46, 38, LINGUA)
        im.paste(f, (0, 0), Image.composite(f.getchannel('A'), Image.new('L', im.size, 0), m))
    elif tipo == 'medo':
        w = 150
        cima = [(c - w + i * 2 * w / 12, BY - 8 + (13 if i % 2 else -13)) for i in range(13)]
        baixo = [(c + w - i * 2 * w / 12, BY + 74 + (13 if i % 2 else -13)) for i in range(13)]
        ImageDraw.Draw(im).polygon(_pts(cima + baixo), fill=BR)
        _traco(im, [(c - w, BY + 34), (c + w, BY + 34)], 6, (70, 62, 66, 255))
        for i in range(-2, 3):
            _traco(im, [(c + i * 50, BY - 4), (c + i * 50, BY + 70)], 5, (70, 62, 66, 255))
        _traco(im, cima + baixo + [cima[0]], 15)
    elif tipo == 'reta':
        _traco(im, [(c - 66, BY + 12), (c - 18, BY + 4), (c + 18, BY + 8), (c + 66, BY + 10)], _fino(19, 0.45))
        _traco(im, _arco((c - 30, BY + 48), (c + 30, BY + 48), -8), _fino(10))
    elif tipo == 'triste':
        _traco(im, _arco((c - 106, BY + 70), (c + 106, BY + 70), 92), _fino(22, 0.5))
        for s in (-1, 1):
            _traco(im, [(c + s * 120, BY + 84), (c + s * 96, BY + 60)], 11)
    elif tipo == 'brava':
        _traco(im, _arco((c - 142, BY + 58), (c + 142, BY + 58), 74), _fino(28, 0.55))
        for s in (-1, 1):
            _traco(im, [(c + s * 160, BY + 46), (c + s * 124, BY + 72)], 14)
        _traco(im, _arco((c - 44, BY + 52), (c + 44, BY + 52), 14), _fino(13))
    return _fim(im)


if __name__ == '__main__':                                     # folha para conferir sem abrir o Blender
    pares = [('aberto', 'reta'), ('aberto', 'sorriso'), ('confiante', 'lado'), ('feliz', 'grin'), ('gargalhada', 'gargalhada'),
             ('bravo', 'brava'), ('triste', 'triste'), ('arregalado', 'o'), ('medo', 'medo'), ('lado', 'meia'),
             ('fechado', 'sorriso'), ('aberto', 'aberta')]
    f = Image.new('RGB', (6 * 320, 2 * 320), (233, 186, 140))
    for i, (o, b) in enumerate(pares):
        for im in (olhos(o), boca(b)):
            im = im.resize((320, 320), Image.LANCZOS)
            f.paste(im, (i % 6 * 320, i // 6 * 320), im)
    f.save(sys.argv[1])
