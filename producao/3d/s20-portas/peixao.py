"""O peixão de blocos do S20: do tamanho do navio, corpo em bloco chanfrado com escamas de verdade (relevo e brilho de molhado), barriga clara,
boca enorme com fileiras de dentes, olhos amarelos de pupila fina, nadadeiras com espinhos. A mandíbula é uma peça própria (abre com rotation_euler.y).
Uso: P = peixao('peixao', (x, y, z), esc=1.0, giro=0.0); P['raiz'] move e gira tudo; P['boca'] é a mandíbula."""
import math

import bpy
from mathutils import Vector

V = Vector


def _no(nt, tipo, x, y, **k):
    n = nt.nodes.new(tipo)
    n.location = (x, y)
    for a, v in k.items():
        setattr(n, a, v)
    return n


def mat_escama(nome, topo, barriga, esc=1.3):
    """Escamas: Voronoi nas coordenadas do objeto (bordas escuras e relevo), azul-petróleo em cima e claro na barriga, molhado."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    bs = nt.nodes['Principled BSDF']
    tc = _no(nt, 'ShaderNodeTexCoord', -1200, 0)
    mp = _no(nt, 'ShaderNodeMapping', -1000, 0)
    mp.inputs['Scale'].default_value = (esc, esc * 1.4, esc * 1.4)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    vo = _no(nt, 'ShaderNodeTexVoronoi', -800, 100)
    vo.feature = 'DISTANCE_TO_EDGE'
    nt.links.new(mp.outputs['Vector'], vo.inputs['Vector'])
    borda = _no(nt, 'ShaderNodeValToRGB', -580, 100)
    borda.color_ramp.elements[0].position, borda.color_ramp.elements[1].position = 0.0, 0.12
    nt.links.new(vo.outputs['Distance'], borda.inputs['Fac'])
    sx = _no(nt, 'ShaderNodeSeparateXYZ', -800, -200)
    nt.links.new(tc.outputs['Object'], sx.inputs['Vector'])
    mr = _no(nt, 'ShaderNodeMapRange', -580, -200)
    mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = -0.55, 0.15
    nt.links.new(sx.outputs['Z'], mr.inputs['Value'])
    cor = _no(nt, 'ShaderNodeMix', -360, -100, data_type='RGBA')
    cor.inputs['A'].default_value = (*barriga, 1)
    cor.inputs['B'].default_value = (*topo, 1)
    nt.links.new(mr.outputs['Result'], cor.inputs['Factor'])
    escuro = _no(nt, 'ShaderNodeMix', -160, 0, data_type='RGBA', blend_type='MULTIPLY')
    escuro.inputs['Factor'].default_value = 0.85
    nt.links.new(cor.outputs['Result'], escuro.inputs['A'])
    nt.links.new(borda.outputs['Color'], escuro.inputs['B'])
    nt.links.new(escuro.outputs['Result'], bs.inputs['Base Color'])
    bp = _no(nt, 'ShaderNodeBump', -160, -300)
    bp.inputs['Strength'].default_value = 0.55
    nt.links.new(vo.outputs['Distance'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], bs.inputs['Normal'])
    bs.inputs['Roughness'].default_value = 0.28
    bs.inputs['Coat Weight'].default_value = 0.35
    return m


def mat_liso(nome, cor, rug=0.4, emite=0.0):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*cor, 1)
    bs.inputs['Roughness'].default_value = rug
    if emite:
        bs.inputs['Emission Color'].default_value = (*cor, 1)
        bs.inputs['Emission Strength'].default_value = emite
    return m


def _bloco(nome, tam, pos, m, pai, chanfro=0.18, afina=None, giro=(0, 0, 0)):
    """Bloco chanfrado; afina=(fy, fz) estreita a ponta -X (para o rabo)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    o = bpy.context.object
    o.name = nome
    for v in o.data.vertices:
        v.co.x, v.co.y, v.co.z = v.co.x * tam[0], v.co.y * tam[1], v.co.z * tam[2]
        if afina and v.co.x < 0:
            v.co.y *= afina[0]
            v.co.z *= afina[1]
    o.data.materials.append(m)
    b = o.modifiers.new('ch', 'BEVEL')
    b.width, b.segments, b.limit_method = chanfro, 4, 'ANGLE'
    o.modifiers.new('ws', 'WEIGHTED_NORMAL')
    bpy.ops.object.shade_smooth()
    o.parent = pai
    o.location, o.rotation_euler = pos, giro
    return o


def _forma(nome, tipo, pos, m, pai, esc=(1, 1, 1), giro=(0, 0, 0), **k):
    f = {'esfera': bpy.ops.mesh.primitive_uv_sphere_add, 'cone': bpy.ops.mesh.primitive_cone_add, 'cilindro': bpy.ops.mesh.primitive_cylinder_add}[tipo]
    f(location=(0, 0, 0), **k)
    o = bpy.context.object
    o.name = nome
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    o.parent = pai
    o.location, o.rotation_euler, o.scale = pos, giro, esc
    return o


