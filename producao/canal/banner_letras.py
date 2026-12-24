"""As letras do teste 4 do banner: KROMOVERSO em blocos 3D grossos, no estilo das letras de jogo de blocos (cada letra um pouco torta, os O
inclinados, borda chanfrada, contorno escuro), fundo transparente 2560x1440. Não é o logotipo do Roblox (marca registrada): é o mesmo jeito.
Uso: blender -b --python banner_letras.py -- SAIDA.png"""
import math
import os
import sys

import bpy
from mathutils import Vector

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
saida = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
c = bpy.context.scene
fonte = bpy.data.fonts.load(os.path.join(RAIZ, 'ferramentas', 'fontes', 'Anton-Regular.ttf'))
branco = bpy.data.materials.new('letra')
branco.use_nodes = True
b = branco.node_tree.nodes['Principled BSDF']
b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = (0.95, 0.96, 0.95, 1), 0.35
lado = bpy.data.materials.new('lado')
lado.use_nodes = True
lb = lado.node_tree.nodes['Principled BSDF']
lb.inputs['Base Color'].default_value, lb.inputs['Roughness'].default_value = (0.05, 0.32, 0.12, 1), 0.5
giros = {'K': -3, 'R': 2, 'O': 15, 'M': -2, 'V': 3, 'E': -3, 'S': 4}
x = 0.0
letras = []
for i, ch in enumerate('KROMOVERSO'):
    bpy.ops.object.text_add(location=(x, 0, 0), rotation=(math.pi / 2, 0, 0))
    t = bpy.context.object
    t.data.body, t.data.font = ch, fonte
    t.data.extrude, t.data.bevel_depth, t.data.bevel_resolution = 0.16, 0.035, 3
    t.data.align_x, t.data.align_y = 'CENTER', 'CENTER'
    t.data.materials.append(branco)
    t.data.materials.append(lado)
    t.data.bevel_mode = 'ROUND'
    bpy.context.view_layer.update()
    larg = t.dimensions.x
    t.location.x = x + larg / 2
    gr = giros.get(ch, 0) * (1 if i % 2 == 0 else -1) if ch != 'O' else 15
    t.rotation_euler.y = math.radians(gr)
    t.location.z = 0.04 * math.sin(i * 1.7)
    x += larg + 0.07
    letras.append(t)
for t in letras:                                                       # o lado e o chanfro escuros (material 2), a frente branca
    bpy.context.view_layer.objects.active = t
    t.select_set(True)
    t.data.materials[0], t.data.materials[1] = branco, lado
    t.location.x -= x / 2
    bpy.ops.object.convert(target='MESH')
    for p in t.data.polygons:
        p.material_index = 0 if p.normal.z > 0.9 else 1                   # a normal é local: a frente da letra é +z
    t.select_set(False)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
c.collection.objects.link(cam)
c.camera = cam
cam.data.type, cam.data.ortho_scale = 'ORTHO', x * 1.8
cam.location, cam.rotation_euler = (0, -10, 0.0), (math.radians(90), 0, 0)
for nome, rot, en in (('chave', (math.radians(50), math.radians(-20), math.radians(-30)), 3.5), ('apoio', (math.radians(70), math.radians(30), math.radians(40)), 1.5)):
    l = bpy.data.objects.new(nome, bpy.data.lights.new(nome, 'SUN'))
    l.data.energy = en
    c.collection.objects.link(l)
    l.rotation_euler = rot
c.world = bpy.data.worlds.new('w')
c.world.use_nodes = True
c.world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
c.render.engine = 'BLENDER_EEVEE'
c.render.film_transparent = True
c.render.resolution_x, c.render.resolution_y = 2560, 1440
c.render.image_settings.color_mode = 'RGBA'
c.view_settings.view_transform = 'Standard'
c.render.filepath = saida
bpy.ops.render.render(write_still=True)
