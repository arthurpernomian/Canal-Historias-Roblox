# Teste "R6 de Cinema" (15/12/2026): trecho do S04 em 3D

Este é o 2º teste 3D no PC. Ele responde à crítica do usuário sobre o 1º teste: **"O boneco está muito grande,
não consegui ouvir nada de audio. O boneco não está no padrão exato do jogo roblox"**. O método está no
`METODO.md`, a bíblia adaptada em `cerebro/biblia/kromo-3d.md` e as medidas das referências em
`analises/07-quadro-a-quadro/LEIAME.md`.

## O que tem aqui

| Arquivo | O quê |
|---|---|
| `r6.py` | Monta bonecos R6 nas medidas do Roblox: tronco 2x2x1, braços e pernas 1x2x1, cabeça de 1,2, altura de 5,2 studs. Também tem roupas, rostos trocáveis (6 expressões), capuz de zumbi, cabelos e a função de pose |
| `teste_r6.py` | Põe os 4 bonecos lado a lado para conferir as proporções |
| `cena_s04_armario.py` | A cena: 29 s do S04 (do "Então…" até "…segunda"), com 16 planos, a fresta do armário, o cadeado, o apagão e o alarme |
| `montar.py` | Junta os quadros, a voz do S04 já gravada, a música, os efeitos e a legenda, e normaliza o volume em −12 LUFS |
| `METODO.md` | Por que tudo foi feito no Blender e sem o Roblox Studio, a ordem dos passos e o critério de aprovação |

## Como rodar (no PC, Blender 5.3)

```
"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python cena_s04_armario.py -- PASTA --previa          # 30 qps, 540x960 (~5 min)
"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python cena_s04_armario.py -- PASTA --previa --quadros 100,200   # só alguns quadros
"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python cena_s04_armario.py -- PASTA                    # final: 60 qps, 1080x1920
%LOCALAPPDATA%\kromo3d-venv\Scripts\python.exe montar.py PASTA SAIDA.mp4 --qps 30            # prévia
%LOCALAPPDATA%\kromo3d-venv\Scripts\python.exe montar.py PASTA SAIDA.mp4 --qps 60 --crf 18   # final
```

O `montar.py` baixa a música (Kevin MacLeod, "Sneaky Snitch", CC BY 4.0) e os efeitos do Mixkit para
`%LOCALAPPDATA%\kromo3d-cache`. A voz é a narração do S04 já gravada: este teste não gastou créditos da
ElevenLabs. Os quadros e o vídeo ficam fora do git.

## Tempos medidos (15/12/2026)

- Prévia: 870 quadros a 0,34 s cada (~5 min).
- Final: 1.740 quadros (60 qps, 1080x1920, Eevee 32 amostras) em 31 min (~1,07 s por quadro). O vídeo tem 13 MB e −11,8 LUFS.
  Ele está na página privada https://claude.ai/artifact/J8EjiM1SWyo9Mc6w37bKPX.

## Ajustes feitos depois da prévia

- A legenda ficou maior (5,6% da altura), cada grupo cabe numa linha só, e a palavra "CLEC" não sai duas vezes
  (o "CLEC!" grande já aparece).
- As expressões trocam de uma vez. Antes a curva saía linear e o rosto passava por outras expressões no caminho.
  O Blender 5 guarda as curvas em camadas; a função `curvas()` do `r6.py` acha as curvas nas duas versões.
- No plano 10 (as crianças espiando pela fresta), a câmera ficou na fresta com uma lente de 15 mm e a luz da
  fresta foi para 380 W, mirando os rostos. Antes o plano ficava quase preto.
