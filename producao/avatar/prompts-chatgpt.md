# Prompts do avatar para o ChatGPT

O usuário escolheu a versão A em 02/12/2026, com curativo no olho do capuz,
e gerou o avatar no ChatGPT no mesmo dia. Os pedidos 1 a 4 estão feitos, e as
imagens estão em `producao/avatar/oficial/`. Falta o pedido 5 (thumbnail).

- **Referência visual:** nos próximos pedidos, anexe a folha de 4 vistas feita
  no ChatGPT, `producao/avatar/oficial/folha-4-vistas.png`. A primeira
  referência foi `producao/avatar/referencia/avatar-referencia.png`, a versão
  A2 com o curativo (as duas tentativas estão em `conceitos/`,
  `A2-curativo-1.jpg` e `A2-curativo-2.jpg`; a oficial foi a 1).
- **Personalidade:** extrovertido, jovem e bem-humorado (escolha do usuário).
- **Idade:** uns 11 anos (escolha minha, a partir de "jovem"; pode mudar).
- **Calça e tênis:** escolha minha, porque a referência só mostra da cintura
  para cima. Para trocar, mude essa linha no prompt.
- **Nome:** Kromo (escolha do usuário em 02/12/2026). Os prompts não precisam
  do nome: ele não aparece escrito nas imagens.

## Como usar

1. Abra uma conversa nova no ChatGPT.
2. Anexe a imagem de referência.
3. Cole o prompt principal. Repita até gostar do resultado.
4. Na mesma conversa, siga com os pedidos 2 a 5.
5. Baixe cada imagem boa em PNG e mande no chat do Claude, para conferir se o
   personagem continua igual e montar a ficha final.

Se o personagem começar a mudar, responda: "Mantenha exatamente o personagem
da imagem de referência. Mude só a pose (ou a expressão)." Se continuar
mudando, abra uma conversa nova, anexe a referência e cole o prompt principal
antes do pedido.

Se o ChatGPT recusar por causa da palavra "Roblox", troque "estilo de avatar do
Roblox" por "avatar de videogame feito de blocos".

## 1. Prompt principal: o avatar de corpo inteiro

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi, mesmas cores e mesmo estilo.

Crie o personagem de corpo inteiro, em pé, de frente e levemente virado de lado (três quartos), com pose confiante e um sorriso grande. Fundo transparente. Formato vertical.

Como ele é (não mude nada disso):
- Personagem original em estilo de avatar do Roblox, renderização 3D low-poly facetada.
- Menino de uns 11 anos, extrovertido, jovem e bem-humorado.
- Cabeça em forma de cubo com rosto 2D simples de desenho: olhos pretos ovais, sobrancelhas pretas grossas e sorriso grande mostrando os dentes.
- Pele morena clara (#DF9550).
- Cabelo preto (#181512) espetado e bagunçado, em blocos, saindo pelo capuz.
- Moletom verde-limão (#A5D22B) com punhos verde-escuros, bolso canguru e cordões pretos.
- O capuz fica sempre levantado e é a cabeça de um zumbi fofo de desenho: no alto, um olho grande e redondo com a pálpebra caída e a pupila olhando para o lado, e um olho menor coberto por um curativo bege em X; costuras verde-escuras; um remendo rasgado na lateral; dentes brancos tortos em volta da abertura do rosto.
- Calça jogger cinza-escura e tênis brancos com cadarço branco e sola verde-limão.
- Corpo de blocos com proporções de avatar do Roblox: tronco retangular, braços e pernas retos.
- Luz suave de estúdio com luz de contorno, cores vivas e saturadas.
- Divertido e para crianças, nada assustador. Sem texto, sem logotipo, sem marca-d'água.
```

## 2. Folha do personagem (4 vistas)

```
Agora faça uma folha do mesmo personagem, de corpo inteiro, em 4 vistas lado a lado, na mesma escala e alinhadas pelos pés: de frente, de três quartos, de perfil e de costas. Pose neutra em pé, braços relaxados. Mostre como o capuz de zumbi fica de lado e de costas. Fundo cinza-claro liso. Formato horizontal. Não mude nada no personagem.
```

## 3. Expressões (3 pedidos, 4 expressões em cada)

```
Agora faça 4 expressões do mesmo personagem numa grade 2x2, cada uma da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: feliz; rindo de olhos fechados; assustado; envergonhado, com as bochechas coradas.
```

Depois, repita o mesmo pedido trocando a lista de expressões:

- bravo; triste; chorando; surpreso.
- apaixonado, com olhos de coração; piscando um olho; pensativo; confiante, com
  sorriso de canto.

## 4. Poses (uma imagem por pose)

```
Agora o mesmo personagem de corpo inteiro, [POSE]. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem.
```

Troque `[POSE]` por uma de cada vez:

1. andando para a direita
2. correndo
3. sentado no chão
4. apontando para a frente
5. de braços cruzados
6. pulando de alegria
7. andando de skate
8. com a mão no queixo, pensando
9. caído no chão, de costas
10. acenando

## 5. Versão para thumbnail

```
Agora um close do mesmo personagem, da cintura para cima, com a câmera um pouco abaixo, expressão exagerada de choque (olhos bem arregalados e boca bem aberta) e as mãos no rosto. Cores ainda mais vivas e luz de contorno forte, para uma thumbnail do YouTube. Fundo transparente. Formato quadrado.
```
