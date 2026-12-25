"""O monstro do S18 (escolhido em 24/12/2026 [usuário]: "O monstro é o número 4 para o s18, mas quero ele todo preto"):
"Goblin - Free Download" de Srthebox (https://sketchfab.com/3d-models/goblin-free-download-fb2e26dfec664561ab8e604d1081bf1d, CC BY),
fora do git (`kromo3d-cache/sketchfab/fb2e26dfec664561ab8e604d1081bf1d`).
Todo preto: a cor da textura sai, fica só o relevo (claro e escuro da textura guiam um pouco o brilho), pele brilhosa como borracha molhada.

Uso (foto para aprovar): blender -b --python goblin.py -- SAIDA_PASTA [--res 1080]
carrega() devolve (objetos novos, armadura ou None).
"""
import math
import os
import sys

import bpy
from mathutils import Vector as V

UID = 'fb2e26dfec664561ab8e604d1081bf1d'
ARQ = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-cache', 'sketchfab', UID, 'scene.gltf')
PRETO = float(os.environ.get('GOB_PRETO', '0.018'))     # o valor do preto (0 a 1)
DENTE = float(os.environ.get('GOB_DENTE', '0.62'))      # acima deste claro da textura vira marfim (dentes e unhas)


def _preto(m):
    """Cor da textura fora; o claro e o escuro dela viram só uma variação pequena do preto, para o relevo aparecer."""
    if not m.use_nodes:
        m.use_nodes = True
    nt = m.node_tree
    # o modelo vem "sem luz" (emissão da textura): refaz como material de verdade, guardando só a textura
    tex = next((n for n in nt.nodes if n.type == 'TEX_IMAGE'), None)
    for n in list(nt.nodes):
        if not tex or n.name != tex.name:
            nt.nodes.remove(n)
    sai = nt.nodes.new('ShaderNodeOutputMaterial')
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(b.outputs['BSDF'], sai.inputs['Surface'])
    m.surface_render_method = 'DITHERED'
    rampa = nt.nodes.new('ShaderNodeValToRGB')
    # o claro da textura (dentes, unhas) fica marfim; o resto vira preto com um fio de variação para o relevo
    el = rampa.color_ramp.elements
    el[0].color = (PRETO * 0.5, PRETO * 0.5, PRETO * 0.55, 1)
    el[1].position, el[1].color = DENTE, (PRETO * 2.2, PRETO * 2.0, PRETO * 2.0, 1)
    e3 = el.new(DENTE + 0.06)
    e3.color = (PRETO * 2.6, PRETO * 2.4, PRETO * 2.4, 1)   # dentes e unhas têm material próprio (gob_marfim)
    if tex:
        nt.links.new(tex.outputs['Color'], rampa.inputs['Fac'])   # cor vira claro e escuro sozinha
    else:
        rampa.inputs['Fac'].default_value = 0.5
    nt.links.new(rampa.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.55
    for k in ('Metallic', 'Subsurface Weight', 'Emission Strength'):
        if k in b.inputs and not b.inputs[k].links:
            b.inputs[k].default_value = 0.0
    if 'Specular IOR Level' in b.inputs:
        b.inputs['Specular IOR Level'].default_value = float(os.environ.get('GOB_BRILHO', '0.25'))


def carrega():
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=ARQ)
    novos = [o for o in bpy.data.objects if o not in antes]
    # 25/12/2026 [usuário]: "tira essa roupa da perna dele. deixe só o corpo": saem faixas, armaduras e o pano; ficam corpo, dentes e unhas
    tira = ('Icosphere', 'Arm_armor', 'Arm_bandages', 'Head_Armor', 'Leg_bandages', 'Loincloth')
    for o in list(novos):
        if o.name.startswith(tira):
            novos.remove(o)
            bpy.data.objects.remove(o, do_unlink=True)
    for m in {s.material for o in novos if o.type == 'MESH' for s in o.material_slots if s.material}:
        _preto(m)
    # dentes e unhas são peças separadas: marfim sujo, para o sorriso aparecer no corpo todo preto
    marfim = None
    for o in novos:
        if o.type == 'MESH' and o.name.split('_')[0] in ('Teeth', 'Nails'):
            if not marfim:
                marfim = bpy.data.materials.new('gob_marfim')
                marfim.use_nodes = True
                b = next(n for n in marfim.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
                b.inputs['Base Color'].default_value = (0.55, 0.49, 0.38, 1)
                b.inputs['Roughness'].default_value = 0.3
            o.data.materials.clear()
            o.data.materials.append(marfim)
    arm = next((o for o in novos if o.type == 'ARMATURE'), None)
    return novos, arm


def _pontos(novos):
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in novos:
        if o.type != 'MESH':
            continue
        oe = o.evaluated_get(dg)
        me = oe.to_mesh()
        pts += [o.matrix_world @ v.co for v in list(me.vertices)[::5]]
        oe.to_mesh_clear()
    return pts


def _estudio(saida, rx):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples = 'GPU', 96
    sc.render.resolution_x, sc.render.resolution_y = rx, rx * 16 // 9
    sc.view_settings.view_transform = 'AgX'
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.03, 0.035, 0.045, 1)
    novos, arm = carrega()
    sc.frame_set(1)
    pts = _pontos(novos)
    mn = V([min(p[i] for p in pts) for i in range(3)])
    mx = V([max(p[i] for p in pts) for i in range(3)])
    print('MEDIDA', tuple(round(x, 3) for x in mn), tuple(round(x, 3) for x in mx), 'arm', arm and arm.name,
          'shape', [o.name for o in novos if o.type == 'MESH' and o.data.shape_keys], flush=True)
    if arm:
        print('OSSOS', [b.name for b in arm.data.bones][:80], flush=True)
    h = mx.z - mn.z
    centro = (mn + mx) / 2
    # frente: o lado com mais pontos na cabeça; câmera em -Y (o glTF costuma olhar para +Y no Blender? testamos as duas)
    cab = V((centro.x, centro.y, mn.z + h * 0.88))
    for nm, d, en in (('k', V((-0.7, -1, 0.6)), 900), ('r', V((0.8, 0.6, 0.7)), 700), ('f', V((0.4, -1, -0.1)), 250)):
        l = bpy.data.lights.new(nm, 'AREA')
        l.energy, l.size = en * h * h / 30, h * 0.6
        o = bpy.data.objects.new(nm, l)
        sc.collection.objects.link(o)
        o.location = centro + d * h * 1.3
        o.rotation_euler = (centro - o.location).to_track_quat('-Z', 'Y').to_euler()
    cd = bpy.data.cameras.new('c')
    cam = bpy.data.objects.new('c', cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cd.lens = 50
    vistas = ((centro + V((0.15, -1, 0.05)) * h * 1.9, centro), (centro + V((0.15, 1, 0.05)) * h * 1.9, centro),
              (cab + V((0.1, -1, 0.0)) * h * 0.45, cab), (cab + V((0.1, 1, 0.0)) * h * 0.45, cab))
    for i, (loc, mira) in enumerate(vistas):
        cam.location = loc
        cam.rotation_euler = (mira - loc).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(saida, f'gob{i}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    rx = int(a[a.index('--res') + 1].split('x')[0]) if '--res' in a else 540
    _estudio(os.path.abspath(a[0]), rx)
