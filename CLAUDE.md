# Projeto: canal de histórias animadas no estilo Roblox

Atualizado em 05/12/2026 (fim da sessão "Canal Kromo 04").

As sessões não lembram umas das outras: tudo o que foi decidido fica salvo no repositório.
O projeto mora no repositório **`arthurpernomian/Canal-Historias-Roblox`**. Se a sessão abrir em
outro (o SPOPFDS, das atividades da faculdade, já veio ligado por engano), não mexa nele.
**Responda em português do Brasil, em linguagem simples.**

## Objetivo

- Canal no YouTube de histórias animadas, inventadas e divertidas, no visual do
  Roblox. Público: Brasil, crianças e jovens, mais meninos. Vídeos longos (uns
  25 min), 3 por semana. Canal: **Kromoverso**, https://youtube.com/@kromoverso
  (criado em 05/12/2026; o usuário está criando outros canais).
- O narrador e protagonista de toda história é o avatar do canal, o **Kromo**.
- Referências: @custki, @msa.official e @tenkaimanhwa (enredos que prendem,
  temas chamativos). Delas, só números e jeitos de fazer.
- Fase atual: começo das postagens. Vídeo 01 aprovado e guardado; Google
  Cloud pronto; foco no programa de postagem, nas thumbnails, nos Shorts e
  na história 20.

## Regras e preferências do usuário

- **"Você me dá as ideias e eu aprovo."** Eu proponho; o usuário aprova ou pede mudança.
- **Independência e rapidez** [usuário, 06/12/2026]: "Quero te deixar o
  máximo independente possível. Quero que as coisas sejam rápidas." O jeito
  imperativo de 05/12 foi desfeito ("Esqueça a ordem anterior").
- **Imagens de referência para o ChatGPT vão num .zip** [usuário,
  06/12/2026], mandado pelo chat (SendUserFile): as referências de cada
  pedido, com o número do pedido e a ordem de anexar no nome, e os prompts
  num .txt dentro do mesmo zip, para o usuário não salvar uma por uma.
- **Só com a aprovação do usuário:** a base da história (`historia.md`) antes da
  narração; a narração (`roteiro.md`) antes de gravar a voz e montar; qualquer
  gasto de créditos da ElevenLabs (diga quanto antes); qualquer mudança no
  ambiente da nuvem; mudar a receita da montagem ou um alvo do padrão
  (`cerebro/modelo/`); tema novo ou regra nova no cérebro.
- **Não copiar:** história, falas, personagens, arte, música e voz dos canais de
  referência nunca são reaproveitados.
- **Imagens:** eu escrevo o prompt completo; o usuário gera no ChatGPT e manda,
  sempre no número que o padrão pede. Nunca pela ElevenLabs; evitar o OpenArt;
  imagens por código foram descartadas. Toda imagem que chega é conferida; as
  erradas voltam com o pedido pronto.
- **Créditos da ElevenLabs** só para a narração (nada de separar áudio). O
  uso da conta é livre entre os projetos do usuário (05/12/2026).
- **Nada se perde entre sessões:** decisão nova vai no mesmo dia para o
  `DECISOES.md` (data + linha no "Registro") e, se mudar algo, para cá.
  Arquivos que o usuário manda pelo chat vão para o repositório.
- **Arquivos para o usuário ver:** pelo chat, como arquivo (SendUserFile, até
  400 MB, copiado antes para o scratchpad); ele não abre os caminhos do repo.
- **Chaves e tokens:** nunca no chat nem no repositório; o usuário põe no ambiente.
- Marque cada coisa: [usuário] o usuário decidiu; [minha escolha]; [proposta] espera
  resposta; [medido] ou [observado].

## Decisões (o porquê em uma linha; detalhes e datas no `DECISOES.md`)

**Histórias**
- Histórias soltas (só o Kromo se repete); séries depois. Escolha do usuário.
- Ideias preferidas: 01, 20, 21, 22, 18, 23 (`ideias/banco-de-ideias.md`).
  Base da 20 aprovada (vilão aluno, "ATRÁS" no título) (04/12/2026).
