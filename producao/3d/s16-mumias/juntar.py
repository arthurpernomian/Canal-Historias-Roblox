"""Junta os planos do S16 numa sequência só (q00001.png...), cada um no tempo da narração (roteiros/s16-muro-dos-monstros/planos.md).
Os quadros são ligados (hard link), sem copiar. Plano com menos quadros que o tempo dele: repete o último. Plano que falta: um quadro cinza
com o nome dele (para dar para montar uma prévia antes de tudo pronto). Uso: python juntar.py SAIDA [--qps 30]"""
import os
import sys

from PIL import Image, ImageDraw

R = 'C:/Users/Pichau/Desktop/Projetos/Kromo3D/render-s16'
# (início em s, pasta, primeiro quadro da pasta)
PLANOS = [(0.0, 'cena1-final', 1), (6.333, 'p-cavando', 1), (7.77, 'kromo-final', 1), (10.64, 'p-kromo2', 1), (13.59, 'p-radio', 1),
          (19.52, 'p-escadas', 1), (23.22, 'p-tunel', 1), (26.13, 'p-torre', 1), (29.72, 'p-cavando2', 1), (33.26, 'p-livro', 1),
          (38.49, 'p-gigante', 1), (41.40, 'p-joelho', 1), (43.32, 'p-olha', 1), (47.09, 'p-rostos', 1), (54.53, 'p-fracos', 1),
          (56.93, 'p-para', 1), (59.40, 'p-senta', 1), (62.46, 'po-final', 1), (66.80, 'p-fenda', 1), (72.56, 'p-corredor', 1),
          (75.25, 'p-sala', 1), (78.95, 'p-conversa1', 1), (82.54, 'p-conversa2', 1), (87.32, 'p-conversa3', 1), (89.95, 'p-conversa4', 1),
          (93.68, 'p-entende', 1), (98.25, 'po-final', 20), (101.87, 'p-muro', 1), (106.22, 'p-noite', 1), (108.22, 'p-roubo', 1)]
FIM = 111.9


def main():
    saida = sys.argv[1]
    qps = int(sys.argv[sys.argv.index('--qps') + 1]) if '--qps' in sys.argv else 30
    os.makedirs(saida, exist_ok=True)
    for f in os.listdir(saida):
        os.remove(os.path.join(saida, f))
    n = 1
    falta = []
    for k, (t0, pasta, q0) in enumerate(PLANOS):
        t1 = PLANOS[k + 1][0] if k + 1 < len(PLANOS) else FIM
        quantos = round(t1 * qps) - round(t0 * qps)
        d = os.path.join(R, pasta)
        tem = sorted(f for f in os.listdir(d) if f.startswith('q')) if os.path.isdir(d) else []
        tem = [f for f in tem if int(f[1:5]) >= q0]
        if not tem:
            falta.append(pasta)
            cinza = os.path.join(saida, f'_falta_{pasta}.png')
            im = Image.new('RGB', (1080, 1920), (60, 60, 60))
            ImageDraw.Draw(im).text((60, 900), f'falta: {pasta}', fill=(255, 255, 255))
            im.save(cinza)
        for i in range(quantos):
            alvo = os.path.join(saida, f'q{n:05d}.png')
            src = cinza if not tem else os.path.join(d, tem[min(i, len(tem) - 1)])
            os.link(src, alvo)
            n += 1
    print('quadros', n - 1, 'faltando', falta)


if __name__ == '__main__':
    main()
