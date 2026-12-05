# Manual de produção de vídeos do canal

Feito em 05/12/2026 a partir do PDF do usuário "Bases_Criação_Canal_do_0"
(`docs/recebidos/Bases_Criacao_Canal_do_0.pdf`): "Preencha com as
informações que já temos e adicione no nosso manual de produção de vídeos".

O PDF tem 4 prompts: dois montam a base do canal uma vez (1A, o Guia Visual,
e 2A, o Manual de Roteiro) e dois rodam a cada vídeo (2B, o roteiro, e
depois 1B, o plano de edição). Aqui estão os 4, com os campos preenchidos
com o que o projeto já decidiu, e os resultados que já temos: o Guia Visual
e o Manual de Roteiro, um para os vídeos longos e outro para os Shorts
("Shorts tem que ser analisado como shorts", 05/12/2026).

Marcas: **[usuário]** o usuário decidiu; **[medido]** ou **[observado]**;
**[proposta]** espera resposta; **[minha escolha]**.

## Índice

1. Como o manual se liga ao resto do projeto
2. Os campos dos prompts, preenchidos
3. Guia Visual: vídeos longos (resultado do 1A)
4. Guia Visual: Shorts
5. Manual de Roteiro: vídeos longos (resultado do 2A)
6. Manual de Roteiro: Shorts
7. O caminho de cada vídeo (2B e 1B, no nosso jeito)
8. Os 4 prompts do PDF, preenchidos, para colar numa IA

## 1. Como o manual se liga ao resto do projeto

- **Aqui, o Claude faz os papéis dos 4 prompts**, nas sessões do projeto:
  as regras ficam em `cerebro/` e as skills `cerebro-do-canal` (ideia nova,
  base, roteiro, prompts) e `recriar-animacao` (cenas, movimento, montagem)
  seguem este manual. Os prompts da parte 8 servem para usar outra IA, se o
  usuário quiser.
- **O que o PDF pede e onde já está no projeto:**

| O PDF pede | Onde está |
|---|---|
| Etapa 1 do 1A: o método do vídeo da LABS | `referencias/tutorial-animacao-labs.md` e a skill `recriar-animacao` |
| Etapa 2 do 1A: a decupagem plano a plano | `analises/*/planos.csv`, `analises/*/movimento/` e a parte A de cada `analises/*/retencao.md` |
| Etapa 3 do 1A: os padrões (ritmo, paleta, movimento, texto) | `cerebro/biblioteca/movimento.md`, `cerebro/biblioteca/estilo.md`, `cerebro/modelo/alvos.json` |
| Etapa 4 do 1A: o Guia Visual | parte 3 (longos) e parte 4 (Shorts) |
| Etapa 5 do 1A: o teste | o vídeo modelo aprovado (`producao/testes/2026-12-03-primeiro-minuto/`) |
| 1B: o plano de edição cena a cena | `producao/video-01/cenas/*.jsonl` e os `montagem.json` |
| Etapas 1 e 2 do 2A: técnicas e "por que A funciona" | `cerebro/retencao.md` e `analises/*/retencao.md` |
| Etapa 3 do 2A: o modelo de roteiro | o esqueleto do C (`analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`, item 4) |
| Etapa 4 do 2A: o Manual de Roteiro | parte 5 (longos) e parte 6 (Shorts) |
| 2B: o roteiro de cada vídeo | `roteiros/NN-nome/historia.md` (base) e `roteiro.md` (narração) |

## 2. Os campos dos prompts, preenchidos

