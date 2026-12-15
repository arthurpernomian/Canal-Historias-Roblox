# Receita 3D (Blocos em Cena): recriar o jeito do Ryex no Blender

Criada em 14/12/2026, a partir das medidas de `analises/06-ryex/LEIAME.md` (7 Shorts do
Ryex) e das do Custki (`analises/03-custki-shorts/`, `analises/01-custki-*/movimento/`).
**A identidade 3D continua parada** ("Para por enquanto", usuário, 10/12/2026). Esta receita
é para quando voltar, no computador do usuário com placa de vídeo. Tudo aqui é
**[proposta]**; os números de referência são [medido] ou [observado] na análise, e os
ajustes do Blender que ninguém testou ainda são [chute].

Regra de ouro [deduzido]: o que faz o Ryex parecer filme é, nesta ordem, **(1) a câmera
dirigida e rápida, (2) a luz quente de contraluz com névoa, vinheta e bloom, (3) o cabelo de
muitas mechas e (4) cenários cheios e com textura**. O corpo é um R6 simples: não gaste tempo
com dedos, cotovelos ou boca falando.

Escala: **1 unidade do Blender = 1 "stud" do Roblox**. O Kromo tem uns 6 de altura com o
capuz. Todas as distâncias abaixo usam essa escala.

## 1. Saída

| Item | Valor |
|---|---|
| Resolução | 1080 x 1920 (em pé), 100% |
| Quadros por segundo | **60** (o Ryex é 60 de verdade). Se o render passar de 1 s por quadro, 30 qps com borrão de movimento |
| Borrão de movimento | ligado, obturador 0,5 (180°) |
| Gestão de cor | **AgX**, look "Punchy" ou "Medium High Contrast"; exposição 0 a +0,3. Nada de "Standard" (estoura e achata) |
| Arquivo | PNG 16 bits por quadro (retoma se cair); junta no ffmpeg com `-c:v libx264 -crf 16 -pix_fmt yuv420p` |

## 2. Motor

**Eevee** (no Blender 4.2 a 4.x o nome interno é `BLENDER_EEVEE_NEXT`; no 5.x, `BLENDER_EEVEE`:
o script tenta os dois), na placa de vídeo do usuário:

- Amostras de render: 32 (teste) a 64 (final).
- Raytracing ligado (método "Screen-Trace"), resolução 1/2, "Fast GI" ligado.
- Sombras: ligadas, "resolution limit" 1 px, filtragem suave, luzes com raio > 0.
- Volumes (névoa): tile de 4 px, 64 amostras, distância final 150.
- Oclusão de ambiente: distância 1,5.

**Cycles** (só se o Eevee não der conta de algo, ou nesta nuvem sem placa): 64 amostras,
adaptativo, denoiser OpenImageDenoise, "light tree" ligado, GPU com OptiX/HIP. Na nuvem, de
CPU, 540 x 960 com 16 amostras levou 17,8 s por quadro [medido, 10/12]: só para provas.

Tempo esperado no computador do usuário [chute]: Eevee numa placa tipo RTX 4060, de 0,5 a
1,5 s por quadro em 1080 x 1920. Um Short de 150 s a 60 qps (9.000 quadros) = 1h15 a 3h45; a
30 qps, metade. Medir no 1º teste.

## 3. Luz

Três receitas (os 3 climas que mais aparecem no Ryex). Potências são ponto de partida
[chute]; ajuste pela exposição, não pelas luzes uma a uma.

**A. Externo, fim de tarde (o mais comum)**
- Sol (`SUN`): força 3 a 4, tamanho angular 2° a 3° (sombra suave), elevação de 15° a 25°,
  cor (1,0; 0,82; 0,60) (uns 3.800 K). Coloque o sol **atrás e de lado** do personagem (120° a
  160° da direção da câmera) em metade dos planos: contraluz, contorno brilhando no cabelo e
  nos ombros.
- Céu: "Sky Texture" (Nishita) com o mesmo sol, ou um HDRI de pôr do sol do Poly Haven;
  força 0,6 a 1,0 (é o preenchimento).
