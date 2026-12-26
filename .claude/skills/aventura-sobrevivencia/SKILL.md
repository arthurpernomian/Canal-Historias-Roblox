---
name: aventura-sobrevivencia
description: Use when escrever, planejar, produzir, conferir ou postar um Short do Kromo no formato aventura e sobrevivência (um problema físico do mundo com prazo, que é preciso atravessar; o Kromo usa a mania dele e a ajuda cresce até a cidade inteira). Formato GUARDADO desde 26/12/2026; só usar quando o usuário pedir. Vale para o S20 ("Escolha uma porta"). Junta as 3 identidades (visual, conteúdo, sonora) para este formato.
---

# Aventura e sobrevivência (formato guardado)

[usuário, 26/12/2026]: "separe por formato de história: [...] aventura (SensBlox, OddlyBlox)"; "Não exclua os outros tipos de história";
"Para as novas skills vamos usar esse arquivo. pode preencher e fazer elas".

**Estado:** guardada; não se produz vídeo novo com ela sem pedido do usuário. **O S20, que já está com o PC, é deste formato**: a parte 7
diz o que a análise propôs para ele.

**Cuidado com a base** [medido, revisão R29 e R42]: dos 9 vídeos, o Jake's World é híbrido e o do trem (CusterkMC) tem outra estética. Sem os
dois, o pan passa de 15,7 para 24,5 e os cortes de 20,5 para **19,2 por minuto**.

**A Kromo Lore fica separada** [usuário]: a análise viu que o esqueleto da Lore é parecido com este, mas esta skill não carrega a Lore nem
muda nada nela.

**A bíblia padrão** [usuário, 26/12/2026: "deixe essa como a nossa nova bíblia de produção audiovisual. use como padrão nosso a partir de agora"]: a revisão das identidades, resumida em `cerebro/biblia/BIBLIA-PADRAO.md` e inteira em `docs/recebidos/revisao-identidades-2026-12-26/`. Toda análise de referência e toda produção deste formato seguem o método dela.

## 1. O que carregar, nesta ordem (`cerebro/formatos/LEIAME.md`)

1. As decisões do usuário (`CLAUDE.md`, `DECISOES.md`).
2. As 3 identidades gerais: `cerebro/identidade-visual.md`, `cerebro/identidade-de-conteudo.md` (parte 1), `cerebro/identidade-sonora.md`.
3. `biblia-do-formato.md` (nesta pasta).
4. Para construir: a skill `kromo-blocos-3d` (não mexer nela) e `cerebro/3d/ficha-de-planos.md`.

## 2. A promessa e o mecanismo

- **Promessa:** "como alguém sai disso?", com a saída por esperteza, não por força.
- **Mecanismo:** o perigo físico com prazo. Teste: tire o perigo físico; se a história ainda funciona, não é deste formato.

## 3. O molde para ~150 s

De `analises/10-formatos/aventura-sobrevivencia.md` (9 vídeos).

| Segundos | Passo |
|---|---|
| 0–3 | **A lei física do mundo** na 1ª frase (8 a 15 palavras), com um número até os 10 s. |
| 3–12 | **"Hoje é diferente"**: o dia em que a regra vira perigo. |
| 8–40 | **Os costumes** em piadas de uma linha (4 a 10). |
| 10–35 | **O Kromo e a mania dele** (o que ele faz todo dia vai salvar). |
| 10–55 | **A pista plantada** (paga em 9 de 9). |
| 40–55 | **A ação começa** (mediana 33% do vídeo). |
| 50–90 | **Obstáculos em 3 degraus**, cada um pior. |
| 85–100 | **A virada (descoberta)**, ~60% do vídeo. |
| 95–135 | **O plano e a ajuda que cresce:** o Kromo sozinho, 1, 10, a cidade inteira. |
| 135–150 | **O fecho** de até 8 palavras retomando algo dos primeiros 50 s. |

## 4. As regras próprias deste formato

