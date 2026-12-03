# O primeiro minuto do vídeo 01 (B')

O usuário pediu "Crie o primeiro minuto de vídeo para eu ver" e escolheu a voz E
("Opção E"), em 03/12/2026. Este teste junta o gancho inteiro com as 4
primeiras linhas do bloco seguinte, até a primeira piada sobre a cidade. É só
um teste: nunca publicar.

**Este é o vídeo modelo do canal.** O usuário aprovou o modelo em 03/12/2026
("Esse modelo de vídeo já está completo para mim. Vamos começar a criar
conteúdo em massa a partir de agora. Garanta a preservação desse estilo e
características ao longo do tempo"). A receita dele (câmera, cor, legenda,
tratamento da voz e música) está em `cerebro/modelo/montagem-base.json`, e
os números que todo vídeo precisa ter, em `cerebro/modelo/alvos.json`
(`cerebro/regras.md`, parte 0). Depois da aprovação, entraram a legenda como
a do Custki, a profundidade, o Kromo acenando no plano da cidade e a cena 13
refeita ("O vídeo modelo, depois da aprovação", abaixo).

- **Vídeo:** `primeiro-minuto.mp4` (62,5 s, 1920×1080, 30 quadros por
  segundo), a versão com mais cortes: as 6 linhas que passavam de 4 s numa
  imagem só viram dois cortes cada (27 cortes, 26 por minuto). O usuário pediu
  as duas versões para comparar ("Gere desse jeito para eu avaliar e comparar
  as duas versões") e escolheu esta: "Fica a versão com mais cortes"
  (03/12/2026). Detalhes em "A versão com mais cortes", abaixo.
- **A versão de antes** fica guardada, só como registro, do jeito que o
  usuário viu: `primeiro-minuto-um-corte-por-linha.mp4`, com um corte por
  linha do roteiro (21 cortes, 20 por minuto). A voz, a música e as imagens
  são as mesmas.
- **Trecho:** as 17 linhas do bloco "0:00 · Gancho do futuro" e as 4 primeiras
  do bloco "0:35 · O mundo em piadas" (`roteiros/01-zero-vira-zumbi/roteiro.md`),
  de "Nesta cidade, quem tira zero vira zumbi" até "As mães vão buscar os
  filhos com um saco de brócolis, por via das dúvidas".
- **Voz:** a voz 3, na versão E da voz tratada, a que o usuário escolheu: sem
  compressor, na velocidade em que a voz veio, com o começo dos períodos mais
  alto e 0,35 s de pausa entre eles (`../2026-12-03-voz-tratada/`). O gancho é
  a mesma gravação de antes (a C do teste do narrador expressivo); as 4 linhas
  novas são uma gravação nova, em `narracao-mundo/`.
- **Música:** as mesmas do gancho, provisórias (Kevin MacLeod,
  incompetech.com, licença CC BY 4.0). A da cidade continua depois do
  rebobinar.
- **Câmera:** a receita aprovada em 03/12/2026 ("Dá ritmo"): aproxima 2% e anda
  0,6% da largura por segundo, com um soco de 2,5% em todo corte. Desde a
  escolha desta versão, o pan anda os mesmos 0,6% da tela em qualquer zoom
  (abaixo).

## O que tem nesta pasta

- `montagem.json`: o plano da montagem, linha por linha. Os dois blocos do
  roteiro entram pelo `"trechos"`, e as duas gravações, pelas listas `"audio"`
  e `"alinhamento"` do `"narracao"`. O `"silenciar"` tira os sons fora do
  texto, e o `"divide"` corta em dois as linhas 6, 7, 11, 12, 14 e 17, com uma
  nota (`"o_que"`) dizendo o que aparece em cada metade (abaixo).
- `montagem-um-corte-por-linha.json`: a versão de antes, sem o `"divide"`.
- `narracao-mundo/`: a gravação das 4 linhas novas (`pedido.json`,
  `narracao-bruta.mp3` e `alinhamento.json`).
- `medidas/`: a voz do minuto medida com o `medir_voz.py`, inteira
  (`voz-do-minuto.txt`) e só a parte nova (`voz-trecho-novo.txt`), com o tempo
  de cada palavra (`voz-do-minuto.json`).
- `cores.txt` e `movimento/`: as medidas do vídeo, feitas com o
  `medir_cores.py` e o `medir_movimento.py` (pelo `conferir_padrao.py`);
  `cores-um-corte-por-linha.txt` e `movimento-um-corte-por-linha/`, as da
  versão de antes.
- `primeiro-minuto-medidas.json`: o que o `montar_teste.py` mediu ao montar
  (cortes, plano mediano, música, volume, palavras por minuto), e
  `conferencia.txt`: a conferência do padrão do canal
  (`python3 -I ferramentas/conferir_padrao.py producao/testes/2026-12-03-primeiro-minuto/primeiro-minuto.mp4`).
- Para montar de novo:
  `python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-primeiro-minuto`.
  A versão de antes sai com o mesmo comando e `--json
  montagem-um-corte-por-linha.json`, mas com o pan de agora, um pouco
  diferente do vídeo guardado.
  As imagens vêm de `roteiros/01-zero-vira-zumbi/imagens/` e as peças do
  Kromo, de `producao/avatar/oficial/`; as músicas são baixadas sozinhas e
  não ficam no repositório.

## A gravação nova

As 4 linhas foram gravadas com a voz 3 e os mesmos ajustes do gancho
(eleven_multilingual_v2, estabilidade 0,35, semelhança 0,8, estilo 0,45,
semente 11). Para a voz continuar do mesmo jeito, o pedido levou junto a
última linha do gancho, como texto de antes, e a linha seguinte do roteiro,
como texto de depois. A voz usa esses textos para acertar a entonação, mas
não os lê, e eles não são cobrados. [observado]

- **Custo:** 83 créditos da ElevenLabs (189 caracteres, a 0,44 crédito por
  caractere). [conferido no histórico da conta]
- **O texto:** igual ao do roteiro, com BOLETIM, PERIGOSO e BRÓCOLIS em
  maiúsculas, para a voz destacar, e reticências depois de "brócolis", para a
  voz parar antes da piada.
- **A emenda:** entre as duas gravações, 0,5 s de silêncio, e depois o
  tratamento da E passa pelo minuto inteiro. A parte nova fala na mesma
  velocidade do gancho (6,3 sílabas por segundo nas duas partes) e quase no
  mesmo tom (186 e 182 Hz); o volume entre as palavras varia 4,5 dB na parte
  nova e 2,9 dB no gancho, e 3,2 dB no minuto inteiro, como no Custki.
  [medido]
- **Para ouvir com atenção:** a gravação nova veio com o começo dos períodos
  mais alto que o gancho. Depois do tratamento, as 2 primeiras palavras de
  cada período ficam 4,4 semitons acima do período (no gancho, 2,6), e o tom
  pula 12,4 semitons do fim de um período para o começo do seguinte (no
  gancho, 9,1). Se soar exagerado, dá para baixar só nessa parte, sem gastar
  créditos. [medido]

## O som antes do "e" (tirado)

O usuário ouviu: "No início do vídeo, na parte da fala 'e louco por
brócolis', parece que tem algo antes do 'e' que não deveria estar ali.
Retire" (03/12/2026).

- **O que era:** entre "lento..." e "e", a voz fez um respiro forte e um
  "hum-ãh" grave, de uns 0,3 s, com o tom em uns 125 Hz (a voz fica em uns
  171). Já veio assim na gravação (a take C do teste do narrador
  expressivo), sem custo nenhum. No vídeo de antes, esse "ãh" soava mais
  forte que o próprio "e". [medido]
- **Mais dois iguais:** procurando o mesmo defeito no resto do minuto,
  apareceram mais dois sons fora do texto no gancho: um "hum-é" antes do
  "E naquela sexta-feira" e um "hum" grave, de uns 0,25 s, antes do "bem
  devagar". As 4 linhas novas não têm nenhum. [medido]
- **O conserto:** os três trechos ficam em silêncio, antes do tratamento,
  pelo `"silenciar"` do `"narracao"` (nos tempos da gravação: de 3,905 a
  4,2 s, de 5,552 a 5,835 s e de 22,305 a 22,583 s). A voz some e volta em
  12 milésimos, sem estalo. As palavras ficaram inteiras: o "e" continua com
  o som de "i", subindo de 134 para 230 Hz, e o "E" e o "bem" começam onde a
  palavra começa de verdade. No som do vídeo pronto, nos três vãos, só sobra
  a música. [medido nos dois vídeos]
- **O tempo:** o vão antes do "bem" ficou 0,04 s mais curto (o silêncio
  passou do máximo das reticências, 0,35 s, e foi encurtado). Daí em diante,
  tudo vem 0,04 s mais cedo, e o minuto ficou com 62,5 s. [medido]
- **Para as próximas narrações:** o `ferramentas/sons_fora_do_texto.py` acha
  esses sons numa gravação, antes de montar (`ferramentas/LEIAME.md`, seção
  9). Na gravação do gancho, ele lista 5 vãos: os 3 de cima e 2 que são
  palavras (o "E" de "E naquela", que o alinhamento pôs antes da hora, e o
  "e" esticado de "cento e doze"). Por isso, a lista é para conferir, e não
  para silenciar direto. [medido]

## A versão com mais cortes

A proposta era esta: "essas 6 linhas viram dois cortes cada, meia frase em
cada um, com outro enquadramento da mesma imagem ou outra expressão do Kromo".
O usuário pediu: "Gere desse jeito" e, depois de comparar, escolheu esta
versão ("Fica a versão com mais cortes", 03/12/2026). Todas as imagens já
estavam no vídeo. Onde cortar cada linha e o que vai em cada metade é escolha
minha. [usuário escolheu a versão; os cortes são minha escolha]

| Linha | 1º corte | 2º corte (começa em) |
|---|---|---|
| 6. A diretora pegou o megafone: "Alguém espalhou um gabarito falso nesta escola." | a diretora com o megafone mais de perto, com o telão ainda apagado (1,6 s) | "Alguém": o plano aberto de antes, com o gabarito no telão e o carimbo FALSO (3,0 s) |
| 7. "Ou essa pessoa se entrega até eu chegar no zero, ou não tem festa pra ninguém." | o Kromo zumbi surpreso (a expressão "surpreso", que o minuto ainda não usava), na frente da diretora desfocada (2,4 s) | "ou não tem": a festa no plano aberto, com o X (1,7 s) |
| 11. Do meu lado estava a Duda, a única da minha sala que ainda era gente. | a Duda de perto (1,5 s) | "a única": o plano aberto, com os zumbis em volta (2,7 s) |
| 12. Era ela que estava me ensinando matemática a semana inteira, com muita paciência e pouco resultado. | a aula, no plano aberto da lembrança (3,0 s) | "com muita": o Kromo babando, de perto, para a piada do "pouco resultado" (3,0 s) |
| 14. E ela não fazia ideia de que quem espalhou aquele gabarito pra escola inteira... | a Duda sorrindo, de perto, na lembrança da aula (2,4 s) | "aquele gabarito": o Kromo zumbi pensativo, com a câmera entrando, como antes, só que em 2,3 s (2,3 s) |
| 17. Calma: pra isso fazer sentido, eu preciso voltar pra segunda-feira. | o rebobinar e a rua no plano aberto (2,2 s) | "eu preciso": a escola mais de perto, com o título SEGUNDA-FEIRA (2,7 s) |

- **O que muda no tempo de cada corte:** na versão de antes, 6 cortes passam
  de 4 s (o mais longo, a linha 12, tem 6,0 s), e a mediana é de 3,1 s. Na
  versão com mais cortes, o mais longo tem 3,8 s (a linha 4, "E naquela
  sexta-feira..."), e a mediana é de 2,4 s; a do Custki "Cidade" é de 2,3 s.
  [medido]
- **O que não muda:** a voz, a música, os efeitos, as paradas da música e a
  legenda são os mesmos, e cada corte novo ganha o soco da receita.
  [observado nos quadros]
- **Os enquadramentos de perto** usam zoom de 1,5 a 1,9 nas imagens do
  ChatGPT, que têm 1672 pixels de largura. A imagem fica um pouco mais suave
  que no plano aberto. O usuário escolheu esta versão sem falar disso.
  [observado]
- **O pan dos cortes de perto (consertado):** na primeira montagem desta
  versão, a câmera andava 0,6% da largura da imagem por segundo, e não da
  tela. Com zoom de 1,5, a tela mostra só dois terços da imagem, e o mesmo
  andar parecia 1,5 vez mais rápido: a mediana subiu de 0,74% para 0,84% da
  largura da tela por segundo (a do Custki é de 0,61%). Quando o usuário
  escolheu esta versão, a câmera passou a andar o mesmo tanto na tela em
  qualquer zoom (`ferramentas/movimento.py`, com teste em
  `test_movimento.py`, e o simulador da biblioteca visual), e o minuto foi
  montado de novo. Agora a mediana é de 0,60%: os cortes de perto, que
  andavam de 0,8% a 1,1% por segundo, andam uns 0,6%. [medido]
- **Ao ler o `movimento/resumo.txt`:** a medição só chama de "zoom+pan" o
  plano que anda mais que uns 0,65% por segundo para o lado. Por isso, 14
  planos aparecem como "zoom", mas todos andam uns 0,6% por segundo
  (`movimento/planos.csv`, coluna `pan_total`). [medido]

## As imagens das 4 linhas novas

As 4 linhas novas pediam 3 imagens que ainda não existiam (cenas 11, 12 e 13,
com os prompts em `roteiros/01-zero-vira-zumbi/imagens.md`). Até elas
chegarem, o minuto usava imagens do gancho no lugar. O usuário gerou as três
no ChatGPT e mandou em 03/12/2026 ("Elas estão adequadas com a identidade
visual?"). Estão em `roteiros/01-zero-vira-zumbi/imagens/`, e o minuto foi
montado de novo com elas (no vídeo, os planos 18 a 21 são os cortes 24 a 27):

| Plano | Tempo | Linha | Como a imagem entra |
|---|---|---|---|
| 18 | 49,8 a 53,2 s | Primeiro, deixa eu te explicar como funciona a minha cidade. | a cena 11, a cidade vista de cima; a câmera chega devagar na escola, que é o lugar do plano seguinte |
| 19 | 53,2 a 56,8 s | Aqui, dia de boletim é o dia mais perigoso do ano. | a cena 12, a escola debaixo da nuvem preta, com o Kromo assustado no canto esquerdo, longe do relógio, da nuvem e do meteoro; no trovão, ele pula de susto e a imagem clareia duas vezes, como antes |
| 20 | 56,8 a 59,9 s | As mães vão buscar os filhos com um saco de brócolis... | a cena 13 inteira, a fila das mães; a câmera anda para a direita, na direção da mãe da frente |
| 21 | 59,9 a 62,5 s | por via das dúvidas. | a cena 13 de perto (zoom de 2,0 a 2,1), a mãe da frente, desconfiada, no terço da direita |

Os planos 18, 20 e 21 ficaram sem o Kromo: a imagem conta a piada sozinha.
No 18 e no 20, a câmera anda do ponto marcado no `montagem.json` (`"centro"`
e `"centro_fim"`), e não pela deriva da receita, para chegar aonde o plano
seguinte começa; na tela, o 20 anda os mesmos 0,6% por segundo da receita
[minha escolha]. A câmera do minuto continua na receita (soco de 2,9% e
deriva do zoom de 1,93% por segundo), e o brilho médio subiu de 0,58 para
0,62, mais perto dos 0,64 do Custki "Cidade" [medido].

**As três estão no estilo do canal:** nenhuma tem texto, a saturação vai de
0,47 a 0,53 (a regra pede 0,40 ou mais), e a escola, o relógio e o meteoro
são os mesmos nas cenas 11 e 12. [medido e observado] Dois pontos:

- **A cena 13 tinha dois problemas** (consertados: o usuário refez a cena,
  abaixo). As mães vieram com a pele amarela do
  Roblox clássico (tom de 37 a 47°; as pessoas das outras cenas ficam entre
  24 e 30°), o que destoa do vídeo e, num vídeo de zumbi, confunde quem virou
  zumbi e quem não. E as crianças do fundo estão entrando na escola, e não
  saindo. Proposta: refazer a cena no mesmo chat do ChatGPT, com o pedido de
  conserto que está no `imagens.md` (cena 13) e a imagem da Duda (cena 8)
  anexada, para a pele da mãe da frente. A regra da pele entrou no cérebro
  (`cerebro/regras.md`, parte 2). [medido; proposta]
- **O portão da escola** não é igual nas cenas 12 e 13. Num corte rápido não
  se nota, e não vale refazer só por isso [minha leitura].

As 3 cenas ainda não entraram na biblioteca do cérebro (a referência 04 do
ChatGPT e o `biblioteca.json`): entram quando o usuário aprovar, e a 13 depois
de refeita.

**A cena 13 refeita** (o usuário gerou de novo no ChatGPT e mandou em
03/12/2026): as mães agora têm a pele de tons variados, do bege-rosado ao
marrom (de #FDB891 a #AF6744, tom de 20 a 23°, como as outras pessoas do
vídeo), e as crianças do fundo saem da escola, na direção do portão. A
imagem continua no estilo: saturação de 0,53, brilho de 0,78 e nenhum
texto. O rosto da mãe da frente fica entre 0,77 e 0,89 da largura, com os
olhos a 0,48 da altura; o plano de perto (21) desceu um pouco o centro (de
0,50 para 0,52), para os olhos ficarem no terço de cima. [medido e observado]

## O vídeo modelo, depois da aprovação

Na mesma mensagem em que aprovou o modelo, o usuário pediu: "Quero com o que
temos hoje, ângulos variados, mais ação, mais movimentação, qualidade de
expressões faciais, dinâmica, ritmo, textura e profundidade" e "A legenda
pode ser como a dele". O que mudou neste vídeo (o resto ficou em
`cerebro/`):

- **A legenda como a do Custki:** em minúsculas, letra Montserrat Black de
  7,6% da altura da tela (82 px), contorno preto de 12% do tamanho da letra,
  as palavras-chave em vermelho, com o pé das letras a 90% da altura. Os
  números são os medidos no Custki "Cidade": o "d" com uns 69 px de altura e
  o pé das letras a uns 972 px. A fonte e a licença dela (OFL, livre) estão em
  `ferramentas/fontes/`. [usuário pediu; medido]
- **A profundidade:** nos planos com personagem recortado (a aluna correndo e
  andando, o Kromo zumbi nas reações, o Kromo assustado no trovão e o Kromo
  acenando), o personagem anda 1,5 vez o que o cenário anda, no zoom e no pan,
  como numa câmera de verdade, em que o que está perto passa mais rápido que o
  fundo. No começo de cada plano, os dois estão no mesmo lugar, e o soco é
  igual nos dois. [proposta; o número 1,5 é minha escolha]
- **Mais ação:** no plano da cidade ("Primeiro, deixa eu te explicar como
  funciona a minha cidade"), o Kromo entra pela direita acenando, respirando
  e com os pulinhos da fala. Antes, o plano não tinha ninguém. [minha escolha]
- **A cena 13 refeita** (acima).
- **A receita veio da base do canal:** o `montagem.json` agora tem `"base":
  "cerebro/modelo/montagem-base.json"` e não repete a câmera, a cor, a
  legenda, o tratamento da voz nem a música. Montado pela base, o vídeo saiu
  idêntico, byte a byte, ao montado com a receita escrita dentro do json
  (o mesmo md5). [medido]

**A conferência do padrão** (`conferencia.txt`), em 03/12/2026 [medido]:

| Medida | Regra do canal | O vídeo modelo |
|---|---|---|
| Cortes por minuto | de 25 a 34 | 25,9 |
| Plano mediano | de 1,5 a 2,6 s | 2,37 s |
| Soco no corte | de 2% a 4% (em 90% dos planos ou mais) | 2,9% (em 100%) |
| Deriva do zoom | de 1,5% a 2,6% por segundo | 1,93% |
| Deriva do pan | de 0,45% a 0,85% da largura por segundo | 0,60% |
| Saturação média | de 0,40 a 0,60 | 0,47 |
| Brilho médio | de 0,52 a 0,72 | 0,62 |
| Volume | de −15 a −13 LUFS | −14,0 |
| Música abaixo da voz | de 13 a 18 dB | 16,1 dB |
| Palavras por minuto | de 150 a 190 | 167 |
| Planos com personagem se mexendo (meta) | 15% ou mais | **7%** |

A profundidade e a legenda nova não mudaram os números da câmera: a medição
segue o cenário, que anda como antes. A meta de ação ainda não foi
alcançada: o Kromo acenando entrou como "pequenos movimentos" (que foram de
19% para 22% dos planos), e os planos com personagem se mexendo boa parte do
tempo continuam em 7%. Para chegar aos 15% do Custki, faltam personagens
recortados que se mexem: as folhas de personagem com poses de ação, que o
usuário gera no ChatGPT (`roteiros/01-zero-vira-zumbi/imagens.md`).
[medido; proposta]

## O trovão e o relâmpago

A coluna Som pede um trovão na linha "o dia mais perigoso do ano". Ele é feito
pelo `montar_teste.py` (nenhum som tirado de outro lugar): três estalos
seguidos, um baque grave e um ronco que rola por 2,4 s e passa por baixo da
linha seguinte.

- **Onde ele cai** [minha escolha, a partir das medidas]: na pausa logo depois
  de "do ano.", que ficou com 0,7 s. Nas duas primeiras montagens, ele caía em
  cima da fala: primeiro em "perigoso", a palavra-chave; depois em "do", que o
  estalo cobria (+18,5 dB na faixa da fala, de 1 a 4 kHz). [medido]
- **Agora:** nenhuma palavra fica coberta. Na faixa da fala, as palavras de
  "mais" até "filhos" mudam 0,5 dB ou menos com o trovão, bem menos que a
  diferença normal de uma palavra para outra (3,3 dB). O estalo fica 5,1 dB
  abaixo das palavras mais fortes da voz, para assustar de brincadeira, como
  manda a regra ("sem susto que deixe medo de verdade"). O ronco aparece bem
  na pausa: na faixa grave (de 100 a 400 Hz), fica 13 dB acima da música das
  outras pausas. [medido no som do vídeo]
- **O relâmpago:** junto com o estalo, a imagem clareia duas vezes, cada vez
  por 2 quadros (56,23 e 56,37 s, na primeira montagem; com o som consertado,
  tudo veio 0,04 s mais cedo), e o Kromo pula de susto. A legenda continua
  legível nos clarões. São 2 clarões, dentro do limite de 3 por segundo das
  regras contra crises de quem tem sensibilidade à luz. [observado nos
  quadros]
- **Na montagem:** `"efeitos_em"` e `"quando"` aceitam agora `"no_fim": true`,
  que põe o efeito, a camada ou a ação no fim da palavra, e não no começo
  (`ferramentas/montar_teste.py`, com teste em `test_montar_teste.py`).

## As pausas novas [minha escolha]

- **1,0 s antes de "Primeiro, deixa eu te explicar":** é a virada do gancho
  para a história. Dá tempo de ler o título SEGUNDA-FEIRA, que fica uns 0,9 s
  na tela; com 0,8 s, ficava só 0,7.
- **0,7 s depois de "do ano.":** a pausa do trovão.
- **0,45 s depois de "brócolis":** a parada antes da piada, "por via das
  dúvidas".

## As medidas

Medido em 03/12/2026 com as ferramentas do método, do mesmo jeito que as
referências, depois do conserto do som; a versão que ficou, também depois
do conserto do pan [medido]:

| Medida | Custki "Cidade" | Regra do canal | A versão de antes | A que ficou, com mais cortes |
|---|---|---|---|---|
| Palavras por minuto | 237 | umas 165 (a voz E) | 167 | 167 |
| Sílabas por segundo, sem as pausas | 7,0 | uns 6,3 | 6,3 | 6,3 |
| Cortes por minuto (planos da montagem) | de 25 a 34 | de 25 a 34 | **20** (21 planos) | **26** (27 planos) |
| Tempo de cada plano | mediana de 2,3 s | — | de 0,9 a 6,0 s (mediana de 3,1 s) | de 0,9 a 3,8 s (mediana de 2,4 s) |
| Planos com mais de 4 s | — | — | 6 | nenhum |
| Soco no corte (mediana) | 3,0% | 3% | 2,9% | 2,9% |
| Deriva do zoom (mediana por segundo) | 2,19% | 2% | 1,92% | 1,93% |
| Deriva do pan (mediana por segundo) | 0,61% | 0,6% | 0,74% | 0,60% (0,84% antes do conserto do pan) |
| Tempo com a câmera andando | 100% | sempre | 99% | 98% |
| Saturação média | 0,43 | 0,40 ou mais | 0,47 (quartis 0,45 a 0,49) | 0,47 (quartis 0,43 a 0,52) |
| Brilho médio | 0,64 | — | 0,61 | 0,62 (0,58 com as imagens provisórias) |
| Volume da voz: quanto muda entre as palavras | 3,2 dB | parelho | 3,2 dB | 3,2 dB |
| Música abaixo da voz | cerca de 16 dB | uns 15 dB | 16,1 dB | 16,1 dB |
| Volume | −14,2 LUFS | — | −14,0 LUFS | −14,0 LUFS |

O gancho sozinho, com a voz E, também tinha 20 cortes por minuto
(`../2026-12-03-voz-tratada/LEIAME.md`). A medição do movimento conta mais
planos que a montagem: 28 na versão de antes (26,9 por minuto) e 35 na com
mais cortes (33,6 por minuto). Ela conta como corte o tremor do "fui eu", 3
quadros do rebobinar e o começo e o fim de cada clarão do relâmpago, e junta
o corte do rebobinar com o plano de antes. Os cortes de verdade são os planos
da montagem: 21 e 27.

## O que o teste mostrou

1. **As duas gravações emendam sem se notar nos números:** a mesma velocidade
   e o mesmo tom. Falta o ouvido do usuário para o começo dos períodos, mais
   alto na parte nova (acima). [medido]
2. **Um efeito forte vai na pausa, e não em cima da fala.** Foi a terceira
   montagem do trovão: nas duas primeiras, o estalo cobria as palavras. A
   regra entrou na biblioteca (`cerebro/biblioteca/movimento.md`, parte 5) e em
   `producao/som.md`. [medido]
3. **A versão de antes tem menos cortes que a regra pede: 20 por minuto, e
   a regra pede de 25 a 34.** A voz E fala mais devagar e para entre os
   períodos, e as linhas ficaram longas: 6 delas passam de 4 s (as linhas 6,
   7, 11, 12, 14 e 17; a 12 tem 6 s). Como cada linha do roteiro vira um
   plano, sobra pouco corte. Na versão com mais cortes, essas 6 linhas viram
   dois cortes cada, com outro enquadramento de uma imagem que o vídeo já
   tem ou outra expressão do Kromo. Ela fica com 26 cortes por minuto e a
   mediana de 2,4 s por corte, como no Custki, sem imagem nova. O usuário
   comparou e escolheu a versão com mais cortes. [medido; usuário]
4. **O gancho continua longo:** ocupa os primeiros 49,8 s do minuto (o do
   Custki tem uns 30). A proposta de antes continua de pé: tirar as linhas 8 e
   11 e encurtar algumas pausas de suspense (`../2026-12-03-gancho/LEIAME.md`).
   [medido]
5. **Ainda faltam dois sons:** o grito da aluna e a caneta riscando o zero. O
   `montar_teste.py` avisa a cada montagem. [observado]
6. **As cores e a câmera estão no padrão do canal, nas duas versões:**
   saturação de 0,47, soco de 2,9% e deriva do zoom de 1,92 e 1,93% por
   segundo, como no gancho que o usuário viu. Na versão que ficou, o pan
   anda 0,60% da tela por segundo, como manda a regra. [medido]
7. **A voz 3 pode fazer sons que não estão no texto**, como o "hum" ou o
   "ãh" grave antes de uma palavra, depois de uma pausa. Foram três no
   gancho, e o usuário ouviu um. Antes de montar uma gravação nova, passe o
   `sons_fora_do_texto.py` nela e confira o que ele achar. [medido]
8. **As cenas 11, 12 e 13 do ChatGPT entraram sem mudar a receita:** a
   câmera e as cores continuam no padrão, e o brilho ficou mais perto do
   Custki. A cena 13 veio com a pele das mães amarela e as crianças entrando
   na escola; o usuário refez a cena, e a nova entrou no vídeo modelo
   ("As imagens das 4 linhas novas", acima). [medido]
9. **A receita do canal num arquivo só reproduz o modelo exatamente:**
   montado pela base, o vídeo saiu idêntico ao de antes, e passou na
   conferência do padrão. Daqui em diante, todo vídeo usa a base e passa na
   conferência antes de ir para o usuário. A meta de ação (15% dos planos
   com personagem se mexendo) ainda não foi alcançada: 7%. [medido]
