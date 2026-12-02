"""Prepara as peças do avatar para a montagem.

Uso:
    python3 -I ferramentas/avatar_pecas.py producao/avatar/oficial PASTA_SAIDA

O que faz, em cada imagem com fundo transparente:
- apaga a névoa quase invisível e os pontinhos soltos em volta do personagem
  (fica só o personagem, com 3 px de borda suave);
- deixa o corpo 100% opaco (o ChatGPT entrega com alfa de 251 a 254);
- pinta os pixels transparentes com a cor da borda mais próxima, para não
  aparecer contorno colorido quando a imagem é aumentada ou diminuída;
- corta as folhas de expressões (grade 2x2) em 4 arquivos, um por expressão.

A folha de 4 vistas (fundo cinza) é copiada sem mudança.
Salve a saída fora do repositório (no scratchpad): ela sai de novo a qualquer
momento com este script.
"""
import os
import shutil
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

# Ordem de leitura de cada folha: em cima à esquerda, em cima à direita,
# embaixo à esquerda, embaixo à direita.
FOLHAS = {
    "expressoes-apaixonado-piscando-pensativo-confiante.png":
        ["apaixonado", "piscando", "pensativo", "confiante"],
    "expressoes-bravo-triste-chorando-surpreso.png":
        ["bravo", "triste", "chorando", "surpreso"],
    "expressoes-feliz-rindo-assustado-envergonhado.png":
        ["feliz", "rindo", "assustado", "envergonhado"],
}
BORDA = 3    # px de borda suave mantidos em volta do personagem
MARGEM = 20  # px de folga em volta de cada expressão cortada
OPACO = 240  # a partir deste alfa, o pixel vira 100% opaco


def partes_do_personagem(alfa):
    """Máscaras das partes grandes (o personagem), sem os pontinhos soltos."""
    corpo = alfa >= 128
    rotulos, n = ndi.label(corpo)
    if n == 0:
        return []
    tamanhos = ndi.sum(corpo, rotulos, range(1, n + 1))
    return [rotulos == i + 1 for i, t in enumerate(tamanhos)
            if t >= 0.01 * tamanhos.max()]


def limpar(rgba, manter):
    """Apaga tudo fora de `manter` e acerta o alfa e a cor da borda."""
    saida = rgba.copy()
    alfa = np.where(manter, saida[..., 3], 0)
    saida[..., 3] = np.where(alfa >= OPACO, 255, alfa)
    visivel = saida[..., 3] > 0
    _, (iy, ix) = ndi.distance_transform_edt(~visivel, return_indices=True)
    saida[..., :3] = saida[iy, ix, :3]
    return saida


def salvar(rgba, caminho):
    Image.fromarray(np.ascontiguousarray(rgba)).save(caminho, optimize=True)
    print("ok", caminho)


def main(entrada, saida):
    os.makedirs(saida, exist_ok=True)
    for nome in sorted(os.listdir(entrada)):
        if not nome.endswith(".png"):
            continue
        origem = os.path.join(entrada, nome)
        img = Image.open(origem)
        if img.mode != "RGBA":
            shutil.copyfile(origem, os.path.join(saida, nome))
            print("copiado sem mudança", nome)
            continue
        rgba = np.array(img)
        partes = partes_do_personagem(rgba[..., 3])
        if not partes:
            sys.exit(f"{nome}: não achei o personagem")
        if nome in FOLHAS:
            if len(partes) != 4:
                sys.exit(f"{nome}: esperava 4 expressões, achei {len(partes)}")
            centros = [ndi.center_of_mass(p) for p in partes]
            meio = rgba.shape[0] / 2
            ordem = sorted(range(4), key=lambda i: (centros[i][0] > meio, centros[i][1]))
            for expressao, i in zip(FOLHAS[nome], ordem):
                manter = ndi.binary_dilation(partes[i], iterations=BORDA)
                limpa = limpar(rgba, manter)
                ys, xs = np.nonzero(manter)
                y0, y1 = max(ys.min() - MARGEM, 0), min(ys.max() + MARGEM + 1, rgba.shape[0])
                x0, x1 = max(xs.min() - MARGEM, 0), min(xs.max() + MARGEM + 1, rgba.shape[1])
                salvar(limpa[y0:y1, x0:x1], os.path.join(saida, f"expressao-{expressao}.png"))
        else:
            manter = ndi.binary_dilation(np.any(partes, axis=0), iterations=BORDA)
            salvar(limpar(rgba, manter), os.path.join(saida, nome))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
