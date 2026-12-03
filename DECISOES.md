# Decisões do projeto

Este é o lugar único com tudo o que já foi definido no projeto. O `CLAUDE.md`
manda toda sessão ler este arquivo antes de começar. Os detalhes ficam nos
arquivos indicados em cada parte.

Atualizado em 03/12/2026.

## Regras deste arquivo

- Quando o usuário decidir algo, a decisão entra aqui no mesmo dia, com a data,
  e uma linha vai para o "Registro" no fim.
- Tudo vai para o repositório (commit e push) antes de a sessão terminar. As
  sessões não lembram umas das outras: o que fica só na conversa se perde.
- Imagens, áudios e outros arquivos que o usuário manda pelo chat também vão
  para o repositório. A máquina da sessão é apagada quando ela acaba.

Marcas usadas:

- **[usuário]**: o usuário decidiu.
- **[minha escolha]**: decidi eu, porque ninguém tinha decidido. Pode mudar.
- **[proposta]**: espera a resposta do usuário.
- **[observado]**: visto ou medido.

As datas são de 02/12/2026, menos onde estiver escrito outra.

## 1. Onde o projeto mora

- **Repositório no GitHub:** `arthurpernomian/Canal-Historias-Roblox`
  (privado). Antes se chamava `Canal-Hist-rias-Stickerman`. O nome mudou em
  02/12/2026, e o endereço antigo continua levando para ele. [observado]
- **Branch principal:** `claude/cloud-environment-setup-sj2adr`. É a única
  branch do repositório, então uma sessão nova começa por ela. [observado]
  Toda sessão, ao salvar, também envia o trabalho para ela, para a sessão
  seguinte começar com tudo. [usuário] Como fazer: `CLAUDE.md`, "Como salvar
  o trabalho".
- **Ambiente da nuvem:** "Canal-Hist-rias-Stickerman" (o ambiente ficou com o
  nome antigo). Ao abrir uma sessão nova, escolha esse ambiente. É nele que
  estão a rede liberada (OpenArt, YouTube, Google Drive, bancos de mídia livre
  e o modelo do Demucs) e as chaves da ElevenLabs e da OpenAI. Ele instala
  sozinho as fontes e o Python (moviepy, pydub, yt-dlp, openai, elevenlabs).
  [observado]

## 2. O canal

- Canal no YouTube de histórias animadas, inventadas e divertidas. [usuário]
- Português do Brasil. Público jovem, a maior parte crianças, mais meninos.
  [usuário]
- Vídeos longos, 3 por semana. [usuário]
- Estilo visual: Roblox. [usuário]
- **Dois formatos:** histórias soltas (cada vídeo começa do zero; só o avatar e
  o jeito dele se repetem) e séries (os mesmos personagens em vários vídeos).
  Começamos pelas histórias soltas. [usuário]
- O canal ainda não foi criado. O nome do canal não foi escolhido.
- Exemplos de título dados pelo usuário: "O dia em que descobri que tinha 3
  namoradas!", "Sou um vampiro na vida real, mas ninguém pode saber!" e "Minha
  namorada do Roblox é uma zumbi??!". [usuário]
- Canais de referência: @custki, @msa.official e @tenkaimanhwa. O que atrai
  neles: enredos que prendem e temas sempre chamativos. [usuário]
- Os vídeos de referência chegam pela pasta do Google Drive do usuário:
  https://drive.google.com/drive/folders/1-4QkTHoQ7FrT-OghOjawJc-Fxu2hi7Pb
  [usuário]. Por enquanto ela tem 2 vídeos (um do Custki e um da MSA), já
  analisados.

## 3. Como trabalhamos

- Respostas em português do Brasil, em linguagem simples. [usuário]
- **Não copiar.** Entender estilo, edição, narração, público, tipos de
  história e padrões dos canais de referência; os roteiros são nossos.
  História, falas, personagens, arte, música e voz deles nunca são
  reaproveitados. [usuário]
- **"Você me dá as ideias e eu aprovo."** Eu proponho; o usuário aprova ou
  pede mudança. [usuário]
- **Método B → C** para estudar vídeos prontos, descrito no `CLAUDE.md`.
  [usuário pediu para salvar no `CLAUDE.md`]
- **Formato do C aprovado** ("Deixe o C assim mesmo"). O C do Custki é o
  modelo dos próximos. [usuário]
