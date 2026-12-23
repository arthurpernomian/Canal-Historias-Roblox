"""S16: a sala da joia, dentro da cidade [história do S16: "Os monstros não queriam os humanos, queriam a joia que os humanos roubaram
deles [...] os humanos usam ela para aumentar suas próprias vidas. o homem mais rico da cidade vivia por 500 anos."].

Salão de arenito feito com as peças do kit "Desert Fortress" (o mesmo do muro), piso polido, pilares, a joia brilhando num pedestal de
ouro no meio, o homem rico e o conselheiro conversando, e o Kromo escondido atrás de um pilar (S16_KROMO=1).

Prova: blender -b --python sala.py -- SAIDA [--res 540x960] [--amostras 24] [--vistas 1-sala,2-joia,3-conversa]
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import muro as MU  # noqa: E402

E = 3.0                                                     # o kit aqui em tamanho de gente (1 m = 3,6 studs; um pouco menor)
LARG, FUNDO, ALT = 120.0, 140.0, 60.0                        # o salão, em studs
JOIA = V((0, 30, 0))


def _kit():
    arq = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 's16', 'kit_deserto.blend')
    with bpy.data.libraries.load(arq) as (de, para):
        para.meshes = [m for m in de.meshes if m.startswith('kit_')]
    return {m.name: m for m in para.meshes}


def _poe(K, nome, pos, giro, esc=E):
    o = bpy.data.objects.new(nome, K[nome])
    o.location, o.rotation_euler.z, o.scale = pos, giro, (esc,) * 3
    bpy.context.scene.collection.objects.link(o)
    return o


def mat_piso():
    """Piso de lajotas grandes de arenito com textura de pedra de verdade (Poly Haven), juntas escuras e um brilho de polido
    [usuário, 22/12/2026: "coloque uma textura no suporte da joia e no chão"]."""
    m, nt, b, cor = MU.textura('piso_salao', 'rock_wall_08', 0.022, (1.9, 1.45, 1.0))
    br = MU._no(nt, 'ShaderNodeTexBrick')
    br.inputs['Scale'].default_value = 0.035
    br.inputs['Mortar Size'].default_value = 0.01
    br.inputs['Color1'].default_value = (1.0, 1.0, 1.0, 1)
    br.inputs['Color2'].default_value = (0.8, 0.74, 0.68, 1)
    br.inputs['Mortar'].default_value = (0.12, 0.09, 0.07, 1)
    br.inputs['Brick Width'].default_value = 1.0
    br.inputs['Row Height'].default_value = 1.0
    tc = MU._no(nt, 'ShaderNodeTexCoord')
    nt.links.new(tc.outputs['Object'], br.inputs['Vector'])
    mx = MU._no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    nt.links.new(cor, mx.inputs[6])
    nt.links.new(br.outputs['Color'], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    for l in list(b.inputs['Roughness'].links):
        nt.links.remove(l)
    b.inputs['Roughness'].default_value = 0.28
    return m


def mat_ouro_lavrado():
    """Ouro velho lavrado do pedestal: metal com a textura de pedra no relevo e na rugosidade (marcas, gastos, sujeira nas frestas)."""
    m, nt, b, cor = MU.textura('ouro_pedestal', 'rock_wall_08', 0.35, (1.0, 0.72, 0.28))
    b.inputs['Metallic'].default_value = 1.0
    for l in list(b.inputs['Base Color'].links):                        # a cor fica ouro; a pedra só dá relevo e gasto
        nt.links.remove(l)
    b.inputs['Base Color'].default_value = (0.95, 0.66, 0.24, 1)
    nm = next(n for n in nt.nodes if n.type == 'NORMAL_MAP')
    nm.inputs['Strength'].default_value = 1.6
    return m


def joia(cena):
    """A joia: pedra lapidada verde-água que brilha, num pedestal de ouro em degraus, com uma luz própria."""
    import bmesh
    ouro = mat_ouro_lavrado()
    degraus = ((3.2, 0.6), (2.5, 0.6), (1.6, 3.2), (2.1, 0.5))           # na altura do peito de uma pessoa
    for k, (r_, h) in enumerate(degraus):
        z = sum(hh for _, hh in degraus[:k])
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=r_, depth=h, location=JOIA + V((0, 0, z + h / 2)))
        bpy.context.object.data.materials.append(ouro)
    topo = sum(hh for _, hh in degraus)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    for v in bm.verts:
        v.co.z *= 1.6
    me = bpy.data.meshes.new('joia')
    bm.to_mesh(me)
    bm.free()
    m = bpy.data.materials.new('joia')
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.05, 0.75, 0.55, 1)
    b.inputs['Transmission Weight'].default_value = 0.6
    b.inputs['Roughness'].default_value = 0.05
    b.inputs['Emission Color'].default_value = (0.2, 1.0, 0.8, 1)
    b.inputs['Emission Strength'].default_value = 0.55
    me.materials.append(m)
    o = bpy.data.objects.new('joia', me)
    o.location = JOIA + V((0, 0, topo + 1.3))
    o.scale = (0.8, 0.8, 0.8)
    cena.collection.objects.link(o)
    o.rotation_euler.z = 0.0
    o.keyframe_insert('rotation_euler', index=2, frame=1)
    o.rotation_euler.z = math.radians(180)
    o.keyframe_insert('rotation_euler', index=2, frame=300)            # gira devagar
    l = bpy.data.lights.new('luz_joia', 'POINT')
    l.energy, l.color, l.shadow_soft_size = 2500, (0.3, 1.0, 0.8), 1.0
    lo = bpy.data.objects.new('luz_joia', l)
    lo.location = o.location + V((0, -3.0, 3.0))                      # fora da pedra: ela brilha sem estourar de branco
    cena.collection.objects.link(lo)
    return o


def salao(K):
    MU.caixa('piso', (LARG, FUNDO, 1), (0, 20, -0.5), mat_piso())
    teto = MU.caixa('teto', (LARG, FUNDO, 2), (0, 20, ALT + 1), MU.mat_cor('teto', (0.30, 0.20, 0.12), 0.8))
    teto.visible_camera = True
    w = 15.4 * E                                                       # paredes de blocos do kit, em fileiras
    for lado, (x0, y0, giro, comp) in {'fundo': (0, 20 + FUNDO / 2, math.pi, LARG), 'esq': (-LARG / 2, 20, -math.pi / 2, FUNDO),
                                       'dir': (LARG / 2, 20, math.pi / 2, FUNDO)}.items():
        n = int(comp / w) + 2
        for i in range(n):
            t = -comp / 2 + (i + 0.5) * comp / n
            for z in range(0, int(ALT), int(8.0 * E)):
                d = V((math.cos(giro), math.sin(giro), 0))
                pos = V((x0, y0, z)) + d * t
                _poe(K, 'kit_WallBlock', pos, giro + math.pi)
    for sx in (-1, 1):                                                 # pilares em duas filas, para o Kromo se esconder
        for y in (-25, 5, 35, 65):
            _poe(K, 'kit_Wall_Tall.001', (sx * 32, y, 0), 0, E * 1.25)
    _poe(K, 'kit_Entrance_Frame', (0, 20 + FUNDO / 2 - 4, 0), math.pi, E * 0.9)   # o arco do fundo, atrás da joia
    for sx in (-1, 1):                                                 # tochas de luz quente
        for y in (-25, 35):
            l = bpy.data.lights.new('tocha', 'POINT')
            l.energy, l.color, l.shadow_soft_size = 14000, (1.0, 0.62, 0.3), 3.0
            o = bpy.data.objects.new('tocha', l)
            o.location = (sx * 26, y, 22)
            bpy.context.scene.collection.objects.link(o)


def _boneco(nome, faz, cara, olhos, pasta, pos, giro):
    import gente16 as G16
    rv = G16.rv
    J = faz(nome)
    rv.modelo('classico', 'classica')
    rv.R.cor_dos_olhos(olhos)
    arq = os.path.join(pasta, f'{nome}_0001.png')
    rv.desenhar(rv.POSES[cara], 0).resize((640, 640)).save(arq)
    rv.aplicar(J, pasta, nome, 1)
    for n in J['cabeca'].data.materials[0].node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image.source = 'FILE'
    J['raiz'].location, J['raiz'].rotation_euler.z = pos, giro
    J['raiz'].scale = (MU.ALTURA_COMUM,) * 3
    return J


VISTAS = {
    '1-sala': ((0, -60, 22), (0, 40, 14), 22),
    '2-joia': ((5, 18, 7), (0, 30, 5.5), 35),
    '3-conversa': ((-10, 8, 7), (1, 25, 6), 28),
    '4-kromo': ((-13, -36, 8), (-21, -14, 6.5), 32),
    '5-roubo': ((6, 14, 6.5), (-1, 26, 5.5), 30),
    '6-roubo-longe': ((10, 0, 9), (-1, 26, 5), 26),
}


# planos do S16 com câmera andando (roteiros/s16-muro-dos-monstros/planos.md): (env, [(quadro, posição, mira, lente), ...])
PLANOS = {
    'corredor': ('S16_KROMO', [(1, (-27, -32, 7), (-20.5, -15, 6.5), 30), (81, (-24, -29, 7.2), (-18, -10, 6.5), 32)]),          # P20
    'sala': ('S16_KROMO', [(1, (0, -60, 22), (0, 40, 14), 22), (112, (2, -8, 11), (0, 30, 7), 26)]),                             # P21
    'conversa1': ('S16_KROMO', [(1, (-25, -24, 7.5), (0, 24, 6), 28), (108, (-23.5, -22, 7.5), (0, 24, 6), 30)]),              # P22a
    'conversa2': ('', [(1, (-1.5, 13, 7.4), (-5, 26, 7.2), 45), (143, (-2.5, 14, 7.4), (-5, 26, 7.2), 48)]),                   # P22b
    'conversa3': ('', [(1, (3.5, 11, 7.2), (6, 24, 6.9), 45), (79, (2.8, 12, 7.2), (6, 24, 6.9), 48)]),                        # P22c
    'conversa4': ('', [(1, (-9, 11, 7), (-2, 28, 6.5), 32), (112, (-7, 15, 7), (-1, 29, 6.5), 36)]),                           # P22d
    'entende': ('S16_KROMO', [(1, (-18.8, -9.2, 7.3), (-20.5, -15, 7.2), 45), (137, (-19.2, -10.2, 7.3), (-20.5, -15, 7.2), 50)]),  # P23a
    'roubo': ('S16_ROUBO', [(1, (6, 14, 6.5), (-1, 26, 5.5), 30), (110, (4, 16.5, 6.2), (-1, 26, 5.8), 34)]),                  # P26
}


def camera_andando(cena, chaves):
    c = bpy.data.cameras.new('cam_plano')
    o = bpy.data.objects.new('cam_plano', c)
    cena.collection.objects.link(o)
    for f, pos, mira, lente in chaves:
        o.location = pos
        o.rotation_euler = (V(mira) - V(pos)).to_track_quat('-Z', 'Y').to_euler()
        c.lens = lente
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_euler', frame=f)
        c.keyframe_insert('lens', frame=f)
    cena.camera = o
    cena.frame_start, cena.frame_end = 1, chaves[-1][0]


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    K = _kit()
    salao(K)
    joia(cena)
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s16')
    os.makedirs(pasta, exist_ok=True)
    import gente16 as G16
    if not os.environ.get('S16_ROUBO'):                               # no roubo, a sala está vazia
        if os.environ.get('S16_JOIA_FORTE'):                          # o rico usando a joia: ela brilha mais
            jm = bpy.data.materials['joia'].node_tree.nodes['Principled BSDF']
            for f, v in ((1, 0.55), (40, 2.5), (112, 3.0)):
                jm.inputs['Emission Strength'].default_value = v
                jm.inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
        _boneco('rico', G16.rico, 'velho', 'castanho', pasta, JOIA + V((-5, -4, 0)), -0.9)
        _boneco('conselheiro', G16.conselheiro, 'neutro', 'castanho', pasta, JOIA + V((6, -6, 0)), 0.8)
    if os.environ.get('S16_ROUBO'):                                   # o Kromo pega a joia [história: "O kromo vai roubar a reliquia"]
        J = _boneco('kromo', lambda n: G16.B.kromo(nome=n), 'travesso', 'azul', pasta, JOIA + V((-1.5, -5.5, 0)), 0.62)   # de frente para a câmera
        om = J['ombro_e']
        om.rotation_euler.x = math.radians(-168)                       # a joia levantada acima da cabeça
        bpy.context.view_layer.update()
        mao = om.matrix_world @ V((0, 0, -2.0))
        joia_o = bpy.data.objects['joia']
        joia_o.animation_data_clear()
        joia_o.location = mao + V((0, 0, -0.35))                    # presa na mão (a base dela entra um pouco no punho)
        joia_o.scale = (0.42, 0.42, 0.42)
        joia_o.parent = om
        joia_o.matrix_parent_inverse = om.matrix_world.inverted()
        bpy.data.objects['luz_joia'].location = joia_o.matrix_world.translation + V((0, -3, 2))
    elif os.environ.get('S16_KROMO'):
        _boneco('kromo', lambda n: G16.B.kromo(nome=n), os.environ.get('S16_KROMO_CARA', 'psiu'), 'azul', pasta, V((-20.5, -15, 0)), math.pi - 0.35)   # colado na quina do pilar, espiando a joia
    w = bpy.data.worlds.new('noite_dentro')
    cena.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.09, 0.07, 0.05, 1)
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
    ap.add_argument('--res', default='540x960')
    ap.add_argument('--amostras', type=int, default=24)
    ap.add_argument('--vistas', default=','.join(VISTAS))
    ap.add_argument('--plano', default='', help='plano com câmera andando: ' + ', '.join(PLANOS))
    ap.add_argument('--quadros', default='')
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if a.plano:
        env = PLANOS[a.plano][0]
        if env:
            os.environ[env] = '1'
        if a.plano == 'entende':
            os.environ['S16_KROMO_CARA'] = 'choque'
        if a.plano == 'conversa4':
            os.environ['S16_JOIA_FORTE'] = '1'
    cena = monta()
    if a.plano:
        camera_andando(cena, PLANOS[a.plano][1])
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
        sys.exit(0)
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    os.makedirs(a.saida, exist_ok=True)
    cena.frame_set(1)
    for nome in a.vistas.split(','):
        MU.camera(cena, *VISTAS[nome])
        cena.render.filepath = os.path.join(a.saida, nome + '.png')
        bpy.ops.render.render(write_still=True)
        print('FOTO', nome, flush=True)
