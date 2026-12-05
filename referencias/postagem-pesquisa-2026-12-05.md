# Pesquisa: postagem, SEO, horários e a API do YouTube (05/12/2026)

Esta pesquisa foi feita na web em 05/12/2026, priorizando as páginas oficiais
do Google e do YouTube. Marcas usadas: [fonte] tem link; [opinião] é
recomendação; [incerto] não tem confirmação oficial. A instrução que sai
daqui é o `cerebro/postagem.md`.

## 1. Horários

- **O que o YouTube diz** [fonte]: "Publish time is not known to impact a
  video's long-term performance". https://support.google.com/youtube/answer/141805
- **vidIQ** [fonte] (40,2 milhões de vídeos longos dos EUA):
  - a hora quase não muda as visualizações em 30 dias;
  - o dia muda um pouco: domingo +3,5%, sábado +2,2%, quarta −2,2%.
  - https://vidiq.com/blog/post/best-time-publish-video-youtube/
- **Buffer 2026** [fonte] (1,8 milhão de vídeos):
  - longos: domingo 10h, faixa das 8h às 11h;
  - Shorts: faixa das 18h às 21h;
  - postar de 1 a 2 horas antes do pico do público.
  - https://buffer.com/resources/best-time-to-post-on-youtube/
- **Brasil** [fonte]: o YouTube é o app mais usado de 9 a 12 anos (TIC Kids
  Online 2025). https://www.cetic.br/media/analises/tic_kids_online_brasil_2025_principais_resultados.pdf
- **Turno da escola** [fonte]: uns 20% dos alunos dos anos finais estudam em
  tempo integral; a maioria estuda de manhã ou de tarde. https://querobolsa.com.br/revista/censo-escolar-2025-2
- **Os 10 canais brasileiros do nicho** [medido]: dados em
  `dados/horarios-de-postagem-2026-12-05.txt`. Longos sobretudo às 18h, depois
  às 16h e 17h, e às 11h e 21h. Shorts às 18h.
- **Não achei** [incerto]: nenhum dado público de horário de consumo das
  crianças brasileiras.

## 2. "Não listado por 30 minutos e depois público"

- **FAQ oficial** [fonte]: perguntado se atrapalha, responde "No, what matters
  is how viewers respond after it's been published".
  https://support.google.com/youtube/answer/141805
- **Rene Ritchie, nov/2025** [fonte]: a recomendação só aprende quando o
  vídeo está "actually public". Esperar 24 a 48 horas "is no different than
  waiting 24 to 48 seconds". Subir privado antes, para as checagens, é razoável.
  https://www.searchenginejournal.com/youtube-debunks-24-48-hour-upload-delay-recommendation/560613/
- **Notificações** [fonte]:
  - saem quando o vídeo fica público pela primeira vez, e levam de 10 a 20
    minutos;
  - param se o vídeo voltar a ser privado logo depois de publicado;
  - mais de 3 vídeos em pouco tempo podem pausar as notificações por 24 horas;
  - vídeo marcado como "para crianças" não notifica.
  - https://support.google.com/youtube/answer/7389684 e https://support.google.com/youtube/answer/9230970
- **Veredito:** não ajuda. Usamos privado com agendamento.

## 3. Outras práticas [fonte]

| Prática | Veredito | Fonte |
|---|---|---|
| Apagar e reenviar | Faz mal | https://blog.youtube/culture-and-trends/renes-top-five-on-youtube-march-28-2024-edition/ |
| Tags | Quase sem efeito ("Not important") | https://support.google.com/youtube/answer/141805 |
| Hashtags | Até 3 aparecem acima do título; com mais de 60, todas são ignoradas | https://support.google.com/youtube/answer/6390658 |
| Nome do arquivo | Sem efeito | https://www.tubefilter.com/2024/08/26/rene-ritchie-shorts-creator-faqs/ |
| Capítulos | Ajudam quem assiste; regras: começar em 00:00, 3 ou mais, cada um com 10 s ou mais | https://support.google.com/youtube/answer/9884579 |
| Tela final | De 5 a 20 s no fim; não existe em vídeo "para crianças" | https://support.google.com/youtube/answer/6388789 |
| Comentário fixado | Fica no topo | https://support.google.com/youtube/answer/6000964 |
| Short → longo | "Vídeo relacionado" com link clicável | https://support.google.com/youtube/answer/14075157 |
| Premiere | Depois vira vídeo comum | https://support.google.com/youtube/answer/9080341 |
| Testar e comparar | Até 3 thumbnails (e títulos); vence quem tem mais tempo de exibição; não vale para Shorts | https://support.google.com/youtube/answer/16391400 |
| Frequência | O crescimento não depende do intervalo entre vídeos | https://support.google.com/youtube/answer/141805 |
| Short na mesma semana do longo | Rende mais junto (vidIQ); o YouTube diz que um não canibaliza o outro | https://vidiq.com/blog/post/best-time-publish-video-youtube/ e https://9to5google.com/2023/09/04/youtube-shorts-cannibalize-long-videos/ |
| Faixas de áudio em outros idiomas | Mais de 25% do tempo de exibição veio de outro idioma | https://blog.youtube/news-and-events/multi-language-audio/ |

