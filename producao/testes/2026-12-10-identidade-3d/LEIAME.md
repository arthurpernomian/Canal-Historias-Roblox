# Teste da identidade 3D (10/12/2026)

Pedido do usuário: testar uma identidade visual nova, com modelos 3D animados pela sessão,
no estilo dos vídeos do Custki e do Ryex. É um teste: não substitui a Blocos Vivos.

## O que tem aqui

- `cena_kromo_corredor.py`: monta tudo por código no Blender (sem abrir o programa):
  o Kromo de blocos (capuz de zumbi, rosto 2D que troca), o corredor da escola, a animação
  de 10 s (300 quadros a 30 qps) e 4 câmeras com corte a cada 2,5 s e soco de zoom.

## Como rodar

```
pip install bpy          # o Blender como módulo do Python (5.3.1); sem -I, fica na pasta do usuário
python3 cena_kromo_corredor.py PASTA_SAIDA --quadros 1-300 --res 540x960 --amostras 16
ffmpeg -framerate 30 -i PASTA_SAIDA/q%04d.png -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 18 -pix_fmt yuv420p teste.mp4
```

## Medido (máquina da nuvem: sem placa de vídeo, 4 núcleos, 15 GB)

- 540x960, 16 amostras: 17,8 s por quadro (os 10 s do teste levaram 89 min).
- 720x1280, 24 amostras: uns 47 s por quadro (10 s de vídeo = quase 4 h).
- Um vídeo longo inteiro em 3D não cabe nesta máquina; cabe em cenas curtas, em Shorts,
  ou com um render mais leve (Eevee precisa de placa de vídeo).

## Cuidado aprendido

- No `caixa()`, aplicar só a escala (`transform_apply(location=False, rotation=False,
  scale=True)`); senão a peça gira em volta do centro do mundo e vai parar longe.
- `import addon_utils` só depois de `import bpy`.
