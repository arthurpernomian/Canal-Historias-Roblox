# Análise quadro a quadro do Ryex e do Custki (15/12/2026)

Pedido do usuário (15/12/2026): "Você vai analisar frame a frame os vídeos do Cutski e do Ryex. A extração do
vídeo frame a frame vai servir para preencher as informações da bíblia. Esses dados que você conseguir vão virar
uma nova identidade visual e de conteudo. Não substitua nenhuma informação." E: "Eu nao quero que voce copie para o
computador. Vai estourar meu armazenamento."

A Bíblia usada é a `cerebro/biblia/Biblia_de_Producao_Audiovisual.md` (edição 2.4, cópia fiel do arquivo do
usuário). A adaptação ao Kromo está em `cerebro/biblia/kromo-3d.md`.

Marcas: **[medido]** saiu de um número calculado em todos os quadros; **[observado]** eu vi nas folhas de quadros;
**[inferido]** é dedução a partir do medido ou do observado; **[indeterminado]** não dá para saber pelo vídeo.

## Como foi feito (sem copiar os vídeos para o PC)

- Os vídeos ficam no Google Drive (pasta `Canais/Histórias Roblox/Referências/`, que aparece no PC como a
  unidade G:). O ffmpeg lê o arquivo direto do G: e entrega os quadros, um por um, para o Python; **nenhum vídeo
  foi copiado** e nenhum quadro foi salvo em disco (só as folhas pequenas para eu olhar, no scratchpad).
- **Imagem** (`ferramentas/quadro_a_quadro.py`): todos os quadros, na taxa original (Ryex 60 qps, Custki 30 qps),
  reduzidos a 270 px de largura. Por quadro: corte (diferença de histograma), câmera (fluxo óptico com RANSAC:
  deslocamento, zoom e giro), tremor (o que sobra do fluxo depois de tirar a câmera), movimento em cena, luz e cor
  (média e por faixa: cima, meio e baixo), pixels escuros e estourados, vinheta, nitidez e área de legenda.
  Depois, `--planos` junta os quadros em planos (de um corte ao outro).
- **Áudio** (`ferramentas/audio_faixas.py`): separação em voz, bateria, baixo e resto (Demucs, na placa de vídeo),
  volume de cada faixa por quadro, eventos sonoros (ataques), andamento (BPM), transcrição com o tempo de cada
  palavra (faster-whisper) e volume final em LUFS. Os .wav temporários são apagados no fim de cada vídeo.
- **Resumo**: `ferramentas/resumo_referencias.py` gera o `RESUMO.md` e o `resumo.json` desta pasta.
- **Leitura visual**: folhas de quadros (`ferramentas/folha_quadros.py`, também lendo do Drive) com 12 quadros
  espalhados por vídeo, closes de corpo e rosto, e o início e o fim de planos para conferir a câmera.

| Arquivo | O quê |
|---|---|
| `ryex/rN-quadros.csv.gz`, `custki/cN-quadros.csv.gz` | Uma linha por quadro (31 medidas) |
| `ryex/rN-planos.csv`, `custki/cN-planos.csv` | Uma linha por plano |
| `*/xN-audio/` | `volume_por_quadro.csv`, `eventos.csv`, `batidas.csv`, `palavras.csv` (transcrição: só para medir ritmo, nunca para copiar), `resumo.json` |
| `ryex/nomes.txt`, `custki/nomes.txt` | Qual vídeo é cada rN e cN |
| `RESUMO.md`, `resumo.json` | A tabela com todos os vídeos |

## O que os números dizem [medido]

| | Custki (longos, c1 e c2) | Ryex (7 Shorts) |
|---|---|---|
| Formato | 16:9, 1920x1080, 30 qps, ~28 min | 9:16, 1080x1920, **60 qps**, 2,5 a 3 min |
| Cortes por minuto | 15,6 a 17,2 | 21 a 59 (mediana dos 7: ~36) |
| Duração do plano (mediana) | 2,2 a 2,8 s | 0,85 a 2,05 s (mediana ~1,4 s) |
| Planos com soco no corte | 31 a 93% (soco de 1,5 a 3%) | 42 a 88% (soco de 2 a 5,6%) |
| Câmera | quase só aproxima devagar (74 a 80% dos planos), 3,5 a 5,5% por s; sem panorâmica (0,5% por s) | **nunca parada** (0% dos planos); zoom aparente de 12 a 25% por s e panorâmica de 7 a 32% por s (câmera andando e personagem vindo para a câmera) |
| Tremor de mão (resíduo) | 0,16 (câmera de programa, lisa) | 0,7 a 1,8 (**10 vezes mais**: câmera de mão) |
| Movimento em cena | ~0 (personagens quase parados) | 0,03 a 0,13 (sempre algo se mexendo) |
| Luz (luma mediana) | 0,44 a 0,56: claro | 0,26 a 0,43: escuro e contrastado |
| Quadros escuros (luma < 0,2) | 3 a 4% | 10 a 39% |
| Saturação mediana | 0,40 a 0,47 | 0,47 a 0,84 |
| Legenda (área) | ~0,05% (pequena, uma palavra) | 1,0 a 1,5% (2 a 3 palavras, maiúsculas) |
| Narração | 203 a 232 palavras por minuto | **271 a 295 palavras por minuto** |
| Música e efeitos contra a voz | a faixa sem voz fica ~16 a 24 dB abaixo da voz | a faixa sem voz fica no nível da voz ou acima (−15 a −19 dB contra −20 a −22 dB) [inferido: a voz do Ryex é tratada e a música é alta; conferir no ouvido] |
| Eventos sonoros por minuto | 106 a 173 | 111 a 211 |
| Volume final | −14 a −15 LUFS | **−10,3 a −11,9 LUFS** (alto) |

