# Formato: comédia e meme (Shorts animados de Roblox)

Análise de 26/12/2026 para a futura skill de produção deste formato (pedido do usuário, 26/12/2026: cada formato de
história vira uma skill, com identidade de conteúdo e identidade visual separadas).

**Vídeos (6):** `tt7721120574595927297` (TikTok, pt), `tt7718937431906602273` (TikTok, en),
`tt7715779678891511073` (TikTok, en), `tt7722719720599719175` (TikTok, pt), `cCOhE2pOf1Y` (Yoshi Roblox, en) e
`nYgD3CIy1Zw` (Leifrango, pt). Nos textos abaixo: **T21**, **T18**, **T15**, **T22**, **YO** e **LF**.

**De onde vêm os números:** análise frame a frame de todos os frames (cortes, câmera, movimento, luz e cor por plano:
`refs/medidas/<id>-planos.csv`), a fala com o tempo de cada palavra (`<id>-fala.json`) e as métricas do grupo
(`metricas-por-formato.json`, chave `comedia-meme`). O que é visual (rosto, cor, material) foi olhado nas folhas com
um frame do meio de cada plano (291 planos ao todo).

Marcas: **[medido]** saiu dos números; **[observado]** eu vi nas folhas ou li na fala; **[inferido]** é a minha
leitura.

---

## 0. Antes de tudo: o que é frágil nesta análise

1. **São só 6 vídeos, e T18 e T15 são do mesmo criador** (o mesmo narrador de moletom verde com texto nas costas
   aparece nos dois) [observado]. Na prática, são 5 jeitos de fazer.
2. **Só 3 dos 6 são comédia de verdade** [observado]: T18, T15 e YO (em inglês, de 67 a 75 s). Os 3 em português
   são outra coisa, embora tenham humor:
   - **T21** é quase um **terror com virada** (alunos que somem por um alçapão, final em suspense, "continua").
   - **T22** é uma **fábula épica** (um bicho gigante, o rei e um exército).
   - **LF** é um **romance-fábula** (duas canetas, com lei do mundo, pista do avô e final que emociona). Está muito
     perto do molde do **Kromo Lore** (`cerebro/biblia/kromo-lore.md`). Fica anotado aqui e não misturado, como o
     usuário pediu.
   Por isso, quando digo "o formato", separo **o núcleo cômico (T18, T15, YO)** do **grupo em português (T21, T22, LF)**.
3. **Não há números de desempenho** (visualizações, retenção) destes vídeos. Então dá para dizer "eles fazem assim",
   mas não "isto é o que faz dar certo" [indeterminado].
4. **A medida automática da legenda não serve aqui** [medido]: dá 0,000 no T22 (a legenda é amarela, e o programa
   procura branco) e 0,499 no LF (o chão é uma folha de caderno branca). A legenda foi descrita só pelas folhas.
5. **O "mexe_med"** (a parte da imagem que se move sem seguir a câmera) fica baixo quando o boneco é pequeno no quadro.
   Serve para comparar, não é uma medida exata de atuação.

---

# PARTE 1 — IDENTIDADE DE CONTEÚDO

## 1.1 Números do formato, vídeo por vídeo [medido]

