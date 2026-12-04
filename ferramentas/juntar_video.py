"""Junta a abertura e os blocos de um vídeo inteiro num arquivo só e grava as medidas dele.

Uso: python3 -I ferramentas/juntar_video.py producao/video-01/video.json

Lê do video.json: "abertura" (o vídeo que vem antes do primeiro bloco, opcional), "saida"
(a pasta dos blocos), "blocos" e "video" (o arquivo final, relativo à pasta do video.json).
Cada bloco já foi montado pelo montar_teste.py em SAIDA/BLOCO/BLOCO.mp4, com BLOCO-medidas.json.
O vídeo é copiado sem recodificar; o áudio é recodificado (AAC 192k) para não estalar nas emendas.
As medidas do vídeo inteiro (VIDEO-medidas.json, o que o conferir_padrao.py lê) somam os cortes e
fazem a média dos outros números, pesada pela duração de cada parte; o volume é medido de novo.
"""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montar_teste import lufs  # noqa: E402

MEDIAS = ['plano_mediano_s', 'palavras_por_minuto', 'musica_abaixo_da_voz_db']


def partes_do_video(cfg, pasta):
    partes = []
    if cfg.get('abertura'):
        partes.append(os.path.join(pasta, cfg['abertura']))
    for b in cfg['blocos']:
        nome = b['narracao']
        partes.append(os.path.join(pasta, cfg['saida'], nome, nome + '.mp4'))
    return partes


def juntar_medidas(medidas):
    """medidas: lista de dicionários do montar_teste.py, um por parte."""
    dur = sum(m['duracao_s'] for m in medidas)
    total = {'duracao_s': round(dur, 2), 'cortes': sum(m['cortes'] for m in medidas)}
    total['cortes_por_minuto'] = round(total['cortes'] / dur * 60, 1)
    total['plano_mais_curto_s'] = min(m['plano_mais_curto_s'] for m in medidas)
    total['plano_mais_longo_s'] = max(m['plano_mais_longo_s'] for m in medidas)
    for k in MEDIAS:
        com = [m for m in medidas if m.get(k) is not None]
        if com:
            d = sum(m['duracao_s'] for m in com)
            total[k] = round(sum(m[k] * m['duracao_s'] for m in com) / d, 2)
    return total


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    arq_cfg = sys.argv[1]
    pasta = os.path.dirname(os.path.abspath(arq_cfg))
    cfg = json.load(open(arq_cfg))
    partes = partes_do_video(cfg, pasta)
    faltam = [p for p in partes if not os.path.exists(p)]
    if faltam:
        sys.exit('falta montar: ' + ', '.join(faltam))
    medidas = []
    for p in partes:
        m = p[:-4] + '-medidas.json'
        if not os.path.exists(m):
            sys.exit(f'falta {m} (o montar_teste.py grava ao montar)')
        medidas.append(json.load(open(m)))
    saida = os.path.join(pasta, cfg.get('video', 'video.mp4'))
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as f:
        for p in partes:
            f.write("file '%s'\n" % p.replace("'", "'\\''"))
        lista = f.name
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista,
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', saida],
                   check=True)
    os.unlink(lista)
    total = dict(video=os.path.basename(saida), **juntar_medidas(medidas))
    total['lufs'] = round(lufs(saida), 1)
    with open(saida[:-4] + '-medidas.json', 'w') as f:
        json.dump(total, f, ensure_ascii=False, indent=1)
    print(json.dumps(total, ensure_ascii=False))


if __name__ == '__main__':
    main()
