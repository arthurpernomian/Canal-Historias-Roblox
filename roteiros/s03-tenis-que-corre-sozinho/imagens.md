# Short S03: as imagens

Situação em 10/12/2026: a base e a narração foram aprovadas pelo usuário
("aprovados", 04/12/2026). Os prompts foram refeitos com duas regras novas:
- **No máximo 2 desenhos por folha** [usuário, 07/12/2026, só nos Shorts]: cada
  folha de 4 virou 2 folhas de 2, lado a lado; o total de desenhos não diminuiu.
- **Biblioteca fixa dos Shorts** [usuário, 10/12/2026: "sim";
  `cerebro/shorts/biblioteca-fixa.md`]: as imagens não precisam mais ser todas
  só deste Short. Os cenários comuns (o portão da escola, o quarto do Kromo e a
  sala de casa) vêm de outros Shorts e **não se geram de novo**; a seção deles
  diz qual arquivo usar.

Como gerar no ChatGPT:
- **Cenários e cenas:** peça a imagem **em pé (retrato)**.
- **Folhas e objetos:** fundo transparente (PNG).
- **Folhas e cenas do Kromo:** anexe `producao/avatar/oficial/folha-4-vistas.png`.
- **Os outros personagens:** depois que a primeira folha sair, anexe-a nas
  outras do mesmo personagem (a seção de cada folha diz o que anexar).
- Mande tudo num zip. Toda imagem é conferida e, se vier errada, volta com o
  pedido de refazer. Depois de conferida, toda imagem passa pelo
  `ferramentas/ampliar.py` antes de montar.

São **26 imagens para gerar** (6 cenários, 8 folhas do Kromo, 4 folhas dos
outros personagens, 4 objetos e 4 cenas), mais 3 cenários da biblioteca fixa.
O tênis dourado é o do vô: o Kromo usa ele só neste Short.

## Cenários vazios (em pé)

### 1. A rua de manhã

Salve como `imagens/c-rua.png`.

```
Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol.

Uma rua comprida de cidade, de manhã, vista do meio da calçada, visto na altura dos olhos de uma criança, com prédios coloridos de blocos dos dois lados, postes, árvores e a rua seguindo reta até longe. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 2. A feira

Salve como `imagens/c-feira.png`.

```
Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol.

Uma feira de rua, visto na altura dos olhos de uma criança, com barracas de lona listrada dos dois lados, cheias de frutas coloridas (melancias, laranjas, bananas), caixotes de madeira e um corredor livre no meio. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 3. O portão da escola

Não gerar: usa o cenário da biblioteca fixa
`roteiros/s04-preso-no-armario/imagens/c-portao-manha.png` (o portão de grade
azul aberto da escola, de manhã). Entra em: 0:33 (a chegada, contador "07:52")
e 1:02 (saindo pelo portão). A cena 22 (o porteiro) continua sendo gerada.
### 4. A pista da gincana

Salve como `imagens/c-pista.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A pista de corrida da gincana de uma escola, visto na altura dos olhos de uma criança, com raias vermelhas, uma faixa de chegada pendurada, sem letras, bandeirinhas coloridas e uma arquibancada ao fundo. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 5. A praia

Salve como `imagens/c-praia.png`.

```
Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol.

Uma praia, visto na altura dos olhos de uma criança, com areia clara, guarda-sóis coloridos, ondas azuis, coqueiros de blocos e um quiosque ao fundo. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 6. O rio

Salve como `imagens/c-rio.png`.

```
Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol.

A margem de um rio largo, visto na altura dos olhos de uma criança, com água azul brilhando, pedras, juncos e mata verde do outro lado. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 7. O campo de futebol

Salve como `imagens/c-campo.png`.

```
Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol.

Um campo de futebol de bairro, visto na altura dos olhos de uma criança, com gramado verde, uma trave com rede branca bem de frente e um alambrado com torcida de bandeirinhas coloridas sem letras ao fundo. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 8. A sala de casa

Não gerar: usa o cenário da biblioteca fixa
`roteiros/s02-troquei-com-o-cachorro/imagens/c-sala-casa.png` (a sala de casa
com o sofá laranja, a mesinha de centro e a janela grande, gerada no S02; entra
na biblioteca fixa). Entra em: 1:46 a 1:52 (a janela, o sofá e o vô de
xícara). Ela não tem poltrona: o vô fica sentado no sofá (as folhas 14a e 14b
já pedem o sofá laranja). A xícara está na mão do vô, e o Kromo entra pela
janela como recorte. O S02 precisa ser gerado antes.
### 9. O quarto do Kromo

Não gerar: usa o cenário da biblioteca fixa
`roteiros/s04-preso-no-armario/imagens/c-quarto-porta.png` (o quarto do Kromo:
cama verde, porta branca, estante de brinquedos). Entra em: 0:18 (acordando de
susto) e 2:04 (a caixa vazia). A caixa de sapato aberta e vazia, que o prompt
antigo punha no chão do quarto, entra como recorte: é o objeto 17
(`imagens/caixa.png`). Nesse cenário a porta está de cabeça para baixo (a
trolagem do S04): enquadre o lado da cama.
## O Kromo (anexe `producao/avatar/oficial/folha-4-vistas.png`)

