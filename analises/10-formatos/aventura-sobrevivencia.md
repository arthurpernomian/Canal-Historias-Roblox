# Formato: aventura e sobrevivência

Análise de 26/12/2026, a pedido do usuário: separar as referências por formato de história e tirar de cada formato
uma **identidade de conteúdo** e uma **identidade visual** próprias, que depois viram uma skill de produção
[usuário: "Cada um desses vai virar uma skill diferente de produção"].

- **Vídeos (9):** SensBlox (2): spTXhJktBQg (a escada) e wqS5del6NU0 (a ponte); CusterkMC: VrgQ8fTyldU (o trem);
  OddlyBlox: fSbU3rBxLrg (o gigante); ItsGuestCap: sT745MzEEjQ (o redemoinho); Dusk: Ilf-ug-SFX0 (o chão de vidro,
  **o único em português**); OrangeBlox: incmRSiW7HY (as casas que voam); berni: U_IpqtNJKLU (a cidade-barco);
  Jake's World: V3MLrEkVg3I (as três portas, a base do nosso S20). De 120 a 175 s.
- **Como foi medido:** análise frame a frame de todos os frames (planos, câmera, cor, brilho, movimento), a fala com o
  tempo de cada palavra e as folhas com um frame do meio de cada plano. Olhei 19 folhas (2 de cada canal, 3 do Jake's
  World) e uma montagem com os frames de 0,1 s, 1,0 s e 2,0 s dos 9 vídeos. Os números do formato estão em
  `metricas-por-formato.json` (chave `aventura-sobrevivencia`); as medidas completas ficaram no scratchpad da sessão,
  fora do git.
- **Nada copiado:** só moldes, posições e números. As frases de exemplo são moldes abstratos ou inventadas aqui.
- Marcas: **[medido]** (número tirado dos dados), **[observado]** (visto nas folhas ou na transcrição, contado à mão),
  **[inferido]** (minha leitura).

### Limites desta análise

- 9 vídeos, 8 canais: as contagens são "em X de 9", não estatística. Um canal com 2 vídeos (SensBlox) pesa um pouco mais.
- O som não foi medido nesta rodada (só a fala). Música, efeitos e volume ficam para a próxima.
- As sílabas em inglês foram contadas por uma regra simples (grupos de vogais); o erro é de uns 10% [inferido].
- O detector de cortes não conta a "virada de chicote" (câmera que gira rápido com borrão) como corte. No OddlyBlox e
  no berni há várias; então esses dois têm, na prática, um pouco mais de "trocas de vista" do que os números dizem
  [observado nas folhas: borrão em 41,9 s, 97,0 s e 120,2 s do OddlyBlox; 1,8 s, 54,6 s, 55,9 s e 79,0 s do berni].
- O Jake's World é diferente dos outros 8 (muito diálogo, cortes rápidos, comédia). Ele está no formato porque a
  história é de sobrevivência com prazo, mas, no ritmo, ele fica mais perto da comédia. Sempre que ele distorce a
  mediana, eu aviso.

---

# PARTE 1 · IDENTIDADE DE CONTEÚDO

## 1.1 O molde da história em 10 passos

Posição em % do vídeo, medida pelo tempo da palavra onde o passo começa [medido], e em quantos vídeos o passo aparece
[observado na transcrição].

