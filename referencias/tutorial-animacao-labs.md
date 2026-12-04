# O tutorial de animação com IA (canal LABS)

Enviado pelo usuário em 03/12/2026, junto com o pedido:

> "Ajuste a movimentação dos personagens. [...] Siga o passo a passo do vídeo,
> mas personalizado de acordo com o nosso projeto"

E, no mesmo dia:

> "Execute fielmente as instruções desse vídeo. Preciso que essa método para
> recriar animações se torne um padrão salvo aqui."

- **Vídeo:** "Esqueça CLAUDE… Essa IA Cria Qualquer ESTILO de VÍDEO (GRÁTIS)",
  canal LABS, 10 min 7 s. Link: https://youtu.be/tmgwfcIcD0w. O arquivo está na
  pasta do Drive do usuário:
  https://drive.google.com/drive/folders/1D7QxYUUJIXXsNH1fe2TsE5Mcr_7ITZ_B
- **Editor de Curvas:** https://claude.ai/artifact/H2ECMZMyxy2qruahwcCGYR. É o
  "gráfico de movimento" que o vídeo manda a IA estudar. Na gravação, ele aparece
  numa aba do navegador do autor.
- **Como estudei:** quadros a cada 10 s, mais os quadros com texto na tela. A
  fala foi transcrita aqui mesmo com um modelo aberto (MMS, da Meta), sem gastar
  créditos da ElevenLabs. Essa transcrição sai sem acentos e sem pontuação, por
  isso as frases abaixo são um resumo dela. Os pedidos entre aspas foram copiados
  da tela ("PEDIDO AO NEON").

O método virou padrão do projeto: ver a skill
`.claude/skills/recriar-animacao/SKILL.md` e a parte "Decisões", "Método", do
`CLAUDE.md`.

## O passo a passo do vídeo e como ele fica aqui

