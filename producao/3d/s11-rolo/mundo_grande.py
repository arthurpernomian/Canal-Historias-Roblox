"""Mundo Grande: a direção de arte das referências (cerebro/biblia/kromo-lore.md, parte 4.1) em peças reaproveitáveis.

- Modelos do Poly Haven (CC0), baixados em %LOCALAPPDATA%/kromo3d-cache/polyhaven/modelos (fora do git), entram como cópias leves (instâncias de coleção).
- Mar de verdade (Ocean Modifier, com espuma) perto da ilha e um plano igual até o horizonte.
- Cidade no morro do outro lado do mar, com névoa de distância.
- Render no Cycles com denoiser (luz de verdade), névoa no ar e sol quente.
Escala: 1 unidade ~ 0,28 m, então um modelo em metros entra x 3,57.
"""
import glob
import math
import os
import random

import bpy
from mathutils import Vector

V = Vector
PHM = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'polyhaven', 'modelos')
M2U = 1 / 0.28
_KIT = {}


def kit(nome, filtro=None):
    """Uma coleção (fora da cena) com as peças LOD0 (ou sem LOD) do modelo. filtro: só os objetos com esse pedaço no nome."""
    chave = (nome, filtro)
    if chave in _KIT:
        return _KIT[chave]
    bl = glob.glob(os.path.join(PHM, nome, '*.blend'))[0]
    with bpy.data.libraries.load(bl, link=False) as (a, b):
        b.objects = a.objects
    col = bpy.data.collections.new('kit_' + nome + ('_' + filtro if filtro else ''))
    objs = [o for o in b.objects if o]
    nomes = {o.name for o in objs}
    for o in objs:
        n = o.name
        if '_LOD' in n and not n.endswith('_LOD0') and not ('_LOD0.' in n):
            continue
        if filtro and filtro not in n and o.type == 'MESH' and not o.parent:
            continue
        col.objects.link(o)
    # filhos de partículas e de nós precisam existir, mas fora da vista
    for o in col.objects:
        o['vestido'] = True
    for m in bpy.data.materials:
        m['vestido'] = True                      # o texturas.vestir_cenario() do motor não mexe nos materiais do Poly Haven
    _KIT[chave] = col
    return col


def pecas(nome):
    """As peças soltas (LOD0) de um modelo modular, por nome."""
    col = kit(nome)
    return {o.name: o for o in col.objects if o.type == 'MESH'}


def poe(col, pos, giro=0.0, esc=1.0, nome='inst'):
    e = bpy.data.objects.new(nome, None)
    e.instance_type, e.instance_collection = 'COLLECTION', col
    e.location, e.rotation_euler, e.scale = pos, (0, 0, giro), (esc * M2U,) * 3
    bpy.context.scene.collection.objects.link(e)
    return e


def so_uma(nome, obj, pos, giro=0.0, esc=1.0, tombo=(0, 0)):
    """Uma peça só de um modelo (ex.: uma das rochas do conjunto), como cópia leve."""
    o = obj.copy()
    bpy.context.scene.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = pos, (tombo[0], tombo[1], giro), (esc * M2U,) * 3
    o['vestido'] = True
    return o


# ---------------------------------------------------------------- mar

def oceano(cena, raio_ilha, z=-41.0):
    """Ondas de verdade num quadrado em volta da ilha e um plano com o mesmo material até o horizonte."""
    bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 0, z))
    o = bpy.context.object
    o.name = 'oceano_s11'
    oc = o.modifiers.new('ondas', 'OCEAN')
    oc.geometry_mode = 'GENERATE'
    oc.resolution = int(os.environ.get('OCEANO_RES', '7'))
    oc.spatial_size = 420
    oc.repeat_x = oc.repeat_y = 46
    oc.wave_scale = 2.4
    oc.choppiness = 1.2
    oc.wind_velocity = 18
    oc.use_foam = False                          # a espuma do modificador desenha uma malha branca vista de cima (testado em 18/12)
    oc.time = 0.0
    oc.keyframe_insert('time', frame=1)
    oc.time = 60.0
    oc.keyframe_insert('time', frame=1 + 60 * 30)
    o.location = (-420 * 23, -420 * 23, z)
    m = mat_mar()
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    o['vestido'] = True
    bpy.ops.mesh.primitive_plane_add(size=80000, location=(0, 0, z - 0.6))
    p = bpy.context.object
    p.name = 'mar_longe_s11'
    p.data.materials.append(m)
    p['vestido'] = True
    return o


