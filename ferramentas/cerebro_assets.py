# Prepara as imagens do cérebro (cerebro/assets/): as peças do Kromo e os cenários, em tamanho leve,
# para a biblioteca visual e as pranchas.
#
# Uso:
#   python3 -I ferramentas/cerebro_assets.py kromo [--pecas PASTA_DAS_PECAS]
#       Refaz cerebro/assets/kromo/: cada expressão e cada pose do Kromo, recortada no personagem,
#       com 480 px de altura, em WebP. Sem --pecas, as peças saem de producao/avatar/oficial/ com o
#       ferramentas/avatar_pecas.py (numa pasta temporária).
#   python3 -I ferramentas/cerebro_assets.py cenario IMAGEM [--nome NOME]
#       Põe um cenário em cerebro/assets/cenarios/NOME.jpg (1280 x 720, JPEG). Depois, acrescente o
#       cenário na biblioteca.json (parte "cenarios").
# Depois de mudar os assets, refaça as pranchas (pranchas.py) e a biblioteca visual (biblioteca_visual.py).
import argparse
import glob
import os
import subprocess
import sys
import tempfile

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
ASSETS = os.path.join(RAIZ, 'cerebro', 'assets')
ALTURA_DA_PECA = 480
TAMANHO_DO_CENARIO = (1280, 720)


def peca_leve(origem, destino):
    im = Image.open(origem).convert('RGBA')
    im = im.crop(im.getbbox())
    im = im.resize((max(1, round(im.width * ALTURA_DA_PECA / im.height)), ALTURA_DA_PECA), Image.LANCZOS)
    im.save(destino, 'WEBP', quality=82, method=6)


def kromo(pecas=None, saida=os.path.join(ASSETS, 'kromo')):
    with tempfile.TemporaryDirectory() as tmp:
        if not pecas:
            pecas = os.path.join(tmp, 'pecas')
            subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'avatar_pecas.py'),
                            os.path.join(RAIZ, 'producao', 'avatar', 'oficial'), pecas], check=True,
                           stdout=subprocess.DEVNULL)
        os.makedirs(saida, exist_ok=True)
        feitas = []
        for arq in sorted(glob.glob(os.path.join(pecas, '*.png'))):
            nome = os.path.splitext(os.path.basename(arq))[0]
            if nome.startswith(('expressao-', 'pose-')):
                peca_leve(arq, os.path.join(saida, nome + '.webp'))
                feitas.append(nome)
    return feitas


def cenario(origem, nome=None, saida=os.path.join(ASSETS, 'cenarios')):
    os.makedirs(saida, exist_ok=True)
    nome = nome or os.path.splitext(os.path.basename(origem))[0]
    destino = os.path.join(saida, nome + '.jpg')
    Image.open(origem).convert('RGB').resize(TAMANHO_DO_CENARIO, Image.LANCZOS).save(
        destino, 'JPEG', quality=82, optimize=True)
    return destino


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='o_que', required=True)
    k = sub.add_parser('kromo')
    k.add_argument('--pecas')
    k.add_argument('--saida', default=os.path.join(ASSETS, 'kromo'))
    c = sub.add_parser('cenario')
    c.add_argument('imagem')
    c.add_argument('--nome')
    c.add_argument('--saida', default=os.path.join(ASSETS, 'cenarios'))
    a = ap.parse_args()
    if a.o_que == 'kromo':
        feitas = kromo(a.pecas, a.saida)
        print(f'{a.saida}: {len(feitas)} peças ({sum(n.startswith("expressao-") for n in feitas)} expressões, '
              f'{sum(n.startswith("pose-") for n in feitas)} poses)')
    else:
        print(cenario(a.imagem, a.nome, a.saida))


if __name__ == '__main__':
    main()