**Conteúdo**
- **Prazo visível dentro do mundo** (placa, relógio, luzes que apagam), mostrado 3 a 5 vezes: começo, meio e perto do fim.
- **Geografia legível:** em três pausas quaisquer, dá para apontar de onde o Kromo sai, o obstáculo e para onde vai (ficha "Ação" da Bíblia).
- **Clímax em escala:** 1, 10, a cidade inteira, com **20 a 30 bonecos ou mais** e cada um fazendo a ação de verdade (regra de 25/12).
  Conferir contato e geografia **antes** de acelerar o movimento (revisão).
- **Câmera que viaja** (seguir o Kromo subindo, voar por cima, descer do céu) em vez de corte para mostrar distância.
- **Cortes:** [proposta] **15 a 22 por minuto** e plano de 2 a 3,5 s; 40 a 80% do tempo em planos de 4 s ou mais. Exceção: histórias com
  diálogo e gritos (como o S20) podem ir a 35 a 45 nas trocas de fala.
- **Primeiros 3 s sem corte**, com a câmera já andando, a lei do mundo na imagem e o Kromo reagindo no mesmo plano (regras gerais 2 e 4).
- Transições: corte seco; clarão branco de 2 frames para a sacada; lembrança em dourado no mesmo cenário.

**Visual** (variações dentro de `identidade-visual.md`)
- Dia, céu HDRI do Poly Haven, saturação perto de 0,5 a 0,6, quase sem escuro.
- Água com o Ocean Modifier; multidões com Geometry Nodes; a ameaça grande e detalhada do Sketchfab.
- Não importar a aparência de Minecraft do vídeo do trem.

**Som** (variações dentro de `identidade-sonora.md`)
- Sem pausa longa: nenhuma referência passa de 0,7 s. Manter as pausas abaixo de 0,6 s.
- Fala: 520 a 560 palavras para 150 s (o S20 tem 130 s e 469 palavras, dentro do formato).
- Efeito com ataque no impacto e no prazo (o tique do relógio, o estalo da ponte).

## 5. Antes de entregar

A rotina do terror (`.claude/skills/terror-com-virada/SKILL.md`, parte 5), trocando o teste do gênero por:
- **Teste decisivo:** pause em 3 momentos ao acaso; dá para apontar quem avança, de onde e para onde? E dá para dizer quanto tempo falta?

## 6. O que não copiar

Os mundos e as ideias de cada referência, nomes, falas, bordões, piadas, o número "412", a frase "nunca confie no [coisa]", o contador do
CusterkMC e a letra de gibi do Dusk (lista em `analises/10-formatos/aventura-sobrevivencia.md`).

## 7. O S20 ("Escolha uma porta")

**O S20 fica como está** [usuário, 26/12/2026: "Não precisa. deixa o s20 assim. vamos mudar os proximos daqui para frente"]: nada abaixo é aplicado nele, nem as falas, nem o ritmo, nem a conferência nova. Fica como lição para os próximos. A análise tinha proposto:
1. Abrir no rosto assustado do Kromo e recuar até os três e as portas com o relógio, num plano só de 2 a 3 s.
2. 35 a 45 cortes por minuto nas ligações e nos gritos; planos longos só no salão e na corrida final.
3. O relógio (o círculo que esvazia) em 4 momentos e três luzes na porta de saída, uma por amigo.
4. **Três falas quase traduzidas da referência** ("faz o maior barulho que você puder", "passa por baixo do [amigo]! Confia!", "saímos com um
   segundo sobrando"): ficam no S20 [usuário]. Nos próximos, nenhuma fala com o mesmo sentido e a mesma forma de uma referência.
5. O Teteu repete no fim uma frase dele do começo.
6. Pausas abaixo de 0,6 s.

## 8. Pendências do usuário

- Quando (e se) usar o formato além do S20.
- Os cortes: 15 a 22 (padrão) e 35 a 45 nas trocas de diálogo.
- **Conflitos da revisão (R09):** a regra "o monstro em 4 a 6 planos de detalhe" não serve a uma aventura sem criatura; aqui ela vale **só**
  quando houver uma ameaça viva.
