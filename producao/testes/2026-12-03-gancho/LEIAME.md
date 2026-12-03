# O gancho do vídeo 01 (B')

Pedido do usuário em 03/12/2026: "Mande os primeiros segundos do vídeo. Preciso
analisar o início do vídeo. Ver se está chamando atenção e gerando
curiosidade". Feito no mesmo dia. É só um teste: nunca publicar.

- **Vídeo:** `gancho.mp4` (36,6 s, 1920×1080, 30 quadros por segundo).
- **Trecho:** o bloco "0:00 · Gancho do futuro" inteiro, as 16 primeiras linhas
  da parte 1 do roteiro (`roteiros/01-zero-vira-zumbi/roteiro.md`), de "Nesta
  cidade, quem tira zero vira zumbi" até "eu preciso voltar pra segunda-feira".

## O que tem nesta pasta

- `montagem.json`: o plano da montagem. Para cada corte: o cenário, a peça do
  Kromo, o zoom, o desfoque e as inserções. E também a voz, as pausas, a
  legenda, as duas músicas e as falas com som de megafone. As opções estão
  explicadas em `ferramentas/LEIAME.md`, parte 8.
- `narracao/`: a narração gerada na ElevenLabs (`narracao-bruta.mp3`, 38,8 s),
  o tempo de cada letra (`alinhamento.json`) e o pedido enviado
  (`pedido.json`), com as marcas de emoção.
- `imagens/`: os 8 cenários feitos no OpenArt, antes de o usuário pedir para
  evitar o OpenArt. Os prompts para refazer as cenas (e as que faltaram) estão
  em `roteiros/01-zero-vira-zumbi/imagens.md`.
- Para montar de novo:
  `python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-gancho`.
  As músicas são baixadas sozinhas e não ficam no repositório.

## Como foi feito

| Parte | Como | Situação |
|---|---|---|
| Voz | "Criada 1", feita para o canal no Voice Design da ElevenLabs, modelo eleven_v3, com marcas de emoção (animado, risada nervosa, gritando, cochichando). Pausas cortadas para no máximo 0,12 s, menos antes de 5 linhas (a Duda, o cochicho, o "fui eu", o "Oito" e o "Calma"), onde a pausa ficou entre 0,3 e 0,5 s. Ritmo ajustado para 230 palavras por minuto. | provisória: a voz é o usuário que escolhe (`producao/voz.md`) |
| Falas da diretora | só as palavras entre aspas das linhas 5, 6, 9, 12 e 15 saem com som de megafone (filtro feito pelo script) | |
| Cenários | 8 imagens do GPT Image 2.5 Sunburst (OpenArt), 16:9, usadas em 16 cortes: a mesma imagem volta com outro zoom, desfoque ou inserção | provisórios; refazer com os prompts |
| Kromo zumbi | as expressões oficiais, com a pele do rosto pintada de verde pelo script | provisório: falta a versão zumbi (pedido 6 de `producao/avatar/prompts-chatgpt.md`) |
| Inserções | o gabarito no telão com o carimbo FALSO; o X vermelho na faixa; o relógio correndo até o recreio; os números 10, 9 e 8 no telão; o tom de lembrança (sépia e bordas escuras); o tremor no "fui eu"; o rebobinar com cara de fita de vídeo; o título SEGUNDA-FEIRA. Tudo desenhado pelo script. | |
| Legenda | uma palavra por vez; ZERO, ZUMBI, FALSO, FESTA, DEZ, NOVE, FUI EU e OITO em vermelho, como manda o roteiro | |
| Música | tensa: "The Snow Queen" (tom menor e quase sem percussão [medido]), com um tique-taque por cima; para de 31,0 a 33,0 s, e fica só o tique-taque na pausa do "fui eu". Depois do rebobinar, troca para "Monkeys Spinning Monkeys". As duas são de Kevin MacLeod (incompetech.com), licença CC BY 4.0; os graves foram tirados, como no Custki. | provisória: a origem da música é o usuário que decide |
| Efeitos | gemido de zumbi, rangido longo (as cabeças virando) e rebobinar, feitos pelo script | provisórios |

## Medidas, comparadas com o C do Custki

