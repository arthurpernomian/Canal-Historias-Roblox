# Próxima sessão: o estado exato do trabalho

Atualizado em 05/12/2026, no fim da sessão de 04/12/2026 (passou da meia-noite).

Leia este arquivo inteiro no começo da sessão e atualize antes de encerrar.
As regras e as decisões estão no `CLAUDE.md`; cada decisão, com a data e os
detalhes, no `DECISOES.md`. Marcas: [usuário] o usuário decidiu; [minha escolha];
[proposta] espera resposta; [medido] ou [observado].

## 0. Como começar

- Ambiente da nuvem: **"Canal-Hist-rias-Stickerman"**.
- Branch principal: **`claude/cloud-environment-setup-sj2adr`**. Todo o
  trabalho está nela. Cada sessão também tem uma branch própria (a de
  04/12/2026 foi `claude/epic-bell-a21ofl`, com o mesmo conteúdo). Se a
  sessão começar em outra:
  `git fetch origin claude/cloud-environment-setup-sj2adr && git checkout claude/cloud-environment-setup-sj2adr`.
  Como salvar: `CLAUDE.md`, "Como salvar o trabalho".
- Confira as ferramentas: `python3 -I -m pytest -q ferramentas/` (**139
  testes passavam em 05/12/2026**). Se faltar alguma biblioteca, o script do
  ambiente não rodou (parte 4).
- Responda em português do Brasil, em linguagem simples. O usuário gosta de
  propostas prontas para aprovar ("Você me dá as ideias e eu aprovo").

## 1. Próximos passos, em ordem

**[usuário]** = depende do usuário. **[eu]** = a sessão faz.

1. **[eu] Primeira ação:** resumir ao usuário onde paramos (até 8 linhas),
   fazer as perguntas da parte 6 ("A confirmar"), registrar as respostas no
   `DECISOES.md` (e no `CLAUDE.md`, se mudar algo de lá) e esperar o ok do
   usuário antes de continuar.
2. **[usuário] A opinião sobre o vídeo 01.** O vídeo inteiro, montado de
   novo com o lote 4, foi mandado ao usuário em 05/12/2026, de madrugada
   (a cópia leve, `producao/video-01/video-01-720p.mp4`). O que ele pedir de
   mudança vem antes de tudo (o vídeo 01 é a prioridade dele).
3. **[eu] Melhorias no vídeo 01 que não dependem do usuário** (propor e
   fazer, se ele não pedir outra coisa):
   - Os blocos 16 (23,4) e 17 (23,0) ficaram abaixo de 25 cortes por minuto
     (o vídeo inteiro dá 27,4 e passa). Dá para dividir mais linhas nas cenas
     (`producao/video-01/cenas/16-*.jsonl` e `17-*.jsonl`) e montar de novo
     só esses blocos.
   - Os 87 pontos de `roteiros/01-zero-vira-zumbi/narracao/sons-fora-do-texto.txt`
     ainda não foram ouvidos: nenhum `montagem.json` dos blocos usa o
     `"silenciar"`. Ouvir e silenciar os que forem "hum" de verdade.
   - Efeitos sonoros que não têm som pronto (o esbarrão, o portão, a pomba e
     outros) ficaram mudos. De onde vêm os efeitos ainda está em aberto
     (`producao/som.md`).
   - Peças que faltam (ficaram com substitutas): o Kromo pequeno rindo sem
     capuz, correndo e envergonhado (linhas 341, 362 e 363 do roteiro), a
     mosca (127) e a bibliotecária (214). Se o usuário quiser, escrever um
     lote 5 pequeno, no mesmo formato do `roteiros/01-zero-vira-zumbi/lote-4-imagens.md`.
     O joinha do outdoor às 24:29 fica para a edição (a peça não fica no
     alto do cenário). Às 10:59 o Kromo já é zumbi; a pose de joinha é do
     Kromo normal, por isso entrou o zumbi feliz.
