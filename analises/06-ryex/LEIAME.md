# Ryex: a análise para recriar o jeito dele em 3D (comparado com o Custki)

Pedido (14/12/2026): medir os Shorts do canal Ryex (referência visual e de identidade desde
10/12/2026) e comparar com o Custki, para recriar o jeito em animação 3D no Blender. Só
medidas e jeitos de fazer: nada de história, fala, personagem ou arte deles.

Legenda: **[medido]** saiu de uma ferramenta; **[observado]** visto nos quadros;
**[deduzido]** interpretação; **[chute]** palpite.

## Como foi feito

- Fonte: os 7 Shorts da pasta `ryex` do Drive (ID `1U9iXRGda_UQ8FF8kMApp7o5SboOIPNxW`),
  baixados com `ferramentas/drive.py` para o scratchpad (fora do git). Todos em inglês,
  1080 x 1920, 60 quadros por segundo, de 148 a 179 s (18,5 min no total) [medido].
- Custki para comparar: a coletânea de Shorts do Drive (pasta "Shorts - Nesta CIDADE"),
  recortada em pé (404 x 720, 30 qps), Shorts #23 e #53. Os números de corte e câmera dos 63
  Shorts do Custki **não foram refeitos**: vêm de `analises/03-custki-shorts/LEIAME.md`; os do
  longo, de `analises/01-custki-*/movimento/resumo.txt`.
- Ferramentas: `medir_movimento.py --vertical` nos 7 (cortes, câmera, personagens; os
  `resumo.txt` e `planos.csv` estão em `movimento/r1` a `movimento/r7`); um script de cor
  (brilho, saturação, contraste e cantos contra o centro, 1 quadro por segundo); `ebur128` do
  ffmpeg para o volume; diferença entre quadros seguidos (para ver se os 60 qps são de
  verdade); folhas de contato (1 quadro a cada 5 s) e tiras de quadros seguidos (1 a cada 3
  ou 4 quadros) de 8 trechos, olhadas uma a uma.
- r1 a r7 = os 7 arquivos na ordem da pasta do Drive (labirinto, deserto, barco, Júpiter,
  um bloco, "nunca saia", QI).

## 1. Ritmo da edição [medido]

| Medida | Ryex (7 Shorts) | Custki (63 Shorts) |
|---|---|---|
| Duração | 148 a 179 s (mediana 158 s) | 92 a 156 s (mediana 120 s) |
| Cortes por minuto (planos de 0,1 s ou mais) | **48** no total; de 27 (r2) a 67 (r7) por vídeo | 40 (31 a 52) |
| Plano mediano | **1,0 s** (25%: 0,7 s; 75%: 1,5 s; 90%: 2,2 s) | 1,4 s |
| Planos de menos de 0,5 s | 10% | poucos |
| Planos de mais de 3 s | 5% | poucos |
| Volume | −11,1 e −11,7 LUFS (r7 e r3) | −14 LUFS |
| Quadros por segundo | **60 de verdade**: em 119 pares de quadros seguidos do r3, nenhum igual; no r1, 6 de 119 (trechos a 30) | 30 |

- O detector de cortes contou mais (de 27 a 94 por minuto) porque **a câmera do Ryex anda
  tão rápido que às vezes parece corte**: grupos de 2 a 6 "planos" de menos de 0,1 s, de 5 a
  13 por minuto. Olhando quadro a quadro (r7, 9,0 a 9,2 s), são **chicotes de câmera**: um giro
  ou travelling de uns 0,1 s que passa pelo personagem e já chega no plano seguinte, sem
  corte. Por isso contei só os planos de 0,1 s ou mais. Os 48 por minuto ainda podem ter
  alguns chicotes no meio; o número real fica entre 40 e 48. [medido + observado]
- Nas tiras de quadros seguidos, os cortes caem no começo de uma palavra ou bloco de
  palavras da legenda (a legenda troca no mesmo quadro do corte, ou 1 a 4 quadros depois).
  [observado]

## 2. Câmera

### Números [medido, 897 planos]