| Passo | Onde cai | Em quantos | O que acontece | Posições medidas |
|---|---|---|---|---|
| **1. A lei física do mundo** | 0 a 2% | 8 de 9 | A 1ª frase diz uma regra estranha do lugar como coisa normal, e a regra é **um problema físico** (um vão, um precipício, água que sobe, chão que não aguenta). | 8 começam no 1º segundo; o Jake's World abre com a situação presa ("acordei num lugar com X e uma contagem"). |
| **2. "Hoje é diferente"** | 2 a 9% (cedo) ou 26 a 41% (tarde) | 9 de 9 | O dia em que a regra vira perigo: o trilho acaba, algo sobe o penhasco, o redemoinho dobrou. | Cedo em 5 de 9 (trem 2%, gigante 2%, redemoinho 7%, casas 0 a 9%, portas 0%). Tarde em 4 de 9 (escada 26%, chão de vidro 28%, barco 34%, ponte 41%). |
| **3. Os costumes, em piadas de uma linha** | começa 4 a 10%, acaba 16 a 36% | 8 de 9 | Lista de 4 a 10 frases curtas de como se vive com a regra. Cada uma é uma piada seca ou uma imagem bonita. | Só o Jake's World não tem. O berni tem a lista mais longa (9 a 36%). |
| **4. O herói e a sua mania** | 4 a 29% (mediana 20%) | 8 de 9 | "Meu nome é X" + uma habilidade, mania ou lugar dele no mundo (o melhor em um jogo, o que mora no último vagão, o que constrói rampas). | 4% berni, 5% OddlyBlox, 17% Dusk, 19% OrangeBlox, 21% trem, 23% escada, 26% ponte, 29% redemoinho. Jake's World: já no 1º segundo. |
| **5. A pista plantada** | plantada 5 a 38%, paga 51 a 98% | **9 de 9** | Um objeto, uma frase de um parente ou a mania do herói, dita sem importância, que resolve o final. Muitos plantam 2 ou 3. | Ex.: a mania do herói vira a solução em 6 de 9; um parente diz a frase-chave em 4 de 9. |
| **6. A ação começa** | 26 a 45% (mediana 33%) | 8 de 9 | O perigo chega de fato (sirene, tremor, a descida, a partida). Antes disso é mundo e personagem. | 26 / 27 / 28 / 31 / 34 / 40 / 41 / 45%. Jake's World: uns 15 a 20%. |
| **7. Obstáculos em escada** | da ação até a virada | 9 de 9; em 3 degraus: 6 de 9 | Tentativas que falham ou pioram, cada uma maior. "Fizemos A, piorou. Fizemos B, piorou mais." | Trem, gigante, redemoinho, ponte, casas e portas têm 3 tentativas ou mais. |
| **8. A virada (descoberta)** | 46 a 79% (mediana **62%**) | **9 de 9** | O herói entende o que a coisa é de verdade, e o problema muda de sentido (o perigo era outro, ou a solução estava atrás). | 46 / 51 / 56 / 56 / 62 / 64 / 66 / 74 / 79%. |
| **9. O plano do herói e a ajuda que cresce** | 61 a 90% | plano: 9 de 9; ajuda em escala: **6 de 9** | O herói usa a mania (passo 4) e a pista (passo 5). Primeiro ele sozinho, depois 1 pessoa, depois 10, depois todos. | Escala de gente no trem (69 a 76%), gigante (84 a 87%), redemoinho (86 a 90%), barco (81 a 87%), chão de vidro (69 a 75%), ponte (66 a 69%). |
| **10. O fecho com retorno** | 90 a 100% | **9 de 9** | Uma ou duas frases finais que **retomam algo do 1º terço** (uma mania, um objeto, um som, um bordão). | A última palavra cai de 0,2 a 2,7 s antes do fim do vídeo [medido]. |

**O que o molde faz com quem assiste** [inferido]:
- A pergunta que segura não é "o que vai acontecer?", e sim **"como alguém sai disso?"**. O problema é físico e está na
  tela desde o começo, então o espectador fica para ver a saída.
- O final parece inevitável porque a mania do herói e a pista foram mostradas antes (passo 5 pago em 9 de 9).
- **A solução é esperteza, não força**: o herói usa o que ele já fazia todo dia (o jogo, a mania, o lugar estranho dele).
- O fim em escala (uma pessoa, dez, o mundo todo) dá o "uau" e serve de clímax visual barato: é a mesma ação, repetida
  por mais gente.

Comparando com o molde do **Kromo Lore** (`cerebro/biblia/kromo-lore.md`, 8 passos): é o mesmo esqueleto (regra, costumes,
família e pista, escada, virada, escala, fecho com retorno) [observado]. A diferença deste formato é o **perigo físico com
prazo** e a **ação mais cedo** (mediana 33%) [medido]. O Kromo Lore é uma das formas deste formato, não outro formato
[inferido].

### O mesmo molde em segundos, para um vídeo de 150 s [inferido das faixas acima]

| Passo | Segundos |
|---|---|
| 1. Lei física do mundo | 0 a 3 s |
| 2. "Hoje é diferente" (versão cedo) | 3 a 12 s |
| 3. Costumes em piadas | 8 a 40 s |
| 4. Herói e mania | 10 a 35 s |
| 5. Pista plantada | entre 10 e 55 s |
| 6. Ação começa | 40 a 55 s |
| 7. Obstáculos em 3 degraus | 50 a 90 s |
| 8. Virada | 85 a 100 s |
| 9. Plano e ajuda que cresce | 95 a 135 s |
| 10. Fecho com retorno | 135 a 150 s |

## 1.2 Os ganchos dos primeiros 10 s

### Os moldes da 1ª frase [observado + medido]

| Molde | Em quantos | Molde abstrato (inventado) |
|---|---|---|
| **"Neste mundo / nesta cidade, [lei física estranha]."** | **6 de 9** (escada, ponte, trem, casas, barco, chão de vidro) | "Nesta cidade, o chão some toda vez que alguém espirra." |
| **"A gente [faz X todo dia]... e hoje [X mudou]."** (o coletivo, sem "neste mundo") | 2 de 9 (gigante, redemoinho) | "A gente mora em cima de uma nuvem. Hoje de manhã, ela começou a chover." |
| **"Eu acordei com [amigos] em [lugar com regra] e [uma contagem]."** | 1 de 9 (portas) | "Acordei com dois amigos num elevador com cinco botões e um relógio correndo." |

- **A narração começa no 1º frame em 9 de 9** (primeira palavra entre 0,00 e 0,05 s) [medido].
- **A 1ª frase tem de 8 a 22 palavras** (mediana 13) [medido]; em português, a do Dusk tem 8.
- **Até os 10 s, 8 de 9 já disseram o que está em jogo** (o vão, o precipício, a contagem, o afundar). A exceção é a
  escada, que abre com maravilha, não com perigo [observado].