4. **[eu] Os Shorts S01 a S03** (alvos e receita aprovados em
   `cerebro/modelo/alvos-short.json` e `montagem-short.json`; narrações de 2
   a 3 min aprovadas; "o máximo de movimento possível"):
   - Os `roteiros/s0*/imagens.md` foram escritos para as versões de 1 min
     (24, 22 e 22 imagens). Falta escrever os prompts das peças que as
     narrações de 2 a 3 min pedem a mais, em pé (9:16), só deste Short
     (nunca reaproveitar imagens do vídeo 01).
   - A montagem ainda não usa imagens em pé de verdade: o `montar_teste.py`
     só faz um recorte 9:16 da tela de 16:9 (o jeito do trailer reprovado,
     "a imagem ficou distorcida"). Fazer a montagem aceitar imagens 9:16
     antes de montar qualquer Short.
   - **[usuário]** A voz dos Shorts: "Ainda não grave as vozes". Antes de
     gravar, calcular o custo com `narrar.py PASTA` e pedir o ok.
5. **[usuário] Aprovar a base da história 31**, "Fiquei PRESO no ARMÁRIO
   da escola com a minha CRUSH por 24 HORAS 🔒" (ideia do usuário,
   05/12/2026): `roteiros/31-preso-no-armario/historia.md`, com 5 perguntas
   no fim ("Para o usuário decidir"). Depois da aprovação, a narração
   (`roteiro.md`), pela skill `cerebro-do-canal`.
5b. **[eu] A narração da história 20** (`roteiros/20-menina-espia/historia.md`,
   base aprovada): escrever o `roteiro.md` e mandar para aprovar, pela skill
   `cerebro-do-canal`.
6. **[usuário] Qual história vem antes da 21** (a 21 está reservada).
   Proposta: a 22, "Preso no PARQUE com o meu RIVAL" (`ideias/banco-de-ideias.md`).
7. **[usuário]** O que ainda falta decidir: `DECISOES.md`, parte 9 (o nome do
   canal, "conteúdo para crianças", a música e os efeitos, o tamanho do
   gancho, o cérebro, a voz dos próximos vídeos e outros).

## 2. O que está pronto, pela metade e testado

### Pronto

| O quê | Onde | Testado? |
|---|---|---|
| **O vídeo 01 inteiro** (26:54), com os lotes 1 a 4 de imagens | `producao/video-01/video-01.mp4` e `video-01-720p.mp4` (fora do git; montar de novo com os comandos abaixo) | Passou em todas as regras do `conferir_padrao.py` em 05/12/2026 [medido]: 27,4 cortes por minuto, plano mediano de 2,07 s, soco de 2,9% em 94% dos planos, deriva de 1,93% e pan de 0,64% por segundo, saturação de 0,55, brilho de 0,68, −14 LUFS, música 16,56 dB abaixo da voz, 158 palavras por minuto e personagem se mexendo em 40% dos planos (a meta é 15%). Medidas em `producao/video-01/video-01-medidas.json` e `producao/video-01/movimento/` |
| A linha de montagem do vídeo inteiro | cenas em `producao/video-01/cenas/NN-*.jsonl` (uma cena por linha do roteiro) → `python3 -I ferramentas/cenas_para_montagem.py producao/video-01/video.json` → `python3 -I ferramentas/montar_teste.py producao/video-01/blocos/BLOCO --pecas PASTA_DAS_PEÇAS` para cada um dos 20 blocos → `python3 -I ferramentas/juntar_video.py producao/video-01/video.json` → `python3 -I ferramentas/conferir_padrao.py producao/video-01/video-01.mp4` | As peças saem de `python3 -I ferramentas/avatar_pecas.py roteiros/01-zero-vira-zumbi/imagens PASTA` e de `... producao/avatar/oficial PASTA` (a mesma pasta). Cada bloco leva uns 3 min por minuto de vídeo; 3 blocos ao mesmo tempo cabem nos 4 processadores. O `conferir_padrao.py` no vídeo inteiro leva mais de 10 min: rode em segundo plano. A música fica em `producao/video-01/musicas/` (fora do git; baixada pelo `video.json`) |
| Os lotes 1 a 4 de imagens do vídeo 01 (128 imagens) | `roteiros/01-zero-vira-zumbi/imagens/` e `producao/avatar/oficial/`; prompts em `imagens.md`, `para-gerar-lote-3.md` e `lote-4-imagens.md` | Todas conferidas [observado]. As folhas são cortadas pelo `avatar_pecas.py` (a lista `FOLHAS` diz o nome de cada peça, na ordem: em cima à esquerda, em cima à direita, embaixo à esquerda, embaixo à direita) |
| A narração gravada do vídeo 01 | o começo reaproveita o vídeo modelo; o resto, 20 blocos em `roteiros/01-zero-vira-zumbi/narracao/` | Gerada em 04/12/2026 (10.212 créditos) |
| O vídeo modelo (o primeiro minuto do vídeo 01, 62,5 s) | `producao/testes/2026-12-03-primeiro-minuto/` | Aprovado pelo usuário; é a abertura do vídeo inteiro |
| A receita e os alvos do padrão | `cerebro/modelo/montagem-base.json` e `alvos.json` | — |
| A receita e os alvos dos Shorts | `cerebro/modelo/montagem-short.json` e `alvos-short.json`; análise em `analises/03-custki-shorts/` | Aprovados pelo usuário em 04/12/2026 |
| As bases e narrações dos Shorts S01 (2:53), S02 (2:24) e S03 (2:10) | `roteiros/s01-diretora-apaixonada/`, `s02-troquei-com-o-cachorro/`, `s03-tenis-que-corre-sozinho/` | Aprovadas; imagens ainda não geradas; voz não gravada |
| A base da história 20 | `roteiros/20-menina-espia/historia.md` | Aprovada (vilão aluno do 9º ano, mistério resolvido no fim, duto, "ATRÁS" em maiúsculas) |
| A base da história 21 | `roteiros/21-guarda-costas/historia.md` | Reservada pelo usuário |
| O Kromo oficial e o Kromo zumbi | `producao/avatar/oficial/` | Conferido |
| O cérebro do canal | `cerebro/` (mapa em `cerebro/LEIAME.md`) | Ainda [proposta] |
| A biblioteca visual, versão 7 | `cerebro/biblioteca/biblioteca-visual.html` e https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp | Publicada em 03/12/2026 |

