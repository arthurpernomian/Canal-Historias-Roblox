# Teste de 20 segundos (B')

Pedido do usuário em 02/12/2026: "Me mande um vídeo teste de 20 segundos com o
que já está pronto". Feito em 03/12/2026. É só um teste: nunca publicar.

- **Vídeo:** `teste-20s.mp4` (23,6 s, 1920×1080, 30 quadros por segundo).
- **Trecho:** as 9 primeiras linhas do bloco "1:55 · O narrador com defeito",
  da parte 1 do roteiro do vídeo 01 (`roteiros/01-zero-vira-zumbi/roteiro.md`),
  de "Ah, eu sou o Kromo" até "até a merendeira". Escolhi esse trecho porque ele
  só precisa do Kromo normal. O gancho precisa do Kromo zumbi, da Duda e da
  diretora, que ainda não existem.

## O que tem nesta pasta

- `montagem.json`: o plano da montagem. Para cada corte: o cenário, a peça do
  Kromo, o zoom e as inserções. E também a voz, a legenda e a música.
- `narracao/`: a narração gerada na ElevenLabs (`narracao-bruta.mp3`), o tempo de
  cada letra (`alinhamento.json`) e o pedido enviado (`pedido.json`).
- `imagens/`: os 9 cenários feitos no OpenArt (também estão na pasta
  "Canal-Historia-Roblox" de lá).
- Para montar de novo:
  `python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-teste-20s`.
  A música é baixada sozinha e não fica no repositório.

## Como foi feito

| Parte | Como | Situação |
|---|---|---|
| Voz | "Cicero", da biblioteca de vozes da ElevenLabs, modelo eleven_multilingual_v2, velocidade 1,1. As pausas foram cortadas para no máximo 0,12 s e o ritmo ajustado para 230 palavras por minuto. | provisória: a voz é o usuário que escolhe |
| Cenários | 9 imagens do GPT Image 2.5 Sunburst (OpenArt), 16:9, uma por corte. A do zumbi sozinho foi feita a partir da imagem da roda, para ser o mesmo zumbi. | provisórios |
| Kromo | as peças oficiais (`ferramentas/avatar_pecas.py`) coladas por cima, com sombra no chão; na sala do som, escurecido para combinar com a luz e escondido atrás da mesa | |
| Inserções | ranking da sala, "NO DIA SEGUINTE" e o relógio marcando 9 horas, desenhados pelo script | |
| Legenda | uma palavra por vez, no centro embaixo, branca com contorno preto; KROMO, UM E MEIO, NOME e ALTO-FALANTE em vermelho | as maiúsculas foram escolha minha |
| Música | "Monkeys Spinning Monkeys", de Kevin MacLeod (incompetech.com), licença CC BY 4.0 (se for publicada, o crédito vai na descrição). Os graves foram tirados, como no Custki. Para 2 s depois de "um e meio", conforme o roteiro. | provisória: a origem da música é o usuário que decide |
| Efeito | chiado de alto-falante feito pelo script; a fala do anúncio sai com som de alto-falante de corredor | |

## Medidas, comparadas com o C do Custki

| Medida | Teste | Custki |
|---|---|---|
| Palavras por minuto | 230 | 237 |
| Cortes por minuto | 23 | 23 (25 nos 2 primeiros minutos) |
| Tempo de cada imagem | de 1,1 a 4,5 s | mediana de 2,3 s |
| Música abaixo da voz | 15,5 dB | cerca de 16 dB |
| Volume | −13,9 LUFS | −14,2 LUFS |
| Pausa mais longa | 0,12 s | nenhuma maior que 0,5 s |

## Custos

- OpenArt: 92 créditos (8 imagens a 10 e 1 a 12). Saldo depois: 664.
- ElevenLabs: 444 caracteres de narração (cerca de 444 créditos). A voz Cicero
  foi adicionada à conta e ocupa uma vaga de voz (dá para tirar).
- OpenAI: nada. Tentei usar a API para transcrever o teste e conferir a
  narração, mas a conta está sem créditos.

## O que o teste mostrou

1. **Voz:** a Cicero tem tom médio de 151 Hz e soa como um jovem adulto. A voz do
   Custki tem 176 Hz, de adolescente. Para o Kromo, que tem 11 anos, vale testar
   vozes mais agudas. [o tom é medido; a impressão é deduzida]
2. **Custo das imagens:** uma imagem nova por corte, como aqui, custaria uns
   5.750 créditos num vídeo de 25 minutos (cerca de 575 cortes). O saldo atual
   dá para uns 66 cortes. Nos vídeos de verdade, cada cenário precisa servir para
   vários cortes (com o Kromo e o zoom por cima), ou as imagens precisam vir de
   outro lugar. [conta feita com os preços de 03/12/2026]
3. **Movimento:** o Kromo fica parado em cada corte (uma pose por imagem). No
   Custki os personagens andam e gesticulam [observado no C]; aqui isso ainda não
   existe.
4. **Não ouvi o resultado:** daqui não dá para ouvir. A pronúncia, a energia da
   voz e o volume da música precisam ser conferidos por uma pessoa.
