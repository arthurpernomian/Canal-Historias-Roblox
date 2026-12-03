# O narrador mais expressivo (teste da voz)

Pedidos do usuário em 03/12/2026, junto com uma gravação da própria voz
(`producao/voz/referencia-usuario/expressividade-01.m4a`):

- "O som do zero saiu cortado, arrume"
- "Deixe o narrador mais expressivo. Coloquei um áudio meu com a
  expressividade que gosto"
- "Você consegue mexer na expressividade do narrador?"
- "Analise a narração do custki. Preciso da expressividade que aquele modelo
  possui"

Este teste mede o que faz a narração do Custki soar expressiva e compara com a
nossa e com a gravação do usuário. Depois, testa 3 versões novas da voz 3 no
gancho do vídeo 01. Da narração do Custki, usei só os números: a voz, o texto
e o jeito dele não são copiados. É só um teste: nunca publicar.

## O que tem nesta pasta

- `audicao-narrador.mp4` (2 min 47 s): as 4 versões do gancho, uma depois da
  outra. Antes de cada uma aparece um cartão (HOJE, NOVA A, NOVA B e NOVA C)
  com as medidas principais. Os volumes foram igualados.
- `ouvir/`: as 4 versões soltas, já preparadas como no vídeo (pausas, ritmo e
  volume), com o tempo de cada palavra (`.json`).
- `t1-v3-natural/`, `t2-v3-criativa/` e `t3-v2-contador/`: o pedido de cada
  versão (`pedido.json`, com o texto inteiro), a voz como veio da ElevenLabs
  (`narracao-bruta.mp3`) e o tempo de cada letra (`alinhamento.json`).
- `medidas/`: as medidas de cada versão, feitas com o `medir_voz.py`.
- `audicao.json`: a lista da audição.

Em outras pastas:

- a narração do Custki "Cidade", medida no vídeo todo (em janelas de 2
  minutos) e no gancho: `analises/01-custki-cidade-proibido-cobrir-o-rosto/voz/`;
- a gravação do usuário, as medidas dela e a mesma gravação passada para a voz
  3: `producao/voz/referencia-usuario/`.

## 1. O "zero" cortado [consertado]

**O que aconteceu.** Na narração antiga, a voz emendou "zero" com "vira", sem
nenhum silêncio entre as duas palavras. A montagem abria uma pausa de 0,5 s
depois do "zero", para o zero escrito ficar na tela antes do corte (escolha
minha). A pausa entrava no meio do caminho entre as duas palavras, e, como ali
não havia silêncio, ela caiu dentro do "o" de "zero" e cortou o som no meio.
[observado: o volume caía de uma vez dentro da vogal]

**O conserto.**

1. Na narração nova, "Nesta cidade, quem tira zero vira zumbi" sai de um
   fôlego só, como na gravação do usuário, sem pausa depois do "zero".
2. A caneta agora começa a escrever no "quem", e não mais no "zero". Ela
   termina o zero 0,3 s antes do corte, e o "zero" falado já cai com o zero
   pronto na tela. [conferido nos quadros]
3. O `montar_teste.py` agora abre cada pausa no ponto mais quieto entre as
   duas palavras, com uma entrada e uma saída suaves (20 milésimos de
   segundo), e avisa quando não acha silêncio ali. Isso vale para todos os
   vídeos.

No vídeo novo, o volume da voz segue sem quebra do "zero" até o "vira".
[medido]

## 2. O que faz a narração do Custki soar expressiva [medido]

Medi a voz dele separada da música (Demucs), com o tempo de cada palavra da
transcrição, no vídeo todo (28 minutos, 6.736 palavras) e no gancho (26 s). Do
mesmo jeito, medi a nossa narração de hoje, as 3 versões novas e a gravação do
usuário. A ferramenta é o `ferramentas/medir_voz.py`.

