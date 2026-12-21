"""Monta o Short S11 em 3D (Kromo Lore): legenda, poucos grafismos e o som do teste Kromo Lore. Copiado do montar.py do S09.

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
PAL = json.load(open(os.path.join(RAIZ, 'roteiros', 's11-ilha-do-rolo', 'narracao', os.environ.get('VOZ_S11', 'kile-v4-rapida'), 'palavras.json'), encoding='utf-8'))['palavras']

TMP = 'montagem-s11'
M4.CORACOES = []
M4.CORES['rosa'], M4.CORES['ciano'] = (255, 190, 235), (150, 235, 255)
def W(i):
    return PAL[i][0]


M4.IMPACTOS = [(W(25) - 0.05, 0.45, 'branco'), (W(93), 0.4, 'amarelo'), (W(238), 0.4, 'branco'), (W(297), 0.4, 'amarelo'), (W(336), 0.45, 'branco'),
               (W(393), 0.4, 'branco')]     # presos às palavras: panqueca, proibido, pulei, bateria, parem, apagou
B_, V_, R_ = '&H00FFFFFF', '&H0040E05A', '&H002A2AFF'                   # ASS: azul-verde-vermelho
CONTADOR = []
GRANDES = [(W(25) + 0.04, 0.6, 'PLOFT!', '&H002A2AFF', 0.16), (W(60), 0.8, 'ZZZ', '&H00FFC8A0', 0.14), (W(69) + 0.1, 0.5, 'FUUU!', '&H00FFD25A', 0.15),
           (W(197), 0.6, 'BUM!', '&H0040C8FF', 0.15), (W(426), 0.8, 'ZZZ', '&H00FFC8A0', 0.14)]
CHAVE = dict.fromkeys(('ROLO', 'PANQUECA', 'PROIBIDO', 'PREFEITO', 'CORRENDO', 'BATERIA', 'CABO', 'RICO', 'PAREM'), 'vermelho')
CHAVE.update(dict.fromkeys(('MIL', 'TÊNIS', 'RONCA', 'BOLO', 'PRÉDIO', 'PEDRA', 'FESTA', 'OITENTA', 'ACELEROU', 'APAGOU'), 'amarelo'))
CHAVE.update({'ILHA': 'verde', 'CIDADE': 'ciano', 'CHÃO': 'verde'})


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
            W = re.sub(r'\bCROMO\b', 'KROMO', w.upper().strip('.,:;'))   # a voz lê "Cromo"; na tela é o nome do canal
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
    p.add_argument('--ate', type=float, default=round(PAL[-1][1] + 0.8, 2))
    p.add_argument('--qps', type=int, default=30)
    p.add_argument('--crf', type=int, default=23)          # arquivo mais leve (20/12: 'ele já está muito grande de tamanho' [usuário])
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
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', str(a.crf), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', os.path.abspath(a.saida)], stdin=subprocess.PIPE, cwd=tmp)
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
