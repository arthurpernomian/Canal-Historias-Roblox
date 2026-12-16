"""Monta o Short S04 em 3D: grafismos, legenda, contador de horas, voz com a Ana, música por trecho, efeitos e o sopro das transições.

Uso (Python do kromo3d-venv): python montar.py QUADROS SAIDA.mp4 [--de 0] [--ate 48.2] [--qps 30]
QUADROS tem os q00001.png da história inteira (o número é o tempo na narração). Faltando quadro, repete o anterior e avisa.
"""
import argparse
import importlib.util
import json
import math
import os
import random
import re
import subprocess
import sys
import types

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
NARRS = os.path.join(RAIZ, 'roteiros', 's04-preso-no-armario', 'narracao')
NARR = os.path.join(NARRS, '02-ana')                                 # main() troca pela gravação de --voz
PUM = 12.55
SR = 48000


def carrega(nome, arq):
    s = importlib.util.spec_from_file_location(nome, arq)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


sys.modules.setdefault('cv2', types.SimpleNamespace())
MR = carrega('montar_r6', os.path.join(RAIZ, 'producao', 'testes', '2026-12-15-kromo-r6', 'montar.py'))
PAL = json.load(open(os.path.join(NARR, 'palavras.json'), encoding='utf-8'))['palavras']

# ---------------------------------------------------------------- o que entra por cima (segundos da narração)

PLANOS = [0.0, 1.85, 3.25, 5.05, 8.0, 10.4, 13.55, 16.25, 18.35, 20.5, 23.35, 24.4, 26.0, 28.05, 31.05, 34.45, 35.65, 37.45, 39.65, 41.0, 42.55, 44.0, 45.7]
IMPACTOS = [(8.85, 0.45, 'branco'), (12.75, 0.6, 'verde'), (15.05, 0.5, 'branco'), (23.4, 0.45, 'branco'), (33.75, 0.4, 'branco'), (38.0, 0.6, 'amarelo'), (43.2, 0.4, 'branco'), (65.77, 0.5, 'branco'), (76.67, 0.4, 'branco'), (88.65, 0.5, 'amarelo'), (92.75, 0.5, 'branco'), (101.4, 0.4, 'branco'), (105.45, 0.45, 'amarelo'), (132.4, 0.6, 'amarelo'), (141.05, 0.5, 'branco'),
            (148.8, 0.5, 'amarelo'), (151.1, 0.6, 'branco'), (154.6, 0.6, 'verde'), (174.15, 0.5, 'branco'), (178.4, 0.5, 'amarelo'), (183.1, 0.5, 'amarelo'), (208.8, 0.6, 'verde'), (212.45, 0.5, 'amarelo')]
CORES = {'branco': (255, 255, 255), 'amarelo': (255, 214, 40), 'verde': (190, 240, 70)}
CORACOES = [(0.5, 2.9), (26.6, 28.0), (124.8, 126.0), (137.6, 140.0), (168.4, 170.0), (210.3, 212.2)]                                            # de quando a quando sobem corações
_B, _V, _R = '&H00FFFFFF', '&H0040E05A', '&H002A2AFF'
CONTADOR = [(0.35, 3.2, '24 h', _R), (83.3, 90.1, '1 h', _B), (90.2, 97.2, '3 h', _B), (97.3, 113.6, '10 h', _R), (113.8, 123.4, '15 h', _B), (123.6, 128.9, '20 h', _B), (129.1, 152.5, '23 h', _B), (152.7, 160.3, '24 h', _V)]                         # início, fim, texto, cor (ASS: azul-verde-vermelho)
GRANDES = [(12.86, 0.75, 'PUM!', '&H0032D25A'), (88.65, 0.6, 'TÓIN!', '&H00288CFF'), (151.1, 0.7, 'BAM!', '&H0028D6FF')]                        # palavra grande, em cima da batida
CHAVE = {'ARMÁRIO': 'amarelo', 'CRUSH': 'vermelho', 'TROLAGEM': 'amarelo', 'ANA': 'ciano', 'MURO': 'laranja', 'TROLA': 'amarelo', 'PUM': 'verde', 'BAIXO': 'vermelho', 'MARCENEIRO': 'laranja', 'PLACAR': 'amarelo',
         'PRA': None, 'LEGAL': 'ciano', 'NUNCA': 'vermelho', 'PULOU': 'amarelo', 'TRÉGUA': 'verde', 'MAIOR': 'vermelho', 'BALÕES': 'vermelho', 'CINCO': 'amarelo', 'CARA': 'amarelo'}

