# Short S05: "NUNCA OLHE NA MOCHILA DELA 🕵️": as imagens

Situação em 10/12/2026: a base (`historia.md`) e a narração (`roteiro.md`) foram aprovadas
pelo usuário. Estes são os prompts das imagens, para o usuário gerar no ChatGPT [proposta].
Segue a identidade dos Shorts (`cerebro/shorts/identidade.md`): **no máximo 2 desenhos por
folha**, lado a lado, e a **biblioteca fixa de cenários** (`cerebro/shorts/biblioteca-fixa.md`):
os cenários que já existem não se geram de novo.

Como gerar no ChatGPT:
- **Cenários e cenas:** peça a imagem **em pé (retrato)**.
- **Folhas e objetos:** fundo transparente (PNG).
- **Folhas do Kromo:** anexe `producao/avatar/oficial/folha-4-vistas.png`.
- **Os outros personagens:** a 1ª folha de cada um sai sem anexo; nas outras, anexe a 1ª
  (está escrito em cada pedido). Por isso, gere a **folha 9a da Clara antes da cena 1**.
- Mande tudo num zip, com o nome de "Salve como". Toda imagem é conferida e, se vier errada,
  volta com o pedido de refazer. Depois de conferida, toda imagem passa pelo
  `ferramentas/ampliar.py` antes de montar.

**São 15 imagens novas** (a meta é de 12 a 15): 1 cena completa, 2 cenários, 3 folhas do
Kromo, 3 folhas da Clara, 2 do Edinho, 1 do Moleza, 1 da Dona Lurdinha e 2 folhas de objetos.
Para caber, os closes pequenos saem de recortes: o sininho e a nuca com o raio vêm da folha do
Moleza (11); o patinho que muda a voz, da folha 10a do Edinho; os óculos de visão noturna, de
dentro da mochila (13); o lápis sem a coruja, da ponta do lápis da folha 14 (a corujinha fica
perto da borracha); o alto-falante, do pátio da biblioteca fixa, de perto.

**Vem da biblioteca fixa (não gerar):**
- sala de aula: `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png` (0:25 e 2:27, a mesa
  com o lápis);
- pátio com o alto-falante no poste: `roteiros/s01-diretora-apaixonada/imagens/c-patio.png`
  (0:04 a 0:16, 0:59, 1:46, 2:02 e 2:20);
- corredor: `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png` (0:13 e 1:08, a lixeira);
- quadra de dia: `roteiros/s02-troquei-com-o-cachorro/imagens/c-quadra.png` (2:05 a 2:17, a
  final da gincana);
- figurantes (os alunos no pátio, no corredor e na multidão): `roteiros/s01-diretora-apaixonada/imagens/alunos.png`
  e `roteiros/s01-diretora-apaixonada/imagens/cena-patio-alunos.png` (pelo `"mais_imagens"` do `short.json`).

**Vem das imagens oficiais do Kromo (`producao/avatar/oficial/`), não gerar:**
- expressões: `confiante` (0:22, orgulhoso), `surpreso` (0:44, tonto, com tremida na edição;
  e 2:23), `envergonhado` (0:49), `pensativo` (1:30, confuso), `apaixonado` (1:35), `assustado`
  (1:42, chocado), `piscando` (1:07, sorriso inocente), `feliz` e `rindo`;
- poses: `pose-06-pulando` (0:19, a maior boca, falando sem parar), `pose-13-microfone` (1:48,
  gritando no microfone, com a expressão `bravo`), `pose-02-correndo` (2:06, correndo até a
  mesa de som e empurrando), `pose-03-sentado` (1:33, no armário de vassouras e 1:52, na
  biblioteca), `pose-05-bracos-cruzados`, `pose-08-pensando`;
- o sorriso nervoso (0:02 e 0:45): `roteiros/s02-troquei-com-o-cachorro/imagens/kromo-expr-2.png`
  (o desenho da direita), já feito para o S02.

