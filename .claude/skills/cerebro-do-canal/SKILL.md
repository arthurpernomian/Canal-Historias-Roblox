---
name: cerebro-do-canal
description: Use when chega uma ideia nova de vídeo para o canal, de qualquer tema (escola, terror, fantasma, curiosidade, "e se...", mistério, aventura, magia, espaço, games); when o usuário pede a ficha de estilo, a base da história, os prompts das imagens ou o plano de cena de um vídeo novo; or when um tema parece pedir "outro estilo", outro clima ou outra luz.
---

# O cérebro do canal

> **25/12/2026:** a identidade 2D foi apagada (`cerebro/prompt.md`, `cerebro/chatgpt/` e as imagens não existem mais). Os passos de prompt de imagem abaixo ficam só como histórico; todo vídeo novo é 3D.

## Princípio

O tema muda a luz, as cores, os cenários, os personagens, a música e os
efeitos. **O estilo não muda.** Tudo o que garante isso está em `cerebro/`
(mapa: `cerebro/LEIAME.md`). Terror, curiosidade ou escola: o mesmo canal.

## O caminho, na ordem

1. **Leia** `cerebro/regras.md`, `cerebro/retencao.md` (Shorts:
   `cerebro/shorts/identidade.md`), `cerebro/temas.md`, `cerebro/prompt.md` e
   `cerebro/biblioteca/LEIAME.md`; para escolher peças, cenários, objetos e
   planos, a `cerebro/biblioteca/biblioteca.json` (ou as pranchas).
2. **Ficha de estilo + base da história** (`temas.md`, parte 6; o modelo da
   base é a `roteiros/01-zero-vira-zumbi/historia.md`), no começo da
   `roteiros/NN-nome/historia.md`. Tema principal e de apoio saem da tabela de
   `temas.md`; um tema que não está lá usa o mais parecido, anotado na ficha.
   Desde 11/12/2026 o usuário não aprova mais a base nem o roteiro ("Não precisa
   mais pedir aprovação... Me peça apenas as imagens"): eu decido, sigo e aviso;
   ao usuário só vão os pedidos de imagem.
3. **Roteiro** em partes, como no `plano.md` do vídeo 01.
4. **`imagens.md`** do vídeo: um prompt por imagem, pela receita abaixo. O que
   a biblioteca já tem (peças do Kromo, cenários prontos) não se gera de novo.
5. **Plano de cena** (`montagem.json`): começa com `"base":
   "cerebro/modelo/montagem-base.json"` (a receita do vídeo modelo, que o
   usuário aprovou) e só escreve o que é do vídeo: roteiro, narração, músicas,
   palavras-chave da legenda e planos. Os planos saem dos planos-tipo da
   biblioteca (`biblioteca.json`, parte `planos_tipo`). Depois, teste com a
   skill `recriar-animacao`.
6. **Conferência:** `python3 -I ferramentas/conferir_padrao.py VIDEO.mp4`.
   Só mostre ao usuário o vídeo que passou; regra fora: corrija a montagem,
   não o número.

## O modelo está aprovado: produção em série

O usuário aprovou o vídeo modelo em 03/12/2026 e pediu conteúdo em massa,
com o estilo preservado ao longo do tempo (`cerebro/regras.md`, parte 0).

| Pensamento | O que fazer |
|---|---|
| "Este vídeo fica melhor com outra câmera, outra legenda, outro tratamento de voz" | A receita é a `montagem-base.json`. Proponha a mudança ao usuário; não escreva números da receita no json do vídeo |
| "A conferência reprovou, mas o vídeo está bom" | Corrija a montagem (mais cortes, outro plano, as cores), não o alvo. Mudar um alvo é decisão do usuário |
| "O tema novo pede outro visual" | A linha do tema muda a luz e as cores; o bloco de estilo e a receita da montagem, não |

## A receita de todo prompt de imagem

Três partes, nesta ordem, separadas por uma linha em branco:

1. **A linha do tema**, copiada inteira da tabela de `temas.md` (só em
   cenários e cenas completas; folhas e objetos não levam).
2. **O que a imagem mostra**, com um modelo de `prompt.md` (parte 4). Aqui
   entram: a frase da imagem anexada, a descrição fixa dos personagens e
   **tudo o que a cena não pode ter** ("sem números no relógio", "sem nomes de
   países").
3. **O bloco de estilo** do tipo de imagem (`prompt.md`, parte 3), copiado
   inteiro. É sempre o último parágrafo.

Exemplos prontos: `temas.md`, parte 7 (terror e curiosidade).

## O bloco de estilo não muda. Nunca.

Nem uma palavra, em nenhum tema. Escrever "clima de terror para crianças",
"misterioso" ou "sem bandeiras" dentro dele quebra a regra, mesmo que pareça
melhorar a cena.

| Pensamento | O que fazer |
|---|---|
| "O terror pede outro clima; vou trocar o 'nada assustador'" | O clima vem da linha do tema `terror`, que já diz "friozinho na barriga, mas nada assustador de verdade". O bloco fica |
| "Esta cena precisa de uma proibição a mais" | Vai na descrição (parte 2), antes do bloco |
| "Quero luz de fim de tarde (ou de noite) nesta cena" | A luz é da linha do tema. Use a linha do tema de apoio da ficha; não invente luz na descrição |
| "A criatura precisa assustar de verdade para funcionar" | Criaturas de blocos, bobas e fofas; o medo vem da situação (`temas.md`, parte 3) |
| "Esse tema não está na tabela" | O mais parecido, anotado na ficha; tema novo é [proposta] ao usuário |
| "A faixa ou a placa precisa do nome escrito" | Nenhuma imagem leva texto: o nome entra na edição |

**Sinais de que você saiu do cérebro:** um parágrafo "Estilo:" que não é igual
ao de `prompt.md`; "Luz e cores:" escrito à mão; uma cena sem a linha do tema;
o Kromo sem a descrição fixa ou sem a imagem de referência.

## Antes de mostrar ao usuário

- `python3 -I -m pytest -q ferramentas/test_cerebro.py`: confere os prompts
  das `imagens.md`.
- As 7 perguntas de `regras.md`, parte 7. Todas "sim".
- As 10 perguntas de `retencao.md`, parte 4 (Shorts: a lista de
  `shorts/identidade.md`). Todas "sim" ou explicadas ao usuário.
- Prompts que vão só no chat (sem `imagens.md`) seguem a mesma receita.