### 10a. Kromo: arrastado pelo tênis 1

Salve como `imagens/kromo-arrastado-1.png`. Anexe 1) `producao/avatar/oficial/folha-4-vistas.png` e 2) `imagens/tenis.png` (o tênis dourado).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Poses bem exageradas, cheias de movimento: à esquerda, deitado no ar, de barriga para baixo, sendo puxado pelos pés, com os braços e o capuz voando para trás; à direita, agarrado com as duas mãos num poste, com as pernas esticadas para a frente, puxadas pelos tênis. Nos pés, em vez dos tênis brancos de sempre, os tênis dourados brilhantes da segunda imagem anexada; todo o resto do personagem continua igual (refeito em 10/12/2026: a 1ª versão saiu com os tênis brancos). Não mude mais nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 10b. Kromo: arrastado pelo tênis 2

Salve como `imagens/kromo-arrastado-2.png`. Anexe 1) `producao/avatar/oficial/folha-4-vistas.png` e 2) `imagens/tenis.png` (o tênis dourado).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Poses bem exageradas, cheias de movimento: à esquerda, correndo de pernas para cima, com o corpo inclinado para trás e a cara apavorada; à direita, voando de costas, de braços abertos, como quem foi arremessado. Nos pés, em vez dos tênis brancos de sempre, os tênis dourados brilhantes da segunda imagem anexada; todo o resto do personagem continua igual (refeito em 10/12/2026: a 1ª versão saiu com os tênis brancos). Não mude mais nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 11a. Kromo: poses da história 1

Salve como `imagens/kromo-arrastado-3.png`. Anexe 1) `producao/avatar/oficial/folha-4-vistas.png` e 2) `imagens/tenis.png` (o tênis dourado).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Poses bem exageradas, cheias de movimento: à esquerda, de pé, gritando, com as mãos em volta da boca; à direita, freando, com os pés escorregando para a frente, despenteado, com faíscas saindo dos tênis. Nos pés, em vez dos tênis brancos de sempre, os tênis dourados brilhantes da segunda imagem anexada; todo o resto do personagem continua igual (refeito em 10/12/2026: a 1ª versão saiu com os tênis brancos). Não mude mais nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 11b. Kromo: poses da história 2

Salve como `imagens/kromo-arrastado-4.png`. Anexe 1) `producao/avatar/oficial/folha-4-vistas.png` e 2) `imagens/tenis.png` (o tênis dourado).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Poses bem exageradas, cheias de movimento: à esquerda, sendo arrastado e falando num celular sem nada na tela, desesperado; à direita, de joelhos, de olhos fechados, implorando, com as mãos juntas. Nos pés, em vez dos tênis brancos de sempre, os tênis dourados brilhantes da segunda imagem anexada; todo o resto do personagem continua igual (refeito em 10/12/2026: a 1ª versão saiu com os tênis brancos). Não mude mais nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 12a. Kromo: de chinelo 1

Salve como `imagens/kromo-chinelo-1.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Poses bem exageradas, cheias de movimento: à esquerda, de pé, tranquilo, de mãos nos bolsos, usando chinelos de dedo azuis no lugar dos tênis; à direita, andando devagar, de chinelos de dedo azuis. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 12b. Kromo: de chinelo 2

Salve como `imagens/kromo-chinelo-2.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Poses bem exageradas, cheias de movimento: à esquerda, de pé, orgulhoso, de peito estufado, com os tênis de sempre; à direita, de pé, olhando para trás, desconfiado, de chinelos de dedo azuis. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 13a. Kromo: expressões 1

Salve como `imagens/kromo-expr-1.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 expressões do mesmo personagem, lado a lado, cada uma inteira na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: à esquerda, desesperado, gritando; à direita, orgulhoso, de olhos fechados e nariz empinado. Sem texto, sem logotipo, sem marca-d'água.
```

### 13b. Kromo: expressões 2

Salve como `imagens/kromo-expr-2.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 expressões do mesmo personagem, lado a lado, cada uma inteira na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: à esquerda, com o vento na cara, as bochechas tremendo e os olhos apertados; à direita, aliviado, suado, com um sorriso cansado. Sem texto, sem logotipo, sem marca-d'água.
```

## Os outros personagens

### 14a. O vô Tonico 1

Salve como `imagens/vo-tonico-1.png`. Não anexe nada.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhor idoso de uns 75 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; chapéu de palha, bigodão branco e sobrancelhas brancas grossas; pele marrom; camisa xadrez verde, suspensórios e calça bege; chinelos de couro.

1. À esquerda: de pé, sorrindo, entregando com as duas mãos uma caixa de sapato aberta.
2. À direita: sério, com o dedo indicador levantado, avisando.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 14b. O vô Tonico 2

