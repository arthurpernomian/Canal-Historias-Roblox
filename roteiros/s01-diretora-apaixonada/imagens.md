# Short S01: as imagens (lote único, em pé, para a narração de 2:53)

> **Chegaram em 05/12/2026 (conferidas): as 29 imagens, completo.** As 11
> folhas de personagem, os 8 cenários, os 8 objetos (a garrafinha veio com
> a maçã dourada ao lado, e não colada nela: serve assim) e as 2 cenas
> [observado]. A `diretora-poses-1` foi trocada pela versão do zip. Todas as
> folhas estão na lista `FOLHAS` do `avatar_pecas.py` e se recortam em 52
> peças `s01-...` [medido]. Próximo passo: o `montagem.json`.

> **Mudou de novo (05/12/2026): o Kromo não ganha folhas novas.** O usuário
> decidiu: "Use as imagens que já temos. O que precisa ser adaptado são as
> imagens da cena de forma que fiquem adaptadas para o uso nos shorts". Por
> isso as 7 folhas do Kromo (a parte 2, imagens 6 a 12) **não serão
> geradas**: os prompts ficam guardados só como registro. Na tabela da
> montagem, o Kromo agora usa as peças oficiais de `producao/avatar/oficial/`
> (`pose-...` e `expressao-...`), e a cena do encurralamento (35) anexa a
> folha de 4 vistas oficial no lugar da `kromo-poses-1`. O lote caiu de 36
> para **29 imagens**.

> **O que mudou (05/12/2026).** Esta página substitui os 24 prompts da versão
> de 1 min. Agora é um lote único e completo para a narração de 2:53, feito
> com a identidade visual dos Shorts (`cerebro/shorts/identidade.md`): o
> personagem no meio da largura, a cabeça no terço de cima, nada importante
> nos 20% de baixo nem na beirada da direita. Mudou:
> - **os 7 cenários:** o texto de enquadramento agora é o dos Shorts; o pátio
>   tirou o poste do meio, a cantina tirou a janela da direita, o fim do
>   corredor passou para a noite (na história, são onze e meia da noite) e a
>   sala da diretora perdeu a cadeirinha (ela vem junto com o Kromo sentado);
> - **a diretora:** de 1 folha de poses para 3 (12 poses de ação, uma para
>   cada momento da perseguição); a folha de expressões normal trocou 1
>   desenho;
> - **a Bia, o Juca e o mercador:** poses novas para as linhas novas; o Juca
>   ganhou 1 folha e agora tem os óculos no alto da cabeça em todos os
>   desenhos (é a piada do fim: "estavam na cabeça dele o tempo todo");
> - **o Kromo:** de 4 folhas para 7 (4 de poses e 3 de expressões), no
>   formato de folha do canal, com a folha de 4 vistas anexada;
> - **os objetos:** o relógio virou uma folha de 4 relógios (seis da tarde,
>   onze e meia, onze e cinquenta e nove e meia-noite); a garrafinha da Bia
>   foi para uma folha de objetos com o bilhete, a placa e o espelho;
> - **o encurralamento:** de noite, com a diretora entrando pela esquerda.
>
> Entram 12 imagens novas: 2 folhas da diretora, 1 da Bia, 1 do Juca, 1 de
> alunos, 3 do Kromo, o cenário da barraca fechada, o boletim, os sapatos e
> a cena do pátio cheio de alunos (a garrafinha da Bia e o relógio não são
> novos: viraram as 2 folhas de objetos).

Situação em 05/12/2026: **[proposta], depende da aprovação da identidade dos
Shorts** (`cerebro/shorts/identidade.md`). A narração (`roteiro.md`, 2:53) foi
aprovada pelo usuário. Nenhuma imagem do S01 foi gerada ainda.

São **29 imagens para gerar** (eram 36; as 7 folhas do Kromo saíram), todas
novas e só deste Short; nada vem do vídeo 01 [usuário: "Cada shorts vai
precisa das próprias imagens"]. O Kromo vem das imagens oficiais [usuário,
05/12/2026: "Use as imagens que já temos"]:

| Tipo | Quantas | Quais |
|---|---|---|
| Folhas de personagem (fundo transparente) | 11 | a diretora 5, a Bia 2, o Juca 2, o mercador 1, os alunos 1 (as 7 do Kromo não se geram: parte 2) |
| Cenários vazios (em pé) | 8 | corredor, sala de aula, cantina, pátio, sala da diretora, fim do corredor de noite, beco e beco com a barraca fechada |
| Objetos (fundo transparente) | 8 | 6 sozinhos (os que aparecem bem de perto) e 2 folhas de 4 objetos |
| Cenas completas (em pé) | 2 | o encurralamento e o pátio cheio de alunos olhando |
| O Kromo | 0 | as peças oficiais de `producao/avatar/oficial/` (poses e expressões do Kromo gente) |

**Quantos cortes** [medido no `roteiro.md`]: são 97 linhas em 2:53. As 20
linhas de 3 s ou mais viram dois cortes, como manda o alvo (nenhum plano
acima de 3 s): **117 cortes, uns 40 por minuto** (o alvo é de 35 a 45), com
planos de 1,5 s em média. Com cenário vazio e personagem recortado, os 8
cenários servem para 56 dos 117 cortes; as 11 folhas dão 44 peças dos
outros personagens, e o Kromo tem as 26 peças oficiais (12 expressões e 14
poses): quase todo corte tem uma pose ou uma expressão diferente. Pela
tabela do fim, com as peças oficiais do Kromo, 40 cortes (34%) têm uma pose
de ação (eram 46 com as folhas novas); a meta é 30% ou mais [medido na
tabela].

## Como gerar

O mesmo jeito dos lotes do vídeo 01 (`cerebro/chatgpt/LEIAME.md`):

1. No projeto "Kromo: imagens do canal" do ChatGPT, abra uma conversa nova
   para este lote.
2. Gere **na ordem desta página**: primeiro as folhas de personagem (as
   referências), depois os cenários, os objetos e, por último, as 2 cenas.
   Muitos pedidos anexam uma imagem que sai antes, neste mesmo lote.
3. Em cada pedido, anexe as imagens de "Anexe" e cole o texto inteiro do
   bloco de código.
4. **Cenários e cenas: em pé (retrato).** O ChatGPT entrega 1024 x 1536; a
   montagem corta só as beiradas. **Folhas e objetos:** fundo transparente
   (PNG), quadrado.
5. Baixe pelo botão de baixar do ChatGPT (não por print da tela), em PNG, no
   maior tamanho, e mande no chat do Claude **com o nome de "Salve como"**: é
   pelo nome que a montagem acha a imagem e recorta as folhas.

Nenhuma imagem tem letras ou números: o contador de 12 horas, a placa "Volto
em doze horas", os dez do boletim e o título entram na edição. Toda imagem que
chegar é conferida com as oficiais e com as outras do Short; a errada volta
com o pedido de refazer pronto.

