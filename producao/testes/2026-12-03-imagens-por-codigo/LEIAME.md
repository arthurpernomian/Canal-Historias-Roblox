# Teste: imagens feitas por código (render 3D)

Pergunta do usuário em 03/12/2026, depois de receber os 15 prompts do gancho
para o ChatGPT: "Você consegue gerar essas imagens por código?". É só um
teste: nada daqui vai para um vídeo publicado.

**Descartado pelo usuário em 03/12/2026.** Fica aqui só como registro, para
nenhuma sessão propor o mesmo caminho de novo. O porquê está no fim, em "O que
o usuário decidiu".

## Os caminhos que existem

| Caminho | Como funciona | Situação em 03/12/2026 |
|---|---|---|
| API da OpenAI | o mesmo motor de imagem do ChatGPT, chamado por um script com os prompts e as imagens de referência | **bloqueado**: a conta da API está sem crédito ("You have no credits remaining", conferido em 03/12/2026). A conta tem os modelos de imagem `gpt-image-2`, `gpt-image-2.5` e `gpt-image-2.6`. A assinatura do ChatGPT não paga a API: o saldo é à parte [observado] |
| Render 3D por código | o personagem e o cenário montados peça por peça em three.js e fotografados pelo navegador desta máquina | **funciona**: é este teste [observado] |
| ElevenLabs | gera imagens | o usuário pediu para não usar [usuário] |
| OpenArt | gera imagens | o usuário pediu para evitar [usuário] |

Preço da API, por estimativas de terceiros (não conferidas na página oficial):
o `gpt-image-2` cobra por token, uns US$ 8 por milhão de tokens de imagem de
entrada e US$ 30 por milhão de saída; isso dá de poucos centavos de dólar a uns
20 centavos por imagem, conforme o tamanho e a qualidade. Com as imagens de
referência anexadas e algumas refeitas, uns US$ 5 dão para as 15 imagens do
gancho em qualidade alta [deduzido: conta feita com o número de tokens do
modelo anterior, `gpt-image-1`].

## O que foi feito

- **O Kromo em 3D** (`codigo/lib/kromo.js`), montado a partir da folha de 4
  vistas oficial: cabeça de bloco com o rosto 2D desenhado (o sorriso, os
  olhos e as sobrancelhas da folha), cabelo de pontas, o capuz de zumbi (o
  olho de pálpebra caída, o curativo em X, as costuras, o rasgo e os dentes
  tortos, nos ângulos medidos na folha), o moletom com bolso e cordões, a
  calça, os tênis de sola verde-limão. Tudo com as facetas "low-poly" das
  imagens oficiais. A câmera da folha (`codigo/folha.html`) é a mesma da
  folha oficial, para dar para sobrepor as duas e medir.
- **O Kromo zumbi** (`codigo/zumbi.html`): o mesmo modelo, com a pele
  #98BF8C, as pálpebras caídas, as olheiras, o sorriso bobo e os braços para a
  frente, com fundo transparente (o pedido 6a do ChatGPT).
- **A cena 1B** (`codigo/corredor.html`): o corredor vazio, com armários
  azuis, amarelos e vermelhos, portas laranja, quadros de aviso com papéis
  coloridos (sem texto), a faixa verde-limão, as luzes do teto, a janela com o
  céu da manhã no fim (o ponto de fuga no meio) e o piso de lajotas com reflexo
  de verdade. Com `?kromo=1`, o Kromo entra no corredor.

Para fazer tudo de novo (uns 10 s):
`bash producao/testes/2026-12-03-imagens-por-codigo/codigo/renderizar.sh PASTA_DE_TRABALHO`.
Ele baixa o three.js 0.170.0 do npm para a pasta de trabalho e põe as imagens
em `imagens/`.

## As medidas

| | Medida |
|---|---|
| Tempo de cada imagem | de 0,3 s (o Kromo zumbi) a 1,8 s (o corredor com o Kromo), em 4K, reduzida depois para 1920×1080 [medido] |
| Custo | nenhum: roda no navegador da máquina [observado] |
| Verde do moletom, de frente | #A4D01C no código, #A2CB1E na folha oficial [medido] |
| Pele do rosto | #D38536 no código, #EC9F55 na folha: mais escura, por causa da sombra da borda do capuz; a cor base foi clareada depois [medido] |
| Saturação das duas imagens do corredor | 0,45 (quartis 0,44 a 0,45), dentro da faixa do Custki (de 0,43 a 0,50); brilho 0,84 [medido com `ferramentas/medir_cores.py`] |
| Saturação das 8 imagens provisórias do teste do gancho, para comparar | 0,27 [medido] |
| Texto nas imagens | nenhum [observado] |

## O que o teste mostrou

1. **O cenário por código ficou no estilo e pronto para usar.** O corredor saiu
   colorido, limpo, sem texto, com o ponto de fuga no meio e a saturação do
   Custki. Mudar o ângulo, a hora do dia ou a cor dos armários é mudar um
   número. [observado]
2. **O Kromo por código é reconhecível, mas menos caprichado que o do
   ChatGPT.** As medidas e as cores batem com a folha oficial (comparação em
   `imagens/comparacao-oficial-em-cima-codigo-embaixo.jpg`), mas ele sai mais
   duro: o moletom e a calça têm menos dobras, o cabelo é mais ralo, e a luz é
   mais simples. Dá para chegar mais perto com mais trabalho no modelo.
   [observado]
3. **No 3D, o personagem sai igual em todas as imagens**, em qualquer ângulo e
   pose, e o fundo transparente sai de graça. Dá até para animar de verdade
   (andar, virar a cabeça, a boca mexendo com a narração), em vez de só
   aproximar a câmera [deduzido: não testado em vídeo].
4. **O que dá mais trabalho no 3D:** cada personagem novo (a aluna, a Duda, a
   diretora) e cada cenário novo precisa ser montado no código uma vez; depois
   ele serve para todos os vídeos. Uma multidão de zumbis é fácil (o mesmo
   corpo com cabelos e roupas sorteados); a vista em primeira pessoa da prova
   (1A) e a transformação da aluna dão mais trabalho. [deduzido]

## O que o usuário decidiu

**Descartado** [usuário, 03/12/2026]. O usuário viu o Kromo zumbi
(`imagens/recusada-pelo-usuario.png`, a mesma imagem de
`kromo-zumbi-corpo-inteiro.png`, do jeito que voltou pelo chat) e respondeu:
"Se gerar imagens por código ficar assim como resultado final, esqueça e
descarte a ideia".

O resultado final ficaria perto daquele. Com mais trabalho no modelo, o Kromo
melhoraria um pouco, mas continuaria duro e abaixo do ChatGPT [deduzido]. Por
isso a ideia saiu inteira: nenhuma imagem do canal sai por código, nem os
cenários [minha leitura do pedido].

O que sobra: o usuário gera as imagens no ChatGPT, com os prompts de
`roteiros/01-zero-vira-zumbi/imagens.md`, ou eu gero pela API da OpenAI, se o
usuário puser saldo.

O usuário escolheu o ChatGPT: "Vou gerar pelo chat gpt" [usuário, 03/12/2026].
