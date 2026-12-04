# Imagens do vídeo 01: prompts para gerar

Pedido do usuário em 03/12/2026: "Para a criação de imagens gere o prompt completo
e mande para mim. Não gere imagens pelo eleven labs e evite usar a open art".
Então: eu escrevo os prompts, o usuário gera as imagens e manda de volta no chat,
e eu monto o vídeo com elas.

Situação: **as imagens do gancho (0:00 a 0:37) foram todas geradas pelo
usuário no ChatGPT em 03/12/2026.** Vieram em duas levas: na primeira, todas
menos a cena 1A; na segunda (um zip com 12 imagens), a cena 1A, as cenas 3 e 7
refeitas e a cena 5 com balões no lugar da faixa ("Ficam os balões", o
usuário confirmou em 03/12/2026). Elas estão em
`roteiros/01-zero-vira-zumbi/imagens/`, cada uma com o nome da cena, e já
estão no teste do gancho (`producao/testes/2026-12-03-gancho-chatgpt/`), onde
está a conferência de cada uma. Os prompts das outras partes entram aqui
quando o roteiro delas estiver aprovado.

**O primeiro minuto (03/12/2026).** O usuário pediu "Crie o primeiro minuto de
vídeo para eu ver". O minuto vai do gancho até "por via das dúvidas", as 4
primeiras linhas do bloco seguinte ("O mundo em piadas"). Para elas faltam 3
imagens: as cenas 11, 12 e 13, no fim deste arquivo. Até o usuário gerar,
o teste usa imagens provisórias (`producao/testes/2026-12-03-primeiro-minuto/`).

**Começo novo (03/12/2026).** O usuário pediu: "Troque o começo. A foto de um
zero é muito ruim. Faça uma perspectiva em primeira pessoa recebendo uma prova
com 0. Logo ela sai correndo desesperada, gritando e vai se transformando em
zumbi". A primeira linha do gancho virou duas no `roteiro.md` ("Nesta cidade,
quem tira zero" e "vira zumbi:"). As cenas 1 (o meteoro) e 4 (o zumbi e o
brócolis) saíram do gancho; no lugar delas entram as cenas **1A, 1B e 4B** e a
**folha da aluna**, abaixo. A aluna vem recortada, com fundo transparente, para
correr, tremer e virar zumbi por cima do cenário vazio (o jeito da
`cerebro/biblioteca/estilo.md`).

O primeiro vídeo teste do gancho (`producao/testes/2026-12-03-gancho/`) usou 8
imagens feitas no OpenArt antes desse pedido, e eu improvisei as que faltaram
(as cenas 7 e 9 e o Kromo zumbi). Com os prompts abaixo, o usuário refez tudo
no ChatGPT.

## Como usar

1. Primeiro faça o **Kromo zumbi** (pedido 6 de
   `producao/avatar/prompts-chatgpt.md`). As cenas 8 e 9 precisam dele.
2. Gere as cenas na ordem abaixo, todas na mesma conversa, para a escola, a
   diretora e os zumbis saírem iguais em todas. Quando o prompt pedir, anexe a
   imagem indicada.
3. Baixe cada imagem em PNG, no maior tamanho que der, e mande no chat do
   Claude com o número da cena no nome (por exemplo, `cena-02.png`).
4. Se alguma sair com texto, letras ou logotipo que não foram pedidos, peça:
   "Refaça igual, sem nenhum texto".

Se o gerador recusar por causa da palavra "Roblox", troque "no visual do
Roblox" por "no visual de um jogo de blocos".

O que eu acrescento na edição (não precisa estar na imagem): a legenda, o
zero vermelho na prova (escrito aos poucos, como a caneta escreve), a corrida
e a transformação da aluna, o gabarito com o carimbo FALSO e os números 10, 9
e 8 no telão, o nome da festa e o X vermelho por cima, os ponteiros do relógio correndo, o tom de
foto antiga da lembrança, o efeito de rebobinar, o título SEGUNDA-FEIRA e o
clarão do relâmpago da cena 12.

## Como os personagens e o meteoro são

O que está marcado [história] vem da história aprovada (`historia.md`). O resto
é escolha minha e pode mudar.