| Medida | Custki, vídeo todo | Custki, gancho | Nossa de hoje | Nova A | Nova B | Nova C | Gravação do usuário |
|---|---|---|---|---|---|---|---|
| Sílabas por segundo (sem as pausas) | 7,0 | 7,0 | 8,4 | 7,0 | 7,0 | 7,0 | 5,4 |
| Palavras por minuto | 237 | 228 | 230 | 190 | 187 | 195 | 125 |
| Sílabas por palavra (do texto) | 1,76 | 1,84 | 1,98 | 1,98 | 1,98 | 1,98 | 1,92 |
| Pausas de 0,25 s ou mais, por minuto | 0,6 | 0 | 13,7 | 14,2 | 15,4 | 13,1 | 20,8 |
| Volume: quanto muda entre as palavras (dB) | 3,2 | 4,8 | 13,7 | 5,0 | 4,0 | 3,6 | 6,1 |
| Tom: faixa (semitons) | 17,0 | 12,4 | 16,3 | 15,9 | 14,3 | 16,5 | 12,8 |
| Tom: sobe e desce dentro da frase (semitons) | 10,7 | 6,8 | 12,2 | 9,3 | 8,5 | 10,6 | 9,2 |
| Fim da frase, em relação a ela (semitons) | −4,6 | −2,7 | −0,2 | −0,2 | −0,8 | −3,1 | −2,4 |
| Frases que sobem no fim | 4% | 0% | 27% | 25% | 15% | 17% | 0% |
| Palavras esticadas, por minuto | 9,4 | 4,6 | 5,7 | 11,1 | 11,1 | 17,3 | 28,2 |
| Palavras destacadas pelo tom, por minuto | 28,9 | 36,9 | 54,9 | 25,4 | 20,6 | 22,1 | — |
| Troca de voz nas falas dos personagens (semitons) | 4,1 | 2,6 | 8,8 | 6,1 | 5,7 | 5,0 | — |
| Tom mediano (Hz) | 171 | 146 | 163 | 158 | 158 | 180 | 200 |

Para ler a tabela:

- **Sílabas por segundo:** a velocidade da fala, sem contar as paradas.
- **Volume:** quanto o volume muda de uma palavra para a outra. Pouco quer
  dizer voz "na cara", parelha.
- **Tom:** quanto a voz sobe e desce. Um semitom é a distância entre duas
  teclas vizinhas do piano.
- **Fim da frase:** negativo, a frase cai no fim, como quem afirma; positivo,
  sobe, como numa pergunta.
- **Palavras esticadas:** as que duram bem mais que o normal para o tamanho
  delas ("looouco").
- **Troca de voz nas falas:** quanto a voz muda quando faz um personagem.
- A gravação do usuário tem 12 palavras: serve para ver o jeito, não para
  tirar média. As colunas "Nova" já são as versões preparadas como no vídeo
  (parte 4).

**O que os números mostram:**

1. **Subir e descer o tom não era o problema.** A nossa voz já variava o tom
   quase tanto quanto o Custki (16,3 semitons; ele, 17,0). [medido]
2. **A nossa estava rápida demais.** Para chegar a 230 palavras por minuto, a
   montagem acelerava a voz até 8,4 sílabas por segundo. O Custki fala 7,0.
   Ele parece rápido porque quase nunca para (menos de 1 pausa por minuto) e
   usa palavras curtas (1,76 sílaba por palavra; as nossas têm 1,98). Por isso
   ele chega a 237 palavras por minuto falando mais devagar que a nossa voz.
   [medido; a explicação é conta]
3. **O volume dele é parelho.** De uma palavra para a outra, o volume dele
   muda 3 dB; o nosso mudava 13,7. A voz dele está sempre "na cara", e a nossa
   tinha palavras que sumiam. Deve ser um compressor na edição. [medido; o
   compressor é dedução]
4. **As frases dele caem no fim.** Ele termina as frases descendo o tom (−4,6
   semitons; só 4% sobem), como quem conta uma coisa com certeza. Na nossa,
   27% das frases subiam no fim, como numa pergunta. A gravação do usuário
   também cai (−2,4). [medido]