- **Vídeo 01 aprovado** ("está ótimo", 05/12/2026). O lote 5 chegou e entrou
  nas cenas em 06/12/2026 (a folha do Kromo pequeno foi trocada pela segunda
  versão do usuário).
- **A fila:** 2 Shorts, o da diretora (S01) e o "preso no armário com a
  minha crush" (S04, a ideia 31 virou Short); depois, **a história 20, da
  espiã** ("A história da espiã", 05/12/2026); a 21 fica reservada.
- Shorts de 2 a 3 min (S01 a S04 aprovados): cenas próprias, em pé; o Kromo
  usa as imagens oficiais; alvos em `cerebro/modelo/alvos-short.json`.
- Toda ideia nova passa pela skill `cerebro-do-canal` (qualquer tema, mesmo estilo).
- Vídeo 01: a Duda é a crush do Kromo, de leve, sem beijo. O grito da aluna
  no começo é de menina (Mixkit 2205, +4 semitons; "ficou bom"), porque o
  antigo "parecia o grito de um rato". Os 6 efeitos novos foram aprovados.
- S04 aprovado por inteiro (a Nina como crush, as mães que não descobrem, a
  piada do banheiro e os balões). História 20: mais falas na narração (39%
  → 45 a 60%). História 21: o prefeito e a Vó Dita não mudam.
- Personagens guardados (`cerebro/personagens/`): a pop star **Neon**; a
  **namorada do Kromo** para vídeos futuros, a partir do avatar do usuário,
  com roupa que cobre a barriga e as pernas: **Viollet**, só em algumas
  histórias, namoro de leve, sem beijo (05/12/2026).