- **A aluna do zero** (só aparece na abertura; é ela quem recebe a prova com
  zero e vira zumbi) [usuário pediu a cena; o visual é escolha minha]: menina
  de uns 11 anos, cabelo ruivo-alaranjado em duas marias-chiquinhas com
  elásticos amarelos, sardas, camiseta amarela com uma estrela branca no
  peito, saia jeans e tênis vermelhos. Zumbi, fica com a pele verde-acinzentada
  dos outros zumbis (#98BF8C) e os olhos caídos.
- **A professora da prova** (só aparece na abertura, desfocada): cabelo
  castanho curto, óculos de armação vermelha, blusa verde-água e caneta
  vermelha na mão.
- **Alunos zumbis:** verdes, lentos, andam com os braços para a frente,
  adoram brócolis e não mordem ninguém [história]. Crianças de uns 11 anos com
  pele verde-acinzentada clara (#98BF8C), olhos caídos de sono, cabelos e
  roupas do dia a dia variados.
- **Diretora Socorro:** coque alto, óculos na ponta do nariz, megafone
  [história]. Cabelo grisalho, blazer roxo, megafone branco.
- **Duda:** óculos redondos, coque com um lápis espetado, caneta vermelha no
  bolso, um caderno de cada cor [história]. Cabelo castanho-escuro, lápis
  amarelo, camisa azul-clara com gravatinha azul e saia azul-marinho (como no
  teste).
- **Kromo zumbi:** pele verde-acinzentada, diferente do verde-limão do
  moletom, e olhos caídos [história]. A mesma pele dos alunos zumbis. Prompt:
  pedido 6 do avatar.
- **O meteoro:** verde, redondo, com um buraco no meio, igual a um zero; está
  na quadra há 50 anos e brilha quando alguém vira zumbi ou volta a ser gente
  [história].

## Onde cada imagem entra

Os números das linhas são os de depois da divisão da primeira linha (o gancho
agora tem 17 linhas).

| Cena | Imagem | Linhas do gancho | Gerada no ChatGPT (03/12/2026) |
|---|---|---|---|
| 1A | A prova com zero, em primeira pessoa (nova) | 1 | `imagens/cena-1a.png` (segunda leva) |
| 1B | O corredor vazio (nova) | 2 (a aluna corre por cima) | `imagens/cena-1b.png` |
| Folha da aluna | A aluna em 4 desenhos, com fundo transparente (nova) | 2 e 3 | `imagens/folha-aluna.png` |
| 4B | O refeitório vazio, com o brócolis (nova) | 3 (a aluna zumbi anda por cima) | `imagens/cena-4b.png` |
| 2 | A quadra dos zumbis e a diretora | 4 e 5 (desfocada, atrás do Kromo) | `imagens/cena-02.png` |
| 3 | A diretora e o telão | 6, 10, 13 e 16 | `imagens/cena-03.png`, refeita na segunda leva: agora com o coque alto e os óculos na ponta do nariz |
| 5 | A festa (era a faixa) | 7 | `imagens/cena-05.png`: na segunda leva veio com balões na grade, sem a faixa, e o usuário escolheu ficar com ela ("Ficam os balões", 03/12/2026); a faixa da primeira leva ficou guardada em `imagens/cena-05-faixa.png` |
| 6 | A multidão virando a cabeça | 8, 14 e 15 (desfocada, atrás do Kromo) | `imagens/cena-06.png` |
| 7 | O zumbi atrasado e o relógio | 9 | `imagens/cena-07.png`, refeita na segunda leva: o zumbi do meio, de costas, com a cabeça virada só até a metade |
| 8 | A Duda e o Kromo zumbi | 11 | `imagens/cena-08.png` |
| 9 | A lembrança: a Duda ensinando | 12 | `imagens/cena-09.png` |
| 10 | A rua na segunda-feira | 17 | `imagens/cena-10.png` |
| Kromo zumbi | corpo inteiro e 8 expressões (pedido 6 do avatar) | 5, 14 e 15 | em `producao/avatar/oficial/`: `pose-zumbi-andando.png` e as 2 folhas `expressoes-zumbi-*.png` |
| 11 | A cidade vista de cima (primeiro minuto) | linha 1 de "O mundo em piadas" | `imagens/cena-11.png` (terceira leva) |
| 12 | A escola debaixo da nuvem preta (primeiro minuto) | linha 2 de "O mundo em piadas" | `imagens/cena-12.png` (terceira leva) |
| 13 | As mães com o saco de brócolis (primeiro minuto) | linhas 3 e 4 de "O mundo em piadas" (a 4 é a mãe da frente, de perto) | `imagens/cena-13.png`: refeita pelo usuário (03/12/2026), com a pele das mães variada e as crianças saindo; a primeira versão tinha a pele amarela (veja a cena 13, mais abaixo) |
| ~~1~~ | ~~O meteoro em forma de zero~~ | saiu do gancho em 03/12/2026 | o usuário não gostou |
| ~~4~~ | ~~O zumbi e o brócolis~~ | trocada pela 4B, com a aluna | — |

## O estilo (já está dentro de cada prompt)

Os prompts seguem o cérebro do canal (`cerebro/prompt.md`): os cenários e as
cenas começam com a linha do tema `escola` (`cerebro/temas.md`), que dá a luz
e as cores, e todos terminam com o bloco de estilo do tipo de imagem, inteiro,
sem mudar uma palavra. A folha da aluna não leva a linha do tema. O teste
`ferramentas/test_cerebro.py` confere.

Refeitos assim em 03/12/2026 [minha escolha, para seguir o cérebro]. O que
cada cena mostra não mudou, com três exceções: a luz de todas é a do tema
(manhã de sol; o "dia nublado" das cenas da quadra saiu); os pedidos de "sem
número" foram para a descrição da cena; e a faixa da festa (cena 5) agora sai
sem texto, porque nenhuma imagem gerada leva letras (`cerebro/regras.md`,
parte 2): o "FESTA DE SÁBADO" entra na edição.

## Cena 1A. A prova com zero, em primeira pessoa (nova)

Linha 1: "Nesta cidade, quem tira zero". Vista pelos olhos da aluna. O
quadrado da nota precisa sair **vazio**: na edição, a caneta vermelha escreve o
zero nele, na palavra "zero", e a câmera dá um tranco.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Vista em primeira pessoa, pelos olhos de uma menina de uns 11 anos sentada na carteira da sala de aula, olhando para baixo, para a mesa. Em primeiro plano, embaixo, as duas mãos dela (mãos de blocos de personagem de jogo, com as mangas curtas de uma camiseta amarela aparecendo nas bordas da imagem) seguram pelas pontas uma folha de prova branca que acabou de ser entregue. A folha está no centro da imagem, reta e de frente para a câmera, ocupando quase metade da imagem. Ela tem linhas de questões com rabiscos cinza de lápis, sem nenhuma letra ou número legível, e, no canto de cima à direita da folha, um quadrado grande e vazio, com a borda preta, para a nota: o quadrado fica totalmente em branco. Atrás da folha, desfocada, a professora em pé do outro lado da carteira, vista da cintura para cima: cabelo castanho curto, óculos de armação vermelha, blusa verde-água e uma caneta vermelha na mão, com cara séria. Ao fundo, também desfocados, a lousa verde, outras carteiras e alguns alunos. Luz da manhã entrando pela janela.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

Na edição: o plano entra com o tranco de câmera ("soco"); na palavra "zero",
a caneta escreve um zero vermelho enorme no quadrado (0,35 s), com som de
caneta riscando; a câmera aproxima um pouco, devagar, até o corte.

**Como saiu (03/12/2026, segunda leva):** como o prompt pedia, com o quadrado
da nota vazio e nenhuma letra na folha (só rabiscos). A professora saiu
nítida, e não desfocada; não atrapalha, porque a folha domina a imagem. Na
montagem, o zero entra no meio do quadrado (`"nota"`: x 0,634, y 0,526,
tamanho 0,23), um pouco maior que ele, e uma pausa de 0,5 s antes da linha 2
deixa o zero pronto na tela por uns 0,3 s antes do corte.

## Cena 1B. O corredor vazio (nova)

Linha 2: "vira zumbi:". É o cenário: a aluna (folha da aluna) entra recortada
por cima. Anexe a imagem da cena 1A, para a escola sair igual.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. Corredor de uma escola, visto de frente, na altura dos olhos de uma criança, com o ponto de fuga bem no meio da imagem: armários coloridos dos dois lados (azuis, amarelos e vermelhos), portas das salas de aula, quadros de aviso com papéis coloridos, piso de lajotas brilhando e luzes no teto. O corredor está totalmente vazio, sem nenhuma pessoa, e o meio dele fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Folha da aluna (nova): 4 desenhos com fundo transparente

Linhas 2 e 3. Uma imagem só, com a aluna 4 vezes, numa grade de 2 por 2. Eu
recorto cada desenho e animo: ela vem correndo do fundo do corredor até a
câmera, tremendo e gritando, e vira zumbi no caminho (o desenho 1 se funde no
2 e o 2 no 3); depois, no refeitório, anda devagar (desenho 4). Peça a imagem
em PNG **com fundo transparente**, como nas imagens oficiais do Kromo.

```
Folha de personagem com 4 desenhos da mesma menina, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

A menina: uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo ruivo-alaranjado em duas marias-chiquinhas com elásticos amarelos, sardas, camiseta amarela com uma estrela branca no peito, saia jeans e tênis vermelhos.

1. Em cima, à esquerda: correndo de frente para a câmera, desesperada, gritando com a boca bem aberta, olhos arregalados com lágrimas voando, os dois braços para o alto e as marias-chiquinhas voando. Pele normal.
2. Em cima, à direita: a mesma pose e o mesmo ângulo, no meio da transformação em zumbi: manchas verde-acinzentadas (#98BF8C) subindo pelas mãos, pelos braços e por metade do rosto, um olho já caído de sono, ainda gritando.
3. Embaixo, à esquerda: a mesma pose e o mesmo ângulo, ainda com os dois braços para o alto, já zumbi: pele toda verde-acinzentada clara (#98BF8C), olhos caídos de sono e boca aberta num gemido. A roupa e o cabelo continuam iguais, só um pouco amassados.
4. Embaixo, à direita: a mesma menina zumbi, de corpo inteiro, vista de lado e virada para a direita, andando bem devagar com os dois braços esticados para a frente e a boca aberta.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

Se o fundo vier branco em vez de transparente, peça: "Refaça igual, com o
fundo transparente". Se a pose dos desenhos 1 a 3 mudar entre eles, peça:
"Deixe os desenhos 2 e 3 exatamente na pose do 1, mudando só a pele e o rosto".

## Cena 4B. O refeitório vazio, com o brócolis (nova)

Linha 3: "verde, lento e louco por brócolis." É o cenário: a aluna zumbi
(desenho 4 da folha) anda por cima, devagar, da esquerda até o prato. Anexe a
imagem da cena 1A.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. Refeitório de uma escola visto de lado, na altura dos olhos de uma criança. À direita, uma mesa comprida com um prato enorme cheio de brócolis fresco, verde-vivo, brilhando de leve como se fosse um tesouro. Ao fundo, o balcão com bandejas de comida, bancos e janelas com luz de sol. A metade esquerda e o meio da imagem ficam livres, com o chão liso e sem ninguém.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 1 (antiga, fora do gancho). O meteoro em forma de zero

Saiu do gancho em 03/12/2026 ("A foto de um zero é muito ruim"). O meteoro
continua na história (a origem da regra, por volta de 1:25); o prompt dele
será refeito quando essa parte for montada. O antigo fica aqui como registro.

Era a linha 1: "Nesta cidade, quem tira zero vira zumbi:"

```
Plano aberto da quadra de esportes ao ar livre de uma escola, ao entardecer. No meio da quadra, cravado no chão, um meteoro enorme de pedra verde com o formato exato do número zero: um anel oval grosso, em pé, com um buraco no meio. Ele brilha verde por dentro, com faíscas verdes flutuando em volta e rachaduras no chão em volta dele. Linhas da quadra pintadas no chão, tabelas de basquete, arquibancada e o prédio da escola ao fundo, céu roxo e laranja. Sem pessoas. Misterioso e empolgante.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 2. A quadra dos zumbis e a diretora

Linhas 4 e 5: "E naquela sexta-feira, cento e doze alunos da minha escola
estavam assim, eu inclusive." Esta cena define a escola, a diretora e os
zumbis; as cenas 3, 4, 6 e 7 usam ela como referência.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Quadra de esportes ao ar livre de uma escola, lotada de alunos zumbis em pé, vistos de costas e de lado. Os zumbis são crianças de uns 11 anos com pele verde-acinzentada clara (#98BF8C), olhos caídos de sono, ombros caídos e braços meio esticados para a frente; cabelos de cores e cortes variados e roupas do dia a dia de cores variadas, um pouco amassadas. No fundo da quadra, um palquinho de madeira com um púlpito; em cima dele, a diretora da escola: uma senhora brava de cabelo grisalho preso num coque alto, óculos pequenos na ponta do nariz e blazer roxo, falando num megafone branco. Atrás e acima do palco, um telão grande ao ar livre numa estrutura de metal, desligado, com a tela cinza-escura lisa e vazia. Num canto da quadra, ao fundo, um meteoro de pedra verde em forma de zero, cravado no chão e brilhando de leve.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 3. A diretora e o telão

Linhas 6, 10, 13 e 16: o gabarito falso e a contagem "Dez", "Nove", "Oito".
Anexe a imagem da cena 2. O telão precisa sair desligado e liso: o gabarito e
os números entram na edição.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada como referência da diretora, do palco e do telão. Plano mais perto da mesma cena: a mesma diretora (cabelo grisalho num coque alto, óculos pequenos na ponta do nariz, blazer roxo) no palquinho de madeira, gritando no megafone branco, vista dos joelhos para cima e um pouco de baixo, no terço esquerdo da imagem. Atrás dela, o mesmo telão ao ar livre ocupa os dois terços de cima, à direita: um retângulo reto, de frente para a câmera, com a tela cinza-escura lisa, desligada e sem nada. O megafone e a cabeça da diretora podem cobrir um pedaço do canto esquerdo do telão. Prédio da escola e árvores dos lados.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Como saiu (03/12/2026):** na primeira leva, a diretora saiu com o cabelo
grisalho todo cacheado, sem o coque, e com óculos vermelhos nos olhos. O
usuário refez a cena ("Refaça igual, mas com o cabelo grisalho preso num coque
alto e óculos pequenos na ponta do nariz"), e na segunda leva ela veio como a
história manda: coque alto preso com contas douradas e óculos pequenos na ponta
do nariz; o resto da imagem ficou igual. O telão saiu cinza 55, mais claro que
o das imagens antigas: na montagem, a inserção `tela` usa `"limiar": 65`. As
cores estão um pouco fracas (0,38): `"saturacao": 1.15`.

## Cena 4 (antiga, trocada pela 4B). O zumbi e o brócolis

Era a linha 2: "verde, lento e louco por brócolis." Trocada pela cena 4B em
03/12/2026, para a aluna da abertura aparecer já zumbi. Anexe a imagem da
cena 2.

```
Use os alunos zumbis da imagem anexada como referência. Um aluno zumbi igual a eles (pele verde-acinzentada clara, olhos caídos de sono) anda bem devagar, com os dois braços esticados para a frente e a boca aberta, até uma mesa do refeitório da escola onde há um prato enorme cheio de brócolis fresco, brilhando de leve como se fosse um tesouro. Ao fundo, o refeitório com bandejas de comida e bancos. Corpo inteiro, visto de lado: o zumbi à esquerda e o brócolis à direita.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagem com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 5. A faixa da festa

Linha 7: "Ou essa pessoa se entrega até eu chegar no zero, ou não tem festa pra
ninguém." Na edição, o nome "FESTA DE SÁBADO" entra no meio da faixa
(inserção `titulo`) e, na palavra "ninguém", o X vermelho por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Uma faixa de festa grande e colorida, presa na grade de uma quadra de escola, de frente para a câmera e ocupando quase a imagem toda. O meio da faixa é liso, de uma cor clara só, sem nada escrito. Em volta dela, balões, bandeirinhas e confete. Prédio da escola ao fundo. Ninguém na quadra.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 6. A multidão virando a cabeça

Linha 8: "Cento e doze zumbis viraram a cabeça, bem devagar,". Também é o fundo
desfocado dos closes do Kromo nas linhas 14 e 15. Anexe a imagem da cena 2.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use os alunos zumbis da imagem anexada como referência. Uma multidão apertada desses mesmos alunos zumbis na quadra da escola, vista de frente, na altura dos olhos: crianças de uns 11 anos com pele verde-acinzentada clara (#98BF8C), olhos caídos de sono, cabelos e roupas do dia a dia variados. Todos estão com a cabeça virada devagar para a câmera, olhando direto para quem assiste, com olhar vazio de zumbi e boca aberta; algumas cabeças ainda estão no meio da virada, tortas. Engraçado, com um suspense de brincadeira.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 7. O zumbi atrasado e o relógio

Linha 9: "e teve um que só terminou de virar no recreio." Anexe a imagem da
cena 2. Na edição, os ponteiros do relógio correm até a hora do recreio.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

A mesma quadra e os mesmos alunos zumbis da imagem anexada. Na frente, a multidão já está virada para a câmera, um pouco desfocada. Lá no fundo, no meio da imagem, um único aluno zumbi ainda está de costas, com a cabeça virada só até a metade, parado no meio da virada. Na parede do prédio da escola, acima dele, um relógio redondo de parede, grande, de frente para a câmera, com o mostrador branco sem números, só com as marcas das horas em traços pretos, e ponteiros pretos. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Como saiu (03/12/2026):** o relógio saiu certo, sem números. Na primeira
leva, o zumbi atrasado já estava de costas, mas com a cabeça virada toda para
a câmera, e parecia de frente, como os outros. O usuário refez a cena ("Refaça
igual, mas com o aluno zumbi do meio de costas para a câmera e a cabeça virada
só até a metade"), e na segunda leva a cabeça dele está virada só até a
metade. Na montagem, a câmera abre um pouco mais (zoom de 1,35 a 1,40) para
mostrar o relógio e ele no mesmo plano.

## Cena 8. A Duda e o Kromo zumbi

Linha 11: "Do meu lado estava a Duda, a única da minha sala que ainda era
gente." Anexe o Kromo zumbi de corpo inteiro (pedido 6 do avatar) e a imagem
da cena 2. Esta cena define a Duda; a cena 9 usa ela como referência.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a primeira imagem anexada como referência exata do Kromo na versão zumbi: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesma roupa e a mesma pele verde-acinzentada. A segunda imagem é a referência da quadra e dos alunos zumbis.

Plano médio, da cintura para cima, na quadra da escola. À esquerda, o Kromo zumbi, de frente, com um sorriso bobo e meio sem graça. À direita, olhando para ele, a Duda: menina de uns 11 anos com cabeça e corpo de blocos e rosto 2D simples de desenho, óculos redondos pretos, cabelo castanho-escuro preso num coque alto com um lápis amarelo espetado, camisa azul-clara com gravatinha azul, uma caneta vermelha presa no bolso da camisa e saia azul-marinho, segurando uma pilha de cadernos, cada um de uma cor, no braço, com cara de preocupada. Ela é gente: pele normal, não é zumbi. Ao fundo, desfocada, a quadra cheia de alunos zumbis.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 9. A lembrança: a Duda ensinando

Linha 12: "Era ela que estava me ensinando matemática a semana inteira, com
muita paciência e pouco resultado." Anexe a imagem da cena 8. O tom de foto
antiga entra na edição.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Os mesmos dois personagens da imagem anexada, o Kromo zumbi e a Duda, sem mudar nada neles. Os dois estão sentados lado a lado numa mesa da biblioteca da escola. A Duda aponta com o lápis para um caderno aberto, todo colorido, cheio de rabiscos e desenhos de matemática, sem nenhum número legível, explicando com paciência. O Kromo zumbi está debruçado em cima do caderno, de boca aberta e olhar perdido, com um fio de baba caindo na página. Estantes de livros ao fundo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 10. A rua na segunda-feira

Linha 17: "Calma: pra isso fazer sentido, eu preciso voltar pra segunda-feira."
É o primeiro lugar da parte seguinte do vídeo.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Uma rua alegre de uma cidade pequena numa manhã de segunda-feira: casas coloridas com telhado de telha, uma padaria pequena com toldo listrado, um ponto de ônibus, árvores redondas, algumas crianças de mochila andando para a escola ao longe e, no fim da rua, o prédio da escola. Céu com nuvens fofas. Sem placas nem letreiros. O meio da rua, na frente, fica livre.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Cena 11. A cidade vista de cima (primeiro minuto)

Linha 1 de "O mundo em piadas": "Primeiro, deixa eu te explicar como funciona a
minha cidade." Anexe a imagem da cena 10. Esta imagem pode voltar mais adiante,
pintada de verde na edição, em "senão a cidade inteira virava zumbi numa
terça-feira qualquer".

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo das casas e do prédio da escola. Uma cidade pequena e alegre vista do alto, em diagonal, como de um drone: casinhas coloridas com telhado de telha, ruas curvas, árvores redondas, uma praça e, no meio de tudo, a escola, o mesmo prédio da imagem anexada, com a quadra de esportes ao ar livre do lado. No meio da quadra, cravado no chão, um meteoro de pedra verde em forma de zero, um anel oval grosso, em pé, com um buraco no meio, brilhando de leve. Gente bem pequena andando pelas ruas. Céu com nuvens fofas no alto da imagem.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Como saiu (03/12/2026):** no estilo, sem texto, saturação de 0,53. A escola
é a mesma das outras cenas (amarela, telhado azul, relógio no meio), com a
quadra e o meteoro do lado, como no prompt. Na montagem, a câmera chega devagar
na escola (zoom de 1,06 a 1,16).

## Cena 12. A escola debaixo da nuvem preta (primeiro minuto)

Linha 2 de "O mundo em piadas": "Aqui, dia de boletim é o dia mais perigoso do
ano." Anexe a imagem da cena 10. Na edição, o clarão do relâmpago e o trovão
entram na pausa logo depois de "do ano" (em cima da fala, o estalo cobria as
palavras).

O roteiro pedia também um calendário com "BOLETIM" circulado. Ele saiu, porque
teria letras e números, e nenhuma imagem gerada leva texto: a nuvem preta só
em cima da escola conta a mesma piada, e o BOLETIM aparece em vermelho na
legenda. [minha escolha]

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do prédio da escola. A fachada da mesma escola vista de frente, da calçada, na altura dos olhos de uma criança, num dia de sol. Bem em cima do telhado da escola, e só ali, uma nuvem de tempestade pequena, redonda e escura, cinza-chumbo com reflexos roxos, soltando um raio amarelo em zigue-zague; em volta dela, o céu continua azul e com sol. A calçada e o portão estão vazios, sem nenhuma pessoa. Engraçado, como um exagero de desenho animado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Como saiu (03/12/2026):** no estilo, sem texto, saturação de 0,47. A nuvem
ficou só em cima da escola, com o céu azul e o sol em volta, como no prompt; o
meteoro aparece atrás da grade, à direita, coerente com a cidade. O portão é de
tela, e o da cena 13 é de grades azuis com pilares de pedra; como os dois
planos são de ângulos diferentes, não vale refazer. Na montagem, o Kromo
assustado fica no canto esquerdo, longe do relógio, da nuvem e do meteoro, e
leva o susto no trovão.

## Cena 13. As mães com o saco de brócolis (primeiro minuto)

Linhas 3 e 4 de "O mundo em piadas": "As mães vão buscar os filhos com um saco
de brócolis, por via das dúvidas." Anexe a imagem da cena 10. Uma imagem serve
para as duas linhas: na 3, a fila inteira; na 4, a câmera chega perto da mãe
da frente.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do prédio da escola. O portão da escola na hora da saída, visto da calçada, na altura dos olhos. Na frente do portão, uma fila de mães esperando, uma atrás da outra, da esquerda para a direita; cada uma segura um saco de rede cheio de brócolis fresco, verde-vivo. As mães têm cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma com pele amarela), e cabelos e roupas do dia a dia de cores variadas. No fundo, as crianças saem pela porta da escola, de mochila, e vêm andando na direção do portão. A mãe da frente, no terço direito da imagem e mais perto da câmera, vista da cintura para cima, olha de lado, desconfiada, com os olhos apertados, abraçando o saco de brócolis com força. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Como saiu (03/12/2026):** no estilo, sem texto, saturação de 0,50, e a mãe
da frente saiu como o prompt pedia: desconfiada, no terço direito, abraçando o
saco. Duas coisas destoam:

- **A pele das mães** veio amarela, o amarelo do Roblox clássico. As outras
  pessoas do vídeo têm a pele bege-rosada ou morena clara [medido: matiz de 37°
  a 47° nas mães; de 24° a 30° na Duda, na diretora, na professora, na aluna e
  no Kromo].
- **As crianças do fundo** entram na escola, de costas, e a frase diz que as
  mães vão buscar os filhos.

O prompt acima já foi corrigido, com a pele e as crianças saindo. Para
refazer na mesma conversa do ChatGPT, anexe a imagem da cena 8 (a Duda) e mande:

```
Refaça igual, mudando só duas coisas. 1) A pele das mães: tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro, e nenhuma pele amarela; a mãe da frente com a pele bege-rosada, igual à da menina da imagem anexada. 2) No fundo, as crianças saem pela porta da escola, de mochila, e vêm andando na direção do portão, de frente para a câmera. Mantenha todo o resto: a fila, os sacos de brócolis, a mãe da frente desconfiada no terço direito, a escola e as cores.
```

**Refeita (03/12/2026):** o usuário refez a cena no ChatGPT, e ela está no
`imagens/cena-13.png`. As mães agora têm a pele de tons variados, do
bege-rosado ao marrom (de #FDB891 a #AF6744, como as outras pessoas do vídeo),
e as crianças do fundo saem da escola, na direção do portão. Continua no
estilo: saturação de 0,53 e nenhum texto. [medido e observado]

Na montagem, a linha 3 mostra a fila inteira, com a câmera andando para a
direita, e a linha 4 chega perto da mãe da frente (zoom de 2,0 a 2,1).

## Folhas dos personagens (o resto do vídeo)

Pedido do usuário em 03/12/2026: mais ação, mais movimentação e expressões
faciais de qualidade. Para isso, os personagens que voltam muitas vezes no
vídeo ganham três folhas cada um: uma de corpo inteiro, com 4 poses de ação, e
duas de expressões, com 8 expressões bem exageradas, escolhidas pelo que cada
um vive na história. Na montagem, eles entram recortados (fundo transparente)
por cima dos cenários vazios, e a expressão troca na palavra-chave, como já se
faz com o Kromo. Os prompts seguem os modelos `folha-personagem` e
`folha-expressoes` de `cerebro/prompt.md`: sem a linha do tema (folha não
leva) e com o bloco de estilo da folha no fim, inteiro. [proposta]

**Por que as folhas vêm antes das cenas:** cada folha é gerada uma vez e serve
para muitos cortes, e toda cena que vier depois com o personagem anexa a folha
dele, para ele sair igual em todas.

A ordem segue a primeira vez que cada um aparece depois do primeiro minuto: o
Vitório no outdoor (1:38), o Seu Rimaldo no portão (1:48), a Duda (2:55), a
diretora no pátio (3:20) e o Kauã (3:36). Assim, a montagem do resto da parte
1 já vai usando as folhas que chegarem. A Duda e a diretora já existem (cenas
8 e 3); os outros três nascem aqui, e a folha de poses de cada um vira a
referência das folhas de expressões dele.

Quando o `roteiro.md` já dá nome à expressão entre parênteses, como "Duda
(séria)" ou "Kauã zumbi (orgulhoso)", a folha usa o mesmo nome, para a
montagem achar a peça certa; os nomes que aparecem uma vez só ficam com a
expressão mais perto, e o resto vem da história. Ficaram de fora os que
aparecem em poucas cenas, quase sempre no mesmo lugar: a mãe do Kromo (6
planos na parte 3, todos na cozinha), a professora de matemática (5 planos nas
partes 2 e 3, na sala de aula), a zumbizinha do 1º ano (5 planos, no pátio), o
Vitório zumbi e o Seu Rimaldo menino. Eles entram em cenas completas; se a
montagem pedir algum deles recortado, a folha sai com os mesmos modelos. As
poses novas do Kromo zumbi ficam no pedido 6 de
`producao/avatar/prompts-chatgpt.md`, onde já estão previstas.

| Ordem | Folha | Salve como | Anexe no pedido |
|---|---|---|---|
| 1 | Professor Vitório: 4 poses de ação | `imagens/folha-vitorio-poses.png` | nada: é a primeira imagem dele |
| 2 | Professor Vitório: expressões 1 a 4 | `imagens/folha-vitorio-expressoes-1.png` | a folha 1 |
| 3 | Professor Vitório: expressões 5 a 8 | `imagens/folha-vitorio-expressoes-2.png` | a folha 1 |
| 4 | Seu Rimaldo: 4 poses de ação | `imagens/folha-rimaldo-poses.png` | nada: é a primeira imagem dele |
| 5 | Seu Rimaldo: expressões 1 a 4 | `imagens/folha-rimaldo-expressoes-1.png` | a folha 4 |
| 6 | Seu Rimaldo: expressões 5 a 8 | `imagens/folha-rimaldo-expressoes-2.png` | a folha 4 |
| 7 | Duda: 4 poses de ação | `imagens/folha-duda-poses.png` | `imagens/cena-08.png` |
| 8 | Duda: expressões 1 a 4 | `imagens/folha-duda-expressoes-1.png` | `imagens/cena-08.png` |
| 9 | Duda: expressões 5 a 8 | `imagens/folha-duda-expressoes-2.png` | `imagens/cena-08.png` |
| 10 | Diretora Socorro: 4 poses de ação | `imagens/folha-diretora-poses.png` | `imagens/cena-03.png` |
| 11 | Diretora Socorro: expressões 1 a 4 | `imagens/folha-diretora-expressoes-1.png` | `imagens/cena-03.png` |
| 12 | Diretora Socorro: expressões 5 a 8 | `imagens/folha-diretora-expressoes-2.png` | `imagens/cena-03.png` |
| 13 | Kauã: 4 poses de ação | `imagens/folha-kaua-poses.png` | nada: é a primeira imagem dele |
| 14 | Kauã: expressões 1 a 4 | `imagens/folha-kaua-expressoes-1.png` | a folha 13 |
| 15 | Kauã: expressões 5 a 8 | `imagens/folha-kaua-expressoes-2.png` | a folha 13 |

**Como gerar:**

1. Na conversa do vídeo 01, dentro do projeto do ChatGPT
   (`cerebro/chatgpt/LEIAME.md`), na ordem da tabela, com a imagem da última
   coluna anexada no pedido. Se um personagem começar a mudar, ou a se
   misturar com outro, abra uma conversa nova só para ele, com a mesma imagem
   anexada.
2. Baixe em PNG, com o fundo transparente, e mande no chat do Claude com o
   nome da tabela.
3. Os 4 desenhos de cada folha precisam vir separados, sem se encostar: o
   `ferramentas/avatar_pecas.py` corta a folha em 4 peças, uma por desenho.
4. Se algo sair errado, responda no ChatGPT como manda a tabela "Quando o
   ChatGPT erra" de `cerebro/prompt.md`. As respostas que mais servem aqui:
   "Refaça igual, com o fundo transparente" e "Mantenha exatamente o
   personagem da imagem de referência. Mude só a expressão". Se os desenhos se
   encostarem: "Refaça igual, com mais espaço vazio entre os 4 desenhos".

### As descrições fixas

Cada personagem tem uma descrição só, igual nos 3 prompts dele e nas cenas que
vierem depois.

- **Professor Vitório** [história: terno dourado, cabelo de gel e sorriso
  enorme (o sorriso fica nas expressões em que ele sorri); o resto é minha
  escolha. Ele não tem bigode: o bigode é o que o Kromo desenha no outdoor]:
  homem de uns 45 anos, com cabeça e corpo de blocos e rosto 2D simples de
  desenho, no visual do Roblox; cabelo preto penteado para trás, duro e
  brilhando de gel; pele bege-rosada, rosto sem bigode e sem barba, dentes
  muito brancos e brilhantes; terno dourado brilhante, camisa branca e gravata
  vermelha; sapatos sociais pretos e brilhantes.
- **Seu Rimaldo** [história: senhor magro, de bigode branco e boné de
  porteiro; é o porteiro há 40 anos e tinha 11 no dia do meteoro, há 50, por
  isso uns 60; o resto é minha escolha. O relógio de pulso é o que ele aponta
  no "Chegou atrasado de novo, menino?" (1:52), e as chaves são as do portão]:
  senhor alto e magro de uns 60 anos, com cabeça e corpo de blocos e rosto 2D
  simples de desenho, no visual do Roblox; cabelo branco curto, aparecendo
  embaixo do boné; pele morena, sobrancelhas brancas e bigode branco grosso;
  boné de porteiro azul-marinho, liso, sem emblema, com a aba preta, camisa de
  uniforme cinza-clara de manga curta, calça azul-marinho, relógio de pulso e
  um molho de chaves preso no cinto; sapatos pretos.
- **Duda** [a descrição da cena 8, na ordem do modelo. A pele bege-rosada é a
  dela na imagem, a mesma que o conserto da cena 13 cita. A cena 8 não mostra
  os sapatos, e nenhuma descrição fala deles: a folha de poses decide]: menina
  de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho,
  no visual do Roblox; cabelo castanho-escuro preso num coque alto com um
  lápis amarelo espetado; pele bege-rosada e óculos redondos pretos; camisa
  azul-clara com gravatinha azul, uma caneta vermelha presa no bolso da camisa
  e saia azul-marinho.
- **Diretora Socorro** [a descrição das cenas 2 e 3, com o que a cena 3
  refeita mostra e a biblioteca anotou: as contas douradas no coque, os óculos
  vermelhos, o brinco e o colar de pérola. A pele bege-rosada é a dela na
  imagem. O "brava" saiu, porque é expressão, e não aparência. A saia roxa da
  cena 3 e os sapatos não estão em nenhuma descrição: a imagem anexada e a
  folha de poses decidem]: senhora, com cabeça e corpo de blocos e rosto 2D
  simples de desenho, no visual do Roblox; cabelo grisalho preso num coque
  alto com contas douradas; pele bege-rosada, óculos vermelhos pequenos na
  ponta do nariz, brinco e colar de pérola; blazer roxo e um megafone branco
  na mão.
- **Kauã** [história: zumbi há dois meses, lento, quieto e feliz assim, com
  uma pomba que fez ninho na cabeça dele; o resto é minha escolha. A pele é a
  dos alunos zumbis, e o "zumbi de desenho" vem do montador da biblioteca. A
  folha é a dele zumbi, como ele passa quase o vídeo todo; como gente (o
  relance de 3:39 e o fim), ele entra numa cena completa]: menino de uns 11
  anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual
  do Roblox; cabelo castanho liso, em corte de tigela com franja reta, e, no
  alto da cabeça, um ninho redondo de gravetos com uma pomba cinza fofa, de
  blocos, sentada nele; zumbi de desenho: pele verde-acinzentada clara
  (#98BF8C), a mesma dos alunos zumbis, e olhos caídos de sono, fofo, sem
  sangue e sem feridas; camiseta laranja larga e bermuda jeans; tênis azuis
  com os cadarços desamarrados.

### Folha 1. Professor Vitório: 4 poses de ação

Salve como `imagens/folha-vitorio-poses.png`. Sem imagem anexada: é a primeira
imagem dele, e as duas folhas seguintes anexam esta. Onde entra, na ordem do
prompt: 1, as entradas dele, a passos largos (o aulão, a festa); 2, "Menina,
isso é vandalismo!" e "Você! O moleque do bigode!" (4:30 a 6:35) e "vai pagar
caro!" (12:55); 3, a alegria no cursinho lotado (7:20 a 12:55), o aulão grátis
(12:55) e o discurso da festa (20:25); 4, a fuga do clímax.

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 45 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto penteado para trás, duro e brilhando de gel; pele bege-rosada, rosto sem bigode e sem barba, dentes muito brancos e brilhantes; terno dourado brilhante, camisa branca e gravata vermelha; sapatos sociais pretos e brilhantes.

1. Em cima, à esquerda: andando de lado, virado para a direita, a passos largos e de nariz empinado, ajeitando a gola do terno com as duas mãos, todo convencido.
2. Em cima, à direita: furioso, inclinado para a frente, com o braço esticado apontando o dedo indicador, o rosto vermelho de raiva, as sobrancelhas em V e a boca aberta, gritando.
3. Embaixo, à esquerda: discursando como um apresentador de TV, de frente, com os dois braços bem abertos para o alto e um sorriso enorme, mostrando todos os dentes.
4. Embaixo, à direita: fugindo, correndo de lado, virado para a direita, com as pernas bem abertas no passo, os braços balançando e a gravata voando para trás, olhando para trás por cima do ombro, em pânico.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 2. Professor Vitório: expressões 1 a 4

Salve como `imagens/folha-vitorio-expressoes-1.png`. Anexe a folha 1
(`imagens/folha-vitorio-poses.png`). Onde entra, na ordem do prompt: 1, o
outdoor (1:38), que a edição monta com este desenho, e as propagandas do
cursinho; 2, "Menina, isso é vandalismo!", a veia saltando no "quase ninguém
tira zero nesta cidade!" e a saída do carro (4:30 a 6:35); 3, "O bigode até
que ficou bom. Mas eu não esqueço uma cara!" (4:30 a 6:35) e o sorriso no
palco, na contagem (16:40); 4, o cursinho lotado: "Pagou, passou!" (7:20 a
12:55).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 45 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto penteado para trás, duro e brilhando de gel; pele bege-rosada, rosto sem bigode e sem barba, dentes muito brancos e brilhantes; terno dourado brilhante, camisa branca e gravata vermelha; sapatos sociais pretos e brilhantes. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: sorriso enorme de propaganda, mostrando todos os dentes, com os olhos bem abertos e animados, fazendo joinha com uma das mãos.
2. Em cima, à direita: bravo e furioso, com o rosto vermelho de raiva, uma veia de raiva de desenho animado saltando na testa, as sobrancelhas em V, os dentes cerrados e os dois punhos fechados.
3. Embaixo, à esquerda: desconfiado, olhando de lado, com os olhos bem apertados, uma sobrancelha baixa, um sorriso torto e malvado no canto da boca e dois dedos alisando o lábio de cima, onde não tem bigode.
4. Embaixo, à direita: feliz e ganancioso, esfregando as duas mãos, com os olhos brilhando, um sorriso enorme e um brilho num dos dentes.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 3. Professor Vitório: expressões 5 a 8

Salve como `imagens/folha-vitorio-expressoes-2.png`. Anexe a folha 1
(`imagens/folha-vitorio-poses.png`). Onde entra, na ordem do prompt: 1, a
armação na frente da diretora (14:05) e o desconto aos zumbis na festa
(20:25); 2, "Isso não prova nada!"; 3, a risada do "E se não passar, paga mais
uma semana!" (7:20 a 12:55) e quando ele escreve no palco, todo metido; 4,
encurralado, na confissão.

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: homem de uns 45 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo preto penteado para trás, duro e brilhando de gel; pele bege-rosada, rosto sem bigode e sem barba, dentes muito brancos e brilhantes; terno dourado brilhante, camisa branca e gravata vermelha; sapatos sociais pretos e brilhantes. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: simpático de mentira, com as sobrancelhas levantadas de pena, a boca num biquinho preocupado e as mãos juntas na frente do peito.
2. Em cima, à direita: nervoso, com um sorriso forçado e tremido, os olhos arregalados olhando para o lado, gotas de suor na testa e um dedo puxando a gola da camisa.
3. Embaixo, à esquerda: rindo, todo metido, de queixo para cima e olhos fechados, com a boca bem aberta numa gargalhada e uma das mãos ajeitando a gravata.
4. Embaixo, à direita: em pânico, encurralado, com os olhos enormes, a boca bem aberta num grito e as duas mãos para o alto.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 4. Seu Rimaldo: 4 poses de ação

Salve como `imagens/folha-rimaldo-poses.png`. Sem imagem anexada: é a primeira
imagem dele, e as duas folhas seguintes anexam esta. Onde entra, na ordem do
prompt: 1, "Chegou atrasado de novo, menino?" (1:52); 2, toda vez que ele rima
(1:55 e depois); 3, a conversa no portão, na sexta à noite (18:00); 4, quando
ele abre o portão da festa para o Kromo (20:30) e depois para os zumbis.

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhor alto e magro de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo branco curto, aparecendo embaixo do boné; pele morena, sobrancelhas brancas e bigode branco grosso; boné de porteiro azul-marinho, liso, sem emblema, com a aba preta, camisa de uniforme cinza-clara de manga curta, calça azul-marinho, relógio de pulso e um molho de chaves preso no cinto; sapatos pretos.

1. Em cima, à esquerda: de pé, de frente, batendo com o dedo no relógio de pulso, com uma sobrancelha levantada e cara de bronca de brincadeira.
2. Em cima, à direita: declamando uma rima, de pé e de lado, com o dedo indicador para cima, a outra mão nas costas, o queixo erguido, os olhos fechados e um sorrisinho debaixo do bigode.
3. Embaixo, à esquerda: sentado, visto de lado, como se estivesse num degrau (o degrau não aparece), com os cotovelos nos joelhos, as mãos juntas e o olhar para baixo, pensativo.
4. Embaixo, à direita: andando de lado, virado para a direita, decidido, levantando o molho de chaves numa das mãos, com um sorriso de lado.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 5. Seu Rimaldo: expressões 1 a 4

Salve como `imagens/folha-rimaldo-expressoes-1.png`. Anexe a folha 4
(`imagens/folha-rimaldo-poses.png`). Onde entra, na ordem do prompt: 1, as
rimas; 2, os atrasos do Kromo; 3, o mentor (18:00 a 19:30); 4, o segredo: ele
foi o primeiro zumbi da cidade.

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhor alto e magro de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo branco curto, aparecendo embaixo do boné; pele morena, sobrancelhas brancas e bigode branco grosso; boné de porteiro azul-marinho, liso, sem emblema, com a aba preta, camisa de uniforme cinza-clara de manga curta, calça azul-marinho, relógio de pulso e um molho de chaves preso no cinto; sapatos pretos. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: rimando todo contente, com uma sobrancelha levantada, um sorriso maroto debaixo do bigode e o dedo indicador para cima.
2. Em cima, à direita: dando uma bronca de brincadeira, com as mãos na cintura, uma sobrancelha bem levantada, a outra baixa, e o bigode torto.
3. Embaixo, à esquerda: sábio e calmo, com os olhos meio fechados e um sorriso gentil, alisando o bigode com uma das mãos.
4. Embaixo, à direita: triste, lembrando do passado, com os olhos cheios de lágrimas olhando para baixo, as sobrancelhas tristes e o bigode caído.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 6. Seu Rimaldo: expressões 5 a 8

Salve como `imagens/folha-rimaldo-expressoes-2.png`. Anexe a folha 4
(`imagens/folha-rimaldo-poses.png`). Onde entra, na ordem do prompt: 1, "Zero
é só onde a conta começa", a primeira fala dele sem rima; 2, as risadas; 3, o
"bom dia" sem rima do epílogo; 4, o portão aberto para o Kromo, na festa
(20:30).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhor alto e magro de uns 60 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo branco curto, aparecendo embaixo do boné; pele morena, sobrancelhas brancas e bigode branco grosso; boné de porteiro azul-marinho, liso, sem emblema, com a aba preta, camisa de uniforme cinza-clara de manga curta, calça azul-marinho, relógio de pulso e um molho de chaves preso no cinto; sapatos pretos. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: sério, falando sem rimar pela primeira vez, com o olhar firme direto para a frente, as sobrancelhas retas, a boca reta e uma mão no peito.
2. Em cima, à direita: rindo, com os olhos fechados, a boca bem aberta, o bigode levantado e as duas mãos na barriga.
3. Embaixo, à esquerda: cumprimentando, alegre, com um sorriso largo e uma das mãos levantada, acenando.
4. Embaixo, à direita: piscando um olho, com um sorriso maroto, segurando o molho de chaves perto do rosto.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 7. Duda: 4 poses de ação

Salve como `imagens/folha-duda-poses.png`. Anexe a `imagens/cena-08.png`. Onde
entra, na ordem do prompt: 1, a Duda chegando e indo embora (o corredor; a
biblioteca lotada de zumbis, 7:20 a 12:55) e parada no pátio, apertando os
cadernos contra o peito (12:00); 2, o ensaio no palco (7:20 a 12:55) e o show
de talentos da festa, que ela apresenta; 3, quando ela vira a cara (3:09), a
recusa do gabarito (4:30 a 6:35), "Eu avisei" (6:35), quando ela vira as
costas na biblioteca (7:20 a 12:55) e a thumbnail; 4, a placa (3:03), o
outdoor (4:30 a 6:35), o bilhete (7:20 a 12:55) e o palco do clímax.

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho-escuro preso num coque alto com um lápis amarelo espetado; pele bege-rosada e óculos redondos pretos; camisa azul-clara com gravatinha azul, uma caneta vermelha presa no bolso da camisa e saia azul-marinho. Ela é exatamente a menina de óculos da imagem anexada, que é gente, e não zumbi; o menino de capuz verde e o fundo não entram na folha.

1. Em cima, à esquerda: andando depressa, de lado, virada para a direita, abraçando uma pilha de cadernos, cada um de uma cor, com cara séria e o nariz empinado.
2. Em cima, à direita: de pé, de frente, apresentando, com um microfone perto da boca numa das mãos e, na outra, um cartãozinho liso, sem nada escrito, com as sobrancelhas tortas de nervoso, um sorriso tremido e os joelhos juntos.
3. Embaixo, à esquerda: de braços cruzados, com a caneta vermelha numa das mãos, virando o rosto para o lado, de olhos fechados e nariz empinado.
4. Embaixo, à direita: corrigindo um erro, concentrada, na ponta dos pés, com o braço esticado para cima e para a frente, riscando o ar com a caneta vermelha, os olhos apertados e a boca torta de concentração.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 8. Duda: expressões 1 a 4

Salve como `imagens/folha-duda-expressoes-1.png`. Anexe a
`imagens/cena-08.png`. Onde entra, na ordem do prompt: 1, a cara de quase toda
cena dela: as aulas, o jornal da noite e as piadas do Kromo, de que ela não ri
(2:55, com o grilo); 2, "Quem usar esse gabarito vai se arrepender" (4:30),
"Você, não." e o caderno babado (7:20 a 12:55); 3, a freada do carro dourado
(4:30 a 6:35), a Duda branca que nem papel e espiando do portão (12:00) e o
"FUI EU!" (17:00); 4, "Eu sou péssima nisso", no ensaio, e a saída correndo
pelo portão (12:00).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho-escuro preso num coque alto com um lápis amarelo espetado; pele bege-rosada e óculos redondos pretos; camisa azul-clara com gravatinha azul, uma caneta vermelha presa no bolso da camisa e saia azul-marinho. Se houver uma imagem anexada, ele é exatamente o personagem dela. Na imagem anexada, ela é a menina de óculos, que é gente, e não zumbi; o menino de capuz verde e o fundo não entram na folha.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: séria, sem achar a menor graça, com os olhos meio fechados, uma sobrancelha levantada e a boca reta.
2. Em cima, à direita: brava, de braços cruzados, com as sobrancelhas franzidas e a boca pequena e apertada.
3. Embaixo, à esquerda: surpresa, levando um susto, com os olhos enormes, a boca bem aberta, os óculos tortos na ponta do nariz e as duas mãos no rosto.
4. Embaixo, à direita: triste, com os olhos cheios de lágrimas, as sobrancelhas tristes e a boca tremendo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 9. Duda: expressões 5 a 8

Salve como `imagens/folha-duda-expressoes-2.png`. Anexe a
`imagens/cena-08.png`. Onde entra, na ordem do prompt: 1, o ensaio do show, no
microfone (7:20 a 12:55); 2, o quase-riso da biblioteca (10:40), que serve
também para os outros planos em que ela esconde a boca atrás do caderno; 3, a
saída da biblioteca, lado a lado com o Kromo (10:40), e "Pra mim, é." (23:15);
4, a primeira risada, no show (23:30).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho-escuro preso num coque alto com um lápis amarelo espetado; pele bege-rosada e óculos redondos pretos; camisa azul-clara com gravatinha azul, uma caneta vermelha presa no bolso da camisa e saia azul-marinho. Se houver uma imagem anexada, ele é exatamente o personagem dela. Na imagem anexada, ela é a menina de óculos, que é gente, e não zumbi; o menino de capuz verde e o fundo não entram na folha.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: nervosa, lendo um cartãozinho liso, sem nada escrito, numa das mãos, com um microfone perto da boca na outra, as sobrancelhas tortas de nervoso, um sorriso tremido e uma gota de suor na testa.
2. Em cima, à direita: quase rindo, escondendo a boca atrás de um caderno azul, só com os olhos aparecendo, apertados de tanto segurar o riso, e as bochechas coradas.
3. Embaixo, à esquerda: envergonhada, com as bochechas bem vermelhas, da cor da caneta dela, um sorriso tímido e o olhar para o lado.
4. Embaixo, à direita: rindo escandalosamente, de olhos fechados, com a boca enorme aberta e uma mão na barriga.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 10. Diretora Socorro: 4 poses de ação

Salve como `imagens/folha-diretora-poses.png`. Anexe a `imagens/cena-03.png`.
Onde entra, na ordem do prompt: 1, o aviso da prova (3:25) e a contagem da
assembleia (16:40); 2, "E como VOCÊ sabe que o gabarito estava numa mochila?"
(14:55 a 16:40) e a suspensão; 3, as chegadas dela ao pátio e ao palco; 4, o
"FUI EU!" (17:00) e a voz dela imitada na festa (20:50).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhora, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo grisalho preso num coque alto com contas douradas; pele bege-rosada, óculos vermelhos pequenos na ponta do nariz, brinco e colar de pérola; blazer roxo e um megafone branco na mão. Ela é exatamente a senhora da imagem anexada; o palco, o telão e o fundo não entram na folha.

1. Em cima, à esquerda: gritando no megafone, inclinada para a frente, com a outra mão na cintura, as sobrancelhas em V e a boca bem aberta.
2. Em cima, à direita: acusando, com o braço esticado e o dedo indicador apontado para a frente, os olhos apertados por cima dos óculos e o megafone debaixo do outro braço.
3. Embaixo, à esquerda: andando depressa, de lado, virada para a direita, com passos firmes, o queixo erguido e o megafone na mão.
4. Embaixo, à direita: levando um susto, com os dois pés fora do chão, os braços para o alto, o megafone numa das mãos, a boca bem aberta e os óculos tortos na ponta do nariz.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 11. Diretora Socorro: expressões 1 a 4

Salve como `imagens/folha-diretora-expressoes-1.png`. Anexe a
`imagens/cena-03.png`. Onde entra, na ordem do prompt: 1, o megafone (o
gancho, o aviso da prova e a contagem); 2, "De quem?" (7:05) e a armação do
Vitório (14:05); 3, os 112 zeros (7:05); 4, "Como 112 alunos erraram as mesmas
questões?" (7:05).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhora, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo grisalho preso num coque alto com contas douradas; pele bege-rosada, óculos vermelhos pequenos na ponta do nariz, brinco e colar de pérola; blazer roxo e um megafone branco na mão. Se houver uma imagem anexada, ele é exatamente o personagem dela. Na imagem anexada, ela é a senhora de blazer roxo; o palco, o telão e o fundo não entram na folha.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: brava, gritando no megafone, com a boca enorme, as sobrancelhas em V e a mão livre fechada.
2. Em cima, à direita: desconfiada, olhando por cima dos óculos, com os olhos apertados, uma sobrancelha levantada e a boca torta.
3. Embaixo, à esquerda: chocada, com os olhos arregalados, a boca aberta em O e a mão livre aberta no ar.
4. Embaixo, à direita: sem entender nada, com uma sobrancelha lá em cima e a outra lá embaixo, a boca de lado e a mão livre coçando a cabeça.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 12. Diretora Socorro: expressões 5 a 8

Salve como `imagens/folha-diretora-expressoes-2.png`. Anexe a
`imagens/cena-03.png`. Onde entra, na ordem do prompt: 1, a assembleia marcada
(13:55 a 14:55) e "a regra é a regra" (clímax); 2, a escola cheia de zumbis;
3, quando o Kromo imita a voz dela (20:50); 4, quando ela cancela a suspensão
e os zumbis voltam a ser gente (clímax).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: senhora, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo grisalho preso num coque alto com contas douradas; pele bege-rosada, óculos vermelhos pequenos na ponta do nariz, brinco e colar de pérola; blazer roxo e um megafone branco na mão. Se houver uma imagem anexada, ele é exatamente o personagem dela. Na imagem anexada, ela é a senhora de blazer roxo; o palco, o telão e o fundo não entram na folha.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: séria e firme, de braços cruzados, com a boca reta, as sobrancelhas baixas e o megafone preso debaixo do braço.
2. Em cima, à direita: cansada de tanta confusão, de olhos fechados, com a mão livre na testa e a boca torta, suspirando.
3. Embaixo, à esquerda: ofendida, de nariz empinado, com as sobrancelhas lá em cima, a boca aberta de indignação e a mão livre no peito.
4. Embaixo, à direita: satisfeita, com um sorriso discreto de orgulho, os olhos fechados, o queixo erguido e o megafone levantado, como quem comemora.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 13. Kauã: 4 poses de ação

Salve como `imagens/folha-kaua-poses.png`. Sem imagem anexada: é a primeira
imagem dele, e as duas folhas seguintes anexam esta. Se a pele dele não sair
igual à dos alunos zumbis, anexe a `imagens/cena-02.png` e peça: "Refaça
igual, com a pele verde-acinzentada dos alunos zumbis da imagem anexada". Onde
entra, na ordem do prompt: 1, a chegada dele (3:36), a aula de zumbi a caminho
da escola (7:20), a invasão mais lenta da história (14:55) e os tombos bem
devagar (4:30 a 6:35 e 7:20), com a montagem girando o desenho pelos pés; 2,
"O Kauã vigiava o corredor, ou seja, ninguém vigiava" (4:18) e esquecido no
cursinho (15:30 a 20:10); 3, a pilha de envelopes que ele traz (20:10) e
despeja no palco; 4, "ninguém passa pelo Kauã", no portão (22:00).

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho liso, em corte de tigela com franja reta, e, no alto da cabeça, um ninho redondo de gravetos com uma pomba cinza fofa, de blocos, sentada nele; zumbi de desenho: pele verde-acinzentada clara (#98BF8C), a mesma dos alunos zumbis, e olhos caídos de sono, fofo, sem sangue e sem feridas; camiseta laranja larga e bermuda jeans; tênis azuis com os cadarços desamarrados. A pomba fica sentada no ninho, inteira, em todos os desenhos.

1. Em cima, à esquerda: andando bem devagar, de lado, virado para a direita, com os dois braços esticados para a frente e um sorriso bobo e feliz.
2. Em cima, à direita: dormindo em pé, de frente, com a cabeça caída para o lado, os olhos fechados, a boca aberta e os braços pendurados, enquanto a pomba, acordada, olha para a frente.
3. Embaixo, à esquerda: de frente, carregando nos braços uma pilha alta de envelopes de papel pardo, lisos e sem nada escrito, que vai até o queixo, andando devagar, feliz.
4. Embaixo, à direita: parado de frente, com os braços bem abertos para os lados, como uma barreira, e um sorriso bobo.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 14. Kauã: expressões 1 a 4

Salve como `imagens/folha-kaua-expressoes-1.png`. Anexe a folha 13
(`imagens/folha-kaua-poses.png`). Onde entra, na ordem do prompt: 1, quase
toda cena dele, porque ele adora ser zumbi: "bem-vindo ao clube" (6:35) e o
sonho com brócolis (7:20); 2, "Uuuh... isso... é... ouro." (3:45); 3, "Uh...
uh... uh." (4:30 a 6:35); 4, a rede (3:39) e o corredor (4:18).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho liso, em corte de tigela com franja reta, e, no alto da cabeça, um ninho redondo de gravetos com uma pomba cinza fofa, de blocos, sentada nele; zumbi de desenho: pele verde-acinzentada clara (#98BF8C), a mesma dos alunos zumbis, e olhos caídos de sono, fofo, sem sangue e sem feridas; camiseta laranja larga e bermuda jeans; tênis azuis com os cadarços desamarrados. Se houver uma imagem anexada, ele é exatamente o personagem dela. A pomba fica sentada no ninho, inteira, em todos os desenhos.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: feliz de ser zumbi, com um sorriso bobo e satisfeito, os olhos caídos meio fechados e as mãos na barriga.
2. Em cima, à direita: de olhos arregalados, maravilhado, com os olhos bem abertos e brilhando, a boca aberta de espanto e as duas mãos esticadas para a frente.
3. Embaixo, à esquerda: rindo devagar, de olhos fechados, com a boca aberta numa risada preguiçosa e uma mão na barriga.
4. Embaixo, à direita: dormindo, com os olhos fechados, a cabeça caída para o lado, a boca aberta e um fiozinho de baba.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 15. Kauã: expressões 5 a 8

Salve como `imagens/folha-kaua-expressoes-2.png`. Anexe a folha 13
(`imagens/folha-kaua-poses.png`). Onde entra, na ordem do prompt: 1, "Uuuh...
eu... tirei." (4:30 a 6:35) e a volta com a pilha de envelopes (20:10); 2,
"Uuuh... ela... tá pichando?" (4:30 a 6:35) e esquecido no cursinho; 3, o Kauã
abrindo a boca para falar (4:30) e a aula de zumbi: "uuuh" é sim (7:20); 4,
"uuuuuh" é não (7:20).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menino de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho liso, em corte de tigela com franja reta, e, no alto da cabeça, um ninho redondo de gravetos com uma pomba cinza fofa, de blocos, sentada nele; zumbi de desenho: pele verde-acinzentada clara (#98BF8C), a mesma dos alunos zumbis, e olhos caídos de sono, fofo, sem sangue e sem feridas; camiseta laranja larga e bermuda jeans; tênis azuis com os cadarços desamarrados. Se houver uma imagem anexada, ele é exatamente o personagem dela. A pomba fica sentada no ninho, inteira, em todos os desenhos.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: orgulhoso, de queixo para cima, com um sorriso bobo e satisfeito e uma das mãos levantada bem alto, como quem responde à chamada.
2. Em cima, à direita: confuso, com o olhar perdido, os olhos sem foco, cada um olhando para um lado, e a boca entreaberta.
3. Embaixo, à esquerda: concentrado, explicando como um professor, com o dedo indicador levantado, os olhos semicerrados e a boca aberta em O.
4. Embaixo, à direita: sério, com a cara mais séria do mundo: as sobrancelhas retas, a boca reta e os olhos caídos bem abertos, olhando direto para a frente.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

## Lote 2 (04/12/2026): as folhas que faltam e os cenários da parte 1

A narração foi aprovada em 04/12/2026, e o usuário pediu os prompts do resto do vídeo [usuário]. Como são muitas imagens, elas vêm em lotes, na ordem em que o vídeo usa: primeiro as folhas 1 a 15 (acima), depois este lote 2 e, em seguida, o lote 3 (as cenas completas e as inserções da parte 1) e os lotes das partes 2 a 5. [minha escolha]

Este lote tem: as 2 folhas de expressões da Duda que faltavam, as 4 poses e 4 expressões novas do Kromo zumbi e os 16 cenários vazios da parte 1. Os cenários vazios ficam na altura dos olhos, com o meio livre, porque os personagens entram recortados por cima. Os outros ângulos dos lugares que voltam muito (corredor, pátio, sala de aula, portão, rua do outdoor) vêm nos próximos lotes, anexando a imagem deste. [proposta]

Gere na ordem, anexe a imagem que cada um pede e salve com o nome indicado. Os cenários são 16:9 e não têm fundo transparente; as folhas e o Kromo têm fundo transparente.

### Folha 16. Duda: expressões 9 a 12

Salve como `imagens/folha-duda-expressoes-3.png`. Anexe a `imagens/cena-08.png`. São as expressões que o roteiro pede e as folhas 8 e 9 não têm: assustada, concentrada, pálida e pensativa.

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho-escuro preso num coque alto com um lápis amarelo espetado; pele bege-rosada e óculos redondos pretos; camisa azul-clara com gravatinha azul, uma caneta vermelha presa no bolso da camisa e saia azul-marinho. Se houver uma imagem anexada, ele é exatamente o personagem dela. Na imagem anexada, ela é a menina de óculos, que é gente, e não zumbi; o menino de capuz verde e o fundo não entram na folha.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: assustada, com os olhos arregalados, as sobrancelhas para cima, a boca aberta num grito mudo e as duas mãos fechadas na frente do peito.
2. Em cima, à direita: concentrada, estudando, com os olhos apertados olhando para baixo, a ponta da língua para fora no canto da boca e um lápis na mão.
3. Embaixo, à esquerda: pálida de susto, com o rosto bem mais claro, quase branco, os olhos parados e arregalados e a boca pequena e reta.
4. Embaixo, à direita: pensativa, olhando para cima e para o lado, com um dedo no queixo e a boca torta para um lado.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 17. Duda: expressões 13 a 16

Salve como `imagens/folha-duda-expressoes-4.png`. Anexe a `imagens/cena-08.png`. Feliz (5 vezes no roteiro: sorrindo sem rir), orgulhosa, desconfiada e determinada (minha escolha, para as cenas de ação).

```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: menina de uns 11 anos, com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; cabelo castanho-escuro preso num coque alto com um lápis amarelo espetado; pele bege-rosada e óculos redondos pretos; camisa azul-clara com gravatinha azul, uma caneta vermelha presa no bolso da camisa e saia azul-marinho. Se houver uma imagem anexada, ele é exatamente o personagem dela. Na imagem anexada, ela é a menina de óculos, que é gente, e não zumbi; o menino de capuz verde e o fundo não entram na folha.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: feliz, sorrindo de boca fechada, sem rir, com os olhos curvos de alegria e as bochechas coradas.
2. Em cima, à direita: orgulhosa, de queixo erguido, com os olhos fechados, um sorriso satisfeito e as mãos na cintura.
3. Embaixo, à esquerda: desconfiada, com os olhos apertados olhando de lado, uma sobrancelha levantada e os braços cruzados.
4. Embaixo, à direita: determinada, com as sobrancelhas franzidas, um sorriso firme e um punho fechado erguido na altura do peito.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Kromo zumbi 1. Sentado

Salve como `producao/avatar/oficial/pose-zumbi-sentado.png`. Numa conversa nova do ChatGPT, anexe a `producao/avatar/oficial/folha-4-vistas.png` e a `producao/avatar/oficial/pose-zumbi-andando.png`.

```
Use as imagens anexadas como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo. Ele é a versão zumbi: pele do rosto e das mãos verde-acinzentada clara, cor de sálvia (#98BF8C), olheiras verde-escuras leves e pálpebras um pouco caídas; o moletom verde-limão, o capuz, o cabelo preto, a calça e os tênis continuam iguais. Fofo e engraçado, nada assustador: sem sangue e sem feridas.

O mesmo personagem de corpo inteiro, sentado no chão de pernas cruzadas, de frente, com os ombros caídos e um sorriso bobo. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### Kromo zumbi 2. Caido

Salve como `producao/avatar/oficial/pose-zumbi-caido.png`. Numa conversa nova do ChatGPT, anexe a `producao/avatar/oficial/folha-4-vistas.png` e a `producao/avatar/oficial/pose-zumbi-andando.png`.

```
Use as imagens anexadas como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo. Ele é a versão zumbi: pele do rosto e das mãos verde-acinzentada clara, cor de sálvia (#98BF8C), olheiras verde-escuras leves e pálpebras um pouco caídas; o moletom verde-limão, o capuz, o cabelo preto, a calça e os tênis continuam iguais. Fofo e engraçado, nada assustador: sem sangue e sem feridas.

O mesmo personagem de corpo inteiro, caído de barriga para baixo no chão, de lado para a câmera, com os braços abertos e a língua de fora, tonto, com estrelinhas em volta da cabeça. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### Kromo zumbi 3. Correndo

Salve como `producao/avatar/oficial/pose-zumbi-correndo.png`. Numa conversa nova do ChatGPT, anexe a `producao/avatar/oficial/folha-4-vistas.png` e a `producao/avatar/oficial/pose-zumbi-andando.png`.

```
Use as imagens anexadas como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo. Ele é a versão zumbi: pele do rosto e das mãos verde-acinzentada clara, cor de sálvia (#98BF8C), olheiras verde-escuras leves e pálpebras um pouco caídas; o moletom verde-limão, o capuz, o cabelo preto, a calça e os tênis continuam iguais. Fofo e engraçado, nada assustador: sem sangue e sem feridas.

O mesmo personagem de corpo inteiro, correndo desajeitado, de lado (três quartos), com os braços esticados para a frente, uma perna no alto e cara de pressa. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### Kromo zumbi 4. Apontando

Salve como `producao/avatar/oficial/pose-zumbi-apontando.png`. Numa conversa nova do ChatGPT, anexe a `producao/avatar/oficial/folha-4-vistas.png` e a `producao/avatar/oficial/pose-zumbi-andando.png`.

```
Use as imagens anexadas como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo. Ele é a versão zumbi: pele do rosto e das mãos verde-acinzentada clara, cor de sálvia (#98BF8C), olheiras verde-escuras leves e pálpebras um pouco caídas; o moletom verde-limão, o capuz, o cabelo preto, a calça e os tênis continuam iguais. Fofo e engraçado, nada assustador: sem sangue e sem feridas.

O mesmo personagem de corpo inteiro, de frente, apontando com o braço esticado para o lado direito da imagem, com cara de surpresa e a boca aberta. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### Kromo zumbi 5. Expressões: chorando, apaixonado, babando e dormindo

Salve como `producao/avatar/oficial/expressoes-zumbi-chorando-apaixonado-babando-dormindo.png`. Na mesma conversa das poses zumbi, com as mesmas duas imagens anexadas.

```
Use as imagens anexadas como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo. Ele é a versão zumbi: pele do rosto e das mãos verde-acinzentada clara, cor de sálvia (#98BF8C), olheiras verde-escuras leves e pálpebras um pouco caídas; o moletom verde-limão, o capuz, o cabelo preto, a calça e os tênis continuam iguais. Fofo e engraçado, nada assustador: sem sangue e sem feridas.

Faça 4 expressões do mesmo personagem numa grade 2x2, cada uma da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); a pele verde-acinzentada, as olheiras, o capuz, as cores e a roupa continuam iguais. Expressões: chorando, com lágrimas verde-claras grossas escorrendo devagar e a boca tremendo; apaixonado, com corações no lugar dos olhos e um sorriso bobo; babando, com a boca aberta e um fio de baba, olhando para baixo; dormindo em pé, com os olhos fechados e uma bolha saindo do nariz. Sem texto, sem logotipo, sem marca-d'água.
```

### Cenário 1. Corredor com as duas faixas

Salve como `imagens/cenario-corredor-faixas.png`. Anexe a `imagens/cena-1b.png`. Entra em: 1:01 a 1:04 ("as faixas do corredor"). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. O mesmo corredor de escola da imagem anexada, visto de frente, na altura dos olhos de uma criança, com o ponto de fuga bem no meio: armários coloridos dos dois lados, portas das salas e luzes no teto. No chão, duas faixas largas pintadas ao longo do corredor, lado a lado: a da esquerda azul-clara, com setas brancas apontando para a frente; a da direita verde-musgo, com pegadas brancas arrastadas. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 2. Pista de corrida

Salve como `imagens/cenario-pista.png`. Anexe a `imagens/cena-1b.png`. Entra em: 1:08 a 1:13 (a corrida dos zumbis). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. A pista de corrida da escola, vista de lado, na altura dos olhos de uma criança: pista vermelha com raias brancas indo da esquerda para a direita, gramado verde no meio, uma arquibancada pequena de blocos coloridos e, no fundo, o prédio da escola e um placar grande apagado, todo preto, sem números. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 3. Rua com faixa de pedestres

Salve como `imagens/cenario-faixa-de-pedestres.png`. Anexe a `imagens/cena-10.png`. Entra em: 1:20 a 1:25 (o zumbi atravessando). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da cidade. Uma rua da mesma cidade da imagem anexada, vista da calçada, na altura dos olhos de uma criança: uma faixa de pedestres larga atravessando a rua de um lado ao outro, um semáforo de blocos na esquina com as três luzes, um carro pequeno colorido parado antes da faixa, sem ninguém dentro, casas coloridas e árvores redondas no fundo. Sem placas e sem letreiros. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 4. Praça com banco

Salve como `imagens/cenario-praca.png`. Anexe a `imagens/cena-10.png`. Entra em: 1:28 a 1:31 (o brócolis no banco). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da cidade. Uma pracinha da mesma cidade da imagem anexada, vista na altura dos olhos de uma criança: um banco de madeira de blocos bem no meio da imagem, de frente para a câmera, um poste de luz, canteiros de flores, árvores redondas e um chafariz pequeno no fundo. Sem placas. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 5. Sala de jantar da tia

Salve como `imagens/cenario-sala-de-jantar.png`. Anexe a `imagens/cena-10.png`. Entra em: 1:31 a 1:37 (a tia e o primo zumbi). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo das casas da cidade. A sala de jantar de uma casa, vista na altura dos olhos de uma criança: uma mesa de madeira de blocos com toalha xadrez vermelha e branca, três cadeiras, uma travessa vazia no meio da mesa, um lustre, uma janela com cortina e quadros sem desenho nas paredes. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 6. Rua principal com o outdoor

Salve como `imagens/cenario-rua-outdoor.png`. Anexe a `imagens/cena-10.png`. Entra em: 2:12, 3:23 e as partes 2 a 5 (a rua do outdoor, em vários ângulos). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da cidade. A rua principal da mesma cidade da imagem anexada, vista da calçada, na altura dos olhos de uma criança: lojas coloridas dos dois lados, sem letreiros, um ponto de ônibus, árvores redondas e, no alto, no terço direito da imagem, um outdoor gigante em cima de duas colunas, com a placa toda branca e lisa, sem nada desenhado (a arte entra na edição). O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 7. Portão da escola

Salve como `imagens/cenario-portao.png`. Anexe a `imagens/cena-13.png`. Entra em: 2:28 a 2:39, 3:09, 3:13 e as partes 4 e 5 (o portão, em vários ângulos). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. O mesmo portão de escola da imagem anexada, visto da calçada, de frente, na altura dos olhos de uma criança: o portão de grade aberto, uma guarita pequena de porteiro do lado esquerdo, o muro baixo pintado e, no fundo, o pátio e o prédio da escola. Sem placas. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 8. Frente da escola

Salve como `imagens/cenario-frente-escola.png`. Anexe a `imagens/cena-12.png`. Entra em: 2:43 (o Kromo acenando) e as entradas na escola. É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. A fachada da mesma escola da imagem anexada, vista de frente, do pátio de entrada, na altura dos olhos de uma criança: o prédio de dois andares com janelas coloridas, a porta principal no meio, uma escada curta, canteiros dos lados e o céu azul com sol, sem nuvem preta. Sem letreiro na fachada. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 9. Sala do som

Salve como `imagens/cenario-sala-do-som.png`. Anexe a `imagens/cena-1b.png`. Entra em: 3:02 (o Kromo no microfone). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. Uma salinha de som da escola, vista na altura dos olhos de uma criança: uma mesa com uma mesa de som cheia de botões coloridos, um microfone de pé com cabo, caixas de som, um armário com fitas e cabos, uma janelinha para o corredor e uma cadeira de rodinhas vazia. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 10. Pátio da escola

Salve como `imagens/cenario-patio.png`. Anexe a `imagens/cena-1b.png`. Entra em: 3:14, 3:46, 4:14, 4:36 e as partes 3 a 5 (o pátio, em vários ângulos). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. O pátio coberto da escola, visto na altura dos olhos de uma criança: piso de lajotas, mesas compridas com bancos de blocos coloridos, colunas pintadas, um quadro de avisos sem papéis escritos e, no fundo, a janela da cantina com o balcão. Do lado de fora das colunas, um pedaço do céu azul. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 11. Cantina

Salve como `imagens/cenario-cantina.png`. Anexe a `imagens/cena-1b.png`. Entra em: 3:18 e 4:14 (a cantina cheia e a cantina vazia). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. A cantina da escola, vista de frente, do lado dos alunos, na altura dos olhos de uma criança: um balcão comprido de blocos com vidro, bandejas com salgados e biscoitos, potes de suco coloridos, um cardápio na parede todo em branco, sem nada escrito, e prateleiras atrás do balcão. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 12. Sala de aula

Salve como `imagens/cenario-sala-de-aula.png`. Anexe a `imagens/cena-1b.png`. Entra em: 3:56 a 4:07 e as partes 2 a 5 (a sala de aula, em vários ângulos). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. Uma sala de aula, vista do fundo da sala, na altura dos olhos de uma criança: fileiras de carteiras de blocos coloridas, a lousa verde lá na frente, toda apagada, a mesa da professora, janelas grandes com luz do sol à esquerda, um armário com livros coloridos e um relógio de parede redondo sem números. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 13. Padaria

Salve como `imagens/cenario-padaria.png`. Anexe a `imagens/cena-10.png`. Entra em: 4:24 a 4:33 (a fila da padaria). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da cidade. O lado de dentro de uma padaria pequena, vista na altura dos olhos de uma criança: um balcão de vidro com pães, bolos e sonhos, prateleiras de pães atrás, uma máquina de café, um caixa no canto e o piso xadrez. Sem preços e sem letreiros. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 14. Sala da xerox

Salve como `imagens/cenario-xerox.png`. Anexe a `imagens/cena-10.png`. Entra em: 5:17 (as cópias saindo da máquina). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da cidade. O fundo de uma papelaria, vista na altura dos olhos de uma criança: uma máquina de xerox grande e cinza no meio da imagem, com a bandeja de saída vazia, pilhas de resmas de papel, prateleiras com cadernos e canetas coloridas e uma janela. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 15. Quarto do Kromo

Salve como `imagens/cenario-quarto-kromo.png`. Anexe a `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 5:58 (a escrivaninha) e as noites em casa. É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo do personagem (as cores do quarto combinam com o verde-limão do moletom). O quarto de um menino de 11 anos, visto na altura dos olhos de uma criança: uma escrivaninha de blocos com uma luminária e cadernos, uma cama com colcha verde-limão, pôsteres coloridos sem desenho nem letras na parede, um videogame no chão, uma janela com cortina e uma estante com brinquedos. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cenário 16. Varal da casa da avó

Salve como `imagens/cenario-varal.png`. Anexe a `imagens/cena-10.png`. Entra em: 3:35 (os seis moletons no varal). É o cenário vazio: os personagens entram recortados por cima.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da cidade. O quintal de uma casa de vó, visto na altura dos olhos de uma criança: um varal comprido atravessando a imagem de um lado ao outro, sem roupas, com prendedores coloridos, um muro baixo com plantas, um vaso de flores, uma cadeira de balanço e a porta da cozinha da casa. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Lote 3 (04/12/2026): o que falta da parte 1 (1:01 a 6:12)

Feito depois que os lotes 1 e 2 chegaram e passaram na conferência. Os planos da parte 1 que saem do cenário vazio com o personagem recortado (uns 45) não precisam de imagem nova; este lote traz só o resto: 3 folhas (os alunos de fundo, zumbis e gente, e o Vitório disfarçado), 3 poses do Kromo, 9 objetos recortados, 2 artes (o outdoor) e 38 cenas completas. [minha escolha]

Gere na ordem: algumas cenas anexam uma imagem deste mesmo lote (o outdoor, a pista, o meteoro). As fotos antigas (cenas 24 e 36) saem coloridas: o tom de foto antiga entra na edição. Nenhuma imagem tem letras ou números: placa, outdoor, boletim, prova e envelope são escritos na edição.

### Folha 18. Alunos zumbis de fundo

Salve como `roteiros/01-zero-vira-zumbi/imagens/folha-alunos-zumbis.png`. Sem imagem anexada. Entra em: 1:25, 1:31, 2:58, 3:42, 4:47 e o resto do vídeo (os zumbis que passam).

```
Folha de personagem com 4 desenhos, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Quatro personagens diferentes, um em cada desenho: crianças zumbis de uns 11 anos, de desenho, com cabeça e corpo de blocos e rosto 2D simples, pele verde-acinzentada clara (#98BF8C), olhos caídos de sono, cabelos e roupas do dia a dia variados, fofas e engraçadas, sem sangue e sem feridas.

1. Em cima, à esquerda: um menino zumbi de cabelo cacheado, camiseta azul e bermuda, andando devagar de lado, virado para a direita, com os dois braços esticados para a frente.
2. Em cima, à direita: uma menina zumbi de tranças, moletom roxo e calça jeans, parada de frente, com a cara mais séria do mundo.
3. Embaixo, à esquerda: um menino zumbi de boné vermelho virado para trás e camiseta verde, de frente, gargalhando de olhos fechados e boca enorme, com as mãos na barriga.
4. Embaixo, à direita: uma menina zumbi de rabo de cavalo, camiseta rosa e saia, de frente, mastigando um brócolis com um sorriso fofo, mostrando os dentes.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 19. Alunos de fundo (gente)

Salve como `roteiros/01-zero-vira-zumbi/imagens/folha-alunos-gente.png`. Sem imagem anexada. Entra em: 2:39, 3:42, 5:43, 5:55 e o resto do vídeo (os alunos que passam).

```
Folha de personagem com 4 desenhos, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

Quatro crianças diferentes de uns 11 anos, uma em cada desenho, com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

1. Em cima, à esquerda: um menino de cabelo raspado e camiseta laranja, assustado, apontando para a direita, com os olhos arregalados e a boca aberta.
2. Em cima, à direita: uma menina de cabelo black power e vestido amarelo, rindo muito, de olhos fechados, com as mãos na barriga.
3. Embaixo, à esquerda: um menino de óculos quadrados e camisa polo azul, de frente, com uma das mãos levantada bem alto, perguntando, com cara de dúvida.
4. Embaixo, à direita: uma menina de cabelo liso curto e moletom vermelho, andando de lado, virada para a direita, carregando nas mãos uma pilha de cinco coxinhas douradas, toda feliz.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Folha 20. O homem misterioso (o Vitório disfarçado)

Salve como `roteiros/01-zero-vira-zumbi/imagens/folha-homem-misterioso.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/folha-vitorio-poses.png`. Entra em: 4:28, 4:33, 5:25 e as partes seguintes (o homem que ninguém reconhece).

```
Folha de personagem com 4 desenhos, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta, sem um encostar no outro. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: o mesmo homem da imagem anexada, com o mesmo terno dourado brilhante, a camisa branca e a gravata vermelha, agora disfarçado: um chapéu preto de abas largas bem enterrado na cabeça e óculos escuros grandes e pretos. O rosto quase não aparece, e ninguém reconheceria quem ele é.

1. Em cima, à esquerda: de costas para a câmera, andando depressa para a esquerda, com o ombro meio virado, como quem acabou de esbarrar em alguém.
2. Em cima, à direita: de costas para a câmera, indo embora, com as mãos nos bolsos e o chapéu baixo.
3. Embaixo, à esquerda: sentado, visto de frente, segurando um jornal aberto, liso e sem nenhuma letra, que esconde o rosto inteiro; só a aba do chapéu e as pernas aparecem, e dois furinhos no jornal deixam ver os óculos escuros espiando.
4. Embaixo, à direita: de lado, virado para a direita, andando na ponta dos pés, curvado, segurando a aba do chapéu, como quem não quer ser visto.

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Kromo 11. Carregando a pilha de cópias

Salve como `producao/avatar/oficial/pose-11-carregando-pilha.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 5:31 (indo embora com as cópias).

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

O mesmo personagem de corpo inteiro, de lado (três quartos), andando feliz, carregando nos braços uma pilha alta de folhas de papel lisas, sem nada escrito, que vai até o queixo. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### Kromo 12. Comendo uma coxinha inteira

Salve como `producao/avatar/oficial/pose-12-comendo-coxinha.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 5:51 e as piadas das coxinhas.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

O mesmo personagem de corpo inteiro, de frente, enfiando uma coxinha dourada inteira na boca, com as bochechas estufadas e os olhos fechados de alegria. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### Kromo 13. Falando no microfone

Salve como `producao/avatar/oficial/pose-13-microfone.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 3:02 (a sala do som) e as partes 2 a 5.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

O mesmo personagem de corpo inteiro, de frente, segurando um microfone de mão perto da boca, falando animado, com a outra mão aberta no ar. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

### Objeto 1. Brócolis

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-brocolis.png`. Entra em: 1:28, 1:37 e o vídeo todo. Fundo transparente.

```
Um brócolis fresco grande, verde-vivo, sozinho, visto de lado, inteiro dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 2. Coxinha no guardanapo

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-coxinha.png`. Entra em: 5:38, 5:55, 5:58 e as partes seguintes. Fundo transparente.

```
Uma coxinha dourada e crocante em cima de um guardanapo branco dobrado, vista de lado, um pouco de cima, inteira dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 3. Placa de zumbis atravessando

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-placa-zumbi.png`. Entra em: 1:17. Fundo transparente.

```
Uma placa de trânsito amarela em forma de losango, presa num poste curto cinza, com o desenho preto de um bonequinho zumbi andando com os braços esticados para a frente, sem nenhuma letra, vista de frente, inteira dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 4. O boletim

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-boletim.png`. Entra em: 2:49 (a média, escrita na edição). Fundo transparente.

```
Uma folha de boletim escolar de papel branco, vista de frente, bem de perto, com uma tabela de linhas e colunas vazias, sem nenhuma letra e nenhum número, e um espaço grande em branco embaixo, à direita; a folha um pouco amassada nos cantos, inteira dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 5. A prova

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-prova.png`. Entra em: 2:51 (o nome e o meio ponto, escritos na edição). Fundo transparente.

```
Uma folha de prova de papel branco, vista de frente, bem de perto, com linhas de questões vazias, sem nenhuma letra e nenhum número, um espaço em branco no alto para o nome e um quadradinho vazio no canto para a nota, inteira dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 6. O envelope pardo

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-envelope.png`. Entra em: 4:54 (o texto entra na edição) e as partes seguintes. Fundo transparente.

```
Um envelope de papel pardo, fechado, liso, sem nada escrito, visto de frente, bem de perto, inteiro dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 7. A mochila aberta com o envelope

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-mochila-envelope.png`. Entra em: 4:49 e 5:22. Fundo transparente.

```
Uma mochila escolar verde-limão aberta, vista de cima, bem de perto, e lá dentro, no fundo, um envelope de papel pardo liso, sem nada escrito, um pouco amassado, no meio de migalhas de pão, um lápis e uma borracha, inteira dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 8. O caderno com o plano

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-caderno-plano.png`. Entra em: 5:32. Fundo transparente.

```
Um caderno aberto visto de cima, com o plano desenhado à caneta azul, como desenho de criança: um armário, uma coxinha e várias setas ligando um ao outro, com círculos e estrelinhas, sem nenhuma letra e nenhum número, inteiro dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Objeto 9. A carteira da Duda

Salve como `roteiros/01-zero-vira-zumbi/imagens/objeto-carteira-duda.png`. Entra em: 4:02 (o "10" das provas entra na edição). Fundo transparente.

```
Uma carteira escolar de blocos vista de frente, um pouco de cima, com uma pilha arrumada de provas de papel branco sem nada escrito e, em fila, cadernos de todas as cores, um de cada cor, perfeitamente alinhados, e um lápis amarelo do lado, inteira dentro da imagem, com margem em volta. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

### Cena 14. A arte do outdoor

Salve como `roteiros/01-zero-vira-zumbi/imagens/arte-outdoor.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/folha-vitorio-expressoes-1.png`. Entra em: 2:15, 2:18, 2:22 (o texto entra na edição) e o resto do vídeo.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A arte de um cartaz de propaganda, de frente, ocupando a imagem inteira: o mesmo homem da imagem anexada, sem mudar nada nele (terno dourado, cabelo preto de gel, sem bigode), da cintura para cima, no lado esquerdo da imagem, com o sorriso enorme de propaganda mostrando todos os dentes brilhando e fazendo joinha. Atrás dele, um fundo amarelo com raios de sol laranja saindo do meio. O lado direito da arte fica livre, só com o fundo, sem nenhuma letra.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 15. O outdoor com o bigodão

Salve como `roteiros/01-zero-vira-zumbi/imagens/arte-outdoor-bigode.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/arte-outdoor.png`. Entra em: 3:26.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma arte da imagem anexada, sem mudar nada, mas agora com um bigodão preto enorme, enrolado nas pontas, desenhado à mão com canetão por cima da boca do homem, como um rabisco de criança. Ele fica parecendo um vilão de desenho animado. Sem nenhuma letra.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 16. O corredor das faixas, com movimento

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-corredor-faixas.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-corredor-faixas.png`. Entra em: 1:04.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo corredor da imagem anexada, sem mudar nada. Na faixa azul da esquerda, alunos passam correndo, tão rápido que deixam riscos de velocidade atrás deles; na faixa verde da direita, alunos zumbis se arrastam bem devagar, com os braços para a frente. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas. Os zumbis: crianças zumbis de uns 11 anos, de desenho, com cabeça e corpo de blocos e rosto 2D simples, pele verde-acinzentada clara (#98BF8C), olhos caídos de sono, cabelos e roupas do dia a dia variados, fofas e engraçadas, sem sangue e sem feridas. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 17. A largada da corrida

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-pista-largada.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-pista.png`. Entra em: 1:08.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma pista da imagem anexada, sem mudar nada, vista de lado. Na linha de largada, à esquerda, alunos se alongam tranquilos, de braços para cima; à direita, já na pista, três alunos zumbis saíram correndo bem devagar, com os braços para a frente. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas. Os zumbis: crianças zumbis de uns 11 anos, de desenho, com cabeça e corpo de blocos e rosto 2D simples, pele verde-acinzentada clara (#98BF8C), olhos caídos de sono, cabelos e roupas do dia a dia variados, fofas e engraçadas, sem sangue e sem feridas. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 18. A ultrapassagem

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-pista-ultrapassagem.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-pista-largada.png`. Entra em: 1:11.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma pista e os mesmos personagens da imagem anexada, um pouco depois: os alunos passam voando pela pista, com riscos de velocidade, e os três zumbis continuam quase no mesmo lugar, um deles parado olhando os outros passarem. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 19. O motorista com lanche

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-motorista.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-faixa-de-pedestres.png`. Entra em: 1:22.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O carro laranja da imagem anexada, visto de lado, de perto, parado antes da faixa de pedestres. Dentro dele, um motorista adulto, com cabeça e corpo de blocos e rosto 2D simples de desenho, pele marrom e bigode, de boné, encostado no banco, tranquilo, comendo um sanduíche enorme, com uma garrafa térmica e uma marmita no banco do lado. Pela janela, ao fundo, um aluno zumbi atravessa a faixa bem devagar.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 20. A tia chorando de emoção

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-tia-primo.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-sala-de-jantar.png`. Entra em: 1:31.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma sala de jantar da imagem anexada, sem mudar nada. Na mesa, uma tia, com cabeça e corpo de blocos e rosto 2D simples de desenho, pele bege-rosada, cabelo ruivo curto e vestido florido, chora de emoção, com lágrimas de alegria, abraçada ao primo, um menino zumbi de uns 10 anos (pele verde-acinzentada clara #98BF8C, olhos caídos, cabelo loiro e camiseta listrada), que come brócolis feliz. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 21. O primo e a montanha de brócolis

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-primo-brocolis.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-tia-primo.png`. Entra em: 1:37.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma sala de jantar e o mesmo primo zumbi da imagem anexada, sem mudar nada nele. Agora ele está sozinho na mesa, de frente, na altura dos olhos, com uma montanha enorme de brócolis no prato, maior que ele, comendo com as duas mãos, feliz da vida.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 22. O juiz e a prova surpresa

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-juiz.png`. Sem imagem anexada. Entra em: 1:41 (a placa é escrita na edição).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Um tribunal de blocos visto de frente, na altura dos olhos: um juiz adulto, com cabeça e corpo de blocos e rosto 2D simples de desenho, pele marrom-escura, cabelo branco e toga preta, sentado na mesa alta de madeira, batendo o martelo com força, com cara séria e decidida. Ao lado dele, de pé, uma placa grande, branca e lisa, sem nada escrito. Engraçado, como num desenho animado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 23. A cidade verde

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-cidade-verde.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-11.png`. Entra em: 1:43.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma cidade da imagem anexada, vista de cima, mas agora toda tomada pelos zumbis: as ruas cheias de gente de pele verde-acinzentada clara (#98BF8C) se arrastando devagar com os braços para a frente, carros parados, uma fila de zumbis na padaria e outra no ponto de ônibus. Os zumbis: crianças zumbis de uns 11 anos, de desenho, com cabeça e corpo de blocos e rosto 2D simples, pele verde-acinzentada clara (#98BF8C), olhos caídos de sono, cabelos e roupas do dia a dia variados, fofas e engraçadas, sem sangue e sem feridas, e adultos zumbis do mesmo jeito. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 24. A foto antiga da escola

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-foto-antiga.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-12.png`. Entra em: 1:49 e 2:01 (o tom de foto antiga e o verde entram na edição).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma escola da imagem anexada, 50 anos atrás: uma sala de aula antiga, com carteiras de madeira escura, um quadro-negro e um mapa enrolado na parede, vista do fundo da sala. Os alunos fazem prova, sentados em fileiras, de costas e de lado, com roupas antigas: suspensórios, golas grandes, laços no cabelo. Todos com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 25. O meteoro caindo

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-meteoro-caindo.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-12.png`. Entra em: 1:53.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma escola da imagem anexada, vista de longe, 50 anos atrás, com o prédio mais simples e o pátio de terra. Do céu, desce um meteoro verde e redondo, com um buraco no meio, igual a um zero, deixando um rastro de fogo verde e faíscas. Ele está quase batendo na quadra, e uma onda de luz verde começa a se abrir. Empolgante, nada assustador.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 26. O meteoro na cratera

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-meteoro-cratera.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-meteoro-caindo.png`. Entra em: 1:57.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A quadra da escola da imagem anexada, de perto, logo depois da queda: no meio de uma cratera rasa, cravado no chão, o meteoro enorme de pedra verde com o formato exato do número zero, um anel oval grosso, em pé, com um buraco no meio, soltando fumaça branca e brilhando verde por dentro, com rachaduras no chão em volta. Sem pessoas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 27. O meteoro hoje

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-meteoro-hoje.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-meteoro-cratera.png` e `roteiros/01-zero-vira-zumbi/imagens/cena-02.png`. Entra em: 2:06 e as partes 4 e 5.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo meteoro em forma de zero da primeira imagem anexada, hoje, no canto da quadra da segunda imagem anexada: limpo, brilhando verde, cercado por uma grade baixa de metal pintada de amarelo, com um gramado e flores em volta. Sem pessoas e sem placas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 28. Os outdoors pela cidade

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-outdoors.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/arte-outdoor.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-rua-outdoor.png`. Entra em: 2:18.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A rua da segunda imagem anexada, vista de longe, com a arte da primeira imagem anexada repetida em vários outdoors pela cidade: no alto dos prédios, em cima das lojas e na lateral de um ônibus que passa na rua. A arte é sempre igual: o homem de terno dourado fazendo joinha, no fundo amarelo, sem nenhuma letra.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 29. A roda de risada

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-roda-risada.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e `roteiros/01-zero-vira-zumbi/imagens/folha-alunos-zumbis.png`. Entra em: 2:54.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O pátio da escola, na altura dos olhos: uma roda de alunos rindo muito, de olhos fechados e boca aberta, alguns segurando a barriga, e no meio da roda o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi, rindo e fazendo uma careta engraçada. Também no meio da roda, um aluno zumbi, a menina de tranças e moletom roxo da segunda imagem anexada, parado, com a cara mais séria do mundo. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 30. O alto-falante do corredor

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-alto-falante.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-corredor-faixas.png`. Entra em: 3:06.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo corredor da imagem anexada, visto de baixo para cima: no alto da parede, um alto-falante cinza de corneta, e embaixo, de costas e de lado, alunos parados olhando para cima, surpresos, com a boca aberta. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 31. Todo mundo saindo pelo portão

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-saida-portao.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-portao.png`. Entra em: 3:09.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo portão da imagem anexada, sem mudar nada, visto da calçada: alunos e professores saindo da escola correndo e pulando de alegria, de mochila e de pasta, como se fosse o último dia de aula. Na fachada, lá no fundo, um relógio redondo com os ponteiros marcando nove horas, sem números. Os alunos e os professores: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 32. A merendeira correndo

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-merendeira.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-portao.png`. Entra em: 3:13.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo portão da imagem anexada, sem mudar nada, de perto: uma merendeira adulta, com cabeça e corpo de blocos e rosto 2D simples de desenho, pele morena, touca branca, avental branco e luvas, sai correndo pelo portão, feliz, ainda segurando uma panela grande de alumínio com uma concha dentro.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 33. A festa no pátio

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-festa-patio.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-patio.png`. Entra em: 3:14.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O pátio da segunda imagem anexada, sem mudar o lugar: todo mundo dançando, alunos e até alguns professores, com os braços para cima. No meio, em pé em cima de um banco, o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi, de fones de ouvido no pescoço, com uma mão para cima, animando a festa como um DJ. Confete colorido no ar. As pessoas: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 34. A corrida para a cantina

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-corrida-cantina.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-cantina.png`. Entra em: 3:18.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma cantina da imagem anexada, sem mudar o lugar: um monte de alunos chega correndo e se espreme no balcão, pegando os últimos salgados. Na frente, no terço direito, o último aluno da fila, um menino de cabelo castanho e camiseta amarela, segura um biscoito sem recheio na mão, olhando para ele com cara de decepção. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 35. O Kromo desenhando no outdoor

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-kromo-outdoor.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e `roteiros/01-zero-vira-zumbi/imagens/arte-outdoor.png`. Entra em: 3:23.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi. Ele está em cima de uma escada de pintor, encostada num outdoor, visto de baixo para cima, desenhando com um canetão preto enorme na arte da segunda imagem anexada (o homem de terno dourado fazendo joinha, no fundo amarelo), com cara de quem está aprontando. Céu azul atrás.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 36. A foto antiga do Kromo e da avó

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-foto-avo.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 3:29 (o tom de foto antiga entra na edição).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A sala de uma casa simples, na altura dos olhos: o Kromo pequeno, com uns 5 anos, de pé, usando o mesmo moletom verde-limão de capuz de cabeça de zumbi da imagem anexada, mas muito grande para ele, com o capuz caindo até o nariz e as mangas sobrando, rindo. Do lado, sentada numa poltrona, a avó, com cabeça e corpo de blocos e rosto 2D simples de desenho, pele morena clara, cabelo branco num coque baixo, óculos redondos e cardigã lilás, costurando outro moletom igual, menor, com agulha e linha, sorrindo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 37. Os seis moletons no varal

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-varal-moletons.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-varal.png` e `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 3:35.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo quintal e o mesmo varal da primeira imagem anexada, sem mudar nada. No varal, presos com os prendedores coloridos, seis moletons verde-limão iguais ao da segunda imagem anexada, todos com o capuz de cabeça de zumbi, em fila, do menor (de bebê) ao maior, balançando no vento.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 38. O Kromo imitando zumbi

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-kromo-imitando.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-patio.png`. Entra em: 3:46.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O pátio da segunda imagem anexada: o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi. Ele está no meio do pátio fazendo pose de zumbi de brincadeira, com os braços esticados para a frente, a língua de fora e os olhos vesgos. Em volta, os alunos riem muito, apontando para ele. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 39. O sonho do palco

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-palco.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 3:51.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. Um palco grande de show, visto da plateia: no meio do palco, o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi, de braços abertos, sorrindo, debaixo de um holofote forte. Na frente, de costas, uma plateia enorme aplaudindo, com as mãos para cima. Luzes coloridas e confete no ar.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 40. A menina de costas

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-sala-duda-costas.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-sala-de-aula.png` e `roteiros/01-zero-vira-zumbi/imagens/cena-08.png`. Entra em: 3:56.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma sala de aula da primeira imagem anexada, sem mudar o lugar: os alunos, nas carteiras, rindo muito, virados uns para os outros. Na segunda fileira, no terço direito, uma menina sentada de costas para a câmera, escrevendo, que não ri: é a menina de óculos da segunda imagem anexada (cabelo castanho-escuro preso num coque alto com um lápis amarelo espetado, camisa azul-clara), vista de costas, só o coque e o lápis aparecem. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 41. A Duda corrigindo a placa

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-duda-placa.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/folha-duda-poses.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-rua-outdoor.png`. Entra em: 4:12 (as palavras da placa entram na edição).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A rua da segunda imagem anexada, na calçada: a menina da primeira imagem anexada, sem mudar nada nela, na ponta dos pés, com o braço esticado, riscando com a caneta vermelha uma placa branca e lisa presa num poste, sem nenhuma letra, concentrada.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 42. A fila da Duda

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-duda-fila.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cena-08.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-patio.png`. Entra em: 4:14.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O pátio da segunda imagem anexada: a menina de óculos da primeira imagem anexada, sem mudar nada nela, sentada numa mesa, ensinando com o lápis num caderno colorido. Na frente dela, uma fila enorme de alunos esperando a vez, que dá a volta no pátio. Lá no fundo, a cantina vazia, sem ninguém. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 43. O esbarrão na padaria

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-esbarrao.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e `roteiros/01-zero-vira-zumbi/imagens/folha-homem-misterioso.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-padaria.png`. Entra em: 4:28.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A padaria da terceira imagem anexada: na fila, o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi, segurando um pão, com a mochila verde-limão nas costas. O homem misterioso da segunda imagem anexada (terno dourado, chapéu preto, óculos escuros), de costas para a câmera, esbarra na mochila do Kromo ao passar; o rosto do homem não aparece.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 44. O portão da festa fechando

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-portao-festa.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/folha-alunos-zumbis.png` e `roteiros/01-zero-vira-zumbi/imagens/cena-05.png`. Entra em: 4:47.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A entrada da festa da segunda imagem anexada, com os balões: o portão de grade fechando de repente, com um estrondo, bem na cara de um aluno zumbi, o menino de cabelo cacheado e camiseta azul da primeira imagem anexada, que chega devagar com os braços para a frente e fica parado, confuso. Engraçado.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 45. O Kauã antes de ser zumbi

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-kaua-dormindo-prova.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/folha-kaua-poses.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-sala-de-aula.png`. Entra em: 5:02 (relance; o tom de lembrança entra na edição).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A sala de aula da segunda imagem anexada: o menino da primeira imagem anexada, com o mesmo cabelo em tigela, a camiseta laranja e a bermuda jeans, mas ainda gente, sem nada de verde, com a pele marrom-clara, sem ninho e sem pomba, dormindo de boca aberta, com a cabeça em cima de uma prova em branco na carteira, babando no papel.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 46. O Kauã na rede

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-kaua-rede.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/folha-kaua-poses.png`. Entra em: 5:02.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. Um quintal com duas árvores redondas: o menino zumbi da imagem anexada, sem mudar nada nele, com o ninho e a pomba na cabeça, deitado numa rede listrada colorida entre as duas árvores, feliz da vida, de olhos fechados e um sorriso bobo, com um prato de brócolis na barriga.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 47. A xerox sem parar

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-xerox.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-xerox.png`. Entra em: 5:17.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma sala da xerox da imagem anexada, sem mudar nada: a máquina cuspindo folhas sem parar, com papéis voando, e do lado uma pilha de cópias lisas, sem nada escrito, tão alta que chega até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 48. O armário e a coxinha

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-armario-coxinha.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-corredor-faixas.png`. Entra em: 5:38 (o número do armário entra na edição).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo corredor da imagem anexada, bem de perto, na altura dos olhos: um armário azul de porta fechada, com uma plaquinha lisa na porta, sem número, e uma fresta no alto. No chão, na frente dele, uma coxinha dourada em cima de um guardanapo branco.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 49. A folha pela fresta

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-kromo-armario.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e `roteiros/01-zero-vira-zumbi/imagens/cena-armario-coxinha.png`. Entra em: 5:43.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo armário da segunda imagem anexada: o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi. Ele está de lado, olhando para os dois lados, desconfiado, enfiando uma folha de papel lisa, sem nada escrito, pela fresta do armário.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 50. O cartaz do filme

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-cartaz-fornecedor.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png`. Entra em: 5:47 (o título entra na edição).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A arte de um cartaz de filme de ação, de frente, ocupando a imagem inteira: o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi, de óculos escuros, de braços cruzados, sério e confiante, na frente de um fundo dramático de cidade à noite com luzes laranja e roxas e fumaça. A parte de baixo do cartaz fica livre, sem nenhuma letra.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 51. A escrivaninha das coxinhas

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-escrivaninha-coxinhas.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-quarto-kromo.png`. Entra em: 5:58.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O mesmo quarto da imagem anexada, sem mudar nada, de perto: a escrivaninha toda coberta de coxinhas douradas, em pilhas, em cima dos cadernos, do lado da luminária e até em cima do teclado, como um tesouro.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 52. A folha de mão em mão

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-folha-mao-em-mao.png`. Anexe `roteiros/01-zero-vira-zumbi/imagens/cenario-sala-de-aula.png`. Entra em: 6:02.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. A mesma sala de aula da imagem anexada, vista de cima para baixo: a turma inteira nas carteiras, e uma folha de papel lisa, sem nada escrito, passando de mão em mão por baixo das carteiras, de um aluno para o outro, com setas de movimento; todos com cara de segredo. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Cena 53. Ninguém olha para o Kromo

Salve como `roteiros/01-zero-vira-zumbi/imagens/cena-corredor-ninguem.png`. Anexe `producao/avatar/oficial/folha-4-vistas.png` e `roteiros/01-zero-vira-zumbi/imagens/cenario-corredor-faixas.png`. Entra em: 6:10.

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use as imagens anexadas como referência exata do lugar e dos personagens que aparecem nelas. O corredor da segunda imagem anexada, cheio de alunos andando e conversando, ninguém olhando para o Kromo, exatamente o menino da imagem de referência dele, sem mudar nada: menino de uns 11 anos, pele morena clara, cabelo preto espetado, moletom verde-limão com o capuz sempre levantado em forma de cabeça de zumbi fofo, com um curativo bege em X, calça jogger cinza-escura e tênis brancos com sola verde-limão; ele é gente, e não zumbi, que anda no meio, de óculos escuros, se achando. Um aluno distraído, lendo um papel, esbarra no ombro dele e nem percebe. Os alunos: com cabeça e corpo de blocos e rosto 2D simples de desenho, tons de pele de gente de verdade, variados, do bege-rosado ao marrom-escuro (nenhuma pele amarela e nenhuma verde), cabelos e roupas do dia a dia de cores variadas.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Lote 4 (04/12/2026)

As 35 imagens que faltaram na montagem do vídeo inteiro (11 cenários vazios, 9 folhas, 2 poses do Kromo e 13 objetos) estão em `lote-4-imagens.md`, com os prompts prontos.
