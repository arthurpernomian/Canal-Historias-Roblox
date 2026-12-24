"""Variações do perfil 2, o do fundo verde neon [usuário, 24/12/2026: "Faz variações da imagem fundo verde neon"].
Passo 1 (Blender): blender -b --python perfil_neon.py -- QUADROS --lugar estudio --tempos 0.5,1.5,2.5,3.5,4.5,5.5 --res 1600x1600 --amostras 64
Passo 2 (Python com Pillow): python perfil_neon.py --compor QUADROS SAIDA"""
import math
import os
import random
import sys

VARIANTES = [  # nome, cara, gestos, câmera, mira, lente, fundo
    ('n1-anel', 'orgulho', dict(ombro_d=0.1, ombro_e=0.1, abre_d=0.12, abre_e=0.12, tomba=-0.08, vira=0.15), (1.1, -7.0, 4.85), (0, 0, 4.55), 56, 'anel'),
    ('n2-brilhos', 'riso', dict(ombro_e=0.35, abre_e=2.35, ombro_d=0.1, abre_d=0.12, tomba=0.12, vira=-0.1), (-0.9, -7.6, 4.85), (0.25, 0, 4.6), 52, 'brilhos'),
    ('n3-raios', 'travesso', dict(ombro_d=0.15, abre_d=0.45, ombro_e=0.1, abre_e=0.15, tomba=0.12, vira=0.1), (-0.8, -7.0, 4.85), (0.1, 0, 4.6), 56, 'raios'),
    ('n4-hexagono', 'empolgado', dict(ombro_d=0.1, ombro_e=0.1, abre_d=2.7, abre_e=2.7), (0, -8.8, 5.0), (0, 0, 4.9), 46, 'hexagono'),
    ('n5-grade', 'orgulho', dict(ombro_d=0.2, ombro_e=0.2, abre_d=0.1, abre_e=0.1, vira=0.35, tomba=0.06), (2.2, -6.8, 4.9), (0, 0, 4.55), 58, 'grade'),
    ('n6-aureola', 'uau', dict(ombro_d=0.1, ombro_e=0.1, abre_d=0.2, abre_e=0.2, tomba=0.05), (0, -6.6, 4.75), (0, 0, 4.65), 60, 'aureola'),
]
# a série escura sem auréola [usuário, 24/12/2026: "eu quero essa sem a aureola" e "faca essa com as outras 5 expressões"]: o mesmo enquadramento da n6
_POSE6 = dict(ombro_d=0.1, ombro_e=0.1, abre_d=0.2, abre_e=0.2, tomba=0.05)
SERIE2 = [(f'e{i + 1}-{c}', c, _POSE6, (0, -6.6, 4.75), (0, 0, 4.65), 60, 'escuro') for i, c in enumerate(('uau', 'orgulho', 'riso', 'travesso', 'empolgado', 'choque'))]
if os.environ.get('SERIE') == '2' or '--serie2' in sys.argv:
    VARIANTES = SERIE2
NEON, NEON2 = (150, 255, 60), (60, 255, 140)

