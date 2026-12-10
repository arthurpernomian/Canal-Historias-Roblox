# Short S06: as imagens

Situação em 10/12/2026: a base e a narração foram aprovadas pelo usuário; a ideia é dele
("Nessa cidade todo mundo nasce velho, só eu que não"). Os prompts seguem as regras dos
Shorts:
- **No máximo 2 desenhos por folha** [usuário, 07/12/2026], lado a lado (esquerda e
  direita), fundo transparente (`cerebro/shorts/identidade.md`).
- **Biblioteca fixa de cenários** [usuário, 10/12/2026]: os cenários comuns não se geram de
  novo (`cerebro/shorts/biblioteca-fixa.md`); a meta é de 12 a 15 imagens novas por Short.
- **A regra do mundo:** os "velhinhos" da escola são **crianças de 11 anos** com cara e jeito
  de vovô (cabelo branco, óculos, bengala), e os bisavós de 98 anos têm corpo de bebê. É
  engraçado e carinhoso, nunca zombaria de idoso de verdade.
- **Cabelo e pele** (problema real das últimas imagens: meninas de cabelo crespo e o Kromo de
  pele esverdeada): toda cena e toda folha de figurantes repetem a frase do cabelo liso e da
  pele; nas imagens com o Kromo, "o Kromo com a pele morena clara de sempre, nada verde no
  rosto".

Como gerar no ChatGPT:
- **Cena completa:** peça a imagem **em pé (retrato)**.
- **Folhas e objetos:** fundo transparente (PNG).
- **Folhas e cena do Kromo:** anexe `producao/avatar/oficial/folha-4-vistas.png`.
- **Os outros personagens:** depois que a 1ª folha sair, anexe-a na 2ª do mesmo personagem
  (está escrito em cada pedido).
- Mande tudo num zip (número do pedido e ordem de anexar no nome). Toda imagem é conferida e,
  se vier errada, volta com o pedido de refazer. Depois de conferida, toda imagem passa pelo
  `ferramentas/ampliar.py` antes de montar.
- Nenhuma imagem leva texto: o placar da gincana, os números do bingo e o relógio entram na
  edição.

**São 15 imagens novas** [minha escolha, dentro da meta]: 1 cena completa, 12 folhas de 2
desenhos e 2 imagens de objetos (2 por imagem). Nenhum cenário novo.

**Vêm da biblioteca fixa (não gerar):** a sala de aula, o pátio, a cantina, a rua com o muro,
a sala de casa e a quadra (pedidos 1 a 6).

**O berçário** é só a cena completa (pedido 7): o corte "os bebês-vovozinhos de perto" (0:03)
é um zoom na mesma imagem, do lado dos bebês, sem gerar o berçário vazio.

**O Kromo vem das imagens oficiais** (`producao/avatar/oficial/`) em tudo o que já existe:
- pulando (0:29): `pose-06-pulando.png`; sentado na maca (0:34): `pose-03-sentado.png`;
  correndo (1:21): `pose-02-correndo.png`;
- sorriso amarelo (0:18): envergonhado, em `expressoes-feliz-rindo-assustado-envergonhado.png`;
- decidido (0:46) e sorriso de lado (2:10): confiante e piscando, em
  `expressoes-apaixonado-piscando-pensativo-confiante.png`;
- com a dentadura emprestada (0:55): feliz, da mesma folha, com o copo da dentadura (pedido
  20) do lado;
- olho arregalado (1:01): surpreso; triste (1:08): triste, em
  `expressoes-bravo-triste-chorando-surpreso.png`;
- preocupado (1:24): pensativo; apavorado e de perto (1:33 e 1:36): assustado.

Só ganham folhas novas as poses que não existem (pedidos 8 a 10): branco de talco
espirrando, quicando na bengala, enrolado no novelo, jogado para o alto, parado de estátua com
a mosca no nariz e dormindo em pé.

**Ficou de fora para caber na meta** [minha escolha]: os presentes do aniversário (0:18 é só o
rosto do Kromo); a cartela de bingo sozinha (ela aparece na mão dos vovozinhos, pedido 15); o
Kromo passando talco (0:48 mostra o pote de talco de perto, pedido 21); o capitão rindo (1:56
usa o desenho dele com o tremor da montagem); o cabo de guerra (1:19 usa os vovozinhos
andando devagar, arrastados pela câmera).

## Cenários (biblioteca fixa: não gerar)

### 1. A sala de aula: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png` (o Bento na carteira, 0:06; o cochilo das 13 h, 0:57).

### 2. O pátio: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-patio.png` (o bingo do recreio, 0:11; a hidroginástica, 0:12).

### 3. A cantina: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-cantina.png` (a dentadura cai na sopa, 0:56).

