# Teste "plano único" (15/12/2026, em andamento): bonecos na base definitiva e vídeo sem cortes

## O que o usuário pediu (15/12/2026)

- Ao ver o teste R6 (`../2026-12-15-kromo-r6/`), com 5 imagens de referência
  (`cerebro/biblia/referencias-r6/ref-1..5.jpg`): **"Os bonecos ainda estão muito estranhos. Eu preciso que eles se
  pareçam com isso. O mais importante é a expressão dos personagens, movimentação da camera, quero um vídeo sem
  cortes, movimentos fluidos, ritmo da edição. O chat gpt astra 6.3 está bom em criar animações. Se você precisar
  de graficos de movimento peça para mim que eu crio lá. O que você precisar de informações peça para mim."**
- **"tire o capuz de zumbi do kromo. Ele vai mudar um pouquinho. quero que ele se pareça com isso. Deixe de
  moletom verde e boné para o lado"** (imagem em `referencias-r6/kromo-novo-ref.jpg`).
- **"Use esse modelo como base definitiva para os modelos 3D roblox. Gosto das mãos, o corpo tem uma proporção boa
  e lembra bem os bonecos do roblox"** (imagem em `referencias-r6/base-definitiva.jpg`).
- **"Termine suas tarefas e mude de sessão."**

## O que já está feito

| Arquivo | O quê |
|---|---|
| `estilo.py` | Troca o visual do `r6.py` (que fica intacto): blocos de quinas macias e lisas; plástico com verniz e relevo fino; tecido sem facetas. O rosto tem 2 camadas animáveis: `olhos` (7 tipos, incluindo piscar) e `boca` (8 tipos, incluindo falar). Os traços são desenhados a 1024 px e ficaram 1,35x maiores |
| `boneco.py` | **A base definitiva:** corpo R6 de tecido macio, punho, mão com palma, 4 dedos de 2 gomos e polegar, e cabeça clássica. Poses de mão: `solta`, `aberta`, `punho`, `aponta`, `segura` |
| `kromo_novo.py` | **O Kromo novo** sobre a base: moletom verde com capuz abaixado, cordões brancos, bolso, punho e barra canelados; alças e mochila; calça preta cargo; tênis preto de sola branca; boné preto virado de lado; cabelo castanho; rosto simples. Fica de fora o texto "ROBLOX" da referência (é marca, e as imagens não levam texto). **Só no 3D** ("Apenas para o 3D", 15/12): os Shorts em 2D seguem com o Kromo do capuz |
| `retrato.py` | Retrato de conferência (corpo inteiro e close). As provas 1 a 5 foram vistas na sessão |

Como conferir: `blender -b --python retrato.py -- PASTA` (gera `corpo.png`, `dupla.png` e `close.png` em ~1 min).

## O que falta (próxima sessão)

1. **Acabamento do Kromo** [observado na prova 5]:
   - as mechas da franja ainda parecem chifres em cima do boné: devem sair por baixo da faixa;
   - a aba do boné aparece pouco de frente;
   - falta conferir a pose `aponta` de um ângulo em que o dedo apareça.
2. **Os outros bonecos na base:** Nina, Seu Gervásio e a professora. Usar `boneco.boneco()` com as roupas do
   `r6.py` (`roupa_nina` etc.: imagem no torso, na manga e na calça) e os cabelos do `r6.py`.
3. **A cena em plano único** (o mesmo trecho do S04, com a mesma voz, música, efeitos e legenda do `montar.py`).
   O roteiro da câmera contínua já foi planejado [minha escolha]:
   - 0 a 3,3 s: a câmera segue os dois na ponta do pé e entra junto pela porta.
   - 3,3 a 5,6 s ("Calma"): o Kromo vira para a câmera, aponta o dedo e mexe a boca.
   - 5,6 a 12,9 s ("Era o armário… com luz e ventilação"): a câmera sobe e gira mostrando a sala.
   - 12,9 a 17,6 s ("Só que a professora…"): a câmera passa por cima das cabeças, sai pela fresta da porta e vê a
     professora com a pizza. Os rostos espiando aparecem na fresta, assustados em "cancelada".
   - 18,4 a 22,2 s: o Seu Gervásio chega cantarolando, fecha a porta e põe o cadeado; a câmera empurra até o
     cadeado no "Clec".
   - 22,2 a 26,2 s: a câmera recua pelo corredor enquanto as luzes apagam de longe para perto; o alarme pisca
     vermelho.
   - 26,2 a 29 s: a câmera voa pela abertura da ventilação (fazer um furo na parede e tirar as aletas) até os rostos
     com medo, no escuro vermelho.

   Para o movimento: caminho da câmera em curva contínua (Catmull-Rom), com foco que acompanha e um tremor leve.
   O ritmo sem cortes vem de empurrões rápidos de zoom nas palavras fortes (Clec, apagou, alarme). Os bonecos
   piscam a cada 2,5 a 4 s. A boca do Kromo segue o volume da voz (`roteiros/s04-preso-no-armario/narracao/01-inteira/narracao-bruta.mp3`,
   a partir de 48,2 s) quando ele fala para a câmera. O cenário reaproveita o `cena_s04_armario.py` (corredor,
   sala, porta, luzes), com a luz de fim de tarde mais quente.
4. Pedidos ao usuário, se precisar: animações de apoio no "ChatGPT astra 6.3" (ele ofereceu) e informações.

## Sessão seguinte (15/12/2026, "Canal Kromo 11")

- Feito: acabamento do Kromo (cabelo sai por baixo da faixa do boné, aba maior e virada para a frente, pose `aponta`
  conferida de lado), `personagens.py` (Nina, Seu Gervásio e professora na base, com cabelo novo da professora),
  `conferir.py` (prova dos 4 lado a lado) e `cena_plano_unico.py` (a cena inteira sem cortes: câmera em curva
  contínua com 34 chaves, socos de zoom nas palavras fortes, piscar, boca pelo volume da voz, furo na ventilação).
  A cena ainda **não foi renderizada**.
- **Crítica do usuário, no meio do trabalho: "os bonecos não estão no padrão. O que você está precisando?"** [usuário]
  Comparado com `base-definitiva.jpg` [observado]: a referência é um modelo esculpido (tecido com dobras, ombros e
  mangas arredondados, mãos grandes de luva, gola, lapela); os nossos são caixas com quinas macias feitas por
  código. Por código não chega nesse padrão. Pedido ao usuário: modelos 3D de verdade (ver `docs/PROXIMA_SESSAO.md`).