| | T21 | T18 | T15 | T22 | YO | LF | Mediana |
|---|---|---|---|---|---|---|---|
| Idioma | pt | en | en | pt | en | pt | |
| Duração (s) | 91,6 | 75,1 | 75,1 | 130,8 | 66,5 | 169,8 | **83,4** |
| Cortes por minuto | 34,7 | 35,9 | 25,6 | 27,5 | 32,5 | 20,8 | **30,0** |
| Plano mediano (s) | 1,33 | 1,33 | 1,83 | 1,60 | 1,27 | 2,20 | **1,47** |
| Plano mais longo (s) | 6,2 (abertura) | 6,1 (canção) | 8,1 (dança) | 8,4 | 5,0 (dança) | 9,2 | |
| Palavras por minuto | 210 | 200 | 164 | 229 | 130 | 216 | |
| Sílabas por segundo, falando | 7,8 | 7,0 | 4,7 | 7,5 | 6,0 | 7,0 | **6,7** |
| A fala ocupa (% do vídeo) | 78 | 71 | 84 | 85 | **51** | 88 | **81** |
| Silêncios de mais de 0,8 s | 0 | 3 | 2 | 1 | **5** | 0 | |
| 1ª palavra (s) | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | |
| Zoom mediano por plano (%/s) | 9,7 | 15,5 | 3,6 | 6,6 | 2,7 | 7,4 | **7,0** |
| Pan mediano (unidade da ferramenta) | 6,7 | 2,3 | 1,1 | 2,6 | 2,6 | 4,9 | **2,6** |
| Planos com câmera quase parada (zoom e pan < 3) | 2/54 | 3/46 | 9/33 | 3/61 | 11/37 | 6/60 | |
| "Soco" de zoom no corte (> 5%) | 13 | 6 | 0 | 5 | 2 | 0 | |
| Movimento dentro do plano (mexe_med) | 0,131 | 0,013 | 0,027 | 0,034 | 0,070 | 0,139 | **0,075** |
| Brilho (luma) | 0,39 | 0,51 | 0,54 | 0,45 | 0,57 | **0,77** | **0,53** |
| Saturação | 0,47 | 0,64 | 0,62 | 0,50 | 0,41 | 0,32 | **0,48** |

**A velocidade da fala, com o idioma separado** (o usuário pediu, 26/12, para conferir porque o Kromo fala português)
[medido]: os 3 vídeos **em português** falam de **7,0 a 7,8 sílabas por segundo** e de 210 a 229 palavras por minuto,
quase sem pausa. É a mesma velocidade da voz do Kromo no 3D (7 sílabas por segundo). Os 3 em inglês ficam mais lentos
(4,7 a 7,0) porque **param a fala para a dança ou para a canção**. Contar palavras por minuto entre idiomas engana;
sílabas por segundo é a medida que dá para comparar.

## 1.2 Comparação com os outros formatos: a câmera é mais parada? os vídeos são mais curtos? [medido]

| Mediana | Comédia | Terror com virada | Desigualdade | Aventura |
|---|---|---|---|---|
| Vídeos | 6 | 16 | 10 | 9 |
| Duração (s) | **83** | 159 | 159 | 141 |
| Zoom por plano (%/s) | **7,0** | 13,4 | 20,3 | 18,6 |
| Pan | **2,6** | 9,6 | 8,7 | 15,7 |
| Cortes por minuto | 30,0 | 31,4 | 34,0 | 20,5 |
| Plano mediano (s) | 1,47 | 1,46 | 1,44 | 2,07 |
| Movimento dentro do plano | 0,075 | 0,049 | 0,101 | 0,103 |
| Brilho | **0,53** | 0,37 | 0,34 | 0,38 |
| Saturação | 0,48 | 0,49 | 0,51 | 0,56 |

- **Câmera mais parada: confirmado, mas só a câmera.** O zoom é metade do terror e cerca de um terço dos outros dois;
  o pan é de 1/4 a 1/6. **A montagem não é mais parada:** 30 cortes por minuto e plano de 1,47 s, igual ao terror. E
  os bonecos se mexem tanto quanto nos outros (0,075, entre o terror e a aventura). Então o ritmo vem do **corte** e
  da **piada**, não da câmera.
- **Exceção:** o T18 tem zoom de 15,5%/s: quase todo plano é uma **aproximação lenta e contínua** em cima de bonecos
  quase parados (mexe 0,013, o mais baixo). É o estilo "imagem parada que respira". Por outro lado, o T21, o mais
  terror do grupo, tem a câmera mais solta (pan 6,7 e 13 socos).
- **Vídeos mais curtos: confirmado no núcleo cômico** (67 a 75 s). O grupo em português vai de 92 a 170 s; o LF é
  mais longo que a mediana de qualquer outro formato. **Curto é traço da comédia em inglês, não de todo o grupo.**
- **Mais claro: confirmado** (0,53 contra 0,34 a 0,38). Mas o T21, que se passa dentro de uma escola, tem 0,39, igual
  ao terror. **O que deixa claro é o céu de dia e o chão branco, não o gênero.**

## 1.3 O molde da história, passo a passo, com onde cai (% do vídeo, pelos tempos das palavras)

