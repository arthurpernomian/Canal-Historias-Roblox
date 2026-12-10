# A identidade dos Shorts [usuário: aprovada em 05/12/2026]

Pedido do usuário (05/12/2026): "Shorts tem que ser analisado como shorts.
Crie uma identidade visual e de conteúdo separada das de vídeos longos."

**Aprovada pelo usuário em 05/12/2026 ("aprovo").** O Kromo usa as imagens oficiais (`producao/avatar/oficial/`); as imagens de cena são de cada Short, em pé [usuário, 05/12/2026]. Continua valendo o que o
canal já decidiu: o Kromo, o bloco de estilo de `cerebro/prompt.md`, nenhum
texto nas imagens, pele de gente de verdade, nada copiado, tudo próprio para
uma criança de 8 anos, a voz 3 e as imagens geradas pelo usuário no ChatGPT.
Os números aprovados em `cerebro/modelo/alvos-short.json` e
`montagem-short.json` são só citados. Origem: `analises/03-custki-shorts/`
(`retencao-shorts.md`, 12 Shorts quadro a quadro; `LEIAME.md`, os 63).

## 1. Identidade VISUAL

**Formato:** 9:16, 1080 x 1920. Imagens próprias, nunca as do longo
[usuário, 04/12/2026].

**O mapa da tela** [observado nos 12, parte A2]

| Altura | O que vai ali |
|---|---|
| 0–10% | nada importante (barra do YouTube) |
| 10–25% | o contador, acima da cabeça |
| 15–50% | a cabeça e o rosto |
| 50–80% | o corpo; a legenda com o meio a 68% |
| 80–100% | só chão (título e canal do YouTube por cima) |

- Os 15% da direita, de 45% a 90% da altura, ficam livres (os botões). O
  personagem fica no meio da largura (Custki: sempre).

**Enquadramentos** [observado, parte A2]: close de rosto (a cabeça com 30% a
50% da altura) em 20% a 30% dos planos, nas reações e no último plano; plano
médio (corpo com 50% a 80% da altura) em uns 50%; lugar ou de cima em 10% a
25%; objeto bem de perto em uns 10%. Um ou dois personagens por quadro. O 1º
corte vai para mais perto, antes de 2,5 s.

**Cor e luz:** saturação de 0,40 a 0,65 e brilho de 0,52 a 0,75 (aprovados).
A 1ª imagem é a mais clara do Short (Custki: brilho 0,72 no começo, contra
0,64 no todo, em 10 de 12); o fim pode escurecer ou esquentar.

**Legenda** (aprovada em `montagem-short.json`): uma palavra por vez,
minúscula, Montserrat Black, branca com contorno preto, meio da tela (pé a
69%), tamanho 0,05; a palavra-chave em vermelho, no máximo 1 a cada 4. No
longo é uma frase embaixo (7,6%, pé a 90%).

**O contador do Kromo** (a nossa marca) [observado: um contador ou placar
volta em 9 de 12]: caixa verde-escura com borda verde-limão (as cores do
moletom e do tênis do Kromo), número branco; fica vermelha no perigo. Volta
pelo menos 4 vezes. Entra na edição, nunca na imagem.

**Inserções:** emoji no máximo 2 por Short, na reação mais forte (Custki: 1
em 12); balão de fala e onomatopeia, no máximo 3; efeitos fofos do tema.

**Ritmo e câmera** (aprovados, sem mudança): 2 a 3 min; 35 a 45 cortes por
minuto; planos de 1,1 a 1,7 s, nenhum acima de 3 s; soco de 2,5% em 70% dos
planos ou mais; zoom 1,2% e pan 1,6% por segundo; personagem se mexendo em
30% dos planos ou mais; −14 LUFS; música 26 dB abaixo da voz.

**Menos desenhos por folha** [usuário, 07/12/2026; regra permanente, só dos Shorts]: nos
Shorts, cada folha de personagem ou de objetos leva **no máximo 2 desenhos** (lado a lado), e
não 4; o close mais importante pode vir sozinho numa imagem. O **total de desenhos não
diminui**: a folha de 4 vira 2 folhas de 2. Motivo [observado]: na folha de 4, cada desenho
tem uns 500 a 600 pontos e fica mole quando cresce na tela em pé. Depois de conferida, toda
imagem do Short passa pelo `ferramentas/ampliar.py` (2 vezes, mais nítida) antes de montar
[usuário: "Ficou bom"]. Os longos continuam com folhas de 4. O `FOLHAS` do
`ferramentas/avatar_pecas.py` precisa aceitar a folha de 2 (ainda não aceita: fazer no
primeiro Short novo).

