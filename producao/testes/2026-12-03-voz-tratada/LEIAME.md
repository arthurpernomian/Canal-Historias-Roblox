# A voz tratada (o segundo teste do narrador)

Pedidos do usuário em 03/12/2026, sobre o narrador do gancho (a versão C):

- "Crie mais um teste"
- "Faça ele ser mais expressivos no início dos períodos. A expressividade das
  frases como um todo está bom"
- "Aumente um pouco o tempo de pausa entre períodos."
- "Mantenha o número de palavras por minuto na mesmo padrão do custki"
- Depois: "Ele está falando muito rápido e parece que a voz está um pouco
  distorcida. Faça o tratamento adequado nela"

Este teste usa a mesma gravação da versão C
(`../2026-12-03-narrador-expressivo/t3-v2-contador/`), sem gerar voz nova, e
muda o jeito de preparar a voz para o vídeo. O começo dos períodos sobe de
tom e a pausa entre os períodos fica maior. Saem o compressor e o esticador,
que distorciam a voz. São duas versões, em duas velocidades: a D, na
velocidade de fala do Custki, e a E, na velocidade em que a voz veio. Do
Custki, usei só os números. É só um teste: nunca publicar.

Entendi que "a expressividade das frases como um todo" é a da C, a versão
que está no gancho. Por isso, o resto da voz fica como na C.

## O que tem nesta pasta

- `audicao-voz-tratada.mp4` (2 min 19 s): a C de hoje, a D e a E, uma depois
  da outra. Antes de cada uma aparece um cartão (ANTES, NOVA D e NOVA E) com
  as medidas principais. Os volumes foram igualados.
- `gancho-voz-tratada.mp4` (46,2 s): o gancho do vídeo 01 com a D.
- `gancho-voz-tratada-e.mp4` (50,4 s): o mesmo gancho com a E.
- `ouvir/`: a D e a E soltas, já preparadas como no vídeo, com o tempo de cada
  palavra (`.json`).
- `medidas/`: as medidas da gravação como veio (`c-bruta`), da C como está no
  gancho (`c-no-video`), da D e da E, feitas com o `medir_voz.py`.
- `montagem.json` (a D) e `montagem-e.json` (a E): as montagens. Só muda o
  `"narracao"`; as imagens e a câmera são as do gancho de hoje.
- `audicao.json`: a lista da audição.

## 1. Por que a C soava rápida e distorcida [medido]

- **Quase sem pausa entre os períodos.** A montagem cortava todo silêncio
  maior que 0,12 s (`"max_pausa"`), inclusive o que separa um período do
  outro. A pausa entre os períodos ficou com 0,09 s; na gravação como veio,
  ela tinha 0,44 s. Sem respiro entre as frases, a fala parece mais rápida do
  que é. [o tempo é medido; a sensação é dedução]
- **A voz foi acelerada 10%** pelo esticador de antes (rubberband), para
  chegar às 7 sílabas por segundo.
- **O compressor forte e rápido.** Ele chegava a baixar a voz 11,6 dB, e o
  chiado (a energia acima de 7 kHz, em relação à fala) subiu 5,2 dB em
  relação à voz como veio. Um compressor rápido, de 4 milésimos, mexe no
  volume dentro de cada vibração da voz, e isso soa como distorção. [o chiado
  é medido; a causa é dedução]

## 2. O começo dos períodos [medido]

Período: da maiúscula até o ponto, a exclamação ou a interrogação (as
reticências só fecham o período quando a palavra seguinte começa com
maiúscula). Medi a narração inteira do Custki "Cidade" (633 períodos) e o
gancho (16 períodos). Só contam os períodos de 4 palavras ou mais.

| Medida | Custki | C (hoje) |
|---|---|---|
| Tom do começo, acima do tom do período | +1,9 semitons | +1,2 |
| Períodos que começam 3 semitons ou mais acima | 37% | 29% |
| Volume do começo, acima do período | +0,6 dB | 0,0 dB |
| Pausa entre os períodos | 0,12 s | 0,09 s |

No Custki, cada período começa no alto e vai caindo até o fim. Na C, o
começo fica mais baixo: o ouvido do usuário acertou.

## 3. O tratamento novo [proposta]

No lugar do compressor e do esticador, a voz passa por 5 passos
(`ferramentas/tratar_voz.py`, pelo `"tratamento"` do `montagem.json`; as
opções estão em `ferramentas/LEIAME.md`, parte 8):

