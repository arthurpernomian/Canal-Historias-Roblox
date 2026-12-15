"""Retrato de conferência do estilo novo (antes de animar): Kromo e Nina no fim de tarde, chão molhado, contraluz.
Uso: blender -b --python retrato.py -- SAIDA_DIR [--res 540x960]"""
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo  # noqa: E402
import kromo_novo  # noqa: E402

estilo.instalar()
r6 = estilo.r6


def luz(nome, tipo, pos, alvo, energia, cor, tam=1.0):
    bpy.ops.object.light_add(type=tipo, location=pos)
    o = bpy.context.object
    o.name = nome
    o.data.energy, o.data.color = energia, cor
    if tipo == 'AREA':
        o.data.size = tam
    o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    return o


def mundo_tarde(cena):
    w = bpy.data.worlds.new('tarde')
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    co = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(co.outputs['Generated'], sep.inputs[0])
    sky = nt.nodes.new('ShaderNodeMapRange')
    sky.inputs['From Min'].default_value, sky.inputs['From Max'].default_value = -0.02, 0.45
    nt.links.new(sep.outputs['Z'], sky.inputs['Value'])
    sky.outputs['Fac'] if False else None
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (1.0, 0.45, 0.12, 1)
    ramp.color_ramp.elements[1].color = (0.18, 0.2, 0.35, 1)
    nt.links.new(sky.outputs['Result'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 2.5
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    vol.inputs['Density'].default_value = 0.004
    vol.inputs['Anisotropy'].default_value = 0.6
    nt.links.new(vol.outputs['Volume'], nt.nodes['World Output'].inputs['Volume'])
    cena.world = w


def main():
    argv = sys.argv[sys.argv.index('--') + 1:]
    saida = argv[0]
    res = argv[argv.index('--res') + 1] if '--res' in argv else '540x960'
    os.makedirs(saida, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cena = bpy.context.scene
    cena.render.engine = 'BLENDER_EEVEE'
    e = cena.eevee
    for k, v in (('taa_render_samples', 32), ('use_raytracing', True), ('use_shadows', True),
                 ('volumetric_tile_size', '4'), ('use_volumetric_shadows', True), ('use_fast_gi', True)):
        try:
            setattr(e, k, v)
        except (AttributeError, TypeError):
            pass
    cena.view_settings.view_transform = 'AgX'
    try:
        cena.view_settings.look = 'AgX - Punchy'
    except TypeError:
        pass
    L, A = (int(x) for x in res.split('x'))
    cena.render.resolution_x, cena.render.resolution_y = L, A
    mundo_tarde(cena)
    # chão molhado
    bpy.ops.mesh.primitive_plane_add(size=400)
    chao = bpy.context.object
    m = bpy.data.materials.new('chao')
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.03, 0.03, 0.035, 1)
    b.inputs['Roughness'].default_value = 0.06
    chao.data.materials.append(m)
    # luzes ao longe (viram bolhas desfocadas)
    for k in range(14):
        x = -30 + k * 4.7
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.35, location=(x, 45 + (k % 3) * 9, 2 + (k * 7 % 5)))
        lm = estilo.mat_cor(f'lamp{k}', '#ffb050', emissao=40, relevo=False)
        bpy.context.object.data.materials.append(lm)
    K = kromo_novo.kromo(base=(-1.6, 0, 0))
    N = r6.r6('nina', r6.roupa_nina(), '#f0b080', [estilo.sardas()], base=(1.7, 0.6, 0))
    r6.cabelo_nina(N)
    for J, g in ((K, 0.25), (N, -0.3)):
        J['raiz'].rotation_euler = (0, 0, g)
    r6.pose(K, 1, ombro_d=1.3, ombro_e=-0.1, quadril_d=0.08, cabeca=(0.05, 0.12))
    import boneco
    boneco.dedos(K, 1, 'd', 'aponta')
    boneco.dedos(K, 1, 'e', 'solta')
    r6.pose(N, 1, ombro_e=0.35, ombro_d=-0.15, quadril_d=0.15, cabeca=(0.0, -0.2))
    estilo.rosto(K, 1, 'aberto', 'sorriso')
    estilo.rosto(N, 1, 'aberto', 'sorriso')
    # luz: sol baixo atrás (contraluz dourada), uma chave quente de lado e um preenchimento azul
    sol = luz('sol', 'SUN', (0, 50, 6), (0, 0, 0), 6.0, (1.0, 0.62, 0.3))
    sol.rotation_euler = Vector((0.15, -1.0, -0.12)).to_track_quat('-Z', 'Y').to_euler()
    sol.data.angle = math.radians(1.5)
    luz('chave', 'AREA', (-7, -6, 8), (0, 0, 4), 900, (1.0, 0.78, 0.55), 4)
    luz('preench', 'AREA', (6, -9, 3), (0, 0, 4), 250, (0.55, 0.68, 1.0), 6)
    luz('aro', 'AREA', (0, 6, 9), (0, 0, 4.5), 1200, (1.0, 0.7, 0.4), 3)
    cd = bpy.data.cameras.new('cam')
    cd.lens = 50
    cd.sensor_fit, cd.sensor_width = 'VERTICAL', 36
    cd.dof.use_dof = True
    cd.dof.aperture_fstop = 1.8
    cam = bpy.data.objects.new('cam', cd)
    cena.collection.objects.link(cam)
    cena.camera = cam
    for nome, loc, alvo, foco in (('corpo', (-3.2, -15.0, 3.2), (-1.6, 0, 2.7), (-1.6, -0.6, 3.5)),
                                   ('dupla', (0.3, -16.5, 2.4), (0.0, 0, 3.3), (-1.6, 0, 4.6)),
                                   ('close', (-1.1, -6.2, 4.3), (-1.5, 0, 4.4), (-1.6, -0.6, 4.6))):
        cam.location = loc
        cam.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cd.dof.focus_distance = (Vector(foco) - Vector(loc)).length
        cena.render.filepath = os.path.join(os.path.abspath(saida), f'{nome}.png')
        bpy.ops.render.render(write_still=True)


main()
