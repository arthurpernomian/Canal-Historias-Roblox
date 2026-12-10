# Short S02: as imagens

Situação em 10/12/2026: a base e a narração foram aprovadas pelo usuário
("aprovados", 04/12/2026). Os prompts foram refeitos com duas regras novas:
- **No máximo 2 desenhos por folha** [usuário, 07/12/2026; só nos Shorts]: cada
  folha de 4 virou 2 folhas de 2 (lado a lado), sem diminuir o total de desenhos.
  Detalhes em `cerebro/shorts/identidade.md`.
- **Biblioteca fixa de cenários** [usuário, 10/12/2026]: as imagens não precisam
  mais ser todas só deste Short (a regra antiga, de 04/12/2026, era "Cada shorts
  vai precisa das próprias imagens"). O portão da escola vem do S04 e não se gera;
  a quadra e a sala de casa entram na biblioteca fixa para servir a outros Shorts.

Como gerar no ChatGPT:
- **Cenários e cenas:** peça a imagem **em pé (retrato)**.
- **Folhas e objetos:** fundo transparente (PNG).
- **Folhas e cenas do Kromo:** anexe `producao/avatar/oficial/folha-4-vistas.png`.
- **Os outros personagens:** depois que a primeira folha sair, anexe-a nas
  outras do mesmo personagem (está escrito em cada pedido).
- Mande tudo num zip. Toda imagem é conferida e, se vier errada, volta com o
  pedido de refazer. Depois de conferida, toda imagem passa pelo
  `ferramentas/ampliar.py` antes de montar.

São 29 imagens a gerar (5 cenários, 16 folhas de 2 desenhos, 4 objetos e 4 cenas); o
portão da escola (pedido 3) vem da biblioteca fixa. "Kromo-cachorro" é o corpo do Kromo com o Paçoca dentro (age como cachorro); "Paçoca-Kromo" é o corpo do Paçoca com o Kromo dentro (o cachorro com caras de gente).

## Cenários vazios (em pé)

### 1. O quintal, de noite

Salve como `imagens/c-quintal-noite.png`.

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

O quintal de uma casa, de noite, visto na altura dos olhos de uma criança, com uma casinha de cachorro vermelha de madeira à direita, um gramado, um varal, a janela do quarto acesa à esquerda e nuvens de chuva escuras com um clarão de raio ao longe. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 2. O quintal, de dia

Salve como `imagens/c-quintal.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

O quintal de uma casa, de dia, visto na altura dos olhos de uma criança, com a mesma casinha de cachorro vermelha de madeira, uma mangueira verde enrolada no chão, uma tigela de cachorro vazia, um portãozinho baixo de madeira para a rua e flores. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 3. O portão da escola: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-portao-manha.png` (o portão da escola de manhã).

### 4. A quadra da escola

Salve como `imagens/c-quadra.png`. Entra na biblioteca fixa dos Shorts: depois serve para outros Shorts.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A quadra de futebol do pátio de uma escola, visto na altura dos olhos de uma criança, com duas traves pequenas, linhas brancas pintadas no chão azul, uma arquibancada de blocos colorida de um lado e árvores ao fundo. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 5. A sala de ciências

Salve como `imagens/c-sala-ciencias.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Uma sala de aula de ciências, visto na altura dos olhos de uma criança, com carteiras de blocos em fileiras, uma lousa verde lisa e sem nada escrito, uma bancada com tubos de ensaio coloridos, um esqueleto de brinquedo sorridente num canto e um cartaz de planeta sem letras. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 6. A sala de casa

Salve como `imagens/c-sala-casa.png`. Entra na biblioteca fixa dos Shorts: depois serve para outros Shorts.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A sala de uma casa, visto na altura dos olhos de uma criança, com um sofá laranja grande no meio, uma mesinha de centro, um tapete redondo, uma TV desligada na parede e uma janela grande com a rua de dia. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Folhas de personagem (fundo transparente, 2 desenhos por folha)

### 7a. Paçoca: poses 1

Salve como `imagens/pacoca-poses-1.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: cachorro vira-lata caramelo de porte médio, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; uma orelha em pé e a outra caída, focinho marrom-escuro, mancha branca no peito, rabo enrolado para cima e coleira vermelha com uma plaquinha redonda dourada lisa, sem nada escrito.

1. À esquerda: dormindo enrolado, roncando, de olhos fechados.
2. À direita: sentado, todo molhado, com o pelo grudado e cara triste, pingando água.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 7b. Paçoca: poses 2

Salve como `imagens/pacoca-poses-2.png`. Anexe a folha 7a (use só o desenho da esquerda, o cachorro seco).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: cachorro vira-lata caramelo de porte médio, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; uma orelha em pé e a outra caída, focinho marrom-escuro, mancha branca no peito, rabo enrolado para cima e coleira vermelha com uma plaquinha redonda dourada lisa, sem nada escrito. Se houver uma imagem anexada, ele é exatamente o personagem dela.

1. À esquerda: correndo muito rápido, de orelhas para trás e língua de fora.
2. À direita: deitado de barriga para cima, exausto, de língua de fora.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores. O cachorro está seco, com o pelo fofo e sem nenhuma gota de água (refeito em 10/12/2026: a 1ª versão saiu molhada). Da imagem anexada, use só o desenho da esquerda (o cachorro dormindo) como referência.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 8a. Paçoca-Kromo: expressões de gente 1

Salve como `imagens/pacoca-expressoes-1.png`. Anexe a folha 7a (use só o desenho da esquerda, o cachorro seco).

```
Folha de expressões com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: cachorro vira-lata caramelo de porte médio, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; uma orelha em pé e a outra caída, focinho marrom-escuro, mancha branca no peito, rabo enrolado para cima e coleira vermelha com uma plaquinha redonda dourada lisa, sem nada escrito. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. À esquerda: surpreso como uma pessoa, com as sobrancelhas lá em cima e a boca aberta.
2. À direita: triste como uma pessoa, com um biquinho de choro.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores. O cachorro está seco, com o pelo fofo e sem nenhuma gota de água (refeito em 10/12/2026: a 1ª versão saiu molhada). Da imagem anexada, use só o desenho da esquerda (o cachorro dormindo) como referência.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 8b. Paçoca-Kromo: expressões de gente 2

Salve como `imagens/pacoca-expressoes-2.png`. Anexe a folha 7a (use só o desenho da esquerda, o cachorro seco).

```
Folha de expressões com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: cachorro vira-lata caramelo de porte médio, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; uma orelha em pé e a outra caída, focinho marrom-escuro, mancha branca no peito, rabo enrolado para cima e coleira vermelha com uma plaquinha redonda dourada lisa, sem nada escrito. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. À esquerda: mastigando ração, surpreso, como quem pensa "até que é boa".
2. À direita: piscando um olho, esperto, com um sorrisinho de lado.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores. O cachorro está seco, com o pelo fofo e sem nenhuma gota de água (refeito em 10/12/2026: a 1ª versão saiu molhada). Da imagem anexada, use só o desenho da esquerda (o cachorro dormindo) como referência.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## O Kromo (anexe `producao/avatar/oficial/folha-4-vistas.png` em todas)

### 9a. Kromo-cachorro: poses 1

Salve como `imagens/kromo-cachorro-1.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. Poses bem exageradas, cheias de movimento: à esquerda, de quatro no chão, latindo, com a língua de fora; à direita, correndo de quatro, feliz, com a língua balançando. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 9b. Kromo-cachorro: poses 2

Salve como `imagens/kromo-cachorro-2.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. Poses bem exageradas, cheias de movimento: à esquerda, pulando no ar atrás de uma bola, de braços para a frente e boca aberta; à direita, sentado no chão como um cachorro, coçando atrás da orelha com o pé. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 10a. Kromo-cachorro: poses 3

Salve como `imagens/kromo-cachorro-3.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. Poses bem exageradas, cheias de movimento: à esquerda, de quatro, com uma bola de futebol presa na boca, todo feliz; à direita, sentado na cadeira, de cabeça inclinada como um cachorro curioso. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 10b. Kromo-cachorro: poses 4

Salve como `imagens/kromo-cachorro-4.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. Poses bem exageradas, cheias de movimento: à esquerda, abanando o quadril como se tivesse rabo, de língua de fora; à direita, de pé, segurando uma bolinha de tênis na boca, com um sorriso nervoso. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 11a. Kromo: expressões 1

Salve como `imagens/kromo-expr-1.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 expressões do mesmo personagem, lado a lado, cada uma inteira na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com espaço entre elas e fundo transparente. Os 2 desenhos do mesmo tamanho. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: à esquerda, sonhador, olhando para cima, com o queixo apoiado na mão; à direita, bobo de cachorro, de língua de fora e olhos felizes. Sem texto, sem logotipo, sem marca-d'água.
```

### 11b. Kromo: expressões 2

Salve como `imagens/kromo-expr-2.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 expressões do mesmo personagem, lado a lado, cada uma inteira na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com espaço entre elas e fundo transparente. Os 2 desenhos do mesmo tamanho. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: à esquerda, aliviado, com a mão no peito e um sorriso; à direita, sorriso nervoso, mostrando todos os dentes. Sem texto, sem logotipo, sem marca-d'água.
```

## Os outros personagens (2 desenhos por folha)

### 12a. A professora de ciências: poses 1

Salve como `imagens/professora-1.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 35 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso preso num rabo de cavalo, óculos de proteção transparentes levantados na testa; pele marrom-clara; jaleco branco aberto por cima de uma blusa roxa, calça jeans; tênis verdes.

1. À esquerda: entregando folhas de prova lisas, sem nada escrito, com cara séria.
2. À direita: de pé, séria, de braços cruzados, olhando para baixo.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 12b. A professora de ciências: poses 2

Salve como `imagens/professora-2.png`. Anexe a folha 12a.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 35 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso preso num rabo de cavalo, óculos de proteção transparentes levantados na testa; pele marrom-clara; jaleco branco aberto por cima de uma blusa roxa, calça jeans; tênis verdes. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. À esquerda: aplaudindo, animada, de olhos brilhando.
2. À direita: surpresa, olhando a própria mão molhada, com um sorriso sem graça.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 13a. O gato do vizinho: poses 1

Salve como `imagens/gato-1.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: gato cinza bem gordo e redondo, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; listras cinza-escuras, bigodes compridos, olhos verdes meio fechados de quem se acha o dono da rua, e uma barriga branca.

1. À esquerda: dando um tapa com a pata para a frente, de cara brava.
2. À direita: lambendo a pata, de olhos fechados, satisfeito.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 13b. O gato do vizinho: poses 2

Salve como `imagens/gato-2.png`. Anexe a folha 13a.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: gato cinza bem gordo e redondo, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; listras cinza-escuras, bigodes compridos, olhos verdes meio fechados de quem se acha o dono da rua, e uma barriga branca. Se houver uma imagem anexada, ele é exatamente o personagem dela.

1. À esquerda: sentado, de nariz empinado, olhando de cima.
2. À direita: deitado, de lado, com um sorrisinho de vitória.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 14a. A crush: poses 1

Salve como `imagens/crush-1.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo ruivo liso com franja reta, preso com duas presilhas azuis; pele bege-rosada com sardas; camiseta azul-clara com um coração branco, saia xadrez vermelha; tênis brancos de cano alto.

1. À esquerda: de pé, com as duas mãos no rosto, encantada, achando fofo.
2. À direita: rindo, com a mão na boca.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 14b. A crush: poses 2

Salve como `imagens/crush-2.png`. Anexe a folha 14a.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo ruivo liso com franja reta, preso com duas presilhas azuis; pele bege-rosada com sardas; camiseta azul-clara com um coração branco, saia xadrez vermelha; tênis brancos de cano alto. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. À esquerda: acenando com a mão, de leve.
2. À direita: surpresa, de olhos arregalados.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Objetos (fundo transparente)

### 15. A prova

Salve como `imagens/prova.png`.

```
Uma folha de prova de escola, branca, com linhas cinzas lisas no lugar do texto e quadradinhos vazios, sozinho, visto de cima, reta, inteiro dentro da imagem, com margem em volta. Com uma mordida enorme num dos cantos, como de um cachorro. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 16. A tigela de ração

Salve como `imagens/tigela.png`.

```
Uma tigela de cachorro vermelha, cheia de ração marrom em bolinhas, sozinho, visto de lado, um pouco de cima, inteiro dentro da imagem, com margem em volta. Com algumas bolinhas caídas em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 17. A bolinha

Salve como `imagens/bolinha.png`.

```
Uma bolinha de tênis verde-limão, com a costura branca, sozinho, visto de frente, inteiro dentro da imagem, com margem em volta. Um pouco babada e brilhando. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 18. O cardápio

Salve como `imagens/cardapio.png`.

```
Um cardápio de restaurante dobrado em dois, vermelho, aberto, com a foto de uma lasanha fumegante numa das páginas e linhas cinzas lisas no lugar das letras, sozinho, visto de frente, inteiro dentro da imagem, com margem em volta. Sem nenhuma palavra. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Cenas completas (em pé)

### 19. Correndo atrás do carteiro

Salve como `imagens/cena-carteiro.png`. Anexe a folha 7a.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A rua na frente de uma casa, vista de lado. À direita, um carteiro de bicicleta fugindo, pedalando muito rápido, com a bolsa de cartas voando e cara de pânico: homem adulto, com cabeça e corpo de blocos e rosto 2D simples de desenho, pele marrom-escura, bigode, boné e uniforme azuis. À esquerda, correndo atrás dele, latindo, o cachorro: cachorro vira-lata caramelo de porte médio, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; uma orelha em pé e a outra caída, focinho marrom-escuro, mancha branca no peito, rabo enrolado para cima e coleira vermelha com uma plaquinha redonda dourada lisa, sem nada escrito. Poeira atrás dos dois.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 20. O herói do futebol

Salve como `imagens/cena-ombros.png`. Anexe a folha de 4 vistas do Kromo.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A quadra de futebol de uma escola. Um grupo de alunos comemora e levanta nos ombros o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi; ele está de língua de fora, feliz como um cachorro, com uma bola de futebol na boca. Os alunos: meninos e meninas de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (ninguém com pele amarela ou verde), roupas coloridas do dia a dia. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. O Kromo com a pele morena clara de sempre, nada verde no rosto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 21. A sala boquiaberta

Salve como `imagens/cena-sala-boquiaberta.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Uma sala de aula de ciências vista da lousa: todos os alunos sentados nas carteiras, boquiabertos, de olhos arregalados, olhando para a frente, alguns com o lápis caindo da mão. Meninos e meninas de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (ninguém com pele amarela ou verde), roupas coloridas do dia a dia. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. Sem o Kromo nesta cena: nenhum menino de moletom verde com capuz.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 22. Todo mundo jogando bolinhas

Salve como `imagens/cena-bolinhas.png`. Anexe a folha de 4 vistas do Kromo.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

O pátio de uma escola. Vários alunos, rindo, jogam bolinhas de tênis verdes para cima, e no meio, o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi, corre feliz atrás delas, sem perceber que está agindo como cachorro. Os alunos: meninos e meninas de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (ninguém com pele amarela ou verde). Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. O Kromo com a pele morena clara de sempre, nada verde no rosto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```
