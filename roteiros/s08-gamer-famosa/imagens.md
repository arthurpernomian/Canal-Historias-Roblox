# Short S08: "NUNCA ZOE NINGUÉM NO JOGO 😭": as imagens

Situação em 13/12/2026: base (`historia.md`), narração (`roteiro.md`) e voz feitas por mim,
sem pedir aprovação (regra de 11/12/2026) [minha escolha]. Estes são os prompts das imagens,
para o usuário gerar no ChatGPT. Seguem a identidade dos Shorts
(`cerebro/shorts/identidade.md`): **no máximo 2 desenhos por folha**, lado a lado, e a
**biblioteca fixa de cenários** (`cerebro/shorts/biblioteca-fixa.md`).

Como gerar no ChatGPT:
- **Cenários e cenas:** peça a imagem **em pé (retrato)**.
- **Folhas e objetos:** fundo transparente (PNG).
- **Folhas e cena do Kromo:** anexe `producao/avatar/oficial/folha-4-vistas.png`.
- **A Lívia:** a folha 8 sai sem anexo e vira a referência dela; por isso, gere a **folha 8
  antes da cena 9** e das outras folhas dela (está escrito em cada pedido).
- **O Tavinho:** anexe `roteiros/s01-diretora-apaixonada/imagens/alunos.png` (ele é o menino de
  camiseta vermelha).
- Mande tudo num zip, com o nome de "Salve como". Toda imagem é conferida e, se vier errada,
  volta com o pedido de refazer. Depois de conferida, toda imagem passa pelo
  `ferramentas/ampliar.py` antes de montar.
- **Nenhuma imagem leva texto:** as telas do jogo, o chat, o número de visualizações, o
  caderninho e o contador de suspeitos ficam sem letras e sem números; o texto entra na edição.

**São 13 imagens novas** (a meta é de 12 a 15) [minha escolha]: 1 cena completa, 1 cenário
novo, 3 folhas do Kromo, 4 folhas da Lívia, 1 do Tavinho, 1 de figurantes e 2 imagens de
objetos (2 por imagem).

**Vem da biblioteca fixa (não gerar):** a sala de aula, a sala de aula 2, o corredor, a
cantina, o pátio e o quarto do Kromo de dia (pedidos 1 a 6, abaixo).

**Vem de outros Shorts (não gerar), pelo `"mais_imagens"` do `short.json`:**
- a turma: `roteiros/s01-diretora-apaixonada/imagens/alunos.png` (4 alunos; o de camiseta azul
  faz o primo do Kromo, 0:09) e o pátio lotado
  `roteiros/s01-diretora-apaixonada/imagens/cena-patio-alunos.png` (sexta, 1:51 a 2:04);
- a professora: `roteiros/s02-troquei-com-o-cachorro/imagens/professora-1.png` (o desenho da
  esquerda, entregando o papel: apresenta a aluna nova, 0:32);
- o sorriso nervoso do Kromo: `roteiros/s02-troquei-com-o-cachorro/imagens/kromo-expr-2.png`
  (o desenho da direita, 1:04);
- o Kromo convencido, de nariz empinado: `roteiros/s03-tenis-que-corre-sozinho/imagens/kromo-expr-1.png`
  (o desenho da direita, 0:20, a zoação no chat).

**Vem das imagens oficiais do Kromo (`producao/avatar/oficial/`), não gerar:** confiante
(0:12, "Zumbi Supremo"), assustado (0:44, 32 suspeitos), triste (1:41 e 2:07), envergonhado
(2:04), surpreso (2:12, "Como?"), apaixonado (2:18, de leve); poses `pose-06-pulando` (1:16,
ganhando no pedra, papel e tesoura), `pose-03-sentado` (1:48, sem dormir) e `pose-09-caido`
(2:20, perdendo a revanche).

**Ficou de fora para caber na meta** [minha escolha]: o boneco e o pôster da Rainha Pixel
(0:07 e 0:09 usam os fãs da folha 17 e o primo de `alunos.png`); a Lívia chegando com a
professora numa cena só (0:32 junta a sala, a professora e a Lívia recortadas); o Kromo
digitando no celular.

## Cenários (biblioteca fixa: não gerar)

### 1. A sala de aula: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png` (a Lívia chega, 0:32; as pistas, 0:38 a 1:01).

### 2. A sala de aula 2: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-sala.png` (o campeonato de pedra, papel e tesoura, 1:13 a 1:29).

### 3. O corredor: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png` (o Kromo de moletom do avesso, 0:47).

### 4. A cantina: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-cantina.png` (a Lívia comendo sozinha, 1:32 a 1:39).

### 5. O pátio: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-patio.png` (o "Fui eu" em cima do banco e a dancinha da galinha, 1:57 a 2:00).

