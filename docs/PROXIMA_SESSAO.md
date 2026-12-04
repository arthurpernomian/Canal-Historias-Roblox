# Próxima sessão: o estado exato do trabalho

Atualizado em 04/12/2026, no fim da sessão que trabalhou de 02 a 04/12/2026.

Leia este arquivo inteiro no começo da sessão e atualize antes de encerrar.
As regras e as decisões estão no `CLAUDE.md`; cada decisão, com a data e os
detalhes, no `DECISOES.md`. Marcas: [usuário] o usuário decidiu; [minha escolha];
[proposta] espera resposta; [medido] ou [observado].

## 0. Como começar

- Ambiente da nuvem: **"Canal-Hist-rias-Stickerman"**.
- Branch: **`claude/cloud-environment-setup-sj2adr`**, a única do
  repositório. Se a sessão começar em outra:
  `git fetch origin claude/cloud-environment-setup-sj2adr && git checkout claude/cloud-environment-setup-sj2adr`.
- Confira as ferramentas: `python3 -I -m pytest -q ferramentas/` (132 testes
  passavam em 04/12/2026). Se faltar alguma biblioteca, o script do ambiente
  não rodou (parte 4).
- Responda em português do Brasil, em linguagem simples. O usuário gosta de
  propostas prontas para aprovar ("Você me dá as ideias e eu aprovo").

## 1. Próximos passos, em ordem

**[usuário]** = depende do usuário. **[eu]** = a sessão faz.

1. **[eu] Primeira ação:** resumir ao usuário onde paramos (até 8 linhas),
   fazer as perguntas da parte 6 ("A confirmar"), registrar as respostas no
   `DECISOES.md` (e no `CLAUDE.md`, se mudar algo de lá) e esperar o ok do
   usuário antes de continuar.
2. **[usuário] Ver o vídeo modelo montado de novo:**
   `producao/testes/2026-12-03-primeiro-minuto/primeiro-minuto.mp4` (62,5 s).
   O usuário aprovou o modelo e, na mesma mensagem, pediu mudanças; o vídeo
   com elas ainda não foi visto: a legenda como a do Custki, a
   profundidade, o Kromo entrando acenando no plano da cidade e a cena 13
   refeita. O vídeo já foi mandado pelo chat em 03/12/2026. Se o usuário
   pedir mudança na receita, ela muda em `cerebro/modelo/montagem-base.json`, só com
   a aprovação do usuário; depois, monte de novo e confira (parte 4, "Scripts").
3. **[usuário] Ler e aprovar (ou corrigir) a narração do vídeo 01:**
   `roteiros/01-zero-vira-zumbi/roteiro.md`, 5 partes, 25:21 e 4.232
   palavras. No fim de cada parte, "Notas da parte N" lista o que mudou em
   relação à história aprovada. O que mais mexe na história:
   - parte 1: o Kauã virou zumbi porque dormiu em cima da prova, e "quase
     ninguém" tirava zero ("o último zumbi era o Kauã"); a padaria vem antes
     do aviso da diretora; no gancho, a diretora fica sem nome, e "Socorro"
     entra como piada no gatilho;
   - parte 2: quem ri do aviso da Duda é a **professora**, e não um professor
     (a imagem dela já existe);
   - parte 4: o Kauã não aparece na assembleia, porque está preso na gráfica
     desde quinta;
   - parte 5: três frases que são do Custki foram trocadas: "Esperem!" virou
     "parem a música!"; "Me conta nos comentários" virou "Escreve aqui
     embaixo, nos comentários, que eu quero saber"; "E se inscreve" virou
     "Agora se inscreve no canal: com certeza, separado.";
   - o script avisa: o gancho tem 6,2 efeitos por minuto, e o plano pede de 2
     a 6 (dá para tirar algum na edição final).
4. **[usuário] Ler e aprovar (ou corrigir) as bases das histórias 21 e 20:**
   `roteiros/21-guarda-costas/historia.md` e
   `roteiros/20-menina-espia/historia.md`. A narração (`roteiro.md`) de cada
   uma só começa depois da aprovação. A história 20 termina com 5 perguntas
   ("Para o usuário decidir"): a pergunta aprovada da ideia pode ser
   respondida no meio do vídeo? O vilão fica um adulto ou vira um aluno? A 21
   também tem um disfarce com gente dentro: se as duas forem aprovadas, qual
   muda? O duto pode sair (ficam 6 cenários)? "ATRÁS" vai em maiúsculas no
   título? O arquivo também avisa: são 51 imagens para uns 650 cortes, uns 13
   por imagem, e o alvo é uns 8; e dois títulos da MSA e o formato de um
   Short do Custki lembram os nossos (parte "Diferente do Custki e da MSA",
   "Cuidados").
