# As regras fixas do canal (o DNA do estilo)

O que **nunca muda**, seja qual for a ideia: escola, terror, curiosidade,
mistério, espaço. O tema muda a luz, as cores de destaque, os cenários, a
música e os efeitos (`cerebro/temas.md`); o resto fica igual em todos os
vídeos. Se uma ideia nova parece pedir outro estilo, o tema se adapta a estas
regras, nunca o contrário.

Marcas: **[usuário]** decidido pelo usuário; **[medido]** nas referências;
**[minha escolha]**; **[proposta]** espera o usuário; **[validado]** aprovado
vendo um vídeo. Mudar uma regra é decisão do usuário: anote a data aqui e em
`DECISOES.md`.

## 0. O vídeo modelo [validado]

Em 03/12/2026, o usuário aprovou o modelo: "Esse modelo de vídeo já está
completo para mim. Vamos começar a criar conteúdo em massa a partir de agora.
Garanta a preservação desse estilo e características ao longo do tempo". O
vídeo modelo é o primeiro minuto do vídeo 01
(`producao/testes/2026-12-03-primeiro-minuto/`). Para todo vídeo sair igual:

- **A receita da montagem mora num arquivo só:**
  `cerebro/modelo/montagem-base.json` (câmera, cor, legenda, tratamento da voz,
  música). Todo `montagem.json` de vídeo novo começa com `"base":
  "cerebro/modelo/montagem-base.json"` e só escreve o que é dele (roteiro,
  narração, músicas, palavras-chave e planos). Ninguém copia os números da
  receita para dentro de um vídeo.
- **Todo vídeo passa na conferência antes de ir para o usuário:**
  `python3 -I ferramentas/conferir_padrao.py VIDEO.mp4` mede o vídeo e
  compara com os alvos de `cerebro/modelo/alvos.json` (cortes por minuto,
  plano mediano, soco, deriva, cores, volume, música, ritmo da voz). Regra
  fora da faixa: corrija a montagem, não o número.
- **Mudar a receita ou um alvo é decisão do usuário.** Depois de mudar, monte
  o vídeo modelo de novo e confira.

## 1. Quem conta e para quem

- Histórias animadas, inventadas e divertidas, em português do Brasil, para
  crianças e jovens, mais meninos. [usuário]
- O **Kromo** conta em primeira pessoa e é o protagonista [proposta; no vídeo
  01 já é assim]. Extrovertido, jovem e bem-humorado [usuário]. Fala com quem
  assiste ("você").
- **Humor em todo bloco**, até nos temas de medo. [proposta, a partir do humor
  da parte 1 do vídeo 01, que o usuário aprovou]
- **Uma criança de 8 anos pode ver tudo:** sem sangue, sem feridas, sem armas,
  sem morte mostrada, sem palavrão e sem susto que deixe medo de verdade. O
  medo é "de brincadeira" (`temas.md`, parte 3). [proposta]
- **Nada copiado:** história, falas, personagens, arte, música e voz são
  nossas. Das referências, só números e jeitos de fazer. [usuário]

## 2. O visual

- **Render 3D de jogo de blocos, no visual do Roblox:** cabeça e corpo de
  blocos, rosto 2D simples de desenho, plástico liso com facetas low-poly,
  luz suave. [usuário pediu o estilo Roblox; as palavras são minhas]
- **O bloco de estilo vai igual, palavra por palavra, em todo prompt de
  imagem**, de qualquer tema (`cerebro/prompt.md`, parte 3). O tema entra numa
  linha separada, antes dele. [minha escolha]
- **Cores vivas:** saturação média de 0,40 ou mais [proposta; medido: Custki
  de 0,43 a 0,50, Tenkai 0,73]. A noite e o terror também são coloridos (azul,
  roxo, verde), nunca pretos e cinzentos.
- **Formato:** horizontal 16:9, 1920 × 1080, 30 quadros por segundo.
  [minha escolha]
- **Nenhum texto nas imagens geradas.** Letras e números entram na edição
  (legenda, telão, carimbo, nota). [minha escolha]
- **Personagem recortado por cima do cenário vazio:** quem se mexe vem com
  fundo transparente; a cena com gente desenhada dentro fica para quando
  ninguém se mexe (multidão, plano de lugar). [proposta, do tutorial]