- Névoa: volume no mundo (Principled Volume), densidade 0,002 a 0,006, anisotropia 0,4
  (raios de sol); cor levemente quente. É o que dá profundidade ao fundo.

**B. Interior (escola, casa, corredor)**
- Luzes "práticas" (lâmpadas, luminárias, janelas): `POINT` ou `AREA` de 200 a 600 W, cor
  (1,0; 0,75; 0,45) (uns 2.700 K); o objeto da lâmpada com emissão de 5 a 20 (para o bloom).
- Teto: `AREA` de 100 a 300 W, grandes e suaves. Menos luz que no teste de 10/12 dá mais clima.
- Sol entrando por uma janela no fim do corredor (força 5 a 8) + a névoa = feixe de luz.
- Contraluz no personagem: `AREA` 2 x 2, de 300 a 1.000 W, 1 a 2 acima e atrás da cabeça.
- Deixe partes escuras: no Ryex, de 11% a 24% da tela fica quase preta [medido].

**C. Noite**
- "Lua": `SUN` força 0,3 a 0,6, cor (0,45; 0,60; 1,0).
- Postes e janelas laranja (receita B) para contraste azul x laranja.

**Luz de rosto nos closes:** `AREA` 1 x 1, de 50 a 150 W, a 3 ou 4 de distância, 30° a 45°
de lado, só ligada nos planos de close.

**Cor por trecho da história** [observado no Ryex: cada trecho tem uma cor dominante]:
tensão e perigo → laranja-vermelho; terror e mistério → verde-azulado escuro; noite → azul;
alegria e vitória → dourado. Muda pela luz e pelo pós (parte 8), não pelos materiais.

## 4. Câmera

### Lente e posição

Câmera com `sensor_fit = 'VERTICAL'` e sensor de 36 mm (a lente vale para o lado comprido,
em pé).

| Plano | Parte do Short [observado no Ryex] | Lente | Altura da câmera | Enquadramento |
|---|---|---|---|---|
| Close (cabeça e ombros) | 23% | 28 a 35 mm | 3,8 a 4,6 (queixo), olhando 5° a 10° para cima | cabeça ocupa 30% a 50% da largura; olhos a 30% a 38% da altura |
| Médio (cintura ou corpo inteiro) | 42% | 24 a 28 mm | 2,5 a 3,5 (peito ou cintura) | cabeça entre 15% e 35% da altura |
| Aberto (lugar, multidão) | 16% | 18 a 22 mm | 1 a 2 (rente ao chão) ou 9 a 14 (de cima, 45° a 70° para baixo) | personagem pequeno, névoa no fundo |
| Detalhe (objeto, tela, placa) | 19% | 35 a 50 mm | a do objeto | objeto no meio |

- **Por cima do ombro** em toda conversa: o ombro e o cabelo de um personagem no primeiro
  plano (desfocado), o outro de frente a uns 4 a 6 de distância.
- **Nunca corte o topo do cabelo do Kromo** nos closes e médios (folga de pelo menos 3% da
  altura acima do cabelo). E deixe a faixa da legenda livre: o rosto entre 15% e 55% da
  altura (a legenda fica a 63%).
- **Foco:** profundidade de campo ligada, foco no objeto "cabeça" do personagem principal.
  Close: f/1,4 a f/2,8 (na escala de studs, o desfoque precisa de abertura grande); médio:
  f/4; aberto: desligada.

### Duração dos planos [medido no Ryex]

- **Plano mediano: 1,0 s** (60 quadros a 60 qps). Metade dos planos entre 0,7 e 1,5 s; 10%
  abaixo de 0,5 s; só 5% acima de 3 s (aberturas de lugar).
- **Uns 45 cortes por minuto** (o Ryex: 48, de 27 a 67 por vídeo; o Custki: 40).
- O corte cai no começo de uma palavra (a legenda troca junto).

### Movimento em todo plano [medido no Ryex]

Cada plano tem **um** movimento, escolhido desta lista (do mais comum para o menos):