**O prompt em pé.** Os blocos `estilo-cena-short` e `estilo-cenario-short` já
estão em `prompt.md`: são os do longo, palavra por palavra, só com "Formato
vertical 9:16" no lugar de "Formato horizontal 16:9" (o bloco do longo pede
16:9 e não serve para imagem em pé; falta o ok do usuário). Folhas e objetos
usam os blocos do longo. O resto vai na descrição, antes do bloco:

```
[LINHA DO TEMA]

[LUGAR], em pé (retrato), visto na altura dos olhos de uma criança, [DETALHES]. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

[ESTILO: estilo-cenario-short]
```

Numa cena completa: "[QUEM], no meio da largura, com a cabeça no terço de
cima", e o bloco `estilo-cena-short`.

## 2. Identidade de CONTEÚDO

**Os tempos** [observado em 8 textos, partes B1 e B4]

| Tempo | O que acontece |
|---|---|
| 0–5 s | A regra ou a contradição, numa frase; desenhada no 1º quadro |
| 5–25 s | 2 a 5 exemplos engraçados da regra, um por imagem |
| até 20% | O problema vira do Kromo ("até que um dia, o MEU...") |
| 20–55% | Escada: tentativas, dias ou rodadas, com o contador mudando |
| 55–65% | A virada principal (a regra não era o que parecia) |
| 65–85% | A corrida final, o número no limite |
| 85–100% | A segunda revelação ou o pagamento do que foi plantado; corta |

Uma virada a cada 13 a 18 s, marcada pelo tempo ("na sexta", "naquela
noite") e por um número que muda.

**Premissas que funcionam** [observado no `historias.csv`; os grupos são
meus, poucos Shorts por grupo]: competição ou desafio ao contrário (3
Shorts, mediana de 10 milhões); o corpo muda com a regra (5, 7,6 milhões); um
número em cima de cada pessoa (7, 3,9 milhões); objeto ou poder mágico (20,
3,8 milhões); crush (8, 2,8 milhões). Todas cabem numa frase de até 20
palavras.

**Título:** a regra ou uma ordem com "NÃO", em maiúsculas, de 3 a 6
palavras, com 1 emoji (😭 o padrão). Promete o mundo, nunca a virada; a
promessa é cumprida até os 15 s. [observado em 5 títulos]

**A 1ª frase:** de 6 a 20 palavras, até 4,5 s; sem "oi", sem nome do canal,
sem "hoje vou contar"; o Kromo em primeira pessoa e no passado. [observado]

**A fala:** 200 a 235 palavras por minuto, sem as pausas do longo
(aprovado). Frases curtas; números falados.

**Plantar e pagar:** 1 ou 2 coisas plantadas até 40% que voltam nos últimos
15%. [observado em #10, #12 e #62]

**Fim:** a última fala é a revelação, a piada ou a volta do que foi
plantado, e o Short acaba em menos de 0,5 s. Quando der, a última fala
emenda na primeira (loop, como no #62). [observado]

**Chamada:** nenhuma no texto nem na imagem (os 8 textos não têm). Inscrição
só na descrição e no comentário fixado. [proposta]

**Cuidado:** a mecânica pode ser parecida; o perigo é sempre de brincadeira
(nada de morte, invasor ou gente famosa, que aparecem no Custki).

## 3. Checklist do Short

- [ ] Premissa numa frase de até 20 palavras, nossa, testada no cérebro.
- [ ] Título: maiúsculas, até 6 palavras, 1 emoji, sem contar a virada.
- [ ] 1º quadro: a regra desenhada, a imagem mais clara do Short.
- [ ] Premissa clara até 5 s; o problema é do Kromo até 20%.
- [ ] Um contador que volta 4 vezes ou mais.
- [ ] Uma virada a cada 13 a 18 s; a principal entre 55% e 65%.
- [ ] Algo plantado até 40% volta no fim; acaba na última palavra.
- [ ] Nada importante embaixo (80–100%) nem na faixa da direita.
- [ ] Legenda de uma palavra a 68%; no máximo 2 emojis.
- [ ] Cenas em pé, conferidas com as oficiais; o Kromo vem das imagens oficiais. Cenários da biblioteca fixa (`cerebro/shorts/biblioteca-fixa.md`) não se geram de novo [usuário, 10/12/2026].
- [ ] Passou no `conferir_padrao.py` (alvos de Short).
- [ ] Uma criança de 8 anos pode ver tudo; nada copiado.
