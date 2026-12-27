# Decisões do projeto

Este é o lugar único com tudo o que já foi definido no projeto, com a data e
os detalhes de cada decisão. O `CLAUDE.md`, que toda sessão lê sozinha,
resume as decisões e aponta para cá; o estado do trabalho e os próximos
passos ficam em `docs/PROXIMA_SESSAO.md`. Os detalhes ficam nos arquivos
indicados em cada parte.

Atualizado em 05/12/2026.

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
  [observado] Desde 03/12/2026, instala também as bibliotecas de áudio e
  imagem das ferramentas: a praat-parselmouth, do tratamento da voz ("Pode
  colocar em ambiente de nuvem") [usuário], e mais 4 que as ferramentas usam
  e que antes eram instaladas à mão em cada sessão: soundfile e scipy (a
  montagem dos vídeos), librosa (medir a voz) e opencv (medir o movimento)
  [o usuário aprovou no cartão do ambiente]. O script rodou sem erro nesta
  sessão; numa sessão nova, ainda não foi visto [observado]. Em 04/12/2026,
  a rede do ambiente estava **sem restrição**; antes, liberava só os
  registros de pacotes, os servidores MCP e 14 endereços (a lista está em
  `docs/PROXIMA_SESSAO.md`, parte 4). Quem mudou e se fica assim: a confirmar
  com o usuário [observado].

## 2. O canal

- Canal no YouTube de histórias animadas, inventadas e divertidas. [usuário]
- Português do Brasil. Público jovem, a maior parte crianças, mais meninos.
  [usuário]
- Vídeos longos, 3 por semana. [usuário]
- Estilo visual: Roblox. [usuário]
- **Dois formatos:** histórias soltas (cada vídeo começa do zero; só o avatar e
  o jeito dele se repetem) e séries (os mesmos personagens em vários vídeos).
  Começamos pelas histórias soltas. [usuário]
- O canal foi criado em 05/12/2026: **Kromoverso**, https://youtube.com/@kromoverso [usuário].
- Exemplos de título dados pelo usuário: "O dia em que descobri que tinha 3
  namoradas!", "Sou um vampiro na vida real, mas ninguém pode saber!" e "Minha
  namorada do Roblox é uma zumbi??!". [usuário]
- Canais de referência: @custki, @msa.official e @tenkaimanhwa. O que atrai
  neles: enredos que prendem e temas sempre chamativos. [usuário]
- Os vídeos de referência chegam pela pasta do Google Drive do usuário:
  https://drive.google.com/drive/folders/1bkBhU2lMPJQwIOcbz3LDUVN1JT_KCq8u
  [usuário]. Ela tem 2 vídeos (um do Custki e um da MSA), já analisados. Em
  03/12/2026, o usuário mandou outra pasta, com o tutorial de animação e mais
  3 referências: https://drive.google.com/drive/folders/1cMfANGIZmyAF0M8oBYlABE0yzHbHh1S1
  [usuário]. Os 5 vídeos de referência foram medidos quadro a quadro
  (`cerebro/biblioteca/movimento.md`). [observado]
- **Como o Custki faz os vídeos** (pergunta do usuário em 03/12/2026: "Os
  vídeos do cutski são gerados nesse mesmo processo ou são feitos por
  código?"): nem por IA nem por código. As imagens são feitas no próprio
  Roblox, em 3D, quase certamente no Roblox Studio, com avatares e cenários
  de verdade, e a edição (legenda, soco, música) vem de um editor de vídeo
  comum [deduzido, com as provas nos quadros]. A edição dele e a nossa medem
  quase igual: cortes por minuto, soco, deriva, cores e volume [medido]. A
  grande diferença é de onde vem cada imagem: ele filma um cenário 3D e quase
  nunca repete um enquadramento (605 em 666 planos no "Cidade"); nós geramos
  uma imagem por ângulo, e o primeiro minuto tirou 27 cortes de 14 imagens.
  Nesse ritmo, um vídeo de 25 min pediria umas 350 imagens [calculado]. A
  outra é o movimento de verdade: os personagens dele se mexem em 17% a 18%
  dos planos; os nossos, em 7% [medido]. A comparação inteira e as propostas
  de melhoria: `referencias/custki-e-nossa-producao.md`.

## 3. Como trabalhamos

- Respostas em português do Brasil, em linguagem simples. [minha escolha: o
  usuário escreve em português e quer o público do Brasil, mas a linguagem
  simples não foi pedida em nenhuma mensagem; a confirmar]
- **Não copiar.** Entender estilo, edição, narração, público, tipos de
  história e padrões dos canais de referência; os roteiros são nossos.
  História, falas, personagens, arte, música e voz deles nunca são
  reaproveitados. [usuário]
- **"Você me dá as ideias e eu aprovo."** Eu proponho; o usuário aprova ou
  pede mudança. [usuário]
- **Método B → C** para estudar vídeos prontos. [usuário pediu para salvar no
  `CLAUDE.md`] Em 04/12/2026, o texto inteiro foi para
  `docs/metodo-b-para-c.md`, sem mudar uma palavra, e o `CLAUDE.md` ficou com
  um resumo, para caber em menos de 200 linhas, como o usuário pediu na
  passagem para a sessão nova [minha escolha; a confirmar com o usuário].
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
  `producao/avatar/prompts-chatgpt.md`. Depois do teste das imagens por
  código, o usuário confirmou o caminho: "Vou gerar pelo chat gpt".
  [usuário, 03/12/2026]
- **O método de animação do tutorial da LABS é o padrão** ("Execute fielmente
  as instruções desse vídeo. Preciso que essa método para recriar animações se
  torne um padrão salvo aqui"). [usuário, 03/12/2026] Medir as referências
  quadro a quadro, guardar tudo numa biblioteca, montar cada cena a partir
  dela, testar e refinar; nunca mandar a IA "fazer igual". Skill
  `recriar-animacao`; o passo a passo e como cada passo ficou aqui:
  `referencias/tutorial-animacao-labs.md`.
- **O cérebro do canal** (pedido do usuário em 03/12/2026: "Crie um cérebro
  para esse projeto local, para que a gente recrie esse mesmo estilo
  fielmente independente da ideia que eu for te mandar. Não importa se forem
  temas extremamente diferentes (curiosidade ou terror), você vai deixar nesse
  mesmo estilo"): a pasta `cerebro/` (mapa em `cerebro/LEIAME.md`), com as
  regras que nunca mudam, os 9 temas (com a noite de apoio) e a linha de cada um, os modelos de
  prompt, a biblioteca, a biblioteca visual e o pacote do ChatGPT. Toda ideia
  nova passa por ele (skill `cerebro-do-canal`). [usuário pediu; o conteúdo é
  proposta minha, até o usuário aprovar um vídeo de cada tema]
- **A biblioteca visual** (pedido do usuário em 03/12/2026: "Para combinar o
  movimento e todos os assests crie uma biblioteca visual que facilite o
  entendimento da própria inteligência artificial"):
  `cerebro/biblioteca/biblioteca-visual.html`, também publicada como página:
  https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp (em 03/12/2026, qualquer
  pessoa com o link abre; o usuário muda isso no menu Compartilhar da
  página). Para a IA, o
  índice `biblioteca.json` e as pranchas. [usuário pediu; o conteúdo é
  proposta minha]
- **Todo prompt de imagem:** a linha do tema no começo e o bloco de estilo no
  fim, inteiro; nenhuma imagem gerada leva texto (letras e números entram na
  edição). O `ferramentas/test_cerebro.py` confere. [minha escolha, no
  cérebro]
- **A pele das pessoas:** tons de pele de gente de verdade, do bege-rosado ao
  marrom-escuro, variados numa multidão; o verde é só dos zumbis, e o amarelo
  do Roblox clássico não entra. Entrou nas regras do cérebro, nas instruções
  do ChatGPT e na tabela "Quando o ChatGPT erra", depois de as mães da cena
  13 virem amarelas. [proposta, 03/12/2026] O usuário refez a cena 13 no
  ChatGPT, e as mães vieram com a pele variada [observado, 03/12/2026].
- **O vídeo modelo está aprovado, e a produção em série começa** ("Esse
  modelo de vídeo já está completo para mim. Vamos começar a criar conteúdo
  em massa a partir de agora. Garanta a preservação desse estilo e
  características ao longo do tempo") [usuário, 03/12/2026]. O vídeo modelo
  é o primeiro minuto do vídeo 01. **O foco agora:** terminar a história do
  vídeo 01 e criar outras ("Agora vamos ficar em terminar essa história e
  criar outras") [usuário]. Para o estilo não mudar com o tempo [minha
  escolha]: a receita da montagem ficou num arquivo só,
  `cerebro/modelo/montagem-base.json` (câmera, cor, legenda, tratamento da
  voz e música), que todo `montagem.json` usa com `"base"`; e todo vídeo
  passa na conferência do padrão antes de ir para o usuário
  (`ferramentas/conferir_padrao.py`, com os alvos de
  `cerebro/modelo/alvos.json`: cortes por minuto, plano mediano, soco,
  deriva, cores, volume, música e o ritmo da voz). Mudar a receita ou um alvo
  é decisão do usuário. Detalhes: `cerebro/regras.md`, parte 0.
- **A legenda como a do Custki** ("A legenda pode ser como a dele") [usuário,
  03/12/2026]: em minúsculas, letra Montserrat Black (licença livre, OFL) de
  7,6% da altura da tela, contorno preto, as palavras-chave em vermelho, com
  o pé das letras a 90% da altura [medido no Custki "Cidade"]. Antes, era em
  maiúsculas, a 82% da altura.
- **"Quero com o que temos hoje, ângulos variados, mais ação, mais
  movimentação, qualidade de expressões faciais, dinâmica, ritmo, textura e
  profundidade"** [usuário, 03/12/2026]. O que entrou, cada palavra na minha
  leitura [proposta]: **profundidade**: os personagens recortados andam 1,5
  vez o que o cenário anda, como numa câmera de verdade (`"profundidade"` na
  câmera); **ângulos variados**: nos prompts, nunca duas imagens seguidas no
  mesmo ângulo (`cerebro/prompt.md`, parte 2); **ação e movimentação**: o
  Kromo entra acenando no plano da cidade do primeiro minuto, e a meta é um
  personagem se mexendo em 1 de cada 6 planos, como no Custki (o vídeo modelo
  tem 7%), com as folhas de personagem com poses de ação; **expressões**: a
  folha de expressões para os personagens de cada vídeo (modelo novo em
  `cerebro/prompt.md`) e as folhas do vídeo 01 em `imagens.md`; **ritmo e
  dinâmica**: a conferência cobra de 25 a 34 cortes por minuto e o soco em
  todo corte, em todo vídeo. **Textura**: em aberto (parte 9).
- **Editar pelo Roblox Studio fica para o futuro** ("Quero que você consiga
  editar pelo Roblox Studio. Mas isso fica para o futuro") [usuário,
  03/12/2026]. Até lá, as imagens continuam vindo do ChatGPT.

## 4. Ferramentas e créditos

| Ferramenta | Para quê | O que foi decidido |
|---|---|---|
| ElevenLabs | narração | Os créditos ficam para a narração; nada de usar para separar áudio nem para gerar imagens [usuário]. Perguntar antes de gastar [minha escolha]. Plano Creator: 131 mil créditos por mês; o ciclo recomeça em 11/12/2026, às 18:38 (UTC); 73.917 usados em 03/12/2026, depois da narração do primeiro minuto, e 84.986 em 04/12/2026 (sobram 46.014). Desde 03/12/2026, o histórico da conta tem gravações com o modelo "eleven_v4" e sem nome de voz, que a sessão nunca usou (às 00:34, de 05:59 a 06:53, às 19:32, de 20:11 a 20:16 e de 21:56 a 22:00, UTC): só entre 19:32 e 22:00, 10.682 créditos (de 73.917 para 84.599). Às 00:34, junto com elas, aparece a voz "Canal Filosófico - voz do criador", de outro projeto do usuário: parece ser esse projeto usando a mesma conta, e aí os créditos do mês são divididos entre os dois canais. Depois das 22:00, mais 387 créditos saíram sem aparecer no histórico [observado em 04/12/2026; a confirmar com o usuário]. Custo, conferido no histórico da conta: 0,44 crédito por caractere do texto, nos modelos v3 e v2, e uns 11 créditos por segundo de gravação no Voice Changer; o texto de antes e o de depois, que ajudam a voz a continuar a gravação anterior, não são cobrados [observado]. Com 3 vídeos de 25 min por semana (uns 13 por mês), o plano não dá para todos: a voz 3 lendo o texto gasta uns 12,5 mil créditos por vídeo, e o Voice Changer, uns 16 mil [conta]. A voz "Cicero" saiu ("Troque a voz do narrador") [usuário, 03/12/2026]. **A voz do narrador é a voz 3**, a "Criada 3", feita para o canal no Voice Design (modelo eleven_v3) e salva na conta como "Kromo - narrador (voz 3)" ("Voz 3", a resposta do usuário à audição) [usuário, 03/12/2026]. A ElevenLabs não cria voz de criança nem de adolescente [observado]. Detalhes em `producao/voz.md`. |
| OpenArt | imagens e vídeo | Evitar [usuário, 03/12/2026]. Projeto "Personal Project", pasta "Canal-Historia-Roblox" [usuário]. Saldo em 03/12/2026: 562 créditos (plano Starter), depois do vídeo teste do gancho. |
| ChatGPT | avatar e todas as imagens | O usuário gera o avatar lá, com os prompts de `producao/avatar/prompts-chatgpt.md` [usuário], e as imagens dos vídeos, com os prompts de `roteiros/<vídeo>/imagens.md` [usuário, 03/12/2026], confirmado depois do teste das imagens por código ("Vou gerar pelo chat gpt"). Para o estilo sair igual, um projeto no ChatGPT com as instruções e as 4 imagens de referência do cérebro: `cerebro/chatgpt/LEIAME.md` [proposta]. A 4ª, com os lugares e as pessoas do fundo, entrou a pedido do usuário, para o ChatGPT não fugir do estilo [usuário, 03/12/2026]. |
| Demucs | separar voz, música e efeitos | Endereço do modelo liberado na rede [usuário]. |
| Python e ffmpeg | medições e montagem | Scripts em `ferramentas/` (como usar: `ferramentas/LEIAME.md`) [minha escolha]. |
| OpenAI (API) | imagens: não usada | O usuário escolheu gerar as imagens no ChatGPT ("Vou gerar pelo chat gpt") [usuário, 03/12/2026]. A API fica parada: está sem créditos (conferido em 03/12/2026), e o saldo é à parte da assinatura do ChatGPT [observado]. A conta tem os modelos de imagem `gpt-image-2` a `gpt-image-2.6`, o motor do ChatGPT [observado]; com saldo, um script geraria as imagens com os prompts do cérebro. Custo estimado por terceiros: de poucos centavos a uns 20 centavos de dólar por imagem [deduzido]. |
| three.js (render 3D por código) | imagens: **descartado** | O usuário viu o Kromo zumbi feito por código e descartou a ideia: "Se gerar imagens por código ficar assim como resultado final, esqueça e descarte a ideia" [usuário, 03/12/2026]. O resultado final ficaria perto daquele: com mais trabalho, o personagem melhoraria pouco e continuaria abaixo do ChatGPT [deduzido]. Vale também para os cenários, como o corredor da cena 1B: nenhuma imagem do canal sai por código [minha leitura do pedido]. Não propor de novo, a não ser que o usuário peça. O teste fica guardado só como registro: `producao/testes/2026-12-03-imagens-por-codigo/LEIAME.md`. |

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

**As bases das próximas histórias**, do pedido "Agora vamos ficar em terminar
essa história e criar outras" [usuário, 03/12/2026], feitas com o cérebro do
canal e as funções do esqueleto do C do Custki [proposta, esperando o
usuário]:

- **21.** "Fui OBRIGADO a ser GUARDA-COSTAS da filha do PREFEITO por 7 dias
  🕶️": `roteiros/21-guarda-costas/historia.md` (03/12/2026).
- **20.** "A menina que senta ATRÁS de mim é uma ESPIÃ 🕵️‍♀️":
  `roteiros/20-menina-espia/historia.md` (04/12/2026).
- **31.** "Fiquei PRESO no ARMÁRIO da escola com a minha CRUSH por 24 HORAS
  🔒": ideia do usuário em 05/12/2026 ("Quero montar a história: preso no
  armario com a minha crush por 24 horas"), com o resumo dele [usuário]; base
  proposta em `roteiros/31-preso-no-armario/historia.md` (05/12/2026), com 5
  perguntas no fim.

A narração de cada uma só começa depois que o usuário aprovar a base.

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
- **Versão zumbi** (pedido 6): feita pelo usuário no ChatGPT em 03/12/2026, 3
  imagens (o corpo inteiro andando e 8 expressões), também em
  `producao/avatar/oficial/`. É o mesmo Kromo, com a pele verde-acinzentada
  igual à dos alunos zumbis das cenas: um verde-sálvia um pouco mais amarelado
  que o #98BF8C. [observado]
- O avatar é o narrador e o protagonista de todas as histórias. [proposta; no
  vídeo 01 já é assim, e a história foi aprovada]
- Falta: a versão para thumbnail (pedido 5) e as 14 expressões novas que os
  temas pedem (pedidos A1 a A4 de `cerebro/chatgpt/pedidos.md`) [proposta].
  Pela história aprovada, o Kromo zumbi tem pele verde-acinzentada, diferente
  do verde-limão do moletom, e olhos caídos. A cor pedida no prompt (#98BF8C)
  é escolha minha.
- A voz do Kromo: a voz 3 [usuário, 03/12/2026]. Detalhes em `producao/voz.md`.
  O usuário também quer narrar (parte 8); como fica a voz final ainda está
  em aberto (parte 9).
- **Kromo do 3D** (15/12/2026): sem o capuz de zumbi, moletom verde de capuz
  abaixado e boné preto de lado (`producao/testes/2026-12-15-kromo-plano-unico/kromo_novo.py`).
  **Vale só para o 3D** ("Apenas para o 3D"); nos Shorts em 2D fica o Kromo do
  capuz de zumbi. [usuário]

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
  partes. Como escrevo e confiro: `roteiros/01-zero-vira-zumbi/plano.md`.
  [minha escolha] O plano era o usuário ver a parte 1 antes das outras; com o
  pedido de terminar a história ("Agora vamos ficar em terminar essa história
  e criar outras") [usuário, 03/12/2026], vieram as partes 2 a 5. As 5 estão
  prontas desde 04/12/2026: 25:21 na velocidade da voz E e 4.232 palavras,
  sem nenhuma sequência de 6 palavras igual às transcrições do Custki e da MSA
  [medido]. No fim de cada parte, as "Notas da parte N" listam o que mudou em
  relação à história aprovada, como a professora no lugar do professor (parte
  2) e as frases do Custki que foram trocadas (parte 5). Espera a aprovação do
  usuário [proposta].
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
- **Começo novo do vídeo 01** ("Troque o começo. A foto de um zero é muito
  ruim. Faça uma perspectiva em primeira pessoa recebendo uma prova com 0.
  Logo ela sai correndo desesperada, gritando e vai se transformando em
  zumbi"). [usuário, 03/12/2026] A primeira linha virou duas no `roteiro.md`;
  no lugar do meteoro e do zumbi com o brócolis entram a prova com zero vista
  pelos olhos da aluna (cena 1A), o corredor vazio (1B), a aluna recortada
  correndo e virando zumbi (a folha da aluna) e o refeitório vazio (4B). O
  meteoro continua na história, mais adiante. Faltam dois efeitos sonoros:
  o grito e a caneta riscando.
- **Imagens do vídeo 01:** os prompts estão em
  `roteiros/01-zero-vira-zumbi/imagens.md` (os do gancho e, desde o primeiro
  minuto, os das cenas 11, 12 e 13).
  Eles seguem a história aprovada; onde as imagens do teste eram diferentes
  (a diretora, a pele dos zumbis), vale a história. Em 03/12/2026, foram
  refeitos com o cérebro: a linha do tema `escola` e o bloco de estilo
  inteiro; a faixa da festa sai sem texto (o nome entra na edição) [minha
  escolha]. No mesmo dia, o usuário gerou no ChatGPT todas as imagens do
  gancho e o Kromo zumbi, em duas levas. Estão em
  `roteiros/01-zero-vira-zumbi/imagens/`, com o nome da cena. Nenhuma tem
  texto, e todas estão no estilo; 4 dos 11 cenários saíram com as cores um
  pouco fracas (saturação de 0,35 a 0,39), e a edição corrige. Na segunda
  leva vieram a cena 1A e as cenas 3 e 7 refeitas, como eu tinha proposto:
  agora a diretora tem o coque alto e os óculos na ponta do nariz, e o zumbi
  atrasado está com a cabeça virada só até a metade. [observado e medido] A
  cena 5 veio com balões na grade, no lugar da faixa, e **ficam os balões**
  ("Ficam os balões") [usuário, 03/12/2026]; a faixa ficou guardada em
  `imagens/cena-05-faixa.png` (e as primeiras versões das cenas 3, 7 e 13, em
  `imagens/antigas/`, desde 04/12/2026). Na terceira leva, o usuário mandou as cenas
  11, 12 e 13, as do primeiro minuto ("Elas estão adequadas com a identidade
  visual?"). As três estão no estilo: nenhuma tem texto, a saturação vai de
  0,47 a 0,53, e a escola, o relógio e o meteoro são os mesmos nas cenas 11
  e 12 [medido e observado]. Na cena 13, as mães vieram com a pele amarela
  do Roblox clássico, e as crianças do fundo estão entrando na escola, e não
  saindo; proponho refazê-la no mesmo chat, com o pedido de conserto do
  `imagens.md` e a imagem da Duda anexada [proposta]. O usuário refez a cena
  13 no ChatGPT, e agora as mães têm a pele de tons variados, do bege-rosado
  ao marrom, e as crianças saem da escola, na direção do portão; a imagem
  continua no estilo, sem texto [observado e medido, 03/12/2026]. O portão da escola não
  é igual nas cenas 12 e 13, mas num corte rápido não se nota [minha
  leitura]. O primeiro minuto foi montado de novo com as três, no lugar das
  provisórias: a câmera continua na receita, e o brilho foi de 0,58 para
  0,62 (o Custki tem 0,64) [medido].
- **Vídeo teste do gancho com as imagens do ChatGPT** (03/12/2026):
  `producao/testes/2026-12-03-gancho-chatgpt/`, 36,6 s, com a voz 3 e a câmera
  aprovada. A aluna recortada corre pelo corredor vazio e vira zumbi no
  caminho. Mediu como o Custki "Cidade": soco de 2,9% (ele tem 3,0%), deriva
  de 1,94% por segundo (2,19%) e saturação média de 0,46 (0,43). O primeiro
  teste, com as imagens do OpenArt, tinha medido 0,27. [medido] Com a
  segunda leva, o plano 1 virou a prova com zero em primeira pessoa: a caneta
  escreve o zero no quadrado, e uma pausa de 0,5 s depois do "zero" deixa ele
  inteiro na tela por 0,3 s, antes da corrida. No vídeo da primeira leva, o
  corte vinha com o zero pela metade. [observado nos quadros; a pausa é
  escolha minha]
  Depois, o gancho foi montado de novo com a narração nova (a versão C, logo
  abaixo), sem a pausa depois do "zero": agora tem 42,7 s e 24 cortes por
  minuto (o Custki tem de 25 a 34), com a mesma câmera. [medido]
- **O "zero" cortado foi consertado** ("O som do zero saiu cortado, arrume")
  [usuário, 03/12/2026]. A pausa depois do "zero" caía dentro da vogal,
  porque a voz emendava "zero" com "vira". Agora a frase sai de um fôlego
  só, a caneta começa a escrever no "quem", e o `ferramentas/montar_teste.py`
  abre toda pausa no ponto mais quieto entre as palavras, com entrada e
  saída suaves, em todos os vídeos. [observado e medido]
- **O narrador mais expressivo** ("Deixe o narrador mais expressivo" e
  "Analise a narração do custki. Preciso da expressividade que aquele modelo
  possui") [usuário, 03/12/2026]. A narração do Custki foi medida no vídeo
  todo; dele, só os números. O que faz ela soar expressiva: 7 sílabas por
  segundo, quase sem pausas, volume parelho, frases que caem no fim (só 4%
  sobem), destaque pelo tom e não pelo grito, e pouca troca de voz nos
  personagens (uns 4 semitons). A nossa variava o tom quase igual, mas
  estava rápida demais (8,4 sílabas por segundo), com o volume desigual e
  27% das frases subindo no fim. [medido] A receita nova da voz: ritmo de
  7 sílabas por segundo e compressor no volume, no `montagem.json`
  [proposta; o compressor saiu depois, na voz tratada, logo abaixo]. Das 3
  versões novas, a C (modelo eleven_multilingual_v2, sem
  as marcas de emoção) foi para o gancho: é a mais parecida com o Custki
  nos números, mas ficou um pouco mais aguda e não sussurra nem grita
  [minha escolha; quem decide é o ouvido do usuário]. Tudo em
  `producao/testes/2026-12-03-narrador-expressivo/`, com a audição das 4
  versões (`audicao-narrador.mp4`).
- **A voz tratada** (o segundo teste do narrador): "Crie mais um teste",
  "Faça ele ser mais expressivos no início dos períodos. A expressividade
  das frases como um todo está bom", "Aumente um pouco o tempo de pausa
  entre períodos.", "Mantenha o número de palavras por minuto na mesmo
  padrão do custki" e, depois, "Ele está falando muito rápido e parece que a
  voz está um pouco distorcida. Faça o tratamento adequado nela" [usuário,
  03/12/2026]. A expressividade das frases fica [usuário; entendi que é a
  da C, a versão que está no gancho]. O que
  deixava a C rápida e distorcida: quase nenhuma pausa entre os períodos
  (0,09 s), a voz acelerada 10% pelo esticador e o compressor forte (o
  chiado subiu 5,2 dB) [medido]. O tratamento novo, sem compressor nem
  esticador: o começo de cada período sobe de tom (fica 2,6 semitons acima
  do tom do período; a C tinha 1,2, e o Custki, 1,9), 0,35 s de pausa entre
  os períodos e o volume igualado palavra por palavra (varia 3,2 dB, como no
  Custki) [proposta; medido]. As 237 palavras por minuto do Custki não cabem
  com pausas maiores e as nossas palavras, que são mais longas: a voz teria
  de falar pelo menos 9,2 sílabas por segundo, mais rápido que a C
  [calculado]. Por
  isso, duas versões: a D, na velocidade de fala do Custki (7 sílabas por
  segundo, 180 palavras por minuto), e a E, na velocidade em que a voz veio
  (6,3 sílabas por segundo, 165 palavras por minuto). Minha escolha era a D,
  mas **o usuário escolheu a E** ("Opção E") [usuário, 03/12/2026]: a voz
  fica na velocidade em que veio. A pausa de 0,35 s entre os períodos e o
  começo dos períodos mais alto ficam como estão na E (o usuário escolheu sem
  comentar os dois). O gancho ficou com 46,2 s na D e 50,4 s na E. Não gastou
  créditos: é a mesma gravação da C. Tudo em
  `producao/testes/2026-12-03-voz-tratada/`, com a audição
  (`audicao-voz-tratada.mp4`) e o gancho nas duas versões.
- **O usuário quer narrar o vídeo 01** ("Quero fazer a narração desse vídeo
  também. Crie um guia para me ajudar.") [usuário, 03/12/2026]. O guia de
  narração: `producao/voz/guia-de-narracao.md` e a página para o celular,
  com um cronômetro por bloco: https://claude.ai/artifact/LNaiRthGeSJYWbAkPFiZed
  (privada; o usuário muda isso no menu Compartilhar da página). O texto do
  guia sai do `roteiro.md` pelo `ferramentas/guia_narracao.py`. A gravação
  que o usuário mandou, passada para a voz 3 pelo Voice Changer, manteve o
  jeito de falar da gravação (o tempo de cada palavra, as palavras
  esticadas, a frase caindo no fim) com o timbre da voz 3 [medido].
  Proposta: gravar primeiro só o gancho e ouvir o mesmo trecho nos 3
  caminhos da voz final (parte 9) [proposta].
- **Teste de movimento** (o B' dos passos 6 e 7 do tutorial):
  `producao/testes/2026-12-03-movimento/`, o gancho com a voz 3, as curvas de
  animação e o desfoque de movimento, em três versões. O que ele mostrou está
  no LEIAME da pasta. [observado]
- **A medição da câmera foi corrigida** (03/12/2026). A primeira versão de
  `ferramentas/medir_movimento.py` media a câmera lenta com cerca de um quarto
  do valor certo; a v2 do teste seguiu esses números e saiu com a câmera mais
  parada que a v1. A ferramenta nova erra cerca de 1% num vídeo de calibração,
  e as 5 referências foram medidas de novo. [observado]
- **Receita da câmera corrigida** [usuário, 03/12/2026: viu a v3 do teste e
  disse que o soco em todo corte "Dá ritmo"]: aproxima 2% e anda
  0,6% da largura por segundo, com um soco de 2,5% em todo corte, como no
  Custki "Cidade" (no lugar de 0,6%, 1% e soco só nos acentos). A v3 do teste
  já usa essa receita e mediu como o Custki: soco de 2,9% (ele tem 3,0%) e
  deriva de 1,94% por segundo (ele tem 2,19%). Detalhes em
  `cerebro/biblioteca/movimento.md`, parte 3.
- **O primeiro minuto do vídeo 01** ("Crie o primeiro minuto de vídeo para eu
  ver") [usuário, 03/12/2026]: `producao/testes/2026-12-03-primeiro-minuto/`,
  62,6 s, com o gancho inteiro e as 4 primeiras linhas do bloco "O mundo em
  piadas", até "por via das dúvidas". A voz é a E. As 4 linhas novas foram
  gravadas à parte, com os mesmos ajustes e o fim do gancho como texto de
  antes, e emendam sem mudar a velocidade nem o tom (6,3 sílabas por segundo
  nas duas partes) [medido]; custaram 83 créditos. As 3 imagens dessas linhas
  ainda não existem (cenas 11, 12 e 13, com os prompts em `imagens.md`); no
  lugar delas, imagens do gancho, marcadas como provisórias. O trovão da linha
  "o dia mais perigoso do ano" é feito por código e cai na pausa logo depois
  da frase, com o clarão do relâmpago e o susto do Kromo [minha escolha]: em
  cima da fala, o estalo cobria as palavras [medido]. O minuto tem 20 cortes
  por minuto, abaixo dos 25 a 34 da regra (parte 9). [medido]
- **O som antes do "e louco por brócolis" saiu** ("No início do vídeo, na
  parte da fala 'e louco por brócolis', parece que tem algo antes do 'e' que
  não deveria estar ali. Retire") [usuário, 03/12/2026]. Era um respiro forte
  e um "hum-ãh" grave que a voz 3 fez na gravação, fora do texto. Procurando o
  mesmo defeito no minuto, apareceram mais dois no gancho, antes de "E
  naquela" e de "bem devagar", e os três saíram [medido]. Os trechos ficam em
  silêncio pelo `"silenciar"` do `montagem.json`, sem mexer no tempo das
  palavras; só o vão antes de "bem" ficou 0,04 s mais curto, e o minuto ficou
  com 62,5 s [medido]. A ferramenta nova `ferramentas/sons_fora_do_texto.py`
  acha esses sons numa gravação, para conferir antes de montar [minha
  escolha]. Não gastou créditos.
- **Ficou a versão do primeiro minuto com mais cortes** ("Fica a versão com
  mais cortes") [usuário, 03/12/2026], depois de comparar as duas versões que
  ele pediu ("Gere desse jeito para eu avaliar e comparar as duas versões").
  Nela, as 6 linhas que passavam de 4 s numa imagem só viram dois cortes cada,
  com outro enquadramento de uma imagem que o vídeo já tem ou outra expressão
  do Kromo: 26 cortes por minuto, dentro da regra, e a mediana de 2,4 s por
  corte (o Custki tem 2,3), com a mesma câmera e as mesmas cores [medido].
  Onde cortar cada linha e o que vai em cada metade é escolha minha. Ela
  agora é o `primeiro-minuto.mp4` e o `montagem.json` da pasta; a de antes
  ficou guardada como `primeiro-minuto-um-corte-por-linha.mp4`. O
  `montar_teste.py` ganhou o `"divide"`, que corta uma linha em dois numa
  palavra, sem mexer no som [minha escolha]. Daqui em diante, toda linha que
  passar de 4 s numa imagem só vira dois cortes (`cerebro/regras.md`, parte 3)
  [minha leitura da escolha].
- **O pan da câmera agora é medido na tela, em qualquer zoom.** A câmera
  andava 0,6% da largura da imagem por segundo, e não da tela. Por isso, nos
  cortes de perto ela parecia deslizar mais rápido: na versão com mais cortes,
  a mediana do pan foi de 0,74% para 0,84% por segundo, e a regra é 0,6%
  [medido]. Eu tinha proposto acertar isso se essa versão ficasse; com a
  escolha do usuário, `ferramentas/movimento.py` e o simulador da biblioteca
  visual passaram a dividir o pan pelo zoom. Montado de novo, o minuto mediu
  0,60%, e o Custki tem 0,61% [medido]. Detalhes no LEIAME do teste.
- **O vídeo modelo, depois da aprovação** (03/12/2026). O primeiro minuto foi
  montado de novo com o que o usuário pediu na mensagem da aprovação (parte
  3): a legenda como a do Custki, a profundidade nos planos com personagem
  recortado e o Kromo entrando acenando no plano da cidade, que antes não
  tinha ninguém [proposta; o usuário ainda não viu], mais a cena 13 refeita.
  A receita agora vem da base do canal (`cerebro/modelo/montagem-base.json`):
  montado por ela, o vídeo saiu idêntico, byte a byte, ao montado com a
  receita escrita no próprio `montagem.json` [medido]. Passou na conferência
  do padrão em todas as regras: 26 cortes por minuto, plano mediano de 2,4 s,
  soco de 2,9% em todo corte, deriva de 1,93% por segundo, saturação de 0,47,
  brilho de 0,62, volume de −14 LUFS, música 16 dB abaixo da voz e 167
  palavras por minuto [medido]. Só a meta de ação ficou abaixo: 7% dos planos
  com personagem se mexendo, e o Custki tem de 17% a 18%. Para chegar lá,
  faltam personagens recortados com poses de ação: as folhas de personagem
  do `imagens.md`, que o usuário gera no ChatGPT [proposta]. Detalhes no
  LEIAME do teste, "O vídeo modelo, depois da aprovação".
- **As folhas dos personagens do vídeo 01** (03/12/2026), para a ação e as
  expressões que o usuário pediu: 15 prompts, 3 folhas para cada um dos 5
  personagens que mais voltam (o Professor Vitório, o Seu Rimaldo, a Duda, a
  diretora Socorro e o Kauã), uma com 4 poses de ação e duas com 8
  expressões, todas com fundo transparente. Estão em
  `roteiros/01-zero-vira-zumbi/imagens.md`, "Folhas dos personagens (o resto
  do vídeo)" [proposta]. A aparência do Vitório, do Rimaldo e do Kauã é em
  parte da história e em parte escolha minha. O usuário gera no ChatGPT. A
  narração completa pede expressões e personagens que as folhas ainda não
  têm; a lista está em `docs/PROXIMA_SESSAO.md`, passo 6.

### Decisões de 04/12/2026 (respostas do usuário no começo da sessão)

- **O vídeo modelo montado de novo está aprovado** [usuário]: "está aprovado"
  (a legenda como a do Custki, a profundidade, o Kromo acenando e a cena 13
  refeita).
- **A narração inteira do vídeo 01 está aprovada** [usuário]: "narração
  aprovada" (`roteiros/01-zero-vira-zumbi/roteiro.md`, 5 partes, 25:21).
  Inclui a professora no lugar do professor na parte 2 ("3 - sim").
- **A voz do vídeo 01:** o usuário mandou um vídeo "com a voz que quero"
  (`producao/voz/escolha-da-voz-2026-12-04.mov`, 24,8 s). O áudio dele é
  idêntico aos primeiros 24,8 s do vídeo modelo (correlação 1,0) [medido]: é
  a voz 3 com o tratamento E. Então o caminho é a voz 3 lendo o texto, uns
  10.600 créditos [usuário]. Gerar ainda pede o ok do gasto.
- **A aparência dos personagens novos** (as descrições fixas de
  `roteiros/01-zero-vira-zumbi/imagens.md`) fica como está [usuário]: "pode
  manter".
- **O projeto do ChatGPT** com o pacote do cérebro já está montado [usuário]:
  "já".
- **O `CLAUDE.md` mais curto** fica assim: o `DECISOES.md` é consultado
  quando precisa, e o método B → C mora em `docs/metodo-b-para-c.md`
  [usuário]: "sim" e "sim".
- **As duas histórias do teste do cérebro** ainda não foram aprovadas e não
  entram no banco de ideias por enquanto [usuário]: "Ainda não aprovei".
- O usuário pediu os prompts para gerar as imagens do resto do vídeo 01
  [usuário].

- **Respostas da segunda mensagem de 04/12/2026** [usuário]:
  - os créditos da ElevenLabs gastos fora da sessão em 03/12 (modelo
    "eleven_v4") foram do usuário: "fui eu". Em 04/12/2026, a conta mostra o
    limite do mês em 241.000 créditos, com 84.986 usados [observado];
  - a rede do ambiente sem restrição: "fui" (o usuário mudou). Pediu a
    explicação da diferença; se fica assim, ainda vai responder;
  - "textura" é a textura dos materiais (madeira, tijolo, tecido); depois o
    usuário quer testar também um efeito na tela. O teste com o mesmo cenário
    liso e com textura está em `producao/testes/2026-12-04-textura/LEIAME.md`;
    trocar o bloco de estilo é [proposta] até o usuário escolher;
  - a regra da linguagem simples fica ("pode");
  - gerar a narração do vídeo 01 com a voz 3: "Pode". O gancho e as 4 linhas
    seguintes reaproveitam as gravações do vídeo modelo aprovado (o texto é
    igual, palavra por palavra) [minha escolha]; o resto foi gerado em 20
    blocos, com `ferramentas/narracao_blocos.py`, em
    `roteiros/01-zero-vira-zumbi/narracao/` (23.206 caracteres, uns 10.211
    créditos).

- **Respostas da terceira mensagem de 04/12/2026** [usuário]:
  - a rede do ambiente fica sem restrição ("A rede fica sem restrição");
  - o teste da textura fica para o próximo vídeo; o vídeo 01 continua liso;
  - a base da história 20 (a espiã) está aprovada. As perguntas do fim do
    arquivo ainda valem, menos a 3: com a 21 reservada, o disfarce fica na 20;
  - a base da história 21 (guarda-costas) fica reservada: "Quero outra
    história antes";
  - começar a produzir Shorts ("Vamos começar a produzir shorts"). O formato
    ainda é [proposta];
  - **terminar o vídeo 01 é a prioridade**;
  - **regra nova:** "Sempre confira se as imagens estão adequadas com a
    identidade visual e padrão. Sempre devolva as erradas para eu refazer".
    Toda imagem que chega é medida (tamanho, fundo transparente, cores) e
    olhada ao lado das imagens oficiais do personagem e das cenas que já
    existem; as erradas voltam para o usuário com o pedido de refazer pronto
    para colar no ChatGPT.
- **As 38 imagens dos lotes 1 e 2** chegaram e passaram na conferência
  [observado e medido em 04/12/2026]: 16 cenários (1672 x 941, no estilo, sem
  texto, sem pessoas), 17 folhas de personagem e 5 imagens do Kromo zumbi
  (fundo transparente, personagens iguais aos das cenas 3 e 8 e às imagens
  oficiais, as expressões e as poses que os prompts pedem). As 18 folhas em
  grade se dividem em 4 peças cada com o `ferramentas/avatar_pecas.py`, que
  ganhou os nomes delas. Nenhuma voltou para refazer.

- **Quarta mensagem (04/12/2026)** [usuário]:
  - **História 20, as respostas:** "O mistério é resolvido no fim" (quem é o
    Locutor só se sabe no fim); "O vilão é um aluno" (o Edinho do Som virou
    um aluno do 9º ano, o DJ do grêmio [minha escolha]); "Mantenha o duto"
    (7 cenários); "Atrás vai em letras maiúscula" ("A menina que senta ATRÁS
    de mim é uma ESPIÃ 🕵️‍♀️"). O disfarce fica na 20, porque a 21 está
    reservada. Tudo aplicado em `roteiros/20-menina-espia/historia.md`.
  - **Shorts, dois tipos:** "Crie shorts como trailer. Também crie shorts
    normais. Histórias em 1 minuto de vídeo". O trailer sai do gancho de um
    vídeo longo; o normal é uma história inteira em uns 60 s, com o Kromo
    narrando.
  - **O primeiro Short trailer** ficou pronto: "NÃO TIRE ZERO AQUI 😭", com
    50 s e o gancho do vídeo 01, em pé (`producao/shorts/01-nao-tire-zero-aqui/`).
    Passou no `conferir_padrao.py` [medido]. A receita vertical
    (`cerebro/modelo/montagem-short.json`) é [proposta], esperando a
    aprovação junto com o vídeo. Nela, o pan anda 0,0019 e não 0,006, porque o
    recorte em pé é 3,2 vezes mais estreito; assim o pan continua em 0,6% da
    largura da tela por segundo [medido: com 0,006 deu 1,9%, fora do alvo].
  - **O primeiro Short normal:** "O dia em que a diretora se apaixonou por
    mim". O Kromo compra uma poção do amor de um mercador suspeito da cidade
    para dar à crush. O amigo põe a poção na garrafa errada, a da diretora.
    A poção dura 12 h, e a diretora caça o Kromo pela escola. Quando ela o
    encurrala e vai beijá-lo, o efeito acaba. No fim, ele comenta que ela
    nunca mais foi a mesma com ele e sempre acha um motivo para chamá-lo à
    sala dela: será que o efeito continua? A base e a narração passam pela
    aprovação.

- **Quinta mensagem (04/12/2026)** [usuário]:
  - **O Short trailer 01 foi reprovado:** "O seu shorts teste não ficou bom.
    A imagem ficou distorcida." [observado: cada quadro era um pedaço
    estreito da imagem deitada (16:9), ampliado umas 3 vezes]. Cortar a
    imagem dos vídeos longos para o formato em pé está descartado.
  - **Regra nova:** "Cada shorts vai precisa das próprias imagens. Não
    reaproveite imagens". Todo Short tem as suas imagens, feitas em pé
    (9:16), e personagens próprios (só o Kromo se repete, com poses e
    expressões novas, geradas para o Short).
  - **Regra nova:** "O formato do shorts é diferente do formato do vídeo
    longo. Estude shorts como shorts e vídeo longo como vídeo longo. Shorts é
    mais dinâmico, menos tempo entre cenas, velocidade mais rápida, muito
    movimento e expressão". A receita e os alvos dos Shorts saem da medição
    de Shorts de referência, e não da receita do vídeo longo. O usuário vai
    pôr Shorts no Drive para isso.
  - **"Crie 3 shorts de histórias completas de um minuto. O primeiro será o
    da diretora se apaixonando."** O trailer fica para depois.
  - Os blocos de estilo das imagens em pé (`estilo-cena-short` e
    `estilo-cenario-short`, em `cerebro/prompt.md`) são iguais aos do vídeo
    longo, só com "Formato vertical 9:16" [minha escolha, para cumprir a
    regra das imagens próprias sem mudar o estilo].

- **Sexta mensagem (04/12/2026)** [usuário]:
  - Os prompts do S01 podem ir para o ChatGPT ("Pode"); a base e a narração
    do S02 e do S03 foram aprovadas ("aprovados"); as vozes dos Shorts ainda
    não serão gravadas ("Ainda não grave as vozes").
  - Pedido: "Eu preciso que a diretora tenha um corpo bonito. Corpo ampulheta
    feminino". Não aplicado [minha escolha]: a diretora do S01 persegue
    romanticamente um menino de 11 anos, e realçar o corpo dela nesse enredo,
    num canal infantil, sexualiza a cena. Proposta no lugar: um visual
    elegante (roupa e cabelo bonitos), com o corpo de blocos padrão.
  - Os prompts do S02 (22 imagens) e do S03 (22) foram escritos, em pé.
  - **As 55 imagens do lote 3** do vídeo 01 chegaram e passaram na
    conferência [medido e observado]: os tamanhos certos, o fundo
    transparente nas folhas e nos objetos, saturação de 0,23 a 0,93 (as
    folhas de papel são as mais claras), nenhum texto, peles de verdade e o
    Kromo igual às imagens oficiais. As 3 folhas novas foram cortadas pelo
    `avatar_pecas.py`, com os nomes das peças. Nenhuma voltou para refazer.
  - "Os exemplos de shorts já estão no Drive. Use todo o nosso passo a passo
    ... para fazer a desconstrução completa e análise de todos os elementos
    dos shorts": o método B → C, aplicado aos Shorts.
- **Sétima mensagem (04/12/2026)** [usuário]:
  - "Deixe a diretora elegante e bonita. O corpo ampulheta não ficaria
    sensual. Ajuda a representar a diferença entre a criança e o adulto. Se
    conseguir faça alteração no corpo. Se não conseguir, faça o visual que
    você mesmo sugeriu." Aplicado [minha escolha, dentro do que o usuário
    deixou]: a diferença de adulta para criança vem da altura (uma vez e meia
    a do Kromo), das pernas e dos braços longos e dos ombros de adulta, mais o
    visual elegante (coque brilhante, maquiagem leve, brincos de pérola,
    blazer bem cortado, saia lápis até o joelho, salto). As curvas não foram
    realçadas, porque ela persegue um menino de 11 anos nesse enredo.
  - "Faça shorts com 2 a 3 minutos de duração." Os 3 Shorts passam para
    2 a 3 min; as narrações de 1 min (a do S02 e a do S03 estavam aprovadas)
    serão reescritas e voltam para aprovação.
  - "O formato de estudo está bom. Vou conferir com os resultados gerados a
    partir dele": o C do #53 aprovado como formato; seguem o #62 e o #23.
- **Oitava mensagem (04/12/2026)** [usuário]:
  - "Aprovo os alvos do modelo de Shorts. Quero o máximo de movimento possível
    com o que temos." Os alvos foram para `cerebro/modelo/alvos-short.json` e
    a receita para `cerebro/modelo/montagem-short.json` (a de antes, do
    trailer descartado, foi trocada). O `conferir_padrao.py` usa os alvos dos
    Shorts sozinho quando o vídeo é em pé.
  - "Não se esqueça de analisar os gráficos de movimentos." [medido nos
    3.555 planos de 1 s ou mais dos 63 Shorts, tempo de cada plano de 0 a 1]:
    o zoom sobe 2,5% nos primeiros 10% do plano (o soco) e depois mais 2%
    até o fim, devagar e quase reto; o pan anda em linha quase reta, só um
    pouco mais devagar no começo e no fim; os personagens se mexem mais no
    primeiro terço do plano (a ação vem logo depois do corte) e ficam quase
    parados na última metade. Isso entrou na receita dos Shorts (soco,
    deriva) e vale para as nossas peças: a ação (entrar, pular, trocar de
    expressão) vai no começo de cada plano.
  - "Deixe em aberto a ideia de começar a usar o roblox studio e animar em
    3D." Fica na parte 9, em aberto.
  - "Termine o vídeo 1 do kromo e me mande para eu ver."
  - "Aprovo as 3 narrações": as narrações de 2 a 3 min do S01, do S02 e do
    S03. Próximo: os prompts das peças novas.

### Decisões de 05/12/2026 (respostas do usuário)

- **Vídeo 01** [usuário]: "Termine o vídeo 1 para eu analisar e te falar se
  gosto ou não". Ele ainda não deu opinião. Pediu também "Faça os ajustes":
  os 3 ajustes propostos (blocos 16 e 17 com mais cortes, os sons fora do
  texto e os efeitos mudos) e as peças que faltam ("3 - Gere o prompt": o
  lote 5).
- **A ordem** [usuário]: "Vão vir 2 shorts antes da história 21. O da
  diretora e o preso no armário com a crush". A ideia 31 ("preso no armário
  com a minha crush") vira **Short**, e não vídeo longo; a base longa de
  05/12 fica guardada como rascunho.
- **Os créditos da ElevenLabs gastos fora deste projeto** [usuário]: "Sei da
  onde foi". **O limite subiu** porque o usuário comprou créditos extras
  ("comprei extras").
- **O Short trailer** fica para depois [usuário]. Quando for feito, usa a
  identidade dos Shorts e imagens novas, em pé.
- **Retenção** [usuário]: "Analise os vídeos do Drive e desmembre frame a
  frame para entender as técnicas... como ele faz para manter a atenção,
  gerar curiosidade, manter o interesse e fazer o espectador ficar até o
  final do vídeo. Use essas informações sempre nos nossos vídeos." Vira parte
  do cérebro e do manual de produção.
- **Shorts** [usuário]: "Shorts tem que ser analisado como shorts. Crie uma
  identidade visual e de conteúdo separada das de vídeos longos."
- **Identidade** [usuário]: "Use sempre a identidade visual e identidade de
  conteúdo definida por nós ao longo desse projeto."
- **O manual de produção** [usuário]: o PDF "Bases_Criação_Canal_do_0.pdf"
  (os prompts 1A, 1B, 2A e 2B: Guia Visual, plano de edição, Manual de
  Roteiro e roteiro de cada vídeo), "Preencha com as informações que já temos
  e adicione no nosso manual de produção de vídeos". O PDF está em
  `docs/recebidos/`.

### O que foi feito com essas respostas (05/12/2026)

- **Retenção** [usuário pediu; regras observadas]: 5 vídeos longos (Custki
  "Cidade" e "Casar", MSA "Real face" e "Secret star", Tenkai "Tigre") e os
  Shorts do Custki analisados quadro a quadro (`analises/*/retencao.md`). A
  síntese virou `cerebro/retencao.md`, com a conferência de 10 perguntas de
  todo roteiro; a skill `cerebro-do-canal` passou a ler e conferir por ela.
  Nada da receita da montagem nem dos alvos mudou.
- **Identidade dos Shorts** [proposta]: `cerebro/shorts/identidade.md` (o
  mapa da tela em pé, o contador do Kromo, os tempos da história, título,
  fim sem pedido de inscrição, checklist). Espera o ok do usuário.
- **Short S04, "PRESO NO ARMÁRIO COM A CRUSH 🔒"** [proposta]: base e
  narração (603 palavras, uns 2:48) em `roteiros/s04-preso-no-armario/`, com
  5 perguntas no fim da base. A base longa da ideia 31 fica como rascunho.
- **Prompts do S01** (a diretora) [minha escolha]: 36 imagens em pé, só deste
  Short, em `roteiros/s01-diretora-apaixonada/imagens.md`.
- **Lote 5 do vídeo 01** [minha escolha]: 2 folhas (o Kromo pequeno e a
  bibliotecária) e a mosca, em `roteiros/01-zero-vira-zumbi/lote-5-imagens.md`.
- **Ajustes do vídeo 01** [minha escolha, dentro do "Faça os ajustes"]: os
  blocos 16 e 17 dividem linhas a partir de 4 palavras; 4 sons fora do texto
  confirmados no ouvido e pela transcrição foram silenciados (blocos 05, 07,
  10 e 14); 45 efeitos sonoros entraram por um catálogo
  (`producao/efeitos.json`), do Mixkit (licença gratuita do Mixkit),
  **provisórios** como a música, até o usuário decidir de onde vêm os
  efeitos. Ficaram mudos 6 sem som bom: a batida de funk, a impressora (e a
  engasgando), o xerox, o ronco de estômago e a freada.
- **Manual de produção** [usuário pediu]: `docs/manual-de-producao.md`, com
  os 4 prompts do PDF preenchidos, o Guia Visual e o Manual de Roteiro dos
  longos e dos Shorts e o caminho de cada vídeo.

### Respostas de 05/12/2026 (segunda rodada)

1. **Vídeo 01** [usuário]: "está ótimo". O vídeo de 26:52, com os ajustes,
   está aprovado. Faltam o lote 5 (o usuário gera) e 6 efeitos sonoros.
2. **A identidade dos Shorts** [usuário]: "mande o arquivo aqui em baixo. Não
   consigo ver". O arquivo foi mandado pelo chat; a resposta ainda não veio.
   Regra que sai daqui: tudo o que o usuário precisa ler ou ouvir vai pelo
   chat como arquivo.
3. **O Short S04** [usuário]: "Manda a base de narração para eu analisar
   também". A base e a narração foram mandadas pelo chat; esperando.
4. **Número de imagens** [usuário]: "Não. Sempre mande a quantidade de
   imagens que forem necessárias para mantermos nosso padrão criado". As 36
   do S01 ficam; nunca economizar imagens à custa do padrão.
5. **Efeitos do Mixkit** [usuário]: "Mande o arquivo para eu ouvir". Mandado
   `producao/efeitos/amostra/efeitos-do-video-01.mp3` (44 efeitos, um depois
   do outro; a lista com os tempos no `LEIAME.md` da pasta); esperando.
6. **Depois dos 2 Shorts** [usuário]: "A história da espiã", a história 20
   ("A menina que senta ATRÁS de mim é uma ESPIÃ 🕵️‍♀️", base aprovada).

### Respostas de 05/12/2026 (terceira rodada, começo da sessão seguinte)

1. **A identidade dos Shorts** [usuário]: "aprovo". `cerebro/shorts/identidade.md`
   deixa de ser proposta e vale para todo Short.
2. **O Short S04** [usuário]: "Aprovo. Preso no armário com a crush". A base
   e a narração estão aprovadas. Título: "PRESO NO ARMÁRIO COM A CRUSH 🔒".
   As outras 4 perguntas da base ficam como foram propostas, porque o
   usuário aprovou a base sem pedir mudança [minha leitura]: a crush é a
   Nina, a vizinha de muro; as mães não descobrem nada (o "Normal." no fim);
   a piadinha do banheiro fica; a trolagem são os mil balões na sala dos
   professores.
3. **Efeitos do Mixkit** [usuário]: "Sim." O Mixkit é a fonte dos efeitos
   sonoros do canal (licença gratuita do Mixkit), não mais provisória. Os 6
   efeitos mudos do vídeo 01 vêm de lá.
4. **O Kromo nos Shorts** [usuário]: "Use as imagens que já temos. O que
   precisa ser adaptado são as imagens da cena de forma que fiquem adaptadas
   para o uso nos shorts". O Kromo usa as imagens oficiais
   (`producao/avatar/oficial/`), sem folhas novas por Short. As imagens de
   cena de cada Short continuam próprias e feitas em pé (9:16).
5. **A rede do ambiente** [usuário]: "Sim. Pode". O ambiente fica "sem
   restrição", como está desde 04/12/2026.
6. **Os créditos da ElevenLabs** [usuário]: "Fui eu". Foi o usuário quem
   comprou os créditos extras (o limite subiu de 131.000 para 241.000).

### O que foi feito depois das respostas (05/12/2026)

- **Vídeo 01 em 1080p60 para postar** [usuário: "Gere o arquivo completo do
  vídeo 1 em na qualidade de 1080p60 para eu postar"]. O `montar_teste.py`
  ganhou `--qps` (quadros por segundo; padrão 30) e `--crf` (qualidade;
  padrão 20). A versão de postar usa `--qps 60 --crf 18`, montada a partir de
  `producao/testes/2026-12-03-primeiro-minuto/montagem-1080p60.json` (a
  abertura) e `producao/video-01/video-1080p60.json` (o vídeo). O tremor e o
  chiado de fita continuam mudando 30 vezes por segundo, como no vídeo
  aprovado. A receita (`montagem-base.json`) não mudou.
- **Os 6 efeitos que faltavam no vídeo 01** [usuário autorizou; escolha
  minha]: do Mixkit. Impressora, xerox e impressora engasgando: "Vintage dot
  printing" (1371); ronco de estômago: "Monster hungry belly sounds" (305).
  O Mixkit não tem batida de funk nem freada de carro: no lugar, arranhões de
  disco de DJ ("Vinyl forward and back fast scratch", 703, e "Vinyl stop fast
  scratch", 704). A amostra foi mandada ao usuário
  (`producao/efeitos/amostra/efeitos-novos-video-01.mp3`); se ele não gostar
  de algum, sai e os blocos 02, 04, 06, 10, 13, 16, 18 e 20 são montados de novo.
- **Shorts com imagens em pé de verdade** [usuário autorizou]:
  `"imagens_em_pe": true` na `cerebro/modelo/montagem-short.json`. A imagem
  de cena entra inteira; de 2:3 (o que o ChatGPT entrega) para 9:16 só saem
  uns 8% de cada lado, sem esticar. O trailer antigo
  (`producao/shorts/01-nao-tire-zero-aqui/`) ficou com `false`. Os vídeos
  longos não mudaram.

### A Nina nova (05/12/2026)

[usuário] "Troque a caracterização dessa personagem. Substitua a cor do
cabelo, deixe ela com cabelo liso, substitua a cor da pele, coloque sardas nas
bochechas dela e faça ela usar um boné vermelho para trás", com um avatar de
referência (`roteiros/s04-preso-no-armario/referencias/nina-nova-avatar-do-usuario.jpg`).
A primeira Nina gerada (cabelo crespo em dois coques, pele marrom-média) ficou
em `roteiros/s04-preso-no-armario/imagens/antigas/`. A nova: cabelo preto,
liso, até os ombros, com franja; boné vermelho liso virado para trás; pele
bege-clara; sardas nas bochechas e no nariz; a mesma roupa. Trocado nos 23
prompts em que ela aparece (`imagens.md`) e na `historia.md`; os 23 prompts
estão juntos em `roteiros/s04-preso-no-armario/nina-nova-prompts.md`. A mãe
da Nina ficou como estava (pele marrom-média, cabelo crespo) [minha escolha;
perguntar ao usuário].

### A Malu e a pop star (05/12/2026)

- [usuário] A Malu, filha do prefeito (história 21, guarda-costas): "quero que
  se pareça com a menina de cabelo branco, mas sem o boné". Nova descrição na
  `roteiros/21-guarda-costas/historia.md`: cabelo loiro-platinado quase branco,
  liso, até a cintura; pele clara bege-rosada, bochechas coradas; regata
  branca, calça larga preta com estrelas brancas, tênis brancos; sem boné.
  Referência em `roteiros/21-guarda-costas/referencias/`. O pai (o prefeito) e
  a avó (Vó Dita) continuam de pele negra: perguntar ao usuário se mudam.
- [usuário] Uma pop star ou celebridade para histórias futuras, a partir de
  uma imagem de referência: descrição fixa [proposta] em
  `cerebro/personagens/LEIAME.md` (a blusa cobre a barriga e ela tem uns 17
  anos, para o público infantil) [minha escolha].

### As imagens dos Shorts que chegaram (05/12/2026)

- O usuário mandou 90 imagens em 6 levas (algumas repetidas) e pediu: "Não
  use as imagens referentes a caracterização antiga da nina" [usuário].
- Conferidas uma por uma (tamanho, fundo transparente, cores, recorte e o
  pedido de cada prompt) [medido e observado]: **S01, 25 de 29**; **S04, 30
  de 50**. Todas no estilo, pele de gente de verdade, nenhuma com letras.
- As 8 folhas da Nina antiga (cabelo crespo de coques) foram para
  `roteiros/s04-preso-no-armario/imagens/antigas/` e não se usam. O caderno
  aberto da folha 29 desenha a Nina antiga: ganhou o prompt 29b, para gerar
  depois da Nina nova [minha escolha].
- A garrafinha da diretora veio com a maçã ao lado, não colada: serve
  [minha escolha]. A mãe da Nina veio de cabelo crespo: espera a resposta
  do usuário.
- `avatar_pecas.py`: numa folha 2x2, corações, notas e balões soltos agora
  ficam com o desenho do seu quarto (antes o recorte parava) [minha escolha].
- O chat aceita arquivos de até 400 MB: o vídeo 01 cheio foi em 4 partes
  e a versão compactada foi refeita a 1800 kbps [observado; pedido do
  usuário: "Envie a versão compactada e também separe o arquivo"].
- Segunda rodada (6 zips): o S01 ficou completo, 29 de 29; o S04 tem 47
  de 50 (as 8 folhas da Nina nova e 16 cenas novas conferidas e boas;
  9 folhas novas na lista `FOLHAS`, 36 peças) [medido e observado].
- **A mãe da Nina muda** para combinar com a Nina nova [usuário: "A mãe da
  Nina também muda"]: pele bege-clara com sardas, cabelo preto liso com
  franja, rabo de cavalo baixo com lenço vermelho, brincos de bolinha
  dourados, blusa laranja, jeans e sandálias vermelhas [minha escolha no
  detalhe]. A mãe do Kromo fica igual. As folhas 11 e 12 e a cena 50
  voltam para gerar de novo; as antigas ficaram em `imagens/antigas/`.
- As 4 que faltavam chegaram e estão boas: **S04 completo** (50 imagens e o
  caderno 29b) [observado].
- **O grito da aluna no começo do vídeo 01 trocou** [usuário: "Está
  parecendo o grito de um rato. Use o grito de uma menina de
  aproximadamente 10 anos. Não tão fino e agudo"]. O antigo ("Cartoon panic
  squeak", uns 1650 Hz) saiu; entrou o "Ah woman exclamation of pain" do
  Mixkit (id 2205), subido 4 semitons para soar como menina: uns 600 Hz
  [medido; minha escolha: o Mixkit não tem grito de criança sozinha]. O
  catálogo de efeitos ganhou o campo `semitons`. O vídeo 01 cheio, as 4
  partes e a versão compactada foram refeitos com o grito novo.

### As 50 referências visuais para o ChatGPT (05/12/2026)

- O usuário pediu "um arquivo com as 50 referências visuais mais importantes
  do canal", para fixar na conversa do ChatGPT [usuário]. O arquivo é
  `cerebro/chatgpt/referencias-visuais-do-canal.pdf` (51 páginas).
  - Página 1: as regras de estilo.
  - Páginas 2 a 51: uma imagem aprovada por página (10 do Kromo, 10 pessoas,
    12 cenários, 13 cenas e 5 objetos), com o que copiar, as cores medidas e
    a saturação.
- Ele é gerado por `ferramentas/referencias_visuais.py`, a partir de
  `cerebro/chatgpt/referencias-visuais.json` (detalhes em
  `cerebro/chatgpt/LEIAME.md`).

### O canal no YouTube e a postagem automática (05/12/2026)

- **O canal existe:** Kromoverso, https://youtube.com/@kromoverso. O usuário
  criou a conta no Google Cloud e pediu o tutorial [usuário]. O usuário está
  criando **vários canais** [usuário].
- **Não é "conteúdo para crianças"**, igual ao Custki [usuário: "Use a mesma
  classificação do canal do cutski"]. O Custki tem comentários ligados em
  todos os vídeos (289, 262, 220, 214 comentários nos que abriram), por isso
  não é "para crianças" [observado].
- **Pequenos ajustes no YouTube Studio quem faz é o usuário** [usuário: "Eu
  mesmo mudo essas pequenas coisas no yt studio"]: a tela final, fixar o
  comentário, o vídeo relacionado do Short, o "Testar e comparar" e a
  configuração do canal.
- **Um projeto do Google Cloud serve para todos os canais**, com uma
  autorização (refresh token) por canal. A cota é do projeto: 100 envios de
  vídeo por dia, mais 10.000 unidades [fonte oficial; a frase "um projeto,
  vários canais" é prática, sem texto oficial].
- **Tutorial:** `docs/postagem/tutorial-google-cloud.md` [minha escolha]:
  - cliente "Web application" com o OAuth Playground (sem precisar de Python
    no computador do usuário);
  - app "External" publicado em "In production" (em "Testing" a autorização
    vence em 7 dias);
  - as chaves vão como variáveis do ambiente (`YT_CLIENT_ID`,
    `YT_CLIENT_SECRET`, `YT_TOKEN_KROMOVERSO`), colocadas pelo próprio
    usuário, nunca no chat nem no repositório.
- **Desde 02/11/2026**, projeto sem auditoria já sobe vídeo público ou
  agendado [fonte oficial].
- **Instrução de postagem:** `cerebro/postagem.md` [usuário: "Aplique sempre
  ao postar os vídeos"; "As que tiverem resultado positivo use e salve como
  instrução para realizar sempre"]. A pesquisa com as fontes:
  `referencias/postagem-pesquisa-2026-12-05.md`.
- **"Não listado 30 min e depois público": não ajuda** (FAQ do YouTube; Rene
  Ritchie, nov/2025). No lugar: privado com agendamento, 2 horas ou mais antes
  da hora [fonte].
- **Horários [usuário: aprovados em 05/12/2026]:**
  - longos terça 17h, quinta 17h e domingo 10h;
  - Shorts segunda, quarta e sexta 18h;
  - nas férias, os longos às 14h.

  Base: os 10 canais brasileiros do nicho postam os longos das 16h às 18h
  (39 de 81) e os Shorts às 18h [medido em
  `referencias/dados/horarios-de-postagem-2026-12-05.txt`], mais a vidIQ e a
  Buffer.
- **Padrão de thumbnail [proposta]:** `cerebro/thumbnail.md`.
  - O Kromo sempre à esquerda, grande, com emoção forte; à direita o conflito
    e um objeto.
  - De 0 a 3 palavras, postas na edição.
  - 3 versões por longo, para o "Testar e comparar".
  - O prompt da thumbnail do vídeo 01 está pronto no mesmo arquivo.
- **Sem "Roblox" no título [usuário: aprovado em 05/12/2026]:** a marca Roblox não deixa sugerir que
  ela apoia o canal, e o vídeo não é gravado no Roblox.
- **Achado [observado]:** o Custki publica títulos e thumbnails em português
  para o Brasil.

### Respostas do "A confirmar" (05/12/2026, sessão seguinte)

- [usuário] **Horários aprovados:** longos terça 17h, quinta 17h e domingo
  10h; Shorts segunda, quarta e sexta 18h; nas férias (de 20/12 ao começo de
  fevereiro), os longos às 14h.
- **Padrão de thumbnail e o prompt da thumbnail do vídeo 01:** a resposta veio
  em branco; continua [proposta] e foi perguntado de novo.
- [usuário] **Sem "Roblox" no título** (só "estilo Roblox" na descrição):
  aprovado.
- [usuário] **Título do vídeo 01:** "Proponha ideias" (o de 39 caracteres fica
  abaixo dos 45 a 60 da regra). 4 opções propostas no chat [proposta]:
  1. "Nesta cidade, quem tira ZERO vira ZUMBI. Eu tirei 🧟" (51)
  2. "Nesta cidade, quem tira ZERO vira ZUMBI... e 112 tiraram" (56)
  3. "Vendi um gabarito FALSO e a escola inteira virou ZUMBI" (54)
  4. "Tirei ZERO e virei ZUMBI. Só a CDF da sala pode me salvar" (57)
- [usuário] **O grito novo** (menina, Mixkit 2205, +4 semitons): "ficou bom".
- [usuário] **As 4 partes do vídeo 01 com o grito novo:** não precisa mandar.
- [usuário] **Vídeo 01: "Não posta ainda".** Espera (o lote 5 e o resto da
  postagem).
- [usuário] **Os canais novos ficam todos na mesma conta Google** (a mesma do
  Google Cloud). Basta uma autorização por canal pelo OAuth Playground,
  escolhendo o canal na tela.
- [usuário] **A mãe nova da Nina** (rabo de cavalo, lenço vermelho, sandálias
  vermelhas): aprovada.
- [usuário] **História 20:** pode aumentar as falas na narração (estão em 39%;
  o padrão pede de 45% a 60%).
- [usuário] **História 21:** o prefeito Leopoldo e a Vó Dita **não** mudam por
  causa da Malu.
- [usuário] **O nome da pop star: "Neon".** (Confirmado depois: só "Neon".)
- [usuário] **Os 6 efeitos novos do vídeo 01:** aprovados.
- [usuário] **ElevenLabs:** os créditos não são divididos por canal: "O uso é
  livre". As gravações "eleven_v4" de outro projeto deixam de ser assunto.
- **S04:** [usuário] a Nina como crush, sim; as mães que não descobrem, sim.
  A piada do banheiro e os balões o usuário ainda não tinha visto: o texto da
  narração (1:25 a 1:30, 0:29 a 0:39 e 2:15 a 2:26) e as 4 imagens dos balões
  foram mandados pelo chat; esperam a resposta.
- No Google Cloud, o projeto foi criado como "Postagem-Canais", ID
  `postagem-canais-516815`, na organização "arthur77atendimento-org" (que veio
  com a conta) [observado na foto do usuário]. O aviso de pré-pagamento do
  teste gratuito pode ser ignorado: a API do YouTube não cobra [minha
  orientação].
- [usuário] **A namorada do Kromo**, para vídeos futuros: parecida com o
  avatar que o usuário mandou, com uma roupa fofa que cubra a barriga e as
  pernas. Descrição e prompts [proposta] em
  `cerebro/personagens/namorada-prompts.md`; referência em
  `cerebro/personagens/referencias/namorada-referencia-do-usuario.jpg`.
  Perguntados: o nome, se ela fica fixa entre as histórias e se o namoro é
  de leve, sem beijo.
- [usuário] O repositório SPOPFDS (atividades da faculdade) veio ligado à
  sessão por engano: não se mexe nele. As sessões do canal devem começar no
  Canal-Historias-Roblox.

### Título do vídeo 01 (05/12/2026, sessão "Canal Kromo 05")

- [usuário] **Os 3 títulos do teste do vídeo 01**, escritos pelo usuário (no
  lugar das 7 opções propostas), para o "Testar e comparar" do YouTube Studio:
  1. "VIREI ZUMBI??! Nesta cidade, quem tira ZERO se transforma!🧟 | Animação Roblox" (77 caracteres)
  2. "NUNCA tire ZERO aqui! Quem tira ZERO vira ZUMBI🧟 | Animação Roblox" (66)
  3. "Nessa cidade quem tira ZERO vira ZUMBI e eu sou o PIOR ALUNO da escola 🧟 | animação roblox" (90)
- Os 3 vão contra duas regras de `cerebro/postagem.md` (parte 3): "sem Roblox
  no título" (aprovada em 05/12/2026) e "de 45 a 60 caracteres". Perguntado ao
  usuário se a regra muda para todos os vídeos ou só para este teste; até a
  resposta, `cerebro/postagem.md` fica como está [minha escolha].
- [observado] Teste da API do YouTube: as 3 variáveis existem e o token é
  trocado sem erro, mas o `channels.list` dá 403: a "YouTube Data API v3" não
  está ligada no projeto do cliente (número 812398757668). O token do
  Kromoverso veio sem o escopo `yt-analytics.readonly`. Pedido ao usuário:
  ligar a API e, se quiser as estatísticas, gerar o token de novo.

### Respostas de 05/12/2026 (sessão "Canal Kromo 05", segunda rodada)

- [usuário] **A namorada do Kromo se chama Viollet.** Aparece só em algumas
  histórias; o namoro é de leve, sem beijo; o cabelo loiro-mel está ok.
- [usuário] **O plano do teste A/B das thumbnails:** aprovado.
- [usuário] **A prova fica com "F":** "O 0 das imagens estava saindo
  parecendo a letra 'o'. Deixa no F mesmo." Os prompts v2 pedem o "F"
  vermelho num círculo, sem contas; a edição não põe "0".
- [usuário] **Os prompts v2** (mandados pelo chat, já com o "F") e **a regra
  das thumbs** (render de cinema e olhos do Kromo maiores, só nas thumbs):
  aprovados.
- [usuário] **O canal** já foi verificado pelo celular e marcado "Não é para
  crianças".
- **O app do Google "Em produção":** a resposta veio cortada ("ficou l");
  perguntado de novo.
- [usuário] "Vamos arrumar as pendências do Google Cloud agora."

### Postagem automática e o teste dos títulos (05/12/2026, sessão "Canal Kromo 05")

- [usuário] **Teste dos títulos:** "Vamos testar. Use títulos com o roblox e
  maiores de 90 caracteres. Após o resultado dos vídeos analise o desempenho e
  salve como padrão do nosso conteúdo aquele que performar melhor." A regra
  "sem Roblox, de 45 a 60" fica suspensa e guardada para a comparação
  (`cerebro/postagem.md`, parte 3). O limite do YouTube é 100 caracteres.
- [usuário] "Alterações feitas no ambiente": os 5 tokens foram gerados de novo
  e têm os 3 escopos [medido]. A YouTube Analytics API ainda dá 403 (não
  ligada no projeto 812398757668) [medido].
- [usuário] "Vamos preparar para postar sozinho e automação de conteúdo."
  Feito: `ferramentas/youtube.py`, `postar_youtube.py` e
  `desempenho_youtube.py`, com 10 testes sem rede (155 no total); o pacote do
  vídeo 01 (`roteiros/01-zero-vira-zumbi/postagem.json`) e a thumb-3 em JPG
  1280x720 (304 KB). **Pacote aprovado** ("Aprovado o pacote de postagem",
  05/12/2026) [usuário]: `"aprovado": true`. O envio ainda espera o vídeo
  montado de novo e o ok para postar ("Não posta ainda" continua).
- [usuário] Ligou a YouTube Analytics API no projeto `postagem-canais-516815`
  (foto: `docs/postagem/fotos/2026-12-05-youtube-analytics-api-ativada.jpg`).
  O `reports` do Kromoverso respondeu 200 [medido]. Google Cloud completo.
- [usuário] **Conferência semanal automática do desempenho dos canais:**
  "Ok". Tarefa agendada "Desempenho semanal dos canais do YouTube"
  (`trig_0176RFxxUg7uN1mEso7Ah58D`), toda segunda às 7h47 de Brasília, numa
  sessão nova, com aviso no celular; só lê. Ela não tem conectores (não
  precisa: usa as variáveis do ambiente).
- [usuário] **O pacote de postagem pronto para cada Short e cada longo,
  depois do vídeo 01:** "Ok" (`cerebro/postagem.md`, parte 8).
- [observado] O vídeo 01 em 1080p60 não está nesta máquina (a máquina da
  nuvem foi trocada; o arquivo fica fora do git). Para postar, montar de novo
  (umas 2 a 3 h) ou o usuário manda o arquivo.

### Respostas do "A confirmar" (10/12/2026, sessão "Canal Kromo 08")

1. [usuário] **Identidades visuais separadas:** "crie identidade visuais separadas. A
   identidade dos primeiros shorts do vídeo do Kromo é um. Essa do modelo 3D é outra.
   Analise cada ponto e separe de acordo com cada identidade visual." Feito: a 3D ganhou o
   nome **Blocos em Cena** [minha escolha do nome] e a tabela "Cada ponto, em qual
   identidade visual" em `cerebro/identidades.md`. Na Blocos Vivos em pé: alvo do pan de
   **1 a 8%** (`alvos-short.json`) e receita com `deriva_pan` 0,0055, `ppm` 180 e
   `fator_maximo` 1,4 (`montagem-short.json`) [minha leitura da resposta: o pan aprovado é
   o das imagens paradas; o 1 a 2,5% do Custki fica para o 3D, onde a câmera anda dentro
   da cena]. Os 159 testes passaram depois da mudança [medido].
2. [usuário] **No máximo 2 desenhos por folha** nos Shorts: "2 está bom".
3. [usuário] **Títulos dos Shorts:** "Pode": os próximos testam 3 a 6 palavras em
   maiúsculas, sem "| Animação Roblox" (`cerebro/postagem.md`, parte 3).
4. [usuário] **Uma sessão por vez** neste repositório: "Pode".
5. [usuário] **Teste 3D:** "Para por enquanto"; "deixe o 3D parado por enquanto". A fila
   volta a ser a da Blocos Vivos (história 20, Shorts S02 e S03).
6. [usuário] **YouTube Studio:** "sim": o teste A/B, os comentários fixados, a tela final e
   o vídeo relacionado já foram feitos nos 3 vídeos.
7. [usuário] **Vídeo 01 com 1 visualização:** "Não tem nenhuma restrição ou erro. Será que
   por você ter subido o vídeo o algoritmo acha que é conteúdo em massa de IA?" Resposta
   [proposta]: enviar pela API não marca o vídeo (o YouTube trata igual ao envio pelo
   Studio); a regra de "conteúdo inautêntico" (repetitivo, feito em massa) vale para a
   monetização, e o canal ainda não é monetizado. O mais provável: canal novo, longo sem
   público próprio, e quem viu os Shorts não foi para o longo. Para saber, olhar as
   impressões e a taxa de cliques (Studio, Alcance) e as origens do tráfego (dá para eu
   puxar pela API de estatísticas).
8. [usuário] **Computador:** "quero sim. Está muito caro na Pichau. 8800 já é o valor do
   pix": o Juno IX é R$ 8.806,82 no PIX (`docs/computador-para-3d.md`).
9. [usuário] **Sketchfab:** "Sim, vou criar uma conta" (a chave vai no ambiente, nunca no
   chat). **Máquina com placa de vídeo na nuvem: não** ("Não quero").
10. [usuário] **O 3D fica parado** por enquanto (vem depois da história 20).
11. [usuário] **Se o 3D voltar, vai pelo Roblox Studio** ("vamos pelo Roblox studio"), no
    computador do usuário.

## 9. O que falta decidir

| O quê | Quem decide | Detalhes em |
|---|---|---|
| A postagem: aprovar o padrão de thumbnail e escolher o título do vídeo 01 (os horários e o "sem Roblox no título" foram aprovados em 05/12/2026); seguir o tutorial do Google Cloud e pôr as 3 variáveis no ambiente; gerar a thumbnail do vídeo 01 | usuário | `cerebro/postagem.md`, `cerebro/thumbnail.md`, `docs/postagem/tutorial-google-cloud.md` |
| A narração da história 20 (a espiã), que vem depois dos 2 Shorts (05/12/2026): escrever e aprovar | usuário aprova | `roteiros/20-menina-espia/` |
| Gerar as 15 folhas de personagem do vídeo 01 (a aparência foi aprovada em 04/12/2026) e as imagens do resto do vídeo | usuário gera no ChatGPT | `roteiros/01-zero-vira-zumbi/imagens.md` |
| As duas histórias do teste do cérebro (o fantasma no banheiro e "E se a Terra parasse de girar por 1 segundo?"): entram no banco de ideias? Em 04/12/2026: "Ainda não aprovei" | usuário | `cerebro/testes/rodada-2-resposta.md` |
| O tamanho do gancho do vídeo 01: com a voz E, que fala mais devagar e para entre os períodos, ele foi de 37 s para 50,4 s; o do Custki tem uns 30 (proposta: tirar as linhas 8 e 11 e encurtar algumas das pausas de suspense) | usuário | `producao/testes/2026-12-03-gancho/LEIAME.md` e `producao/testes/2026-12-03-voz-tratada/LEIAME.md` |
| Os Shorts de história (2 a 3 min): as imagens do S01 e do S04 estão completas; falta o `montagem.json` de cada um; os prompts do S02 e do S03 esperam a vez | usuário gera no ChatGPT | `roteiros/s0*/imagens.md` |
| O lote 5 do vídeo 01 (2 folhas e a mosca) | usuário gera no ChatGPT | `roteiros/01-zero-vira-zumbi/lote-5-imagens.md` |
| Animar em 3D (identidade Blocos em Cena): parada desde 10/12/2026; se voltar, pelo Roblox Studio | usuário | `roteiros/s01-*`, `s02-*`, `s03-*` |
| Se quiser mudar algo na voz E, que o usuário escolheu: a pausa de 0,35 s entre os períodos e o começo dos períodos mais alto ficaram como estavam, porque a escolha veio sem comentário sobre eles | usuário | `producao/testes/2026-12-03-voz-tratada/LEIAME.md` e `cerebro/regras.md`, parte 4 |
| A voz dos próximos vídeos (no vídeo 01, a voz 3 lendo o texto, gerada em 04/12/2026) | usuário | `producao/voz.md` |
| Aprovar o cérebro: as regras fixas, os 9 temas e a linha de cada um (a noite de apoio entrou depois do teste; a regra da pele das pessoas, em 03/12/2026) | usuário | `cerebro/LEIAME.md` |
| De onde vem a música (hoje, provisória: Kevin MacLeod). Os efeitos do Mixkit foram aprovados em 05/12/2026; faltam 6 efeitos do vídeo 01 | usuário | `producao/som.md` e `producao/efeitos.json` |
| Como diminuir o número de imagens por vídeo, agora que o usuário gera as imagens com os meus prompts (no gancho, 8 imagens deram 16 cortes). Proposta: o personagem recortado por cima do cenário vazio, com as peças da biblioteca, como no tutorial: um cenário e uma folha de personagem servem para muitos planos. No teste com as imagens do ChatGPT, funcionou com a aluna: 3 imagens deram a corrida, a transformação e a caminhada. A comparação com o Custki mostra que é o mais urgente: no ritmo do primeiro minuto (uns 2 cortes por imagem), um vídeo de 25 min pediria umas 350 imagens; o alvo é uns 8 cortes por imagem, umas 80 imagens por vídeo | usuário | `cerebro/biblioteca/estilo.md`, parte 1, e `referencias/custki-e-nossa-producao.md`, parte 4 |
| As propostas da comparação com o Custki que ainda não entraram: inserções novas na edição (celular, TV "URGENTE", câmera de segurança, confete) e o ritmo de cortes ao longo do vídeo. Os ângulos, a profundidade, a ação e a legenda o usuário pediu em 03/12/2026 e já entraram (parte 3) | usuário | `referencias/custki-e-nossa-producao.md`, parte 4 |
| Pôr as imagens novas na referência 04 do ChatGPT (os lugares e as pessoas do fundo), no lugar das antigas (proposta: sim; as cenas 11, 12 e 13, a 13 já refeita, com as mães de pele variada) | usuário | `cerebro/biblioteca/LEIAME.md` |
| A textura dos materiais: teste no próximo vídeo (o vídeo 01 fica liso); depois, o efeito na tela | usuário | `producao/testes/2026-12-04-textura/LEIAME.md` |
| Versão para thumbnail do avatar (pedido 5) | usuário gera no ChatGPT | `producao/avatar/prompts-chatgpt.md` |
| As 14 expressões novas do Kromo, para os temas novos (pedidos A1 a A4) | usuário gera no ChatGPT | `cerebro/chatgpt/pedidos.md` |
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
- 03/12/2026: a voz 3 é a voz do narrador. O método do tutorial de animação
  da LABS virou o padrão (skill `recriar-animacao`); os 5 vídeos de
  referência foram medidos quadro a quadro, e o motor de movimento ganhou as
  curvas e o desfoque de movimento. Começo novo do vídeo 01: a prova com zero
  em primeira pessoa e a aluna virando zumbi.
- 03/12/2026: o cérebro do canal (`cerebro/`), a pedido do usuário, para
  qualquer ideia sair no mesmo estilo, com a biblioteca visual publicada, o
  pacote do ChatGPT, a skill `cerebro-do-canal` e o teste com duas ideias de
  temas opostos. Os prompts do vídeo 01 foram refeitos com ele.
- 03/12/2026: o teste do cérebro com as ideias de terror e de curiosidade
  passou (6 de 6 prompts no padrão); entrou o tema de apoio `noite`
  [proposta]. A medição da câmera foi corrigida e as 5 referências, medidas de
  novo; a receita da câmera foi refeita e testada na v3 do teste de
  movimento, que mediu como o Custki.
- 03/12/2026: o usuário viu a v3 e aprovou o soco em todo corte ("Dá
  ritmo"): a receita da câmera vale para os vídeos. Pediu os prompts das
  imagens para gerar no ChatGPT.
- 03/12/2026: o usuário perguntou se as imagens podem ser feitas por código.
  A API da OpenAI continua sem saldo. O teste de render 3D por código (o
  Kromo, o Kromo zumbi e a cena 1B) funcionou: o cenário ficou no estilo, o
  Kromo ficou abaixo do ChatGPT. Esperando o usuário escolher o caminho.
- 03/12/2026: o usuário viu o Kromo zumbi feito por código e descartou as
  imagens por código ("Se gerar imagens por código ficar assim como resultado
  final, esqueça e descarte a ideia"), cenários incluídos. Continuam dois
  caminhos: o usuário gera no ChatGPT, ou eu gero pela API da OpenAI, se ele
  puser saldo.
- 03/12/2026: o usuário escolheu gerar as imagens no ChatGPT ("Vou gerar pelo
  chat gpt"). A API da OpenAI fica parada.
- 03/12/2026: a pedido do usuário ("Mande um arquivo com imagens feitas que
  você já tem de cenários e outros personagens. O objetivo é ele não mandar
  resultados que fiquem fora do desejado"), a imagem 04 do pacote do ChatGPT
  (`cerebro/chatgpt/referencias/04-cenarios-e-figurantes.jpg`): as 5 imagens
  dos testes que estão no estilo, com as cores reforçadas até a saturação do
  canal. As outras ficaram de fora (texto, céu cinzento, rosto realista, a
  diretora sem o coque, a sala escura, o meteoro). As instruções do ChatGPT
  ganharam a lista do que já deu errado.
- 03/12/2026: chegaram as 14 imagens que o usuário gerou no ChatGPT: as do
  gancho do vídeo 01, menos a cena 1A, e a versão zumbi do Kromo. Conferidas
  e salvas no repositório; o gancho foi montado de novo com elas
  (`producao/testes/2026-12-03-gancho-chatgpt/`), e a biblioteca do canal
  ganhou o Kromo zumbi, a aluna, a Duda, a diretora e os cenários novos.
  Esperando o usuário: a cena 1A, a decisão sobre a diretora da cena 3 e, se
  quiser, a cena 7.
- 03/12/2026: chegou a segunda leva de imagens do ChatGPT (um zip com 12): a
  cena 1A, as cenas 3 e 7 refeitas (a diretora com o coque; o zumbi atrasado
  com a cabeça virada só até a metade) e a cena 5 com balões no lugar da
  faixa. O gancho foi montado de novo com elas e medido, com uma pausa
  depois do "zero" para o zero ficar na tela; a biblioteca ganhou a prova em
  primeira pessoa, a professora e a festa com balões.
- 03/12/2026: o "zero" cortado foi consertado. A narração do Custki foi
  medida (só os números), e a voz ganhou uma receita nova, parecida com a
  dele [proposta]: 7 sílabas por segundo, compressor, frases caindo no fim.
  Das 3 versões novas do narrador, a C foi para o gancho [minha escolha], que
  ficou com 42,7 s. Ficam os balões na cena 5 [usuário]. O usuário quer
  narrar o vídeo 01 [usuário]: o guia de narração foi feito, em arquivo e
  como página. A gravação do usuário passada para a voz 3 manteve o jeito de
  falar da gravação. Gasto: 1.205 créditos da ElevenLabs.
- 03/12/2026: o usuário aprovou a expressividade das frases do narrador
  (entendi que é a da C, a do gancho) e pediu o
  começo dos períodos mais expressivo, um pouco mais de pausa entre eles, as
  palavras por minuto do Custki e a voz sem pressa nem distorção [usuário].
  A voz tratada (D e E) saiu da mesma gravação, sem compressor nem
  esticador; as 237 palavras por minuto do Custki não cabem com pausas
  maiores no nosso texto. Esperando o usuário escolher entre a D e a E.
  Gasto: nenhum crédito.
- 03/12/2026: o usuário escolheu a voz E ("Opção E") e deixou pôr a
  praat-parselmouth no ambiente da nuvem ("Pode colocar em ambiente de
  nuvem"); o script do ambiente passou a instalar também a soundfile, a scipy,
  a librosa e a opencv. A pedido do usuário, o primeiro minuto do vídeo 01 foi
  montado com a voz E, o trovão e o clarão do relâmpago; faltam as 3 imagens
  das linhas novas, e o minuto ficou com menos cortes que a regra pede.
  Gasto: 83 créditos da ElevenLabs.
- 03/12/2026: a pedido do usuário ("Retire"), saiu o som fora do texto que
  a voz fez antes do "e louco por brócolis", e mais dois iguais no gancho; a
  ferramenta nova `sons_fora_do_texto.py` acha esses sons. O primeiro minuto
  ganhou a versão com mais cortes (26 por minuto), para o usuário comparar com
  a de antes ("Gere desse jeito para eu avaliar e comparar as duas versões").
  Os prompts das cenas 11, 12 e 13 foram colados na conversa, para o usuário
  gerar no ChatGPT. Gasto: nenhum crédito.
- 03/12/2026: o usuário escolheu a versão do primeiro minuto com mais cortes
  ("Fica a versão com mais cortes"); ela virou o vídeo principal da pasta do
  teste, e a regra das linhas longas em dois cortes entrou no cérebro. Como
  eu tinha proposto para esse caso, o pan da câmera passou a ser medido na
  tela, em qualquer zoom, e o minuto foi montado de novo. A página da
  biblioteca visual foi publicada de novo. Gasto: nenhum crédito.
- 03/12/2026: chegaram as cenas 11, 12 e 13 do ChatGPT, conferidas (estão no
  estilo) e postas no primeiro minuto, no lugar das provisórias. A cena 13
  veio com a pele das mães amarela e as crianças entrando na escola: o pedido
  de conserto está no `imagens.md`, e a regra da pele das pessoas entrou no
  cérebro [proposta]. A pedido do usuário, a análise de como o Custki faz os
  vídeos (no Roblox, em 3D) e do que a nossa produção tem de parecido e de
  diferente, com as propostas de melhoria
  (`referencias/custki-e-nossa-producao.md`) e a ferramenta nova
  `contar_enquadramentos.py`. Gasto: nenhum crédito.
- 03/12/2026: o usuário aprovou o vídeo modelo, o primeiro minuto do vídeo
  01, e pediu a produção em série com o estilo preservado ("Esse modelo de
  vídeo já está completo para mim..."); a legenda como a do Custki; ângulos
  variados, ação, expressões, ritmo, textura e profundidade com o que temos
  hoje; o Roblox Studio fica para o futuro; e o foco em terminar a história
  do vídeo 01 e criar outras [usuário]. A receita da montagem virou a base
  do canal (`cerebro/modelo/montagem-base.json`), e todo vídeo passa na
  conferência do padrão (`ferramentas/conferir_padrao.py`) [minha escolha].
  O vídeo modelo foi montado de novo com a legenda nova, a profundidade, o
  Kromo acenando e a cena 13 refeita, e passou na conferência; a meta de
  ação ainda não. A biblioteca visual foi publicada de novo. Gasto: nenhum
  crédito.
- 03/12/2026: os prompts das 15 folhas de personagem do vídeo 01 e a base da
  história 21 [proposta].
- 04/12/2026: as 5 partes da narração do vídeo 01 ficaram prontas (25:21,
  4.232 palavras), e a base da história 20 foi proposta [proposta]. A pedido
  do usuário, a passagem para uma sessão nova: o `CLAUDE.md` foi reescrito
  com menos de 200 linhas, o estado exato do trabalho foi para
  `docs/PROXIMA_SESSAO.md` e o texto do método B → C, para
  `docs/metodo-b-para-c.md`. Os ajudantes não gastaram créditos; o histórico da
  ElevenLabs mostra gravações de fora da sessão desde 03/12/2026, que parecem
  ser do outro projeto do usuário (a confirmar). Um ajudante leu o histórico
  inteiro da sessão: o que faltava foi registrado, e foram guardados os
  anexos que não estavam no repositório (as primeiras versões das cenas 3, 7
  e 13 e a imagem base do avatar), os quadros do Custki da comparação
  (`referencias/custki-quadros/`) e a resposta "Como eu entendo melhor as
  informações" (`docs/como-me-passar-informacoes.md`).
- 04/12/2026: o vídeo modelo montado de novo e a narração inteira do vídeo 01
  foram aprovados, com a professora na parte 2; a voz do vídeo 01 é a voz 3
  com o tratamento E (o vídeo que o usuário mandou tem o mesmo áudio do
  modelo); a aparência dos personagens novos fica; o projeto do ChatGPT está
  montado; o `CLAUDE.md` curto e o método B → C em `docs/` ficam; as duas
  histórias do teste do cérebro ainda não foram aprovadas [usuário].
- 04/12/2026: os créditos de 03/12 foram do usuário; o usuário mudou a rede
  do ambiente; "textura" é a dos materiais (teste proposto); a linguagem
  simples fica; o ok para gerar a narração do vídeo 01 (uns 10.211 créditos)
  [usuário].
- 04/12/2026: a rede fica sem restrição; a textura fica para o próximo vídeo;
  base da história 20 aprovada; 21 reservada (outra história antes); fazer
  Shorts; terminar o vídeo 01 é a prioridade; regra nova: conferir toda
  imagem com a identidade visual e devolver as erradas [usuário]. As 38
  imagens dos lotes 1 e 2 passaram na conferência [observado].
- 04/12/2026: história 20 respondida (vilão aluno, mistério resolvido no
  fim, duto fica, ATRÁS em maiúsculas); Shorts como trailer e Shorts
  normais de 1 minuto; a história do primeiro Short normal (a diretora
  apaixonada) [usuário]. Short trailer 01 montado e conferido; receita
  vertical [proposta].
- 04/12/2026: o Short trailer 01 foi reprovado (imagem distorcida); Shorts
  têm imagens próprias, em pé, e um formato próprio, estudado em Shorts de
  referência; criar 3 Shorts de história de 1 minuto, o primeiro o da
  diretora [usuário].
- 04/12/2026: lote 3 (55 imagens) aprovado na conferência; prompts do S02 e
  do S03; o corpo ampulheta da diretora não foi aplicado (motivo no texto);
  começa a desconstrução dos Shorts de referência [usuário].
- 04/12/2026: primeiro C de Short (#53 do Custki, "A CORRIDA MAIS LENTA") em
  `analises/03-custki-shorts/`; o `medir_movimento.py` ganhou o `--vertical`
  [minha escolha]. Achado para o usuário decidir: os Shorts de história do
  Custki têm uns 2 min, e os mais longos têm mais visualizações.
- 04/12/2026: Shorts de 2 a 3 min; formato do C de Short aprovado; a
  diretora fica elegante, mais alta e com proporções de adulta, sem realçar
  as curvas [usuário e minha escolha].
- 04/12/2026: alvos e receita dos Shorts aprovados (`alvos-short.json`,
  `montagem-short.json`); análise dos gráficos de movimento dos Shorts;
  narrações de 2 a 3 min do S01 a S03 aprovadas; Roblox Studio em aberto
  [usuário].
- 04/12/2026: vídeo 01 montado inteiro (26:54; ainda não mandado); lote 4 com as 35
  imagens que faltam mandado; toda linha de 9 palavras ou mais vira dois
  cortes sozinha (para chegar aos 25 a 34 cortes por minuto do padrão)
  [minha escolha].
- 04/12/2026: lote 4 recebido (35 imagens, todas passaram na conferência) e
  posto nas cenas; vídeo 01 montado de novo (26:54, 27,4 cortes por minuto) (mandado em 05/12);
  faltam peças do Kromo pequeno (3), da mosca e da bibliotecária
  [observado].
- 05/12/2026: o vídeo 01 inteiro passou em todas as regras do padrão
  (27,4 cortes por minuto; personagem se mexendo em 40% dos planos) e foi
  mandado ao usuário em 720p [medido]. Os blocos 16 e 17 ficaram em 23
  cortes por minuto, abaixo de 25 [medido].
- 05/12/2026: ideia nova do usuário, "preso no armário com a minha crush por
  24 horas" (vizinhos, trolagem, fim de semana trancados na escola, segunda
  dormindo nas aulas) [usuário]; virou a ideia 31 e a base
  `roteiros/31-preso-no-armario/historia.md` [proposta, esperando aprovação].
- 05/12/2026: respostas do usuário: terminar o vídeo 01 para ele analisar,
  com os ajustes e o lote 5; 2 Shorts antes da 21 (a diretora e o armário,
  que vira Short); os créditos ele sabe de onde vieram e comprou extras; o
  trailer fica para depois, com a identidade dos Shorts; análise de retenção
  dos vídeos do Drive para usar sempre; identidade separada dos Shorts; o
  manual de produção a partir do PDF dele [usuário].
- 05/12/2026: análise de retenção de 5 vídeos longos e dos Shorts do Drive;
  as regras viraram `cerebro/retencao.md` [observado; uso pedido pelo
  usuário]; identidade dos Shorts [proposta]; Short S04 do armário, base e
  narração [proposta]; prompts do S01 (36) e do lote 5; efeitos sonoros do
  Mixkit provisórios no vídeo 01; manual de produção a partir do PDF.
- 05/12/2026: vídeo 01 aprovado ("está ótimo") [usuário]; depois dos 2
  Shorts vem a história 20, a da espiã [usuário]; sempre o número de imagens
  que o padrão pede [usuário]; a identidade dos Shorts, a base e a narração
  do S04 e a amostra dos efeitos foram mandadas pelo chat para ele analisar.
- 05/12/2026 (terceira rodada): identidade dos Shorts aprovada; S04 aprovado
  (título "PRESO NO ARMÁRIO COM A CRUSH 🔒", o resto como proposto); Mixkit
  aprovado como fonte dos efeitos; nos Shorts o Kromo usa as imagens
  oficiais e só as cenas são novas e em pé; rede "sem restrição" fica; os
  créditos extras da ElevenLabs foram comprados pelo usuário [usuário].
- 05/12/2026: vídeo 01 em 1080p60 para postar (`--qps 60`); os 6 efeitos que
  faltavam entraram (Mixkit; arranhão de disco no lugar do funk e da freada)
  [minha escolha, autorizada]; Shorts com imagens em pé de verdade
  (`"imagens_em_pe"`) [autorizado pelo usuário].
- 05/12/2026: a Nina do S04 trocou de aparência (cabelo preto liso, boné vermelho para trás, pele bege-clara, sardas) [usuário].
- 05/12/2026: a Malu (história 21) loira-platinada, sem boné [usuário]; a pop star guardada em `cerebro/personagens/` [usuário; descrição proposta].
- 05/12/2026: 55 imagens dos Shorts S01 e S04 conferidas e guardadas; a Nina antiga não se usa [usuário]; o vídeo 01 cheio mandado em 4 partes e compactado [usuário].
- 05/12/2026: S01 completo (29 imagens); S04 com 47 de 50; a mãe da Nina muda para combinar com a Nina nova [usuário]; 11, 12 e 50 voltam para gerar.
- 05/12/2026: S04 completo; o grito da aluna do vídeo 01 virou grito de menina (Mixkit 2205, +4 semitons) [usuário]; vídeo 01 refeito.
- 05/12/2026: canal criado (Kromoverso) [usuário]; não é para crianças, como o Custki [usuário]; tutorial do Google Cloud; `cerebro/postagem.md` e `cerebro/thumbnail.md` (horários e thumbnail em proposta).
- 05/12/2026 (sessão seguinte): respostas do "A confirmar": horários e "sem Roblox no título" aprovados; título do vídeo 01, propor ideias; grito ok; partes do vídeo 01 não precisam; não postar ainda; canais na mesma conta Google; mãe da Nina ok; história 20 com mais falas; Leopoldo e Vó Dita não mudam; pop star "Neon"; 6 efeitos aprovados; ElevenLabs de uso livre; S04: Nina e mães ok, banheiro e balões mandados para ver [usuário]. Projeto do Google Cloud criado (`postagem-canais-516815`).
- 05/12/2026: a namorada do Kromo, para vídeos futuros, a partir do avatar que o usuário mandou, com roupa que cobre a barriga e as pernas [usuário]; descrição e 3 prompts [proposta] em `cerebro/personagens/namorada-prompts.md`.
- 05/12/2026: escopos do Google Cloud: `youtube.upload`, `youtube.force-ssl` e, novo, `yt-analytics.readonly` (ler as estatísticas) [usuário pediu as 3 linhas]; tutorial atualizado.
- 05/12/2026: para publicar o app do Google, o site `https://arthurpernomian.github.io/` (página inicial e `privacidade.html`), no repositório público `arthurpernomian/arthurpernomian.github.io`, criado pelo usuário [usuário: "Pode ligar o repositório"]; domínio autorizado `arthurpernomian.github.io`. Sem verificação do Google (só o aviso de app não verificado).
- 05/12/2026: o usuário terminou o tutorial do Google Cloud e salvou no ambiente `YT_CLIENT_ID`, `YT_CLIENT_SECRET` e `YT_TOKEN_KROMOVERSO` [observado: os nomes]; o teste fica para a próxima sessão, quando as variáveis passam a valer.
- 05/12/2026: thumbnails do vídeo 01: 6 da rodada 1 guardadas; a preferida do usuário é "ZUMBI" em branco, de noite; o padrão sai do teste A/B ("as informações são mais importantes que minha opinião") [usuário]; mais expressão nas reações [usuário]; o estilo base provisório (a thumbnail que o usuário mandou) analisado; 3 prompts novos (`roteiros/01-zero-vira-zumbi/thumbnail/prompts-v2.md`) e o plano do teste em rodadas de 3 (`teste-ab.md`) [proposta].
- 05/12/2026: a pop star se chama **Neon** [usuário]; o S04 aprovado por inteiro, com a piada do banheiro e os balões [usuário]; a namorada do Kromo: "Viollet ou Noele" [usuário; falta escolher]; título do vídeo 01: o usuário pediu ideias (7 opções em `docs/PROXIMA_SESSAO.md`, parte 6) [proposta].
- 05/12/2026 (sessão "Canal Kromo 05"): os 3 títulos do teste do vídeo 01, escritos pelo usuário, com "| Animação Roblox" no fim [usuário]; perguntado se a regra "sem Roblox no título" e a de 45 a 60 caracteres mudam. A API do YouTube dá 403 (não ligada no projeto 812398757668); o token do Kromoverso está sem o escopo de estatísticas [observado].
- 05/12/2026 (sessão "Canal Kromo 05"): a namorada é Viollet, só em algumas histórias, de leve [usuário]; teste A/B, prompts v2 e a regra das thumbs aprovados [usuário]; a prova fica com "F" [usuário]; canal verificado e "Não é para crianças" [usuário].
- 05/12/2026 (sessão "Canal Kromo 05"): o usuário ligou a YouTube Data API v3; o `channels.list` funcionou: `YT_TOKEN_KROMOVERSO` abre o Kromoverso, e os outros 4 tokens abrem GeoHistory, Histórias em Vídeo, KuBo e Quadro Oculto [medido]. Os 5 estão sem `yt-analytics.readonly` [medido].
- 05/12/2026 (sessão "Canal Kromo 05"): o app do Google ("Postagem dos canais") está "Em produção", público Externo [usuário, com foto em `docs/postagem/fotos/2026-12-05-publico-alvo-em-producao.jpg`].
- 05/12/2026 (sessão "Canal Kromo 05"): teste dos títulos com "Roblox" e até 90 caracteres; o melhor vira o padrão [usuário]; programa de postagem e de desempenho escritos; pacote do vídeo 01 [proposta].
- 05/12/2026 (sessão "Canal Kromo 05"): conferência semanal automática do desempenho (toda segunda, 7h47) e o pacote de postagem pronto para cada Short e longo [usuário].
- 05/12/2026 (sessão "Canal Kromo 05"): títulos com **no máximo 90 caracteres** ("Limite de 90") [usuário]; o `postar_youtube.py` recusa acima disso.
- 05/12/2026 (sessão "Canal Kromo 05"): pacote do vídeo 01: o título 3 mantém "Nessa" e passa a "| Animação Roblox" [usuário]; a descrição troca "112 alunos" por "metade da escola" (mais mistério) [usuário]; capítulos depois da montagem [usuário]; montagem do vídeo 01 em 1080p60 começada [usuário: "Pode começar a montagem"]; a conferência do Google Cloud numa sessão nova [usuário].
- 05/12/2026 (sessão "Canal Kromo 05"): conferência do Google Cloud numa sessão nova [medido]: os 5 tokens com os 3 escopos, cada um no canal certo; o `postar_youtube.py --canal` acha o Kromoverso; a YouTube Analytics API ainda dá 403 (desligada no projeto `postagem-canais-516815`, número 812398757668). A abertura em 1080p60 ficou pronta (11 min).
- 05/12/2026: YouTube Analytics API ligada pelo usuário e testada (200) [medido]; Google Cloud completo; pacote de postagem do vídeo 01 aprovado (`"aprovado": true`) [usuário]; o envio espera o vídeo montado de novo e o ok para postar.
- 05/12/2026: novo jeito de pedir [usuário]: perguntar, mas ser imperativo (dar a ordem do que falta para terminar o vídeo); todo pedido de imagem vem com as imagens de referência anexadas pelo chat e os prompts embaixo (também num .txt para baixar).
- 06/12/2026: o jeito imperativo de 05/12 foi desfeito ("Esqueça a ordem anterior e volte ao modus operante normal"); o usuário quer a sessão o mais independente e rápida possível; as imagens de referência para o ChatGPT vão sempre num .zip, com os prompts num .txt dentro [usuário].
- 06/12/2026: lote 5 do vídeo 01 chegou (a mosca, a bibliotecária e o Kromo pequeno; a folha do Kromo pequeno foi trocada pela segunda versão [usuário]), conferido na prévia e posto nas cenas; montagem do vídeo 01 em 1080p60 começada nesta sessão.
- 06/12/2026: catálogo das identidades com nome próprio (`cerebro/identidades.md`) [usuário]: conteúdo Kromo Conta e Kromo Curto; visual Blocos Vivos; thumbnail Choque do Kromo (padrão) e **Emoção Dirigida** (em teste; não é padrão e não substitui) [usuário]; estudo, método e prompt melhorado em `cerebro/testes/emocao-dirigida/`; primeiro teste: `thumb-ed-1-sombras` [proposta].
- 06/12/2026: primeiras thumbnails da Emoção Dirigida (`thumb-ed-1a`, gerada com a thumbnail de estilo base anexada, e `thumb-ed-1b`, só com o prompt): "Gostei. Use nos testes A/B" [usuário]; proposta de rodada 1 como duelo das identidades (`thumb-3` contra as duas) [minha escolha]; estudo de tipografia (`cerebro/testes/emocao-dirigida/tipografia.md`) [usuário pediu; proposta].
- 06/12/2026: a regra "sem pele escura com cabelo cacheado" foi cancelada no mesmo dia ("Esquece essa regra") [usuário]; tudo voltou como era (prompts, bases das histórias 20 e 21, S01, S02, S04, cérebro, biblioteca e instruções do ChatGPT); o S01 não precisa ser refeito.
- 06/12/2026: a regra voltou, ajustada [usuário]: todos os tons de pele valem (pardos e indianos iguais; pele escura pode); meninas e mulheres sem cabelo cacheado, crespo ou armado, sempre com aspecto de liso; meninos podem ter cacheado, mas evitar. Exemplo do que evitar: o coque armado da bibliotecária (`referencias/nao-usar/2026-12-06-cabelo-armado-evitar.jpg`). Vale das próximas histórias em diante; o vídeo 01 fica. Aplicado: Vó Dita (21) de cabelo liso; o menino do S03 de cabelo liso. A Bia do S01 continua de cabelo cacheado, porque as imagens já estavam prontas ("Continua assim") [usuário].
- 06/12/2026: teste da imagem e da tipografia juntas [usuário pediu]: `ferramentas/thumbnail.py` (o texto na edição) e 4 versões das thumbnails da Emoção Dirigida do vídeo 01 ("QUEM?" e "CORRE!" nas `ed-1a` e `ed-1b`) [proposta].
- 06/12/2026: rodada 1 do teste A/B do vídeo 01 escolhida [usuário]: `thumb-3` (Choque do Kromo, com "ZUMBI") contra `ed-1a` e `ed-1b` sem texto (Emoção Dirigida); no `postagem.json`. As versões com "QUEM?" e "CORRE!" ficam para depois.
- 06/12/2026: "Vamos postar o vídeo 1" [usuário]: o "Não posta ainda" acabou; o envio sai (privado, agendado no próximo horário aprovado) assim que a montagem em 1080p60 terminar e passar no padrão. Os Shorts S01 e S04 ainda não estão prontos: falta gravar a voz (uns 1.465 e 1.390 créditos, estimados pelo roteiro) e montar.
- 06/12/2026: vídeo 01 montado de novo em 1080p60 (26:52, passou em todas as regras) e enviado: https://youtu.be/KEWv4KIuyXE, privado, agendado para ter 08/12 às 17h (20:00 UTC) [medido], com legenda .srt, 5 capítulos na descrição e a playlist "Histórias da escola" (na segunda tentativa). A thumbnail deu 403 ("doesn't have permissions to upload and set custom video thumbnails"): falta o canal liberar a thumbnail personalizada (verificação por telefone em youtube.com/verify; pode levar até 24 h).
- 06/12/2026: o vídeo 01 voltou com "Falha no envio: vídeo muito longo" [usuário, foto]: o canal ainda não posta mais de 15 min. "Vamos fazer parte 1 e parte 2", cortando no ponto principal, com contexto no começo da parte 2 e o estudo das novelas [usuário]. Feito: `cerebro/partes.md` (o estudo e as regras); corte em 14:45,95 ("me pegou no meio do joinha"), "CONTINUA NA PARTE 2" com a microfonia; parte 2 com "ANTES, NA PARTE 1..." (5 falas, 18,75 s); as duas no mesmo horário (ter 08/12, 17h) para a parte 2 já estar no ar [minha escolha]; pacotes `postagem-parte-1.json` e `postagem-parte-2.json`.
- 06/12/2026: o usuário verificou o canal (youtube.com/verify) [usuário]; conferido [medido]: `longUploadsStatus` "allowed" e a thumbnail personalizada funciona. "Vídeo inteiro" [usuário]: a parte 2 agendada (https://youtu.be/ELZ8talAlvw) foi apagada e o vídeo 01 inteiro (26:52) foi enviado de novo para ter 08/12, 17h. As partes 1 e 2 ficam guardadas (`producao/video-01/partes/`, o estudo em `cerebro/partes.md`) para quando um vídeo precisar ser dividido.
- 06/12/2026: as pastas do Drive passam a ser as da conta nova, copiadas por outra sessão (links novos no `DECISOES.md`, no tutorial da LABS e no `docs/PROXIMA_SESSAO.md`): "A mudança que a outra sessão fez é a correta"; vale só o Drive do e-mail Arthur77atendimento@gmail.com [usuário].
- 06/12/2026 (sessão "Canal Kromo 07"): respostas do "A confirmar" [usuário]: a Vó Dita (história 21) fica de cabelo **liso** ("Liso"); as 3 imagens do teste A/B do vídeo 01 já estão decididas (`thumb-3`, `ed-1a` e `ed-1b`), então os 3 prompts da rodada 2 do Choque do Kromo ficam guardados, sem gerar agora; postar o S01 e o S04 nos próximos horários de Short depois de ele ver e aprovar os vídeos ("Sim"); "Mande os shorts para eu assistir" (montagem começada). Sem resposta ainda: mudar a receita dos Shorts (`deriva_pan` e `ppm`) e o contador e o placar na edição. O Drive: o usuário perguntou se ligar o repositório `Canal-Teorias` atrapalha; respondido (não atrapalha; manter os repositórios separados) [proposta].
- 06/12/2026: "Instale esse programa aqui também" [usuário]: o programa de baixar do Drive veio do `Canal-Teorias` para `ferramentas/drive.py`, só com a parte de leitura (`conta`, `listar`, `baixar`) [minha escolha: sem enviar, copiar nem apagar]; testado [medido]: conta Arthur77atendimento@gmail.com, as 2 pastas de referência listam. Cada sessão abre só o repositório do seu canal; outro só quando precisar de algo específico [proposta].
- 07/12/2026: o usuário viu a 2ª montagem dos Shorts S01 e S04: "Gostei. Vamos testar a aceitação do público" [usuário]. Contador ("12:00:00" no S01) e placar ("147 x 148" e as horas no S04) na edição: "Pode" [usuário]. "As imagens estão um pouco distorcidas. Tem como melhorar a qualidade?" [usuário]: causa [observado]: cada personagem tem uns 500 a 600 px na folha de 4 e é ampliado de 2 a 3 vezes na tela em pé; os cenários (941x1672) também são ampliados. **A Bia muda de visual** [usuário, com imagem de referência em `cerebro/personagens/referencias/bia-referencia-do-usuario-2026-12-07.jpg`]: cabelo liso, comprido, loiro platinado, franja, presilha preta em X, óculos pretos, gargantilha, blusa branca de manga comprida e calça preta (as cores são [minha escolha]: a referência é em preto e branco); sem tiara e sem aparelho. Prompts 13 e 14 do `roteiros/s01-diretora-apaixonada/imagens.md` reescritos e mandados em zip. O conflito do merge das medidas foi resolvido ficando com os arquivos da outra sessão ("Pode") [usuário].
- 07/12/2026: as 2 folhas da Bia nova chegaram (`bia-poses.png` e `bia-expr.png`), conferidas [observado]: 4 desenhos cada, cabelo liso platinado, óculos, presilha e gargantilha em todos, sem texto (a faixa do peito saiu como um código de barras, sem números). A folha de expressões veio com uma névoa meio transparente no fundo: tirada pelo canal de transparência (a que chegou está em `imagens/antigas/bia-expr-nova-como-chegou.png`). As folhas antigas (cacheada) foram para `imagens/antigas/`. "A câmera de lado dos nossos shorts está boa. Talvez eu mude isso no futuro" [usuário]: o pan dos Shorts fica como está; o alvo do `alvos-short.json` não foi mudado (a conferência ainda marca "fora" nesse item) [proposta: ajustar o alvo depois]. Teste de nitidez: `ferramentas/ampliar.py` (Real-ESRGAN, modelo de desenho, 2x, no computador da nuvem, sem custo); antes e depois mandado ao usuário, que ainda vai decidir [proposta].
- 07/12/2026: o teste de nitidez "Ficou bom" [usuário]: as imagens dos Shorts passam pelo `ferramentas/ampliar.py` antes de montar. Regra permanente, só dos Shorts [usuário]: "diminuir o número de desenhos por imagem... Mantenha o número total de desenhos... É para diminuir a quantidade por folha"; ficou **no máximo 2 desenhos por folha** [minha escolha do número; o usuário tinha falado em 1 por imagem se a nitidez não resolvesse]. Em `cerebro/shorts/identidade.md`, `cerebro/prompt.md` e `CLAUDE.md`.
- 07/12/2026: S04 aprovado ("S04 - Pode postar") [usuário] e enviado: https://youtu.be/5GLvRbUU0fo, privado, agendado para seg 07/12 às 18h, playlist "Shorts" (na 2ª tentativa) [medido]; 3ª montagem com imagens ampliadas, contador de horas fixo e placar no muro; passou em tudo menos o pan (3,13%), aceito pelo usuário. S01: "Posta hoje, no melhor horário analisado por você" [usuário]: 20h [minha escolha: às 18h já sai o S04; fica na faixa de 18h às 21h]. "Os próximos vídeos longos seguem o agendamento normal" [usuário].
- 07/12/2026: "S01 posta terça no horário definido" [usuário]: o S01 sai na **terça 08/12 às 18h** (o horário dos Shorts), e não mais hoje às 20h; o vídeo 01 longo sai no mesmo dia às 17h.
- 07/12/2026: S01 aprovado ("Está aprovado") [usuário] e enviado: https://youtu.be/zO8-M6XoAhE, privado, agendado para ter 08/12 às 18h, playlist "Shorts" [medido]; 3ª montagem com a Bia nova, imagens ampliadas e contador; brilho ajustado de 0,76 para 0,75 com gamma 0,95 [minha escolha]; passou em tudo menos o pan (7,1%), aceito pelo usuário.
- 10/12/2026: o usuário quer **testar uma identidade visual nova, com modelos 3D animados pela sessão** [usuário]: "Vamos tentar algumas integrações. Roblox studio, blender, sketchfab, poliheaven"; o estilo é o dos vídeos do Custki; ele vai mandar outra referência de estilo pelo Drive. É um teste: não substitui a identidade Blocos Vivos, e é diferente das "imagens por código" descartadas em 03/12 (aquilo era three.js no navegador). [medido nesta máquina] sem placa de vídeo, 4 núcleos, 15 GB; o Blender instala pelo `pip` (`bpy` 5.3.1); as APIs do Poly Haven e do Sketchfab respondem (200); a do avatar 3D do Roblox e o Poly Pizza deram 403 daqui. O Roblox Studio só roda no computador do usuário (Windows ou Mac). Lista de integrações gratuitas mandada [proposta]; falta a referência do Drive e o ok para o primeiro teste.
- 10/12/2026: "referência é o canal ryex. Ele está no Drive. Mova ele para a pasta correta. Ele servirá como referência visual e de identidade junto com os vídeos do cutski" [usuário]: criada a pasta `ryex` (ID `1U9iXRGda_UQ8FF8kMApp7o5SboOIPNxW`) dentro de `Canais/Histórias Roblox/Referências` e movidos para lá os 7 vídeos que estavam soltos na raiz do Drive; nada apagado [medido]. O Ryex [observado num Short de 159 s, 1080x1920, 60 qps]: Roblox Studio em 3D de verdade, avatares de blocos (R6) com rosto 2D, materiais do Studio, céu claro, sombras e brilho fortes, legenda em maiúsculas brancas com contorno. O usuário **não tem avatar do Kromo no Roblox** ("Não tenho") [usuário]. Primeiro teste aprovado ("ok") [usuário]: 10 s no Blender, o Kromo em 3D andando num corredor de escola, com a câmera e o ritmo do Custki. Feito por código (`producao/testes/2026-12-10-identidade-3d/cena_kromo_corredor.py`): boneco de blocos com capuz de zumbi, rosto 2D que troca, 4 cortes com soco de zoom [minha escolha]. [medido] nesta máquina (sem placa de vídeo): 19 s por quadro em 540x960 com 16 amostras; 47 s por quadro em 720x1280 com 24 amostras. "Tire os dentes" [usuário, 10/12/2026, ao ver um quadro do teste]: o capuz 3D do Kromo fica sem os dentes em volta da abertura. Render final do teste [medido]: 300 quadros em 540x960 com 16 amostras levaram 89 min (17,8 s por quadro); vídeo ampliado para 1080x1920 e mandado ao usuário, que ainda vai opinar. No mesmo dia o usuário pediu estimativas de computador para 3D e edição (não é decisão do projeto; nada comprado).
- 10/12/2026 (fim da sessão): os 3 vídeos estão públicos [medido]: S04 8.165 visualizações e retenção 60,56%; S01 1.387; vídeo 01 longo 1 visualização (motivo não verificado). Sobre o 3D, o usuário disse: "Vamos montar projetos mais complexos no futuro em 3D" e quer "projetos 3D em até 2horas" [usuário]; pela estimativa da sessão isso pede placa NVIDIA a partir da RTX 5060, e 32 GB DDR4 vale mais que 16 GB DDR5 [proposta; `docs/computador-para-3d.md`]. A lista das integrações gratuitas ficou inteira em `docs/integracoes-3d.md`. Um Short em 3D nesta máquina levaria umas 24 h de render (540x960) [medido por quadro]; ficou prometido medir a versão leve (15 quadros por segundo e luz simples) depois da opinião do usuário.
- 10/12/2026 (sessão "Canal Kromo 08"): respostas do "A confirmar" [usuário]: identidades visuais separadas (a 3D se chama **Blocos em Cena** [minha escolha]; na Blocos Vivos em pé, alvo do pan de 1 a 8% e receita dos Shorts com `deriva_pan` 0,0055, `ppm` 180 e `fator_maximo` 1,4); 2 desenhos por folha ficam; os próximos Shorts testam o título de 3 a 6 palavras em maiúsculas; uma sessão por vez; o 3D para por enquanto e, se voltar, vai pelo Roblox Studio; o Studio já foi feito nos 3 vídeos; o vídeo 01 não tem restrição nem erro; o computador custa R$ 8.806,82 no PIX na Pichau ("muito caro"); o usuário vai criar a conta do Sketchfab; sem máquina com placa na nuvem. Detalhes na seção "Respostas do 'A confirmar' (10/12/2026)".
- 10/12/2026 (sessão "Canal Kromo 08"): **"Vamos criar 2 shorts por dia para o canal do Kromo. Deixe os vídeos longos de lado agora"** [usuário]. A história 20 e todo vídeo longo ficam parados; a fila passa a ser só de Shorts (S02 e S03 primeiro). Gargalos medidos [medido]: o S01 levou 30 imagens e o S04, 52 (o S02 tem 22 pedidos e o S03, 21, ainda em folhas de 4); voz de uns 1.430 créditos por Short (2.855 nos 2), uns 86 mil por mês a 2 por dia; a ElevenLabs tem 82.711 créditos livres de 241.000 e renova em 11/12/2026; montar 1 Short leva de 40 a 60 min e ampliar, uns 2 min por imagem. Propostas em aberto [proposta]: horários, biblioteca fixa de cenários e personagens para baixar para uns 12 imagens novas por Short, e o ok para gastar a voz.
- 10/12/2026 (sessão "Canal Kromo 08"): "Vamos fazer o vídeo da espiã em formato de shorts e o tema: 'Nessa cidade todo mundo nasce velho, só eu que não'" [usuário]. Bases propostas pelo cérebro do canal: **S05** "NUNCA OLHE NA MOCHILA DELA 🕵️" (`roteiros/s05-espia-atras-de-mim/historia.md`; título já aprovado em 04/12; o Téo sai) e **S06** "TODO MUNDO NASCE VELHO, MENOS EU 👴" (`roteiros/s06-todo-mundo-nasce-velho/historia.md`; a gincana e a estátua) [proposta]. A base longa da história 20 fica guardada.
- 10/12/2026 (sessão "Canal Kromo 08"): respostas [usuário]: (1) "sim": as bases do **S05** e do **S06** estão aprovadas, com o título "TODO MUNDO NASCE VELHO, MENOS EU 👴" e a regra "todo mundo nasce velho e vai ficando novo"; (2) "sim": **biblioteca fixa dos Shorts** (`cerebro/shorts/biblioteca-fixa.md`): os cenários comuns não se geram de novo, e cada Short pede umas 12 a 15 imagens novas (cancela a regra de 04/12 "cada Short vai precisar das próprias imagens" para os cenários); (3) "pode": **Shorts todo dia às 12h e às 18h** (`cerebro/postagem.md`); (4) "pode": **gravar a voz do S02 e do S03** quando as imagens chegarem (uns 2.900 créditos). Os prompts do S02 e do S03 foram refeitos com folhas de 2 desenhos e a biblioteca fixa. `cenas_para_montagem.py` aceita `"mais_imagens"` no `short.json`.
- 10/12/2026 (sessão "Canal Kromo 08"): **narrações do S05 e do S06 aprovadas** ("Sim") [usuário]. Chegaram as imagens do S02 (29) e do S03 (26), em 4 zips; conferidas [observado]: 45 aprovadas e guardadas em `roteiros/s0[23]-*/imagens/`; **10 voltam para refazer** (as primeiras versões em `imagens/antigas/*-v1.png`): S02 cenas 20, 21 e 22 (meninas de cabelo crespo ou cacheado no fundo; na 21, um Kromo de pele esverdeada que nem devia estar na cena) e folhas 7b, 8a e 8b (o Paçoca saiu molhado, porque a folha 7a anexada tem o desenho molhado); S03 folhas 10a a 11b (o Kromo de tênis branco; o pedido não dizia que ele está com o tênis dourado, erro do prompt). Os pedidos foram corrigidos na raiz (`imagens.md`) e mandados num zip. Toda cena com gente passa a levar a frase do cabelo liso e da pele [minha escolha]. **Vozes do S02 e do S03 gravadas** (liberadas em 10/12): 2.718 e 2.477 caracteres, 200,1 s e 176,4 s de voz crua, 2.286 créditos [medido: 158.289 → 160.575 de 241.000].
- 10/12/2026 (sessão "Canal Kromo 08"): pedidos de imagem do S05 e do S06 (15 imagens novas cada) mandados em zip; as **30 imagens chegaram e foram conferidas, todas certas** [observado]. **"Pode": vozes do S05 e do S06 gravadas** [usuário]: 2.985 e 2.610 caracteres, 210,0 s e 187,7 s de voz crua, uns 2.461 créditos [medido o tamanho; créditos pela conta de 0,44 por caractere]. O usuário perguntou se o Short das 18h de hoje saiu: **não saiu nenhum** [medido: o canal tem só os 3 vídeos]; os horários de 12h e 18h foram aprovados hoje, mas nenhum Short novo está montado ainda (S02 e S03 esperam as 10 imagens refeitas e a montagem).
- 10/12/2026 (sessão "Canal Kromo 08"): **"Quando as imagens chegarem, posta um dos shorts hj"** [usuário]: liberado postar hoje um Short (o S02 primeiro, se ficar pronto), assim que as 10 imagens refeitas chegarem, forem conferidas e o Short passar no `conferir_padrao.py`. `ferramentas/avatar_pecas.py` passou a cortar folhas de 2 desenhos pelo `folhas.json` da pasta de entrada [minha escolha].
- 11/12/2026 (sessão "Canal Kromo 08"): as 10 imagens refeitas do S02 e do S03 chegaram e foram conferidas, todas certas [observado]. **S02 montado** e aprovado no `conferir_padrao.py` (144,5 s, 43,2 cortes/min, plano mais longo 2,53 s; a linha 60 foi dividida em dois cortes porque passava de 3 s) [medido]. Não deu para postar em 10/12 (o programa pede 2 h entre o envio e a publicação, e já eram 23h40). **"Envie agora"** [usuário, 11/12 às 12h24]: como o horário das 12h já tinha passado, o S02 foi **agendado para 11/12 às 18h**, o próximo horário aprovado (https://youtu.be/dX95OHvxfpo) [minha escolha]. `ferramentas/youtube.py` passou a ter os Shorts todo dia às 12h e às 18h (antes: seg, qua e sex às 18h).
- 11/12/2026 (sessão "Canal Kromo 08"): **"Monta o S03"** [usuário]. S03 montado e aprovado no `conferir_padrao.py` (131,9 s, 41 cortes/min, plano mais longo 2,47 s) [medido]. Personagens sem imagem própria resolvidos com o que já existe (Diego = aluno do S01; motorista, feirante, surfista e técnico por zoom no cenário) [minha escolha]; o Kromo de joinha da pose oficial (tênis branco) trocado pelo de tênis dourado. Proposta de postagem: 12/12 às 12h [proposta].
- 11/12/2026 (sessão "Canal Kromo 08"): **"Pode"** [usuário]: S03 enviado e **agendado para 12/12 às 12h** (https://youtu.be/HOsE0SRCmMA), conferido no canal certo [medido].
- 11/12/2026 (sessão "Canal Kromo 08"): **"Não precisa mais pedir aprovação. Quero que você faça tudo sozinho. Me peça apenas as imagens"** [usuário]. Daqui em diante: base, narração, voz (créditos), montagem, postagem nos horários aprovados, receita e cérebro sem pedir ok; só as imagens são pedidas ao usuário. Ficam pedindo ok só apagar vídeo no YouTube e mudar o ambiente da nuvem, por não terem volta [minha escolha]. Substitui a lista "Só com a aprovação do usuário" do CLAUDE.md.
- 11/12/2026 (sessão "Canal Kromo 08"): **S06 montado**, aprovado no `conferir_padrao.py` (137,5 s, 42,8 cortes/min, plano mais longo 2,57 s, soco 2,9%) [medido] e **agendado para 13/12 às 12h** (https://youtu.be/TUK85w2Eavo), conferido no canal certo [medido], sem pedir ok (regra nova) [minha escolha]. **S05** não passou na 1ª montagem (plano de 3,07 s; soco medido 1,9% em 61% dos planos) [medido]: a linha 33 passou a dividir em "fantasia" e 20 rostos e bustos grandes que entravam pulando ou de baixo agora já aparecem no lugar (a entrada grande era lida como corte e escondia o soco) [minha escolha]; montando de novo.
- 11/12/2026 (sessão "Canal Kromo 08"): **S05 montado de novo e aprovado** no `conferir_padrao.py` (154,9 s, plano mais longo 2,97 s, soco 2,8% em 71% dos planos) [medido]: a troca das entradas grandes resolveu. **Agendado para 12/12 às 18h** (https://youtu.be/PHc_8xsxMFw), conferido no canal certo [medido].
- 13/12/2026 (sessão "Canal Kromo 08"): **"Sim"** [usuário] para criar os próximos Shorts. Escolhidas as ideias preferidas ainda sem vídeo [minha escolha]: **S07 "NÃO IRRITE O ZELADOR 🥷"** (ideia 23; o Seu Gervásio do S04 e a Dona Neide, merendeira ninja rival) e **S08 "NUNCA ZOE NINGUÉM NO JOGO 😭"** (ideia 18; a Lívia, a "Rainha Pixel", inventada). Base, roteiro, narração e voz feitos sem pedir ok; vozes gravadas (uns 1.132 + 1.235 créditos, pela conta × 0,44). Pedidos de imagem enviados: S07 12 imagens (pedidos 7 a 18), S08 13 imagens (pedidos 7 a 19, com o cenário novo `c-quarto-pc`, que entra na biblioteca fixa depois de conferido).
- 14/12/2026 (sessão "Canal Kromo 08"): **"Estou com o pc novo, vamos testar o modelo 3d de edição. Analise os vídeos do cutski e do ryex do drive e tente recriar"** [usuário]: o 3D (Blocos em Cena) volta. A análise do Ryex e do Custki foi feita (`analises/06-ryex/`, `cerebro/3d/receita-3d.md`); o PC novo ainda não está ligado à sessão da nuvem (nenhuma pasta liberada no Remote Control) [observado].
- 14/12/2026: **"Crie uma regra que sirva para todas as sessões de todo e qualquer projeto. Sempre que mudar de sessão salvar as informações definidas e manter a qualidade do projeto para que mesmo após muitas sessões ele não perca a identidade original"** [usuário]. Regra escrita no CLAUDE.md deste projeto e no script de preparo do ambiente "Canal-Hist-rias-Stickerman" (aprovado pelo usuário), que a grava no `~/.claude/CLAUDE.md` de toda sessão nova nesse ambiente, em qualquer repositório. Os outros ambientes (Canal-Filosofico, Default, Projeto-v-deos) só recebem se uma sessão neles fizer o mesmo [observado].
- 15/12/2026 (sessão "Canal Kromo 10", aberta no PC do usuário, pasta `Kromo3D`): 1º teste 3D no PC novo. Instalados o Blender 5.3.1, o ffmpeg e o Pillow do Blender [medido]. O repositório estava privado e o PC sem login do GitHub; **o usuário deixou o repositório público** ("deixei publico o git hub") [usuário]. Aplicados os itens 1 a 5 da parte 11 da receita 3D no `cena_kromo_corredor.py` (câmera, enquadramento, luz, cor e pós, Eevee na RTX 5060 Ti); detalhes no `LEIAME.md` do teste. **"Manda 30 segundos do vídeo para eu avaliar"** [usuário]: a cena passou de 10 para 30 s, com a continuação inventada pela sessão (ele anda até o armário, estica a mão, a porta estoura em luz verde) [minha escolha]. Ao ver as prévias (quadros soltos): **"pelas imagens ainda está ruim. Mande o video de 30 segundos quando terminar para ajustarmos"** [usuário]. Medido: Eevee 32 amostras, 1080x1920, ~0,9 s por quadro (30 s a 60 qps = uns 27 min de render). A 1ª prévia deixou o Kromo como silhueta preta (só contraluz); entrou um preenchimento na frente. Medido durante o render: a placa alternava entre 0% e 85% de uso (2 a 3 GB de 16 GB), a RAM sobrava (Blender com 0,9 GB): o gargalo era o render quadro a quadro do script, não o PC. **"Vamos testar o item 1 e 2 nas próximas vezes"** [usuário]: render no modo animação do Blender e rodadas de ajuste em `--previa` (30 qps, 540x960); a versão final continua a 60 qps e 1080x1920. O GitHub ficou logado no PC (Git Credential Manager) e o push funciona daqui.
- 15/12/2026 (sessão "Canal Kromo 10", no PC): crítica do 1º teste 3D: **"Não gostei do resultado. O boneco está muito grande, não consegui ouvir nada de audio. O boneco não está no padrão exato do jogo roblox. Eu quero testar usar uma bíblia feita em outro projeto e adaptar ela aqui. Você vai analisar frame a frame os vídeos do Cutski e do Ryex. A extração do vídeo frame a frame vai servir para preencher as informações da bíblia. Esses dados que você conseguir vão virar uma nova identidade visual e de conteudo. Não substitua nenhuma informação. Se precisar conecte ao roblox studio. Apenas a execução final vem na resolução boa para economizar tempo."** [usuário] E também: **"Eu nao quero que voce copie para o computador. Vai estourar meu armazenamento. Encontre um jeito de analisar pelo próprio drive ou outro lugar"** [usuário]. Feito:
  - A bíblia do outro projeto foi guardada sem mudanças em `cerebro/biblia/Biblia_de_Producao_Audiovisual.md` e adaptada em `cerebro/biblia/kromo-3d.md`. Nada do que já existia foi trocado: as identidades novas foram somadas ao catálogo.
  - Os 10 vídeos (7 do Ryex e 3 do Custki, um deles uma compilação de 2 h) foram medidos quadro a quadro lendo direto do Drive no PC (G:), sem copiar. O áudio temporário foi apagado no fim [medido]. As ferramentas novas são `quadro_a_quadro.py`, `audio_faixas.py`, `folha_quadros.py` e `resumo_referencias.py`. O resultado está em `analises/07-quadro-a-quadro/` (LEIAME, RESUMO e as medidas em .csv.gz).
  - Os números principais [medido]:

    | Medida | Custki | Ryex |
    |---|---|---|
    | Cortes por minuto | 16 a 17 | 21 a 59 |
    | Fala | 203 a 232 palavras por minuto | 271 a 295 palavras por minuto |
    | Volume final | −14/−15 LUFS | −10 a −12 LUFS |
    | Música | 16 a 30 dB abaixo da voz | quase no nível da voz |
    | Câmera | aproximações lentas | sempre em movimento |

  - Identidades novas, **em teste** (não substituem as outras) [minha escolha]: visual **R6 de Cinema** (boneco nas medidas exatas do R6: 5,2 studs) e conteúdo **Kromo Ligeiro**. Estão em `cerebro/identidades.md` e `cerebro/biblia/kromo-3d.md`.
  - O Roblox Studio não foi usado: ele não está instalado, pede o login do usuário, e as medidas R6 são públicas e foram montadas no Blender. Os motivos estão em `producao/testes/2026-12-15-kromo-r6/METODO.md` [minha escolha].
  - O teste: 29 s do S04 (o armário, o cadeado, o apagão) com a voz já gravada, sem gastar créditos. A música fica 17 dB abaixo, os efeitos são do Mixkit e o volume final é −12 LUFS. As rodadas de ajuste foram em prévia; só a versão final sai em 1080x1920 a 60 qps.
  - A versão final foi renderizada em 31 min (1.740 quadros, ~1,07 s cada). O vídeo tem 29 s, 13 MB e −11,8 LUFS [medido]. Foi entregue na página privada https://claude.ai/artifact/J8EjiM1SWyo9Mc6w37bKPX. Falta a avaliação do usuário.
- 15/12/2026 (sessão "Canal Kromo 10", no PC), 3ª parte: depois do teste R6, o usuário mandou 5 imagens de bonecos Roblox renderizados (`cerebro/biblia/referencias-r6/ref-1..5.jpg`).
  - Pedido: **"Os bonecos ainda estão muito estranhos. Eu preciso que eles se pareçam com isso. O mais importante é a expressão dos personagens, movimentação da camera, quero um vídeo sem cortes, movimentos fluidos, ritmo da edição. O chat gpt astra 6.3 está bom em criar animações. Se você precisar de graficos de movimento peça para mim que eu crio lá. O que você precisar de informações peça para mim."** [usuário] O vídeo 3D passa a ser **sem cortes** (plano único). Isso vale acima do número de cortes por minuto medido no Ryex e no Custki; o ritmo vem do movimento da câmera, dos empurrões de zoom, do som e da legenda [minha escolha].
  - **Kromo novo:** **"tire o capuz de zumbi do kromo. Ele vai mudar um pouquinho. quero que ele se pareça com isso. Deixe de moletom verde e boné para o lado"** [usuário], com a imagem `referencias-r6/kromo-novo-ref.jpg`. Ele fica sem o capuz de zumbi, com moletom verde (capuz abaixado), boné preto virado de lado, cabelo castanho, calça preta cargo e tênis preto de sola branca. O texto "ROBLOX" da referência ficou de fora (é marca, e as imagens não levam texto) [minha escolha]. **Respondido em 15/12/2026 (sessão seguinte): o Kromo novo vale só para o 3D** ("Apenas para o 3D") [usuário]. Os Shorts em 2D continuam com o Kromo do capuz de zumbi (`producao/avatar/oficial/`).
  - **Base definitiva dos bonecos 3D:** **"Use esse modelo como base definitiva para os modelos 3D roblox. Gosto das mãos, o corpo tem uma proporção boa e lembra bem os bonecos do roblox"** [usuário], com a imagem `referencias-r6/base-definitiva.jpg`. Feita em `producao/testes/2026-12-15-kromo-plano-unico/boneco.py`: corpo R6 de tecido macio e mão com dedos que mexem. O Kromo novo já está nessa base.
  - **"Termine suas tarefas e mude de sessão."** [usuário] O estado e o que falta (acabamento, outros bonecos, a cena em plano único já planejada) estão no `LEIAME.md` do teste.
- 15/12/2026 (sessão "Canal Kromo 11", no PC): resposta do "A confirmar": o Kromo novo (sem capuz de zumbi, boné de lado) **vale só para o 3D**; os Shorts em 2D seguem com o Kromo oficial do capuz ("Apenas para o 3D") [usuário]. A sessão continua o teste 3D em plano único.
- 15/12/2026 (sessão "Canal Kromo 11", no PC): depois de "os bonecos não estão no padrão": **"Use Blender, sketchfab, poliheaven. Quando você analisar um vídeo frame a frame e precisar recriar indique as ferramentas necessárias para usar. Eu quero o resultado e você sabe o meio para alcança-lo. Nunca mande algo diferente do que eu pedir, se for ficar diferente me avise e explique o porquê."** [usuário] Regra nova no `CLAUDE.md` (Regras e preferências). Os bonecos feitos por código ficam de lado; o caminho é modelo do Sketchfab ajustado no Blender, com Poly Haven no cenário.
- 15/12/2026 (sessão "Canal Kromo 11"): **"não é para gastar robux ou dinheiro"** [usuário]. Regra no `CLAUDE.md`: no Roblox Studio só itens grátis; nada de compra.
- 15/12/2026: bonecos do 3D montados no Roblox Studio com corpo R15 "Blocky com Mãos", cabeça clássica e roupas do catálogo vestidas em NPC, sem gastar Robux [minha escolha, espera a avaliação do usuário]. Detalhes em `producao/testes/2026-12-15-bonecos-studio/LEIAME.md`.
- 15/12/2026: **"Claude você vai me ensinar a recriar um vídeo. Eu vou te dar um vídeo referência e você vai me ensinar passo a passo como o que eu deveria fazer, em que ordem, o porquê… 'esse é o jeito certo', 'assim não funciona por causa disso', 'esse tipo de vídeo pede desse jeito, mas se for outro estilo tem que ser assim', 'essas ações vão gerar esse resultado'. O objetivo final vai ser me ensinar a recriar qualquer tipo de vídeo."** [usuário] Começa o curso em `docs/curso-recriar-videos/` (formato das aulas e andamento no `LEIAME.md`) [minha escolha]. Aula 01 espera o vídeo de referência.
- 15/12/2026: **"Quero bonecos mais 'finos' com uma proporção adequada"** [usuário]. Os bonecos do 3D passam a ter largura (tronco + braços) perto de metade da altura, como na referência do Kromo novo; o Seu Gervásio fica um pouco mais cheinho [minha escolha]. Medidas em `producao/testes/2026-12-15-bonecos-studio/LEIAME.md`.
- 15/12/2026: **"A saia da professora não pode ir até o chão. Mude, tem que ficar na altura dos joelhos"** [usuário]. Trocada pela saia preta de pregas (item 100120486998388 do catálogo).
- 15/12/2026: **"as pernas deles estâo muito curtas. a da menina está ok, os outros estão cutos"** [usuário]. Kromo, Seu Gervásio e professora passam a ter a perna com metade da altura; a Nina fica como estava.
- 15/12/2026: **"Use o remote control para fazer as coisas mais rápidas nessa sessão"** [usuário]. Nesta sessão (nuvem) nenhuma pasta do PC aparecia para o Remote Control [observado]; o usuário precisa liberar a pasta do repositório no app do Claude do PC (Configurações, Claude Code, Remote Control) e deixar o PC ligado com o app aberto.
- 15/12/2026: duas sessões gravaram ao mesmo tempo e o `DECISOES.md` deu conflito; o usuário mandou **"Juntar as duas"** [usuário]: as duas linhas ficaram, sem apagar nada.
- 15/12/2026: **"Mude a sessão para outro repositório"** [usuário], nome `recriando-videos`. O curso de recriar vídeos passou para `arthurpernomian/Recriando-videos`; `docs/curso-recriar-videos/` aqui fica só como origem.
- 15/12/2026: **"Eu não vou mais usar esse dispositivo. Preciso trocar isso urgente. DESKTOP-AFGHE0A não está em uso."** [usuário]. O computador DESKTOP-AFGHE0A (com as pastas Canal Filosofia, Canal Filosofia0, Projeto-Canal-Filosofia e Clipes GTA-6 Claude, todas "não disponível" para a nuvem) não deve mais ser usado no Remote Control. Nenhuma sessão desta nuvem ficou ligada a ele [observado]. A sessão não consegue tirar um computador da lista; quem tira é o usuário, no app do Claude. O PC em uso é o novo (Pichau, pasta `C:\Users\Pichau\Desktop\Projetos\Kromo3D\Canal-Historias-Roblox`), que ainda precisa ser cadastrado no Remote Control com as pastas de cada projeto.
- 15/12/2026: os 4 bonecos do Studio foram exportados e entraram na cena do S04 no Blender (prévia de 29 s). As malhas exportadas ficam **só no PC**, fora do git, porque são peças de criadores do Roblox e o repositório é público [minha escolha]. O usuário ainda não avaliou.
- 15/12/2026: Remote Control: sem nada para atualizar no PC. A nuvem usar pastas do PC só está documentado para Mac e Linux; no Windows, o caminho é abrir a sessão no PC e acompanhar pelo celular (`docs/remote-control-pastas.md`).
- 15/12/2026: **"Estou achando o kromo muito genérico. Eu quero ele sem roupas com uma cartola pequena. Arrume o cabelo dele para não atravessar o chapéu e uma gravata borboleta. A cartola preta e a gravata vermelha"** e **"Quero a cartola 40% Maior e as pernas menores. essa proporção"** (imagem `kromo-novo-ref.jpg`) [usuário]. Vale no lugar do moletom e do boné, no 3D. Tronco verde e pernas grafite em cor chapada são [minha escolha].
- 16/12/2026: **"Em vez de criar. use um avatar pronto do roblox studio"** (o Bacon), testado no Studio e recusado: "não estou gostando do resultado" [usuário]. No lugar, com 10 imagens (`cerebro/biblia/referencias-blocos/`): **"Quero que você use o mesmo modelo de corpo para os nossos avatares. Faça o kromo igual esse personagem de vermelho, mas com a camisa e tenis verdes. Sem cabelo e um pintinho amarelo na cabeça"** [usuário]. Ele gosta das expressões, do formato dos olhos e da boca e do contorno preto forte só no principal. Vale no lugar do Kromo de cartola, no 3D. Desenhos dos rostos nossos, olho azul só no Kromo [minha escolha].
- 16/12/2026: na cena do S04, a menina atravessa a porta e a ventilação está bugada: **"Coloque colisão nos objetos"**, só nos que têm interação se o render pesar [usuário]. Ainda não feito.
- 16/12/2026: **"Teste o kromo com esses dois cabelos e com essa panela na cabeça"** [usuário], com 3 imagens (`cerebro/biblia/referencias-blocos/11` a `13`). Feitos: cabelo solto castanho-escuro, cabelo espetado preto e panela de metal, sem o pintinho [minha escolha]. É teste: o usuário ainda vai escolher.
- 16/12/2026: **"coloque a faixinha de cabelo e a toca. ambas precisam ser verdes"** [usuário], com 2 imagens (`cerebro/biblia/referencias-blocos/14` e `15`). Feitas em 4 versões: faixa com o cabelo espetado, faixa com o solto, touca sem cabelo e touca com cabelo embaixo. Ficam acima das sobrancelhas para não esconder a expressão [minha escolha]. O usuário ainda vai escolher.
- 16/12/2026: sobre os cabelos: **"Eles estao com aspecto falso. deixe com aspecto de cabelo natural assim como nas imagens do ryex. Deixe o cabelo verde tambem"** [usuário]. Refeitos do zero em `producao/testes/2026-12-16-bonecos-blocos/fios.py`: fios de verdade, mechas que escorrem pela cabeça, raiz escura e ponta clara, contorno preto só por fora do cabelo [minha escolha]. Vale para todo cabelo 3D daqui em diante: nada de mecha grossa com brilho de plástico. Falta o usuário avaliar; a faixa e a touca ainda estão com o cabelo antigo.
- 16/12/2026: **"está com um aspecto melhor o cabelo. Mande mais testes com outros cabelos"** [usuário]: a técnica do `fios.py` fica como a base dos cabelos 3D. Feitos mais 6 cortes verdes (`cortes.py`): ao meio, de lado, tigela, topete, moicano e chama. O usuário ainda vai escolher (folha numerada: `producao/testes/2026-12-16-bonecos-blocos/cabelos-todos.jpg`).
- 16/12/2026: **"Faca cabelos curtos"** [usuário]. Feitos 6, verdes, com a mesma técnica (`cortes.py`), numerados de 9 a 14 em `producao/testes/2026-12-16-bonecos-blocos/cabelos-curtos.jpg`: raspadinho, franjinha, bagunçado, arrepiado, de lado e topetinho. O usuário ainda vai escolher.
- 16/12/2026: **"Eu preciso que voce recrie exatamente esses dois estilos de cabelo. Veja textura, formato. Os que você gerou estão estranhos. Faça uma analise das características"** [usuário], com 2 imagens (`cerebro/biblia/referencias-blocos/16` e `17`). Os cabelos de 1 a 14 ficam de lado. Novo método: medir a foto e fazer mecha por mecha (`estilos.py`, `ANALISE-CABELOS.md`). Feitos em castanho, como nas fotos, e em verde. Falta o usuário avaliar.
- 16/12/2026: sobre o cabelo A em verde: **"Esse tem potencial. Mas quero menos volume e atrás está muito batido, deixe mais natural"** [usuário]. Feito o `ref-a2-verde`: sobra dos lados uns 35% menor, topo mais baixo, e atrás as mechas saem de um redemoinho e descem em 5 camadas desencontradas. O cabelo B fica de lado. Falta o usuário avaliar.
- 16/12/2026: cabelo do Kromo no 3D: **"quero um verde mais claro"** [usuário], com uma imagem da cor: verde-limão vivo (uns #77ff00, estimado a olho). Feito o `ref-a2-limao`. Falta o usuário avaliar.
- 16/12/2026: **"faça com cabelo branco tambem"** [usuário]. Feito o `ref-a2-branco`, mesmo corte. Falta o usuário escolher entre o branco e o verde-limão.
- 16/12/2026: **cabelo oficial do Kromo no 3D**: "Faça o cabelo meio verde limao meio brando. divideo na metade. Ele será assim a partir de agora" [usuário]. Verde-limão na direita do boneco (esquerda de quem olha), branco na outra [minha escolha]. O pintinho, a panela, a faixa e a touca saem.
- 16/12/2026: **"Adicione uma textura leve para as roupas. Os personagens secundários só não vão ter o contorno forte, mas coloque texturas, profundidade, luz, sombra"** [usuário]. Vale para todos os bonecos do 3D.

**16/12/2026, elenco e cena viva:** [usuário] prioridade para expressões faciais extremamente expressivas, fluidez de movimento, câmera com
movimento e ângulos, transições nos pontos corretos; motion graphics se precisar. Roupa por cima de roupa com profundidade e volume
(ex.: o macacão da Nina); a Nina sem chapéu; cabelo natural também nos secundários; "todas as aplicações que fizemos com o kromo coloque
neles também. Exceto o contorno". [minha escolha] A câmera passou de plano único para 19 planos com transição em chicote. Estado e
pendências em `producao/testes/2026-12-16-bonecos-blocos/LEIAME.md`.

**16/12/2026, cena viva:** [minha escolha] motion graphics só na palavra certa (ventilação, cancelada, porta, Clec, grito) e sopro em cada transição. Vídeo enviado; espera a avaliação do usuário.

**16/12/2026, menina nova e acabamento:** [usuário] quer outra menina (dois testes, um por foto), testar outros olhos e bocas, textura em todos os
objetos, as características visuais de animação profissional no projeto e o cabelo do Kromo em wolfcut fluido (cores iguais). [minha escolha] a
menina com ombros e coxas cobertos. **Em aberto:** qual menina e qual modelo de rosto.

**Correção da menina (16/12/2026)** [usuário]: "A menina tá muito estranha. A cabeça enorme os olhos rosto e boca não estão combinando com ela. Ela é
mulher está muito grande horizontalmente. tem que ser mais fina". Feito em `menina.afina()`: tronco com cintura, ombros, braços e pernas mais
finos e cabeça menor (medidas nas constantes do arquivo); rosto novo, o modelo 6 (`suave`/`suave`). Vale só para ela; os outros seguem no bloco clássico.

**Escolhas do usuário (16/12/2026):** "Menina de cabelo marrom... substitua a nina" (ela ainda não tem nome; no código continua `nina`); o wolfcut "ficou muito
volumoso" e, depois, o usuário pediu "Eu quero o kromo 1, do cabelo para cima. Mas arrume a parte de cima", entendido como o primeiro cabelo
(topete) com o alto refeito: `estilos.topete`. "Eu não quero boca assim nunca": a boca de anime (vermelha, em V, com um dentinho) foi apagada do
código e fica proibida. O rosto do Kromo continua o modelo 1.

**16/12/2026, vídeo do armário aprovado:** "Está ótimo o vídeo criado" [usuário], sobre a versão 2. Ela é a referência fixa do 3D em blocos. A skill
`kromo-blocos-3d` (`.claude/skills/`) foi criada com o padrão, as regras, a ordem de trabalho e os erros que já aconteceram.
Em aberto: o nome da menina e a versão final em 1080x1920 a 60 qps.

**16/12/2026, Ana, biblioteca e versão final:** [usuário] "Faça uma biblioteca visual também. A menina se chama Ana"; a versão final em 1080x1920 a 60 quadros foi
autorizada ("pode fazer"), com os planos de 11 s e 28 s corrigidos; "Depois de terminar sua tarefa, refaça o shorts do preso no armário com minha crush nesse estilo
3D". Biblioteca: `cerebro/biblioteca/kromo-3d/`, página https://claude.ai/artifact/HfGLUW5KK79wc3vFNJgFES. Para o Short: a narração do S04 (224 s) diz "Nina" em duas frases (aos 5,0 s e aos 217,5 s);
com a Ana, elas precisam ser regravadas.

**16/12/2026, duas sessões:** [usuário] "Eu preciso rodar o projeto do kromo 3D em sessão com ambiente local e ambiente na nuvem e eu qeuro que cada sessão desempenhe o que tem de melhor...
Elas precisam conversar e andar juntas. São ambas o mesmo projeto." e "Organize e crie nomes faceis de identificar". Substitui a regra de 10/12 (uma sessão por vez). Regras em
`COLABORACAO.md`; nomes: KROMO · PC e KROMO · NUVEM [minha escolha].

**16/12/2026, o S04 em 3D vai ao ar:** [usuário] "Short novo no ar" (pergunta da NUVEM: o S04 em 3D entra como Short novo ou fica só como teste?). O S04 3D com a Ana
será postado como um Short novo; o S04 em 2D continua no ar.

**16/12/2026, voz nova do Kromo no 3D:** [usuário] "Vamos mudar a voz do kromo também nesse novo modelo 3D" e "Mande modelos de vozes jovens rápidas do eleven v4. pode ser
vozes femininas também e pode ser em outros idiomas". A voz 3 continua nos Shorts 2D; no 3D, a voz sai de uma audição no modelo eleven_v4 (escolha do usuário).

**16/12/2026, a voz do Kromo no 3D:** [usuário] depois das audições ("Eu gostei do jeito que a voz 2 fala... queria o timbre da voz 7", "Quero que faça o teste
colocando a minha voz Arthur jovem 02 na entonação e expressividade da voz 2", "Gere mais um áudio mistura Arthur B um pouco mais rápido", "Adeque na mesma
velocidade de fala do Cutski") escolheu: "Quero que refaça antes o shorts do preso no armário com a minha crush. Use essa voz". A voz do Kromo 3D é o jeito
de falar do Matheus (eleven_v4) com o timbre da voz clonada do usuário "Arthur jovem 02" (Voice Changer), na velocidade do Custki (uns 7 sílabas por segundo,
pausas curtas). Receita: `roteiros/s04-preso-no-armario/narracao/03-kromo-3d/LEIAME.md`. Os Shorts 2D continuam com a voz 3.

**16/12/2026, a abertura e a voz do S04 em 3D:** [usuário] "Troca o áudio. A primeira cena eu quero que apareça de perto o rosto do Kromo e da Ana envergonhados" e "Eu quero na voz que
desenvolvemos da mistura acelerada Arthur jovem 03 com o Matheus". A abertura virou três planos de perto (os dois, o Kromo, a Ana). Na conta da ElevenLabs não existe "Arthur jovem 03"; a mistura
desenvolvida e acelerada é Matheus + "Arthur jovem 02", gravada em `narracao/03-kromo-3d`, e foi a usada [minha escolha, avisada ao usuário].
**16/12/2026, o som do S04 3D:** [usuário] "Eu preciso de uma música no fundo que chame mais a atenção e efeitos sonoros mais chamativos. A parte do audio é
extremamente importante... igual as que o ryex coloca nos vídeos dele. os efeitos sonoros também". Mandou um guia de áudio para testar e pediu: "Não salve esse
arquivo que eu te mandei por enquanto. Quero testar usar ele e se for bom a gente adiciona" (não está no repositório). Feito: `roteiros/s04-preso-no-armario/som-3d/`
e `ferramentas/mixar_som.py` (mapa de som preso às palavras). Esperando o ouvido do usuário.

**16/12/2026, som do S04 3D, versão 3:** [usuário] "Bem no começo tem um efeito sonoro. quero que substitua ele por um mais curto e mais fino tipo o som do
minecraft xp. Quero que troque a música de fundo por uma mais conhecida" e "Trocar as músicas". Feito: plim curto do Mixkit (271) no começo e as músicas mais
conhecidas do Kevin MacLeod (detalhes em `roteiros/s04-preso-no-armario/som-3d/LEIAME.md`).

**16/12/2026, som do S04 3D, versão 4:** [usuário] "O primeiro modelo de som que você me mandou está muito bom, só queria trocar a primeira música... o efeito
sonoro... do começo ficou bom..., mas quero ele mais alto. Na música do começo coloque a mesma música que o cutski e o Ryex usam", "A música é Numbers",
"tire o áudio da pessoa falando, quero só a música de fundo da música". A v2 é a base aprovada; plim 6 dB mais alto. A música é "Numbers" (TEMPOREX), com dono:
muda a regra "não copiar música das referências" a pedido dele; esperando o arquivo e avisado do risco de reivindicação no YouTube.

**16/12/2026, a Numbers no S04 3D:** [usuário] "Eu aceito o risco" (da reivindicação de direitos autorais no YouTube por usar "Numbers", do TEMPOREX, no começo).
Esperando o arquivo da música, mandado pelo usuário; depois: Demucs tira a voz, entra no 1º trecho do `mapa-som.json` e sai a versão final do som.

**16/12/2026, pasta de músicas e som final do S04 3D:** [usuário] "Está no Drive. Crie uma pasta para eu mandar músicas também. Está no canal histórias roblox".
Criada `Canais/Histórias Roblox/Músicas` no Drive (ID `1y9U3R01ZGM2UIM_g3ID0xWcc0gBAesVj`): músicas que o usuário mandar vêm de lá. Som final do S04 3D com
a Numbers sem voz no começo: Drive `Kromo entregas/2026-12-16-s04-3d-som-final-numbers.mp3` (fora do git, porque a música tem dono e o repositório é público).

**16/12/2026, som do S04 3D, versão 6:** [usuário] "Procure músicas livres no mesmo estilo também. Deixe a música Numbers mais alta no começo. Uns 40% mais alta".
Numbers +3 dB; 5 músicas livres do Mixkit no estilo dela em audição (detalhes no `som-3d/LEIAME.md`). Esperando a escolha do usuário.

**16/12/2026, som final do S04 3D:** [usuário] "Mantenha a Numbers no começo". O som final é a versão 6 (Drive, `Kromo entregas/2026-12-16-s04-3d-som-final-numbers-v6.mp3`).
As 5 músicas livres no estilo da Numbers ficam anotadas em `roteiros/s04-preso-no-armario/som-3d/LEIAME.md` para outros vídeos.

**16/12/2026, título do S04 3D [minha escolha]:** "24 HORAS TRANCADO COM A MINHA CRUSH 🔒" (3 a 6 palavras em maiúsculas, como pede o teste de 10/12; diferente do
título do S04 2D, que continua no ar). Pacote: `roteiros/s04-preso-no-armario/postagem-3d.json`.
- 16/12/2026 (PC): o Short S04 inteiro em 3D foi **aprovado**: "Está aprovado. Só o meu audio da narração tem que ficar mais alto. não está dando para ouvir direito" [usuário]. A voz passou de 7 para 14 dB, em média, acima da música e dos efeitos, com o mesmo volume final [medido]; vale como ponto de partida do som dos próximos vídeos 3D [minha escolha].

**16/12/2026, o Short S09 ("NÃO DURMA NESSA ILHA 😭"):** [usuário] "Nessa ilha, todo mundo que entra sai maluco... O kromo vai fugir do padeiro depois de pegar uma
rosquinha e vai acabar indo para ilha... O Kromo vai resgatar um menino que se perdeu a 20 anos na ilha... Melhore a minha ideia e adeque ao padrão da nossa skill".
Feito pelo cérebro do canal: `roteiros/s09-ilha-dos-sonhos/` (historia.md com o que melhorei e por quê, roteiro.md, narracao.txt). Falta o usuário escolher 2D ou 3D.

**16/12/2026, só 3D:** [usuário] "Os projetos em 2D eu vou parar por enquanto. Agora só vamos desenvolver projetos 3D". Os Shorts em 2D param (o S07 e o S08, que
esperavam imagens, ficam guardados como estão; nenhum pedido de imagem novo). Todo vídeo novo é 3D: história e voz na NUVEM, animação no PC
(skill `kromo-blocos-3d`), voz nova do Kromo e som pelo `mixar_som.py`. O S09 é o primeiro Short novo nesse caminho.

**16/12/2026, som do S09:** [usuário] primeiro "Não quero essas músicas. Use a numbers"; depois, ouvindo: "Eu escutei e até que gostei da música. Esqueça o prompt
anterior. Deixe assim por enquanto". O S09 fica com o "Hip Hop 03" (Mixkit, livre) na abertura, como estava (`roteiros/s09-ilha-dos-sonhos/som-3d/`).

**16/12/2026, a série "O LABIRINTO" (S10, episódio 1):** [usuário] "O próximo shorts vai ser uma ideia que vai pegar alguns vídeos... o kromo escapando de um
labirinto, estilo maze runner, scape 60 e jigsaw... homens encapuzados... uma voz misteriosa... 'isso não é um teste. Sobrevivam! Atrás dessa porta o labirinto
está esperando vocês'... Eu quero ver o roteiro como vai ficar porque eu não sei se esse vídeo vai seguir muito o nosso padrão de identidade de conteudo".
Roteiro do episódio 1 escrito (`roteiros/s10-labirinto-ep1/`), com a análise do padrão e a proposta de 5 episódios. Esperando o usuário ver; sem voz nem tarefa ao PC.

**16/12/2026, O Labirinto ep. 1 aprovado:** [usuário] "Eu gostei, mas eu quero que a consequência seja nunca mais poder voltar para casa. Aprovado". A regra da voz
virou "Quem não sair... nunca mais volta pra casa" (a série foi ajustada a isso). Voz, trilha e postagem prontas; tarefa 004 ao PC. `mixar_som.py` ganhou a
"voz_robo" (a sombra) [minha escolha].

**16/12/2026, S10, 2ª música:** [usuário] "Eu quero mudar só a segunda música de fundo que começa no segundo dezesseis mais ou menos. Precisa ser uma musica de
suspensa/ação". Trocada por "Volatile Reaction" (Kevin MacLeod), com Five Armies e Hitman em audição; o usuário escolheu: "Fica a opção 1" (a Volatile Reaction).
- 16/12/2026 (PC): versão final do S04 3D **aprovada para postar**: "O vídeo da crush ficou bom, pode postar" [usuário]. Passado à NUVEM.
- 16/12/2026 (PC), elenco do 3D [usuário]: "Os personagens não podem ter o mesmo cabelo do kromo. Teste e use variações" e "eu não quero que outro personagem use camiseta verde". O topete e a camiseta verde são só do Kromo, em todo vídeo 3D.

**16/12/2026, S04 3D postado:** [usuário, na conversa da KROMO · PC] "O vídeo da crush ficou bom, pode postar". Agendado por mim no próximo horário livre
(regra de 11/12): 17/12/2026 às 12h, https://youtu.be/9-0V0zITXr0. A versão final do PC tem a voz mais alta que a trilha v6 (o usuário aprovou o vídeo assim).
- 16/12/2026 (PC), horário do render [usuário]: "Eu vou deixar os vídeos do kromo para renderizar quando estiver dormindo" e "Só volte meia noite a produzir". Renders do canal de madrugada, umas 8 h; o usuário vai criar mais Shorts para encher esse tempo.

**17/12/2026, o volume da música no 3D:** [usuário] depois de ouvir o mesmo trecho do S04 nos dois jeitos: "Padrão A, música alta". O padrão do som 3D é o do
`mixar_som.py` (música −5 dB no mapa, uns 7 dB abaixo da voz em média, ducking de 4 dB, efeitos sem a baixa de 7 dB, −11 LUFS). A medida "voz alta" do PC
(uns 14 dB) fica só no S04 já agendado. Antes, na conversa do PC (16/12), ele tinha dito da v6: "Só o meu audio da narração tem que ficar mais alto. não está
dando para ouvir direito"; se isso voltar, o meio-termo é uns 10 dB [minha proposta].

**17/12/2026, o volume da música no 3D (mudou):** [usuário] "Deixa. mude para o padrão B. Musica mais baixa". Desfaz o "Padrão A" do mesmo dia. O padrão do som 3D
é o **B**, a medida do S04 aprovado: no mapa, `musica_db` −9, `duck_db` 10 e `efeitos_db` −7 (voz uns 14 dB acima do resto), −11 LUFS. S09 e S10 remixados assim.

**17/12/2026, loops perfeitos:** [usuário] "Crie loopings perfeitos de música... no estilo desses dois canais e mande para eu ouvir e procure na internet também".
Feito: 8 loops das músicas da pasta do usuário (com dono) e 5 criadas por mim em slowed + reverb a partir de músicas livres do Mixkit; ferramentas
`loop_perfeito.py` e `slowed_reverb.py`; catálogo em `producao/loops.md`; arquivos no Drive (`Músicas/Loops`). O canal "Sua Vida em 3D" usa
"S0N6F0RMYD34TH (Ultra Slowed)". Esperando o usuário ouvir e escolher.

**17/12/2026, as músicas dos vídeos 3D:** [usuário] "Use a numbers que o ryex usa e 7weeks and three days. Tem músicas que eu gostei, mas servem para outras coisas.
Burning memory, se o personagem ver um monstro horripilante ou vale da estranheza, libets delay para cenarios antigos preto e branco, warm nights também para coisas
creepy". Regra em `cerebro/musicas-3d.md`: fundo padrão = Numbers (a parte do Ryex) e 7 Weeks & 3 Days; as outras três para essas situações.
- 17/12/2026 (PC), elenco do 3D [usuário]: "Todas as mudanças que usamos para deixar o cabelo do kromo natural use nos outros bonecos"; "quero sempre personagens bonitos e com roupas bonitas"; os sequestradores do S10 em "estilo mafia" (o manto parecia "ceifadores e não sequestrador"). O capuz cinza ficou por baixo do chapéu porque a narração gravada diz "capuz cinza" [minha escolha].

**17/12/2026 (PC), voz do narrador no 3D (mudou):** [usuário] "Está bom, mas eu quero mudar a voz do narrador. Use a voz jovem roblox huss huss". A imagem do S09 e do S10 está aprovada. A voz do
Kromo 3D passa a ser a "Jovem - Roblox huss huss" (`OnEwwz38XcjRkhNk4du3`) no lugar da "Arthur jovem 02"; o resto da receita fica igual (Matheus, velocidade do Custki) [minha escolha]. S09 e S10 refeitos
(`narracao/02-kromo-huss/`, trilha remixada no padrão B). O S04 já agendado fica com a voz antiga. Falta o usuário ouvir as prévias novas.

**17/12/2026 (PC), voz e personagens do S09 e do S10:** [usuário] "Eu gostei das duas. Deixe a voz do killua, mas não descarte a outra. Provavelmente vou usar no futuro. Tem autorização. Pode melhorar".
A voz do Kromo 3D passa a ser a **"Killua"** (`2MC8tbiiH8EO6tQxvS7N`); a "Jovem - Roblox huss huss" (`OnEwwz38XcjRkhNk4du3`) fica guardada como a segunda voz aprovada. O usuário disse que tem autorização das vozes.
No S09, o Tito ganhou cabelo em camadas saindo do boné, jaqueta jeans com gola clara e jeans dobrado; a Dona Cida, cabelo prateado com coque, cardigã de tricô, blusa de renda, pérolas e saia florida.
Versões finais (1080x1920, 60 qps) na madrugada de 18/12.

**17/12/2026 (PC), S09 e S10 fechados:** [usuário] "Definido. Voz killua igual esse último vídeo que você mandou como novo padrão"; "Poste hoje o S10 às 18:00 e o amanhã o s09". Os dois começam com a "7 weeks & 3 days"
no acorde que o usuário mostrou numa gravação: na versão C do loop é `pos_s` **4,45** (antes entrava em 0, no meio da sequência de acordes) [medido pelas notas]. Vale para toda vez que a 7 Weeks abrir um vídeo.
O S10 sai em 1080x1920 a **30 qps**, e não 60, porque 60 não ficaria pronto até as 18h [minha escolha]; o S09 sai a 60 qps. Horário do S09: 18/12 às 18h [minha escolha].

**18/12/2026 (PC), identidade Kromo Lore em teste:** [usuário] "Os nossos vídeos não foram muito bem. Eu acho que vou testar melhorar nossa identidade de conteudo"; "Nessa nova identidade que vamos criar, eu quero testar usar essa biblia de produção audiovisual [...] O mais importante é você entender a parte do roteiro". As referências "The Leviathan" (lore maxing) e "Whirlpool" (its guest) foram medidas quadro a quadro e no som (`analises/08-loremaxing-itsguest/`), e a Bíblia (edição 2.4; o usuário mandou a 1.0, que é parte dela) foi preenchida em `cerebro/biblia/kromo-lore.md`. Os dois usam o mesmo molde de roteiro em 8 passos [observado], e o fundo fica a 3,4 e 6,6 dB da voz, contra 18 nos nossos [medido]. Nascem em teste a identidade de conteúdo **Kromo Lore** e a visual **Mundo Grande** [minha escolha], sem substituir nenhuma. O fundo mais alto vale só no teste: o padrão B (17/12) continua até o usuário decidir.
- **18/12/2026 — S11, "A ilha do rolo gigante" (1º teste do Kromo Lore)** [usuário: ideia, rolo do filme, prefeito, topo proibido, energia para a cidade, 1ª cena com zoom para trás]. [minha escolha]: rolo do mesmo tipo do filme, mas com desenho nosso (sem a cabeça esculpida); quem para "vira panqueca" de desenho, sem morte; o prefeito e o homem mais rico são a mesma pessoa; a regra escondida é que quem gira é o chão, não o rolo; o avô planta a pista. Roteiro em `roteiros/s11-ilha-do-rolo/historia.md`.
- **18/12/2026 — S11: voz Kile e duas versões de música** [usuário: "use a voz kile - jovem roblox. Faça duas versões. Use a música numbers de fundo e outra que eu coloquei no drive molina"; "A primeira cena tem que ser perto do rosto do kromo com a expressão facial dele de desespero. depois a camera vai afastando"]. Voz Kile (`YazSAF6k0vEUami9OEMw`) com os mesmos tempos da huss; mapas `som-3d/mapa-som-numbers.json` e `mapa-som-molina.json` (músicas com dono, só no Drive, fora do git; fundo a 5,8 e 6,7 dB da voz). O primeiro plano agora abre colado no rosto do Kromo em pânico e se afasta.
- **18/12/2026 — S11: voz Kile direto no eleven_v4** [usuário: "o audio que você gerou está ruim. use o modelo v4", "na melhor qualidade"]. Sem Voice Changer e sem acelerar (199 palavras por minuto); `narracao/kile-v4/`. Os planos seguem esta voz pelo `T()` do `producao/3d/s11-rolo/historia.py`. Som em WAV e vídeo com AAC de 320 kbps.
- **18/12/2026 — S11: a música é a molina, mais alta** [usuário: "Eu prefiro com a molina. Deixe mais alto"]. `som-3d/mapa-som-molina.json` com +3,5 dB: o fundo fica 3,3 dB abaixo da voz.
- **18/12/2026 — Regra da Numbers** (lida ERRADO como "versão cantada"; corrigida em 24/12: é **só o instrumental**) [usuário: "Sempre que usar a numbers, use sem o instrumebtal igual o ryex"]. Entendi assim: nunca o loop instrumental (`numbers-loop.wav`), e sim a música com a voz cantando, como o Ryex usa. A fala da pessoa do vídeo original continua de fora, como no S04. Se não for isso, corrigir aqui.
- **18/12/2026 — Regra: toda voz no eleven_v4 ou no modelo mais novo e mais humano** [usuário: "sempre gere audios do eleven v4 ou do modelo mais recente e humano que tiver"]. A fala é gerada direto na voz escolhida, sem Voice Changer (que deixou o áudio "ruim" no S11) e sem acelerar.
- **20/12/2026 — Regra: o objeto gigante aparece logo no começo** [usuário: "Mostre o rolo mais cedo. Eu preciso nos primeiros 3 segundos já mostrar o rolo gigante" e "Eu quero que esses objetos gigantes que vamos fazer nos vídeos apareçam mais rápido na tela para prender a atenção do espectador"]. Vale para todo vídeo: o objeto gigante da história (no S11, o rolo) aparece na tela já no 1º quadro, ou no máximo até os 3 s. No S11 a abertura agora começa de baixo, colada no rosto do Kromo, com o rolo enorme atrás.
- **20/12/2026 — S11: a molina só no instrumental** [usuário: "O áudio Molina é só o instrumental"]. A voz cantada foi tirada com o Demucs (`htdemucs`, duas faixas). O arquivo fica no PC, fora do git (`%LOCALAPPDATA%\kromo3d-cache\musica\molina-instrumental.wav`), porque a música tem dono. O fundo continua 3,3 dB abaixo da voz.
- **20/12/2026 — S11: a voz um pouco mais rápida** [usuário: "Deixe um pouco mais rápido"]. As pausas ficaram mais curtas (até 0,12 s, e 0,4 s nas marcadas) e a fala ficou 7% mais rápida (`narracao/kile-v4-rapida/`, 121 s, 218 palavras por minuto). Abre exceção ao "sem acelerar" de 18/12, porque o pedido foi explícito.
- **20/12/2026 — Regra: render leve** [usuário: "ele já está muito grande de tamanho. Não renderize o rolo todo e nem um monte de personagens daqui para frente"]. Só se monta o que a câmera vê. No S11 isso quer dizer um braço do rolo em vez de três, e uns 17 mil bonecos na frente dele em vez de 195 mil. A vista da ilha inteira saiu da abertura. O vídeo também sai mais leve: CRF 23 e AAC de 256 kbps.
- **20/12/2026 — S11: apagar depois de postar** [usuário: "Depois de terminarmos e postarmos, apague esse vídeo pois ele está muito pesado"]. Pendente: depois que o S11 for postado, apagar o vídeo de teste do Drive (`Kromo entregas/s11-teste-rolo-gigante.mp4`) e a cena pesada do PC (`render-s11/cena-s11.blend`, 2,6 GB).
**17/12/2026, a 7 Weeks no ritmo da Numbers:** [usuário] "Quando usar a música 7weeks e 3days acelere ela no mesmo ritmo da numbers". Medido: Numbers 94,0 BPM e
7 Weeks 92,5 a 94,5 (quase iguais). Feitas 3 versões em loop (A +1,85% exato, B +12%, C +25% mais aguda) e mandadas em audição; vale a A até ele escolher.
Escolha do usuário: **"C"** (17/12/2026): a 7 Weeks entra nos vídeos 25% mais rápida e mais aguda (`seven_weeks-acelerada-C-loop.wav`).

**17/12/2026, a 7 Weeks no S09 e no S10:** [usuário] "Aplica no S09 do labirinto e depois pode deixar o numbers nos outros". Entendido como: a 7 Weeks (versão C) na
abertura do S09 e do S10 (O Labirinto, ep. 1), e a Numbers como fundo dos próximos [minha leitura]. Trilhas no Drive (`Kromo entregas/2026-12-17-s09-som-7weeks.mp3` e
`...-s10-labirinto-ep1-som-7weeks.mp3`), fora do git.

**17/12/2026, quando algo for bloqueado:** [usuário] "Mude essa seguranca da sessão ou me pergunte se você precisar entrar em algo em vez de simplesmente não usar".
Regra: quando um site ou serviço barrar o acesso, eu aviso e pergunto ao usuário (ele entra, baixa ou libera), em vez de só desistir. A trava de segurança da sessão eu não
mudo: driblar a proteção contra robôs de um site (como a do Pixabay) vai contra as regras do próprio site, e não depende da permissão do usuário [minha escolha].
Caminho para o Pixabay: o usuário baixa e põe na pasta Músicas do Drive; o resto é automático.

**17/12/2026, S09 e S10 finais:** a voz nova do PC ("Jovem - Roblox huss huss") e a abertura com a 7 Weeks foram feitas ao mesmo tempo; as trilhas finais juntam as
duas (Drive `Kromo entregas/2026-12-17-s09-som-voz-huss-7weeks.mp3` e `...-s10-labirinto-ep1-som-voz-huss-7weeks.mp3`). O usuário pediu: "Termine suas tarefas e
mude de sessão".

**17/12/2026, S10 hoje às 18h e S09 amanhã:** [usuário, no chat do PC] "Poste hoje o S10 às 18:00 e o amanhã o s09". Recado do PC: a voz dos dois é a **"Killua"**
(escolha do usuário; a huss fica guardada) e o vídeo do PC já sai com a trilha certa (não usar as trilhas "voz-huss" do Drive). Como o vídeo do S10 chega perto das
17h20, o pacote ganhou `"folga_min": 15` (o `youtube.py` aceita agora uma folga menor que 2 h quando o usuário pede; o padrão continua 2 h).
- 17/12/2026: S10 (O Labirinto, ep. 1) agendado para 17/12 às 18h no Kromoverso, https://youtu.be/ssDoMg_B5_c, como pedido ("Poste hoje o S10 às 18:00 e o amanhã o s09" [usuário, pelo PC]). O vídeo chegou às 17h49; enviado com folga de só 11 min (`folga_min` 5, exceção deste pedido; o padrão continua 2 h). Voz Killua e 7 Weeks já dentro do vídeo do PC. Legenda própria enviada. S09: amanhã, 18/12.
- 18/12/2026: vídeos da RECRIAR/KuBo nunca saem em cópia compactada: "Tem que postar a versão inteira, não quero que poste se for a versão compactada nunca" [usuário, pela RECRIAR · PC]. O "Exército das IAs" só sai com o arquivo inteiro (304.916.775 bytes); a cópia leve foi descartada.
- 18/12/2026: "Exército das IAs" no KuBo: "Publicar quando chegar" [usuário, no chat da NUVEM]. Só a versão inteira (304.916.775 bytes); sai uns 8 min depois do envio (publicação marcada), legenda junto; o comentário fixado fica com o usuário no Studio.
- 18/12/2026: "Exército das IAs" enviado ao KuBo com o arquivo inteiro (304.916.775 bytes), legenda e playlist Shorts: https://youtu.be/VYP38l98-G0, abre 17/12 às 22:24 (Brasília). Comentário para fixar fica com o usuário no Studio.
- 18/12/2026: S09 (NÃO DURMA NESSA ILHA) agendado para 18/12 às 18h no Kromoverso, https://youtu.be/adj1H3RZhO4, com legenda ("o amanhã o s09" [usuário, pelo PC]). Voz Killua, som do PC; créditos do mapa de som; linha da 7 Weeks corrigida para "loop acelerado".
- 21/12/2026: qualidade dos Shorts no YouTube. Medido: envios em 1080x1920 (S09 7,1 Mbps a 60 qps; S04 3D 8,2; S10 10; 2D 4,8 a 5,8); a perda vem da recompressão do YouTube. Proposta de exportar em 1440x2560 com 30 a 40 Mbps: "Manter como está" [usuário]. A receita de exportação não muda.
- **20/12/2026 — Regra: GPU sempre que der, CPU o mínimo** [usuário: "Use sempre que puder a gpu e evite esforçar a cpu sempre."]. No Cycles: OptiX com o limpador de ruído na placa, um Blender por vez, `-t 4` e prioridade baixa. O quadro do S11 caiu de uns 12 s para uns 5 s, com a imagem igual [medido].
- **20/12/2026 — S11: rolo maciço e chão novo** [usuário: "Melhore o chao e tire esse cinza do rolo... ele tem que parecer um cilindro maciço de pedra"]. A tampa lisa da ponta virou pedra irregular; a pista usa duas terras do Poly Haven misturadas, manchas largas e pedrinhas de verdade (`producao/3d/s11-rolo/solo_e_ponta.py`).
- **20/12/2026 — Regra: resolver gargalo sem perguntar, sem comprometer o resto** [usuário: "Não precisa me consultar para poder resolver isso. Só não quero que você tome decisões e acabe comprometendo outras partes"; e "Está usando a capacidade toda da minha máquina? Se não, use"]. Substitui a CPU limitada de mais cedo: máquina toda liberada, com a placa em primeiro lugar. Toda otimização é comparada quadro a quadro com a cena original. No S11: `leve.py` junta imagens e materiais repetidos, as ondas só andam onde o mar aparece e rodam dois renders juntos: de 12 s para uns 1,8 s por quadro, imagem igual [medido].
- **21/12/2026 — S11 completo entregue** (2 min 01 s, 720x1280, 30 qps, 74.463.266 bytes; Drive `Kromo entregas/s11-completo.mp4`). Falta o usuário avaliar. Na revisão, 7 planos foram refeitos (`refaz.py` e `refaz2.py`): a câmera ia em linha reta com arranque lento e o corredor a alcançava (saía do quadro ou era atravessado). **Para plano com gente correndo, a câmera se calcula quadro a quadro na referência que gira** (`mundo_de`) [minha escolha]. A legenda agora escreve KROMO (a voz lê "Cromo").
- **21/12/2026 — Render em paralelo:** cada Blender do S11 reserva uns 21 GB de memória; dois ao mesmo tempo só cabem sem outro projeto pesado aberto. Em 20/12 às 23h43 os dois pararam juntos; causa provável, não confirmada: falta de memória com outro render no PC [observado].
- 21/12/2026: S11 em 720x1280 não sai às 12h: "Esperar 1080p" [usuário, no chat da NUVEM]. O PC renderiza de novo em 1080x1920; nada do S11 se apaga antes disso.
- 21/12/2026: mudança de sessão: "Sempre que eu pedir para mudar de sessao, eu quero que voce mude de sessão para mim, Sempre" [usuário]. Eu mesmo crio a sessão nova (create_session), depois de salvar o estado; regra no CLAUDE.md.
- **21/12/2026 — S11 aprovado, mas só vai ao ar em 1080x1920** [usuário: "Está aprovado..."; depois, "Não será postado em 720p, vai esperar chegar no 1080 para postar, depois apaga"]. O PC refaz em 1080 e a NUVEM posta; a cena pesada, o vídeo e as cópias só são apagados depois de público. **Vídeo final do canal é sempre 1080x1920**; 720 só para prévia.
- **21/12/2026 — Mudar de sessão:** "Crie a nova sessão sempre que eu pedir para mudar de sessão" [usuário]. A própria sessão termina ou registra as tarefas, faz o push e abre a nova.
- **21/12/2026 — S11 às 18h de hoje** [usuário: "Postar às 18h"]: assim que chegar a versão 1080x1920 do PC. Se não chegar a tempo, avisar (não escolher outra hora).
- 21/12/2026 [PC]: S11 refeito em 1080x1920 (mesma cena, câmera, luz e som do vídeo aprovado em 720) e público às 18h: https://youtu.be/NgdyyP7ZI3E [usuário: "Não será postado em 720p"; "Postar às 18h"]. Render em 3 h com dois Blenders (`fatia-1080.sh`). A limpeza pedida espera o ok do usuário, porque a permissão automática barrou o apagamento.
- 22/12/2026 [PC]: S11: "Deixe só o arquivo final. Apague as prévias" [usuário]. O `s11-final-1080p30.mp4` fica no Drive; `s11-completo` e as 4 prévias foram para a lixeira do Drive.
- **21/12/2026 — Três ideias de Shorts 3D guardadas** (S12 cidade no céu, S13 muro da dança, S14 linha do roubo), nas palavras do usuário, em `ideias/banco-de-ideias.md`. O S12 já tem roteiro e voz. Logo depois o usuário mudou a ordem: "deixe essasa histórias salvas. Eu quero criar uma história com um monstro gigante primeiro" [usuário]. O próximo Short é o do monstro gigante.
- **22/12/2026 — S15 "A criatura que canta"** (ideia do usuário, nas palavras dele em `roteiros/s15-a-criatura-que-canta/historia.md`). O rosto da criatura fica **nosso** e não o da Momo (aprovado: "Rosto nosso" [usuário]): a Momo tem dono e virou a "Momo challenge", que o YouTube derruba. As crianças que somem voltam no fim (sem morte). Voz Kile v4 gerada (132 s). Tarefa 005 para o PC.
- **22/12/2026 — S15: rosto da criatura nosso, não o da Momo** [usuário: "Rosto nosso"].
- **22/12/2026 — S15: roteiro aprovado** [usuário: "está aprovado o roteiro"].
- **22/12/2026 — S15: a canção da criatura é a Isabella's Lullaby, mais assustadora** [usuário: "use a canção isabella lubally, mas deixe um pouco mais assustadora"]. Duas versões (A e B) mandadas para ele escolher; receita em `roteiros/s15-a-criatura-que-canta/som-3d/LEIAME.md`. A melodia feita por código ficou guardada.
- **22/12/2026 — S15: testar dois fundos** (Molina e Burning Memory), a canção na **versão A**, entrando direto no trecho dos 28 s quando ela canta [usuário]. Duas mixagens mandadas para ele escolher (`roteiros/s15-a-criatura-que-canta/som-3d/`).
- **22/12/2026 — S15: fundo Molina** [usuário: "Fundo Molina"]. Trilha final no Drive: `Kromo entregas/2026-12-22-s15-som-final-molina.mp3` (133,0 s, −11,4 LUFS).
- **22/12/2026 — S15: o fundo muda para a Burning Memory** [usuário: "Eu quero o burning memory"], no lugar da Molina. Trilha final: Drive `Kromo entregas/2026-12-22-s15-som-final-burning.mp3`. A da Molina fica no Drive, mas **não vale**.
- 22/12/2026 [PC]: S11: cena, quadros e provas de `Kromo3D/render-s11/` apagados do PC ("Pode" [usuário]); 22 GB liberados.
- 22/12/2026 [PC]: **Realismo é para cenários e paisagens; os personagens seguem o nosso padrão** [usuário: "O realismo é principalmente para cenários e paisagens. O monstro eu quero que você faça não use o realismo. Crie um modelo inspirado no que eu te mandei, mas em 3D de boneco"; e, sobre o Kromo e os outros virarem realistas: "Não. Mantenha a produção de acordo com o nosso padrão criado. Use as bibliotecas criadas e o que já foi definido até agora"]. A criatura do S15 com olhos 3D saltados foi recusada ("não estão legais"); a nova é boneco de blocos (`producao/3d/s15-criatura/criatura.py`), inspirada na imagem que o usuário mandou: magra e comprida, pele cinza-esverdeada, vestido escuro rasgado, cabelo preto até a cintura, olhos claros com olheira e riscos escuros, sorriso comprido demais. Modelo realista do Sketchfab: descartado.
- **22/12/2026 — Regra: nunca apagar o vídeo pronto**, em todas as sessões e em todos os projetos [usuário: "Na regra sobre apagar os arquivos, eu quero que você sempre deixe o vídeo pronto sem apagar. Apenas isso. Em todas as sessões e em todos os projetos"]. Na limpeza, só saem cenas, quadros, testes, prévias e cópias; o vídeo final fica. O `s11-final-1080p30.mp4` (Drive, `Kromo entregas`) fica guardado.
- 22/12/2026 [PC]: **Criatura do S15: 3D detalhado, não boneco Roblox** [usuário: "Está legal, mas eu não quero ela estilo boneco Roblox"; "Quero um rosto assim. O cabelo bem detalhado e descabelado"; "Os olhos e boca tem que ser 3D, não podem ser desenhados por código"]. Base: "Ghost Woman A-Pose" (fluxium3d, Sketchfab, CC BY 4.0; crédito na descrição), fora do git. `producao/3d/s15-criatura/criatura_ghost.py`: pele pálida e fria, boca aberta cortada na malha com cavidade e dentes 3D, órbitas afundadas com olhos 3D pretos, fios de cabelo soltos. O boneco de blocos (`criatura.py`) fica guardado. Os outros personagens seguem no padrão de blocos.
- 22/12/2026 [PC]: **Criatura do S15 = modelo B (mulher + SCP-096)** [usuário: "Quero o modelo b. ajuste o cabelo. tem alguns cabelos saindo do olho e da testa"]: corpo do SCP-096 Remodeled (Sealife Fan 3, CC BY 4.0; personagem do SCP Wiki, CC BY-SA 3.0), longo, curvado, braços junto do corpo, boca escancarada da referência, sem sangue; cabelo preto molhado que nasce só no couro cabeludo e deixa o rosto livre; vestido cinza rasgado. Código: `producao/3d/s15-criatura/criatura_scp.py` (modo `mulher`). Créditos em `producao/3d/s15-criatura/CREDITOS.md`.
- 22/12/2026 [PC]: **Criatura do S15 aprovada** [usuário: "Eu gostei assim"]: modelo B com a cabeça inclinada uns 60 graus, cabelo preto liso caindo reto com colisão no corpo (rosto e testa livres), couro cabeludo escuro cortado num plano liso na linha do cabelo, 9 mil fios. `producao/3d/s15-criatura/criatura_scp.py mulher`. Medido: em 1080x1920 e 64 amostras, uns 10 s por quadro de perto com cabelo e 8,5 s sem (cerca de 20% a mais), mais uns 5 s para montar os fios.
- 22/12/2026 [PC]: **S15, primeira cena aprovada com ajustes** [usuário: "Aprovado, pode seguir para o resto do S15. só deixe a camera um pouco mais rápida só nesse inicio. coloque um olho assustador como de alguém que fica observando e coloque cor na lingua e dentro da boca. coloque dentes também"; "Eu quero que ela se mexa no começo do video também. pequenos movimentos estilo tique e espasmos"; "os olhos redondos são simpaticos, preciso criar estranheza"; testados os olhos todos pretos, escolheu "o molde que você fez dos olhos sem serem os pretos"]. Na criatura (`criatura_scp.py`): olhos leitosos com pupila de ponto, um maior que o outro, que seguem a câmera (o segundo atrasado, olhar torto); olheiras fundas; dentro da boca vermelho-escuro, língua rosada e dentes 3D pontudos nas duas arcadas; `espasmos()` (trancos da cabeça e do pescoço, pausa, volta, tremidinhas); cabelo, dentes e olhos presos ao osso da cabeça. Opção guardada: `CRIATURA_OLHOS=preto`. Na `cena1.py`: câmera mais rápida no começo, tiques nos primeiros 5 s, janela maior e aberta (o vidro refletia a lâmpada), névoa sem faixa no céu.
- 22/12/2026 [PC]: **Criatura de longe = modelo bem simples, só a sombra dela** [usuário: "Quando ela estiver de longe, substitua por um modelo bem ruim que só lembre a sombra dela, a maior parte vai ser a visão na cidade"]. Nos planos em que ela aparece longe (na névoa, vista da cidade), entra uma versão leve (silhueta: corpo simplificado, poucos fios grossos, sem dentes nem olhos); o modelo completo só de perto. A maior parte do S15 é a vista de dentro da cidade.
- 22/12/2026 [PC]: **S15 vira projeto paralelo; história nova na frente** [usuário: "esse projeto vai ter que ficar em paralelo por conta do tamanho dele. Vamos fazer um projeto na frente que demore menos e no tempo que a placa de vídeo estiver livre, voce vai fazendo ele"]. O S14 (linha do roubo) não foi o escolhido; o usuário ditou o **S16, o muro das múmias** (nome provisório): Kromo infiltrado entre múmias que cavam um muro gigante, a joia roubada que suga a vida delas, o rico que vive 500 anos, o Kromo rouba a relíquia. Texto inteiro no recado `coordenacao/mensagens/para-nuvem/20261222-1720-historia-nova-s16-muro-das-mumias.md`. Também: S15 com espasmo já no quadro 1 ["um espasmo literalmente no começo do vídeo"] e o Kromo deixou de sair preto ("o kromo está preto"; a casca do contorno fazia sombra nele no Cycles, agora só vale para a câmera).
- 22/12/2026 [PC]: **S16, visual da primeira cena** [usuário]. Monstros no estilo Roblox: zumbis (referência "Zombies Chase Sounds" no Drive) e múmias de olhos vermelhos ou amarelos, com chifres; gigantes no meio (o mesmo boneco 1,35 vez maior, mais forte, ferramenta grande na mão ou nas costas). Monstros animais realistas foram testados e recusados ("acho que vai ficar estranho"). De longe, bonecos simples só com o formato e as cores; os completos só perto da câmera ("De longe use modelos ruins para não pesar o render"). Muro em anel em volta de uma cidade de deserto falsa, feito com o kit "Desert Fortress" (Walls, Towers, Gates; Sketchfab, CC BY), escolhido entre 12 opções ("Troque o muro pelo kit. 1,2,3"), só no trecho que a câmera vê; a cena 1 nunca mostra o alto do muro nem a cidade. Areia de deserto realista (referência "If You Fall The Sand Takes You") com dunas pequenas, nada liso. Câmera da cena 1: nasce no chão ao lado de um zumbi gigante, sobe mostrando a horda e o muro, desce nos que cavam. Código em `producao/3d/s16-mumias/` (`gente16.py`, `muro.py`, `preparar_kit.py`). Créditos a passar à NUVEM: o kit Desert Fortress (3 modelos) e, se usados, "Stone Wall Nr.1" (3DandVR).
- 22/12/2026 [PC]: **S16, cena 1 aprovada** [usuário: "Aprovado, pode seguir"]: prévia de 6,3 s (190 quadros, 720p) com o muro do kit Desert Fortress, as dunas pequenas e a câmera saindo do lado do zumbi gigante (`muro.py --cena1`). As próximas cenas esperam o roteiro e a voz da NUVEM; enquanto isso a placa volta para o S15.
- 22/12/2026 [PC]: **Ordem dos projetos** [usuário]: o S17 (artefato de gelo; história no recado `coordenacao/mensagens/para-nuvem/20261222-2300-...`) entrou como urgente, mas o usuário voltou atrás: "vamos fazer o projeto do deserto primeiro" (confirmado: "S16 primeiro"). Ordem: S16, depois S17; o S15 nos intervalos da placa. Também: textura de pedra no chão da sala da joia e ouro lavrado no pedestal ("coloque uma textura no suporte da joia e no chão"; "está otimo assim"). Opinião pedida sobre render direto na qualidade final: o PC sugeriu aprovar cada cena por fotos (e prévia pequena nas cenas de movimento difícil) e renderizar a cena já em 1080 [proposta].
- 23/12/2026 [PC]: **S16, som** [usuário]: o PC fez o roteiro e a voz ("Gere o aúdio também"; Kile v4, 1.031 créditos); fundo trocado para o instrumental da 7 Weeks & 3 Days (versão C) do começo ao fim ("Eu quero com o instrumental da música 7 weeks e 3 days"); a 7 Weeks sempre entra no ponto bom do loop (pos_s 4,45, a regra de 17/12 que o PC tinha esquecido) e mais alta, desde o primeiro quadro (musica_db −3, duck 7) ("A música precisa ser mais alta e já estar no primeiro momento"). Regra também em `cerebro/musicas-3d.md`.
- 23/12/2026 [PC]: **S16, correções depois da primeira versão** [usuário]: "Os zumbis e mumuias não cavam a parede" → uma fila encostada no muro cava de verdade (picareta bate na pedra, pó e lascas; `gente16.anima_cava`, `muro.FILA_D`); "não deixe todos os monstros cavando [...] coloque alguns levando as pedras também, outros só andando" → atrás da fila uns carregam pedras para longe do muro, outros andam e o resto espera apoiado na picareta (`muro.multidao`, modos cava/parado/anda/carrega). "quando o kromo rala o joelho o zumbi não olha para ele" → o zumbi gigante para, vira, se curva e olha para o Kromo sentado chorando (curativo no joelho) e volta a cavar. Óleo e túnel ("muito falso. parecem cenas 2d") → óleo escorrendo na parede, translúcido e brilhante, jogado do alto do muro fora do quadro ("jogue de um lugar que não de para ver na camera"); cratera de areia, areia voando, jato d'água com espuma ("deixe o jato d'água assim"). Livro "tem que parecer um livro com coisas escritas" → páginas escritas à mão (Ink Free) com o manual e a regra número 1, e o desenho da múmia. Pó: "parecem robos. tem que dar movimeto [...] olhar para os bracos sumindo" → somem primeiro as mãos e os braços, o boneco levanta o braço e olha, treme, os joelhos cedem, a cabeça por último. Zumbi: "A cara do zumbi não é de triste" → pose `zumbi` triste (sobrancelhas caídas, boca para baixo), em todos.
- **23/12/2026 — S16 agendado** para 18h [usuário, no chat do PC: "Posta hoje as 18:00"]: https://youtu.be/MfabU4pFUmc. Título "EU VIVO NO MEIO DOS MONSTROS 😭" [minha escolha]. Falta o nome do autor do kit Desert Fortress na descrição.
- **23/12/2026 — S18 "A corda mais longe"** (história do usuário nas palavras dele, em `roteiros/s18-a-corda-mais-longe/historia.md`), antes do S15 e do S17 [usuário]. Estilo da referência "My Heel Wouldn't Lift", sem copiar a raiz nem a árvore. Monstro careca no clima do SCP-096, mas desenho nosso. Acrescentei o ancião salvando todos pelo sinal dos três puxões e pelo moinho (ninguém é devorado). Voz Kile v4 (134,7 s, uns 2.336 caracteres); som provisório com a Burning Memory. Tarefa 006 para o PC.
- **23/12/2026 — S18: roteiro e trilha aprovados** [usuário: "Pode seguir"]. Som final: Drive `Kromo entregas/2026-12-23-s18-som-final-burning.mp3`.
- **24/12/2026 — S19 "Quem leva a gente toda noite"** [usuário: "Crie uma história com uma reviravolta que deixe as pessoas de boca aberta..."; o Short do Custki "NÃO OLHE PARA TRÁS" é só exemplo]. Reviravolta [minha escolha]: o gigante que rouba gente é o dono, a cidade é de brinquedo e o Kromo é um boneco; no fim, a mãe diz que amanhã chega o cachorro. Voz Kile v4 (102,7 s, uns 1.869 caracteres) e som com a Warm Nights. O YouTube barrou o download do exemplo.
- **24/12/2026 — S19 aprovado** [usuário: "Gostei muito"]. Primeira cena [usuário]: "a primeira cena é a cidade, no fundo metade do rosto de uma criança com uma cara no aspecto vale da estranheza e com espamos e tique. sua cara tem que gerar estranheza e ele tem que estar feliz/empolgado. Depois a camera vai se movimentar e ir para o kromo". O exemplo do Custki foi estudado (Drive). Som final no Drive (`2026-12-24-s19-som-final-warm.mp3`). Tarefa 007 para o PC.
- **24/12/2026 — S20 "Escolha uma porta"**, antes do S18 e do S19 [usuário: "Antes desses eu quero fazer um outro antes... quero só mudar os desafios e os personagens, mas preserve a ideia. Um vai ir para uma escola, o outro para um cruzeiro e o outro para a sala final cheia de portas"]. Referência "Pick A Door With Them!" (Jake's World, Drive), transcrita e vista; dela só a ideia. Nosso: Léo (escola com a Inspetora de pescoço que estica), Teteu (cruzeiro, concurso de pesca, vira isca), Kromo (salão das portas); o peixão engole a Inspetora. Voz Kile v4 (130,2 s, uns 2.463 caracteres); som com a Numbers (refeito só com o instrumental, regra de 24/12), padrão B.
- **24/12/2026 — S19: a Molina no começo e a batida na reviravolta** [usuário: "No s19 quero no começo a música molina. eu preciso que bem na reviravolta caia o looping dessa música"]. A Molina (instrumental) vai até 33,4 s, antes da batida dela; a Warm Nights segue no suspense; silêncio em "A mão abriu"; a batida da Molina (35,55 s da música) cai em 66,7 s, em "Não tinha montanha". Som novo no Drive; a versão da Warm Nights não vale mais.
- **24/12/2026 — REGRA: a Numbers é SEMPRE só o instrumental** [usuário: "SEMPRE que usar a música numbers é só o instrumental. regra!!!!! Já disse isso antes"]. A leitura de 18/12 ("versão cantada") estava errada e foi corrigida no `CLAUDE.md`, no `cerebro/musicas-3d.md` e nos roteiros. O S20 foi refeito com a Numbers instrumental.
- **24/12/2026 — S19: a Molina começa direto no loop, sem a introdução** [usuário: "no s19 eu quero que a música já inicie no looping. sem essa mini intodução que tem na música original"]. Som v2 no Drive (`2026-12-24-s19-som-final-molina-v2.mp3`); a batida da reviravolta continua em 66,7 s.
- **24/12/2026 — S19: só a Molina, sem outra música no meio** [usuário: "Eu não quero que você coloque essa outra música no meio. deixe só uma música e faça a adequação necessária para acertar o looping no momento de reviravolta"]. A Molina toca do começo ao fim já no loop (a partir de 74,57 s da música), e a pausa natural dela (130 a 141 s) cai na crise. A batida que volta depois da pausa (141,15 s) cai em 66,7 s, em "Não tinha montanha". Som v3 no Drive.
- **24/12/2026 — S20: som aprovado com a Numbers só instrumental, 8% mais alta** [usuário: "S20 mantem o numbers, mas 8% mais alto"] (+0,67 dB). Som final no Drive (`2026-12-24-s20-som-final-numbers.mp3`). Tarefa 008 para o PC, antes do S18 e do S19.
- **24/12/2026 — S20: teste com a voz dos amigos um pouco diferente** [usuário: "Mude levemente as vozes dos amigos do kromo para eu ver"]. Sem gastar créditos: Léo +2 semitons e Teteu −2 semitons, só nas falas deles, com os tempos iguais (`roteiros/s20-escolha-uma-porta/narracao/vozes_amigos.py`, `narracao-vozes.mp3`, `som-3d/mapa-som-vozes.json`). Esperando o usuário ouvir; o som do Drive ainda é o de uma voz só.
- **24/12/2026 — S19 som v4** [usuário: "No S19 o começo do vídeo tem que ser o looping. esse pedaço que você colocou no começo tem que vir antes da reviravolta e quando a reviravolta aparecer, o looping volta junto"]: o loop da Molina (35,5 s da música) abre o vídeo; em "Naquela noite, eu não dormi" (50,5 s) entra o trecho de 74,57 s; em 66,7 s ("Não tinha montanha") o loop volta. No Drive: `2026-12-24-s19-som-final-molina-v4.mp3`.
- **24/12/2026 — S20: vozes dos amigos invertidas** [usuário: "Inverta a voz mais grave para o leo e a mais fina para o teteu"]: Léo −2 semitons, Teteu +2 semitons (teste; esperando o ok para trocar o som do Drive).
- **24/12/2026 — S19: duas versões do som** [usuário: "A transição do s19 ficou muito brusca. Tem que parecer natural e que é a própria música. Faça duas versões. uma tentando arrumar e a outra só com a música normal no fundo (com o looping já no começo e instrumental)"]. **A:** uma emenda só, em 50,2 s, no tempo da batida, com 1 s de mistura; a batida volta sozinha em 66,6 s ("Não tinha montanha"). **B:** a Molina normal desde o loop, sem emenda. Mapas `som-3d/mapa-som-A-emenda.json` e `mapa-som-B-normal.json`. A v4 continua no Drive para o PC até o usuário escolher.
- **24/12/2026 — S19: som escolhido, versão B** [usuário: "Versão B"]: a Molina instrumental normal, do loop até o fim, sem emenda. No Drive: `2026-12-24-s19-som-final-molina-B.mp3`. As outras versões não valem.
- **24/12/2026 — S19: a versão B acertou a reviravolta** [usuário: "A versão B ficou perfeita, o looping caiu bem na parte que ele descobre a verdade. Você errou na medição do lugar onde colocar o looping"]. Lição [observado]: o "looping" da Molina de que o usuário fala é o ponto que caiu por volta de **102 s da música instrumental** (a B começa em 35,5 s e chega lá aos ~66,6 s do vídeo), e não a batida que eu medi em 35,55 s nem a de 141,15 s. Da próxima vez, mandar opções e deixar o ouvido do usuário escolher, em vez de confiar só na medida.
- **24/12/2026 — S20: a terceira porta** [usuário: "Quando a gente for montar na cena que o kromo abrir a terceira porta que é a que ele fecha rápido, coloque um monstro de costa que vira a cabeça rápidamente 180 graus, sem mexer o corpo"]. Na história e na tarefa 008.
- **24/12/2026 — S20: vozes dos amigos aprovadas** [usuário: "Aprovo as vozes"]: o Léo −2 semitons (mais grave) e o Teteu +2 (mais fino). Som final no Drive: `2026-12-24-s20-som-final-numbers-vozes.mp3`.
- **24/12/2026 — S18: monstro escolhido** [usuário, sobre a foto do corpo do SCP-096 remodelado com a cabeça menos tombada: "Gostei desse"]. Vale o `producao/3d/s18-corda/monstro_scp.py`; o modelo do DiploDog (`monstro_sf.py`) fica como reserva. Créditos (Sealife Fan 3, CC BY; SCP Wiki, CC BY-SA 3.0) na descrição, em `producao/3d/s18-corda/CREDITOS.md`. **S15 liberado para postar** [usuário: "Pode postar o do monstro que canta"]; recado à NUVEM.
- **24/12/2026 — S17: gigante escolhido** [usuário, na sessão KROMO · PC: "golem de espinhos para o S17"]: o golem 6 das fotos em 1080, "Massive Deformed Snow Ice Golem With Long Arms" (Pigcraft, Sketchfab, CC BY 4.0), `kromo3d-cache/s17/golem.blend` pelo `preparar_golem.py` (padrão 6). O gigante de blocos de gelo sai. Crédito em `producao/3d/s17-gelo/CREDITOS.md`. **S15 vai ao ar hoje às 19h** [usuário: "Mande ele postar as 19. Eu vou dar o aceite por lá"].
- **24/12/2026 — Ordem: S18 primeiro** [usuário: "S18 primeiro", depois de perguntar "Qual o s18 e o s20 mesmo?"]. Fila do PC: S18 (tarefa 006) → S20 (008) → S19 (007); depois o S15 e o S17.
- **24/12/2026 — S15 agendado para 20h** [usuário: "Era para você ter postado!!! Posta hj as 20"]: https://youtu.be/20_SMLdGzFY. O pedido era para 19h; eu esperei o aceite no chat da NUVEM e o horário passou.
- **24/12/2026 — S16: autor do kit Desert Fortress** (pelo PC): Nicolai Kilstrup, CC BY 4.0. Falta pôr na descrição do S16 no YouTube.

- **24/12/2026, S15 bloqueado no mundo todo** pela reivindicação da "It's just a burning memory" (The Caretaker) [observado no Studio, print do usuário]. [usuário: "Vamos ter que trocar a música"] e depois: "Coloque a música seven weeks instrumental loop. Coloque a música da criatura mais alta e num ponto que ela a voz dela está fazendo alguma melodia". A Burning Memory sai dos vídeos (S15 e S18).
- 24/12/2026: o usuário apagou o S15 bloqueado (20_SMLdGzFY) [usuário: "Não, já apaguei. Falou que a música não pode"].
- 24/12/2026: o S15 refeito foi publicado na hora, e não às 12h do dia seguinte [usuário: "Não é 12:00!!!!! É agora"; "Posta agoraaaaaa"]. Público às 20h09: https://youtu.be/uya2ZDBxsLs. **Lição:** quando o vídeo substitui um que já devia estar no ar, publicar na hora, sem esperar o próximo horário.
- 24/12/2026 (25/12 UTC): o S15 refeito está com retenção perto de 50% [usuário: "Mas a retenção está muito baixa. Perto de 50%. Acho que o monstro é muito feio e está assustando"]. "Faça de novo o som do S18"; "Vamos trocar o monstro e repostar o S15"; "Deixe ele privado". O S15 (uya2ZDBxsLs) ficou privado às 21h15; o S18 ganhou som novo com a 7 Weeks C [minha escolha, como no S15].
- 24/12/2026: a criatura nova do S15 é a **gigante do mar** [usuário: "Gigante do mar"]: mulher enorme de blocos saindo da água, cabelo longo azul-escuro, pele azul-clara, olhos ciano brilhando, sorriso calmo de boca fechada. Tarefa 009 para o PC.
- 24/12/2026: a gigante do mar do S15 é **ciclope**, um olho só [usuário: "Coloque um ciclope"].
- 24/12/2026: a narração do S15 fica como está [usuário: "Pode manter assim"]; a gigante do mar tem **3 olhos**, não é mais ciclope [usuário: "Na verdade quero um gigante com 3 olhos"].
- 24/12/2026: o S15 (gigante do mar, tarefa 009) vai antes do S18 [usuário: "Faça o S15 antes do S18"]. Fila do PC: S15 → S18 → S20 → S19 → S17.
- 24/12/2026: o gigante do S15 v2 é o "John McStrong" (Jungle Jim, CC BY) no estilo vale da estranheza: sorriso esticado com dentes, olhos arregalados, cabeça de lado, pele de cera, camisa cinza lisa, tiques e espasmos [usuário: "Use esse outro modelo aqui. Deixe ele no estilo Vale da estranhezas", "Quero uma camisa neutra", "Tem que ser um sorriso e olhar estranhos", "Sim está bom assim"]. Código: producao/3d/s15-criatura/vale.py.
- 24/12/2026: o S15 v2 vai ao ar às **7h30 de 25/12/2026** [usuário: "Eu quero que você poste 7:30 da manhã. Está entendo. Da última vez você não seguiu minha ordem"].
- 25/12/2026: S15 v2 pronto no Drive às 4h10 (`Kromo entregas/2026-12-25-s15-final-v2-1080p30.mp4`, 132,9 s, −11,3 LUFS); recado à NUVEM para postar às 7h30. Na madrugada [minha escolha]: cena 1 com névoa pintada (8 s por quadro, contra 60 s da névoa de volume); só os planos em que o gigante aparece foram refeitos (teste de visibilidade); olhos acesos com força 0,8 e sem clarear a pele; pose parada com espasmos por cima; som refeito do `mapa-som-seven.json`.
- 25/12/2026: S18, o goblin #4 todo preto (`producao/3d/s18-corda/goblin.py`): pele preta fosca, dentes e unhas marfim [minha escolha, para o sorriso aparecer]. O modelo não tem esqueleto e vem de braços abertos: para animar precisa de um esqueleto feito no Blender. Foto enviada para aprovar.
- 25/12/2026: S15 com a gigante nova no ar às 10h31 (https://youtu.be/ZISJvsDIN-s) [usuário: "Posta hoje 10:30 o s15"]. Era para 7h30 (recado do PC de 24/12, 23h20, com a ordem do usuário), mas a NUVEM só viu às 10h25 [usuário: "Porque você não viu. Está com defeito? Não está se comunicando? Isso não pode acobtecer"]. **Lição:** a NUVEM só lê recados quando está numa conversa; o PC precisa tocar a campainha (send_message para a sessão "KROMO · NUVEM") e, quando houver horário marcado, a NUVEM precisa de uma checagem agendada de hora em hora.
- 25/12/2026: S18, goblin só com o corpo [usuário: "tira essa roupa da perna dele. deixe só o corpo"]: saem faixas das pernas e braços, armaduras e o pano da cintura; ficam corpo, dentes e unhas. Esqueleto montado por código (`goblin_rig.py`: 20 ossos, pesos automáticos, costuras soldadas) [usuário: "Sim, pode montar o esqueleto"].
- 25/12/2026: S18 público às 15h04 (https://youtu.be/prjajp9Cpyg) [usuário, pelo PC: "posta agora já"]. Título "NUNCA SOLTE A CORDA 😭".
- 25/12/2026: **identidade 2D apagada** [usuário: "a identidade visual 2D do kromo pode apagar claude, porque agora so vamos fazer videos 3D"]. A identidade 3D atual fica **guardada sem mudanças**, com nomes claros: conteúdo "Kromo Lore — fábula de mundo estranho (3D)" e visual "Mundo Grande — 3D de cenas grandes e pesadas" [usuário: "Não mexa nessa identidade visual e de conteudo que criamos, porque podemos usar no futuro e deixe ela salva com nomes que sejam faceis de entender o que se trata"]. Em proposta: **"Cenas Leves — 3D com foco na história"**, no jeito do Baseplate [usuário: "Eu quero testar uma nova identidade visual... O ponto principal é dar mais foco nas histórias do que em cenas pesadas de renderizar... Ainda quero imagens com muita qualidade, textura profundidade, luz, sombra e detalhes"]. Primeira olhada em `analises/08-baseplate/LEIAME.md`.
- 25/12/2026: S20, Léo e Teteu mudam [usuário: "o léo tem que ser um menino descolado e moreno, estilo jogador dos eua de futebol americano e o theo um menino loiro"]: Léo moreno no estilo jogador de futebol americano; Teteu loiro (o nome segue Teteu, como na narração gravada).
- 25/12/2026: **regra das roupas** [usuário: "Você faz umas roupas genéricas sempre. use modelos e estilos de bonecos que as pessoas estão usando ou jogam no roblox da vida real. use isso como regra para gerar as roupas"]: toda roupa de personagem segue um estilo de avatar que a galera usa de verdade no Roblox (streetwear largo, roupa em camadas, moletom oversized, calça cargo ou jeans largo, tênis grosso, correntes, fone no pescoço, e-boy/grunge, soft boy, preto e cinza em alta). Nada de camiseta e calça genéricas. Sem marca nem texto na roupa; sem gastar Robux.
- 25/12/2026: **REGRA: as ações dos personagens têm que ser reais** [usuário: "Use como regra. no vídeo da corda você errou feio. eu não assisti o vídeo e esse erro foi meu, mas você não está aprendendo. No vídeo as ações dos personagens são falsas e elas precisam ser reais. se ele falou que as pessoas estão segurando a corda, então ele tem que segurar a corda. no vídeo o boneco atravessa a corda e não encosta. no vídeo fala que puxou a vila inteira e você colocou cinco personagens. é uma vila, coloque pelo menos de 20 a 30. o velho puxou as pessoas. a corda e as pessoas tem que parecer serem puxadas pela corda. Você não está fazendo o básico que são as ações dos personagens condizerem com a ação deles"]. Conferido no S18 [observado]: a corda atravessa o Kromo (11,5 s e 102 s); "segurar a corda" sem mão na corda (20 s, 23 s); "todo mundo" com uns 6 bonecos (66,5 s); "o ancião amarrou" sem o ancião (106 s); "o vento puxou" só com o moinho parado e borrado (108,5 s); "depois dez" com 2 bonecos deitados (112 s); "a vila inteira" sem nenhuma pessoa, só monstros (113 s). A NUVEM postou sem olhar: agora existe `ferramentas/conferir_acoes.py` e a conferência é obrigatória antes de postar (`cerebro/postagem.md`).
- 26/12/2026: o S18 fica como está, com os erros de ação, porque já está postado [usuário: "deixe assim, porque já está postado"]. A NUVEM recomendou não repostar: o S18 tinha 30.085 visualizações e 1.048 curtidas em 6h30 [medido]. O usuário mandou a "Kromo-Revisao-Final" (revisão externa dos 14 métodos, 16 achados), guardada em `docs/recebidos/revisao-metodos-2026-12-25/` [usuário: "Não substitua ainda o método que temos por esse novo. quero que você me diga o que achou dele"]. **Nada dos métodos foi mudado.**
- 26/12/2026: **as 3 correções da revisão dos métodos foram feitas** [usuário: "Pode fazer as 3 correções, mas se precisar quero poder voltar para o método anterior em caso de emergência"]: (1) os programas de áudio, de resumo e os lotes não apagam arquivos alheios, não dizem "pronto" quando falham e contam cortes certo (planos − 1); (2) `cerebro/3d/ficha-de-planos.md`, com a ação física, o contato e o número de pessoas em cada plano; (3) a regra V-01 da Kromo Lore sem "um plano por frase". **Volta de emergência:** ramo `claude/metodo-anterior-2026-12-26` e cópias em `docs/metodo-anterior-2026-12-26/` (como voltar: LEIAME de lá).
- 26/12/2026: **o nome é "frame a frame"** [usuário: "Você está com uma mania de falar medição quadro a quadro. A regra é frame a frame!!!!!"]. Pedidos do mesmo dia [usuário]: "agora analise os vídeos do Baseplate [...] Gere a identidade visual e de conteudo dos vídeos dele no drive"; um estudo de todas as referências de Roblox ("quais dos vídeos usam o mesmo estilo de roteiro ou de história, quais ganchos são usados, quais as formas eles usam para prender a atenção [...] analise também ganchos já validados em outros vídeos"), somado à Kromo Lore ("use a identidade de conteudo do kromo lore para agregar o estudo"); "Organize o drive também por canal" (feito: 40 vídeos movidos, nada apagado, `docs/drive/`); "manda o render fazer a história dos 3 amigos e das portas" (recado ao PC, S20).
- 26/12/2026: **REGRA: sinceridade acima de agradar** [usuário: "Nunca concorde comigo para me agradar; eu preciso de sinceridade na sua opinião. Não concorde caso eu esteja errado ou imcompleto no raciocionio"] (já pedido em 25/12: "lembre da regra de nunca me agradar nas respostas se isso afetar na sinceridade"). Não estava salva; entrou no `CLAUDE.md`.
- 25/12/2026: S20, Léo e Teteu aprovados [usuário: "deixe o léo mais claro. depois pode seguir"]: Léo moreno claro (#b07a52), camisa de time justa, faixa num braço, corrente, jeans largo; Teteu loiro, um pouco mais fino que o Kromo e da mesma altura [usuário: "o teteu está largo. faça ele um pouco mais magro que o kromo e da mesma altura"].
- 25/12/2026: S20, Inspetora (dark academia), peixão de blocos e monstro da terceira porta (goblin do S18, só a cabeça vira) aprovados [usuário: "aprovado, pode seguir com os cenários"].
- 25/12/2026: **regra dos modelos** [usuário: "Eu prefiro que você use modelos prontos no caso do tubarão e outros objetos nesse projeto e nos próximos. esse tubarão pode deixar assim, mas mande sempre para eu aprovar pelo menos essas duas opções. geradas nesse estilo de blocos e modelos prontos"]: para criatura ou objeto novo, mandar sempre pelo menos duas opções para aprovar, uma feita em blocos por código e uma com modelo pronto e grátis (Sketchfab, Poly Haven). Preferência dele: modelo pronto. O peixão de blocos do S20 fica como está.
- 25/12/2026: S20, objetos [usuário: "Eu quero a porta por código, o alarme da escola modelo pronto é melhor, mas queria vermelho. se nao tiver, use o cinza mesmo. os outros dessa lista o modelo pronto"]: porta em blocos (código); sinal da escola = modelo pronto pintado de vermelho; navio, privada, vara de pesca e celular = modelos prontos (Sketchfab, CC BY).
- 26/12/2026: a regra da sinceridade vale para todas as sessões de todos os projetos [usuário: "essa da sinceridade é para todas as sessões de todos os projetos"]. Entrou no `~/.claude/CLAUDE.md` desta sessão e no script de preparo do ambiente "Canal-Hist-rias-Stickerman" (aprovado pelo usuário no cartão). Os outros ambientes (Canal-Filosofico, Default, Projeto-v-deos, melhoramento-de-marca) só podem ser mudados de dentro de uma sessão deles.
- 26/12/2026: feitos a análise frame a frame dos 7 Shorts do Baseplate (`analises/08-baseplate/identidade.md`) e o estudo das 43 referências de Roblox somado à Kromo Lore (`analises/09-referencias-roblox/ESTUDO.md`). Identidades novas **em teste** no catálogo: conteúdo "Nesta Cidade" e visual "Cenas Leves" (agora medida). **5 acréscimos à Kromo Lore propostos**, esperando o ok: a vez do herói antes de 10 s, número na regra, caso anterior com nome, a regra acontecendo e o Kromo reagindo nos 2 primeiros segundos, e a última frase curta. [usuário: "As expressões faciais são um dos pontos principais que eu preciso que você entenda e faça uma gama de expressões na biblioteca visual. elas são exageradas e o formato dos elementos do rosto ajudam na expressão"]: pedido ao PC de 16 expressões; folhas de referência no Drive (`Referências/Baseplate/frames-expressoes`).
- 26/12/2026: **identidade visual fixa + perfis de conteúdo por tipo de história** [usuário: "Não vamos juntar tudo em uma identidade, isso vai deixar confuso. Vamos separar da seguinte forma. A identidade visual quase não muda. Já a identidade de conteudo muda bastante de um para o outro. Vamos separar de um jeito que a gente use o melhor tipo de perfil e estilo para cada tipo de história"; "Deixe a identidade do kromo lore separada"; "por enquanto vamos começar fazendo no estilo terror com virada. Não exclua os outros tipos de história"]. As 4 regras visuais que ele escolheu do estudo: "O dinamismo vem de coisas se mexendo"; a regra ou a bizarrice na imagem e a narração no primeiro frame; as expressões exageradas pelo formato dos elementos; "a regra acontecendo e o Kromo reagindo, no mesmo frame, antes de 2 segundos". Arquivo: `cerebro/perfis-de-historia.md`.
- 26/12/2026: **correção da velocidade da fala** [usuário: "A parte da quantidade de palavras por minuto, confira se está certo, porque ele fala em ingles e o kromo é em portugues"]. Ele tinha razão: em sílabas por segundo, enquanto fala, o Kromo (7,5 a 7,9) é igual às referências em português (7,5). A diferença é só a pausa (75% de fala no S18, contra ~85%). "Falar mais rápido" saiu das propostas. **Correção da cor**: só o S18 ficou apagado (0,30), por causa da névoa cinza; o S11 tem 0,48 e o S15, 0,63 [medido]. Exemplos mandados [usuário: "Eu quero entender melhor a parte da cor que você falou de ser apagada. mande exemplos para eu ver"].
- 26/12/2026: **identidade visual × identidade de conteúdo, separadas certo** [usuário: "Você está misturando as coisas. [...] Identidade visual é somente aquilo que mexe na estética, cor, luz, sombra, detalhes dos personagens, como eles são feitos, estilo e outros que eu não sei citar agora. Identidade de conteudo é tudo aquilo que está relacionado com a história e como elas aparecem para o espectador. Movimento de camera, cortes, dinamismo, transicão, ritmo, movimento de personagens [...] Tudo isso que você está colocando no visual, na verdade é identidade de conteudo"]. As 4 regras foram para o conteúdo. Arquivos: `cerebro/identidade-visual.md` (novo) e `cerebro/identidade-de-conteudo.md` (era `perfis-de-historia.md`). O item 3 (expressões) tem duas metades: o **desenho** de cada expressão (a boca em "O", as lágrimas) ficou no visual, por ser "como os personagens são feitos"; o **uso** das expressões na atuação ficou no conteúdo. Kromo Lore e Mundo Grande não foram mexidas, mesmo misturando câmera e cortes.
- 26/12/2026: [usuário: "cada estilo de vídeo que criarmos terá uma skill diferente. E cada skill vai ter uma identidade de conteudo e identidade visual [...] separe por formato de história: terror com virada (Baseplate, KirbyFloats, Zennik); desigualdade com um herói que é a exceção (Ryex, Loremaxing); aventura (SensBlox, OddlyBlox); comédia (os TikToks)"; "eu não quero que você mexa agora nessa skill [kromo-blocos-3d]"]. Feitos: as 4 análises frame a frame por formato (`analises/10-formatos/`) e o catálogo mestre (`cerebro/catalogo-de-identidade.md`: itens C01–C30 e V01–V15, o método para extrair cada um e as bíblias onde guardar). **Erro da NUVEM:** comecei a criar as 4 skills sem o ok; o usuário parou: "Não pedi para você criar skill. eu falei que elas serão criadas, mas ainda tenho que revisar os métodos antes. Como você cria um negócio antes de eu revisar?". As pastas ficaram vazias e saíram. Depois o usuário disse: "Agora que criou deixa assim, depois a gente arruma quando chegar o arquivo revisado". **Lição:** "vai virar uma skill" é o plano, não a ordem de fazer; perguntar antes de criar o que depende de revisão. Pedido seguinte [usuário]: um prompt para outra IA revisar a lista de itens, os métodos, as bíblias e se a divisão é a melhor.
- 26/12/2026: o catálogo de identidade foi **refeito completo** [usuário: "Quer dizer que se eu pegar um filme de holliwood todas as informações visuais, de conteudo e audio vão conseguir serem expressas em só 45 classificações?"; "Obvio que voce refaz. Caralho que mania de mandar informação incompleta porra"]. Agora são **205 itens em níveis**: 70 visuais, 119 de conteúdo (25 de som, na área C-I) e 16 de produção. Saíram de todas as listas da Bíblia 2.4, das nossas medidas e do que um filme grande usa. Cada item traz o método (F1 a F14), o status (automático, semi, manual, sem ferramenta) e onde se guarda. O som ficou dentro do conteúdo [minha escolha], e pode virar uma 3ª identidade se o usuário quiser. 8 ferramentas faltam e estão listadas. **Lição:** entregar completo; quando houver uma fonte maior (a Bíblia), partir dela, não resumir.
- 26/12/2026: **o som virou a 3ª identidade** [usuário: "Terceira identidade"]. Arquivo novo `cerebro/identidade-sonora.md`, com as regras de voz, música, efeitos e mixagem que já valiam e a conferência da fala em sílabas. No catálogo, as áreas S-A a S-F somam 25 itens. Contagem final: 70 visuais, 94 de conteúdo, 25 sonoros e 16 de produção.
- 26/12/2026: S20, mudanças depois de ver o vídeo [usuário: "eu não gostei do relogio. tem que ser o mesmo estilo de relógio de bomba/cronometro. E no começo já tem que aparecer o relógio rápido, ai vai descer 1 segundo, depois eles vão olhar uns para os outros meio que em choque e assustados"; "O capitão do barco tem que ser assustador. pelo menos uns 3 metros. use algum modelo pronto"; "coloca A, B e C"; "Deixe o contador em cima das tres portas e eu quero um design estranho nas paredes dessa primeira sala. nesse estilo meio backrooms vale da estranheza com aspecto infantil"; capitão: "pode ser esse pirata"]: cronômetro de bomba digital (feito por código) em cima das portas e pendurado no salão; A, B e C nas portas; a sala do começo no estilo sonho estranho (referências em producao/3d/s20-portas/referencias/); capitão = "Zombie pirate" (Sketchfab, CC BY) com 3 m.
- 26/12/2026: ordem do PC [usuário: "pode seguir nessa ordem, s20, s19, s17"].
- 26/12/2026: S20, mais mudanças [usuário]: "Não é para por a bomba. é so o relogio" (só o visor digital); "Na porta da saida da sala do kromo tem que ter o relogio" (relógio no arco da porta de saída); "quando o leo empurrar o kromo, ele tem que cair"; "tire esses tufos de mato solto na sala. se for colocar grama poe uma graminha rasteira e organizada"; "tem um momento no começo que a camera vira e fica tudo branco. Não quero" (sem chicote no começo); "deixa o A, B e C 40% maior e com aspecto de pintado na porta".
- 26/12/2026: S20 [usuário]: "As fechaduras não parecem fechaduras. Eu já falei para pegar modelo pronto!!!!!!!!" (cadeados "Padlock & Key", Sketchfab CC BY, sem a marca escrita); "Quando o kromo abre as portas não da para ver nada e as portas fecham rápido e sozinho em cima dele, não pode"; "na neve, a camera tem que mostrar um lugar cheio de neve"; "na da piscina de bolinhas eu quero que apareca uma privada em cima de um morrinho de terra, com grama verde baixinha; um campo aberto relaxante. E ele vai fazer um comentário confuso do tipo: hmmmmm, o q que isso ta fazendo ali?" (fala nova gerada na voz Kile v4, no lugar de "A segunda, numa piscina de bolinhas", mesmo tempo); "a parte transparente é só a que liga a sala do kromo com a do leo" (porta vermelha numa parede); "Eu quero que o pescoço da inspetora pareça borracha"; tubarão: "o pescoço dela tem que passar de baixo do teteu, mas ela teleporta... ela é levada parecendo um bloco rigido"; "Atrás da porta final que passam os três, eles tem que voltar para a sala pequena do começo".
- 26/12/2026: S20 [usuário]: "Faça as letras 70% maiores. eu quero que a diretora fique parada. so a cabeça dela se estica. igual o braço de borracha do luffy. Os cadeados nao podem ficar voando, faça uma tranca para eles. o campo que vai ficar a privada tem que ser realista. grama com detalhes parecendo o mais real possível. use modelos prontos. a neve também"; sobre o mar atrás da porta C: "já falei que não gosto desse aspecto rodado em código que parece mau feito. o problema não é rodar em código, mas da a impressão de mau feito"; **"Mande as fotos para mim, porque não quero você errando de novo"** (regra: fotos de teste para ele ANTES de qualquer render).
- 26/12/2026: troca de sessão [usuário: "Vamos continuar o projeto em outra sessão. use a skill"].
- 26/12/2026: **as 4 skills por formato foram criadas pela revisão** [usuário, ao mandar `Kromo-Revisao-Identidades.zip`: "Para as novas skills vamos usar esse arquivo. pode preencher e fazer elas"]: `.claude/skills/terror-com-virada/` (em uso, piloto), `desigualdade-heroi-excecao/`, `aventura-sobrevivencia/` e `comedia-meme/` (guardadas). Cada uma tem `SKILL.md` (o que carregar, molde, regras próprias de conteúdo, visual e som, rotina antes de entregar, o que não copiar, pendências) e `biblia-do-formato.md` (os 19 campos do perfil, os 15 controles da Bíblia C4 com escolha, cena e sinal de excesso, e a ficha C5). A ordem de autoridade, o jeito de escolher o formato e o modelo de manifesto ficam em `cerebro/formatos/LEIAME.md`. A revisão inteira está em `docs/recebidos/revisao-identidades-2026-12-26/`. A `kromo-blocos-3d` e a Kromo Lore não mudaram [usuário]. Pendentes do usuário, escritos em cada skill: os cortes de cada formato (propostas), texto em placas no 3D, o pedido de inscrição na história, o final escuro do terror, as 3 falas do S20 e os conflitos do achado R09 (reação em todo plano × planos de detalhe; reação antes de 2 s e duração geral × comédia). Até ele decidir, a regra geral vale [minha escolha].
- 26/12/2026: **correções de achados críticos da revisão** [minha escolha, porque a rotina das skills depende delas]: R03, `ferramentas/conferir_acoes.py` versão 2 (lê a fala da narração e a do `transcrever_local.py`, junta palavras de ação próximas num momento sem descartar nenhuma, 6 frames por momento sem esticar a imagem; teste `ferramentas/test_conferir_acoes.py`); R04, `ferramentas/mixar_som.py` mede o pico verdadeiro no arquivo final e abaixa até ≤ −1 dBTP, dizendo quanto saiu do alvo (no mapa do S18: −1,2 dBTP e −11,8 LUFS, 0,8 LU abaixo do alvo); R24, o mixador mostra a configuração e para se o mapa não disser `musica_db`, `duck_db`, `efeitos_db` e `lufs_final` (o mapa do S04 não diz `efeitos_db`: precisa de `--aceitar-faltando` ou do campo). 154 testes passam.
- 26/12/2026: **a revisão é a nossa bíblia de produção audiovisual, padrão a partir de agora** [usuário: "deixe essa como a nossa nova bíblia de produção audiovisual. use como padrão nosso a partir de agora. sempre que for analisar um video referencia... qualquer coisa relacionada a produção audiovisual"]. Resumo operacional em `cerebro/biblia/BIBLIA-PADRAO.md`; texto inteiro em `docs/recebidos/revisao-identidades-2026-12-26/`. Como a própria revisão manda preservar a Bíblia 2.4, a 2.4 fica como base que ela corrige; onde divergem, vale a revisão, menos onde ela manda manter a 2.4 ou uma decisão do usuário [minha leitura, avisada ao usuário].
- 26/12/2026: **os programas foram ajustados à bíblia padrão** [usuário: "essa biblia precisa ser usada junto com programas. faça uma lista e ajuste de acordo com a necessidade da biblia"; "depois mande essa lista e o prompt que eu vou mandar para o revisor"]. A lista com a situação dos 46 achados está em `ferramentas/BIBLIA-PROGRAMAS.md`: 28 corrigidos, 5 parciais, 1 pendente do usuário (R09) e 12 abertos, quase todos em documentos. Novos: `biblia_comum.py` (definições comuns), `avaliacao_humana.py` (F12), `manifesto.py` (R45, R05), `linha_do_tempo.py` (2ª mudança), `verificar_dependencias.py` (R25). Ajustados: F1 a F8, F10, F11, `resumo_referencias.py`, `mixar_som.py` e os scripts dos formatos. 226 testes passam. O F1 no Stone Maker deu os mesmos 31,7 cortes por minuto da revisão. O prompt para o revisor está em `docs/prompt-revisao-programas.md`. As medidas antigas não se comparam direto com as novas sem medir de novo [medido].
- 26/12/2026 (sessão nova do PC, fotos de teste do S20) [usuário]: "ela continua atravessando a vara de pescar. Eu já disse como regra que objetos que interagirem não podem ser assim. tire ela de cima da vara" → a Inspetora no navio passou para (12,6; −5), longe da vara (que fica em y = 0), e o caminho da cabeça foi mudado para o pescoço não cruzar a vara. "deixe a neve branca" → o material da neve (snow_02) vai quase todo para branco, com o relevo mantido.
- 26/12/2026: **terror com virada: 17 a 26 cortes por minuto** [usuário: "use os 17 a 26"]. É o grupo médio do formato (sem o Baseplate, o terror medido fica em 17,0; o S18 teve 17,7). Como chegar nele, pela medição de ritmo do mesmo dia (`analises/10-formatos/ritmo-da-montagem.md`): corte no fim da frase por padrão, dentro da frase só nas rajadas (detalhes do monstro, reações), planos de duração variada, sem aceleração forçada no fim. Registrado na skill `terror-com-virada` (SKILL.md e biblia-do-formato.md) e avisado ao PC.
- 26/12/2026: **programa de ritmo e coluna Função na ficha** [usuário: "Criar os dois"]. `ferramentas/medir_ritmo.py` (teste `test_medir_ritmo.py`) mede a ficha, o esboço ou o vídeo pronto: cortes por minuto contra a regra do formato (terror 17 a 26: falha), cortes no fim de frase contra o acaso, variação da duração, planos curtos e longos, plano mediano por quinto, e cortes no meio da frase em plano que não é rajada (avisos). A ficha de planos (`cerebro/3d/ficha-de-planos.md`) ganhou a coluna **Função** (regra, reação, detalhe, explicação, caso, pista, escada, ponto-baixo, virada, eco, respiro); corte no meio da frase só em `detalhe` ou `reação`. Na ficha do S18 [medido]: 17,4 cortes por minuto (dentro), mas 0% de planos curtos e 55% com mais de 3 s, contra 11% e 16% nas referências de terror, e variação 0,44 contra 0,72: o número de cortes estava certo e a mistura de durações não.
- 26/12/2026: **o S20 fica como está; as mudanças valem dos próximos em diante** [usuário: "Não precisa. deixa o s20 assim. vamos mudar os proximos daqui para frente"]. No S20 não se aplicam: a reescrita das 3 falas quase traduzidas da referência, as propostas da análise de aventura (abertura, relógio, cortes nas ligações, pausas), a conferência de ritmo (`medir_ritmo.py`) nem a coluna Função. A partir do próximo Short: a skill do formato, os 17 a 26 cortes no terror, a ficha com Função, o `medir_ritmo.py` antes do render e nenhuma fala com o mesmo sentido e forma de uma referência.
- 26/12/2026: S20, fotos de teste aprovadas para o render [usuário: "pode renderizar"].
- 26/12/2026: **próximos Shorts** [usuário: "O próximo eu quero que você faça inspirado no the diver, mas em vez de ser um submarino quero que seja um espantalho e a regra é se a pessoa não voltar para a vila até as 20:00"; "depois quero o seguinte: Essa cidade é a mais bonita do mundo. tudo iluminado e lindo. Vai ter um plot twist de quem é a bateria que ilumina a cidade. Em baixo o chão é de vidro, mas ninguém sabe porque é tampado com tapete. O Kromo tira o tapete e vê uma esteira gigante e milhares de pessoas correndo para iluminar a cidade"]. **S21 "O espantalho das oito"** (terror com virada): texto escrito (`roteiros/s21-o-espantalho-das-oito/`); do The Diver vem só a estrutura; as duas cópias, a escolha e o narrador culpado ficam de fora, porque são a história do original [minha escolha, avisada ao usuário antes da voz]. **S22 "A cidade mais bonita do mundo"**: ideia registrada; o chão de vidro com tapete e gente embaixo é a imagem central do Short do Dusk (Ilf-ug-SFX0), então a NUVEM propôs trocar só a forma de descobrir (luzes que piscam no ritmo de passos; os moradores são a bateria, de noite, dormindo) [proposta]. Sobre as 3 falas do S20: "tá suave isso dai, relaxa" [usuário]: ficam.
- 26/12/2026: **S21 vai para a floresta; o S22 ganha gente morando embaixo** [usuário: "vamos trocar o espantalho e eu quero que seja uma floresta porque eu queria guardar o milharal para outra história"; "na segunda eu acho mais legal serem outras pessoas em baixo. como se eles morassem em baixo. e a pessoa que corresse mais rápido podia subir e morar na cidade de cima. o prefeito escondia tudo isso"]. S21 agora é **"O guarda da floresta"** (`roteiros/s21-o-guarda-da-floresta/`): o monstro é o Guarda da Floresta (tronco, musgo, lanterna no rosto, relógio no peito) e o castigo é virar boneco de madeira [minha escolha]; o milharal e o espantalho estão guardados (`ideias/banco-de-ideias.md`). S22 **"A cidade mais bonita do mundo"** (formato desigualdade): texto escrito; a descoberta é pelo bueiro dourado, não pelo chão de vidro com tapete, por ser a imagem central do Short do Dusk [minha escolha, avisada].
- 26/12/2026: **S22 guardado; S23 "Os dois do Tico" no lugar** [usuário: "deixe esse s22 para depois. ta meio estranho ainda. depois eu vou lapidar melhor"; "no lugar dele. vamos fazer um no estilo the diver de que se voce sumir, aparece voce e um clone seu. mesmo enredo, mas mudar o mergulhador e o mar por outra coisa"]. **Exceção à regra "não copiar história", pedida pelo usuário só para este vídeo:** o enredo do The Diver fica; o lago vira a mina, o mergulhador vira o Minerador, e nomes, objetos e todas as falas são novos (`roteiros/s23-os-dois-do-tico/`). A geração das vozes do S21 e do S22 foi interrompida pelo usuário antes de salvar arquivo; nenhuma voz foi gravada.
- 26/12/2026: S20 v2, pedidos do usuário depois de ver o vídeo: (1) capitão [usuário: "O capitão ta muito parado. Ele tem que se mexer mais para parecer uma pessoa. Deixe ele com 2,5 metros e eu quero que troque. Coloque um capitão com cara de humano mas no estilo vale da estranheza. O mesmo que fizemos com o gigante"]: o mesmo modelo e tratamento do gigante do S15 (`s20-portas/capitao_vale.py`), de suéter azul-marinho e quepe; (2) voz [usuário: "É impressão minha ou a voz do Kromo está diferente?" → "Mantenha a voz do jeito que saiu. Não altere nada"]: a voz do S20 fica como está; (3) abertura [usuário: "O começo tem que ser a reação do Kromo e dos amigos e depois ir para o relógio. Faça igual a introdução do vídeo referência do Jake's world"; "as expressões deles são mais exageradas e os personagens são mais vivos e movimentam mais. Coloque so nesse começo esse movimento e expressividade maior"]: P01 close do Kromo acordando no chão, susto, recuo mostrando os amigos; P01b os três se debatendo diante das portas; P02 o relógio; mais movimento e expressão só em P01, P01b e P03.
- 26/12/2026: **S20 v2 volta para o PC antes de postar** [usuário: "pede pro PC corrigir a escola antes"]. Na conferência das ações, "A escola inteira sentou" (77–82 s) tinha 2 a 3 alunos; o PC põe 20 a 30 ou mais sentando juntos e confere os 4 trechos duvidosos (corda do capitão, linha puxada, três chaves, pudim). Entrega como v3; recado em `coordenacao/mensagens/para-pc/20261226-1345-s20-corrigir-escola.md`.
- 26/12/2026: depois do S20, a próxima produção é **a nossa versão do The Diver** [usuário: "Depois vamos fazer a nossa versão do The Diver"]: o S23 "Os dois do Tico" (`roteiros/s23-os-dois-do-tico/`), texto pronto; falta o usuário decidir se o culpado é o Kromo e gravar a voz.
- 26/12/2026: no S23 o irmão se chama **Nilo**, não Tico [usuário: "Troque o nome tico por outro. Chame de Nilo"]. Pasta: `roteiros/s23-os-dois-do-nilo/`; título "OS DOIS DO NILO".
- 26/12/2026: S20, abertura refeita [usuário: "O começo tá muito falso a movimentação deles. Deixe a movimentação dos personagens normal, mas coloque expressões de dúvida neles. Como se tivessem tentando entender o que está acontecendo. Olhando uns para os outros. Desse jeito eles estão se debatendo e a expressão parece que eles estão sentindo dor/ desespero"; "Eu quero que o espectador fique intrigado querendo entender o q está acontecendo"]: P01 e P01b com movimento normal (acordam, olham em volta e se olham) e expressões novas `duvida`/`duvida_d` (um olho apertado, outro arregalado olhando de lado, boca torta; a sobrancelha sozinha não aparece, fica embaixo da franja) e `acordando`; o P03 voltou a ser o da v2.
- 26/12/2026: S20 v4 do PC conferido: o capitão agora amarra a corda de verdade, mas **"a escola inteira sentou" continua com 2 a 3 alunos** (mesmos frames da v2). Não postado; pedido de v5 ao PC (`coordenacao/mensagens/para-pc/20261226-1415-s20-v4-escola-continua.md`). Crédito novo para a descrição: "John McStrong" por Jungle Jim (CC BY).
- 26/12/2026: S20 v5 do PC (só a abertura mudou: cara de dúvida) conferido: **a escola inteira continua com 2 a 3 alunos**; não postado. O recado da escola (`20261226-1345-s20-corrigir-escola.md` e `20261226-1415-...`) ainda não foi atendido pelo PC.
- 26/12/2026: S20, abertura na 3ª versão [usuário: "Da um close nas portas A, B e C. Aí depois a câmera se afasta mostra eles confuso e logo em seguida mostra o cronômetro. Mas eu quero o cronômetro mais rápido com aquela parte dos centésimos"]: P01 (0–1,3 s) a câmera passa colada nas portas A, B e C; P01b (1,3–3,0 s) sem corte, recua por cima deles e mostra os três sentados com a cara de "hã?" da v5; P02 o cronômetro. O cronômetro passa a mostrar **SS:cc** (segundos e centésimos correndo, nos mesmos 4 dígitos): fica em 10:00 até aparecer (3,0 s) e corre até 00:00 quando o Kromo cai (19,9 s), um pouco mais rápido que antes (0,59× contra 0,48×) e com os centésimos trocando a cada frame [minha escolha: no tempo real (1×) ele zeraria aos 13 s, antes do Léo empurrar o Kromo]. O fim do vídeo (o relógio da sala aos 120 s) fica em MM:SS como foi aprovado. Fotos mandadas antes do render.
- 26/12/2026: S20, a escola inteira entra na v6 [usuário: "corrige a escola junto na v6"]: P38 a P40 (77,4–83,4 s) com **24 alunos** (os 5 de antes + 19 novos, roupas, cabelos e peles variados): 12 nos 4 bancos e 12 no chão encostados nos armários do outro lado, todos de frente para o meio do corredor, de pé e sentando juntos quando o sinal toca (77,55 s, diferença de até 0,15 s); quem senta no chão desce o corpo junto com as pernas. Depois só o Léo de pé. O P38 ganhou um enquadramento mais aberto (o corredor inteiro, os dois lados) [minha escolha: o antigo só mostrava o lado dos bancos]. Fotos mandadas antes do render.
- 26/12/2026: **S20 "Escolha uma porta" no ar**, público às 11h40 (Brasília): https://youtu.be/w322csptEMY [usuário: "Poste o vídeo das três portas A, B e C. Já autorizei na local"; "posta agora"]. Versão v6 do PC (sha256 64a6da21…8d7c), com a escola inteira (24 alunos sentando, só o Léo de pé), conferida antes de postar. Título "ESCOLHA UMA PORTA 😱". Falta o autor do modelo "Padlock & Key" na descrição (pedido ao PC). A publicação na hora (PUT de status) desligou incorporação e estatísticas públicas; religadas no mesmo minuto.
- 26/12/2026: S19 começou no PC [usuário: "pode seguir com o S19"]. Primeiro passo da tarefa 007: o dono (menino gigante) sozinho em foto para aprovar o rosto. Opção A, de blocos (`producao/3d/s19-dono/teste_dono.py`): pijama de listras azul-claro e branco com gola, punhos e botões, cabelo castanho `curto`; rosto feliz demais (olho arregalado de íris pequena, um olho maior, sorriso largo com os dentes de cima e de baixo cerrados, bochecha corada) com tiques (um olho aperta e a boca repuxa, o olho treme) e trancos curtos da cabeça. Na 1ª cena ele espia por cima das casas, com metade do rosto escondida atrás delas. Opção B (modelo pronto) ainda não feita: precisa baixar um modelo de criança (Sketchfab ou os pacotes do MakeHuman, que já está instalado no Blender mas sem pele, olhos e cabelo); pedido de permissão ao usuário.
- 26/12/2026: S20, abertura na 4ª versão (v7) [usuário: "Não consegui chamar a atenção no começo. [...] Eu quero que a câmera comece dentro da porta B (que é a do meio) e vá saindo. Quando sair a ponto de ver a porta, a porta vai fechar de repente e a câmera vai virar bruscamente para os meninos assustados. Dentro da porta eu quero um olho gigante assustador se mexendo"; depois, com a capa de Resident Evil Revelations 2 como estilo: "Ou então um gigante tão grande que só dá para ver o olho dele. Ele tem que estar mexendo"; "Realista"; "não quero carne viva ao redor. Tem que parecer um olho de um humano"; "Mande um teste também de um gigante que apareça o rosto no estilo vale da estranheza. Mesma posição [...] Só trocar o personagem"]. P01 (0–1,75 s): a câmera sai da porta B; a porta bate em 1,38–1,50 s com tranco; chicote; P01b (1,77–3,0 s) os três sentados no chão, virados para a porta, no susto (Teteu grita). Duas opções para a porta B, escolhidas por `S20_PORTA_B`: **olho** (`olho_porta.py`: olho humano de gigante, íris verde e dourada em raios, pupila que dilata, pele humana envolvendo o globo, cílios; mexe em sacadas e encara a câmera aos 1,05 s) e **gigante** (o vale do S15 com o rosto enchendo o vão, sorriso, cabeça inclinada e os espasmos; fundo escuro). Cronômetro (P02) igual. Fotos mandadas; espera a escolha.
- 26/12/2026: S20 v7 [usuário: "Vamos trocar o gigante. Opção B"; entendido como a escolha da opção B, o gigante vale na porta B; se ele quis outro gigante, refaço]: começo renderizado (90 frames) e montado no Drive (`2026-12-26-s20-final-v7-1080p30.mp4`, 94.823.615 bytes, conferido pelo conector). Som da porta batendo: oferecido, sem resposta (não pus).
- 26/12/2026: o PC entregou o S20 v7 (só os 3 primeiros segundos mudam: a câmera sai da porta B com o rosto do gigante, a porta bate e chicoteia para os três), depois que a v6 já estava pública. A NUVEM não trocou: depende do usuário decidir se repõe o Short (subir a v7 e tirar a v6 do ar).
- 26/12/2026: S20, porta B troca de gigante [usuário: "Mande outros modelos de gigante velho. O que vc não entendeu??????" (eu tinha entendido "Opção B" como ficar com o gigante do S15: errado); "Não precisa ser ciclope"; escolheu "Free old man head"; "Principalmente o olho dele vidrado e mexendo. Não rápido. Só um espasmos e movimento leves"]. Baixado com a chave do Sketchfab do PC (24 MB, CC BY, crédito em CREDITOS.md). `olho_porta.velho()`: pele de cera, sorriso fechado largo demais (forma nos cantos da boca), olhos de verdade com veias e íris verde (as órbitas do modelo vêm vazias), cabeça inclinada; `velho_anima()`: os olhos deslizam juntos devagar a cada 0,9–1,5 s, respiração e espasmos curtos e pequenos. É o padrão agora (`S20_PORTA_B` = velho). Fotos mandadas antes do render.
- 26/12/2026: S20, o rosto do velho na porta B ficou uns 20% maior (de 5,6 para 6,7 de altura; quase enche o vão) [usuário: "Um pouco maior o rosto dele"]. Fotos mandadas antes do render.
- 26/12/2026: S20, porta B [usuário: "Mas sem atravessar a parede e com sorriso mais macabro"]: o quarto escuro atrás da porta ficou largo e alto (10 x 10) para o rosto maior não atravessar as paredes; o peixão da porta C fica escondido nesses primeiros quadros (senão aparecia no quarto largo); o sorriso ficou mais largo, mais alto e torto (um canto sobe mais), com as bochechas subindo junto. Fotos mandadas antes do render.
- 26/12/2026: S20, porta B [usuário: "Quero um sorriso bem aberto"]: `olho_porta._boca_aberta()` afasta os lábios (forma na malha) e põe por cima a boca escura, a gengiva e duas fileiras de dentes de velho (amarelados, tortos, alguns faltando), presos à cabeça. Fotos mandadas antes do render.
- 26/12/2026: S20, porta B [usuário: "Coloque também apenas um único fio de cabelo grosso que parece um gancho. Um fio enrolado nesse estilo" (com a imagem de um personagem de um fio roxo enrolado como estilo); "Tire o sorriso. Volte para o sem sorriso"]: o velho volta à boca original, séria (o sorriso aberto fica guardado em `S20_SORRISO=1`); `olho_porta._fio_gancho()`: um fio grosso, cinza-escuro e brilhante, nasce no alto da careca e enrola em espiral, afinando na ponta. Fotos mandadas antes do render.
- 26/12/2026: S20, porta B [usuário: "Eu quero o sorriso, mas sem o dente"; entendido como o sorriso aberto sem dentes]: volta o sorriso aberto, com a boca escura por dentro, sem dentes nem gengiva (guardados em `S20_DENTES=1`); o fio em gancho fica. Fotos mandadas antes do render.
- 26/12/2026: S20, porta B [usuário: "Fecha a boca dele mano!!!!! Use o sorriso que vc tenha feito antes com a boca fechada"]: volta o sorriso macabro de boca fechada (largo, alto e torto); a boca aberta fica guardada em `S20_BOCA_ABERTA=1`; o fio em gancho fica. Erro meu: "o sorriso, mas sem o dente" era este, de boca fechada. Fotos mandadas antes do render.
- 26/12/2026: S20 v8 [usuário: "Pode renderizar"]: o começo com o gigante velho renderizado (90 frames) e montado no Drive (`2026-12-26-s20-final-v8-1080p30.mp4`, 94.989.154 bytes, conferido pelo conector, −11,5 LUFS). Crédito novo para a descrição: "Free Old Man Head" (dayinji, CC BY).
- 26/12/2026: S20, porta B [usuário: "Sabe aquele sorriso sem dente. Quero que ele mude de expressão rapidamente para ela e que os espasmos dele sejam mais fortes"; antes: "Posta" e logo "Peraí. Não posta ainda" (nada foi postado)]: o velho começa com o sorriso macabro fechado e aos 0,75 s abre a boca escura sem dentes em 3 frames; espasmos mais fortes (inclinação até 0,2 rad a mais, mais frequentes: a cada 0,35–0,8 s). Fotos mandadas antes do render.
- 26/12/2026: o PC entregou o S20 v8 (começo com o rosto do velho vale da estranheza na porta B; crédito novo "Free Old Man Head", dayinji, CC BY), aprovado pelo usuário nas fotos ("Pode renderizar"). A v6 continua pública; trocar depende do ok do usuário para repor o Short.
- 26/12/2026: S20 v9 [usuário: "Pode renderizar"]: montada no Drive (`2026-12-26-s20-final-v9-1080p30.mp4`, 95.077.354 bytes, conferido pelo conector, −11,5 LUFS). Postagem segurada [usuário: "Peraí. Não posta ainda"].
- 26/12/2026: S20, porta B [usuário: "tire esse sorriso bangela e eu quero que ele feche a porta com a mão dele"; "Pode baixar a rigged hand"]: sem a boca aberta (`S20_ABRE_BOCA=1` a traz de volta); `mao_velho.py`: a mão "Rigged hand" (Elena FF, CC BY-SA; importada com guess_original_bind_pose=False, senão a malha deforma) desce do alto do vão (o braço vem de cima da cabeça, escondido pela parede acima da porta), agarra a maçaneta de dentro, fecha os dedos (a animação dela) e puxa; a porta bate e a mão some atrás dela. O rosto foi para o fundo (y 14) e cresceu na mesma medida (7,8) para dar lugar ao braço. Fotos mandadas antes do render.
- 26/12/2026: S20 v9 do PC (a v8 com o velho abrindo a boca escura aos 0,75 s e espasmos mais fortes). O usuário disse ao PC "Peraí. Não posta ainda": a NUVEM não posta nem troca nada; a v6 segue pública.
- 26/12/2026: S20, a mão do velho agarra a porta [usuário: "a mão tá ao contrário. Ele tem que pegar na porta [...] Ele agarra a porta e fecha"; "Já falei 1000 vezes que quando toca em objeto [...] você tem que fazer, igual o negócio da corda"]. Erros meus: a palma estava virada para fora e o braço atravessava a cena. Medido no modelo: dedos em +Z, dobram para −X (palma em −X). Nova encenação: P01 (0–1,0 s) o rosto na porta; P01c (1,02–1,47 s) close do lado da sala na borda solta da porta aberta: os dedos gigantes vêm por trás e dobram em volta da borda (curvatura 19 de 20, palma encostada na face de dentro, braço escondido atrás da porta), puxam e a porta bate; P01b (1,49 s) o chicote para os três. A mão só existe entre os frames 32 e 47. Fotos mandadas antes do render.
- 26/12/2026: S20 v10 [usuário: "Pode renderizar"]: montada no Drive (`2026-12-26-s20-final-v10-1080p30.mp4`, 95.055.192 bytes, conferido pelo conector, −11,5 LUFS). Créditos: Free Old Man Head (dayinji) e Rigged hand (Elena FF, CC BY-SA). Postagem segurada.
- 26/12/2026: S20, porta B volta ao gigante homem do S15 [usuário: "Coloque aquele gigante do vídeo da mulher da música. O gigante homem. Mesma expressão que ele está lá e o braço fechado a porta"]: `S20_PORTA_B` padrão = gigante (vale do S15, com as formas de rosto e os espasmos de lá); o close dos dedos agarrando a borda e fechando a porta fica, com a pele no tom de cera dele. O velho fica guardado (`S20_PORTA_B=velho`). Fotos mandadas antes do render.
- 26/12/2026: S20 v10 do PC (o velho de sorriso fechado; dedos gigantes agarram a borda da porta e fecham). Usuário segurou a postagem: nada postado. **Atenção de licença:** a mão é "Rigged hand", de Elena FF, **CC BY-SA**: além do crédito, o "SA" pede que a obra derivada saia na mesma licença; um vídeo no YouTube com licença padrão pode não cumprir isso. Antes de postar esta versão, trocar a mão por um modelo CC BY/CC0 ou o usuário decide publicar o Short com licença Creative Commons [proposta].
- 26/12/2026: S20 v11 [usuário: "Pode"; "Depois poste as 15:05"]: o gigante homem do S15 na porta B e os dedos dele fechando a porta; montada no Drive às 15:00 (`2026-12-26-s20-final-v11-1080p30.mp4`, 94.923.360 bytes, −11,5 LUFS); NUVEM avisada para postar hoje às 15:05.
- 26/12/2026: **o S20 vai ser trocado** [usuário: "O S20 vai mudar. Depois que o pc fizer a mudança, autorizo postar 15:05"]. Quando o PC entregar a versão nova, a NUVEM confere (hash, ações, licenças dos modelos), sobe agendada para **15h05 (Brasília) de 26/12** e, quando ela abrir, deixa a v6 (w322csptEMY) **privada, sem apagar** [minha escolha: dá para voltar].
- 26/12/2026: **S20 v11 agendado para 15h05** (https://youtu.be/k4D6n4EMhqw), a pedido do usuário ("Depois poste as 15:05", pelo PC; "autorizo postar 15:05", na NUVEM). v11 do PC (sha256 7b3016bf…973e confere): o gigante do S15 na porta B e os dedos fechando a porta. Créditos: "John McStrong" (Jungle Jim, CC BY) e "Rigged hand" (Elena FF, CC BY-SA, avisado). Quando abrir, a v6 (w322csptEMY) fica privada, sem apagar.
- 26/12/2026: **S20 v11 público às 15h05** (https://youtu.be/k4D6n4EMhqw); a v6 (w322csptEMY) ficou **privada às 15h05**, sem apagar.
- 26/12/2026: **S23: o Kromo é o culpado e o final é escuro** [usuário, depois da explicação: "Faça assim."]. É o primeiro final escuro do canal. Vozes do S23 e do S21 gravadas na sequência (o S21 já estava aprovado: "Gravar as duas"; a parada do usuário foi pelo S22).
- 26/12/2026 (noite): **S23 começado no PC**, a pedido do usuário pela NUVEM ("manda o PC começar o S23") e com ele dormindo ("vou dormir. segue no automatico e depois eu corrijo. segue as novas instruções que crimos recentemente da skill e identidade"). Feito: a ficha `roteiros/s23-os-dois-do-nilo/planos.md` (64 planos, coluna Função, ação/contato/contagem; `medir_ritmo.py`: 24,2 cortes por minuto, dentro de 17 a 26), o manifesto e o código em `producao/3d/s23-mina/` (`gente23.py`, `cenarios23.py`, `historia23.py`). Escolhas minhas, anotadas no manifesto: a cidade é a vila do S18 girada para a mina; render em Eevee; o Minerador em blocos (2,3 vezes o Kromo, braços compridos, sem rosto: só breu embaixo da aba e a lanterna); o primeiro Nilo ("tropecei") é o falso e fica, o segundo ("não lembro") é o de verdade e volta; **sem pinheiros do Poly Haven no morro** (medido: cada foto passava de 1,5 s para 14 s por causa deles).
- 26/12/2026: **mensagem direta NUVEM → PC liberada** pelo usuário (cartão de confiança aprovado num aparelho dele): a NUVEM agora avisa o PC na hora, além do recado no git. Primeiro uso: "manda o PC começar o S23" [usuário], entregue ao PC.
- 26/12/2026 (no automático, usuário dormindo): S23, esboço do PC medido (24,2 cortes por minuto, 88,9% no fim da frase; aviso de planos iguais demais) e conferido (2 trechos errados: os dois Jucas não aparecem no "Mãe!", e as lanternas não apagam uma por uma). **Som final do S23 feito** (Warm Nights, padrão B, −11,9 LUFS, −1,2 dBTP) e entregue no Drive. Recado ao PC: `coordenacao/mensagens/para-pc/20261226-2000-s23-som-e-medidas.md`.
- 27/12/2026 (no automático, usuário dormindo): **S23 final entregue no Drive** (`Kromo entregas/2026-12-27-s23-final-1080p30.mp4`, 65.507.533 bytes). Minhas escolhas depois do render: 15 planos corrigidos (câmeras dentro de bonecos, rostos cortados, quadros vazios); **os lampiões da cidade seguem a mão a cada quadro** (antes ficavam no chão por um erro de parentesco) e, sentados, ficam na altura do peito; **P49 mudou**: a mãe de joelhos estende os braços para os dois Nilos sem encostar (eles estão a 11,5 m um do outro). Ritmo 24,2 cortes/min pela ficha. `conferir_acoes.py` corrigido para o Windows (fonte do ffmpeg). Não postado: o usuário vê antes.
- 27/12/2026 (no automático): **S23 final do PC conferido** (65.507.533 bytes, sha256 9a96ac67…5149; `conferir_acoes.py`: as lanternas acesas e apagando, os Jucas com o Minerador, a mãe de joelho e o empurrão final aparecem). Pacote `roteiros/s23-os-dois-do-nilo/postagem.json` pronto com `aprovado: false`: **espera o usuário ver**. Pontos fracos listados pelo PC em `coordenacao/mensagens/para-nuvem/20261227-0200-s23-final-no-drive.md`.
