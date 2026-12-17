"""Monta o Short S09 em 3D: grafismos, legenda, contador de VIDAS e o som com a voz alta (som_voz_alta.py).

Uso (Python do kromo3d-venv): python montar.py QUADROS SAIDA.mp4 --som SOM.mp3 [--de 0] [--ate 128.0] [--qps 30] [--crf 18]
Usa as peças de ../s04-armario/montar.py (linhas de impacto, agrupamento da legenda). Faltando quadro, repete o anterior e avisa.
"""
import argparse
import importlib.util
import json
import os
import re
import subprocess

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
spec = importlib.util.spec_from_file_location('montar_s04', os.path.join(AQUI, '..', 's04-armario', 'montar.py'))
M4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M4)
MR = M4.MR
PAL = json.load(open(os.path.join(RAIZ, 'roteiros', 's09-ilha-dos-sonhos', 'narracao', '01-kromo-3d', 'palavras.json'), encoding='utf-8'))['palavras']

TMP = 'montagem-s09'
M4.CORACOES = []
M4.CORES['rosa'], M4.CORES['ciano'] = (255, 190, 235), (150, 235, 255)
M4.IMPACTOS = [(3.72, 0.4, 'branco'), (19.54, 0.5, 'ciano'), (27.72, 0.4, 'branco'), (28.46, 0.5, 'amarelo'), (38.95, 0.45, 'ciano'), (42.30, 0.45, 'rosa'), (44.22, 0.4, 'rosa'), (46.12, 0.3, 'rosa'), (47.06, 0.3, 'rosa'), (47.60, 0.3, 'rosa'), (48.80, 0.45, 'rosa'),
               (53.46, 0.5, 'amarelo'), (59.90, 0.5, 'amarelo'), (71.10, 0.5, 'rosa'), (81.82, 0.35, 'branco'), (86.40, 0.6, 'branco'), (90.24, 0.45, 'rosa'), (97.12, 0.45, 'amarelo'), (98.46, 0.4, 'amarelo'), (106.84, 0.4, 'branco'), (125.58, 0.6, 'rosa')]
B_, V_, R_ = '&H00FFFFFF', '&H0040E05A', '&H002A2AFF'                   # ASS: azul-verde-vermelho
CONTADOR = [(41.84, 42.25, 'VIDAS 1', B_), (42.30, 44.18, 'VIDAS 2', B_), (44.22, 46.08, 'VIDAS 3', B_), (46.12, 47.02, 'VIDAS 4', B_), (47.06, 47.56, 'VIDAS 5', B_), (47.60, 48.76, 'VIDAS 6', B_), (48.90, 53.40, 'VIDAS 12', B_), (53.60, 61.20, 'VIDAS 50', R_),
            (61.98, 63.90, 'ACORDADO', V_), (71.04, 79.90, 'TITO 3.000', R_), (99.46, 102.65, 'ACORDADOS', V_)]
GRANDES = [(28.46, 0.6, 'EI!', '&H002A2AFF', 0.13), (38.95, 0.6, 'SPLASH!', '&H00FFD25A', 0.15), (43.82, 0.4, 'ZZZ', '&H00FFC8A0', 0.14), (95.12, 0.9, 'RONC!', '&H00FFC8A0', 0.15), (97.12, 0.6, 'AI!', '&H0028D6FF', 0.14), (98.46, 0.5, 'DOEU!', '&H0028D6FF', 0.14), (106.84, 0.5, 'TOC!', '&H0028D6FF', 0.2)]
CHAVE = dict.fromkeys(('ILHA', 'DORMIR', 'DORMI', 'CHORANDO', 'CHORAR', 'ROSQUINHA', 'VIDAS', 'MORDIDA', 'REAL', 'TITO', 'PAI', 'SAUDADE', 'NUNCA', 'SEGREDO'), 'vermelho')
CHAVE.update(dict.fromkeys(('REI', 'MAJESTADE', 'ÁRVORE', 'PINGUIM', 'ASTRONAUTA', 'PARQUE', 'JOGADOR', 'CANTOR', 'PRESIDENTE', 'CACHORRO', 'MEDALHA', 'GRÁTIS', 'DOEU'), 'amarelo'))
CHAVE.update({'ACORDADO': 'verde', 'VERDADE': 'verde', 'CASA': 'verde', 'SONHO': 'ciano', 'SONHOS': 'ciano'})