### 6. O quarto do Kromo, de dia: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-quarto-porta.png` (a noite sem dormir, 1:48, escurecido na edição).

## O cenário novo (em pé)

### 7. O quarto do Kromo à noite, com o computador

Salve como `imagens/c-quarto-pc.png`. Não anexe nada. Entra em: 0:12 a 0:17 (o Zumbi Supremo,
domingo às onze). Entra na biblioteca fixa dos Shorts depois de conferido: serve para toda
história de jogo.

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

O quarto de um menino gamer, à noite, em pé (retrato), visto na altura dos olhos de uma criança, com uma escrivaninha de blocos encostada na parede do fundo, um computador com monitor grande de tela acesa em cores de jogo (verde, azul elétrico e amarelo, só formas e luzes, sem nenhuma letra ou número), um teclado com luzinhas coloridas, um mouse, uma cadeira gamer verde-limão e preta virada para a mesa, uma janela com a lua e as estrelas, um abajur aceso e uma estante pequena com brinquedos de blocos. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, parede lisa. Nada importante na beirada da direita. Nenhum cartaz, pôster ou tela com letras.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## A Lívia, a Rainha Pixel (gere a 8 primeiro)

### 8. Lívia: poses 1 (a referência dela)

Salve como `imagens/livia-poses-1.png`. Não anexe nada: é a primeira imagem dela e vira a
referência das outras (e da cena 9). Entra em: 0:32 (acenando na porta) e 0:38, 0:51 e 1:09
(anotando no caderninho).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso e comprido, bem reto, com franja reta e as pontas pintadas de rosa-choque; pele morena clara; olhos grandes e espertos; fone de ouvido grande branco com orelhinhas de gato rosa, apoiado no pescoço; jaqueta esportiva preta com mangas rosa-choque, camiseta branca lisa, calça jogger roxa; tênis brancos de cadarço rosa. O cabelo é liso, nada cacheado, crespo ou armado. Pele de gente de verdade, nada amarelo ou verde.

1. À esquerda: de pé, acenando com uma mão, tímida, com um sorriso pequeno e a outra mão segurando a alça da mochila preta nas costas, como quem chega numa escola nova.
2. À direita: de pé, escrevendo num caderninho rosa-choque pequeno, com um lápis, de olhos semicerrados e uma sobrancelha levantada, como uma detetive; as páginas só com rabiscos cinza lisos, sem nenhuma letra.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## A cena completa do 1º quadro (em pé)

### 9. A menina nova na porta (a 1ª imagem do Short, a mais clara)

Salve como `imagens/cena-abertura.png`. Anexe 1) `producao/avatar/oficial/folha-4-vistas.png`
e 2) `imagens/livia-poses-1.png` (a folha 8). Entra em: 0:00 (a 1ª frase) e 1:00 (o contador
"12 suspeitos" por cima da turma).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Uma sala de aula bem clara e iluminada, em pé (retrato), vista do fundo da sala, de frente para a porta aberta, com carteiras verdes e amarelas, uma lousa verde lisa e janelas de sol. Na porta, ao fundo, a menina nova: exatamente a menina da segunda imagem anexada (cabelo preto liso e comprido com as pontas rosa-choque, fone branco com orelhinhas de gato rosa no pescoço, jaqueta preta com mangas rosa-choque), acenando tímida. Entre a porta e a frente da imagem, uns 6 colegas de uns 11 anos, de pé em cima das carteiras e pulando de alegria, de boca aberta, com as mãos no rosto, alguns com o celular para cima. Na frente, no meio da largura, com a cabeça no terço de cima, sentado numa carteira, o Kromo: exatamente o menino da primeira imagem anexada, com o capuz verde-limão em forma de cabeça de zumbi fofo e o curativo bege em X, afundando na cadeira, apavorado, de olhos arregalados, espiando entre os dedos das mãos abertas na frente do rosto. O Kromo com a pele morena clara de sempre, a mesma da imagem de referência, nada verde no rosto; ele é gente, e não zumbi. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. Nada importante na beirada da direita nem no quinto de baixo da imagem. Sem cartazes, sem nada escrito na lousa e nas telas dos celulares.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## O Kromo (anexe `producao/avatar/oficial/folha-4-vistas.png` em todas)

### 10. Kromo: a vitória no jogo e a dancinha da galinha

