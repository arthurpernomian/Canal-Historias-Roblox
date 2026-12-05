"""A legenda .srt e os capítulos de um vídeo inteiro, a partir da narração (sem transcrever).

    python3 -I ferramentas/legenda_do_video.py producao/video-01/video-1080p60.json

Para a abertura e para cada bloco, refaz só a preparação da narração do
montar_teste.py (os tempos de cada palavra, já com o tratamento E) e soma a
duração real de cada parte (ffprobe), na ordem do juntar_video.py. Grava, ao
lado do vídeo: VIDEO.srt, VIDEO-palavras.json e VIDEO-blocos.json (o começo de
cada bloco, para escolher os capítulos). Não gasta créditos.
"""
import json
import os
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import montar_teste as mt  # noqa: E402
from juntar_video import partes_do_video  # noqa: E402
from montagem import juntar_com_base  # noqa: E402
from youtube import srt_de_palavras  # noqa: E402


def carregar(pasta, nome='montagem.json'):
    with open(os.path.join(pasta, nome), encoding='utf-8') as f:
        m = json.load(f)
    while 'base' in m:
        base = m.pop('base')
        with open(os.path.join(mt.RAIZ, base), encoding='utf-8') as f:
            m = juntar_com_base(json.load(f), m)
    return m


def palavras_da_parte(pasta, nome='montagem.json'):
    m = carregar(pasta, nome)
    with open(os.path.join(mt.RAIZ, m['roteiro']), encoding='utf-8') as f:
        linhas = mt.linhas_dos_trechos(f.read(), m)
    with tempfile.TemporaryDirectory() as tmp:
        _, pal, _, _ = mt.preparar_narracao(pasta, m['narracao'], [x['narracao'] for x in linhas], tmp, [])
    return [{'palavra': p['texto'], 'inicio': p['ini'], 'fim': p['fim']} for p in pal]


def duracao(arquivo):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of',
                        'default=nw=1:nk=1', arquivo], capture_output=True, text=True, check=True)
    return float(r.stdout)


def deslocar(palavras, desde):
    return [dict(p, inicio=round(p['inicio'] + desde, 3), fim=round(p['fim'] + desde, 3)) for p in palavras]


def tempo(s):
    s = int(s)
    return f'{s // 60:02d}:{s % 60:02d}' if s < 3600 else f'{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}'


def main(argv=None):
    argv = argv or sys.argv[1:]
    cfg_arq = os.path.abspath(argv[0])
    pasta = os.path.dirname(cfg_arq)
    with open(cfg_arq, encoding='utf-8') as f:
        cfg = json.load(f)
    partes = partes_do_video(cfg, pasta)
    todas, blocos, agora = [], [], 0.0
    for k, arq in enumerate(partes):
        if cfg.get('abertura') and k == 0:
            pasta_parte = os.path.dirname(arq)
            alta = os.path.join(pasta_parte, 'montagem-1080p60.json')
            nome_json = 'montagem-1080p60.json' if '1080p60' in arq and os.path.exists(alta) else 'montagem.json'
            nome = 'abertura'
        else:
            pasta_parte, nome_json, nome = os.path.dirname(arq), 'montagem.json', os.path.basename(os.path.dirname(arq))
        pal = palavras_da_parte(pasta_parte, nome_json)
        todas += deslocar(pal, agora)
        blocos.append({'bloco': nome, 'inicio_s': round(agora, 2), 'inicio': tempo(agora),
                       'primeiras_palavras': ' '.join(p['palavra'] for p in pal[:12])})
        print(f'{tempo(agora)}  {nome}  ({len(pal)} palavras)')
        agora += duracao(arq)
    base = os.path.splitext(os.path.join(pasta, cfg['video']))[0]
    with open(base + '.srt', 'w', encoding='utf-8') as f:
        f.write(srt_de_palavras(todas))
    with open(base + '-palavras.json', 'w', encoding='utf-8') as f:
        json.dump(todas, f, ensure_ascii=False)
    with open(base + '-blocos.json', 'w', encoding='utf-8') as f:
        json.dump(blocos, f, ensure_ascii=False, indent=1)
    print(f'{len(todas)} palavras; duração {tempo(agora)}; gravado {os.path.relpath(base, mt.RAIZ)}.srt')


if __name__ == '__main__':
    main()
