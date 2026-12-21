# Lore Maxing e Its Guest contra os nossos S09 e S10 (18/12/2026)

Pedido do usuário (18/12/2026): "Os nossos vídeos não foram muito bem. Eu acho que vou testar melhorar nossa identidade de
conteudo." Depois: "Analise os vídeos que eu te mandei com o passo a passo de analise que temos aqui e me fale o que está
diferente das nossas produçoes atuais". O Leviathan é do **lore maxing**; o Whirlpool, do **its guest** [usuário].

Mesmo método da `analises/07-quadro-a-quadro/` (lido direto do Drive, sem copiar; `medir.sh`): todos os quadros
(`ferramentas/quadro_a_quadro.py`), áudio em faixas e fala com tempo (`ferramentas/audio_faixas.py`), resumo
(`ferramentas/resumo_referencias.py` → `RESUMO.md`) e folhas de 1 quadro por segundo para olhar.

| id | Vídeo | Observação |
|---|---|---|
| l1 | The Leviathan (lore maxing), 157 s, 1080x1920, 30 qps | completo |
| g1 | Whirlpool (its guest), 141 s, 1080x1920, 60 qps | completo desde 18/12, 16h41 (`medir-g1.sh`); a 1ª medida, de um `.part` sem som, só tinha 42 s |
| k09 | nosso S09 final, 128 s, 60 qps | |
| k10 | nosso S10 final, 125,6 s, 30 qps | |

Marcas: **[medido]**, **[observado]** (nas folhas), **[inferido]**.

## Números [medido]

| | lore maxing (l1) | its guest (g1) | S09 (k09) | S10 (k10) |
|---|---|---|---|---|
| Cortes por minuto | 25 | **15** | **52** | 41 |
| Plano mediano | 1,85 s | **3,5 s** | 1,07 s | 1,13 s |
| Câmera de lado (pan, % da tela por s) | **8** | 14 | **52** | 37 |
| Movimento dentro da cena | 0,13 | 0,17 | **0,04** | 0,11 |
| Nitidez | **1.156** | 958 | **511** | 560 |
| Saturação | 0,43 | 0,57 | 0,50 | 0,31 |
| Quadros escuros | 8% | 8,5% | 1% | 3% |
| Área da legenda | 0,8% | 1,6% | 1,1% | 1,1% |
| Palavras por minuto | 186 (inglês) | 270 (inglês) | 238 | 232 |
| Voz acima do resto (dB) | **6,6** | **3,4** | **18,4** | 17,8 |
| Eventos sonoros por minuto | 149 | 168 | 141 | 98 |
| Volume final | −12,2 LUFS | −11,1 LUFS | −11,3 | −11,4 |

## O que está diferente

### Conteúdo (roteiro) [observado na fala e nas folhas]