| Campo do PDF | O que o projeto já decidiu |
|---|---|
| Canal (tema e nicho) | Histórias animadas, inventadas e divertidas, no visual do Roblox, contadas pelo avatar do canal, o **Kromo**, em primeira pessoa [usuário]. Qualquer tema (escola, terror de brincadeira, curiosidade, mistério, aventura, magia, espaço, games) no mesmo estilo [usuário] |
| Público | Brasil, crianças e jovens, mais meninos [usuário]. Uma criança de 8 anos pode ver tudo (sem sangue, armas, palavrão ou susto de verdade) |
| Formato dos longos | Horizontal 16:9, 1920 × 1080, 30 quadros por segundo; uns 25 min; 3 por semana [usuário] |
| Formato dos Shorts | Em pé 9:16, 1080 × 1920; de 2 a 3 min (120 a 180 s) [usuário]; imagens próprias, nunca as do longo [usuário] |
| Tom | Extrovertido, bem-humorado, conversando com quem assiste ("você"); humor em todo bloco; crush de leve, sem beijo [usuário] |
| Ferramentas | Imagens: o usuário gera no ChatGPT com os prompts que o Claude escreve [usuário]. Voz: ElevenLabs, a voz 3 ("Kromo - narrador (voz 3)"), tratamento E [usuário]. Montagem: os scripts do projeto (`ferramentas/montar_teste.py`), sem editor manual. Música provisória de Kevin MacLeod (CC BY 4.0) e efeitos provisórios do Mixkit |
| Nada de | OpenArt (evitar), imagens feitas por código (descartadas), imagens pela ElevenLabs, créditos da ElevenLabs fora da narração, texto dentro das imagens [usuário] |
| Vídeos de referência bons | Custki: "Nesta Cidade É Proibido Cobrir o Rosto" e "Fui OBRIGADO a me CASAR com a GAROTA MAIS FEIA"; MSA: "No one has seen my real face" e "I'm A secret Star"; Tenkai Manhwa: "Renasci como um Tigre Gordo"; 63 Shorts de história do Custki. Todos no Drive do usuário. Deles, só números e jeitos de fazer [usuário] |
| Vídeos ruins | Ainda não temos (o canal não foi criado). Os testes descartados estão em `docs/PROXIMA_SESSAO.md`, parte 3 |
| Tutorial do método | O vídeo da LABS ("Esqueça CLAUDE: essa IA cria qualquer estilo de vídeo"), resumido em `referencias/tutorial-animacao-labs.md` |

## 3. Guia Visual: vídeos longos (resultado do 1A)

Fonte: `cerebro/regras.md` (partes 2 e 3), `cerebro/modelo/` (a receita e os
alvos do vídeo modelo, aprovado pelo usuário em 03/12/2026) e
`cerebro/biblioteca/movimento.md` (medidas do Custki).

**O estilo em 3 frases.** Render 3D de jogo de blocos, no visual do Roblox,
com cores vivas e luz suave, contado pelo Kromo em primeira pessoa
[usuário]. Cenários vazios com os personagens recortados por cima, para um
cenário servir a muitos cortes e o personagem se mexer [usuário]. A câmera
nunca para: deriva lenta, soco em todo corte e legenda de uma palavra
[usuário, "Dá ritmo"].

**A assinatura (o que, tirado, faz o estilo sumir):** o Kromo (moletom verde
com o capuz de cabeça de zumbi, curativo em X); o soco de 2,5% em todo
corte; a legenda minúscula Montserrat Black com palavras-chave em vermelho;
as cores vivas mesmo de noite; o corte a cada 2 s.

**Ritmo e tempo de cena** [regra; `conferir_padrao.py` reprova fora da faixa]

| Medida | Faixa | Vídeo modelo |
|---|---|---|
| Cortes por minuto | 25 a 34 | 26 |
| Plano mediano | 1,5 a 2,6 s | 2,4 s |
| Linha com mais de 4 s numa imagem | vira dois cortes | |
| Personagem se mexendo | meta: 15% dos planos ou mais | 7% |

**Câmera:** zoom base 1,06; aproxima 2% e anda 0,6% da tela por segundo;
soco de 2,5% em todo corte; os recortes andam 1,5 vez o cenário
(profundidade); curva em tudo o que se mexe e desfoque de movimento.
Ângulos variados: nunca dois seguidos no mesmo ângulo.

**Imagens.** Toda imagem: a linha do tema (de `cerebro/temas.md`) → o que a
imagem mostra → o bloco de estilo inteiro, sem mudar uma palavra
(`cerebro/prompt.md`, parte 3). Nenhuma imagem leva texto. O prompt-base de
uma cena completa:

```
[LINHA DO TEMA]

[O QUE A CENA MOSTRA: lugar, quem, ângulo, expressão; e o que a cena não pode ter]

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

Os outros tipos (cenário vazio, folha de personagem, objeto) têm o bloco
próprio em `cerebro/prompt.md`. Evitar: texto e números nas imagens, a pele
amarela do Roblox clássico (pele de gente de verdade; verde só nos zumbis),
sangue, armas, susto de verdade.

**Paleta, letra e acabamento:** saturação média de 0,40 a 0,60 e brilho de
0,52 a 0,72 [regra]; a noite e o terror também coloridos (azul, roxo,
verde). Cores do Kromo: verde do moletom, verde-limão da sola, cinza-escuro
da calça. Legenda: Montserrat Black branca, minúscula, 7,6% da altura da
tela, contorno preto, palavras-chave em vermelho #EB2328, pé a 90% da
altura. Volume final −14 LUFS; música uns 15 dB abaixo da voz.

**Transições e movimentos**

| Qual | Quando | Como fazer |
|---|---|---|
| Corte seco com soco | todo corte | automático no `montar_teste.py` |
| Troca seca na palavra-chave | o personagem muda de expressão | `"divide"` na linha |
| Fusão | só em transformação | o plano da transformação |
| Zoom em 3 degraus no rosto | revelação ou piada física | 3 planos curtos (1,2 s, 0,2 s, 0,3 s) |
| Rajada de planos de 0,4 s | o pico da ação | planos curtos seguidos |
| Personagem entra, pula, leva susto | 1 de cada 6 planos | o recorte com movimento |

**Faça / Não faça**

1. Faça um corte por frase ou meia frase.
2. Faça o Kromo sempre igual (roupa, capuz, curativo).
3. Faça um ângulo diferente a cada corte.
4. Faça a música parar de 2 a 6 s antes de piadas e revelações.
5. Faça a imagem mostrar o que está sendo dito naquele momento.
6. Não escreva números da receita no `montagem.json` do vídeo (use `"base"`).
7. Não mude o bloco de estilo por causa do tema (o tema muda a luz).
8. Não ponha texto na imagem gerada.
9. Não mostre ao usuário um vídeo que não passou no `conferir_padrao.py`.
10. Não reaproveite imagem de outro vídeo num Short.

## 4. Guia Visual: Shorts

Fonte: `cerebro/shorts/identidade.md` [proposta, espera o ok do usuário] e
`cerebro/modelo/alvos-short.json` e `montagem-short.json` [aprovados em
04/12/2026]. Medido em 12 Shorts do Custki, quadro a quadro
(`analises/03-custki-shorts/retencao-shorts.md`).

- **Formato:** em pé, 9:16, 1080 × 1920; de 2 a 3 min. Imagens próprias,
  nunca as do longo [usuário].
- **O mapa da tela:** 0–10% vazio (barra do YouTube); 10–25% o contador;
  15–50% a cabeça e o rosto; 50–80% o corpo e a legenda (meio a 68%);
  80–100% só chão. Os 15% da direita, de 45% a 90% da altura, livres (os
  botões).
- **Enquadramentos:** close de rosto em 20% a 30% dos planos; plano médio em
  uns 50%; lugar em 10% a 25%; objeto de perto em uns 10%. O 1º corte vai
  para mais perto, antes de 2,5 s.
- **Cor:** a 1ª imagem é a mais clara do Short.
- **Legenda:** uma palavra por vez no meio da tela (pé a 69%), minúscula,
  Montserrat Black; no máximo 1 palavra vermelha a cada 4.
- **O contador do Kromo:** caixa verde-escura com borda verde-limão e número
  branco, vermelha no perigo; volta pelo menos 4 vezes. Entra na edição.
- **Ritmo:** 35 a 45 cortes por minuto; planos de 1,1 a 1,7 s, nenhum acima
  de 3 s; personagem se mexendo em 30% dos planos ou mais; música 26 dB
  abaixo da voz.
- **Prompt em pé:** os blocos `estilo-cena-short` e `estilo-cenario-short` de
  `cerebro/prompt.md` (o do longo, trocando só o formato).

## 5. Manual de Roteiro: vídeos longos (resultado do 2A)

Fonte: `cerebro/retencao.md` (as regras de retenção dos vídeos do Drive),
`cerebro/regras.md` (partes 1 e 5) e o esqueleto do C do Custki
(`analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`, item 4).

**As técnicas, pelos 3 objetivos do PDF**

| Objetivo | O que fazemos | De onde vem |
|---|---|---|
| Curiosidade (ficar nos primeiros 30 s) | 1ª frase = título; os 3 primeiros segundos mostram o clímax; abrir pelo fim e parar uma ação no meio; uma pergunta presa a um objeto que se vê | Custki, MSA, Tenkai [observado] |
| Atenção (chegar ao fim) | 3 perguntas abertas sempre; re-gancho por minuto; um "mas" depois de cada vitória; prazo ou placar que muda a cada 1–2 min; quase-revelação a cada 3–4 min; virada grande entre 40% e 55%; piada a cada 30 s | os 4 vídeos [observado] |
| Interesse (querer o próximo) | pagar a pergunta grande depois de 85%; pedido de comentário com pergunta sobre a vida de quem assiste antes do epílogo; uma ponta solta pequena | Custki, MSA, Tenkai [observado] |

A curiosidade funciona porque uma pergunta sem resposta incomoda até ser
respondida (a ideia da "lacuna de informação", de George Loewenstein, 1994;
é teoria da psicologia, as regras de cima são prática de criadores). O "mas"
e o "então" no lugar do "e depois" (Trey Parker e Matt Stone) fazem cada
cena causar a próxima.

**O modelo de roteiro (uns 25 min, ~167 palavras por minuto, ~4.200
palavras)**

| Bloco | % do vídeo | Minutos | Função | Técnicas |
|---|---|---|---|---|
| Gancho | 0–2% | 0:00–0:35 | Título na 1ª frase, o clímax, ação parada | abrir pelo fim; pergunta presa a objeto |
| Mundo e regra | 2–12% | 0:35–3:00 | A premissa absurda, com piadas; o Kromo e quem ele ama | "e eu sou..."; "O motivo?" |
| Gatilho | 12–18% | 3:00–4:30 | O problema vira do Kromo; prazo dito | meta + prazo + placar |
| Desenvolvimento | 18–40% | 4:30–10:00 | Tentativas, aproximação, quase-revelações | re-gancho por minuto; "mas" |
| Virada do meio | 40–55% | 10:00–14:00 | O plano quebra; a luz muda | virada grande |
| Tudo piora | 55–70% | 14:00–17:30 | Volta à cena do gancho; o que está em jogo sobe | 3 tentativas; pista falsa |
| Clímax | 70–90% | 17:30–22:30 | As 3 perguntas fecham em cadeia | zoom em 3 degraus; música para |
| Final e epílogo | 90–100% | 22:30–25:00 | Pedido de comentário; recompensas; último quadro = primeiro | piada final curta |

**Voz e escrita:** frases curtas para serem ouvidas; o Kromo fala com
"você", em primeira pessoa e no passado; números e nomes concretos; humor em
todo bloco; português do Brasil falado, sem tradução literal; nenhuma
saudação nem "neste vídeo" na abertura. A voz é a voz 3 com o tratamento E
[usuário].

**Trava:** histórias inventadas; nada de fatos, marcas ou pessoas famosas
reais; nada copiado das referências.

**Nunca:** sangue, morte, armas, palavrão, susto de verdade; beijo; pedido
de inscrição no começo; um vídeo sem piada depois dos primeiros minutos.

**Checklist:** as 10 perguntas de `cerebro/retencao.md`, parte 4, e as de
`cerebro/regras.md`, parte 7.

## 6. Manual de Roteiro: Shorts

Fonte: `cerebro/shorts/identidade.md`, parte 2 [proposta].

| Tempo | O que acontece |
|---|---|
| 0–5 s | A regra ou a contradição numa frase de 6 a 20 palavras, desenhada no 1º quadro |
| 5–25 s | 2 a 5 exemplos engraçados da regra |
| até 20% | O problema vira do Kromo |
| 20–55% | Escada de tentativas ou dias, com o contador mudando |
| 55–65% | A virada principal |
| 65–85% | A corrida final |
| 85–100% | A segunda revelação ou o que foi plantado volta; corta na última palavra |

- Uma virada a cada 13 a 18 s; 200 a 235 palavras por minuto, sem as pausas
  do longo; 1 ou 2 coisas plantadas até 40% e pagas no fim.
- Título: a regra ou uma ordem com "NÃO", 3 a 6 palavras, maiúsculas, 1
  emoji; nunca conta a virada.
- Nenhum pedido de inscrição no texto; sem "oi" nem nome do canal.
- Checklist: `cerebro/shorts/identidade.md`, parte 3.

## 7. O caminho de cada vídeo (2B e 1B, no nosso jeito)

| Passo | O que é | Quem aprova | Onde fica |
|---|---|---|---|
| 1. Ideia | O usuário manda a ideia, ou escolhe uma do banco | usuário | `ideias/banco-de-ideias.md` |
| 2. Ficha e base (2B, etapas 1 a 3) | Ficha de estilo, ângulo, título, esqueleto em blocos | **usuário** | `roteiros/NN-nome/historia.md` |
| 3. Narração (2B, etapas 4 e 5) | O texto falado, bloco a bloco, conferido com `cerebro/retencao.md` | **usuário** | `roteiros/NN-nome/roteiro.md` |
| 4. Voz | A voz 3 (`narrar.py`); custo dito antes | **usuário** (créditos) | `producao/` |
| 5. Prompts (1B, a coluna do prompt) | Um prompt por imagem, pela receita do cérebro | — | `roteiros/NN-nome/imagens.md` |
| 6. Imagens | O usuário gera no ChatGPT; toda imagem é conferida | usuário gera | `roteiros/NN-nome/imagens/` |
| 7. Plano de cena (1B) | Linha a linha: imagem, movimento, palavras-chave | — | `producao/video-NN/cenas/*.jsonl` |
| 8. Montagem | `cenas_para_montagem.py` → `montar_teste.py` → `juntar_video.py` | — | `producao/video-NN/` |
| 9. Conferência | `conferir_padrao.py`; fora da faixa, corrige a montagem | — | — |
| 10. O vídeo | Vai ao usuário para analisar | **usuário** | — |

## 8. Os 4 prompts do PDF, preenchidos, para colar numa IA

Aqui o Claude faz esses papéis sozinho, nas sessões do projeto. Os prompts
abaixo servem para usar outra IA. O texto de cada um é o do PDF; só os
campos entre colchetes foram preenchidos.

### 1A · Visual (uma vez) — os campos

```
**CONTEXTO**
- Canal: histórias animadas, inventadas e divertidas, no visual do Roblox, contadas em primeira pessoa pelo avatar do canal, o Kromo; público: crianças e jovens do Brasil, mais meninos.
- Formato: vídeos longos narrados, 16:9, 1920 x 1080, 30 quadros por segundo, uns 25 min; e Shorts em pé, 9:16, de 2 a 3 min (analisados à parte).
- Ferramentas: ChatGPT para as imagens; ElevenLabs para a narração (voz 3); montagem por scripts próprios em Python (sem editor manual).
- Materiais:
  1. Vídeo do canal Labs: "Esqueça CLAUDE: essa IA cria qualquer estilo de vídeo".
  2. Vídeos de referência visual: Custki, "Nesta Cidade É Proibido Cobrir o Rosto" e "Fui OBRIGADO a me CASAR com a GAROTA MAIS FEIA"; MSA, "No one has seen my real face" e "I'm A secret Star"; Tenkai Manhwa, "Renasci como um Tigre Gordo"; Shorts de história do Custki.
  3. Cenas ou material que vou usar: as imagens oficiais do Kromo e as cenas do vídeo 01 ("Nesta CIDADE, quem tira ZERO vira ZUMBI").
```

O resultado que já temos: a parte 3 (longos) e a parte 4 (Shorts).

### 1B · Plano de edição (cada vídeo) — os campos

```
**GUIA VISUAL DO CANAL**
[cole a parte 3 deste manual; num Short, a parte 4]

**ROTEIRO DESTE VÍDEO**
[cole o roteiro.md aprovado do vídeo]
```

Ajuste nosso: a duração vem da voz real (uns 167 palavras por minuto, e não
2,5 por segundo), e as cenas que o guia não cobre viram pedidos de imagem
novos, para o usuário gerar no ChatGPT.

### 2A · Manual de Roteiro (uma vez) — os campos

```
**CONTEXTO**
- Canal: histórias animadas, inventadas e divertidas, no visual do Roblox, contadas em primeira pessoa pelo Kromo (uns 11 anos, extrovertido e bem-humorado). Qualquer tema (escola, terror de brincadeira, curiosidade, mistério, aventura, games), sempre no mesmo estilo.
- Público: crianças e jovens do Brasil, mais meninos; assistem pelo humor e pela pergunta "e aí, o que acontece?"; uma criança de 8 anos pode ver tudo.
- Formato: narrado, uns 25 min, 3 por semana; e Shorts de 2 a 3 min.
- Tom: leve, engraçado, falando com "você"; crush de leve, sem beijo.
- Vídeos que considero bons: os 5 vídeos longos e os Shorts do Custki listados no 1A.
- Vídeos que considero ruins ou que não funcionaram: ainda não temos (o canal não foi criado).
```

O resultado que já temos: a parte 5 (longos), a parte 6 (Shorts) e
`cerebro/retencao.md`.

### 2B · Roteiro (cada vídeo) — os campos

```
**MANUAL DE ROTEIRO DO CANAL**
[cole a parte 5 deste manual; num Short, a parte 6]

**TEMA DESTE VÍDEO**
[a ideia, como está no banco de ideias, e a ficha de estilo do vídeo]
```

Ajuste nosso: a etapa 2 (embalagem) e a 3 (estrutura) formam a
`historia.md`, que o usuário aprova; a etapa 4 e a 5 formam o `roteiro.md`,
que o usuário aprova antes da voz. Como as histórias são inventadas, o
[VERIFICAR] só aparece se entrar algum fato do mundo real.