## Parte 1. A diretora (a primeira é a referência das outras)

### 1. Diretora: poses 1 (a fama de brava e a poção)

Salve como `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-1.png`. Não anexe nada: é a primeira imagem dela
e vira a referência das outras 4. Entra em: 1:03 (andando), 1:05 (apontando),
1:08 (bebendo) e 1:15 (braços abertos).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 40 anos, bonita e elegante, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta: bem mais alta que as crianças (uma vez e meia a altura de um menino de 11 anos), pernas e braços longos e ombros de adulta; cabelo ruivo-acobreado, brilhante, preso num coque alto e caprichado; óculos de gatinho verde-água com uma correntinha dourada; maquiagem leve, cílios longos e batom vermelho; brincos de pérola; pele bege-rosada; blazer verde-água bem cortado, com um broche dourado em forma de maçã, e saia lápis cinza até o joelho; sapatos de salto vermelhos.

1. Em cima, à esquerda: andando elegante, de lado, virada para a direita, de queixo erguido e cara fechada, com uma prancheta lisa debaixo do braço.
2. Em cima, à direita: de pé, de frente, séria, apontando com o braço esticado para a direita.
3. Embaixo, à esquerda: de frente, bebendo de uma garrafinha verde-água de tampa dourada, de olhos fechados e cabeça para trás, num gole bem grande.
4. Embaixo, à direita: de frente, de braços bem abertos para um abraço, inclinada para a frente, com olhos em forma de coração, vermelhos e enormes, e um sorriso bobo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 2. Diretora: poses 2 (a perseguição)

Salve como `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-2.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-1.png`. Entra
em: 1:17 (correndo), 1:24 (pulando a janela), 1:26 (caindo em pé) e 1:28 a
1:32 (com o buquê).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 40 anos, bonita e elegante, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta: bem mais alta que as crianças (uma vez e meia a altura de um menino de 11 anos), pernas e braços longos e ombros de adulta; cabelo ruivo-acobreado, brilhante, preso num coque alto e caprichado; óculos de gatinho verde-água com uma correntinha dourada; maquiagem leve, cílios longos e batom vermelho; brincos de pérola; pele bege-rosada; blazer verde-água bem cortado, com um broche dourado em forma de maçã, e saia lápis cinza até o joelho; sapatos de salto vermelhos. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. Em cima, à esquerda: correndo muito rápido de salto alto, de lado, virada para a direita, inclinada para a frente, com os braços balançando e corações pequenos saindo da cabeça.
2. Em cima, à direita: pulando de lado por uma janela, virada para a direita, de braços esticados para a frente, como num mergulho, com o coque perfeito.
3. Embaixo, à esquerda: acabando de cair em pé, numa pose de bailarina, de frente, com um braço para o alto, uma perna dobrada para trás e um sorriso satisfeito; o coque continua perfeito.
4. Embaixo, à direita: andando de frente, toda apaixonada, com um buquê enorme de rosas vermelhas nos braços, embrulhado em papel rosa.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 3. Diretora: poses 3 (a serenata e os esconderijos)

Salve como `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-3.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-1.png`. Entra
em: 1:38 e 1:43 (cantando), 1:59 (com a tampa da lata), 2:01 (abraçando a
estátua) e 2:22 (ajeitando os óculos).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 40 anos, bonita e elegante, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta: bem mais alta que as crianças (uma vez e meia a altura de um menino de 11 anos), pernas e braços longos e ombros de adulta; cabelo ruivo-acobreado, brilhante, preso num coque alto e caprichado; óculos de gatinho verde-água com uma correntinha dourada; maquiagem leve, cílios longos e batom vermelho; brincos de pérola; pele bege-rosada; blazer verde-água bem cortado, com um broche dourado em forma de maçã, e saia lápis cinza até o joelho; sapatos de salto vermelhos. Se houver uma imagem anexada, ela é exatamente a personagem dela.

1. Em cima, à esquerda: de frente, cantando de olhos fechados num microfone de mão, com a outra mão no peito e corações pequenos em volta.
2. Em cima, à direita: de frente, sorrindo apaixonada, segurando no alto, com uma mão, a tampa redonda de metal cinza de uma lata de lixo.
3. Embaixo, à esquerda: de lado, virada para a direita, de olhos fechados, abraçando bem apertado alguma coisa invisível na altura do peito dela, com corações em volta.
4. Embaixo, à direita: de frente, confusa, ajeitando os óculos com um dedo, com uma sobrancelha levantada, como quem acabou de acordar.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 4. Diretora: apaixonada

Salve como `roteiros/s01-diretora-apaixonada/imagens/diretora-apaixonada.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-1.png`.
Entra em: 0:00 (o primeiro quadro), 1:11 a 1:13 (os corações), 1:20
(suspirando), 2:15 e 2:17 (o biquinho) e 2:21 (piscando).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 40 anos, bonita e elegante, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta: bem mais alta que as crianças (uma vez e meia a altura de um menino de 11 anos), pernas e braços longos e ombros de adulta; cabelo ruivo-acobreado, brilhante, preso num coque alto e caprichado; óculos de gatinho verde-água com uma correntinha dourada; maquiagem leve, cílios longos e batom vermelho; brincos de pérola; pele bege-rosada; blazer verde-água bem cortado, com um broche dourado em forma de maçã, e saia lápis cinza até o joelho; sapatos de salto vermelhos. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: olhos em forma de coração, vermelhos e enormes, sorriso bobo.
2. Em cima, à direita: olhos fechados e boca fazendo biquinho de beijo, inclinada para a frente.
3. Embaixo, à esquerda: suspirando, com as duas mãos no rosto e as bochechas rosadas.
4. Embaixo, à direita: piscando, confusa, com uma sobrancelha levantada, como quem acabou de acordar.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 5. Diretora: brava e desconfiada

Salve como `roteiros/s01-diretora-apaixonada/imagens/diretora-normal.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-1.png`. Entra
em: 1:03 e 2:06 (séria), 2:26 (brava), 2:44 (satisfeita) e 2:08, 2:23 e
2:51 (desconfiada).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher adulta de uns 40 anos, bonita e elegante, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta: bem mais alta que as crianças (uma vez e meia a altura de um menino de 11 anos), pernas e braços longos e ombros de adulta; cabelo ruivo-acobreado, brilhante, preso num coque alto e caprichado; óculos de gatinho verde-água com uma correntinha dourada; maquiagem leve, cílios longos e batom vermelho; brincos de pérola; pele bege-rosada; blazer verde-água bem cortado, com um broche dourado em forma de maçã, e saia lápis cinza até o joelho; sapatos de salto vermelhos. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: séria, de braços cruzados e nariz empinado, olhando para o lado, sem olhar para a frente.
2. Em cima, à direita: brava, gritando e apontando o dedo.
3. Embaixo, à esquerda: satisfeita, com um sorrisinho de lado e os olhos meio fechados.
4. Embaixo, à direita: desconfiada, olhando de lado por cima dos óculos.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Parte 2. O Kromo (NÃO GERAR: use as peças oficiais)