Salve como `imagens/kromo-poses-1.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 0:14 e 0:17 (jogando e ganhando), 0:26 e 2:00 (a dancinha da galinha).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. Poses bem exageradas, cheias de movimento: à esquerda, sentado numa cadeira gamer verde-limão e preta, de fone de ouvido grande preto por cima do capuz, com os dois braços para cima e a boca bem aberta, gritando de vitória, de olhos fechados de felicidade; à direita, de pé, fazendo a dancinha da galinha: os cotovelos dobrados batendo como asas, as mãos embaixo das axilas, um joelho levantado, o pescoço esticado para a frente e um sorriso convencido e bobo. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 11. Kromo: o moletom do avesso e sentado nas mãos

Salve como `imagens/kromo-poses-2.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 0:47 (de moletom do avesso, no corredor), 1:18 e 1:27 (sentado em cima das mãos).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. À esquerda, disfarçado: o mesmo moletom vestido do avesso, cinza-claro por dentro, com as costuras grossas aparecendo e uma etiqueta branca lisa para fora na nuca, o capuz caído nas costas mostrando só o forro cinza, sem a cara de zumbi à vista; o cabelo preto espetado aparecendo; a mesma calça e os mesmos tênis; andando de fininho na ponta dos pés, curvado, olhando para os lados, desconfiado. À direita, com o moletom verde normal, sentado numa cadeira de escola de blocos, em cima das próprias mãos, todo duro, tremendo, de bochechas infladas e olhos apertados, se segurando com muita força para não dançar, com tracinhos de tremor em volta. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 12. Kromo: o corretivo laranja e o "Fui eu"

Salve como `imagens/kromo-poses-3.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 0:56 (o corretivo laranja) e 1:57 (em cima do banco: "Fui eu!").

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. À esquerda, de pé, com dois círculos grandes de maquiagem laranja-forte embaixo dos olhos, malfeitos e engraçados, como um guaxinim laranja, dando um sorriso nervoso e forçado, com uma gota de suor na testa e as mãos juntas na frente do corpo. À direita, de pé, em cima de um banco de madeira de blocos, com um braço levantado bem alto, de olhos fechados e a boca aberta gritando, corajoso e com medo ao mesmo tempo, como quem confessa na frente de todo mundo. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

## Os outros personagens (2 desenhos por folha)

### 13. Lívia: expressões

Salve como `imagens/livia-expr.png`. Anexe `imagens/livia-poses-1.png` (a folha 8). Entra em:
0:39, 0:54, 1:01, 1:44 e 2:00 (desconfiada) e 2:10 e 2:13 (o sorriso de canto: "Eu sabia").

```
Folha de expressões com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso e comprido, bem reto, com franja reta e as pontas pintadas de rosa-choque; pele morena clara; olhos grandes e espertos; fone de ouvido grande branco com orelhinhas de gato rosa, apoiado no pescoço; jaqueta esportiva preta com mangas rosa-choque, camiseta branca lisa, calça jogger roxa; tênis brancos de cadarço rosa. O cabelo é liso, nada cacheado, crespo ou armado. Se houver uma imagem anexada, ela é exatamente a personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. À esquerda: desconfiada, como uma detetive: olhos semicerrados, uma sobrancelha bem levantada, a boca de lado, a mão no queixo.
2. À direita: sorriso de canto, esperta e simpática, de braços cruzados e uma sobrancelha levantada, como quem sabia de tudo desde o começo.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 14. Lívia: apontando e a dancinha da galinha

Salve como `imagens/livia-poses-2.png`. Anexe `imagens/livia-poses-1.png` (a folha 8). Entra em:
1:53 (apontando: "O Zumbi Supremo é...") e 2:22 (a dancinha da galinha, a última fala).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso e comprido, bem reto, com franja reta e as pontas pintadas de rosa-choque; pele morena clara; olhos grandes e espertos; fone de ouvido grande branco com orelhinhas de gato rosa, apoiado no pescoço; jaqueta esportiva preta com mangas rosa-choque, camiseta branca lisa, calça jogger roxa; tênis brancos de cadarço rosa. O cabelo é liso, nada cacheado, crespo ou armado. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. À esquerda: de pé, séria e decidida, com o braço esticado apontando o dedo para a frente, o caderninho rosa-choque fechado na outra mão.
2. À direita: de pé, fazendo a dancinha da galinha, rindo de olhos fechados: os cotovelos dobrados batendo como asas, um joelho levantado, o pescoço esticado para a frente, com um celular de blocos na mão, de tela lisa e clara.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 15. Lívia: sozinha e jogando

Salve como `imagens/livia-poses-3.png`. Anexe `imagens/livia-poses-1.png` (a folha 8). Entra em:
1:32 e 1:39 (comendo sozinha na cantina) e 2:20 (a revanche).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso e comprido, bem reto, com franja reta e as pontas pintadas de rosa-choque; pele morena clara; olhos grandes e espertos; fone de ouvido grande branco com orelhinhas de gato rosa, apoiado no pescoço; jaqueta esportiva preta com mangas rosa-choque, camiseta branca lisa, calça jogger roxa; tênis brancos de cadarço rosa. O cabelo é liso, nada cacheado, crespo ou armado. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. À esquerda: sentada sozinha num banco de blocos, encolhida, segurando um sanduíche sem morder, olhando para baixo, triste, com um sorrisinho forçado de quem finge que não liga.
2. À direita: de pé, com o fone de orelhinhas de gato na cabeça, jogando num celular de blocos deitado nas duas mãos, de tela lisa e clara, superconcentrada, com a ponta da língua para fora e os olhos brilhando.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 16. O Tavinho

