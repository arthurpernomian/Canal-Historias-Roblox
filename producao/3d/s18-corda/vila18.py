"""S18, "A corda mais longe": a vila (fotos de teste da primeira cena, 24/12/2026).

Ficha (`roteiros/s18-a-corda-mais-longe/historia.md`): vila pequena de casas de madeira em volta de um moinho, campo de grama alta com névoa baixa,
cordas grossas de cânhamo em postes entre as portas, uma corda que sai da vila e some na névoa, e centenas de monstros parados no campo olhando para as casas.
- Casas: os moldes do S15 (`ilha_s15.molde_casa`), com reboco, telhado e madeira de textura real.
- Moinho: "Medieval mill" de eexaw (Sketchfab, CC BY).
- Grama: textura do Poly Haven no chão e tufos "grass_medium" do Poly Haven perto da câmera.
- Cordas: três fios torcidos (curvas com espessura), cor de cânhamo; postes de madeira com textura.
- Monstro: o goblin preto (`goblin.py`, `goblin_rig.py`), escolhido em 24/12/2026 no lugar do careca branco; posado, congelado numa malha só e copiado.
- Névoa: a pintada do S15 (`nevoa_pintada.py`).

Uso: blender -b --python vila18.py -- SAIDA [--res 1080x1920] [--amostras 32] [--fotos 1,2,3,4,5]
"""
import math
import os
import random
import sys

import bpy
from mathutils import Matrix, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's15-criatura'), os.path.join(AQUI, '..', 's11-rolo'),
                os.path.join(AQUI, '..', '..', 'testes', '2026-12-16-bonecos-blocos')]
V = Vector
rnd = random.Random(18)
CACHE = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache')
MOINHO = os.path.join(CACHE, 'sketchfab', '080f516a0b6b402092c1314913341db8', 'scene.gltf')
ALT_MONSTRO = 14.0                      # uns 4 m (1 unidade ~ 0,28 m)
CASAS_R = 62.0
CORDA_Z = 3.4                           # na altura da mão do boneco


def _gpu(cena, amostras):
    cena.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    cena.cycles.device, cena.cycles.samples, cena.cycles.use_denoising = 'GPU', amostras, True
    cena.cycles.denoising_use_gpu = True
    cena.view_settings.view_transform, cena.view_settings.look = 'AgX', 'AgX - Medium High Contrast'


def _mundo(cena):
    w = bpy.data.worlds.new('ceu18')
    cena.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    rgb = w.node_tree.nodes.new('ShaderNodeRGB')
    rgb.outputs[0].default_value = (0.52, 0.58, 0.62, 1)
    w.node_tree.links.new(rgb.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = 0.9
    s = bpy.data.lights.new('sol', 'SUN')
    s.energy, s.angle, s.color = 1.6, math.radians(12), (0.95, 0.96, 1.0)
    o = bpy.data.objects.new('sol', s)
    cena.collection.objects.link(o)
    o.rotation_euler = (math.radians(55), 0, math.radians(35))


PH_ = os.path.join(CACHE, 'polyhaven')


# copiado do historia15.py (tex_real): textura do Poly Haven em coordenadas do mundo
def tex_real(nome, chave, escala, tinta=None):
    m = bpy.data.materials.new(nome + '_real')
    m.use_nodes, m['vestido'] = True, True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    vm = nt.nodes.new('ShaderNodeVectorMath')
    vm.operation = 'SCALE'
    nt.links.new(geo.outputs['Position'], vm.inputs[0])
    vm.inputs['Scale'].default_value = escala
    for suf in ('diff', 'rough', 'nor_gl'):
        im = nt.nodes.new('ShaderNodeTexImage')
        im.image = bpy.data.images.load(os.path.join(PH_, f'{chave}_{suf}_2k.jpg'), check_existing=True)
        im.projection, im.projection_blend = 'BOX', 0.25
        if suf != 'diff':
            im.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(vm.outputs['Vector'], im.inputs['Vector'])
        if suf == 'diff':
            cor = im.outputs['Color']
            if tinta:
                mx = nt.nodes.new('ShaderNodeMix')
                mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
                mx.inputs['Factor'].default_value = 1.0
                nt.links.new(cor, mx.inputs[6])
                mx.inputs[7].default_value = (*tinta, 1)
                cor = mx.outputs[2]
            nt.links.new(cor, b.inputs['Base Color'])
        elif suf == 'rough':
            nt.links.new(im.outputs['Color'], b.inputs['Roughness'])
        else:
            nm = nt.nodes.new('ShaderNodeNormalMap')
            nm.inputs['Strength'].default_value = 1.2
            nt.links.new(im.outputs['Color'], nm.inputs['Color'])
            nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m



def _mat_tex(nome, chave, escala, tinta=None):
    return tex_real(nome, chave, escala, tinta)



def chao():
    bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 0, 0))
    o = bpy.context.object
    o.name = 'campo'
    o.data.materials.append(_mat_tex('campo', 'aerial_grass_rock', 0.05, (0.75, 0.82, 0.62)))
    return o


