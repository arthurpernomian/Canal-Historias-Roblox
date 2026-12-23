"""Teste da picaretada na parede (23/12/2026): um zumbi e uma múmia encostados no muro, vistos de lado e de 3/4.
blender -b --python teste_cava.py -- SAIDA [--d 3.0] [--res 540x960]"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import muro as MU  # noqa: E402
import perto as PE  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('saida')
ap.add_argument('--d', type=float, default=3.0)
ap.add_argument('--res', default='540x960')
a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
cena = bpy.context.scene
os.makedirs(PE.PASTA_ROSTOS, exist_ok=True)
PE.cenario(cena)
import gente16 as G16  # noqa: E402
for k, (t, x) in enumerate((('z1', 0.0), ('m1', 7.0))):
    (px, py), ang = MU.polar(x, a.d)
    J = PE._monstro(t, f'tc{k}', (px, py), math.pi + ang, cava=False)
    G16.anima_cava(J, fase=10 + k * 9)
cena.render.engine = 'CYCLES'
cena.cycles.device = 'GPU'
cena.cycles.samples = 16
cena.cycles.use_denoising = True
cena.view_settings.view_transform, cena.view_settings.look = 'AgX', 'AgX - Punchy'
pref = bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type = 'OPTIX'
pref.get_devices()
for d in pref.devices:
    d.use = d.type == 'OPTIX'
cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
os.makedirs(a.saida, exist_ok=True)
z = MU.altura(3, -50)
for nome, pos, mira, lente in (('lado', (24, -46, z + 4), (3, -44, z + 4), 30), ('tres4', (14, -66, z + 6), (3, -44, z + 4), 28)):
    MU.camera(cena, pos, mira, lente)
    for f in (10, 13, 18, 32, 38, 46):
        cena.frame_set(f)
        cena.render.filepath = os.path.join(a.saida, f'{nome}_{f:03d}.png')
        bpy.ops.render.render(write_still=True)
        print('FOTO', nome, f, flush=True)