## 4. Regras e cuidados

- **"Conteúdo para crianças"** [fonte]: animação que agrada a todos não é
  automaticamente infantil. Marcar errado traz consequência (lei americana
  COPPA). https://support.google.com/youtube/answer/9528076
- **ECA Digital** (Lei 15.211/2025, em vigor desde 17/03/2026) [fonte]: sem
  publicidade dirigida a crianças e sem nada sexualizado ou com linguagem
  adulta. https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor
- **Enganosidade** [fonte]: título ou thumbnail que não entrega o que promete
  pode dar strike. https://support.google.com/youtube/answer/2801973
- **Conteúdo repetitivo ou de molde** [fonte]: a monetização é cortada
  (regras de jul/2025 e jul/2026).
  https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- **Marca Roblox** [fonte, resumo]: proibido usar o logo e sugerir que o
  Roblox apoia o canal; vale também para thumbnails.
  https://en.help.roblox.com/hc/articles/115001708126
- **Marcação de IA** [fonte]: só para conteúdo realista. Animação não precisa.
  https://support.google.com/youtube/answer/14328491
- **Títulos** [fonte]: cortados depois de uns 70 caracteres (nos Shorts, uns
  40). https://localiq.com/blog/youtube-titles/

## 5. Thumbnails [fonte]

- 1280x720. https://support.google.com/youtube/answer/72431
- **vidIQ 2026** (500 thumbnails de vídeos que explodiram):
  - rosto em 69% (80% no top 50), muitas vezes ocupando 1/3 da imagem;
  - expressão clara;
  - 72% com texto (mediana de 5 palavras), 28% sem texto.
  - https://vidiq.com/research/youtube-thumbnail-study/
- **1of10**: com rosto e sem rosto rendem parecido; depende do nicho.
  https://www.searchenginejournal.com/do-faces-help-youtube-thumbnails-heres-what-the-data-says/563944/

## 6. A API do YouTube e o Google Cloud (fatos de 2026)

- **Vários canais:**
  - um projeto e um cliente servem a vários canais, com uma autorização
    (refresh token) por canal [incerto: é a prática; não há frase oficial];
  - canal de marca: escolher o canal na autorização e conferir com
    `channels.list?mine=true`. https://support.google.com/youtube/answer/3046478
- **Cota por projeto** [fonte]:
  - 100 `videos.insert` por dia (balde próprio desde 01/06/2026);
  - mais 10.000 unidades: thumbnail 50, `videos.update` 50, `captions.insert` 400.
  - https://developers.google.com/youtube/v3/determine_quota_cost e https://developers.google.com/youtube/v3/revision_history
- **Projeto sem auditoria** [fonte]: desde 02/11/2026 não fica mais travado
  em privado. https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits
- **A autorização** [fonte]:
  - no modo "Testing", o refresh token vence em 7 dias; em "In production",
    sem verificação, só aparece o aviso "app não verificado" (até 100
    usuários). https://developers.google.com/identity/protocols/oauth2 e https://support.google.com/cloud/answer/13464323
  - o Client secret aparece só uma vez. https://support.google.com/cloud/answer/15549257
- **Campos do `videos.insert`** [fonte]:
  - `containsSyntheticMedia` existe;
  - `paidProductPlacementDetails.hasPaidProductPlacement` deve ir como `false`
    de propósito;
  - `publishAt` exige `private`.
  - https://developers.google.com/youtube/v3/docs/videos
- **Thumbnail pela API** [fonte]: até 50 MB; Shorts aceitam desde 03/11/2026.
  https://developers.google.com/youtube/v3/docs/thumbnails/set

## 7. Achado nos feeds

O Custki publica títulos em português no Brasil, com títulos traduzidos, e as
thumbnails dele também têm texto em português [observado]. Ele já disputa o
mesmo público brasileiro.
