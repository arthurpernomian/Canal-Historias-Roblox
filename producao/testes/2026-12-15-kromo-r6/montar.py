"""Monta o vídeo do teste Kromo R6: quadros + voz do S04 + música + efeitos + legenda (ASS queimada pelo ffmpeg).

Uso (da raiz do repositório):
  python producao/testes/2026-12-15-kromo-r6/montar.py PASTA_QUADROS SAIDA.mp4 --qps 30|60
A música e os efeitos são baixados na primeira vez para %LOCALAPPDATA%/kromo3d-cache (fora do git; licenças em
producao/efeitos.json e producao/som.md). A voz é a gravação do S04 (roteiros/s04-preso-no-armario/narracao).

Legenda no estilo medido no Ryex (analises/07-quadro-a-quadro/): maiúsculas, 1 a 3 palavras por vez, fonte preta e
grossa com contorno, a palavra-chave colorida pelo sentido, entrada com "pop" e desfoque, a ~62% da altura.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
NARR = os.path.join(RAIZ, 'roteiros', 's04-preso-no-armario', 'narracao', '01-inteira')
T0 = 48.2          # onde o trecho começa na narração do S04 ("Então a gente se escondeu...")
T_FIM_VOZ = 28.0   # corta antes de "E as nossas mães" (28,18 s)
DUR = 29.0
CACHE = os.path.join(os.environ.get('LOCALAPPDATA', '/tmp'), 'kromo3d-cache')
MUSICA = ('https://incompetech.com/music/royalty-free/mp3-royaltyfree/Sneaky%20Snitch.mp3', 'sneaky-snitch.mp3')
CLEC = 22.22

# (tempo no vídeo, efeito do producao/efeitos.json, nível em dB, duração máxima, semitons)
EFEITOS = [
    (1.85, 'portão rangendo', -13, 1.2, 0),     # a porta do armário abre
    (3.05, 'portão rangendo', -16, 0.6, 3),     # puxam a porta, fica entreaberta
    (18.4, 'chaves balançando', -14, 1.9, 0),   # o Seu Gervásio chegando com o chaveiro
    (20.42, 'porta batendo', -9, 0.8, 0),       # ele fecha a porta
    (CLEC - 0.02, 'interruptor', -3, 0.5, -5),  # o "clec" do cadeado (interruptor mais grave)
    (23.68, 'interruptor', -7, 0.6, 0),         # a escola apaga
]
ALARME = (24.73, 28.9, 0.4, 'bip da mochila', -17)   # bipes do alarme: início, fim, intervalo

CORES = {'amarelo': '&H0028D2FF', 'vermelho': '&H002A2AFF', 'verde': '&H004FE08F', 'ciano': '&H00F0E040',
         'laranja': '&H001A8AFF'}
CHAVE = {'ARMÁRIO': 'amarelo', 'CALMA': 'verde', 'EDUCAÇÃO': 'amarelo', 'FÍSICA': 'amarelo', 'QUARTO': 'amarelo',
         'PIZZA': 'laranja', 'CANCELADA': 'vermelho', 'GERVÁSIO': 'ciano', 'CADEADO': 'vermelho',
         'CLEC': 'vermelho', 'APAGOU': 'vermelho', 'ALARME': 'vermelho', 'SEGUNDA': 'vermelho', 'ALUNO': 'amarelo'}


def baixar(url, nome):
    os.makedirs(CACHE, exist_ok=True)
    arq = os.path.join(CACHE, nome)
    if not os.path.exists(arq):
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=60) as r, open(arq, 'wb') as f:
            f.write(r.read())
    return arq


def palavras():
    a = json.load(open(os.path.join(NARR, 'alinhamento.json'), encoding='utf-8'))
    ch, st, en = a['characters'], a['character_start_times_seconds'], a['character_end_times_seconds']
    txt = ''.join(ch)
    i0 = txt.find('Então a gente se escondeu')
    i1 = txt.find('Ninguém voltava até segunda.') + len('Ninguém voltava até segunda.')
    return [(st[i0 + m.start()] - T0, en[i0 + m.end() - 1] - T0, m.group()) for m in re.finditer(r'\S+', txt[i0:i1])]


def grupos(ps):
    """1 a 3 palavras por vez; quebra na pontuação ou quando passa de 14 letras (Ryex: 2 a 3 palavras)."""
    out, atual = [], []
    for p in ps:
        if atual and len(' '.join(w for _, _, w in atual + [p])) > 13:   # não cabe na largura: fecha antes
            out.append(atual)
            atual = []
        atual.append(p)
        if p[2][-1] in '.,:!?' or len(atual) == 3:
            out.append(atual)
            atual = []
    if atual:
        out.append(atual)
    return out


def ts(t):
    t = max(0.0, t)
    return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'


def legenda_ass(arq, larg, alt):
    ps = palavras()
    fs = round(alt * 0.056)
    linhas = [
        '[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {larg}', f'PlayResY: {alt}', 'WrapStyle: 0', '',
        '[V4+ Styles]',
        'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, '
        'Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, '
        'MarginR, MarginV, Encoding',
        f'Style: Leg,Montserrat Black,{fs},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,'
        f'{max(2, round(fs * 0.11))},{max(1, round(fs * 0.06))},5,40,40,0,1',
        f'Style: Pop,Montserrat Black,{round(fs * 2.3)},&H002A2AFF,&H002A2AFF,&H00000000,&H64000000,0,0,0,0,100,100,0,'
        f'0,1,{round(fs * 0.2)},{round(fs * 0.1)},5,40,40,0,1',
        f'Style: Cont,Montserrat Black,{round(fs * 1.25)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,'
        f'100,0,0,1,{round(fs * 0.12)},{round(fs * 0.06)},9,40,50,0,1',
        '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    gs = grupos(ps)
    x, y = larg // 2, round(alt * 0.62)
    for k, g in enumerate(gs):
        if g[0][2].upper().startswith('CLEC'):   # o CLEC! grande já está na tela
            continue
        ini = g[0][0] - 0.03
        fim = gs[k + 1][0][0] - 0.03 if k + 1 < len(gs) else min(DUR, g[-1][1] + 0.6)
        partes = []
        for _, _, w in g:
            W = w.upper().strip('.,:!?;')       # o Ryex não põe pontuação na legenda
            cor = CHAVE.get(W)
            partes.append(f'{{\\c{CORES[cor]}&}}{W}{{\\c&H00FFFFFF&}}' if cor else W)
        pop = f'{{\\pos({x},{y})\\fscx118\\fscy118\\blur6\\t(0,90,\\fscx100\\fscy100\\blur0)}}'
        linhas.append(f'Dialogue: 0,{ts(ini)},{ts(fim)},Leg,,0,0,0,,{pop}{" ".join(partes)}')
    # o "CLEC!" grande, por cima (o Ryex põe a palavra forte grande e colorida acima da legenda)
    linhas.append(f'Dialogue: 1,{ts(CLEC - 0.02)},{ts(CLEC + 0.9)},Pop,,0,0,0,,'
                  f'{{\\pos({x},{round(alt * 0.45)})\\frz-8\\fscx160\\fscy160\\t(0,110,\\fscx100\\fscy100)}}CLEC!')
    # o contador do S04 (as horas trancados): "0 h" em vermelho quando a escola apaga
    linhas.append(f'Dialogue: 1,{ts(26.2)},{ts(DUR)},Cont,,0,0,0,,{{\\1c&H002A2AFF&\\fad(120,0)}}0 h')
    open(arq, 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')


def audio(saida):
    """Voz + música (até o clec) + efeitos, com o volume final em -12 LUFS (Ryex medido: -10,3 a -11,9)."""
    voz = os.path.join(NARR, 'narracao-bruta.mp3')
    musica = baixar(*MUSICA)
    ef = json.load(open(os.path.join(RAIZ, 'producao', 'efeitos.json'), encoding='utf-8'))['efeitos']
    entradas = ['-ss', f'{T0:.3f}', '-t', f'{T_FIM_VOZ:.3f}', '-i', voz, '-i', musica]
    filtros = [f'[0:a]aresample=48000,afade=t=out:st={T_FIM_VOZ - 0.15:.2f}:d=0.15,apad=whole_dur={DUR}[voz]',
               f'[1:a]aresample=48000,atrim=0:{CLEC},afade=t=in:d=0.4,afade=t=out:st={CLEC - 0.08:.2f}:d=0.08,'
               f'volume=-17dB,apad=whole_dur={DUR}[mus]']
    rotulos = ['[voz]', '[mus]']
    lista = list(EFEITOS)
    t = ALARME[0]
    while t < ALARME[1]:
        lista.append((t, ALARME[3], ALARME[4], 0.25, 0))
        t += ALARME[2]
    for i, (t, nome, db, dmax, semi) in enumerate(lista):
        e = ef[nome]
        arq = baixar(e['url'], f'sfx-{e["id"]}.mp3')
        entradas += ['-i', arq]
        n = 2 + i
        tom = f'asetrate=48000*{2 ** (semi / 12):.4f},aresample=48000,' if semi else ''
        filtros.append(f'[{n}:a]aresample=48000,{tom}atrim=0:{dmax},afade=t=out:st={max(0, dmax - 0.1):.2f}:d=0.1,'
                       f'volume={db}dB,adelay={int(t * 1000)}|{int(t * 1000)},apad=whole_dur={DUR}[e{i}]')
        rotulos.append(f'[e{i}]')
    filtros.append(f'{"".join(rotulos)}amix=inputs={len(rotulos)}:normalize=0:duration=longest,'
                   f'atrim=0:{DUR},loudnorm=I=-12:TP=-1.0:LRA=9[out]')
    cmd = ['ffmpeg', '-y', '-v', 'error'] + entradas + ['-filter_complex', ';'.join(filtros), '-map', '[out]',
                                                         '-ar', '48000', '-ac', '2', saida]
    subprocess.run(cmd, check=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('quadros')
    p.add_argument('saida')
    p.add_argument('--qps', type=int, default=60)
    p.add_argument('--crf', type=int, default=18)
    a = p.parse_args()
    import glob
    import cv2
    primeiro = sorted(glob.glob(os.path.join(a.quadros, 'q*.png')))[0]
    alt, larg = cv2.imread(primeiro).shape[:2]
    tmp = os.path.join(CACHE, 'montagem')
    os.makedirs(tmp, exist_ok=True)
    wav = os.path.join(tmp, 'audio.wav')
    audio(wav)
    ass = os.path.join(tmp, 'legenda.ass')
    legenda_ass(ass, larg, alt)
    fontes = os.path.join(RAIZ, 'ferramentas', 'fontes')
    # o filtro subtitles do ffmpeg não aceita "C:" no caminho sem escape: roda na pasta temporária, com caminhos relativos
    rel_fontes = os.path.relpath(fontes, tmp).replace('\\', '/')
    cmd = ['ffmpeg', '-y', '-v', 'error', '-framerate', str(a.qps), '-i', os.path.join(os.path.abspath(a.quadros), 'q%04d.png'),
           '-i', 'audio.wav', '-vf', f"subtitles=legenda.ass:fontsdir='{rel_fontes}'", '-c:v', 'libx264', '-preset', 'slow',
           '-crf', str(a.crf), '-pix_fmt', 'yuv420p', '-r', str(a.qps), '-c:a', 'aac', '-b:a', '192k', '-shortest',
           '-movflags', '+faststart', os.path.abspath(a.saida)]
    subprocess.run(cmd, check=True, cwd=tmp)
    print('pronto:', a.saida)


if __name__ == '__main__':
    sys.exit(main())
