# Formato "terror com virada": identidade de conteúdo e identidade visual (26/12/2026, análise frame a frame)

Pedido [usuário, 26/12/2026]: separar as referências por **formato de história**, porque "terror tem métricas totalmente diferentes das
métricas de uma história de herói animada". Cada formato vira uma skill de produção, com a sua identidade de conteúdo e a sua identidade
visual. Este arquivo é o do **terror com virada**.

**Base: 16 Shorts**
- Baseplate (7): XVmrVgXTqD8, l3miv_zzRJ4, N0mHaSxXqCI, q6V41yMV9tE, -n5OhGvm-fw, 5MTmRxP48lc, ECxo4BdOyWI;
- KirbyFloats (2): 23qMYt1D9L4, CS1nd7khqJc;
- Volze (1): YNd0x3q3CRQ;
- Zennik (2): vRGWzsL6BPE, rzuf98SHed4;
- Custki (1, em português): XMGgxe8tjzs;
- Zuppo (1): bofZk0-i-EI;
- PAGSUBLOXX (1): 8QsuRiybLkU;
- Grans (1): 5AnnvtTqMZE.

**Como foi medido**
- **Todos os frames** de cada vídeo foram lidos com `ferramentas/quadro_a_quadro.py`: cortes, zoom, pan, giro, movimento dentro do
  plano, brilho, saturação e faixa da legenda.
- A fala foi transcrita com o tempo de cada palavra (faster-whisper, local).
- Cada passo da história foi localizado pela 1ª palavra dele, em % da duração do vídeo.
- Foram olhadas as folhas com um frame do meio de cada plano (pelo menos 2 folhas de cada canal com mais de um vídeo; 1 folha dos canais
  com poucos planos).
- Também foi olhada uma folha extra dos frames em 0,3 s, 1,0 s e 1,8 s dos 16 vídeos.
- As métricas do formato (mediana e faixa) estão em `analises/10-formatos/metricas-por-formato.json`, na chave "terror-com-virada".

**Marcas**
- [medido]: saiu de uma ferramenta.
- [observado]: visto nos frames ou lido na transcrição.
- [inferido]: interpretação minha.

**Regra do canal:** daqui só saem moldes e números. Nenhuma história, fala, nome, monstro ou cenário das referências entra no Kromo. As
frases de exemplo abaixo são moldes abstratos ou inventadas.

**Aviso de sinceridade sobre a amostra** [observado]
- **Dois dos 16 vídeos ficam na borda do formato:**
  - o **PAGSUBLOXX** é mais "herói rejeitado que vira o mais forte", ou seja, ação com poder; está mais perto de "desigualdade com herói
    exceção";
  - o **Grans** não tem regra do mundo: é um relato de sobrevivência de 90 s, com final de "continua".
- Eles foram contados (o grupo foi definido assim), mas onde distorcem a conta isso está dito.
- **O núcleo do formato são os outros 14**, e o Baseplate pesa 7 deles. Por isso a parte 1.8 separa o que é do formato do que é só jeito
  do Baseplate.

---

# PARTE 1: IDENTIDADE DE CONTEÚDO

(A história e como ela aparece: estrutura, ritmo, câmera, cortes, transição, dinamismo, movimento e atuação.)

## 1.1 Números gerais do formato [medido]

| Medida | Mediana | Faixa (mín.–máx.) |
|---|---|---|
| Duração | **159 s** | 90–170 s (15 dos 16 entre 134 e 170 s) |
| Cortes por minuto | **31,4** | 3,1–71,1 (depende muito do canal; ver 1.6) |
| Duração do plano (mediana) | **1,46 s** | 0,71–13,7 s |
| Sílabas por segundo, só enquanto fala | **6,6** | 6,2–7,0 (o Custki, em português: 6,8) |
| Tempo com fala | **83,5%** do vídeo | 72–93% |
| 1ª palavra | **0,0 s** | 0,0 s nos 16 |
| Fim da fala | a fala termina de 0,1 a 2,5 s antes do último frame | 16 de 16 |
| Cortes nos primeiros 3 s | 1,5 | 0–6 |
| Movimento nos 3 primeiros s contra o resto | **1,96×** | 0,19–1.135× (mais movimento no começo em 11 de 16) |
| Zoom da câmera (mediana do valor absoluto) | **13,4% por segundo** | 7,9–32,9 |
| Pan da câmera (mediana) | **9,6% da largura por segundo** | 4,3–43 |