def mat_mar():
    m = bpy.data.materials.get('mar_mg')
    if m:
        return m
    m = bpy.data.materials.new('mar_mg')
    m['vestido'] = True
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.006, 0.07, 0.085, 1)
    b.inputs['Roughness'].default_value = 0.04
    b.inputs['Transmission Weight'].default_value = 0.0
    b.inputs['Subsurface Weight'].default_value = 0.08
    b.inputs['Subsurface Radius'].default_value = (0.1, 0.6, 0.6)
    at = nt.nodes.new('ShaderNodeAttribute')
    at.attribute_name = 'espuma'
    rp = nt.nodes.new('ShaderNodeMapRange')
    rp.inputs['From Min'].default_value, rp.inputs['From Max'].default_value = 0.8, 1.0
    nt.links.new(at.outputs['Fac'], rp.inputs['Value'])
    mx = nt.nodes.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    nt.links.new(rp.outputs[0], mx.inputs['Factor'])
    mx.inputs[6].default_value = (0.006, 0.07, 0.085, 1)
    mx.inputs[7].default_value = (0.85, 0.9, 0.92, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = 0.04, 0.6
    nt.links.new(rp.outputs[0], mr.inputs['Value'])
    nt.links.new(mr.outputs[0], b.inputs['Roughness'])
    # ondinhas finas por cima das ondas grandes
    tc = nt.nodes.new('ShaderNodeTexCoord')
    ns = nt.nodes.new('ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value = 0.6
    ns.inputs['Detail'].default_value = 8
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    bp = nt.nodes.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = 0.12
    nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


# ---------------------------------------------------------------- a beira da ilha

def beira(raio, semente=5):
    """Falésias e rochas em volta da ilha, viradas para fora, descendo até o mar."""
    rnd = random.Random(semente)
    cl1 = pecas('coastal_cliff_01')
    cl2 = pecas('coastal_cliff_02')
    falesias = [o for o in list(cl1.values()) + list(cl2.values())]
    n, a = 0, 0.0
    while a < 2 * math.pi:
        f = rnd.choice(falesias)
        larg = f.dimensions.x * M2U * 1.6
        esc = 1.6 * rnd.uniform(0.9, 1.15)
        r = raio + 6
        so_uma('falesia', f, (r * math.cos(a), r * math.sin(a), -38), giro=a + math.pi / 2 + rnd.uniform(-0.08, 0.08), esc=esc)
        a += larg * 0.82 / raio
        n += 1
    pedras = pecas('rock_moss_set_01')
    lista = list(pedras.values())
    for k in range(int(220 * raio / 1200)):
        a = rnd.uniform(0, 2 * math.pi)
        r = raio + rnd.uniform(-30, 40)
        so_uma('pedra', rnd.choice(lista), (r * math.cos(a), r * math.sin(a), rnd.uniform(-44, -2) if r > raio else -0.5),
               giro=rnd.uniform(0, 6.28), esc=rnd.uniform(1.0, 3.5))
    print(f'beira: {n} falésias', flush=True)


def anel_vivo(r0, r1, semente=8, densidade=1.0):
    """O anel de fora da pista: árvores, moitas, rochas, lampiões e barracas dos costumes (comida, água, escova)."""
    rnd = random.Random(semente)
    arv = [kit('island_tree_01'), kit('island_tree_02'), kit('island_tree_03')]
    moita = list(pecas('shrub_02').values())
    pedras = list(pecas('rock_moss_set_01').values()) + list(pecas('boulder_01').values())
    lamp = kit('street_lamp_01')
    for k in range(int(260 * densidade * r1 / 1200)):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(r0 + 15, r1 - 10)
        poe(rnd.choice(arv), (r * math.cos(a), r * math.sin(a), -0.5), rnd.uniform(0, 6.28), rnd.uniform(1.3, 2.2), 'arvore')
    for k in range(int(900 * densidade * r1 / 1200)):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(r0 - 8, r1)
        so_uma('moita', rnd.choice(moita), (r * math.cos(a), r * math.sin(a), -0.3), rnd.uniform(0, 6.28), rnd.uniform(1.0, 2.2))
    for k in range(int(300 * densidade * r1 / 1200)):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(r0 - 5, r1)
        so_uma('rocha', rnd.choice(pedras), (r * math.cos(a), r * math.sin(a), -0.4), rnd.uniform(0, 6.28), rnd.uniform(0.6, 2.0))
    for k in range(96):                                           # lampiões na beira da pista
        a = k * 2 * math.pi / 96
        r = r0 + 4
        poe(lamp, (r * math.cos(a), r * math.sin(a), 0), a + math.pi / 2, 1.0, 'lampiao')


def pier_e_barcos(raio, ang, semente=3):
    """Um píer de madeira saindo da ilha, barcos e boias no mar."""
    rnd = random.Random(semente)
    p = pecas('modular_wooden_pier')
    sec = p.get('modular_wooden_pier_section_01') or list(p.values())[0]
    passo = sec.dimensions.y * M2U * 0.98
    d = V((math.cos(ang), math.sin(ang), 0))
    for k in range(14):
        pos = d * (raio - 10 + k * passo)
        so_uma('pier', sec, (pos.x, pos.y, -40 + 4 * M2U * 0.0 + 0), giro=ang - math.pi / 2, esc=2.0)
    barco = kit('dutch_ship_medium')
    for k in range(3):
        a = ang + rnd.uniform(-0.25, 0.25)
        r = raio + rnd.uniform(90, 260)
        poe(barco, (r * math.cos(a), r * math.sin(a), -42), a + rnd.uniform(-1, 1), rnd.uniform(1.2, 1.6), 'barco')
    boia = kit('ocean_buoy')
    for k in range(10):
        a = rnd.uniform(0, 2 * math.pi)
        r = raio + rnd.uniform(60, 400)
        poe(boia, (r * math.cos(a), r * math.sin(a), -42), rnd.uniform(0, 6.28), 2.0, 'boia')


def tralha_dos_costumes(r_pista, semente=11):
    """Barracas na beira da pista: comida (cestos, caixotes), água (barris), lanternas. Contam como se vive correndo."""
    rnd = random.Random(semente)
    barris, caixa, cesto, lanterna = kit('wooden_barrels_01'), kit('wooden_crate_01'), kit('wicker_basket_01'), kit('wooden_lantern_01')
    for k in range(int(90 * r_pista / 1040)):
        a = rnd.uniform(0, 2 * math.pi)
        r = r_pista + rnd.uniform(5, 22)
        base = V((r * math.cos(a), r * math.sin(a), 0))
        lado = V((-math.sin(a), math.cos(a), 0))
        poe(barris, base, a, 2.0, 'barris')
        poe(caixa, base + lado * 6, a + 0.3, 2.4, 'caixa')
        poe(caixa, base + lado * 6 + V((0, 0, 1.15)), a + 0.1, 2.4, 'caixa')
        poe(cesto, base + lado * 6 + V((0, 0, 2.3)), a, 2.4, 'cesto')
        poe(lanterna, base + lado * 3 + V((0, 0, 0.0)), a, 2.4, 'lanterna')


# ---------------------------------------------------------------- a cidade no morro

def cidade_morro(centro, semente=7):
    """A cidade mais iluminada do mundo: casas brancas de telhado vermelho subindo um morro verde, torres douradas no alto."""
    rnd = random.Random(semente)
    c = V(centro)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(c.x, c.y, -260), segments=64, ring_count=32)
    morro = bpy.context.object
    morro.name = 'morro_cidade'
    morro.scale = (3400, 1100, 560)
    morro.rotation_euler.z = math.atan2(c.y, c.x) + math.pi / 2
    morro.data.materials.append(mat_simples('morro_verde', (0.09, 0.2, 0.06), 0.9))
    bpy.ops.object.shade_smooth()
    parede, telhado = mat_simples('parede_cidade', (0.85, 0.82, 0.76), 0.6), mat_simples('telhado_cidade', (0.55, 0.13, 0.06), 0.55)
    ouro = mat_simples('ouro_cidade', (0.9, 0.62, 0.18), 0.22, metal=1.0, emite=(1.0, 0.75, 0.35, 0.8))
    janela = mat_simples('janela_cidade', (0.2, 0.2, 0.2), 0.3, emite=(1.0, 0.8, 0.45, 6.0))
    rz = morro.rotation_euler.z
    for k in range(1100):
        u, v = rnd.uniform(-1, 1), rnd.uniform(-1, 0.2)            # mais casas na encosta que dá para a ilha
        if u * u + v * v > 0.92:
            continue
        lx, ly = u * 3400, v * 1100
        h = 560 * math.sqrt(max(0.0, 1 - u * u - v * v)) - 260
        if h < -25:
            continue
        x, y = lx * math.cos(rz) - ly * math.sin(rz), lx * math.sin(rz) + ly * math.cos(rz)
        w, d, a = rnd.uniform(50, 95), rnd.uniform(50, 95), rnd.uniform(45, 100)
        p = c + V((x, y, h + a / 2 - 8))
        bpy.ops.mesh.primitive_cube_add(size=1, location=p)
        cs = bpy.context.object
        cs.scale = (w, d, a)
        cs.rotation_euler.z = rnd.uniform(0, 6.28)
        cs.data.materials.append(parede)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=max(w, d) * 0.78, depth=a * 0.45, location=p + V((0, 0, a / 2 + a * 0.22)))
        tt = bpy.context.object
        tt.rotation_euler.z = cs.rotation_euler.z + math.pi / 4
        tt.data.materials.append(telhado)
        if rnd.random() < 0.55:
            bpy.ops.mesh.primitive_cube_add(size=1, location=p + V((0, 0, -a * 0.1)))
            j = bpy.context.object
            j.scale = (w * 1.01, d * 0.4, a * 0.16)
            j.rotation_euler.z = cs.rotation_euler.z
            j.data.materials.append(janela)
    for k in range(6):                                         # as torres douradas do palácio, no alto
        p = c + V((rnd.uniform(-500, 500), rnd.uniform(-200, 200), 320))
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=rnd.uniform(45, 70), depth=rnd.uniform(220, 380), location=p)
        t = bpy.context.object
        t.data.materials.append(parede)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=t.dimensions.x * 0.62, location=p + V((0, 0, t.dimensions.z / 2 + 10)))
        bpy.context.object.data.materials.append(ouro)


