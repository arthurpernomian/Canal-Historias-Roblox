# Mede as cores DA IMAGEM: a saturação e o V do HSV (de 0 a 1), a luma, o matiz e uma paleta de 10 cores,
# no geral e POR PLANO.
#
# Uso:
#   python3 -I ferramentas/medir_cores.py VIDEO PLANOS.csv [opções]   (cada plano da tabela, com o quadro do
#       meio; a tabela pode ser a do medir_movimento.py ou a do quadro_a_quadro.py)
#   python3 -I ferramentas/medir_cores.py PASTA_DE_IMAGENS [opções]   (cada imagem da pasta)
# Opções (revisão de 26/12/2026; a linha antiga continua igual):
#   --recorte x0,y0,x1,y1   retângulo em frações da imagem (padrão 0,0,1,0.78: tira a faixa da legenda de baixo)
#   --amostras N            N quadros por plano, espalhados nele (padrão 1, o do meio)
#   --semente S             semente do k-means da paleta (padrão 0), para dar sempre a mesma paleta
#   --saida ARQ.json        grava tudo (geral e por plano) e ARQ.json.meta.json (hash do vídeo, recorte, espaço de cor)
# Serve para comparar as imagens do canal com os vídeos de referência: no Custki, a saturação
# média é de 0,43 a 0,50 (cerebro/biblioteca/estilo.md).
#
# R34 (revisão 26/12/2026): sem máscara, a medida é da IMAGEM no recorte, nunca "da pele" ou "do material".
# Para medir a pele de um personagem, passe um --recorte só em cima dela; o recorte e o espaço de cor ficam gravados.
# R35: o matiz sai pela média circular (vermelhos de 2° e 358° continuam vermelhos) e é omitido sem cor
# suficiente (cinza não tem matiz); V do HSV (o maior canal) e luma (cinza ponderado) têm nomes separados.
# R18: a tabela de planos é lida pelo biblia_comum.carregar_planos e TODOS os planos são medidos, até os curtos;
# um plano que não deu quadro aparece com o motivo, não some.
# Precisa do OpenCV: pip install opencv-python-headless
import argparse
import json
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from biblia_comum import carregar_planos, gravar_meta, hash_arquivo, matiz_circular  # noqa: E402

LARG, ALT = 160, 90
RECORTE_PADRAO = (0.0, 0.0, 1.0, 0.78)   # o antigo [:70] de 90 linhas: a faixa da legenda fica de fora
ESCOPO = 'cor da IMAGEM no recorte (sem máscara: não é a cor da pele, do céu nem de um material)'
ESPACO_DE_COR = ('sRGB 8 bits como o ffmpeg/OpenCV decodificam (sem gestão de cor); HSV do OpenCV '
                 '(H 0-179 vira graus x 2; S e V de 0 a 1; V = o maior canal); luma = 0,299 R + 0,587 G + 0,114 B '
                 '(BT.601, sem linearizar), de 0 a 1')
SAT_MIN_MATIZ = 0.1   # peso médio (saturação) abaixo do qual o matiz é omitido


def ler_recorte(texto):
    try:
        x0, y0, x1, y1 = (float(v) for v in texto.replace(';', ',').split(','))
    except ValueError:
        raise SystemExit(f'--recorte precisa de x0,y0,x1,y1 em frações: {texto!r}')
    if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
        raise SystemExit(f'--recorte fora de 0 a 1 ou vazio: {texto!r}')
    return (x0, y0, x1, y1)


def recortar(img, recorte):
    """R34: recorte retangular em frações (x0, y0, x1, y1)."""
    if recorte is None:
        return img
    h, w = img.shape[:2]
    x0, y0, x1, y1 = recorte
    a, b = int(round(y0 * h)), max(int(round(y1 * h)), int(round(y0 * h)) + 1)
    c, d = int(round(x0 * w)), max(int(round(x1 * w)), int(round(x0 * w)) + 1)
    return img[a:b, c:d]


