"""Fotos do peixão para aprovar. Uso: blender -b --factory-startup --python foto_peixao.py -- SAIDA"""
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import peixao as PX  # noqa: E402

saida = sys.argv[sys.argv.index('--') + 1]
os.makedirs(saida, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
cena = bpy.context.scene
cena.render.engine = 'CYCLES'
cena.cycles.device = 'GPU'
pr = bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type = 'OPTIX'
pr.get_devices()
for d in pr.devices:
    d.use = True
cena.cycles.samples, cena.cycles.use_denoising = 48, True
cena.render.resolution_x, cena.render.resolution_y = 960, 720
cena.view_settings.view_transform = 'AgX'
w = bpy.data.worlds.new('ceu')
w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.45, 0.62, 0.85, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.8
cena.world = w
P = PX.peixao('peixao', (0, 0, 0))
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -2.2))
mar = bpy.context.object
m = PX.mat_liso('mar', (0.02, 0.18, 0.30), 0.08)
m.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 0.4
mar.data.materials.append(m)
sol = bpy.data.lights.new('sol', 'SUN')
sol.energy, sol.angle = 4.0, 0.05
so = bpy.data.objects.new('sol', sol)
cena.collection.objects.link(so)
so.rotation_euler = (math.radians(50), 0, math.radians(30))
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
cena.collection.objects.link(cam)
cena.camera = cam
cam.data.lens = 35
for i, (pos, alvo) in enumerate((((14, -10, 3), (0.5, 0, 0.4)), ((13, -3, 0.2), (2, 0, -0.3)), ((-6, -13, 6), (0, 0, 0.5)))):
    cam.location = pos
    d = Vector(alvo) - Vector(pos)
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cena.render.filepath = os.path.join(saida, f'peixe{i}.png')
    bpy.ops.render.render(write_still=True)