| Medida | Ryex | Custki |
|---|---|---|
| Planos com a câmera andando | 59% a 100% por vídeo; quase todos com zoom e pan juntos (774 de 897) | 85% a 95% |
| Velocidade do "zoom" (a imagem cresce ou diminui) | **20% por s** (mediana; 25%: 9; 75%: 42) | 1,2% por s (Shorts); 2,2% (longo) |
| Velocidade do pan (o centro anda) | **22% da largura por s** (25%: 7; 75%: 55) | 1,6% da largura por s |
| Giro (câmera inclinando) | 1,8° por s (mediana; 75%: 5°) | quase zero |
| Aproxima ou afasta | aproxima em 462 planos, afasta em 386 | aproxima em 3.497, afasta em 388 |
| Soco no corte (zoom nos primeiros 0,2 s) | mediana de −5,6% a +3,6% por vídeo; só 26% a 80% dos planos com mais de 1% | 2,7% em 73% dos planos |
| Curva mais parecida | linear (313), ease out (110), arranque tardio (102), ease in (86), passa e volta (85), soco (55) | soco e ease out |

**Resumo:** o Custki **desliza** (câmera quase parada, soco pequeno em todo corte); o Ryex
**voa**: a câmera é dirigida dentro da cena 3D, com dolly, grua e órbita **10 vezes mais
rápidos**, e não tem soco fixo. O "zoom" medido é, na verdade, a câmera indo para a frente
(dolly), porque os objetos de perto crescem mais que o fundo (a paralaxe aparece nas tiras).
[medido + observado]

### Tipos de plano [observado, contados em 62 quadros do r3 e do r7]

| Plano | Parte |
|---|---|
| Close (cabeça e ombros) | 23% |
| Médio (cintura ou corpo inteiro, 1 ou 2 personagens) | 42% |
| Aberto (lugar inteiro, multidão, vista de cima) | 16% |
| Detalhe (objeto, tela com número, placa) | 19% |

- **Altura:** a maior parte é na altura do peito ou da cintura do personagem, olhando um
  pouco para cima; os closes de emoção vêm de baixo (a mesa ou o chão entra embaixo da tela).
  Planos de cima (plongée) para mostrar o lugar e para "caído no chão". [observado]
- **Por cima do ombro** em toda conversa: o ombro e o cabelo de um em primeiro plano, fora de
  foco, e o outro de frente. [observado]
- **Lente aparente:** grande-angular de perto. Braços e mãos em primeiro plano ficam enormes
  e deformados; o fundo fica pequeno. Equivale a uns 18 a 24 mm nos planos abertos e 24 a
  35 mm nos closes (sensor de 36 mm no lado comprido). [chute pela perspectiva]
- **Movimentos vistos nas tiras:** dolly para dentro do rosto (corpo inteiro → close em uns
  0,5 s, r7 a 10 s); travelling de costas na frente de quem anda (o personagem fica do mesmo
  tamanho e o chão passa borrado, r1 a 26 s); grua descendo de um prédio até o personagem
  (r5 a 40 s); órbita em volta de 2 personagens; chicote de 0,1 s entre dois assuntos.
  [observado]
- **Enquadramento em pé:** a cabeça fica entre 15% e 40% da altura; nos closes, a cabeça
  ocupa de 30% a 50% da largura. **Nunca corta o topo da cabeça** nos closes do protagonista
  (o cabelo pode encostar na borda). [observado]
- **Foco:** profundidade de campo rasa nos closes (fundo desfocado, primeiro plano desfocado
  no por cima do ombro); nos planos abertos, tudo em foco com névoa no fundo. **Borrão de
  movimento** nos movimentos rápidos (o chão borra, o personagem não). [observado]

## 3. Movimento dos personagens

### Números [medido, `medir_movimento.py`]

| Medida | Ryex | Custki |
|---|---|---|
| Personagens parados (planos de 0,5 s ou mais) | **9%** (2% a 14%) | 51% (longo); 52% quase parados (Shorts) |
| Troca seca de pose ou expressão | 7% (2% a 11%) | 11% |
| Mexendo boa parte do plano | **55%** (48% a 68%) | 17% |
| Pequenos movimentos | 29% | 21% |

O Ryex é **animação de verdade**: em mais da metade dos planos alguém anda, corre, pega,
come, aponta ou cai. O Custki é quase só pose parada com câmera deslizando.

### O que se vê quadro a quadro [observado]

