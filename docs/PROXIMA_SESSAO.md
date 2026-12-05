# Próxima sessão: o estado exato do trabalho

Atualizado em 05/12/2026, no fim da sessão de 05/12/2026 (branch da sessão: `claude/canal-historias-animadas-apsy7q`; tudo também na principal).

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
   `DECISOES.md` (e no `CLAUDE.md` e aqui, se mudar algo) e esperar o ok do
   usuário antes de continuar. Arquivos que ele precisa ler ou ouvir vão
   pelo chat, como arquivo (ele não abre os caminhos do repositório).
2. **[usuário] As respostas sobre o que foi mandado em 05/12/2026:** a
   identidade dos Shorts (`cerebro/shorts/identidade.md`), a base e a
   narração do Short S04 (`roteiros/s04-preso-no-armario/historia.md` e
   `roteiro.md`, com 5 perguntas no fim da base) e a amostra dos efeitos
   (`producao/efeitos/amostra/efeitos-do-video-01.mp3`).
3. **[eu] Short S01 (a diretora) e S04:** fazer o `montar_teste.py` aceitar
   imagens em pé (9:16) de verdade; hoje ele só recorta 9:16 de uma tela
   16:9, o jeito reprovado no trailer ("a imagem ficou distorcida"). Usar
   `cerebro/modelo/montagem-short.json` e `alvos-short.json`.
   - **[usuário]** gerar as 36 imagens do S01
     (`roteiros/s01-diretora-apaixonada/imagens.md`). Cada imagem que chegar
     é conferida.
   - **[eu]** depois da aprovação do S04, escrever os prompts dele, com
     todas as imagens que o padrão pede [usuário, 05/12/2026].
   - **[usuário]** a voz dos Shorts: "Ainda não grave as vozes". Calcular o
     custo com `narrar.py PASTA` e pedir o ok antes.
4. **[eu] A narração da história 20, a da espiã** (a próxima longa, depois
   dos 2 Shorts [usuário, 05/12/2026]): `roteiros/20-menina-espia/roteiro.md`,
   a partir da base aprovada, pela skill `cerebro-do-canal`, conferida com as
   10 perguntas de `cerebro/retencao.md`, parte 4. Vai para o usuário aprovar.
5. **[usuário] O lote 5 do vídeo 01** (`roteiros/01-zero-vira-zumbi/lote-5-imagens.md`).
   Quando chegar: conferir, pôr os nomes no `FOLHAS` do `avatar_pecas.py`,
   trocar as substitutas nas cenas (a lista está no fim do lote 5), montar
   de novo só os blocos 06, 10, 14 e 15 e juntar.
6. **[eu] Os 6 efeitos mudos do vídeo 01** (batida de funk, impressora,
   impressora engasgando, xerox, ronco de estômago, freada): achar sons com
   licença e pôr em `producao/efeitos.json`, se o usuário aprovar o Mixkit.
7. **[usuário]** O resto de `DECISOES.md`, parte 9 (o nome do canal,
   "conteúdo para crianças", a voz dos próximos vídeos e outros). O Short
   trailer fica para depois, com a identidade dos Shorts e imagens novas.

