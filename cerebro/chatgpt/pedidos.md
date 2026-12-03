# Pedidos ao ChatGPT para completar a biblioteca

A biblioteca do tutorial tem 26 expressões. O Kromo tem 12; os pedidos A
completam as 26, com as caras que os temas novos pedem (terror, curiosidade,
mistério, ação). O pedido B dá ao Kromo os objetos dos temas. Tudo é
[proposta]: o usuário escolhe o que gerar e quando.

Faça no projeto do ChatGPT (`cerebro/chatgpt/LEIAME.md`), uma conversa nova
por pedido do Kromo, com as imagens indicadas anexadas. As imagens de um vídeo
vão todas na mesma conversa, na ordem do `imagens.md` dele. Baixe em PNG, com fundo
transparente, e mande no chat do Claude **com o nome indicado** (o
`ferramentas/avatar_pecas.py` corta as folhas pelo nome do arquivo).

## Ordem sugerida

1. A cena 1A do vídeo 01 (`roteiros/01-zero-vira-zumbi/imagens.md`). As
   cenas 1B e 4B, a folha da aluna e o Kromo zumbi (pedido 6 de
   `producao/avatar/prompts-chatgpt.md`) ficaram prontos em 03/12/2026.
2. Os pedidos A1 a A4, abaixo.
4. A versão para thumbnail (pedido 5 de `producao/avatar/prompts-chatgpt.md`).
5. O pedido B, quando aparecer o primeiro vídeo de terror, mistério,
   curiosidade ou espaço.

## A. As 14 expressões novas do Kromo

Anexe `referencias/01-kromo-folha-4-vistas.jpg` e
`referencias/02-kromo-expressoes.jpg` (o jeito de desenhar o rosto).

### A1: para o terror e a thumbnail

Nome do arquivo: `expressoes-chocado-gritando-apavorado-aliviado.png`

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 4 expressões do mesmo personagem numa grade 2x2, cada uma da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: chocado, com os olhos enormes e a boca bem aberta; gritando de medo, com a boca enorme, os olhos fechados com força e lágrimas voando; apavorado, com os olhos pequenos e tremidos, os dentes batendo e uma gota de suor; aliviado, de olhos fechados, sorrindo e com uma gota de suor escorrendo. Sem texto, sem logotipo, sem marca-d'água.
```

### A2: para a curiosidade e o mistério

Nome do arquivo: `expressoes-nojo-desconfiado-confuso-maravilhado.png`

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 4 expressões do mesmo personagem numa grade 2x2, cada uma da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: com nojo, com a língua para fora, os olhos apertados e o nariz franzido; desconfiado, com um olho apertado, uma sobrancelha levantada e a boca de lado; confuso, com as sobrancelhas tortas, a boca torta e os olhos olhando para cima; maravilhado, com os olhos brilhando com estrelinhas e um sorriso de boca aberta. Sem texto, sem logotipo, sem marca-d'água.
```

### A3: para a comédia e a ação

Nome do arquivo: `expressoes-sorriso-nervoso-emburrado-determinado-sonolento.png`

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 4 expressões do mesmo personagem numa grade 2x2, cada uma da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: com um sorriso amarelo, de dentes cerrados, e uma gota de suor; emburrado, fazendo bico, com as bochechas infladas e as sobrancelhas para baixo; determinado, com o olhar firme, as sobrancelhas baixas e um sorriso de canto; sonolento, bocejando, com os olhos quase fechados. Sem texto, sem logotipo, sem marca-d'água.
```

### A4: as duas últimas

Nome do arquivo: `expressoes-metido-tramando.png`

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 2 expressões do mesmo personagem lado a lado, cada uma da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: metido, com os olhos semicerrados, um sorriso torto e o queixo para cima; tramando um plano, com um sorriso maroto e as sobrancelhas para baixo. Sem texto, sem logotipo, sem marca-d'água.
```

## B. O Kromo com os objetos dos temas (opcional)

Anexe `referencias/01-kromo-folha-4-vistas.jpg`. Uma imagem por pose, como
as poses oficiais.

```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

O mesmo personagem de corpo inteiro, [POSE]. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

Troque `[POSE]` por uma de cada vez (nome do arquivo entre parênteses):

1. segurando uma lanterna amarela acesa com as duas mãos, com o facho de luz
   para a frente e cara de medo (`pose-11-lanterna.png`; terror)
2. olhando por uma lupa de cabo vermelho, com um olho enorme aparecendo na
   lente (`pose-12-lupa.png`; mistério e curiosidade)
3. de óculos de proteção, segurando um tubo de ensaio com um líquido verde
   borbulhante, maravilhado (`pose-13-cientista.png`; curiosidade)
4. com um capacete de astronauta transparente, flutuando, com os braços
   abertos (`pose-14-astronauta.png`; espaço)

## Quando as imagens chegarem

1. Salve em `producao/avatar/oficial/` com o nome indicado.
2. Acrescente a folha nova no `FOLHAS` do `ferramentas/avatar_pecas.py` e
   gere as peças.
3. Na `cerebro/biblioteca/biblioteca.json`, troque o status para "pronto";
   refaça os assets, as pranchas e a biblioteca visual
   (`cerebro/biblioteca/LEIAME.md`, "Quando atualizar").
