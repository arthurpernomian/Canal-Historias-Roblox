"""S16, o muro das múmias: o muro de pedra enorme e milhares de múmias com picareta cavando [usuário, 22/12/2026].

Unidade = 1 stud do boneco (o Kromo tem uns 5,2). O muro corre no eixo x, com a face de fora (a das múmias) virada para -y.
Render leve: as múmias da multidão são 4 coleções simples (bloco + braço com picareta) repetidas como instâncias, cada coleção
com a batida da picareta numa fase diferente; as múmias completas (gente16) só entram perto da câmera, nas cenas.

Prova: blender -b --python muro.py -- SAIDA [--res 720x1280] [--amostras 32] [--quadro 1]
"""
import argparse
import math
import os
import random
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
PH = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'polyhaven')
ALTURA, METADE, ESPESSURA = 260.0, 5000.0, 80.0          # o muro: uns 73 m de alto
FACE_Y = -ESPESSURA / 2
QPS = 30
BATIDA = 36                                               # uma picaretada a cada 1,2 s


# ---------------------------------------------------------------- materiais

def _no(nt, tipo, **k):
    n = nt.nodes.new(tipo)
    for a, v in k.items():
        setattr(n, a, v)
    return n


def textura(nome, chave, escala, cor_mult=None):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc, mp = _no(nt, 'ShaderNodeTexCoord'), _no(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (escala,) * 3
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    saidas = {}
    for suf in ('diff', 'rough', 'nor_gl'):
        im = _no(nt, 'ShaderNodeTexImage')
        im.image = bpy.data.images.load(os.path.join(PH, f'{chave}_{suf}_2k.jpg'), check_existing=True)
        im.projection, im.projection_blend = 'BOX', 0.3
        if suf != 'diff':
            im.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs[0], im.inputs[0])
        saidas[suf] = im
    cor = saidas['diff'].outputs['Color']
    if cor_mult:
        mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
        mx.inputs['Factor'].default_value = 1.0
        mx.inputs[7].default_value = (*cor_mult, 1)
        nt.links.new(cor, mx.inputs[6])
        cor = mx.outputs[2]
    nt.links.new(cor, b.inputs['Base Color'])
    nt.links.new(saidas['rough'].outputs['Color'], b.inputs['Roughness'])
    nm = _no(nt, 'ShaderNodeNormalMap')
    nt.links.new(saidas['nor_gl'].outputs['Color'], nm.inputs['Color'])
    nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m, nt, b, cor


