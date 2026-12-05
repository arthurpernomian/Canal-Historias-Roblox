# Short S04: as imagens (lote único, em pé, para a narração de 2:48)

> **Chegaram em 05/12/2026 (conferidas):** 47 das 50 imagens: a folha do
> Seu Gervásio (2), os 14 cenários, os 7 objetos (a folha 29 vale só nos
> desenhos 1, 3 e 4), as 8 folhas da Nina nova e 16 das 17 cenas
> [observado]. A Nina antiga (cabelo crespo) foi para `imagens/antigas/` e
> não se usa [usuário: "Não use as imagens referentes a caracterização
> antiga da nina"]. **A mãe da Nina também muda** [usuário, 05/12/2026]:
> agora pele bege-clara com sardas, cabelo preto liso com franja, rabo de
> cavalo baixo com lenço vermelho. As folhas 11 e 12 e a cena 50 antigas
> foram para `imagens/antigas/` (`-mae-antiga`). **Faltam 4:** 11 → 12 →
> 50 (nesta ordem, uma anexa a outra) e o caderno aberto (29b). Os 6
> cenários em 1024 x 1536 perdem uns 80 px de cada lado; nada importante
> sai [medido].

Situação em 05/12/2026: a base (`historia.md`) e a narração (`roteiro.md`,
2:48) foram **aprovadas pelo usuário** ("Aprovo. Preso no armário com a
crush"). Estes prompts são [proposta]: nenhuma imagem do S04 foi gerada ainda.

Feito com as regras novas do usuário (05/12/2026):
- **O Kromo não ganha folhas novas** [usuário: "Use as imagens que já temos.
  O que precisa ser adaptado são as imagens da cena de forma que fiquem
  adaptadas para o uso nos shorts"]. Ele entra com as peças oficiais de
  `producao/avatar/oficial/` (as poses e as expressões do Kromo gente; o
  Kromo zumbi, verde, não entra, porque aqui ninguém vira zumbi). A lista
  está na parte 3.
- **O que se adapta para o Short são as imagens de cena**, todas novas e só
  deste Short: cenários vazios em pé, cenas completas em pé, as folhas dos
  outros personagens e os objetos. Quando o Kromo aparece numa cena
  completa, o prompt manda anexar `producao/avatar/oficial/folha-4-vistas.png`
  e traz a descrição fixa dele.
- **O corte das beiradas:** o ChatGPT entrega as imagens em pé em 1024 x 1536
  (2:3), e a montagem corta uns 8% de cada lado para chegar a 9:16. Por isso
  todo prompt de cenário e de cena diz, na descrição, que o importante fica
  longe das beiradas da esquerda e da direita.

São **50 imagens** [usuário: "Sempre mande a quantidade de imagens que forem
necessárias para mantermos nosso padrão criado"]:

| Tipo | Quantas | Quais |
|---|---|---|
| Folhas de personagem (fundo transparente) | 12 | a Nina 8 (5 de poses e 3 de expressões), o Seu Gervásio 2, as mães 2 |
| Cenários vazios (em pé) | 14 | o corredor de dia e de noite; o armário por dentro com a luz acesa, só com a lanterna e com o sol pela grade; a sala dos professores com os balões; o quarto da porta virada; a rua do muro; os dois portões; os dois quintais; a cantina e a quadra de noite; o portão da escola; a sala de aula |
| Objetos (fundo transparente) | 7 | 4 sozinhos (o cadeado, a dobradiça, o Turbinho, o carro do zelador) e 3 folhas de 4 objetos |
| Cenas completas (em pé) | 17 | 16 com o Kromo e a Nina juntos (o que as peças oficiais do Kromo não mostram: os dois enchendo balões, empurrando a porta, abraçados, ela dormindo no ombro dele, deitados na quadra, a cascata, a fila, dormindo na aula, cada um no seu portão...) e 1 vista pela fresta |
| O Kromo | 0 | 17 peças oficiais, sem gerar nada (parte 3) |

**Por que 50** [medido no `roteiro.md`, a 215 palavras por minuto]: são 71
linhas em 2:48. Os alvos dos Shorts (`cerebro/modelo/alvos-short.json`)
pedem de 35 a 45 cortes por minuto, plano mediano de 1,1 a 1,7 s e nenhum
plano acima de 3 s. As linhas de 2,4 s ou mais viram dois cortes, e as de
4 s ou mais, três: **109 cortes, uns 39 por minuto**, com planos de 1,5 s em
média e o mais longo com uns 2 s. A identidade dos Shorts pede ainda uma
expressão nova a cada corte, 20% a 30% de closes de rosto, 10% a 25% de
lugar e uns 10% de objeto bem de perto, e a meta de **30% dos planos com
personagem se mexendo**. Pela tabela do fim, 34 dos 109 cortes (31%) têm
alguém se mexendo (marcados "mexe"). Comparado ao S01 (2:53, 36 imagens com
7 folhas do Kromo, ou 29 sem elas): o S04 tem a Nina em quase metade dos
cortes, e como o Kromo agora não ganha poses novas, todo momento em que os
dois fazem algo juntos vira uma cena completa (são 16).

## Como gerar

O mesmo jeito dos outros lotes (`cerebro/chatgpt/LEIAME.md`):

1. No projeto "Kromo: imagens do canal" do ChatGPT, abra uma conversa nova
   para este lote.
2. Gere **na ordem desta página**: primeiro as folhas dos personagens (a
   `nina-poses-1` é a referência da Nina), depois os cenários, os objetos e,
   por último, as cenas completas. Muitos pedidos anexam uma imagem que sai
   antes, neste mesmo lote.
3. Em cada pedido, anexe as imagens de "Anexe" e cole o texto inteiro do
   bloco de código. Nas cenas com o Kromo, anexe sempre a
   `producao/avatar/oficial/folha-4-vistas.png`.
4. **Cenários e cenas: em pé (retrato).** O ChatGPT entrega 1024 x 1536; a
   montagem corta uns 8% de cada lado. **Folhas e objetos:** fundo
   transparente (PNG), quadrado.
5. Baixe pelo botão de baixar do ChatGPT (não por print da tela), em PNG, no
   maior tamanho, e mande no chat do Claude **com o nome de "Salve como"**: é
   pelo nome que a montagem acha a imagem e recorta as folhas.

Nenhuma imagem tem letras ou números: o contador das horas, o placar do muro
(147 x 148 e 148 x 148) e o título entram na edição. Toda imagem que chegar é
conferida com as oficiais e com as outras do Short (medir e olhar lado a
lado); a errada volta com o pedido de refazer pronto.

## Parte 1. A Nina (a primeira é a referência das outras)

### 1. Nina: poses 1 (a rival de muro)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Não anexe nada. É a primeira imagem dela e vira a referência das outras. Entra em: 0:05 (de skate), 0:14 (a chave de fenda), 0:29 (pulando o muro) e 0:31 (a trégua).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis.

1. Em cima, à esquerda: andando de skate, de lado, virada para a direita, com os braços abertos para se equilibrar e um sorriso travesso; o skate roxo, liso, sem desenhos.
2. Em cima, à direita: pulando bem alto, de lado, virada para a direita, com uma perna esticada para a frente e a outra dobrada, os braços para cima, como quem salta por cima de um muro.
3. Embaixo, à esquerda: de frente, girando uma chave de fenda na mão, com um sorriso de lado e uma sobrancelha levantada.
4. Embaixo, à direita: de frente, estendendo a mão aberta para um aperto de mão, piscando um olho, com a outra mão na cintura.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 2. Nina: poses 2 (os balões e o armário à noite)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-poses-2.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 0:33 (carregando os balões), 0:37 (enchendo balão), 1:12 (gritando) e 1:17 (tremendo).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. Em cima, à esquerda: andando na ponta dos pés, de lado, virada para a direita, carregando um cacho enorme de balões coloridos presos por fitas.
2. Em cima, à direita: de frente, enchendo um balão vermelho com a boca, de bochechas bem infladas e olhos arregalados.
3. Embaixo, à esquerda: de frente, gritando com as duas mãos em volta da boca, de olhos fechados.
4. Embaixo, à direita: de frente, encolhida, abraçando o próprio corpo, tremendo, com os joelhos juntos e os olhos arregalados (engraçado, não triste).

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 3. Nina: poses 3 (o caderno, as dobradiças e o fim de semana)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-poses-3.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 1:36 (abrindo o caderno), 1:49 (empurrando o pino), 1:59 e 2:19 (escorregando de meia) e 2:35 (pintando o muro).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. Em cima, à esquerda: sentada no chão de pernas cruzadas, de frente, abrindo um caderno de capa verde-limão no colo, curiosa, com a língua no canto da boca.
2. Em cima, à direita: ajoelhada, de lado, virada para a esquerda, segurando uma régua de madeira com as duas mãos e empurrando para cima, com a ponta dela, alguma coisa na altura dos olhos, concentrada.
3. Embaixo, à esquerda: escorregando de meia, de lado, virada para a direita, com os braços abertos como um surfista, sem os tênis (os tênis roxos pendurados no pescoço pelos cadarços), rindo.
4. Embaixo, à direita: de lado, virada para a esquerda, pintando com um pincel grosso numa parede que não aparece, com uma lata de tinta branca na outra mão, sorrindo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 4. Nina: poses 4 (a segunda-feira)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-poses-4.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 0:08 e 2:12 (correndo), 1:57 (comendo pão de queijo), 2:22 (inocente na fila) e 2:32 (voltando para casa).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. Em cima, à esquerda: andando de lado, virada para a direita, com uma mochila laranja nas costas, calma, com cara de nada.
2. Em cima, à direita: de frente, parada, com a mochila laranja nas costas e as mãos para trás, assobiando e olhando para cima, com cara de inocente.
3. Embaixo, à esquerda: de frente, comendo um pão de queijo dourado com as duas mãos, de olhos fechados, feliz.
4. Embaixo, à direita: correndo, de lado, virada para a direita, olhando para trás por cima do ombro, rindo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 5. Nina: poses 5 (os sustos e a vitória)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-poses-5.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 0:39 (na ponta dos pés), 0:58 (pulo de susto), 1:42 (escondendo o rosto) e 1:54 (comemorando).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. Em cima, à esquerda: de corpo inteiro, virada para a esquerda, escondendo o rosto vermelho com as duas mãos, de vergonha, com os ombros encolhidos.
2. Em cima, à direita: andando na ponta dos pés, de lado, virada para a direita, com o dedo na frente da boca pedindo silêncio, com cara de travessa.
3. Embaixo, à esquerda: dando um pulo de susto, de frente, com os braços e as pernas abertos no ar, os olhos enormes, o cabelo liso todo arrepiado e o boné quase caindo (engraçado).
4. Embaixo, à direita: pulando de alegria, de frente, com os dois punhos para o alto e a boca aberta de festa.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 6. Nina: expressões 1 (a trolagem)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-expr-1.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 0:17 (convencida), 0:18 e 1:24 (rindo), 1:12 (cara de nada) e 1:49 (travessa).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Se houver uma imagem anexada, ela é exatamente a personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: travessa, com um sorriso de lado, uma sobrancelha levantada e esfregando as mãos.
2. Em cima, à direita: convencida, de nariz empinado, olhos fechados e braços cruzados.
3. Embaixo, à esquerda: rindo alto, de boca bem aberta, apontando para a frente.
4. Embaixo, à direita: cara de nada: olhos meio fechados, boca reta e sobrancelhas retas.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 7. Nina: expressões 2 (o susto e a vergonha)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-expr-2.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 0:24 e 2:04 (sorriso doce), 1:28, 1:42 e 2:04 (vermelha), 1:45 (olhos arregalados) e 2:12 (assustada).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Se houver uma imagem anexada, ela é exatamente a personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: assustada, com os olhos enormes, a boca aberta num grito e as duas mãos para cima.
2. Em cima, à direita: envergonhada, com o rosto todo vermelho, olhando para o lado e cobrindo metade do rosto com a mão.
3. Embaixo, à esquerda: olhos arregalados de quem descobriu uma coisa, com a boca em forma de O e um dedo levantado.
4. Embaixo, à direita: sorriso doce e tímido, com as bochechas rosadas, olhando para baixo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 8. Nina: expressões 3 (o fim de semana e o empate)

Salve como `roteiros/s04-preso-no-armario/imagens/nina-expr-3.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 0:05 (piscando), 0:48 (desconfiada), 2:30 (bocejando) e 2:40 (sorriso largo).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Se houver uma imagem anexada, ela é exatamente a personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: bocejando, de olhos fechados, com a mão na frente da boca, o cabelo liso bagunçado e o boné torto.
2. Em cima, à direita: sorriso largo e feliz, de olhos fechados, mostrando os dentes.
3. Embaixo, à esquerda: desconfiada, olhando de lado, com os olhos apertados e a boca torta.
4. Embaixo, à direita: piscando um olho e mostrando a ponta da língua, com cara de trolagem.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Parte 2. O Seu Gervásio e as mães

### 9. Seu Gervásio: poses

Salve como `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`. Não anexe nada. É a referência dele. Entra em: 0:52 (andando e passando o cadeado), 2:08 (andando), 2:15 (abrindo a porta) e 2:26 (coberto de balões).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulto (um pouco mais alto que as crianças), baixinho e redondo; cabelo grisalho ralo e bigode grosso grisalho; pele bege-rosada; macacão azul de zelador, um chaveiro enorme de argola na cintura, cheio de chaves, e botinas marrons.

1. Em cima, à esquerda: de lado, virado para a esquerda, passando um cadeado num trinco que não aparece, cantarolando de olhos fechados, com notas musicais pequenas em volta da cabeça.
2. Em cima, à direita: andando de lado, virado para a direita, girando o chaveiro enorme no dedo, tranquilo.
3. Embaixo, à esquerda: de lado, virado para a direita, girando uma chave numa fechadura que não aparece, cantarolando.
4. Embaixo, à direita: de frente, coberto de balões coloridos grudados no corpo inteiro, só com o rosto de fora, confuso, coçando a cabeça.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 10. Seu Gervásio: expressões

Salve como `roteiros/s04-preso-no-armario/imagens/gervasio-expr.png`. Anexe `roteiros/s04-preso-no-armario/imagens/gervasio-poses.png`. Entra em: 2:08 (bocejando), 2:15 (cantarolando), 2:19 (surpreso) e 2:26 ("foi fantasma").

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulto (um pouco mais alto que as crianças), baixinho e redondo; cabelo grisalho ralo e bigode grosso grisalho; pele bege-rosada; macacão azul de zelador, um chaveiro enorme de argola na cintura, cheio de chaves, e botinas marrons. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: cantarolando de olhos fechados, com a boca em forma de O e notas musicais pequenas em volta.
2. Em cima, à direita: bocejando, sonolento, com os olhos quase fechados e a mão na frente da boca.
3. Embaixo, à esquerda: surpreso, com os olhos arregalados, o bigode arrepiado e um balão estourando bem na frente do nariz, com pedacinhos coloridos voando.
4. Embaixo, à direita: convencido e confuso, com o dedo no queixo, olhando para cima, com um balão amarelo preso no cabelo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 11. As mães: no quintal

Salve como `roteiros/s04-preso-no-armario/imagens/maes-quintal.png`. Anexe `roteiros/s04-preso-no-armario/imagens/antigas/maes-quintal-mae-antiga.png` (só para a mãe do Kromo ficar igual; **a mãe da Nina muda**, para combinar com a Nina nova). Entra em: 0:59 (de costas uma para a outra) e 1:02 (tranquilas). São duas personagens, duas em cada linha da grade.

```
Folha de personagem com 4 desenhos de duas personagens, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

A mãe do Kromo é exatamente a mulher da esquerda da imagem anexada. A mulher da direita da imagem anexada NÃO serve: a mãe da Nina é outra, descrita abaixo.

As personagens: à esquerda (em cima e embaixo), a mãe do Kromo: mulher de uns 38 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; pele morena clara, cabelo preto ondulado até os ombros, preso com uma faixa verde-limão; brincos de argola pequenos; camiseta amarela, avental verde-limão liso, calça jeans e chinelos; à direita (em cima e embaixo), a mãe da Nina: mulher de uns 38 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; pele bege-clara, com sardas marrons pequenas nas bochechas e no nariz (iguais às da filha); cabelo preto, liso e comprido, com uma franja reta e lisa, preso num rabo de cavalo baixo com um lenço vermelho; sobrancelhas pretas grossas; brincos de bolinha dourados; blusa laranja, calça jeans e sandálias vermelhas. Nada de cabelo crespo, nada de coque e nada de roxo nela.

1. Em cima, à esquerda: a mãe do Kromo, de lado, virada para a esquerda, de braços cruzados e nariz empinado, emburrada.
2. Em cima, à direita: a mãe da Nina, de lado, virada para a direita, de braços cruzados e nariz empinado, emburrada.
3. Embaixo, à esquerda: a mãe do Kromo, tranquila, regando uma planta com um regador verde, cantarolando.
4. Embaixo, à direita: a mãe da Nina, tranquila, pendurando uma toalha num varal que não aparece, sorrindo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 12. As mães: no portão

Salve como `roteiros/s04-preso-no-armario/imagens/maes-portao.png`. Anexe `roteiros/s04-preso-no-armario/imagens/maes-quintal.png`. Entra em: 2:40 e 2:43 ("Como foi o fim de semana?").

```
Folha de personagem com 4 desenhos de duas personagens, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

As personagens: as duas da imagem anexada, exatamente iguais: à esquerda (em cima e embaixo), a mãe do Kromo: mulher de uns 38 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; pele morena clara, cabelo preto ondulado até os ombros, preso com uma faixa verde-limão; brincos de argola pequenos; camiseta amarela, avental verde-limão liso, calça jeans e chinelos; à direita (em cima e embaixo), a mãe da Nina: mulher de uns 38 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; pele bege-clara, com sardas marrons pequenas nas bochechas e no nariz (iguais às da filha); cabelo preto, liso e comprido, com uma franja reta e lisa, preso num rabo de cavalo baixo com um lenço vermelho; sobrancelhas pretas grossas; brincos de bolinha dourados; blusa laranja, calça jeans e sandálias vermelhas. Nada de cabelo crespo, nada de coque e nada de roxo nela.

1. Em cima, à esquerda: a mãe do Kromo, de frente, com as mãos na cintura e uma sobrancelha levantada, perguntando, curiosa e sorridente.
2. Em cima, à direita: a mãe da Nina, de frente, com as mãos na cintura e uma sobrancelha levantada, perguntando, curiosa e sorridente.
3. Embaixo, à esquerda: a mãe do Kromo, de frente, enxugando um prato com um pano de prato, olhando de lado, desconfiada de brincadeira.
4. Embaixo, à direita: a mãe da Nina, de frente, segurando uma xícara de café, olhando de lado, desconfiada de brincadeira.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Parte 3. O Kromo: nada para gerar

O Kromo usa só as imagens que já temos [usuário, 05/12/2026]. Estas peças
saem de `producao/avatar/oficial/`: as expressões são recortadas das folhas
oficiais pelo `ferramentas/avatar_pecas.py` (lista `FOLHAS`, com os nomes
`expressao-...`), e as poses são as imagens soltas (`pose-...`). O Kromo
zumbi (pele verde) e o Kromo pequeno das lembranças do vídeo 01 não entram.

| Peça oficial | Onde entra no S04 |
|---|---|
| `expressao-confiante` | 0:03 (a trolagem) |
| `expressao-bravo` | 0:23 ("Pra ela.") |
| `expressao-apaixonado` | 0:24 e 2:07 |
| `expressao-envergonhado` | 1:28 (o banheiro) |
| `expressao-surpreso` | 1:34 (sem mexer o braço) |
| `expressao-chorando` | 1:39 ("NÃO ABRE!") |
| `expressao-assustado` | 2:12 (a gente tava frito) |
| `expressao-feliz` | 2:40 (empate) |
| `expressao-piscando` | 2:48 ("Normal.", o último plano) |
| `pose-01-andando` | 0:18, 2:22 e 2:32 |
| `pose-02-correndo` | 0:08, 0:39, 1:59 e 2:19 |
| `pose-04-apontando` | 0:42 ("Calma: não era armário de aluno") |
| `pose-05-bracos-cruzados` | 1:22 ("Só tava protegendo você") |
| `pose-06-pulando` | 0:58 (o susto) e 1:54 (livres) |
| `pose-09-caido` | 1:08 (a bola na cabeça) |
| `pose-12-comendo-coxinha` | 1:57 (a coxinha passa por pão de queijo: é redonda e dourada) |
| `pose-14-joinha` | 2:35 (o placar empatado) |

**O que a história pede e as peças oficiais não têm** (e o que entra no
lugar):

| A história pede | No lugar |
|---|---|
| sorriso amarelo (0:03) | `expressao-confiante` (sorriso travesso de lado) |
| desconfiado, ao lado da Nina (0:08) | os dois correndo, `pose-02-correndo` |
| apertando a campainha, rindo (0:10) | a cena completa `cena-campainha` |
| abraçando o caderno (0:27) | o caderno fechado (`objetos-caderno` 1), bem de perto |
| enchendo balões, entrando no armário, empurrando a porta, gritando, abraçado à Nina, sentado rindo, ela no ombro dele, deitado na quadra, escorregando sob os balões, na fila de mochila, dormindo na carteira, no portão | as cenas completas (anexando a folha de 4 vistas) |
| dedo para cima, explicando (0:42) | `pose-04-apontando` |
| apavorado (0:58, 2:12) | `pose-06-pulando` (pulo de susto) e `expressao-assustado` |
| tonto (1:08) | `pose-09-caido` |
| pose de corajoso (1:22) | `pose-05-bracos-cruzados` |
| duro, segurando a respiração (1:34) | `expressao-surpreso` |
| desesperado (1:39) | `expressao-chorando` |
| escorregando de meia (1:59, 2:19) | `pose-02-correndo`, ao lado da Nina escorregando |
| sorriso inocente (2:48) | `expressao-piscando` (uma piscada para quem assiste) |

Se o usuário quiser essas poses e expressões que faltam no Kromo, elas
viram um pedido novo de imagens oficiais (`producao/avatar/`), que serve
para todos os vídeos, e não uma folha só deste Short. [proposta]

## Parte 4. Os cenários vazios (em pé)

O primeiro é a referência de estilo dos cenários da escola: anexe-o nos outros da escola.

### 13. O corredor do armário, de dia

Salve como `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Não anexe nada. Entra em: 0:39 a 0:42, 0:52, 1:54, 2:12 a 2:26. É também a base da 1ª imagem do Short (a cena 34), a mais clara.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

O corredor de uma escola, de frente, em perspectiva até o fundo, em pé (retrato), visto na altura dos olhos de uma criança, com armários de blocos coloridos dos dois lados (azul, amarelo e laranja) e o chão xadrez brilhando. Na parede da esquerda, um pouco para dentro da imagem, a porta alta de madeira pintada de azul de um armário grande de material, de uma folha só, com um trinco de metal e um cadeado aberto pendurado nele e uma fresta fininha na beirada da porta. Na parede da direita, em frente, um pouco para dentro da imagem, a porta da sala dos professores, de madeira clara com uma janelinha de vidro. No fim do corredor, janelas com sol, bem claro. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 14. O corredor do armário, de noite

Salve como `roteiros/s04-preso-no-armario/imagens/c-corredor-noite.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 0:56 (a escola apaga), 1:20 (o Turbinho) e 1:59 (a corrida de meia).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use a imagem anexada como referência exata do estilo. O mesmo corredor da imagem anexada, de noite, com as luzes apagadas, em pé (retrato), visto na altura dos olhos de uma criança: a luz azul-arroxeada da lua entra pelas janelas do fundo e faz faixas no chão xadrez; uma luzinha verde de saída de emergência, sem letras, brilha no alto. A porta azul do armário grande continua na parede da esquerda, agora fechada, com o cadeado trancado no trinco; a porta da sala dos professores continua na direita. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 15. O armário por dentro, de luz acesa

Salve como `roteiros/s04-preso-no-armario/imagens/c-armario-luz.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 0:43 a 0:48 (o armário do material).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. Por dentro do armário grande do material de educação física de uma escola, do tamanho de um quarto, em pé (retrato), visto na altura dos olhos de uma criança: prateleiras de blocos com bolas coloridas, cones laranja, cordas de pular e bambolês; colchonetes azuis empilhados do lado esquerdo; uma lâmpada redonda acesa no teto, com luz quente; uma grade de ventilação quadrada no alto da parede. No fundo, no meio, a porta de madeira vista por dentro, fechada, com duas dobradiças grandes de metal bem à vista do lado de dentro, uma no alto e uma embaixo. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 16. O armário por dentro, só com a lanterna

Salve como `roteiros/s04-preso-no-armario/imagens/c-armario-lanterna.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-armario-luz.png`. Entra em: 0:58 e 1:05 a 1:22 (a primeira noite).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use a imagem anexada como referência exata do estilo. O mesmo armário da imagem anexada, de noite, com a lâmpada do teto apagada, em pé (retrato), visto na altura dos olhos de uma criança: a única luz é o círculo quente de uma lanterna deitada no chão, apontada para a parede, e um fio de luar azul-arroxeado que entra pela grade de ventilação no alto. As bolas, os cones e os colchonetes continuam no lugar, com sombras coloridas, azuis e roxas, nunca pretas. A porta do fundo, com as duas dobradiças por dentro, continua fechada. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 17. O armário por dentro, de dia, com o sol pela grade

Salve como `roteiros/s04-preso-no-armario/imagens/c-armario-sol.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-armario-luz.png`. Entra em: 1:25 a 1:52 (o sábado: horas 15 a 23).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. O mesmo armário da imagem anexada, de dia, com a lâmpada do teto apagada, em pé (retrato), visto na altura dos olhos de uma criança: raios de sol entram pela grade de ventilação no alto e fazem listras de luz amarela no ar e nos colchonetes. Os colchonetes azuis estão no chão, arrumados como uma cama, com uma lanterna apagada e um pacote de bolacha vazio em cima. A porta do fundo, com as duas dobradiças grandes por dentro, bem à vista, continua fechada. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 18. A sala dos professores cheia de balões

Salve como `roteiros/s04-preso-no-armario/imagens/c-sala-prof.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 0:33 a 0:37 (a trolagem).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. A sala dos professores da mesma escola, em pé (retrato), visto na altura dos olhos de uma criança, de dentro: uma mesa comprida de reunião com cadeiras, uma garrafa de café e xícaras, uma janela com sol; a sala está cheia de balões coloridos (vermelhos, amarelos, verdes, azuis e laranja) do chão até o teto, apertados uns nos outros, como uma piscina de bolinhas no ar. Os balões são lisos, sem nada escrito. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 19. O quarto do Kromo, com a porta de cabeça para baixo

Salve como `roteiros/s04-preso-no-armario/imagens/c-quarto-porta.png`. Não anexe nada. Entra em: 0:14 (a trolagem da porta).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

O quarto de um menino de 11 anos, em pé (retrato), visto na altura dos olhos de uma criança: uma cama com colcha verde-limão, uma estante com brinquedos de blocos e uma janela com sol. Na parede do fundo, no meio, a porta do quarto, de madeira branca, montada de cabeça para baixo: a maçaneta lá em cima, perto do teto, e as dobradiças do lado errado; um pôster liso, sem desenho e sem letras, colado de ponta-cabeça na porta. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 20. A rua do muro (as duas casas)

Salve como `roteiros/s04-preso-no-armario/imagens/c-rua-muro.png`. Não anexe nada. Entra em: 0:05 a 0:29 (a rivalidade e o placar) e 2:32 a 2:35 (a volta e o empate).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Uma rua tranquila de bairro, em pé (retrato), visto da calçada, na altura dos olhos de uma criança: duas casinhas de blocos lado a lado, a da esquerda verde-clara e a da direita lilás, separadas por um muro baixo de tijolinhos. Bem no meio do muro, na altura dos olhos, um retângulo pintado de branco, liso, sem nada escrito (o placar entra na edição). Árvores de blocos, céu azul e nuvens fofas no alto. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 21. Os dois portões

Salve como `roteiros/s04-preso-no-armario/imagens/c-portoes.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-rua-muro.png`. Entra em: 2:40 a 2:48 ("Como foi o fim de semana?").

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. As mesmas duas casas da imagem anexada, mais de perto, em pé (retrato), visto da calçada, na altura dos olhos de uma criança: o portãozinho baixo de grade verde da casa da esquerda e o portãozinho baixo de grade roxa da casa da direita, um de cada lado do muro de tijolinhos; o retângulo branco do muro, liso, sem nada escrito, aparece no meio, no alto; flores nos canteiros. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 22. Os dois quintais, de cima do muro

Salve como `roteiros/s04-preso-no-armario/imagens/c-quintais.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-rua-muro.png`. Entra em: 0:59 a 1:04 (as mães que não se falam).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. Os quintais das mesmas duas casas da imagem anexada, vistos de cima do muro, em pé (retrato), na altura dos olhos de uma criança em pé no muro: o muro de tijolinhos desce bem no meio da imagem, de cima a baixo, separando os dois quintais; à esquerda, um quintal com vasos de plantas e um regador; à direita, um quintal com um varal de roupas coloridas; uma mangueira verde enrolada no chão, bem em cima do muro. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 23. A cantina, de noite

Salve como `roteiros/s04-preso-no-armario/imagens/c-cantina-noite.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 1:57 (o pão de queijo).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use a imagem anexada como referência exata do estilo. A cantina da mesma escola, de noite, em pé (retrato), visto na altura dos olhos de uma criança, de dentro: mesas compridas de blocos, bandejas coloridas empilhadas, um balcão de comida e, no fundo, um forno de metal com a luzinha de dentro acesa, quentinha; pela janela, a lua e as estrelas. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 24. A quadra, de noite, olhando para o céu

Salve como `roteiros/s04-preso-no-armario/imagens/c-quadra-noite.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 2:00 (domingo à noite).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use a imagem anexada como referência exata do estilo. A quadra da escola, de noite, em pé (retrato), vista do chão, olhando para cima: no alto, um céu azul-arroxeado enorme, cheio de estrelas e com uma lua cheia; embaixo, só a beirada da quadra pintada de verde e laranja e as tabelas de basquete contra o céu, uma de cada lado, um pouco para dentro da imagem. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 25. O portão da escola, de manhã cedo

Salve como `roteiros/s04-preso-no-armario/imagens/c-portao-manha.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 2:08 (o carro do zelador) e 2:22 (a fila).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. A calçada na frente do portão da mesma escola, de manhã cedo, em pé (retrato), visto na altura dos olhos de uma criança: o portão de grade azul aberto, o prédio amarelo da escola ao fundo, árvores de blocos e a rua na frente, livre para um carro parar. Um sino de escola de metal pendurado no alto do portão. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 26. A sala de aula

Salve como `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 2:30 (dormindo em todas as aulas).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. Uma sala de aula da mesma escola, em pé (retrato), visto na altura dos olhos de uma criança, de dentro: carteiras de blocos dos dois lados, uma lousa verde lisa e sem nada escrito no fundo, a mesa da professora com uma maçã e janelas grandes com sol. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Parte 5. Os objetos (fundo transparente)

### 27. O cadeado

Salve como `roteiros/s04-preso-no-armario/imagens/cadeado.png`. Não anexe nada. Entra em: 0:00 e 0:55 (bem de perto, soco forte) e 1:52 (balançando).

```
Um cadeado grande de metal prateado, trancado, preso num trinco de metal com um pedacinho de madeira azul, sozinho, visto de frente, bem de perto, inteiro dentro da imagem, com margem em volta. Brilhando, com estrelinhas de brilho no metal. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 28. A dobradiça

Salve como `roteiros/s04-preso-no-armario/imagens/dobradica.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-armario-luz.png`. Entra em: 1:47 ("as dobradiças estão do lado de dentro").

```
Uma dobradiça grande de metal, igual às da porta da imagem anexada, presa num pedaço de porta de madeira azul, com o pino comprido de cabeça redonda bem à vista, sozinho, visto de frente, bem de perto, inteiro dentro da imagem, com margem em volta. Um brilho de luz quente de lanterna batendo no pino. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 29. Folha de objetos: o caderno, a lanterna e a régua

Salve como `roteiros/s04-preso-no-armario/imagens/objetos-caderno.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`. Entra em: 0:27 e 1:36 (o caderno fechado), 1:39 e 1:40 (aberto), 1:15 e 1:47 (a lanterna) e 1:25 (a régua).

```
Folha de objetos com 4 desenhos, numa grade de 2 por 2, cada objeto sozinho e inteiro dentro do seu quarto da imagem, visto de frente, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

1. Em cima, à esquerda: um caderno fechado de capa verde-limão, com um adesivo redondo de uma carinha de zumbi fofa, sem letras.
2. Em cima, à direita: o mesmo caderno, aberto, visto de cima: nas duas páginas, desenhos a lápis, com um pouco de cor, da menina da imagem anexada (de skate, rindo, pulando um muro), com corações pequenos em volta; nenhuma letra e nenhum número.
3. Embaixo, à esquerda: uma lanterna amarela acesa, de lado, com um feixe de luz quente saindo da frente.
4. Embaixo, à direita: uma régua de madeira clara, comprida, só com tracinhos, sem números.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 29b. O caderno aberto, com a Nina nova (refazer o desenho 2 da folha 29)

Salve como `roteiros/s04-preso-no-armario/imagens/caderno-aberto.png`. Anexe `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` (**a Nina nova**, de boné vermelho; gere depois dela). Entra em: 1:39 e 1:40 (o caderno aberto). O desenho 2 da folha 29 que chegou em 05/12/2026 tem a Nina antiga (cabelo crespo de coques) e não se usa; os outros 3 desenhos da folha valem.

```
Um caderno aberto, de capa verde-limão e espiral amarela, visto de cima, reto, sozinho, inteiro dentro da imagem, com margem em volta. Nas duas páginas, desenhos a lápis, com um pouco de cor, da menina da imagem anexada, exatamente ela: cabelo preto, liso e comprido, com franja reta, boné vermelho liso virado para trás, sardas nas bochechas; na página da esquerda, ela de skate, rindo; na da direita, ela pulando um muro de tijolinhos; corações pequenos desenhados em volta. Nenhuma letra e nenhum número. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 30. Folha de objetos: o que tinha no armário

Salve como `roteiros/s04-preso-no-armario/imagens/objetos-armario.png`. Não anexe nada. Entra em: 0:46 (a lâmpada e a grade), 1:08 (a bola) e 1:25 (a bolacha).

```
Folha de objetos com 4 desenhos, numa grade de 2 por 2, cada objeto sozinho e inteiro dentro do seu quarto da imagem, visto de frente, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

1. Em cima, à esquerda: meio pacote de bolacha recheada aberto, liso, laranja, sem letras, com bolachas redondas saindo e migalhas em volta.
2. Em cima, à direita: uma bola de basquete laranja, com linhas pretas.
3. Embaixo, à esquerda: uma grade de ventilação quadrada de metal, com fendas, e um raio de luz passando por ela.
4. Embaixo, à direita: uma lâmpada redonda acesa, pendurada por um fio, com luz quente em volta.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 31. Folha de objetos: a campainha, o pão de queijo e os balões

Salve como `roteiros/s04-preso-no-armario/imagens/objetos-casa-escola.png`. Não anexe nada. Entra em: 0:10 (a campainha), 1:57 (o pão de queijo), 2:19 (os balões e o balão estourando).

```
Folha de objetos com 4 desenhos, numa grade de 2 por 2, cada objeto sozinho e inteiro dentro do seu quarto da imagem, visto de frente, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

1. Em cima, à esquerda: um botão de campainha redondo, branco, numa plaquinha de parede verde-clara, com uma nuvenzinha verde-clara de pum saindo dele, de brincadeira.
2. Em cima, à direita: uma assadeira de metal com uns 12 pães de queijo dourados e quentinhos, com fumacinha subindo.
3. Embaixo, à esquerda: um balão vermelho estourando, com pedacinhos de borracha voando e estrelinhas de impacto em volta.
4. Embaixo, à direita: um cacho de balões coloridos (vermelho, amarelo, verde, azul e laranja) flutuando, presos por fitas.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 32. O Turbinho, o aspirador robô

Salve como `roteiros/s04-preso-no-armario/imagens/turbinho.png`. Não anexe nada. Entra em: 1:20 (era o Turbinho).

```
Um aspirador robô redondo e baixinho, cinza-claro, com uma luz vermelha piscando na frente e duas escovinhas girando embaixo, sozinho, visto de três quartos, inteiro dentro da imagem, com margem em volta. Fofo e engraçado, com linhas de movimento atrás, como se estivesse andando. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 33. O carro do zelador

Salve como `roteiros/s04-preso-no-armario/imagens/carro-zelador.png`. Não anexe nada. Entra em: 2:08 (o carro parou na frente da escola).

```
Um carrinho pequeno, velho e redondo, azul-claro, com um amassadinho na porta e uma fumacinha saindo do escapamento, sozinho, visto de lado, virado para a direita, inteiro dentro da imagem, com margem em volta. Sem placa, sem marca e sem letras. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Parte 6. As cenas completas (em pé, por último)

O Kromo aparece em quase todas: anexe `producao/avatar/oficial/folha-4-vistas.png` (a referência exata dele) e a `nina-poses-1.png`, além do cenário indicado.

### 34. Os olhos na fresta (o 1º quadro)

Salve como `roteiros/s04-preso-no-armario/imagens/cena-fresta.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 0:00 (o primeiro quadro do Short: a imagem mais clara).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O corredor da escola de dia, bem claro, em pé (retrato), visto na altura dos olhos de uma criança, de frente para a porta azul alta do armário grande de material, que ocupa o meio da imagem, trancada com um cadeado grande no trinco. Pela fresta fina da porta entreaberta, dois pares de olhos espiam para fora, um em cima do outro, no terço de cima da imagem: em cima, o olho e um pedaço do capuz de cabeça de zumbi verde-limão do Kromo; embaixo, o olho, as sardas da bochecha e um pedaço da aba do boné vermelho e do cabelo preto liso da Nina. Os dois de olhos arregalados, engraçados. O Kromo é menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde. A Nina é menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 35. A campainha de pum

Salve como `roteiros/s04-preso-no-armario/imagens/cena-campainha.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-rua-muro.png`. Entra em: 0:10.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O portão da casa lilás da imagem anexada, de dia, em pé (retrato), visto na altura dos olhos de uma criança. No meio da largura, com a cabeça no terço de cima, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); ele aperta o botão da campainha do portão com um dedo e ri de olhos fechados, segurando a barriga; uma nuvenzinha verde-clara de pum sai da campainha, de brincadeira. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 36. Enchendo os mil balões

Salve como `roteiros/s04-preso-no-armario/imagens/cena-baloes.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-sala-prof.png`. Entra em: 0:35.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. A sala dos professores da imagem anexada, de dia, em pé (retrato), visto na altura dos olhos de uma criança, com balões coloridos até a metade da altura da sala. No meio da largura, com as cabeças no terço de cima, os dois, lado a lado, enchendo balões com a boca, de bochechas infladas, rindo com os olhos: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Os balões são lisos, sem nada escrito. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 37. Entrando no armário

Salve como `roteiros/s04-preso-no-armario/imagens/cena-entrando.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 0:39 (o 2º corte).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O corredor da imagem anexada, de dia, em pé (retrato), visto por trás dos dois, na altura dos olhos de uma criança: a porta azul alta do armário grande de material está aberta no meio da imagem, mostrando por dentro bolas e cones; os dois entram na ponta dos pés, de costas para quem vê, olhando para trás por cima do ombro, travessos, com o dedo na frente da boca: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 38. A professora com a pizza, vista pela fresta

Salve como `roteiros/s04-preso-no-armario/imagens/cena-pizza.png`. Anexe `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 0:48. Ninguém da história aparece: é o que os dois veem pela fresta.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo e do lugar. O corredor da imagem anexada, de dia, em pé (retrato), visto em primeira pessoa pela fresta de uma porta: as beiradas da esquerda e da direita da imagem são a madeira azul da porta, desfocada, e no meio, pela fresta, aparece o corredor. No meio da largura, de costas, indo embora pelo corredor, três professores adultos com cabeça e corpo de blocos e rosto 2D simples de desenho, com tons de pele de gente de verdade (bege-rosado, morena clara e marrom-escuro), nenhum amarelo; a professora do meio, de cabelo castanho preso e vestido amarelo, leva no alto, feliz, uma caixa de pizza lisa, sem letras, com um laço vermelho; os outros dois olham para a caixa com fome. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 39. Empurrando a porta

Salve como `roteiros/s04-preso-no-armario/imagens/cena-empurrando.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-armario-lanterna.png`. Entra em: 1:05 (hora um).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O armário da imagem anexada, de noite, só com a luz da lanterna, em pé (retrato), visto de lado, na altura dos olhos de uma criança. Os dois empurram a porta de madeira do fundo com as mãos e o ombro, fazendo muita força, de olhos apertados e bochechas vermelhas; a porta não se mexe; as cabeças no terço de cima: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 40. Gritando socorro

Salve como `roteiros/s04-preso-no-armario/imagens/cena-gritando.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-armario-lanterna.png`. Entra em: 1:10 (hora três).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O armário da imagem anexada, de noite, só com a luz da lanterna, em pé (retrato), visto de baixo para cima. No meio da largura, com as cabeças no terço de cima, os dois, lado a lado, gritando para cima com as mãos em volta da boca, de olhos fechados; ondinhas de som saindo das bocas: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 41. Abraçados de medo

Salve como `roteiros/s04-preso-no-armario/imagens/cena-abracados.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-armario-lanterna.png`. Entra em: 1:18 (com tremor na montagem).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O armário da imagem anexada, de noite, só com a luz da lanterna, em pé (retrato), visto na altura dos olhos de uma criança. No meio da largura, com as cabeças no terço de cima, os dois sentados no colchonete, abraçados de lado, tremendo, de olhos arregalados e dentes batendo, olhando para a porta; linhas de tremor em volta; engraçado, não triste: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). A porta do fundo treme, com linhas de pancada, como se alguém batesse do outro lado. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 42. Parando de brigar

Salve como `roteiros/s04-preso-no-armario/imagens/cena-conversa.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-armario-sol.png`. Entra em: 1:30.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O armário da imagem anexada, de dia, com os raios de sol entrando pela grade, em pé (retrato), visto na altura dos olhos de uma criança. No meio da largura, com as cabeças no terço de cima, os dois sentados de pernas cruzadas nos colchonetes, de frente um para o outro, rindo juntos de olhos fechados, dividindo bolachas: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 43. Ela dormiu no meu ombro

Salve como `roteiros/s04-preso-no-armario/imagens/cena-ombro.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-armario-sol.png`. Entra em: 1:32 (hora vinte).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O armário da imagem anexada, de dia, com os raios de sol entrando pela grade, em pé (retrato), visto de frente, na altura dos olhos de uma criança. No meio da largura, com as cabeças no terço de cima, os dois sentados lado a lado, encostados nos colchonetes: à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis), dormindo com a cabeça encostada no ombro dele, de boca aberta; à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde), duro feito uma estátua, de olhos arregalados para a frente, sem mexer o braço, com as bochechas rosadas e uma gota de suor. Sem beijo; os dois só sentados. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 44. A porta saiu inteira

