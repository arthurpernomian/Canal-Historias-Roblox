"""S16: os planos de perto (roteiros/s16-muro-dos-monstros/planos.md: P12, P13, P14, P16, P17).

Um pedaço da base do muro (kit), a areia e o céu, sem a multidão (render leve): só os bonecos completos do plano, posados e animados aqui.
Planos:
  escadas  (P06, 111 q): escadas no muro, o óleo escorre e eles escorregam
  tunel    (P07, 87 q): o zumbi sai do buraco e a água joga ele para cima
  torre    (P08, 108 q): a torre de múmias tomba
  livro    (P10, 157 q): o livro-manual na areia
  gigante  (P11, 88 q): a múmia gigante vista de baixo, a câmera chegando nos olhos
  joelho   (P12, 58 q): o Kromo sentado na areia, curativo no joelho, monstros cavando atrás
  olha     (P13, 113 q): o zumbi gigante se curva para o Kromo, olha... e volta a cavar
  rostos   (P14, 223 q): três rostos cansados e tristes, a câmera passando de um para o outro
  para     (P16, 74 q): uma múmia abaixa a picareta e para
  senta    (P17, 92 q): um zumbi senta na areia e fica

Uso: blender -b --python perto.py -- SAIDA --plano joelho [--quadros 1-58] [--res 1080x1920] [--amostras 40]
"""
import argparse
import math
import os
import random
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import muro as MU  # noqa: E402

PASTA_ROSTOS = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s16')


def _rosto(J, nome, cara, olhos):
    import gente16 as G16
    rv = G16.rv
    rv.modelo('classico', 'classica')
    rv.R.cor_dos_olhos(olhos)
    arq = os.path.join(PASTA_ROSTOS, f'{nome}_0001.png')
    rv.desenhar(rv.POSES[cara], 0).resize((640, 640)).save(arq)
    rv.aplicar(J, PASTA_ROSTOS, nome, 1)
    for n in J['cabeca'].data.materials[0].node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image.source = 'FILE'


def _poe(J, pos, giro, esc=1.0):
    J['raiz'].location = (*pos, MU.altura(*pos))
    J['raiz'].rotation_euler.z = giro
    J['raiz'].scale = tuple(v * MU.ALTURA_COMUM * esc for v in J['raiz'].scale)   # mantém o tamanho próprio (gigante = 4 m)


def _chave(o, prop, quadros_valores, indice=None):
    for f, v in quadros_valores:
        if indice is None:
            setattr(o, prop, v)
            o.keyframe_insert(prop, frame=f)
        else:
            getattr(o, prop)[indice] = v
            o.keyframe_insert(prop, index=indice, frame=f)


