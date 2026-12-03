# Projeto: canal de histórias animadas

Este arquivo é lido automaticamente pelo Claude no início de toda sessão neste
repositório. Ele guarda o contexto do projeto e o método de trabalho. As sessões
não lembram umas das outras: análises, decisões e ajustes aprovados precisam
ficar salvos no repositório, e mudanças no método entram aqui.

Responda em português do Brasil, em linguagem simples.

## Comece por aqui

Tudo o que já foi decidido no projeto está num lugar só: `DECISOES.md`. Leia
esse arquivo antes de qualquer trabalho. Quando o usuário decidir algo novo,
anote lá no mesmo dia, com a data, e envie para o repositório (commit e push)
antes de terminar. Arquivos que o usuário manda pelo chat (imagens, áudios)
também vão para o repositório, porque a máquina da sessão é apagada quando ela
acaba.

@DECISOES.md

**Ideia nova de vídeo, de qualquer tema (escola, terror, curiosidade...):**
siga o cérebro do canal (`cerebro/LEIAME.md`), com a skill
`cerebro-do-canal`. Ele guarda o estilo que nunca muda, o que cada tema pode
mudar, os modelos de prompt e a biblioteca. **Montar cenas, mexer no
movimento ou estudar um vídeo de referência novo:** skill `recriar-animacao`.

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

## O projeto

Canal no YouTube de histórias animadas, inventadas e divertidas.

- Público: Brasil, em português. Jovens, a maior parte crianças, mais voltado
  para meninos.
- Formato: vídeos longos.
- Frequência: 3 vídeos por semana.
- Histórias: inventadas e divertidas. Exemplos de título:
  - "O dia em que descobri que tinha 3 namoradas!"
  - "Sou um vampiro na vida real, mas ninguém pode saber!"
  - "Minha namorada do Roblox é uma zumbi??!"
- Estilo visual: estilo Roblox. O avatar do canal já existe
  (`producao/avatar.md`); os vídeos de referência chegam pelo Google Drive do
  usuário (link no `DECISOES.md`).
- Canal: ainda não foi criado.

### Canais de referência

- https://www.youtube.com/@custki
- https://www.youtube.com/@msa.official
- https://www.youtube.com/@tenkaimanhwa

O que atrai nesses canais: enredos que prendem e temas sempre chamativos.

### Onde está cada coisa

- `DECISOES.md`: tudo o que já foi decidido, num lugar só, e o que falta
  decidir. Leia primeiro.
- `cerebro/`: o cérebro do canal, para todo vídeo sair no mesmo estilo:
  `regras.md` (o que nunca muda), `temas.md` (o que muda com o tema),
  `prompt.md` (o pedido de vídeo novo e os modelos de prompt de imagem),
  `biblioteca/` (o índice `biblioteca.json`, a biblioteca visual, as pranchas,
  o movimento e o estilo medidos), `assets/` e `chatgpt/` (o pacote para o
  projeto do ChatGPT). Mapa e comandos: `cerebro/LEIAME.md`.
- `referencias/tutorial-animacao-labs.md`: o tutorial de animação que o
  usuário mandou seguir (03/12/2026) e como cada passo virou parte do projeto.
- `referencias/analise-canais.md`: análise dos canais de referência, decisões
  em aberto e a lista de vídeos para analisar. Leia antes de trabalhar em
  roteiro, estilo ou estratégia.
- `referencias/dados/`: listas de vídeos de cada canal (visualizações, duração,
  links).
- `referencias/ganchos-custki.md`: os tipos de gancho do Custki, medidos nos
  títulos dos Shorts e dos vídeos longos, e os ganchos usados dentro do vídeo.
- `referencias/custki-e-nossa-producao.md`: como o Custki faz os vídeos (no
  Roblox, em 3D), o que a nossa produção tem de parecido e de diferente,
  medido, e as propostas de melhoria.