### Pela metade

- **Vídeo 01:** os 3 ajustes da parte 1, passo 3 (blocos 16 e 17, sons fora
  do texto, efeitos mudos, 5 peças que faltam).
- **Shorts:** prompts das peças a mais (versões de 2 a 3 min) e a montagem
  com imagens em pé (parte 1, passo 4).
- **O guia de narração:** só a parte 1 (`producao/voz/guia-de-narracao.md`),
  para o caso de o usuário narrar os próximos vídeos.
- **O avatar:** faltam a versão para thumbnail (pedido 5, em
  `producao/avatar/prompts-chatgpt.md`) e as 14 expressões novas dos temas
  (pedidos A1 a A4, em `cerebro/chatgpt/pedidos.md`). O usuário gera.

### Não testado

- O vídeo 01 inteiro ainda não foi visto pelo usuário (mandado em 05/12/2026).
- Nenhum Short de história foi montado (falta a montagem com imagens em pé).
- A textura dos materiais: fica para o próximo vídeo [usuário].

## 3. O que foi tentado e descartado, e por quê

| Tentado | Por que saiu |
|---|---|
| Imagens feitas por código (render 3D no navegador, three.js): o Kromo, o Kromo zumbi e o corredor da cena 1B | O usuário viu o resultado: "Se gerar imagens por código ficar assim como resultado final, esqueça e descarte a ideia". Vale também para os cenários. Não propor de novo. Registro: `producao/testes/2026-12-03-imagens-por-codigo/LEIAME.md` |
| Gerar imagens pela ElevenLabs | Proibido pelo usuário: os créditos são só para a narração |
| Imagens do OpenArt | "Evite usar a open art". As do primeiro teste do gancho saíram com as cores fracas (saturação 0,27; as do ChatGPT têm 0,46) |
| Gerar as imagens pela API da OpenAI | A conta está sem créditos, e o usuário escolheu o ChatGPT ("Vou gerar pelo chat gpt") |
| A voz "Cicero" | "Troque a voz do narrador" |
| A "Criada 1" (voz provisória) | Na audição, o usuário escolheu a voz 3 ("Voz 3") |
| O modelo eleven_v3, com marcas de emoção no texto | A versão C (eleven_multilingual_v2, sem marcas) ficou mais parecida com a narração do Custki nos números |
| Acelerar a narração até 230 palavras por minuto e usar compressor | A voz ficou rápida (8,4 sílabas por segundo; o Custki fala 7) e distorcida (o chiado subiu 5,2 dB). Saíram o esticador e o compressor |
| A voz D (na velocidade do Custki, 180 palavras por minuto) | O usuário escolheu a E ("Opção E"), na velocidade em que a voz veio |
| Separar áudio com os créditos da ElevenLabs | Proibido pelo usuário |
| A foto de um zero no começo do vídeo 01 (o meteoro e o zumbi com brócolis) | "A foto de um zero é muito ruim": no lugar, a prova com zero em primeira pessoa e a aluna virando zumbi. O meteoro ficou para mais adiante na história |
| A faixa da festa na cena 5 | "Ficam os balões". A faixa ficou guardada em `imagens/cena-05-faixa.png` |
| A pausa de 0,5 s depois do "zero" | Cortava a vogal: "O som do zero saiu cortado, arrume" |
| O primeiro minuto com um corte por linha (20 cortes por minuto) | "Fica a versão com mais cortes" (26 por minuto). A outra ficou guardada como `primeiro-minuto-um-corte-por-linha.mp4` |
| A câmera antiga (aproxima 0,6%, anda 1% e soco só nos acentos) | A receita medida no Custki, com soco em todo corte, "Dá ritmo" |
| A primeira medição da câmera lenta | Media cerca de um quarto do valor certo. A ferramenta foi corrigida e as 5 referências, medidas de novo |
| A legenda em maiúsculas, a 82% da altura | "A legenda pode ser como a dele" (a do Custki) |
| A cena 13 com as mães de pele amarela | Refeita pelo usuário no ChatGPT; virou a regra da pele das pessoas |

