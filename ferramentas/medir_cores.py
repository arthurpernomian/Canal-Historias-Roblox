# Mede as cores: a saturação e o brilho médios (de 0 a 1) e uma paleta de 10 cores.
#
# Uso:
#   python3 -I ferramentas/medir_cores.py VIDEO PLANOS.csv   (o quadro do meio de cada plano,
#       com o planos.csv do medir_movimento.py; a faixa da legenda fica de fora)
#   python3 -I ferramentas/medir_cores.py PASTA_DE_IMAGENS   (cada imagem da pasta)
# Serve para comparar as imagens do canal com os vídeos de referência: no Custki, a saturação
# média é de 0,43 a 0,50 (cerebro/biblioteca/estilo.md).
# Precisa do OpenCV: pip install opencv-python-headless
import csv
import os
import subprocess
import sys

import numpy as np

LARG, ALT = 160, 90


def quadros_do_video(video, planos_csv):
    planos = [p for p in csv.DictReader(open(planos_csv)) if float(p['duracao']) >= 0.5]
    for p in planos[::2]:
        t = (float(p['inicio']) + float(p['fim'])) / 2
        b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1',
                            '-vf', f'scale={LARG}:{ALT}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                           capture_output=True).stdout
        if len(b) == LARG * ALT * 3:
            yield np.frombuffer(b, np.uint8).reshape(ALT, LARG, 3)[:70]


def imagens_da_pasta(pasta):
    import cv2
    for nome in sorted(os.listdir(pasta)):
        if nome.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            img = cv2.imread(os.path.join(pasta, nome))
            if img is not None:
                yield cv2.resize(img, (LARG, ALT), interpolation=cv2.INTER_AREA)


def medir(imagens):
    import cv2
    sat, bri, amostras = [], [], []
    for img in imagens:
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        sat.append(hsv[:, :, 1].mean() / 255)
        bri.append(hsv[:, :, 2].mean() / 255)
        amostras.append(img.reshape(-1, 3)[::7])
    if not sat:
        raise SystemExit('nenhuma imagem')
    x = np.concatenate(amostras).astype(np.float32)
    k = min(10, len(x))
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 0.5)
    _, rotulos, centros = cv2.kmeans(x, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    fracao = np.bincount(rotulos.ravel(), minlength=k) / len(rotulos)
    paleta = [('#%02X%02X%02X' % (int(centros[i][2]), int(centros[i][1]), int(centros[i][0])), float(fracao[i]))
              for i in np.argsort(-fracao)]
    return {'imagens': len(sat), 'saturacao': float(np.mean(sat)), 'brilho': float(np.mean(bri)),
            'saturacao_quartis': (float(np.percentile(sat, 25)), float(np.percentile(sat, 75))),
            'paleta': paleta}


def main():
    if len(sys.argv) == 3:
        r = medir(quadros_do_video(sys.argv[1], sys.argv[2]))
    elif len(sys.argv) == 2:
        r = medir(imagens_da_pasta(sys.argv[1]))
    else:
        raise SystemExit(__doc__ or 'uso: medir_cores.py VIDEO PLANOS.csv | medir_cores.py PASTA')
    q1, q3 = r['saturacao_quartis']
    print(f"imagens medidas: {r['imagens']} | saturação média {r['saturacao']:.2f} (quartis {q1:.2f}–{q3:.2f}) "
          f"| brilho médio {r['brilho']:.2f}")
    print('paleta: ' + ', '.join(f'{c} {100 * f:.0f}%' for c, f in r['paleta']))


if __name__ == '__main__':
    main()