| Passo | O que acontece | Onde cai | Em quantos |
|---|---|---|---|
| **1. A regra da cidade** | A 1ª frase começa com "Nessa cidade..." (ou igual em inglês) e dá uma lei absurda dita como coisa normal, junto com o que acontece com quem cai nela. | começa em **0%** (no LF a 3%, logo depois de uma frase de premissa); termina entre **4 e 17%** (LF: 27%) | **6/6** [medido] |
| **2. A lista de casos** | A regra atinge uma pessoa atrás da outra, cada uma em 1 ou 2 frases, quase sempre subindo de tamanho (vó, carteiro, prefeito, o clube inteiro). | começa entre 4 e 21% e dura de 9 a 54% do vídeo (T22: 4 a 13%; T18: 17 a 71%; T15: 21 a 53%; YO: 15 a 54%) | **4/6** (T18, T15, T22, YO) [medido]; T21 e LF trocam a lista por "como é viver aqui" |
| **3. A vez do narrador** | "Aí chegou a minha vez" ou "eu nunca enfrentei"; o narrador entra na regra. | entre **13 e 71%** (T22 13%, T21 29%, LF 30%, T15 53%, YO 55%, T18 71%); mediana 42% | **6/6** [medido] |
| **4. O esforço ou a espera** | "Treinei toda noite", "estudei a semana inteira", "passaram três anos". | entre 21 e 72% (T22 21%, T21 30%, T15 57%, YO 72%) | **4/6** [medido] |
| **5. O confronto** | O narrador encara a regra: dança, prova, desafio ou o bicho que sobe. Em 2 vídeos é uma **dança de verdade**, sem fala. | dança em 71 a 77% (T15) e 72 a 80% (YO) | 6/6 têm confronto; **2/6** com dança [medido] |
| **6. A virada final** | Algo vira o sentido de tudo: empate, a caixa vazia, o monstro vai para a casa da irmã, quem respondia era o amigo perdido. | entre **82 e 96%** (YO 82%, T15 83%, LF 83%, T22 86%, T18 86%, T21 94%) | **6/6** [medido] |
| **7. O fecho que retoma o começo** | A última frase devolve uma coisa da 1ª frase ou de um bordão, com uma troca. | entre **92 e 99%** | **6/6** [medido] |

**Viradas no meio:** os 3 vídeos em português têm **duas viradas**, uma no meio (38%, 47% e 51%) e uma no fim; os 3
em inglês têm só a final [medido]. É o que sustenta vídeos de 92 a 170 s [inferido].

Molde abstrato de exemplo (inventado): *"Nessa cidade, quem espirra vira estátua por um dia. A padeira espirrou: a
fila do pão esperou até amanhã. O prefeito espirrou no meio do discurso... Aí chegou a minha vez, e eu sou alérgico a
tudo."*

## 1.4 Os ganchos dos primeiros 10 segundos [observado, com contagem]

| Gancho | Quantos | Quais |
|---|---|---|
| A fala começa no frame 0 | **6/6** | todos [medido] |
| A regra absurda na 1ª ou na 2ª frase | **6/6** | no LF vem a premissa ("me apaixonei por quem risca o que eu escrevo") e a regra aos 5,5 s |
| A bizarrice **na imagem** do 1º plano | **6/6** | escolas empilhadas em corte; os 3 memes na praça; um coelho gigante sobre a cidade; o buraco no meio da praça com a multidão; o monstro gigante sobre a cidade; as canetas com corações |
| O que está em jogo dito antes de 10 s ("ninguém voltou", "seu nome muda", "ele come") | **6/6** | |
| O **narrador** aparece no 1º plano | **1/6** | só o LF. Nos outros 5, quem domina o 1º frame é a bizarrice, não o herói |
| Dança, canção ou bordão gritado antes de 10 s | **3/6** | T18 (três bordões em 7 s), T15 (5,9 s de dança com música), YO (2,7 s do monstro dançando) — os 3 em inglês |
| Mais movimento nos 3 primeiros segundos que no resto | **4/6** | T22 (7 vezes mais), YO (2,3), T18 e LF; T21 e T15 começam mais calmos [medido] |
| Corte antes de 3 s | 3/6 | T18 (2,2 s), T15 (0,7 s), LF (1,6 s); T21 segura o 1º plano por 6,2 s [medido] |

