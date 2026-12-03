# O gancho do vídeo 01 com as imagens do ChatGPT (B')

O usuário gerou no ChatGPT as imagens do gancho, com os prompts de
`roteiros/01-zero-vira-zumbi/imagens.md` e do pedido 6 do avatar, e mandou
duas levas no chat em 03/12/2026. A primeira tinha 14 imagens. A segunda veio
num zip com 12: a cena 1A, que faltava, as cenas 3 e 7 refeitas e a cena 5 com
balões no lugar da faixa. Este teste põe essas imagens no gancho, com a câmera
aprovada. Depois, a pedido do usuário ("O som do zero saiu cortado, arrume" e
"Deixe o narrador mais expressivo"), o gancho ganhou a narração nova do teste
`../2026-12-03-narrador-expressivo/`. É só um teste: nunca publicar.

- **Vídeo:** `gancho-chatgpt.mp4` (42,7 s, 1920×1080, 30 quadros por segundo),
  montado de novo com a segunda leva e com a narração nova.
- **Trecho:** as 17 linhas do bloco "0:00 · Gancho do futuro"
  (`roteiros/01-zero-vira-zumbi/roteiro.md`), de "Nesta cidade, quem tira
  zero" até "eu preciso voltar pra segunda-feira".
- **Voz:** a voz 3, na versão C do teste do narrador
  (`../2026-12-03-narrador-expressivo/t3-v2-contador/`, modelo
  eleven_multilingual_v2), preparada a 7 sílabas por segundo e com o volume
  parelho. Os créditos foram gastos naquele teste (344). As duas primeiras
  montagens usaram a narração do teste de movimento
  (`../2026-12-03-movimento/narracao/`).
- **Música:** as mesmas do teste de movimento, provisórias (Kevin MacLeod,
  incompetech.com, licença CC BY 4.0).
- **Câmera:** a receita aprovada em 03/12/2026 ("Dá ritmo"): aproxima 2% e anda
  0,6% da largura por segundo, com um soco de 2,5% em todo corte.

## O que tem nesta pasta

- `montagem.json`: o plano da montagem, corte por corte.
- `cores.txt` e `movimento/`: as medidas do vídeo, feitas com o
  `medir_cores.py` e o `medir_movimento.py`.
- Para montar de novo:
  `python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-gancho-chatgpt`.
  As imagens vêm de `roteiros/01-zero-vira-zumbi/imagens/`. O script recorta
  sozinho as peças das folhas do Kromo (`producao/avatar/oficial/`) e da
  folha da aluna (`"folhas"` no json). As músicas são baixadas sozinhas e não
  ficam no repositório.

## A primeira leva: 14 imagens, conferidas

Conferi cada imagem com o prompt dela e com as regras do cérebro
(`cerebro/regras.md`): nada de texto; cores vivas, com saturação média de 0,40
ou mais, medida como no `medir_cores.py`; os personagens como a história
manda; nas folhas, o fundo transparente. Nenhuma imagem tem texto.
[observado e medido em 03/12/2026]

| Imagem | Arquivo | Saturação | Conferência |
|---|---|---|---|
| Cena 1B, o corredor vazio | `cena-1b.png` | 0,42 | ok: vazio, com o ponto de fuga no meio |
| Folha da aluna | `folha-aluna.png` | — | ok: os 4 desenhos, os 3 primeiros na mesma pose, com fundo transparente; viram 4 peças |
| Cena 4B, o refeitório | `cena-4b.png` | 0,35 | ok; cores fracas, reforçadas na edição (x1,30, fica em 0,41) |
| Cena 2, a quadra | `cena-02.png` | 0,36 | ok: a diretora no palco, o telão desligado, os zumbis e o meteoro no canto; cores x1,24 (0,42) |
| Cena 3, a diretora e o telão | trocada na segunda leva | 0,37 | a diretora saiu sem o coque e com os óculos nos olhos (problema 2, abaixo) |
| Cena 5, a faixa | guardada em `cena-05-faixa.png` | 0,46 | ok: o meio da faixa liso, sem nada escrito |
| Cena 6, a multidão | `cena-06.png` | 0,39 | ok: cabeças viradas para a câmera, algumas tortas; cores x1,08 (0,42) |
| Cena 7, o relógio | trocada na segunda leva | 0,45 | o relógio saiu certo, sem números; o zumbi atrasado estava com a cabeça virada toda para a câmera e parecia de frente (problema 3) |
| Cena 8, a Duda e o Kromo zumbi | `cena-08.png` | 0,46 | ok: a Duda como a história manda (óculos redondos, coque com lápis, caneta vermelha no bolso, cadernos coloridos) |
| Cena 9, a lembrança | `cena-09.png` | 0,51 | ok: o caderno sem número legível e o fio de baba |
| Cena 10, a rua | `cena-10.png` | 0,42 | ok: sem placas nem letreiros |
| Kromo zumbi andando | `producao/avatar/oficial/pose-zumbi-andando.png` | — | ok: o mesmo Kromo, com fundo transparente |
| 8 expressões do Kromo zumbi | `producao/avatar/oficial/expressoes-zumbi-*.png` (2 folhas) | — | ok: fundo transparente; viram 8 peças |