5. **Ele destaca subindo o tom, e não gritando.** Os destaques dele são todos
   de tom (29 por minuto), nenhum de volume. As palavras que ele mais destaca
   são as de exagero e as de negação: "não", "nunca", "todo", "tudo",
   "inteiro", "única", "muito", "duas" e o "você". [medido]
6. **Ele estica as palavras-chave**: umas 9 por minuto; a nossa esticava 5,7.
   A gravação do usuário estica muito mais (28 por minuto), por ser um trecho
   curto, falado para mostrar o jeito. [medido]
7. **Nas falas dos personagens, ele muda pouco a voz**: uns 4 semitons. A
   nossa diretora mudava 8,8, porque gritava. [medido]
8. **Ele é igual do começo ao fim.** Em cada janela de 2 minutos, ele fala de
   229 a 251 palavras por minuto, e a maior pausa do vídeo todo tem 0,36 s.
   Isso combina com uma edição que corta todas as respirações, ou com uma voz
   feita por computador. Não dá para saber qual das duas. [medido; a causa é
   chute]

## 3. As 3 versões novas

O mesmo texto do gancho, com 3 mudanças para dar expressão, iguais nas 3
versões:

- MAIÚSCULAS nas palavras-chave (ZERO, ZUMBI, LOUCO, CENTO E DOZE, FALSO,
  NINGUÉM, RECREIO, GENTE, POUCO, EU), que a ElevenLabs lê com mais ênfase;