Salve como `imagens/vo-tonico-2.png`. Anexe `imagens/vo-tonico-1.png` (a 1ª folha dele).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhor idoso de uns 75 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; chapéu de palha, bigodão branco e sobrancelhas brancas grossas; pele marrom; camisa xadrez verde, suspensórios e calça bege; chinelos de couro. Se houver uma imagem anexada, ele é exatamente o personagem dela.

1. À esquerda: sentado num sofá laranja, calmo, tomando café numa xícara.
2. À direita: procurando alguma coisa entre as almofadas de um sofá laranja, curvado.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 15a. O irmão caçula 1

Salve como `imagens/irmao-1.png`. Não anexe nada.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 7 anos, menor que o Kromo, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso e espetado, bochechas redondas, um dente da frente faltando; pele morena clara; camiseta laranja de dinossauro, bermuda azul e mochila pequena vermelha.

1. À esquerda: parado na porta, todo despenteado, com o cabelo em pé, sorrindo.
2. À direita: de pé, sorrindo de lado, mostrando nos pés um par de tênis dourados brilhantes.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 15b. O irmão caçula 2

Salve como `imagens/irmao-2.png`. Anexe `imagens/irmao-1.png` (a 1ª folha dele).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 7 anos, menor que o Kromo, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso e espetado, bochechas redondas, um dente da frente faltando; pele morena clara; camiseta laranja de dinossauro, bermuda azul e mochila pequena vermelha. Se houver uma imagem anexada, ele é exatamente o personagem dela.

1. À esquerda: correndo muito rápido, com rastro de vento atrás.
2. À direita: acenando, com a mochila nas costas.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Objetos (fundo transparente)

### 16. O tênis dourado

Salve como `imagens/tenis.png`.

```
Um par de tênis de corrida antigos, dourados, com a sola dourada e cadarços brancos, sozinho, visto de lado, um pouco de cima, inteiro dentro da imagem, com margem em volta. Faíscas douradas saindo da sola e um brilho leve em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 17. A caixa do tênis

Salve como `imagens/caixa.png`.

```
Uma caixa de sapato de papelão, antiga, aberta, com papel de seda branco dentro e vazia, sozinho, visto de cima, um pouco de lado, inteiro dentro da imagem, com margem em volta. A tampa encostada ao lado, sem letras. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 18. O celular

Salve como `imagens/celular.png`.

```
Um celular de blocos azul, com a tela acesa, sem nada escrito, só uma cor clara, sozinho, visto de frente, inteiro dentro da imagem, com margem em volta. Vibrando, com tracinhos de vibração em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 18b. O jornal antigo e a foto antiga

Salve como `imagens/jornal-foto.png`. Faltava no pedido antigo: o roteiro mostra os dois aos 1:52 e 1:54 (acrescentado em 10/12/2026).

```
2 objetos lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), vistos de frente, com margem em volta. À esquerda: um jornal velho de blocos, dobrado, amarelado e com as pontas gastas, com uma foto grande na capa e as colunas de texto só como faixas cinza lisas, sem nenhuma letra. À direita: uma foto antiga de papel, com a borda branca e as cores desbotadas em tom sépia, mostrando um menino de uns 11 anos, de blocos, sorrindo e correndo com um par de tênis dourados brilhantes nos pés. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Cenas completas (em pé)

### 19. Por cima do ônibus

Salve como `imagens/cena-onibus.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol.

Uma rua de cidade, vista de baixo para cima. Um ônibus amarelo de blocos passa, e por cima dele, no ar, como num pulo de fase de jogo, o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi; ele está com tênis dourados brilhantes nos pés, soltando faíscas, de braços abertos e boca aberta de susto. Os passageiros olham pela janela, boquiabertos, com tons de pele de gente de verdade.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 20. A linha de chegada

Salve como `imagens/cena-chegada.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A pista de corrida da gincana de uma escola, vista de frente. O Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi; ele está com tênis dourados brilhantes nos pés, cruzando a faixa de chegada em altíssima velocidade, com rastro de vento, enquanto os outros corredores ficaram bem para trás. A torcida na arquibancada pula, com tons de pele de gente de verdade, variados.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 21. O gol sem querer

Salve como `imagens/cena-gol.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol.

Um campo de futebol de bairro, visto de trás do gol. A bola entra no gol, balançando a rede, e o goleiro está caído de lado. Atrás da bola, passando direto, sem conseguir parar, o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi; ele está com tênis dourados nos pés soltando faíscas e cara de espanto. Os jogadores olham, de boca aberta.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 22. O porteiro e o técnico

Salve como `imagens/cena-porteiro.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A frente de uma escola, de manhã. O porteiro, um senhor magro de bigode grisalho, de uniforme cinza, pele bege-rosada, olha para os lados, confuso, enquanto o boné dele sai voando com um rastro de vento, como se algo muito rápido tivesse acabado de passar. Folhas e papéis voando.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```