| # | Passo do vídeo (tempo) | O que o vídeo manda fazer | Como fica no nosso projeto |
|---|---|---|---|
| 1 | A ferramenta e o modelo (0:25) | Usar o Antigravity, do Google, com o modelo Gemini 4 Neon no esforço máximo ("Extra High") | Aqui o mesmo papel é do Claude Code, nesta nuvem. O método não depende da ferramenta. |
| 2 | O vídeo de referência (1:00) | Pegar nos canais do estilo um vídeo que já viralizou (o que mais viralizou nos últimos dias) e guardar o link de 3 ou 4 vídeos. A receita desses canais: uma história absurda contada em cerca de 1 minuto, com personagens 2D em cenários 3D e contorno preto. | Os 5 vídeos de referência que estão no Drive, todos medidos quadro a quadro: 2 do Custki ("Nesta cidade é proibido cobrir o rosto", 1,2 milhão de visualizações, e "Fui obrigado a me casar com a garota mais feia", 421 mil), 2 da MSA e 1 do Tenkai (`cerebro/biblioteca/movimento.md`, parte 1). O estilo do canal segue o Custki, o único em Roblox 3D; os outros entram para ver o que se repete. |
| 3 | A análise quadro a quadro (1:45) | Não mandar a IA copiar o estilo: o resultado fica clichê, porque ela não entende o conceito. É preciso ensinar. Um vídeo de 30 s tem uns 900 quadros; mandado inteiro, a IA olha mais ou menos 1 quadro por segundo e perde a aproximação da câmera, as cores e a profundidade. O pedido: "Eu quero que você analise frame a frame. Analise todos os personagens, todos os elementos que compõem a cena. Movimentos, cores, expressões, movimento das expressões, ambientes [...] e separe tudo em uma biblioteca." | `ferramentas/medir_movimento.py` mede todos os quadros: os cortes, a câmera (zoom, pan, giro) e o que se mexe além dela (personagens e expressões). Os resultados estão em `cerebro/biblioteca/movimento.md`. |
| 4 | A biblioteca (2:40) | Separar personagens, cenários, expressões, movimentos, cores e ambientes. Cada vídeo novo pega dali, em vez de criar do zero: gasta menos e o estilo não muda. | A pasta `cerebro/biblioteca/`. |
| 5 | A regra (3:10) | Mesmo com a biblioteca, ele montou tudo em 3D e ficou clichê. A solução foi uma regra que a IA sempre confere (a "skill", "um manual"): sempre conferir a biblioteca. E dizer o estilo com todas as letras: "crie personagens 2D em cima do cenário 3D". | A skill `recriar-animacao` e o `CLAUDE.md`. O nosso jeito: personagens recortados, com fundo transparente, por cima do cenário vazio. Só assim eles podem se mexer. |
| 6 | O movimento suave (3:30) | Os movimentos saem errados porque a IA não sabe o que é um movimento suave. Mandar o link dos gráficos de movimento e pedir: "Eu preciso que você estude esses movimentos porque não está tão suave. Dá uma analisada nesses gráficos de movimento, estuda eles a fundo" e "deixa eles profissionais". Na biblioteca dele aparece um motor de curvas (pico, pico suave, arranque tardio, freio longo, overshoot, elástico, linear) usado em câmeras, braços, pernas e objetos, nenhuma curva automática, desfoque de movimento (obturador 0,32) e caminhada em 4 fases. | `ferramentas/movimento.py` tem todas as curvas do editor, as de várias chaves e a "elástico". O `montar_teste.py` põe curva em tudo o que anda (peças, câmera, objetos) e faz o desfoque de movimento. |
| 7 | A primeira versão e o refino (4:05) | A primeira versão ainda tem erros. Pedir para refinar cada detalhe: a biblioteca dos movimentos, as expressões, o movimento de câmera, as cores e as texturas. | O teste de movimento: versões 1, 2 e 3 (`producao/testes/2026-12-03-movimento/`). O refino achou um erro na própria medição: a câmera lenta saía com um quarto do valor. A ferramenta foi corrigida, as referências foram medidas de novo e a v3 usa a receita corrigida. |
| 8 | O cérebro do projeto (4:45) | Não pedir logo o primeiro vídeo: antes, salvar tudo no projeto. O pedido: "Eu quero que você crie um cérebro para esse projeto local, para que a gente recrie esse mesmo estilo fielmente com todas as ideias que eu fo[r dando]", seja qual for o tema. Fica uma pasta com os assets, a biblioteca, as regras, as skills, um README e o prompt. | A pasta `cerebro/` (mapa em `cerebro/LEIAME.md`): as regras que nunca mudam (`regras.md`), os 9 temas, para o mesmo estilo valer em terror, curiosidade ou qualquer tema (`temas.md`), o prompt (`prompt.md`: o pedido de vídeo novo e os modelos de prompt de imagem), a biblioteca, os assets e o pacote do ChatGPT. A skill `cerebro-do-canal` leva toda ideia nova por ele, e o `CLAUDE.md` manda toda ideia nova passar por ele. Testado com duas ideias de temas opostos, sem e com o cérebro (`cerebro/testes/`). |
| 9 | A biblioteca visual (5:30) | "Para combinar os movimentos e todos esses assets, crie uma biblioteca visual que facilite o entendimento da própria inteligência [artificial]". A dele tem um montador de personagem, um simulador das curvas, 26 expressões, roupas, cabeças, cabelos, objetos, texturas e cenários. Quando aparecer um vídeo ou estilo novo, mandar atualizar a biblioteca. | A biblioteca visual (`cerebro/biblioteca/biblioteca-visual.html`, também publicada como página): o montador de personagem (cabeça, cabelo, rosto, roupas, sapatos, acessórios e versões, com prévia), o simulador das 19 curvas, as 26 expressões (12 prontas e 14 com o pedido para o ChatGPT), objetos e materiais (as texturas), cenários, os 9 temas, o montador de prompt e o montador de cena (prévia animada com a mesma matemática do motor e o plano em JSON para o `montagem.json`). Para a IA, que não abre a página: o índice `biblioteca.json` e as 8 pranchas. Para o ChatGPT: o pacote `cerebro/chatgpt/`. Quando chega um vídeo ou uma imagem nova, a biblioteca é refeita por script (`cerebro/biblioteca/LEIAME.md`). |
| 10 | Salvar como skill (6:10) | "/learn Eu quero que você salve isso aqui como uma skill, tanto faz, ou um plugin. Todo esse processo, pra que a gente consiga recriá-lo toda vez, sempre confira a biblioteca e siga o mesmo estilo que foi validado", de preferência seguindo os vídeos de inspiração do projeto. O motivo: refazer em cima do que já foi refeito vai piorando, como gerar uma foto do ChatGPT em cima de outra. É preciso voltar sempre à referência original. | A skill `.claude/skills/recriar-animacao/SKILL.md` (montar, medir e refinar) e a `cerebro-do-canal` (ideia nova de qualquer tema). |
| 11 | O roteiro e a história (6:50) | A fórmula desses canais: começa com um absurdo; passa as informações (o ano, o lugar, a hora); mostra o problema crescendo; fecha com a virada. Pedir uma história que caiba na fórmula, em 1 minuto, dividida em cenas de 1 a 1,5 s (o vídeo cita o MrBeast: é o tempo que segura a retenção em vídeos dinâmicos). Não copiar histórias: o YouTube não monetiza conteúdo repetido. | Os nossos vídeos são longos, e a fórmula do canal vem dos Cs do Custki. O ritmo medido no Custki é de 2,3 s por plano (mediana) [medido]. Não copiar já é regra do projeto. |
| 12 | A voz (7:35) | Usou a voz padrão da ferramenta e diz que existem vozes melhores | A voz 3, da ElevenLabs (`producao/voz.md`). |
| 13 | O plano de cena (8:00) | Pedir o plano de cena e 3 vídeos de uma vez: biblioteca → roteiro → cena por cena → storytelling | O `montagem.json` de cada vídeo, montado com os 13 planos-tipo da biblioteca. O caminho inteiro (biblioteca → ficha de estilo e história → roteiro → cena por cena → plano de cena) está em `cerebro/prompt.md`, parte 1. |
| 14 | A publicação (8:40) | 3 vídeos por dia no YouTube, no TikTok e no Instagram | Não vale aqui. A decisão do usuário é de 3 vídeos longos por semana no YouTube, e fazer Shorts ainda está em aberto. |

O "erro" que o vídeo anuncia aos 1:40, o que deixa esses vídeos com "uma cara
muito feia", é pedir para a IA copiar o estilo em vez de ensinar com a análise
quadro a quadro e a biblioteca (passos 3 a 5).
