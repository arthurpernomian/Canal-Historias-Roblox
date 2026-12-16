"""Grafismos (motion graphics) por cima dos quadros e a montagem com som nas transições (16/12/2026).

Pedido: "Se precisar vamos desenvolver motions graphics". Poucos e na palavra certa: círculo e seta desenhados à mão na ventilação,
linhas de impacto no "cancelada", na porta, no "Clec" e no grito. A posição de cada coisa vem do `tela.json` da `cena_viva.py`.
Uso (com o Python do Blender): python grafismos.py QUADROS tela.json SAIDA.mp4
"""
import importlib.util
import json
import math
import os
import random
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rostos  # noqa: E402,F401  (acha o PIL)
from PIL import Image, ImageDraw  # noqa: E402

IMPACTOS = [(17.55, 0.75, 'kromo', 'branco'), (20.45, 0.3, None, 'branco'), (22.2, 0.55, 'cadeado', 'amarelo'), (28.45, 0.6, None, 'branco')]   # início, duração, centro, cor
CORES = {'branco': (255, 255, 255), 'amarelo': (255, 214, 40)}
VENT = (11.3, 12.78)


def linhas(d, L, A, cx, cy, forca, cor, semente):
    """Linhas de impacto: riscos finos da borda para o centro, trocando 15 vezes por segundo."""
    r = random.Random(semente)
    R = math.hypot(L, A)
    for i in range(46):
        a = 2 * math.pi * (i + r.uniform(-0.4, 0.4)) / 46
        dentro = R * (0.33 + 0.16 * r.random() + 0.2 * (1 - forca))
        larg = r.uniform(0.004, 0.015) * forca
        p = [(cx + math.cos(a + s) * R * 1.1, cy + math.sin(a + s) * R * 1.1) for s in (-larg, larg)]
        d.polygon(p + [(cx + math.cos(a) * dentro, cy + math.sin(a) * dentro)], fill=(*cor, int(215 * min(1, forca * 1.4))))


def risco(d, pts, ate, larg, cor):
    """Traço de caneta que vai aparecendo, com contorno preto."""
    n = max(2, int(len(pts) * ate))
    for e, c in ((larg * 1.9, (10, 10, 12, 255)), (larg, cor)):
        for a, b in zip(pts[:n], pts[1:n]):
            d.line((*a, *b), fill=c, width=round(e))
        for x, y in pts[:n]:
            d.ellipse((x - e / 2, y - e / 2, x + e / 2, y + e / 2), fill=c)


def seta(d, x, y, L, u, t, meia):
    """Círculo à mão em volta do ponto e uma seta que chega apontando e balança."""
    rx, ry = meia * 1.22, meia * 0.95
    jit = int(t * 8)
    circ = [(x + rx * (1 + 0.03 * math.sin(a * 3 + jit)) * math.cos(a), y + ry * (1 + 0.04 * math.cos(a * 2 + jit)) * math.sin(a))
            for a in (-2.4 + 6.9 * i / 70 for i in range(71))]
    risco(d, circ, min(1, u / 0.28), L * 0.017, (255, 42, 42, 255))
    if t > 0.32:
        b = L * 0.02 * math.sin(t * 13)
        px, py = x - rx * 0.62 - b, y + ry * 1.22 + b
        rabo = [(px - L * 0.26 * (1 - v) ** 1.0 + 0, py + L * 0.34 * (1 - v) - L * 0.05 * math.sin(math.pi * v)) for v in (i / 30 for i in range(31))]
        k = min(1, (t - 0.32) / 0.16)
        risco(d, rabo, k, L * 0.024, (255, 42, 42, 255))
        if k == 1:
            risco(d, [(px - L * 0.13, py + L * 0.02), (px, py), (px + L * 0.005, py + L * 0.14)], 1, L * 0.024, (255, 42, 42, 255))