- **Um número nos primeiros 10 s em 8 de 9** (cem anos, trinta pés, sessenta trilhos, dez mil pessoas, dez segundos)
  [observado]. Nos primeiros 25% do vídeo, 9 de 9 [observado]. Curiosidade: dois canais diferentes usam o mesmo número
  "412" para a mesma função (contar quantas vezes algo já deu errado) [observado]. É um molde que circula: um número
  grande e quebrado parece de verdade [inferido].
- Fala nos 10 primeiros segundos: de 32 a 49 palavras [medido].

### O que se vê nos 2 primeiros segundos [observado nos frames de 0,1 s, 1,0 s e 2,0 s]

| O que aparece | Em quantos |
|---|---|
| **Nenhum corte nos primeiros 3 s** | **8 de 9** [medido] (só o trem corta uma vez) |
| A câmera já se mexendo (voando, subindo, descendo, avançando) | 9 de 9 |
| **A lei do mundo ou o perigo inteiro dentro do quadro até 2 s** (a escada no céu, a horda, a mão do gigante, a cidade-barco, as três portas com o relógio) | 5 de 9 |
| Só o cenário da lei, sem o perigo ainda (o trem, o mar de gente nadando, o chão de vidro, as casas) | 4 de 9 |
| Movimento dentro da imagem maior nos 2 primeiros segundos do que no resto do vídeo | 6 de 9 [medido] (de 1,2 a 4,7 vezes) |
| O herói ou o narrador na tela | 5 de 9 |
| **Um rosto em close com expressão forte** | **1 de 9** (só o Jake's World: olhos enormes de susto no 1º frame) |

**Diferença importante para o terror com virada** [observado + inferido]: aqui, o que prende nos 2 primeiros segundos
é o **espetáculo do mundo** (escala, perigo físico, câmera voando), não o rosto. O rosto exagerado nos 2 primeiros
segundos aparece em 1 de 9. Isso não contradiz o que o usuário viu no terror (rosto + bizarrice no mesmo frame); só
mostra que, neste formato, a "bizarrice" é o lugar, e o rosto vem depois. A medida de "movimento nos 3 s contra o resto"
deste formato é a maior dos quatro formatos: **2,7 vezes** (terror 2,0; desigualdade 1,3; comédia 1,3) [medido].

## 1.3 Como prende até o fim [observado, com contagem]

| Recurso | Em quantos | Como aparece |
|---|---|---|
| **Pista plantada e paga** | 9 de 9 | Plantada entre 5 e 38%, paga entre 51 e 98%. Vários plantam 2 ou 3 e pagam todas. |
| **Prazo** | 7 de 9 | Contagem com número na tela: 2 de 9 (o trem conta os trilhos de 60 até 3; as portas mostram 00:10, depois 1/3 e 02:59, depois 3/3 e 00:02). Prazo sem número (algo chegando, "antes de escurecer", a corda soltando uma volta por vez): 5 de 9. |
| **Obstáculos em 3 degraus** | 6 de 9 | Âncora, guarda-chuvas, soltar vagões; ou sino, pedras, se esconder. |
| **Uma escolha difícil do herói** | 7 de 9 | Ir contra todo mundo (nadar ao contrário, soltar a mão, virar para trás) ou escolher quem salvar. |
| **Contagem que encolhe dita em voz alta** | 3 de 9 | "Vinte. Dez. Três, dois, um." |
| **Ajuda em escala no clímax** | 6 de 9 | Uma pessoa, depois dez, depois cem, depois todos. |
| **Uma perda real** (alguém morre ou se sacrifica, ou já morreu) | 4 de 9 | Avó que morreu, mecânico que se sacrifica, mãe e avô que "foram para o meio", o vizinho levado. Sempre sem sangue: a perda é dita, não mostrada. |
| **Bordão ou som que volta** | 5 de 9 | Um toque duplo na tigela, uma buzina, "vê alguma coisa?", um "shh". |
| **Ritmo de fala sem buraco** | 9 de 9 [medido] | A maior pausa vai de 0,28 a 0,66 s. **Nenhuma pausa passa de 0,7 s** em nenhum vídeo. |

## 1.4 Tipos de final e de última frase

### Final [observado]

| Tipo | Em quantos |
|---|---|
| **Fechado e feliz** (o problema acaba, todos se salvam) | 4 de 9 (trem, gigante, casas, barco) |
| **Fechado e agridoce** (salvos, mas com perda ou saudade) | 3 de 9 (escada, ponte, redemoinho) |
| **Virada sombria que reabre** (salvou, mas descobre que é igual do outro lado) | 1 de 9 (chão de vidro, o português) |
| **Loop cômico com perigo novo** (volta a 1ª fala e começa outro problema) | 1 de 9 (portas) |

Final fechado: **7 de 9**. Nenhum termina com "parte 2" escrito ou dito [observado].

### A última frase [medido + observado]

- **Retoma algo do 1º terço em 9 de 9**: um aceno, uma buzina, o último vagão, o sino, "parece a mãe" no lugar da
  piada da batata, o céu, a casinha do cachorro, "pássaro só pousa em terra", a 1ª fala repetida.
- **Tamanho: de 1 a 16 palavras, mediana 6.** 6 de 9 têm 8 palavras ou menos.
- Três jeitos de terminar a frase:
  - **imagem com emoção** (quem se foi acenando de volta; a irmã vendo o rosto): 3 de 9;
  - **piada que retoma** (o vizinho ainda segurando o sino; o cachorrinho levando a casinha para passear): 3 de 9;
  - **moral curta** ("a gente só não era grande o bastante ainda"; "nunca confie no [coisa do começo]"): 2 de 9;
  - **o grito do nome** que reabre o loop: 1 de 9.
- **Pedido de inscrição dentro da história em 2 de 9** (trem e chão de vidro), sempre nos últimos 2 a 4 s, ligado ao
  mundo ("guardo um lugar pra você no [lugar do mundo]"). Os outros 7 não pedem nada [observado].

## 1.5 Tom [observado + inferido]

- **Maravilha + humor seco + perigo**, nessa ordem de peso. Os costumes são piadas de uma linha ditas sem rir
  (a sopa que se serve sozinha na curva, o chapéu do prefeito que se perde no túnel) [observado].
- A perda existe (4 de 9), mas é dita em uma frase e nunca mostrada com violência [observado].
- O herói é criança ou jovem, quase sempre com um irmão pequeno, um avô ou uma avó por perto (7 de 9) [observado].
  O irmão pequeno faz a coisa fofa e arriscada; o avô planta a pista [observado].
- Tem um "sermão" escondido em 6 de 9: olhar para trás também é útil, juntos somos maiores, o perigo era a gente
  mesmo [inferido]. Ele vem como descoberta do herói, nunca como lição falada para o público.
- O Jake's World é outro tom: comédia de amigos, provocação e gritos, perigo exagerado e bobo [observado].

## 1.6 Câmera, cortes, planos, transições e atuação

### Números do formato [medido] (mediana, mínimo e máximo nos 9)

| Medida | Aventura | Terror com virada | Desigualdade | Comédia |
|---|---|---|---|---|
| Duração | 141 s (120 a 175) | 159 s | 159 s | 83 s |
| **Cortes por minuto** | **20,5** (10,7 a 43,1) | 31,4 | 34,0 | 30,0 |
| **Plano mediano** | **2,07 s** (1,05 a 4,88) | 1,46 s | 1,44 s | 1,47 s |
| **Câmera de lado (pan por s)** | **15,7** (4,8 a 36,8) | 9,6 | 8,7 | 2,6 |
| Zoom por s | 18,6 (4,2 a 56,6) | 13,4 | 20,3 | 7,0 |
| Movimento dentro da imagem | 0,103 (0,0 a 0,363) | 0,049 | 0,101 | 0,075 |
| Cortes nos 3 primeiros s | **0** (0 a 1) | 1,5 | 3,0 | 0,5 |
| Sílabas por s, falando | 6,4 (5,6 a 7,5) | 6,6 | 7,1 | 6,7 |
| Fala ocupa | 84% (73 a 89) | 83,5% | 82% | 81% |

**Confirmado: este formato corta menos e anda mais com a câmera** [medido]. São uns 35% menos cortes que o terror e a
desigualdade, planos 40% mais longos, e a maior câmera de lado dos quatro formatos (1,6 a 1,8 vez a dos outros). A
explicação [inferido]: a história é sobre **atravessar um lugar**, então a câmera faz a viagem junto: segue o herói
subindo, voa por cima da cidade, desce do céu até o chão. Cortar quebraria a noção de distância e de tamanho, que é o
que dá medo e maravilha aqui. Quando corta, é para mudar de lugar ou para a reação de alguém.

### Por vídeo [medido]

| Vídeo | Cortes/min | Plano mediano | Planos ≥ 4 s (% do tempo) | Plano mais longo | Planos < 1 s | Movimento na imagem |
|---|---|---|---|---|---|---|
| OddlyBlox (gigante) | **10,7** | **4,88 s** | **83%** | 14,8 s | 2 | 0,03 |
| ItsGuest (redemoinho) | 14,5 | 3,48 s | 78% | 11,8 s | 10 | 0,18 |
| berni (barco) | 16,8 | 3,25 s | 46% | 12,4 s | 2 | 0,10 |
| SensBlox (ponte) | 19,2 | 2,48 s | 42% | 7,9 s | 2 | 0,07 |
| SensBlox (escada) | 20,5 | 1,98 s | 52% | 13,9 s | 8 | 0,07 |
| OrangeBlox (casas) | 21,5 | 2,07 s | 46% | 13,1 s | 6 | **0,37** |
| Dusk (chão de vidro, PT) | 25,7 | 1,78 s | 28% | 11,8 s | 2 | **0,00** |
| CusterkMC (trem) | 32,3 | 1,53 s | 9% | 4,5 s | 9 | 0,21 |
| Jake's World (portas) | **43,1** | **1,05 s** | 11% | 7,9 s | **54** | 0,20 |

O ritmo é igual do começo ao fim na maioria: os cortes por minuto em cada terço do vídeo mudam pouco (ex.: escada 21,
19,5, 21; Dusk 26,7, 22,6, 27,7) [medido]. Em 3 de 9 o terço do meio corta mais (redemoinho 10, 23, 10; casas 18, 27,
19; ponte 17, 21, 20), que é onde fica a escada de obstáculos [medido].

### Os dois jeitos de filmar dentro do formato [medido + observado]

1. **Câmera contínua, "de drone"** (6 de 9: OddlyBlox, ItsGuest, SensBlox ×2, OrangeBlox, berni): de 42 a 83% do tempo
   em planos de 4 s ou mais, com planos de até 12 a 15 s. A câmera sobe por penhascos, segue o barco de cima, gira em
   volta do redemoinho, entra pela janela. Planos curtos só para reação e impacto.
2. **Corte rápido** (3 de 9: Jake's World, CusterkMC, Dusk): de 9 a 28% do tempo em planos longos; 26 a 43 cortes por
   minuto. O Jake's World é diálogo (cada fala ganha o close de quem fala, 54 planos com menos de 1 s); o CusterkMC é
   uma imagem por frase; o Dusk é quase uma sequência de fotos (movimento na imagem 0,00 e câmera quase parada: zoom 4,2
   e pan 3,4, os menores do formato).

### Transições [observado nas folhas; parcial, porque a folha mostra um frame por plano]

- **Corte seco** é a regra em 9 de 9.
- **Virada de chicote com borrão** entre lugares: OddlyBlox e berni.
- **Clarão branco** para entrar numa lembrança ou numa sacada: ItsGuest (dois frames brancos em 87,5 s, na hora em que o
  herói lembra do avô) e o último plano do Jake's World.
- **Lembrança em dourado transparente**: a escada mostra as lembranças como bonecos dourados e brilhantes no mesmo
  cenário, sem corte para outro lugar.
- **Escuro de 1 frame** antes de uma descoberta: OrangeBlox em 104,7 s.
- **Contadores dentro do mundo** que mudam de plano a plano: o trem (60, 59, ..., 3, depois 14), as portas (relógio,
  placa "1/3", "57 minutos depois", "3/3").

### Movimento e atuação dos personagens [observado + medido]

- **As ações são de verdade** em 8 de 9: quem empurra encosta (a cidade empurrando o ovo), quem carrega segura (o trilho
  passado de mão em mão), quem cai sai do quadro pela força (o gigante caindo abraçado ao ovo). Bate com a regra do
  projeto de ações reais. A exceção é o Dusk, com poses paradas (movimento 0,00) [medido + observado].
- **Multidão de verdade** onde a narração fala de "todos": 6 de 9 mostram dezenas a milhares de bonecos (a horda, os
  30 no ônibus, os bilhões nadando, as 10 mil pessoas-barco, a cidade inteira) [observado].
- **Expressões dos rostos** [observado]: fortes e exageradas em 3 de 9 (Jake's World, OrangeBlox, berni); médias em 4
  (SensBlox ×2, OddlyBlox, ItsGuest: sobrancelha brava, boca em "o"); sem mudança em 2 (CusterkMC, de pele de
  Minecraft; Dusk, de rosto padrão). Ou seja, aqui o rosto ajuda, mas não carrega o vídeo como no terror e no Jake's
  World.
- **"Soco" no começo do plano** (o pequeno zoom no corte): forte no berni (3,4), médio na escada, na ponte e nas casas
  (1,5 a 1,7), quase nenhum nos outros [medido]. Não é padrão do formato.

## 1.7 Diferenças entre canais dentro do formato [observado + medido]

| Canal | O que é só dele |
|---|---|
| **SensBlox** (2) | Fábula de maravilha com perda (avó, mecânico). Fala mais calma: 5,8 sílabas por s e 201 a 205 palavras por minuto, as mais lentas do formato. 51% das frases da ponte têm até 4 palavras ("Todo dia. Sozinho. Ninguém sabe por quê."). Câmera voando por cenários enormes. |
| **CusterkMC** | Mundo de Minecraft. Contador grande na tela o tempo todo (o prazo é visível). Uma imagem por frase (32 cortes por minuto). Fecha com o pedido de inscrição ligado ao mundo. |
| **OddlyBlox** | O mais "cinema": 10,7 cortes por minuto, planos de até 15 s, câmera de drone, cor quase cinza (saturação 0,27). Gigante quase realista contra bonecos simples. |
| **ItsGuestCap** | O mais rápido em inglês (7,2 sílabas por s, 270 palavras por minuto), mas com planos longos (3,5 s). 43% das frases têm até 4 palavras. Multidão de bilhões. |
| **Dusk** (PT) | O único em português. Fala mais rápida do formato (7,5 sílabas por s, 224 palavras por minuto). Cenas paradas, visual de Roblox Studio simples, legenda amarela em maiúsculas. Final sombrio + pedido de inscrição + moral. |
| **OrangeBlox** | O mais "Pixar": bichos fofos de olhos grandes, rostos com lágrima e boca aberta, muita ação dentro do quadro (0,37). Abre no meio do problema (a irmã segurando a corda) e explica o mundo depois. |
| **berni** | Humor seco em lista longa (as funções de cada um no barco). Ideia visual forte: o mundo é feito de gente. |
| **Jake's World** | Comédia de três amigos, quase tudo em diálogo (11 perguntas no texto, 46% das frases com até 4 palavras), 43 cortes por minuto, rosto exagerado em close a cada fala, contadores no mundo, final em loop com perigo novo. |

---

# PARTE 2 · IDENTIDADE VISUAL (só estética)

## 2.1 Cor e brilho [medido]

| Vídeo | Brilho (luma) | Saturação | Frames escuros | Nitidez |
|---|---|---|---|---|
| SensBlox escada | 0,45 | 0,42 | 0% | 882 |
| SensBlox ponte | 0,33 | 0,44 | 1,2% | 925 |
| CusterkMC trem | 0,35 | 0,61 | 0% | 798 |
| OddlyBlox gigante | 0,46 | **0,27** | 0,1% | **1.658** |
| ItsGuest redemoinho | 0,35 | 0,57 | 0,1% | 958 |
| Dusk chão de vidro | 0,36 | 0,62 | 0% | 1.444 |
| OrangeBlox casas | 0,49 | 0,56 | **7,1%** | 1.433 |
| berni barco | **0,54** | 0,40 | 0% | 805 |
| Jake's World portas | 0,38 | **0,67** | 3,8% | 1.071 |
| **Mediana do formato** | **0,38** | **0,56** | | |

- A saturação mediana (0,56) é a **maior dos quatro formatos** (terror 0,49; desigualdade 0,51; comédia 0,48) e o brilho
  (0,38) fica no meio [medido].
- Duas famílias de cor [observado]: **natural de fotografia** (OddlyBlox, berni, SensBlox: céu, pedra, mar e madeira de
  verdade, saturação 0,27 a 0,44) e **brinquedo colorido** (Jake's World, Dusk, CusterkMC, OrangeBlox, ItsGuest: 0,56 a
  0,67).
- **Quase não há escuro**: só OrangeBlox (7%) e Jake's World (4%) passam de 2% de frames escuros [medido]. É um formato
  de dia.
- A nitidez de todos (798 a 1.658) é bem maior que a dos nossos S09 e S10 (511 a 560, medidos na análise 08) [medido].

## 2.2 Luz, sombra e acabamento [observado]

- **Luz de dia em 7 de 9**: sol aberto, céu com nuvens de verdade (HDRI), pôr do sol rosado na ponte e na escada. Noite
  só em trechos (o bunker da ponte, o subterrâneo azul do Dusk).
- **Sombra dura de sol** e luz volumétrica nos realistas (SensBlox, OddlyBlox). Nos de estilo jogo (Dusk, Jake's World),
  luz chapada sem sombra marcada.
- **Profundidade de campo** suave nos planos de rosto (SensBlox, OrangeBlox, ItsGuest); fundo nítido nos planos abertos.
- **Brilho de lembrança** dourado e transparente (escada), e partículas no ar (folhas caindo, neve, faíscas).
- Água de verdade (ondas, espuma, redemoinho) em 4 de 9: redemoinho, barco, casas, ponte.

## 2.3 Como os personagens são feitos [observado]

- **Bonecos de blocos do Roblox em 8 de 9** (CusterkMC usa pele de Minecraft). Corpo clássico de blocos; roupas lisas ou
  com textura leve.
- **Rostos, três estilos:**
  1. **Mínimo**: cabeça branca lisa, olhos de ponto, sobrancelha de traço, boca em "o" ou em linha (SensBlox; ItsGuest
     com o rosto clássico amarelo).
  2. **Rosto clássico do Roblox** de traço fino (OddlyBlox, Dusk, berni), com variações bravas (sobrancelha em V, boca
     aberta com dentes, rosto vermelho de raiva no berni).
  3. **Rosto desenhado exagerado** (Jake's World, OrangeBlox): olhos enormes brancos com pupila pequena, boca preta aberta
     gritando, dentes, lágrima em faixa azul, olho de lado debochado. É o mais perto do que o usuário pediu para a
     biblioteca de expressões.
- **Monstros e bichos fora do padrão dos bonecos**: gigante de pedra quase realista (OddlyBlox), zumbis em massa
  (SensBlox), cachorros fofos de olhos de pelúcia (OrangeBlox), palhaço enorme (Jake's World). **O contraste "boneco
  simples x ameaça detalhada" está em 5 de 9.**
- **Escala**: a ameaça ou o lugar é dezenas de vezes maior que o boneco em 7 de 9 (escada até as nuvens, redemoinho do
  tamanho de um país, gigante do tamanho da igreja, ponte com horda).

## 2.4 Cenários e materiais [observado]

- **Realistas**: pedra, madeira velha, metal enferrujado, grama alta, mar de verdade, céu de foto (SensBlox, OddlyBlox,
  berni, ItsGuest). Vilas europeias de pedra e telhado colorido (OddlyBlox), cidade arruinada (ponte).
- **Estilo brinquedo**: casas de cores pastel, árvores redondas, chão de xadrez colorido, paredes cheias de desenhos
  (Jake's World, OrangeBlox, Dusk).
- **Placas e contadores dentro do mundo**, nunca colados por cima: placa de madeira com número (ponte), placa "WORKSHOP",
  relógio digital e telas na parede (Jake's World). O CusterkMC é a exceção: o contador é um selo na tela.

## 2.5 A aparência da legenda [observado; área medida]

- **Área muito pequena**: mediana 0,6% da tela [medido] (terror 0,6%; desigualdade 1,2%).
- **Uma palavra por vez em 7 de 9** (SensBlox ×2, CusterkMC, OddlyBlox, ItsGuest, Dusk, berni). Duas a quatro
  palavras em 2 de 9 (OrangeBlox, Jake's World).
- **Posição**: no meio para baixo, de 67 a 74% da altura da tela, centralizada, em 9 de 9.
- **Cor**: branca com contorno ou sombra preta em 8 de 9 (só o Dusk é amarelo). Destaque de palavra-chave em vermelho (CusterkMC, nas palavras
  do perigo: trilhos, sessenta, túnel, três) ou em amarelo (OrangeBlox). Amarela inteira em maiúsculas, fonte de gibi, no
  Dusk, com as palavras pequenas (de, se, é) **menores** que as importantes. No Jake's World: narração em branco,
  **falas gritadas em vermelho e maiúsculas**.
- **Fonte**: arredondada e grossa (SensBlox, ItsGuest), condensada em maiúsculas (berni), fina e pequena (OddlyBlox).

---

# O que adaptar para o Kromo

Bonecos de blocos 3D no Blender, voz em português, uns 150 s. A **identidade visual do Kromo quase não muda**
[usuário, 26/12/2026]; o que muda por formato é o conteúdo. Por isso a lista abaixo é quase toda de conteúdo.

**Conteúdo**
1. **Molde de 10 passos** da seção 1.1, com a ação começando entre 40 e 55 s e a virada perto de 90 s (60% do vídeo).
2. **1ª frase = lei física do mundo**, de 8 a 15 palavras, no 1º frame, com um número até os 10 s. Ex. inventado: "Nesta
   cidade, a ponte só aparece quando a lua está cheia. E a lua sumiu faz trinta dias."
3. **Kromo como herói com uma mania que salva** (o que ele faz todo dia vira a solução). Plante a mania até uns 35 s e
   pague depois de 90 s.
4. **Prazo visível dentro do mundo** (placa, relógio, luzes que apagam), mostrado de 3 a 5 vezes: no começo, no meio e
   perto do fim.
5. **Clímax em escala**: Kromo sozinho, depois um, depois dez, depois a cidade inteira, com **20 a 30 bonecos ou mais**
   na tela, como manda a regra das ações reais.
6. **Fecho de até 8 palavras que retoma algo dos primeiros 50 s.** Final fechado.
7. **Quantidade de fala em português**: o Dusk fala 224 palavras por minuto (7,5 sílabas por s) [medido]; o nosso S20
   saiu com 216 palavras por minuto [medido no `LEIAME` da narração]. Para 150 s: **uns 520 a 560 palavras**. Não dá para
   comparar com as 201 a 279 palavras por minuto dos vídeos em inglês, porque a palavra em português tem mais sílabas
   (uns 2 contra uns 1,4 em inglês) [inferido]; a medida que vale entre línguas é a de sílabas por segundo (6,4 de
   mediana no formato).
8. **Sem pausa longa**: nenhuma referência passa de 0,7 s de pausa [medido]. Pausa "dramática" de 1 s ou mais não é do
   formato.

**Câmera e cortes**
9. **Primeiros 3 s sem corte**, com a câmera já andando e mostrando a lei do mundo (e, se der, o rosto do Kromo reagindo
   no mesmo plano: junta o que funcionou no terror com o espetáculo deste formato) [inferido].
10. **De 15 a 22 cortes por minuto** e plano mediano de 2 a 3,5 s no modo "drone"; de 40 a 80% do tempo em planos de 4 s
    ou mais. Isso é **menos da metade** dos 52 cortes por minuto do nosso S09 [medido, análise 08].
11. **Câmera que viaja** (seguir o Kromo subindo, voar por cima do lugar, descer do céu) em vez de corte para mostrar
    distância. Pan perto de 15 na escala das medidas (o S09 tinha 52, o ItsGuest 14) [medido].
12. **Transições**: corte seco; clarão branco de 2 frames para a sacada; lembrança em dourado no mesmo cenário.

**Visual (só o que cabe sem mudar a identidade do Kromo)**
13. Céu HDRI de dia do Poly Haven, mar com o Ocean Modifier, multidões com Geometry Nodes, ameaça grande e detalhada do
    Sketchfab contra os bonecos de blocos. Saturação perto de 0,5 a 0,6, dia, quase sem escuro.
14. Legenda pequena, uma palavra por vez, no meio para baixo; se usar diálogo, falas gritadas em vermelho maiúsculo.
15. Os rostos exagerados da biblioteca do Kromo entram nas reações (meio e fim), não precisam carregar o começo.

# O que isso muda no S20 ("Escolha uma porta")

O S20 (`roteiros/s20-escolha-uma-porta/historia.md`) segue a referência quase no mesmo tempo [medido nas palavras]:

| Momento | Referência | S20 |
|---|---|---|
| Narrador cai no salão das portas | 20% | 16% |
| Ligações para os amigos | 28 a 47% | 28 a 49% |
| "Já abri centenas de portas" | 47% | 49% |
| Acha o 1º amigo pelo som | 50% | 51% |
| Acha o 2º amigo | 66 a 71% | 70% |
| Junta os dois perigos | 77 a 88% | 81 a 90% |
| Saem com 1 segundo | 90% | 90 a 91% |
| Piada que retoma | 93 a 98% | 93 a 96% |
| Perigo novo no fim | 98 a 100% | 96 a 100% |

O esqueleto está certo. O que muda:

1. **Abertura.** A referência começa num **close do rosto do narrador com olhos enormes de susto (0,1 s)**, abre para os
   três no chão (1,0 s) e mostra as três portas com o relógio (2,0 s), **sem corte detectado nos primeiros 3 s**
   [observado + medido]. O S20 planeja "a câmera desce do relógio até os três": perde o rosto e mostra as portas tarde.
   **Proposta:** começar no rosto do Kromo assustado, puxar a câmera para trás até os três e as portas com o relógio,
   tudo em um plano só de 2 a 3 s.
2. **Ritmo de cortes.** A referência tem 43 cortes por minuto e 54 planos com menos de 1 s, por causa do diálogo
   [medido]. O S20 é o mesmo tipo de história (ligações, gritos), então **35 a 45 cortes por minuto nas ligações e nos
   gritos** é o certo para ele, **não** os 20 da mediana do formato. Planos longos (4 a 8 s) só no salão das portas e na
   corrida final.
3. **O prazo precisa aparecer.** A referência mostra o relógio ou o placar **4 vezes**: a 1%, 9%, 45% e 89% do vídeo
   (10 s, 4 s, "1/3 e 02:59", "3/3 e 00:02") [observado]. O S20 proíbe número na tela (o relógio é um círculo que
   esvazia). **Proposta:** manter o círculo, mas mostrá-lo nesses 4 momentos, ficar vermelho no fim, e pôr **três luzes
   na porta de saída** que acendem uma por amigo (faz o papel do "1/3, 3/3" sem texto).
4. **Três falas estão quase traduzidas da referência** e o usuário pediu para mudar "as falas e as piadas": "faz o maior
   barulho que você puder", "passa por baixo do [amigo]! Confia!" e "saímos com um segundo sobrando" têm o mesmo
   sentido e a mesma forma das linhas originais [observado]. A ideia (achar pelo som, juntar os perigos, sair no
   limite) fica; a frase deve ser outra. A piada das portas abertas em sequência ("a primeira dava em X, a segunda em Y,
   a terceira eu fechei rápido") também segue o mesmo molde da referência; ela foi mantida porque o usuário pediu a cena
   do monstro de costas, mas vale trocar a forma de dizer.
5. **Loop no fim.** A referência repete no fim a 1ª fala interrompida do comilão, agora com outra comida, e corta no grito
   do nome [observado]. O S20 já retoma a isca (bom), mas não repete nada do começo. **Proposta:** o Teteu grita uma
   frase dele aos 5% e a repete na última linha, numa versão nova.
6. **Pausas.** O S20 marca **[pausa]** em 6 lugares. Nenhuma referência passa de 0,7 s de pausa [medido]. Manter as
   pausas abaixo de 0,6 s.
7. **Duração.** O S20 tem 130 s e 469 palavras; a referência tem 157 s. 130 s está dentro do formato (120 a 175), então
   **não precisa crescer**. Se crescer, o lugar é uma 2ª rodada de ligações, como a referência faz [observado].
8. **Rostos.** Na referência, cada fala ganha um close do rosto de quem fala, com expressão exagerada (olhos enormes,
   boca gritando, olhar debochado) [observado]. No S20, isso pede a biblioteca de expressões do Kromo, do Léo e do Teteu
   em closes curtos, de 0,5 a 1 s.
9. **Legenda.** Na referência, as falas gritadas ficam em vermelho e maiúsculas, a narração em branco [observado]. Cabe
   no padrão do canal (palavra-chave em vermelho).

# O que não copiar

- Os mundos e as ideias de cada vídeo: a escada das estações, o ônibus que pula o vão pela rampa, o trem que nunca para,
  o gigante e o ovo, o redemoinho feito pelas pessoas, o chão de vidro com gente embaixo e o céu que é um tapete, as
  casas que sobem com a maré, a cidade feita de gente, o palhaço, a pizza e a piñata.
- Nomes de personagens, as falas, os bordões e as piadas (a batata, o sino, o pato, a meia de suéter).
- O número "412" e qualquer número ou detalhe exato das referências.
- A frase final no estilo "nunca confie no [coisa]" e o pedido de inscrição com as mesmas palavras.
- O contador do CusterkMC (selo na tela, com a mesma forma e cores) e a fonte amarela de gibi do Dusk.
- As músicas, as vozes e os efeitos das referências.
- O que copiar é só o **jeito**: lei física na 1ª frase, mania que salva, pista plantada e paga, ação aos 33%, virada
  aos 62%, ajuda em escala, fecho que retoma, câmera que viaja e poucos cortes.
