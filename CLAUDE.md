# Projeto: canal de histórias animadas no estilo Roblox

Atualizado em 10/12/2026 (sessão "Canal Kromo 08").

As sessões não lembram umas das outras: tudo o que foi decidido fica salvo no repositório.
O projeto mora no repositório **`arthurpernomian/Canal-Historias-Roblox`**. Se a sessão abrir em
outro (o SPOPFDS, das atividades da faculdade, já veio ligado por engano), não mexa nele.
**Responda em português do Brasil, em linguagem simples.**

## Objetivo

- Canal no YouTube de histórias animadas, inventadas e divertidas, no visual do Roblox.
  Público: Brasil, crianças e jovens, mais meninos. Vídeos longos (uns 25 min), 3 por semana,
  e Shorts. Canal: **Kromoverso**, https://youtube.com/@kromoverso (o usuário tem outros canais).
- O narrador e protagonista de toda história é o avatar do canal, o **Kromo**.
- Referências: @custki, @msa.official e @tenkaimanhwa. Delas, só números e jeitos de fazer.
  O canal **Ryex** (10/12/2026) é referência visual e de identidade junto com o Custki
  (7 vídeos na pasta `ryex` do Drive).
- **25/12/2026: a identidade 2D foi apagada** [usuário: "a identidade visual 2D do kromo pode apagar claude, porque agora so vamos fazer videos 3D"]: saíram as imagens do ChatGPT, o avatar 2D, a biblioteca de peças, o `cerebro/prompt.md`, o `cerebro/chatgpt/` e as montagens 2D (lista em `cerebro/identidades.md`). As linhas abaixo sobre imagens do ChatGPT, folhas, biblioteca fixa e Shorts 2D ficam só como histórico. A identidade 3D atual (**Kromo Lore** + **Mundo Grande**) está **guardada sem mudanças** [usuário]; em proposta: **Cenas Leves**, 3D com foco na história (`analises/08-baseplate/`).
- **Identidade visual × identidade de conteúdo** (26/12/2026 [usuário: "Identidade visual é somente aquilo que mexe na estética, cor, luz, sombra, detalhes dos personagens, como eles são feitos, estilo [...] Identidade de conteudo é tudo aquilo que está relacionado com a história e como elas aparecem para o espectador. Movimento de camera, cortes, dinamismo, transicão, ritmo, movimento de personagens"; "A identidade visual quase não muda. Já a identidade de conteudo muda bastante"; "Deixe a identidade do kromo lore separada"; "por enquanto vamos começar fazendo no estilo terror com virada. Não exclua os outros tipos de história"]). Visual: `cerebro/identidade-visual.md`, quase fixa. **Sonora (3ª identidade, 26/12/2026 [usuário: "Terceira identidade"]):** `cerebro/identidade-sonora.md` (voz, música, efeitos, mixagem). Conteúdo: `cerebro/identidade-de-conteudo.md`, com regras gerais (as 4 que ele escolheu: o dinamismo vem de coisas se mexendo; a regra na imagem e a narração no frame 1; expressões exageradas na atuação; a regra acontecendo e o Kromo reagindo antes de 2 s) e um perfil por tipo de história (em uso: **terror com virada**). Nunca misturar as três. Lista mestra de itens e métodos: `cerebro/catalogo-de-identidade.md`.
- **A bíblia de produção audiovisual padrão** (26/12/2026 [usuário: "deixe essa como a nossa nova bíblia de produção audiovisual. use como padrão nosso a partir de agora. sempre que for analisar um video referencia... qualquer coisa relacionada a produção audiovisual"]): a revisão das identidades, resumida em `cerebro/biblia/BIBLIA-PADRAO.md` e inteira em `docs/recebidos/revisao-identidades-2026-12-26/`. **Ler antes de toda análise de referência e de toda produção.** A Bíblia 2.4 fica como base que ela corrige (a própria revisão manda preservá-la).
- **Uma skill por formato de história** (26/12/2026 [usuário: "Para as novas skills vamos usar esse arquivo. pode preencher e fazer elas"]): `terror-com-virada` (**em uso**, piloto), `desigualdade-heroi-excecao`, `aventura-sobrevivencia` e `comedia-meme` (guardadas: só com pedido do usuário). Cada uma tem `SKILL.md` e `biblia-do-formato.md`. Como escolher o formato, a ordem de autoridade e o manifesto do episódio: `cerebro/formatos/LEIAME.md`. A `kromo-blocos-3d` continua sendo a receita de construção no Blender e não muda.
- **Desde 16/12/2026 só 3D** [usuário: "Os projetos em 2D eu vou parar por enquanto. Agora só vamos desenvolver projetos 3D"]: os Shorts 2D (S07, S08) param; todo vídeo novo é 3D (história e voz na NUVEM, animação no PC).
- Fase atual (antes de 16/12): o vídeo 01 e os Shorts S01 e S04 estão no ar (07 e 08/12). **Desde 10/12/2026:
  2 Shorts por dia; os longos (e a história 20) ficam de lado** [usuário]. O teste de identidade em 3D (Blocos em Cena) está parado.

