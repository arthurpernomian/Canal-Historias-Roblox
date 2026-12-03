# A voz do narrador (o Kromo)

Pedidos do usuário em 03/12/2026:

- "Troque a voz do narrador": a Cicero, usada no teste de 20 s, saiu.
- "Quero uma voz humana, expressiva e jovem. Use modelos gringos se precisar ou
  me ajude a desenvolver uma voz".

Situação: **escolhida a voz 3, a Criada 3** ("Voz 3", resposta do usuário à
audição em 03/12/2026). Ela foi salva na conta como "Kromo - narrador (voz 3)",
código `UrwlBwt9ZeZjLAezplhj`, e já narra o teste de movimento
(`producao/testes/2026-12-03-movimento/`). [usuário]

**Ponto para ouvir:** a voz 3 fala mais devagar que a Criada 1. No gancho, a
narração saiu com 46,3 s e foi acelerada 17% (x1,17) pelo script para chegar a
230 palavras por minuto, perto das 237 do Custki [medido]. Se a aceleração
soar artificial, dá para baixar a meta para uns 215 palavras por minuto ou
pedir mais rapidez no próprio texto [proposta].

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

## Custos (03/12/2026)

- Esta rodada (as 3 vozes criadas, as 11 amostras e a narração do gancho):
  uns 4.300 créditos da ElevenLabs. Usado no ciclo: 71.573 de 131.000; o ciclo
  recomeça por volta de 11/12.
- A narração do gancho com a voz 3 (teste de movimento): 857 caracteres.
- Vagas de voz na conta: 3 em uso, a Cicero, a Criada 1 e a "Kromo - narrador
  (voz 3)". A Cicero e a Criada 1 não vão mais ser usadas; dá para tirar as
  duas da conta se o usuário quiser.
