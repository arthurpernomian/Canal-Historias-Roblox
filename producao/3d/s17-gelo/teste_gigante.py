"""S17: foto de teste do gigante de gelo, sozinho, num chão neutro, com o homem rico nos pés.

blender -b --python teste_gigante.py -- SAIDA [--res 540x960] [--amostras 24]
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's16-mumias')]
import muro as MU  # noqa: E402
import gigante_gelo as GG  # noqa: E402

VISTAS = {
    '1-baixo': ((0, -70, 4), (0, 0, 26), 24),
    '2-frente': ((0, -110, 22), (0, 0, 22), 35),
    '3-lado': ((-70, -70, 18), (0, 0, 22), 30),
}


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=600)
    chao = bpy.context.object
    m = bpy.data.materials.new('chao')
    m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.12, 0.13, 0.16, 1)
    chao.data.materials.append(m)
    if os.environ.get('S17_GIGANTE') == 'golem':
        GG.golem(cena, (0, 0, 0), altura=60)
    else:
        GG.gigante(cena, (0, 0, 0))
    w = bpy.data.worlds.new('ceu')
    cena.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.04, 0.06, 0.10, 1)
    sol = bpy.data.objects.new('sol', bpy.data.lights.new('sol', 'SUN'))
    sol.data.energy = 1.5
    sol.rotation_euler = (math.radians(50), 0, math.radians(30))
    cena.collection.objects.link(sol)
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'GPU'
    cena.cycles.use_denoising = True
    cena.view_settings.view_transform, cena.view_settings.look = 'AgX', 'AgX - Punchy'
    pref = bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type = 'OPTIX'
    pref.get_devices()
    for d in pref.devices:
        d.use = d.type == 'OPTIX'
    return cena


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--res', default='540x960')
    ap.add_argument('--amostras', type=int, default=24)
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    cena = monta()
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    os.makedirs(a.saida, exist_ok=True)
    for nome, (pos, mira, lente) in VISTAS.items():
        MU.camera(cena, pos, mira, lente)
        cena.render.filepath = os.path.join(a.saida, nome + '.png')
        import time; t0 = time.time()
        bpy.ops.render.render(write_still=True)
        print('FOTO', nome, round(time.time() - t0, 1), 's', flush=True)
