# Música e efeitos sonoros

Situação em 02/12/2026: a voz foi separada da música e dos efeitos com o
Demucs, e os dois vídeos foram medidos.

Decisões do usuário (02/12/2026): usar o Demucs, com o endereço do modelo
liberado na rede do ambiente, e não gastar créditos da ElevenLabs com o
isolador de voz.

Legenda: **[observado]** foi medido; **[deduzido]** é interpretação;
**[chute]** é palpite.

## Como foi medido

- O Demucs (modelo `htdemucs`) separou cada vídeo em 4 faixas: voz, batidas,
  grave e o resto (melodias e efeitos). Levou 633 s no vídeo do Custki
  (28 min) e 452 s no da MSA (19 min).
- Os scripts estão em `ferramentas/` (veja o `LEIAME.md`, seção 4).
- Os efeitos foram achados comparando cada instante com o mesmo ponto da
  música 2 minutos antes ou depois. O que só aparece numa das vezes é efeito.
  Isso só funciona onde a música se repete igual; no Custki, isso vale para 19
  dos 28 minutos.

## Resultado

| | Custki | MSA |
|---|---|---|
| Música por baixo da voz | 98% do tempo | 94% do tempo |
| Volume da música | cerca de 16 dB abaixo da voz | cerca de 13 dB abaixo da voz |
| Instrumentos | sem bateria e quase sem grave: só melodia | sem bateria e sem grave na maior parte |
| Repetição | cada música é um loop de exatamente 2 minutos | nenhuma repetição longa |
| Pontos de troca na música [medição aproximada] | 52 em 28 min (1,8 por minuto) | 83 em 19 min (4,3 por minuto) |
| Paradas da música (2 s ou mais) | 7, somando cerca de 20 s | 13, somando cerca de 46 s (fora o fim) |
| Efeitos sonoros | 2 a 3 por minuto | não medido (sem loop para comparar) |

Tudo na tabela é [observado], menos onde está marcado.

[chute] Pelo formato do som, a música do Custki parece piano ou outro
instrumento de corda tocada nota a nota. Só ouvindo dá para ter certeza.

## Custki: a música muda junto com a história

As trocas mais fortes caem no começo dos blocos do roteiro do C
(`analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`). [observado, com
margem de uns 5 s]

| Troca de música | O que acontece na história |
|---|---|
| 9:57 | No meio de "A amizade", quando a Paola humilha a menina nova |
| 14:38 | Começa a virada do meio: o narrador vai descobrir o segredo |
| 18:57 | Começa a volta à cena do começo (a delegacia) |
| 22:04 | Começa "A prova" (22:07) |
| 22:55 | Começa o clímax (22:56) |
| 24:53 e 25:14 | A revelação do rosto (25:16) |
| 27:00 | Começa o epílogo |

O tom da música é maior (soa alegre) quase o tempo todo. Fica menor (soa tenso
ou triste) no mentor (20:30) e da revelação até a resolução (24:53 a 27:00).
[o tom é observado; o clima é deduzido]

## Custki: onde a música para

| Quando | Duração | O que a narração diz |
|---|---|---|
| 2:10 | 2 s | "Eu tenho que te confessar uma coisa. Eu era o brincalhão da cidade." |
| 2:22 | 2 s | "eu troquei as badaladas do relógio da praça por um pato" (logo antes da piada do "quá") |
| 10:02 | 2 s | "E esse moletom? Tirou do lixo?" E a nova não disse nada. |
| 16:37 | 3 s | O novo roubo: "As câmeras gravaram de novo." |
| 18:37 | 3 s | A menina: "Você era o único que me tratou como qualquer pessoa." |
| 24:56 | 2 s | O discurso do narrador no clímax |
| 25:17 | 6 s | "não deu pra ouvir nada, nenhum barulho. Até os passarinhos ficaram quietos. E aí alguém gritou: 'É a Lina!'" |

A parada mais longa é na revelação, que é o trecho mais repetido do vídeo, e
acontece exatamente quando a narração diz "nenhum barulho". [observado]

As paradas servem para três coisas [deduzido]:

- dar tempo para uma piada;
- pesar um momento triste;
- dar impacto à revelação.

## Custki: efeitos sonoros

- **Quantos:** 2 a 3 sons por minuto, nos 19 minutos que deu para medir. Nos
  minutos de piada (a apresentação do narrador, 2:00 a 4:00), chegam a 5 ou 6
  por minuto. No resto, de 0 a 2. [observado]
- **Onde:** no que a narração diz, e não nos cortes de cena. Só 6% dos efeitos
  mais claros caem a até 0,25 s de um corte, menos do que cairia por acaso
  (19%). Não há "whoosh" de transição. [observado]
- **Que tipo:** quase sempre o som da coisa que acabou de ser dita [deduzido
  pelo formato do som e pela fala no mesmo instante]:
  - o apito do policial (0:42 e 5:13);
  - uma buzina triste no "desfile de palhaços tristes" (0:48);
  - o "quá" do pato (2:26);
  - o tombo do ator rolando no chão (3:58);
  - o grito (4:10);
  - o pé que escorrega e a queda dentro das caixas (14:55).