def tufos(centros, n=900, raio=40.0):
    import mundo_grande as MG
    ks = [MG.kit('grass_medium_01'), MG.kit('grass_medium_02')]
    for c, r in centros:
        for _ in range(n):
            a, d = rnd.uniform(0, 2 * math.pi), r * math.sqrt(rnd.random())
            MG.poe(rnd.choice(ks), (c[0] + d * math.cos(a), c[1] + d * math.sin(a), 0), rnd.uniform(0, 6.3), rnd.uniform(0.45, 0.8))


def casas():
    import ilha_s15 as IL
    mats = [_mat_tex('parede18', 'wood_plank_wall', 0.12, (0.85, 0.78, 0.68)), IL.mat_telhado(), IL.mat_janela(), IL.mat_textura('casa_pedra', 'rock_wall_08', 0.06), _mat_tex('madeira18', 'weathered_planks', 0.08)]
    moldes = []
    for i in range(6):
        r = random.Random(i * 13 + 5)
        w, d = r.uniform(14, 18), r.uniform(13, 16)
        ob, alto = IL.molde_casa(f'casa18_{i}', w, d, 3 + 2 * r.uniform(9.5, 11), 2, True, mats, i * 13 + 5)
        moldes.append((ob, w, d))
    portas = []
    n = 11
    for k in range(n):
        a = 2 * math.pi * k / n + 0.25
        ob, w, d = moldes[k % len(moldes)]
        p = V((CASAS_R * math.cos(a), CASAS_R * math.sin(a), 0))
        giro = math.atan2(-p.y, -p.x) - math.pi / 2 + math.pi           # frente (-y do molde) para o meio da vila
        o = ob.copy()
        bpy.context.scene.collection.objects.link(o)
        o.location, o.rotation_euler = p, (0, 0, giro + math.pi)
        frente = (V((0, 0, 0)) - p).normalized()
        portas.append(p + frente * (d / 2 + 2.0))
    return portas


def moinho(pos=(0, 18, 0), alto=48.0):
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=MOINHO)
    novos = [o for o in bpy.data.objects if o not in antes]
    raiz = bpy.data.objects.new('moinho', None)
    bpy.context.scene.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            o.parent = raiz
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ V(c) for o in novos if o.type == 'MESH' for c in o.bound_box]
    h = max(p.z for p in pts) - min(p.z for p in pts)
    raiz.scale = (alto / h,) * 3
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ V(c) for o in novos if o.type == 'MESH' for c in o.bound_box]
    raiz.location = V(pos) - V((0, 0, min(p.z for p in pts)))
    return raiz


