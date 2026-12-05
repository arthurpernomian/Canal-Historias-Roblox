# A identidade dos Shorts do canal [proposta, 05/12/2026]

Pedido do usuário (05/12/2026): "Shorts tem que ser analisado como shorts.
Crie uma identidade visual e de conteúdo separada das de vídeos longos."

**Tudo aqui é [proposta]: espera o ok do usuário.** Fica dentro do que já
foi decidido: o Kromo de sempre, o bloco de estilo de `cerebro/prompt.md`,
nenhum texto nas imagens, pele de gente de verdade, nada copiado, uma criança
de 8 anos pode ver tudo, a voz 3, as imagens geradas pelo usuário no ChatGPT
com prompts escritos por nós. Os números já aprovados
(`cerebro/modelo/alvos-short.json` e `montagem-short.json`) são citados, não
mudados. De onde vem cada item: `analises/03-custki-shorts/retencao-shorts.md`
(12 Shorts olhados quadro a quadro) e o `LEIAME.md` da mesma pasta (os 63).

---

## 1. Identidade VISUAL dos Shorts

**1.1 Formato.** 9:16, 1080 x 1920. O ChatGPT entrega 1024 x 1536; a montagem
corta só as beiradas [já decidido, `prompt.md`]. Imagens de Short nunca vêm
do vídeo longo, nem o contrário [usuário, 04/12/2026].

**1.2 O mapa da tela em pé** [proposta; observado nos 12 Shorts, parte A2]

| Faixa da altura | O que vai ali |
|---|---|
| 0% a 10% | Nada importante (a barra de cima do YouTube). Céu, teto |
| 10% a 25% | O **contador ou placar** (na edição), acima da cabeça |
| 15% a 50% | A **cabeça e o rosto** do personagem principal |
| 50% a 80% | O corpo; a **legenda** com o meio a 68% (pé a 69%) |
| 80% a 100% | Só chão e pés. Nada importante (título e nome do canal do YouTube) |

- **Faixa da direita:** os 15% da direita, de 45% a 90% da altura, têm os
  botões (curtir, comentar, compartilhar). Nenhum rosto, objeto da história
  ou contador ali. O personagem fica **no meio da largura**. [proposta;
  observado: Custki sempre centraliza]
- A legenda ocupa uns 25% da largura (Custki); palavra longa nunca passa de
  70% da largura, para não entrar nos botões. [proposta]

**1.3 Enquadramentos** [proposta; observado na parte A2]

| Plano | Tamanho do personagem | Quanto do Short |
|---|---|---|
| Close de rosto ou busto (reação, piada, revelação) | a cabeça com 30% a 50% da altura | 20% a 30% (já no modelo do LEIAME) |
| Plano médio (o normal) | o corpo inteiro com 50% a 80% da altura | uns 50% |
| Plano de lugar ou de cima (a regra do mundo, a multidão) | menos de 20% da altura | 10% a 25% |
| Objeto sozinho, bem de perto | o objeto enche a largura | uns 10% |

- 1 ou 2 personagens por quadro; 3 ou mais só na multidão, por 1 plano.
- O 1º corte vai para **mais perto** (lugar → rosto), entre 0,5 e 2,5 s.
- O **último plano** é um close do Kromo ou a revelação, nunca um lugar vazio.

**1.4 Cores e luz** [proposta]
- As faixas aprovadas: saturação de 0,40 a 0,65 e brilho de 0,52 a 0,75
  (`alvos-short.json`). Custki: 0,42 e 0,64, iguais ao longo dele.
- **Os primeiros 3 s são a cena mais clara do Short** (dia, luz cheia; Custki:
  brilho 0,72 no começo contra 0,64 no todo, em 10 de 12). O fim pode ficar
  mais escuro ou mais quente (noite, pôr do sol), como em 8 de 12.
- A linha do tema (`temas.md`) continua valendo; o Short só escolhe, para a
  1ª imagem, o momento mais claro do tema.

**1.5 A legenda do Short** [já aprovado em `montagem-short.json`: uma palavra
no meio da tela, pé a 69%, tamanho 0,05]
- Uma palavra de cada vez, minúscula, Montserrat Black, branca com contorno
  preto, a palavra-chave em vermelho. É a diferença mais visível para o longo
  (no longo: frase, 7,6% da altura, pé a 90%).
- Palavras em vermelho: a regra, o número, o nome do perigo. No máximo 1 a
  cada 4 palavras. [proposta]

**1.6 O contador do Kromo** (a nossa marca nos Shorts) [proposta; observado:
um contador ou placar que volta em 9 de 12 Shorts do Custki]
- Toda história tem um número que volta pelo menos 4 vezes (já no modelo):
  horas, dias, metros, pontos, dinheiro.
- O nosso desenho é próprio: caixa **verde-escura com borda verde-limão** (as
  cores do moletom e da sola do tênis do Kromo), número branco em Montserrat
  Black; **fica vermelha** quando chega no perigo. Entra pela edição, nunca na
  imagem.
- Fica acima da cabeça de quem o número é (10% a 25% da altura).

**1.7 Inserções** [proposta]
- Emoji na tela: no máximo 2 por Short, só na reação mais forte, ao lado do
  rosto (Custki: raro, 1 em 12).
- Balão de fala e onomatopeia: no máximo 3 por Short, na edição.
- Efeitos: os do tema (brilho, fumaça de desenho, faíscas), sempre fofos.

**1.8 Ritmo e câmera** [já aprovados em `alvos-short.json`; não mudam aqui]
2 a 3 min; 35 a 45 cortes por minuto; plano mediano de 1,1 a 1,7 s, nenhum
acima de 3 s; soco de 2,5% em todo corte (70% dos planos ou mais); zoom de
1,2% e pan de 1,6% da largura por segundo; personagem se mexendo em 30% dos
planos ou mais; −14 LUFS; música uns 26 dB abaixo da voz.

**1.9 Como escrever o prompt de uma imagem EM PÉ** [proposta]

Os blocos `estilo-cena-short` e `estilo-cenario-short` já existem em
`prompt.md` (parte 3): são os blocos do longo palavra por palavra, só com
"Formato vertical 9:16" no lugar de "Formato horizontal 16:9", porque o bloco
do longo pede 16:9 e não serve para imagem em pé [já escrito como "minha
escolha"; esta proposta pede o ok do usuário]. Folhas e objetos usam os
blocos do longo. O que muda é a **descrição**, antes do bloco: ela diz onde
fica cada coisa na tela em pé.

Cenário vazio em pé (bloco `estilo-cenario-short`):
```
[LINHA DO TEMA]

[LUGAR], em pé (retrato), visto na altura dos olhos de uma criança, [DETALHES DO LUGAR]. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio da imagem, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo da imagem; no alto, céu ou parede lisa. Nada importante na beirada da direita.

[ESTILO]
```

Cena completa em pé (bloco `estilo-cena-short`):
```
[LINHA DO TEMA]

[O QUE A CENA MOSTRA E ONDE], em pé (retrato), visto [ÂNGULO]. [QUEM ESTÁ NA CENA, COM A DESCRIÇÃO FIXA DE CADA UM], no meio da largura da imagem, com a cabeça no terço de cima. [DETALHES DO MOMENTO]. O chão ocupa só a quinta parte de baixo; nada importante na beirada da direita.

[ESTILO]
```

O Kromo e os outros personagens continuam vindo das folhas recortadas (fundo
transparente), postos por cima do cenário em pé na montagem.
