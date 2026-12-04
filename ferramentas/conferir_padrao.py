# Confere se um vídeo do canal está no padrão do vídeo modelo: mede o vídeo (câmera, personagens,
# cores) e compara com os alvos de cerebro/modelo/alvos.json, junto com as medidas que o
# montar_teste.py grava ao montar (VIDEO-medidas.json: cortes por minuto, plano mediano, música,
# volume e palavras por minuto; os cortes vêm da montagem, porque o detector de cortes conta a
# mais quando uma inserção aparece de uma vez).
#
# Uso: python3 -I ferramentas/conferir_padrao.py VIDEO.mp4 [--movimento PASTA] [--sem-medir]
#   --movimento: onde ficam as medidas do movimento (padrão: a pasta "movimento" ao lado do vídeo)
#   --sem-medir: não mede o vídeo de novo; usa o quadros.csv(.gz) que já está nessa pasta
# Grava ao lado da pasta do movimento: cores.txt e conferencia.txt (a tabela), com o sufixo
# dela (movimento-x leva a cores-x.txt). Sai com código 1 se alguma
# regra ficar fora; as metas só avisam.
# Precisa do OpenCV (o ambiente da nuvem já instala).
import argparse
import csv
import gzip
import json
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
ALVOS = os.path.join(RAIZ, 'cerebro', 'modelo', 'alvos.json')
ALVOS_SHORT = os.path.join(RAIZ, 'cerebro', 'modelo', 'alvos-short.json')  # vídeo em pé (Shorts)


def eh_vertical(video):
    """True quando o vídeo é mais alto que largo (um Short)."""
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height', '-of', 'csv=p=0', video], capture_output=True, text=True)
    try:
        w, h = (int(x) for x in r.stdout.strip().split(',')[:2])
    except ValueError:
        return False
    return h > w
sys.path.insert(0, AQUI)
import medir_cores  # noqa: E402
import medir_movimento  # noqa: E402


def medidas_do_movimento(r):
    """Os números da receita (medir_movimento.receita) com os nomes e as unidades dos alvos."""
    c = r['classes']
    n = sum(c.values()) or 1
    return {'soco_pct': round(100 * r['soco'], 1),
            'planos_com_soco_pct': round(100 * r['planos_com_soco']),
            'deriva_zoom_pct_s': round(100 * r['deriva_zoom'], 2),
            'deriva_pan_pct_s': round(100 * r['deriva_pan'], 2),
            'personagens_mexendo_pct': round(100 * c['mexendo'] / n),
            'personagens_pequenos_movimentos_pct': round(100 * c['pequenos'] / n)}


def conferir(medidas, alvos):
    """Uma linha por alvo, com a situação ("ok", "fora", "abaixo da meta", "acima da meta" ou
    "sem medida"), e se o vídeo passou (nenhuma regra fora; falta de medida também reprova)."""
    linhas, passou = [], True
    for a in alvos:
        v = medidas.get(a['medida'])
        if v is None:
            situacao = 'sem medida'
            passou = passou and a['tipo'] != 'regra'
        elif ('min' in a and v < a['min']) or ('max' in a and v > a['max']):
            if a['tipo'] == 'regra':
                situacao, passou = 'fora', False
            else:
                situacao = 'abaixo da meta' if 'min' in a and v < a['min'] else 'acima da meta'
        else:
            situacao = 'ok'
        faixa = (f"{a['min']:g} a {a['max']:g}" if 'min' in a and 'max' in a
                 else f"{a['min']:g} ou mais" if 'min' in a else f"{a['max']:g} ou menos")
        linhas.append({'nome': a['nome'], 'valor': v, 'faixa': faixa, 'tipo': a['tipo'], 'situacao': situacao})
    return linhas, passou


def ler_quadros(pasta):
    caminho = os.path.join(pasta, 'quadros.csv')
    abrir = (lambda: open(caminho)) if os.path.exists(caminho) else (lambda: gzip.open(caminho + '.gz', 'rt'))
    linhas = list(csv.DictReader(abrir()))
    for lin in linhas:
        for k in ('t', 'zoom', 'dx', 'dy', 'giro', 'resto'):
            lin[k] = float(lin[k])
        for k in ('plano', 'corte', 'confianca'):
            lin[k] = int(lin[k])
    fps = round((len(linhas) - 1) / (linhas[-1]['t'] - linhas[0]['t']), 3)
    return fps, linhas


def nome_ao_lado(pasta_mov, nome):
    """cores.txt e conferencia.txt ao lado da pasta do movimento, com o mesmo sufixo dela
    ("movimento-um-corte-por-linha" leva a "cores-um-corte-por-linha.txt")."""
    sufixo = os.path.basename(pasta_mov)[len('movimento'):] if os.path.basename(pasta_mov).startswith('movimento') else ''
    return os.path.join(os.path.dirname(pasta_mov), f'{nome}{sufixo}.txt')