def _quadro(video, t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1',
                        '-vf', f'scale={LARG}:{ALT}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                       capture_output=True).stdout
    if len(b) == LARG * ALT * 3:
        return np.frombuffer(b, np.uint8).reshape(ALT, LARG, 3)
    return None


def quadros_por_plano(video, planos, recorte=RECORTE_PADRAO, amostras=1):
    """R18: para CADA plano (biblia_comum.carregar_planos: aceita os dois formatos de tabela), devolve
    {'plano', 'ini', 'fim', 'dur', 'tempos', 'imagens', 'motivo'}; as amostras ficam espalhadas no plano
    (com 1, o meio). Plano sem nenhum quadro lido vem com imagens = [] e o motivo."""
    if not isinstance(planos, list):
        planos = carregar_planos(planos)
    for p in planos:
        tempos = [p['ini'] + (k + 0.5) / amostras * p['dur'] for k in range(amostras)]
        imgs, usados = [], []
        for t in tempos:
            q = _quadro(video, t)
            if q is not None:
                imgs.append(recortar(q, recorte))
                usados.append(round(t, 4))
        yield {'plano': p['id'], 'ini': p['ini'], 'fim': p['fim'], 'dur': p['dur'], 'tempos': usados,
               'imagens': imgs, 'motivo': '' if imgs else 'nenhum quadro lido nesse tempo'}


def quadros_do_video(video, planos_csv, recorte=RECORTE_PADRAO):
    """Compatível com quem já usava (conferir_padrao.py): as imagens de todos os planos, em ordem.
    Antes só entravam planos de 0,5 s ou mais, e um sim, um não (R18)."""
    for p in quadros_por_plano(video, planos_csv, recorte):
        yield from p['imagens']


def imagens_da_pasta(pasta, recorte=None):
    import cv2
    for nome in sorted(os.listdir(pasta)):
        if nome.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            img = cv2.imread(os.path.join(pasta, nome))
            if img is not None:
                yield recortar(cv2.resize(img, (LARG, ALT), interpolation=cv2.INTER_AREA), recorte)


def medidas_da_imagem(img):
    """As medidas de uma imagem BGR: saturacao_hsv, v_hsv, luma (R35: separadas), matiz_graus (circular, None
    sem cor suficiente) e cor_media (#RRGGBB, média dos pixels)."""
    import cv2
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    f = img.reshape(-1, 3).astype(np.float64) / 255
    luma = 0.299 * f[:, 2] + 0.587 * f[:, 1] + 0.114 * f[:, 0]
    s = hsv[:, :, 1].reshape(-1).astype(np.float64) / 255
    v = hsv[:, :, 2].reshape(-1).astype(np.float64) / 255
    h = hsv[:, :, 0].reshape(-1).astype(np.float64) * 2
    passo = max(1, len(h) // 4000)   # matiz em até ~4000 pixels (a média circular é feita em Python)
    pesos = (s * (v > 0.1))[::passo]
    matiz = matiz_circular(list(h[::passo]), list(pesos), peso_minimo=SAT_MIN_MATIZ)
    m = f.mean(axis=0)
    return {'saturacao_hsv': float(s.mean()), 'v_hsv': float(v.mean()), 'luma': float(luma.mean()),
            'matiz_graus': round(matiz, 1) if matiz is not None else None,
            'cor_media': '#%02X%02X%02X' % (int(round(m[2] * 255)), int(round(m[1] * 255)), int(round(m[0] * 255)))}


def paleta(imagens, k=10, semente=0):
    """k-means com semente fixa (R18: registrar a semente). Devolve [(#RRGGBB, fração)] da maior para a menor."""
    import cv2
    x = np.concatenate([img.reshape(-1, 3)[::7] for img in imagens]).astype(np.float32)
    k = min(k, len(np.unique(x, axis=0)), len(x))
    if k < 1:
        return []
    cv2.setRNGSeed(int(semente))
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 0.5)
    _, rotulos, centros = cv2.kmeans(x, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    fracao = np.bincount(rotulos.ravel(), minlength=k) / len(rotulos)
    return [('#%02X%02X%02X' % (int(centros[i][2]), int(centros[i][1]), int(centros[i][0])), float(fracao[i]))
            for i in np.argsort(-fracao)]


def medir(imagens, semente=0):
    """O geral de um conjunto de imagens. Chaves antigas mantidas para o conferir_padrao.py: 'saturacao' (média
    da saturação HSV da imagem) e 'brilho' (= V do HSV, o maior canal; NÃO é luma, ver 'luma')."""
    por = []
    guardadas = []
    for img in imagens:
        por.append(medidas_da_imagem(img))
        guardadas.append(img)
    if not por:
        raise SystemExit('nenhuma imagem')
    sat = [m['saturacao_hsv'] for m in por]
    matizes = [m['matiz_graus'] for m in por if m['matiz_graus'] is not None]
    pesos = [m['saturacao_hsv'] for m in por if m['matiz_graus'] is not None]
    matiz = matiz_circular(matizes, pesos, peso_minimo=0) if matizes else None
    return {'imagens': len(por), 'escopo': ESCOPO,
            'saturacao': float(np.mean(sat)), 'brilho': float(np.mean([m['v_hsv'] for m in por])),
            'v_hsv': float(np.mean([m['v_hsv'] for m in por])), 'luma': float(np.mean([m['luma'] for m in por])),
            'matiz_graus': round(matiz, 1) if matiz is not None else None,
            'saturacao_quartis': (float(np.percentile(sat, 25)), float(np.percentile(sat, 75))),
            'paleta': paleta(guardadas, 10, semente), 'semente': semente}


def medir_planos(video, planos, recorte=RECORTE_PADRAO, amostras=1, semente=0):
    """R18: uma linha por plano (todos), com as cores daquele plano, e o geral. Plano sem quadro fica com o motivo."""
    linhas, todas = [], []
    for p in quadros_por_plano(video, planos, recorte, amostras):
        lin = {k: p[k] for k in ('plano', 'ini', 'fim', 'dur', 'tempos', 'motivo')}
        if p['imagens']:
            ms = [medidas_da_imagem(img) for img in p['imagens']]
            junto = np.concatenate([img.reshape(-1, 1, 3) for img in p['imagens']])
            lin.update(medidas_da_imagem(junto))
            lin['saturacao_hsv_amostras'] = [round(m['saturacao_hsv'], 4) for m in ms]
            lin['paleta'] = paleta(p['imagens'], 3, semente)
            todas.extend(p['imagens'])
        linhas.append(lin)
    geral = medir(todas, semente) if todas else None
    return {'escopo': ESCOPO, 'espaco_de_cor': ESPACO_DE_COR, 'recorte': list(recorte) if recorte else None,
            'amostras_por_plano': amostras, 'semente': semente, 'planos': linhas, 'geral': geral,
            'planos_sem_quadro': [l['plano'] for l in linhas if l['motivo']]}


def _texto_geral(r, recorte):
    q1, q3 = r['saturacao_quartis']
    matiz = f"{r['matiz_graus']:.0f}°" if r['matiz_graus'] is not None else 'sem matiz (pouca cor)'
    return [f"cor da imagem (recorte {recorte}, sem máscara) | imagens medidas: {r['imagens']} | "
            f"saturação média {r['saturacao']:.2f} (quartis {q1:.2f}–{q3:.2f}) | V do HSV {r['v_hsv']:.2f} | "
            f"luma {r['luma']:.2f} | matiz {matiz}",
            'paleta: ' + ', '.join(f'{c} {100 * f:.0f}%' for c, f in r['paleta'])]


def main():
    ap = argparse.ArgumentParser(description='Cores da imagem, no geral e por plano.')
    ap.add_argument('entrada', help='VIDEO (com PLANOS.csv) ou PASTA de imagens')
    ap.add_argument('planos', nargs='?')
    ap.add_argument('--recorte', type=ler_recorte, default=None,
                    help='x0,y0,x1,y1 em frações (padrão: 0,0,1,0.78, sem a faixa da legenda)')
    ap.add_argument('--amostras', type=int, default=1)
    ap.add_argument('--semente', type=int, default=0)
    ap.add_argument('--saida')
    a = ap.parse_args()
    if a.amostras < 1:
        raise SystemExit('--amostras precisa ser 1 ou mais')
    if a.planos:
        recorte = a.recorte or RECORTE_PADRAO
        r = medir_planos(a.entrada, a.planos, recorte, a.amostras, a.semente)
        if r['geral'] is None:
            raise SystemExit('nenhum quadro lido em nenhum plano')
        for linha in _texto_geral(r['geral'], recorte):
            print(linha)
        for p in r['planos']:
            if p['motivo']:
                print(f"  plano {p['plano']} ({p['ini']:.2f}–{p['fim']:.2f} s): {p['motivo']}")
            else:
                matiz = f"{p['matiz_graus']:.0f}°" if p['matiz_graus'] is not None else 'sem matiz'
                print(f"  plano {p['plano']} ({p['ini']:.2f}–{p['fim']:.2f} s): {p['cor_media']} "
                      f"sat {p['saturacao_hsv']:.2f} V {p['v_hsv']:.2f} luma {p['luma']:.2f} matiz {matiz}")
        fonte = a.entrada
    else:
        recorte = a.recorte
        geral = medir(imagens_da_pasta(a.entrada, recorte), a.semente)
        r = {'escopo': ESCOPO, 'espaco_de_cor': ESPACO_DE_COR, 'recorte': list(recorte) if recorte else None,
             'semente': a.semente, 'geral': geral, 'planos': []}
        for linha in _texto_geral(geral, recorte or 'imagem inteira'):
            print(linha)
        fonte = None
    if a.saida:
        with open(a.saida, 'w', encoding='utf-8') as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        gravar_meta(a.saida, programa='medir_cores.py', entrada=os.path.abspath(a.entrada),
                    hash_entrada=hash_arquivo(fonte) if fonte else None, planos=a.planos,
                    recorte=r['recorte'], espaco_de_cor=ESPACO_DE_COR, semente=a.semente,
                    amostras_por_plano=a.amostras, escopo=ESCOPO)


if __name__ == '__main__':
    main()