A pele dos zumbis saiu igual em todas as imagens: no Kromo, na aluna e na
multidão, um verde-sálvia um pouco mais amarelado que o #98BF8C dos prompts.
[observado]

## A segunda leva: o zip com 12 imagens, conferido

Oito das 12 são as mesmas imagens da primeira leva, com outro nome: conferi
pixel por pixel. A folha da aluna difere em no máximo 1 tom de cor (de 255),
o que não se vê. As outras 4 são novas, e nenhuma tem texto. A imagem que veio
solta no chat é a mesma da festa com balões. [observado e medido em
03/12/2026]

| Imagem | Arquivo | Saturação | Conferência |
|---|---|---|---|
| Cena 1A, a prova em primeira pessoa | `cena-1a.png` | 0,42 | ok: as mãos da aluna, com as mangas amarelas, seguram a prova; o quadrado da nota está vazio, e a folha só tem rabiscos, sem letras; a professora como a descrição manda (cabelo castanho curto, óculos vermelhos, blusa verde-água e caneta vermelha). Ela saiu nítida, e não desfocada; não atrapalha |
| Cena 3 refeita, a diretora e o telão | `cena-03.png` | 0,38 | ok: agora a diretora tem o coque alto, preso com contas douradas, e os óculos pequenos na ponta do nariz, como a história manda; o resto da imagem ficou igual; cores x1,15 (0,42) |
| Cena 5 nova, a festa | `cena-05.png` | 0,50 | balões presos na grade, a quadra vazia e a escola ao fundo, sem a faixa. O prompt pedia a faixa; os balões vieram no lugar dela (o nome do zip termina em "baloes"), e entraram no vídeo. O usuário confirmou: "Ficam os balões". A faixa da primeira leva ficou guardada em `cena-05-faixa.png` |
| Cena 7 refeita, o relógio | `cena-07.png` | 0,45 | ok: o zumbi do meio, de costas, com a cabeça virada só até a metade; o relógio no mesmo lugar, sem números |

### Os problemas da primeira leva, e como ficaram

1. **Faltava a cena 1A.** Chegou na segunda leva e entrou no plano 1.
   [resolvido]
2. **A diretora mudava de uma cena para a outra.** Na cena 3, de perto, ela
   estava sem o coque e com os óculos nos olhos. O usuário refez a cena 3, e
   agora ela está como a história manda. [resolvido]
3. **Cena 7: o zumbi atrasado parecia de frente.** Olhando de perto, ele já
   estava de costas, mas com a cabeça virada toda para a câmera; na primeira
   conferência, eu tinha lido como "de frente". O usuário refez a cena, e agora
   a cabeça está virada só até a metade. [resolvido]
4. **Cores um pouco fracas em 4 cenários** (4B, 2, 3 e 6, de 0,35 a 0,39; a
   cena 3 refeita está em 0,38). A edição reforça as cores de cada um até uns
   0,42, e não precisa refazer. [medido]
5. **Detalhe pequeno:** nas cenas 3 e 5 (nas duas versões da 5), aparece um
   prédio de tijolo vermelho atrás; nas outras, a escola é amarela e azul.
   Fica no fundo e quase não aparece no vídeo. Não precisa refazer.
   [observado]

## O que a montagem precisou [minha escolha]

- `ferramentas/avatar_pecas.py`: agora lê várias pastas e recorta também a
  folha da aluna e as 2 folhas do Kromo zumbi (12 peças novas).
- `ferramentas/montar_teste.py`:
  - `"folhas"`: as pastas de onde saem as peças dos outros personagens (aqui,
    a aluna);
  - `"limiar"` no telão: o telão da cena 3 é cinza 55, mais claro que o das
    imagens antigas, e a máscara do telão só pegava o que fosse mais escuro
    que 50; com 65, o gabarito e os números ficam só dentro da tela;
  - `"cor"`, `"contorno"` e `"sombra"` no título (usados na faixa da primeira
    leva, para o nome da festa parecer impresso nela);
  - a saturação de cada plano (`"saturacao"`), para os 4 cenários com as
    cores fracas.