def mat_simples(nome, cor, rug=0.6, metal=0.0, emite=None):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m['vestido'] = True
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    b.inputs['Metallic'].default_value = metal
    if emite:
        b.inputs['Emission Color'].default_value = (*emite[:3], 1)
        b.inputs['Emission Strength'].default_value = emite[3]
    return m


# ---------------------------------------------------------------- luz, ar e render

def cycles(cena, amostras=96):
    """Cycles na placa (OptiX), com denoiser, névoa de distância no ar e cor de cinema."""
    cena.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    for tipo in ('CUDA', 'OPTIX'):                 # o OptiX derruba o render com a névoa (testado em 18/12)
        try:
            pr.compute_device_type = tipo
            pr.get_devices()
            break
        except Exception:
            continue
    for d in pr.devices:
        d.use = d.type != 'CPU'
    c = cena.cycles
    c.device = 'GPU'
    c.samples = amostras
    c.use_denoising = True
    c.volume_step_rate = 4.0
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transparent_max_bounces = 8, 3, 3, 8
    c.use_adaptive_sampling = True
    cena.render.use_motion_blur = True
    cena.view_settings.view_transform = 'AgX'
    cena.view_settings.exposure = 0.35
    try:
        cena.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        pass


def ar(cena, cor=(0.66, 0.78, 0.95), densidade=0.00005):
    """Névoa leve numa caixa enorme em volta de tudo: o horizonte e a cidade ficam azulados, como nas referências.
    No mundo inteiro ela apagaria o céu e o sol no Cycles (testado em 18/12)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 3000))
    cx = bpy.context.object
    cx.name = 'nevoa_s11'
    cx.scale = (170000, 170000, 7000)
    m = bpy.data.materials.new('nevoa_s11')
    m['vestido'] = True
    m.use_nodes = True
    mt = m.node_tree
    for n in list(mt.nodes):
        if n.type == 'BSDF_PRINCIPLED':
            mt.nodes.remove(n)
    v = mt.nodes.new('ShaderNodeVolumePrincipled')
    v.inputs['Color'].default_value = (*cor, 1)
    v.inputs['Density'].default_value = densidade
    v.inputs['Anisotropy'].default_value = 0.5
    out = next(n for n in mt.nodes if n.type == 'OUTPUT_MATERIAL')
    mt.links.new(v.outputs['Volume'], out.inputs['Volume'])
    cx.data.materials.append(m)
    cx.visible_shadow = False


# ---------------------------------------------------------------- modelos do Sketchfab (grátis, CC Attribution; créditos em kromo3d-cache/sketchfab/creditos.txt)

SKF = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'sketchfab')


def importa_gltf(uid, tira=()):
    """Importa o modelo para uma coleção fora da cena (para usar como cópia leve). tira: pedaços de nome de material a descartar."""
    col = bpy.data.collections.get('skf_' + uid)
    if col:
        return col
    g = glob.glob(os.path.join(SKF, uid, '**', '*.gltf'), recursive=True)[0]
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=g)
    novos = [o for o in bpy.data.objects if o not in antes]
    col = bpy.data.collections.new('skf_' + uid)
    for o in novos:
        for c in list(o.users_collection):
            c.objects.unlink(o)
        if o.type == 'MESH' and any(t.lower() in (m.name.lower() if m else '') for m in o.data.materials for t in tira):
            bpy.data.objects.remove(o)
            continue
        col.objects.link(o)
        o['vestido'] = True
    for m in bpy.data.materials:
        m['vestido'] = True
    bpy.context.view_layer.update()
    return col


def caixa_de(col):
    pts = [o.matrix_world @ V(b) for o in col.all_objects if o.type == 'MESH' for b in o.bound_box]
    mn = V((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = V((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return mn, mx


def cidade_porto(centro, largura=5200, giro=0.0, nivel_mar=-41.0):
    """A cidade mais iluminada do mundo: a "Medieval Port City" (TheAvatar, CC Attribution), de blocos como o Roblox, do outro lado do mar."""
    col = importa_gltf('e66255aa77c041ed9517426ee0926856', tira=('water',))
    mn, mx = caixa_de(col)
    esc = largura / max(mx.x - mn.x, mx.y - mn.y)
    e = bpy.data.objects.new('cidade_porto', None)
    e.instance_type, e.instance_collection = 'COLLECTION', col
    meio = (mn + mx) / 2
    col.instance_offset = (meio.x, meio.y, mn.z + (mx.z - mn.z) * 0.55)   # o chão da cidade fica um pouco acima do mar
    e.location = (centro[0], centro[1], nivel_mar + 6)
    e.rotation_euler.z = giro
    e.scale = (esc,) * 3
    bpy.context.scene.collection.objects.link(e)
    print(f'cidade: escala {esc:.1f}, tamanho {tuple(round(x, 1) for x in (mx - mn))}', flush=True)
    return e
