"""Prepara as peças recortadas para a montagem: o avatar e os personagens das cenas.

Uso:
    python3 -I ferramentas/avatar_pecas.py producao/avatar/oficial PASTA_SAIDA
    python3 -I ferramentas/avatar_pecas.py PASTA [PASTA ...] PASTA_SAIDA
        (várias pastas de entrada: as peças de todas vão para a mesma saída; por exemplo,
        producao/avatar/oficial e roteiros/01-zero-vira-zumbi/imagens, com a folha da aluna)

O que faz, em cada imagem com fundo transparente:
- apaga a névoa quase invisível e os pontinhos soltos em volta do personagem
  (fica só o personagem, com 3 px de borda suave);
- deixa o corpo 100% opaco (o ChatGPT entrega com alfa de 251 a 254);
- pinta os pixels transparentes com a cor da borda mais próxima, para não
  aparecer contorno colorido quando a imagem é aumentada ou diminuída;
- corta as folhas 2x2 (as de expressões e a folha da aluna do vídeo 01) em 4 arquivos,
  com os nomes da lista FOLHAS.

As imagens sem transparência (a folha de 4 vistas, os cenários) são copiadas sem mudança.
Salve a saída fora do repositório (no scratchpad): ela sai de novo a qualquer
momento com este script.
"""
import os
import shutil
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

