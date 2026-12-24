"""Perfil com degradê verde [usuário, 24/12/2026: "quero o rosto do perfil 1, faz um degrade de verde no fundo e escreve se inscreve em cima" e
"Outra imagem com o rosto do perfil 2 e um degrade verde"; a referência do degradê é verde-claro em cima e verde-escuro embaixo].
Uso (Python com Pillow): python perfil_verde.py KROMO_TRANSPARENTE.png SAIDA.png [--texto "SE INSCREVE"]"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PARADAS = [(0.0, (88, 170, 80)), (0.45, (40, 124, 62)), (0.8, (18, 88, 52)), (1.0, (12, 68, 44))]   # a metade escura do degradê da imagem do usuário [usuário: "a parte mais escura do degrade"]


def cor(t):
    for (a, ca), (b, cb) in zip(PARADAS, PARADAS[1:]):
        if t <= b:
            u = (t - a) / (b - a)
            return tuple(int(ca[k] + (cb[k] - ca[k]) * u) for k in range(3))
    return PARADAS[-1][1]


a = sys.argv[1:]
k = Image.open(a[0]).convert('RGBA')
S = k.size[0]
f = Image.new('RGB', (S, S))
d = ImageDraw.Draw(f)
for y in range(S):
    d.line((0, y, S, y), fill=cor(y / (S - 1)))
f = f.filter(ImageFilter.GaussianBlur(S * 0.003))
sombra = Image.new('RGBA', (S, S), (0, 0, 0, 0))                      # sombra macia atrás do Kromo, para ele soltar do fundo verde
sombra.paste((0, 30, 10, 120), (0, 0), k.split()[3])
sombra = sombra.filter(ImageFilter.GaussianBlur(S * 0.02))
f.paste(sombra, (int(S * 0.012), int(S * 0.018)), sombra)
f.paste(k, (0, 0), k)
f = f.resize((800, 800), Image.LANCZOS)
if '--texto' in a:
    txt = a[a.index('--texto') + 1]
    fonte = ImageFont.truetype(os.path.join(RAIZ, 'ferramentas', 'fontes', 'Montserrat-Black.ttf'), 74)
    dd = ImageDraw.Draw(f)
    w = dd.textlength(txt, font=fonte)
    x, y = (800 - w) / 2, 92                                           # dentro do círculo do perfil
    dd.text((x, y), txt, font=fonte, fill=(255, 255, 255), stroke_width=9, stroke_fill=(10, 50, 25))
f.save(a[1])
