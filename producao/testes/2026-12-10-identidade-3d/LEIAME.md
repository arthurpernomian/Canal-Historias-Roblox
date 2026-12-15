# Teste da identidade 3D (Blocos em Cena)

Pedido do usuário (10/12/2026): testar uma identidade visual nova, com modelos 3D animados pela sessão,
no estilo dos vídeos do Custki e do Ryex. É um teste: não substitui a Blocos Vivos.

## O que tem aqui

- `cena_kromo_corredor.py`: monta tudo por código no Blender (sem abrir o programa): o Kromo de blocos
  (capuz de zumbi, rosto 2D que troca), o corredor da escola, a animação e as câmeras.
  - **Versão 1 (10/12/2026):** 10 s, 4 planos de 2,5 s com soco, Cycles na CPU da nuvem.
  - **Versão 2 (15/12/2026, sessão "Canal Kromo 10", no PC do usuário):** itens 1 a 5 da parte 11 de
    `cerebro/3d/receita-3d.md`, e **30 s** a pedido do usuário ("Manda 30 segundos do vídeo para eu avaliar").
    A história continua depois do susto: ele anda devagar até o armário (10 a 14,5 s), vira, dá dois
    passos, estica a mão (17,4 s) e a porta estoura em luz verde (19,6 s); ele pula para trás.

## Versão 2: o que mudou (itens 1 a 5 da receita)

1. **Câmera:** 26 planos (mediana ~1,1 s, ~52 cortes por minuto), cada um com um movimento: dolly para
   dentro ou para fora (20% por s), órbita (25° por s), travelling de lado, acompanhar, grua; curvas linear ou
   ease out; soco de 3% em 8 quadros só nos cortes de susto e revelação (5 de 25); tremor de mão de 0,3° em
   tudo e de 1,5° nos sustos.
2. **Enquadramento:** a função `mirar()` põe os olhos numa altura exata do quadro; `--conferir` mede a folga
   acima do capuz (z 6,5) e a altura dos olhos em cada plano (todos passam: folga ≥ 3%, olhos entre 15% e
   55%). Os planos por cima do ombro (8, 16 e 22) cortam o capuz de propósito e não entram na conta.
   **Aprendido:** com a cabeça grande do Kromo, "cabeça com 30% a 50% da largura" (receita) vira plano médio;
   o close que respeita olhos a 34% e folga de 3% fica com o capuz em ~80% da largura.
3. **Luz:** janela no fim do corredor (atrás dele) com sol baixo de fim de tarde (12°, força 6, 2,5°),
   névoa quente no mundo (densidade 0,004, anisotropia 0,4), teto com metade das luminárias (90 W),
   contraluz atrás da cabeça (450 W), luz de rosto só nos closes (110 W) e **um preenchimento suave na
   frente (260 W): sem ele, a 1ª prévia deixou o Kromo como silhueta preta**.
4. **Cor e pós:** AgX "Punchy", exposição +0,3; compositor com bloom, vinheta (cantos a ~58%), sombras ao
   verde-azulado, luzes ao laranja e saturação 1,2. No Blender 5 o compositor é um "node group"
   (`scene.compositing_node_group`), e o Glare, o Blur e o Color Balance usam entradas, não propriedades.
5. **Motor:** Eevee (`BLENDER_EEVEE` no 5.x) na RTX 5060 Ti, 32 amostras, 1080x1920, 60 qps, borrão de
   movimento (obturador 0,5, posição "START" para o borrão não atravessar o corte), profundidade de campo
   com foco keyframado. `--motor cycles` usa OptiX na mesma placa.

Faltam os itens 6 a 12 (cabelo em mechas, capuz de 1.000 a 3.000 faces, sombreamento liso, cabeça nova, rostos
do ChatGPT, cenário com texturas e alunos, animação com a velocidade do Roblox).

## Como rodar (PC do usuário, Windows)

Instalado em 15/12/2026: Blender 5.3.1 e ffmpeg (pelo `winget`), e o Pillow para o Python do Blender:

```
"C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe" -m pip install --target "%LOCALAPPDATA%\kromo3d-pylibs" pillow
```

(o script acha o Pillow nessa pasta sozinho; outra pasta: variável `KROMO_PYLIBS`).

```
blender -b --factory-startup --python cena_kromo_corredor.py -- PASTA_SAIDA --conferir          # só mede o enquadramento
blender -b --factory-startup --python cena_kromo_corredor.py -- PASTA_SAIDA --previa            # rodada de ajuste: 30 qps, 540x960, 16 amostras
blender -b --factory-startup --python cena_kromo_corredor.py -- PASTA_SAIDA --quadros 40,300,560 # alguns quadros soltos
blender -b --factory-startup --python cena_kromo_corredor.py -- PASTA_SAIDA                     # versão final: 1.800 quadros, 60 qps, 1080x1920
ffmpeg -framerate 60 -i PASTA_SAIDA/q%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p teste.mp4   # na prévia: -framerate 30
```

Os PNGs são de 16 bits e o render pula os que já existem (retoma se cair). **Decisão de 15/12/2026
[usuário]: "Vamos testar o item 1 e 2 nas próximas vezes"**: (1) um trecho seguido de quadros roda no modo
animação do Blender (a placa fica ocupada; o quadro a quadro deixava ela parada metade do tempo) e (2) as
rodadas de ajuste usam `--previa`; a versão final fica a 60 qps e 1080x1920. Como tudo na cena é em segundos,
o qps só muda a quantidade de quadros. Medir o ganho na 1ª rodada e anotar aqui.

## Medido

- **Nuvem (v1), sem placa, 4 núcleos:** 540x960, 16 amostras: 17,8 s por quadro (10 s levaram 89 min).
- **PC do usuário (v2), RTX 5060 Ti 16 GB, Eevee 32 amostras, 1080x1920:** de 0,7 a 1,3 s por quadro (o 1º
  quadro leva ~11 s compilando os shaders). Ver o tempo total do render de 30 s em `docs/PROXIMA_SESSAO.md`.

## Cuidado aprendido

- No `caixa()`, aplicar só a escala (`transform_apply(location=False, rotation=False, scale=True)`); senão a
  peça gira em volta do centro do mundo e vai parar longe.
- `import addon_utils` só depois de `import bpy`.
- O armário da história não pode cair num dos vãos (`y % 9 == 4`): com o PAR em 6,4 s ele caía e o script
  quebrava.