5. **[usuário] Gerar no ChatGPT as 15 folhas de personagem do vídeo 01**:
   `roteiros/01-zero-vira-zumbi/imagens.md`, parte "Folhas dos personagens (o
   resto do vídeo)". Gerar na ordem da tabela, anexar a imagem que cada uma
   pede e salvar com o nome da tabela (`imagens/folha-vitorio-poses.png`
   etc.). O usuário pode gerar já: são os 5 personagens principais (Vitório,
   Rimaldo, Duda, diretora Socorro e Kauã), que não dependem dos detalhes da
   narração. Quando chegarem: conferir o estilo, salvar no repositório e
   recortar com `ferramentas/cerebro_assets.py personagem`. Cada imagem deve
   vir pelo botão de baixar do ChatGPT, e não por print da tela: em 03/12/2026,
   uma imagem mandada por print chegou com metade do tamanho e sem o fundo
   transparente.
6. **[eu, depois da narração aprovada] Escrever as folhas que faltam.** O
   roteiro pede expressões que as folhas ainda não têm:
   - a Duda assustada, concentrada, pálida, pensativa, orgulhosa,
     desconfiada e feliz, sorrindo sem rir (as folhas 8 e 9 têm: séria, brava,
     surpresa, triste, nervosa, quase rindo, envergonhada e rindo);
   - o Kromo zumbi sentado, caído, chorando, apaixonado, correndo e apontando
     (hoje só existem a pose andando e 8 expressões). Os prompts entram no
     pedido 6 de `producao/avatar/prompts-chatgpt.md`;
   - os personagens novos, com a lista de expressões em "Para a produção" de
     cada parte do roteiro: a mãe, a bibliotecária, a zumbizinha do primeiro
     ano, o vigia de andador, o DJ, o policial, o Vitório zumbi, o Rimaldo
     menino, o Kauã de novo gente, a avó, a pomba de gorro preto, o caracol,
     entre outros.
7. **[eu, depois da narração aprovada] Os prompts do resto das imagens do
   vídeo 01**, pela skill `cerebro-do-canal`: cenários vazios em vários
   ângulos, personagens novos e inserções (o "Para a produção" de cada parte
   do roteiro diz quantos ângulos e quais lugares). Nenhuma imagem leva
   texto: placas, telão e notas entram na edição. Antes de mostrar:
   `python3 -I -m pytest -q ferramentas/test_cerebro.py`.
8. **[usuário] A voz do vídeo 01** (`DECISOES.md`, parte 9). Os 3 caminhos:
   - a voz 3 lendo o texto: uns **10.600 créditos** (24.190 caracteres de
     narração × 0,44) [calculado em 04/12/2026];
   - a gravação do usuário passada para a voz 3 no Voice Changer: uns 11 créditos
     por segundo, uns **16.700** para 25:21;
   - a voz do usuário, sem créditos. Nesse caso, o guia de narração precisa das
     partes 2 a 5: hoje tem só a parte 1 (passo 9).
   Saldo em 04/12/2026: **46.014 créditos**, até a renovação em 11/12/2026,
   18:38 (UTC).
9. **[eu] Se o usuário narrar:** atualizar o guia (`producao/voz/guia-de-narracao.md`
   e a página do celular) com `ferramentas/guia_narracao.py`; as dicas de
   cada bloco ficam em `roteiros/01-zero-vira-zumbi/narracao-dicas.json`, que
   hoje cobre só a parte 1.
10. **[eu, só com o ok do gasto, dizendo o valor antes] Gerar a narração**,
    um bloco por vez: um `pedido.json` por bloco, com os ajustes da voz 3
    (parte 4, "ElevenLabs") e o texto de antes e de depois. Rode
    `narrar.py PASTA` (mostra os caracteres; não gasta), diga o custo
    (caracteres × 0,44) e só então rode com `--confirmar`. Depois, procure
    sons fora do texto com `ferramentas/sons_fora_do_texto.py`.
11. **[eu] Montar o vídeo 01 inteiro**, bloco por bloco, com
    `ferramentas/montar_teste.py` e um `montagem.json` que começa com
    `"base": "cerebro/modelo/montagem-base.json"`. Passe cada bloco e o vídeo
    inteiro em `ferramentas/conferir_padrao.py` antes de mostrar.
12. **[usuário]** O que ainda falta decidir: `DECISOES.md`, parte 9 (o nome do
    canal, "conteúdo para crianças", Shorts, a música e os efeitos, o tamanho
    do gancho, a textura, se as duas histórias do teste do cérebro entram no
    banco de ideias e outros).

