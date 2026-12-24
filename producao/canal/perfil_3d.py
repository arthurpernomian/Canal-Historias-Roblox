"""Foto de perfil do canal com o Kromo 3D [usuário, 24/12/2026: "crie uma foto de perfil para o nosso canal. quero uma identica a que já temos, mas com o
novo modelo 3D do kromo"]. A atual: o Kromo do peito para cima, sorrindo, acenando com a mão esquerda erguida ao lado do rosto, num fundo de raios
verde-limão, amarelo, laranja e vermelho.

Passo 1 (Blender, o Kromo com fundo transparente): blender -b --python perfil_3d.py -- QUADROS --lugar estudio --tempos 0.5,1.5,2.5,3.5,4.5,5.5 --res 1600x1600 --amostras 64
Passo 2 (Python com Pillow, os fundos e o 800x800): python perfil_3d.py --compor QUADROS SAIDA
"""
import math
import os
import sys

# as 6 opções [usuário, 24/12/2026: "crie mais 5 fotos de perfil para eu comparar. não precisa usar essa atual do perfil como referencia"]
VARIANTES = [  # nome, cara, gestos, câmera, mira, lente, fundo (braços erguidos vão para o lado: abre; para a frente tapavam o rosto)
    ('1-raios', 'riso', dict(ombro_e=0.35, abre_e=2.35, ombro_d=0.1, abre_d=0.12, tomba=0.12, vira=-0.1), (-0.9, -7.6, 4.85), (0.25, 0, 4.6), 52, 'raios'),
    ('2-neon', 'orgulho', dict(ombro_d=0.1, ombro_e=0.1, abre_d=0.12, abre_e=0.12, tomba=-0.08, vira=0.15), (1.1, -7.0, 4.85), (0, 0, 4.55), 56, 'neon'),
    ('3-piscada', 'travesso', dict(ombro_d=0.15, abre_d=0.45, ombro_e=0.1, abre_e=0.15, tomba=0.12, vira=0.1), (-0.8, -7.0, 4.85), (0.1, 0, 4.6), 56, 'estrelas'),
    ('4-susto', 'choque', dict(ombro_d=0.55, ombro_e=0.55, abre_d=2.15, abre_e=2.15, tronco=0.08), (0.3, -8.2, 4.8), (0, 0, 4.7), 50, 'terror'),
    ('5-confiante', 'orgulho', dict(ombro_d=0.2, ombro_e=0.2, abre_d=0.1, abre_e=0.1, vira=0.35, tomba=0.06), (2.2, -6.8, 4.9), (0, 0, 4.55), 58, 'por_do_sol'),
    ('6-empolgado', 'empolgado', dict(ombro_d=0.1, ombro_e=0.1, abre_d=2.7, abre_e=2.7), (0, -8.8, 5.0), (0, 0, 4.9), 46, 'quadrinho'),
]

