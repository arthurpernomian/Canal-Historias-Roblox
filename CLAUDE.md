# Projeto: canal de histórias animadas no estilo Roblox

Atualizado em 05/12/2026.

O Claude Code lê este arquivo sozinho no começo de toda sessão. As sessões não
lembram umas das outras: tudo o que foi decidido fica salvo no repositório.
**Responda em português do Brasil, em linguagem simples.**

## Objetivo

- Canal no YouTube de histórias animadas, inventadas e divertidas, no visual do
  Roblox. Público: Brasil, crianças e jovens, mais meninos. Vídeos longos (uns
  25 min), 3 por semana. O canal ainda não foi criado e ainda não tem nome.
- O narrador e protagonista de toda história é o avatar do canal, o **Kromo**.
- Referências: @custki, @msa.official e @tenkaimanhwa (enredos que prendem,
  temas chamativos). Delas, só números e jeitos de fazer.
- Fase atual: produção em série a partir do vídeo modelo (o primeiro minuto do
  vídeo 01). Foco: terminar o vídeo 01 e criar as próximas histórias.

## Regras e preferências do usuário

- **"Você me dá as ideias e eu aprovo."** Eu proponho; o usuário aprova ou pede mudança.
- **Só com a aprovação do usuário:** a base da história (`historia.md`) antes da
  narração; a narração (`roteiro.md`) antes de gravar a voz e montar; qualquer
  gasto de créditos da ElevenLabs (diga quanto antes); qualquer mudança no
  ambiente da nuvem; mudar a receita da montagem ou um alvo do padrão
  (`cerebro/modelo/`); tema novo ou regra nova no cérebro.
- **Não copiar:** história, falas, personagens, arte, música e voz dos canais de
  referência nunca são reaproveitados.
- **Imagens:** eu escrevo o prompt completo; o usuário gera no ChatGPT e manda. Nunca
  gerar imagens pela ElevenLabs; evitar o OpenArt; imagens feitas por código
  foram descartadas pelo usuário (não propor de novo).
- **Toda imagem que chega é conferida** com a identidade visual e o padrão
  (medir e olhar ao lado das imagens oficiais e das cenas que já existem); as
  erradas voltam para o usuário refazer, com o pedido pronto. Regra do
  usuário (04/12/2026).
- **Créditos da ElevenLabs** só para a narração (nada de separar áudio).
- **Nada se perde entre sessões:** decisão nova vai no mesmo dia para o
  `DECISOES.md` (com a data e uma linha no "Registro") e, se mudar algo deste
  arquivo, para cá também. Arquivos que o usuário manda pelo chat vão para o
  repositório.
- Marque cada coisa: [usuário] o usuário decidiu; [minha escolha]; [proposta] espera
  resposta; [medido] ou [observado].

## Decisões (o porquê em uma linha; detalhes e datas no `DECISOES.md`)

**Histórias**
- Começar pelas histórias soltas (só o Kromo se repete); séries depois.
  Escolha do usuário.
- Ideias preferidas, nesta ordem: 01, 20, 21, 22, 18, 23
  (`ideias/banco-de-ideias.md`). Escolha do usuário. Base da 20 aprovada (vilão
  aluno, "ATRÁS" no título); a 21 está reservada (outra história antes) (04/12/2026).
