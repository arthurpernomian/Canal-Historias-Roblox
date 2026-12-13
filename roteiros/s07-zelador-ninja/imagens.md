# Short S07: as imagens

Situação em 13/12/2026: base, narração e prompts feitos por mim, sem pedir aprovação (regra do
usuário de 11/12/2026); ao usuário vão só os pedidos (o zip). Os prompts seguem as regras dos
Shorts:
- **No máximo 2 desenhos por folha** [usuário, 07/12/2026], lado a lado (esquerda e
  direita), fundo transparente (`cerebro/shorts/identidade.md`).
- **Biblioteca fixa de cenários** [usuário, 10/12/2026]: os cenários comuns não se geram de
  novo (`cerebro/shorts/biblioteca-fixa.md`); a meta é de 12 a 15 imagens novas por Short.
- **Cabelo e pele:** toda cena e toda folha com mulher repetem a frase do cabelo liso e da
  pele; nas imagens com o Kromo, "o Kromo com a pele morena clara de sempre, nada verde no
  rosto".
- **Nada de arma:** o duelo é esfregão contra concha de sopa; ninguém se machuca.

Como gerar no ChatGPT:
- **Cenas completas:** peça a imagem **em pé (retrato)**.
- **Folhas e objetos:** fundo transparente (PNG).
- **Folhas e cena do Kromo:** anexe `producao/avatar/oficial/folha-4-vistas.png`.
- **O Seu Gervásio** é o zelador do S04: anexe `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`
  em todos os pedidos dele.
- **A Dona Neide:** depois que a 1ª folha sair, anexe-a na 2ª e na cena do duelo (está escrito
  em cada pedido).
- Mande tudo num zip (número do pedido e ordem de anexar no nome). Toda imagem é conferida e,
  se vier errada, volta com o pedido de refazer. Depois de conferida, toda imagem passa pelo
  `ferramentas/ampliar.py` antes de montar.
- Nenhuma imagem leva texto: o contador dos dias e a "aposta perdida" entram na edição.

**São 12 imagens novas** [minha escolha, dentro da meta]: 2 cenas completas, 8 folhas de 2
desenhos e 2 imagens de objetos (2 por imagem). Nenhum cenário novo.

**Vêm da biblioteca fixa (não gerar):** o pátio, o corredor, a sala de aula, o quarto do Kromo,
o portão da escola e a cantina (pedidos 1 a 6).

**Vêm de outros Shorts (não gerar)** [minha escolha]:
- o **Seu Gervásio** normal, do S04: `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`
  (girando as chaves no dedo, 0:09; andando, saindo, 0:12) e `gervasio-expr.png` (de reserva);
- o **Juca**, do S01: `roteiros/s01-diretora-apaixonada/imagens/juca-poses-1.png` (olhos
  apertados, 0:29; joinha virado para o lado errado, 1:54) e `juca-poses-2.png` (contente,
  0:32);
- **a turma**, do S01: `roteiros/s01-diretora-apaixonada/imagens/alunos.png` (rindo e
  apontando, 0:27; virando a cabeça, 0:40; a cantina lotada, 1:31).

**O Kromo vem das imagens oficiais** (`producao/avatar/oficial/`) em tudo o que já existe:
- caído com os cadarços amarrados (0:49): `pose-09-caido.png`;
- pensando na saída (1:56): `pose-08-pensando.png`;
- assustado, de luz acesa (0:58): em `expressoes-feliz-rindo-assustado-envergonhado.png`;
- confiante (1:22) e pensativo (1:35): em `expressoes-apaixonado-piscando-pensativo-confiante.png`.

Só ganham folhas novas as poses que não existem (pedidos 8 a 10): jogando o aviãozinho,
filmando escondido, pisando de lama, derrubando as bandejas, coberto de comida e de luvas na
frente das bandejas brilhando.

**Ficou de fora para caber na meta** [minha escolha]: o bebedouro (0:45 é o Kromo filmando,
sem cenário novo); a salinha do zelador (a foto aparece de perto, pedido 16); a Dona Neide
pegando a concha (está na cena do duelo, pedido 18).

## Cenários (biblioteca fixa: não gerar)

### 1. O pátio: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-patio.png` (varre o pátio, 0:03).