**Onde isso bate com o que o usuário disse em 26/12/2026** ("a regra acontecendo e o Kromo reagindo, no mesmo frame,
antes de 2 segundos"): neste formato, **a regra acontecendo antes de 2 s se confirma em 6/6**; **o herói reagindo no
mesmo frame, não** (1/6). Aqui quem reage nos primeiros frames é **a multidão ou a vítima** (a vó, o carteiro), e o
narrador fica para o passo 3 [medido]. Para o Kromo, isso quer dizer: na comédia, a reação do 1º frame pode ser de
um figurante; o Kromo pode reagir no fundo, mas o centro do frame é a bizarrice [inferido].

## 1.5 Como prende até o fim [medido nas falas]

| Recurso | Quantos | Como aparece |
|---|---|---|
| **Bordão repetido** (palavra ou frase que volta) | **6/6** | T15: o nome-bordão 16 vezes em 75 s (uma a cada 4,7 s); T18: o grito de um meme 6 vezes; YO: "perfeito" e o som de engolir, 2 vezes cada, e a regra 3 vezes; LF: o ditado das canetas 3 vezes (17%, 36% e 94%); T22: "nem o eco" 2 vezes (15% e 92%); T21: "zero" 4 vezes |
| O bordão **volta na última frase** | **5/6** | todos menos o T21, que fecha com um nome plantado aos 18% |
| **Regra de três** (três casos e depois a quebra) | **6/6** | três memes e o quarto que chega; três crianças e o bicho do rei; três escolas para baixo; três erros de ortografia; "um dia, dois, três" |
| **Escalada do absurdo** (cada caso maior que o anterior) | **4/6** | T15 (uma pessoa, a cidade, o coelho, 40 vovós, 30 derrotas), YO, T22 (7 cabeças, 14 cabeças, a cidade inteira enrolada), T21 (cada escola mais velha e mais escura) |
| **Números na fala** | 6/6 | "150 metros", "40 vovós", "30 vezes", "7 cabeças", "3 anos", "23 títulos"; T15 e T22 trazem 4 ou mais números |
| **Texto dentro da cena** (placa, faixa, papel, tela) | **6/6** [observado] | a regra escrita numa faixa (YO), placas com o dia da semana e a pergunta (T15), a prova com a nota (T21), a palavra riscada no caderno (LF), os nomes saindo do rugido (T22), a placa do caminhão (T18) |
| **Pedido para se inscrever no meio da tensão** | 1/6 | T22, aos 57%, ligado ao perigo ("antes que prendam a última corrente") |

## 1.6 Tipos de final e da última frase [observado]

| Tipo | Quantos | Quais |
|---|---|---|
| Retoma a 1ª frase quase igual, com uma troca | **2/6** | YO (a regra do começo, agora com a irmã como a próxima); LF (o ditado no passado e o novo jeito) |
| Retoma de outro jeito (o bordão ou uma coisa plantada) | **4/6** | T18 (o narrador vira o próximo meme), T15 (o bordão), T22 (alguém grita no buraco de novo), T21 (o amigo levado no começo) |
| Final aberto, com ameaça ou sequência | **4/6** | T21 (cartela "continua"), T15 ("parte 2"), T22 (novo grito vindo do fundo), YO (a irmã vai dançar) |
| Final fechado | 1/6 | LF |
| Meio aberto ("semana que vem sou eu") | 1/6 | T18 |
| Pergunta ao público no fim | 2/6 | T15 ("quem ganhou? comenta"), LF |
| Pedido de inscrição falado | 3/6 | T22 (57%), T15 (95%), LF (97%) |
| A última palavra termina entre 97 e 100% do vídeo | **6/6** | não há tela final calada [medido] |

**A última frase** tem de 4 a 8 palavras em 6/6 [medido]. Molde inventado: *"Nessa cidade, quem espirra vira
estátua. Hoje, a cidade inteira está com gripe."*

## 1.7 Tom e tipo de humor [observado / inferido]

- **Absurdo dito com cara séria** (6/6): a regra mais louca é contada como fato do dia a dia. A piada é a
  consequência levada ao pé da letra até o fim (todo mundo com o mesmo nome; até o juiz).
- **Humor de lista**: cada caso é uma piada curta de 1 ou 2 frases, que sobe de tamanho.
- **Sombrio, mas limpo**: o perigo é real (o monstro "engole"), mas a violência fica fora do quadro, só com um som
  (YO). Serve para criança [inferido].
- **Memes de verdade da internet** (T18, T15) como personagens. É o que mais prende o público que já conhece o meme,
  mas é **o que não dá para copiar** (ver o fim).
- **Coração no fim** nos 3 vídeos em português (o amigo, o bicho que esperou três anos, o roxo das canetas). Os 3 em
  inglês fecham na piada.

## 1.8 Câmera, cortes, planos, transições e atuação

**Câmera** [medido + observado]
- Zoom lento (mediana 7%/s) e pouco pan. Planos "parados" vão de 2/54 (T21) a 11/37 (YO).
- Ângulo **de baixo para cima** nos gigantes (coelho, monstro, bicho), com gente pequena no pé do quadro, para mostrar
  o tamanho (T15, YO, T22) [observado].
- **Close no rosto** de quem reage (a vó, o carteiro, o prefeito) logo depois de cada caso da lista [observado].
- Visão de cima (o alçapão, o buraco, o caderno) para mostrar a regra como mapa (T21, T22, LF) [observado].

**Cortes e transições**
- Corte seco em quase tudo [observado]. O corte cai na troca de frase ou de caso da lista.
- O "soco" de zoom no corte é raro: 0 no T15 e no LF, 2 no YO; só o T21 usa muito (13) [medido].
- Transições especiais, poucas: tela preta com riscos de anime no T22 (2 vezes, aos 4,5 e aos 113 s); lembrança em
  sépia no T21 ("o amigo que foi levado"); cartela "continua" no fim do T21 [observado].

**A dança e a canção: a única hora em que a câmera para** [medido]
- Nos 3 vídeos em inglês a fala **para** de 2,7 a 5,9 s para a dança ou a canção (T15: 5,9 e 3,5 s; YO: 2,7, 3,9,
  4,8 e 4,0 s; T18: 4,4 s). No YO, essas pausas somam uns 15 s de 66.
- Nessas horas o plano fica **longo** (3,7 a 8,1 s, os mais longos de cada vídeo), a câmera fica **parada** (zoom
  perto de 0) e **quem se mexe é o boneco** (mexe sobe até 0,153 a 0,16 no YO).
- A dança do herói é o **clímax** em 2/6 (T15 aos 71 a 77%, YO aos 72 a 80%).

**Movimento e atuação dos personagens** [observado]
- Bonecos de Roblox com braços duros: poses grandes (braços para cima, mão na cabeça, apontar).
- Multidões de dezenas de bonecos para "a cidade inteira" (T18, T15, T22, YO).
- O LF é o que mais atua (0,139): as canetas andam, pulam, se inclinam e soltam corações.
- O T18 quase não move os bonecos (0,013): o movimento é o zoom.

## 1.9 Diferenças entre os vídeos

| | Núcleo cômico (T18, T15, YO) | Grupo em português (T21, T22, LF) |
|---|---|---|
| Duração | 67 a 75 s | 92 a 170 s |
| Fala | com pausas para dança e canção (51 a 84%) | contínua (78 a 88%, 0 ou 1 pausa) |
| Velocidade | 4,7 a 7,0 sílabas/s | 7,0 a 7,8 sílabas/s |
| Viradas | 1 (no fim) | 2 (no meio e no fim) |
| Humor | puro, com meme e bordão | humor dentro de uma história com coração |
| Final | piada ou ameaça | emoção, ou suspense com "continua" |

Dentro do núcleo cômico: o T18 é "foto que respira" (zoom constante, bonecos parados); o T15 é o bordão levado ao
extremo; o YO é o mais "musical" (metade da duração com fala).

---

# PARTE 2 — IDENTIDADE VISUAL (só estética)

## 2.1 Cor e luz [medido + observado]

- **É o formato mais claro** (brilho 0,53 contra 0,34 a 0,38 dos outros). Vem de **céu azul de dia** (T18, T15, YO,
  parte do T22) ou de **chão branco** (o caderno do LF, brilho 0,77).
- **Saturação no meio** (0,48), igual ao terror. Os dois do mesmo criador são os mais saturados (0,62 e 0,64: céu azul
  forte, grama verde-limão, casas de cores vivas). O LF tem 0,32 porque o branco do papel domina.
- **A cor conta a história em 4/6** [observado]:
  - T18: dia azul até 71% e **pôr do sol laranja e roxo** quando o perigo chega;
  - T22: dia pastel, depois **roxo de anoitecer** quando o bicho sobe, com bordas laranja que brilham;
  - T21: cada escola mais para baixo fica **mais escura e marrom**, até ter só vela;
  - LF: azul e vermelho viram **roxo**, a cor da solução.
- Luz suave, sombra macia e curta, sem escuro pesado (a parte escura do quadro vai de 0,00 a 0,06) [medido].

## 2.2 Como os personagens são feitos [observado]

- Corpo de blocos do Roblox em 5/6: braços quadrados e cabeça grande. Uns têm acabamento de brinquedo de plástico,
  com brilho (T18, T15); outros têm formas simples, quase sem textura (YO); o T21 tem roupa com tecido e cabelo de
  fios.
- **Mascotes e objetos com rosto** fazem o papel principal da piada: a batata, o coelho, as canetas, o corretivo.
- **Escala exagerada:** o gigante ocupa o quadro inteiro e as pessoas viram pontinhos.

## 2.3 Rosto e expressões [observado]

- **O LF é o que mais exagera e é o melhor modelo para a biblioteca de expressões:** olhos ovais brancos grandes com
  pupila preta; sobrancelhas bem inclinadas (raiva para dentro, medo para fora); boca em "O" preto; boca em onda
  (nervoso); lágrimas em faixas azuis; gota de suor azul; olhos de coração; bochecha rosa. Bate com o que o usuário
  notou em 26/12 ("o formato dos elementos do rosto ajuda na expressão").
- T18 e T15: rostos simples de traço (dois pontos e uma boca pequena) nos humanos; o exagero fica nos mascotes
  (sobrancelhas de raiva na batata, boca aberta no coelho).
- T22: olhos grandes roxos e brilhantes no herói, com boca em "o"; o rei sorri de olhos fechados.
- YO: rostos padrão quase sem expressão; o susto vem do tamanho do monstro e dos dentes. É o que menos usa o rosto.
- T21: mistura rosto de Roblox clássico com uma menina de olhos de boneca, e grito de boca aberta com olhos fechados
  (T21 aos 88,6 s).

## 2.4 Cenários e materiais [observado]

- **Cidade de brinquedo**: praça, prefeitura, casas coloridas, chão de pedra, árvores redondas (T18, T15, YO, T22).
- **Cenário de objeto em escala gigante**: o caderno vira o chão, os estojos e copos viram prédios (LF).
- Materiais: plástico com brilho (T18, T15, LF, com transparência na tinta das canetas); formas simples quase sem
  textura (YO); madeira, papel e tecido realistas com desfoque de fundo (T21, o mais "cinema").
- Efeitos: notas musicais e corações flutuando, riscos de anime, brilho nas bordas do bicho.

## 2.5 Aparência da legenda [observado; a medida automática falhou, ver 0.4]

- **Uma palavra por vez, no centro, em 6/6**, entre uns 55% e 80% da altura.
- T21: branca, grossa, com contorno preto e as palavras-chave em amarelo. LF: branca, arredondada, com contorno
  escuro e palavras em vermelho ("vermelha", "tinta"). T22: amarela com contorno preto. YO: **maiúsculas em letra de
  gibi**, branca com contorno preto, maior. T18 e T15: pequena, branca, discreta.
- A legenda do Kromo (minúsculas, Montserrat Black, palavras-chave em vermelho) já está perto do T21 e do LF.

---

# O QUE ADAPTAR PARA O KROMO (bonecos de blocos 3D no Blender, voz em português)

Tudo **[proposta]**: o usuário decide.

**Conteúdo**
1. **Duração de 65 a 90 s** para a comédia pura; acima disso, só com a 2ª virada no meio (40 a 50%), como no grupo em
   português.
2. **A 1ª palavra no frame 0 e a regra absurda na 1ª frase**, com a bizarrice já acontecendo na imagem do 1º plano
   (6/6). Variar a abertura ("Na minha cidade...", "Aqui no bairro...") para não virar cópia do bordão da trend.
3. **Lista de 3 a 6 casos que sobem de tamanho**, cada um com 1,3 a 2 s de imagem e um close na reação. Quando a
   narração disser "a cidade inteira", vale a regra de 25/12/2026: **de 20 a 30 bonecos ou mais** na tela.
4. **A vez do Kromo entre 30 e 55%**, com o "treinei toda noite" logo depois (4/6).
5. **Um bordão** que apareça de 3 a 6 vezes e **volte na última frase** (5/6).
6. **Virada entre 82 e 90%** e **última frase de 4 a 8 palavras que retoma a 1ª com uma troca**, terminando entre 97
   e 100% do vídeo, sem tela final calada.
7. **Voz:** o português das referências fala de 7,0 a 7,8 sílabas por segundo, **igual ao Kromo (7)**. Não precisa
   acelerar. As únicas pausas longas (3 a 6 s) ficam para a dança ou para a música do bordão.

**Câmera e montagem**
8. **De 25 a 35 cortes por minuto, plano mediano de 1,3 a 1,8 s** (igual aos outros formatos).
9. **Câmera mais calma que no terror:** zoom de uns 3 a 7%/s, quase sem pan. O soco de 2,5% da receita atual
   continua, mas **só nas piadas**, não em todo corte (T15 e LF têm zero).
10. **Dança com plano longo e câmera travada** (4 a 8 s): o Kromo dança no centro e a câmera não se mexe. No Blender:
    animação de dança feita à mão nos bonecos de blocos ou trazida de uma biblioteca de movimentos e adaptada ao
    esqueleto (é preciso testar se cabe no boneco de blocos).
11. Ângulo de baixo para cima nos gigantes, com gente pequena no pé do quadro; close em quem reage.

**Visual** (o visual do Kromo quase não muda, como o usuário pediu em 26/12; só o que cabe neste formato)
12. **Dia claro, céu azul, brilho perto de 0,5** e passar para **pôr do sol ou anoitecer** quando o perigo chega
    (em 4/6 a cor conta a história). Céu e luz do Poly Haven (HDRI de dia e de pôr do sol).
13. **Rostos no padrão do LF** para a biblioteca de expressões (olhos ovais grandes, sobrancelhas bem inclinadas,
    boca em "O" preto ou em onda, lágrimas em faixa azul, suor e coração), **respeitando a boca proibida do Kromo**
    (a de anime, vermelha, em V, com um dentinho, regra de 16/12/2026).
14. **Texto dentro da cena** (placa, faixa, papel) aparece em 6/6. A regra antiga "nenhuma imagem leva texto" era das
    imagens do ChatGPT (2D, que foi apagado). **O usuário precisa decidir** se o 3D pode ter placas com texto.
15. **Legenda de uma palavra por vez**, como já é a do Kromo.

# O QUE NÃO COPIAR

- **Os memes de verdade e as pessoas reais por trás deles** (a criança filmada, o bichinho do sofá, o mascote da
  batata), nem os nomes-bordão dos vídeos. Além de ser cópia, usar meme de pessoa real tem risco de direito de imagem.
- **As histórias**: a escola embaixo da escola, o buraco que dá um bicho, o monstro que dança primeiro, as canetas
  azul e vermelha, a cidade em que quem perde troca de nome.
- **O narrador de moletom com texto nas costas** (marca do criador do T18 e do T15) e a cartela "continua" do T21
  como assinatura.
- **Músicas de dança com direitos**: usar só o que o canal já pode usar (`cerebro/musicas-3d.md`).
- **A letra de gibi do YO** como legenda: a do Kromo já está definida.
- **Cabelo cacheado da menina do T21**: as meninas do Kromo têm cabelo liso (regra de 06/12/2026).