1. **O começo de cada período sobe de tom.** As 2 primeiras palavras de cada
   período da narração sobem até ficar 3,5 semitons acima do tom do período
   (no máximo 3,5 a mais), e o tom volta ao normal em 0,15 s. O período que já
   começa forte (com um pico 6 semitons acima) fica como está. As falas entre
   aspas, como a contagem da diretora, não ganham essa subida. A subida usa o método PSOLA
   do Praat, só no trecho realçado: o resto da voz fica igual ao que veio,
   amostra por amostra. Refazer a voz inteira pelo PSOLA, como tentei
   primeiro, trocou o tom de 1 em cada 10 palavras. Essas 2 palavras também
   ganham 1,5 dB.
2. **A velocidade**, pelo atempo do ffmpeg, que não deixa o som metálico do
   esticador. A D vai para 7 sílabas por segundo (11% mais rápida que a
   gravação); a E fica como veio (6,3).
3. **As pausas**, já na velocidade nova: 0,35 s entre um período e o
   seguinte. As pausas de suspense que já existiam continuam (de 0,3 a 0,5
   s). As reticências dentro do período ficam com até 0,35 s; as outras
   pausas, com até 0,2 s.
4. **O volume igualado palavra por palavra**, no lugar do compressor: cada
   palavra anda 85% do caminho até o volume das outras (no máximo 8 dB), e a
   troca de uma palavra para a outra é suave. Cada cuidado abaixo veio de um
   problema que este teste mostrou:
   - a medida é a sílaba mais forte da palavra (o trecho de 30 ms mais alto),
     que é o que o ouvido compara. Pela média da palavra inteira, as sílabas
     fortes continuavam variando 5,5 dB;
   - cada palavra mede também o vão até a vizinha, até o ponto mais quieto
     entre as duas. Em "E naquela", a vogal do "E" ficou fora do tempo que o
     alinhamento deu à palavra, recebia o ganho da palavra seguinte e saía
     5,2 dB acima das outras;
   - as palavras muito curtas ("e", "a", "um", com menos de 80 ms na
     gravação) não sobem nem descem além das vizinhas, porque o tempo delas
     no alinhamento é incerto. Elas chegavam a subir 9,5 dB.
5. **Passa-altas em 70 Hz**, que tira o ronco de baixo.

## 4. Palavras por minuto do Custki com pausas maiores: não cabe [calculado]

O Custki chega a 237 palavras por minuto por três motivos juntos: fala 7
sílabas por segundo, quase não para (0,12 s entre os períodos) e usa palavras
curtas (1,76 sílaba por palavra). As palavras do nosso gancho são mais
longas: 1,98 sílaba por palavra.

A conta do gancho: são 134 palavras. A 237 palavras por minuto, ele teria
33,9 s. Só a fala, a 7 sílabas por segundo, já leva 37,9 s, sem nenhuma
pausa. Com as pausas de 0,35 s, a voz teria de falar pelo menos 9,2 sílabas
por segundo para chegar a 237: uns 30% mais rápido que o Custki, e mais rápido que a C, que o
usuário achou rápida.

Por isso, a D mantém o padrão do Custki no que dá para manter: a velocidade
de fala, 7 sílabas por segundo. As palavras por minuto ficam em 180, por
causa das palavras mais longas e das pausas pedidas. Para chegar perto de 237
sem acelerar a voz, o caminho é o texto: palavras mais curtas e menos pausas
de suspense. [proposta]

## 5. Os resultados [medido]

| Medida | Custki | C (hoje) | D | E |
|---|---|---|---|---|
| Palavras por minuto | 237 | 195 | 180 | 165 |
| Sílabas por segundo, falando | 7,0 | 7,0 | 7,0 | 6,3 |
| Pausa entre os períodos | 0,12 s | 0,09 s | 0,35 s | 0,35 s |
| Tom do começo do período | +1,9 | +1,2 | +2,6 | +2,6 |
| Períodos que começam 3 semitons ou mais acima | 37% | 29% | 44% | 27% |
| Volume do começo do período | +0,6 dB | 0,0 dB | +1,3 dB | +1,2 dB |
| Tom do fim do período | −4,8 | −4,7 | −1,2 (veja abaixo) | −5,4 |
| Períodos que sobem no fim | 6% | 14% | 0% | 0% |
| Variação do volume entre as palavras | 3,2 dB | 3,6 dB | 3,2 dB | 2,9 dB |
| Sobe e desce do tom dentro da frase | 10,7 | 10,6 | 11,2 | 11,7 |
| Chiado, acima da voz como veio | — | +5,2 dB | +1,7 dB | +1,9 dB |
| Pico em relação ao volume médio | — | 15,3 dB | 17,1 dB | 17,0 dB |
| Duração da voz no gancho | — | 41,3 s | 44,7 s | 48,9 s |