### 2. O corredor: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png` (a lâmpada, 0:06; indo embora, 0:12; as pegadas de lama, 0:53).

### 3. A sala de aula: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png` (a turma não acredita, 0:27).

### 4. O quarto do Kromo: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-quarto-porta.png` (de luz acesa, 0:58).

### 5. O portão da escola: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-portao-manha.png` (a Dona Neide chega, 1:01; a saída, 1:56 e 2:03).

### 6. A cantina: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-cantina.png` (a bandeja no pé, 1:03; a sexta, 1:31; as bandejas, 2:06).

## A 1ª cena (em pé)

### 7. O zelador ninja (a 1ª imagem do Short, a mais clara)

Salve como `imagens/cena-ninja.png`. Anexe 1) `producao/avatar/oficial/folha-4-vistas.png` e 2) `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

O corredor de uma escola, em pé (retrato), visto na altura dos olhos de uma criança, bem claro e iluminado, com janelas de sol, armários coloridos de blocos dos dois lados e o chão encerado brilhando como espelho. No meio da largura, com a cabeça no terço de cima, o zelador da escola, exatamente o homem da segunda imagem anexada: homem de uns 60 anos, baixinho e redondo, cabelo grisalho ralo e bigode grosso grisalho, pele bege-rosada, macacão azul de zelador, um chaveiro enorme de argola na cintura e botinas marrons; ele está equilibrado num pé só em cima da ponta do cabo de um esfregão em pé, numa pose de ninja, de braços abertos e uma perna dobrada, calmo, de olhos fechados, com uma faixa preta de ninja amarrada na testa e as pontas da faixa voando. Na beirada da esquerda, escondido atrás de um armário, só com a cabeça e uma mão para fora, o Kromo, exatamente o menino da primeira imagem anexada, espiando de olhos arregalados e boca aberta de espanto. O Kromo com a pele morena clara de sempre, a mesma da imagem de referência, nada verde no rosto; ele é gente, e não zumbi. Tons de pele de gente de verdade, nenhuma pele verde ou amarela. Nada importante na beirada da direita nem no quinto de baixo da imagem. Sem placas, sem números e sem nada escrito nos armários.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## O Kromo (anexe `producao/avatar/oficial/folha-4-vistas.png` em todas)

### 8. Kromo: o aviãozinho e filmando escondido

Salve como `imagens/kromo-poses-1.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. Poses bem exageradas, cheias de movimento: à esquerda, de lado, virado para a direita, jogando com força um aviãozinho de papel branco liso, sem nada escrito, com o braço esticado para a frente e a língua para fora, com cara de travesso; à direita, agachado, de lado, virado para a esquerda, meio escondido, segurando um celular deitado com as duas mãos na frente do rosto, filmando, com um olho fechado e o outro bem aberto, concentrado. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 9. Kromo: as pegadas de lama e as bandejas caindo

Salve como `imagens/kromo-poses-2.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. Poses bem exageradas, cheias de movimento: à esquerda, andando na ponta dos pés, de lado, virado para a direita, com um sorriso travesso, de propósito, com os tênis brancos sujos de lama marrom e três pegadas de lama atrás dele, no chão; à direita, de frente, de braços abertos e boca aberta, como quem diz "ops", derrubando de propósito uma pilha alta de bandejas de cantina cinza que voam para todo lado, com purê amarelo, macarrão e gelatina vermelha voando pelo ar em volta dele. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 10. Kromo: coberto de comida e as bandejas brilhando

Salve como `imagens/kromo-poses-3.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. Poses bem exageradas: à esquerda, de frente, todo sujo de comida de cantina, com purê amarelo no capuz, macarrão pendurado nas orelhas do capuz e um cubo de gelatina vermelha em cima da cabeça, com um sorriso amarelo sem graça e fazendo joinha; à direita, de pé, de lado, virado para a direita, com luvas amarelas de lavar louça e uma esponja na mão, de boca aberta e olhos arregalados de surpresa, ao lado de uma pilha alta de bandejas de cantina cinza, todas limpas e brilhando, com brilhinhos em volta. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

## O Seu Gervásio, o zelador ninja (anexe `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png` em todas)

### 11. O Seu Gervásio: varrendo e o pulo da lâmpada