- **Ambiente da nuvem:** perguntar antes de salvar qualquer mudança. [usuário]
- **Nada pode se perder ao mudar de sessão:** tudo o que for definido fica
  salvo no repositório, a começar por este arquivo. [usuário]
- **Imagens: eu escrevo o prompt completo e mando; o usuário gera.** Nada de
  gerar imagens pela ElevenLabs, e evitar o OpenArt ("Para a criação de imagens
  gere o prompt completo e mande para mim. Não gere imagens pelo eleven labs e
  evite usar a open art"). [usuário, 03/12/2026] Os prompts de cada vídeo ficam
  em `roteiros/<vídeo>/imagens.md`; os do avatar, em
  `producao/avatar/prompts-chatgpt.md`.

## 4. Ferramentas e créditos

| Ferramenta | Para quê | O que foi decidido |
|---|---|---|
| ElevenLabs | narração | Os créditos ficam para a narração; nada de usar para separar áudio nem para gerar imagens [usuário]. Perguntar antes de gastar [minha escolha]. Plano Creator: 131 mil créditos por mês; o ciclo recomeça por volta de 11/12; 71.573 usados em 03/12/2026. A voz "Cicero" saiu ("Troque a voz do narrador") [usuário, 03/12/2026]; ela ainda ocupa uma vaga de voz na conta. Voz provisória: a "Criada 1", feita para o canal no Voice Design, com o modelo eleven_v3 [minha escolha; o usuário escolhe na audição]. A ElevenLabs não cria voz de criança nem de adolescente [observado]. Detalhes em `producao/voz.md`. |
| OpenArt | imagens e vídeo | Evitar [usuário, 03/12/2026]. Projeto "Personal Project", pasta "Canal-Historia-Roblox" [usuário]. Saldo em 03/12/2026: 562 créditos (plano Starter), depois do vídeo teste do gancho. |
| ChatGPT | avatar | O usuário gera o avatar lá, com os prompts de `producao/avatar/prompts-chatgpt.md` [usuário]. Os prompts das cenas (`roteiros/<vídeo>/imagens.md`) também foram escritos para o ChatGPT, mas servem em outro gerador [minha escolha]. |
| Demucs | separar voz, música e efeitos | Endereço do modelo liberado na rede [usuário]. |
| Python e ffmpeg | medições e montagem | Scripts em `ferramentas/` (como usar: `ferramentas/LEIAME.md`) [minha escolha]. |
| OpenAI (API) | — | Sem créditos em 03/12/2026 [observado]: não dá para usar até o usuário pôr saldo. |

## 5. Ideias de vídeo

Detalhes de cada uma em `ideias/banco-de-ideias.md`.

**Preferidas**, que entram primeiro na fila, na ordem em que o usuário
escreveu [usuário]:

- **01.** Nesta CIDADE, quem tira ZERO vira ZUMBI (o primeiro vídeo)
- **20.** A menina de trás é uma ESPIÃ
- **21.** GUARDA-COSTAS da filha do PREFEITO
- **22.** Preso no PARQUE com o meu RIVAL
- **18.** A GAMER famosa é a menina nova
- **23.** O ZELADOR é um NINJA

**Aprovadas também** [usuário]:

- **02.** Nesta CIDADE, a sua SOMBRA conta os seus SEGREDOS
- **05.** Nesta CIDADE, é PROIBIDO ter MEDO
- **08.** Nesta CIDADE, cada pessoa tem uma MÚSICA
- **10.** Tudo que eu DESENHO ganha VIDA
- **11.** Acordei como DIRETOR da minha escola
- **13.** Sou um ZUMBI na vida real
- **15.** Minha NAMORADA do ROBLOX é uma ZUMBI
- **17.** Descobri que tinha 3 NAMORADAS

As outras 16 ficaram como "não escolhida" e podem voltar depois.

## 6. Avatar

Detalhes em `producao/avatar.md`.

- O canal tem um avatar próprio ("o avatar principal vamos montar o nosso").
  [usuário]
- **O nome dele é Kromo.** [usuário]
- Estilo Roblox, moletom verde com um zumbi. [usuário]
- Versão A: o capuz é a cabeça de um zumbi, com curativo em X no olho menor.
  [usuário]
- Personalidade: extrovertido, jovem e bem-humorado. [usuário]
- Uns 11 anos; calça jogger cinza-escura; tênis brancos com sola verde-limão.
  [minha escolha; o ChatGPT manteve]
- **Imagens oficiais:** as 14 que o usuário fez no ChatGPT (folha de 4 vistas,
  12 expressões e 10 poses), em `producao/avatar/oficial/`. O personagem saiu
  igual em todas. [observado] Para a montagem, as peças limpas saem do script
  `ferramentas/avatar_pecas.py`.
- O avatar é o narrador e o protagonista de todas as histórias. [proposta; no
  vídeo 01 já é assim, e a história foi aprovada]
- Falta: a versão para thumbnail (pedido 5) e a versão zumbi (pedido 6, escrito
  em 03/12/2026; o vídeo 01 precisa dela). Pela história aprovada, o Kromo
  zumbi tem pele verde-acinzentada, diferente do verde-limão do moletom, e
  olhos caídos. A cor exata da pele (#98BF8C) é escolha minha.
- A voz do Kromo: ver `producao/voz.md`.

## 7. Som

Detalhes em `producao/som.md`.

- Receita tirada das medições do Custki [proposta]: música o tempo todo, uns
  15 dB abaixo da voz, sem bateria; uma música por bloco, trocando nas viradas;
  paradas de 2 a 6 s antes de piadas, em momentos tristes e na revelação; 2 a 3
  efeitos por minuto, com o som do que a narração diz.
- Música e efeitos com licença, nada tirado dos canais de referência.
  [usuário: "não copiar"]
- De onde vem a música: em aberto. Nos testes, uso músicas de Kevin MacLeod
  (incompetech.com, licença CC BY 4.0): "Monkeys Spinning Monkeys" para a
  cidade e "The Snow Queen" para os momentos tensos [minha escolha;
  provisórias].

## 8. Vídeo 01: "Nesta CIDADE, quem tira ZERO vira ZUMBI"

- **Premissa** [usuário aprovou]: quem tira zero vira zumbi (verde, lento,
  louco por brócolis) até passar na prova seguinte. O narrador, o pior aluno da
  sala, tira zero na véspera da festa da escola, e zumbi não entra na festa. Só
  a menina mais estudiosa pode ensinar ele, e ela não fala com ele.
- **Pergunta** [usuário aprovou]: ele volta a ser gente antes da festa? E por
  que tanta gente começou a tirar zero de repente?
- **Short** [usuário aprovou]: "NÃO TIRE ZERO AQUI 😭".
- **História solta** [usuário]: a origem do moletom, a Duda e o Kauã valem só
  para este vídeo.
- **A Duda é a crush do narrador, de leve** [usuário]: ele percebe no meio da
  história que gosta dela; um quase-momento é cortado por uma piada; sem beijo.
- **Base da história** (o A' do método):
  `roteiros/01-zero-vira-zumbi/historia.md` [usuário aprovou: "Está aprovado
  o roteiro"]. O narrador é o Kromo. As escolhas minhas que estão nela foram
  aprovadas junto: 25 min; Duda, a menina estudiosa; Kauã, o melhor amigo; o
  vilão Professor Vitório, dono de um cursinho, que escreve "concerteza" e tem
  as provas porque a escola imprime tudo na gráfica dele; a venda secreta do
  gabarito, assinada "o Fornecedor"; o porteiro Seu Rimaldo, que fala rimando
  e é o mentor; o tema "Zero é só onde a conta começa".
- **Narração completa:** `roteiros/01-zero-vira-zumbi/roteiro.md`, escrita em 5
  partes. O usuário vê a parte 1 antes de eu escrever as outras. Como escrevo
  e confiro: `roteiros/01-zero-vira-zumbi/plano.md`. [minha escolha]
- **Vídeo teste de 20 s** (o B', a pedido do usuário):
  `producao/testes/2026-12-03-teste-20s/`, do "Ah, eu sou o Kromo" até "até a
  merendeira". Voz, música e imagens provisórias. O que ele mostrou está no
  LEIAME da pasta. [observado]
- **O humor da parte 1 agradou** ("Eu gostei do humor"). [usuário, 03/12/2026]
  A parte 1 inteira ainda espera a aprovação.
- **Vídeo teste do gancho** (o B', a pedido do usuário em 03/12/2026, para ver
  se o começo prende e gera curiosidade):
  `producao/testes/2026-12-03-gancho/`, 36,6 s, do "Nesta cidade, quem tira
  zero vira zumbi" até "voltar pra segunda-feira". Voz, música e imagens
  provisórias. A análise do começo e a comparação com o Custki estão no LEIAME
  da pasta.
- **Imagens do vídeo 01:** os prompts estão em
  `roteiros/01-zero-vira-zumbi/imagens.md` (por enquanto, só os do gancho).
  Eles seguem a história aprovada; onde as imagens do teste eram diferentes
  (a diretora, a pele dos zumbis), vale a história.

## 9. O que falta decidir

| O quê | Quem decide | Detalhes em |
|---|---|---|
| Aprovar a parte 1 da narração do vídeo 01 (o humor já agradou) | usuário | `roteiros/01-zero-vira-zumbi/roteiro.md` |
| Deixar o gancho do vídeo 01 com 37 s ou encurtar para uns 30 s, como o do Custki (proposta: tirar as linhas 8 e 11) | usuário | `producao/testes/2026-12-03-gancho/LEIAME.md` |
| Nome do canal (ideias propostas em 03/12/2026; minha recomendação: Kromoverso) | usuário | `ideias/nomes-do-canal.md` |
| Marcar os vídeos como "conteúdo para crianças" (decidir antes de criar o canal) | usuário | `referencias/analise-canais.md` |
| Fazer Shorts desde o começo (minha recomendação: sim) | usuário | `referencias/analise-canais.md` |
| Voz do narrador: escolher pelo número na audição de 11 vozes | usuário | `producao/voz.md` |
| De onde vêm a música e os efeitos | usuário | `producao/som.md` |
| Como diminuir o número de imagens por vídeo, agora que o usuário gera as imagens com os meus prompts (no gancho, 8 imagens deram 16 cortes) | usuário | `producao/testes/2026-12-03-gancho/LEIAME.md` |
| Gerar as 10 cenas do gancho do vídeo 01 | usuário gera | `roteiros/01-zero-vira-zumbi/imagens.md` |
| Versão zumbi e versão para thumbnail do avatar (pedidos 6 e 5) | usuário gera no ChatGPT | `producao/avatar/prompts-chatgpt.md` |
| Quando começar as séries, e com quais personagens | usuário | — |

## 10. Registro

O que foi decidido, em ordem. Acrescente uma linha a cada decisão nova.

- 02/12/2026: ambiente da nuvem criado ("Criar + bancos de mídia"). Mudanças no
  ambiente, só depois de perguntar.
- 02/12/2026: objetivo do projeto, canais de referência e dados do canal. Regra
  de não copiar.
- 02/12/2026: método B → C salvo no `CLAUDE.md`.
- 02/12/2026: formato do C aprovado; modo "você me dá as ideias e eu aprovo";
  avatar próprio.
- 02/12/2026: imagens do OpenArt na pasta "Canal-Historia-Roblox".
- 02/12/2026: 14 ideias aprovadas, 6 preferidas; Demucs liberado; créditos da
  ElevenLabs só para a narração; avatar versão A com curativo; personalidade
  do avatar; avatar feito no ChatGPT.
- 02/12/2026: começar pelo roteiro da ideia 01. Base da história proposta,
  esperando aprovação.
- 02/12/2026: imagens oficiais do avatar recebidas (ChatGPT) e conferidas.
- 02/12/2026: repositório com nome novo, `Canal-Historias-Roblox`.
- 02/12/2026: este arquivo criado, a pedido do usuário, para nada se perder
  entre sessões.
- 02/12/2026: toda sessão, ao salvar, também envia o trabalho para a branch
  principal. Dois formatos, histórias soltas e séries, começando pelas soltas.
  No vídeo 01, a Duda é a crush do narrador, de leve.
- 02/12/2026: história do vídeo 01 aprovada. O avatar se chama Kromo.
- 03/12/2026: vídeo teste de 20 s (B') feito, com voz, música e imagens
  provisórias. Ideias de nome do canal propostas, esperando o usuário.
- 03/12/2026: o usuário gostou do humor da parte 1. A voz Cicero saiu; o
  usuário pediu uma voz humana, expressiva e jovem (audição de 11 vozes feita;
  provisória: a Criada 1). Imagens só por prompt, que o usuário gera: nada de
  imagens pela ElevenLabs, e evitar o OpenArt. Vídeo teste do gancho feito, e
  prompts das cenas do gancho e do Kromo zumbi escritos.