- **O Kromo é sempre o mesmo** (`producao/avatar.md`): moletom verde-limão com
  o capuz de zumbi e o curativo em X. Em qualquer tema ele pode segurar um
  objeto (lanterna, lupa) e mudar de expressão, mas o capuz e a roupa ficam,
  a não ser que a história peça (uma fantasia, uma transformação).
  [usuário: o avatar; minha escolha: a regra da roupa]
- **A pele das pessoas:** tons de pele de gente de verdade, do bege-rosado ao
  marrom-escuro, variados numa multidão. O verde é só dos zumbis: num vídeo de
  zumbi, a cor da pele conta quem virou. O amarelo do Roblox clássico não
  entra. As pessoas do vídeo 01 têm a pele bege-rosada ou morena clara, e as
  mães da cena 13 vieram amarelas, destoando delas. [proposta, 03/12/2026]
- **O cabelo das pessoas** [usuário, 06/12/2026; vale das próximas histórias
  em diante, o vídeo 01 fica como está]: meninas e mulheres **sem cabelo
  cacheado, crespo ou armado**, sempre com aspecto de cabelo liso (solto,
  rabo de cavalo, tranças lisas, coque liso). Meninos e homens podem ter
  cabelo cacheado, mas evite: prefira liso. Todos os tons de pele continuam
  valendo (personagens pardos e indianos iguais; pele escura pode). Exemplo
  do que evitar: o coque armado da bibliotecária do vídeo 01
  (`referencias/nao-usar/2026-12-06-cabelo-armado-evitar.jpg`).

## 3. O movimento e a edição

Os números e o jeito de fazer estão em `cerebro/biblioteca/movimento.md`.