## 4. Ferramentas, conectores e serviços

**Nenhuma chave fica no repositório.** As chaves da ElevenLabs e da OpenAI
ficam no ambiente da nuvem, como "network secrets", e o proxy põe nas
requisições. Se um script pedir a chave, use o valor `proxy-injected`.

### GitHub e git

- Repositório: `arthurpernomian/Canal-Historias-Roblox` (privado). O nome
  antigo, `arthurpernomian/Canal-Hist-rias-Stickerman`, continua funcionando
  como remote; o push avisa "This repository moved" e funciona.
- Branch: `claude/cloud-environment-setup-sj2adr`. Como salvar: `CLAUDE.md`,
  "Como salvar o trabalho".
- Nos commits, use as linhas de autoria que o sistema da sessão pedir. Fora
  delas, nenhum nome de modelo em arquivos nem em mensagens de commit.

### Ambiente da nuvem

- Nome: "Canal-Hist-rias-Stickerman". ID: `env_01TkWh7Qi2ngH7DankB94gru`.
  Pessoal. Repositório ligado a ele: `arthurpernomian/Canal-Hist-rias-Stickerman`.
- Rede em 04/12/2026: **sem restrição** ("unrestricted") [observado]. Antes,
  a rede era limitada, com os registros de pacotes, os servidores MCP e estes
  14 endereços liberados: elevenlabsusercontent.com, cdn.openart.ai,
  www.youtube.com, i.ytimg.com, commons.wikimedia.org, upload.wikimedia.org,
  images.pexels.com, images.unsplash.com, mixkit.co, assets.mixkit.co,
  incompetech.com, drive.google.com, drive.usercontent.google.com e
  dl.fbaipublicfiles.com. Quem mudou e quando: "A confirmar" (parte 6).
- Variável: `LANG`.
- Network secrets (só os nomes; os valores ninguém vê): `api.elevenlabs.io`
  (cabeçalho `xi-api-key`) e `api.openai.com` (cabeçalho `Authorization`).
- O script de instalação, na íntegra:

  ```
  #!/bin/bash
  set -e
  apt-get install -y fonts-dejavu-core fonts-liberation
  pip install yt-dlp moviepy pillow pydub audioop-lts openai elevenlabs requests
  pip install praat-parselmouth soundfile scipy librosa opencv-python-headless
  ```

- Outros ambientes do usuário, que este projeto não usa: Canal-Filosofico
  (`env_014DrST1Sre5fcNV9TN8vN2E`), Default (`env_012yrVASTxhwZpMZLVmZgyEV`)
  e Projeto-v-deos (`env_01G6CwvhYVRhBa2jzgy5Eq6G`).
- Mudar o ambiente: só depois de perguntar ao usuário.

### ElevenLabs (a narração)