| Movimento | Quanto | Como fazer |
|---|---|---|
| Dolly para dentro (aproxima) | a imagem cresce **20% por s** (de 10% a 40%); num plano de 1 s, o personagem fica 1,2 vez maior | anda a câmera para a frente (não mexa na lente: a paralaxe é o que dá o 3D) |
| Dolly para fora (afasta) | o mesmo, ao contrário (aproxima 55% das vezes, afasta 45%) | idem |
| Travelling de lado ou órbita | o fundo anda **22% da largura por s** (de 7% a 55%); órbita de 15° a 30° por s em volta do personagem | câmera presa a um "Empty" no personagem e girando o Empty |
| Grua (sobe ou desce) | 1 a 3 unidades por s, olhando para o personagem | |
| Acompanhar quem anda | câmera de costas na frente (ou atrás) do personagem, na mesma velocidade; o chão borra | a câmera é filha de um Empty que segue o personagem |
| Chicote (passagem rápida) | giro de 40° a 90° em 6 quadros (0,1 s), com borrão forte; de 5 a 13 por minuto | liga dois assuntos da mesma cena sem corte |

- **Curva do movimento** [medido, curvas mais parecidas]: linear em 35% dos planos, ease out
  em 12%, arranque tardio (parado e depois acelera) em 11%, ease in em 10%, passa e volta em
  10%, soco em 6%. Use "Linear" nas chaves do Blender para a maioria; "Ease Out" quando o
  plano termina num rosto.
- **Soco no corte:** o Ryex **não tem soco fixo** (mediana entre −0,6% e +0,5% em 4 dos 7 vídeos). Use
  um soco de 2% a 4% em 6 a 12 quadros (0,1 a 0,2 s) só nos cortes de susto ou de
  revelação, uns 30% dos cortes. O movimento de dentro do plano é o que dá ritmo.
- **Giro (roll):** 0° na maioria; nos planos de tensão, um giro de 1° a 5° por s.
- **Tremor de mão:** modificador "Noise" na rotação da câmera, força 0,3°, escala 30 quadros.
  Nos sustos, força 1,5° por 10 quadros.

## 5. Animação (em quadros a 60 qps; a 30 qps, divida por 2)

Meta [medido no Ryex]: **alguém se mexendo em pelo menos 50% dos planos** (o Ryex: 55%;
parados só 9%).

| Ação | Tempo | Como |
|---|---|---|
| Andar | ciclo de 40 quadros (0,67 s, 2 passos) | pernas e braços ±40° em oposição; o corpo sobe 0,05 duas vezes por ciclo; velocidade de 10 a 16 unidades por s (o Roblox anda a 16 studs por s) [chute pelo padrão do Roblox] |
| Correr | ciclo de 24 a 30 quadros | ±60°, tronco inclinado 10° para a frente |
| Parado (respirando) | ciclo de 150 quadros (2,5 s) | braços 10° a 15° para a frente e 5° a 10° abertos; o tronco sobe 0,02; a cabeça balança 1° a 2°. Ninguém fica duro |
| Troca de pose | 4 a 8 quadros, "Ease Out" | passa 5° do ponto em 2 quadros e volta; depois **segura** até o fim do plano |
| Virar a cabeça (olhar) | 4 a 8 quadros | 20° a 40° na direção de quem fala ou do perigo |
| Pegar, comer, apontar | 18 a 60 quadros | o objeto vai até a cabeça; o braço gira no ombro (sem cotovelo) |
| Pulo de susto | 12 a 18 quadros | sobe 0,4 a 0,8 e volta; braços abrem 30° |
| Cair | 10 a 14 quadros até o chão, 1 quique de 4 quadros | |

- **Sem squash e stretch** (o Ryex não usa: o corpo é de blocos rígidos).
- **Juntas só no ombro, no quadril e no pescoço** (R6). Sem cotovelo e sem joelho.

### Rosto e boca

- **Rosto 2D trocado como decalque**, na frente da cabeça, igual ao Roblox e ao Ryex.
- **De 8 a 10 rostos** do Kromo por Short (neutro, feliz de dentes, susto, chorando, bravo,
  triste, pensativo, apaixonado, cansado, convencido). Troca seca, no mesmo quadro, **só na
  batida de emoção** (a cada 1 a 3 planos).
