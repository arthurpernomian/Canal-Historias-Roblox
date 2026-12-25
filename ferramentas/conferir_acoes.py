# Uso: python3 -I ferramentas/conferir_acoes.py VIDEO.mp4 PALAVRAS.json SAIDA_PASTA [--extra palavra1,palavra2]
#
# Regra de 25/12/2026 [usuário]: "as ações dos personagens são falsas e elas precisam ser reais. se ele falou que as
# pessoas estão segurando a corda, então ele tem que segurar a corda". Antes de postar qualquer vídeo 3D, a NUVEM
# tira um quadro em cada palavra de AÇÃO (verbos de mexer, pegar, puxar, correr...) e de QUANTIDADE (todo mundo, vila
# inteira, cem...) da narração e olha um por um: a imagem precisa mostrar exatamente o que a voz diz, no mesmo
# momento. Gera folhas de 3x2 quadros com o tempo e o trecho da narração embaixo, e um conferencia.md para marcar
# ok / errado em cada linha.
import argparse
import json
import os
import re
import subprocess

ACOES = (r'segur|pux|empurr|agarr|peg|solt|amarr|corr|pul|nad|rem|and[aeo]|anda|caminh|subi|desc|ca[iíu]|abr|fech|'
         r'tranc|abra[cç]|beij|bat|chut|jog|lev|carreg|arrast|voa|voo|vo[aã]|fug|entr|sa[ií]|olh|vir|apont|dorm|'
         r'acord|cant|grit|chor|ri[ru]|tamp|escond|mord|com[ei]|devor|engol|ergu|levant|sent|deit|ajoelh|cav|qu?ebr')
QUANTIDADE = (r'todo|toda|todos|todas|inteir|multid|vila|cidade|ilha|escola|cem|mil|dez|vinte|trinta|muit|v[aá]ri|'
              r'centen|milh|fila|grupo|povo|gente')


def principal():
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('palavras')
    ap.add_argument('saida')
    ap.add_argument('--extra', default='')
    a = ap.parse_args()
    pal = json.load(open(a.palavras, encoding='utf-8'))['palavras']
    extra = [e.strip().lower() for e in a.extra.split(',') if e.strip()]
    padrao = re.compile(r'^(' + ACOES + '|' + QUANTIDADE + ')')
    os.makedirs(a.saida, exist_ok=True)
    marcas, ultimo = [], -9.0
    for i, (ini, fim, w) in enumerate(pal):
        limpa = re.sub(r'[^\wáéíóúâêôãõç]', '', w.lower())
        if not limpa or not (padrao.match(limpa) or limpa in extra):
            continue
        t = (ini + fim) / 2 + 0.25   # um pouco depois da palavra: a ação aparece junto ou logo depois
        if t - ultimo < 0.8:
            continue
        ultimo = t
        trecho = ' '.join(x[2] for x in pal[max(0, i - 5):i + 4])
        marcas.append((t, w, trecho))
    linhas = ['# Conferência das ações (regra de 25/12/2026)', '',
              f'Vídeo: `{a.video}`. Para cada linha: a imagem mostra **exatamente** a ação e a quantidade que a voz diz? '
              '(mão encostando no que segura, corpo sendo puxado, número de pessoas certo, nada atravessando nada).', '',
              '| # | Tempo | Palavra | Narração | ok / errado e por quê |', '|---|---|---|---|---|']
    for n, (t, w, trecho) in enumerate(marcas):
        q = os.path.join(a.saida, f'q{n:03d}.jpg')
        txt = f'{n}  {t:.1f}s  {w}'.replace(':', '').replace("'", '')
        subprocess.run(
            ['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', a.video, '-frames:v', '1', '-vf',
             f"scale=360:640,drawtext=text='{txt}':x=8:y=8:fontsize=28:fontcolor=yellow:box=1:boxcolor=black", q],
            check=True)
        linhas.append(f'| {n} | {t:.1f} s | {w} | {trecho} | |')
    for k in range(0, len(marcas), 6):
        grupo = [os.path.join(a.saida, f'q{n:03d}.jpg') for n in range(k, min(k + 6, len(marcas)))]
        entradas = []
        for g in grupo:
            entradas += ['-i', g]
        filtro = ''.join(f'[{j}:v]' for j in range(len(grupo))) + f'concat=n={len(grupo)}:v=1:a=0,tile=3x2:padding=4'
        if len(grupo) == 1:
            filtro = '[0:v]tile=3x2:padding=4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *entradas, '-filter_complex', filtro, '-frames:v', '1',
                        os.path.join(a.saida, f'folha-{k // 6:02d}.jpg')], check=True)
    open(os.path.join(a.saida, 'conferencia.md'), 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')
    print(f'{len(marcas)} momentos de ação ou quantidade; folhas e conferencia.md em {a.saida}')


if __name__ == '__main__':
    principal()