> **Não gere as imagens 6 a 12** [usuário, 05/12/2026: "Use as imagens que já
> temos"]. O Kromo dos Shorts usa as imagens oficiais de
> `producao/avatar/oficial/` (as poses `pose-...` e as expressões
> `expressao-...`, recortadas pelo `ferramentas/avatar_pecas.py`), sem folhas
> novas. Os 7 prompts abaixo ficam só como registro. A tabela da montagem, no
> fim, já aponta a peça oficial mais parecida para cada corte.

### 6. Kromo: poses 1 (a fuga) (não gerar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/kromo-poses-1.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 1:17 e 1:49 (correndo), 1:23 (pulando a janela), 2:11 (sem
fôlego) e 1:18 (no armário).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o Kromo da imagem anexada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão. Não mude nada nele: só a pose e o rosto.

1. Em cima, à esquerda: correndo muito rápido, de lado, virado para a direita, apavorado, olhando para trás por cima do ombro, com gotas de suor voando.
2. Em cima, à direita: pulando de lado por uma janela, virado para a direita, de braços esticados para a frente, como num mergulho.
3. Embaixo, à esquerda: de frente, sem fôlego, curvado, com as mãos nos joelhos, a língua de fora e suando.
4. Embaixo, à direita: espiando pela fresta de uma porta azul de armário de escola entreaberta, só com metade do corpo e do rosto aparecendo, suando de medo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 7. Kromo: poses 2 (o preço da poção) (não gerar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/kromo-poses-2.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 0:35 (as moedas), 0:37 (o videogame), 0:38 (o boné) e 0:39
(abraçando a poção).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o Kromo da imagem anexada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão. Não mude nada nele: só a pose e o rosto.

1. Em cima, à esquerda: de lado, virado para a esquerda, estendendo a mão aberta cheia de moedas douradas, com cara de dó.
2. Em cima, à direita: de lado, virado para a esquerda, entregando com as duas mãos um videogame portátil cinza, sem marca, com os olhos cheios de lágrimas.
3. Embaixo, à esquerda: de lado, virado para a esquerda, entregando um boné vermelho, chorando com a boca tremendo.
4. Embaixo, à direita: de frente, abraçando um frasquinho rosa em forma de coração, de olhos fechados, apaixonado, com corações pequenos em volta.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 8. Kromo: poses 3 (a Bia e o plano) (não gerar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/kromo-poses-3.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 0:07 (acenando), 0:12 (ensaiando), 0:40 (cochichando) e 0:46
(galã).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o Kromo da imagem anexada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão. Não mude nada nele: só a pose e o rosto.

1. Em cima, à esquerda: de frente, acenando animado com o braço bem alto, todo sorridente, para alguém que não está ali.
2. Em cima, à direita: de frente, ensaiando um cumprimento, com um sorriso forçado, duro, e o dedo indicador para cima, como quem treina na frente do espelho.
3. Embaixo, à esquerda: de lado, virado para a direita, cochichando, com a mão na boca, inclinado para a frente, com cara de quem tem um plano.
4. Embaixo, à direita: de frente, numa pose de galã, com uma mão no bolso do moletom, a outra passando no cabelo, uma sobrancelha levantada e brilhinhos em volta.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 9. Kromo: poses 4 (os esconderijos e o fim) (não gerar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/kromo-poses-4.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 1:57 (na lata de lixo), 1:59 (estátua), 2:27 e 2:46 (sentado na
cadeirinha) e 2:38 (rindo com a Bia).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o Kromo da imagem anexada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão. Não mude nada nele: só a pose e o rosto.

1. Em cima, à esquerda: escondido dentro de uma lata de lixo redonda de metal cinza, só com a cabeça e os olhos assustados de fora, com a tampa da lata em cima da cabeça.
2. Em cima, à direita: fingindo ser uma estátua de herói, em cima de um pedestal de pedra, com um braço para o alto, duro e parado; o mesmo personagem, só que todo cinza-pedra da cabeça aos pés, como uma estátua, com os olhos arregalados e uma gota de suor.
3. Embaixo, à esquerda: de frente, sentado numa cadeirinha de madeira pequena demais para ele, sem graça, com as mãos no colo e os ombros encolhidos.
4. Embaixo, à direita: de lado, virado para a esquerda, rindo alto de olhos fechados, com a mão na barriga.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 10. Kromo: expressões 1 (a Bia e o desespero) (não gerar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/kromo-expr-1.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 0:02 (sem graça), 0:04 e 2:35 (apaixonado), 0:15 (envergonhado) e
0:18 (desesperado).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o Kromo da imagem anexada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: sem graça, com um sorriso nervoso mostrando os dentes, coçando a nuca.
2. Em cima, à direita: apaixonado, com olhos em forma de coração e sorriso bobo, com corações pequenos em volta.
3. Embaixo, à esquerda: envergonhado, com o rosto todo vermelho, olhando para baixo e juntando as pontas dos dedos.
4. Embaixo, à direita: desesperado, com as duas mãos na cabeça, gritando de boca aberta, com lágrimas nos olhos.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 11. Kromo: expressões 2 (as reações) (não gerar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/kromo-expr-2.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 0:49, 1:36 e 2:49 (desconfiado), 0:59 e 2:15 (boquiaberto), 1:15
e 2:17 (apavorado) e 1:48 (decidido).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o Kromo da imagem anexada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: desconfiado, com os olhos apertados, a boca torta e uma sobrancelha levantada.
2. Em cima, à direita: boquiaberto, com o queixo caído, os olhos arregalados e uma gota de suor na testa.
3. Embaixo, à esquerda: apavorado, gritando, com os olhos enormes e as mãos para o alto, tremendo.
4. Embaixo, à direita: decidido, com as sobrancelhas franzidas e o punho fechado na frente do peito.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 12. Kromo: expressões 3 (a meia-noite e o fim) (não gerar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/kromo-expr-3.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`.
Entra em: 1:56 (chorando), 2:19 (esperando, de olhos fechados), 2:23
(aliviado) e 2:32 (sorriso tímido).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o Kromo da imagem anexada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: chorando de desespero, com duas cachoeiras de lágrimas e a boca bem aberta.
2. Em cima, à direita: de olhos bem fechados e apertados, os lábios apertados e os ombros encolhidos, esperando o pior.
3. Embaixo, à esquerda: aliviado, suando, com um sorriso torto e a mão no peito.
4. Embaixo, à direita: feliz e tímido, com as bochechas rosadas, sorrindo e olhando para o lado.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Parte 3. A Bia, o Juca, o mercador e os alunos

### 13. Bia: poses

Salve como `roteiros/s01-diretora-apaixonada/imagens/bia-poses.png`. **Bia nova [usuário, 07/12/2026]:** anexe a referência do usuário (`cerebro/personagens/referencias/bia-referencia-do-usuario-2026-12-07.jpg`, só para a aparência) e `juca-poses-1.png` (só para o estilo de blocos do canal). As folhas antigas (cabelo cacheado, tiara, aparelho) vão para `imagens/antigas/` quando as novas chegarem. Entra em:
0:04 e 0:07 (andando), 0:10 (o chiclete), 2:30 (sentando) e 0:05 e 2:38
(rindo).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos, no visual do Roblox; cabelo bem liso, comprido até a cintura, loiro platinado quase branco, repicado em camadas, com franja caindo na testa e uma presilha preta em forma de X do lado; óculos pretos de armação fina e retangular; rosto 2D de desenho, com olhos grandes e calmos, de cílios longos e pretos, e boca pequena; pele clara; gargantilha preta fininha; blusa branca de manga comprida, com uma faixa listrada de preto e branco no peito, cobrindo a barriga; calça jeans preta comprida; tênis brancos. Sem aparelho nos dentes, sem tiara. A primeira imagem anexada mostra a aparência dela (o cabelo, os óculos, a presilha, a gargantilha e a roupa); a foto está em preto e branco, então use as cores descritas aqui. Não copie o jeito de render da foto: desenhe no estilo de blocos da segunda imagem anexada.

1. Em cima, à esquerda: andando feliz, de lado, virada para a direita, segurando uma garrafinha de água roxa, olhando para a frente, sem olhar para os lados.
2. Em cima, à direita: de frente, embrulhando um chiclete rosa num bilhetinho de papel dobrado, com cara de nojinho, a língua de fora.
3. Embaixo, à esquerda: sentada numa cadeira de escola, de lado, virada para a direita, sorrindo para alguém do lado dela.
4. Embaixo, à direita: de frente, rindo alto, de olhos fechados, com a mão na barriga.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 14. Bia: expressões

Salve como `roteiros/s01-diretora-apaixonada/imagens/bia-expr.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/bia-poses.png`. Entra em: 0:05 (a
mais legal), 1:47 (de boca aberta), 2:32 (curiosa) e 2:35 (admirada).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos, no visual do Roblox; cabelo bem liso, comprido até a cintura, loiro platinado quase branco, repicado em camadas, com franja caindo na testa e uma presilha preta em forma de X do lado; óculos pretos de armação fina e retangular; rosto 2D de desenho, com olhos grandes e calmos, de cílios longos e pretos, e boca pequena; pele clara; gargantilha preta fininha; blusa branca de manga comprida, com uma faixa listrada de preto e branco no peito, cobrindo a barriga; calça jeans preta comprida; tênis brancos. Sem aparelho nos dentes, sem tiara. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: confiante, com um sorriso largo, ajeitando os óculos com uma mão, o cabelo balançando.
2. Em cima, à direita: de boca aberta, chocada, olhando para cima.
3. Embaixo, à esquerda: curiosa, com a cabeça inclinada e o dedo no queixo.
4. Embaixo, à direita: admirada, com os olhos brilhando e as mãos juntas no peito.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 15. Juca: poses 1 (sem enxergar)

Salve como `roteiros/s01-diretora-apaixonada/imagens/juca-poses-1.png`. Não anexe nada: é a referência dele. Entra
em: 0:40 (joinha), 0:50 e 0:55 (tateando), 0:52 (olhando a mão) e 0:58
(despejando).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo loiro espetado para cima e, empurrados no alto da cabeça, em cima do cabelo, óculos redondos de armação azul (ele não sabe que estão ali); pele bege-rosada com sardas; olhos sempre apertados de quem não enxerga direito; camiseta listrada de laranja e branco e bermuda cargo verde; tênis azuis.

1. Em cima, à esquerda: andando, tateando o ar com os dois braços esticados para a frente, com os olhos bem apertados.
2. Em cima, à direita: olhando a própria mão a dois dedos do nariz, apertando os olhos, sem conseguir ver.
3. Embaixo, à esquerda: despejando com cuidado um frasquinho rosa em forma de coração numa garrafinha verde-água de tampa dourada, de língua para fora de concentração.
4. Embaixo, à direita: fazendo joinha com o polegar, orgulhoso, virado para o lado errado.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 16. Juca: poses 2 (a ajuda e os óculos)

Salve como `roteiros/s01-diretora-apaixonada/imagens/juca-poses-2.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/juca-poses-1.png`. Entra em: 0:41
(levando a poção), 2:03 (vestido de Kromo), 2:39 (contente) e 2:41 (achando
os óculos).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo loiro espetado para cima e, empurrados no alto da cabeça, em cima do cabelo, óculos redondos de armação azul (ele não sabe que estão ali); pele bege-rosada com sardas; olhos sempre apertados de quem não enxerga direito; camiseta listrada de laranja e branco e bermuda cargo verde; tênis azuis. Se houver uma imagem anexada, ele é exatamente o personagem dela.

1. Em cima, à esquerda: andando na ponta dos pés, de lado, virado para a direita, escondendo um frasquinho rosa atrás das costas e olhando para os lados.
2. Em cima, à direita: correndo de lado, virado para a esquerda, com os braços para o alto, vestido com um moletom verde-escuro de capuz de cabeça de sapo por cima da roupa, um disfarce mal feito; os óculos continuam no alto da cabeça, por cima do capuz.
3. Embaixo, à esquerda: de frente, contente, com um sorrisão, comemorando com os dois braços para cima.
4. Embaixo, à direita: de frente, descobrindo os óculos: com a mão no alto da cabeça, tocando os óculos, os olhos arregalados e a boca aberta de surpresa.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 17. O mercador

Salve como `roteiros/s01-diretora-apaixonada/imagens/mercador.png`. Não anexe nada. Entra em: 0:18 e 0:24
(chamando e cochichando), 0:22 e 0:34 (sorriso enorme), 0:29 (oferecendo) e
0:31 (contando moedas).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem adulto, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; capa roxa comprida com um capuz que deixa o rosto meio na sombra; pele marrom-clara; sorriso enorme e meio suspeito, bigode fino com as pontas enroladas e sobrancelhas grossas; luvas pretas; um colar de frasquinhos coloridos pendurado no pescoço; botas pretas pontudas. Engraçado, nada assustador.

1. Em cima, à esquerda: curvado para a frente, oferecendo com as duas mãos um frasquinho rosa em forma de coração.
2. Em cima, à direita: de frente, esfregando as mãos, com um sorriso enorme.
3. Embaixo, à esquerda: contando moedas douradas numa mão, feliz.
4. Embaixo, à direita: inclinado para a frente, cochichando com uma mão do lado da boca e chamando com o dedo da outra mão.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 18. Os alunos da escola

Salve como `roteiros/s01-diretora-apaixonada/imagens/alunos.png`. Não anexe nada. Entra em: 1:05 (o aluno
espirrando), 1:41 e 1:45 (os alunos olhando). São 4 figurantes diferentes,
só deste Short.

```
Folha de personagem com 4 desenhos, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Os personagens: 4 alunos diferentes de uns 10 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com tons de pele de gente de verdade, nenhum amarelo.

1. Em cima, à esquerda: um menino de pele marrom-escura, cabelo crespo curtinho, camiseta azul e bermuda cinza, espirrando bem alto, de olhos fechados, com gotinhas voando.
2. Em cima, à direita: uma menina de pele bege-rosada, rabo de cavalo loiro e moletom rosa, de frente, olhando para cima de boca aberta.
3. Embaixo, à esquerda: um menino de pele morena clara, cabelo preto liso e camiseta vermelha, virando a cabeça por cima do ombro, surpreso.
4. Embaixo, à direita: uma menina de pele marrom-clara, tranças compridas e camiseta verde-água, rindo com a mão na boca e apontando para a direita.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Parte 4. Os cenários vazios (em pé)

O primeiro é a referência de estilo dos cenários da escola: anexe-o nos
outros.

### 19. O corredor dos armários

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png`. Não anexe nada. Entra em: 0:00 (o primeiro
quadro: a imagem mais clara do Short), 0:50, 1:03 a 1:15 e 1:17 a 1:20.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

O corredor de uma escola, de frente, em perspectiva até o fundo, em pé (retrato), visto na altura dos olhos de uma criança, com armários de blocos coloridos dos dois lados (azul, amarelo e laranja), um armário azul do lado esquerdo com a porta entreaberta, o chão xadrez brilhando e janelas com sol no fim do corredor, bem claro. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 20. A sala de aula

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-sala.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png`. Entra em: 0:08 a 0:10,
0:40 a 0:57, 1:28 e 2:30.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. Uma sala de aula da mesma escola, em pé (retrato), visto na altura dos olhos de uma criança, de dentro, com carteiras de blocos dos dois lados, uma lousa verde lisa e sem nada escrito no fundo, a mesa da professora do lado esquerdo, com uma maçã e um vaso de planta, e janelas grandes com sol. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 21. A cantina

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-cantina.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png`. Entra em: 1:23 a
1:26 (a janela da cantina).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. A cantina da mesma escola, em pé (retrato), visto na altura dos olhos de uma criança, de dentro, com mesas compridas de blocos nos dois lados, bandejas coloridas, um balcão de comida do lado esquerdo e, na parede do fundo, no meio, uma janela grande aberta, de onde se vê o pátio com árvores e o céu azul. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 22. O pátio do alto-falante

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-patio.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png`. Entra em: 0:04 a 0:07,
1:05, 1:38 a 1:41, 1:57 a 2:03 e 2:38 a 2:39.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. O pátio da mesma escola, de dia, em pé (retrato), visto na altura dos olhos de uma criança, com uma quadra pintada no chão, árvores de blocos e bancos coloridos; do lado esquerdo, um poste alto com um alto-falante cinza em forma de corneta no topo, contra o céu azul; no fundo, o prédio da escola. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 23. A sala da diretora

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-sala-diretora.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png`. Entra em:
2:27, 2:43 e 2:46.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência exata do estilo. A sala da diretora da mesma escola, em pé (retrato), visto na altura dos olhos de uma criança, com uma mesa grande de madeira escura no fundo, com uma plaquinha lisa, sem nome, e uma cadeira de couro verde-água atrás dela; um vaso de rosas vermelhas em cima da mesa, prateleiras com troféus dourados do lado esquerdo e um quadro de maçã na parede; o chão da frente livre. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 24. O fim do corredor, de noite

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-fim-corredor.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png`. Entra em: 2:09
a 2:20 (onze e meia da noite, sem saída).

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use a imagem anexada como referência exata do estilo. O fim de um corredor da mesma escola, sem saída, de noite, em pé (retrato), visto na altura dos olhos de uma criança, com uma parede de tijolinhos claros bem no fundo, armários coloridos dos dois lados, um bebedouro do lado esquerdo, uma janela alta com a lua e estrelas lá fora e só uma luminária acesa no teto, fazendo um círculo de luz quente no chão. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 25. O beco do mercador

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-beco.png`. Não anexe nada. Entra em: 0:18 a 0:34.

```
Luz e cores: luz mágica com brilhos e partículas douradas, céu roxo e rosa, destaques em turquesa e dourado.

Um beco estreito entre dois prédios de blocos da cidade, no fim da tarde, em pé (retrato), visto na altura dos olhos de uma criança, com uma barraquinha de madeira coberta por um pano roxo do lado esquerdo do fundo, cheia de frasquinhos coloridos brilhando nas prateleiras, lanternas penduradas num varal lá no alto e uma fumacinha roxa saindo do chão; a placa da barraca é só um desenho de um coração, sem letras. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 26. O beco com a barraca fechada

Salve como `roteiros/s01-diretora-apaixonada/imagens/c-beco-fechado.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/c-beco.png`. Entra em: 1:49 a
1:52 (a barraca fechada; a placa entra por cima, como objeto).

```
Luz e cores: luz mágica com brilhos e partículas douradas, céu roxo e rosa, destaques em turquesa e dourado.

Use a imagem anexada como referência exata do estilo e do lugar. O mesmo beco da imagem anexada, em pé (retrato), visto na altura dos olhos de uma criança, um pouco mais tarde, com o céu mais escuro: a barraquinha do lado esquerdo do fundo agora está fechada, com uma cortina roxa grossa puxada na frente das prateleiras, as lanternas do varal apagadas e nenhuma fumacinha. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, céu ou parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Parte 5. Os objetos (fundo transparente)

### 27. A poção

Salve como `roteiros/s01-diretora-apaixonada/imagens/pocao.png`. Não anexe nada. Entra em: 0:26 a 0:33 (bem de
perto) e 0:58.

```
Um frasquinho de vidro em forma de coração, com um líquido rosa brilhante dentro e uma rolha de cortiça, sozinho, visto de frente, inteiro dentro da imagem, com margem em volta. Brilhinhos e corações pequenos flutuando em volta do frasco; parece um doce mágico de desenho. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 28. A garrafinha da diretora

Salve como `roteiros/s01-diretora-apaixonada/imagens/garrafa-diretora.png`. Não anexe nada. Entra em: 0:57 e 1:01
(soco forte).

```
Uma garrafinha de água elegante, verde-água, com tampa dourada, sozinho, visto de frente, inteiro dentro da imagem, com margem em volta. Um adesivo de maçã dourada, sem letras. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 29. O buquê

Salve como `roteiros/s01-diretora-apaixonada/imagens/buque.png`. Não anexe nada. Entra em: 1:32 (caindo em cima do
boletim).

```
Um buquê enorme de rosas vermelhas, embrulhado em papel rosa com um laço vermelho, sozinho, visto de frente, inteiro dentro da imagem, com margem em volta. Com alguns corações pequenos flutuando em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 30. O boletim

Salve como `roteiros/s01-diretora-apaixonada/imagens/boletim.png`. Não anexe nada. Entra em: 1:32 a 1:36 (os dez
entram na edição, um por um, nos quadradinhos).

```
Um boletim de escola: uma folha de papel branca com uma tabela de linhas cinzas lisas no lugar das matérias e, do lado direito, uma coluna de quadradinhos vazios para as notas, com um brasão de escola liso no alto, sozinho, visto de cima, reto, inteiro dentro da imagem, com margem em volta. Nada escrito em lugar nenhum: os quadradinhos ficam em branco. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 31. A advertência

Salve como `roteiros/s01-diretora-apaixonada/imagens/advertencia.png`. Não anexe nada. Entra em: 2:49 (bem de
perto, o penúltimo plano).

```
Uma folha de papel branca de escola, com um carimbo vermelho redondo sem letras no alto e linhas cinzas lisas no lugar do texto, sozinho, visto de cima, reta, inteiro dentro da imagem, com margem em volta. No canto de baixo, um coraçãozinho vermelho desenhado à mão. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 32. Os sapatos de salto

Salve como `roteiros/s01-diretora-apaixonada/imagens/sapatos.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/diretora-poses-1.png` (para ser o
mesmo sapato dela). Entra em: 1:25 ("De salto alto.").

```
Um par de sapatos de salto alto vermelhos e brilhantes, iguais aos da personagem da imagem anexada, sozinho, visto de lado, bem de perto, inteiro dentro da imagem, com margem em volta. Os dois sapatos aterrissando com força, com uma nuvenzinha de poeira e estrelinhas de impacto em volta da sola. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 33. Folha de objetos: a garrafinha da Bia, o bilhete, a placa e o espelho

Salve como `roteiros/s01-diretora-apaixonada/imagens/objetos-escola.png`. Não anexe nada. Entra em: 0:08 (o
bilhete), 0:12 (o espelho: o Kromo ensaiando entra dentro dele), 0:41 (a
garrafinha da Bia) e 1:52 (a placa; "Volto em doze horas" entra na edição).

```
Folha de objetos com 4 desenhos, numa grade de 2 por 2, cada objeto sozinho e inteiro dentro do seu quarto da imagem, visto de frente, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

1. Em cima, à esquerda: uma garrafinha de água de escola, roxa, com tampa de bico e um adesivo de estrela amarela, sem letras.
2. Em cima, à direita: um bilhetinho de papel branco dobrado ao meio, com um coração vermelho desenhado na frente, sem letras.
3. Embaixo, à esquerda: uma placa retangular de madeira clara, lisa, sem nada escrito, pendurada por um barbante.
4. Embaixo, à direita: um espelho oval de banheiro, com moldura de madeira, e o vidro azul-claro liso, brilhante, sem o reflexo de ninguém.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 34. Folha de objetos: os relógios

Salve como `roteiros/s01-diretora-apaixonada/imagens/relogios.png`. Não anexe nada. Entra em: 1:54 (seis da tarde),
2:09 (onze e meia), 2:18 (onze e cinquenta e nove) e 2:20 (meia-noite). O
contador de 12 horas entra por cima, na edição.

```
Folha de objetos com 4 desenhos, numa grade de 2 por 2, cada objeto sozinho e inteiro dentro do seu quarto da imagem, visto de frente, com bastante espaço vazio em volta, sem um encostar no outro. Os mostradores não têm números: só tracinhos no lugar das horas e dois ponteiros pretos. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

1. Em cima, à esquerda: o alto de uma torre de relógio de praça, de pedra clara, com um telhadinho verde, e o mostrador marcando seis horas: o ponteiro grande para cima e o pequeno para baixo.
2. Em cima, à direita: um relógio de parede redondo, de moldura vermelha, marcando onze e meia: o ponteiro grande para baixo e o pequeno entre o alto e a esquerda.
3. Embaixo, à esquerda: o mesmo relógio de parede, marcando um minuto para a meia-noite: os dois ponteiros quase juntos, apontando para cima, o grande só um pouquinho para a esquerda.
4. Embaixo, à direita: o mesmo relógio de parede, marcando meia-noite: os dois ponteiros juntos, apontando para cima, com linhas de tremor em volta, como se estivesse tocando.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Parte 6. As cenas completas (em pé, por último)

### 35. O encurralamento

Salve como `roteiros/s01-diretora-apaixonada/imagens/cena-encurralado.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` (o Kromo oficial; a
folha `kromo-poses-1` não vai ser gerada),
`roteiros/s01-diretora-apaixonada/imagens/diretora-apaixonada.png` e `roteiros/s01-diretora-apaixonada/imagens/c-fim-corredor.png`. Entra em: 2:14 ("E
ela me encurralou.").

```
Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas.

Use as imagens anexadas como referência exata dos personagens, do estilo e do lugar. O fim de um corredor de escola, sem saída, de noite, com uma parede de tijolinhos claros, em pé (retrato), visto na altura dos olhos de uma criança. O Kromo, no meio da largura, encostado na parede do fundo, de braços abertos, apavorado e suando: menino de uns 11 anos, moletom verde-limão com o capuz de cabeça de zumbi e um curativo em X, calça jogger cinza-escura e tênis brancos de sola verde-limão. Entrando pela esquerda e chegando perto dele, a diretora, com a cabeça no terço de cima: mulher adulta de uns 40 anos, bonita e elegante, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com proporções de adulta: bem mais alta que as crianças (uma vez e meia a altura de um menino de 11 anos), pernas e braços longos e ombros de adulta; cabelo ruivo-acobreado, brilhante, preso num coque alto e caprichado; óculos de gatinho verde-água com uma correntinha dourada; maquiagem leve, cílios longos e batom vermelho; brincos de pérola; pele bege-rosada; blazer verde-água bem cortado, com um broche dourado em forma de maçã, e saia lápis cinza até o joelho; sapatos de salto vermelhos; de olhos fechados e boca fazendo biquinho, inclinada para a frente, com o buquê de rosas vermelhas na mão. Corações pequenos flutuando entre os dois. Ainda há um bom espaço entre os dois: ninguém se encosta. Nada importante na beirada da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 36. O pátio cheio de alunos olhando

Salve como `roteiros/s01-diretora-apaixonada/imagens/cena-patio-alunos.png`. Anexe `roteiros/s01-diretora-apaixonada/imagens/c-patio.png` e
`roteiros/s01-diretora-apaixonada/imagens/alunos.png`. Entra em: 1:45 ("A escola inteira parou pra olhar pra mim").

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do estilo e do lugar. O pátio da escola da imagem anexada, cheio de alunos, em pé (retrato), visto em primeira pessoa, na altura dos olhos de uma criança: uns 20 alunos de uns 10 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox, com roupas coloridas variadas e tons de pele de gente de verdade, do bege-rosado ao marrom-escuro, nenhum amarelo; todos parados, virados para a frente, olhando para quem vê a imagem, de boca aberta, alguns cochichando e um apontando. As cabeças ficam no terço de cima e no meio da largura; o poste com o alto-falante do lado esquerdo. Nada importante na beirada da direita nem na quinta parte de baixo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Quando chegarem

1. Conferir cada imagem com a identidade visual dos Shorts e com as oficiais
   do Kromo (medir e olhar lado a lado); a errada volta com o pedido pronto.
2. Pôr as 13 folhas (as 11 de personagem e as 2 de objetos) na lista
   `FOLHAS` do `ferramentas/avatar_pecas.py`, na ordem da grade (em cima à
   esquerda, em cima à direita, embaixo à esquerda, embaixo à direita), com
   o prefixo `s01-` (por exemplo, `s01-diretora-correndo`).
3. Montar com o `montagem.json` em pé (base `montagem-short.json`), com as
   peças oficiais do Kromo, e passar no `conferir_padrao.py` com os alvos de
   Short.

## A montagem: linha do roteiro → imagem

Folhas: o número depois do nome é o desenho da grade (1 em cima à esquerda,
2 em cima à direita, 3 embaixo à esquerda, 4 embaixo à direita). "+" quer
dizer recortado por cima do cenário. As peças do Kromo (`pose-...` e
`expressao-...`) são as oficiais de `producao/avatar/oficial/` (05/12/2026). As linhas de 3 s ou mais têm dois cortes
(a coluna "2º corte"); o resto é um corte só. Total: 117 cortes.

| # | Tempo | Linha (começo) | Imagem (1º corte) | 2º corte |
|---|---|---|---|---|
| 1 | 0:00 | A diretora da minha escola se apaixonou... | `c-corredor` + `diretora-apaixonada` 1, vindo para a câmera | |
| 2 | 0:02 | E a culpa foi toda minha. | `expressao-envergonhado`, close | |
| 3 | 0:04 | Eu era apaixonado pela Bia. | `c-patio` + `bia-poses` 1 andando + `expressao-apaixonado` no canto de baixo à esquerda | |
| 4 | 0:05 | A menina mais legal da sala. | `bia-expr` 1, close | |
| 5 | 0:07 | Ela nem sabia que eu existia. | `c-patio` + `bia-poses` 1 passando + `pose-10-acenando` | |
| 6 | 0:08 | Eu deixei um bilhete na mesa dela. | `c-sala` (perto de uma carteira) + `objetos-escola` 2 | |
| 7 | 0:10 | Ela usou pra jogar o chiclete fora. | `c-sala` + `bia-poses` 2 | |
| 8 | 0:12 | Treinei um "oi" na frente do espelho... | `objetos-escola` 4 com `expressao-confiante` dentro | `pose-14-joinha`, close |
| 9 | 0:15 | Na hora, saiu "oi, Bia, bom dia, boa noite". | `expressao-assustado` | `bia-expr` 3 (curiosa, sem entender) |
| 10 | 0:18 | Eu estava desesperado. | `expressao-chorando`, soco forte | |
| 11 | 0:18 | Foi aí que, num beco da cidade, um mercador me chamou. | `c-beco` vazio, a câmera avança | `c-beco` + `mercador` 4 chamando |
| 12 | 0:22 | Capa roxa, sorriso enorme... | `c-beco` + `mercador` 2 | |
| 13 | 0:24 | "Psiu. Problema com o coração, garoto?" | `mercador` 4, close | |
| 14 | 0:26 | Ele tirou um frasco rosa... | `pocao`, bem de perto | `c-beco` + `mercador` 1 |
| 15 | 0:29 | "Poção do amor. Um gole..." | `c-beco` + `mercador` 1 + `pocao` | `mercador` 3 contando moedas (de olho no Kromo) |
| 16 | 0:33 | "O efeito dura doze horas." | `pocao` girando; contador "12:00:00" (edição) | |
| 17 | 0:34 | "E não tem devolução." | `mercador` 2, close | |
| 18 | 0:35 | Custou a minha mesada inteira. | `c-beco` + `expressao-surpreso` | |
| 19 | 0:37 | E o meu videogame. | `c-beco` + `expressao-triste` | |
| 20 | 0:38 | E o meu boné da sorte. | `c-beco` + `expressao-chorando` | |
| 21 | 0:39 | Valeu cada centavo. | `expressao-apaixonado` + `pocao` | |
| 22 | 0:40 | O plano era perfeito. | `c-sala` + `pose-08-pensando` + `juca-poses-1` 4 | |
| 23 | 0:41 | Na hora do almoço, o Juca... | `c-sala` + `juca-poses-2` 1 | `objetos-escola` 1 na mesa, a câmera aproxima |
| 24 | 0:46 | Quando ela voltasse, eu ia estar bem na frente dela. | `c-sala` + `pose-05-bracos-cruzados` | `expressao-piscando` |
| 25 | 0:49 | Só tinha um problema. | `expressao-pensativo` | |
| 26 | 0:50 | O Juca tinha perdido os óculos... | `c-corredor` + `juca-poses-1` 1 | |
| 27 | 0:52 | Sem óculos, ele não enxerga nem a própria mão. | `juca-poses-1` 2 | `juca-poses-1` 2, close no rosto |
| 28 | 0:55 | Ele entrou na sala apertando os olhos... | `c-sala` + `juca-poses-1` 1 atravessando | |
| 29 | 0:57 | achou uma garrafinha... | `c-sala` (mesa da professora) + `garrafa-diretora` | |
| 30 | 0:58 | e despejou a poção inteira. | `juca-poses-1` 3 | |
| 31 | 0:59 | Só que não era a garrafinha da Bia. | `expressao-surpreso` | |
| 32 | 1:01 | Era a garrafinha da DIRETORA. | `garrafa-diretora`, soco forte | |
| 33 | 1:03 | A Diretora Gertrudes. | `c-corredor` + `diretora-poses-1` 1 | |
| 34 | 1:03 | A mulher mais brava da escola. | `diretora-normal` 1, close | |
| 35 | 1:05 | Uma vez, ela deu advertência pra um aluno... | `c-patio` + `alunos` 1 | `c-patio` + `diretora-poses-1` 2 |
| 36 | 1:08 | Ela pegou a garrafinha e deu um gole... | `c-corredor` + `diretora-poses-1` 3 | `diretora-poses-1` 3, close |
| 37 | 1:11 | Os olhos dela viraram dois corações. | `diretora-normal` 1 troca para `diretora-apaixonada` 1 | |
| 38 | 1:13 | E a primeira pessoa que ela viu... | `diretora-apaixonada` 1, a câmera aproxima | |
| 39 | 1:15 | fui eu. | `expressao-assustado`, soco forte | |
| 40 | 1:15 | "KROMO! MEU DOCINHO DE COCO!" | `c-corredor` + `diretora-poses-1` 4, tremor | |
| 41 | 1:17 | Eu corri. | `c-corredor` + `pose-02-correndo` atravessa a tela | |
| 42 | 1:17 | Ela correu atrás. | `c-corredor` + `diretora-poses-2` 1 atravessa a tela | |
| 43 | 1:18 | Me escondi no armário do corredor. | `c-corredor` + `expressao-assustado` (espiando por trás de um armário) | |
| 44 | 1:20 | Ela abriu a porta e suspirou... | `c-corredor` + `diretora-apaixonada` 3 | `diretora-apaixonada` 3, bem de perto |
| 45 | 1:23 | Pulei pela janela da cantina. | `c-cantina` + `pose-06-pulando` | |
| 46 | 1:24 | Ela pulou também. | `c-cantina` + `diretora-poses-2` 2 | |
| 47 | 1:25 | De salto alto. | `sapatos`, de perto | |
| 48 | 1:26 | E caiu em pé, sem desarrumar o coque. | `c-cantina` + `diretora-poses-2` 3 | |
| 49 | 1:28 | No meio da aula de matemática... buquê | `c-sala` + `diretora-poses-2` 4 entrando | `expressao-surpreso` |
| 50 | 1:32 | E colocou em cima do meu boletim. | `boletim` + `buque` caindo em cima | |
| 51 | 1:34 | Todas as minhas notas viraram dez. | `boletim` de perto (os dez na edição) | |
| 52 | 1:36 | Até a de educação física... | `expressao-pensativo` | |
| 53 | 1:38 | Na hora da saída, ela cantou no alto-falante... | `c-patio` (o alto-falante) | `c-patio` + `diretora-poses-3` 1 |
| 54 | 1:41 | Uma música inteira com o meu nome. | `c-patio` + `alunos` 2 e 3 | |
| 55 | 1:43 | Rimando Kromo com "meu amor de cromo". | `diretora-poses-3` 1, close | |
| 56 | 1:45 | A escola inteira parou pra olhar pra mim. | `cena-patio-alunos` | |
| 57 | 1:47 | Inclusive a Bia. | `bia-expr` 2 | |
| 58 | 1:48 | Eu tinha que desfazer aquilo. | `expressao-confiante` | |
| 59 | 1:49 | Corri até o beco do mercador. | `c-beco` + `pose-02-correndo` | |
| 60 | 1:51 | A barraca estava fechada. | `c-beco-fechado` | |
| 61 | 1:52 | Tinha uma placa: "Volto em doze horas." | `c-beco-fechado` + `objetos-escola` 3 (texto na edição) | |
| 62 | 1:54 | O relógio da praça marcava seis da tarde. | `relogios` 1; contador "06:00:00" | |
| 63 | 1:56 | Seis horas fugindo. | `expressao-chorando` | |
| 64 | 1:57 | Me escondi na lata de lixo. | `c-patio` + `pose-03-sentado` (escondido atrás de um banco) | |
| 65 | 1:59 | Ela achou. | `c-patio` + `diretora-poses-3` 2 | |
| 66 | 1:59 | Me fingi de estátua no pátio. | `c-patio` + `pose-04-apontando`, parado e duro como estátua | |
| 67 | 2:01 | Ela deu um abraço na estátua. | `c-patio` + `pose-04-apontando` + `diretora-poses-3` 3 | |
| 68 | 2:03 | O Juca tentou ajudar... | `c-patio` + `juca-poses-2` 2 atravessa a tela | `juca-poses-2` 2, close no capuz de sapo |
| 69 | 2:06 | Ela nem olhou pra ele. | `diretora-normal` 1 | |
| 70 | 2:08 | "Esse aí tem o capuz errado." | `diretora-normal` 4 | |
| 71 | 2:09 | Onze e meia da noite. | `relogios` 2; contador "00:30:00" | |
| 72 | 2:11 | Sem fôlego, eu fui parar no fim do corredor. | `c-fim-corredor` vazio | `c-fim-corredor` + `pose-09-caido` |
| 73 | 2:14 | E ela me encurralou. | `cena-encurralado` | |
| 74 | 2:15 | Sem saída. | `expressao-surpreso` | |
| 75 | 2:15 | Ela fechou os olhos... | `c-fim-corredor` + `diretora-apaixonada` 2, a câmera aproxima | |
| 76 | 2:17 | fez biquinho... | `diretora-apaixonada` 2, mais perto | |
| 77 | 2:17 | chegou mais perto... | `expressao-assustado`, tremendo | |
| 78 | 2:18 | Eu olhei pro relógio. | `relogios` 3; contador "00:01:00" | |
| 79 | 2:19 | Onze e cinquenta e nove. | `expressao-triste` | |
| 80 | 2:20 | E bateu meia-noite. | `relogios` 4, soco forte; contador "00:00:00" | |
| 81 | 2:21 | Ela piscou. | `diretora-apaixonada` 4 | |
| 82 | 2:22 | Ajeitou os óculos. | `c-fim-corredor` + `diretora-poses-3` 4 | |
| 83 | 2:23 | "Kromo? O que você está fazendo...?" | `diretora-normal` 4 | `expressao-feliz` |
| 84 | 2:26 | "Pra minha sala. AGORA." | `diretora-normal` 2, soco | |
| 85 | 2:27 | Levei uma advertência... | `c-sala-diretora` + `pose-03-sentado` | `expressao-triste`, close |
| 86 | 2:30 | Mas no dia seguinte, a Bia sentou do meu lado. | `c-sala` + `bia-poses` 3 | |
| 87 | 2:32 | "Você é o menino que pulou a janela...?" | `bia-expr` 3 | `expressao-envergonhado` |
| 88 | 2:35 | "Foi a coisa mais corajosa que eu já vi." | `bia-expr` 4 | `expressao-apaixonado` |
| 89 | 2:38 | Hoje a Bia é minha amiga. | `c-patio` + `bia-poses` 4 + `expressao-rindo` | |
| 90 | 2:39 | E o Juca achou os óculos. | `c-patio` + `juca-poses-2` 3 | |
| 91 | 2:41 | Estavam na cabeça dele o tempo todo. | `juca-poses-2` 4, de perto | |
| 92 | 2:43 | E a diretora... | `c-sala-diretora` vazia | |
| 93 | 2:44 | nunca mais foi a mesma comigo. | `c-sala-diretora` + `diretora-normal` 3 | |
| 94 | 2:46 | Toda semana, ela acha um motivo... | `c-sala-diretora` + `pose-03-sentado` | `diretora-normal` 3, close |
| 95 | 2:49 | E ontem... | `expressao-pensativo` | |
| 96 | 2:49 | a minha advertência veio com um coraçãozinho. | `advertencia`, bem de perto | |
| 97 | 2:51 | Será que o efeito passou mesmo? | `diretora-normal` 4; os olhos brilham em rosa por um quadro (edição) | |