- **A boca não sincroniza com a fala** (nem o Ryex nem o Custki fazem). Exceções: comer ou
  gritar: 3 ou 4 rostos alternando a cada 8 a 15 quadros.
- Piscar: o Ryex não pisca. Nosso extra [proposta]: nos closes de mais de 1,5 s, o rosto de
  olho fechado por 6 quadros, a cada 2 a 4 s.
- **Os rostos vêm do ChatGPT** (regra do canal: imagens pelo ChatGPT), em PNG com fundo
  transparente, 1024 x 1024, no traço das expressões oficiais
  (`producao/avatar/oficial/expressoes-*.png`). Nada de rosto desenhado por código.

## 6. O Kromo em blocos

Referência: `producao/avatar/oficial/folha-4-vistas.png`. Uns 11 anos, moletom verde-limão com
capuz de cabeça de zumbi (**sem dentes**, decisão do usuário de 10/12), curativo em X, jogger
cinza-escuro, tênis brancos de sola verde-limão.

| Peça | Medida (largura x profundidade x altura) | Detalhe que precisa ter |
|---|---|---|
| Tronco | 2,0 x 1,0 x 2,0 | bolso canguru (painel de 0,04 de relevo), cordões pretos com ponteira, barra |
| Braço (cada) | 1,0 x 1,0 x 2,0 | manga verde 1,4; punho verde-escuro 0,3; **mão: bloco de pele de 0,3, sem dedos** (igual ao R6 e à folha oficial), chanfro 0,08 |
| Perna (cada) | 1,0 x 1,0 x 2,0 | jogger 1,45 com elástico na barra; tênis 1,05 x 1,45 x 0,45 com sola verde-limão de 0,12 e cadarço |
| Cabeça | 1,35 x 1,3 x 1,25 | caixa de cantos bem redondos (chanfro 0,3 com 4 segmentos, sombreamento liso); o rosto é decalque |
| Capuz | casca de 1,9 x 1,9 x 1,8 por fora, espessura 0,08 | abertura oval na frente (1,25 x 1,15); olho de zumbi no alto (bola de 0,36 com pálpebra caída e pupila); 3 a 4 costuras em X verde-escuras; curativo em X; rasgo lateral verde-escuro. **Sem dentes.** Malha de 1.000 a 3.000 faces |
| Cabelo | sai pela abertura do capuz | **25 a 40 mechas curvas** em camadas (franja e pontas para fora, como na folha oficial): curvas Bezier com chanfro afinando na ponta, ou cones de 8 lados dobrados ("Simple Deform: Bend" de 30° a 60°) com subdivisão 1; comprimento 0,3 a 0,8; preto (#1c1a1a), aspereza 0,4 |

- **Materiais:** plástico fosco (aspereza 0,55 a 0,7; especular 0,4), sem brilho de verniz.
  Tecido: textura de tecido com "normal map" fraco (0,2 a 0,4) do Poly Haven ou ambientCG, e
  dobras pintadas na textura (como as roupas do Roblox).
- **Facetas:** o Kromo oficial é low-poly facetado; o Ryex é liso. [proposta] Blocos lisos com
  chanfro (como o Ryex) e o capuz com facetas pequenas (o capuz é a marca do Kromo).
  Perguntar ao usuário no 1º teste.
- **Proporção:** a cabeça com o capuz fica maior que a de um R6 comum (1,2): é de propósito,
  para o Kromo ser reconhecido.

## 7. Cenário

- **Cheio:** de 15 a 30 objetos por cenário (o Ryex usa mapas completos). Corredor da escola:
  armários com textura de metal e amassados, quadro de avisos, cartazes (do ChatGPT), lixeira,
  bebedouro, extintor, mochilas no chão, portas de sala abertas com luz saindo, janela grande
  no fim, e **3 a 8 alunos de fundo** (R6 simples, parados ou andando).
- **Texturas com relevo** em tudo (piso de ladrilho com reflexo, aspereza 0,2 a 0,35 com
  variação; parede pintada; madeira; pedra): Poly Haven ou ambientCG, 1k a 2k, com "normal"
  e "roughness". Nada de xadrez de cor lisa nem parede lisa.
- **Profundidade em 3 camadas:** algo desfocado na frente (porta, ombro, planta), o
  personagem, o fundo com névoa.
- **Peças prontas de uso livre:** Kenney, Quaternius, KayKit (CC0, blocos); Poly Haven
  (texturas, céus, modelos). Ver `docs/integracoes-3d.md`.
- **Texto no mundo** (telas, placas, contador, nome do personagem em cima da cabeça): imagem
  do ChatGPT ou texto da edição, colado num plano dentro da cena.

## 8. Pós (no compositor do Blender)

| Efeito | Ajuste [chute, para chegar ao medido] |
|---|---|
| Bloom | nó "Glare", tipo "Bloom", limiar 1,0, tamanho 8, mistura 0 |
| Vinheta | nó "Ellipse Mask" (0,9 x 0,9) → "Blur" (300 px) → "Mix" multiplicar, fator 0,35 a 0,5: os cantos com 50% a 85% do brilho do centro (o r3 do Ryex: 52%) |
| Cor | "Color Balance": sombras puxando ao verde-azulado, luzes ao laranja; "Hue/Saturation" saturação 1,15 a 1,25 |
| Alvo | brilho médio **0,35 a 0,6** e saturação **0,45 a 0,75** (o Ryex: 0,34 a 0,58 e 0,45 a 0,77; o Custki: 0,67 a 0,74 e 0,35 a 0,48) [medido] |
| Não usar | granulação, aberração cromática, distorção de lente |

Sobreposições de anime (linhas de velocidade, chuva, poeira) entram na edição, poucas vezes.

## 9. Legenda e som (na edição, fora do Blender)

- A legenda do canal continua a do Custki (minúsculas, Montserrat Black, palavras-chave em
  vermelho), decisão do usuário. Para teste A/B [proposta], a do Ryex: 1 a 3 palavras,
  MAIÚSCULAS, branca com contorno escuro fino e sombra, centro a 63% da altura, letras de
  2,5% da altura, entrada com borrão de lado de 4 a 8 quadros (a 60 qps).
- Volume: o Ryex fica em −11,1 a −11,7 LUFS [medido]; o canal hoje usa −14 (Custki). Fica
  −14 até o usuário decidir.

## 10. Alvos para conferir um vídeo 3D [proposta: `cerebro/modelo/alvos-3d.json` quando voltar]

O `alvos-short.json` de hoje reprova o jeito do Ryex (pede soco de 2 a 4% em 70% dos planos,
pan até 8% por s e brilho a partir de 0,52). Alvos propostos para o 3D:

| Medida | Faixa | De onde |
|---|---|---|
| Cortes por minuto | 40 a 55 | Ryex 48 (27 a 67); Custki 40 |
| Plano mediano | 0,8 a 1,3 s | Ryex 1,0 s |
| Planos com a câmera andando | 75% ou mais | Ryex 59% a 100% |
| Velocidade do zoom (dolly) | 10% a 40% por s | Ryex mediana 20% |
| Pan | 7% a 55% da largura por s | Ryex mediana 22% |
| Personagens mexendo boa parte do plano | 50% ou mais | Ryex 55% |
| Brilho / saturação | 0,35 a 0,6 / 0,45 a 0,75 | Ryex |

## 11. O que mudar no `cena_kromo_corredor.py` (teste de 10/12)

Arquivo: `producao/testes/2026-12-10-identidade-3d/cena_kromo_corredor.py`. Do mais longe para
o mais perto do Ryex:

1. **Câmera (`cameras()`)**: hoje são 4 planos de 2,5 s (75 quadros) com soco de 3,5% e deriva
   de 4% a 6% no plano inteiro. Trocar por planos de 0,7 a 1,5 s (mediana 1,0 s), cada um com
   um movimento da parte 4 (dolly de 20% por s, órbita, grua, acompanhar, chicote), curva
   linear ou ease out, soco só em 30% dos cortes. Para 10 s: uns 9 planos, não 4.
2. **Enquadramento da câmera 2** (corta o topo da cabeça): calcular o enquadramento pelo
   ponto mais alto do cabelo (z ≈ 6,4) com folga de 3%, e manter o rosto entre 15% e 55% da
   altura; câmera na altura do peito (2,5 a 3,5), não a 3,4 olhando 3,9 de lado com 22 mm.
3. **Luz (`corredor()` e `main()`)**: hoje é só o fundo cinza-azulado a 0,35 e 10 luzes de
   teto de 130 W, tudo igual. Pôr o sol entrando pela janela do fim do corredor (receita B),
   contraluz atrás do Kromo, menos luz no teto, névoa no mundo e partes escuras.
4. **Gestão de cor e pós (`main()`)**: trocar `view_transform = 'Standard'` por AgX "Punchy";
   ligar o compositor com bloom, vinheta e balanço de cor (parte 8).
5. **Motor (`main()`)**: opção `--motor eevee|cycles` (Eevee no computador do usuário), 1080 x
   1920, `fps = 60`, borrão de movimento ligado, profundidade de campo nas câmeras com foco na
   cabeça.
6. **Cabelo (`kromo()`)**: trocar os 6 cones de 5 lados + a caixa por 25 a 40 mechas curvas
   (parte 6), com sombreamento liso.
7. **Capuz (`kromo()`)**: `primitive_ico_sphere_add(subdivisions=2)` (320 faces, pontudo)
   vira uma malha de 1.000 a 3.000 faces (ico com subdivisão 3 ou esfera UV 32 x 16 +
   subdivisão 1), com o olho de pálpebra caída, costuras em X, curativo e rasgo; continua
   **sem dentes**.
8. **Sombreamento (`main()`)**: hoje `use_smooth = False` em tudo (deixa as peças duras).
   Liso nas peças com chanfro (cabeça, mãos, tênis, capuz se for liso); chanfro com 3 a 4
   segmentos.
9. **Cabeça**: de 1,7 x 1,6 x 1,6 para 1,35 x 1,25 x 1,3, de cantos bem redondos (chanfro
   0,3). As mãos **ficam sem dedos** (o Ryex e a folha oficial não têm); só arredondar.
10. **Rosto (`rosto()`)**: o desenho feito com o PIL sai; entram 8 a 10 PNGs de rosto do
    ChatGPT, trocados por `hide_render` na batida (a função `plano_rosto()` já serve).
11. **Cenário (`corredor()`)**: o xadrez lilás e as paredes amarelas lisas viram texturas com
    relevo (piso de ladrilho com reflexo, parede pintada, metal dos armários); mais 15 a 30
    objetos e 3 a 8 alunos de fundo; portas abertas com luz saindo.
12. **Animação (`animar()`)**: velocidade de 3,2 unidades por s para 10 a 16; ciclo do passo de
    0,62 s para 0,67 s (40 quadros a 60); braços parados 10° a 15° para a frente com
    respiração; troca de pose em 4 a 8 quadros e segura; virar a cabeça em 4 a 8 quadros.
    O que já está certo: juntas R6 (ombro, quadril, pescoço), rosto 2D que troca, o pulinho
    de susto.

**Feito em 15/12/2026 (itens 1 a 5, no PC do usuário):** ver `producao/testes/2026-12-10-identidade-3d/LEIAME.md`.
Aprendidos que corrigem esta receita [medido]: (a) só contraluz deixa o Kromo como silhueta preta: precisa de
um preenchimento suave na frente (AREA 4 x 4, ~260 W, a 6 de distância); (b) com a cabeça grande do Kromo, o
close com olhos a 34% e folga de 3% deixa o capuz em ~80% da largura, não 30% a 50%; (c) no Eevee de 5.3 na
RTX 5060 Ti, 32 amostras em 1080 x 1920 levam ~0,9 s por quadro (o chute da parte 2 estava certo); (d) o teto
do corredor (9) não deixa a câmera "de cima" passar de ~8,5.

Ordem sugerida para o próximo teste: itens 1 a 5 primeiro (câmera, luz e pós dão o maior
salto e são só código); depois 6, 7 e 9 (o Kromo); por último 10 e 11 (precisam de imagens
do ChatGPT e de texturas baixadas).