def _cava(J, fase=0, ate=300, batida=36):
    """A picareta bate na parede de verdade (o boneco fica encostado no muro) e solta pó e lascas."""
    import gente16 as G16
    bates = G16.anima_cava(J, fase, batida, ate // batida + 2)
    MU.poeira_picareta(J, bates, None, fase + 3)
    return bates


def _na_parede(x):
    """Lugar de quem cava: encostado no muro, a picareta alcança a pedra."""
    return MU.polar(x, MU.FILA_D)[0]


def _carregador(tipo, nome, x0, d0, sentido=1, f_ini=1, carrega=True):
    """Um monstro passando no fundo: levando uma pedra (ou só andando) ao longo do muro."""
    J = _monstro(tipo, nome, MU.polar(x0, d0)[0], 0, cava=False)
    MU.tira_picareta(J)
    MU.anima_anda(J, fase=f_ini % 28, carrega=carrega)
    a = x0 / MU.RAIO
    lado = V((math.cos(a), math.sin(a))) * sentido
    r0 = J['raiz']
    r0.rotation_euler.z = math.atan2(lado.x, -lado.y)
    p0 = V(MU.polar(x0, d0)[0])
    vel = 0.085 if carrega else 0.11
    for f in range(-10, 260, 20):
        q = p0 + lado * vel * (f - f_ini)
        r0.location = (q.x, q.y, MU.altura(q.x, q.y))
        r0.keyframe_insert('location', frame=f)
    for fc in MU._fcurvas(r0):
        for k in fc.keyframe_points:
            k.interpolation = 'LINEAR'
    return J


def _monstro(tipo, nome, pos, giro, cara=None, olhos=None, cava=True, fase=0):
    import gente16 as G16
    faz = {'m1': lambda n: G16.mumia(n, G16.TONS[0], 1, pega=150), 'm2': lambda n: G16.mumia(n, G16.TONS[1], 2, (1.1, 1.05, 1.12), pega=150),
           'm3': lambda n: G16.mumia(n, G16.TONS[2], 3, pega=150), 'z1': lambda n: G16.zumbi(n, '#5b6b7a', '#3a3f48', '#7f9a7a', 4, pega=150),
           'z2': lambda n: G16.zumbi(n, '#7a6a52', '#2f3a4a', '#8aa088', 5, pega=150), 'gz': lambda n: G16.gigante(n, 'zumbi', 6, 'mao', pega=150)}
    J = faz[tipo](nome)
    padrao = ('zumbi', 'castanho') if tipo[0] in 'zg' else ('mumia_olhar', 'vermelho' if tipo != 'm2' else 'amarelo')
    _rosto(J, nome, cara or padrao[0], olhos or padrao[1])
    _poe(J, pos, giro)
    if cava:
        _cava(J, fase)
    return J


def _kromo(pos, giro, cara='triste'):
    import gente16 as G16
    J = G16.B.kromo(nome='kromo')
    _rosto(J, 'kromo', cara, 'azul')
    _poe(J, pos, giro)
    return J


def cenario(cena):
    r = random.Random(16)
    MU.TORRES.clear()
    MU.muro(MU.mat_muro(), r)
    MU.chao()
    MU.ceu(cena)


# a parede fica em y ~ -40 perto de x = 0; os bonecos ficam a uns 30 dela
def _kromo_sentado(pos, giro, cara='choro'):
    """O Kromo sentado na areia, pernas para a frente, com o curativo no joelho ralado (preso na perna, por cima da calça)."""
    import gente16 as G16
    J = _kromo(pos, giro, cara)
    bpy.context.view_layer.update()
    q = J['quadril_d']
    m = J['raiz'].matrix_world
    cur = G16.caixa('curativo', (0.62 * MU.ALTURA_COMUM, 0.07 * MU.ALTURA_COMUM, 0.42 * MU.ALTURA_COMUM), m @ V((-0.5, -0.53, 1.05)),
                    G16.mat('curativo', '#e9c9a0', 0.8), (0, 0, giro), chanfro=0.03)
    for k, dx in enumerate((-0.16, 0.16)):                               # os furinhos do esparadrapo
        G16.caixa(f'curativo_furo{k}', (0.05, 0.02, 0.05), m @ V((-0.5 + dx, -0.575, 1.05)), G16.mat('furo', '#b89a70', 0.8), (0, 0, giro), chanfro=0.0)
    for o in [cur] + [bpy.data.objects[f'curativo_furo{k}'] for k in range(2)]:
        o.parent = q
        o.matrix_parent_inverse = q.matrix_world.inverted()
    for l in ('d', 'e'):                                                # sentado: pernas para a frente
        J['quadril_' + l].rotation_euler.x = math.radians(-85)
    J['raiz'].location.z -= 1.45 * MU.ALTURA_COMUM
    return J


def plano_joelho(cena):
    _kromo_sentado((0, -78), 0.35, 'choro')
    for k, (t, x) in enumerate((('m1', -10), ('z1', 8), ('m3', 16))):
        _monstro(t, f'fundo{k}', _na_parede(x), math.pi + 0.1, fase=k * 11)
    _carregador('z2', 'jcar', -22, 13, 1, 1)
    return [(1, (4, -90, 3.2), (0, -78, 2.2), 40), (58, (3.5, -88, 3.0), (0, -78, 2.2), 45)]


def plano_olha(cena):
    """P13 [usuário, 23/12/2026: "quando o kromo rala o joelho o zumbi não olha para ele"]: o zumbi gigante cava; para, vira para o Kromo
    sentado chorando, se curva e olha para ele... e volta para o muro e cava de novo."""
    import gente16 as G16
    kx, ky = -6.0, -60.0
    _kromo_sentado((kx, ky), 0.6, 'choro')
    G = _monstro('gz', 'gzolha', (8, -60), math.pi, cara='zumbi', olhos='castanho', cava=False)
    bates = G16.anima_cava(G, 6, 36, 5)
    p = MU.ponta_local(G, bates[1])
    alc = -p.y * G['raiz'].scale.y
    gx, gy = MU.polar(8, alc - 1.7)[0]
    G['raiz'].location = (gx, gy, MU.altura(gx, gy))
    MU.poeira_picareta(G, bates, None, 5)
    para_kromo = V((kx - gx, ky - gy)).normalized()
    th = math.atan2(para_kromo.x, -para_kromo.y)
    juntas = [G['ombro_d'], G['ombro_e'], G['tronco']]
    MU.tira_chaves(juntas, 8, 100)
    for f, om, inc in ((12, -64, 4), (30, -12, 30), (70, -12, 30), (92, -150, -3)):
        for l in ('d', 'e'):
            G['ombro_' + l].rotation_euler.x = math.radians(om)
            G['ombro_' + l].keyframe_insert('rotation_euler', index=0, frame=f)
        G['tronco'].rotation_euler.x = math.radians(inc)
        G['tronco'].keyframe_insert('rotation_euler', index=0, frame=f)
    _chave(G['raiz'], 'rotation_euler', [(12, math.pi), (32, th + 2 * math.pi if th < 0 else th), (70, th + 2 * math.pi if th < 0 else th), (92, math.pi)], 2)
    G['pescoco'].rotation_mode = 'XYZ'
    _chave(G['pescoco'], 'rotation_euler', [(20, 0.0), (36, math.radians(34)), (68, math.radians(34)), (85, 0.0)], 0)
    for k, (t, x) in enumerate((('m1', -4), ('z2', 22))):
        _monstro(t, f'ofundo{k}', _na_parede(x), math.pi, fase=k * 13 + 20)
    return [(1, (-15, -72, 3.2), (2, -51, 10), 20), (113, (-16.5, -70, 3.5), (2, -51, 10.5), 20)]


def plano_rostos(cena):
    for k, (t, x, cara) in enumerate((('m1', -6, 'cansado'), ('z2', 0, 'zumbi'), ('m2', 6, 'cansado'))):
        _monstro(t, f'rosto{k}', (x, -70 - k), -0.15 + k * 0.15, cara=cara, cava=False)
    z = 6.4
    return [(1, (-6.5, -79, z), (-6, -70, z - 0.3), 55), (75, (-5, -79, z), (-5, -70, z - 0.3), 55),
            (85, (0.5, -80, z), (0, -71, z - 0.3), 55), (150, (1.5, -80, z), (1, -71, z - 0.3), 55),
            (160, (6.5, -81, z), (6, -72, z - 0.3), 55), (223, (7.5, -81.5, z), (7, -72, z - 0.3), 55)]


def plano_para(cena):
    """P16: uma múmia encostada no muro dá duas picaretadas fracas e para: o braço cai e a cabeça abaixa."""
    import gente16 as G16
    J = _monstro('m1', 'mpara', _na_parede(0), math.pi + 0.05, cara='cansado', cava=False)
    bates = G16.anima_cava(J, 6, 26, 2, lean=4.0)
    MU.poeira_picareta(J, bates[:3], None, 2)
    MU.tira_chaves([J['ombro_d'], J['ombro_e'], J['tronco']], 33, 200)
    for f, om, inc in ((33, -64, 4), (48, -40, 2), (62, -8, 0), (74, -6, 0)):
        for l in ('d', 'e'):
            J['ombro_' + l].rotation_euler.x = math.radians(om)
            J['ombro_' + l].keyframe_insert('rotation_euler', index=0, frame=f)
        J['tronco'].rotation_euler.x = math.radians(inc)
        J['tronco'].keyframe_insert('rotation_euler', index=0, frame=f)
    _chave(J['pescoco'], 'rotation_euler', [(40, 0.0), (60, math.radians(18))], 0)          # a cabeça abaixa
    for k, (t, x) in enumerate((('z1', -9), ('m3', 9))):
        _monstro(t, f'pfundo{k}', _na_parede(x), math.pi, fase=k * 13)
    y = _na_parede(0)[1]
    return [(1, (9, y - 15, 6.5), (0, y, 6.0), 34), (74, (8, y - 13, 6.2), (0, y, 5.8), 38)]


def plano_senta(cena):
    J = _monstro('z1', 'zsenta', (0, -64), 0.8, cara='cansado', olhos='castanho', cava=False)
    for l in ('d', 'e'):
        _chave(J['quadril_' + l], 'rotation_euler', [(10, 0.0), (40, math.radians(-85))], 0)
    z0 = J['raiz'].location.z
    _chave(J['raiz'], 'location', [(10, z0), (40, z0 - 1.9 * MU.ALTURA_COMUM)], 2)
    _chave(J['ombro_d'], 'rotation_euler', [(10, math.radians(-60)), (40, math.radians(-5))], 0)
    for k, (t, x) in enumerate((('m1', -9), ('m2', 9))):
        _monstro(t, f'sfundo{k}', _na_parede(x), math.pi, fase=k * 17)
    return [(1, (6, -80, 5.5), (0, -64, 4.5), 34), (92, (5, -78, 4.5), (0, -64, 3.2), 38)]


def _escada(nome, base, altura_, giro):
    """Escada de madeira encostada no muro (dois trilhos e degraus)."""
    mad = MU.mat_cor('madeira_escada', (0.30, 0.15, 0.06), 0.75)
    pecas = []
    for sx in (-1, 1):
        pecas.append(MU.caixa(nome + '_trilho', (0.35, 0.35, altura_), V(base) + V((sx * 1.2, 0, altura_ / 2)), mad))
    for k in range(int(altura_ / 1.4)):
        pecas.append(MU.caixa(nome + '_degrau', (2.4, 0.28, 0.28), V(base) + V((0, 0, 0.8 + k * 1.4)), mad))
    raiz = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(raiz)
    raiz.location = base
    bpy.context.view_layer.update()                                      # sem isto a escada ia para o dobro da distância
    for o in pecas:
        o.parent = raiz
        o.matrix_parent_inverse = raiz.matrix_world.inverted()
    raiz.rotation_euler = (math.radians(-14), 0, giro)                 # encostada: o topo vai para o muro
    return raiz


def mat_oleo(nome='oleo'):
    """Óleo de cozinha: âmbar escuro, quase transparente, muito brilhante (verniz por cima), com relevo de escorrido."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.42, 0.20, 0.015, 1)
    b.inputs['Transmission Weight'].default_value = 0.0
    b.inputs['Alpha'].default_value = 0.62              # a pedra aparece por baixo, molhada
    b.inputs['Specular IOR Level'].default_value = 0.9
    b.inputs['Roughness'].default_value = 0.03
    b.inputs['IOR'].default_value = 1.47
    b.inputs['Coat Weight'].default_value = 1.0
    b.inputs['Coat Roughness'].default_value = 0.02
    tc = nt.nodes.new('ShaderNodeTexCoord')
    ru = nt.nodes.new('ShaderNodeTexNoise')
    ru.inputs['Scale'].default_value = 2.5
    ru.inputs['Detail'].default_value = 6
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (3.0, 3.0, 0.35)                   # riscos compridos, de cima para baixo
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], ru.inputs['Vector'])
    bu = nt.nodes.new('ShaderNodeBump')
    bu.inputs['Strength'].default_value = 0.6
    nt.links.new(ru.outputs['Fac'], bu.inputs['Height'])
    nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    nt.links.new(bu.outputs['Normal'], b.inputs['Coat Normal'])
    return m


def oleo_na_parede(x0, x1, topo, f0, f1):
    """O óleo escorrendo pela parede [usuário, 23/12/2026: "o oleo que foi jogado está muito falso. parecem cenas 2d"]: uma película
    colada na pedra que desce do alto entre os quadros f0 e f1, com a frente em dedos (uns filetes descem mais que outros) e brilho."""
    m = mat_oleo('oleo_parede').copy()
    m.name = 'oleo_parede_anim'
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = next(n for n in nt.nodes if n.type == 'TEX_COORD')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    dedo = nt.nodes.new('ShaderNodeTexNoise')                          # cada filete desce num ritmo
    dedo.noise_dimensions = '1D'
    dedo.inputs['Scale'].default_value = 0.9
    dedo.inputs['Detail'].default_value = 3
    nt.links.new(sep.outputs['X'], dedo.inputs['W'])
    desce = nt.nodes.new('ShaderNodeValue')                              # quanto já desceu (0 a topo)
    desce.name = 'desce'
    desce.outputs[0].default_value = 0.0
    mult = nt.nodes.new('ShaderNodeMath')
    mult.operation = 'MULTIPLY'
    nt.links.new(desce.outputs[0], mult.inputs[0])
    fator = nt.nodes.new('ShaderNodeMapRange')
    fator.inputs['To Min'].default_value, fator.inputs['To Max'].default_value = 0.55, 1.25
    nt.links.new(dedo.outputs['Fac'], fator.inputs['Value'])
    nt.links.new(fator.outputs['Result'], mult.inputs[1])
    frente = nt.nodes.new('ShaderNodeMath')
    frente.operation = 'SUBTRACT'
    frente.inputs[0].default_value = 0.0                               # z local do topo = 0
    nt.links.new(mult.outputs[0], frente.inputs[1])
    tem = nt.nodes.new('ShaderNodeMath')
    tem.operation = 'GREATER_THAN'
    nt.links.new(sep.outputs['Z'], tem.inputs[0])
    nt.links.new(frente.outputs[0], tem.inputs[1])
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(tem.outputs[0], mix.inputs['Fac'])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(b.outputs[0], mix.inputs[2])
    out = nt.nodes['Material Output']
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    largura = x1 - x0
    xm = (x0 + x1) / 2
    (px, py), ang = MU.polar(xm, -0.45)
    me = bpy.data.meshes.new('oleo_parede')
    h = largura / 2
    me.from_pydata([(-h, 0, 0), (-h, 0, -topo), (h, 0, -topo), (h, 0, 0)], [], [(0, 1, 2, 3)])
    o = bpy.data.objects.new('oleo_parede', me)
    bpy.context.scene.collection.objects.link(o)
    o.location = (px, py, topo)                                        # de z = topo (o alto da tela) até o chão, colado na face do muro
    o.rotation_euler.z = ang
    sub = o.modifiers.new('sub', 'SUBSURF')
    sub.subdivision_type, sub.levels, sub.render_levels = 'SIMPLE', 4, 4
    o.data.materials.append(m)
    node = nt.nodes['desce']
    for f, v in ((f0, 0.0), (f1, topo * 1.05)):
        node.outputs[0].default_value = v
        node.outputs[0].keyframe_insert('default_value', frame=f)
    return o


def jato_oleo(nome, x, f0, f1, topo=60.0):
    """Um jato grosso de óleo caindo de cima, ondulado (não um cano liso), que bate na parede e acaba."""
    (px, py), ang = MU.polar(x, 1.2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.85, depth=1.0, location=(px, py, 0))
    o = bpy.context.object
    o.name = nome
    for v in o.data.vertices:
        v.co.z = 0.0 if v.co.z > 0 else -1.0                            # do topo (0) para baixo
    o.modifiers.new('sub', 'SUBSURF').levels = 2
    d = o.modifiers.new('ondula', 'DISPLACE')
    tx = bpy.data.textures.new(nome + '_onda', 'CLOUDS')
    tx.noise_scale = 0.9
    d.texture, d.strength = tx, 0.6
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat_oleo())
    o.location.z = topo
    _chave(o, 'scale', [(f0, (1, 1, 0.001)), (f0 + 12, (1, 1, topo)), (f1, (1, 1, topo)), (f1 + 10, (0.3, 0.3, topo))])
    _chave(o, 'location', [(f1, V((px, py, topo))), (f1 + 10, V((px, py, topo - 60)))])        # o fim do jato cai e some embaixo
    return o


def plano_escadas(cena):
    """P06: múmias subindo escadas no muro; o óleo de cozinha escorre lá de cima e elas escorregam."""
    import gente16 as G16
    escorrega = []
    for k, x in enumerate((-7, 4)):
        _escada(f'escada{k}', (x, -50, MU.altura(x, -50)), 30, 0)
        for j, z in enumerate((5, 13, 21)):
            J = _monstro(('m1', 'z1', 'm3')[(k + j) % 3], f'sobe{k}{j}', (x, -51.5 + z * 0.24), math.pi, cava=False)
            J['raiz'].location.z += z
            for l, s_ in (('d', -1), ('e', 1)):
                J['ombro_' + l].rotation_euler.x = math.radians(-160 + 20 * s_)
            escorrega.append(J)
    oleo_na_parede(-11, 9, 150, 30, 80)                                  # a película começa bem acima do quadro: vem do alto do muro
    for k, x in enumerate((-8.5, -2.0, 5.0)):                            # os jatos de óleo caindo do alto do muro [usuário, 23/12/2026: "jogue de um
        jato_oleo(f'jato{k}', x, 30 + k * 4, 66 + k * 5, 170.0)            # lugar que não de para ver na camera e pareca estar sendo jogado de cima"]
    for J in escorrega:                                                 # escorregam e caem sentados
        r0 = J['raiz']
        z0 = r0.location.z
        _chave(r0, 'location', [(70, r0.location.copy()), (95, r0.location + V((0, -3, -(z0 - MU.altura(r0.location.x, r0.location.y)))))])
        _chave(r0, 'rotation_euler', [(70, (0, 0, math.pi)), (95, (math.radians(-60), 0, math.pi))])
    return [(1, (0, -95, 8), (-1, -50, 22), 26), (111, (0, -90, 6), (-1, -50, 16), 26)]


def mat_agua(nome='agua'):
    """Água de verdade: vidro azulado (refração), quase sem aspereza."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.78, 0.92, 1.0, 1)
    b.inputs['Transmission Weight'].default_value = 1.0
    b.inputs['Roughness'].default_value = 0.02
    b.inputs['IOR'].default_value = 1.33
    return m


def mat_jorro():
    """Água jorrando com força: fica branca de espuma (ar misturado), com partes de água clara no meio."""
    m = bpy.data.materials.new('jorro')
    m.use_nodes = True
    nt = m.node_tree
    out = nt.nodes['Material Output']
    vidro = nt.nodes['Principled BSDF']
    vidro.inputs['Base Color'].default_value = (0.78, 0.92, 1.0, 1)
    vidro.inputs['Transmission Weight'].default_value = 1.0
    vidro.inputs['Roughness'].default_value = 0.05
    vidro.inputs['IOR'].default_value = 1.33
    esp = nt.nodes.new('ShaderNodeBsdfPrincipled')
    esp.inputs['Base Color'].default_value = (0.9, 0.95, 1.0, 1)
    esp.inputs['Roughness'].default_value = 0.35
    esp.inputs['Transmission Weight'].default_value = 0.35
    esp.inputs['Subsurface Weight'].default_value = 0.3
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1.4, 1.4, 0.7)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    ru = nt.nodes.new('ShaderNodeTexNoise')
    ru.inputs['Scale'].default_value = 3.0
    ru.inputs['Detail'].default_value = 8
    nt.links.new(mp.outputs['Vector'], ru.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeMapRange')
    rp.inputs['From Min'].default_value, rp.inputs['From Max'].default_value = 0.42, 0.58
    nt.links.new(ru.outputs['Fac'], rp.inputs['Value'])
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(rp.outputs['Result'], mix.inputs['Fac'])
    nt.links.new(vidro.outputs[0], mix.inputs[1])
    nt.links.new(esp.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    return m


def _particulas(nome, emissor, quantos, f0, f1, vida, vel, aleat, tam, objeto, gravidade=1.0):
    ps = emissor.modifiers.new(nome, 'PARTICLE_SYSTEM').particle_system
    st = ps.settings
    st.count, st.frame_start, st.frame_end, st.lifetime = quantos, f0, f1, vida
    st.emit_from = 'FACE'
    st.normal_factor, st.factor_random = vel, aleat
    st.object_align_factor = (0, 0, 0)
    st.render_type, st.instance_object = 'OBJECT', objeto
    st.particle_size, st.size_random = tam, 0.6
    st.effector_weights.gravity = gravidade
    st.use_rotations, st.rotation_factor_random = True, 1.0
    emissor.show_instancer_for_render = False
    return ps


def plano_tunel(cena):
    """P07 [usuário, 23/12/2026: "o tunel [...] está muito falso. parecem cenas 2d"]: uma cratera de areia de verdade (borda alta, fundo
    escuro); o zumbi sai do buraco jogando areia; a água jorra num jato que se mexe, com gotas e espuma, e joga ele para o alto."""
    import gente16 as G16
    X, Y = 0, -66
    z = MU.altura(X, Y)
    areia = bpy.data.materials.get('areia')
    # a cratera: um anel de areia levantada, com o buraco escuro no meio
    bpy.ops.mesh.primitive_torus_add(major_radius=3.2, minor_radius=1.5, major_segments=48, minor_segments=16, location=(X, Y, z - 0.05))
    borda = bpy.context.object
    borda.scale.z = 0.62
    d = borda.modifiers.new('irregular', 'DISPLACE')
    tx = bpy.data.textures.new('cratera', 'CLOUDS')
    tx.noise_scale = 0.8
    d.texture, d.strength = tx, 0.6
    bpy.ops.object.shade_smooth()
    borda.data.materials.append(areia)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=2.1, depth=6, location=(X, Y, z - 3.05))
    poco = bpy.context.object
    poco.data.materials.append(MU.mat_cor('fundo_buraco', (0.035, 0.022, 0.012), 1.0))
    # o zumbi sai do buraco e a água joga ele para cima, girando
    J = _monstro('z1', 'ztunel', (X, Y), math.pi * 0.95, cara='uau', olhos='castanho', cava=False)
    MU.tira_picareta(J)
    r0 = J['raiz']
    _chave(r0, 'location', [(1, V((X, Y, z - 6.5))), (22, V((X, Y, z - 2.6))), (44, V((X, Y, z - 2.2))), (60, V((X, Y, z + 13))), (87, V((X + 2, Y - 4, z + 22)))])
    _chave(r0, 'rotation_euler', [(44, (0, 0, math.pi * 0.95)), (87, (math.radians(140), 0.6, math.pi * 0.95))])
    for l, s_ in (('d', 1), ('e', -1)):                                 # braços para cima, se debatendo
        _chave(J['ombro_' + l], 'rotation_euler', [(40, math.radians(-30)), (50, math.radians(-170 + 15 * s_)), (62, math.radians(-150 - 15 * s_)),
                                                    (74, math.radians(-175 + 15 * s_)), (87, math.radians(-140))], 0)
    # areia jogada quando ele sai (quadros 12-30)
    grao = MU.caixa('grao_areia', (0.34, 0.3, 0.26), V((0, 0, -500)), areia)
    bpy.ops.mesh.primitive_circle_add(vertices=24, radius=2.0, fill_type='NGON', location=(X, Y, z + 0.1))
    em_areia = bpy.context.object
    _particulas('areia_sai', em_areia, 700, 10, 32, 24, 8.0, 0.8, 1.0, grao)
    # o jato d'água: um tronco que sobe ondulando (o relevo corre para cima), mais largo em cima
    agua = mat_agua()
    jorro = mat_jorro()
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=1.5, radius2=2.4, depth=1.0, location=(X, Y, z))
    jato = bpy.context.object
    jato.name = 'jato'
    for v in jato.data.vertices:
        v.co.z = 0.0 if v.co.z < 0 else 1.0
    jato.modifiers.new('sub', 'SUBSURF').levels = 2
    corre = bpy.data.objects.new('corre_agua', None)
    cena.collection.objects.link(corre)
    dp = jato.modifiers.new('ondas', 'DISPLACE')
    tx2 = bpy.data.textures.new('ondas_jato', 'CLOUDS')
    tx2.noise_scale = 0.3
    dp.texture, dp.strength, dp.texture_coords, dp.texture_coords_object = tx2, 0.9, 'OBJECT', corre
    _chave(corre, 'location', [(40, V((0, 0, 0))), (87, V((0, 0, -40)))])
    bpy.ops.object.shade_smooth()
    jato.data.materials.append(jorro)
    _chave(jato, 'scale', [(44, (0.6, 0.6, 0.001)), (58, (1, 1, 12)), (87, (1.2, 1.2, 18))])
    # gotas e espuma saindo do alto do jato e caindo em volta
    gota = MU.caixa('gota_modelo', (1, 1, 1), V((0, 0, -500)), agua)
    bpy.ops.object.modifier_add(type='SUBSURF')
    gota.modifiers[-1].levels = 2
    bpy.ops.object.shade_smooth()
    espuma = MU.mat_cor('espuma', (0.92, 0.96, 1.0), 0.5)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(0, 0, -500))
    esp = bpy.context.object
    esp.data.materials.append(espuma)
    bpy.ops.mesh.primitive_circle_add(vertices=24, radius=1.8, fill_type='NGON', location=(X, Y, z))
    topo = bpy.context.object
    _chave(topo, 'location', [(44, V((X, Y, z))), (58, V((X, Y, z + 12))), (87, V((X, Y, z + 18)))])
    _particulas('gotas', topo, 900, 50, 87, 30, 9.0, 0.9, 0.22, gota)
    _particulas('espuma', topo, 500, 50, 87, 18, 6.0, 0.8, 0.35, esp, 0.6)
    bpy.ops.mesh.primitive_circle_add(vertices=24, radius=2.2, fill_type='NGON', location=(X, Y, z + 0.2))
    base = bpy.context.object
    _particulas('respingo', base, 500, 46, 87, 16, 6.0, 1.0, 0.18, gota)
    return [(1, (7, -84, 3.5), (0, -66, 1.0), 32), (44, (6.5, -86, 4.5), (0, -66, 4), 28), (87, (5, -92, 6), (0, -66, 13), 24)]