O que fica sem imagem própria [minha escolha, para caber em 15]: a Clara apontando a
lanterninha (0:51 usa a `clara-expr-1`, desconfiada); a Dona Lurdinha sorrindo (1:55 usa a
`lurdinha`, com o dedo nos lábios, e o rosto do Kromo escutando). O contador, o "SUSPEITO", o
nome e qualquer letra entram na edição, nunca na imagem.

## A cena completa do 1º quadro (em pé)

### 1. A mochila aberta (a 1ª imagem do Short)

Salve como `imagens/cena-mochila.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e
`imagens/clara-poses.png` (gere a folha 9a antes). Entra em: 0:00 (o primeiro quadro: a imagem
mais clara do Short).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Uma sala de aula bem clara e ensolarada, em pé (retrato), vista na altura dos olhos de uma criança, com carteiras de blocos e uma lousa verde lisa, sem nada escrito. Em cima de uma carteira, no meio da imagem, uma mochila roxa com uma coruja de pano na frente, aberta, com o que tem dentro brilhando: um bigode falso preto, óculos de visão noturna verdes de lentes redondas e um aparelhinho roxo com uma luzinha piscando; luzinhas azuis e verdes saindo de dentro. No meio da largura, com as cabeças no terço de cima: à esquerda, o Kromo, exatamente o menino da folha de 4 vistas anexada, sem mudar nada: menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas, sorriso grande), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi: o Kromo com a pele morena clara de sempre, nada verde no rosto. Ele está de boca bem aberta, de olhos arregalados, segurando a aba da mochila. À direita, atrás da carteira, a Clara, exatamente a menina da folha anexada: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; duas tranças pretas lisas e compridas, com elásticos roxos; pele marrom-escura, olhos grandes e atentos; moletom cinza-claro de mangas dobradas e legging azul-marinho; tênis brancos de cadarço roxo. Ela está séria, de braços cruzados, olhando firme para ele. Todas as meninas e mulheres com cabelo liso (solto, rabo de cavalo, tranças lisas ou coque liso), nada cacheado, crespo ou armado; tons de pele variados de gente de verdade, nenhuma pele verde ou amarela. Tudo o que importa fica longe das beiradas da esquerda e da direita, porque a montagem corta um pedaço de cada lado. Nada importante na faixa da direita nem na quinta parte de baixo. Nada de arma, nem de brinquedo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cenários vazios (em pé)

### 2. A sala de aula: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png`
(0:25 e 2:27, a mesa do Kromo com o lápis).

### 3. O pátio com o alto-falante: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-patio.png`
(o alto-falante no poste: 0:04 a 0:16, 0:59, 1:46, 2:02 e 2:20; o alto-falante de perto é um
zoom dele).

### 4. O corredor: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png`
(0:13, os alunos de cabeça baixa; 1:08, a lixeira verde, que vem com o Kromo na folha 8b).

### 5. A quadra da gincana: não gerar

Não gerar: usa o cenário da biblioteca fixa `roteiros/s02-troquei-com-o-cachorro/imagens/c-quadra.png`
(a quadra de dia: 2:05 a 2:17, a final da gincana).

### 6. A biblioteca da escola

Salve como `imagens/c-biblioteca.png`. Não anexe nada. Entra em: 1:23 e 1:26 (a Dona Lurdinha e
a gaveta), 1:52 a 1:59 (o castigo sem voz). Entra na biblioteca fixa dos Shorts: depois serve
para outros Shorts.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A biblioteca de uma escola, em pé (retrato), visto na altura dos olhos de uma criança, com estantes altas de madeira cheias de livros de lombadas coloridas e lisas, sem nenhuma letra, um balcão de madeira com uma gaveta na frente, um abajur verde em cima do balcão, uma mesa comprida com cadeiras e uma janela grande com o sol entrando. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, parede lisa. Nada importante na beirada da direita. Nenhum cartaz, placa ou livro com letras.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### 7. A base: o armário de vassouras com telas

Salve como `imagens/c-base.png`. Não anexe nada. Entra em: 1:33 a 1:40 (escondidos no armário,
"fiquei sem assunto", a pasta da missão).

