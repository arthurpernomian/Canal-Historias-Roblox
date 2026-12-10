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
  com os nomes da lista FOLHAS;
- corta as folhas de 2 desenhos lado a lado (as dos Shorts, desde 10/12/2026) em 2 arquivos.
  Os nomes vêm do `folhas.json` da pasta de entrada, se houver ({"arquivo.png": ["esquerda",
  "direita"]}); ele vale só para aquela pasta e tem prioridade sobre a lista FOLHAS. A pasta
  "imagens-ampliadas" usa o folhas.json da pasta "imagens" ao lado, se não tiver o seu.

As imagens sem transparência (a folha de 4 vistas, os cenários) são copiadas sem mudança.
Salve a saída fora do repositório (no scratchpad): ela sai de novo a qualquer
momento com este script.
"""
import json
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
    # lote 5 (06/12/2026)
    "folha-kromo-pequeno-poses.png": ["kromo-pequeno-rindo-apontando", "kromo-pequeno-rindo-dobrado", "kromo-pequeno-correndo", "kromo-pequeno-envergonhado"],
    "folha-bibliotecaria-poses.png": ["bibliotecaria-gritando", "bibliotecaria-apontando", "bibliotecaria-shhh", "bibliotecaria-desconfiada"],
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
    # Short S01 (roteiros/s01-diretora-apaixonada/imagens/, geradas no ChatGPT e conferidas em 05/12/2026)
    "diretora-poses-1.png": ["s01-diretora-andando", "s01-diretora-apontando", "s01-diretora-bebendo", "s01-diretora-abraco"],
    "diretora-poses-2.png": ["s01-diretora-correndo", "s01-diretora-mergulho", "s01-diretora-bailarina", "s01-diretora-buque"],
    "diretora-poses-3.png": ["s01-diretora-cantando", "s01-diretora-tampa", "s01-diretora-abracando", "s01-diretora-confusa"],
    "diretora-apaixonada.png": ["s01-diretora-olhos-coracao", "s01-diretora-beijo", "s01-diretora-suspirando", "s01-diretora-piscando"],
    "objetos-escola.png": ["s01-garrafinha", "s01-bilhete", "s01-placa", "s01-espelho"],
    "nina-poses-1.png": ["s04-nina-skate", "s04-nina-pulando", "s04-nina-chave-de-fenda", "s04-nina-aperto-de-mao"],
    "nina-poses-2.png": ["s04-nina-baloes", "s04-nina-enchendo-balao", "s04-nina-gritando", "s04-nina-tremendo"],
    "nina-poses-3.png": ["s04-nina-caderno", "s04-nina-regua", "s04-nina-escorregando", "s04-nina-pintando"],
    "nina-poses-4.png": ["s04-nina-andando-mochila", "s04-nina-assobiando", "s04-nina-pao-de-queijo", "s04-nina-correndo"],
    "nina-poses-5.png": ["s04-nina-escondendo-rosto", "s04-nina-ponta-dos-pes", "s04-nina-susto", "s04-nina-comemorando"],
    "nina-expr-1.png": ["s04-nina-travessa", "s04-nina-convencida", "s04-nina-rindo", "s04-nina-cara-de-nada"],
    "nina-expr-2.png": ["s04-nina-assustada", "s04-nina-envergonhada", "s04-nina-descobriu", "s04-nina-timida"],
    "nina-expr-3.png": ["s04-nina-bocejando", "s04-nina-sorrisao", "s04-nina-desconfiada", "s04-nina-piscando"],
    "diretora-normal.png": ["s01-diretora-seria", "s01-diretora-brava", "s01-diretora-satisfeita", "s01-diretora-desconfiada"],
    "bia-poses.png": ["s01-bia-andando", "s01-bia-chiclete", "s01-bia-sentada", "s01-bia-rindo"],
    "bia-expr.png": ["s01-bia-confiante", "s01-bia-chocada", "s01-bia-curiosa", "s01-bia-admirada"],
    "juca-poses-1.png": ["s01-juca-tateando", "s01-juca-olhando-mao", "s01-juca-despejando", "s01-juca-joinha"],
    "juca-poses-2.png": ["s01-juca-escondendo", "s01-juca-sapo-correndo", "s01-juca-comemorando", "s01-juca-oculos"],
    "mercador.png": ["s01-mercador-oferecendo", "s01-mercador-esfregando", "s01-mercador-moedas", "s01-mercador-cochichando"],
    "alunos.png": ["s01-aluno-espirrando", "s01-aluna-olhando", "s01-aluno-surpreso", "s01-aluna-rindo"],
    "relogios.png": ["s01-relogio-torre", "s01-relogio-onze-e-meia", "s01-relogio-quase", "s01-relogio-meia-noite"],
    # Short S04 (roteiros/s04-preso-no-armario/imagens/, conferidas em 05/12/2026; as folhas da Nina nova ainda não chegaram)
    "gervasio-poses.png": ["s04-gervasio-cadeado", "s04-gervasio-chaveiro", "s04-gervasio-chave", "s04-gervasio-baloes"],
    "gervasio-expr.png": ["s04-gervasio-cantarolando", "s04-gervasio-bocejando", "s04-gervasio-surpreso", "s04-gervasio-fantasma"],
    "maes-quintal.png": ["s04-mae-kromo-emburrada", "s04-mae-nina-emburrada", "s04-mae-kromo-regando", "s04-mae-nina-varal"],
    "maes-portao.png": ["s04-mae-kromo-perguntando", "s04-mae-nina-perguntando", "s04-mae-kromo-prato", "s04-mae-nina-cafe"],
    "objetos-armario.png": ["s04-bolacha", "s04-bola", "s04-grade", "s04-lampada"],
    "objetos-casa-escola.png": ["s04-campainha", "s04-pao-de-queijo", "s04-balao-estourando", "s04-baloes"],
    # o 2 (caderno aberto) desenha a Nina antiga: não usar; o caderno aberto novo vem em outra imagem
    "objetos-caderno.png": ["s04-caderno-fechado", "s04-caderno-aberto-nina-antiga", "s04-lanterna", "s04-regua"],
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


def juntar_por_quarto(partes, forma):
    """Numa folha 2x2, junta as partes soltas (corações, notas, balões) ao desenho do seu quarto.

    Devolve uma máscara por quarto que tem alguma parte; se um quarto ficar vazio, a lista sai
    com menos de 4 e quem chamou avisa."""
    meio_y, meio_x = forma[0] / 2, forma[1] / 2
    quartos = {}
    for p in partes:
        cy, cx = ndi.center_of_mass(p)
        q = (cy > meio_y, cx > meio_x)
        quartos[q] = p if q not in quartos else (quartos[q] | p)
    return list(quartos.values())


def juntar_por_metade(partes, forma):
    """Numa folha de 2 desenhos lado a lado, junta as partes soltas ao desenho da sua metade."""
    metades = {}
    for p in partes:
        lado = ndi.center_of_mass(p)[1] > forma[1] / 2
        metades[lado] = p if lado not in metades else (metades[lado] | p)
    return list(metades.values())


def recortar(rgba, parte, caminho):
    """Salva um desenho da folha, limpo e cortado com margem."""
    manter = ndi.binary_dilation(parte, iterations=BORDA)
    limpa = limpar(rgba, manter)
    ys, xs = np.nonzero(manter)
    y0, y1 = max(ys.min() - MARGEM, 0), min(ys.max() + MARGEM + 1, rgba.shape[0])
    x0, x1 = max(xs.min() - MARGEM, 0), min(xs.max() + MARGEM + 1, rgba.shape[1])
    salvar(limpa[y0:y1, x0:x1], caminho)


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


def folhas_da_pasta(entrada):
    """O folhas.json da pasta ({"arquivo.png": ["esquerda", "direita"]}), ou {} se não houver.
    A pasta das imagens ampliadas ("imagens-ampliadas", fora do git) usa o da pasta "imagens"
    ao lado dela, se não tiver o seu: assim o ampliar.py não precisa copiar o arquivo."""
    entrada = os.path.normpath(entrada)
    candidatos = [os.path.join(entrada, "folhas.json")]
    if os.path.basename(entrada) == "imagens-ampliadas":
        candidatos.append(os.path.join(os.path.dirname(entrada), "imagens", "folhas.json"))
    for arq in candidatos:
        if os.path.exists(arq):
            with open(arq, encoding="utf-8") as f:
                return json.load(f)
    return {}


def processar_pasta(entrada, saida):
    folhas = dict(FOLHAS)
    folhas.update(folhas_da_pasta(entrada))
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
        if nome in folhas and len(folhas[nome]) == 2:
            partes = juntar_por_metade(partes, rgba.shape[:2])
            if len(partes) != 2:
                sys.exit(f"{nome}: esperava 2 desenhos, achei {len(partes)}")
            ordem = sorted(range(2), key=lambda i: ndi.center_of_mass(partes[i])[1])
            for peca, i in zip(folhas[nome], ordem):
                recortar(rgba, partes[i], os.path.join(saida, f"{peca}.png"))
        elif nome in folhas:
            if len(partes) != 4:
                partes = juntar_por_quarto(partes, rgba.shape[:2])
            if len(partes) != 4:
                sys.exit(f"{nome}: esperava 4 desenhos, achei {len(partes)}")
            centros = [ndi.center_of_mass(p) for p in partes]
            meio = rgba.shape[0] / 2
            ordem = sorted(range(4), key=lambda i: (centros[i][0] > meio, centros[i][1]))
            for peca, i in zip(folhas[nome], ordem):
                recortar(rgba, partes[i], os.path.join(saida, f"{peca}.png"))
        else:
            manter = ndi.binary_dilation(np.any(partes, axis=0), iterations=BORDA)
            salvar(limpar(rgba, manter), os.path.join(saida, nome))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1:-1], sys.argv[-1])