Salve como `imagens/gervasio-ninja-1.png`. Anexe `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulto (um pouco mais alto que as crianças), baixinho e redondo; cabelo grisalho ralo e bigode grosso grisalho; pele bege-rosada; macacão azul de zelador, um chaveiro enorme de argola na cintura, cheio de chaves, e botinas marrons. Se houver uma imagem anexada, ele é exatamente o personagem dela. Ele é um ninja aposentado escondido: rápido como um raio, mas sempre calmo, nunca bravo.

1. À esquerda: varrendo o chão rápido como um raio, com uma vassoura de blocos, o corpo inclinado para a frente, com linhas de velocidade e várias cópias borradas dele atrás, como um vulto, e uma nuvenzinha de poeira saindo; o rosto calmo, de olhos fechados.
2. À direita: no ar, num pulo altíssimo, de pernas dobradas como um ninja, segurando uma lâmpada nova com a ponta dos dedos de uma mão esticada para cima, com um sorrisinho tranquilo.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 12. O Seu Gervásio: o aviãozinho e o esfregão caindo

Salve como `imagens/gervasio-ninja-2.png`. Anexe `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulto (um pouco mais alto que as crianças), baixinho e redondo; cabelo grisalho ralo e bigode grosso grisalho; pele bege-rosada; macacão azul de zelador, um chaveiro enorme de argola na cintura, cheio de chaves, e botinas marrons. Se houver uma imagem anexada, ele é exatamente o personagem dela. Ele é um ninja aposentado escondido: rápido como um raio, mas sempre calmo, nunca bravo.

1. À esquerda: de costas para quem olha, com a cabeça virada um pouco de lado e os olhos fechados, pegando no ar, atrás das costas, sem olhar, um aviãozinho de papel branco liso com dois dedos, tranquilo, segurando um esfregão na outra mão.
2. À direita: de frente, de boca aberta e olhos arregalados de espanto, o bigode arrepiado, com as mãos abertas no ar e um esfregão caindo no chão na frente dele, como quem viu um fantasma do passado.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 13. O Seu Gervásio: a piscadinha e a foto

Salve como `imagens/gervasio-ninja-3.png`. Anexe `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulto (um pouco mais alto que as crianças), baixinho e redondo; cabelo grisalho ralo e bigode grosso grisalho; pele bege-rosada; macacão azul de zelador, um chaveiro enorme de argola na cintura, cheio de chaves, e botinas marrons. Se houver uma imagem anexada, ele é exatamente o personagem dela. Ele é um ninja aposentado escondido: rápido como um raio, mas sempre calmo, nunca bravo.

1. À esquerda: de pé, de frente, piscando um olho, com um sorrisinho de lado por baixo do bigode e o dedo indicador em cima dos lábios, como quem diz "é segredo", apoiado num esfregão.
2. À direita: sentado num banquinho de blocos, de frente, com os ombros caídos e um sorriso triste e saudoso, olhando para um porta-retrato de madeira que segura com as duas mãos (a foto virada para ele, não aparece).

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## A Dona Neide, a merendeira ninja (2 desenhos por folha)

### 14. A Dona Neide: a chegada e a bandeja no pé

Salve como `imagens/neide-poses-1.png`. Não anexe nada: é a referência dela.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher de uns 60 anos, alta e magra, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta; cabelo grisalho liso preso num coque liso e alto; pele marrom-clara; olhar calmo e sério de quem já sabe tudo; touca branca de merendeira, avental branco comprido por cima de um vestido lilás e sapatos brancos; uma concha de sopa grande na mão. O cabelo é liso, nada cacheado, crespo ou armado. Ela é uma ninja aposentada, elegante e misteriosa, mas simpática, nunca malvada.

1. À esquerda: de pé, de frente, parada, de braços cruzados, com a concha de sopa numa das mãos, uma sobrancelha levantada e um sorrisinho de lado, como uma rival que reencontrou um velho conhecido.
2. À direita: de pé numa perna só, com a outra perna esticada para o lado, equilibrando na ponta do sapato uma bandeja de cantina cinza que acabou de pegar no ar, sem olhar para ela, de olhos fechados e cara tranquila, com a concha na mão.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 15. A Dona Neide: o escorregão e a reverência

Salve como `imagens/neide-poses-2.png`. Anexe a folha 14.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher de uns 60 anos, alta e magra, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta; cabelo grisalho liso preso num coque liso e alto; pele marrom-clara; olhar calmo e sério de quem já sabe tudo; touca branca de merendeira, avental branco comprido por cima de um vestido lilás e sapatos brancos; uma concha de sopa grande na mão. O cabelo é liso, nada cacheado, crespo ou armado. Ela é uma ninja aposentada, elegante e misteriosa, mas simpática, nunca malvada. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. À esquerda: escorregando de um jeito engraçado de desenho, com os dois pés para o alto, o corpo no ar quase deitado, os braços abertos, a touca voando e a concha escapando da mão, de olhos arregalados e boca aberta de surpresa; uma gotinha de água brilhando embaixo dos sapatos, como num chão encerado.
2. À direita: de pé, de frente, fazendo uma reverência educada, com o corpo inclinado para a frente, uma mão no peito e a concha na outra mão, sorrindo de olhos fechados, como quem perdeu com elegância.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Objetos (fundo transparente, 2 por imagem)

### 16. A foto do ninja e a mochila no mastro

Salve como `imagens/objetos-foto-mastro.png`.

```
Dois objetos lado a lado, cada um sozinho e inteiro na sua metade da imagem (esquerda e direita), com margem em volta. À esquerda: um porta-retrato de madeira, visto de frente, com uma foto antiga em tons de sépia: dentro dela, um ninja de roupa preta e máscara preta que cobre a cabeça toda menos os olhos, em pose de luta, baixinho e redondo, com um bigodão grosso e grisalho aparecendo engraçado para fora da máscara; sem nada escrito na foto nem na moldura. À direita: a ponta de cima de um mastro de bandeira branco, alto e fino, sem bandeira nenhuma, com uma mochila verde-limão de alças verde-escuras pendurada lá no alto pela alça, balançando. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 17. O celular com o borrão e o aviãozinho