## 2. O que está pronto, pela metade e testado

### Pronto

| O quê | Onde | Testado? |
|---|---|---|
| O vídeo modelo (o primeiro minuto do vídeo 01, 62,5 s): legenda nova, profundidade, o Kromo acenando e a cena 13 refeita | `producao/testes/2026-12-03-primeiro-minuto/` (`primeiro-minuto.mp4`, `montagem.json`, `conferencia.txt` e o LEIAME, parte "O vídeo modelo, depois da aprovação") | Passou na conferência [medido]: 25,9 cortes por minuto, plano mediano de 2,37 s, soco de 2,9% em 100% dos planos, deriva de 1,93% e pan de 0,60% por segundo, saturação de 0,47, brilho de 0,62, −14 LUFS, música 16,1 dB abaixo da voz e 167 palavras por minuto. Só a meta de ação ficou abaixo: 7% dos planos, e a meta é 15%. O usuário ainda não viu esta versão |
| A receita da montagem e os alvos do padrão | `cerebro/modelo/montagem-base.json` e `cerebro/modelo/alvos.json` | O minuto montado pela base saiu igual, byte por byte, ao montado com a receita escrita no próprio `montagem.json` [medido] |
| A narração completa do vídeo 01 | `roteiros/01-zero-vira-zumbi/roteiro.md` | Medida em 04/12/2026 com `roteiro_medir.py --ppm 167`: 25:21, 4.232 palavras, 37% em falas, 10,8 palavras por frase, 19 linhas e 3,1 efeitos por minuto. Nenhuma sequência de 6 palavras igual às transcrições do Custki e da MSA. Pelas notas da parte 5, os 22 itens de "Plantar e pagar" da história voltam todos. **Não aprovada** |
| Os prompts das 15 folhas de personagem do vídeo 01 | `roteiros/01-zero-vira-zumbi/imagens.md`, parte "Folhas dos personagens (o resto do vídeo)" | O `test_cerebro.py` passa. Ainda não geradas |
| A base da história 21 ("Fui OBRIGADO a ser GUARDA-COSTAS da filha do PREFEITO por 7 dias 🕶️") | `roteiros/21-guarda-costas/historia.md` | **Não aprovada** |
| A base da história 20 ("A menina que senta atrás de mim é uma ESPIÃ 🕵️‍♀️") | `roteiros/20-menina-espia/historia.md` | Revisada em 04/12/2026: 4.494 palavras, gancho de 0:31, o `test_cerebro.py` passa e o `--comparar` não acha trechos iguais aos do Custki e da MSA [medido pelo ajudante que a escreveu]. **Não aprovada** |
| As imagens do vídeo 01 que já existem (16, todas do ChatGPT) | `roteiros/01-zero-vira-zumbi/imagens/`: cenas 1A, 1B, 2, 3, 4B, 5 (com balões), 5-faixa (guardada), 6 a 13 e a folha da aluna | Conferidas: no estilo, sem texto [observado] |
| O Kromo oficial: 4 vistas, 12 expressões e 10 poses, mais o Kromo zumbi (andando e 8 expressões) | `producao/avatar/oficial/` (17 arquivos) | Conferido [observado] |
| O cérebro do canal: regras, 9 temas, modelos de prompt, biblioteca e o pacote do ChatGPT | `cerebro/` (mapa em `cerebro/LEIAME.md`) | O teste com uma ideia de terror e uma de curiosidade passou (6 de 6 prompts no padrão). Ainda é [proposta]: o usuário não aprovou (parte 9 do `DECISOES.md`) |
| A biblioteca visual, versão 7 | `cerebro/biblioteca/biblioteca-visual.html` e https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp | Publicada em 03/12/2026, com a base e a profundidade |

### Pela metade

- **As imagens do vídeo 01:** só existem as do gancho e as do primeiro
  minuto. Do resto do vídeo, só os prompts das 15 folhas (passos 5 a 7).
- **A voz do vídeo 01:** só o primeiro minuto está gravado (o gancho e as 4
  linhas seguintes).
- **O guia de narração:** só a parte 1 (passo 9).
- **A meta de ação:** 7% dos planos com personagem se mexendo, e a meta é
  15%. Chega lá com as folhas de poses (passos 5 e 6).
- **Dois efeitos do gancho faltam:** o grito e a caneta riscando. De onde
  vêm os efeitos ainda está em aberto (`producao/som.md`).