- **De 25 a 34 cortes por minuto**, um por frase ou meia frase. [medido no
  Custki] Uma linha que passa de 4 s numa imagem só vira dois cortes (o
  `"divide"`), com outro enquadramento ou outra expressão. [o usuário escolheu
  essa versão no primeiro minuto do vídeo 01, em 03/12/2026: "Fica a versão
  com mais cortes"]
- **A câmera nunca para:** deriva lenta em todo plano (aproxima 2% e anda
  0,6% da largura da tela por segundo, em qualquer zoom) e um soco de zoom em todo corte (`"soco":
  0.025`, que na tela mede 3%, como no Custki "Cidade"). [medido no Custki;
  aprovado pelo usuário vendo o teste v3, em 03/12/2026: "Dá ritmo"]
- **Expressão nova a cada corte**; troca seca na palavra-chave; fusão só em
  transformação. [medido no Custki]
- **Curva em tudo o que se mexe** e desfoque de movimento ligado (obturador
  0,32). [tutorial]
- **Legenda de uma palavra por vez, como a do Custki:** em minúsculas, letra
  Montserrat Black branca, de 7,6% da altura da tela, com contorno preto, e as
  palavras-chave em vermelho (#EB2328); o pé das letras fica a 90% da altura
  da tela. [usuário, 03/12/2026: "A legenda pode ser como a dele"; os números
  são medidos no Custki "Cidade"] Antes, era em maiúsculas, Inter Black, a 82%
  da altura.
- **Profundidade:** os personagens recortados andam 1,5 vez o que o cenário
  anda (`"profundidade": 1.5` na câmera), como numa câmera de verdade, em que
  o que está perto passa mais rápido. [proposta, 03/12/2026, a pedido do
  usuário: "profundidade"]
- **Ângulos variados:** num bloco, as imagens trocam de ângulo (de longe, na
  altura dos olhos, de baixo para cima, de cima para baixo, por cima do ombro,
  o objeto bem de perto, em primeira pessoa); nunca duas seguidas no mesmo
  ângulo (`cerebro/prompt.md`, parte 2). [proposta, 03/12/2026, a pedido do
  usuário: "ângulos variados"]
- **Ação:** um personagem recortado se mexendo (entra, anda, pula, leva susto,
  acena) em pelo menos 1 de cada 6 planos, como no Custki (17%). O vídeo modelo
  ainda tem 7%: as folhas de personagem com poses de ação (`prompt.md`,
  parte 4) são o caminho. [proposta, 03/12/2026, a pedido do usuário: "mais
  ação, mais movimentação"]

## 4. A voz e o som

- **A voz do narrador é a voz 3** da ElevenLabs ("Kromo - narrador (voz 3)"),
  em todo vídeo [usuário, 03/12/2026]. O usuário quer narrar o vídeo 01 também;
  se a voz final for a dele, ou a dele trocada para a voz 3, isto muda
  (`producao/voz/guia-de-narracao.md`). [usuário, 03/12/2026]
- **Como a voz fala** [o usuário pediu em 03/12/2026 o começo dos períodos
  mais expressivo, um pouco mais de pausa entre os períodos, a velocidade do
  Custki e a voz sem pressa nem distorção; depois, ouvindo as duas versões do
  teste da voz tratada, escolheu a E ("Opção E", 03/12/2026); os números são
  os da E]: a voz na velocidade em que veio, sem acelerar nem frear (uns 6,3
  sílabas por segundo de fala, sem contar as pausas; o Custki fala 7); o
  começo de cada período no alto (as 2 primeiras palavras sobem até 3,5
  semitons acima do tom do período); 0,35 s de pausa entre um período e o
  seguinte, mais as de suspense; com as nossas palavras e essas pausas, dá
  umas 165 palavras por minuto (o Custki chega a 237 porque fala mais rápido,
  quase não para e usa palavras mais curtas); o volume
  parelho, igualado palavra por palavra, sem compressor (o compressor
  distorcia a voz); as frases caindo no fim; o destaque subindo o tom, e não
  o volume; nas falas dos personagens, a voz muda pouco (uns 4 semitons), sem
  gritar. Na montagem: o `"tratamento"` do `narracao`, sem
  `"silabas_por_segundo"` (`ferramentas/LEIAME.md`, parte 8); o modelo é o
  `montagem-e.json` do teste da voz tratada. Os números:
  `producao/testes/2026-12-03-voz-tratada/LEIAME.md`.
- **Música o tempo todo**, uns 15 dB abaixo da voz e sem bateria; uma música
  por bloco, trocando nas viradas; paradas de 2 a 6 s antes de piadas, de
  momentos tristes e da revelação. [proposta, medido no Custki]
- **2 a 3 efeitos sonoros por minuto**, com o som do que a narração diz.
  [medido no Custki]
- Música e efeitos com licença; nada tirado de outros canais. [usuário]

## 5. A história

- Vídeos longos, 3 por semana [usuário]; uns 25 minutos [história aprovada do
  vídeo 01].
- **Uma premissa absurda numa frase** ("Nesta CIDADE, quem tira ZERO vira
  ZUMBI") e **uma pergunta que segura até o fim**. [proposta, do C do Custki]
- **O esqueleto do C do Custki:** gancho de uns 30 s que abre no momento mais
  forte, contexto, desenvolvimento, viradas, clímax, final e chamada
  (`analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`, parte 4).
  [usuário aprovou o formato do C]
- Uma crush de leve, sem beijo, quando couber. [usuário, no vídeo 01]
- Histórias soltas primeiro; séries depois. [usuário]

## 6. A embalagem

- **Título** com as palavras fortes em MAIÚSCULAS e sem prometer o que o vídeo
  não mostra (como os de `ideias/banco-de-ideias.md`). [proposta]
- **Thumbnail** com o Kromo de expressão exagerada (pedido 5 do avatar, ainda
  por gerar). [proposta]

## 7. Conferir antes de mostrar ao usuário

Um vídeo, uma cena ou um prompt só sai se todas as respostas forem "sim":

1. Todo prompt de imagem tem o bloco de estilo inteiro, sem mudar uma palavra?
2. A linha do tema é a da tabela de `temas.md`?
3. O Kromo é o de sempre (roupa, capuz, curativo)? As outras pessoas têm tons
   de pele de gente de verdade, e só os zumbis são verdes?
4. Uma criança de 8 anos pode ver tudo, e cada bloco tem humor?
5. Saturação média de 0,40 ou mais (`ferramentas/medir_cores.py`)?
6. De 25 a 34 cortes por minuto, a câmera andando e soco em todo corte
   (`ferramentas/medir_movimento.py`)?
7. Nada copiado das referências (história, falas, personagens, arte, música,
   voz)?
8. A narração não tem som fora do texto, como um "hum" ou um "ãh" grave
   antes de uma palavra (`ferramentas/sons_fora_do_texto.py`, e conferir no
   ouvido o que ele achar)? [minha escolha, 03/12/2026: o usuário ouviu um no
   gancho do vídeo 01]
9. O `montagem.json` usa a base do canal (`"base"`), e o vídeo passou na
   conferência (`ferramentas/conferir_padrao.py`)? [minha escolha, 03/12/2026,
   para o estilo não mudar com o tempo]