### 4. A rua com o muro: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-rua-muro.png` (a fila do pão, 0:13).

### 5. A sala de casa: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s02-troquei-com-o-cachorro/imagens/c-sala-casa.png` (a bisa Zica, 0:22, 1:04 e 2:05).

### 6. A quadra, de dia: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s02-troquei-com-o-cachorro/imagens/c-quadra.png` (a gincana, de 0:37 a 2:03).

## A cena completa (em pé)

### 7. O berçário de vovozinhos (a 1ª imagem do Short, a mais clara)

Salve como `imagens/cena-bercario.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

O berçário de uma maternidade, em pé (retrato), visto de frente, na altura dos olhos de quem olha pelo vidro do berçário, bem claro e iluminado, com paredes brancas e azul-claras, uma janela de sol e duas fileiras de bercinhos de blocos com mantinhas azuis e rosa. Nos bercinhos, bebês recém-nascidos com cara e jeito de vovozinhos, fofos e engraçados: cabelo branco liso e ralo, sobrancelhas brancas grossas, óculos redondos pequenos e bochechas rosadas; os meninos com um bigodinho branco, as meninas com um tufinho de cabelo branco liso preso num lacinho; um deles fazendo tricô, outro lendo um jornal pequeno sem nada escrito, outro cochilando de boca aberta. No meio da largura, com a cabeça no terço de cima, num bercinho na frente, o Kromo bebê: exatamente o menino da imagem de referência, só que bebê de 1 ano, com o mesmo rosto 2D (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande) e o cabelo preto espetado aparecendo, com o capuz verde-limão em forma de cabeça de zumbi fofo, com o curativo bege em X, num macacãozinho de bebê verde-limão com punhos verde-escuros; ele é um bebê normal, sem cabelo branco, sem óculos e sem bigode, sorrindo, de braços para cima. O Kromo com a pele morena clara de sempre, a mesma da imagem de referência, nada verde no rosto; ele é gente, e não zumbi. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. Nada importante na beirada da direita nem no quinto de baixo da imagem. Sem placas, sem números e sem nada escrito nos bercinhos.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## O Kromo (anexe `producao/avatar/oficial/folha-4-vistas.png` em todas)

### 8. Kromo: talco e bengala

Salve como `imagens/kromo-poses-1.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. Poses bem exageradas, cheias de movimento: à esquerda, coberto de talco branco da cabeça até a cintura (o capuz, o cabelo, o rosto e o moletom esbranquiçados de pó; a calça continua cinza-escura), no meio de um espirro enorme, de olhos fechados, com uma nuvem de pó branco saindo em volta e um pote de talco na mão; à direita, pulando bem alto em cima de uma bengala de madeira, como num pula-pula, com os dois pés no apoio e as mãos no cabo, meio feliz e meio assustado. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 9. Kromo: o novelo e jogado para o alto

Salve como `imagens/kromo-poses-2.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. Poses bem exageradas, cheias de movimento: à esquerda, enrolado inteiro num fio de lã vermelha, como um casulo, só o rosto e os tênis para fora, caído de lado, tonto, de olhos girando, com um novelo de lã vermelha ao lado; à direita, voando no ar, de braços e pernas abertos, rindo de felicidade, como quem foi jogado para cima pelos amigos. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 10. Kromo: a estátua e o cochilo em pé

Salve como `imagens/kromo-poses-3.png`.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. O Kromo com a pele morena clara de sempre, nada verde no rosto. Poses bem exageradas: à esquerda, parado como uma estátua, duro, de braços colados ao corpo, com uma mosca pequena e fofa pousada no meio do rosto, os dois olhos vesgos olhando para ela, a boca apertada, se segurando para não se mexer, com uma gota de suor na testa; à direita, na mesma pose de estátua, em pé, mas dormindo de olhos fechados, a cabeça um pouco caída para o lado e a boca aberta, roncando tranquilo, com a mesma mosca ainda pousada no meio do rosto. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

## Os outros personagens (2 desenhos por folha)

### 11. O Bento: sentado

Salve como `imagens/bento-poses-1.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de 11 anos com cara e jeito de vovô, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo branco liso e ralo penteado de lado, sobrancelhas brancas grossas, bochechas rosadas; pele marrom-média; óculos redondos de lente grossa; camisa xadrez de botão, suspensórios vermelhos e bermuda bege; meias altas e tênis ortopédicos; uma bengala de madeira. Ele é uma criança, com corpo pequeno de criança, sem rugas fundas: o jeito de vovô é engraçado e carinhoso.

