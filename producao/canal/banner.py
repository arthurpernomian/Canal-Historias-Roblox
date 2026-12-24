"""Banner do canal, 2560x1440 com o texto dentro da área segura do YouTube (1546x423 no meio) [usuário, 24/12/2026: "crie um banner simples escrito
kromoverso. mande tres testes" e "eu quero um quarto teste usando as letras do roblox"].
Uso (Python com Pillow): python banner.py SAIDA_PASTA [--kromo KROMO_TRANSPARENTE.png] [--letras3d LETRAS_TRANSPARENTES.png]"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FONTES = os.path.join(RAIZ, 'ferramentas', 'fontes')
W, H = 2560, 1440
SEG = (W // 2 - 773, H // 2 - 211, W // 2 + 773, H // 2 + 211)        # a área segura (aparece em todo aparelho)
PARADAS = [(0.0, (88, 170, 80)), (0.45, (40, 124, 62)), (0.8, (18, 88, 52)), (1.0, (12, 68, 44))]   # o verde escuro dos perfis


def degrade():
    f = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(f)
    for y in range(H):
        t = y / (H - 1)
        for (a, ca), (b, cb) in zip(PARADAS, PARADAS[1:]):
            if t <= b:
                u = (t - a) / (b - a)
                d.line((0, y, W, y), fill=tuple(int(ca[k] + (cb[k] - ca[k]) * u) for k in range(3)))
                break
    return f


def texto(f, txt, fonte, tam, cx, cy, cor=(255, 255, 255), borda=(10, 50, 25), bw=16, sombra=True):
    ft = ImageFont.truetype(os.path.join(FONTES, fonte), tam)
    d = ImageDraw.Draw(f)
    w = d.textlength(txt, font=ft)
    bb = d.textbbox((0, 0), txt, font=ft)
    x, y = cx - w / 2, cy - (bb[1] + bb[3]) / 2
    if sombra:
        s = Image.new('RGBA', f.size, (0, 0, 0, 0))
        ImageDraw.Draw(s).text((x + 14, y + 18), txt, font=ft, fill=(0, 20, 8, 150), stroke_width=bw, stroke_fill=(0, 20, 8, 150))
        f.paste(s.filter(ImageFilter.GaussianBlur(10)), (0, 0), s.filter(ImageFilter.GaussianBlur(10)))
    d.text((x, y), txt, font=ft, fill=cor, stroke_width=bw, stroke_fill=borda)
    return f


def neon(f, txt, fonte, tam, cx, cy):
    ft = ImageFont.truetype(os.path.join(FONTES, fonte), tam)
    m = Image.new('L', f.size, 0)
    d = ImageDraw.Draw(m)
    w = d.textlength(txt, font=ft)
    bb = d.textbbox((0, 0), txt, font=ft)
    d.text((cx - w / 2, cy - (bb[1] + bb[3]) / 2), txt, font=ft, fill=255)
    for raio, cor in ((40, (90, 255, 40)), (14, (150, 255, 70)), (0, (235, 255, 220))):
        mm = m.filter(ImageFilter.GaussianBlur(raio)) if raio else m
        f = Image.composite(Image.new('RGB', f.size, cor), f, mm)
    return f


def brilho(f, cx, cy, r, cor, forca=170):
    m = Image.new('L', f.size, 0)
    ImageDraw.Draw(m).ellipse((cx - r, cy - r * 0.55, cx + r, cy + r * 0.55), fill=forca)
    return Image.composite(Image.new('RGB', f.size, cor), f, m.filter(ImageFilter.GaussianBlur(r * 0.4)))


a = sys.argv[1:]
saida = a[0]
os.makedirs(saida, exist_ok=True)
cx, cy = W // 2, H // 2
# teste 1: verde escuro, letras brancas grossas com contorno
f = brilho(degrade(), cx, cy, 900, (120, 210, 90), 110)
texto(f, 'KROMOVERSO', 'Montserrat-Black.ttf', 175, cx, cy).save(os.path.join(saida, 'banner-1-verde.png'))
# teste 2: fundo escuro com as letras em neon verde
f = brilho(Image.new('RGB', (W, H), (3, 10, 5)), cx, cy, 1000, (40, 110, 30), 150)
neon(f, 'KROMOVERSO', 'LuckiestGuy-Regular.ttf', 215, cx, cy).save(os.path.join(saida, 'banner-2-neon.png'))
# teste 3: o Kromo do lado do nome
f = brilho(degrade(), cx, cy, 900, (120, 210, 90), 110)
if '--kromo' in a:
    k = Image.open(a[a.index('--kromo') + 1]).convert('RGBA')
    bb = k.getbbox()
    k = k.crop((bb[0], bb[1], bb[2], k.size[1]))                     # o corpo vai até a borda de baixo do banner, sem corte no meio
    alt = 560
    k = k.resize((int(k.size[0] * alt / k.size[1]), alt), Image.LANCZOS)
    al = k.split()[3]                                                  # some aos poucos embaixo (o quadro do render cortava as pernas)
    fade = Image.linear_gradient('L').resize(k.size)
    fade = fade.point(lambda v: 255 if v < 150 else max(0, int(255 - (v - 150) * 255 / 105)))
    k.putalpha(Image.composite(al, Image.new('L', k.size, 0), fade))
    f.paste(k, (W // 2 + 773 - k.size[0], cy - 225), k)                              # a cabeça dentro da faixa que aparece em todo aparelho
texto(f, 'KROMOVERSO', 'LuckiestGuy-Regular.ttf', 124, cx - 350, cy + 10, cor=(190, 255, 90)).save(os.path.join(saida, 'banner-3-kromo.png'))
# teste 4: letras de blocos em 3D (feitas no Blender por banner_letras.py)
if '--letras3d' in a:
    f = brilho(degrade(), cx, cy, 900, (120, 210, 90), 120)
    l = Image.open(a[a.index('--letras3d') + 1]).convert('RGBA')
    s = l.copy()
    s.paste((0, 20, 8, 140), (0, 0), l.split()[3])
    s = s.filter(ImageFilter.GaussianBlur(14))
    f.paste(s, (16, 22), s)
    f.paste(l, (0, 0), l)
    f.save(os.path.join(saida, 'banner-4-blocos.png'))
