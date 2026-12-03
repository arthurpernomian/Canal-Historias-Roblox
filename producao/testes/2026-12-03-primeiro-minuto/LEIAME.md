# O primeiro minuto do vídeo 01 (B')

O usuário pediu "Crie o primeiro minuto de vídeo para eu ver" e escolheu a voz E
("Opção E"), em 03/12/2026. Este teste junta o gancho inteiro com as 4
primeiras linhas do bloco seguinte, até a primeira piada sobre a cidade. É só
um teste: nunca publicar.

- **Vídeo:** `primeiro-minuto.mp4` (62,6 s, 1920×1080, 30 quadros por
  segundo).
- **Trecho:** as 17 linhas do bloco "0:00 · Gancho do futuro" e as 4 primeiras
  do bloco "0:35 · O mundo em piadas" (`roteiros/01-zero-vira-zumbi/roteiro.md`),
  de "Nesta cidade, quem tira zero vira zumbi" até "As mães vão buscar os
  filhos com um saco de brócolis, por via das dúvidas".
- **Voz:** a voz 3, na versão E da voz tratada, a que o usuário escolheu: sem
  compressor, na velocidade em que a voz veio, com o começo dos períodos mais
  alto e 0,35 s de pausa entre eles (`../2026-12-03-voz-tratada/`). O gancho é
  a mesma gravação de antes (a C do teste do narrador expressivo); as 4 linhas
  novas são uma gravação nova, em `narracao-mundo/`.
- **Música:** as mesmas do gancho, provisórias (Kevin MacLeod,
  incompetech.com, licença CC BY 4.0). A da cidade continua depois do
  rebobinar.
- **Câmera:** a receita aprovada em 03/12/2026 ("Dá ritmo"): aproxima 2% e anda
  0,6% da largura por segundo, com um soco de 2,5% em todo corte.

## O que tem nesta pasta

- `montagem.json`: o plano da montagem, corte por corte. Os dois blocos do
  roteiro entram pelo `"trechos"`, e as duas gravações, pelas listas `"audio"`
  e `"alinhamento"` do `"narracao"`.
- `narracao-mundo/`: a gravação das 4 linhas novas (`pedido.json`,
  `narracao-bruta.mp3` e `alinhamento.json`).
- `medidas/`: a voz do minuto medida com o `medir_voz.py`, inteira
  (`voz-do-minuto.txt`) e só a parte nova (`voz-trecho-novo.txt`), com o tempo
  de cada palavra (`voz-do-minuto.json`).
- `cores.txt` e `movimento/`: as medidas do vídeo, feitas com o
  `medir_cores.py` e o `medir_movimento.py`.
- Para montar de novo:
  `python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-primeiro-minuto`.
  As imagens vêm de `roteiros/01-zero-vira-zumbi/imagens/` e as peças do
  Kromo, de `producao/avatar/oficial/`; as músicas são baixadas sozinhas e
  não ficam no repositório.

## A gravação nova

As 4 linhas foram gravadas com a voz 3 e os mesmos ajustes do gancho
(eleven_multilingual_v2, estabilidade 0,35, semelhança 0,8, estilo 0,45,
semente 11). Para a voz continuar do mesmo jeito, o pedido levou junto a
última linha do gancho, como texto de antes, e a linha seguinte do roteiro,
como texto de depois. A voz usa esses textos para acertar a entonação, mas
não os lê, e eles não são cobrados. [observado]

- **Custo:** 83 créditos da ElevenLabs (189 caracteres, a 0,44 crédito por
  caractere). [conferido no histórico da conta]
- **O texto:** igual ao do roteiro, com BOLETIM, PERIGOSO e BRÓCOLIS em
  maiúsculas, para a voz destacar, e reticências depois de "brócolis", para a
  voz parar antes da piada.
- **A emenda:** entre as duas gravações, 0,5 s de silêncio, e depois o
  tratamento da E passa pelo minuto inteiro. A parte nova fala na mesma
  velocidade do gancho (6,3 sílabas por segundo nas duas partes) e quase no
  mesmo tom (186 e 182 Hz); o volume entre as palavras varia 4,5 dB na parte
  nova e 2,9 dB no gancho, e 3,2 dB no minuto inteiro, como no Custki.
  [medido]