**Toda história nova** passa por `cerebro/retencao.md` (longos) ou
`cerebro/shorts/identidade.md` (Shorts); o caminho inteiro está em
`docs/manual-de-producao.md` [usuário: "Use essas informações sempre nos
nossos vídeos"].

## 2. O que está pronto, pela metade e testado

### Pronto

| O quê | Onde | Testado? |
|---|---|---|
| **O vídeo 01 inteiro** (26:52), com os lotes 1 a 4 de imagens e os ajustes de 05/12/2026; **aprovado pelo usuário** ("está ótimo", 05/12/2026) | `producao/video-01/video-01.mp4` e `video-01-720p.mp4` (fora do git; montar de novo com os comandos abaixo) | Passou em todas as regras do `conferir_padrao.py` em 05/12/2026, depois dos ajustes [medido]: 28,9 cortes por minuto (o bloco 11 ficou em 24; os 16 e 17 em 39 e 38), plano mediano de 1,98 s, soco de 2,9% em 94% dos planos, deriva de 1,96% e pan de 0,64% por segundo, saturação de 0,56, brilho de 0,68, −14 LUFS, música 16,56 dB abaixo da voz, 158 palavras por minuto e personagem se mexendo em 40% dos planos (a meta é 15%). Medidas em `producao/video-01/video-01-medidas.json` e `producao/video-01/movimento/` |
| A linha de montagem do vídeo inteiro | cenas em `producao/video-01/cenas/NN-*.jsonl` (uma cena por linha do roteiro) → `python3 -I ferramentas/cenas_para_montagem.py producao/video-01/video.json` → `python3 -I ferramentas/montar_teste.py producao/video-01/blocos/BLOCO --pecas PASTA_DAS_PEÇAS` para cada um dos 20 blocos → `python3 -I ferramentas/juntar_video.py producao/video-01/video.json` → `python3 -I ferramentas/conferir_padrao.py producao/video-01/video-01.mp4` | As peças saem de `python3 -I ferramentas/avatar_pecas.py roteiros/01-zero-vira-zumbi/imagens PASTA` e de `... producao/avatar/oficial PASTA` (a mesma pasta). Cada bloco leva uns 3 min por minuto de vídeo; 3 blocos ao mesmo tempo cabem nos 4 processadores. O `conferir_padrao.py` no vídeo inteiro leva mais de 10 min: rode em segundo plano. A música fica em `producao/video-01/musicas/` (fora do git; baixada pelo `video.json`) |
| Os lotes 1 a 4 de imagens do vídeo 01 (128 imagens) | `roteiros/01-zero-vira-zumbi/imagens/` e `producao/avatar/oficial/`; prompts em `imagens.md`, `para-gerar-lote-3.md` e `lote-4-imagens.md` | Todas conferidas [observado]. As folhas são cortadas pelo `avatar_pecas.py` (a lista `FOLHAS` diz o nome de cada peça, na ordem: em cima à esquerda, em cima à direita, embaixo à esquerda, embaixo à direita) |
| A narração gravada do vídeo 01 | o começo reaproveita o vídeo modelo; o resto, 20 blocos em `roteiros/01-zero-vira-zumbi/narracao/` | Gerada em 04/12/2026 (10.212 créditos) |
| O vídeo modelo (o primeiro minuto do vídeo 01, 62,5 s) | `producao/testes/2026-12-03-primeiro-minuto/` | Aprovado pelo usuário; é a abertura do vídeo inteiro |
| Montar o vídeo 01 de novo, inteiro | Crie `producao/video-01/musicas/`; gere as peças (`avatar_pecas.py` das duas pastas para uma pasta só); rode os blocos 2 por vez (`ls producao/video-01/blocos \| xargs -P 2 -I{} sh -c "python3 -I ferramentas/montar_teste.py producao/video-01/blocos/{} --pecas PASTA > producao/video-01/blocos/{}/log.txt 2>&1"`), em 2 lotes de 10 (cada lote leva uma hora; um comando em segundo plano para em 2 h); depois `juntar_video.py`, `conferir_padrao.py` (uns 10 min) e a cópia 720p (`ffmpeg -i video-01.mp4 -vf scale=-2:720 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k video-01-720p.mp4`) | Feito assim em 05/12/2026 |
| A receita e os alvos do padrão | `cerebro/modelo/montagem-base.json` e `alvos.json` | — |
| A receita e os alvos dos Shorts | `cerebro/modelo/montagem-short.json` e `alvos-short.json`; análise em `analises/03-custki-shorts/` | Aprovados pelo usuário em 04/12/2026 |
| As bases e narrações dos Shorts S01 (2:53), S02 (2:24) e S03 (2:10) | `roteiros/s01-diretora-apaixonada/`, `s02-troquei-com-o-cachorro/`, `s03-tenis-que-corre-sozinho/` | Aprovadas; imagens ainda não geradas; voz não gravada |
| A base da história 20 | `roteiros/20-menina-espia/historia.md` | Aprovada (vilão aluno do 9º ano, mistério resolvido no fim, duto, "ATRÁS" em maiúsculas) |
| A base da história 21 | `roteiros/21-guarda-costas/historia.md` | Reservada pelo usuário |
| O Kromo oficial e o Kromo zumbi | `producao/avatar/oficial/` | Conferido |
| O cérebro do canal | `cerebro/` (mapa em `cerebro/LEIAME.md`) | Ainda [proposta] |
| A biblioteca visual, versão 7 | `cerebro/biblioteca/biblioteca-visual.html` e https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp | Publicada em 03/12/2026 |

### Pela metade

- **Vídeo 01:** o lote 5 (3 peças com substitutas) e 6 efeitos sonoros
  mudos (parte 1, passos 3 e 4).
- **Shorts:** prompts do S02, S03 e S04; a montagem com imagens em pé
  (parte 1, passo 5).
- **O guia de narração:** só a parte 1 (`producao/voz/guia-de-narracao.md`),
  para o caso de o usuário narrar os próximos vídeos.
- **O avatar:** faltam a versão para thumbnail (pedido 5, em
  `producao/avatar/prompts-chatgpt.md`) e as 14 expressões novas dos temas
  (pedidos A1 a A4, em `cerebro/chatgpt/pedidos.md`). O usuário gera.

### Não testado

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
| A história 31 ("preso no armário com a minha crush") como vídeo longo | O usuário mandou fazer Short (S04). A base longa ficou como rascunho em `roteiros/31-preso-no-armario/historia.md` |
| Silenciar os 86 pontos do `sons_fora_do_texto.py` | Só 4 eram som fora do texto de verdade (confirmados no ouvido e pelo faster-whisper); os outros são o começo de palavras. Silenciados só os 4 (blocos 05, 07, 10 e 14, no `video.json`) |
| Busca do Mixkit com `?q=` | Não filtra. Use as páginas de tag: `https://mixkit.co/free-sound-effects/<tag>/` |
| faster-whisper com o caminho do arquivo | Erro `av.open() got an unexpected keyword argument 'metadata_errors'`. Passe um array numpy float32 (16 kHz, mono) tirado com o ffmpeg |
| Montar os 20 blocos do vídeo 01 num comando só em segundo plano | Leva mais de 2 h (2 blocos por vez, uns 6 min por bloco) e o limite de um comando em segundo plano é 2 h: os 2 últimos foram cortados e montados de novo à parte. Divida em 2 lotes |
| Baixar as músicas sem a pasta `producao/video-01/musicas/` | O curl falhou (código 23) e os 20 blocos caíram. Crie a pasta antes |
| Usar os primeiros 2:30 do longo como Short (o Custki faz) | O usuário decidiu que os Shorts têm imagens e identidade próprias |

## 4. Ferramentas, conectores e serviços

**Nenhuma chave fica no repositório.** As chaves da ElevenLabs e da OpenAI
ficam no ambiente da nuvem, como "network secrets", e o proxy põe nas
requisições. Se um script pedir a chave, use o valor `proxy-injected`.

### GitHub e git

- Repositório: `arthurpernomian/Canal-Historias-Roblox` (privado). O nome
  antigo, `arthurpernomian/Canal-Hist-rias-Stickerman`, continua funcionando
  como remote; o push avisa "This repository moved" e funciona.
- Branch principal: `claude/cloud-environment-setup-sj2adr`. A sessão de
  05/12/2026 trabalhou em `claude/canal-historias-animadas-apsy7q` e mandou
  tudo também para a principal (as duas estão iguais). Como salvar:
  `CLAUDE.md`, "Como salvar o trabalho".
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
- Efeitos sonoros provisórios: Mixkit (licença gratuita do Mixkit, "Sound
  Effects Free License"). O catálogo `producao/efeitos.json` tem 45 efeitos
  (`id`, `titulo`, `url`, `ate_s`, `nivel_db`); o `montar_teste.py` baixa o
  preview `https://assets.mixkit.co/active_storage/sfx/{id}/{id}-preview.mp3`
  para `producao/efeitos/cache/` (fora do git). A amostra para o usuário
  ouvir: `producao/efeitos/amostra/` (o "grito" não estava baixado e ficou
  fora dela).
- Transcrição dos vídeos de referência: faster-whisper, modelo "small", no
  computador da nuvem (não gasta créditos).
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
grava `<video>-medidas.json` ao lado do vídeo. No `video.json` do vídeo
inteiro, cada bloco pode ter `"silenciar"` e `"dividir_a_partir_de"` (o
número de palavras a partir do qual uma linha vira dois cortes; nos blocos
16 e 17, 4), que o `cenas_para_montagem.py` passa para o bloco.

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
| As regras de retenção dos vídeos longos (com a conferência de 10 perguntas) | `cerebro/retencao.md` |
| As análises de retenção, quadro a quadro | `analises/01-custki-cidade-proibido-cobrir-o-rosto/retencao.md`, `analises/03-custki-obrigado-a-casar/retencao.md`, `analises/02-msa-no-one-has-seen-my-real-face/retencao.md`, `analises/04-msa-im-a-secret-star/retencao.md`, `analises/05-tenkai-renasci-como-tigre-gordo/retencao.md`, `analises/03-custki-shorts/retencao-shorts.md` |
| A identidade dos Shorts [proposta] | `cerebro/shorts/identidade.md` |
| A receita e os alvos dos Shorts (aprovados) | `cerebro/modelo/montagem-short.json` e `alvos-short.json` |
| O manual de produção (o PDF do usuário preenchido, com os 4 prompts) | `docs/manual-de-producao.md`; o PDF original em `docs/recebidos/Bases_Criacao_Canal_do_0.pdf` |
| Os Shorts: bases, narrações e prompts | `roteiros/s01-diretora-apaixonada/` (36 prompts em `imagens.md`), `s02-troquei-com-o-cachorro/`, `s03-tenis-que-corre-sozinho/`, `s04-preso-no-armario/` (base e narração propostas) |
| O lote 5 do vídeo 01 (prompts) | `roteiros/01-zero-vira-zumbi/lote-5-imagens.md` |
| O plano de montagem do vídeo 01 | `producao/video-01/video.json` e `producao/video-01/cenas/*.jsonl` |
| Os efeitos sonoros | `producao/efeitos.json` |
| A base longa da ideia 31 (rascunho) | `roteiros/31-preso-no-armario/historia.md` |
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

1. **A identidade dos Shorts** (mandada pelo chat em 05/12/2026): aprova?
2. **O Short S04 do armário** (base e narração mandadas pelo chat): aprova?
   E as 5 perguntas do fim da base:
   - o título: "PRESO NO ARMÁRIO COM A CRUSH 🔒" ou "NÃO SE ESCONDA NO
     ARMÁRIO 😭"?
   - a crush é a Nina, a vizinha de muro?
   - as mães não descobrem nada, ou descobrem no fim e acham graça?
   - a piadinha do banheiro pode ficar?
   - os mil balões na sala dos professores servem como a trolagem?
3. **Os efeitos do Mixkit** (amostra mandada pelo chat): podem ficar como a
   fonte dos efeitos?
4. **O Kromo nos Shorts:** cada Short tem as próprias imagens [usuário]. Isso
   vale também para as folhas do Kromo (gerar folhas em pé novas para cada
   Short), ou o Kromo pode usar as folhas oficiais de `producao/avatar/oficial/`?
   A resposta de 05/12/2026 ("Sempre mande a quantidade de imagens que forem
   necessárias") não respondeu esse ponto.
5. **A rede do ambiente** mudou para "sem restrição" em 04/12/2026: quem
   mudou e se fica assim (parte 4).
6. **Os créditos da ElevenLabs:** o usuário comprou extras ("comprei extras")
   e sabe de onde vieram os gastos de outro projeto ("Sei da onde foi"). O
   saldo de hoje não foi conferido.

## 7. O que mudou no fim da sessão

- 05/12/2026 (fim): vídeo 01 aprovado; a fila (S01, S04, depois a história
  20); a regra do número de imagens; a amostra dos efeitos; arquivos para o
  usuário vão pelo chat. Partes 1, 2, 3, 4 e 6 reescritas.
- 05/12/2026: análise de retenção dos vídeos do Drive → `cerebro/retencao.md`;
  identidade dos Shorts (proposta); Short S04 (base e narração); prompts do
  S01 e do lote 5; efeitos sonoros por catálogo (`producao/efeitos.json`,
  `montar_teste.py`); `"silenciar"` e `"dividir_a_partir_de"` por bloco no
  `cenas_para_montagem.py`; manual de produção (`docs/manual-de-producao.md`);
  o vídeo 01 montado de novo. Este arquivo foi reescrito nas partes 1, 2, 6 e 7.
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