- **O avatar:** faltam a versão para thumbnail (pedido 5, em
  `producao/avatar/prompts-chatgpt.md`) e as 14 expressões novas dos temas
  (pedidos A1 a A4, em `cerebro/chatgpt/pedidos.md`). O usuário gera.

### Não testado

- O script do ambiente numa sessão nova (rodou nesta sessão, sem erro).
- Montar um vídeo de 25 min: o mais longo montado tem 62,5 s. O tempo de
  montagem e o tamanho do arquivo de um vídeo inteiro são desconhecidos.
  Montar por blocos é o caminho mais seguro.
- As 15 folhas no ChatGPT: o fundo transparente funcionou uma vez, na folha
  da aluna.
- Observado em 03/12/2026, na versão do minuto com mais cortes: nos cortes
  de perto, a imagem fica um pouco menos nítida, porque o corte amplia um
  pedaço da imagem. Tem a ver com a pergunta da textura (parte 6).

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

- Plano Creator: 131.000 créditos por mês. Usados: 84.986 em 04/12/2026
  (sobram 46.014). Renova em 11/12/2026, 18:38 (UTC). 4 vozes salvas na conta.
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

Perguntas para o usuário no começo da sessão. Registre as respostas no
`DECISOES.md`.

1. **Créditos da ElevenLabs:** desde 03/12/2026, a conta tem gravações com o
   modelo "eleven_v4", sem nome de voz, que esta sessão nunca usou: 10.682
   créditos só entre 19:32 e 22:00 (UTC) de 03/12. Na mesma conta, e na mesma
   hora que algumas delas, aparece a voz "Canal Filosófico - voz do criador".
   É o seu outro projeto usando a mesma conta? Se for, os 131 mil créditos do
   mês são divididos entre os dois canais.
2. **A rede do ambiente da nuvem** está sem restrição desde algum momento de
   03 ou 04/12/2026; antes, liberava só 14 endereços. Foi você que mudou? Fica
   assim?
3. **A professora no lugar do professor:** na parte 2 da narração, quem ri do
   aviso da Duda é a professora, e não um professor, como na história
   aprovada. Pode?
4. **"Textura":** o que você quis dizer? A textura dos materiais (madeira com
   veio, tijolo, tecido; muda o bloco de estilo, que hoje pede plástico liso)
   ou um efeito na tela (poeira, brilho, partículas; entra na montagem)?
5. **O `DECISOES.md` deixou de ser lido sozinho:** antes o `CLAUDE.md`
   carregava o `DECISOES.md` inteiro em toda sessão. Agora o `CLAUDE.md`
   resume as decisões, e o `DECISOES.md` é consultado quando precisa, para a
   sessão começar mais leve. Pode ficar assim?
6. **O método B → C** saiu do `CLAUDE.md` para `docs/metodo-b-para-c.md`, sem
   mudar uma palavra, e o `CLAUDE.md` guarda um resumo. Pode ficar assim?
7. **O projeto do ChatGPT:** você já montou o projeto com o pacote do cérebro
   (`cerebro/chatgpt/LEIAME.md`)?
8. **A aparência dos personagens novos** nas folhas: uma parte vem da
   história aprovada (o terno dourado e o gel do Vitório; o bigode branco e o
   boné de porteiro do Seu Rimaldo; o ninho com a pomba na cabeça do Kauã), e
   o resto é escolha minha (a idade, as cores e as roupas; a lista está em
   `roteiros/01-zero-vira-zumbi/imagens.md`, "As descrições fixas"). Quer
   mudar algo antes de gerar?
9. **A linguagem simples:** a regra "responda em português do Brasil, em
   linguagem simples" foi escrita por mim no primeiro dia, e não por pedido
   seu. Fica assim?
10. **As duas histórias do teste do cérebro** (o fantasma no banheiro e "E se
    a Terra parasse de girar por 1 segundo?", em
    `cerebro/testes/rodada-2-resposta.md`): entram no banco de ideias?

## 7. O que mudou no fim da sessão

- 04/12/2026: o `CLAUDE.md` foi reescrito (menos de 200 linhas), este
  arquivo foi criado e o método B → C foi para `docs/metodo-b-para-c.md`.
- 04/12/2026: a base da história 20 foi revisada (4.494 palavras) e salva.
- 04/12/2026: um ajudante leu o histórico inteiro da sessão (47 mensagens do
  usuário). O que faltava entrou aqui, no `CLAUDE.md` e no `DECISOES.md`, e
  foram guardados os anexos que não estavam no repositório (as versões
  antigas das cenas 3, 7 e 13 e a imagem base do avatar), os quadros do
  Custki da comparação e o texto `docs/como-me-passar-informacoes.md`.
