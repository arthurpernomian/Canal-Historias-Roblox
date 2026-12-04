# Avatar do canal

Situação em 02/12/2026: o usuário gerou o avatar no ChatGPT (versão A, com
curativo num dos olhos do capuz) e mandou 14 imagens: a folha de 4 vistas, 12
expressões e 10 poses. Elas estão em `producao/avatar/oficial/` e agora são a
referência oficial. Conferi todas: o personagem saiu igual (veja "As imagens
oficiais"). O nome dele é **Kromo** (escolha do usuário em 02/12/2026). A
versão zumbi chegou em 03/12/2026 (3 imagens, também em
`producao/avatar/oficial/`). Falta a versão para thumbnail.

## O pedido

- **Imagem de referência** (enviada pelo usuário, tirada do Pinterest, marcada
  "Modificado por IA"): avatar de blocos estilo Roblox, cabelo preto espetado,
  sorriso grande, pele morena clara, moletom azul com capuz de tubarão (dentes
  em volta do rosto).
- **O que muda:** moletom verde, com um zumbi no moletom.
- **Como foi feito:** a imagem do Pinterest serviu só de referência de estilo.
  As versões foram criadas do zero, por descrição, para o avatar ser nosso e
  não uma edição da arte de outra pessoa.
- **O arquivo:** `producao/avatar/referencia/imagem-base-pinterest.jpg`,
  guardado em 04/12/2026, só como registro do pedido. É arte de outra pessoa:
  não entra em vídeo nem em prompt.

## As versões

Feitas no OpenArt (GPT Image 2.5 Sunburst, em 2K), na pasta
"Canal-Historia-Roblox". Cópias em `producao/avatar/conceitos/`.

| Versão | Como é | Arquivos | Custo |
|---|---|---|---|
| A | O capuz é a cabeça do zumbi: olhos diferentes em cima, pontos de costura, um remendo e dentes tortos em volta do rosto | `A1-capuz-zumbi.jpg`, `A2-capuz-zumbi.jpg` | 15 créditos cada |
| B | Capuz liso e um zumbi estampado no peito | `B1-estampa-zumbi.jpg`, `B2-estampa-zumbi.jpg` | 15 créditos cada |
| A com curativo | A A2 editada: o olho grande ganhou pálpebra caída e pupila olhando para o lado; o olho menor ficou coberto por um curativo em X | `A2-curativo-1.jpg` (oficial), `A2-curativo-2.jpg` | 38 créditos as duas |

**Escolha do usuário:** versão A (ele gostou da A1 e da A2), com o curativo. A
referência oficial é a `A2-curativo-1`, guardada em PNG em `referencia/`. A A2
foi a base porque mostra o capuz inteiro, de frente.

Por que a A: o capuz de zumbi cria uma silhueta que se reconhece numa
thumbnail pequena. Sem o curativo, os olhos do capuz lembravam um sapo.

Cuidado: o verde também é a cor do gorro do Custki. O nosso verde-limão com
fundo roxo já se diferencia, mas o tom precisa ser sempre o mesmo.

## As imagens oficiais (ChatGPT)

Feitas pelo usuário no ChatGPT com os prompts de `prompts-chatgpt.md`,
recebidas em 02/12/2026. Ficam em `producao/avatar/oficial/`, do jeito que
chegaram.

| Arquivo | O que tem |
|---|---|
| `folha-4-vistas.png` | De frente, três quartos, perfil e costas, com fundo cinza |
| `expressoes-feliz-rindo-assustado-envergonhado.png` | 4 expressões, da cintura para cima |
| `expressoes-bravo-triste-chorando-surpreso.png` | 4 expressões |
| `expressoes-apaixonado-piscando-pensativo-confiante.png` | 4 expressões |
| `pose-01-andando.png` a `pose-10-acenando.png` | As 10 poses, na ordem do prompt: andando, correndo, sentado, apontando, braços cruzados, pulando, skate, pensando, caído e acenando |

### Conferência (02/12/2026)

- **O personagem é o mesmo nas 14 imagens:** capuz (olho grande de pálpebra
  caída olhando para o lado, curativo em X no olho menor, costuras, remendo
  rasgado, dentes tortos), rosto, cabelo, moletom, punhos, bolso, cordões,
  calça e tênis. [observado]
- **Os lados batem.** O olho grande e o remendo ficam do lado direito do
  personagem; o curativo, do lado esquerdo, e aparece por trás na vista de
  costas. [observado]
- **Cores** (mediana das partes iluminadas): moletom de #9EC61B a #AFD21D
  (ficha: #A5D22B); pele de #D4864C a #EC9A54 (ficha: #DF9550). A diferença
  vem da luz de cada imagem. [observado]
- **Diferença da ficha:** o cadarço saiu branco em todas as imagens (a ficha
  pedia verde-limão). A ficha agora segue as imagens. [minha escolha]
- **Fundo transparente:** nas 13 imagens com fundo transparente, o corpo não
  fica 100% opaco (alfa de 251 a 254), e há uma névoa quase invisível em volta
  (alfa de 1 a 12, de 1% a 3,5% da imagem), com pontinhos soltos. Em tamanho
  normal ela não aparece, menos na pose 5 (braços cruzados): lá a névoa cobre
  11% da imagem e vira um brilho em fundo escuro ou roxo. [observado]
- **A correção:** o script `ferramentas/avatar_pecas.py` apaga a névoa e os
  pontinhos, deixa o corpo opaco e corta as folhas de expressões em 12
  arquivos. Conferi em fundo escuro, claro e roxo: o brilho da pose 5 sumiu.
  Sobra só uma borda clara bem fina no alto do capuz, que se vê de perto em
  fundo roxo. [observado]
- **Não chegou:** a versão para thumbnail (prompt 5).

## Ficha fixa

A mesma descrição entra em todos os prompts, para o avatar sair sempre igual.
Cores medidas na versão A2. A referência visual agora é a folha de 4 vistas
do ChatGPT (`oficial/folha-4-vistas.png`).

- **Nunca muda:** cabeça de cubo com rosto 2D simples (olhos pretos ovais,
  sobrancelhas grossas pretas, sorriso grande); pele morena clara (cerca de
  #DF9550); cabelo preto espetado (#181512); moletom verde-limão (cerca de
  #A5D22B) com punhos verde-escuros, bolso canguru e cordões pretos; o capuz de
  zumbi, com o olho grande de pálpebra caída, o olho menor coberto por um
  curativo bege em X, costuras, um remendo e dentes tortos em volta do rosto.
- **Personalidade:** extrovertido, jovem e bem-humorado (escolha do usuário).
- **Idade:** uns 11 anos [escolha minha, a partir de "jovem"].
- **Calça e tênis:** calça jogger cinza-escura e tênis brancos com cadarço
  branco e sola verde-limão [escolha minha; a referência só mostra da cintura
  para cima. O cadarço era verde-limão e passou a branco em 02/12/2026, para
  seguir as imagens do ChatGPT].
- **Pode mudar:** expressão, pose, objetos de cada história.
- **Nome:** Kromo (escolha do usuário em 02/12/2026).

Descrição em inglês, para usar no OpenArt:

```
Original Roblox-style blocky avatar boy, about 11 years old, outgoing and funny.
Cube-shaped head with a simple flat 2D cartoon face: black oval eyes, thick black
eyebrows, big friendly grin. Warm tan skin. Spiky messy black low-poly hair.
Bright lime-green hoodie with dark green cuffs, kangaroo pocket and black
drawstrings. The hood is always up and is a cute cartoon zombie head: one big
round eye on top with a heavy droopy eyelid and a pupil looking to the side, a
smaller eye covered by a beige X-shaped bandage, dark green stitch marks, a small
torn patch and crooked white teeth framing the face. Dark gray jogger pants,
white sneakers with white laces and lime-green soles. Faceted low-poly 3D render, soft
lighting, saturated colors. Kid-friendly, not scary.
```

O prompt em português, para o ChatGPT, está em
`producao/avatar/prompts-chatgpt.md`.

## O que falta para o avatar ficar pronto

| Passo | O que é | Quem faz | Situação |
|---|---|---|---|
| 1 | Escolher a versão e os ajustes | Usuário | Feito: versão A, com curativo |
| 2 | Nome, idade e personalidade | Usuário | Feito: o nome é Kromo (02/12/2026); personalidade definida; idade sugerida (11 anos) |
| 3 | Corpo inteiro: frente, três quartos, perfil e costas | Usuário, no ChatGPT | Feito em 02/12/2026 |
| 4 | 12 expressões | Usuário, no ChatGPT | Feito em 02/12/2026 |
| 5 | 10 poses | Usuário, no ChatGPT | Feito em 02/12/2026 |
| 6 | Versão para thumbnail | Usuário, no ChatGPT | Falta (o prompt 5 está pronto) |
| 7 | Conferir se o personagem ficou igual em todas as imagens e testar em cenas | Eu, com as imagens que o usuário mandar | Conferido em 02/12/2026; o teste numa cena de verdade fica para o B' |
| 8 | A voz do avatar: voz humana, expressiva e jovem (pedido do usuário em 03/12/2026) | Eu crio, o usuário escolhe | Feito: o usuário escolheu a voz 3 (Criada 3) na audição de 11 vozes, em 03/12/2026. Detalhes em `producao/voz.md` |
| 9 | B': 30 a 60 s com o avatar, a voz e a edição medida no C | Eu | Dois testes feitos em 03/12/2026, com voz provisória: 20 s (`producao/testes/2026-12-03-teste-20s/`) e o gancho do vídeo 01, 37 s (`producao/testes/2026-12-03-gancho/`) |
| 10 | Versão zumbi (no vídeo 01, o narrador vira zumbi) | Eu escrevo o prompt, o usuário gera no ChatGPT | Feito em 03/12/2026 (pedido 6 de `producao/avatar/prompts-chatgpt.md`): o corpo inteiro (`pose-zumbi-andando.png`) e 8 expressões em 2 folhas (`expressoes-zumbi-*.png`). Conferi: o mesmo Kromo, com a pele verde-acinzentada igual à dos alunos zumbis e fundo transparente. Já está no teste do gancho (`producao/testes/2026-12-03-gancho-chatgpt/`) |

As imagens dos passos 4 a 6 devem sair com fundo transparente, para o avatar
poder ser colocado em qualquer cenário. A folha de 4 vistas (passo 3) tem
fundo cinza, como o prompt pediu.

Preço por imagem no OpenArt (consultado em 02/12/2026): Seedream 5.5 em 1K, 9
créditos; GPT Image 2.5 Sunburst em 1K, 10 créditos; em 2K, 15 créditos. Com o
avatar feito no ChatGPT, essas imagens não gastam créditos do OpenArt.

## Custo de produção (importante para o plano)

- **Imagens:** um vídeo no ritmo do Custki tem cerca de 650 planos. Se cada plano
  fosse uma imagem nova de 10 créditos, seriam cerca de 6.500 créditos por
  vídeo. O saldo do OpenArt em 02/12/2026 é de 756 créditos (plano Starter).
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