def desenhar(quadros, tela, saida):
    tl = json.load(open(tela))
    qps = tl['qps']
    os.makedirs(saida, exist_ok=True)
    feitos = 0
    for nome in sorted(a for a in os.listdir(quadros) if a.startswith('q') and a.endswith('.png')):
        f = int(nome[1:-4])
        t = (f - 1) / qps
        onde = tl['quadros'].get(str(f), {})
        imp = [(i, (t - i[0]) / i[1]) for i in IMPACTOS if 0 <= t - i[0] < i[1]]
        vent = VENT[0] <= t < VENT[1] and 'vent' in onde
        if not imp and not vent:
            shutil.copyfile(os.path.join(quadros, nome), os.path.join(saida, nome))
            continue
        im = Image.open(os.path.join(quadros, nome)).convert('RGBA')
        L, A = im.size
        g = Image.new('RGBA', (2 * L, 2 * A), (0, 0, 0, 0))
        d = ImageDraw.Draw(g)
        for (t0, dur, centro, cor), u in imp:
            x, y = onde.get(centro, (0.5, 0.45))[:2]
            linhas(d, 2 * L, 2 * A, 2 * L * x, 2 * A * y, (1 - u) ** 0.7, CORES[cor], int(t * 15))
        if vent:
            x, y = onde['vent'][:2]
            seta(d, 2 * L * x, 2 * A * y, 2 * L, (t - VENT[0]) / (VENT[1] - VENT[0]), t - VENT[0],
                 2 * math.hypot((onde['vent_lado'][0] - x) * L, (onde['vent_lado'][1] - y) * A) if 'vent_lado' in onde else 0.5 * L)
        im = Image.alpha_composite(im, g.resize((L, A), Image.LANCZOS))
        if any(t - i[0] < 1.5 / qps and i[2] for i, _ in imp):                     # um quadro de clarão na batida
            im = Image.blend(im, Image.new('RGBA', im.size, (255, 255, 255, 255)), 0.45)
        im.convert('RGB').save(os.path.join(saida, nome), compress_level=2)
        feitos += 1
    print('grafismos em', feitos, 'quadros')
    return qps, tl['planos']


def sopros(wav, planos):
    """Um sopro de ar em cada troca de plano, feito aqui (ruído filtrado), bem abaixo da voz."""
    import wave
    import numpy as np
    w = wave.open(wav)
    par = w.getparams()
    a = np.frombuffer(w.readframes(par.nframes), np.int16).astype(np.float32).reshape(-1, 2) / 32768
    w.close()
    sr, rng = par.framerate, np.random.default_rng(3)
    n = int(0.36 * sr)
    u = np.arange(n) / n
    for k, t in enumerate(planos[1:]):
        r, y, b = rng.standard_normal(n), np.zeros(n), np.zeros(2)
        fc = 500 + 2600 * np.sin(np.pi * u) ** 2
        for i in range(n):                                                         # passa-faixa que sobe e desce: o "vuush"
            g = 2 * math.sin(math.pi * fc[i] / sr)
            b[0] += g * b[1]
            b[1] += g * (r[i] - b[0] - 0.7 * b[1])
            y[i] = b[1]
        y = y / np.abs(y).max() * np.sin(np.pi * u ** 0.8) ** 2 * 0.085
        pan = 0.35 + 0.3 * u if k % 2 else 0.65 - 0.3 * u
        i0 = int((t - 0.16) * sr)
        fim = min(len(a), i0 + n)
        a[i0:fim] += np.stack([y * (1 - pan) * 2, y * pan * 2], 1)[:fim - i0]
    a = np.clip(a, -0.97, 0.97)
    w = wave.open(wav, 'wb')
    w.setparams(par)
    w.writeframes((a * 32767).astype(np.int16).tobytes())
    w.close()


if __name__ == '__main__':
    quadros, tela, saida = sys.argv[1:4]
    pasta = os.path.abspath(quadros).rstrip('\\/') + '-grafismos'
    qps, planos = desenhar(quadros, tela, pasta)
    base = os.path.join(AQUI, '..', '2026-12-15-bonecos-blender', 'montar.py')
    codigo = open(base, encoding='utf-8').read().replace('    sys.exit(m.main())', '    globals()["ANTES"](m)\n    sys.exit(m.main())')

    def antes(m):
        audio = m.audio
        m.audio = lambda s: (audio(s), sopros(s, planos))
        leg = m.legenda_ass

        def legenda(arq, larg, alt):                                               # o CLEC! sobe, para o cadeado aparecer
            leg(arq, larg, alt)
            txt = open(arq, encoding='utf-8').read()
            p = f'\\pos({larg // 2},{round(alt * 0.45)})'
            assert p in txt
            open(arq, 'w', encoding='utf-8').write(txt.replace(p, f'\\pos({larg // 2},{round(alt * 0.27)})'))
        m.legenda_ass = legenda
    sys.argv = [base, pasta, saida, '--qps', str(qps)]
    exec(compile(codigo, base, 'exec'), {'__name__': '__main__', '__file__': os.path.abspath(base), 'ANTES': antes})