- **Prioridade: terminar o vídeo 01** para o usuário analisar ("Termine o
  vídeo 1 para eu analisar", 05/12/2026). Antes da história 21 vêm 2 Shorts:
  o da diretora (S01) e o "preso no armário com a minha crush" (ideia 31, que
  virou Short) (05/12/2026). Também: 3 Shorts de história de 2 a
  3 min (o 1º, a diretora). Shorts têm imagens próprias, em pé, nunca reaproveitadas,
  e formato próprio (alvos em `cerebro/modelo/alvos-short.json`, aprovados; o
  máximo de movimento possível). Narrações dos 3 aprovadas (04/12/2026).
- Toda ideia nova passa pelo cérebro do canal (`cerebro/`, skill
  `cerebro-do-canal`): ficha de estilo e base da história para o usuário aprovar.
  Pedido do usuário: qualquer tema, até terror ou curiosidade, no mesmo estilo.
- Vídeo 01, "Nesta CIDADE, quem tira ZERO vira ZUMBI": história e narração
  (`roteiro.md`, 25:21) aprovadas; a Duda é a crush do Kromo, de leve, sem
  beijo. Escolhas do usuário (a narração, em 04/12/2026).

**Retenção e Shorts (05/12/2026)**
- Todo vídeo usa o que a análise dos vídeos do Drive mostrou sobre prender a
  atenção, gerar curiosidade e segurar até o fim ("Use essas informações
  sempre nos nossos vídeos"): `cerebro/retencao.md` e `docs/manual-de-producao.md`.
- **Shorts têm identidade visual e de conteúdo própria**, separada dos longos
  ("Shorts tem que ser analisado como shorts"): `cerebro/shorts/identidade.md`.
  O Short trailer fica para depois e, quando vier, usa essa identidade e
  imagens novas.
- O manual de produção (`docs/manual-de-producao.md`) é o PDF do usuário
  ("Bases_Criação_Canal_do_0") preenchido com o que o projeto já decidiu.

**Visual**
- O Kromo: uns 11 anos, moletom verde com o capuz de cabeça de zumbi, curativo
  em X no olho, calça jogger cinza-escura, tênis brancos com sola verde-limão;
  extrovertido e bem-humorado. Imagens oficiais em `producao/avatar/oficial/`.
- Todo prompt de imagem tem a linha do tema no começo e o bloco de estilo
  inteiro no fim (`cerebro/prompt.md`); nenhuma imagem leva texto (o texto
  entra na edição). Para o estilo não variar de um tema para outro.
- Pele das pessoas: tons reais, do bege-rosado ao marrom-escuro; verde só nos
  zumbis; nunca o amarelo do Roblox clássico. Porque a cena 13 veio amarela.
- Cenário vazio + personagem recortado (folhas de personagem com poses de ação
  e expressões): um cenário serve para muitos cortes, e o personagem se mexe.

**Montagem: o vídeo modelo** (`producao/testes/2026-12-03-primeiro-minuto/`)
- O usuário aprovou o primeiro minuto do vídeo 01 como modelo e pediu para preservar
  o estilo. A receita mora em `cerebro/modelo/montagem-base.json`; todo
  `montagem.json` começa com `"base"` e não repete os números dela.
- Todo vídeo passa em `ferramentas/conferir_padrao.py` (alvos em
  `cerebro/modelo/alvos.json`) antes de ir para o usuário.
- Câmera: zoom base 1,06; aproxima 2% e anda 0,6% da tela por segundo; soco de
  2,5% em todo corte; profundidade 1,5. Medido no Custki; o soco em todo corte
  o usuário aprovou ("Dá ritmo").
- De 25 a 34 cortes por minuto; linha com mais de 4 s numa imagem só vira dois
  cortes. O usuário escolheu a versão com mais cortes.
- Legenda como a do Custki: minúsculas, Montserrat Black, 7,6% da altura da
  tela, contorno preto, palavras-chave em vermelho, pé das letras a 90% da
  altura. Pedido do usuário.
- Meta: personagem se mexendo em 15% dos planos (o modelo tem 7%; o Custki, de
  17% a 18%). Por isso as folhas de personagem com poses de ação.

**Voz e som**
- Narrador: a voz 3 da ElevenLabs ("Kromo - narrador (voz 3)") com o tratamento
  E: pausa de 0,35 s entre os períodos e o começo deles mais alto, sem
  compressor, uns 167 palavras por minuto. Escolhas do usuário ("Voz 3", "Opção E").
- Vídeo 01: a voz 3 lendo o texto (o usuário mandou o vídeo modelo como "a
  voz que quero", 04/12/2026); gerada em 04/12/2026 (10.212 créditos). Shorts:
  "Ainda não grave as vozes" (pedir o ok e o custo antes). Para os próximos vídeos, a voz ainda está em aberto (o usuário
  também quer narrar; guia em `producao/voz/guia-de-narracao.md`).
- Música o tempo todo, uns 15 dB abaixo da voz, com paradas antes de piadas e
  revelações. As músicas de hoje são provisórias (Kevin MacLeod, CC BY 4.0).

**Método**
- O método de animação do tutorial da LABS é o padrão (skill
  `recriar-animacao`; `referencias/tutorial-animacao-labs.md`): medir as
  referências quadro a quadro, guardar na biblioteca, montar a partir dela e
  testar; nunca mandar a IA "fazer igual". Pedido do usuário.
- Método B → C para estudar um vídeo pronto (resumo abaixo). Pedido do usuário.
- Editar e animar em 3D no Roblox Studio: em aberto, para o futuro. Pedido do usuário.

## Método B → C (resumo; o texto inteiro está em `docs/metodo-b-para-c.md`)

- B é um vídeo pronto; C, a base de produção reconstruída a partir dele; B', um
  trecho de 30 a 60 s feito a partir de C, só para teste. C está completo
  quando B' fica equivalente ao mesmo trecho de B; se não fica, corrija C.
- C tem sempre os 11 itens: ficha, brief, roteiro com tempos, esqueleto,
  narração, visual, decupagem, edição, embalagem, mecanismo e confiança.
- Meça em vez de opinar; não invente (marque o que é dedução). O modelo de C
  aprovado é `analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`.
- Com 3 ou mais Cs do mesmo canal, o que se repete é a fórmula. O modelo do
  canal + a nossa história = a base nova (A'), da qual sai o nosso vídeo.

## Arquivos importantes

| Caminho | O quê |
|---|---|
| `docs/PROXIMA_SESSAO.md` | O estado exato do trabalho, os próximos passos, os serviços e o que falta confirmar |
| `DECISOES.md` | Toda decisão, com data e detalhes, e o "Registro"; a parte 9 lista o que o usuário ainda vai decidir |
| `cerebro/` (mapa: `cerebro/LEIAME.md`) | O cérebro do canal: `regras.md` (o que nunca muda), `temas.md`, `prompt.md` (modelos de prompt), `biblioteca/`, `modelo/` (receita e alvos do vídeo modelo) e `chatgpt/` (o pacote do projeto do ChatGPT) |
| `roteiros/NN-nome/` | Um vídeo por pasta: `historia.md` (base), `roteiro.md` (narração), `plano.md`, `imagens.md` (prompts) e `imagens/` (as que o usuário gerou) |
| `producao/avatar.md` e `producao/avatar/` | O Kromo: a ficha, as imagens oficiais e os prompts do ChatGPT |
| `producao/voz.md` e `producao/voz/` | A voz: as vozes testadas, os códigos, os custos e o guia de narração |
| `producao/som.md` | Música e efeitos |
| `producao/testes/` | Os vídeos de teste (B'), cada um com `montagem.json` e LEIAME |
| `ideias/` | O banco de ideias, com o status de cada uma, e as ideias de nome do canal |
| `referencias/` e `analises/` | A análise dos canais de referência, o C do Custki e as medições |
| `ferramentas/` (como usar: `ferramentas/LEIAME.md`) | Os scripts de medição, narração, montagem e conferência |
| `.claude/skills/` | `cerebro-do-canal` (ideia nova) e `recriar-animacao` (cenas, movimento, referência nova) |

## Como executar

Rode o Python sempre com `-I`. Os comandos mais usados:

```
python3 -I -m pytest -q ferramentas/                  # os testes (139 passavam em 05/12/2026)
python3 -I ferramentas/roteiro_medir.py roteiros/PASTA/roteiro.md --preencher
python3 -I ferramentas/narrar.py PASTA                # mostra os caracteres (custo: × 0,44 crédito); não gasta
python3 -I ferramentas/narrar.py PASTA --confirmar    # gera a voz: gasta créditos, pergunte antes
python3 -I ferramentas/sons_fora_do_texto.py PASTA_DA_NARRACAO
python3 -I ferramentas/montar_teste.py producao/testes/PASTA [--previa]
python3 -I ferramentas/conferir_padrao.py VIDEO.mp4   # o padrão do canal
python3 -I ferramentas/avatar_pecas.py producao/avatar/oficial PASTA_SAIDA
python3 -I ferramentas/pranchas.py && python3 -I ferramentas/biblioteca_visual.py
```

## Como salvar o trabalho

As sessões não lembram umas das outras, e cada uma trabalha numa branch
própria. Para a sessão seguinte começar com tudo:

1. Faça commit e push na branch da sessão, como sempre.
2. Envie o mesmo trabalho também para a branch principal,
   `claude/cloud-environment-setup-sj2adr`. O usuário autorizou isso para
   todas as sessões em 02/12/2026.

   ```
   git fetch origin claude/cloud-environment-setup-sj2adr
   git merge --no-edit FETCH_HEAD
   git push origin HEAD:claude/cloud-environment-setup-sj2adr
   ```

   Nunca reescreva a história da principal (nada de `--force`). Se o merge der
   conflito, pare e pergunte ao usuário.

## Ambiente e serviços

- Ambiente da nuvem: "Canal-Hist-rias-Stickerman" (escolha esse ao abrir uma
  sessão). Ele libera a rede (YouTube, Google Drive, incompetech, bancos de
  mídia livre, o modelo do Demucs) e instala o Python e as bibliotecas.
- ElevenLabs (narração) e OpenAI: as chaves entram sozinhas nas requisições,
  pelo proxy. Se um script pedir a variável da chave, use `proxy-injected`.
  Nunca salve chaves no repositório.
- YouTube: daqui não dá para baixar vídeos; dados, comentários e thumbnails
  saem com `yt-dlp --js-runtimes node`. Legendas costumam ser bloqueadas por
  excesso de pedidos: não insista, transcreva a partir do arquivo de vídeo. O
  `heatmap` do `yt-dlp` mostra o que o público volta para ver, e não onde as
  pessoas saem do vídeo. Os vídeos de referência chegam como
  arquivos do usuário ou pelas pastas do Google Drive do usuário.
- IDs, links, nomes exatos e parâmetros: `docs/PROXIMA_SESSAO.md`, parte 4.

## Onde paramos

- Vídeo 01: montado de novo com os ajustes de 05/12/2026 (26:52; fora do
  git; montar de novo: `docs/PROXIMA_SESSAO.md`, parte 2), passou no padrão
  e foi mandado ao usuário (720p). Esperando a opinião dele. Faltam o lote 5
  (o usuário gera) e 6 efeitos sonoros.
- Esperando o usuário: a identidade dos Shorts, a base e a narração do Short
  S04 (armário), as imagens do S01 (prompts prontos).
- Próximo: o que o usuário pedir no vídeo 01; a montagem com imagens em pé
  para os Shorts; a narração da história 20.
- Detalhes em docs/PROXIMA_SESSAO.md: leia no início da sessão e atualize antes de encerrar.