- **Corpo R6 clássico do Roblox:** 6 blocos (cabeça, tronco, 2 braços, 2 pernas), juntas só
  no ombro, no quadril e no pescoço. **Sem cotovelo, sem joelho e sem dedos**: a mão é a
  ponta do bloco do braço, da cor da pele. Sem squash e stretch.
- **Andar:** o andar padrão do Roblox: braços e pernas balançam em oposição, uns 35° a 45°
  para cada lado, um ciclo (2 passos) em uns 0,6 a 0,7 s; o corpo quase não sobe e desce.
- **Parado:** os braços ficam um pouco para a frente e abertos (uns 10° a 20°), e o corpo
  respira de leve. Não fica duro como estátua.
- **Poses:** troca rápida (de 4 a 8 quadros a 60 qps) e segura a pose o resto do plano (os
  braços para cima segurando 2 bolas, r5 a 39 s; o guarda de braços para a frente, r7 a 44 s).
  Pegar, comer e apontar duram de 0,3 a 1 s, com o objeto indo até a cabeça.
- **Rosto:** desenho 2D na frente da cabeça (decalque), como no Roblox. Olhos grandes de anime
  (com brilho, óculos, olheiras), sobrancelhas fortes, bocas de linha, de dentes ou de "O".
  Lágrimas, suor e veias de raiva **desenhadas no próprio rosto**. Contei uns **8 a 10
  rostos diferentes do protagonista por Short** (neutro de pálpebra caída, triste, susto,
  chorando, sorriso de dentes, bravo, cansado, apaixonado...).
- **Boca:** **não mexe com a fala.** O rosto fica o mesmo no plano todo e troca só na
  emoção (a cada 1 a 3 planos). Exceção: ao comer, o rosto troca entre 3 ou 4 desenhos a
  cada 8 a 15 quadros (0,13 a 0,25 s) para fingir que mastiga.
- **Piscar:** não vi piscadas (o rosto é parado como no Roblox).
- **Olhar:** a cabeça gira para quem fala ou para o perigo (uns 20° a 40°), rápido (4 a 8
  quadros).

## 4. Estilo visual 3D [observado + medido]

- **Proporções (R6, em "studs" do Roblox):** cabeça uns 1,2 de largura x 1,2 de altura, de
  cantos bem arredondados (meio cilindro, meio caixa); tronco 2 x 2 x 1; braços e pernas
  1 x 2 x 1. Altura total uns 5,2 sem o cabelo. A cabeça é **menor** que a do nosso Kromo
  (o nosso é estilizado, de cabeça grande, pelas imagens oficiais).
- **Materiais:** plástico fosco e liso (blocos sem facetas), um brilho suave nas quinas
  (aspereza uns 0,5 a 0,7). **A roupa é textura pintada** no bloco (xadrez, jeans, colete,
  com dobras e sombras desenhadas), não é modelada.
- **Cabelo:** acessório 3D denso, **dezenas de mechas curvas** em camadas (30 a 60), pontas
  finas, um pouco brilhante, com sombra escura entre as mechas. É o detalhe mais rico do
  personagem e o que mais chama a atenção nos closes.
- **Iluminação:** sol baixo e quente (fim de tarde) em quase todo externo, muitas vezes atrás
  do personagem (contraluz, contorno iluminado). Sombras suaves. Interiores com luzes
  práticas quentes (lâmpadas, tochas) e o resto escuro. Noite: azul forte com luzes amarelas.
  **Cada trecho tem uma cor dominante** (r4 quase todo laranja-vermelho; o terror do r1 em
  verde-azulado escuro).
- **Cenários:** mapas completos do Roblox, cheios de objetos (cercas, barris, placas, lojas,
  árvores, multidões), texturas com relevo (pedra, ferrugem, madeira, areia, água com
  reflexo), **névoa no fundo** (profundidade) e céu com nuvens. Telas e placas com números
  dentro da cena (contador, "QI 62").
- **Pós:** brilho estourando nas luzes (bloom), vinheta forte em parte dos vídeos (no r3, os
  cantos têm 52% do brilho do centro; no r4, 62%), contraste alto, sem granulação, sem
  aberração cromática. Algumas sobreposições de anime: linhas de velocidade, chuva,
  partículas de poeira.