**Ressalva sobre as pausas** [medido + inferido]
- O transcritor achou 0 pausas acima de 1 s em 14 dos 16 vídeos. O PAGSUBLOXX tem 4, e são as pausas das lutas.
- Esse transcritor tende a "esticar" as palavras por cima dos silêncios. Então leia assim: **não existe pausa longa**, mas pode haver
  respiros de 0,2 a 0,5 s que a medida não separa.

## 1.2 O molde da história, passo a passo, com onde cada passo cai [observado na transcrição; posições medidas pelo tempo das palavras]

| # | Passo | O que acontece | Onde cai (% do vídeo) | Em quantos vídeos |
|---|---|---|---|---|
| 1 | **A regra do mundo** | 1ª frase: "Em [lugar], se [ação comum], [castigo]". O castigo é físico e visível (virar pedra, ser levado, virar árvore, ser jogado longe). | **0%** (a 1ª palavra) | **15 de 16** (só o Grans não tem) |
| 2 | **A porta fechada** | Uma frase absoluta que tira a esperança: ninguém nunca venceu, ninguém nunca voltou, ninguém fala disso. | **1,5–6,2%** em 11 vídeos; até 15,5% em mais 2 | **13 de 16** |
| 3 | **A vez do herói** | O narrador, ou alguém que ele ama, entra na regra AGORA, com marca de tempo ("esta noite", "hoje de manhã", "esta semana"). | **0–6,2%** (de 0 a 10 s) em 11 vídeos | **11 de 16** antes de 10%; nos outros 5, entre 13% e 30% |
| 4 | **Como a regra funciona** | 2 a 5 frases curtas com os detalhes e os costumes do lugar ("por isso todo mundo faz tal coisa"). | 5–25% | 16 de 16 |
| 5 | **O caso anterior** | Alguém (amigo, vizinho, professor, irmão mais velho) já sofreu a regra, e o castigo é mostrado de verdade. | **4,8–31,8%** (mediana ~17%) | **13 de 16**; com nome próprio em 8 |
| 6 | **A pista plantada** | Um detalhe dito "de passagem" que vai explicar a virada (um objeto, uma frase de alguém, um costume estranho). | **12–50%** (mediana ~27%) | **15 de 16** (o Grans não planta) |
| 7 | **O monstro descrito** | Tamanho comparado com uma coisa conhecida e um detalhe estranho do corpo. | **2 jeitos**: logo no começo (0–18%, em 8 vídeos) ou guardado para uma revelação no meio (40–65%, em 6 vídeos) | 14 de 16 (em 2, o que persegue nunca é mostrado) |
| 8 | **A escada** | A ameaça chega mais perto em degraus, quase sempre contados: 3 erros, 3 suspeitos, passos contados, letras uma por noite, contagem regressiva. | **33–90%** | **14 de 16** (só o rzuf e o Grans não têm uma escada clara) |
| 9 | **O ponto mais baixo** | Todos contra o herói, ou o herói preso, travado ou sozinho, logo antes da virada. | **55–85%** | 12 de 16 [observado; a fronteira é subjetiva] |
| 10 | **A virada final** | A verdade escondida aparece e muda o sentido de tudo (tipos na parte 1.5). | **74–92,5%**; **13 de 16 entre 81% e 93%** | **16 de 16** |
| 11 | **A última frase** | Curta, retoma algo do começo e fecha com emoção ou com ameaça. | Os últimos 0,3–3,4 s | 16 de 16; retoma o começo em **15 de 16** |

**Virada dupla** [observado]
- Em **8 dos 16 vídeos** há duas viradas: uma no meio (57–81%) e outra perto do fim (88–98%).
- Exemplos do molde: "o herói vence... e no último segundo aparece o preço"; "o monstro era bom... e então o mundo inteiro muda".
- Quando há duas, a 2ª costuma ser a mais escura.

**Regra de três** [observado]
- Aparece em quase todos os vídeos e em todas as escalas:
  - três tentativas de outros antes da do herói (3 vídeos);
  - três suspeitos (1);
  - três erros (1);
  - três estátuas no fim (1);
  - contagens "um, dez, cem" (2) e "três, dois, um" (2).

## 1.3 Os ganchos dos primeiros 10 segundos [observado + medido]

**A 1ª frase**
- Tem de **4 a 27 palavras** (mediana **11,5**) e dura de **1,1 a 6,0 s** (mediana ~2,5 s) [medido].
- Moldes encontrados (contagem nos 16):