def mat_muro():
    """Pedra do Poly Haven com os blocos grandes do muro por cima (juntas fundas e cada bloco num tom)."""
    m, nt, b, cor = textura('muro_pedra', 'rock_wall_08', 0.022, (0.92, 0.82, 0.68))
    tc = _no(nt, 'ShaderNodeTexCoord')
    br = _no(nt, 'ShaderNodeTexBrick')
    br.offset, br.squash = 0.5, 1.0
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Brick Width'].default_value = 34.0
    br.inputs['Row Height'].default_value = 15.0
    br.inputs['Mortar Size'].default_value = 0.7
    br.inputs['Mortar Smooth'].default_value = 0.3
    br.inputs['Color1'].default_value = (1.0, 1.0, 1.0, 1)
    br.inputs['Color2'].default_value = (0.72, 0.66, 0.58, 1)
    br.inputs['Mortar'].default_value = (0.25, 0.22, 0.2, 1)
    # x ao longo do muro e z para cima: as faces da frente usam (x, z)
    sep, com = _no(nt, 'ShaderNodeSeparateXYZ'), _no(nt, 'ShaderNodeCombineXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs[0])
    nt.links.new(sep.outputs['X'], com.inputs['X'])
    nt.links.new(sep.outputs['Z'], com.inputs['Y'])
    nt.links.new(com.outputs[0], br.inputs['Vector'])
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    nt.links.new(cor, mx.inputs[6])
    nt.links.new(br.outputs['Color'], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    bump = _no(nt, 'ShaderNodeBump')
    bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = 0.8, 1.5
    nt.links.new(br.outputs['Fac'], bump.inputs['Height'])
    nm = next(n for n in nt.nodes if n.type == 'NORMAL_MAP')
    nt.links.new(nm.outputs['Normal'], bump.inputs['Normal'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_cor(nome, cor, rug=0.8, emite=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    if emite:
        b.inputs['Emission Color'].default_value = (*cor, 1)
        b.inputs['Emission Strength'].default_value = emite
    return m


def mat_faixas(nome, tom):
    """Pano de faixas para as múmias de longe: listras finas tortas em dois tons."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = _no(nt, 'ShaderNodeTexCoord')
    w = _no(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='Z')
    w.inputs['Scale'].default_value = 2.2
    w.inputs['Distortion'].default_value = 3.0
    w.inputs['Detail'].default_value = 1.0
    nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
    r = _no(nt, 'ShaderNodeValToRGB')
    r.color_ramp.elements[0].color = (tom[0] * 0.62, tom[1] * 0.6, tom[2] * 0.55, 1)
    r.color_ramp.elements[0].position = 0.12
    r.color_ramp.elements[1].color = (*tom, 1)
    r.color_ramp.elements[1].position = 0.3
    nt.links.new(w.outputs['Fac'], r.inputs['Fac'])
    nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.95
    return m


# ---------------------------------------------------------------- peças

def caixa(nome, tam, centro, m, col=None, giro=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=centro, rotation=giro)
    o = bpy.context.object
    o.name, o.scale = nome, tam
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(m)
    if col:
        for c in o.users_collection:
            c.objects.unlink(o)
        col.objects.link(o)
    return o


def muro(mp):
    o = caixa('muro', (2 * METADE, ESPESSURA, ALTURA), (0, 0, ALTURA / 2), mp)
    bv = o.modifiers.new('b', 'BEVEL')
    bv.width, bv.segments = 1.5, 2
    # ameias no alto
    am = caixa('ameia', (18, ESPESSURA * 0.35, 16), (-METADE + 9, FACE_Y + ESPESSURA * 0.175, ALTURA + 8), mp)
    ar = am.modifiers.new('a', 'ARRAY')
    ar.count, ar.relative_offset_displace = int(2 * METADE / 34), (34 / 18, 0, 0)
    # torres a cada 900
    for x in range(-4500, 4501, 900):
        t = caixa(f'torre{x}', (70, ESPESSURA + 50, ALTURA + 40), (x, 0, (ALTURA + 40) / 2), mp)
        t.modifiers.new('b', 'BEVEL').width = 1.5
    # a base do muro, mais larga, já esburacada pelas picaretas
    caixa('sapata', (2 * METADE, 20, 22), (0, FACE_Y - 10, 11), mp)


def buracos(r, escuro, pedra):
    """Marcas das escavações na base: buracos escuros e montes de pedra solta."""
    for i in range(260):
        x = r.uniform(-3000, 3000)
        w, h = r.uniform(8, 30), r.uniform(6, 24)
        caixa('buraco', (w, 3, h), (x, FACE_Y - 19.2, 4 + h / 2 + r.uniform(0, 10)), escuro)
    entulho = bpy.data.meshes.new('entulho')
    import bmesh
    bm = bmesh.new()
    for i in range(1400):
        x, y = r.uniform(-3200, 3200), FACE_Y - 22 - abs(r.gauss(0, 14))
        s = r.uniform(0.6, 2.8)
        rr = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s)
        for v in rr['verts']:
            v.co = V((v.co.x * r.uniform(0.8, 1.4) + x, v.co.y + y, v.co.z * 0.7 + s * 0.4))
    bm.to_mesh(entulho)
    o = bpy.data.objects.new('entulho', entulho)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(pedra)


def chao():
    m, nt, b, cor = textura('chao_terra', 'dry_ground_rocks', 0.02, (0.95, 0.85, 0.72))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -6000, 0))
    o = bpy.context.object
    o.name, o.scale = 'chao', (20000, 12000, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 4000, 0.2))      # o lado de dentro (não aparece de frente)
    bpy.context.object.scale = (20000, 8000, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.context.object.data.materials.append(m)


# ---------------------------------------------------------------- multidão

def molde_mumia(k, tons, ferro, cabo):
    """Múmia simples (de longe): corpo inteiro numa malha e o braço com a picareta em outro objeto, que bate."""
    col = bpy.data.collections.new(f'mumia_simples{k}')
    bpy.context.scene.collection.children.link(col)
    pano = mat_faixas(f'faixa_longe{k}', tons[k % len(tons)])
    partes = [((2, 1, 2), (0, 0, 3)), ((1, 1, 2), (-0.5, 0, 1)), ((1, 1, 2), (0.5, 0, 1)), ((1, 1, 2), (1.5, 0, 3)), ((1.15, 1.15, 1.15), (0, 0, 4.6))]
    objs = [caixa(f'm{k}_p', t, c, pano, col) for t, c in partes]
    for o in objs[1:]:
        o.select_set(True)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    corpo = bpy.context.object
    corpo.name = f'm{k}_corpo'
    # o braço direito (x negativo) gira no ombro
    om = bpy.data.objects.new(f'm{k}_ombro', None)
    col.objects.link(om)
    om.location = (-1.5, 0, 3.9)
    pecas = [caixa(f'm{k}_braco', (1, 1, 2), (-1.5, 0, 3), pano, col),
             caixa(f'm{k}_cabo', (0.16, 0.16, 3.0), (-1.5, -1.1, 2.15), cabo, col, (math.radians(90), 0, 0)),
             caixa(f'm{k}_ferro', (0.18, 0.2, 1.7), (-1.5, -2.5, 2.15), ferro, col)]
    for p in pecas:
        p.parent = om
        p.matrix_parent_inverse = om.matrix_world.inverted()
    # batida: levanta devagar e desce rápido
    fase = k * BATIDA // 4
    om.rotation_mode = 'XYZ'
    for ciclo in range(-1, 40):
        f0 = ciclo * BATIDA + fase
        for df, ang in ((0, -55), (int(BATIDA * 0.65), -175), (int(BATIDA * 0.82), -178), (BATIDA, -55)):
            om.rotation_euler.x = math.radians(ang)
            om.keyframe_insert('rotation_euler', index=0, frame=f0 + df)
    bpy.context.view_layer.layer_collection.children[col.name].exclude = True   # o molde fica fora da cena; só as instâncias aparecem
    return col


def multidao(r, moldes, n=9000):
    alvo = bpy.data.collections.new('multidao')
    bpy.context.scene.collection.children.link(alvo)
    for i in range(n):
        x = r.uniform(-1800, 1800) if r.random() < 0.85 else r.uniform(-4000, 4000)
        d = 28 + abs(r.gauss(0, 1)) * 180 if r.random() < 0.8 else r.uniform(60, 1600)
        e = bpy.data.objects.new('mumia', None)
        e.instance_type, e.instance_collection = 'COLLECTION', r.choice(moldes)
        e.location = (x, FACE_Y - d, 0)
        perto = d < 120
        e.rotation_euler.z = math.pi + (r.uniform(-0.35, 0.35) if perto else r.uniform(-1.2, 1.2))   # perto do muro, de frente para ele
        s = r.uniform(0.92, 1.12)
        e.scale = (s, s, s * r.uniform(0.95, 1.08))
        alvo.objects.link(e)
    return alvo


# ---------------------------------------------------------------- luz e câmera

def ceu(cena):
    w = bpy.data.worlds.new('ceu16')
    cena.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    env = _no(nt, 'ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(os.path.join(PH, 'kloofendal_48d_partly_cloudy_puresky_4k.hdr'), check_existing=True)
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    mx.inputs[7].default_value = (1.0, 0.62, 0.40, 1)                   # fim de tarde empoeirado
    nt.links.new(env.outputs['Color'], mx.inputs[6])
    nt.links.new(mx.outputs[2], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 0.55
    sol = bpy.data.lights.new('sol', 'SUN')
    sol.energy, sol.color, sol.angle = 3.2, (1.0, 0.72, 0.45), math.radians(2.5)
    o = bpy.data.objects.new('sol', sol)
    cena.collection.objects.link(o)
    o.rotation_euler = (math.radians(74), 0, math.radians(-38))         # baixo, de lado: a sombra das ameias desce pelo muro
    # poeira: névoa fina que deixa o fundo da multidão e o muro longe mais claros
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -3000, 550))
    nv = bpy.context.object
    nv.name, nv.scale = 'poeira', (16000, 12000, 1300)       # a base fica abaixo do chão: borda de volume no chão escurece
    m = bpy.data.materials.new('poeira')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    vol = _no(nt, 'ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value = (0.95, 0.72, 0.52, 1)
    vol.inputs['Density'].default_value = 0.00022
    nt.links.new(vol.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    nv.data.materials.append(m)
    nv.visible_shadow = False


def camera(cena, pos, mira, lente):
    c = bpy.data.cameras.new('cam')
    c.lens, c.clip_end = lente, 40000
    o = bpy.data.objects.new('cam', c)
    cena.collection.objects.link(o)
    o.location = pos
    d = V(mira) - V(pos)
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cena.camera = o
    return o


VISTAS = {
    '1-geral': ((-160, -560, 10), (90, 0, 170), 20),
    '2-base': ((40, -150, 7), (-30, FACE_Y, 60), 20),
    '3-de-cima': ((-900, -900, 520), (200, -60, 60), 28),
    '4-multidao': ((-80, -130, 16), (500, -50, 70), 24),
}


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    r = random.Random(16)
    mp = mat_muro()
    escuro = mat_cor('buraco', (0.02, 0.018, 0.015), 1.0)
    pedra, _, _, _ = textura('pedra_solta', 'rock_wall_08', 0.2, (0.9, 0.8, 0.66))
    muro(mp)
    buracos(r, escuro, pedra)
    chao()
    ferro, cabo = mat_cor('ferro', (0.06, 0.06, 0.065), 0.45), mat_cor('cabo', (0.22, 0.12, 0.05), 0.7)
    tons = [(0.31, 0.26, 0.18), (0.27, 0.24, 0.19), (0.32, 0.25, 0.16), (0.29, 0.245, 0.18)]
    moldes = [molde_mumia(k, tons, ferro, cabo) for k in range(4)]
    multidao(r, moldes)
    ceu(cena)
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'GPU'
    cena.cycles.use_denoising = True
    cena.cycles.max_bounces, cena.cycles.volume_bounces = 6, 0
    cena.render.fps = QPS
    cena.view_settings.view_transform = 'AgX'
    cena.view_settings.look = 'AgX - Medium High Contrast'
    pref = bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type = 'OPTIX'
    pref.get_devices()
    for d in pref.devices:
        d.use = d.type == 'OPTIX'
    return cena


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--res', default='720x1280')
    ap.add_argument('--amostras', type=int, default=32)
    ap.add_argument('--quadro', type=int, default=20)
    ap.add_argument('--vistas', default=','.join(VISTAS))
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    cena = monta()
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    cena.frame_set(a.quadro)
    os.makedirs(a.saida, exist_ok=True)
    for nome in a.vistas.split(','):
        camera(cena, *VISTAS[nome])
        cena.render.filepath = os.path.join(a.saida, nome + '.png')
        bpy.ops.render.render(write_still=True)
        print('FOTO', nome, flush=True)
