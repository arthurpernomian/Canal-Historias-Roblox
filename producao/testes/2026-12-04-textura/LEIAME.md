# Teste da textura dos materiais (04/12/2026)

O usuário explicou que "textura" é **a textura dos materiais** (madeira com
veio, tijolo, tecido) e que depois quer testar também um efeito na tela
[usuário, 04/12/2026].

Hoje o bloco de estilo pede "superfícies lisas de plástico". Mudar isso muda
o bloco de estilo de todas as imagens do canal, então é [proposta]: primeiro
este teste, com o mesmo cenário gerado duas vezes, e o usuário escolhe.

## Como fazer

1. Numa conversa nova do projeto do ChatGPT, anexe a `roteiros/01-zero-vira-zumbi/imagens/cena-1b.png` e cole o prompt A. Salve como `teste-a-liso.png`.
2. Numa outra conversa nova, com a mesma imagem anexada, cole o prompt B. Salve como `teste-b-textura.png`.
3. Mande as duas no chat do Claude. Eu meço as duas (cores e detalhe fino) e
   ponho lado a lado com uma imagem do vídeo modelo.

As duas descrições são iguais (as carteiras de madeira, a parede de tijolos e
as cortinas de tecido estão nas duas, para dar o que texturizar); muda só o
bloco de estilo.

## Prompt A: o bloco de hoje (liso)

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. Uma sala de aula, vista do fundo da sala, na altura dos olhos de uma criança: fileiras de carteiras de blocos de madeira, a lousa verde lá na frente, toda apagada, a mesa da professora, uma parede de tijolos aparentes, janelas grandes com cortinas de tecido e luz do sol à esquerda, um armário com livros coloridos e um relógio de parede redondo sem números. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Prompt B: o bloco novo, com textura (proposta)

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Use a imagem anexada só como referência do estilo da escola. Uma sala de aula, vista do fundo da sala, na altura dos olhos de uma criança: fileiras de carteiras de blocos de madeira, a lousa verde lá na frente, toda apagada, a mesa da professora, uma parede de tijolos aparentes, janelas grandes com cortinas de tecido e luz do sol à esquerda, um armário com livros coloridos e um relógio de parede redondo sem números. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos com facetas low-poly e texturas leves de material de verdade (veio na madeira, tijolos na parede, trama no tecido, folhas na grama, metal escovado), cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## Se o B ganhar

- Os 4 blocos de estilo (`cerebro/prompt.md`, parte 3) trocam "superfícies
  lisas de plástico com facetas low-poly" pelo trecho novo, e a regra do
  visual em `cerebro/regras.md` muda junto. Os prompts já escritos do vídeo 01
  são atualizados, e o `test_cerebro.py` confere.
- As 16 imagens que já existem do vídeo 01 são lisas. Ou o vídeo 01 fica liso
  e a textura começa no vídeo 02, ou as imagens do primeiro minuto são
  refeitas, para o vídeo não mudar de estilo no meio.