```
Luz e cores: fim de tarde e luz de abajur, âmbar e quente, com sombras longas em azul-petróleo; destaques em vermelho nas pistas.

Um armário de vassouras de escola virado base secreta de espiã, em pé (retrato), visto na altura dos olhos de uma criança, apertado e engraçado: vassouras, rodos e baldes encostados nos cantos, prateleiras com produtos de limpeza de rótulos lisos, uma lampadinha pendurada no teto e, na parede do fundo, três telinhas de computador velhas de blocos mostrando só formas coloridas e um mapa da escola de linhas, sem nenhuma letra ou número, com fios vermelhos ligando fotos lisas presas com tachinhas num quadro de cortiça. O lugar está totalmente vazio, sem nenhuma pessoa. A faixa do meio, de cima a baixo, fica livre. O chão ocupa só a quinta parte de baixo; no alto, parede lisa. Nada importante na beirada da direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## O Kromo (anexe `producao/avatar/oficial/folha-4-vistas.png` em todas)

### 8a. Kromo: poses 1 (a mochila errada e o cochicho)

Salve como `imagens/kromo-poses-1.png`. Entra em: 0:29 (com a mochila roxa nas mãos) e 1:04
(cochichando no ouvido do Moleza).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. Poses bem exageradas, cheias de movimento: à esquerda, segurando com as duas mãos, na frente do peito, uma mochila roxa com uma coruja de pano na frente, olhando para ela de boca aberta, curioso; à direita, inclinado para o lado, na ponta dos pés, cochichando com a mão em concha na frente da boca, com cara de quem conta um segredo enorme. A pele dele é a bege-clara de sempre (a morena clara da referência), nada verde no rosto. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 8b. Kromo: poses 2 (a lixeira e sem voz)

Salve como `imagens/kromo-poses-2.png`. Entra em: 1:08 (a tocaia de dentro da lixeira verde) e
1:48 a 1:52 (sem voz, mão na garganta).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. À esquerda: escondido dentro de uma lixeira verde de blocos, alta e redonda, com a tampa levantada um pouquinho, só o capuz de zumbi e os olhos aparecendo pela fresta, espiando de lado, engraçado. À direita: de corpo inteiro, de pé, sem voz, com uma mão na garganta e a outra aberta no ar, a boca aberta sem sair som nenhum e as sobrancelhas para cima, aflito e engraçado. A pele dele é a bege-clara de sempre (a morena clara da referência), nada verde no rosto. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### 8c. Kromo: poses 3 (olhando para trás e escutando)

Salve como `imagens/kromo-poses-3.png`. Entra em: 2:24 e 2:31 (olhando para trás, para a
Clara) e 1:59 (escutando de olhos fechados).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 desenhos do mesmo personagem de corpo inteiro, lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), com bastante espaço vazio em volta e fundo transparente. Os 2 desenhos do mesmo tamanho. Poses bem exageradas: à esquerda, de costas meio virado, olhando para trás por cima do ombro, com um sorriso calmo de canto e a boca fechada, como quem guarda um segredo; à direita, de pé, de olhos fechados, com a mão em concha atrás da orelha, escutando com atenção, a cabeça um pouco inclinada e um sorriso pequeno. A pele dele é a bege-clara de sempre (a morena clara da referência), nada verde no rosto. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

## A Clara (2 desenhos por folha)

### 9a. Clara: poses

Salve como `imagens/clara-poses.png`. Não anexe nada: é a primeira imagem dela e vira a
referência das outras (e da cena 1). Entra em: 0:46 (braços cruzados) e 1:27 (escrevendo no
caderninho).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; duas tranças pretas lisas e compridas, com elásticos roxos; pele marrom-escura, olhos grandes e atentos; moletom cinza-claro de mangas dobradas e legging azul-marinho; tênis brancos de cadarço roxo; mochila roxa com uma coruja de pano na frente. As tranças são bem lisas e retas, nada cacheado, crespo ou armado.

1. À esquerda: de pé, de braços cruzados, séria, olhando firme para a frente, com a mochila nas costas.
2. À direita: escrevendo rápido num caderninho roxo pequeno, de olhos apertados, concentrada, com a ponta da língua para fora; as páginas só com rabiscos cinza lisos, sem nenhuma letra.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 9b. Clara: expressões 1

Salve como `imagens/clara-expr-1.png`. Anexe `imagens/clara-poses.png`. Entra em: 0:41 e 0:56
(séria), 0:51 (desconfiada, "Eu sei." e a missão).

```
Folha de expressões com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; duas tranças pretas lisas e compridas, com elásticos roxos; pele marrom-escura, olhos grandes e atentos; moletom cinza-claro de mangas dobradas e legging azul-marinho; tênis brancos de cadarço roxo; mochila roxa com uma coruja de pano na frente. As tranças são bem lisas e retas, nada cacheado, crespo ou armado. Se houver uma imagem anexada, ela é exatamente a personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. À esquerda: séria, de sobrancelhas retas e boca reta, com um dedo levantado, como quem diz "você não viu nada".
2. À direita: desconfiada, de um olho apertado e uma sobrancelha levantada, com a mão no queixo.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 9c. Clara: expressões 2

