# Avatar do canal

Situação em 02/12/2026: primeiras versões prontas, esperando a escolha do
usuário.

## O pedido

- **Imagem de referência** (enviada pelo usuário, tirada do Pinterest, marcada
  "Modificado por IA"): avatar de blocos estilo Roblox, cabelo preto espetado,
  sorriso grande, pele morena clara, moletom azul com capuz de tubarão (dentes
  em volta do rosto).
- **O que muda:** moletom verde, com um zumbi no moletom.
- **Como foi feito:** a imagem do Pinterest serviu só de referência de estilo.
  As versões foram criadas do zero, por descrição, para o avatar ser nosso e
  não uma edição da arte de outra pessoa.

## As primeiras versões

Feitas no OpenArt (GPT Image 2.5 Sunburst em 2K, 15 créditos cada, 60 no
total), na pasta "Canal-Historia-Roblox". Cópias em `producao/avatar/conceitos/`.

| Versão | Como é | Arquivos |
|---|---|---|
| A | O capuz é a cabeça do zumbi: olhos diferentes em cima, pontos de costura, um remendo e dentes tortos em volta do rosto | `A1-capuz-zumbi.jpg`, `A2-capuz-zumbi.jpg` |
| B | Capuz liso e um zumbi estampado no peito | `B1-estampa-zumbi.jpg`, `B2-estampa-zumbi.jpg` |

Recomendação: **versão A**. O capuz de zumbi cria uma silhueta que se reconhece
numa thumbnail pequena, como o gorro verde do Custki. A versão B parece um
moletom estampado comum. Ajuste sugerido para a versão A: deixar os olhos do
capuz com mais cara de zumbi (um deles com curativo, por exemplo), porque na A1
eles lembram um sapo.

Cuidado: o verde também é a cor do gorro do Custki. O nosso verde-limão com
fundo roxo já se diferencia, mas o tom precisa ser sempre o mesmo.

## Ficha fixa (rascunho)

A mesma descrição entra em todos os prompts, para o avatar sair sempre igual.
Cores medidas na versão A2.

- **Nunca muda:** cabeça de cubo com rosto 2D simples (olhos pretos ovais,
  sobrancelhas grossas pretas, sorriso grande); pele morena clara (cerca de
  #DF9550); cabelo preto espetado (#181512); moletom verde-limão (cerca de
  #A5D22B) com punhos verde-escuros e cordões pretos; o capuz de zumbi (se a
  versão A for a escolhida).
- **Pode mudar:** expressão, pose, objetos de cada história.
- **Falta definir:** calça e tênis (aparecem quando fizermos o corpo inteiro).

Descrição em inglês para os prompts (ajustar depois da escolha):

```
Original Roblox-style blocky avatar boy, about 11 years old. Cube-shaped head with a
simple flat 2D cartoon face: black oval eyes, thick black eyebrows, big friendly grin.
Warm tan skin. Spiky messy black low-poly hair. Bright lime-green hoodie with dark green
cuffs and black drawstrings; the hood is a cute cartoon zombie head with two mismatched
eyes on top, stitch marks, a small patch and crooked white teeth framing the face.
Faceted low-poly 3D render, soft lighting, saturated colors. Kid-friendly, not scary.
```

## O que falta para o avatar ficar pronto

| Passo | O que é | Quem faz |
|---|---|---|
| 1 | Escolher a versão (A ou B) e os ajustes | Usuário |
| 2 | Nome, idade e personalidade em 3 palavras (o narrador do Custki é "o brincalhão") | Usuário (eu posso sugerir) |
| 3 | Corpo inteiro: frente, perfil, costas e três quartos | Eu, no OpenArt |
| 4 | 12 expressões: feliz, rindo, assustado, envergonhado, bravo, triste, chorando, surpreso, apaixonado, piscando, pensativo, confiante | Eu |
| 5 | 10 poses: andando, correndo, sentado, apontando, braços cruzados, pulando, de skate, mão no queixo, caído, acenando | Eu |
| 6 | Versão para thumbnail, com expressão exagerada (o Custki usa um rosto mais caprichado nas thumbs) | Eu |
| 7 | Teste de consistência: o avatar em 10 cenas diferentes, para ver se ele continua igual | Eu |
| 8 | A voz do avatar: 3 opções de voz jovem e animada em português na ElevenLabs | Eu crio, o usuário escolhe |
| 9 | B': 30 a 60 s com o avatar, a voz e a edição medida no C | Eu |

Os passos 3 a 6 devem sair com fundo transparente (o Seedream 5.5 do OpenArt faz
PNG transparente), para o avatar poder ser colocado em qualquer cenário.

Preço por imagem no OpenArt (consultado em 02/12/2026): Seedream 5.5 em 1K, 9
créditos; GPT Image 2.5 Sunburst em 1K, 10 créditos; em 2K, 15 créditos.

Estimativa para os passos 3 a 7: cerca de 40 imagens. Contando uma nova
tentativa a cada duas imagens [chute], dá de 550 a 900 créditos. O saldo é de
794 créditos, então convém fazer os testes em 1K e só as peças finais em 2K.

## Custo de produção (importante para o plano)

- **Imagens:** um vídeo no ritmo do Custki tem cerca de 650 planos. Se cada plano
  fosse uma imagem nova de 10 créditos, seriam cerca de 6.500 créditos por
  vídeo. O saldo do OpenArt em 02/12/2026 é de 794 créditos (plano Starter).
- **A saída:** montar as cenas com peças que se reaproveitam: o avatar em poses
  e expressões (feito uma vez), cenários feitos uma vez por história e
  movimento de câmera (zoom, pan) na montagem, para tirar vários planos da
  mesma imagem. Assim, cada vídeo só gera o que é novo. Quanto isso custa por
  vídeo vamos medir no B'.
- **Narração:** a narração do vídeo do Custki tem 35.558 caracteres. Na
  ElevenLabs, os modelos principais gastam cerca de 1 crédito por caractere e
  os rápidos, metade [a confirmar no teste]. Com 3 vídeos por semana (cerca
  de 13 por mês), seriam de 230 mil (modelos rápidos) a 460 mil créditos por
  mês (modelos principais). O plano atual (Creator) tem 131 mil por mês, dos
  quais 65.491 já foram usados neste ciclo, que recomeça por volta de 11/12.
- **Conclusão:** com 3 vídeos longos por semana, imagens e narração vão pedir
  planos maiores que os de hoje. O B' vai dar o custo real por minuto de vídeo.
