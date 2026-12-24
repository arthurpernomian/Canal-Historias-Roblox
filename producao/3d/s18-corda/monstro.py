"""O monstro do S18 ("A corda mais longe"), desenho nosso no clima do SCP-096 (24/12/2026).

Pedido: "Faça um monstro estilo scp 096 careca" [usuário]. Ficha (`roteiros/s18-a-corda-mais-longe/historia.md`): careca, pele branca de blocos,
magrelo, uns 4 m, braços compridos que arrastam no chão, olhos pretos pequenos e um sorriso fechado comprido demais. Quase sempre parado.
Não copia o SCP-096 (CC BY-SA): corpo de blocos do canal, rosto desenhado no traço do rostos.py.

Uso: blender -b --python monstro.py -- SAIDA_PASTA [--res 1080x1920] [--amostras 48]
criar(nome) devolve o J de sempre (a raiz em J['raiz']).
"""
import math
import os
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', '..', 'testes', '2026-12-16-bonecos-blocos'), os.path.join(AQUI, '..', 's15-criatura')]
import blocos as B  # noqa: E402
import rostos as R  # noqa: E402
import rosto_vivo as rv  # noqa: E402

PELE, PELE2 = '#e9e7e1', '#c9c6be'
TMP = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s18')


def rosto_png(arq):
    """Olhos pretos pequenos, muito separados, sem brilho de vida; o sorriso fechado de lado a lado, fino, subindo nos cantos."""
    im = R._tela()
    sombra = R.Image.new('RGBA', im.size, (0, 0, 0, 0))                       # fundo do olho levemente encovado
    for x in R.OX:
        R._oval(sombra, x, R.OY + 6, 92, 84, (150, 146, 140, 150))
    im = R.Image.alpha_composite(im, sombra.filter(B.ImageFilter.GaussianBlur(22 * R.K)))
    for x in R.OX:
        R._oval(im, x, R.OY, 40, 46, (8, 8, 10, 255))
        R._oval(im, x - 12, R.OY - 16, 6, 6, (90, 90, 96, 255))              # um reflexo apagado, molhado
    n = 48
    ts = [i / n for i in range(n + 1)]
    boca = [(40 + 920 * t, R.BY - 120 + 70 * math.sin(math.pi * t) ** 0.7 - 70 * (abs(t - 0.5) * 2) ** 3) for t in ts]
    R._traco(im, boca, lambda t: 7 + 5 * math.sin(math.pi * t), (20, 18, 20, 255))
    for i in range(3, n - 2, 3):                                              # vincos finos dos lábios fechados
        x, y = boca[i]
        R._traco(im, [(x, y - 14), (x + 3, y + 14)], 2.4, (120, 112, 108, 180))
    for s, p in ((-1, boca[0]), (1, boca[-1])):                               # o canto sobe e vira ruga
        R._traco(im, [p, (p[0] + s * 10, p[1] - 46), (p[0] + s * 2, p[1] - 92)], lambda t: 7 * (1 - 0.7 * t), (40, 36, 38, 255))
    R._fim(im).save(arq)


def criar(nome='monstro'):
    F, f = 0.32, B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, PELE)], F, 0, 1), f(2, 2, [(1, PELE)], F), f(1, 2, [(1, PELE)], F), f(2, 1, [(1, PELE)], F),
                B._membro([(1, PELE)], PELE, PELE2, F), B._membro([(1, PELE)], PELE, PELE2, F), PELE, F)
    os.makedirs(TMP, exist_ok=True)
    rosto_png(os.path.join(TMP, f'{nome}_0001.png'))
    rv.aplicar(J, TMP, nome, 1)
    for l in ('d', 'e'):                                                      # braços até o chão, finos; pernas compridas e finas
        J['ombro_' + l].scale = (0.62, 0.7, 2.9)
        J['ombro_' + l].location.z -= 0.5 * 1.9
        J['quadril_' + l].scale = (0.68, 0.72, 1.9)
    J['tronco'].scale = (0.72, 0.7, 1.25)
    J['pescoco'].scale = (1 / 0.72, 1 / 0.7, 1 / 1.25)
    J['raiz'].location.z = 1.8
    J['pescoco'].location.z += 0.5
    J['cabeca'].scale = (J['cabeca'].scale[0] * 0.92, J['cabeca'].scale[1], J['cabeca'].scale[2] * 1.18)
    J['tronco'].rotation_euler.x = math.radians(14)                           # curvado para a frente, a cabeça empurrada à frente
    J['pescoco'].rotation_euler = (math.radians(-10), math.radians(6), 0)
    for l, s in (('d', -1), ('e', 1)):
        J['ombro_' + l].rotation_euler = (math.radians(-10), math.radians(s * 3), 0)
    return J


def estudio(saida, res=(1080, 1920), amostras=48):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = 'GPU', amostras, True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.view_settings.view_transform, sc.view_settings.look = 'AgX', 'AgX - Medium High Contrast'
    w = bpy.data.worlds.new('mundo')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.12, 0.14, 0.13, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 0.6
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    m = bpy.data.materials.new('chao')
    m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.09, 0.11, 0.09, 1)
    bpy.context.object.data.materials.append(m)
    for nm, loc, en, cor, tam in (('chave', (-6, -8, 12), 2200, (0.85, 0.9, 1.0), 6), ('recorte', (6, 7, 11), 2600, (0.6, 0.75, 1.0), 5),
                                  ('frente', (0, -9, 6), 500, (0.9, 0.95, 1.0), 7)):
        l = bpy.data.lights.new(nm, 'AREA')
        l.energy, l.color, l.size = en, cor, tam
        o = bpy.data.objects.new(nm, l)
        sc.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector((0, 0, 5)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    J = criar()
    bpy.context.view_layer.update()
    c = J['cabeca'].matrix_world.translation.copy()
    cam_d = bpy.data.cameras.new('cam')
    cam = bpy.data.objects.new('cam', cam_d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    for nome, loc, mira, lente in (('1-corpo', Vector((3.5, -19, c.z * 0.55)), Vector((0, 0, c.z * 0.52)), 40), ('2-rosto', c + Vector((1.2, -5.5, 0.2)), c + Vector((0, 0, -0.1)), 55),
                                   ('3-de-baixo', Vector((1.2, -6.5, 0.8)), c + Vector((0, 0, -0.8)), 20), ('4-lado', Vector((-17, -8, c.z * 0.55)), Vector((0, 0, c.z * 0.52)), 40)):
        cam.location = loc
        cam.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = lente
        sc.render.filepath = os.path.join(saida, f'monstro-{nome}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    r = a[a.index('--res') + 1].split('x') if '--res' in a else (1080, 1920)
    estudio(os.path.abspath(a[0]), (int(r[0]), int(r[1])), int(a[a.index('--amostras') + 1]) if '--amostras' in a else 48)