| Cor (1 quadro por s) | Ryex (mediana dos 7) | Custki (#23 e #53) |
|---|---|---|
| Brilho (0 a 1) | **0,34 a 0,58** (escuro, de cinema) | 0,67 a 0,74 (claro, pastel) |
| Saturação | **0,45 a 0,77** | 0,35 a 0,48 |
| Contraste (desvio do brilho) | 0,17 a 0,22 | 0,22 a 0,23 |
| Área quase preta (abaixo de 8%) | 11% a 24% | 2% a 3% |

- **Qualidade:** imagem limpa, sem ruído, sombras suaves e reflexos na água: parece render
  com iluminação global (Roblox Studio com luz "Future" e pós, ou Blender com avatares do
  Roblox). [chute; não dá para saber o programa]
- **Quadros por segundo:** 60 de verdade (ver a parte 1).

## 5. Legenda, texto, efeitos e som [observado]

- **Legenda:** 1 a 3 palavras por vez, **MAIÚSCULAS**, branca, letra bem grossa (tipo
  Montserrat ExtraBold), contorno escuro fino e sombra; centro a **62% a 64% da altura**;
  letras de uns 2,5% da altura da tela. Uma palavra-chave a cada poucas trocas em cor
  (vermelho, amarelo, verde, ciano). Entra com um borrão de lado de 4 a 8 quadros (0,07 a
  0,13 s). Troca a cada 0,25 a 0,55 s.
- **Texto no mundo:** nomes grandes coloridos em cima da cabeça na apresentação de um
  personagem; telas, placas e painéis com números que mudam; ícones de efeito (cifrão).
- **Fim:** botão de "inscreva-se" com uma mãozinha clicando, por cima da última cena (r2).
- **Som:** uma voz de narrador rápida, sem pausas, música por baixo e efeitos; volume alto
  (−11,1 a −11,7 LUFS, uns 2,5 dB acima do Custki). Não medi a música separada.

## 6. Ryex x Custki: o que muda e o que fica

| | Ryex | Custki | Nossa Blocos Vivos em pé |
|---|---|---|---|
| Imagem | 3D de verdade, animada, 60 qps | 3D de verdade, quase parado, 30 qps | imagens paradas do ChatGPT |
| Câmera | voa: 20%/s de dolly, 22%/s de pan, chicotes | desliza: soco 2,7% + 1,6%/s | pan 1 a 8%/s (`deriva_pan` 0,0055) |
| Plano mediano | 1,0 s | 1,4 s | regra de 1,1 a 1,7 s (`alvos-short.json`) |
| Personagens | 55% mexendo | 52% parados | parados |
| Luz e cor | escuro, saturado, quente, vinheta, bloom | claro, pastel, sem vinheta | — |
| Legenda | MAIÚSCULAS, 1 a 3 palavras, 63% da altura | minúsculas, 1 palavra, meio da tela | a do Custki |
| Igual nos dois | rosto 2D trocado só na emoção; boca não fala; corpo R6 sem dedos; narrador em 1ª pessoa rápido; regra absurda no começo | | |

**Para o 3D (Blocos em Cena)** [deduzido]: o que dá ao Ryex a cara de "filme" não é o
personagem (que é um R6 simples), e sim **(1) a câmera dirigida e rápida, (2) a luz quente
de contraluz com névoa, vinheta e bloom, (3) o cabelo de muitas mechas e (4) cenários cheios
e com textura**. A receita está em `cerebro/3d/receita-3d.md`.

**Cuidado:** um vídeo no jeito do Ryex **não passa** no `conferir_padrao.py` de hoje: o
`alvos-short.json` exige soco de 2 a 4% em 70% dos planos, deriva do pan até 8% por s e
brilho de 0,52 para cima. Se o 3D voltar, ele precisa de um `alvos-3d.json` próprio
(proposta na receita). [deduzido]

## Arquivos

| Arquivo | O quê |
|---|---|
| `movimento/r1` a `r7` | `resumo.txt` e `planos.csv` do `medir_movimento.py --vertical` (o `quadros.csv` ficou fora: grande) |
| Scratchpad da sessão de 14/12 (fora do git) | os vídeos, as folhas de contato e as tiras de quadros |