- **Acentos:** sons curtos nas revelações [deduzido]: "foi pra enfermaria"
  (14:34), "a menina nova era a Lina" (15:49) e "senti uma mão no meu ombro"
  (17:17).

## MSA (para comparação)

- A música muda com muito mais frequência e não se repete em loop.
  [observado]
- Ela para mais vezes. A parada mais longa é de 9 s (7:16); em 5:29 e 5:35 há
  duas paradas de 5 s quase seguidas. [observado]
- Os efeitos não foram medidos, porque sem loop não há com o que comparar.

## Receita para os nossos vídeos [deduzido das medições do Custki]

1. Música o tempo todo, uns 15 dB abaixo da voz, só com instrumentos de
   melodia (sem bateria).
2. Uma música por bloco do roteiro, em loop. Ela troca nas viradas: quando o
   narrador descobre o segredo, quando a história volta à cena do começo, na
   prova, no clímax, na revelação e no epílogo.
3. Música alegre na maior parte. Música tensa ou triste nos pontos altos.
4. Parar a música por 2 a 6 s antes de piadas, em momentos tristes e na
   revelação principal. A parada mais longa fica na revelação.
5. Efeitos: 2 a 3 por minuto, com o som do que a narração diz (apito, tombo,
   grito). Mais efeitos nas partes de piada, poucos no resto. Um som curto em
   cada revelação. Nada de efeito em cada corte.
6. Tudo com licença, sem copiar música ou efeito dos canais de referência.
   Opções a decidir:
   - a Biblioteca de Áudio do YouTube (grátis);
   - gerar no OpenArt (gasta créditos);
   - gerar na ElevenLabs (gasta créditos, que hoje estão reservados para a
     narração).

## O que os testes usaram (03/12/2026) [provisório]

Tudo isto é provisório: a origem da música e dos efeitos é o usuário que
decide.

- **Música:** duas faixas de Kevin MacLeod (incompetech.com), licença CC BY 4.0
  (se for publicada, o crédito vai na descrição). "Monkeys Spinning Monkeys"
  para a cidade e as piadas; "The Snow Queen" para os momentos tensos, porque
  está em tom menor e quase não tem percussão [medido]. Os graves das duas
  foram tirados (180 Hz), como no Custki.
- **Troca de música:** no gancho do vídeo 01, a tensa toca até o rebobinar, e
  a da cidade entra logo depois, como pede o roteiro.
- **Parada antes da revelação:** a música para por 2 s e fica só um
  tique-taque, na pausa antes do "fui eu".
- **Efeitos feitos pelo script** (`ferramentas/montar_teste.py`): chiado de
  alto-falante, gemido de zumbi, rangido longo, tique-taque, rebobinar e,
  desde o primeiro minuto do vídeo 01, o trovão. A voz de megafone e a de
  alto-falante também são filtros do script.
- **O trovão vai na pausa depois da frase**, junto com o clarão do relâmpago:
  em cima da fala, o estalo cobria a palavra (+18,5 dB na faixa da fala, de 1
  a 4 kHz, em "do"). Na pausa, ele não cobre nenhuma palavra e o estalo fica
  abaixo das palavras mais fortes da voz, para assustar de brincadeira.
  [medido; o lugar é minha escolha]
- Detalhes e medidas: o LEIAME de cada pasta em `producao/testes/`.

## O que ainda falta

- **O clima e os instrumentos, de ouvido.** Eu meço volume, tom e formato, mas
  não ouço. O usuário pode ouvir 1 minuto da música separada (sem a voz) e
  dizer como ela soa. A música separada fica só no scratchpad da sessão, não
  no repositório.
- **Os efeitos da MSA.**
- **O segundo vídeo do Custki:** confirmar se o loop de 2 minutos, as trocas
  nas viradas e as paradas se repetem.

## Atualização de 05/12/2026: efeitos sonoros do Mixkit (aprovados pelo usuário: "Sim.")

- O vídeo 01 usa 45 efeitos do Mixkit (licença gratuita do Mixkit), por
  catálogo: `producao/efeitos.json`. O `montar_teste.py` baixa cada um para
  `producao/efeitos/cache/` (fora do git: a licença não deixa redistribuir o
  arquivo solto). Ficaram mudos 6: batida de funk, impressora, impressora
  engasgando, xerox, ronco de estômago e freada.
- A amostra para o usuário ouvir (mandada pelo chat em 05/12/2026):
  `producao/efeitos/amostra/` (o mp3 fica fora do git; a lista, no
  `LEIAME.md`; para refazer, junte os arquivos do cache com o ffmpeg, até 4 s
  cada e 1 s de silêncio entre eles).
- De onde vêm os efeitos de vez: decisão do usuário (`DECISOES.md`, parte 9).
