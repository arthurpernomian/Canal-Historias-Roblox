"""O rosto da criatura do S15 sobre o modelo "Ghost Woman A-Pose" (fluxium3d, CC BY 4.0).

Referência do usuário (22/12/2026, "Quero um rosto assim. O cabelo bem detalhado e descabelado"): olhos pretos e fundos, buracos escuros com um
brilho fraco; boca aberta para baixo, comprida, com muitos dentes finos em cima e embaixo; bochechas fundas; pele pálida.
Desenho em 1000 x 1000 no enquadramento da foto de frente sem perspectiva (x de -0,11 a 0,11; z de 0,66 a 0,88 do modelo).
BOCA (centro e raios, em pixels) é usada também para afundar a malha da boca.
Uso (Python com Pillow): python rosto_ghost.py SAIDA.png
"""
import math
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

S = 2                                   # desenha no dobro e reduz (borda macia)
OLHOS = ((352, 380), (650, 394))
BOCA = (500, 770, 118, 150)             # centro x, y; meia largura; meia altura
rnd = random.Random(15)


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def _borrado(im, desenho, raio):
    c = Image.new('RGBA', im.size, (0, 0, 0, 0))
    desenho(ImageDraw.Draw(c))
    return Image.alpha_composite(im, c.filter(ImageFilter.GaussianBlur(raio * S)))


def _forma_boca(n=60):
    cx, cy, rx, ry = BOCA
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = math.cos(a), math.sin(a)
        larg = rx * (1 - 0.30 * max(0, y))                        # mais estreita embaixo, como um grito
        pts.append((cx + larg * x, cy + ry * y + (-18 * (1 - abs(x)) if y < 0 else 0)))
    return pts


def rosto(saida):
    W = 1000 * S
    im = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    # bochechas fundas e olheiras de buraco
    im = _borrado(im, lambda d: [d.ellipse(P([(x - 115, y - 95), (x + 115, y + 110)]), fill=(8, 8, 10, 235)) for x, y in OLHOS], 26)
    im = _borrado(im, lambda d: [d.ellipse(P([(x - 70, 560), (x + 70, 760)]), fill=(20, 26, 22, 120)) for x in (285, 715)], 34)
    im = _borrado(im, lambda d: [d.ellipse(P([(x - 70, y - 58), (x + 70, y + 64)]), fill=(2, 2, 3, 255)) for x, y in OLHOS], 10)
    # o olho: bola preta molhada, um brilho fraco e frio
    for x, y in OLHOS:
        im = _borrado(im, lambda d, x=x, y=y: d.ellipse(P([(x - 40, y - 34), (x + 40, y + 38)]), fill=(14, 16, 18, 255)), 3)
        im = _borrado(im, lambda d, x=x, y=y: d.ellipse(P([(x - 16, y - 18), (x - 2, y - 6)]), fill=(200, 215, 210, 200)), 1.5)
        im = _borrado(im, lambda d, x=x, y=y: d.ellipse(P([(x + 12, y + 10), (x + 20, y + 18)]), fill=(150, 165, 160, 120)), 1.5)
    # a boca aberta: fundo escuro, gengiva, muitos dentes finos e compridos
    forma = _forma_boca()
    cx, cy, rx, ry = BOCA
    boca = Image.new('RGBA', im.size, (10, 2, 4, 255))
    d = ImageDraw.Draw(boca)
    for k in range(10):                                               # mais claro na borda, preto no fundo
        f = 1 - k / 10
        c = (int(70 * f), int(16 * f), int(20 * f), 255)
        d.ellipse(P([(cx - rx * f, cy - ry * f), (cx + rx * f, cy + ry * f)]), fill=c)
    for fila, (y0, sinal, n, comp) in enumerate(((cy - ry + 8, 1, 17, 0.42), (cy + ry - 10, -1, 14, 0.34))):
        for i in range(n):
            u = (i + 0.5) / n
            a = math.pi * (1 + u) if sinal > 0 else math.pi * (1 - u)
            larg = rx * (1 - 0.30 * max(0, math.sin(a)))
            bx = cx + larg * 0.97 * math.cos(a)
            by = cy + ry * 0.97 * math.sin(a) + (-18 * (1 - abs(math.cos(a))) if math.sin(a) < 0 else 0)
            meio = 1 - abs(u - 0.5) * 2
            alt = ry * comp * (0.45 + 0.75 * meio) * rnd.uniform(0.7, 1.25)
            w = rnd.uniform(5, 9)
            ponta = (bx + rnd.uniform(-4, 4) + (cx - bx) * 0.12, by + sinal * alt)
            c = int(222 - 80 * (1 - meio) ** 1.4 + rnd.uniform(-12, 8))
            d.polygon(P([(bx - w, by - sinal * 4), (bx + w, by - sinal * 4), ponta]), fill=(c, c - 4, c - 26, 255))
            d.line(P([(bx - w * 0.6, by), ponta]), fill=(min(255, c + 25), min(255, c + 22), c, 255), width=max(1, S))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon(P(forma), fill=255)
    boca = boca.filter(ImageFilter.GaussianBlur(0.7 * S))
    boca.putalpha(m.filter(ImageFilter.GaussianBlur(1.5 * S)))
    im = _borrado(im, lambda d: d.polygon(P([(x + (x - cx) * 0.12, y + (y - cy) * 0.12) for x, y in forma]), fill=(30, 14, 18, 200)), 9)   # lábio escuro em volta
    im = Image.alpha_composite(im, boca)
    # riscos escuros descendo dos olhos (não é sangue)
    def riscos(d):
        for x, y in OLHOS:
            for k in range(4):
                x0 = x - 40 + 27 * k + rnd.uniform(-6, 6)
                d.line(P([(x0, y + 50), (x0 + rnd.uniform(-6, 6), y + 120), (x0 + rnd.uniform(-9, 9), y + 170 + 50 * rnd.random())]), fill=(16, 14, 16, 120), width=4 * S, joint='curve')
    im = _borrado(im, riscos, 4)
    im = im.resize((1000, 1000), Image.LANCZOS)
    ru = Image.effect_noise((1000, 1000), 18).convert('L')                       # granulado da textura do modelo
    rgb = Image.merge('RGB', [Image.blend(c, ru, 0.05) for c in im.convert('RGB').split()])
    rgb.putalpha(im.getchannel('A'))
    rgb.save(saida)


if __name__ == '__main__':
    rosto(sys.argv[1])