MUSICAS = {'travessa': ('https://incompetech.com/music/royalty-free/mp3-royaltyfree/Monkeys%20Spinning%20Monkeys.mp3', 'monkeys.mp3'), 'doce': ('https://incompetech.com/music/royalty-free/mp3-royaltyfree/Wholesome.mp3', 'wholesome.mp3'),
           'curiosa': MR.MUSICA}
TRILHA = [(0.0, 24.4, 'travessa', -19), (25.3, 31.0, 'doce', -19), (31.1, 65.75, 'curiosa', -19), (66.4, 76.3, 'curiosa', -23), (76.35, 90.1, 'travessa', -19), (90.2, 104.9, 'curiosa', -20), (105.4, 120.9, 'travessa', -19), (121.6, 128.9, 'doce', -18),
          (129.1, 133.0, 'curiosa', -19), (134.3, 143.2, 'doce', -18), (144.0, 160.2, 'travessa', -18), (160.4, 170.0, 'doce', -18), (170.2, 200.5, 'travessa', -18), (200.7, 212.2, 'doce', -19), (212.3, 223.9, 'travessa', -19)]      # início, fim, música, dB

# (tempo, efeito do producao/efeitos.json, dB, duração máxima, semitons)
EFEITOS = [(0.25, 'portão rangendo', -15, 1.0, 2), (2.75, 'interruptor', -8, 0.4, -5), (15.0, 'rangido', -14, 0.9, 0), (23.45, 'risada', -16, 0.9, 3), (33.75, 'papel caindo', -12, 0.5, -4),
           (40.1, 'balão estourando', -16, 0.5, 5), (42.6, 'tique-taque', -10, 1.3, 0), (43.6, 'sinal da escola', -17, 0.9, 0), (47.1, 'risada da turma', -19, 1.0, 2),
           (84.65, 'portão rangendo', -15, 0.8, -2), (66.9, 'chaves balançando', -14, 0.9, 0), (68.6, 'porta batendo', -9, 0.7, 0), (70.42, 'interruptor', -5, 0.4, -5), (72.95, 'bip da mochila', -14, 1.2, 0), (155.9, 'brilho no dente', -14, 0.7, 0), (99.9, 'interruptor', -8, 0.3, -9), (100.5, 'interruptor', -8, 0.3, -9), (101.4, 'interruptor', -6, 0.3, -9), (112.4, 'risada', -15, 0.9, 4),
           (117.0, 'tique-taque', -13, 0.8, 0), (135.3, 'papel caindo', -12, 0.4, 0), (136.5, 'papel caindo', -12, 0.4, 2), (146.7, 'interruptor', -8, 0.3, 3), (147.6, 'interruptor', -8, 0.3, 5), (148.8, 'interruptor', -7, 0.3, 7),
           (190.2, 'sinal da escola', -15, 1.1, 0), (186.4, 'balão estourando', -15, 0.4, 3), (188.2, 'balão estourando', -15, 0.4, 6), (192.4, 'risada da turma', -19, 1.0, 0), (201.4, 'risada da turma', -18, 1.2, 2)]
PANCADAS = [(88.65, 0.5), (105.45, 0.45), (106.0, 0.3), (151.1, 1.0), (174.0, 0.25), (68.62, 0.6)]          # (tempo, força): bola na cabeça, Turbinho na porta, porta caindo


# ---------------------------------------------------------------- sons feitos aqui

def pum(dur=0.62):
    """O som da campainha trocada: um zumbido grave que escorrega, com o volume tremendo."""
    t = np.arange(int(dur * SR)) / SR
    f = 105 - 45 * t / dur + 9 * np.sin(2 * np.pi * 17 * t)
    fase = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * fase + k) / k ** 0.8 for k in range(1, 12)) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * (23 + 8 * t) * t)))
    y = np.convolve(y, np.ones(9) / 9, 'same')
    e = np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.12)
    return y / np.abs(y).max() * e * 0.5