def plano_torre(cena):
    """P08: cinco múmias empilhadas no muro; a torre balança e tomba (o empurrãozinho)."""
    base = bpy.data.objects.new('torre', None)
    cena.collection.objects.link(base)
    z0 = MU.altura(0, -48)
    base.location = (0, -48, z0)
    for k in range(5):
        J = _monstro(('m1', 'm2', 'm3', 'm1', 'm2')[k], f'torre{k}', (0, -48), math.pi + (k % 2) * 0.2, cava=False)
        J['raiz'].location.z = z0 + k * 5.6 * MU.ALTURA_COMUM
        for l in ('d', 'e'):
            J['ombro_' + l].rotation_euler.x = math.radians(-170)
        bpy.context.view_layer.update()
        J['raiz'].parent = base
        J['raiz'].matrix_parent_inverse = base.matrix_world.inverted()
    _chave(base, 'rotation_euler', [(1, (0, 0, 0)), (30, (0, math.radians(3), 0)), (45, (0, math.radians(-5), 0)), (60, (0, math.radians(8), 0)),
                                    (108, (0, math.radians(88), 0))])
    return [(1, (10, -84, 9), (0, -48, 18), 30), (108, (12, -86, 7), (6, -48, 9), 28)]


FONTE_MAO = 'C:/Windows/Fonts/Inkfree.ttf'                     # letra de mão (vem com o Windows)
ESQ = ['Manual para', 'sobreviver', 'aqui fora', '', '- Durma longe do muro.', '- Nunca deixe a picareta', '  deles te pegar.', '- A caixa da família',
       '  tem água e comida.', '- Eles não sobem', '  escadas.', '- Ande sempre de dia.']
