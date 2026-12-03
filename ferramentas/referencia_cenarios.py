# Monta a referência dos lugares e das pessoas do fundo para o projeto do ChatGPT
# (cerebro/chatgpt/referencias/04-cenarios-e-figurantes.jpg): as imagens que já temos e que estão no
# estilo do canal, sem texto e sem nome embaixo, como as folhas do Kromo.
# As cores de cada imagem são reforçadas até a saturação média de 0,42 (a regra pede 0,40 ou mais,
# medida como no ferramentas/medir_cores.py), no máximo 50% a mais.
# Quando o usuário aprovar cenários e personagens novos, gerados no ChatGPT, troque as imagens das
# listas EM_CIMA e EMBAIXO e suba a prancha de novo no projeto.
#
# Uso: python3 -I ferramentas/referencia_cenarios.py [SAIDA.jpg]
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageEnhance

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, 'cerebro', 'chatgpt', 'referencias', '04-cenarios-e-figurantes.jpg')
TESTE_20S = 'producao/testes/2026-12-03-teste-20s/imagens/'
GANCHO = 'producao/testes/2026-12-03-gancho/imagens/'
# Em cima, os lugares vazios; embaixo, os lugares com gente.
EM_CIMA = [TESTE_20S + '01-escola.jpg', GANCHO + 'rua-segunda.jpg']
EMBAIXO = [TESTE_20S + '07-corredor.jpg', TESTE_20S + '08-portao.jpg', TESTE_20S + '09-merendeira.jpg']
ALVO, MAXIMO = 0.42, 1.5
LARGURA, VAO, FUNDO = 2072, 24, (238, 240, 243)


def saturacao(img):
    """A saturação média, do jeito do medir_cores.py (a imagem reduzida para 160x90)."""
    bgr = cv2.cvtColor(np.asarray(img.convert('RGB')), cv2.COLOR_RGB2BGR)
    bgr = cv2.resize(bgr, (160, 90), interpolation=cv2.INTER_AREA)
    return float(cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)[:, :, 1].mean() / 255)


def reforcar(img, alvo=ALVO, maximo=MAXIMO):
    """Reforça as cores até a saturação alvo, sem passar do máximo. Devolve (imagem, fator)."""
    if saturacao(img) >= alvo:
        return img, 1.0
    baixo, alto = 1.0, maximo
    for _ in range(20):
        meio = (baixo + alto) / 2
        if saturacao(ImageEnhance.Color(img).enhance(meio)) < alvo:
            baixo = meio
        else:
            alto = meio
    return ImageEnhance.Color(img).enhance(alto), alto


def imagens():
    """As imagens da prancha, já reforçadas, na ordem: [(caminho, imagem, fator)]."""
    saida = []
    for rel in EM_CIMA + EMBAIXO:
        img, fator = reforcar(Image.open(os.path.join(RAIZ, rel)).convert('RGB'))
        saida.append((rel, img, fator))
    return saida


def montar(saida=SAIDA):
    ims = imagens()
    linhas = [ims[:len(EM_CIMA)], ims[len(EM_CIMA):]]
    tamanhos = []
    for linha in linhas:
        w = (LARGURA - VAO * (len(linha) + 1)) // len(linha)
        tamanhos.append((w, w * 9 // 16))
    prancha = Image.new('RGB', (LARGURA, VAO * 3 + tamanhos[0][1] + tamanhos[1][1]), FUNDO)
    y = VAO
    for linha, (w, h) in zip(linhas, tamanhos):
        for i, (_, img, _) in enumerate(linha):
            prancha.paste(img.resize((w, h), Image.LANCZOS), (VAO + i * (w + VAO), y))
        y += h + VAO
    prancha.save(saida, quality=90)
    for rel, img, fator in ims:
        print(f'{rel}: saturação {saturacao(img):.2f} (cores x{fator:.2f})')
    print(f'{saida}: {prancha.width}x{prancha.height}')


if __name__ == '__main__':
    montar(sys.argv[1] if len(sys.argv) > 1 else SAIDA)