- reticências onde a frase pede peso ("Verde... lento... e LOUCO por
  brócolis", "viraram a cabeça... bem devagar", "com muita paciência... e POUCO
  resultado", "pra escola inteira... fui EU");
- a contagem da diretora com exclamação ("DEZ!", "NOVE!", "OITO!").

| Versão | Modelo | Ajustes | Marcas de emoção | Custo |
|---|---|---|---|---|
| A, natural | eleven_v3 | estabilidade 0,5 (natural) | sim: [excited], [mischievously], [nervous laugh], [shouts], [whispers] | 394 créditos |
| B, criativa | eleven_v3 | estabilidade 0 (criativa: varia mais) | sim, as mesmas | 394 créditos |
| C, contador de histórias | eleven_multilingual_v2 | estabilidade 0,35, semelhança 0,8, estilo 0,45, reforço da voz ligado | não: esse modelo leria as marcas em voz alta | 344 créditos |

## 4. O que mudou na montagem [proposta]

As 4 versões passam pela mesma preparação do vídeo (`montar_teste.py`):

- **Ritmo por sílabas.** A voz é acelerada ou freada até 7 sílabas por
  segundo, sem contar as pausas, como o Custki (`"silabas_por_segundo": 7.0`
  no `montagem.json`). Antes, a meta era 230 palavras por minuto, que, com as
  nossas palavras mais longas, deixava a voz rápida demais.
- **Compressor na voz.** Deixa o volume parelho: de 3,6 a 5,0 dB entre as
  palavras, contra 3 a 5 do Custki (`"compressor"` no `montagem.json`).
- **Pausas no ponto mais quieto**, com entrada e saída suaves (parte 1).

## 5. Os resultados

- **As 3 versões ficaram com a velocidade e o volume do Custki**: 7 sílabas
  por segundo e de 3,6 a 5,0 dB. [medido]
- **A C é a mais parecida com o Custki nos números.** É a única em que as
  frases caem no fim (−3,1 semitons; o Custki, −4,6). Também tem o volume mais
  parelho (3,6 dB), a faixa de tom mais perto da dele (16,5 semitons; ele,
  17,0) e a troca de voz nas falas mais perto (5,0; ele, 4,1). [medido]
- **O que a C tem de pior:** a voz ficou mais aguda (180 Hz; nas versões do v3,
  158). Ela também não sussurra no "fui eu", e a contagem ("DEZ!", "NOVE!",
  "OITO!") deve sair sem força de grito. [o tom é medido; o resto é dedução:
  esse modelo não aceita as marcas de sussurro e de grito]
- **A A e a B** mudam mais de emoção de uma frase para a outra, por causa das
  marcas, mas de 15% a 25% das frases ainda sobem no fim. [medido]

**Minha escolha para o vídeo: a C** [minha escolha; quem decide é o ouvido do
usuário]. O gancho (`../2026-12-03-gancho-chatgpt/gancho-chatgpt.mp4`) foi
montado de novo com ela.

**O que muda com a voz mais devagar.** O gancho passou de 36,6 s para 42,7 s.
O vídeo ficou com 195 palavras por minuto e 24 cortes por minuto (o Custki tem
de 25 a 34). [medido] Para voltar a uns 37 s sem acelerar a voz, há 3 jeitos:
menos palavras, palavras mais curtas ou menos pausas. A montagem abre 6 pausas
no gancho, e o Custki quase não para. [proposta]

## 6. A gravação do usuário passada para a voz 3

Para testar um caminho para a voz final, passei a gravação do usuário pelo
Voice Changer da ElevenLabs (modelo eleven_multilingual_sts_v2), com a voz 3:
`producao/voz/referencia-usuario/expressividade-01-na-voz-3.mp3`. Custou 73
créditos, por 6,7 s de gravação.

| Medida | Gravação do usuário | A mesma, na voz 3 |
|---|---|---|
| Tom mediano | 200 Hz | 159 Hz (a voz 3 lendo texto: 158) |
| Faixa do tom | 12,8 semitons | 14,0 semitons |
| Fim da frase | −2,4 semitons | −2,6 semitons |
| Palavras esticadas, por minuto | 28,2 | 28,2 |
| Tempo de cada palavra | — | igual ao da gravação |

O Voice Changer troca o timbre, e a voz passa a ser a do Kromo. O jeito de
falar continua o do usuário: o tempo de cada palavra, as palavras esticadas e a
frase caindo no fim. [medido] Ou seja: se o usuário narrar, o vídeo pode sair
com a atuação dele e a voz do Kromo. O guia de narração explica os caminhos:
`producao/voz/guia-de-narracao.md`.

## 7. O que não dá para medir

- O timbre e a emoção: se a voz soa simpática, natural, engraçada. Isso é com
  o ouvido do usuário.
- Se a voz do Custki é de uma pessoa ou de computador (parte 2, item 8).

## 8. Como refazer

```
# 1. Gerar uma versão: escreva PASTA/pedido.json (veja os desta pasta)
python3 -I ferramentas/narrar.py PASTA               # só mostra o tamanho (não gasta)
python3 -I ferramentas/narrar.py PASTA --confirmar   # gera a voz (gasta créditos)

# 2. Preparar como no vídeo (pausas, ritmo e compressor do montagem.json do teste)
python3 -I ferramentas/voz_pronta.py producao/testes/2026-12-03-gancho-chatgpt PASTA SAIDA.wav

# 3. Medir (SAIDA.json sai do passo 2)
python3 -I ferramentas/medir_voz.py SAIDA.wav SAIDA.json

# 4. Montar a audição
python3 -I ferramentas/audicao_vozes.py producao/testes/2026-12-03-narrador-expressivo/audicao.json audicao-narrador.mp4
```

## 9. Custo

As 3 versões e o Voice Changer gastaram 1.205 créditos da ElevenLabs (394 +
394 + 344 + 73), conferidos no histórico da conta. No ciclo, foram usados
73.834 de 131.000; o ciclo recomeça em 11/12/2026. Nas 3 versões, os dois
modelos (v3 e v2) cobraram 0,44 crédito por caractere do texto; o Voice
Changer cobrou uns 11 créditos por segundo de gravação (cerca de 650 por
minuto). [observado]

## O que o usuário achou

Esperando: qual versão fica (HOJE, A, B ou C) e qual caminho para a voz final
(a voz do usuário, a voz do usuário trocada para a voz 3, ou a voz 3 lendo o
texto).
