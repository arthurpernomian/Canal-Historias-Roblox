# Biblioteca: estilo (personagens, expressões, cenários, cores)

O jeito de cada vídeo do canal, para todo vídeo novo sair igual sem criar tudo
do zero. **Confira esta página antes de escrever prompts de imagem ou montar
uma cena** (regra da skill `recriar-animacao`). O movimento está em
`cerebro/biblioteca/movimento.md`.

Marcas: **[usuário]** decidido pelo usuário; **[medido]**; **[deduzido]**;
**[proposta]**, esperando o usuário.

## 1. O jeito de montar: personagem recortado por cima do cenário vazio

As regras que nunca mudam estão em `cerebro/regras.md`; o que muda com o
tema, em `cerebro/temas.md`. O tutorial que virou o método do canal manda
dizer o estilo com todas as letras: "personagens 2D em cima do cenário 3D". O nosso jeito [proposta,
seguindo o tutorial]:

- **Cenário vazio:** uma imagem do lugar, sem nenhum personagem, com o meio
  livre.
- **Personagem recortado:** imagens com fundo transparente (PNG), uma por pose
  ou por expressão, ou uma folha em grade 2 por 2. O `montar_teste.py` cola o
  personagem por cima do cenário e faz ele entrar, andar, pular, falar e
  trocar de expressão.
- **Cena inteira desenhada** (personagens já dentro da imagem) só quando
  ninguém precisa se mexer: multidões, planos de lugar, inserções. Quem está
  desenhado no cenário não se mexe.

Vantagens: o mesmo personagem serve para muitas cenas (menos imagens por
vídeo), o estilo não muda e o movimento sobe [deduzido].

## 2. Personagens

### Kromo, o narrador e protagonista [usuário]

- Ficha completa: `producao/avatar.md`. Imagens oficiais (feitas pelo usuário
  no ChatGPT): `producao/avatar/oficial/`.
- Peças para a montagem: `python3 -I ferramentas/avatar_pecas.py
  producao/avatar/oficial PASTA` (fora do repositório). Saem 12 expressões
  (`expressao-NOME`), 10 poses de corpo inteiro (`pose-NN-NOME`), a folha de
  4 vistas e a versão zumbi (8 expressões `expressao-zumbi-NOME` e a pose
  `pose-zumbi-andando`). As versões leves, para a biblioteca visual e as pranchas, ficam
  em `cerebro/assets/kromo/` (`python3 -I ferramentas/cerebro_assets.py
  kromo`).
- Versão zumbi: feita pelo usuário no ChatGPT em 03/12/2026 (pedido 6 de
  `producao/avatar/prompts-chatgpt.md`), com a mesma pele dos alunos zumbis
  das cenas. O `"zumbi": true`, que pintava a pele das peças de verde, era o
  tapa-buraco de antes e não é mais preciso.

### Personagens de cada vídeo

Ficam no `imagens.md` do vídeo (`roteiros/<vídeo>/imagens.md`), na parte "Como
os personagens são". Todo personagem que se mexe ganha uma **folha** com fundo
transparente (modelo na parte 6). No vídeo 01: a aluna do zero (abertura), a
Duda, a diretora Socorro, a professora da prova e os alunos zumbis. A folha da
aluna fica em `roteiros/01-zero-vira-zumbi/imagens/folha-aluna.png`; as peças
dela saem com o `avatar_pecas.py`, e o `montagem.json` acha a folha pela lista
`"folhas"`.

## 3. Expressões

A biblioteca tem 26 expressões do Kromo, a mesma conta do tutorial. As 12
prontas e quando usar [proposta]:

| Peça | Quando |
|---|---|
| feliz | apresentação, coisa boa acontecendo |
| rindo | piada contada por ele, alívio |
| confiante | plano, desafio, "eu sabia" |
| piscando | cumplicidade com quem assiste, segredo |
| apaixonado | a crush aparece |
| envergonhado | erro dele, vergonha, "eu inclusive" |
| surpreso | descoberta, virada pequena |
| assustado | susto, ameaça, revelação contra ele |
| pensativo | dúvida, plano se formando |
| triste | perda, castigo |
| chorando | o fundo do poço |
| bravo | injustiça, vilão |

