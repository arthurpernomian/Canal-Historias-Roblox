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
| 13 | As mães com o saco de brócolis (primeiro minuto) | linhas 3 e 4 de "O mundo em piadas" (a 4 é a mãe da frente, de perto) | `imagens/cena-13.png` (terceira leva): as mães vieram com a pele amarela; a proposta é refazer (veja a cena 13, mais abaixo) |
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

Na montagem, a linha 3 mostra a fila inteira, com a câmera andando para a
direita, e a linha 4 chega perto da mãe da frente (zoom de 2,0 a 2,1).
