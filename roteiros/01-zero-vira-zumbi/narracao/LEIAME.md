# A narração do vídeo 01 (gerada em 04/12/2026)

- Voz: "Kromo - narrador (voz 3)", eleven_multilingual_v2, semente 11, os
  ajustes do vídeo modelo. O ok do gasto veio do usuário em 04/12/2026.
- **O começo (o gancho e as 4 linhas de "O mundo em piadas") não está aqui:**
  são as gravações do vídeo modelo aprovado, com o mesmo texto do roteiro
  palavra por palavra [medido]:
  `producao/testes/2026-12-03-narrador-expressivo/t3-v2-contador/` e
  `producao/testes/2026-12-03-primeiro-minuto/narracao-mundo/`.
- **O resto:** 20 blocos, um por pasta, de "O corredor da escola tem faixa"
  até o fim. Feitos com
  `python3 -I ferramentas/narracao_blocos.py roteiros/01-zero-vira-zumbi/roteiro.md roteiros/01-zero-vira-zumbi/narracao --a-partir "O corredor da escola"`
  e gerados com `narrar.py PASTA --confirmar`, um por vez. As palavras da
  "Legenda em vermelho" de cada parte vão em MAIÚSCULAS (a primeira vez no
  bloco), como no vídeo modelo.
- Gasto [medido no saldo da conta]: 10.212 créditos (de 84.986 para 95.198
  usados; o limite do mês é 241.000).
- Duração das gravações como vieram: 29,1 min nos 20 blocos [medido]. O
  tratamento E da montagem encurta as pausas longas e põe 0,35 s entre os
  períodos; o tempo final só se sabe montando.
- **Falta conferir:** `sons-fora-do-texto.txt` lista 87 pontos com voz grave
  entre as palavras. É uma lista para ouvir, não para silenciar direto: boa
  parte é o começo de uma palavra que o alinhamento marcou tarde. Os que forem
  mesmo um "hum" entram no `"silenciar"` do `montagem.json` de cada bloco.
