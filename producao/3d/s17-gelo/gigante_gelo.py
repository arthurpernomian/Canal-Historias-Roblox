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
    vidro.inputs['Base Color'].default_value = (0.25, 0.6, 1.0, 1)
    vidro.inputs['Transmission Weight'].default_value = 1.0
    vidro.inputs['Roughness'].default_value = 0.06
    vidro.inputs['IOR'].default_value = 1.2
    luz = nt.nodes.new('ShaderNodeEmission')
    luz.inputs['Color'].default_value = (0.25, 0.7, 1.0, 1)
    fr = nt.nodes.new('ShaderNodeLayerWeight')
    fr.inputs['Blend'].default_value = 0.2
    tc, vor = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeTexVoronoi')
    vor.inputs['Scale'].default_value = 0.6
    nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
    veio = nt.nodes.new('ShaderNodeMapRange')
    veio.inputs['From Min'].default_value, veio.inputs['From Max'].default_value = 0.0, 0.08
    veio.inputs['To Min'].default_value, veio.inputs['To Max'].default_value = 1.2, 0.0
    nt.links.new(vor.outputs['Distance'], veio.inputs['Value'])
    soma = nt.nodes.new('ShaderNodeMath')
    soma.operation = 'ADD'
    nt.links.new(fr.outputs['Facing'], soma.inputs[0])
    nt.links.new(veio.outputs['Result'], soma.inputs[1])
    forca = nt.nodes.new('ShaderNodeMath')
    forca.operation = 'MULTIPLY'
    nt.links.new(soma.outputs[0], forca.inputs[0])
    forca.inputs[1].default_value = 5.0
    nt.links.new(forca.outputs[0], luz.inputs['Strength'])
    add = nt.nodes.new('ShaderNodeAddShader')
    nt.links.new(vidro.outputs[0], add.inputs[0])
    nt.links.new(luz.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], saida.inputs['Surface'])
    return m


def _bloco(bm, centro, tam, giro=(0, 0, 0), afina=1.0, afina_y=None):
    """Bloco com o alto `afina` vezes mais estreito que a base (em x; em y usa `afina_y`, ou o mesmo): dá a silhueta de armadura."""
    from mathutils import Euler
    r = bmesh.ops.create_cube(bm, size=1.0)
    rot = Euler(giro).to_matrix()
    ay = afina if afina_y is None else afina_y
    for v in r['verts']:
        kx, ky = (afina, ay) if v.co.z > 0 else (1.0, 1.0)
        v.co = rot @ V((v.co.x * tam[0] * kx, v.co.y * tam[1] * ky, v.co.z * tam[2])) + V(centro)
    return r['verts']


