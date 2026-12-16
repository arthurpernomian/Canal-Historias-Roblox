# A voz do narrador (o Kromo)

Pedidos do usuário em 03/12/2026:

- "Troque a voz do narrador": a Cicero, usada no teste de 20 s, saiu.
- "Quero uma voz humana, expressiva e jovem. Use modelos gringos se precisar ou
  me ajude a desenvolver uma voz".

Situação: **escolhida a voz 3, a Criada 3** ("Voz 3", resposta do usuário à
audição em 03/12/2026). Ela foi salva na conta como "Kromo - narrador (voz 3)",
código `UrwlBwt9ZeZjLAezplhj`, e já narra o teste de movimento
(`producao/testes/2026-12-03-movimento/`). [usuário]

**Situação em 03/12/2026, no fim do dia:** o usuário pediu um narrador mais
expressivo ("Deixe o narrador mais expressivo. Coloquei um áudio meu com a
expressividade que gosto", "Analise a narração do custki. Preciso da
expressividade que aquele modelo possui") e disse que quer narrar o vídeo 01
("Quero fazer a narração desse vídeo também"). A análise e as 3 versões novas
estão na parte "Expressividade", abaixo; o guia de narração está em
`producao/voz/guia-de-narracao.md`. No gancho, entrou a versão C, com a voz
3 a 7 sílabas por segundo [minha escolha; esperando o ouvido do usuário].
Depois, o usuário achou a C rápida e um pouco distorcida e pediu mais
expressividade no começo dos períodos e um pouco mais de pausa entre eles:
veio a voz tratada, nas versões D e E (parte "Expressividade"). **O usuário
escolheu a E** ("Opção E") [usuário, 03/12/2026]: a voz na velocidade em que
veio, 6,3 sílabas por segundo e 165 palavras por minuto, com o começo dos
períodos mais alto, 0,35 s de pausa entre eles e o volume igualado. É a voz do
primeiro minuto do vídeo 01 (`producao/testes/2026-12-03-primeiro-minuto/`).

**Antes disso:** a voz 3 saiu mais devagar que a Criada 1, e a montagem
acelerava a narração até 230 palavras por minuto, perto das 237 do Custki. A
medição de 03/12/2026 mostrou que isso deixava a voz rápida demais: 8,4
sílabas por segundo, contra 7,0 do Custki (parte "Expressividade").

## O que mudou desde o teste de 20 s

- **Modelo novo: eleven_v3**, o mais expressivo da ElevenLabs (o teste de 20 s
  usou o eleven_multilingual_v2). Ele aceita marcas de emoção no texto, como
  `[excited]`, `[shouts]`, `[whispers]` e `[nervous laugh]`. A voz não lê as
  marcas, e o script de montagem tira elas da legenda. As marcas usadas no
  gancho estão em `producao/testes/2026-12-03-gancho/narracao/pedido.json`.
- **Vozes criadas para o canal.** Além das vozes prontas da biblioteca, a
  ElevenLabs cria vozes novas a partir de uma descrição (Voice Design). Fiz uma
  rodada, que deu 3 vozes.

## Um limite da ElevenLabs

Primeiro pedi ao Voice Design a voz de um menino de uns 14 anos, e a ElevenLabs
recusou (erro "blocked_generation"): ela não cria voz de criança nem de
adolescente [observado]. Por isso a descrição usada foi a de um adulto jovem,
com tom leve e jovem:

> Brazilian Portuguese male voice actor in his early twenties with a light,
> bright and youthful tone, very expressive and animated, like a popular
> YouTuber telling a funny story to his friends. Fast-paced, playful and full of
> emotion, natural São Paulo accent, clean studio recording.

Para comparar: a voz do narrador do Custki tem tom médio de 176 Hz [medido no
C do Custki].

## A audição

`producao/voz/audicao-vozes.mp4` (2 min 35 s) tem 11 vozes. Cada uma aparece
num cartão com o número, o nome e de onde vem, e lê a mesma frase do gancho. Os
volumes foram igualados (−16 LUFS), para a comparação ser justa. As amostras
soltas estão em `producao/voz/amostras/`.

Para montar de novo:
`python3 -I ferramentas/audicao_vozes.py producao/voz/audicao.json producao/voz/audicao-vozes.mp4`

"Tom médio" é a altura da voz: quanto mais alto, mais jovem ela costuma soar.
"Variação" mostra quanto a voz sobe e desce, em semitons: quanto mais, mais
expressiva. As duas são medidas por um script e podem errar; quem decide é o
ouvido. "Contas que adicionaram" mostra quantas pessoas já usam a mesma voz da
biblioteca.

| Nº | Voz | De onde vem | Tom médio | Variação | Contas que adicionaram | Como a biblioteca descreve | Código |
|---|---|---|---|---|---|---|---|
| 1 | Criada 1 | criada para o canal | 201 Hz (216 no gancho) | 5,2 (5,3 no gancho) | só o canal | — | `mUICk4YbpuTL0MEiTduL` (salva na conta) |
| 2 | Criada 2 | criada para o canal | 146 Hz | 3,4 | só o canal | — | `MlkFEaCIkJ9tloU1Yp5h` (prévia, não salva) |
| 3 | Criada 3 (**a escolhida**) | criada para o canal | 159 Hz | 4,6 | só o canal | — | `UrwlBwt9ZeZjLAezplhj` (salva na conta como "Kromo - narrador (voz 3)") |
| 4 | Zozo | biblioteca, brasileira | 154 Hz | 7,0 | 21.450 | animada, expressiva e alegre; para propaganda de videogame | `4dlXQwYXFHlCAUmQAu9j` |
| 5 | Matheus | biblioteca, brasileira | 168 Hz | 4,6 | 769.655 | jovem e cheia de energia; para redes sociais e Shorts | `36rVQA1AOIPwpA3Hg1tC` |
| 6 | Gabriel | biblioteca, brasileira | 140 Hz | 4,2 | 7.092 | um cara comum, como um amigo contando uma história | `BECjFqjKpX1jVslC0trK` |
| 7 | Will | biblioteca, brasileira | 111 Hz | 8,3 | 9.856 | barítono jovem, dinâmico | `0YziWIrqiRTHCxeg1lyc` |
| 8 | Zel | biblioteca, brasileira | 102 Hz | 3,5 | 1.657 | para dublar animações, anime e personagens jovens | `O4zHchxaTYyyLhoM3tNt` |
| 9 | Nikolas | biblioteca, brasileira | 181 Hz | 4,0 | 359 | narrador animado para resumos de manhwa, com humor e gírias | `qFUlzR6oDn8rdvk5O5jr` |
| 10 | Sheldon | biblioteca, americana falando português | 212 Hz | 5,6 | 7.295 | jovem, nerd e inteligente | `ujcXHLWtGPYXnqBoMBgg` |
| 11 | Drew | biblioteca, americana falando português | 161 Hz | 5,5 | 216.933 | casual, curiosa e divertida | `q0IMILNRPxOgtBTS4taI` |

Todas as amostras usam o eleven_v3. As das vozes da biblioteca foram geradas
pelo código da voz, sem adicionar a voz à conta.

## Como escolher

A escolha já foi feita (voz 3, em 03/12/2026). O que segue é o guia que foi
usado.

1. Assista à audição e diga o número da voz que mais combina com o Kromo. Pode
   escolher mais de uma, para eu testar num trecho maior.
2. Descarte qualquer voz que lembre o narrador do Custki, da MSA ou do Tenkai
   (regra de não copiar). A voz Nikolas foi feita "para resumos de manhwa", o mesmo
   tipo de vídeo do Tenkai: vale ouvir com atenção.
3. Pese isto:
   - **Voz criada** (1 a 3): fica na conta e é só do canal. Ninguém mais tem a
     mesma voz. A prévia 2 não foi salva; se ela tiver expirado,
     uma rodada nova com a mesma descrição dá outras vozes, não as mesmas.
   - **Voz da biblioteca** (4 a 11): é de outra pessoa, que pode tirar a voz da
     biblioteca, e outros canais usam a mesma voz. As vozes Matheus e Drew são muito
     usadas (centenas de milhares de contas): o público pode reconhecer de
     outros vídeos.

Pelo que dá para medir, a Criada 1 é a mais aguda das vozes brasileiras e varia
bem o tom, além de ser só do canal [deduzido]. Mas eu não consigo ouvir: a
escolha é pelo ouvido do usuário.

## Outras formas de desenvolver a voz

1. **Mais rodadas do Voice Design**, com descrições novas (mais grave, mais
   rouca, outro sotaque, mais rápida). Cada rodada dá 3 vozes.
2. **Clonar a voz de um adulto que autorize** (Instant Voice Cloning): bastam
   de 1 a 3 minutos de gravação limpa. A voz fica só do canal. A ElevenLabs
   exige a autorização da pessoa.
3. **Trocar o timbre de uma gravação** (Voice Changer): uma pessoa grava a
   narração com a atuação que quiser (pausas, risadas, imitações de voz), e a
   ElevenLabs troca a voz dela pela voz escolhida. Dá controle total da
   interpretação, o que ajuda num narrador que imita os outros, como o Kromo.

As três gastam créditos da ElevenLabs. Pergunto antes de gastar.

## Expressividade (03/12/2026)

Tudo medido com o `ferramentas/medir_voz.py`. O relatório completo, com a
tabela, é o `producao/testes/2026-12-03-narrador-expressivo/LEIAME.md`.

**O que faz a narração do Custki soar expressiva** [medido]: ele fala 7
sílabas por segundo, quase sem pausas (menos de 1 por minuto) e com palavras
curtas; o volume quase não muda de uma palavra para a outra (3 dB); as frases
caem no fim (só 4% sobem); os destaques são de tom, nunca de volume, nas
palavras de exagero e de negação; estica umas 9 palavras por minuto; nas
falas dos personagens, muda a voz só uns 4 semitons. A nossa voz já variava o
tom quase tanto quanto ele: o que faltava era o ritmo (estava rápida demais),
o volume parelho e o fim das frases (27% subiam, como pergunta).

**A gravação do usuário** (`voz/referencia-usuario/expressividade-01.m4a`, 6,7
s, "Nessa cidade, quem tira zero vira zumbi, lento e louco por brócolis"):
5,4 sílabas por segundo, com pausas longas de propósito; estica muito as
palavras-chave ("lento", "louco", "brócolis"), e a frase cai no fim (−2,4
semitons). [medido]

**As 3 versões novas do gancho** (o mesmo texto, com MAIÚSCULAS nas
palavras-chave e reticências onde a frase pede peso):

| Versão | Modelo e ajustes | Como ficou |
|---|---|---|
| A, natural | eleven_v3, estabilidade 0,5, com marcas de emoção | muda bem de emoção, mas 25% das frases ainda sobem no fim |
| B, criativa | eleven_v3, estabilidade 0, com as mesmas marcas | parecida com a A; 15% sobem no fim |
| C, contador de histórias | eleven_multilingual_v2, estabilidade 0,35, semelhança 0,8, estilo 0,45, sem marcas | a mais parecida com o Custki: as frases caem no fim (−3,1 semitons), volume parelho; voz mais aguda (180 Hz), sem sussurro nem grito |

As 3 passam pela mesma preparação da montagem: 7 sílabas por segundo e o
compressor de voz. A audição está em
`producao/testes/2026-12-03-narrador-expressivo/audicao-narrador.mp4`. No
gancho, entrou a C [minha escolha]; o usuário decide pelo ouvido.

**A voz tratada** (03/12/2026, a pedido do usuário: "Faça ele ser mais
expressivos no início dos períodos", "Aumente um pouco o tempo de pausa entre
períodos", "Mantenha o número de palavras por minuto na mesmo padrão do
custki" e "Ele está falando muito rápido e parece que a voz está um pouco
distorcida. Faça o tratamento adequado nela"). A mesma gravação da C, sem
gastar créditos, preparada de outro jeito: sem o compressor e sem o esticador,
que distorciam a voz (o chiado tinha subido 5,2 dB); o começo de cada período
sobe de tom só nas 2 primeiras palavras; 0,35 s de pausa entre os períodos (a
C tinha 0,09 s); o volume igualado palavra por palavra. Duas velocidades: a D,
na velocidade de fala do Custki (7 sílabas por segundo, 180 palavras por
minuto), e a E, na velocidade em que a voz veio (6,3; 165 palavras por
minuto). As 237 palavras por minuto do Custki não cabem com pausas maiores e
as nossas palavras, que são mais longas: a voz teria de falar pelo menos 9,2 sílabas por
segundo. [medido e calculado] Tudo em
`producao/testes/2026-12-03-voz-tratada/LEIAME.md`, com a audição
(`audicao-voz-tratada.mp4`) e o gancho nas duas versões. Ficou a E [usuário,
03/12/2026: "Opção E"].

**Dá para mexer na expressividade?** Sim, por 5 caminhos:

1. **O texto:** reticências dão peso e pausa; exclamação dá energia;
   MAIÚSCULAS destacam a palavra; frases curtas soam mais rápidas. No modelo
   v3, as marcas de emoção entre colchetes ([excited], [whispers], [shouts],
   [mischievously], [nervous laugh]), que a voz não lê.
2. **O modelo e os ajustes:** no v3, a estabilidade (0 solta mais; 0,5 é
   natural; perto de 1, fica parelha demais); no v2, o estilo (de 0 a 1,
   exagera o jeito da voz) e a estabilidade.
3. **A montagem:** o ritmo (sílabas por segundo), as pausas (onde e quanto),
   o volume, a subida do tom no começo dos períodos (o tratamento da voz) e
   os efeitos na voz, como o megafone da diretora.
4. **Gerar de novo só a frase ruim:** custa só os caracteres dela.
5. **A atuação de uma pessoa:** o usuário grava, e a voz final é a dele, ou a
   dele com o timbre da voz 3 (Voice Changer). Testado com a gravação do
   usuário: `voz/referencia-usuario/expressividade-01-na-voz-3.mp3`. A voz
   ficou a do Kromo (159 Hz; a gravação tem 200 Hz), e o jeito de falar do
   usuário continuou: o tempo de cada palavra, as palavras esticadas e o fim
   da frase caindo (−2,6 semitons). [medido]

O que não dá para controlar: a entonação exata de cada palavra numa voz da
ElevenLabs. O texto e os ajustes só puxam para um lado; cada geração sai um
pouco diferente.

**Sons fora do texto** (03/12/2026): às vezes a voz 3 faz um som que não está
no texto, quase sempre depois de uma pausa: um respiro forte e um "hum" ou um
"ãh" grave antes da palavra seguinte. No gancho do vídeo 01 foram três, antes
de "e louco", de "E naquela" e de "bem devagar", e o usuário ouviu o primeiro
("parece que tem algo antes do 'e' que não deveria estar ali"). [medido] O
conserto não gasta créditos: o `"silenciar"` do `montagem.json` deixa o
trecho em silêncio, sem mudar o tempo das palavras. Antes de montar uma
gravação nova, passe nela o `ferramentas/sons_fora_do_texto.py`, que lista os
vãos suspeitos para conferir (`ferramentas/LEIAME.md`, parte 9).

**Os três caminhos para a voz final do vídeo** (detalhes no guia de
narração): a voz do usuário (não gasta créditos), a atuação do usuário com a
voz 3 (uns 650 créditos por minuto de gravação) ou a voz 3 lendo o texto (uns
12,5 mil créditos por vídeo de 25 min). Nos dois últimos, 3 vídeos por semana
passam do plano de hoje, de 131 mil créditos por mês. [deduzido das medidas
de custo abaixo] Escolha do usuário.

## Custos (03/12/2026)

- Esta rodada (as 3 vozes criadas, as 11 amostras e a narração do gancho):
  uns 4.300 créditos da ElevenLabs. Usado no ciclo: 71.573 de 131.000; o ciclo
  recomeça por volta de 11/12.
- A narração do gancho com a voz 3 (teste de movimento): 857 caracteres.
- O teste do narrador expressivo (as 3 versões do gancho e a gravação do
  usuário passada para a voz 3): 1.205 créditos, conferidos no histórico da
  conta. A versão A e a B custaram 394 cada (896 caracteres), a C 344 (781) e
  o Voice Changer 73 (6,7 s de gravação). Ou seja: 0,44 crédito por caractere
  nos dois modelos, e uns 11 por segundo de gravação no Voice Changer
  [observado]. No ciclo, 73.834 de 131.000 usados; o ciclo recomeça em
  11/12/2026.
- Vagas de voz na conta: 3 em uso, a Cicero, a Criada 1 e a "Kromo - narrador
  (voz 3)". A Cicero e a Criada 1 não vão mais ser usadas; dá para tirar as
  duas da conta se o usuário quiser.

## A voz do Kromo no 3D (16/12/2026)

Escolhida pelo usuário depois de 4 audições ("Use essa voz"): o jeito de falar do Matheus (eleven_v4) + o timbre da "Arthur jovem 02" (Voice Changer) + a
velocidade do Custki. Audições em `producao/voz/audicao-3d-2026-12-16/`; receita e primeira narração (S04) em
`roteiros/s04-preso-no-armario/narracao/03-kromo-3d/`. Só no 3D; os Shorts 2D seguem com a voz 3.