# O nome de cada peça de uma folha 2x2 (é o que vai em "peca" no montagem.json), na ordem de
# leitura: em cima à esquerda, em cima à direita, embaixo à esquerda, embaixo à direita.
FOLHAS = {
    # lote 4 (04/12/2026): em cima à esquerda, em cima à direita, embaixo à esquerda, embaixo à direita
    "folha-adultos-poses.png": ["vigia-lanterna", "dj-bracos-cruzados", "policial-bracos-cruzados", "avo-acenando"],
    "folha-gente-de-novo-poses.png": ["kaua-gente-comemorando", "kaua-gente-rindo-caido", "duda-roxo-nervosa", "duda-roxo-andando"],
    "folha-lembrancas-poses.png": ["kromo-pequeno-pensando", "duda-pequena-chorando", "rimaldo-menino-zumbi", "rimaldo-menino-gente"],
    "folha-mae-expressoes.png": ["mae-chorando-feliz", "mae-desconfiada", "mae-chocada", "mae-orgulhosa"],
    "folha-mae-poses.png": ["mae-telefone-chorando", "mae-brava", "mae-brocolis", "mae-pijama-susto"],
    "folha-professora-poses.png": ["professora-lousa", "professora-provas-rindo", "professora-brava", "professora-corrigindo"],
    "folha-vigia-poses.png": ["vigia-procurando", "vigia-andador", "vigia-sentado-cansado", "vigia-gritando"],
    "folha-vitorio-zumbi-poses.png": ["vitorio-zumbi-panico", "vitorio-zumbi-babando", "vitorio-zumbi-andando", "vitorio-zumbi-caido"],
    "folha-zumbizinha-poses.png": ["zumbizinha-assustada", "zumbizinha-triste", "zumbizinha-sentada", "zumbizinha-correndo"],
    "expressoes-apaixonado-piscando-pensativo-confiante.png":
        ["expressao-apaixonado", "expressao-piscando", "expressao-pensativo", "expressao-confiante"],
    "expressoes-bravo-triste-chorando-surpreso.png":
        ["expressao-bravo", "expressao-triste", "expressao-chorando", "expressao-surpreso"],
    "expressoes-feliz-rindo-assustado-envergonhado.png":
        ["expressao-feliz", "expressao-rindo", "expressao-assustado", "expressao-envergonhado"],
    # o Kromo zumbi (pedido 6 do avatar, feito no ChatGPT em 03/12/2026)
    "expressoes-zumbi-bobo-surpreso-triste-bravo.png":
        ["expressao-zumbi-bobo", "expressao-zumbi-surpreso", "expressao-zumbi-triste", "expressao-zumbi-bravo"],
    "expressoes-zumbi-envergonhado-pensativo-assustado-feliz.png":
        ["expressao-zumbi-envergonhado", "expressao-zumbi-pensativo", "expressao-zumbi-assustado",
         "expressao-zumbi-feliz"],
    # a aluna do zero, do vídeo 01 (roteiros/01-zero-vira-zumbi/imagens/folha-aluna.png)
    "folha-aluna.png":
        ["aluna-gritando", "aluna-virando-zumbi", "aluna-zumbi", "aluna-zumbi-andando"],
    # as folhas do vídeo 01 (lotes 1 e 2, geradas no ChatGPT e conferidas em 04/12/2026)
    "expressoes-zumbi-chorando-apaixonado-babando-dormindo.png":
        ["expressao-zumbi-chorando", "expressao-zumbi-apaixonado", "expressao-zumbi-babando", "expressao-zumbi-dormindo"],
    "folha-vitorio-poses.png":
        ["vitorio-andando", "vitorio-apontando", "vitorio-discursando", "vitorio-fugindo"],
    "folha-vitorio-expressoes-1.png":
        ["vitorio-sorrindo", "vitorio-bravo", "vitorio-desconfiado", "vitorio-ganancioso"],
    "folha-vitorio-expressoes-2.png":
        ["vitorio-simpatico", "vitorio-nervoso", "vitorio-rindo", "vitorio-em-panico"],
    "folha-rimaldo-poses.png":
        ["rimaldo-relogio", "rimaldo-rimando", "rimaldo-sentado", "rimaldo-andando"],
    "folha-rimaldo-expressoes-1.png":
        ["rimaldo-rimando-contente", "rimaldo-bronca", "rimaldo-sabio", "rimaldo-triste"],
    "folha-rimaldo-expressoes-2.png":
        ["rimaldo-serio", "rimaldo-rindo", "rimaldo-acenando", "rimaldo-piscando"],
    "folha-duda-poses.png":
        ["duda-andando", "duda-microfone", "duda-bracos-cruzados", "duda-corrigindo"],
    "folha-duda-expressoes-1.png":
        ["duda-seria", "duda-brava", "duda-surpresa", "duda-triste"],
    "folha-duda-expressoes-2.png":
        ["duda-nervosa", "duda-quase-rindo", "duda-envergonhada", "duda-rindo"],
    "folha-duda-expressoes-3.png":
        ["duda-assustada", "duda-concentrada", "duda-palida", "duda-pensativa"],
    "folha-duda-expressoes-4.png":
        ["duda-feliz", "duda-orgulhosa", "duda-desconfiada", "duda-determinada"],
    "folha-diretora-poses.png":
        ["diretora-megafone", "diretora-acusando", "diretora-andando", "diretora-susto"],
    "folha-diretora-expressoes-1.png":
        ["diretora-brava", "diretora-desconfiada", "diretora-chocada", "diretora-confusa"],
    "folha-diretora-expressoes-2.png":
        ["diretora-seria", "diretora-cansada", "diretora-ofendida", "diretora-satisfeita"],
    "folha-kaua-poses.png":
        ["kaua-andando", "kaua-dormindo-em-pe", "kaua-envelopes", "kaua-barreira"],
    "folha-kaua-expressoes-1.png":
        ["kaua-feliz", "kaua-olhos-arregalados", "kaua-rindo", "kaua-dormindo"],
    "folha-kaua-expressoes-2.png":
        ["kaua-orgulhoso", "kaua-confuso", "kaua-explicando", "kaua-serio"],
    "folha-alunos-zumbis.png":
        ["aluno-zumbi-andando", "aluna-zumbi-seria", "aluno-zumbi-gargalhando", "aluna-zumbi-brocolis"],
    "folha-alunos-gente.png":
        ["aluno-apontando", "aluna-rindo", "aluno-perguntando", "aluna-coxinhas"],
    "folha-homem-misterioso.png":
        ["misterioso-esbarrando", "misterioso-indo-embora", "misterioso-jornal", "misterioso-ponta-dos-pes"],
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


def main(entradas, saida):
    os.makedirs(saida, exist_ok=True)
    for entrada in entradas:
        processar_pasta(entrada, saida)


def processar_pasta(entrada, saida):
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
                sys.exit(f"{nome}: esperava 4 desenhos, achei {len(partes)}")
            centros = [ndi.center_of_mass(p) for p in partes]
            meio = rgba.shape[0] / 2
            ordem = sorted(range(4), key=lambda i: (centros[i][0] > meio, centros[i][1]))
            for peca, i in zip(FOLHAS[nome], ordem):
                manter = ndi.binary_dilation(partes[i], iterations=BORDA)
                limpa = limpar(rgba, manter)
                ys, xs = np.nonzero(manter)
                y0, y1 = max(ys.min() - MARGEM, 0), min(ys.max() + MARGEM + 1, rgba.shape[0])
                x0, x1 = max(xs.min() - MARGEM, 0), min(xs.max() + MARGEM + 1, rgba.shape[1])
                salvar(limpa[y0:y1, x0:x1], os.path.join(saida, f"{peca}.png"))
        else:
            manter = ndi.binary_dilation(np.any(partes, axis=0), iterations=BORDA)
            salvar(limpar(rgba, manter), os.path.join(saida, nome))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1:-1], sys.argv[-1])