- O relógio da cena 7: os ponteiros são desenhados por cima do relógio da
  própria imagem (o centro e o tamanho foram medidos nela) e correm das 9h às
  10h15.
- A aluna: enquanto corre do fundo do corredor até a câmera, tremendo, o
  desenho 1 se funde no 2 e o 2 no 3. No refeitório, o desenho 4 anda devagar
  até o brócolis. Uma pausa de 0,45 s antes da linha 3 dá tempo para a
  corrida.
- Com a segunda leva:
  - plano 1: a cena 1A. Na palavra "zero", a caneta escreve o zero vermelho no
    meio do quadrado (`"nota"`: x 0,634, y 0,526, tamanho 0,23, um pouco maior
    que o quadrado). A caneta leva 0,35 s para escrever o zero, e uma pausa de
    0,5 s antes da linha 2 deixa o zero pronto na tela por uns 0,3 s antes do
    corte. Sem a pausa, o corte vinha com o zero pela metade: foi o que
    aconteceu no vídeo da primeira leva (conferi os quadros), e um primeiro
    teste com 0,35 s deixava o zero inteiro só por 5 quadros;
  - cena 5: sem a faixa, o "FESTA DE SÁBADO" entra no meio da quadra, no
    amarelo de sempre, com contorno preto (o azul servia para parecer impresso
    na faixa); o X vermelho continua em "não tem";
  - cena 3: reforço de cor de x1,15 (era x1,21), porque a imagem refeita já
    veio um pouco mais viva;
  - cena 7: a câmera abre um pouco mais (zoom de 1,35 a 1,40, com o centro um
    pouco mais baixo), para o zumbi atrasado aparecer inteiro embaixo do
    relógio. Medi de novo: o relógio da imagem refeita ficou no mesmo lugar.
- Com a narração nova (versão C do teste do narrador):
  - **o "zero" cortado:** a pausa de 0,5 s depois do "zero" caía dentro do "o"
    de "zero", porque a voz antiga emendava "zero vira" sem silêncio, e cortava
    o som. A pausa saiu: a frase agora vem de um fôlego só. A caneta começa a
    escrever no "quem", termina 0,3 s antes do corte, e o "zero" falado cai com
    o zero pronto na tela. [conferido nos quadros] O diagnóstico inteiro está
    no LEIAME do teste do narrador, parte 1;
  - o `montar_teste.py` abre as pausas no ponto mais quieto entre as palavras,
    com entrada e saída suaves, e avisa quando não há silêncio;
  - a voz vai a 7 sílabas por segundo (`"silabas_por_segundo"`, no lugar das
    230 palavras por minuto) e passa por um compressor (`"compressor"`), como
    o Custki;
  - as pausas ficaram nas linhas 3, 11, 14, 15, 16 e 17, como antes.

## As medidas

Medido em 03/12/2026 com as ferramentas do método, do mesmo jeito que as
referências [medido]:

| Medida | Custki "Cidade" | v3 do teste de movimento (imagens antigas) | Primeira leva (sem a 1A) | Segunda leva | Narração nova (agora) |
|---|---|---|---|---|---|
| Palavras por minuto | 237 | 230 | 230 | 230 | 195 |
| Sílabas por segundo, sem as pausas | 7,0 | 8,4 | 8,4 | 8,4 | 7,0 |
| Cortes por minuto (planos da montagem) | de 25 a 34 | 27,9 | 27,9 (17 planos) | 27,9 (17 planos) | 23,9 (17 planos) |
| Tempo de cada plano | mediana de 2,3 s | — | de 0,5 a 4,5 s (mediana de 2,1 s) | de 0,5 a 4,4 s (mediana de 2,1 s) | de 0,7 a 5,0 s (mediana de 2,8 s) |
| Tempo com a câmera andando | 100% | 100% | 100% | 100% | 100% |
| Planos com soco de mais de 1% | 98% | 100% | 100% | 100% | 100% |
| Soco (mediana) | 3,0% | 2,9% | 2,9% | 2,9% | 2,9% |
| Deriva do zoom (mediana por segundo) | 2,19% | 1,94% | 1,94% | 1,94% | 1,93% |
| Deriva do pan (mediana por segundo) | 0,61% | 0,85% | 0,75% | 0,74% | 0,67% |
| Personagens parados | 51% | 29% | 35% | 35% | 33% |
| Troca seca de pose ou expressão | 11% | 35% | 24% | 24% | 33% |
| Se mexendo boa parte do plano | 17% | 18% | 24% | 24% | 17% |
| Pequenos movimentos | 21% | 18% | 18% | 18% | 17% |
| Saturação média | 0,43 | — | 0,44 (quartis 0,41 a 0,47) | 0,46 (quartis 0,43 a 0,49) | 0,47 (quartis 0,45 a 0,49) |
| Brilho médio | 0,64 | — | 0,58 | 0,61 | 0,59 |
| Volume da voz: quanto muda entre as palavras | 3,2 dB | 13,7 dB | 13,7 dB | 13,7 dB | 3,6 dB |
| Música abaixo da voz | cerca de 16 dB | — | 16,7 dB | 16,7 dB | 16,7 dB |
| Volume | −14,2 LUFS | — | −14,0 LUFS | −14,0 LUFS | −14,0 LUFS |