def _mat_corda():
    m = bpy.data.materials.new('canhamo')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    ns = nt.nodes.new('ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 60, 8
    rp = nt.nodes.new('ShaderNodeValToRGB')
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (0.30, 0.22, 0.12, 1), (0.62, 0.50, 0.32, 1)
    nt.links.new(ns.outputs['Fac'], rp.inputs[0])
    nt.links.new(rp.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.95
    bp = nt.nodes.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = 0.6
    nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


MAT_CORDA = None


def corda(pontos, raio=0.16, nome='corda', caida=0.6):
    """Três fios torcidos ao longo de `pontos` (cada trecho cai um pouco no meio, como corda pesada)."""
    global MAT_CORDA
    MAT_CORDA = MAT_CORDA or _mat_corda()
    eixo = []
    for a, b in zip(pontos, pontos[1:]):
        a, b = V(a), V(b)
        n = max(4, int((b - a).length / 1.2))
        for i in range(n):
            t = i / n
            p = a.lerp(b, t)
            p.z -= caida * 4 * t * (1 - t) * min(1.0, (b - a).length / 12)
            eixo.append(p)
    eixo.append(V(pontos[-1]))
    for f in range(3):
        cu = bpy.data.curves.new(f'{nome}_{f}', 'CURVE')
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', raio * 0.55, 2
        sp = cu.splines.new('POLY')
        pts = []
        s = 0.0
        for i, p in enumerate(eixo):
            if i:
                s += (p - eixo[i - 1]).length
            d = (eixo[min(i + 1, len(eixo) - 1)] - eixo[max(i - 1, 0)]).normalized()
            u = d.cross(V((0, 0, 1))).normalized()
            w = d.cross(u).normalized()
            ang = s / (raio * 9) + f * 2 * math.pi / 3                 # a torção
            pts.append(p + (u * math.cos(ang) + w * math.sin(ang)) * raio * 0.5)
        sp.points.add(len(pts) - 1)
        for sp_p, p in zip(sp.points, pts):
            sp_p.co = (*p, 1)
        o = bpy.data.objects.new(f'{nome}_{f}', cu)
        o.data.materials.append(MAT_CORDA)
        bpy.context.scene.collection.objects.link(o)


MAT_POSTE = None


def poste(p, alto=4.4):
    global MAT_POSTE
    MAT_POSTE = MAT_POSTE or _mat_tex('poste', 'weathered_planks', 0.25, (0.85, 0.8, 0.7))
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.32, depth=alto + 1.5, location=(p[0], p[1], (alto - 1.5) / 2))
    o = bpy.context.object
    o.rotation_euler = (rnd.uniform(-0.04, 0.04), rnd.uniform(-0.04, 0.04), rnd.uniform(0, 6))
    o.data.materials.append(MAT_POSTE)
    bpy.ops.object.shade_smooth()


def linha_de_corda(a, b, passo=11.0, nome='corda'):
    a, b = V(a), V(b)
    n = max(1, int((b - a).length / passo))
    pts = []
    for i in range(n + 1):
        p = a.lerp(b, i / n) + V((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0))
        poste(p)
        pts.append(V((p.x, p.y, CORDA_Z + 0.5)))
    corda(pts, nome=nome)


def monstro_base(pose=None):
    """O goblin todo preto e só com o corpo (25/12/2026 [usuário]), posado pelo esqueleto e congelado numa malha só (cópias leves)."""
    import goblin_rig as GR
    antes = set(bpy.data.objects)
    _, arm = GR.monta()
    (pose or GR.pose_parado)(arm)
    novos = [o for o in bpy.data.objects if o not in antes]
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me_total = []
    for o in novos:
        if o.type != 'MESH':
            continue
        e = o.evaluated_get(dg)
        me = bpy.data.meshes.new_from_object(e, preserve_all_data_layers=True, depsgraph=dg)
        me.transform(o.matrix_world)
        me_total.append(me)
    for o in novos:
        bpy.data.objects.remove(o)
    col = bpy.data.collections.new('monstro18')
    zs = [(v.co.z) for me in me_total for v in me.vertices]
    z0, h = min(zs), max(zs) - min(zs)
    for i, me in enumerate(me_total):
        me.transform(Matrix.Translation((0, 0, -z0)))
        me.transform(Matrix.Scale(ALT_MONSTRO / h, 4))
        o = bpy.data.objects.new(f'monstro18_{i}', me)
        col.objects.link(o)
    return col


def monstro(col, pos, olha_para=(0, 0), esc=1.0):
    e = bpy.data.objects.new('monstro', None)
    e.instance_type, e.instance_collection = 'COLLECTION', col
    d = V(olha_para) - V(pos[:2])
    e.location, e.rotation_euler, e.scale = pos, (0, 0, math.atan2(d.y, d.x) + math.pi / 2), (esc,) * 3
    bpy.context.scene.collection.objects.link(e)
    return e


def kromo(pos, giro=0.0):
    import blocos as B
    J = B.kromo(base=pos)
    J['raiz'].rotation_euler.z = giro
    return J


def monta():
    cena = bpy.context.scene
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    _mundo(cena)
    chao()
    portas = casas()
    moinho()
    for k, p in enumerate(portas):                                       # cada porta liga ao moinho e à vizinha
        linha_de_corda(p, V((0, 8, 0)), nome=f'corda_m{k}')
        linha_de_corda(p, portas[(k + 1) % len(portas)], nome=f'corda_v{k}')
    n = len(portas)                                                       # a corda mais longe: sai do moinho por um vão entre casas, para o sul
    vaos = [2 * math.pi * (k + 0.5) / n + 0.25 for k in range(n)]
    ag = min(vaos, key=lambda a: abs(math.atan2(math.sin(a + math.pi / 2), math.cos(a + math.pi / 2))))
    dir_ = V((math.cos(ag), math.sin(ag), 0))
    linha_de_corda(V((0, 8, 0)) + dir_ * 12, dir_ * 1400 + V((60, 0, 0)), passo=13.0, nome='corda_longe')
    sul = dir_ * (CASAS_R + 30)                                           # um ponto da corda, fora da vila
    col = monstro_base()
    for i in range(260):                                                  # o anel de monstros parados olhando para as casas
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(110, 620) if i > 20 else rnd.uniform(88, 120)
        monstro(col, (r * math.cos(a), r * math.sin(a), 0), (0, 0), rnd.uniform(0.92, 1.1))
    return cena, portas, sul, col


FOTOS = {
    # nome: (câmera, mira, lente)
    1: ((-6, -150, 14), (0, -96, 12), 50),                               # o rosto dele chegando perto, a vila atrás
    2: ((0, -260, 140), (0, 0, 0), 32),                                  # a vila cercada, de longe e do alto
    3: 'k',                                  # a corda e as casas, um monstro do lado
    4: ((20, -90, 5), (40, -400, 4), 35),                                # a corda mais longe sumindo na névoa
    5: ((30, -30, 8), (0, 18, 22), 24),                                  # o moinho no meio
}


def fotos(saida, res, amostras, quais):
    cena, portas, sul, col = monta()
    _gpu(cena, amostras)
    cena.render.resolution_x, cena.render.resolution_y = res
    # Kromo segurando a corda, perto da câmera da foto 3; um monstro do lado dele, sorrindo
    tufos([((sul.x, sul.y - 40), 45), ((0, -100), 40), ((20, -60), 30), ((0, 0), 70)], n=700)
    kromo((sul.x + 2.5, sul.y - 12, 0), giro=math.pi)
    monstro(col, (sul.x + 12, sul.y - 18, 0), (sul.x + 3, sul.y - 10))
    monstro(col, (2, -100, 0), (0, -200), 1.05)                          # o da foto 1, de frente para a câmera
    import nevoa_pintada as NP
    NP.aplica(cena, (0.50, 0.56, 0.58), k_alto=0.0011, k_baixo=0.0018, h_baixo=(6.0, 45.0))
    cam_d = bpy.data.cameras.new('cam')
    cam = bpy.data.objects.new('cam', cam_d)
    cena.collection.objects.link(cam)
    cena.camera = cam
    cam_d.clip_end = 20000
    for k in quais:
        loc, mira, lente = FOTOS[k] if FOTOS[k] != 'k' else ((sul.x + 9, sul.y - 26, 6.5), (sul.x + 3, sul.y - 12, 4.2), 32)
        cam.location = loc
        cam.rotation_euler = (V(mira) - V(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = lente
        cena.render.filepath = os.path.join(saida, f'f{k}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    r = a[a.index('--res') + 1].split('x') if '--res' in a else (1080, 1920)
    q = [int(x) for x in a[a.index('--fotos') + 1].split(',')] if '--fotos' in a else list(FOTOS)
    fotos(os.path.abspath(a[0]), (int(r[0]), int(r[1])), int(a[a.index('--amostras') + 1]) if '--amostras' in a else 32, q)