def _dentes(nome, pai, x0, x1, z, larg, para_cima, m, n=9):
    """Uma fileira de dentes em U seguindo a boca: frente e os dois lados."""
    pts = [(x1, larg * (2 * i / (n - 1) - 1)) for i in range(n)]
    for s in (-1, 1):
        pts += [(x1 - (x1 - x0) * (j + 1) / 6, s * larg) for j in range(6)]
    for i, (x, y) in enumerate(pts):
        h = 0.55 + 0.25 * ((i * 7) % 3) / 2
        _forma(f'{nome}_dente{i}', 'cone', (x, y, z + (h / 2 if para_cima else -h / 2)), m, pai, giro=(0 if para_cima else math.pi, 0, 0),
               vertices=8, radius1=0.17, radius2=0.0, depth=h)


def peixao(nome='peixao', pos=(0, 0, 0), esc=1.0, giro=0.0):
    raiz = bpy.data.objects.new(nome + '_raiz', None)
    bpy.context.scene.collection.objects.link(raiz)
    pele = mat_escama('escama_' + nome, (0.015, 0.09, 0.13), (0.55, 0.60, 0.50))
    fin = mat_escama('escama_fin_' + nome, (0.02, 0.10, 0.14), (0.20, 0.32, 0.34), 4.0)
    boca_m = mat_liso('boca_' + nome, (0.30, 0.03, 0.05), 0.35)
    dente_m = mat_liso('dente_' + nome, (0.93, 0.89, 0.74), 0.25)
    olho_m = mat_liso('olho_' + nome, (1.0, 0.72, 0.05), 0.12, 0.6)
    pup_m = mat_liso('pupila_' + nome, (0.01, 0.01, 0.01), 0.1)
    corpo = _bloco(nome + '_corpo', (8.0, 3.4, 3.0), (0, 0, 0.6), pele, raiz, 0.6, afina=(0.45, 0.50))
    _bloco(nome + '_testa', (3.0, 3.5, 1.2), (2.4, 0, 1.9), pele, raiz, 0.5)                          # a testa saliente, brava
    _bloco(nome + '_ceu', (2.6, 3.0, 0.20), (2.9, 0, -0.80), boca_m, raiz, 0.08)                         # céu da boca
    _bloco(nome + '_garganta', (2.4, 2.6, 1.6), (1.9, 0, -1.2), mat_liso('garganta_' + nome, (0.06, 0.005, 0.01), 0.6), raiz, 0.2)   # o fundo escuro da boca
    _dentes(nome + '_cima', raiz, 1.8, 4.1, -0.85, 1.45, False, dente_m)
    boca = bpy.data.objects.new(nome + '_mandibula', None)                                                # a dobradiça fica atrás, embaixo
    bpy.context.scene.collection.objects.link(boca)
    boca.parent, boca.location = raiz, (0.6, 0, -0.9)
    _bloco(nome + '_queixo', (4.0, 3.2, 1.1), (1.9, 0, -0.55), pele, boca, 0.45)
    _bloco(nome + '_lingua', (2.6, 2.4, 0.25), (2.0, 0, 0.05), boca_m, boca, 0.12)
    _dentes(nome + '_baixo', boca, 0.4, 3.75, 0.05, 1.42, True, dente_m)
    boca.rotation_euler.y = math.radians(36)                                                              # aberta por padrão
    for s in (-1, 1):
        _forma(nome + '_olho', 'esfera', (2.9, s * 1.70, 1.55), olho_m, raiz, (1, 0.6, 1), segments=32, ring_count=16, radius=0.55)
        _forma(nome + '_pupila', 'esfera', (3.05, s * 2.02, 1.55), pup_m, raiz, (0.35, 0.12, 0.85), segments=24, ring_count=12, radius=0.45)
        _bloco(nome + '_sobrancelha', (1.4, 0.5, 0.35), (3.0, s * 1.55, 2.25), fin, raiz, 0.12, giro=(s * 0.25, 0.30, 0))
        _bloco(nome + '_peitoral', (1.8, 0.25, 1.1), (0.6, s * 1.9, -0.4), fin, raiz, 0.1, giro=(s * 0.6, 0.4, 0))
        for k in range(3):                                                                                # guelras: três frestas
            _bloco(f'{nome}_guelra{k}', (0.12, 0.06, 1.5), (1.25 - 0.35 * k, s * 1.73, 0.4), boca_m, raiz, 0.03)
    for k in range(5):                                                                                    # nadadeira das costas: espinhos com pele entre eles
        x = 1.0 - 1.1 * k
        h = 1.9 - 0.25 * k
        _forma(f'{nome}_espinho{k}', 'cone', (x, 0, 2.1 + h / 2), dente_m, raiz, giro=(0, -0.35, 0), vertices=8, radius1=0.12, radius2=0.0, depth=h)
        _bloco(f'{nome}_dorsal{k}', (1.1, 0.12, h * 0.8), (x - 0.4, 0, 2.0 + h * 0.4), fin, raiz, 0.05, giro=(0, -0.35, 0))
    rabo = bpy.data.objects.new(nome + '_rabo_eixo', None)
    bpy.context.scene.collection.objects.link(rabo)
    rabo.parent, rabo.location = raiz, (-4.1, 0, 0.6)
    for s in (-1, 1):
        _bloco(nome + '_rabo', (2.6, 0.22, 1.1), (-1.0, 0, s * 0.9), fin, rabo, 0.1, giro=(0, s * 0.75, 0))
    raiz.location, raiz.rotation_euler, raiz.scale = pos, (0, 0, giro), (esc, esc, esc)
    return {'raiz': raiz, 'boca': boca, 'rabo': rabo, 'corpo': corpo}