- `analises/`: uma pasta por vídeo analisado, com o C (`C.md`), a transcrição
  com tempos e a lista de planos. O primeiro C completo é o do Custki
  (`analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`); o usuário aprovou
  o formato, então ele é o modelo dos próximos. A pasta da MSA só tem
  transcrição e planos, usados na comparação. Em `analises/<pasta>/movimento/`
  ficam as medidas quadro a quadro do movimento e das cores de cada vídeo.
- `ideias/banco-de-ideias.md`: ideias de vídeo para o usuário aprovar, com o
  status de cada uma. Atualize o status quando ele responder.
- `roteiros/`: uma pasta por vídeo do canal. Primeiro vem a `historia.md`, a
  base da história (o A' do método), que o usuário aprova; depois, a narração
  completa vai para o `roteiro.md` da mesma pasta. O `plano.md` da pasta diz
  como a narração é escrita e conferida (formato da tabela e medidas, feitas
  com `ferramentas/roteiro_medir.py`). Os prompts das imagens do vídeo ficam
  no `imagens.md` da mesma pasta, feitos com os modelos de `cerebro/prompt.md`
  (o `ferramentas/test_cerebro.py` confere). As imagens que o usuário gera no
  ChatGPT vão para a pasta `imagens/` do vídeo, com o nome da cena
  (`cena-02.png`, `folha-aluna.png`); as do Kromo vão para
  `producao/avatar/oficial/`.
- `producao/avatar.md`: o avatar do canal (versão escolhida, ficha fixa,
  próximos passos e custos). As imagens oficiais, feitas pelo usuário no
  ChatGPT, estão em `producao/avatar/oficial/`; as peças limpas para a
  montagem saem do script `ferramentas/avatar_pecas.py`. Os primeiros
  conceitos (OpenArt) estão em `producao/avatar/conceitos/` e
  `producao/avatar/referencia/`. Os prompts do ChatGPT estão em
  `producao/avatar/prompts-chatgpt.md`.
- `producao/som.md`: o que já se sabe sobre música e efeitos sonoros e o que
  falta.
- `producao/voz.md`: a voz do narrador: o que o usuário pediu, as vozes
  testadas, com medidas e códigos, as outras formas de criar uma voz e os
  custos. A audição e as amostras ficam em `producao/voz/`.
- `producao/testes/`: os vídeos de teste (B'), um por pasta, com o
  `montagem.json` e um LEIAME com as medidas e o que o teste mostrou. Quem
  monta é o `ferramentas/montar_teste.py`.
- `ideias/nomes-do-canal.md`: as ideias de nome do canal, esperando a escolha
  do usuário.
- `ferramentas/`: os scripts que fazem as medições do método. Como usar:
  `ferramentas/LEIAME.md`.

## Ambiente

- Serviços conectados: ElevenLabs (narração), OpenArt (imagens e vídeo) e
  OpenAI. Montagem: Python (moviepy, pydub) e ffmpeg. O ambiente também
  instala as bibliotecas das ferramentas: praat-parselmouth (tratar a voz),
  soundfile, scipy, librosa e opencv (desde 03/12/2026).
- Imagens: escreva o prompt completo e mande ao usuário, que gera as imagens
  no ChatGPT (`cerebro/chatgpt/LEIAME.md`). Não gere imagens pela ElevenLabs e
  evite o OpenArt (pedido do usuário em 03/12/2026).
- As chaves da ElevenLabs e da OpenAI são colocadas nas requisições
  automaticamente. Se um script exigir a variável da chave, use um valor
  qualquer, como `proxy-injected`.
- YouTube: daqui não dá para baixar nem assistir vídeos (os servidores de vídeo
  ficam bloqueados). Dados, comentários e thumbnails funcionam com
  `yt-dlp --js-runtimes node`. Legendas costumam ser bloqueadas por excesso de
  pedidos: não insista, transcreva a partir do arquivo de vídeo.
- Os dados do `yt-dlp` trazem o gráfico de partes mais repetidas do vídeo
  (`heatmap`). Ele mostra o que o público volta para ver; não mostra onde as
  pessoas saem do vídeo.
- Os vídeos de referência chegam como arquivos enviados pelo usuário.
- No OpenArt, as imagens do canal ficam no projeto "Personal Project", pasta
  "Canal-Historia-Roblox" (escolha do usuário em 02/12/2026).
- Para separar voz, música e efeitos, use o Demucs (`ferramentas/LEIAME.md`).
  Ele não vem instalado; o endereço do modelo foi liberado na rede em
  02/12/2026.
- Créditos da ElevenLabs: o usuário pediu para não gastá-los com separação de
  áudio (02/12/2026). Eles ficam para a narração.

## Método B → C: engenharia reversa de vídeos

### Objetivo

Dado um vídeo pronto (B), reconstruir a base de produção (C) que permita
produzir um vídeo equivalente: mesmo estilo, estrutura, ritmo e qualidade.
Finalidade: entender como o vídeo funciona para criar o nosso canal. Nada de
copiar: história, falas, personagens, arte, música e voz nunca são
reaproveitados.

### Definições

- A: a base original do criador. Não temos acesso.
- B: o vídeo publicado.
- C: a base reconstruída por você.
- B': um trecho de 30 a 60 s produzido a partir de C, só para teste
  (nunca publicado).
- Critério: C está completo quando B' fica equivalente ao mesmo trecho de B.
  Se não fica, o problema está em C: corrija C, não B'.

### Entrada

- O arquivo do vídeo ou uma gravação de tela com som.
- O link (para dados, comentários e thumbnail).
- Opcional: o que o usuário achou marcante no vídeo.

Se faltar alguma coisa, diga o que falta antes de começar.

### O que C precisa ter (sempre neste formato)

1. Ficha: link, duração, visualizações, inscritos do canal, data.
2. Brief: público, promessa do vídeo, emoção principal, por que assistem
   até o fim e por que compartilham (use os comentários como prova).
3. Roteiro: transcrição com tempos, dividida em blocos (gancho, contexto,
   desenvolvimento, viradas, clímax, final, chamada) e a função de cada bloco.
4. Esqueleto: o roteiro reescrito como modelo reutilizável, sem a história
   específica. Ex.: "0:00–0:15 gancho: abre no momento mais tenso e volta
   no tempo".
5. Narração: tipo de voz, energia, palavras por minuto, pausas, ênfases,
   como fala com o espectador.
6. Visual: traço, cores, como os personagens são desenhados, cenários,
   quanto movimento, e prompts de imagem que reproduzem o estilo sem
   copiar personagens.
7. Decupagem cena a cena: tempo, o que a narração diz, o que aparece,
   movimento (zoom, pan), texto na tela, efeito sonoro.
8. Edição: cortes por minuto, quanto tempo cada imagem fica na tela,
   transições, como a música entra e sai, efeitos que se repetem.
9. Embalagem: padrão do título, da thumbnail e da descrição.
10. Mecanismo: as 1 ou 2 coisas que realmente seguram o público.
    Teste: "se eu tirar isso, o vídeo ainda funciona?"
11. Confiança: marque cada item como observado, deduzido ou chute, e
    liste o que não dá para saber só pelo vídeo.

### Processo

1. Colete: quadros do vídeo, cortes, transcrição, áudio, dados, comentários e
   o gráfico de partes mais repetidas.
2. Monte C no formato acima. Prefira medir a opinar.
3. Teste de volta (quando a produção estiver montada): produza B',
   compare com o mesmo trecho de B, liste as diferenças e corrija C.
4. Com 3 ou mais vídeos do mesmo canal: compare os Cs e monte o modelo do
   canal. O que se repete é a fórmula; o que muda é liberdade.
5. Para o nosso canal: modelo do canal + a nossa história = uma base
   nova (A'), da qual sai o nosso vídeo.

### Regras

- Não invente o que não foi visto ou ouvido; marque como dedução.
- Mostre o primeiro C completo antes de fazer os próximos, para o usuário
  ajustar.
