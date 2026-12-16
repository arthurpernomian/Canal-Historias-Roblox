# S04 em 3D: "preso no armário com a minha crush", inteiro

Tarefa 002 (pedido do usuário em 16/12/2026). Segue a skill `kromo-blocos-3d`. Voz: `roteiros/s04-preso-no-armario/narracao/02-ana/` (223,4 s, com a Ana).

| Arquivo | O que é |
|---|---|
| `motor.py` | O motor de cenas: corpo com mola, rosto, câmera com chicote, luz por clima, para qualquer lugar |
| `lugares.py` | Os cenários (`rua`, `quarto`, `sala_prof`, `corredor`) e os objetos de mão |
| `historia.py` | Os planos, em segundos da narração |
| `montar.py` | Grafismos, legenda, contador, voz, música e efeitos |

## Como rodar
1. Fotos: `blender -b --python historia.py -- SAIDA --lugar rua --tempos 4.5,9.0` (um lugar por vez).
2. Render de um lugar: o mesmo sem `--tempos`, com `--res 720x1280 --amostras 24`. Continua de onde parou: quadro pronto não é refeito.
3. Montagem, com o Python do `kromo3d-venv`: `python montar.py QUADROS SAIDA.mp4 --de 0 --ate 48.2`.

## Onde está
- **0 a 48,2 s:** planos prontos e conferidos em fotos; prévia renderizando em 16/12/2026.
- **48,2 a 77,2 s:** é a cena do armário aprovada (`producao/testes/2026-12-16-bonecos-blocos/cena_viva.py`); versão final pronta, também no Drive.
- **77 a 223 s:** falta. Lugares: quintais (mães), armário por dentro (lanterna), cantina, corredor à noite e com balões, quadra à noite, portão, sala de aula. Personagens: as duas mães e o Turbinho.