- **Para ouvir com atenção:** a gravação nova veio com o começo dos períodos
  mais alto que o gancho. Depois do tratamento, as 2 primeiras palavras de
  cada período ficam 4,4 semitons acima do período (no gancho, 2,6), e o tom
  pula 12,4 semitons do fim de um período para o começo do seguinte (no
  gancho, 9,1). Se soar exagerado, dá para baixar só nessa parte, sem gastar
  créditos. [medido]

## As imagens que ainda faltam (provisórias)

As 4 linhas novas pedem 3 imagens que ainda não existem. Os prompts estão em
`roteiros/01-zero-vira-zumbi/imagens.md` (cenas 11, 12 e 13), para o usuário
gerar no ChatGPT. Enquanto isso, entram imagens do gancho, e cada plano
provisório tem uma nota `"provisorio"` no `montagem.json`:

| Plano | Linha | A imagem certa | O que está no lugar |
|---|---|---|---|
| 18 | Primeiro, deixa eu te explicar como funciona a minha cidade. | cena 11: a cidade vista de cima, com o meteoro na quadra | o Kromo apontando para quem assiste, na rua da cena 10 |
| 19 | Aqui, dia de boletim é o dia mais perigoso do ano. | cena 12: a escola debaixo de uma nuvem preta, soltando um raio, com sol em volta | o Kromo assustado, na rua da cena 10 escurecida e desfocada |
| 20 | As mães vão buscar os filhos com um saco de brócolis... | cena 13: a fila de mães no portão, cada uma com um saco de brócolis | o prato de brócolis do refeitório (cena 4B) |
| 21 | por via das dúvidas. | cena 13 de perto: a mãe desconfiada, apertando o saco | o Kromo piscando para quem assiste, no refeitório desfocado |

**Quando as imagens chegarem:** salvar como `cena-11.png`, `cena-12.png` e
`cena-13.png` em `roteiros/01-zero-vira-zumbi/imagens/`; no `montagem.json`,
trocar o `"fundo"` dos planos 18 a 21 (o 21 usa a cena 13 com zoom na mãe da
frente, no terço da direita); tirar o Kromo dos planos 18, 20 e 21, se a cena
já contar a piada sozinha; e montar de novo. O clarão do relâmpago e o
trovão do plano 19 ficam como estão.

## O trovão e o relâmpago

A coluna Som pede um trovão na linha "o dia mais perigoso do ano". Ele é feito
pelo `montar_teste.py` (nenhum som tirado de outro lugar): três estalos
seguidos, um baque grave e um ronco que rola por 2,4 s e passa por baixo da
linha seguinte.

- **Onde ele cai** [minha escolha, a partir das medidas]: na pausa logo depois
  de "do ano.", que ficou com 0,7 s. Nas duas primeiras montagens, ele caía em
  cima da fala: primeiro em "perigoso", a palavra-chave; depois em "do", que o
  estalo cobria (+18,5 dB na faixa da fala, de 1 a 4 kHz). [medido]
- **Agora:** nenhuma palavra fica coberta. Na faixa da fala, as palavras de
  "mais" até "filhos" mudam 0,5 dB ou menos com o trovão, bem menos que a
  diferença normal de uma palavra para outra (3,3 dB). O estalo fica 5,1 dB
  abaixo das palavras mais fortes da voz, para assustar de brincadeira, como
  manda a regra ("sem susto que deixe medo de verdade"). O ronco aparece bem
  na pausa: na faixa grave (de 100 a 400 Hz), fica 13 dB acima da música das
  outras pausas. [medido no som do vídeo]
- **O relâmpago:** junto com o estalo, a imagem clareia duas vezes, cada vez
  por 2 quadros (56,23 e 56,37 s), e o Kromo pula de susto. A legenda continua
  legível nos clarões. São 2 clarões, dentro do limite de 3 por segundo das
  regras contra crises de quem tem sensibilidade à luz. [observado nos
  quadros]
- **Na montagem:** `"efeitos_em"` e `"quando"` aceitam agora `"no_fim": true`,
  que põe o efeito, a camada ou a ação no fim da palavra, e não no começo
  (`ferramentas/montar_teste.py`, com teste em `test_montar_teste.py`).