Salve como `imagens/tavinho.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/alunos.png`
(ele é o menino de camiseta vermelha). Entra em: 1:22 e 1:25 (a dancinha da galinha), 1:27,
1:29, 1:48 e 1:56 (acusado, chorando).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto liso e espetado; pele bege-dourada; camiseta vermelha lisa, calça jogger cinza-escura e tênis vermelhos. Se houver uma imagem anexada, ele é exatamente o menino de camiseta vermelha dela.

1. À esquerda: fazendo a dancinha da galinha, muito feliz, de olhos fechados e boca aberta rindo: os cotovelos dobrados batendo como asas, um joelho levantado, com uma moedinha dourada brilhando entre os dedos de uma mão.
2. À direita: de pé, chorando de um jeito engraçado, com lágrimas em cascata, as duas mãos abertas para cima, como quem diz "não fui eu", com cara de injustiçado.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 17. Figurantes: os fãs e os zoadores

Salve como `imagens/figurantes.png`. Não anexe nada. Entra em: 0:04 e 0:07 (os fãs da Rainha
Pixel) e 1:35 (os meninos zoando a Lívia).

```
Folha de personagens com 2 desenhos, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Os personagens: crianças de uns 10 a 12 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com roupas do dia a dia coloridas. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela.

1. À esquerda: 3 fãs muito animados (uma menina de rabo de cavalo loiro liso, um menino de cabelo castanho liso e uma menina de tranças pretas lisas), pulando, de boca aberta e olhos brilhando, com camisetas rosa-choque lisas e fones de orelhinha de gato, dois com o celular para cima, de tela lisa e clara, e um abraçando um bonequinho de blocos de uma menina de cabelo preto liso com as pontas rosa.
2. À direita: 3 meninos (um de cabelo ruivo liso, um de cabelo preto liso e um de boné azul) fazendo juntos a dancinha da galinha, de cotovelos batendo como asas e o pescoço esticado, rindo alto, de boca aberta e olhos fechados, zoando alguém.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Objetos (fundo transparente, 2 por imagem)

### 18. As telas: a partida e a live com o gato

Salve como `imagens/objetos-telas.png`. Não anexe nada. Entra em: 0:06 e 0:20 (o monitor com
a partida), 0:18 e 0:30 (o celular com a live: o gato no teclado; o vídeo que viralizou).

```
Dois objetos lado a lado, cada um sozinho e inteiro na sua metade da imagem (esquerda e direita), com margem em volta. À esquerda: um monitor de computador de blocos, visto de frente, com a tela acesa mostrando uma partida de um jogo de blocos inventado, numa arena colorida: um bonequinho de blocos de capuz verde de zumbi fazendo uma dancinha de galinha, todo convencido, ao lado de um bonequinho de blocos com fone de orelhinhas de gato rosa caído no chão, de olhos em espiral; do lado direito da tela, uma faixa de chat só com balõezinhos coloridos lisos, sem nenhuma letra; fogos de festa coloridos no alto. À direita: um celular de blocos em pé, visto de frente, com a tela acesa mostrando uma mesa de jogo à noite, com um teclado de luzinhas rosa e, deitado de barriga para cima em cima do teclado, um gato laranja gordo e fofo, dormindo feliz, e uma mão de blocos tentando tirar ele dali. Nenhuma letra, número, ícone ou logotipo nas telas. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 19. O caderninho dos suspeitos e as coisas de zumbi

Salve como `imagens/objetos-zumbi.png`. Não anexe nada. Entra em: 1:04 (as coisas de zumbi
escondidas) e 1:44 (o caderninho com as fotos riscadas).

```
Dois objetos lado a lado, cada um sozinho e inteiro na sua metade da imagem (esquerda e direita), com margem em volta. À esquerda: um caderninho de detetive rosa-choque aberto, visto de cima, com seis fotinhas pequenas de rostos de crianças de blocos coladas nas páginas, quatro riscadas com um X vermelho grande e duas circuladas em vermelho, ligadas por uma linha vermelha; o resto das páginas só com rabiscos cinza lisos, sem nenhuma letra. À direita: um montinho de coisas de zumbi fofo, verde-limão e verde-escuro, meio escondidas embaixo de um casaco cinza: uma lancheira em forma de cabeça de zumbi fofo, um chaveiro de zumbi pequeno e um boné verde com olhinhos e dentinhos de zumbi fofo. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```