## Regras e preferências do usuário

- **REGRA: sinceridade acima de agradar** (25/12/2026 [usuário: "lembre da regra de nunca me agradar nas respostas se isso afetar na sinceridade do que voce me falar"]; reforçada em 26/12/2026: "Nunca concorde comigo para me agradar; eu preciso de sinceridade na sua opinião. Não concorde caso eu esteja errado ou imcompleto no raciocionio"). Quando ele dá uma opinião ou um raciocínio, eu confiro com dados (medidas, frames, números) e digo onde ele está certo, onde está errado e o que falta, mesmo que ele não goste. Concordar só quando os dados concordam.
- **"Você me dá as ideias e eu aprovo."** Eu proponho; o usuário aprova ou pede mudança.
- **Independência e rapidez** (06/12/2026): "Quero te deixar o máximo independente
  possível. Quero que as coisas sejam rápidas." O jeito imperativo de 05/12 foi desfeito.
- **Imagens de referência para o ChatGPT vão num .zip** (06/12/2026), pelo chat: as
  referências de cada pedido (número do pedido e ordem de anexar no nome) e os prompts num
  .txt dentro do zip.
- **Sem pedir aprovação** (11/12/2026): "Não precisa mais pedir aprovação. Quero que você faça
  tudo sozinho. Me peça apenas as imagens" [usuário]. Eu decido e faço sozinho: bases e
  narrações, vozes (créditos da ElevenLabs: só dizer depois quanto gastei), montagem, postagem
  nos horários aprovados, ajustes na receita e no cérebro. **Ao usuário só peço as imagens** (os
  prompts num zip). Continua valendo: aviso o que fiz e registro tudo; apagar vídeo no YouTube e
  mudar o ambiente da nuvem continuam pedindo o ok dele (não dá para desfazer) [minha escolha].
- **Não copiar:** história, falas, personagens, arte, música e voz das referências.
- **Imagens:** eu escrevo o prompt completo; o usuário gera no ChatGPT e manda. Nunca pela
  ElevenLabs; evitar o OpenArt; imagens por código foram descartadas. Toda imagem que chega
  é conferida; as erradas voltam com o pedido pronto.
- **Créditos da ElevenLabs** só para a narração (nada de separar áudio). Uso livre entre os
  projetos do usuário.
- **Nada se perde entre sessões:** decisão nova vai no mesmo dia para o `DECISOES.md` (data
  + linha no "Registro") e, se mudar algo, para cá. Arquivos que o usuário manda pelo chat
  vão para o repositório.
- **Duas sessões, um projeto** (16/12/2026 [usuário]; substitui "uma sessão por vez"): **KROMO · PC** (3D, render, arquivos grandes) e **KROMO · NUVEM** (história, voz, postagem,
  desempenho). Conversam pelo repositório. **Ler o `COLABORACAO.md` no começo de toda sessão**: diz quem escreve em qual arquivo. Só uma sessão de cada lado por vez.
- **Arquivos para o usuário ver:** pelo chat (SendUserFile, até 400 MB, copiado antes para
  o scratchpad); ele não abre os caminhos do repositório.