def legenda(arq, L, A, de, ate):
    fs = round(A * 0.056)
    h = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {L}', f'PlayResY: {A}', 'WrapStyle: 0', '', '[V4+ Styles]',
         'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, '
         'MarginR, MarginV, Encoding']
    for nome, k, o, al in (('Leg', 1.0, 0.11, 5), ('Pop', 2.1, 0.08, 5), ('Cont', 1.0, 0.11, 9)):
        h.append(f'Style: {nome},Montserrat Black,{round(fs * k)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,{max(2, round(fs * k * o))},{max(1, round(fs * k * 0.05))},{al},{round(L * 0.055)},{round(L * 0.06)},{round(A * 0.045)},1')
    h += ['', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    ps = [(a - de, b - de, re.sub(r'[“”"]', '', w)) for a, b, w in PAL if de <= a < ate]
    gs = MR.grupos([p for p in ps if p[2].strip('.,:!?;')])
    x, y = L // 2, round(A * 0.74)
    for k, g in enumerate(gs):
        fim = min(g[-1][1] + 0.5, gs[k + 1][0][0] - 0.03) if k + 1 < len(gs) else g[-1][1] + 0.6
        partes = []
        for _, _, w in g:
            W = w.upper().strip('.,:;')
            c = CHAVE.get(W.strip('!?'))
            partes.append(f'{{\\c{MR.CORES[c]}&}}{W}{{\\c&H00FFFFFF&}}' if c else W)
        h.append(f'Dialogue: 0,{MR.ts(g[0][0] - 0.03)},{MR.ts(fim)},Leg,,0,0,0,,{{\\pos({x},{y})\\fscx118\\fscy118\\blur6\\t(0,90,\\fscx100\\fscy100\\blur0)}}{" ".join(partes)}')
    for t0, t1, txt, c in CONTADOR:
        if de <= t0 < ate:
            h.append(f'Dialogue: 1,{MR.ts(t0 - de)},{MR.ts(t1 - de)},Cont,,0,0,0,,{{\\1c{c}&\\fad(60,60)\\fscx145\\fscy145\\t(0,130,\\fscx100\\fscy100)}}{txt}')
    for t0, dur, txt, c, alt in GRANDES:
        if de <= t0 < ate:
            h.append(f'Dialogue: 2,{MR.ts(t0 - de)},{MR.ts(t0 - de + dur)},Pop,,0,0,0,,{{\\1c{c}&\\pos({x},{round(A * alt)})\\frz-8\\fscx160\\fscy160\\t(0,110,\\fscx100\\fscy100)}}{txt}')
    open(arq, 'w', encoding='utf-8').write('\n'.join(h) + '\n')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('quadros')
    p.add_argument('saida')
    p.add_argument('--som', required=True)
    p.add_argument('--de', type=float, default=0.0)
    p.add_argument('--ate', type=float, default=128.0)
    p.add_argument('--qps', type=int, default=30)
    p.add_argument('--crf', type=int, default=18)
    a = p.parse_args()
    tmp = os.path.join(MR.CACHE, TMP)
    os.makedirs(tmp, exist_ok=True)
    d = a.ate - a.de
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(a.de), '-t', str(d), '-i', a.som, '-af', f'afade=t=out:st={d - 0.35:.2f}:d=0.35', '-ar', '48000', os.path.join(tmp, 'audio.wav')], check=True)
    f0, n = round(a.de * a.qps) + 1, round(d * a.qps)
    ult = Image.open(os.path.join(a.quadros, f'q{f0:05d}.png')).convert('RGB')
    L, A = ult.size
    legenda(os.path.join(tmp, 'legenda.ass'), L, A, a.de, a.ate)
    fontes = os.path.relpath(os.path.join(RAIZ, 'ferramentas', 'fontes'), tmp).replace('\\', '/')
    pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{L}x{A}', '-r', str(a.qps), '-i', '-', '-i', 'audio.wav', '-vf', f"subtitles=legenda.ass:fontsdir='{fontes}'",
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', str(a.crf), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', os.path.abspath(a.saida)], stdin=subprocess.PIPE, cwd=tmp)
    falta = 0
    for f in range(f0, f0 + n):
        arq = os.path.join(a.quadros, f'q{f:05d}.png')
        if os.path.exists(arq) and os.path.getsize(arq):
            ult = Image.open(arq).convert('RGB')
        else:
            falta += 1
        t = (f - 1) / a.qps
        im = M4.grafismo(ult, t) or ult
        if any(0 <= t - i[0] < 0.05 for i in M4.IMPACTOS):
            im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), 0.4)
        pr.stdin.write(im.tobytes())
    pr.stdin.close()
    pr.wait()
    print(f'pronto: {a.saida}; {n} quadros, {falta} repetidos por falta')


if __name__ == '__main__':
    main()