DIR = ['REGRA NÚMERO 1', '', 'Se você estiver', 'sangrando, eles', 'te devoram em', 'um segundo!']


def paginas_livro(pasta):
    """As duas páginas do manual [usuário, 23/12/2026: "tem que parecer um livro com coisas escritas"]: papel velho com manchas e linhas,
    escrito à mão a tinta; na direita, a regra número um e o desenho de uma múmia de chifres."""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    r = random.Random(10)
    W, H = 1400, 1940
    arqs = []
    for lado, linhas in (('esq', ESQ), ('dir', DIR)):
        im = Image.new('RGB', (W, H), (222, 200, 156))
        d = ImageDraw.Draw(im)
        for _ in range(60):                                              # manchas do tempo
            x, y, rr = r.uniform(0, W), r.uniform(0, H), r.uniform(30, 220)
            c = r.randint(-26, 6)
            d.ellipse((x - rr, y - rr * r.uniform(0.6, 1.2), x + rr, y + rr), fill=(196 + c, 172 + c, 126 + c))
        im = im.filter(ImageFilter.GaussianBlur(40))
        d = ImageDraw.Draw(im)
        for y in range(230, H - 120, 118):                               # pauta fraca
            d.line((90, y, W - 90, y), fill=(190, 168, 130), width=3)
        tinta = (48, 30, 18)
        if lado == 'esq':
            ft = ImageFont.truetype(FONTE_MAO, 104)
            fn = ImageFont.truetype(FONTE_MAO, 76)
            y = 70
            for k, t in enumerate(linhas):
                f = ft if k < 3 else fn
                x = (W - d.textlength(t, font=f)) / 2 if k < 3 else 110
                d.text((x + r.uniform(-6, 6), y), t, font=f, fill=tinta)
                y += 128 if k < 3 else 118
            d.line((300, 450, W - 300, 450), fill=tinta, width=6)
        else:
            ft = ImageFont.truetype(FONTE_MAO, 116)
            fn = ImageFont.truetype(FONTE_MAO, 92)
            y = 70
            for k, t in enumerate(linhas):
                f = ft if k == 0 else fn
                x = (W - d.textlength(t, font=f)) / 2
                d.text((x, y), t, font=f, fill=(120, 18, 14) if k == 0 else tinta)
                y += 118
            d.line((240, 200, W - 240, 200), fill=(120, 18, 14), width=6)
            # o desenho: uma múmia de blocos com chifres, de braços para a frente, e a gotinha vermelha
            cx, cy = W / 2 + 120, 1420
            L = 7
            d.rectangle((cx - 140, cy - 150, cx + 140, cy + 130), outline=tinta, width=L)          # tronco
            d.rectangle((cx - 100, cy - 330, cx + 100, cy - 150), outline=tinta, width=L)          # cabeça
            for yy in (cy - 300, cy - 250, cy - 190):                                              # faixas
                d.line((cx - 100, yy, cx + 100, yy + 18), fill=tinta, width=4)
            for sx in (-1, 1):
                d.arc((cx + sx * 110 - 90, cy - 420, cx + sx * 110 + 90, cy - 260), 180 if sx < 0 else 270, 270 if sx < 0 else 360, fill=tinta, width=L)
                d.ellipse((cx + sx * 45 - 16, cy - 262, cx + sx * 45 + 16, cy - 230), fill=(200, 24, 18))
                d.rectangle((cx + sx * 150 - (0 if sx > 0 else 260), cy - 140, cx + sx * 150 + (260 if sx > 0 else 0), cy - 60), outline=tinta, width=L)
                d.rectangle((cx + sx * 70 - 60, cy + 130, cx + sx * 70 + 60, cy + 330), outline=tinta, width=L)
            for k in range(14):                                                                     # rabisco de sombra
                d.line((cx - 140 + k * 20, cy + 130, cx - 120 + k * 20, cy + 90), fill=tinta, width=3)
            gx, gy = 300, 1300
            d.polygon([(gx, gy - 90), (gx - 52, gy + 10), (gx + 52, gy + 10)], fill=(170, 20, 16))
            d.ellipse((gx - 55, gy - 30, gx + 55, gy + 70), fill=(170, 20, 16))
            d.line((gx + 80, gy, cx - 300, cy - 100), fill=tinta, width=5)                          # seta da gota para a múmia
            d.polygon([(cx - 300, cy - 100), (cx - 345, cy - 120), (cx - 330, cy - 70)], fill=tinta)
        im = im.filter(ImageFilter.GaussianBlur(0.8))
        arq = os.path.join(pasta, f'livro_{lado}.png')
        im.save(arq)
        arqs.append(arq)
    return arqs