A medição conta mais planos que a montagem (22 na segunda leva, 36,1 cortes
por minuto; 20 com a narração nova, 28,1 por minuto), porque conta como corte o
tremor do "fui eu" e os quadros do rebobinar. As medidas da narração nova
estão em `cores.txt` e `movimento/`; as da segunda leva foram substituídas.

## O que o teste mostrou

1. **As imagens do ChatGPT estão no estilo.** As 11 cenas do gancho têm, em
   média, saturação de 0,42, com 4 abaixo de 0,40. Com o reforço na edição, o
   vídeo mediu 0,46: um pouco acima do Custki "Cidade" (0,43), dentro do que
   as 5 referências têm (de 0,31 a 0,73) e acima do mínimo do cérebro (0,40).
   O primeiro teste do gancho, com as imagens do OpenArt, tinha medido 0,27.
   [medido]
2. **A câmera ficou igual à da v3**, que o usuário aprovou: soco de 2,9% e
   deriva de 1,94% por segundo; o pan anda 0,74% por segundo (o Custki,
   0,61%). [medido]
3. **O começo agora é o que o usuário pediu.** No plano 1, em 1,4 s, aparecem
   a prova vista pelos olhos da aluna, o zero sendo escrito no quadrado e a
   professora séria; logo depois do zero, a aluna sai correndo e vira zumbi
   ("Logo ela sai correndo desesperada, gritando e vai se transformando em
   zumbi"). Ainda faltam o som do grito e o da caneta. [observado]
4. **O personagem recortado por cima do cenário vazio funcionou.** Com 2
   imagens (o corredor e a folha da aluna), a aluna corre até a câmera e vira
   zumbi no caminho; com mais uma (o refeitório), anda até o brócolis.
   [observado] Isso reforça a proposta de usar menos imagens por vídeo
   (`DECISOES.md`, parte 9). [deduzido]
5. **Personagens:** "parados" ficou em 35% e "troca seca" em 24% (o Custki
   tem 51% e 11%), iguais aos da primeira leva. "Se mexendo" ficou em 24% (o
   Custki tem 17%), por causa da corrida e da caminhada da aluna. [medido; a
   causa é dedução] Com a narração nova, os planos ficaram mais longos e as
   contas mudaram um pouco (33%, 33% e 17%), sem nenhuma imagem nova.
   [medido]
6. **Com a narração nova, o "zero" saiu inteiro**, e a voz ficou com a
   velocidade e o volume do Custki (7 sílabas por segundo; 3,6 dB entre as
   palavras). [medido] Mas o gancho cresceu de 36,6 s para 42,7 s, e os cortes
   caíram para 23,9 por minuto, um pouco abaixo do Custki (de 25 a 34). Para
   voltar ao ritmo dele: menos palavras, palavras mais curtas ou menos pausas
   na narração, ou cortar ao meio os planos mais longos (o 12, o 14 e o 17
   passam de 4 s). [medido; o que fazer é proposta]

## O que falta

- Os efeitos sonoros do grito da aluna e da caneta riscando o zero. O
  `montar_teste.py` avisa: "efeito sem som pronto". Dependem de onde vêm os
  efeitos (`producao/som.md`).
- A versão da narração que fica (a C está no vídeo; as outras estão no teste
  do narrador) e o tamanho do gancho (42,7 s agora).
- O que o usuário achou do vídeo com a narração nova.

## O que o usuário achou

Depois do primeiro relatório, o usuário mandou a segunda leva: a cena 1A, as
cenas 3 e 7 refeitas como eu tinha proposto e a cena 5 com balões, sem escrever
nada.

Depois da segunda montagem (03/12/2026), mandou uma gravação da própria voz e
escreveu: "O som do zero saiu cortado, arrume", "Deixe o narrador mais
expressivo. Coloquei um áudio meu com a expressividade que gosto", "Ficam os
balões" e "Quero fazer a narração desse vídeo também". O zero foi consertado e
a narração trocada nesta terceira montagem; o guia para ele narrar está em
`producao/voz/guia-de-narracao.md`. Sobre o vídeo novo: esperando a
resposta.