## As pausas novas [minha escolha]

- **1,0 s antes de "Primeiro, deixa eu te explicar":** é a virada do gancho
  para a história. Dá tempo de ler o título SEGUNDA-FEIRA, que fica uns 0,9 s
  na tela; com 0,8 s, ficava só 0,7.
- **0,7 s depois de "do ano.":** a pausa do trovão.
- **0,45 s depois de "brócolis":** a parada antes da piada, "por via das
  dúvidas".

## As medidas

Medido em 03/12/2026 com as ferramentas do método, do mesmo jeito que as
referências [medido]:

| Medida | Custki "Cidade" | Regra do canal | O primeiro minuto |
|---|---|---|---|
| Palavras por minuto | 237 | umas 165 (a voz E) | 167 |
| Sílabas por segundo, sem as pausas | 7,0 | uns 6,3 | 6,3 |
| Cortes por minuto (planos da montagem) | de 25 a 34 | de 25 a 34 | **20** (21 planos) |
| Tempo de cada plano | mediana de 2,3 s | — | de 0,9 a 6,0 s (mediana de 3,1 s) |
| Soco no corte (mediana) | 3,0% | 3% | 2,9% |
| Deriva do zoom (mediana por segundo) | 2,19% | 2% | 1,92% |
| Deriva do pan (mediana por segundo) | 0,61% | 0,6% | 0,74% |
| Tempo com a câmera andando | 100% | sempre | 99% |
| Saturação média | 0,43 | 0,40 ou mais | 0,47 (quartis 0,45 a 0,49) |
| Brilho médio | 0,64 | — | 0,61 |
| Volume da voz: quanto muda entre as palavras | 3,2 dB | parelho | 3,2 dB |
| Música abaixo da voz | cerca de 16 dB | uns 15 dB | 16,1 dB |
| Volume | −14,2 LUFS | — | −14,0 LUFS |

O gancho sozinho, com a voz E, também tinha 20 cortes por minuto
(`../2026-12-03-voz-tratada/LEIAME.md`). A medição do movimento conta 28
planos aqui (26,9 cortes por minuto), porque conta como corte o tremor do "fui
eu", 3 quadros do rebobinar e o começo e o fim de cada clarão do relâmpago, e
junta o corte do rebobinar com o plano de antes. Os cortes de verdade são os
21 planos da montagem.

## O que o teste mostrou

1. **As duas gravações emendam sem se notar nos números:** a mesma velocidade
   e o mesmo tom. Falta o ouvido do usuário para o começo dos períodos, mais
   alto na parte nova (acima). [medido]
2. **Um efeito forte vai na pausa, e não em cima da fala.** Foi a terceira
   montagem do trovão: nas duas primeiras, o estalo cobria as palavras. A
   regra entrou na biblioteca (`cerebro/biblioteca/movimento.md`, parte 5) e em
   `producao/som.md`. [medido]
3. **O minuto tem menos cortes que a regra pede: 20 por minuto, e a regra
   pede de 25 a 34.** A voz E fala mais devagar e para entre os períodos, e
   as linhas ficaram longas: 6 delas passam de 4 s (as linhas 6, 7, 11, 12, 14
   e 17; a 12 tem 6 s). Como cada linha do roteiro vira um plano, sobra pouco
   corte. Proposta: essas 6 linhas viram dois cortes cada, meia frase em cada
   um, com outro enquadramento da mesma imagem ou outra expressão do Kromo. Dá
   27 planos, uns 26 cortes por minuto, sem imagem nova. Espera o usuário.
   [proposta]
4. **O gancho continua longo:** ocupa os primeiros 49,8 s do minuto (o do
   Custki tem uns 30). A proposta de antes continua de pé: tirar as linhas 8 e
   11 e encurtar algumas pausas de suspense (`../2026-12-03-gancho/LEIAME.md`).
   [medido]
5. **Ainda faltam dois sons:** o grito da aluna e a caneta riscando o zero. O
   `montar_teste.py` avisa a cada montagem. [observado]
6. **As cores e a câmera estão no padrão do canal:** saturação de 0,47, soco
   de 2,9% e deriva de 1,92% por segundo, como no gancho que o usuário viu.
   [medido]