**Postagem no YouTube (05/12/2026)**
- Não é "conteúdo para crianças", igual ao Custki ("Use a mesma
  classificação do canal do cutski").
- Toda postagem segue `cerebro/postagem.md` ("Aplique sempre ao postar os
  vídeos"): privado com agendamento (o "não listado 30 min" não ajuda), o
  título, a descrição, as hashtags e os campos da API. Horários aprovados
  (longos ter e qui 17h, dom 10h; Shorts seg, qua e sex 18h; nas férias, os
  longos às 14h). **Títulos em teste** [usuário, 05/12/2026]: com "|
  Animação Roblox" e até 90 caracteres; o que performar melhor vira o padrão
  (`cerebro/postagem.md`, parte 3).
- **Thumbnail: o padrão sai do teste A/B**, não da opinião ("as informações
  são mais importantes que minha opinião"). Mais expressão nas reações; a
  thumbnail de estilo base do usuário é a referência provisória
  (`cerebro/thumbnail.md`, "O estilo base e o teste") O plano do teste, os prompts v2
  e o render de cinema com olhos maiores (só nas thumbs) aprovados; a prova
  fica com "F" ("o 0 saía parecendo a letra o").
- **Identidades com nome** (`cerebro/identidades.md`, 06/12/2026): conteúdo
  Kromo Conta e Kromo Curto; visual Blocos Vivos; thumbnail **Choque do
  Kromo** (o padrão) e **Emoção Dirigida** (em teste, não substitui o padrão)
  [usuário].
- **O vídeo 01 foi enviado** (06/12/2026): https://youtu.be/KEWv4KIuyXE, privado, agendado para
  ter 08/12 às 17h, com legenda, capítulos e playlist. A thumbnail não foi aceita pela API
  (403: o canal ainda não pode pôr thumbnail personalizada); o usuário põe as 3 do teste A/B no Studio. Títulos: 3 do
  usuário para o teste (`DECISOES.md`, "Título do vídeo 01"). Pacote em
  `roteiros/01-zero-vira-zumbi/postagem.json` **aprovado** [usuário, 05/12/2026].
- Postar: `ferramentas/postar_youtube.py PACOTE` (confere) e `--confirmar`
  (envia, só com `"aprovado": true`); desempenho: `desempenho_youtube.py CANAL`.
  Todo Short e todo longo sai da montagem com o `postagem.json` pronto; toda
  segunda às 7h47 uma tarefa agendada confere o desempenho dos canais
  (`cerebro/postagem.md`, parte 8) [usuário, 05/12/2026].
- Um projeto do Google Cloud serve para todos os canais, com uma autorização
  por canal (`docs/postagem/tutorial-google-cloud.md`). Todos os canais ficam
  na mesma conta Google. Projeto criado: `postagem-canais-516815`. As chaves ficam só
  nas variáveis do ambiente, postas pelo usuário.
- O usuário faz os ajustes pequenos no YouTube Studio (tela final, fixar
  comentário, "Testar e comparar"): "Eu mesmo mudo essas pequenas coisas".

**Retenção e Shorts (05/12/2026)**
- Todo vídeo usa o que a análise dos vídeos do Drive mostrou sobre prender a
  atenção, gerar curiosidade e segurar até o fim ("Use essas informações
  sempre nos nossos vídeos"): `cerebro/retencao.md` e `docs/manual-de-producao.md`.
- **Shorts têm identidade própria** ("Shorts tem que ser analisado como
  shorts"), aprovada: `cerebro/shorts/identidade.md`. O Short trailer fica para depois.

**Visual**
- O Kromo: uns 11 anos, moletom verde com capuz de cabeça de zumbi, curativo em
  X, jogger cinza-escura, tênis brancos de sola verde-limão. Oficiais em `producao/avatar/oficial/`.
- Prompt = linha do tema + o que mostra + bloco de estilo inteiro
  (`cerebro/prompt.md`); nenhuma imagem leva texto (entra na edição).
- Pele: tons reais; verde só nos zumbis; nunca o amarelo do Roblox clássico.
- **Cabelo** [usuário, 06/12/2026, próximas histórias]: meninas e mulheres
  sempre com aspecto de cabelo liso (nada cacheado, crespo ou armado);
  meninos podem ter cacheado, mas evite. Pele escura pode; pardos e indianos
  iguais (`cerebro/regras.md`).
- Cenário vazio + personagem recortado: um cenário serve para muitos cortes.

**Montagem: o vídeo modelo** (`producao/testes/2026-12-03-primeiro-minuto/`)
- Receita em `cerebro/modelo/montagem-base.json` (todo `montagem.json` começa
  com `"base"`); todo vídeo passa em `ferramentas/conferir_padrao.py`.
- Câmera medida no Custki, soco de 2,5% em todo corte ("Dá ritmo"); de 25 a 34
  cortes por minuto (o usuário escolheu mais cortes); legenda como a do Custki
  (minúsculas, Montserrat Black, palavras-chave em vermelho). Números na receita.

**Voz e som**
- Narrador: a voz 3 da ElevenLabs ("Kromo - narrador (voz 3)") com o tratamento
  E: pausa de 0,35 s entre os períodos e o começo deles mais alto, sem
  compressor, uns 167 palavras por minuto. Escolhas do usuário ("Voz 3", "Opção E").
- Shorts: "Ainda não grave as vozes" (pedir o ok e o custo antes). Próximos
  longos: voz em aberto (o usuário também quer narrar).
- Música uns 15 dB abaixo da voz, com paradas antes de piadas; provisória
  (Kevin MacLeod, CC BY 4.0). Efeitos do Mixkit (`producao/efeitos.json`).

**Método**
- Método de animação da LABS (skill `recriar-animacao`): medir as referências
  quadro a quadro e montar a partir delas; nunca "faça igual". Pedido do usuário.
- Método B → C (`docs/metodo-b-para-c.md`; modelo em
  `analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`). Pedido do usuário.
- Roblox Studio (animar em 3D): em aberto, para o futuro. Pedido do usuário.

## Arquivos importantes

| Caminho | O quê |
|---|---|
| `docs/PROXIMA_SESSAO.md` | O estado exato do trabalho, os próximos passos, os serviços e o que falta confirmar |
| `DECISOES.md` | Toda decisão, com data e detalhes, e o "Registro"; a parte 9 lista o que o usuário ainda vai decidir |
| `cerebro/identidades.md` | O catálogo das identidades (conteúdo, visual e thumbnail), cada uma com nome próprio e resumo; identidade nova entra lá no mesmo dia |
| `cerebro/` (mapa: `cerebro/LEIAME.md`) | O cérebro do canal: `regras.md` (o que nunca muda), `temas.md`, `prompt.md` (modelos de prompt), `biblioteca/`, `modelo/` (receita e alvos do vídeo modelo) e `chatgpt/` (o pacote do projeto do ChatGPT) |
| `roteiros/NN-nome/` | Um vídeo por pasta: `historia.md` (base), `roteiro.md` (narração), `plano.md`, `imagens.md` (prompts) e `imagens/` (as que o usuário gerou) |
| `producao/avatar.md` e `producao/avatar/` | O Kromo: a ficha, as imagens oficiais e os prompts do ChatGPT |
| `producao/voz.md`, `producao/voz/` e `producao/som.md` | A voz (vozes testadas, códigos, custos, guia de narração), a música e os efeitos |
| `cerebro/postagem.md`, `cerebro/thumbnail.md` e `docs/postagem/` | Como postar, o padrão de thumbnail e o tutorial do Google Cloud |
| `producao/testes/` | Os vídeos de teste (B'), cada um com `montagem.json` e LEIAME |
| `ideias/` | O banco de ideias, com o status de cada uma, e as ideias de nome do canal |
| `referencias/` e `analises/` | A análise dos canais de referência, o C do Custki e as medições |
| `ferramentas/` (como usar: `ferramentas/LEIAME.md`) | Os scripts de medição, narração, montagem e conferência |
| `.claude/skills/` | `cerebro-do-canal` (ideia nova) e `recriar-animacao` (cenas, movimento, referência nova) |

## Como executar

Rode o Python sempre com `-I`. Os comandos mais usados:

```
python3 -I -m pytest -q ferramentas/                  # os testes (155 passavam em 05/12/2026)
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

1. Faça commit e push na branch da sessão, como sempre.
2. Envie o mesmo trabalho também para a branch principal,
   `claude/cloud-environment-setup-sj2adr`. O usuário autorizou isso para
   todas as sessões em 02/12/2026.

   `git fetch origin claude/cloud-environment-setup-sj2adr && git merge --no-edit FETCH_HEAD && git push origin HEAD:claude/cloud-environment-setup-sj2adr`

   Nunca reescreva a história da principal (nada de `--force`). Se o merge der
   conflito, pare e pergunte ao usuário.

## Ambiente e serviços

- Ambiente: "Canal-Hist-rias-Stickerman" (rede sem restrição). ElevenLabs e
  OpenAI: as chaves entram pelo proxy (se um script pedir, use `proxy-injected`).
- YouTube: daqui não se baixam vídeos; horários pelo feed
  `youtube.com/feeds/videos.xml?channel_id=ID`. Postagem: variáveis
  `YT_CLIENT_ID`, `YT_CLIENT_SECRET` e `YT_TOKEN_KROMOVERSO`, já salvas pelo
  usuário no ambiente (nunca imprimir os valores). Site do app do Google:
  https://arthurpernomian.github.io/ (repositório `arthurpernomian/arthurpernomian.github.io`).
- IDs, links, nomes exatos e parâmetros: `docs/PROXIMA_SESSAO.md`, parte 4.

## Onde paramos

- Vídeo 01 montado de novo (06/12/2026, passou no padrão) e agendado para ter 08/12, 17h:
  https://youtu.be/KEWv4KIuyXE. Google Cloud completo: os 5 tokens abrem
  o canal certo, com os 3 escopos, e a YouTube Analytics API responde 200
  [medido, 05/12/2026]. O arquivo do vídeo 01 não está na máquina nova: montar de novo.
- Thumbnails do vídeo 01: 6 da rodada 1 guardadas; prompts da rodada 2
  (com "F") e plano do teste A/B aprovados; o usuário gera a rodada 2.
- Imagens dos Shorts S01 e S04 completas e conferidas; falta montar.
- Pacote de postagem do vídeo 01 aprovado [usuário, 05/12/2026].
- Próximo passo: eu monto o vídeo 01 de novo (depois, o envio, com o ok do
  usuário para postar), depois os 2 Shorts e a narração da
  história 20 com mais falas.
- Detalhes em docs/PROXIMA_SESSAO.md: leia no início da sessão e atualize antes de encerrar.
