# S04 em 3D: "preso no armário com a minha crush", inteiro

Tarefa 002 (pedido do usuário em 16/12/2026). Segue a skill `kromo-blocos-3d`. Voz: `roteiros/s04-preso-no-armario/narracao/02-ana/` (223,4 s, com a Ana).

| Arquivo | O que é |
|---|---|
| `motor.py` | O motor de cenas: corpo com mola, rosto, câmera com chicote, luz por clima, para qualquer lugar |
| `lugares.py` | Os cenários (`rua`, `quarto`, `sala_prof`, `corredor`) e os objetos de mão |
| `historia.py` | Os planos, em segundos da narração |
| `lugares2.py` | Armário por dentro, corredor à noite e com balões, cantina, quadra, portão, sala de aula; as mães, os alunos, o Turbinho, o carro e o caderno aberto |
| `historia2.py` | A abertura nova, os planos de 76 s ao fim e a história inteira (`TUDO`) |
| `ritmo.py` | Passa os tempos para outra gravação, palavra por palavra |
| `som_voz_alta.py` | O som final, com a narração mais alta |
| `montar.py` | Grafismos, legenda, contador, voz, música e efeitos |

## Como rodar
1. Fotos: `blender -b --python historia2.py -- SAIDA --lugar rua --tempos 4.5,9.0` (um lugar por vez).
2. Render de um lugar: o mesmo sem `--tempos`, com `--voz 03-kromo-3d --res 720x1280 --amostras 24`. Continua de onde parou: quadro pronto não é refeito.
3. Montagem, com o Python do `kromo3d-venv`: `python montar.py QUADROS SAIDA.mp4` (já usa a voz nova).
4. A cena do armário aprovada entra com `KROMO_VOZ=03-kromo-3d KROMO_QPS=30 blender -b --python cena_viva.py -- QUADROS --res 720x1280 --amostras 24`: ela cria só os quadros dela, no ritmo da voz nova.

## Onde está
- Todos os planos prontos e conferidos em fotos (16/12/2026). Prévia inteira em 720x1280 na voz nova, conferida em folhas de quadros: 4.598 quadros (153 s).
- Corrigido na conferência: o placar fica 148 a 148 depois que a Ana pinta, as mochilas não somem no fim e a abertura não corta os rostos.
- **Prévia aprovada** em 16/12/2026: "Está aprovado. Só o meu audio da narração tem que ficar mais alto. não está dando para ouvir direito" [usuário].
- Som: `som_voz_alta.py` parte do mapa v6 da NUVEM (Numbers no começo) e deixa a voz em média 14 dB acima da música e dos efeitos (era 7) [medido].
- **Versão final pronta** (1080x1920, 60 quadros, 9.195 quadros), no Drive: `Kromo entregas/2026-12-16-s04-3d-final-1080p60.mp4`. Quadros e scripts em `Kromo3D/render-s04-final/` (fora do git). `render.sh` continua de onde parou; depois
  `montar.py QUADROS SAIDA.mp4 --qps 60 --som som-voz-alta.mp3`.