- Plano Creator. Em 05/12/2026 a conta mostrava [observado]: 120.628 usados
  de 241.000 (o limite era 131.000 até 04/12/2026; subiu), 6 vozes salvas.
  Renova em 11/12/2026, 18:38 (UTC). Por que subiu o limite: "A confirmar".
- Custo [observado no histórico da conta]: 0,44 crédito por caractere do
  texto (o texto de antes e o de depois não são cobrados); Voice Changer: uns
  11 créditos por segundo de gravação.
- A voz do narrador: **"Kromo - narrador (voz 3)"**, código
  `UrwlBwt9ZeZjLAezplhj`, criada no Voice Design (modelo eleven_v3).
- Os ajustes de cada gravação (o `pedido.json` do `narrar.py`), na íntegra:

  ```
  {
    "voz": "Kromo - narrador (voz 3)",
    "voice_id": "UrwlBwt9ZeZjLAezplhj",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {"stability": 0.35, "similarity_boost": 0.8, "style": 0.45, "use_speaker_boost": true},
    "seed": 11,
    "previous_text": "a linha que vem antes (a voz não lê)",
    "text": "o texto do bloco",
    "next_text": "a linha que vem depois (a voz não lê)"
  }
  ```

  Sem marcas de emoção: o eleven_multilingual_v2 lê as marcas em voz alta, e
  o script recusa. Palavras em MAIÚSCULAS ganham destaque; reticências dão
  pausa. Exemplo real: `producao/testes/2026-12-03-primeiro-minuto/narracao-mundo/pedido.json`.
- O tratamento E (pausa de 0,35 s entre os períodos, começo deles mais alto,
  volume igualado, sem compressor) é aplicado na montagem, pela base
  (`cerebro/modelo/montagem-base.json`, `"narracao"`).
- Acesso: o conector "ElevenLabs" (por exemplo, `account_get_usage` para o
  saldo) e a API pelo proxy (`ferramentas/narrar.py`).
- **A confirmar:** desde 03/12/2026, o histórico da conta tem gravações com o
  modelo "eleven_v4" e sem nome de voz, que esta sessão nunca usou: às 00:34,
  de 05:59 a 06:53, às 19:32, de 20:11 a 20:16 e de 21:56 a 22:00 (UTC). Só
  entre 19:32 e 22:00 foram 10.682 créditos (de 73.917 para 84.599). Às
  00:34, junto com elas, aparece a voz "Canal Filosófico - voz do criador",
  de outro projeto do usuário. Parece ser esse projeto usando a mesma conta;
  se for, os 131 mil créditos do mês são divididos entre os dois canais.
  Depois das 22:00 de 03/12, saíram mais 387 créditos que não aparecem no
  histórico (de 84.599 para 84.986) [observado em 04/12/2026].

### Páginas publicadas (Artifacts)

- Biblioteca visual: https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp
  (versão 7; qualquer pessoa com o link abre). Para publicar de novo: gere com
  `python3 -I ferramentas/biblioteca_visual.py --assets assets --saida PASTA/biblioteca-visual.html`
  e publique esse arquivo no mesmo endereço (detalhes em
  `cerebro/biblioteca/LEIAME.md`).
- Guia de narração para o celular:
  https://claude.ai/artifact/LNaiRthGeSJYWbAkPFiZed (privada; só a parte 1).
  Arquivo: `producao/voz/guia-de-narracao.html`.

### Imagens

- **ChatGPT, do usuário:** gera todas as imagens com os prompts que a sessão
  escreve. O pacote do projeto do ChatGPT (instruções e 4 imagens de
  referência): `cerebro/chatgpt/LEIAME.md`.
- OpenArt: evitar. Projeto "Personal Project", pasta "Canal-Historia-Roblox";
  562 créditos em 03/12/2026 (plano Starter).
- API da OpenAI: sem créditos; parada. O saldo é separado da assinatura do
  ChatGPT e entra em platform.openai.com/settings/organization/billing. Preço
  por imagem estimado por terceiros, não conferido na página oficial: de
  poucos centavos a uns 20 centavos de dólar. Fontes:
  https://dev.to/tokenmixai/gpt-image-2-api-developer-guide-pricing-thinking-mode-and-production-integration-2026-28p5,
  https://openrouter.ai/openai/gpt-image-2/api,
  https://community.openai.com/t/openai-must-document-the-input-image-pricing-of-gpt-image-2-so-i-did/1382940
  e https://www.aipricing.guru/models/gpt-image-2/.