def pancada(f):
    """Baque grave e curto."""
    t = np.arange(int(0.5 * SR)) / SR
    r = np.random.default_rng(5).standard_normal(len(t))
    y = np.sin(2 * np.pi * (52 * t + 4.5 * (1 - np.exp(-t * 28)))) * np.exp(-t * 11) + 0.5 * np.convolve(r, np.ones(14) / 14, 'same') * np.exp(-t * 45)
    return y / np.abs(y).max() * 0.55 * f


def sopro(k):
    rng = np.random.default_rng(k)
    n = int(0.36 * SR)
    u = np.arange(n) / n
    r, y, b = rng.standard_normal(n), np.zeros(n), [0.0, 0.0]
    fc = 500 + 2600 * np.sin(np.pi * u) ** 2
    for i in range(n):
        g = 2 * math.sin(math.pi * fc[i] / SR)
        b[0] += g * b[1]
        b[1] += g * (r[i] - b[0] - 0.7 * b[1])
        y[i] = b[1]
    return y / np.abs(y).max() * np.sin(np.pi * u ** 0.8) ** 2 * 0.085


def le(arq, *extra):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, *extra, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


def audio(saida, de, ate):
    n = int((ate - de) * SR)
    mix = np.zeros((n, 2), np.float32)

    def poe(y, t, ganho=1.0):
        if y.ndim == 1:
            y = np.stack([y, y], 1)
        i = int((t - de) * SR)
        a, b = max(0, -i), min(len(y), n - i)
        if b > a:
            mix[i + a:i + b] += y[a:b] * ganho
    poe(le(os.path.join(NARR, 'narracao.mp3')), 0.0)
    ef = json.load(open(os.path.join(RAIZ, 'producao', 'efeitos.json'), encoding='utf-8'))['efeitos']
    for t0, t1, nome, db in TRILHA:
        if t1 <= de or t0 >= ate:
            continue
        y = le(MR.baixar(*MUSICAS[nome]))
        y = np.tile(y, (int((t1 - t0) * SR / len(y)) + 1, 1))[:int((t1 - t0) * SR)]
        e = np.minimum(1, np.arange(len(y)) / (0.4 * SR)) * np.minimum(1, np.arange(len(y))[::-1] / (0.35 * SR))
        poe(y * e[:, None].astype(np.float32), t0, 10 ** (db / 20))
    for t, nome, db, dmax, semi in EFEITOS:
        if not de <= t < ate:
            continue
        e = ef[nome]
        tom = f'aresample={SR},asetrate={SR}*{2 ** (semi / 12):.4f},aresample={SR},' if semi else ''
        poe(le(MR.baixar(e['url'], f'sfx-{e["id"]}.mp3'), '-af', f'{tom}atrim=0:{dmax},afade=t=out:st={max(0, dmax - 0.12):.2f}:d=0.12'), t, 10 ** (db / 20))
    if de <= PUM < ate:
        poe(pum(), PUM)
    for t, f in PANCADAS:
        if de <= t < ate:
            poe(pancada(f), t)
    for k, t in enumerate(PLANOS[1:]):
        if de <= t < ate:
            poe(sopro(k), t - 0.16)
    bruto = saida + '.bruto.wav'
    sf.write(bruto, np.clip(mix, -1, 1), SR)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', bruto, '-af', 'loudnorm=I=-12:TP=-1.0:LRA=9', '-ar', str(SR), saida], check=True)


# ---------------------------------------------------------------- imagem

