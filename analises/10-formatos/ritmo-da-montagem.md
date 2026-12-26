# Ritmo da montagem: onde o corte cai e como a duração dos planos varia (26/12/2026)

Pergunta do usuário: "Como você vai entender a dinâmica das montagens e ajustar o ritmo de acordo com o vídeo?"

Medido nas 41 referências dos 4 formatos, com os planos e a fala já medidos (cortes são **candidatos** do detector, R02; tempos de palavra
do transcritor são aproximados). Cortes "ao acaso" = o mesmo número de tempos sorteados no vídeo, para ter a base de comparação.

| Formato | Corte a até 0,3 s do fim de uma frase | Ao acaso | Plano mediano por quinto do vídeo (s) | Desvio/média da duração dos planos | Planos < 0,8 s | Planos > 3 s |
|---|---|---|---|---|---|---|
| Terror com virada | **56%** | 31% | 1,32 · 1,35 · 1,37 · 1,45 · 1,37 | 0,72 | 11% | 16% |
| Desigualdade | **63%** | 38% | 1,45 · 1,23 · 1,57 · 1,26 · 1,20 | 0,75 | 19% | 13% |
| Aventura | **65%** | 35% | 1,77 · 2,17 · 1,80 · 1,83 · 1,93 | 0,73 | 5% | 29% |
| Comédia | **40%** | 25% | 2,05 · 1,50 · 1,72 · 1,50 · 1,38 | 0,68 | 10% | 19% |

O que isso diz [medido + inferido]:
1. **O corte segue a frase:** cai no fim de frase quase o dobro do que cairia ao acaso. "Corte no começo de uma palavra" não diz nada
   (89% contra 82% ao acaso no terror), porque a fala é contínua.
2. **Em média não há aceleração no fim:** no terror o plano mediano fica entre 1,32 e 1,45 s do começo ao fim. "Acelerar no clímax" não
   aparece na média (pode aparecer em vídeos isolados).
3. **O ritmo vem da mistura dentro do vídeo:** os planos variam muito (desvio de ~70% da média), com rajadas curtas e planos longos de
   respiro. Um número de "cortes por minuto" esconde isso.

Como usar no Kromo [proposta]: cada plano da ficha ganha uma **função** (regra, reação, detalhe, explicação, escada, virada, eco); o corte
cai no fim da frase por padrão e dentro da frase só nas rajadas (detalhes do monstro, reações); o esboço animado com a voz é medido com estas
mesmas contas antes do render, e o vídeo pronto de novo depois, com a avaliação humana. Falta um programa que faça estas contas a partir da
`linha_do_tempo.py`.
