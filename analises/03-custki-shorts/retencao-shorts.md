# Shorts do Custki: a visão quadro a quadro e a retenção

Pedidos do usuário (05/12/2026): "Analise os vídeos do Drive e desmembre frame
a frame para entender as técnicas... como ele faz para manter a atenção, gerar
curiosidade, manter o interesse e fazer o espectador ficar até o final" e
"Shorts tem que ser analisado como shorts".

Este arquivo completa o `LEIAME.md` desta pasta (os números de corte, câmera e
som dos 63 já estão lá e não foram refeitos). Aqui: o que se **vê** em cada
quadro e o que segura o espectador num Short.

Legenda: **[observado]** visto ou medido; **[deduzido]** interpretação;
**[chute]** palpite.

## Como foi feito

- Fonte: a coletânea de 63 Shorts do Drive, recortada em pé (404 x 720, o
  Short no meio da tela deitada). Quadros a 4 por segundo, fora do git.
- **12 Shorts**: os 6 mais vistos (#53, #7, #62, #21, #12, #32) e 6 medianos,
  de 3,2 a 3,9 milhões (#22, #42, #10, #15, #26, #6).
- Para cada um, 3 pranchas que eu olhei uma a uma: os primeiros 3 s (um
  quadro a cada 0,25 s), um quadro a cada 8 s (o meio) e os últimos 5 s (um a
  cada 0,5 s) ao lado do primeiro quadro (para ver o loop).
- Cor, brilho e legenda medidos em todos os quadros (mesmo jeito do
  `ferramentas/medir_cores.py`: HSV, média de 0 a 1).
- Texto: faster-whisper "small" (sem gastar créditos da ElevenLabs).
- A curva de partes mais vistas: o YouTube bloqueou os pedidos de hoje ("Too
  Many Requests" e "Sign in to confirm you're not a bot") depois do #53; os
  comentários também não vieram. Uso as curvas e os comentários que já estão
  nos 3 Cs (#53, #62, #23).
- Cuidado: os pontos de início e fim do `historias.csv` têm uns 0,25 s de
  folga; em 5 dos 12 o primeiro quadro ainda é o fim do Short anterior. Eu
  ignorei esse quadro.

## A. A visão, quadro a quadro

### A1. O primeiro segundo (o gancho visual) [observado]

| Short | O que aparece de 0 a 1 s | 1º corte |
|---|---|---|
| #53 natação (14 mi) | De lado, na piscina: o protagonista empurrando o nadador de touca vermelha; em 0,75 s, corte para o nadador de cima, batendo na parede; em 1,25 s, espuma | 0,75 s |
| #7 contador (10 mi) | Menina andando para a câmera com um contador "18 m" em cima da cabeça, que desce (18, 17, 16...) a cada 0,25 s | 1,25 s (rosto de perto, contador maior) |
| #62 goleiro (10 mi) | Estádio de longe: o goleiro pula, a bola entra; a menina do outro lado comemora; em 1,75 s, ela de perto, de braços abertos ("mano, você me fez perder") | 1,75 s |
| #21 círculos (8,2 mi) | Protagonista na porta de casa; em 0,5 s a casa racha, o chão se quebra em blocos e um círculo vermelho aparece no chão | 0,5 s |
| #12 ouro (7,9 mi) | Menina correndo pela calçada; as pernas já estão viradas em ouro e brilham | 2,5 s |
| #32 robôs (7,6 mi) | Garoto num pódio com um tablet; em 2,25 s um homem de terno vira robô com uma faixa de luz passando pelo corpo | 1,5 s |
| #22 dias (3,9 mi) | 3 pessoas na faixa de pedestres, cada uma com um número de dias em cima da cabeça; em 1,75 s um homem de perto, com o número caindo de 9.405 até 1 (fica vermelho) | 1,75 s |
| #42 poder (3,8 mi) | Protagonista sentado na cama tocando um isqueiro; em 0,75 s ele já pega fogo na cabeça (de brincadeira, rindo) | 0,75 s |
| #10 preço (3,6 mi) | Praça com gente andando, cada um com uma plaquinha de preço em cima da cabeça | 2,75 s |
| #15 rua (3,2 mi) | Noite: um homem correndo some da cintura para baixo em bolinhas cor-de-rosa; em 1,5 s o relógio da torre marca meia-noite ("12:00" na tela) | 1,5 s |
| #26 balão (3,8 mi) | Protagonista andando com um balão verde amarrado no pulso, na frente da loja de balões | 2,75 s |
| #6 espirro (3,7 mi) | Rua congelada no tempo, uma bola parada no ar, um contador "10" no alto que desce (10, 9, 8) | 2,25 s |

O que se repete:
- **Em 12 de 12, a regra do mundo já está desenhada no 1º quadro**, antes de
  a voz terminar a frase: o contador em cima da cabeça, as pernas de ouro, o
  balão no pulso, a plaquinha de preço. Quem vê sem som entende que existe
  uma regra estranha. [observado; "sem som" é deduzido]
- **Em 8 de 12 aparece um número na tela no 1º segundo** (metros, dias, preço,
  segundos, a hora). Nos 6 Shorts do tipo "contador", o número **muda** na
  frente do espectador (desce, fica vermelho). [observado]
- **Algo se transforma nos 3 primeiros segundos** em 6 de 12 (casa rachando,
  homem virando robô, pegando fogo, sumindo em bolinhas, número caindo até 1,
  pernas de ouro). [observado]
- **Nenhum começa com o rosto do narrador falando para a câmera, nem com
  título, logotipo ou "oi, gente".** [observado]
- **De 1 a 3 cortes nos primeiros 3 s**; o 1º corte chega entre 0,5 e 2,75 s
  (mediana uns 1,5 s). Quase sempre o 1º corte é para mais perto (do plano
  aberto para o rosto ou o objeto). [observado, contado nas pranchas]
- O começo é **mais claro** que o resto: brilho médio de 0,72 nos primeiros
  3 s, contra 0,64 no Short inteiro (10 de 12; a exceção é o #15, que é de
  noite). [observado, medido]

### A2. A composição em pé [observado na amostra de um quadro a cada 8 s]

- **Um personagem no meio.** O protagonista fica no centro da largura; a
  cabeça, entre 15% e 45% da altura; o corpo desce até uns 85%. O chão e os
  pés ocupam os 15% de baixo, onde não há nada importante.
- **Tamanho do personagem:** nos planos médios, o corpo inteiro ocupa de 50%
  a 80% da altura; nos closes, a cabeça sozinha ocupa de 30% a 50% da
  altura (o rosto enche a largura). Plano de lugar (personagem com menos de
  20% da altura): de 10% a 35% dos quadros, conforme o Short.
- **Quanto de cada enquadramento** (contado nas pranchas do meio): no #53, uns
  55% de close de rosto ou busto, 15% de plano médio, 30% de cima ou de longe;
  no #7, #21, #22 e #32, só 10% a 25% de close, uns 50% de plano médio e de
  15% a 35% de longe. O close de rosto aparece sempre nas reações (susto,
  vergonha, choro) e no último segundo.
- **Quantos personagens:** quase sempre 1 ou 2 por quadro; 3 ou mais só nas
  multidões (a torcida, a praça, a fila de rivais), que duram 1 plano.
- **Objetos de perto** fazem parte da história: o isqueiro, o calendário com
  o dia marcado, a placa da cidade com o número de dias, o botão vermelho, o
  apagador. Uns 10% dos quadros do meio são um objeto sozinho, bem de perto.
- **Ângulos:** de frente na altura dos olhos é o mais comum; de cima para
  baixo para a piscina, a rua e o mapa; "luneta" (um círculo com o resto
  preto, no #22) e "pela janela" (no #42) para espiar.

### A3. Cor e brilho [observado, medido com o mesmo método de `medir_cores.py`]

| | Saturação | Brilho |
|---|---|---|
| Os 12 Shorts (mediana; faixa) | 0,42 (0,31 a 0,50) | 0,64 (0,51 a 0,78) |
| Primeiros 3 s (mediana) | 0,37 | 0,72 |
| Últimos 5 s (mediana) | 0,36 | 0,55 |
| Vídeo longo do Custki ("cobrir o rosto", `analises/01.../movimento/cores.txt`) | 0,43 | 0,64 |

- **A cor do Short é a mesma do vídeo longo.** O que muda é a curva: começa
  claro e termina mais escuro ou mais quente em 8 de 12 (noite, quarto,
  pôr do sol no #6, porta de noite no #22). [observado; "para fechar a
  história" é deduzido]
- Céu azul claro, grama verde-limão, paredes pastel (rosa, menta, creme) nas
  cenas de dia; azul-marinho com estrelas nas de noite. A pele das pessoas é
  marrom-claro, bege e marrom-escuro, nunca amarela; o protagonista do Custki
  é branco porque é o avatar dele. [observado]

### A4. A legenda [observado, medido em todos os quadros]

- **Uma palavra de cada vez**, sempre. Às vezes duas, quando a segunda é
  curta ("12:00" embaixo de "meia-noite", no #15).
- **Posição:** o meio da palavra a **68% da altura** em todos os 12 (de 68,1%
  a 68,2%), no centro da largura. Cai em cima do peito do personagem.
- **Tamanho:** as letras minúsculas têm de 2,4% a 3,2% da altura da tela; a
  palavra ocupa uns 25% da largura (mediana).
- **Cor:** branca com contorno preto fino e uma sombra; a palavra-chave em
  vermelho (de 0% a 37% dos quadros, conforme o Short; "cidade", "círculo",
  "ouro", "pessoas", "dias", "toca"). Tudo minúsculo, letra grossa
  arredondada.
- A legenda aparece em 97% a 100% dos quadros: só some no silêncio.

### A5. Texto, números e emoji na tela [observado]

- **O contador que volta** (em 9 de 12): metros (#7), dias (#22), preço em
  R$ (#10), segundos e "RECORDE: 12 SEG" (#12), contagem regressiva de 10 (#6),
  placa "BEM-VINDO, dia 40 → 39" (#15), o placar de 1 milhão (#53, #62). É
  uma caixa escura de canto arredondado com borda clara, letra amarela ou
  branca, que **fica vermelha** quando o número chega no perigo (o 1 do #22,
  o 1 m do #7).
- Na maioria das vezes o contador fica **em cima da cabeça** de cada
  personagem; nas cenas abertas, cada pessoa tem o seu.
- **Emoji na tela:** raro. Um 😱 ao lado do rosto no fim do #42. **Balão de
  fala** ("É BRINCADEIRA!", #6) e **onomatopeia** ("CUAC!", #21): raros.
- Placas e letreiros dentro do cenário (a loja de balões, a escola, o
  calendário) são parte da arte do Custki. Nós não podemos pôr texto nas
  imagens: tudo isso entra na edição.

### A6. Efeitos visuais [observado]

- Rachadura e blocos voando (#21), fogo de desenho (#42), bolinhas
  cor-de-rosa (#15), brilho dourado em anel (#12), faixa de luz que transforma
  (#32), espuma e bolhas (#53), neve parada no ar (#6).
- Troca de cor de luz no plano: o #32 fica vermelho por meio segundo; o #22
  escurece e avermelha quando o número chega a 1.
- Transição só por corte seco; nenhuma tela preta longa (o #32 tem 1 s quase
  preto no último segundo, uma "porta fechando").

### A7. O último quadro e o loop [observado]

| Short | Últimos 5 s (imagem) | Última fala | Emenda no começo? |
|---|---|---|---|
| #53 | Nadando de cima; o rosto de perto, assustado; a piscina de lado | "...eu nado muito mal de verdade, demorei três dias" (piada) | Quase: a última imagem é a piscina de lado, como a primeira |
| #7 | Sala de aula; o colega com "1 m" (vermelho); o protagonista de perto, com cara de esperto | "...e o único que estava a 1 metro dele era eu" | Não: uma revelação que abre outra história |
| #62 | O campinho; o goleiro se joga; a menina de braços abertos | "mano, você me fez perder" | **Sim:** é a mesma fala e o mesmo gesto do começo |
| #21 | O protagonista olha para baixo; rosto de perto, boca em "O" | "...eu estava de pé fora do círculo" | Não: susto final |
| #12 | "RECORDE: 12 SEG" (texto na tela); o irmão em casa | "...ele diz que agora o super-herói é ele" | Não: volta a uma fala do meio (o "super-herói" dos 52 s) |
| #32 | O garoto correndo; 1 s quase preto | "...eu vou te buscar!" | Não: promessa |
| #22 | Noite, a porta; o menino do skate com "1" | "...agora quem tinha um dia só era ele" | Não: a regra passa para outro |
| #42 | A janela acesa; um sósia espiando; 😱 | "...alguém igualzinho a mim" | Não: susto final |
| #10 | O jantar com 30 pratos; a vovó com a placa "NÃO TEM PREÇO" | "...a minha avó nunca mais vai ficar sozinha" | Não: volta aos "dois pratos" dos 21 s |
| #15 | O protagonista desenhando o mapa; a rua de noite | "...continuo desenhando a cidade inteira, por via das dúvidas" | Não: piada pequena |
| #26 | Andando com o irmão; a loja de balões | "...mas ninguém lembra quem era o dono da loja de balões" | Quase: a loja do 1º quadro |
| #6 | Pôr do sol; os dois andando | "...o que mais te envergonha é justamente o que salva alguém" | Não: a moral |

- **Loop de verdade só em 1 de 12** (#62). Mas **o fim sempre volta a algo do
  começo ou do meio** (a fala, o lugar, o objeto, o número) em 9 de 12.
- **Três jeitos de terminar:** a regra passa para outra pessoa ou aparece um
  perigo novo (#7, #21, #22, #32, #42: 5 de 12); o fim de coração que paga
  algo plantado (#10, #12, #6, #26: 4); a piada (#53, #62, #15: 3).
- A última palavra fica a menos de 0,5 s do fim do Short. Não há pausa, tela
  final, logotipo ou pedido de inscrição na imagem.
- Cuidado com o `medidas-63.csv`: nas "últimas palavras" de 5 Shorts aparece
  "Nesta cidade..." ou "A minha...", mas é o começo do Short seguinte da
  coletânea, não um loop.

## B. A retenção de um Short

Base: o texto de 8 Shorts (#7, #22, #10, #21, #12 transcritos hoje; #53, #62
e #23 dos Cs) e as primeiras e últimas palavras dos outros (`medidas-63.csv`).

### B1. A primeira frase [observado]

| Short | 1ª frase (resumida, só para medir) | Palavras | Segundos |
|---|---|---|---|
| #12 | a regra: correr transforma em ouro | 6 | 2,6 |
| #10 | a regra: todo mundo tem um preço na cabeça | 11 | 2,8 |
| #22 | a regra: dá para ver quantos dias cada um tem | 12 | 4,1 |
| #21 | a regra: um círculo vermelho apareceu em volta de cada casa | 16 | 4,3 |
| #62 | o fim da história: defendi um gol e o outro reclamou | 13 | 4,3 |
| #53 | o fim da história: ajudei um nadador e ele reclamou | 18 | 4,4 |
| #7 | a regra: um contador mostra a distância até o perigo | 21 | 4,7 |

- **De 6 a 21 palavras, de 2,6 a 4,7 s.** Em todos, a premissa está clara
  antes dos 5 s. É o mesmo tempo em que a curva de partes mais vistas cai
  para um terço (#53: 1,00 → 0,39 aos 2 s → 0,23 aos 3 s; #23: 0,35 aos 3 s).
- Dois jeitos: **a regra do mundo** ("Nesta cidade...", 38 de 63) ou **a
  contradição** (fiz uma coisa boa e me xingaram: #53, #62). As duas
  carregam uma pergunta sem resposta: "e aí, o que acontece?".
- A 2ª frase já explica o preço da regra (o que acontece se...), e de 2 a 5
  exemplos engraçados vêm logo depois, até uns 10% a 20% do Short.
- **O "eu" entra cedo:** o problema passa a ser do narrador entre 3% e 21%
  do Short (#22 aos 4 s; #10 aos 15 s; #21 aos 28 s; #7 aos 27 s; #12 aos
  34 s). [observado]

### B2. O gancho visual do 1º segundo [observado; ver A1]
A regra está **desenhada** no 1º quadro (o número em cima da cabeça, as
pernas de ouro) e muda na frente do espectador (o número desce, a casa
racha). O título não aparece na tela.

### B3. O título: promessa e entrega [observado]
- Os títulos são a regra ou uma ordem, em maiúsculas, com 1 ou 2 emojis: "A
  CORRIDA MAIS LENTA 😭", "NÃO PARE O GOL 😭", "NÃO FAÇA 100 ANOS! 😭🎂",
  "DON'T SNEEZE HERE! 😭" e "THE DANGEROUS COUNTER ⚠️" (na lista em inglês do
  YouTube; os outros 7 aparecem só com o nome de produção).
- **A promessa é entregue nos primeiros 5 a 15 s** (a regra explicada) e
  **nunca entrega a virada**: o título diz o mundo, não o que acontece nele.
  [observado nos 5; "nunca" é deduzido]

### B4. As viradas [observado; contado à mão no texto]

| Short | Duração | Viradas | Uma a cada | Virada principal | Segunda revelação |
|---|---|---|---|---|---|
| #7 | 139 s | 8 | 17 s | 60% (alguém escondido no carro) | 97% (o colega com 1 m) |
| #22 | 119 s | 9 | 13 s | 63% ("não era azar, era uma troca") | 92% (o menino do skate) |
| #10 | 132 s | 9 | 15 s | 64% (a cidade inteira chega) | 93% (o preço do vilão) |
| #21 | 146 s | 10 | 15 s | 57% (os círculos levam para a caverna) | 98% (fora do círculo) |
| #12 | 158 s | 10 | 16 s | 61% ("então eu corri") | 87% (a regra era outra: fugir, não correr) |
| #53 | 163 s | 9 | 18 s | 56% (o jato da piscina) | 85% (a pizza) |

- **Uma virada a cada 13 a 18 s** (8 a 10 por Short).
- **A virada principal fica entre 56% e 64%** do Short; uma **segunda
  revelação entre 85% e 98%**, quase colada no fim.
- As palavras de virada são poucas: "mas", "aí", "então", "até que", "de
  repente" somam de 1,5 a 4,4 por minuto. **A virada vem marcada pelo tempo**
  ("até aquela terça", "na sexta", "no meio da noite", "no domingo") e por um
  **número que muda** (o contador, o preço, os metros): de 8 a 24 números
  falados por Short.
- **Escadas e listas** em todos: os dias da semana com o preço subindo (#10),
  as rodadas (#21), as tentativas (#53), "6 metros, 4, 2, 1" (#7).
- **Plantar e pagar dentro do Short:** o que é plantado entre 15% e 40% volta
  entre 85% e 100%: os "dois pratos" (21 s → 126 s, #10), o dentista e o
  "super-herói" (52-62 s → 116-156 s, #12), "mano, você me fez perder" (#62).

### B5. Como termina [observado; ver A7]
- A última fala é a revelação, a piada ou a volta de algo plantado, e o
  Short acaba **na hora** (menos de 0,5 s depois).
- No #23, os últimos 3 s são a parte **mais vista** do Short (sobe de 0,03
  para 1,00). [observado] Quem chega ao fim revê o fim ou deixa recomeçar.
  [deduzido]
- **Nenhum dos 8 textos pede inscrição, curtida ou comentário.** Nenhum diz o
  nome do canal. [observado]

### B6. Os comentários [observado nos Cs; os de hoje foram bloqueados]
As crianças citam as piadas visuais, explicam a história umas às outras,
apontam furos ("por que a vovó não foi desclassificada") e brincam com a
regra. [observado em #53 e #23] **A regra absurda e o furo puxam
comentário.** [deduzido]

### B7. O que muda de um Short para um vídeo longo [deduzido, comparando com
o C de "cobrir o rosto" e o vídeo 01]

| | Vídeo longo | Short |
|---|---|---|
| Começo | gancho + promessa do que vem ("no fim, você vai ver...") | só a regra ou a contradição, sem promessa do futuro |
| Contexto | apresenta o narrador, a cidade, a escola | nada: o mundo se explica pelos exemplos |
| Personagens | muitos, com nome e história | 1 a 3; o resto é "o vizinho", "a moça do café" |
| Plantar e pagar | ao longo de 25 min, muitos | 1 ou 2, plantados até 40% e pagos no fim |
| Viradas | uma por bloco, com respiro | uma a cada 13-18 s, sem respiro |
| Voz | 167 ppm, com pausas de 0,35 s | 210 a 232 ppm, quase sem pausas |
| Legenda | frase embaixo | uma palavra no meio |
| Fim | fecha e chama o próximo | corta na última palavra; o fim volta ao começo |
| Pedido de inscrição | pode ter | não tem |

### B8. Cuidados para nós [observado no conteúdo; a regra é do canal]
- O #7 tem morte (atropelamento, infarto) e um invasor no armário; o #21
  usa um YouTuber de verdade como personagem; o #22 fala de "último dia".
  Nada disso entra no nosso canal (`regras.md`: uma criança de 8 anos pode
  ver tudo; nunca personagem famoso). Dá para usar só a **mecânica** (um
  número que desce, uma regra que muda de dono), com perigos de brincadeira.
- Nunca reaproveitar as regras, as falas ou os personagens destes Shorts:
  aqui só ficam medidas e jeitos de fazer.