if '--compor' in sys.argv:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter
    pasta, saida = sys.argv[sys.argv.index('--compor') + 1:][:2]
    os.makedirs(saida, exist_ok=True)

    def base(S):
        f = Image.new('RGB', (S, S))
        px = f.load()
        for y in range(S):
            for x in range(S):
                t = min(1.0, math.hypot(x - S / 2, y - S * 0.45) / (S * 0.75))
                px[x, y] = tuple(int(a + (b - a) * t) for a, b in zip((40, 120, 20), (4, 14, 6)))
        return f

    def luz_neon(S, desenha, cor=NEON, larg=0.012):
        """Desenha uma linha neon: o traço fino e claro e o brilho borrado em volta."""
        m = Image.new('L', (S, S), 0)
        desenha(ImageDraw.Draw(m), int(S * larg))
        glow = Image.new('RGB', (S, S), cor)
        g1 = m.filter(ImageFilter.GaussianBlur(S * 0.02))
        g2 = m.filter(ImageFilter.GaussianBlur(S * 0.006))
        return [(glow, g1), (Image.new('RGB', (S, S), cor), g2), (Image.new('RGB', (S, S), (235, 255, 220)), m.filter(ImageFilter.GaussianBlur(S * 0.0015)))]

    def aplica(f, camadas):
        for cor, m in camadas:
            f = Image.composite(cor, f, m)
        return f

    def brilho(f, cx, cy, r, cor, forca=170):
        S = f.size[0]
        m = Image.new('L', (S, S), 0)
        ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=forca)
        return Image.composite(Image.new('RGB', (S, S), cor), f, m.filter(ImageFilter.GaussianBlur(r * 0.45)))

    for k, (nome, *_r, fundo) in enumerate(VARIANTES):
        kk = Image.open(os.path.join(pasta, f't{k + 0.5:06.2f}.png')).convert('RGBA')
        S = kk.size[0]
        f = brilho(base(S), S * 0.5, S * 0.42, S * 0.42, NEON, 150)
        c = (S * 0.5, S * 0.48)
        if fundo == 'anel':
            f = aplica(f, luz_neon(S, lambda d, w: d.ellipse((S * 0.08, S * 0.06, S * 0.92, S * 0.90), outline=255, width=w)))
        elif fundo == 'brilhos':
            f = aplica(f, luz_neon(S, lambda d, w: d.ellipse((S * 0.08, S * 0.06, S * 0.92, S * 0.90), outline=255, width=w)))
            r = random.Random(7)
            for _ in range(60):
                a, rr = r.uniform(0, 2 * math.pi), r.uniform(S * 0.38, S * 0.5)
                x, y, t = c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), r.uniform(S * 0.003, S * 0.009)
                f = aplica(f, luz_neon(S, lambda d, w, x=x, y=y, t=t: d.ellipse((x - t, y - t, x + t, y + t), fill=255), NEON2))
        elif fundo == 'raios':
            def raio(d, w):
                for i in range(16):
                    a = 2 * math.pi * i / 16 + 0.1
                    d.line((c[0] + S * 0.47 * math.cos(a), c[1] + S * 0.47 * math.sin(a), c[0] + S * 0.75 * math.cos(a), c[1] + S * 0.75 * math.sin(a)), fill=255, width=w)
                d.ellipse((S * 0.10, S * 0.08, S * 0.90, S * 0.88), outline=255, width=w)
                d.ellipse((S * 0.17, S * 0.15, S * 0.83, S * 0.81), outline=255, width=max(2, w // 2))
            f = aplica(f, luz_neon(S, raio))
        elif fundo == 'hexagono':
            pts = [(c[0] + S * 0.43 * math.cos(math.pi / 6 + i * math.pi / 3), c[1] + S * 0.43 * math.sin(math.pi / 6 + i * math.pi / 3)) for i in range(6)]
            f = aplica(f, luz_neon(S, lambda d, w: d.line(pts + [pts[0]], fill=255, width=w, joint='curve')))
        elif fundo == 'grade':
            def grade(d, w):
                hz = S * 0.62
                for i in range(-12, 13):
                    d.line((S / 2 + i * S * 0.02, hz, S / 2 + i * S * 0.16, S), fill=255, width=max(2, w // 2))
                y = hz
                passo = S * 0.012
                while y < S:
                    d.line((0, y, S, y), fill=255, width=max(2, w // 2))
                    passo *= 1.35
                    y += passo
                d.line((0, hz, S, hz), fill=255, width=w)
            f = aplica(f, luz_neon(S, grade))
            f = brilho(f, S * 0.5, S * 0.62, S * 0.3, NEON, 120)
        elif fundo == 'escuro':                                         # o fundo da auréola, sem o anel
            f = Image.new('RGB', (S, S), (3, 10, 5))
            f = brilho(f, S * 0.5, S * 0.33, S * 0.33, (90, 200, 40), 200)
        else:  # auréola
            f = Image.new('RGB', (S, S), (3, 10, 5))
            f = brilho(f, S * 0.5, S * 0.33, S * 0.33, (90, 200, 40), 200)
            f = aplica(f, luz_neon(S, lambda d, w: d.ellipse((S * 0.25, S * 0.06, S * 0.75, S * 0.56), outline=255, width=w), larg=0.016))
        f.paste(kk, (0, 0), kk)
        f.resize((800, 800), Image.LANCZOS).save(os.path.join(saida, f'perfil-{nome}.png'))
    sys.exit(0)

import bpy  # noqa: E402,F401

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '3d', 's04-armario'))
import motor as M  # noqa: E402
from motor import ator, luz, plano  # noqa: E402


def estudio(cena):
    luz('chave', 'AREA', (-6, -10, 9), (0, 0, 4.4), 6, {'dia': (850, (1.0, 0.97, 0.92))})
    luz('recorte', 'AREA', (6, 6, 8), (0, 0, 4.6), 4, {'dia': (1100, (0.6, 1.0, 0.35))}, sombra=False)    # contraluz verde neon
    luz('recorte2', 'AREA', (-6, 6, 8), (0, 0, 4.6), 4, {'dia': (700, (0.4, 1.0, 0.6))}, sombra=False)
    cena.render.film_transparent = True
    cena.render.image_settings.color_mode = 'RGBA'


H = [plano(k, k + 1, 'estudio', [cam] * 2, [mira] * 2, (lente,) * 2, luz=240, nome=nome, entra=False,
           quem={'kromo': ator((0, 0, -0.18), cara=[(0, cara)], gestos=[(0, ges)], olha=[(0, 0, 0)])})
     for k, (nome, cara, ges, cam, mira, lente, _) in enumerate(VARIANTES)]

if __name__ == '__main__':
    M.roda(H, {'estudio': estudio, 'quem': {'kromo': lambda nome: M.B.kromo(nome=nome)}})