def _pagina(nome, img, x0, sentido, larg, alt, y, z):
    """Página curva (sobe a partir da lombada, como livro aberto de verdade) com a imagem dela."""
    import bmesh
    nx = 28
    bm = bmesh.new()
    vs = []
    for j in range(2):
        for i in range(nx + 1):
            u = i / nx
            zz = 0.34 * math.sqrt(u) * (1 - 0.45 * u)
            vs.append(bm.verts.new((x0 + sentido * u * larg, y - alt / 2 + j * alt, z + zz)))
    uv = bm.loops.layers.uv.new()
    for i in range(nx):
        f = bm.faces.new((vs[i], vs[i + 1], vs[nx + 2 + i], vs[nx + 1 + i]) if sentido > 0 else (vs[i + 1], vs[i], vs[nx + 1 + i], vs[nx + 2 + i]))
        for lp in f.loops:
            k = vs.index(lp.vert)
            u, v = (k % (nx + 1)) / nx, k // (nx + 1)
            lp[uv].uv = (u if sentido > 0 else 1 - u, v)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage')
    tx.image = bpy.data.images.load(img)
    nt.links.new(tx.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.85
    me.materials.append(m)
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    o.modifiers.new('liso', 'SUBSURF').levels = 1
    return o


def plano_livro(cena):
    """P10: o livro-manual velho aberto na areia, escrito à mão; a câmera chega nele até dar para ler a regra número um."""
    import gente16 as G16
    z = MU.altura(0, -80)
    esq, dir_ = paginas_livro(PASTA_ROSTOS)
    L, A = 2.7, 3.7
    couro = G16.mat('couro', '#5a3018', 0.7)
    for sx in (-1, 1):
        G16.caixa(f'capa{sx}', (L + 0.2, A + 0.25, 0.12), V((sx * (L / 2 + 0.05), -80, z + 0.1)), couro, (0, sx * math.radians(-4), 0), chanfro=0.04)
        G16.caixa(f'bloco{sx}', (L - 0.08, A - 0.1, 0.22), V((sx * (L / 2), -80, z + 0.27)), G16.mat('papel_borda', '#cdb68a', 0.9),
                  (0, sx * math.radians(-4), 0), chanfro=0.05)
    _pagina('pag_esq', esq, 0.0, -1, L, A, -80, z + 0.36)
    _pagina('pag_dir', dir_, 0.0, 1, L, A, -80, z + 0.36)
    for k, (t, x) in enumerate((('m1', -12), ('z1', 10))):
        _monstro(t, f'lfundo{k}', _na_parede(x), math.pi, fase=k * 9)
    return [(1, (0.2, -88.5, 5.5), (0.1, -80, 0.5), 30), (157, (1.4, -83.2, 3.4), (1.35, -80.1, 0.6), 40)]


def plano_gigante(cena):
    import gente16 as G16
    G = _monstro('gm', 'gmolhos', (0, -66), math.pi, cara='mumia_olhar', olhos='amarelo', cava=False) if False else None
    J = G16.gigante('gmolhos', 'mumia', 9, 'mao', pega=16)
    _rosto(J, 'gmolhos', 'mumia_olhar', 'amarelo')
    _poe(J, (0, -66), 0.15)
    for k, (t, x) in enumerate((('z1', -10), ('m3', 10))):
        _monstro(t, f'gfundo{k}', _na_parede(x), math.pi, fase=k * 9)
    return [(1, (2, -92, 2), (0, -66, 14), 26), (88, (1, -84, 3), (0, -66, 15.5), 34)]   # de baixo, chegando nos olhos


PLANOS = {'escadas': plano_escadas, 'tunel': plano_tunel, 'torre': plano_torre, 'livro': plano_livro, 'gigante': plano_gigante, 'joelho': plano_joelho, 'olha': plano_olha, 'rostos': plano_rostos, 'para': plano_para, 'senta': plano_senta}


def monta(plano):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    os.makedirs(PASTA_ROSTOS, exist_ok=True)
    cenario(cena)
    chaves = PLANOS[plano](cena)
    c = bpy.data.cameras.new('cam')
    c.clip_end = 40000
    o = bpy.data.objects.new('cam', c)
    cena.collection.objects.link(o)
    for f, pos, mira, lente in chaves:
        pos = V((pos[0], pos[1], pos[2] + MU.altura(pos[0], pos[1])))
        mira = V((mira[0], mira[1], mira[2] + MU.altura(mira[0], mira[1])))
        o.location = pos
        o.rotation_euler = (mira - pos).to_track_quat('-Z', 'Y').to_euler()
        c.lens = lente
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_euler', frame=f)
        c.keyframe_insert('lens', frame=f)
    cena.camera = o
    cena.frame_start, cena.frame_end = 1, chaves[-1][0]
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
    ap.add_argument('--plano', required=True, choices=list(PLANOS))
    ap.add_argument('--res', default='540x960')
    ap.add_argument('--amostras', type=int, default=24)
    ap.add_argument('--quadros', default='')
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    cena = monta(a.plano)
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    os.makedirs(a.saida, exist_ok=True)
    if '-' in a.quadros:
        i, j = map(int, a.quadros.split('-'))
        lista = range(i, j + 1)
    else:
        lista = [int(x) for x in a.quadros.split(',')] if a.quadros else range(1, cena.frame_end + 1)
    for f in lista:
        arq = os.path.join(a.saida, f'q{f:04d}.png')
        if os.path.exists(arq):
            continue
        cena.frame_set(f)
        cena.render.filepath = arq
        bpy.ops.render.render(write_still=True)
        print('OK', f, flush=True)
