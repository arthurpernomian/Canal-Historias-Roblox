---
name: comedia-meme
description: Use when escrever, planejar, produzir, conferir ou postar um Short do Kromo no formato comédia e meme (uma regra boba da cidade, uma lista de casos que sobem de tamanho, um bordão repetido e um final de piada). Formato GUARDADO desde 26/12/2026; só usar quando o usuário pedir. Junta as 3 identidades (visual, conteúdo, sonora) para este formato.
---

# Comédia e meme (formato guardado, exploratório)

[usuário, 26/12/2026]: "separe por formato de história: [...] comédia (os TikToks)"; "Não exclua os outros tipos de história"; "Para as
novas skills vamos usar esse arquivo. pode preencher e fazer elas".

**Estado:** guardada e **exploratória**. A base é a mais frágil dos 4 formatos [medido, revisão R29]:
- só **3 dos 6** vídeos são comédia de verdade (T18, T15, YO), **todos em inglês** e de 67 a 75 s;
- T18 e T15 são do mesmo criador;
- os 3 em português são outra coisa (quase terror, fábula épica, romance-fábula);
- idioma, criador e duração mudam juntos, então não dá para separar o que é "comédia" do que é "inglês curto".
Qualquer número daqui é ponto de partida para teste, não meta.

**A bíblia padrão** [usuário, 26/12/2026: "deixe essa como a nossa nova bíblia de produção audiovisual. use como padrão nosso a partir de agora"]: a revisão das identidades, resumida em `cerebro/biblia/BIBLIA-PADRAO.md` e inteira em `docs/recebidos/revisao-identidades-2026-12-26/`. Toda análise de referência e toda produção deste formato seguem o método dela.

## 1. O que carregar, nesta ordem (`cerebro/formatos/LEIAME.md`)

1. As decisões do usuário (`CLAUDE.md`, `DECISOES.md`).
2. As 3 identidades gerais: `cerebro/identidade-visual.md`, `cerebro/identidade-de-conteudo.md` (parte 1), `cerebro/identidade-sonora.md`.
3. `biblia-do-formato.md` (nesta pasta).
4. Para construir: a skill `kromo-blocos-3d` (não mexer nela) e `cerebro/3d/ficha-de-planos.md`.

Não carregar a Kromo Lore: o vídeo LF (romance-fábula) é parecido com ela, mas a Lore fica separada [usuário].

## 2. A promessa e o mecanismo

- **Promessa:** riso pela quebra de expectativa e pelo bordão que volta.
- **Mecanismo:** a quebra cômica. Teste: tire as piadas; se a história ainda se sustenta pelo medo, pelo perigo ou pela injustiça, ela é de
  outro formato.

## 3. O molde (65 a 90 s; acima disso, só com uma 2ª virada no meio)

| % do vídeo | Passo |
|---|---|
| 0 | **A regra absurda da cidade** na 1ª frase, dita como coisa normal, com a bizarrice **já acontecendo na imagem** (6 de 6). Variar a abertura ("Na minha cidade...", "Aqui no bairro..."). |
| 4–55 | **A lista de casos** que sobem de tamanho (3 a 6), cada um com 1,3 a 2 s de imagem e um close na reação. |
| 30–55 | **A vez do Kromo**, com o "treinei toda noite" logo depois (4 de 6). |
| 70–80 | **O confronto** (às vezes uma dança, com câmera travada). |
| 82–90 | **A virada final.** |
| 97–100 | **A última frase**, 4 a 8 palavras, retomando a 1ª com uma troca, sem tela calada no fim. |

**Um bordão** aparece de 3 a 6 vezes e volta na última frase (5 de 6).

## 4. As regras próprias deste formato

**Conteúdo**
- **Câmera mais calma** que no terror: zoom de 3 a 7% por segundo, quase sem pan. O soco de zoom **só nas piadas**.
- **Corte depois da reação, nunca antes** (erro típico da ficha "Comédia" da Bíblia).
- **A dança:** plano longo (4 a 8 s), câmera travada, o Kromo no centro. Precisa de teste: animação de dança nos bonecos de blocos.
- **Cortes:** [proposta] 25 a 35 por minuto, plano de 1,3 a 1,8 s.
- Ângulo de baixo para os gigantes, gente pequena no pé do quadro; close em quem reage.
- "A cidade inteira" = 20 a 30 bonecos ou mais [usuário, 25/12].
- **Humor que não humilha grupos** (ficha "Comédia" da Bíblia); nada de meme de pessoa real.

**Visual** (variações dentro de `identidade-visual.md`)
- Dia claro, céu azul, brilho perto de 0,5; passar para pôr do sol quando o perigo chega (em 4 de 6 a cor conta a história).
- Rostos bem exagerados (olhos ovais grandes, sobrancelhas inclinadas, boca "O" ou em onda, suor, coração), respeitando a boca proibida.
- Texto dentro da cena (placa, faixa, papel) aparece em 6 de 6: **pendente** do usuário.

**Som** (variações dentro de `identidade-sonora.md`)
- O português das referências fala 7,0 a 7,8 sílabas por segundo, igual ao Kromo: não acelerar.
- Silêncio curto depois da piada (até 0,4 s) é permitido; pausa longa (3 a 6 s) só na dança ou na música do bordão.
- Música de dança só a que o canal pode usar (`cerebro/musicas-3d.md`); nunca música com direitos de trend.

## 5. Antes de entregar

A rotina do terror (`.claude/skills/terror-com-virada/SKILL.md`, parte 5), trocando o teste do gênero por:
- **Teste decisivo:** mostrar a 3 pessoas e marcar os segundos em que riem; a curva bate com o planejado? Cronometrar o tempo até entender a
  piada principal.

## 6. O que não copiar

Os memes de verdade e as pessoas reais por trás deles; os nomes-bordão; as histórias (a escola embaixo da escola, o buraco que dá um bicho, o
monstro que dança, as canetas); o narrador de moletom com texto nas costas; a cartela "continua"; a letra de gibi do YO; músicas de dança com
direitos (lista em `analises/10-formatos/comedia-meme.md`).

## 7. Pendências do usuário

- Quando (e se) testar; **em português**, com duração própria, sem esticar uma referência curta para 2 minutos.
- Texto em placas dentro do 3D.
- **Conflitos da revisão (R09):**
  - a regra geral 4 ("o Kromo reagindo no mesmo frame antes de 2 s") aparece em **1 de 6** aqui: nos outros, quem reage no começo é a
    multidão ou a vítima. Até o usuário decidir, **a regra geral vale** (o Kromo reage, mesmo que no fundo);
  - a duração geral (2 min 20 s a 2 min 50 s) não cobre a comédia de 65 a 90 s. Até decidir, vale a regra geral.
