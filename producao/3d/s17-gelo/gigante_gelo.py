"""S17: o gigante de gelo [usuário, 22/12/2026: "vai ser como se o poder tivesse tomado conta dele e em volta vai criar um gigante de gelo estilo
o susano de naruto. ele consegue controlar o gelo como se fosse o seu brinquedo"].

Desenho nosso (sem copiar o personagem com dono): um guerreiro de gelo translúcido do peito para cima, saindo de uma névoa gelada, em blocos
chanfrados como os bonecos do canal; ombreiras de cristais pontudos, braços enormes com mãos de garra, elmo com coroa de chifres de gelo e
olhos acesos. O homem rico flutua dentro do peito dele, segurando o cristal. `forma(t)` liga o gigante aos poucos (0 = nada, 1 = inteiro):
ele cresce de baixo para cima.
"""
import math
import random

import bpy
import bmesh
from mathutils import Vector as V


def mat_espirito(nome='gelo_espirito'):
    """Gelo de espírito: azul translúcido, com luz própria mais forte nas bordas (fresnel) e veios claros por dentro."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL':
            nt.nodes.remove(n)
    saida = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    vidro = nt.nodes.new('ShaderNodeBsdfPrincipled')
    vidro.inputs['Base Color'].default_value = (0.45, 0.8, 1.0, 1)
    vidro.inputs['Transmission Weight'].default_value = 0.9
    vidro.inputs['Roughness'].default_value = 0.15
    vidro.inputs['IOR'].default_value = 1.2
    luz = nt.nodes.new('ShaderNodeEmission')
    luz.inputs['Color'].default_value = (0.35, 0.75, 1.0, 1)
    fr = nt.nodes.new('ShaderNodeLayerWeight')
    fr.inputs['Blend'].default_value = 0.35
    tc, vor = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeTexVoronoi')
    vor.inputs['Scale'].default_value = 0.6
    nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
    veio = nt.nodes.new('ShaderNodeMapRange')
    veio.inputs['From Min'].default_value, veio.inputs['From Max'].default_value = 0.0, 0.08
    veio.inputs['To Min'].default_value, veio.inputs['To Max'].default_value = 0.8, 0.0
    nt.links.new(vor.outputs['Distance'], veio.inputs['Value'])
    soma = nt.nodes.new('ShaderNodeMath')
    soma.operation = 'ADD'
    nt.links.new(fr.outputs['Facing'], soma.inputs[0])
    nt.links.new(veio.outputs['Result'], soma.inputs[1])
    forca = nt.nodes.new('ShaderNodeMath')
    forca.operation = 'MULTIPLY'
    nt.links.new(soma.outputs[0], forca.inputs[0])
    forca.inputs[1].default_value = 3.0
    nt.links.new(forca.outputs[0], luz.inputs['Strength'])
    add = nt.nodes.new('ShaderNodeAddShader')
    nt.links.new(vidro.outputs[0], add.inputs[0])
    nt.links.new(luz.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], saida.inputs['Surface'])
    return m


def _bloco(bm, centro, tam, giro=(0, 0, 0)):
    from mathutils import Euler
    r = bmesh.ops.create_cube(bm, size=1.0)
    rot = Euler(giro).to_matrix()
    for v in r['verts']:
        v.co = rot @ V((v.co.x * tam[0], v.co.y * tam[1], v.co.z * tam[2])) + V(centro)
    return r['verts']


def _espinho(bm, base, direcao, comp, raio, lados=5):
    d = V(direcao).normalized()
    a = d.orthogonal().normalized()
    b = d.cross(a)
    anel = [bm.verts.new(V(base) + (a * math.cos(2 * math.pi * i / lados) + b * math.sin(2 * math.pi * i / lados)) * raio) for i in range(lados)]
    ponta = bm.verts.new(V(base) + d * comp)
    for i in range(lados):
        bm.faces.new((anel[i], anel[(i + 1) % lados], ponta))
    bm.faces.new(list(reversed(anel)))


def gigante(cena, centro, altura=46.0, semente=17):
    """Monta o gigante em volta de `centro` (os pés do homem rico). Devolve o objeto (uma malha só, com chanfro)."""
    r = random.Random(semente)
    h = altura
    bm = bmesh.new()
    c = V(centro)
    # tronco largo e cintura que some na névoa
    _bloco(bm, c + V((0, 2, h * 0.30)), (h * 0.42, h * 0.22, h * 0.34))
    _bloco(bm, c + V((0, 2, h * 0.08)), (h * 0.30, h * 0.18, h * 0.16))
    for s in (-1, 1):                                                   # o peitoral em placas
        _bloco(bm, c + V((s * h * 0.10, -h * 0.085, h * 0.36)), (h * 0.17, h * 0.05, h * 0.14), (0.1, 0, s * 0.08))
    for k in range(4):                                                  # a barriga em gomos
        _bloco(bm, c + V((0, -h * 0.07, h * (0.22 - k * 0.045))), (h * 0.2 - k * h * 0.012, h * 0.04, h * 0.035))
    # ombreiras com cristais pontudos
    for s in (-1, 1):
        _bloco(bm, c + V((s * h * 0.30, 2, h * 0.47)), (h * 0.2, h * 0.22, h * 0.1), (0, s * 0.25, 0))
        for k in range(5):
            _espinho(bm, c + V((s * (h * 0.24 + k * h * 0.025), 2 + r.uniform(-h * 0.06, h * 0.06), h * 0.51)),
                     (s * r.uniform(0.3, 0.9), r.uniform(-0.3, 0.3), 1), h * r.uniform(0.08, 0.16), h * 0.025)
        # braço grosso dobrado para a frente, mão de garra aberta
        _bloco(bm, c + V((s * h * 0.36, 2, h * 0.30)), (h * 0.13, h * 0.13, h * 0.26), (0.15, s * 0.12, 0))
        _bloco(bm, c + V((s * h * 0.38, -h * 0.12, h * 0.16)), (h * 0.12, h * 0.26, h * 0.11), (0.25, 0, 0))
        mao = c + V((s * h * 0.38, -h * 0.28, h * 0.17))
        _bloco(bm, mao, (h * 0.14, h * 0.08, h * 0.10))
        for k in range(4):
            _espinho(bm, mao + V((s * (k - 1.5) * h * 0.03, -h * 0.03, h * 0.04)), (0, -1, 0.4), h * 0.08, h * 0.018, 4)
    # pescoço, elmo e coroa de chifres de gelo
    _bloco(bm, c + V((0, 2, h * 0.48)), (h * 0.34, h * 0.2, h * 0.07))             # o alto do peito, que liga os ombros
    _bloco(bm, c + V((0, 2, h * 0.53)), (h * 0.16, h * 0.15, h * 0.12))            # o pescoço encostado na cabeça (antes ela flutuava)
    _bloco(bm, c + V((0, 1, h * 0.66)), (h * 0.2, h * 0.2, h * 0.17))
    _bloco(bm, c + V((0, -h * 0.095, h * 0.62)), (h * 0.17, h * 0.03, h * 0.06))         # a viseira
    for k in range(7):
        a = math.pi * (0.15 + 0.7 * k / 6)
        _espinho(bm, c + V((math.cos(a) * h * 0.09, 1 + math.sin(a) * h * 0.02, h * 0.74)), (math.cos(a) * 0.7, 0.2, 1), h * (0.10 + 0.08 * math.sin(a)), h * 0.02)
    me = bpy.data.meshes.new('gigante_gelo')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_espirito())
    o = bpy.data.objects.new('gigante_gelo', me)
    cena.collection.objects.link(o)
    bv = o.modifiers.new('chanfro', 'BEVEL')
    bv.width, bv.segments = h * 0.008, 2
    # os olhos acesos
    for s in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=h * 0.018, location=c + V((s * h * 0.05, -h * 0.112, h * 0.635)))
        olho = bpy.context.object
        olho.scale = (1.6, 0.6, 0.7)
        m = bpy.data.materials.new('olho_gelo')
        m.use_nodes = True
        b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Emission Color'].default_value = (0.7, 0.95, 1.0, 1)
        b.inputs['Emission Strength'].default_value = 25.0
        olho.data.materials.append(m)
        olho.parent = o
    # a névoa gelada da cintura para baixo
    bpy.ops.mesh.primitive_cylinder_add(radius=h * 0.38, depth=h * 0.22, location=c + V((0, 2, h * 0.06)))
    nv = bpy.context.object
    mv = bpy.data.materials.new('nevoa_gelo')
    mv.use_nodes = True
    nt = mv.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value = (0.7, 0.9, 1.0, 1)
    vol.inputs['Density'].default_value = 0.06
    vol.inputs['Emission Color'].default_value = (0.3, 0.7, 1.0, 1)
    vol.inputs['Emission Strength'].default_value = 0.15
    nt.links.new(vol.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    nv.data.materials.append(mv)
    l = bpy.data.lights.new('luz_gigante', 'POINT')                    # o gigante ilumina a sala de azul
    l.energy, l.color, l.shadow_soft_size = 120000, (0.4, 0.75, 1.0), h * 0.3
    lo = bpy.data.objects.new('luz_gigante', l)
    lo.location = c + V((0, -h * 0.4, h * 0.45))
    cena.collection.objects.link(lo)
    return o
