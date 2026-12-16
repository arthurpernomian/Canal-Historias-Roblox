"""As fotos da biblioteca visual do Kromo em 3D (cerebro/biblioteca/kromo-3d/).

Uso: blender -b --python biblioteca_fotos.py -- SAIDA
Faz: capa (Kromo e Ana, fundo transparente), cada personagem de frente, de lado e de costas, as 17 expressões do Kromo e da Ana,
os tecidos de perto e as seis bolas. Rodar de novo quando um personagem, um rosto ou um tecido mudar.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'conferir.py'), encoding='utf-8').read().split("V = (810, 1080)")[0]      # o mesmo estúdio de foto
exec(compile(src, 'conferir.py', 'exec'))
import menina  # noqa: E402
import rosto_vivo as rv  # noqa: E402
import texturas  # noqa: E402

pasta = os.path.join(os.path.abspath(saida), 'tmp')
os.makedirs(pasta, exist_ok=True)
chao = next(o for o in bpy.data.objects if o.type == 'MESH')
cena.render.image_settings.file_format = 'PNG'
gr.color_ramp.elements[0].color, gr.color_ramp.elements[1].color = (0.80, 0.82, 0.80, 1), (0.62, 0.66, 0.66, 1)                # fundo neutro
chao.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.42, 0.45, 0.44, 1)


def cara(J, poses, iris, mod):
    """Uma expressão por quadro, do 1 em diante."""
    rv.R.cor_dos_olhos(iris)
    rv.modelo(*mod)
    n = J['nome']
    for i, p in enumerate(poses):
        rv.desenhar(rv.POSES[p], 4).save(os.path.join(pasta, f'{n}_{i + 1:04d}.png'))
    rv.aplicar(J, pasta, n, len(poses))


todas = list(rv.POSES)
elenco = [('kromo', B.kromo, 0, 'azul', ('classico', 'classica'), ['travesso', *todas]), ('ana', menina.ana, 8, 'castanho', ('suave', 'suave'), ['neutro', *todas]),
          ('gervasio', B.gervasio, 16, 'castanho', ('classico', 'classica'), ['simpatico']), ('professora', B.professora, 24, 'castanho', ('classico', 'classica'), ['empolgado'])]
J = {}
for nome, f, x, iris, mod, poses in elenco:
    J[nome] = f((x, 0, 0), nome=nome)
    r6.pose(J[nome], 1)
    cara(J[nome], poses, iris, mod)
cena.frame_set(1)
for nome, f, x, *_ in elenco:
    R = (600, 860)
    foto(nome + '-frente', (x, -17, 3.3), (x, 0, 2.75), 88, R)
    foto(nome + '-lado', (x - 10.5, -13, 4.6), (x, 0, 2.8), 88, R)
    foto(nome + '-costas', (x + 5, 16, 4.8), (x, 0, 2.8), 88, R)
for nome, x in (('kromo', 0), ('ana', 8)):
    for i, p in enumerate(todas):
        cena.frame_set(i + 2)
        r6.pose(J[nome], i + 2)
        foto(f'cara-{nome}-{p}', (x - 0.6, -7.6, 4.8), (x, 0, 4.62 if nome == 'kromo' else 4.5), 92 if nome == 'kromo' else 104, (420, 420))
cena.frame_set(1)
for nome, pos, mira in (('malha', (-0.6, -4.2, 3.4), (0.25, 0, 3.05)), ('canelado', (7.6, -4.2, 3.2), (8.0, 0, 3.0)), ('moletom', (7.2, -4.4, 1.6), (8.25, 0, 1.0)),
                        ('brim', (15.4, -4.2, 3.6), (16.3, 0, 3.2)), ('trico', (23.0, -4.2, 3.4), (24.5, 0, 3.0)), ('cabelo-topete', (-2.6, -3.4, 6.0), (0, 0, 4.95)), ('cabelo-liso', (5.6, -3.4, 5.2), (8, 0, 4.2))):
    foto('pano-' + nome, pos, mira, 100 if 'cabelo' not in nome else 78, (480, 480))

# a capa: os dois juntos, sem fundo
for n in ('gervasio', 'professora'):
    J[n]['raiz'].location.x = 300
K, A = J['kromo'], J['ana']
K['raiz'].location.x, A['raiz'].location.x = -1.9, 1.75
cara(K, ['empolgado'] * 2, 'azul', ('classico', 'classica'))
cara(A, ['simpatico'] * 2, 'castanho', ('suave', 'suave'))
for f in (1, 2):
    r6.pose(K, f, ombro_d=2.5, ombro_e=0.35, quadril_d=-0.3, quadril_e=0.35, cabeca=(-0.05, -0.1))
    r6.pose(A, f, ombro_d=0.15, ombro_e=0.5, quadril_d=0.2, quadril_e=-0.2, cabeca=(0.0, 0.2))
cena.frame_set(1)
chao.hide_render = True
cena.render.film_transparent = True
cena.render.image_settings.color_mode = 'RGBA'
foto('capa', (-2.2, -17, 3.9), (0, 0, 3.15), 78, (1200, 1080))
cena.render.film_transparent = False
cena.render.image_settings.color_mode = 'RGB'
chao.hide_render = False

# as seis bolas
K['raiz'].location.x = A['raiz'].location.x = 300
for k in range(6):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, segments=48, ring_count=24, location=((k % 3 - 1) * 2.15, 0, 0.9 + 1.95 * (1 - k // 3)))
    bpy.context.object.data.materials.append(estilo.mat_cor(f'bola{k}', '#ffffff', 0.45))
    bpy.ops.object.shade_smooth()
texturas.bolas()
foto('bolas', (0, -14, 2.2), (0, 0, 1.87), 88, (1100, 720))