### Referências, música e fontes

- Pastas do Google Drive do usuário:
  https://drive.google.com/drive/folders/1-4QkTHoQ7FrT-OghOjawJc-Fxu2hi7Pb
  (2 vídeos: Custki e MSA) e
  https://drive.google.com/drive/folders/1D7QxYUUJIXXsNH1fe2TsE5Mcr_7ITZ_B
  (o tutorial da LABS e mais 3 referências). Como listar e baixar:
  `ferramentas/LEIAME.md` (o gdown lista a pasta; o download vai pelo `curl`
  no `drive.usercontent.google.com`). Em 04/12/2026, o conector do Google
  Drive estava pedindo autorização.
- YouTube: daqui não dá para baixar vídeos. Dados, comentários e thumbnails:
  `yt-dlp --js-runtimes node`. Legendas costumam ser bloqueadas por excesso
  de pedidos: não insista, transcreva a partir do arquivo de vídeo. Os dados
  do `yt-dlp` trazem o gráfico de partes mais repetidas do vídeo (`heatmap`).
  Ele mostra o que o público volta para ver; não mostra onde as pessoas saem
  do vídeo.
- Música provisória: Kevin MacLeod (incompetech.com, CC BY 4.0), "Monkeys
  Spinning Monkeys" (a cidade) e "The Snow Queen" (os momentos tensos). O
  `montar_teste.py` baixa sozinho; não fica no repositório.
- Fonte da legenda: Montserrat Black (licença OFL), em `ferramentas/fontes/`.
- Demucs (separar voz e música): não está instalado; o endereço do modelo
  era liberado na rede.

### Scripts (`ferramentas/`, como usar em `ferramentas/LEIAME.md`)

Os mais usados estão no `CLAUDE.md`. Os outros desta fase:

```
python3 -I ferramentas/roteiro_medir.py ROTEIRO.md --ppm 167 --comparar analises/01-custki-cidade-proibido-cobrir-o-rosto/transcricao.txt analises/02-msa-no-one-has-seen-my-real-face/transcricao.txt
python3 -I ferramentas/voz_pronta.py PASTA_DO_TESTE PASTA_DA_NARRACAO SAIDA.wav [--json montagem.json]
python3 -I ferramentas/cerebro_assets.py kromo|cenario IMAGEM --nome NOME
python3 -I ferramentas/cerebro_assets.py personagem FOLHA --nome NOME
python3 -I ferramentas/guia_narracao.py roteiros/01-zero-vira-zumbi/narracao-dicas.json
python3 -I ferramentas/medir_movimento.py VIDEO PASTA_SAIDA [--inicio S] [--fim S]
python3 -I ferramentas/medir_cores.py VIDEO planos.csv
python3 -I ferramentas/contar_enquadramentos.py VIDEO PLANOS.csv [LIMIAR]
python3 -I ferramentas/conferir_padrao.py VIDEO.mp4 [--movimento PASTA] [--sem-medir]
python3 -I -m pytest -q ferramentas/test_cerebro.py
```

O `montar_teste.py` lê o `montagem.json` da pasta: `"base"` (a receita),
`"divide"` (corta uma linha em dois numa palavra), `"silenciar"` (tira um som
fora do texto sem mexer no tempo) e a camada `perto` (a profundidade). Ele
grava `<video>-medidas.json` ao lado do vídeo.

## 5. Onde está a versão final de cada texto, prompt e configuração

Tudo o que foi definido está nestes arquivos, na íntegra:

| O quê | Onde |
|---|---|
| A receita da montagem (câmera, cor, legenda, voz e música) | `cerebro/modelo/montagem-base.json` |
| Os alvos do padrão | `cerebro/modelo/alvos.json` |
| As regras que nunca mudam | `cerebro/regras.md` |
| Os 9 temas e a linha de cada um | `cerebro/temas.md` |
| Os modelos de prompt e o bloco de estilo | `cerebro/prompt.md` |
| A receita de movimento e as medidas das referências | `cerebro/biblioteca/movimento.md` |
| O estilo, os personagens e as expressões | `cerebro/biblioteca/estilo.md` |
| As instruções e os pedidos do ChatGPT | `cerebro/chatgpt/instrucoes.txt` e `cerebro/chatgpt/pedidos.md` |
| Os prompts do avatar | `producao/avatar/prompts-chatgpt.md` |
| A história aprovada do vídeo 01 | `roteiros/01-zero-vira-zumbi/historia.md` |
| Como a narração é escrita e conferida | `roteiros/01-zero-vira-zumbi/plano.md` |
| A narração do vídeo 01 | `roteiros/01-zero-vira-zumbi/roteiro.md` |
| Os prompts das imagens do vídeo 01 (o gancho, as cenas 11 a 13 e as 15 folhas) | `roteiros/01-zero-vira-zumbi/imagens.md` |
| As bases das histórias 20 e 21 | `roteiros/20-menina-espia/historia.md` e `roteiros/21-guarda-costas/historia.md` |
| O método B → C, na íntegra | `docs/metodo-b-para-c.md` |
| O modelo de C aprovado | `analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md` |
| O método de animação (o tutorial da LABS) | `referencias/tutorial-animacao-labs.md` e a skill `recriar-animacao` |
| A voz: vozes testadas, códigos, custos | `producao/voz.md` |
| O guia de narração | `producao/voz/guia-de-narracao.md` |
| A música e os efeitos | `producao/som.md` |
| As ideias e os nomes do canal | `ideias/banco-de-ideias.md` e `ideias/nomes-do-canal.md` |
| A comparação com o Custki e as propostas de melhoria | `referencias/custki-e-nossa-producao.md` |
| Os quadros do Custki usados na comparação | `referencias/custki-quadros/` |
| Como passar as informações para o Claude (a resposta de 02/12/2026) | `docs/como-me-passar-informacoes.md` |
| As versões antigas das cenas 3, 7 e 13 e a imagem base do avatar (Pinterest) | `roteiros/01-zero-vira-zumbi/imagens/antigas/` e `producao/avatar/referencia/imagem-base-pinterest.jpg` |

## 6. A confirmar

1. **O que achou do vídeo 01?** O que mudar?
2. **Qual história vem antes da 21?** (proposta: a 22, "Preso no PARQUE com o meu RIVAL")
3. **Quer um lote 5 pequeno** com as peças que faltam no vídeo 01 (o Kromo
   pequeno rindo, correndo e envergonhado; a mosca; a bibliotecária)?
4. **Os créditos da ElevenLabs:** em 05/12/2026 a conta mostrava 120.628
   usados de 241.000 (renova em 11/12/2026). Depois da narração do vídeo 01,
   eram 95.198. Esta sessão não gerou voz depois disso: uns 25 mil créditos
   saíram por outro uso da mesma conta (talvez o projeto Canal Filosófico;
   ver parte 4). O usuário sabe?
5. **O Short trailer** (o recorte da imagem deitada foi reprovado): fica
   para depois ou sai?
6. **O limite da ElevenLabs** subiu de 131.000 para 241.000 créditos em
   04/12/2026. O plano mudou, ou foram créditos extras?

## 7. O que mudou no fim da sessão

- 05/12/2026 (madrugada): o vídeo 01 montado de novo com o lote 4 passou no
  padrão e foi mandado ao usuário (720p). Novo: `ferramentas/juntar_video.py`
  (emenda a abertura e os blocos e grava as medidas do vídeo inteiro). Este
  arquivo foi reescrito nas partes 0, 1, 2, 6 e 7.
- 04/12/2026: lote 4 (35 imagens) chegou, conferido e posto nas cenas dos 20
  blocos; o `FOLHAS` do `avatar_pecas.py` ganhou 9 folhas novas.
- 04/12/2026: o vídeo 01 foi montado inteiro pela primeira vez (467 cenas
  escritas por ajudantes; a linha de 9 palavras ou mais vira dois cortes
  sozinha; a música toca desde o começo de cada bloco).
- 04/12/2026: Shorts de 2 a 3 min, alvos e receita aprovados; narrações dos 3
  aprovadas; Roblox Studio em aberto; a diretora elegante.
- 04/12/2026: a história 20 aprovada e respondida; a 21 reservada; rede sem
  restrição; textura no próximo vídeo; conferir toda imagem e devolver as
  erradas.