def medir_video(video, pasta_mov, sem_medir):
    """Mede o movimento (ou lê o que já foi medido) e as cores; grava as medidas como o
    medir_movimento.py e o medir_cores.py gravam (o quadros.csv vai comprimido)."""
    if sem_medir:
        fps, linhas = ler_quadros(pasta_mov)
        medir_movimento.escrever(pasta_mov, fps, linhas, medir_movimento.resumir_planos(fps, linhas),
                                 com_quadros=False)
    else:
        fps, linhas = medir_movimento.medir(video)
        medir_movimento.escrever(pasta_mov, fps, linhas, medir_movimento.resumir_planos(fps, linhas))
        with open(os.path.join(pasta_mov, 'quadros.csv'), 'rb') as f, \
                gzip.open(os.path.join(pasta_mov, 'quadros.csv.gz'), 'wb', compresslevel=9) as g:
            shutil.copyfileobj(f, g)
        os.remove(os.path.join(pasta_mov, 'quadros.csv'))
    medidas = medidas_do_movimento(medir_movimento.receita(fps, linhas))
    cores = medir_cores.medir(medir_cores.quadros_do_video(video, os.path.join(pasta_mov, 'planos.csv')))
    q1, q3 = cores['saturacao_quartis']
    with open(nome_ao_lado(pasta_mov, 'cores'), 'w', encoding='utf-8') as f:
        f.write(f"imagens medidas: {cores['imagens']} | saturação média {cores['saturacao']:.2f} "
                f"(quartis {q1:.2f}–{q3:.2f}) | brilho médio {cores['brilho']:.2f}\n"
                + 'paleta: ' + ', '.join(f'{c} {100 * p:.0f}%' for c, p in cores['paleta']) + '\n')
    medidas.update(saturacao=round(cores['saturacao'], 2), brilho=round(cores['brilho'], 2))
    return medidas


def main():
    ap = argparse.ArgumentParser(description='Confere se um vídeo está no padrão do canal.')
    ap.add_argument('video')
    ap.add_argument('--movimento', help='pasta das medidas do movimento (padrão: "movimento" ao lado do vídeo)')
    ap.add_argument('--sem-medir', action='store_true', help='usa o quadros.csv(.gz) que já está na pasta')
    ap.add_argument('--alvos', help='o arquivo dos alvos (padrão: alvos.json; num vídeo em pé, alvos-short.json)')
    a = ap.parse_args()
    video = os.path.abspath(a.video)
    vertical = eh_vertical(video)
    arq_alvos = os.path.abspath(a.alvos) if a.alvos else (ALVOS_SHORT if vertical else ALVOS)
    if vertical:  # mede em pé, com a legenda do meio da tela fora da conta (como o --vertical)
        medir_movimento.LARG, medir_movimento.ALT = 270, 480
        medir_movimento.FAIXA_LEGENDA = (0.60, 0.76, 0.1, 0.9)
    pasta_mov = os.path.abspath(a.movimento or os.path.join(os.path.dirname(video), 'movimento'))
    medidas = {}
    da_montagem = os.path.splitext(video)[0] + '-medidas.json'
    if os.path.exists(da_montagem):
        medidas.update(json.load(open(da_montagem, encoding='utf-8')))
    else:
        print('aviso: sem', os.path.basename(da_montagem), '(o montar_teste.py grava ao montar): '
              'cortes, plano mediano, música, volume e palavras por minuto ficam sem medida')
    medidas.update(medir_video(video, pasta_mov, a.sem_medir))
    alvos = json.load(open(arq_alvos, encoding='utf-8'))['alvos']
    linhas, passou = conferir(medidas, alvos)
    texto = [f'Conferência do padrão do canal: {os.path.relpath(video, RAIZ)}',
             f'(alvos: {os.path.relpath(arq_alvos, RAIZ)})', '']
    largura = max(len(l['nome']) for l in linhas)
    for l in linhas:
        v = '—' if l['valor'] is None else f"{l['valor']:g}"
        texto.append(f"{l['nome']:<{largura}}  {v:>7}  ({l['tipo']}: {l['faixa']})  {l['situacao']}")
    texto += ['', 'PASSOU: todas as regras dentro da faixa.' if passou
              else 'NÃO PASSOU: corrija a montagem (não o número) e confira de novo.']
    with open(nome_ao_lado(pasta_mov, 'conferencia'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(texto) + '\n')
    print('\n'.join(texto))
    sys.exit(0 if passou else 1)


if __name__ == '__main__':
    main()