def coracao(d, x, y, r, cor):
    pts = [(x + r * 0.062 * 16 * math.sin(a) ** 3, y - r * 0.062 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in (2 * math.pi * i / 40 for i in range(40))]
    d.polygon(pts, fill=cor)
    d.line(pts + pts[:2], fill=(20, 10, 12, cor[3]), width=max(2, int(r * 0.13)), joint='curve')


def grafismo(im, t):
    """Linhas de impacto e corações. Devolve None quando não há nada a desenhar."""
    imp = [(i, (t - i[0]) / i[1]) for i in IMPACTOS if 0 <= t - i[0] < i[1]]
    cor = [c for c in CORACOES if c[0] <= t < c[1]]
    if not imp and not cor:
        return None
    L, A = im.size
    g = Image.new('RGBA', (2 * L, 2 * A), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    for (t0, dur, c), u in imp:
        r, R, forca = random.Random(int(t * 15)), math.hypot(2 * L, 2 * A), (1 - u) ** 0.7
        for i in range(46):
            a = 2 * math.pi * (i + r.uniform(-0.4, 0.4)) / 46
            q, w = R * (0.33 + 0.16 * r.random() + 0.2 * (1 - forca)), r.uniform(0.004, 0.015) * forca
            p = [(L + math.cos(a + s) * R * 1.1, A * 0.9 + math.sin(a + s) * R * 1.1) for s in (-w, w)]
            d.polygon(p + [(L + math.cos(a) * q, A * 0.9 + math.sin(a) * q)], fill=(*CORES[c], int(215 * min(1, forca * 1.4))))
    for t0, t1 in cor:
        r = random.Random(4)
        for k in range(9):
            ini = t0 + 0.13 * k
            u = (t - ini) / 1.1
            if 0 < u < 1:
                q = r.uniform(0.08, 0.92)
                q = q if t0 > 2 else (0.02 + 0.1 * q if q < 0.5 else 0.88 + 0.1 * q)      # na abertura, só nas bordas: os rostos ficam livres
                x = 2 * L * q + 14 * math.sin(t * 6 + k)
                coracao(d, x, 2 * A * (0.62 - 0.42 * u), 2 * L * 0.045 * min(1, u * 6) * r.uniform(0.7, 1.25), (255, 64, 92, int(255 * min(1, (1 - u) * 3))))
            else:
                r.uniform(0, 1), r.uniform(0, 1)
    return Image.alpha_composite(im.convert('RGBA'), g.resize((L, A), Image.LANCZOS)).convert('RGB')


def legenda(arq, L, A, de, ate):
    fs = round(A * 0.056)
    h = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {L}', f'PlayResY: {A}', 'WrapStyle: 0', '', '[V4+ Styles]',
         'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, '
         'MarginR, MarginV, Encoding']
    for nome, k, o, al in (('Leg', 1.0, 0.11, 5), ('Pop', 2.3, 0.08, 5), ('Cont', 1.35, 0.11, 9)):
        h.append(f'Style: {nome},Montserrat Black,{round(fs * k)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,{max(2, round(fs * k * o))},{max(1, round(fs * k * 0.05))},{al},40,44,56,1')
    h += ['', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    ps = [(a - de, b - de, re.sub(r'[“”"]', '', w)) for a, b, w in PAL if de <= a < ate]
    gs = MR.grupos([p for p in ps if p[2].strip('.,:!?;')])
    x, y = L // 2, round(A * 0.74)
    for k, g in enumerate(gs):
        fim = min(g[-1][1] + 0.5, gs[k + 1][0][0] - 0.03) if k + 1 < len(gs) else g[-1][1] + 0.6
        partes = []
        for _, _, w in g:
            W = w.upper().strip('.,:!?;')
            c = CHAVE.get(W)
            partes.append(f'{{\\c{MR.CORES[c]}&}}{W}{{\\c&H00FFFFFF&}}' if c else W)
        h.append(f'Dialogue: 0,{MR.ts(g[0][0] - 0.03)},{MR.ts(fim)},Leg,,0,0,0,,{{\\pos({x},{y})\\fscx118\\fscy118\\blur6\\t(0,90,\\fscx100\\fscy100\\blur0)}}{" ".join(partes)}')
    for t0, t1, txt, c in CONTADOR:
        if de <= t0 < ate:
            h.append(f'Dialogue: 1,{MR.ts(t0 - de)},{MR.ts(t1 - de)},Cont,,0,0,0,,{{\\1c{c}&\\fad(90,90)\\fscx130\\fscy130\\t(0,120,\\fscx100\\fscy100)}}{txt}')
    for t0, dur, txt, c in GRANDES:
        if de <= t0 < ate:
            h.append(f'Dialogue: 2,{MR.ts(t0 - de)},{MR.ts(t0 - de + dur)},Pop,,0,0,0,,{{\\1c{c}&\\pos({x},{round(A * 0.24)})\\frz-8\\fscx160\\fscy160\\t(0,110,\\fscx100\\fscy100)}}{txt}')
    open(arq, 'w', encoding='utf-8').write('\n'.join(h) + '\n')


def acerta(a):
    """Passa todos os tempos acima (escritos na `02-ana`) para a gravação escolhida; as trocas de plano vêm do planos.json do render."""
    global NARR, PAL, PLANOS, PUM
    import ritmo
    r = ritmo.Ritmo(os.path.join(NARR, 'palavras.json'), os.path.join(NARRS, a.voz, 'palavras.json'))
    NARR, N = os.path.join(NARRS, a.voz), r.novo
    PAL = json.load(open(os.path.join(NARR, 'palavras.json'), encoding='utf-8'))['palavras']
    PLANOS = sorted({round(p[2], 3) for p in json.load(open(os.path.join(a.quadros, 'planos.json'), encoding='utf-8'))})
    PLANOS += [N(48.2 + t) for t in (0, 1.58, 2.55, 3.22, 5.52, 7.08, 8.78, 10.36, 11.18, 12.86, 14.3, 16.32, 17.5, 18.32, 20.2, 21.1, 22.72, 24.64, 26.14)]
    PLANOS = sorted(PLANOS)
    PUM = N(PUM)
    for lista in (IMPACTOS, GRANDES, EFEITOS, PANCADAS):
        lista[:] = [(N(x[0]), *x[1:]) for x in lista]
    for lista in (CORACOES, CONTADOR, TRILHA):
        lista[:] = [(N(x[0]), N(x[1]), *x[2:]) for x in lista]
    a.ate = min(a.ate, float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.som], capture_output=True, text=True).stdout) if a.som else PAL[-1][1] + 0.9)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('quadros')
    p.add_argument('saida')
    p.add_argument('--de', type=float, default=0.0)
    p.add_argument('--ate', type=float, default=223.9, help='na voz nova, o fim em segundos dela')
    p.add_argument('--voz', default='03-kromo-3d')
    p.add_argument('--som', default=os.path.join(RAIZ, 'roteiros', 's04-preso-no-armario', 'som-3d', 's04-som-completo.mp3'), help="trilha pronta (voz, música e efeitos, feita pela NUVEM); '' = mixar aqui")
    p.add_argument('--qps', type=int, default=30)
    p.add_argument('--crf', type=int, default=18)
    a = p.parse_args()
    acerta(a)
    tmp = os.path.join(MR.CACHE, 'montagem-s04')
    os.makedirs(tmp, exist_ok=True)
    if a.som:
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(a.de), '-t', str(a.ate - a.de), '-i', a.som, '-ar', str(SR), os.path.join(tmp, 'audio.wav')], check=True)
    else:
        audio(os.path.join(tmp, 'audio.wav'), a.de, a.ate)
    f0, n = round(a.de * a.qps) + 1, round((a.ate - a.de) * a.qps)
    ult = Image.open(os.path.join(a.quadros, f'q{f0:05d}.png')).convert('RGB')
    L, A = ult.size
    legenda(os.path.join(tmp, 'legenda.ass'), L, A, a.de, a.ate)
    fontes = os.path.relpath(os.path.join(RAIZ, 'ferramentas', 'fontes'), tmp).replace('\\', '/')
    pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{L}x{A}', '-r', str(a.qps), '-i', '-', '-i', 'audio.wav', '-vf', f"subtitles=legenda.ass:fontsdir='{fontes}'",
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', str(a.crf), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', os.path.abspath(a.saida)], stdin=subprocess.PIPE, cwd=tmp)
    falta = 0
    for f in range(f0, f0 + n):
        arq = os.path.join(a.quadros, f'q{f:05d}.png')
        if os.path.exists(arq) and os.path.getsize(arq):
            ult = Image.open(arq).convert('RGB')
        else:
            falta += 1
        t = (f - 1) / a.qps
        im = grafismo(ult, t) or ult
        if any(0 <= t - i[0] < 0.05 for i in IMPACTOS):
            im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), 0.4)
        pr.stdin.write(im.tobytes())
    pr.stdin.close()
    pr.wait()
    print(f'pronto: {a.saida}; {n} quadros, {falta} repetidos por falta')


if __name__ == '__main__':
    main()