| Molde da 1ª frase (abstrato) | Vídeos |
|---|---|
| "Em [este lugar], se [ação], [castigo]." | **9** (7 do Baseplate, 1 do KirbyFloats e o Custki com "Na minha cidade") |
| "Em [este mundo/reino], quando você faz [idade], [ritual]." | 2 (Zuppo, PAGSUBLOXX) |
| Frase da regra dita como costume de todo mundo: "A gente nunca [faz X]. Quem [faz X], [castigo]." | 3 (Volze, Zennik ×2) |
| "A gente mora em [lugar estranho], e toda noite [ameaça]." | 1 (KirbyFloats) |
| Relato comum: "Eu e minha família estávamos em [lugar] quando..." | 1 (Grans: o único sem regra) |

**Os outros ganchos dos primeiros 10 s** (contagem nos 16):
- **Perigo pessoal com marca de tempo** ("esta noite é a minha vez", "hoje de manhã aconteceu com o meu irmão"): **11**.
- **Um número na regra** (uma frase, três erros, cem passos, três segundos, uma gota, dez anos): **9** antes de 10% do vídeo.
- **A regra com dois lados**, em que as duas saídas são ruins ("se fizer A, castigo 1; se fizer B, castigo 2; se não fizer nada,
  também"): **6**.
- **A porta fechada** ("ninguém nunca...") antes de 10 s: **11**.

**O que se vê nos 2 primeiros segundos** (frames em 0,3, 1,0 e 1,8 s dos 16 vídeos) [observado]

| O que aparece | Vídeos |
|---|---|
| A regra ou a bizarrice acontecendo na imagem (o monstro com alguém na boca, alguém virando pedra, gente andando de mãos no chão, a criança caindo no lago, a gigante de duas cabeças, a gota de lama) | **13 de 16** |
| ... e no mesmo frame o rosto do herói reagindo com expressão forte (boca em "O", choro, olho arregalado) | **7 de 16** (5 do Baseplate, o Volze e o Custki) |
| Só o mundo, sem a regra (vista da cidade ou do lugar) | 2 (KirbyFloats CS1, Baseplate 5MT, que mostra o herói sorrindo e os pés de alguém correndo) |
| Uma cena normal, sem nada estranho | 1 (Grans; o estranho só aparece em 3,1 s) |

- **Movimento:** em **11 dos 16** o começo tem mais movimento que o resto (mediana de 1,96×) [medido]. O exemplo mais forte é o
  PAGSUBLOXX, que abre com um avanço rápido de câmera com linhas de velocidade.
- **Cortes:** em **7 dos 16** o começo tem mais cortes que o resto, então o começo forte vem **mais do movimento que do corte** [medido].
- **A narração começa no frame 1 em 16 de 16** [medido].

## 1.4 Como prende até o fim [observado; contagens nos 16]

| Mecanismo | Como é | Vídeos |
|---|---|---|
| **Escada contada em voz alta** | A narração conta: "um erro... dois erros...", passos "20, 40, 60...", letras uma por noite, "3... 2... 1", "um olho, dez olhos, mil olhos" | **9** |
| **Escada de tentativas ou suspeitos** | Três tentativas dos outros falham antes da do herói, ou três suspeitos caem um a um até sobrar o próprio herói | 5 |
| **Pista plantada que paga no fim** | Detalhe dito antes de 50% e explicado na virada | **15** |
| **Âncora de afeto** | Melhor amigo, irmão, irmã, mãe ou avô no centro; o medo é perder essa pessoa | **16** (a expressão "melhor amigo" aparece em 9) |
| **O castigo mostrado antes em outra pessoa** | O espectador já viu o que vai acontecer com o herói | 13 |
| **Herói com desvantagem** | Gagueira, o mais fraco da cidade, o novato, o suspeito, o "rejeitado" | 7 |
| **Piada curta no meio do medo** | Uma frase de humor seco a cada 30–60 s, para respirar (um costume absurdo, um parente com azar engraçado) | **9** |
| **Fala sem buraco** | De 72 a 93% do tempo com voz; nenhuma pausa longa | 16 |
| **Final que retoma o começo** | A última frase repete uma palavra, um objeto ou uma fala do começo, o que dá vontade de rever | **15** |

## 1.5 Tipos de virada, final e última frase [observado]

**O tipo da virada** (uma por vídeo, a principal):

| Tipo | Molde | Vídeos |
|---|---|---|
| **O monstro (ou a regra) não era o que parecia** | O que todos temiam estava protegendo, segurando ou avisando; a regra era outra coisa | **6** |
| **O culpado escondido** | Quem fez o mal é alguém de confiança: o próprio narrador, o amigo, o pai ou um adulto em quem ninguém reparava | **4** |
| **O castigo sem saída / o ciclo** | O herói achou que escapou, mas a regra pega no fim; ou o que aconteceu vai se repetir | **4** |
| **A brecha na regra** | O herói usa a lógica da própria regra contra o monstro (um paradoxo, uma escolha que serve para os dois lados) | **2** |

**O tom do final**
- **Escuro, ou aberto com ameaça:** **9 de 16**. O herói perde, é culpado, é traído, ou o monstro ainda está lá no último frame.
- **Vitória ou agridoce:** 7 de 16. O herói vence mas paga um preço (vira outra coisa, se sacrifica, perde alguém).
- **A ameaça no último frame** (o perigo chega perto do herói na última frase): **7**.
- **Final feliz sem preço:** só 1, e é o PAGSUBLOXX, o que está na borda do formato.
- **"Parte 2" ou pedido de inscrição falados:** **0 de 16**. Só o Grans termina em "continua" pela própria história.

**A última frase** [medido]
- Tem de **1 a 16 palavras** (mediana **9**) e dura de **0,3 a 3,4 s**.
- Em 5 dos 16 ela tem até 5 palavras e dura menos de 1 s: uma palavra só, um "oi, mãe", uma frase de 5 palavras.
- Moldes:

| Molde | Vídeos |
|---|---|
| **Eco de uma fala do começo**, agora com outro sentido | **8** |
| **Eco da regra ou do lugar** ("e se alguém [fizer X] aqui, agora sou eu que [faço Y]") | 4 |
| **A ameaça final** ("e então ele [fez a ação do monstro]") | 3 |
| Sem eco (gancho de continuação) | 1 (Grans) |

## 1.6 Tom e nível de medo [observado + inferido]

- **Medo de mistério, não de susto.** Não há sangue, nem corpo ferido na tela, nem grito de susto com tela preta.
- **A morte quase sempre vira transformação:** virar pedra, estátua, árvore, desenho ou "casca". Isso acontece em **6 de 16**; nos
  outros, a pessoa é "levada" ou "engolida" fora da tela.
  - É o jeito do formato ter castigo pesado sem mostrar violência [inferido]. Para o público do Kromo, é o que permite fazer terror.
- **O medo é social e de família:** pais que abandonam, cidade que acusa, amigo que trai, irmão perdido. O monstro é a moldura; o que dói
  é a relação (16 de 16 têm a âncora de afeto).
- **Nível de medo:** médio. Há tensão contínua e o final costuma ser escuro (9 de 16), mas a imagem continua colorida e clara (parte 2).
- **Humor seco** em 9 de 16, sempre curto, nunca na virada.

## 1.7 Câmera, cortes, planos, transição, movimento e atuação [medido + observado nas folhas]

**Cortes: 3 grupos dentro do mesmo formato** [medido]

| Grupo | Cortes por minuto | Plano típico | Vídeos |
|---|---|---|---|
| **Corte no ritmo da fala** | 28–45 | 1,2–1,5 s | Baseplate (7), Custki, Grans: **9** |
| **Médio** | 17–26 | 2,1–2,5 s | Zennik (2), Zuppo: 3 |
| **Câmera contínua, quase sem corte** | 3,5–12 | 5–14 s (o maior plano tem 37 s e 46 s) | KirbyFloats (2), Volze: 3 |
| Frenético (ação) | 71 | 0,7 s | PAGSUBLOXX: 1 |

**Conclusão sincera** [inferido]
- O formato **não exige corte rápido**: há vídeo do formato com 3,5 cortes por minuto.
- O que **todos** têm é **câmera que nunca para** (abaixo).

**A câmera sempre se mexe** [medido]
- **Planos parados** (zoom menor que 3% por segundo) são só **2 a 29%** dos planos, conforme o vídeo.
- **O zoom de aproximação domina** em 13 de 16 vídeos (48–78% dos planos). As exceções são as perseguições:
  - 5MT, com 55% de planos se afastando;
  - Volze, com 43%.
- O **pan acima de 5% da largura por segundo** aparece em 45–100% dos planos.
- A câmera também **gira** um pouco: 1,5–8,2 graus por segundo (mediana do vídeo).
- O **soco** de zoom no começo do plano é pequeno: de 0 a 3%, mediana de ~1%.
- Em resumo: a câmera **desliza e se aproxima o tempo todo**, sem pulos.

**Os planos (o que se vê)** [observado nas folhas]
- **O canal de corte rápido (Baseplate):**
  - um personagem no centro, de corpo inteiro ou da cintura para cima, com a câmera na altura dele ou um pouco abaixo;
  - o fundo cheio, mas sem distrair;
  - o monstro em **planos de detalhe seguidos**: olho, dentes, mãos, corpo inteiro;
  - objetos em close contam a regra sem texto: o recibo com a marca do erro, as estátuas com placa, o sino da meia-noite.
- **Os canais de câmera contínua:**
  - planos abertos com escala, o monstro gigante ao fundo e a multidão;
  - a câmera voa por dentro do cenário (KirbyFloats) ou olha de baixo para cima para o gigante (Volze).
- **Multidão:** os momentos de "todo mundo olhando" ou "a cidade inteira" têm de dezenas a centenas de bonecos (a praça, o deserto, a
  plateia), não 5 [observado].

**Transição** [observado]
- Quase sempre o **corte seco**.
- Nos canais de câmera contínua, a "transição" é a **própria câmera**: passa por trás de um objeto, mergulha, ou mostra flores ou pétalas
  enchendo a tela (Volze).
- O PAGSUBLOXX usa clarões, linhas de velocidade e partículas.
- **Fusão lenta e tela preta: quase não aparecem.**

**Movimento e atuação dos personagens** [medido + observado]
- **Movimento dentro do plano** (pontos que não seguem a câmera): mediana de **0,049**, com faixa de 0,0 a 0,37.
  - Baixo no Baseplate (0,003–0,13), que deixa o corpo quase parado.
  - Alto no Custki (0,37), que tem gente correndo o vídeo inteiro.
- **No Baseplate o rosto atua e o corpo fica parado:** de pé, braços abertos ou à frente; a expressão muda a cada frase.
- **Ação física de verdade nos momentos-chave:** correr, cair na água, ser carregado no colo, ser empurrado, abraçar.
  - Nas perseguições (5MT, Custki), o corpo inteiro se mexe e a câmera recua junto.
- **A reação vem no mesmo plano da ameaça:** o monstro grande atrás ou acima, o herói pequeno na frente, com a boca em "O" (folhas do
  Baseplate, do Volze e do Custki).

**Legenda (como aparece)** [observado]
- **Uma palavra por vez, junto com a fala, em 14 de 16** (Zuppo e Grans: de 1 a 3 palavras).
- Fica **no meio da tela**, na altura do peito do personagem.

## 1.8 O que é do formato e o que é jeito de um canal só [observado + medido]

**É do formato** (aparece em 13 ou mais dos 16):
- a regra na 1ª frase (15);
- a narração do frame 1 até o fim (16);
- narrador criança em 1ª pessoa (16);
- a âncora de afeto (16);
- a pista antes de 50% (15);
- a virada entre 74% e 93% (16);
- a última frase que retoma o começo (15);
- a regra ou a bizarrice visível em 2 s (13);
- câmera sempre em movimento, com no máximo 29% de planos parados (16);
- legenda de uma palavra (14);
- duração de 134 a 170 s (15).

**É jeito de um canal só**

| Canal | O que é só dele |
|---|---|
| **Baseplate** | O mesmo narrador em todos os vídeos; a mesma 1ª frase "Em [esta cidade]..." nos 7; 28–45 cortes por minuto; corpo quase parado; monstro com planos de detalhe; imagem de jogo (Roblox Studio) |
| **KirbyFloats** | Câmera contínua voando pelo cenário, de 3,5 a 12 cortes por minuto; mundos de escala absurda (deserto, estante) |
| **Volze** | Um plano de 30 s no começo, com rajadas de cortes rápidos no meio; frases muito curtas |
| **Zennik** | Gigantes com rosto realista sobre corpo de brinquedo; cor pastel; narração mais "contada" (4,9 sílabas por segundo no vídeo todo, das mais lentas; só o PAGSUBLOXX, com as pausas das lutas, fica abaixo: 4,7) |
| **Custki** | Em português, com perseguição o tempo todo (o maior movimento dentro do plano: 0,37) |
| **Zuppo** | Mais humor que a média; legenda em itálico com 1 a 3 palavras |
| **PAGSUBLOXX** | Luta, poder e efeitos; 71 cortes por minuto |
| **Grans** | Sem regra, 90 s, final de "continua" |

---

# PARTE 2: IDENTIDADE VISUAL

(Só a estética: cor, luz, sombra, como os personagens e os monstros são feitos, o desenho do rosto, cenários, materiais, estilo e a
aparência da legenda.)

## 2.1 Cor e brilho [medido]

| Medida | Mediana do formato | Faixa |
|---|---|---|
| Saturação (0 a 1) | **0,485** | 0,26–0,71 |
| Brilho (0 a 1) | **0,369** | 0,15–0,57 |
| Parte da tela quase preta (mediana por plano) | Baseplate 0,09–0,23; Grans 0,44; os canais de render, 0,01–0,05 | — |
| Vinheta (cantos ÷ centro) | 0,6–1,3 (mediana perto de 0,9: quase sem vinheta) | — |

**Por canal** (mediana dos planos):

| Canal | Brilho | Saturação |
|---|---|---|
| Baseplate | 0,29–0,38 | 0,44–0,64 |
| KirbyFloats | 0,47 / 0,25 | 0,65 / 0,58 |
| Volze | 0,38 | 0,55 |
| Zennik | 0,52 / 0,57 | **0,28 / 0,27** (o mais apagado) |
| Custki | 0,43 | 0,39 |
| Zuppo | 0,37 | 0,42 |
| PAGSUBLOXX | 0,29 | 0,39 |
| Grans | **0,18** (o mais escuro) | **0,68** |

**A leitura** [inferido]
- **Terror aqui não quer dizer escuro.** Só o Grans é escuro de verdade.
- A maioria tem cor viva e imagem clara: noite azul com janelas amarelas acesas, ou dia de céu azul.
- O medo vem da história e do monstro, não da falta de luz.

## 2.2 Luz e sombra [observado]

- **Baseplate:**
  - noite azul-escura com muitas luzes quentes (janelas, lampiões, lanternas de papel);
  - sombras suaves de jogo;
  - o fundo um pouco desfocado.
- **A cor muda com a história:**
  - nascer do sol rosa e laranja na hora da revelação (q6V);
  - pôr do sol vermelho na perseguição (5MT);
  - luz quente de lanternas no final feliz (N0m).
- **Canais de render:**
  - sol forte de deserto, com sombra dura e desfoque de fundo (KirbyFloats);
  - céu pastel de lilás para rosa (Volze);
  - luz branca de dia, quase sem contraste (Zennik);
  - luz natural de ilha com céu azul (Zuppo);
  - lampiões e brilho alaranjado com partículas (PAGSUBLOXX);
  - cabine noturna azul com abajur quente (Grans).

## 2.3 Como os personagens são feitos [observado]

- **Corpo:** em todos os 16, corpo de blocos estilo Roblox (R6 ou parecido), com roupa pintada e cabelo de peça. Ninguém usa corpo
  realista.
- **Três acabamentos:**
  1. **Imagem de jogo** (Baseplate): parece o Roblox Studio, com material liso, low-poly e luz de jogo.
  2. **Render de cinema** (KirbyFloats, Volze, Zennik, Zuppo, Grans, PAGSUBLOXX): material com textura, desfoque, luz natural; parece
     Blender.
  3. **Toon suave** (Custki): formas arredondadas, cor pastel, névoa, bem limpo.
- **O rosto: o formato de cada elemento faz a expressão**:
  - **Baseplate:** decalque 2D clássico do Roblox.
    - Boca em "O" preto enorme no grito.
    - Arco para baixo no choro.
    - Boca em onda no medo.
    - Sorriso largo de olhos fechados no alívio.
    - Lágrimas em **duas faixas azuis** escorrendo.
    - Sobrancelhas muito inclinadas.
  - **Zuppo:** olhos redondos grandes com pupila pequena, de "susto de meme", e bocas tortas.
  - **Custki:** rosto branco simples (olhos de ponto e boca pequena) com a expressão exagerada: boca "O", gota de suor azul.
  - **PAGSUBLOXX:** olhos de anime, grandes e com brilho.
  - **Zennik e Volze:** o rosto clássico liso do Roblox nos humanos.
- **Estátuas e transformações:** o mesmo boneco em cinza-pedra, com rachaduras e a expressão congelada (choro ou grito). As lágrimas
  também viram pedra. Em 6 dos 16 vídeos [observado].

## 2.4 Como os monstros são feitos [observado]

- **O monstro é sempre o modelo mais caprichado do vídeo**, bem mais detalhado que os bonecos.
- **Os 4 jeitos de fazer:**
  1. **Grotesco brilhante** (Baseplate): dentes pontudos em fileira, olhos com anel laranja brilhante, pele de pedra rachada, garras.
  2. **Rosto humano realista em corpo de brinquedo** (Zennik: gigante de duas cabeças, robô de porcelana; KirbyFloats: livro com
     rosto). É o **vale da estranheza** e aparece em **3 vídeos**.
  3. **Silhueta alta e magra** (KirbyFloats: criaturas compridas no horizonte; Volze: boneco de pernas longas com chapéu de palha).
     O medo vem do **tamanho**: são de 5 a 20 vezes a altura dos bonecos.
  4. **Escuro com brilho** (PAGSUBLOXX: demônio preto e vermelho; Baseplate 5MT: fera escura com chifres e olhos amarelos).
- **Escala:** o monstro aparece enorme, acima ou atrás do herói, quase sempre de baixo para cima.

## 2.5 Cenários e materiais [observado]

- **Poucos lugares por vídeo, bem reconhecíveis:** a praça com palco, a barraca na estrada, a caverna, a lagoa com píer, o ônibus, o
  milharal, o deserto, a estante.
- **Baseplate:** cidade de jogo com casas coloridas, bandeirinhas, chão de pedra e madeira; low-poly limpo.
- **Render:**
  - areia com ondulação (KirbyFloats);
  - casas europeias de pedra e janelas verdes (Zennik);
  - porcelana branca com ouro (Zennik rzuf);
  - penhascos de basalto e mar (Zuppo);
  - navio com piscina (Grans).
- **Objetos que mostram a regra** ganham material caprichado: o recibo de papel, o sino, o relógio, o capacete de cobre, a grade de ferro
  enferrujada.

## 2.6 Estilo geral [observado + inferido]

- "**Brinquedo em mundo bonito, com um monstro de verdade**": os bonecos são simples e simpáticos, o cenário é colorido e o monstro é o
  único elemento feio e detalhado.
- O contraste entre o boneco fofo e o monstro caprichado é a assinatura visual do formato [inferido].

## 2.7 Aparência da legenda [observado nas folhas]

| Canal | Como é |
|---|---|
| Baseplate, KirbyFloats | Branca, sem serifa, em negrito, com sombra ou contorno preto fino; minúscula; no meio da tela |
| Volze, Zennik, PAGSUBLOXX | **Amarela**, arredondada (tipo "cartoon"), com contorno preto |
| Custki | Branca, minúscula, negrito grosso, com as **palavras-chave em vermelho** |
| Zuppo | Branca em itálico, com as palavras-chave em **azul claro** |
| Grans | Branca com as palavras-chave em **MAIÚSCULAS coloridas** (rosa, laranja, vermelho) |

- O medidor de "faixa de legenda" deu valores perto de 0 (0,000–0,009) porque a legenda é uma palavra pequena, e em amarelo ele não a vê
  [medido]. Não serve para comparar.

---

# O QUE ADAPTAR PARA O KROMO (bonecos de blocos 3D no Blender, voz em português, uns 150 s) [proposta]

**Conteúdo**

1. **O mapa de tempo para 150 s**, tirado das faixas medidas:

| Segundos | Passo |
|---|---|
| 0–2 s | A regra dita **e** mostrada acontecendo, com o Kromo reagindo no mesmo frame (boca "O", olho arregalado) |
| 2–9 s | A porta fechada ("ninguém nunca...") e a vez do Kromo, com marca de tempo ("esta noite é a minha vez") |
| 9–40 s | Como a regra funciona, com 2 a 4 costumes e 1 piada curta; o caso anterior com alguém que tem nome por volta dos 25 s |
| até 40 s (no máximo 75 s) | Plantar a pista da virada |
| 10–27 s ou 60–95 s | O monstro, com tamanho comparado a uma coisa conhecida (escolher um dos dois jeitos) |
| 50–120 s | A escada contada em voz alta, em 3 degraus |
| 85–125 s | O ponto mais baixo (todos contra ou Kromo preso) |
| **122–140 s** | **A virada** (81–93%) |
| últimos 1–3 s | A última frase, de 5 a 9 palavras, que retoma o começo |

2. **Quantidade de fala em português:**
   - o Custki faz 490 palavras em 134 s (3,65 por segundo), então **150 s pedem umas 520 a 560 palavras**;
   - o ritmo de 6,6 a 7,0 sílabas por segundo bate com a receita atual da voz do Kromo (7 sílabas por segundo).
3. **A fala do 1º ao último frame, sem pausa longa.**
4. **A âncora de afeto é obrigatória:** uma pessoa que o Kromo ama (a Ana, um irmão, um avô) no centro do medo.
5. **Castigo como transformação** (pedra, árvore, desenho, boneco de cera), nunca ferimento. É o que deixa o terror dentro do limite para
   crianças.
6. **Final escuro ou agridoce é permitido**, mas a virada tem que ter sido plantada antes de 50%.
7. **Câmera:**
   - sempre se mexendo, com aproximação lenta na maioria dos planos (zoom de 8 a 15% por segundo) e pan de 5 a 10% da largura por
     segundo;
   - no máximo 25% de planos parados;
   - começo com uns 2 vezes mais movimento que o resto.
8. **Cortes:** o formato aceita de 12 a 45 por minuto.
   - Para o nosso 3D (render pesado), o caminho mais leve e ainda dentro do formato é o **grupo médio: 17 a 26 cortes por minuto**.
   - Planos de detalhe rápidos só na apresentação do monstro.
   - Isso precisa de teste. Hoje a Kromo Lore usa 15 a 25, que é outra identidade e não muda.
9. **A reação no mesmo plano da ameaça:** monstro grande atrás ou acima, Kromo pequeno na frente.
10. **Multidão de verdade** quando a fala disser "a cidade toda": de 20 a 30 bonecos no mínimo (regra do canal de 25/12/2026, e as
    referências mostram dezenas).

**Visual**

1. **Ficar no nosso acabamento de render** (os bonecos de blocos aprovados, com textura, contorno e luz de verdade). Ele pertence ao
   grupo de render de cinema do formato. Não é preciso imitar a imagem de jogo do Baseplate.
2. **A biblioteca de expressões exageradas**, desenhadas pelo formato dos elementos:
   - boca "O" preta grande, boca em arco para baixo, boca em onda;
   - lágrimas em duas faixas azuis;
   - sobrancelhas bem inclinadas;
   - olhos arregalados com pupila pequena.
   - Respeitar a boca proibida do Kromo (a de anime, vermelha, em V, com um dentinho só).
3. **Um monstro por vídeo, bem mais caprichado que os bonecos** (Sketchfab ou modelado), em escala de 5 a 20 vezes o Kromo.
4. **A estátua do castigo:** o mesmo boneco em material de pedra cinza com rachaduras, com a expressão congelada.
5. **Cor viva com noite azul e luzes quentes**, ou dia claro: saturação de **0,45 a 0,55** e brilho de **0,30 a 0,45**. Evitar o
   escuro de verdade (brilho 0,18 só aparece em 1 de 16).
6. **A luz muda com a história:** noite azul no medo, nascer ou pôr do sol na revelação, luz quente no alívio.
7. **Legenda:** manter a do canal (minúsculas, Montserrat Black, palavras-chave em vermelho), que é a mesma família da do Custki, a única
   referência em português do formato.

# O QUE NÃO COPIAR

- **Nenhuma regra, monstro ou mundo das referências:**
  - a frase que vira pedra ou faz ser comido;
  - as anomalias da barraca e o inspetor de recibos;
  - o escultor da caverna; o mergulhador que traz dois;
  - o fantasma que segue quem o matou;
  - os 100 passos; o louva-a-deus dos superpoderes;
  - o deserto de andar de mãos; o leitor de livros;
  - o plantador; o gigante de duas cabeças;
  - o fiscal da lama; a corrida sem olhar para trás;
  - asas ou guelras; as partes de fera;
  - a criatura do navio.
- **Nenhum nome de personagem** e nenhuma fala, nem traduzida.
- **Nenhum personagem fixo deles:** o menino loiro de camisa listrada amarela e preta é a cara do Baseplate.
- **A 1ª frase igual em todo vídeo** ("Nesta cidade..."): é a marca do Baseplate (7 de 7).
  - O molde "Em [lugar], se [ação], [castigo]" é do formato e pode ser usado.
  - Mas o lugar e o jeito de abrir devem variar ("No meu prédio...", "Na minha escola...", "No servidor onde eu moro...").
- **O visual de jogo de Roblox Studio** e os monstros específicos (o rosto de pedra com dentes e olho de anel laranja, o capacete de
  cobre, a porcelana com lupa).
- **A legenda amarela arredondada** (Volze, Zennik, PAGSUBLOXX) e as cores de palavra-chave do Grans e do Zuppo.
- **O 71 cortes por minuto do PAGSUBLOXX:** é jeito de vídeo de luta, não de terror.

---

## Ferramentas para recriar (regra de 15/12/2026)

- **Blender** com os bonecos de blocos do canal (skill `kromo-blocos-3d`) e a biblioteca de expressões (a ampliar com as formas da
  parte 2.3).
- **Sketchfab** para o monstro (CC BY, com crédito) e **Poly Haven** para a luz (HDRI de noite e de pôr do sol) e as texturas (pedra,
  madeira).
- **ElevenLabs** (eleven_v4, voz do Kromo) para a narração contínua.
- `ferramentas/mixar_som.py`, `ferramentas/conferir_padrao.py` e `ferramentas/conferir_acoes.py` antes de postar.
- Para medir vídeos novos: `ferramentas/quadro_a_quadro.py` (análise frame a frame) e as folhas de frames por plano.