1. **A 1ª frase é a regra do mundo.** O lore maxing abre com uma lei do lugar em uma frase ("o seu bicho do mar decide a
   sua posição para sempre") e o its guest, com a vida num mar que gira em círculos. Os nossos abrem com um fato que
   aconteceu com o Kromo ("fui sequestrado na aula").
2. **O mundo inteiro é a ideia (lore).** Ovo aos 13 anos, castas por bicho, festa a cada 100 anos, música antiga do povo. A
   graça é descobrir as regras. Nos nossos, o mundo é a escola ou a cidade de sempre, com um mistério.
3. **Uma regra escondida que vira a virada.** "Ele só cresce do tamanho da água em que está" é plantado (xícara, balde,
   banheira) e pago no final. É o mesmo truque três vezes, cada vez maior.
4. **Azarão que vence, final fechado e com assombro.** Ele é o último da fila, ganha a coroa e fecha com uma imagem enorme
   ("o mar é bem maior que isso"). O S10 termina em "parte 2", sem resolver.
5. **Tom de fábula e conforto, não de susto.** Humor seco de família ("o pai ficou cheirando mal", "ninguém me
   perguntou"). Nada de sequestro, choro ou ameaça.
6. **Narração mais calma:** frases curtas, com pausas. Não dá para comparar direto as palavras por minuto, porque é inglês
   contra português.

### Visual [observado + medido]

1. **Mundo realista e enorme, boneco do Roblox simples.** Céu, mar, tijolo e madeira de foto. O monstro e os bichos são
   quase realistas, muito maiores que as pessoas (vista de cima da ilha, ondas de verdade). Os nossos são mundos de
   brinquedo (nuvem de algodão-doce, cenário liso).
2. **Rostos do Roblox clássicos,** de traço fino (o decalque padrão), e cabelo de malha comum do catálogo. Os nossos têm
   contorno preto grosso, olhos de anime e boca grande.
3. **Imagem nítida.** A nitidez deles é o dobro da nossa (1.156 contra 511 a 560). O nosso desfoque de fundo, o borrão de
   movimento e as viradas de chicote deixam tudo mais mole.
4. **Câmera calma.** Panorâmica de 8% da tela por segundo, contra 37 a 52% nos nossos. O its guest corta pouco: plano
   mediano de 3,5 s (até 9 s), com câmera de drone indo e voltando sobre o mar. Nós cortamos 2 vezes mais que o lore
   maxing e 3 vezes mais que o its guest.
5. **Muita gente e muito movimento dentro da cena:** multidão na arquibancada e centenas de bonecos boiando. No S09, quase
   nada se mexe no quadro (0,04); a sensação de movimento vem só da câmera.
6. **Sem grafismos por cima.** Placar, contador e nome de lugar estão dentro do mundo (placa "CROWN DAY", contador de
   anos de madeira). Os nossos usam contador na tela, palavras grandes ("POF!", "TUMMM...") e linhas de impacto.
7. **Legenda.** No lore maxing: minúscula com maiúscula normal, itálico, 1 a 3 palavras, pequena, palavra-chave em
   vermelho ou azul. No its guest: uma palavra por vez, branca, sem cor. Os nossos: maiúscula, maior, quatro cores.
8. **Luz de dia natural** (sol, sombra dura, pôr do sol e noite azul), com cor menos saturada no lore maxing (0,43). O
   S09 é bem colorido (0,50); o S10 ficou pálido (0,31).

### Som [medido]

1. **A voz fica só 6,6 dB acima do resto no lore maxing; nos nossos, 18 dB** (o padrão B pediu voz alta). O fundo deles
   é música cheia e ambiente (mar, multidão); o nosso fundo quase some.
2. No its guest, a voz fica só 3,4 dB acima do resto. Volume final parecido nos quatro (−11 a −12).

## A Bíblia preenchida (18/12/2026)

O roteiro e o som dos dois, passo a passo pela Bíblia de produção, e a identidade nova em teste (**Kromo Lore**):
`cerebro/biblia/kromo-lore.md`. A descoberta principal: os dois usam o mesmo molde de roteiro em 8 passos, e o
fundo (música e ambiente) fica a só 3 a 7 dB da voz.

## Ferramentas para recriar

- **Blender** (já usado): Ocean Modifier para o mar de verdade; Geometry Nodes para multidões e centenas de bonecos
  boiando; câmera mais lenta e planos longos; menos desfoque de fundo e de movimento.
- **Poly Haven** (grátis): céus HDRI de dia, de pôr do sol e de noite; texturas de madeira, tijolo, pedra e areia.
- **Sketchfab** (só modelos grátis e de licença livre, com o crédito): bichos e monstros detalhados, barcos, casas,
  cidade de ilha.
- **Roblox Studio** (só itens grátis, sem Robux): rostos clássicos e cabelos do catálogo, se o usuário quiser esse
  visual de avatar.
- **ElevenLabs:** a voz Killua, com o texto em frases curtas e pausas.
- **`ferramentas/mixar_som.py`:** música e ambiente mais altos (voz uns 7 dB acima, em vez de 18).