O c3 do Custki é uma compilação de Shorts de 2 h; os números dele entram no `RESUMO.md` quando a medição acabar.

## A ficha dos 11 itens da Bíblia, por canal

| Item | Ryex | Custki |
|---|---|---|
| 1. Esqueleto | R6 clássico: 6 peças rígidas (cabeça, tronco, 2 braços, 2 pernas), cada membro gira só no ombro ou no quadril [observado] | Corpo de blocos com **mãos** (estilo R15 "Blocky"): braços e pernas com cotovelo e joelho discretos [observado] |
| 2. Rosto | Decalque do Roblox na frente da cabeça redonda: traço preto grosso, olhos grandes, muita expressão (susto, raiva, choro, risada exagerada); troca de rosto no corte [observado] | Rostos simples do Roblox (traço fino, olhos pequenos, sorriso) e alguns rostos desenhados com bochecha corada [observado] |
| 3. Modelo dos personagens | R6 de medida exata: tronco 2x2x1, braços e pernas 1x2x1, cabeça ~1,2; 5,2 studs de altura. Roupa = textura 2D com estampa, dobras e sombra pintadas (camisa xadrez, jaqueta); cabelo e chapéu = acessórios de malha, brilhantes. Protagonista recorrente: cabelo vermelho espetado, camiseta vermelha [observado] | Blocos lisos e limpos, roupas de cor chapada com poucos detalhes, cabelos grandes de malha [observado] |
| 4. Luz | Iluminação "Future" do Roblox: sol com sombra dura, névoa no fundo, brilho (bloom) nas luzes, muita cena de noite e de interior escuro; luz de cor (vermelho, verde, azul neon) em momentos de perigo [observado + medido: luma 0,26 a 0,43] | Luz clara e suave, sombras leves, quase sem cena escura [observado + medido: luma 0,44 a 0,56] |
| 5. Lente e acabamento | Fundo desfocado (profundidade de campo) nos closes, borrão de movimento, contraste alto, cor saturada, um pouco de nitidez extra [observado]; vinheta leve [medido] | Imagem limpa e nítida (nitidez 1.280 a 1.600, a mais alta) [medido], sem desfoque forte [observado] |
| 6. Câmera 3D | Câmera de mão dentro do mundo: anda, voa (drone sobre a cidade), sobe e desce; ângulos inclinados e de baixo; close de rosto que enche a tela [observado + medido] | Câmera de programa: plano parado ou aproximando devagar; ângulo na altura dos olhos [medido] |
| 7. Cenário | Mapas grandes e detalhados do Roblox (cidade medieval, deserto, ilha, cidade neon): o mundo é **muito maior que o personagem** (casas de 3 a 4 alturas de personagem) [observado] | Cidade de casinhas coloridas, interiores simples e claros; o personagem também pequeno nos planos abertos [observado] |
| 8. Áudio em faixas | Narração rápida em 1ª pessoa, quase sem pausa; música constante e alta; efeitos a cada ~0,4 s [medido] | Narração mais calma, música baixa (piano/melodia, loops de 2 min, ver `producao/som.md`), 2 a 3 efeitos por minuto marcados [medido] |
| 9. Tempo da animação | Gestos curtos e marcados (braço sobe, para, desce), corridas rápidas, reações no corte [observado] | Gestos poucos, personagens quase parados enquanto a câmera aproxima [medido: movimento ~0] |
| 10. Movimento de cada objeto | Personagem vindo para a câmera, objetos caindo, portas, carros; elementos 2D por cima (X vermelho grande, setas, números) [observado] | Pouco movimento; o efeito vem da câmera e da montagem [medido] |
| 11. Material | Plástico do Roblox com textura (tijolo, madeira, areia, metal), roupa com tecido pintado, cabelo brilhante [observado] | Plástico liso, cores chapadas, sem textura [observado] |

**Legenda.** Ryex: branca, maiúscula, fonte preta e grossa com contorno e sombra, 1 a 3 palavras, a ~62% da altura;
a palavra-chave muda de cor pelo sentido (vermelho = perigo, verde = estranho ou alien, amarelo = dinheiro e coisa
importante, ciano = número ou tecnologia); a palavra entra com desfoque; às vezes uma palavra forte aparece **grande**
acima da legenda [observado]. Custki: uma palavra por vez, minúscula, branca com contorno, palavra-chave em
vermelho [observado; é a legenda que o canal já usa].

## O que isso muda no 3D do Kromo [inferido]

1. **O boneco "muito grande"** do teste de 10/12: o Kromo tinha cabeça de 1,7 e capuz de 2,8 de largura num
   corredor de 8 x 9. No Ryex a cabeça tem ~0,6 da largura do tronco e o mundo é 3 a 4 vezes mais alto que o
   personagem. O teste novo usa o R6 de medida exata num mundo de escala Roblox (corredor de 16 x 13, porta de 8).
2. **"Não está no padrão exato do Roblox"**: no Ryex os personagens são R6 de verdade (blocos retos, roupa pintada,
   rosto em decalque, acessórios). O teste novo segue isso (`producao/testes/2026-12-15-kromo-r6/r6.py`).
3. **"Não consegui ouvir nada de áudio"**: o teste de 10/12 não tinha áudio. O novo tem a voz do S04, música e
   efeitos, no volume do Ryex (−12 LUFS).