Os tons estão em semitons, em relação ao tom do período.

- **O chiado caiu.** A C tinha 5,2 dB a mais de chiado que a voz como veio; a
  D e a E têm menos de 2 dB a mais. O pico em relação ao volume médio voltou
  a 17 dB (na C, comprimida, era 15,3; na voz como veio, 14,5).
- **O começo dos períodos subiu:** +2,6 semitons nas duas, contra +1,2 na C e
  +1,9 no Custki. A parte dos períodos que começa 3 semitons acima varia mais
  (44% na D, 27% na E) porque são só 16 períodos: um período muda a conta em
  uns 7%.
- **A pausa entre os períodos** foi de 0,09 s para 0,35 s.
- **O resto da expressividade das frases ficou como na C:** o sobe e desce do
  tom dentro da frase (11,2 e 11,7 semitons; a C, 10,6) e as frases caindo no
  fim (nenhum período sobe no fim).
- **O volume entre as palavras** varia 3,2 dB na D e 2,9 na E, como no Custki
  (3,2), sem o compressor.
- **O tom do fim do período na D (−1,2)** não quer dizer que as frases sobem
  no fim. Em alguns períodos, o medidor de tom perde a última palavra (a voz
  fica rouca no fim). Comparando período por período, os finais são os mesmos
  da C, porque é a mesma gravação, e o tratamento não mexe no fim.
- **O gancho** ficou com 46,2 s na D e 50,4 s na E (com a C, 42,7 s), com 22
  e 20 cortes por minuto (o Custki tem de 25 a 34), a música uns 16 dB abaixo
  da voz e o volume final em −14 LUFS.
- **O volume final não traz a distorção de volta.** Para chegar a −14 LUFS, a
  montagem passa o som por um limitador no fim. Na D, ele tira 1,2 dB dos
  picos mais fortes, e o chiado sobe só 0,2 dB.

## 6. Qual escolher

**Minha escolha: a D** [minha escolha; quem decide é o ouvido do usuário].
Ela mantém a velocidade de fala do Custki, que o usuário pediu. O que deixava
a C apressada era, mais que a velocidade, a falta de pausa entre os períodos,
junto com o som do esticador e do compressor [deduzido]. Se a D ainda soar
rápida, a E é 10% mais devagar, na velocidade em que a voz veio.

Dois ajustes custam só um número no `montagem.json`: a pausa entre os
períodos (`"pausa_entre_periodos"`, hoje 0,35 s) e a subida do começo
(`"tom_st"`, hoje 3,5 semitons).

## 7. O que não dá para medir

- Se a subida do começo soa natural em todas as frases. Medi o tom, não o
  jeito. Uma subida grande pelo PSOLA pode soar um pouco artificial em alguma
  palavra; se o usuário ouvir isso, dá para baixar o alvo para 3 ou 2,5
  semitons. [deduzido]
- Se 0,35 s é o "um pouco" de pausa que o usuário queria. É a minha leitura:
  quase 4 vezes a da C, e menos que a da gravação como veio (0,44 s). [minha
  escolha]

## 8. Como refazer

```
# Precisa do praat-parselmouth: pip install praat-parselmouth (o ambiente da nuvem ainda não instala)
# 1. Preparar a voz como no vídeo (o "tratamento" do montagem.json do teste)
python3 -I ferramentas/voz_pronta.py producao/testes/2026-12-03-voz-tratada producao/testes/2026-12-03-narrador-expressivo/t3-v2-contador SAIDA.wav
python3 -I ferramentas/voz_pronta.py producao/testes/2026-12-03-voz-tratada producao/testes/2026-12-03-narrador-expressivo/t3-v2-contador SAIDA-E.wav --json montagem-e.json

# 2. Medir (SAIDA.json sai do passo 1)
python3 -I ferramentas/medir_voz.py SAIDA.wav SAIDA.json

# 3. Montar a audição e o gancho
python3 -I ferramentas/audicao_vozes.py producao/testes/2026-12-03-voz-tratada/audicao.json producao/testes/2026-12-03-voz-tratada/audicao-voz-tratada.mp4
python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-voz-tratada
python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-voz-tratada --json montagem-e.json
```

## 9. Custo

Nenhum crédito da ElevenLabs: o teste usa a gravação da versão C, que já
existia.

## O que o usuário achou

**Ficou a E** ("Opção E") [usuário, 03/12/2026], a voz na velocidade em que
veio. O usuário escolheu sem comentar a pausa entre os períodos nem o começo
dos períodos: os dois ficam como estão na E. A E já narra o primeiro minuto do
vídeo 01 (`producao/testes/2026-12-03-primeiro-minuto/`).
