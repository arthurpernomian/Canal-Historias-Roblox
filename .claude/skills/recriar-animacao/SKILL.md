---
name: recriar-animacao
description: Use when montar ou ajustar uma cena, a movimentação dos personagens ou da câmera, um montagem.json ou um vídeo teste (B') do canal; when chega um vídeo de referência novo para estudar o estilo ou o movimento; when escrever prompts de imagem de cenas ou personagens; or when o usuário pede para o vídeo "ficar igual" a outro.
---

# Recriar animação: o método do canal

## Princípio

Não se copia um estilo mandando "fazer igual": a IA não entende o conceito e o
resultado sai clichê. O estilo é **medido quadro a quadro**, guardado na
**biblioteca** e **validado** pelo usuário; toda cena nova sai da biblioteca,
e toda dúvida volta à **referência original**, nunca à nossa cópia (refazer em
cima do refeito vai piorando). Origem: o tutorial que o usuário mandou seguir
em 03/12/2026 (`referencias/tutorial-animacao-labs.md`).

## Montar uma cena (o caminho de sempre)

1. **Confira a biblioteca primeiro:** `cerebro/biblioteca/LEIAME.md`,
   `cerebro/biblioteca/movimento.md` (a receita) e `cerebro/biblioteca/estilo.md` (o jeito, os
   personagens, as cores e os modelos de prompt). Use o que está [validado];
   o que está [proposta] serve, mas diga ao usuário que ainda não foi aprovado.
2. **Imagens:** cenário vazio + personagem recortado com fundo transparente,
   pelos modelos de prompt de `estilo.md`. Você escreve o prompt completo; o
   usuário gera e manda (decisão de 03/12/2026: nada de gerar imagem pela
   ElevenLabs; evitar o OpenArt). Os prompts vão para
   `roteiros/<vídeo>/imagens.md`.
3. **Montagem:** um plano por linha do `roteiro.md` (frase ou meia frase). No
   `montagem.json`: `"base": "cerebro/modelo/montagem-base.json"` (a câmera,
   a legenda, a voz e a música do vídeo modelo), a expressão da frase em cada
   plano, ações e trocas na proporção da receita, curva em tudo o que se mexe
   e o desfoque de movimento ligado. Os nomes de cada movimento estão em
   `movimento.md`, parte 5, e no vídeo `cerebro/biblioteca/catalogo/movimentos.mp4`.
4. **Teste (B'):** `python3 -I ferramentas/montar_teste.py PASTA --previa`
   para conferir os quadros; depois sem `--previa`.
5. **Confira com números:** `python3 -I ferramentas/conferir_padrao.py
   VIDEO.mp4` mede o B' (cortes por minuto, plano mediano, soco, deriva,
   personagens, cores, volume, música, ritmo da voz) e compara com os alvos do
   canal (`cerebro/modelo/alvos.json`). Regra fora: corrija a montagem, não o
   número; mudar um alvo é decisão do usuário.
6. **Mostre ao usuário.** Aprovou: marque [validado] na biblioteca, com a data
   (e em `DECISOES.md`). Pediu mudança: corrija e anote o porquê.

## Referência nova (vídeo que o usuário mandou)

1. Arquivo no scratchpad, numa pasta nova (`python3 -I` sempre). Medir:
   ```
   python3 -I ferramentas/medir_movimento.py VIDEO analises/NN-canal-titulo/movimento
   python3 -I ferramentas/medir_cores.py VIDEO analises/NN-canal-titulo/movimento/planos.csv > analises/NN-canal-titulo/movimento/cores.txt
   ```
   Comprima o `quadros.csv` (`gzip -9`). Precisa do OpenCV
   (`pip install opencv-python-headless`).
2. Olhe os quadros de alguns planos de cada classe antes de confiar nos
   números (fundo animado e câmera 3D contam como "resto").
3. Ponha a coluna nova na tabela de `cerebro/biblioteca/movimento.md` e reveja "o que
   se repete e o que muda". **Um vídeo só não muda a receita:** mostre a
   comparação ao usuário; mudar a receita é decisão dele.
4. Se o usuário quiser o C completo, siga o método B → C (`docs/metodo-b-para-c.md`).

## Referência rápida

| Preciso de | Onde |
|---|---|
| Números da câmera e dos personagens | `cerebro/biblioteca/movimento.md`, partes 1 e 3 |
| Qual curva usar | `cerebro/biblioteca/movimento.md`, parte 4; simulador em `cerebro/biblioteca/biblioteca-visual.html` |
| Nome do movimento no json | `cerebro/biblioteca/movimento.md`, parte 5 |
| Prompt de cenário vazio ou folha de personagem | `cerebro/biblioteca/estilo.md`, parte 6 |
| Expressão para cada emoção | `cerebro/biblioteca/estilo.md`, parte 3 |
| Peças do Kromo | `python3 -I ferramentas/avatar_pecas.py producao/avatar/oficial PASTA` |
| Medidas de cada referência | `analises/<pasta>/movimento/` |

## Erros comuns

| Erro | Certo |
|---|---|
| Pedir ao gerador "no estilo do canal X" ou copiar uma cena da referência | Descrever o nosso estilo com as palavras de `estilo.md`; da referência, só números |
| Câmera parada nos planos "parados" | A deriva lenta da receita em todo plano sem zoom próprio |
| Transição ou fusão na troca de expressão | Troca seca na palavra-chave; fusão só em transformação |
| Personagem que precisa se mexer desenhado dentro do cenário | Cenário vazio + personagem recortado |
| Mudar a receita porque um vídeo novo é diferente | Pôr na tabela, comparar e perguntar ao usuário |
| Ajustar a cena olhando o nosso teste anterior | Comparar sempre com a referência original medida |
| Movimento linear em personagem | Curva da tabela (entrada: passa e volta; saída: ease in; pulo: estalo) |