if '--compor' in sys.argv:
    from PIL import Image, ImageDraw, ImageFilter
    pasta, saida = sys.argv[sys.argv.index('--compor') + 1:][:2]
    os.makedirs(saida, exist_ok=True)

    def raios(S, cx, cy, cores, n=44):
        f = Image.new('RGB', (S, S), cores[0])
        d = ImageDraw.Draw(f)
        for i in range(n):
            a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
            d.polygon([(cx, cy), (cx + 3 * S * math.cos(a0), cy + 3 * S * math.sin(a0)), (cx + 3 * S * math.cos(a1), cy + 3 * S * math.sin(a1))], fill=cores[i % len(cores)])
        return f.filter(ImageFilter.GaussianBlur(S * 0.004))

    def degrade(S, c0, c1, radial=True):
        f = Image.new('RGB', (S, S))
        px = f.load()
        for y in range(S):
            for x in range(0, S, 1):
                t = min(1.0, math.hypot(x - S / 2, y - S * 0.45) / (S * 0.75)) if radial else y / S
                px[x, y] = tuple(int(c0[k] + (c1[k] - c0[k]) * t) for k in range(3))
        return f

    def brilho(f, cx, cy, r, cor, forca=150):
        S = f.size[0]
        m = Image.new('L', (S, S), 0)
        ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=forca)
        return Image.composite(Image.new('RGB', (S, S), cor), f, m.filter(ImageFilter.GaussianBlur(r * 0.45)))

    import random
    for k, (nome, *_r, fundo) in enumerate(VARIANTES):
        arq = os.path.join(pasta, f't{k + 0.5:06.2f}.png')
        kk = Image.open(arq).convert('RGBA')
        S = kk.size[0]
        if fundo == 'raios':
            f = brilho(raios(S, S * 0.62, S * 0.40, [(150, 230, 20), (255, 236, 60), (110, 200, 30), (255, 150, 40), (190, 245, 70), (240, 70, 60), (255, 220, 40), (90, 180, 30), (255, 110, 150), (200, 250, 90)]), S * 0.55, S * 0.4, S * 0.35, (255, 255, 230))
        elif fundo == 'neon':
            f = degrade(S, (40, 120, 20), (4, 14, 6))
            f = brilho(f, S * 0.5, S * 0.42, S * 0.42, (150, 255, 60), 170)
            d = ImageDraw.Draw(f)
            d.ellipse((S * 0.08, S * 0.06, S * 0.92, S * 0.90), outline=(170, 255, 80), width=int(S * 0.012))
            f = f.filter(ImageFilter.GaussianBlur(S * 0.002))
        elif fundo == 'estrelas':
            f = degrade(S, (90, 60, 200), (20, 10, 60))
            d = ImageDraw.Draw(f)
            r = random.Random(3)
            for _ in range(140):
                x, y, t = r.uniform(0, S), r.uniform(0, S), r.uniform(1, S * 0.006)
                d.ellipse((x - t, y - t, x + t, y + t), fill=(255, 255, r.randint(200, 255)))
            f = brilho(f, S * 0.5, S * 0.45, S * 0.35, (160, 120, 255), 140)
        elif fundo == 'terror':
            f = degrade(S, (20, 60, 70), (2, 6, 10))
            m = Image.new('L', (S, S), 0)
            dm = ImageDraw.Draw(m)
            r = random.Random(5)
            for _ in range(30):
                x, y, rr = r.uniform(0, S), r.uniform(S * 0.5, S), r.uniform(S * 0.1, S * 0.3)
                dm.ellipse((x - rr, y - rr * 0.4, x + rr, y + rr * 0.4), fill=r.randint(40, 90))
            f = Image.composite(Image.new('RGB', (S, S), (120, 170, 170)), f, m.filter(ImageFilter.GaussianBlur(S * 0.05)))
            d = ImageDraw.Draw(f)
            for x in (S * 0.14, S * 0.86):                                     # dois olhos brilhando na névoa
                for dx in (-S * 0.018, S * 0.018):
                    d.ellipse((x + dx - S * 0.010, S * 0.22 - S * 0.010, x + dx + S * 0.010, S * 0.22 + S * 0.010), fill=(220, 240, 255))
        elif fundo == 'por_do_sol':
            f = degrade(S, (255, 170, 60), (170, 40, 90), radial=False)
            f = brilho(f, S * 0.30, S * 0.55, S * 0.28, (255, 240, 170), 200)
        else:  # quadrinho
            f = raios(S, S * 0.5, S * 0.45, [(255, 214, 0), (255, 180, 0)], 36)
            d = ImageDraw.Draw(f)
            for y in range(0, S, int(S * 0.025)):
                for x in range(0, S, int(S * 0.025)):
                    rr = S * 0.006 * (math.hypot(x - S / 2, y - S * 0.45) / S)
                    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(230, 120, 0))
        f.paste(kk, (0, 0), kk)
        f.resize((800, 800), Image.LANCZOS).save(os.path.join(saida, f'perfil-{nome}.png'))
    sys.exit(0)

import bpy  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '3d', 's04-armario'))
import motor as M  # noqa: E402
from motor import ator, luz, plano  # noqa: E402


def estudio(cena):
    luz('chave', 'AREA', (-6, -10, 9), (0, 0, 4.4), 6, {'dia': (900, (1.0, 0.95, 0.88))})
    luz('recorte', 'AREA', (6, 6, 8), (0, 0, 4.6), 4, {'dia': (700, (0.85, 1.0, 0.7))}, sombra=False)
    cena.render.film_transparent = True
    cena.render.image_settings.color_mode = 'RGBA'


H = [plano(k, k + 1, 'estudio', [cam] * 2, [mira] * 2, (lente,) * 2, luz=260, nome=nome, entra=False,
           quem={'kromo': ator((0, 0, -0.18), cara=[(0, cara)], gestos=[(0, ges)], olha=[(0, 0, 0)])})
     for k, (nome, cara, ges, cam, mira, lente, _) in enumerate(VARIANTES)]

if __name__ == '__main__':
    M.roda(H, {'estudio': estudio, 'quem': {'kromo': lambda nome: M.B.kromo(nome=nome)}})