As outras 14 (chocado, gritando de medo, apavorado, aliviado, com nojo,
desconfiado, confuso, maravilhado, sorriso amarelo, emburrado, determinado,
sonolento, metido e tramando) trazem as caras que os temas novos pedem
(terror, curiosidade, mistério, ação). Estão na `biblioteca.json` (parte
`expressoes`), com o quando usar de cada uma, e faltam gerar: pedidos A1 a A4
de `cerebro/chatgpt/pedidos.md`. Enquanto não chegam, use a pronta mais
parecida: assustado no lugar de apavorado ou gritando, surpreso no lugar de
chocado ou maravilhado, pensativo no lugar de confuso ou desconfiado [minha
escolha].

O Kromo zumbi tem mais 8, prontas desde 03/12/2026 (`expressao-zumbi-NOME`):
envergonhado, pensativo, assustado, feliz, bobo (de boca aberta, com um fio de
baba), surpreso, triste e bravo. O quando usar é o mesmo das normais; o bobo
serve para a lerdeza de zumbi e a aula difícil [proposta].

Regras [medido no Custki]:

- Cada plano começa com a expressão da frase (uma pose com expressão, trocada
  a cada frase).
- Dentro do plano, a troca é seca, na palavra-chave, em cerca de 1 plano a cada
  10 (`"trocas"`).
- Transformação (gente virando zumbi, por exemplo) é a exceção: troca com
  fusão rápida (`"funde": 0.2`).

## 4. Cenários

- Os do vídeo 01 estão em `roteiros/01-zero-vira-zumbi/imagens.md`.
- **Cenário vazio** (para personagem recortado): o lugar visto na altura dos
  olhos de uma criança, o meio livre "do chão até o teto", sem nenhuma pessoa.
  Modelo de prompt na parte 6.
- O mesmo lugar reaparece igual: gere os cenários do vídeo na mesma conversa do
  ChatGPT e anexe a imagem de referência.

## 5. Cores [medido]

| | Saturação média | Brilho médio |
|---|---|---|
| Custki "Cidade" | 0,43 | 0,64 |
| Custki "Casar" | 0,50 | 0,52 |
| MSA "Real face" | 0,31 | 0,56 |
| MSA "Secret star" | 0,41 | 0,48 |
| Tenkai "Tigre" | 0,73 | 0,51 |
| Nossas imagens do teste do gancho | 0,27 | 0,54 |

- As nossas imagens saíram mais apagadas que as das referências. Alvo:
  saturação de 0,40 ou mais [proposta; `cerebro/regras.md`]. A noite e o
  terror também são coloridos (azul, roxo, verde), nunca pretos e cinzentos.
- As cores de destaque de cada tema estão na tabela de `cerebro/temas.md`.
- Nas imagens do teste: `"cor": {"saturacao": 1.6}` no `montagem.json` (sobe
  para cerca de 0,40). Nas novas: "cores vivas e saturadas" no prompt.
- Para medir: `python3 -I ferramentas/medir_cores.py PASTA_DAS_IMAGENS`.
- Paleta medida em `analises/<pasta>/movimento/cores.txt`.

## 6. Modelos de prompt (para o usuário gerar no ChatGPT)

Os blocos de estilo e os modelos (cenário vazio, folha de personagem, folha de
transformação, objeto recortado, cena completa, expressões e poses do Kromo)
ficam num lugar só: `cerebro/prompt.md`. A linha de cada tema está em
`cerebro/temas.md`. Na biblioteca visual, o montador de prompt junta as três
partes e o prompt sai pronto para copiar.

## 7. Inserções gráficas

Feitas na montagem, nunca pedidas na imagem: legenda palavra por palavra, em
minúsculas, como a do Custki (com as palavras-chave em vermelho), telão com número ou gabarito, carimbo, X
vermelho, nota escrita à mão (o zero vermelho), relógio com os ponteiros
correndo, título na tela, ranking, tom de lembrança e rebobinar. Elas aparecem
na palavra certa (`"quando"`).