- **Acesso barrado** (17/12/2026 [usuário]: "me pergunte se você precisar entrar em algo em vez de simplesmente não usar"): quando um site ou serviço barrar, aviso e peço ao usuário (ele entra, baixa e põe no Drive, ou libera). Não driblo proteção contra robôs (Pixabay: ele baixa e põe em `Músicas`).
- **Mudar de sessão: eu mesmo abro a nova** (21/12/2026 [usuário]: "Sempre que eu pedir para mudar de sessao, eu quero que voce mude de sessão para mim, Sempre"). Quando ele pedir: termino ou registro as tarefas, atualizo o estado (`coordenacao/estado-nuvem.md`, `docs/PROXIMA_SESSAO.md`), commit e push nas duas branches, e **crio a sessão nova** com o `create_session` (mesmo ambiente, este repositório, branch principal, título "KROMO · NUVEM"), com um pedido curto que manda ler o `CLAUDE.md`, o `COLABORACAO.md`, o `docs/PROXIMA_SESSAO.md` e o estado. Depois aviso o usuário com o nome da sessão nova. Não arquivo a antiga sem ele pedir.
- **Nunca apagar o vídeo pronto** (22/12/2026, vale em todas as sessões e em todos os projetos [usuário: "Na regra sobre apagar os arquivos, eu quero que você sempre deixe o vídeo pronto sem apagar. Apenas isso. Em todas as sessões e em todos os projetos"]). Na limpeza depois de postar, o **vídeo final** fica guardado (no Drive, em `Kromo entregas`). Só o resto pesado pode sair: cenas, quadros, testes, prévias e cópias. Isso muda o pedido de 21/12 do S11 ("Apague copias dele também"): o `s11-final-1080p30.mp4` fica.
- **Chaves e tokens:** nunca no chat nem no repositório; o usuário põe no ambiente.
- **Troca de sessão e identidade** (14/12/2026, vale para todo projeto do usuário: "Sempre que
  mudar de sessão salvar as informações definidas e manter a qualidade do projeto para que mesmo
  após muitas sessões ele não perca a identidade original" [usuário]). Ao começar, ler este arquivo e
  o `docs/PROXIMA_SESSAO.md`; decisão nova no mesmo dia no `DECISOES.md`; o que foi aprovado é a
  referência fixa (não muda sem pedido); ao mudar de sessão ou quando ela ficar grande: terminar ou
  registrar as tarefas, atualizar o estado, commit e push, e só então abrir a nova. A mesma regra
  está no script de preparo do ambiente da nuvem (vai para o `~/.claude/CLAUDE.md` de toda sessão).
- **Ferramentas do 3D e o que entregar** (15/12/2026): "Use Blender, sketchfab, poliheaven. Quando você analisar um
  vídeo frame a frame e precisar recriar indique as ferramentas necessárias para usar. Eu quero o resultado e você
  sabe o meio para alcança-lo. Nunca mande algo diferente do que eu pedir, se for ficar diferente me avise e explique
  o porquê" [usuário]. O 3D usa Blender + modelos do Sketchfab + texturas e luz (HDRI) do Poly Haven; bonecos feitos
  só por código não chegam no padrão. Toda análise quadro a quadro termina com a lista das ferramentas para recriar.
  Antes de entregar, conferir contra o pedido; se algo vai ficar diferente, avisar antes e dizer por quê.
- **REGRA: as ações dos personagens têm que ser reais** (25/12/2026 [usuário: "Use como regra. no vídeo da corda você errou feio... No vídeo as ações dos personagens são falsas e elas precisam ser reais. se ele falou que as pessoas estão segurando a corda, então ele tem que segurar a corda. no vídeo o boneco atravessa a corda e não encosta. no vídeo fala que puxou a vila inteira e você colocou cinco personagens. é uma vila, coloque pelo menos de 20 a 30. o velho puxou as pessoas. a corda e as pessoas tem que parecer serem puxadas pela corda. Você não está fazendo o básico que são as ações dos personagens condizerem com a ação deles"]). Toda ação da narração aparece **de verdade e no mesmo momento**: a mão encosta no que segura, nada atravessa nada, quem é puxado se move pela força (corda esticada, corpo inclinado), quem empurra encosta. **Quantidade também é ação**: "vila", "todo mundo", "a vila inteira" = **pelo menos 20 a 30 pessoas** na tela; "dez" = dez. Vale para o roteiro de planos (cada plano diz a ação física, o contato e quantas pessoas), para o PC (render) e para a NUVEM, que **não posta** vídeo 3D sem rodar `ferramentas/conferir_acoes.py` e olhar todos os quadros (`cerebro/postagem.md`).
- **O nome é "frame a frame"** (26/12/2026 [usuário: "Você está com uma mania de falar medição quadro a quadro. A regra é frame a frame!!!!!"]): toda análise de vídeo lê **todos os frames**, e nas respostas e documentos novos o nome é sempre "análise frame a frame", nunca "quadro a quadro" (o programa ainda se chama `quadro_a_quadro.py`, só o nome do arquivo).
- **Sem gastar Robux nem dinheiro** no Roblox (15/12/2026: "não é para gastar robux ou dinheiro" [usuário]): só itens
  grátis (catálogo usado em NPC no Studio, loja de criadores grátis); nada de comprar, publicar com custo ou anunciar.
- Marque cada coisa: [usuário] o usuário decidiu; [minha escolha]; [proposta] espera
  resposta; [medido] ou [observado].

## Decisões (o porquê em uma linha; detalhes e datas no `DECISOES.md`)

**Histórias**
- Histórias soltas (só o Kromo se repete); séries depois. Escolha do usuário.
- Ideias preferidas: 01, 20, 21, 22, 18, 23 (`ideias/banco-de-ideias.md`).
- **A fila (10/12/2026, só Shorts):** S02 e S03 (imagens chegaram, 10 voltaram para refazer; vozes gravadas), **S05, a
  espiã em Short**, e **S06, "todo mundo nasce velho"** (bases e narrações aprovadas; prompts em
  preparo). Antes era: S01 e S04; depois **a
  história 20, da espiã** (base aprovada; a narração precisa de mais falas: 39% → 45 a
  60%); a 21 fica reservada.
- **Folhas dos Shorts** (07/12/2026): no máximo 2 desenhos por folha, sem diminuir o total
  ("É para diminuir a quantidade por folha"); toda imagem do Short passa pelo
  `ferramentas/ampliar.py` antes de montar ("Ficou bom"). Só nos Shorts.
- No S01, a Bia mudou: cabelo liso platinado, óculos e presilha (referência do usuário).
- A câmera de lado (pan) dos Shorts fica como está ("está boa"); desde 10/12 o alvo da
  Blocos Vivos em pé é 1 a 8% e a receita tem `deriva_pan` 0,0055, `ppm` 180 e
  `fator_maximo` 1,4. O 1 a 2,5% do Custki fica para o 3D.
- Shorts de 2 a 3 min (S01 a S06 com base aprovada): cenas em pé; o Kromo usa as imagens
  oficiais. **Biblioteca fixa** (10/12/2026, `cerebro/shorts/biblioteca-fixa.md`): os cenários
  comuns não se geram de novo; meta de 12 a 15 imagens novas por Short. Toda ideia nova passa pela skill `cerebro-do-canal`.
- Vídeo 01: a Duda é a crush do Kromo, de leve, sem beijo; grito de menina no começo
  (Mixkit 2205, +4 semitons), porque o antigo "parecia o grito de um rato".
- Personagens guardados (`cerebro/personagens/`): a pop star **Neon**; a namorada
  **Viollet**, só em algumas histórias, de leve, sem beijo, roupa que cobre barriga e pernas.

**Postagem no YouTube**
- Não é "conteúdo para crianças", igual ao Custki.
- Toda postagem segue `cerebro/postagem.md`: privado com agendamento; horários aprovados
  (longos ter e qui 17h, dom 10h; **Shorts todo dia 12h e 18h**, desde 10/12/2026; nas férias,
  longos às 14h).
- **Títulos em teste:** com "| Animação Roblox" e até 90 caracteres (o programa recusa
  acima); o melhor vira o padrão. Nos próximos Shorts, testar 3 a 6 palavras em maiúsculas
  (10/12/2026).
- **Canal verificado** (06/12/2026): aceita vídeos de mais de 15 min e thumbnail
  personalizada pela API. Se um dia precisar dividir: `cerebro/partes.md`.
- Postar: `ferramentas/postar_youtube.py PACOTE` (confere) e `--confirmar` (envia, só com
  `"aprovado": true`). Todo Short e todo longo sai com o `postagem.json` pronto; toda
  segunda às 7h47 uma tarefa agendada confere o desempenho (`desempenho_youtube.py`).
- Um projeto do Google Cloud (`postagem-canais-516815`) para todos os canais, uma
  autorização por canal (`docs/postagem/tutorial-google-cloud.md`).
- O usuário faz no YouTube Studio: "Testar e comparar", fixar comentário, tela final.

**Thumbnails**
- **O padrão sai do teste A/B**, não da opinião ("as informações são mais importantes que
  minha opinião"). Rodada 1 do vídeo 01: `thumb-3` contra `ed-1a` e `ed-1b` sem texto.
- **Identidades com nome** (`cerebro/identidades.md`): conteúdo Kromo Conta e Kromo Curto;
  visual Blocos Vivos e **Blocos em Cena** (3D, parada; cada ponto separado por identidade
  em 10/12/2026); thumbnail **Choque do Kromo** (padrão) e **Emoção Dirigida** (em
  teste, não substitui o padrão). Identidade nova entra no catálogo no mesmo dia.
- A prova fica com "F" ("o 0 saía parecendo a letra o"); render de cinema e olhos maiores
  só nas thumbs. O texto entra na edição, pelo `ferramentas/thumbnail.py` (receitas JSON).

**Visual**
- O Kromo: uns 11 anos, moletom verde com capuz de cabeça de zumbi, curativo em X, jogger
  cinza-escura, tênis brancos de sola verde-limão. Oficiais em `producao/avatar/oficial/`.
  **No 3D** (15/12/2026) ele é o Kromo novo: sem o capuz de zumbi, moletom verde e boné de lado.
  **Mudou no mesmo dia** [usuário]: no 3D o Kromo é o **de cartola**: corpo liso sem roupas, cartola preta, gravata borboleta
  vermelha, proporção da `kromo-novo-ref.jpg` (`producao/testes/2026-12-15-bonecos-blender/kromo_cartola.py`).
  **Mudou em 16/12/2026** [usuário], e é o que vale no 3D: corpo de **blocos clássico** (para todos os bonecos), camisa e tênis verdes, calça preta,
  **cabelo metade verde-limão e metade branco** (oficial, "Ele será assim a partir de agora"), textura leve nas roupas de todos, contorno preto forte só nele e rostos bem expressivos (`producao/testes/2026-12-16-bonecos-blocos/`). O corte é o **topete para cima** com o alto em mechas corridas para trás (`estilos.topete`; o wolfcut foi testado e não ficou, 16/12/2026). **Boca proibida** [usuário: "Eu não quero boca assim nunca"]: a de anime, vermelha, em V, com um dentinho só. A parceira dele no 3D é a **Ana** [usuário] (`menina.ana`, cabelo marrom, mulher, corpo fino), no lugar da Nina.
  **Só no 3D**; os Shorts em 2D continuam com o do capuz [usuário].
- Prompt = linha do tema + o que mostra + bloco de estilo inteiro (`cerebro/prompt.md`);
  nenhuma imagem leva texto.
- Pele: tons reais; verde só nos zumbis; nunca o amarelo do Roblox clássico.
- **Cabelo** (06/12/2026, das próximas histórias em diante): meninas e mulheres sempre
  com aspecto de cabelo liso (nada cacheado, crespo ou armado); meninos podem ter
  cacheado, mas evite. Pele escura pode; pardos e indianos iguais. O vídeo 01 fica como
  está; a Bia do S01 foi refeita em 07/12 (lisa, platinada).
- Cenário vazio + personagem recortado: um cenário serve para muitos cortes.

**Montagem**
- Receita em `cerebro/modelo/montagem-base.json` (Shorts: `montagem-short.json`); todo
  vídeo passa em `ferramentas/conferir_padrao.py` (alvos em `alvos.json` e `alvos-short.json`).
- Câmera medida no Custki, soco de 2,5% em todo corte ("Dá ritmo"); de 25 a 34 cortes por
  minuto nos longos; legenda como a do Custki (minúsculas, Montserrat Black, palavras-chave
  em vermelho).
- Shorts: cada um tem `producao/shorts/<nome>/short.json` com ajustes próprios (velocidade
  da voz `ppm` e `fator_maximo`, `deriva_pan` 0,0055, `dividir_a_partir_de`), sem mudar a
  receita.

**Voz e som**
- **Regras de 18/12/2026** [usuário]: toda voz no **eleven_v4** ou no modelo mais novo e mais humano ("sempre gere audios do eleven v4 ou do modelo mais recente e humano que tiver"), direto na voz escolhida, **sem Voice Changer e sem acelerar** (no S11 a troca de voz saiu "ruim"); voz do S11: "Kile - Jovem Roblox" (`YazSAF6k0vEUami9OEMw`). A **Numbers é SEMPRE só o instrumental**, sem a voz cantada (regra reforçada em 24/12/2026 [usuário: "SEMPRE que usar a música numbers é só o instrumental. regra!!!!! Já disse isso antes"]; a leitura de 18/12, "versão cantada", estava errada). Valem acima das linhas antigas abaixo.
- **Voz do Kromo no 3D** (mudou em 17/12/2026 [usuário]: "Deixe a voz do killua, mas não descarte a outra"): o timbre agora é o da "Killua" (`2MC8tbiiH8EO6tQxvS7N`), com autorização [usuário]; a "Jovem - Roblox huss huss" (`OnEwwz38XcjRkhNk4du3`) fica guardada para o futuro. O resto da receita é o mesmo. Antes (16/12/2026 [usuário]: "Use essa voz"): o jeito de falar do Matheus (eleven_v4) com o timbre da voz clonada do usuário "Arthur jovem 02" (Voice Changer), na velocidade do Custki (7 sílabas por segundo, pausas de até 0,2 s). Receita em `roteiros/s04-preso-no-armario/narracao/03-kromo-3d/LEIAME.md`.
- **Som do 3D** (17/12/2026 [usuário]: "mude para o padrão B. Musica mais baixa"): `ferramentas/mixar_som.py` com `musica_db` −9, `duck_db` 10 e `efeitos_db` −7 (voz uns 14 dB acima do resto, a medida do S04 aprovado), efeitos presos às palavras, −11 LUFS (mapas em `roteiros/*/som-3d/`).
- **Músicas do 3D** (17/12/2026 [usuário]): fundo padrão = loop da **Numbers** (a parte que o Ryex usa) e da **7 Weeks & 3 Days** (25% mais rápida e mais aguda, a versão C); Burning Memory para monstro horripilante ou vale da estranheza, Libet's Delay para cenário antigo preto e branco, Warm Nights para coisas creepy (`cerebro/musicas-3d.md`; loops no Drive, `Músicas/Loops`; nunca no git).
- Narrador dos Shorts 2D: a voz 3 da ElevenLabs ("Kromo - narrador (voz 3)") com o tratamento E (pausa de
  0,35 s entre os períodos, começo mais alto, sem compressor). Escolhas do usuário.
- Vozes dos Shorts S01 e S04 gravadas com o ok do usuário ("Pode", 06/12/2026, 2.855
  créditos). S02 e S03: gravadas em 10/12/2026 (2.286 créditos). S05 e S06: gravadas em 10/12/2026 ("Pode", uns 2.461 créditos). Para os próximos, pedir o ok e dizer o custo antes. Próximos longos: voz em
  aberto (o usuário também quer narrar).
- Música uns 15 dB abaixo da voz (Shorts: 26 dB), provisória (Kevin MacLeod, CC BY 4.0).
  Efeitos do Mixkit (`producao/efeitos.json`).

**Método**
- **Identidade 3D (Blocos em Cena) parada** (10/12/2026: "Para por enquanto"); o teste no
  Blender fica em `producao/testes/2026-12-10-identidade-3d/`. Se voltar, vai pelo Roblox
  Studio, no computador do usuário (ele não tem avatar do Kromo no Roblox). Sem máquina com
  placa de vídeo na nuvem. O usuário vai criar conta no Sketchfab. Quer comprar um
  computador (a Pichau, R$ 8.806,82 no PIX, achou caro).
- Método de animação da LABS (skill `recriar-animacao`) e método B → C
  (`docs/metodo-b-para-c.md`). Roblox Studio: em aberto, para o futuro.

## Arquivos importantes

| Caminho | O quê |
|---|---|
| `docs/PROXIMA_SESSAO.md` | O estado exato, os próximos passos, os serviços e o "A confirmar" |
| `DECISOES.md` | Toda decisão, com data e detalhes; a parte 9 lista o que falta decidir |
| `cerebro/` (mapa: `cerebro/LEIAME.md`) | O cérebro: `regras.md`, `temas.md`, `prompt.md`, `retencao.md`, `postagem.md`, `thumbnail.md`, `identidades.md`, `partes.md`, `shorts/`, `modelo/`, `chatgpt/`, `testes/emocao-dirigida/` |
| `roteiros/NN-nome/` e `roteiros/sNN-nome/` | Um vídeo por pasta: `historia.md`, `roteiro.md`, `imagens.md`, `imagens/`, `narracao/`, `postagem.json` |
| `producao/video-01/` e `producao/shorts/` | A montagem (cenas, blocos, medidas); os vídeos ficam fora do git |
| `producao/avatar/`, `producao/voz.md`, `producao/som.md` | O Kromo, a voz e o som |
| `ferramentas/` (como usar: `ferramentas/LEIAME.md`) | Os scripts |
| `.claude/skills/` | `cerebro-do-canal` (ideia nova), `recriar-animacao` (cenas, movimento), `kromo-blocos-3d` (vídeo 3D com bonecos de blocos: o padrão aprovado em 16/12/2026) e as 4 skills por formato (`terror-com-virada` em uso; `desigualdade-heroi-excecao`, `aventura-sobrevivencia`, `comedia-meme` guardadas) |
| `cerebro/biblia/BIBLIA-PADRAO.md` | A bíblia de produção audiovisual padrão (desde 26/12/2026) |

## Como executar

Rode o Python sempre com `-I`. Os comandos mais usados:

```
python3 -I -m pytest -q ferramentas/                  # os testes (159 passavam em 06/12/2026)
python3 -I ferramentas/narrar.py PASTA                # mostra os caracteres (custo: × 0,44 crédito); não gasta
python3 -I ferramentas/narrar.py PASTA --confirmar    # gera a voz: gasta créditos, pergunte antes
python3 -I ferramentas/avatar_pecas.py PASTA_IMAGENS producao/avatar/oficial PASTA_PECAS
python3 -I ferramentas/cenas_para_montagem.py producao/video-01/video.json   # ou producao/shorts/<nome>/short.json
python3 -I ferramentas/montar_teste.py PASTA_DO_BLOCO --pecas PASTA_PECAS [--previa] [--qps 60 --crf 18]
python3 -I ferramentas/conferir_padrao.py VIDEO.mp4   # o padrão do canal (Shorts: detecta sozinho)
python3 -I ferramentas/thumbnail.py RECEITA.json      # o texto da thumbnail, JPG 1280x720
python3 ferramentas/ampliar.py MODELO.pth ENTRADA.png SAIDA.png   # amplia 2x com nitidez (Shorts); instalar antes: ver o começo do arquivo
python3 -I ferramentas/drive.py listar ID_DA_PASTA    # Drive do usuário: conta, listar, baixar (só lê)
python3 -I ferramentas/postar_youtube.py PACOTE.json [--canal] [--confirmar]
```

Comandos em segundo plano morrem em 2 h: divida trabalhos longos em lotes.

## Como salvar o trabalho

1. Faça commit e push na branch da sessão.
2. Envie também para a branch principal, `claude/cloud-environment-setup-sj2adr`
   (autorizado pelo usuário para todas as sessões em 02/12/2026):

   `git fetch origin claude/cloud-environment-setup-sj2adr && git merge --no-edit FETCH_HEAD && git push origin HEAD:claude/cloud-environment-setup-sj2adr`

   Nunca reescreva a história da principal (nada de `--force`). Se o merge der
   conflito, pare e pergunte ao usuário.

## Ambiente e serviços

- Ambiente: "Canal-Hist-rias-Stickerman" (rede sem restrição). ElevenLabs e OpenAI: as
  chaves entram pelo proxy (se um script pedir, use `proxy-injected`).
- YouTube: variáveis `YT_CLIENT_ID`, `YT_CLIENT_SECRET` e `YT_TOKEN_<CANAL>` (5 canais),
  postas pelo usuário no ambiente; nunca imprimir os valores.
- Google Drive: vale só o do e-mail Arthur77atendimento@gmail.com, com as pastas da conta
  nova (links e aviso no topo de `docs/PROXIMA_SESSAO.md`); credencial no ambiente
  (`GDRIVE_CLIENT_ID`, `GDRIVE_CLIENT_SECRET`, `GDRIVE_TOKEN`).
- IDs, links, nomes exatos e parâmetros: `docs/PROXIMA_SESSAO.md`, parte 4.

## Onde paramos

- **S04 em 3D agendado** (16/12/2026): 17/12 às 12h, https://youtu.be/9-0V0zITXr0. S09 e S10 em 3D com o PC (tarefas 003 e 004).
- **Shorts agendados (2D, antes):** S02 em 11/12 às 18h (https://youtu.be/dX95OHvxfpo) e S03 em 12/12 às 12h
  (https://youtu.be/HOsE0SRCmMA) e S06 em 13/12 às 12h (https://youtu.be/TUK85w2Eavo). S05 em 12/12 às 18h (https://youtu.be/PHc_8xsxMFw). Próximos: **S07 (zelador ninja) e S08 (gamer famosa)**: voz gravada, pedidos de imagem enviados em 13/12; falta o usuário mandar as imagens, depois ampliar, montar e postar.
- **3D de volta (14/12/2026, PC novo):** análise do Ryex e receita prontas (`analises/06-ryex/`, `cerebro/3d/receita-3d.md`).
  **15/12/2026:** sessão no próprio PC (RTX 5060 Ti, Blender 5.3.1); itens 1 a 5 da receita aplicados e teste de
  **30 s** renderizado (~0,9 s por quadro). O usuário achou as prévias "ainda ruim" e vai dizer o que ajustar
  (ver `docs/PROXIMA_SESSAO.md`, nota de 15/12). O repositório agora é público [usuário].
  **15/12, 2ª parte:** os vídeos do Ryex e do Custki foram medidos quadro a quadro, lidos do Drive sem copiar (`analises/07-quadro-a-quadro/`). A bíblia foi adaptada (`cerebro/biblia/kromo-3d.md`). Há identidades novas em teste: **R6 de Cinema** e **Kromo Ligeiro**. O teste com bonecos R6 e áudio está em `producao/testes/2026-12-15-kromo-r6/`. Avaliado: **"Os bonecos ainda estão muito estranhos"**. A nova direção é vídeo sem cortes; a base definitiva é o boneco de terno (`cerebro/biblia/referencias-r6/`), e o **Kromo novo no 3D** fica sem o capuz de zumbi, com moletom verde e boné de lado. A continuação está em `producao/testes/2026-12-15-kromo-plano-unico/LEIAME.md`.
  **15/12, 9ª parte:** os 4 bonecos do Roblox Studio já atuam no Blender, na cena do S04 em plano único de 29 s (prévia: https://claude.ai/artifact/Q8BNhZmA8EP58gBGAxRYA3). O Kromo virou o de cartola (pedido do usuário; falta ele avaliar); depois, cenário com Sketchfab e Poly Haven e a versão final. Continuação: `producao/testes/2026-12-15-bonecos-blender/LEIAME.md`.
  **16/12, fim do dia:** elenco com cabelo natural e roupa com volume, Nina sem chapéu, rostos redesenhados quadro a quadro e cena com 19 planos e transições (`cena_viva.py`). Vídeo de 29 s renderizado e enviado. Depois: texturas no cenário, acabamento profissional (`ACABAMENTO.md`), wolfcut, 5 modelos de olhos e boca e **a menina de cabelo marrom no lugar da Nina** (corpo mais fino, rosto próprio, o modelo 6 "suave"). Vídeo **aprovado** em 16/12/2026 ("Está ótimo o vídeo criado" [usuário]): é a referência fixa do 3D, com a skill `kromo-blocos-3d` e a biblioteca visual (`cerebro/biblioteca/kromo-3d/`, página https://claude.ai/artifact/HfGLUW5KK79wc3vFNJgFES). Versão final (1080x1920, 60 qps) autorizada, com dois planos corrigidos. **Próximo [usuário]: o Short S04 inteiro ("preso no armário com a crush") refeito neste 3D.** Ver `producao/testes/2026-12-16-bonecos-blocos/LEIAME.md`, "A cena viva".
- No ar [medido, 10/12/2026]: Short S04 (https://youtu.be/5GLvRbUU0fo, 8.165 visualizações,
  retenção 60,56%), Short S01 (https://youtu.be/zO8-M6XoAhE, 1.387) e o vídeo 01 longo
  (https://youtu.be/0i1ru2xVGW4, só 1 visualização: a confirmar o motivo).
- O vídeo 01 não tem restrição nem erro no Studio [usuário]; motivo das poucas visualizações
  a investigar (impressões, cliques e origens do tráfego). O Studio já foi feito nos 3 vídeos.
- O 3D está parado. Computador: `docs/computador-para-3d.md` (quer comprar, mais barato).
- Próximo passo: 2 Shorts por dia (os longos parados). Primeiro S02 e S03 (folhas de 2
  desenhos, título de 3 a 6 palavras em maiúsculas); depois as narrações do S05 e do S06 para aprovar.
  Horários, biblioteca fixa e voz do S02 e do S03 aprovados em 10/12.
- Detalhes em docs/PROXIMA_SESSAO.md: leia no início da sessão e atualize antes de encerrar.
