# O gancho do vídeo 01 com as imagens do ChatGPT (B')

O usuário gerou no ChatGPT as imagens do gancho, com os prompts de
`roteiros/01-zero-vira-zumbi/imagens.md` e do pedido 6 do avatar, e mandou 14
imagens no chat em 03/12/2026. Este teste põe essas imagens no gancho, com a
câmera aprovada. É só um teste: nunca publicar.

- **Vídeo:** `gancho-chatgpt.mp4` (36,6 s, 1920×1080, 30 quadros por segundo).
- **Trecho:** as 17 linhas do bloco "0:00 · Gancho do futuro"
  (`roteiros/01-zero-vira-zumbi/roteiro.md`), de "Nesta cidade, quem tira
  zero" até "eu preciso voltar pra segunda-feira".
- **Voz:** a voz 3, com a mesma narração do teste de movimento
  (`../2026-12-03-movimento/narracao/`). Nenhum crédito da ElevenLabs foi
  gasto.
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

## As 14 imagens, conferidas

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
| Cena 3, a diretora e o telão | `cena-03.png` | 0,37 | a diretora saiu sem o coque e com os óculos nos olhos (problema 2, abaixo); cores x1,21 (0,42) |
| Cena 5, a faixa | `cena-05.png` | 0,46 | ok: o meio da faixa liso, sem nada escrito |
| Cena 6, a multidão | `cena-06.png` | 0,39 | ok: cabeças viradas para a câmera, algumas tortas; cores x1,08 (0,42) |
| Cena 7, o relógio | `cena-07.png` | 0,45 | o relógio saiu certo, sem números; o zumbi atrasado saiu de frente (problema 3) |
| Cena 8, a Duda e o Kromo zumbi | `cena-08.png` | 0,46 | ok: a Duda como a história manda (óculos redondos, coque com lápis, caneta vermelha no bolso, cadernos coloridos) |
| Cena 9, a lembrança | `cena-09.png` | 0,51 | ok: o caderno sem número legível e o fio de baba |
| Cena 10, a rua | `cena-10.png` | 0,42 | ok: sem placas nem letreiros |
| Kromo zumbi andando | `producao/avatar/oficial/pose-zumbi-andando.png` | — | ok: o mesmo Kromo, com fundo transparente |
| 8 expressões do Kromo zumbi | `producao/avatar/oficial/expressoes-zumbi-*.png` (2 folhas) | — | ok: fundo transparente; viram 8 peças |

A pele dos zumbis saiu igual em todas as imagens: no Kromo, na aluna e na
multidão, um verde-sálvia um pouco mais amarelado que o #98BF8C dos prompts.
[observado]

### Os problemas

1. **Falta a cena 1A**, a prova com zero vista pelos olhos da aluna. No vídeo,
   o plano 1 é provisório: o corredor desfocado, o zero vermelho escrito por
   cima e o aviso "FALTA A CENA 1A".
2. **A diretora mudou de uma cena para a outra.** A história aprovada diz
   coque alto e óculos na ponta do nariz. Nas cenas 2 e 6, de longe, ela tem o
   coque. Na 3, de perto, o cabelo grisalho é todo cacheado, sem coque, e os
   óculos vermelhos estão nos olhos. É a cena em que ela mais aparece (4 vezes
   no gancho). Proposta: refazer a cena 3, com o pedido "Refaça igual, mas com
   o cabelo grisalho preso num coque alto e óculos pequenos na ponta do
   nariz". A outra saída é aceitar o visual da cena 3 como o oficial da
   diretora. [proposta]
3. **Cena 7: o zumbi atrasado saiu de frente.** O prompt pedia, lá no fundo,
   um zumbi ainda de costas, com a cabeça virada só até a metade. Na imagem,
   ele está de frente, como os outros. No vídeo, a câmera fica perto do
   relógio e a cena funciona pelo relógio correndo, mas a piada do "só
   terminou de virar no recreio" ficaria mais clara com ele virando
   [deduzido]. Refazer é opcional: "Refaça igual, mas com o aluno zumbi do
   meio de costas para a câmera e a cabeça virada só até a metade".
4. **Quatro cenários saíram com as cores um pouco fracas** (4B, 2, 3 e 6, de
   0,35 a 0,39). A edição reforça as cores de cada um até uns 0,42, e não
   precisa refazer. [medido]
5. **Detalhe pequeno:** nas cenas 3 e 5, aparece um prédio de tijolo vermelho
   atrás; nas outras, a escola é amarela e azul. Fica no fundo e quase não
   aparece no vídeo. Não precisa refazer. [observado]

## O que a montagem precisou [minha escolha]

- `ferramentas/avatar_pecas.py`: agora lê várias pastas e recorta também a
  folha da aluna e as 2 folhas do Kromo zumbi (12 peças novas).
