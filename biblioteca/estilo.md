# Biblioteca: estilo (personagens, expressões, cenários, cores)

O jeito de cada vídeo do canal, para todo vídeo novo sair igual sem criar tudo
do zero. **Confira esta página antes de escrever prompts de imagem ou montar
uma cena** (regra da skill `recriar-animacao`). O movimento está em
`biblioteca/movimento.md`.

Marcas: **[usuário]** decidido pelo usuário; **[medido]**; **[deduzido]**;
**[proposta]**, esperando o usuário.

## 1. O jeito de montar: personagem recortado por cima do cenário vazio

O tutorial que virou o método do canal manda dizer o estilo com todas as
letras: "personagens 2D em cima do cenário 3D". O nosso jeito [proposta,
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
  (`expressao-NOME`), 10 poses de corpo inteiro (`pose-NN-NOME`) e a folha de
  4 vistas.
- Versão zumbi: falta (pedido 6 de `producao/avatar/prompts-chatgpt.md`).
  Enquanto não chega, `"zumbi": true` pinta a pele das peças de verde
  (#96C47A, perto do #98BF8C das cenas).

### Personagens de cada vídeo

Ficam no `imagens.md` do vídeo (`roteiros/<vídeo>/imagens.md`), na parte "Como
os personagens são". Todo personagem que se mexe ganha uma **folha** com fundo
transparente (modelo na parte 6). No vídeo 01: a aluna do zero (abertura), a
Duda, a diretora Socorro, a professora da prova e os alunos zumbis.

## 3. Expressões

As 12 do Kromo e quando usar [proposta]:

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
| Nossas imagens do teste do gancho | 0,27 | 0,54 |

- As nossas imagens saíram mais apagadas que as do Custki. Alvo: saturação de
  0,40 ou mais [proposta].
- Nas imagens do teste: `"cor": {"saturacao": 1.6}` no `montagem.json` (sobe
  para cerca de 0,40). Nas novas: "cores vivas e saturadas" no prompt.
- Para medir: `python3 -I ferramentas/medir_cores.py PASTA_DAS_IMAGENS`.
- Paleta medida em `analises/<pasta>/movimento/cores.txt`.

## 6. Modelos de prompt (para o usuário gerar no ChatGPT)

O bloco de estilo, igual em todos:

```
Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Cenário vazio:**

```
[LUGAR], visto na altura dos olhos de uma criança, [DETALHES DO LUGAR]. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto. [HORA E LUZ].

[BLOCO DE ESTILO, sem a parte dos personagens]
```

**Folha de personagem** (montador de personagem: o mesmo personagem em 4
desenhos):

```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: [IDADE], com cabeça e corpo de blocos e rosto 2D simples de desenho, no visual do Roblox; [CABELO], [ROSTO], [ROUPA], [SAPATOS].

1. Em cima, à esquerda: [POSE E EXPRESSÃO].
2. Em cima, à direita: [POSE E EXPRESSÃO].
3. Embaixo, à esquerda: [POSE E EXPRESSÃO].
4. Embaixo, à direita: [POSE E EXPRESSÃO].

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

Para uma transformação, os desenhos 1 a 3 ficam na mesma pose e no mesmo
ângulo, mudando só o que transforma (exemplo: a folha da aluna, no
`imagens.md` do vídeo 01).

## 7. Inserções gráficas

Feitas na montagem, nunca pedidas na imagem: legenda palavra por palavra (com
as palavras-chave em vermelho), telão com número ou gabarito, carimbo, X
vermelho, nota escrita à mão (o zero vermelho), relógio com os ponteiros
correndo, título na tela, ranking, tom de lembrança e rebobinar. Elas aparecem
na palavra certa (`"quando"`).