Salve como `imagens/objetos-celular-aviao.png`.

```
Dois objetos lado a lado, cada um sozinho e inteiro na sua metade da imagem (esquerda e direita), com margem em volta. À esquerda: um celular de capinha verde-limão, deitado na horizontal, visto de frente, com a tela mostrando só um corredor de escola vazio e, no meio, um borrão azul comprido de movimento, como alguém que passou rápido demais para a câmera; sem nenhum botão, ícone, número ou letra na tela. À direita: um aviãozinho de papel branco liso, sem nada escrito, voando de lado, virado para a direita, com duas linhas de vento atrás dele. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## A cena do duelo (em pé)

### 18. O duelo escondido na cantina

Salve como `imagens/cena-duelo.png`. Anexe 1) `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png` e 2) a folha 14.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A cantina de uma escola na hora do recreio, em pé (retrato), vista na altura dos olhos de uma criança, clara, com janelas de sol, mesas e bancos verdes de blocos e o chão encerado brilhando. No meio da largura, com as cabeças no terço de cima, frente a frente e de lado, em posição de luta de ninja, com os joelhos dobrados: à esquerda, o zelador, exatamente o homem da primeira imagem anexada (homem de uns 60 anos, baixinho e redondo, cabelo grisalho ralo e bigode grosso grisalho, pele bege-rosada, macacão azul de zelador, chaveiro na cintura e botinas marrons), com uma faixa preta de ninja amarrada na testa, segurando um esfregão como um bastão; à direita, a merendeira, exatamente a mulher da segunda imagem anexada (mulher de uns 60 anos, alta e magra, cabelo grisalho liso num coque liso e alto, pele marrom-clara, touca branca, avental branco por cima de um vestido lilás), segurando uma concha de sopa grande na frente do corpo, em guarda, como num duelo de brincadeira; os dois sorrindo de lado, sérios e divertidos ao mesmo tempo, com folhas de guardanapo voando em volta. Atrás deles, sentados nas mesas, muitos alunos de uns 11 anos, todos virados de costas para o duelo, olhando para o lado esquerdo da imagem, de boca aberta, sem ver nada do que acontece atrás deles. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. Nada importante na beirada da direita nem no quinto de baixo da imagem. Sem placas, sem números e sem nada escrito nas paredes.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```