1. À esquerda: sentado numa cadeira de escola de blocos, calmo, com as mãos no colo e um sorriso banguela, de boca aberta sem nenhum dente, só a gengiva rosada (a dentadura não está na boca).
2. À direita: sentado na mesma cadeira, dormindo, de olhos fechados, com a cabeça caída para o lado, os óculos tortos na ponta do rosto e a boca aberta, roncando.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 12. O Bento: em pé

Salve como `imagens/bento-poses-2.png`. Anexe a folha 11.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de 11 anos com cara e jeito de vovô, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo branco liso e ralo penteado de lado, sobrancelhas brancas grossas, bochechas rosadas; pele marrom-média; óculos redondos de lente grossa; camisa xadrez de botão, suspensórios vermelhos e bermuda bege; meias altas e tênis ortopédicos; uma bengala de madeira. Ele é uma criança, com corpo pequeno de criança, sem rugas fundas: o jeito de vovô é engraçado e carinhoso. Se houver uma imagem anexada, ele é exatamente o personagem dela.

1. À esquerda: em pé, sério, de sobrancelhas franzidas, apontando o dedo para a frente, com a outra mão na bengala, como quem dá uma bronca.
2. À direita: em pé, parado, de olhos fechados, com as duas mãos em cima da bengala e um sorrisinho tranquilo, cochilando em pé, calmo como um sábio.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 13. A bisa Zica: poses

Salve como `imagens/bisa-poses.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: bisavó de 98 anos com corpo e cara de bebê de 1 ano, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; um tufinho de cabelo branco liso preso num laço lilás; pele bege-clara, bochechas rosadas, olhar de quem manda; body lilás com fralda, colar de pérolas de brinquedo; chupeta e chocalho dourado. O cabelo é liso, nada cacheado, crespo ou armado.

1. À esquerda: sentada no chão, sacudindo o chocalho dourado para cima, com uma sobrancelha levantada e o olhar de quem manda na casa inteira, a chupeta na boca.
2. À direita: sentada, cuspindo a chupeta para a frente, de bochechas infladas e cara brava engraçada, com a chupeta voando no ar.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 14. A bisa Zica: expressões

Salve como `imagens/bisa-expr.png`. Anexe a folha 13.

```
Folha de expressões com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: bisavó de 98 anos com corpo e cara de bebê de 1 ano, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; um tufinho de cabelo branco liso preso num laço lilás; pele bege-clara, bochechas rosadas, olhar de quem manda; body lilás com fralda, colar de pérolas de brinquedo; chupeta e chocalho dourado. O cabelo é liso, nada cacheado, crespo ou armado. Se houver uma imagem anexada, ela é exatamente a personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. À esquerda: sábia, de olhos semicerrados e um sorriso calmo de avó que sabe tudo, com o dedinho levantado, dando um conselho.
2. À direita: convencida, de nariz empinado e olhos fechados, sacudindo o chocalho dourado, toda orgulhosa.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 15. Os alunos-vovozinhos: bingo e estátua

Salve como `imagens/vovozinhos-1.png`.

```
Folha de personagens com 2 desenhos, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Os personagens: alunos de uns 11 anos com cara e jeito de vovozinhos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo branco (os meninos com cabelo branco liso e ralo, um deles com bigodinho branco; as meninas com cabelo branco liso preso num coque liso ou num rabo de cavalo liso), sobrancelhas brancas grossas, bochechas rosadas e óculos redondos; roupas de vovô em tamanho de criança: cardigã de tricô, colete, saia plissada, camisa de botão; pantufas ou tênis ortopédicos; bengalas de madeira. São crianças, com corpo pequeno de criança e sem rugas fundas: o jeito de vovô é engraçado e carinhoso, nunca zombaria. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela.

1. À esquerda: um grupinho de 3 (duas meninas e um menino) sentados lado a lado em banquinhos de blocos, cada um com uma cartela de bingo lisa, só com quadradinhos vazios, sem nenhum número; o menino levanta o braço, feliz, como quem gritou "bingo", e as meninas olham de lado, desconfiadas.
2. À direita: um grupinho de 3 (um menino e duas meninas) de pé, parados como estátuas, com as duas mãos em cima da bengala, de olhos fechados e um sorriso calmo, tranquilos, como campeões de ficar parado.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 16. Os alunos-vovozinhos: hidroginástica e bengala

Salve como `imagens/vovozinhos-2.png`. Anexe a folha 15.

```
Folha de personagens com 2 desenhos, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Os personagens: alunos de uns 11 anos com cara e jeito de vovozinhos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo branco (os meninos com cabelo branco liso e ralo, um deles com bigodinho branco; as meninas com cabelo branco liso preso num coque liso ou num rabo de cavalo liso), sobrancelhas brancas grossas, bochechas rosadas e óculos redondos; roupas de vovô em tamanho de criança: cardigã de tricô, colete, saia plissada, camisa de botão; pantufas ou tênis ortopédicos; bengalas de madeira. São crianças, com corpo pequeno de criança e sem rugas fundas: o jeito de vovô é engraçado e carinhoso, nunca zombaria. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. Se houver uma imagem anexada, são exatamente os personagens dela.