Salve como `imagens/clara-expr-2.png`. Anexe `imagens/clara-poses.png`. Entra em: 1:44
(magoada) e 2:26 (sorriso de canto, o "PARA SEMPRE").

```
Folha de expressões com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; duas tranças pretas lisas e compridas, com elásticos roxos; pele marrom-escura, olhos grandes e atentos; moletom cinza-claro de mangas dobradas e legging azul-marinho; tênis brancos de cadarço roxo; mochila roxa com uma coruja de pano na frente. As tranças são bem lisas e retas, nada cacheado, crespo ou armado. Se houver uma imagem anexada, ela é exatamente a personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. À esquerda: magoada, de sobrancelhas caídas, olhando para o lado e segurando a alça da mochila com as duas mãos.
2. À direita: um sorriso de canto, pequeno e esperto, de olhos meio fechados, feliz por dentro.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Os outros personagens (2 desenhos por folha)

### 10a. Edinho do Som: poses

Salve como `imagens/edinho-poses.png`. Não anexe nada: é a referência dele. Entra em: 1:12 e
1:15 (parado sem piscar, sorriso de locutor), 2:11 (na fantasia sem a cabeça, com o patinho) e
2:17 (sorrindo, com os alunos em volta).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 14 anos, mais alto que os outros alunos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabeça raspada, com um raio desenhado na nuca; pele marrom-clara, sorriso largo; camisa de flores laranja e bermuda jeans; tênis vermelhos; fones grandes no pescoço; crachá do grêmio sem texto.

1. À esquerda: parado, duro como uma estátua, de frente, braços colados no corpo, olhos bem abertos sem piscar e um sorriso largo de locutor de rádio.
2. À direita: vestido com a fantasia de mascote de bicho-preguiça marrom-acinzentado de blocos, com barriga cor de areia e laço vermelho com sininho dourado, mas sem a cabeça da fantasia (a cabeça dele de fora, raspada), segurando na mão um patinho amarelo de borracha com um microfone pequeno preso nele, com um sorriso sem graça.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 10b. Edinho do Som: o papelão e a vergonha

Salve como `imagens/edinho-papelao.png`. Anexe `imagens/edinho-poses.png`. Entra em: 2:09 (o
Edinho de papelão caído) e 2:15 ("Eu só queria que alguém ouvisse a minha rádio").

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 14 anos, mais alto que os outros alunos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabeça raspada, com um raio desenhado na nuca; pele marrom-clara, sorriso largo; camisa de flores laranja e bermuda jeans; tênis vermelhos; fones grandes no pescoço; crachá do grêmio sem texto. Se houver uma imagem anexada, ele é exatamente o personagem dela.

1. À esquerda: um recorte de papelão do tamanho dele, plano e fino, com a figura dele parado e sorrindo pintada na frente, caído duro de costas, deitado na horizontal, com a borda marrom do papelão aparecendo e um suporte de papelão dobrado atrás; engraçado.
2. À direita: o menino de verdade, envergonhado, de ombros encolhidos, olhando para baixo, com as mãos juntas na frente e as bochechas vermelhas.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 11. Moleza, o mascote: poses

Salve como `imagens/moleza-poses.png`. Não anexe nada. Entra em: 0:59 e 1:02 (de braços
abertos, abraçando o Kromo), 1:05 (o laço com o sininho, recortado de perto), 1:17 e 1:22
(abraçando a lixeira; a nuca com o raio, recortada de perto).

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: fantasia de mascote de bicho-preguiça, um pouco maior que um aluno do 9º ano, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; pelo marrom-acinzentado, mancha clara em volta dos olhos sonolentos, sorriso calmo; barriga cor de areia; braços compridos com garras de pano macias; laço vermelho com um sininho dourado; pés marrom-escuros.

1. À esquerda: de frente, de braços bem abertos, pronto para um abraço lento, com o laço vermelho e o sininho dourado bem visíveis no pescoço.
2. À direita: de costas, abraçando uma lixeira verde de blocos, alta e redonda, com carinho; na nuca da fantasia, uma costura aberta, e pela abertura aparece um pedacinho da nuca de um menino de pele marrom-clara, com o cabelo raspado e um raio desenhado nele.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 12. Dona Lurdinha: poses

Salve como `imagens/lurdinha-poses.png`. Não anexe nada. Entra em: 1:23 (abrindo a gaveta,
com o fone), 1:26 ("Shhh") e 1:55 ("Silêncio não é vazio, menino").

```
Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro na sua metade da imagem (esquerda e direita), de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: mulher de uns 50 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto curto e liso, com uma mecha branca; pele morena, óculos pequenos dourados; cardigã comprido verde-musgo, blusa branca e saia marrom; sapatos pretos. O cabelo é curtinho, liso e reto, nada cacheado, crespo, armado ou em coque.