def _cacho(bm, r, base, direcao, n, comp, raio, abre=0.5):
    """Um cacho de cristais pontudos saindo do mesmo ponto, abertos em leque."""
    d = V(direcao).normalized()
    for _ in range(n):
        dd = (d + V((r.uniform(-abre, abre), r.uniform(-abre, abre), r.uniform(-abre, abre)))).normalized()
        k = r.uniform(0.55, 1.0)
        _espinho(bm, V(base) + V((r.uniform(-raio, raio), r.uniform(-raio, raio), 0)), dd, comp * k, raio * 0.55 * k, 6)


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
    """Monta o gigante em volta de `centro` (os pés do homem rico). Devolve o objeto (uma malha só, com chanfro).
    Versão 2 (23/12/2026): silhueta de guerreiro, peito em V com placas de armadura, cristais em cacho nos ombros, costas e antebraços,
    elmo comprido com queixo, fenda dos olhos e coroa de chifres puxados para trás."""
    r = random.Random(semente)
    h = altura
    bm = bmesh.new()
    c = V(centro)
    # tronco em V: largo nos ombros, fino na cintura, que some na névoa
    _bloco(bm, c + V((0, 2, h * 0.31)), (h * 0.30, h * 0.20, h * 0.30), afina=1.55, afina_y=1.15)
    _bloco(bm, c + V((0, 2, h * 0.10)), (h * 0.24, h * 0.17, h * 0.14), afina=1.25)
    # peitoral em duas placas inclinadas, e as costelas da armadura em camadas
    for s in (-1, 1):
        _bloco(bm, c + V((s * h * 0.11, -h * 0.09, h * 0.39)), (h * 0.20, h * 0.05, h * 0.13), (0.18, s * 0.10, s * 0.06), afina=0.85)
        for k in range(3):
            _bloco(bm, c + V((s * h * (0.15 - k * 0.012), -h * (0.075 - k * 0.004), h * (0.29 - k * 0.055))),
                   (h * (0.12 - k * 0.01), h * 0.035, h * 0.035), (0.05, 0, s * (0.35 + k * 0.05)))
    _bloco(bm, c + V((0, -h * 0.095, h * 0.255)), (h * 0.07, h * 0.03, h * 0.19), afina=0.6)              # a quilha no meio do peito
    # cinto de placas
    _bloco(bm, c + V((0, -h * 0.02, h * 0.155)), (h * 0.30, h * 0.20, h * 0.04))
    # ombros: ombreira em 3 lâminas sobrepostas e um cacho de cristais
    for s in (-1, 1):
        for k in range(3):
            _bloco(bm, c + V((s * h * (0.33 + k * 0.03), 2, h * (0.50 - k * 0.045))), (h * (0.22 - k * 0.02), h * (0.24 - k * 0.02), h * 0.05),
                   (0, s * (0.35 + k * 0.12), 0))
        _cacho(bm, r, c + V((s * h * 0.36, 2 + h * 0.03, h * 0.52)), (s * 0.5, 0.25, 1), 6, h * 0.16, h * 0.035, 0.45)
        # braço: o de cima desce do ombro, o antebraço vem para a frente; protetor de antebraço com cristais
        _bloco(bm, c + V((s * h * 0.42, 2, h * 0.33)), (h * 0.12, h * 0.12, h * 0.22), (0.15, s * 0.15, 0), afina=0.85)
        _bloco(bm, c + V((s * h * 0.45, -h * 0.10, h * 0.20)), (h * 0.13, h * 0.26, h * 0.12), (0.30, 0, s * -0.06), afina=1.15)
        _cacho(bm, r, c + V((s * h * 0.50, -h * 0.08, h * 0.25)), (s * 1, 0.6, 0.6), 4, h * 0.09, h * 0.02, 0.3)
        mao = c + V((s * h * 0.45, -h * 0.27, h * 0.21))
        _bloco(bm, mao, (h * 0.15, h * 0.10, h * 0.12), (0.2, 0, 0))
        for k in range(4):                                                   # as garras, curvas para baixo
            _espinho(bm, mao + V((s * (k - 1.5) * h * 0.034, -h * 0.045, -h * 0.01)), (0, -1, -0.55), h * 0.09, h * 0.018, 5)
    # costas: uma crista de cristais grandes atrás dos ombros (a silhueta de longe)
    for k in range(7):
        a = math.pi * (0.1 + 0.8 * k / 6)
        _espinho(bm, c + V((math.cos(a) * h * 0.28, 2 + h * 0.14, h * 0.42 + math.sin(a) * h * 0.06)),
                 (math.cos(a) * 0.7, 0.55, 1), h * (0.18 + 0.10 * math.sin(a)), h * 0.035, 6)
    # pescoço, elmo comprido com queixo, viseira com a fenda dos olhos, coroa de chifres puxados para trás
    _bloco(bm, c + V((0, 2, h * 0.535)), (h * 0.13, h * 0.13, h * 0.08))
    _bloco(bm, c + V((0, 1, h * 0.645)), (h * 0.21, h * 0.21, h * 0.17), afina=0.88)
    _bloco(bm, c + V((0, -h * 0.03, h * 0.565)), (h * 0.12, h * 0.12, h * 0.06), (0.25, 0, 0), afina=1.3)        # o queixo
    for s in (-1, 1):
        _bloco(bm, c + V((s * h * 0.05, -h * 0.098, h * 0.655)), (h * 0.075, h * 0.03, h * 0.035), (0, 0, s * -0.18))  # a viseira em asa
    for k in range(7):
        a = math.pi * (0.12 + 0.76 * k / 6)
        alto = math.sin(a)
        _espinho(bm, c + V((math.cos(a) * h * 0.10, 1 + h * 0.02, h * 0.725)), (math.cos(a) * 0.6, 0.65, 1),
                 h * (0.12 + 0.17 * alto * alto), h * 0.028, 6)
    me = bpy.data.meshes.new('gigante_gelo')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_espirito())
    o = bpy.data.objects.new('gigante_gelo', me)
    cena.collection.objects.link(o)
    bv = o.modifiers.new('chanfro', 'BEVEL')
    bv.width, bv.segments = h * 0.006, 1        # chanfro de um corte: faceta de cristal
    # os olhos acesos
    for s in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=h * 0.018, location=c + V((s * h * 0.048, -h * 0.112, h * 0.637)))
        olho = bpy.context.object
        olho.scale = (1.9, 0.5, 0.45)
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
    vol.inputs['Density'].default_value = 0.012
    vol.inputs['Emission Color'].default_value = (0.3, 0.7, 1.0, 1)
    vol.inputs['Emission Strength'].default_value = 0.08
    nt.links.new(vol.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    nv.data.materials.append(mv)
    l = bpy.data.lights.new('luz_gigante', 'POINT')                    # o gigante ilumina a sala de azul
    l.energy, l.color, l.shadow_soft_size = 120000, (0.4, 0.75, 1.0), h * 0.3
    lo = bpy.data.objects.new('luz_gigante', l)
    lo.location = c + V((0, -h * 0.4, h * 0.45))
    cena.collection.objects.link(lo)
    return o


def golem(cena, centro, altura=46.0, giro_z=0.0):
    """O gigante de gelo pronto [usuário, 23/12/2026: "A armadura de gelo tem que parecer gelo mesmo"; escolheu o modelo 2]: "Icy Snow Golem with
    Frozen Spikes" (Pigcraft, Sketchfab, CC BY), preparado pelo preparar_golem.py. Fica de pé em `centro`, com `altura` unidades, virado para -y
    (mais `giro_z`). O material do modelo (textura de gelo) fica; ganha um brilho azul fraco por dentro e nas bordas. Devolve o objeto."""
    import os
    arq = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 's17', 'golem.blend')
    with bpy.data.libraries.load(arq) as (de, para):
        para.objects = ['golem_gelo']
    o = para.objects[0]
    cena.collection.objects.link(o)
    alto = o.dimensions.z
    o.scale = (altura / alto,) * 3
    o.rotation_mode = 'XYZ'                                    # o glTF vem em quaternion
    o.rotation_euler = (0, 0, math.pi / 2 + giro_z)          # o modelo vem olhando para -x
    o.location = V(centro)
    for m in o.data.materials:
        b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if b is None:
            continue
        b.inputs['Subsurface Weight'].default_value = 0.35
        b.inputs['Subsurface Radius'].default_value = (0.4, 0.8, 1.6)
        b.inputs['Subsurface Scale'].default_value = altura * 0.01
        b.inputs['Coat Weight'].default_value = 0.6
        b.inputs['Coat Roughness'].default_value = 0.08
        b.inputs['Emission Color'].default_value = (0.3, 0.7, 1.0, 1)
        b.inputs['Emission Strength'].default_value = 0.15
    return o