1. À esquerda: um grupinho de 3 em roupa de banho de vovô (maiô florido, touca de natação e bermuda de banho listrada), cada um com uma boia colorida na cintura, levantando os braços bem devagar, na hidroginástica, de cara tranquila.
2. À direita: um grupinho de 3 andando bem devagar, curvados, apoiados na bengala, olhando de lado, desconfiados.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 17. A Vila Ligeira: o capitão e o time

Salve como `imagens/ligeira.png`.

```
Folha de personagens com 2 desenhos, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Os personagens: o time da Vila Ligeira, a cidade vizinha, onde todo mundo nasce normal. O capitão: menino de uns 12 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho liso arrepiado; pele morena; agasalho esportivo azul-elétrico, sem número nem escudo; tênis brancos; convencido. O time: crianças normais de uns 11 anos, agitadas, com cabeça e corpo de blocos e rosto 2D simples de desenho, todas de agasalho esportivo azul-elétrico, sem número nem escudo, e tênis brancos. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela.

1. À esquerda: o capitão sozinho, de pé, parado, convencido, com as mãos na cintura, o queixo para cima e um sorriso de lado.
2. À direita: 3 crianças do time (um menino de cabelo preto liso, uma menina de rabo de cavalo loiro liso e um menino de cabelo ruivo liso) correndo juntas, muito rápido, agitadas, rindo, com poeirinha nos pés.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 18. A professora

Salve como `imagens/professora.png`.

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 35 anos com cara de uns 45 (nesta cidade, os adultos parecem um pouco mais velhos), com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho liso preso num coque liso e baixo, com duas mechas grisalhas lisas na frente; pele marrom-clara; óculos de armação vermelha; cardigã amarelo por cima de uma blusa branca, saia azul-marinho até o joelho; sapatilhas marrons; um apito pendurado no pescoço. O cabelo é liso, nada cacheado, crespo ou armado.

1. À esquerda: apontando para a frente com o dedo, com um sorriso sem graça e a outra mão na cintura, como quem diz "você entra no time".
2. À direita: tirando um papel dobrado, liso e sem nada escrito, de dentro de uma caixinha de sorteio de blocos, com cara de suspense.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 19. Figurantes: o médico e os bisavós-bebês da fila

Salve como `imagens/figurantes.png`.

```
Folha de personagens com 2 desenhos, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Os personagens, todos com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela.

1. À esquerda: o médico, homem adulto com cara de uns 50 anos, cabelo grisalho liso penteado para trás, bigode grisalho, pele marrom-escura, jaleco branco, estetoscópio no pescoço e sapatos pretos; de pé, intrigado, de sobrancelha levantada, segurando um martelinho de reflexo e coçando o queixo.
2. À direita: dois bisavós de mais de 90 anos com corpo e cara de bebê de 1 ano, andando lado a lado de nariz empinado, cada um com uma bengalinha de madeira do tamanho deles: um bisavô-bebê de fralda e camisa polo azul-clara, com um tufinho de cabelo branco liso e bigodinho branco; uma bisavó-bebê de fralda e vestidinho rosa, com um tufinho de cabelo branco liso preso num lacinho e uma bolsinha de vovó no braço.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Objetos (fundo transparente, 2 por imagem)

### 20. A dentadura: no copo e na sopa

Salve como `imagens/objetos-dentadura.png`.

```
Dois objetos lado a lado, cada um sozinho e inteiro na sua metade da imagem (esquerda e direita), com margem em volta. À esquerda: um copo de vidro transparente com água e, dentro dele, uma dentadura de vovô sorridente, de gengiva rosa e dentes brancos de blocos, visto de frente. À direita: um prato fundo de sopa de legumes laranja, visto de lado e um pouco de cima, com a mesma dentadura caindo dentro e respingos de sopa voando para cima. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 21. O talco e a mosca

Salve como `imagens/objetos-talco-mosca.png`.

```
Dois objetos lado a lado, cada um sozinho e inteiro na sua metade da imagem (esquerda e direita), com margem em volta. À esquerda: um pote de talco branco com tampa azul-clara de furinhos e bolinhas coloridas pintadas, sem nenhum rótulo, visto de frente e um pouco inclinado, soltando uma nuvenzinha de pó branco. À direita: uma mosca de desenho, gordinha e fofa, de corpo preto-azulado brilhante, olhos grandes vermelhos e redondos e asinhas transparentes abertas, vista de frente, voando. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```