1. À esquerda: tirando de uma gaveta de madeira aberta um fone de ouvido pequeno e escondido, olhando para os lados, misteriosa.
2. À direita: de pé, séria, com o dedo na frente dos lábios fazendo "shhh", por cima dos óculos.

Os 2 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Objetos (fundo transparente, 2 por imagem)

### 13. A mochila aberta e o apagador de memória

Salve como `imagens/objetos-mochila.png`. Não anexe nada. Entra em: 0:32 e 0:33 (a mochila de
perto e aberta), 0:37 (os óculos, recortados de dentro da mochila) e 0:42 (o apagador piscando,
antes da tela branca).

```
2 objetos lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), vistos de frente, um pouco de cima, com margem em volta. À esquerda: uma mochila roxa com uma coruja de pano na frente, aberta, e o que tem dentro saindo para fora e brilhando: um bigode falso preto, óculos de visão noturna verdes de lentes redondas grandes, bem visíveis por cima de tudo, e um aparelhinho roxo com uma luzinha; luzinhas azuis e verdes saindo de dentro. À direita: o apagador de memória, um aparelhinho roxo do tamanho de uma caneta grossa, com um botão vermelho redondo e uma lâmpada na ponta soltando um clarão branco. Nada de arma, nem de brinquedo. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### 14. A pasta da missão e o lápis

Salve como `imagens/objetos-pasta-lapis.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`
(a foto da pasta é o Kromo). Entra em: 1:37 e 1:40 (a pasta; o "SUSPEITO" entra na edição),
0:25 (o lápis, recortado só na ponta, sem a coruja) e 2:27 (o lápis com a corujinha).

```
2 objetos lado a lado, cada um inteiro na sua metade da imagem (esquerda e direita), vistos de cima, com margem em volta. À esquerda: uma pasta de papel pardo aberta, com uma foto quadrada do rosto do menino da imagem anexada (o capuz verde-limão de cabeça de zumbi com o curativo em X, a pele morena clara de sempre, nada verde no rosto) presa no canto com um clipe prateado, e o resto da folha só com linhas cinza lisas, sem nenhuma letra, número ou carimbo. À direita: um lápis amarelo de madeira comprido, com a ponta apontada de um lado e uma borracha rosa do outro; perto da borracha, uma corujinha roxa pequena desenhada à mão na madeira, fofa. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```