- `ferramentas/montar_teste.py`:
  - `"folhas"`: as pastas de onde saem as peças dos outros personagens (aqui,
    a aluna);
  - `"limiar"` no telão: o telão da cena 3 é cinza 55, mais claro que o das
    imagens antigas, e a máscara do telão só pegava o que fosse mais escuro
    que 50; com 65, o gabarito e os números ficam só dentro da tela;
  - `"cor"`, `"contorno"` e `"sombra"` no título: o "FESTA DE SÁBADO" entra
    azul, com contorno branco e sem a sombra preta, para parecer impresso na
    faixa, e não uma legenda;
  - a saturação de cada plano (`"saturacao"`), para os 4 cenários com as
    cores fracas.
- O relógio da cena 7: os ponteiros são desenhados por cima do relógio da
  própria imagem (o centro e o tamanho foram medidos nela) e correm das 9h às
  10h15.
- A aluna: enquanto corre do fundo do corredor até a câmera, tremendo, o
  desenho 1 se funde no 2 e o 2 no 3. No refeitório, o desenho 4 anda devagar
  até o brócolis. Uma pausa de 0,45 s antes da linha 3 dá tempo para a
  corrida.

## As medidas

Medido em 03/12/2026 com as ferramentas do método, do mesmo jeito que as
referências [medido]:

| Medida | Custki "Cidade" | v3 do teste de movimento (imagens antigas) | Este teste |
|---|---|---|---|
| Palavras por minuto | 237 | 230 | 230 |
| Cortes por minuto (planos da montagem) | de 25 a 34 | 27,9 | 27,9 (17 planos) |
| Tempo de cada plano | mediana de 2,3 s | — | de 0,5 a 4,5 s (mediana de 2,1 s) |
| Tempo com a câmera andando | 100% | 100% | 100% |
| Planos com soco de mais de 1% | 98% | 100% | 100% |
| Soco (mediana) | 3,0% | 2,9% | 2,9% |
| Deriva do zoom (mediana por segundo) | 2,19% | 1,94% | 1,94% |
| Deriva do pan (mediana por segundo) | 0,61% | 0,85% | 0,75% |
| Personagens parados | 51% | 29% | 35% |
| Troca seca de pose ou expressão | 11% | 35% | 24% |
| Se mexendo boa parte do plano | 17% | 18% | 24% |
| Pequenos movimentos | 21% | 18% | 18% |
| Saturação média | 0,43 | — | 0,44 (quartis 0,41 a 0,47) |
| Brilho médio | 0,64 | — | 0,58 |
| Música abaixo da voz | cerca de 16 dB | — | 16,7 dB |
| Volume | −14,2 LUFS | — | −14,0 LUFS |

A medição conta 22 planos (36,1 cortes por minuto), porque conta como corte o
tremor do "fui eu" e os quadros do rebobinar.

## O que o teste mostrou

1. **As imagens do ChatGPT estão no estilo.** Em média, a saturação delas é de
   0,42, com 4 das 10 abaixo de 0,40. Com o reforço na edição, o vídeo mediu
   0,44, perto do Custki "Cidade" (0,43). O primeiro teste do gancho, com as
   imagens do OpenArt, tinha medido 0,27. [medido]
2. **A câmera ficou igual à da v3**, que o usuário aprovou: soco de 2,9% e
   deriva de 1,94% por segundo. O pan baixou um pouco (0,75% contra 0,85%) e
   ficou mais perto do Custki (0,61%). [medido]
3. **O personagem recortado por cima do cenário vazio funcionou.** Com 2
   imagens (o corredor e a folha da aluna), a aluna corre até a câmera e vira
   zumbi no caminho; com mais uma (o refeitório), anda até o brócolis.
   [observado] Isso reforça a proposta de usar menos imagens por vídeo
   (`DECISOES.md`, parte 9). [deduzido]
4. **Os personagens ficaram mais perto do Custki que na v3** em "parados"
   (35% contra 29%; o Custki tem 51%) e em "troca seca" (24% contra 35%; o
   Custki tem 11%). "Se mexendo" subiu (24% contra 18%; o Custki tem 17%), por
   causa da corrida e da caminhada da aluna, o começo novo que o usuário
   pediu. [medido; a causa é dedução]

## O que falta

- A cena 1A (o prompt está em `roteiros/01-zero-vira-zumbi/imagens.md`).
- Os efeitos sonoros do grito da aluna e da caneta riscando o zero. O
  `montar_teste.py` avisa: "efeito sem som pronto".
- Se o usuário quiser: refazer a cena 3 (a diretora) e a cena 7 (o zumbi
  atrasado).

## O que o usuário achou

Esperando a resposta.