| Medida | Nosso gancho | Gancho do Custki |
|---|---|---|
| Duração | 36,6 s | 30 s |
| A regra do mundo | na primeira frase (0 a 2 s) | na primeira frase (0 a 1 s) |
| A ameaça | anunciada aos 11 s; primeiro número aos 19,6 s; 3 números | primeiro número aos 19 s; 2 números |
| A culpa do narrador ("fui eu") | aos 31,4 s | entre 21 e 25 s |
| Palavras por minuto | 230 | 237 |
| Cortes por minuto | 26 | 25 nos 2 primeiros minutos |
| Tempo de cada imagem | de 0,45 a 4,5 s (mediana de 2,3 s) | mediana de 2,3 s |
| Música abaixo da voz | 16,9 dB | cerca de 16 dB |
| Volume | −13,9 LUFS | −14,2 LUFS |
| Pausa mais longa | 0,5 s (antes do "fui eu") | nenhuma maior que 0,5 s |

## O começo prende? [deduzido, a partir das medidas e do C do Custki]

O que funciona:

1. **A regra do mundo vem na primeira frase**, com um detalhe absurdo e
   concreto (o brócolis), como no Custki.
2. **Surpresa aos 7 s:** "eu inclusive". O narrador também é zumbi: é piada e
   problema ao mesmo tempo.
3. **Ameaça com relógio aos 11 s:** alguém espalhou um gabarito falso, e sem a
   pessoa se entregar não tem festa. A pergunta "quem foi?" fica no ar, e a
   contagem 10, 9, 8 segura a tensão até o fim.
4. **A Duda faz a revelação doer:** ela ensinou ele a semana inteira e não sabe
   de nada.
5. **Silêncio antes da revelação:** a música para, fica só o tique-taque, ele
   cochicha... e "fui eu".
6. **Termina com perguntas abertas:** por que ele espalhou o gabarito, e por
   que era falso? Ele vai se entregar? Volta a ser gente? E a Duda?

O risco:

- O nosso gancho é 6 s mais longo que o do Custki, e o "fui eu" vem de 6 a
  10 s depois. Sobra mais tempo para alguém sair antes da revelação. Só os
  dados do canal, depois de publicar, vão mostrar se isso pesa.
- **Se quiser deixar do tamanho do Custki [proposta]:** tirar a linha 11 ("Era
  ela que estava me ensinando matemática...", 4,5 s) e a linha 8 ("e teve um
  que só terminou de virar no recreio", 2,2 s) deixa o gancho com uns 30 s e o
  "fui eu" perto dos 25 s. Mas as duas são piadas, e o usuário gostou do humor:
  a decisão é dele.

## O que o teste mostrou

1. **Não ouvi o resultado:** daqui não dá para ouvir. A pronúncia, a emoção das
   marcas e o volume da música e dos efeitos precisam ser conferidos por uma
   pessoa.
2. **Imagens:** os 37 s do gancho pedem 10 cenas diferentes, mais o Kromo
   zumbi. Reaproveitando a mesma imagem com zoom, desfoque e inserções, os 16
   cortes saíram de 8 imagens [observado]. É o caminho para diminuir o número
   de imagens dos vídeos longos.
3. **O Kromo zumbi pintado pelo script é só um tapa-buraco:** a pele ficou com
   o verde do script (#96C47A), mais forte que o verde-acinzentado da história.
   A versão zumbi feita no ChatGPT resolve.
4. **Duas cenas foram improvisadas:** o relógio desenhado na quadra (linha 8) e
   a lembrança feita com a imagem da Duda vista de perto (linha 11). Os prompts
   das cenas 7 e 9 resolvem.
5. **A contagem:** cada número fica de 0,45 a 0,6 s na tela. Para os números
   não sumirem rápido demais, as pausas antes das linhas 10, 13, 14, 15 e 16
   foram fixadas no `montagem.json`.

## Custos

- ElevenLabs: uns 4.300 créditos nesta rodada, somando as 3 vozes criadas, a
  audição e esta narração (detalhes em `producao/voz.md`).
- OpenArt: 102 créditos (as 8 imagens). Saldo depois: 562.
