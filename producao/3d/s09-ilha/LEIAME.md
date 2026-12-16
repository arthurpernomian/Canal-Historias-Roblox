# S09 em 3D: "NÃO DURMA NESSA ILHA", inteiro

Tarefa 003. Segue a skill `kromo-blocos-3d` e usa o motor de `../s04-armario/motor.py`. Voz: `roteiros/s09-ilha-dos-sonhos/narracao/01-kromo-3d/` (126 s).

| Arquivo | O que é |
|---|---|
| `gente.py` | Seu Bento, Tito, Seu Zeca, Dona Cida, Marcão, Juca, prefeito, cachorro de capa e as vidas do Kromo (astronauta, dono do parque, jogador, cantor, presidente, cachorro); cabelos próprios (`espetado`, `de_lado`, `tigela`, `cabelo_liso_curto`) e 11 expressões novas |
| `objetos.py` | A rosquinha (inteira e mordida) e os objetos de mão |
| `lugares_ilha.py` | `lago`, `ilha`, `praca`, `padaria` e `vidas` (7 cenários); o `portao` é o do S04 |
| `historia.py` | Os 93 planos, em segundos da narração, e o que aparece em cada um (`MOSTRA`) |
| `retratos.py`, `fotos.sh` | Foto de cada personagem e fotos de prova dos planos |
| `som_voz_alta.py` | O som com a voz uns 14 dB acima do resto |
| `montar.py` | Legenda, contador de VIDAS, grafismos e som |

## Regras que nasceram aqui [usuário, 16/12/2026]
- "Os personagens não podem ter o mesmo cabelo do kromo. Teste e use variações": o topete é só do Kromo (e das vidas dele).
- "Eu não quero que outro personagem use camiseta verde": camiseta verde é só do Kromo.

## Como rodar
1. Retratos: `SO=tito bash fotos.sh estudio 5 720x960 retratos.py`. Fotos de um lugar: `bash fotos.sh ilha 54.2,61.1`.
2. Render e montagem: `Kromo3D/render-s09/previa.sh` (fora do git; continua de onde parou) e `python montar.py QUADROS SAIDA.mp4 --som SOM.mp3`, com o Python do `kromo3d-venv`.
3. Som: `python som_voz_alta.py SOM.mp3`, com `PYTHONPATH` em `render-s04-final/pylibs`. Medido: 14,7 dB em média (a trilha da NUVEM tinha 7,5).
