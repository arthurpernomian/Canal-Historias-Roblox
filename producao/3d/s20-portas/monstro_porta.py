"""O monstro da terceira porta do S20 [usuário]: de costas num quarto escuro; a porta abre, só a cabeça vira 180 graus, rápido, e encara o Kromo.
O corpo fica parado. É o goblin preto do S18 (Srthebox, CC BY; esqueleto do goblin_rig.py). cabeca_vira(arm, graus) gira só o osso da cabeça.
Foto de teste: blender -b --python monstro_porta.py -- SAIDA [--res 540]"""
import math
import os
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 's18-corda'))
import goblin_rig as GR  # noqa: E402


def cabeca_vira(arm, graus, f=None):
    """Gira só a cabeça em torno do próprio eixo (o osso aponta para cima): 0 = de costas, 180 = encarando quem está atrás."""
    pb = arm.pose.bones['cabeca']
    pb.rotation_mode = 'XYZ'
    pb.rotation_euler.y = math.radians(graus)
    if f is not None:
        pb.keyframe_insert('rotation_euler', index=1, frame=f)


def _foto(saida, rx):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples = 'GPU', 64
    sc.render.resolution_x, sc.render.resolution_y = rx, rx * 16 // 9
    sc.view_settings.view_transform = 'AgX'
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.004, 0.004, 0.006, 1)
    objs, arm = GR.monta()
    GR.pose_parado(arm)
    bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
    chao = bpy.context.object
    m = bpy.data.materials.new('piso_escuro')
    m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.03, 0.025, 0.02, 1)
    chao.data.materials.append(m)
    l = bpy.data.lights.new('porta', 'AREA')                   # a luz da porta aberta, atrás da câmera: um retângulo quente
    l.shape, l.size, l.size_y, l.energy, l.color = 'RECTANGLE', 0.9, 2.0, 220, (1.0, 0.78, 0.55)
    lo = bpy.data.objects.new('porta', l)
    sc.collection.objects.link(lo)
    lo.location = (0, 3.2, 1.1)
    lo.rotation_euler = (V((0, 0, 1.2)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
    cd = bpy.data.cameras.new('c')
    cam = bpy.data.objects.new('c', cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cd.lens = 40
    cam.location = (0.25, 2.6, 1.55)
    cam.rotation_euler = (V((0, 0, 1.35)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    for i, g in enumerate((0, 90, 180)):
        cabeca_vira(arm, g)
        sc.render.filepath = os.path.join(saida, f'vira{i}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    _foto(os.path.abspath(a[0]), int(a[a.index('--res') + 1]) if '--res' in a else 540)
