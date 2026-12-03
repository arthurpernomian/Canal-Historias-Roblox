# Reduz os renders (feitos com o dobro do tamanho, para as bordas saírem lisas) ao tamanho
# final e monta a comparação com a folha oficial do Kromo.
# Uso: python3 -I finalizar.py PASTA_DOS_RENDERS FOLHA_OFICIAL.png PASTA_DE_DESTINO
import os
import sys

from PIL import Image

renders, oficial, destino = sys.argv[1:4]
os.makedirs(destino, exist_ok=True)


def reduzir(nome, tamanho):
    return Image.open(os.path.join(renders, nome)).resize(tamanho, Image.LANCZOS)


folha = reduzir('folha-2x.png', (1774, 887)).convert('RGB')
folha.save(os.path.join(destino, 'kromo-folha-codigo.png'))
of = Image.open(oficial).convert('RGB').resize((1774, 887), Image.LANCZOS)
lado = Image.new('RGB', (1774, 1774))
lado.paste(of, (0, 0))
lado.paste(folha, (0, 887))
lado.save(os.path.join(destino, 'comparacao-oficial-em-cima-codigo-embaixo.jpg'), quality=90)
reduzir('corredor-2x.png', (1920, 1080)).convert('RGB').save(os.path.join(destino, 'cena-1b-corredor.png'))
reduzir('corredor-kromo-2x.png', (1920, 1080)).convert('RGB').save(os.path.join(destino, 'corredor-com-o-kromo.png'))
reduzir('zumbi-2x.png', (1024, 1536)).save(os.path.join(destino, 'kromo-zumbi-corpo-inteiro.png'))
print('pronto:', destino)
