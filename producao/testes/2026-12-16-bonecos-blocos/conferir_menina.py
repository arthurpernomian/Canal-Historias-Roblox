"""Fotos dos dois testes da menina nova. Uso: blender -b --python conferir_menina.py -- SAIDA [MODELO_DOS_OLHOS MODELO_DA_BOCA]"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'conferir.py'), encoding='utf-8').read().split("V = (810, 1080)")[0]      # o mesmo estúdio de foto
exec(compile(src, 'conferir.py', 'exec'))
import menina  # noqa: E402
import rosto_vivo as rv  # noqa: E402

pasta = os.path.join(os.path.abspath(saida), 'rostos')
os.makedirs(pasta, exist_ok=True)
for n, (f, x, iris, caras) in enumerate(((menina.teste1, -3, 'castanho', ('neutro', 'empolgado')), (menina.teste2, 3, 'mel', ('travesso', 'empolgado')))):
    J = f((x, 0, 0))
    r6.pose(J, 1)
    r6.pose(J, 2, ombro_d=2.5, ombro_e=0.3, quadril_d=-0.35, quadril_e=0.35, cabeca=(0.0, 0.25))
    rv.R.cor_dos_olhos(iris)
    if len(sys.argv) > sys.argv.index('--') + 3:
        rv.modelo(*sys.argv[sys.argv.index('--') + 2:][:2])
    else:
        rv.modelo(*(('boneca', 'delicada'), ('anime', 'anime'))[n])
    for i in (0, 1, 2):
        rv.desenhar(rv.POSES[caras[min(i, 1)]]).save(os.path.join(pasta, f'm{n}_{i + 1:04d}.png'))
    rv.aplicar(J, pasta, f'm{n}', 2)
    cena.frame_set(1)
    R = (800, 1100)
    foto(f'm{n}a', (x, -17, 3.4), (x, 0, 2.75), 74, R)
    foto(f'm{n}b', (x - 3.6, -8.4, 5.2), (x, 0, 4.1), 66, R)
    foto(f'm{n}c', (x + 6, 13, 5.2), (x, 0, 2.9), 74, R)
    cena.frame_set(2)
    foto(f'm{n}d', (x + 5, -14, 3.2), (x, 0, 2.95), 68, R)

# os cinco modelos de olhos e boca no Kromo
K = B.kromo((14, 0, 0))
r6.pose(K, 1)
rv.R.cor_dos_olhos('azul')
n = 0
for o, b in zip(rv.OLHOS_MODELOS, rv.BOCAS_MODELOS):
    rv.modelo(o, b)
    for c in ('neutro', 'empolgado', 'choque'):
        n += 1
        rv.desenhar(rv.POSES[c]).save(os.path.join(pasta, f'k_{n:04d}.png'))
rv.aplicar(K, pasta, 'k', n)
for f in range(1, n + 1):
    cena.frame_set(f)
    foto(f'k{f:02d}', (13.4, -7.0, 5.0), (14, 0, 4.75), 88, (420, 420))