Salve como `roteiros/s04-preso-no-armario/imagens/cena-saindo.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 1:52 (a porta saiu, com o cadeado ainda trancado).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O corredor da imagem anexada, de dia, vazio e silencioso, em pé (retrato), visto na altura dos olhos de uma criança. Na parede da esquerda, um pouco para dentro da imagem, o vão do armário grande sem a porta; a porta azul inteira, solta, está encostada na parede ao lado, com o cadeado ainda trancado no trinco. No meio da largura, com as cabeças no terço de cima, os dois saem do vão andando, triunfantes, de queixo erguido, em câmera lenta: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde), segurando uma lanterna; à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis), segurando uma régua como uma espada. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 45. Deitados na quadra, vendo as estrelas

Salve como `roteiros/s04-preso-no-armario/imagens/cena-quadra.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-quadra-noite.png`. Entra em: 2:00 (o 2º corte).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. A quadra da escola, de noite, em pé (retrato), vista de cima para baixo, bem do alto: os dois deitados de costas no chão da quadra pintado de verde, lado a lado, com as cabeças no terço de cima, olhando para o céu, sorrindo, com as mãos atrás da cabeça; um pouco de espaço entre os dois; estrelas refletindo no chão: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Sem beijo. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 46. A cascata de mil balões

Salve como `roteiros/s04-preso-no-armario/imagens/cena-cascata.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png`. Entra em: 2:17 (com tremor na montagem).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O corredor da imagem anexada, de manhã, em pé (retrato), visto de frente, na altura dos olhos de uma criança: a porta da sala dos professores está aberta e uma cascata enorme de balões coloridos desce pelo corredor como uma onda, enchendo o alto do corredor, acima das cabeças, e rolando pelo chão dos lados. Logo abaixo da onda de balões, no meio da largura, com as cabeças no terço de cima, os dois escorregam de meia pelo chão encerado, vindo para a frente, de braços abertos como surfistas, rindo: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis), com os tênis roxos pendurados no pescoço. Os balões são lisos, sem nada escrito. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 47. Na fila, como quem acabou de chegar

Salve como `roteiros/s04-preso-no-armario/imagens/cena-fila.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-portao-manha.png`. Entra em: 2:22 (o 2º corte).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O portão da escola da imagem anexada, de manhã cedo, em pé (retrato), visto na altura dos olhos de uma criança. Uma fila de alunos de uns 11 anos, de mochila, com cabeça e corpo de blocos e rosto 2D simples de desenho, com tons de pele de gente de verdade, do bege-rosado ao marrom-escuro, nenhum amarelo. No meio da largura, na frente da fila, com as cabeças no terço de cima, os dois de mochila nas costas, de mãos para trás, assobiando e olhando para o céu com cara de inocentes, com os cabelos meio despenteados e um balão pequeno grudado nas costas de cada um: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 48. Dormindo em todas as aulas

Salve como `roteiros/s04-preso-no-armario/imagens/cena-dormindo.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png`. Entra em: 2:30.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. A sala de aula da imagem anexada, de dia, em pé (retrato), visto na altura dos olhos de uma criança. No meio da largura, os dois sentados em carteiras vizinhas, dormindo de cabeça deitada nos braços em cima da carteira, com a boca aberta e bolhinhas de ronco saindo do nariz: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Atrás, outros alunos de uns 11 anos, com tons de pele de gente de verdade, olham para os dois e cochicham. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 49. Voltando juntos para casa

Salve como `roteiros/s04-preso-no-armario/imagens/cena-volta.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png` e `roteiros/s04-preso-no-armario/imagens/c-rua-muro.png`. Entra em: 2:32.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. A rua do muro da imagem anexada, de dia, em pé (retrato), vista por trás dos dois, na altura dos olhos de uma criança. No meio da largura, os dois andam lado a lado pela calçada, de costas, de mochila, sem falar nada, cada um olhando para um lado, com as cabeças no terço de cima e uma distância pequena entre eles: à esquerda, o Kromo (exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde); à direita, a Nina (exatamente a menina da folha de poses dela anexada, sem mudar nada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis). Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 50. Cada um no seu portão

Salve como `roteiros/s04-preso-no-armario/imagens/cena-portoes.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`, `roteiros/s04-preso-no-armario/imagens/nina-poses-1.png`, `roteiros/s04-preso-no-armario/imagens/c-portoes.png` e `roteiros/s04-preso-no-armario/imagens/maes-portao.png`. Entra em: 2:43 (o 3º corte). **Refazer (05/12/2026):** a que chegou tem a mãe antiga da Nina (coque e blusa roxa); gere depois da folha 12 nova.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. Os dois portões da imagem anexada, de dia, em pé (retrato), visto da calçada, na altura dos olhos de uma criança. O Kromo no portão verde, à esquerda, e a Nina no portão roxo, à direita, os dois um pouco para dentro da imagem, de frente, olhando um para o outro de canto de olho, com um sorrisinho segurado; atrás de cada um, a mãe dele ou dela, na porta da casa, curiosa. O Kromo: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: a pele é morena clara, nunca verde. A Nina: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto, liso e comprido, solto até os ombros, com uma franja reta e lisa, saindo por baixo de um boné vermelho liso, sem desenho e sem logotipo, usado virado para trás (a aba para trás, na nuca); pele bege-clara; sardas marrons pequenas espalhadas nas duas bochechas e no nariz; sobrancelhas pretas grossas e sorriso travesso; camiseta laranja, jardineira jeans curta, meias listradas amarelas e roxas, tênis de cano alto roxos e joelheiras de skate azuis. A mãe do Kromo e a mãe da Nina são exatamente as mães da imagem anexada. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Quando chegarem

1. Conferir cada imagem com a identidade visual dos Shorts e com as oficiais
   do Kromo (medir e olhar lado a lado; nas cenas, o Kromo tem de ser o das
   oficiais, de pele morena clara); a errada volta com o pedido pronto.
2. Pôr as 15 folhas (as 12 de personagem e as 3 de objetos) na lista
   `FOLHAS` do `ferramentas/avatar_pecas.py`, na ordem da grade (em cima à
   esquerda, em cima à direita, embaixo à esquerda, embaixo à direita), com
   o prefixo `s04-` (por exemplo, `s04-nina-skate`).
3. Montar com o `montagem.json` em pé (base `montagem-short.json`), com as
   peças oficiais do Kromo da parte 3, e passar no `conferir_padrao.py` com
   os alvos de Short.

## A montagem: linha do roteiro → imagem

Folhas: o número depois do nome é o desenho da grade (1 em cima à esquerda,
2 em cima à direita, 3 embaixo à esquerda, 4 embaixo à direita). "+" quer
dizer recortado por cima do cenário. As peças do Kromo (`pose-...` e
`expressao-...`) são as oficiais (parte 3). As linhas de 2,4 s ou mais têm
dois cortes, e as de 4 s ou mais, três; o resto é um corte só. "(mexe)"
marca os cortes com personagem se mexendo. Total: 109 cortes, 34 com
movimento (31%).

| # | Tempo | Linha (começo) | 1º corte | 2º corte | 3º corte |
|---|---|---|---|---|---|
| 1 | 0:00 | Eu fiquei vinte e quatro horas trancado... | `cena-fresta` (a imagem mais clara), a câmera avança; contador "24 h" | `cadeado`, bem de perto, soco | |
| 2 | 0:03 | E a culpa foi de uma trolagem. | `expressao-confiante`, close | | |
| 3 | 0:05 | A Nina mora do outro lado do muro... | `c-rua-muro` + `nina-poses-1` 1, de skate, atravessa a tela (mexe) | `nina-expr-3` 4, close | |
| 4 | 0:08 | A gente se trola desde os seis anos. | `c-rua-muro` + `nina-poses-4` 4 correndo e rindo, com `pose-02-correndo` atrás dela (mexe) | | |
| 5 | 0:10 | Eu troquei a campainha da casa dela... | `cena-campainha` | `objetos-casa-escola` 1 (a campainha), bem de perto | |
| 6 | 0:14 | Ela virou a porta do meu quarto... | `c-quarto-porta`, a câmera sobe até a maçaneta | `c-quarto-porta` + `nina-poses-1` 3 entrando pela esquerda (mexe) | |
| 7 | 0:17 | O pai dela é marceneiro. | `nina-expr-1` 2, close | | |
| 8 | 0:18 | O placar fica pintado no muro... | `c-rua-muro`, o muro de perto; placar "147 x 148" (edição) | `c-rua-muro` + `pose-01-andando` entrando (mexe) | `nina-expr-1` 3, close |
| 9 | 0:23 | Pra ela. | `expressao-bravo`, close, soco | | |
| 10 | 0:24 | E o pior: ela é a menina mais legal... | `nina-expr-2` 4, a câmera aproxima | `expressao-apaixonado` | |
| 11 | 0:27 | Mas isso ela nunca podia saber. | `objetos-caderno` 1, bem de perto; a música para | | |
| 12 | 0:29 | Até que, numa sexta, ela pulou o muro. | `c-rua-muro` + `nina-poses-1` 2 pulando (mexe) | | |
| 13 | 0:31 | "Trégua. Uma trolagem juntos..." | `nina-poses-1` 4, de perto (mexe: a mão estendida) | | |
| 14 | 0:33 | Mil balões na sala dos professores. | `c-sala-prof` + `nina-poses-2` 1 atravessando com os balões (mexe) | | |
| 15 | 0:35 | Às cinco, os professores iam abrir a porta. | `cena-baloes` | | |
| 16 | 0:37 | E a gente precisava ver a cara deles. | `c-sala-prof` + `nina-poses-2` 2 enchendo balão (mexe) | | |
| 17 | 0:39 | Então a gente se escondeu no armário... | `c-corredor-dia` + `pose-02-correndo` e `nina-poses-5` 2 na ponta dos pés, indo para o armário (mexe) | `cena-entrando` | |
| 18 | 0:42 | Calma: não era armário de aluno. | `c-corredor-dia` + `pose-04-apontando` (mexe) | | |
| 19 | 0:43 | Era o armário do material de educação física. | `c-armario-luz`, a câmera avança | | |
| 20 | 0:46 | Do tamanho de um quarto, com luz e ventilação. | `objetos-armario` 4 (a lâmpada), de perto | `objetos-armario` 3 (a grade), de perto | |
| 21 | 0:48 | Só que a professora ganhou uma pizza... | `cena-pizza` (pela fresta) | `c-armario-luz` + `nina-expr-3` 3 | |
| 22 | 0:52 | E o Seu Gervásio, o zelador, passou o cadeado... | `c-corredor-dia` + `gervasio-poses` 2 andando (mexe) | `c-corredor-dia` + `gervasio-poses` 1 passando o cadeado (mexe) | |
| 23 | 0:55 | Clec. | `cadeado`, bem de perto, soco forte | | |
| 24 | 0:56 | A escola apagou, e o alarme ligou. | `c-corredor-noite` (troca seca do dia para a noite) | | |
| 25 | 0:58 | Ninguém voltava até segunda. | `c-armario-lanterna` + `pose-06-pulando` e `nina-poses-5` 3, pulo de susto (mexe); contador "0 h" | | |
| 26 | 0:59 | E as nossas mães? Elas não se falam... | `c-quintais` + `maes-quintal` 1 e 2, de costas uma para a outra | `maes-quintal` 1, de perto | |
| 27 | 1:02 | Cada uma achou que o filho tava na casa da outra. | `c-quintais` + `maes-quintal` 3 regando (mexe) | `c-quintais` + `maes-quintal` 4 no varal (mexe) | |
| 28 | 1:05 | Hora um: a gente empurrou a porta junto. | `cena-empurrando`; contador "1 h" | | |
| 29 | 1:08 | Nada. Só uma bola de basquete caiu... | `objetos-armario` 2 (a bola) caindo do alto | `c-armario-lanterna` + `pose-09-caido`, caindo de lado (mexe) | |
| 30 | 1:10 | Hora três: a gente gritou socorro. | `cena-gritando`; contador "3 h" | | |
| 31 | 1:12 | O eco gritou junto... | `c-armario-lanterna` + `nina-poses-2` 3 gritando (mexe) | `nina-expr-1` 4, close | |
| 32 | 1:15 | Hora dez, três da manhã. | `c-armario-lanterna` + `objetos-caderno` 3 (a lanterna); contador "10 h" (vermelho) | | |
| 33 | 1:17 | Alguma coisa começou a bater na porta. | `c-armario-lanterna` + `nina-poses-2` 4 tremendo (mexe); a porta treme | | |
| 34 | 1:18 | A gente se abraçou, tremendo. | `cena-abracados`, tremor | | |
| 35 | 1:20 | Era o Turbinho, o aspirador robô da escola. | `c-corredor-noite` + `turbinho` andando e batendo na porta do armário (mexe) | | |
| 36 | 1:22 | "Eu sabia. Só tava protegendo você." | `c-armario-lanterna` + `pose-05-bracos-cruzados`, entra com um pulinho (mexe) | | |
| 37 | 1:24 | "Você gritou mais fino que eu." | `nina-expr-1` 3, close | | |
| 38 | 1:25 | Hora quinze: meio pacote de bolacha... | `c-armario-sol` + `objetos-armario` 1 (a bolacha); contador "15 h" | `objetos-caderno` 4 (a régua) dividindo a bolacha, bem de perto | |
| 39 | 1:28 | E o banheiro? A gente prometeu... | `expressao-envergonhado`, close | `nina-expr-2` 2, close | |
| 40 | 1:30 | Aí a gente parou de brigar. | `cena-conversa` | | |
| 41 | 1:32 | Hora vinte: ela dormiu no meu ombro. | `cena-ombro`; contador "20 h" | | |
| 42 | 1:34 | Eu fiquei duas horas sem mexer o braço. | `expressao-surpreso`, close | | |
| 43 | 1:36 | Hora vinte e três: ela achou o meu caderno. | `c-armario-sol` + `nina-poses-3` 1 abrindo o caderno (mexe); contador "23 h" | `objetos-caderno` 1, bem de perto | |
| 44 | 1:39 | "NÃO ABRE!" | `expressao-chorando`, close, soco forte | | |
| 45 | 1:39 | Ela abriu. | `objetos-caderno` 2 (aberto), de perto | | |
| 46 | 1:40 | Página por página, eram desenhos dela. | `objetos-caderno` 2, a câmera passeia pelos desenhos, mais perto | | |
| 47 | 1:42 | Ela ficou vermelha e virou a cara... | `nina-expr-2` 2, close | `c-armario-sol` + `nina-poses-5` 1, virando para a porta (mexe) | |
| 48 | 1:45 | E foi aí que ela viu. | `nina-expr-2` 3, a câmera aproxima; a música para | | |
| 49 | 1:47 | "Kromo... as dobradiças estão do lado de dentro." | `dobradica` + `objetos-caderno` 3 (a lanterna) iluminando, bem de perto | | |
| 50 | 1:49 | Quem tira a porta do meu quarto... | `c-armario-sol` + `nina-poses-3` 2 empurrando o pino com a régua (mexe) | `nina-expr-1` 1, close | |
| 51 | 1:52 | A porta saiu inteira, com o cadeado... | `cena-saindo` | `cadeado` balançando, de perto | |
| 52 | 1:54 | Vinte e quatro horas. A gente tava livre. | `c-corredor-dia` + `pose-06-pulando` e `nina-poses-5` 4 comemorando (mexe); contador "24 h" (verde) | | |
| 53 | 1:57 | Pão de queijo no forno da cantina. | `c-cantina-noite` + `objetos-casa-escola` 2 + `pose-12-comendo-coxinha` e `nina-poses-4` 3 (mexe) | | |
| 54 | 1:59 | Corrida de meia no corredor encerado. | `c-corredor-noite` + `nina-poses-3` 3 escorregando e `pose-02-correndo`, atravessando a tela (mexe) | | |
| 55 | 2:00 | Domingo à noite, a gente deitou na quadra... | `c-quadra-noite`, a câmera desce do céu | `cena-quadra` | |
| 56 | 2:04 | E ela disse: "Eu te trolava..." | `nina-expr-2` 4, close; a música para | `nina-expr-2` 2, mais perto | |
| 57 | 2:07 | "Eu olhava. Tá no caderno." | `expressao-apaixonado`, close | | |
| 58 | 2:08 | Segunda, seis da manhã: o carro do zelador... | `c-portao-manha` + `carro-zelador` entrando e parando; contador "61 h" (vermelho) | `c-portao-manha` + `gervasio-poses` 2 andando (mexe) | `gervasio-expr` 2, close |
| 59 | 2:12 | Se ele visse o armário sem porta... | `expressao-assustado` e `nina-expr-2` 1, lado a lado | `c-corredor-dia` + `nina-poses-4` 4 correndo (mexe) | |
| 60 | 2:15 | Mas ele foi direto abrir a sala dos professores. | `c-corredor-dia` + `gervasio-poses` 3 girando a chave (mexe) | `gervasio-expr` 1, close | |
| 61 | 2:17 | E mil balões desceram pelo corredor. | `cena-cascata`, tremor | | |
| 62 | 2:19 | A gente escorregou de meia por baixo deles... | `c-corredor-dia` + `nina-poses-3` 3 e `pose-02-correndo` atravessando, com `objetos-casa-escola` 4 por cima (mexe) | `gervasio-expr` 3 + `objetos-casa-escola` 3, soco | |
| 63 | 2:22 | Seis e cinquenta e nove: a gente entrou na fila... | `c-portao-manha` + `pose-01-andando` entrando (mexe) | `cena-fila` | `nina-poses-4` 2, de perto |
| 64 | 2:26 | E o Seu Gervásio, coberto de balões... | `c-corredor-dia` + `gervasio-poses` 4 | `gervasio-expr` 4, close | |
| 65 | 2:30 | Naquele dia, a gente dormiu em todas as aulas. | `cena-dormindo` | `c-sala-aula` + `nina-expr-3` 1 | |
| 66 | 2:32 | Na volta, fomos juntos pra casa... | `cena-volta` | `c-rua-muro` + `nina-poses-4` 1 e `pose-01-andando`, lado a lado (mexe) | |
| 67 | 2:35 | No muro, ela mudou o placar... | `c-rua-muro` + `nina-poses-3` 4 pintando (mexe) | `c-rua-muro`, o muro de perto; placar "148 x 148" (edição) | `pose-14-joinha` (mexe) |
| 68 | 2:40 | Empate. | `nina-expr-3` 2 e `expressao-feliz`, lado a lado | | |
| 69 | 2:40 | No portão, a minha mãe perguntou... | `c-portoes` + `maes-portao` 1; a música para | `maes-portao` 3, close | |
| 70 | 2:43 | Do outro lado do muro, a mãe da Nina também... | `c-portoes` + `maes-portao` 2 | `maes-portao` 4, close | `cena-portoes` |
| 71 | 2:48 | "Normal." | `expressao-piscando`, close; corta | | |
