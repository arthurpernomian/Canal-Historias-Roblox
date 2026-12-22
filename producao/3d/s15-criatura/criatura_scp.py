"""A criatura do S15 com o corpo do SCP-096 (22/12/2026).

Pedido do usuário, com a imagem de um SCP-096: "Deixe os braços juntos do corpo. Faça um corpo mais longo e braços e pernas compridos";
"Deixe a imagem da mulher o mais parecida com essa imagem também. Expressão facial, proporções, formato do corpo"; boca: "Boca aberta da imagem";
"Você vai gerar dois modelos para eu analisar. Um igual ao scp e o outro juntando a mulher e o scp. Coloque vestido e cabelo, deixe a mesma expressão facial".

Base: "SCP:Secret Laboratory - SCP-096 Remodeled" (Sealife Fan 3, Sketchfab, CC BY 4.0), fora do git. O SCP-096 é personagem do SCP Wiki (CC BY-SA 3.0):
os dois créditos vão na descrição. Sem sangue (o canal não mostra): o vermelho da textura vira pele.
Uso: blender -b --python criatura_scp.py -- SAIDA_PASTA scp|mulher [--res 1080x1350] [--amostras 96]
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

MODELO = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'sketchfab', 'scpsecret_laboratory_-_scp-096_remodeled', 'scene.gltf')
ALTURA = 2.4                                    # em pé, curvada (o modelo vem com 0,34)
rnd = random.Random(15)


def _sem_sangue(m):
    """Onde a textura é vermelha (sangue), vira pele pálida; o resto fica pálido e frio."""
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    if not b.inputs['Base Color'].links:
        return
    tex = b.inputs['Base Color'].links[0].from_socket
    hsv = nt.nodes.new('ShaderNodeSeparateColor')
    hsv.mode = 'HSV'
    nt.links.new(tex, hsv.inputs[0])
    sat = nt.nodes.new('ShaderNodeMapRange')
    nt.links.new(hsv.outputs[1], sat.inputs[0])
    sat.inputs[1].default_value, sat.inputs[2].default_value = 0.16, 0.34
    cinza = nt.nodes.new('ShaderNodeRGBToBW')
    nt.links.new(tex, cinza.inputs[0])
    pele = nt.nodes.new('ShaderNodeMix')
    pele.data_type, pele.blend_type = 'RGBA', 'MULTIPLY'
    pele.inputs['Factor'].default_value = 1.0
    nt.links.new(cinza.outputs[0], pele.inputs[6])
    pele.inputs[7].default_value = (0.80, 0.76, 0.74, 1)
    clara = nt.nodes.new('ShaderNodeMix')                            # o vermelho vira a pele clara de perto
    clara.data_type = 'RGBA'
    nt.links.new(sat.outputs[0], clara.inputs['Factor'])
    nt.links.new(pele.outputs[2], clara.inputs[6])
    clara.inputs[7].default_value = (0.62, 0.58, 0.57, 1)
    nt.links.new(clara.outputs[2], b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value = 0.1
    b.inputs['Subsurface Radius'].default_value = (0.02, 0.01, 0.008)


def _mira_osso(arm, nome, alvo):
    """Gira o osso para apontar na direção `alvo` (em coordenadas do mundo)."""
    pb = arm.pose.bones[nome]
    bpy.context.view_layer.update()
    mw = arm.matrix_world @ pb.matrix
    atual = (mw.to_3x3() @ Vector((0, 1, 0))).normalized()
    giro = atual.rotation_difference(alvo.normalized()).to_matrix().to_4x4()
    cabeca = mw.translation.copy()
    nova = Matrix.Translation(cabeca) @ giro @ Matrix.Translation(-cabeca) @ mw
    pb.matrix = arm.matrix_world.inverted() @ nova
    bpy.context.view_layer.update()


def _corpo():
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=MODELO, guess_original_bind_pose=False)
    novos = [o for o in bpy.data.objects if o not in antes]
    for o in [o for o in novos if o.name.startswith('Icosphere')]:
        bpy.data.objects.remove(o)
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE' and o in novos)
    arm.animation_data_clear()
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    for a in list(bpy.data.actions):
        bpy.data.actions.remove(a)
    raiz = arm
    while raiz.parent:
        raiz = raiz.parent
    corpo = [o for o in bpy.data.objects if o.type == 'MESH' and o in novos]
    for o in corpo:
        for m in o.data.materials:
            _sem_sangue(m)
    bpy.context.view_layer.update()
    raiz.scale = raiz.scale * (ALTURA / 0.34)
    bpy.context.view_layer.update()
    # braços juntos do corpo: o braço desce colado ao lado do tronco, o antebraço continua para baixo
    for l, s in (('L', 1), ('R', -1)):
        _mira_osso(arm, f'{l}.Arm_U_0' + ('18' if l == 'L' else '40'), Vector((s * 0.10, -0.18, -1)))
        _mira_osso(arm, f'{l}.Arm_L_0' + ('19' if l == 'L' else '41'), Vector((s * 0.04, -0.12, -1)))
        _mira_osso(arm, f'{l}.Hand_0' + ('20' if l == 'L' else '42'), Vector((s * 0.02, -0.05, -1)))
    bpy.context.view_layer.update()
    return raiz, arm, corpo


def _pontos_do_osso(corpo, vs, nomes, peso=0.5):
    """Índices (na lista avaliada) dos pontos presos sobretudo aos ossos `nomes`."""
    out, n = [], 0
    for o in corpo:
        gs = {g.index for g in o.vertex_groups if g.name in nomes}
        for v in o.data.vertices:
            if sum(g.weight for g in v.groups if g.group in gs) >= peso:
                out.append(n + v.index)
        n += len(o.data.vertices)
    return out


def _malha_avaliada(corpo):
    dg = bpy.context.evaluated_depsgraph_get()
    vs, fs, n = [], [], 0
    for o in corpo:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        vs += [e.matrix_world @ v.co for v in me.vertices]
        fs += [[n + i for i in p.vertices] for p in me.polygons]
        n += len(me.vertices)
        e.to_mesh_clear()
    return vs, fs


def _fios(bvh, cabeca, raio):
    """Cabelo preto, molhado e descabelado: fios soltos do alto da cabeça até a cintura; poucos caem na cara."""
    cu = bpy.data.curves.new('criatura_fios', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = '3D', raio * 0.006, 1, 3
    passo = raio * 0.25
    for i in range(1700):
        th = rnd.uniform(-math.pi, math.pi)
        fi = rnd.uniform(0.0, 1.25)
        d0 = Vector((math.sin(fi) * math.sin(th), -math.sin(fi) * math.cos(th), math.cos(fi)))
        h = bvh.ray_cast(cabeca + d0 * raio * 4, -d0)
        if h[0] is None or (h[0] - cabeca).length > raio * 2.2:
            continue
        frente = -d0.y > 0.35 and abs(d0.x) < 0.6
        if frente:
            continue
        p = h[0] + h[1] * raio * 0.03
        if (p - cabeca).y < -raio * 0.2 and (p - cabeca).z < raio * 0.62:   # só nasce no couro cabeludo: nada na testa, no olho ou no rosto
            continue
        g = Vector((0, 0, -1))
        v = (g - h[1] * g.dot(h[1]))
        v = (v.normalized() if v.length > 1e-4 else Vector((math.sin(th), -math.cos(th), 0))) * passo
        if d0.y < 0 and not frente:                                    # risca no meio: abre para os lados
            v = (v + Vector((math.copysign(passo, d0.x if abs(d0.x) > 1e-3 else 1), 0, 0))).normalized() * passo
        comp = raio * (rnd.uniform(1.5, 2.6) if frente else rnd.uniform(3.0, 7.5))
        pts, q, anda = [p.copy()], p.copy(), 0.0
        while anda < comp:
            v = v * 0.7 + Vector((rnd.uniform(-1, 1) * passo * 0.15, rnd.uniform(-1, 1) * passo * 0.15, -passo * 0.4))
            v = v.normalized() * passo
            q = q + v
            for _ in range(3):
                hh = bvh.find_nearest(q)
                if hh[0] is not None and hh[3] < raio * 0.05:
                    q = hh[0] + hh[1] * raio * 0.06
            d = q - cabeca                                             # o rosto fica livre: na frente dele, o fio desvia para o lado
            if d.y < -raio * 0.1 and abs(d.x) < raio * 1.0 and d.z < raio * 0.75:
                q.x = cabeca.x + math.copysign(raio * 1.0, d.x if abs(d.x) > 1e-4 else 1)
            pts.append(q.copy())
            anda += passo
        s = cu.splines.new('NURBS')
        s.points.add(len(pts) - 1)
        for k, (pt, qq) in enumerate(zip(s.points, pts)):
            pt.co = (*qq, 1)
            pt.radius = 1.0 - 0.7 * k / len(pts)
        s.use_endpoint_u, s.order_u = True, 3
    ob = bpy.data.objects.new('criatura_fios', cu)
    bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new('criatura_cabelo_fio')
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.008, 0.008, 0.009, 1)
    b.inputs['Roughness'].default_value, b.inputs['Coat Weight'].default_value = 0.3, 0.6
    cu.materials.append(m)
    # uma touca de cabelo colada ao crânio, para não aparecer careca entre os fios
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=raio * 1.03, location=cabeca + Vector((0, raio * 0.05, raio * 0.05)))
    t = bpy.context.object
    t.name = 'criatura_touca'
    t.scale = (1.0, 1.08, 1.0)
    bm = bmesh.new()
    bm.from_mesh(t.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -raio * 0.15 or (v.co.y < raio * 0.1 and v.co.z < raio * 0.9)], context='VERTS')
    bm.to_mesh(t.data)
    bm.free()
    bpy.ops.object.shade_smooth()
    t.data.materials.append(m)


def _pano():
    m = bpy.data.materials.new('criatura_vestido')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    ru = nt.nodes.new('ShaderNodeTexNoise')
    ru.inputs['Scale'].default_value, ru.inputs['Detail'].default_value = 14, 10
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1, 1, 0.15)                     # riscos compridos, de pano velho
    tc = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    nt.links.new(mp.outputs[0], ru.inputs[0])
    rp = nt.nodes.new('ShaderNodeValToRGB')
    rp.color_ramp.elements[0].color = (0.09, 0.10, 0.10, 1)
    rp.color_ramp.elements[1].color = (0.30, 0.33, 0.31, 1)
    nt.links.new(ru.outputs['Fac'], rp.inputs[0])
    nt.links.new(rp.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.9
    b.inputs['Sheen Weight'].default_value = 0.3
    bu = nt.nodes.new('ShaderNodeBump')
    bu.inputs['Strength'].default_value = 0.4
    nt.links.new(ru.outputs['Fac'], bu.inputs['Height'])
    nt.links.new(bu.outputs[0], b.inputs['Normal'])
    return m


def _vestido(vs, fs, tronco, quadril, joelho, z_barra):
    """Vestido cinza rasgado: a parte de cima é uma casca colada no tronco; a saia sai do quadril, abre e termina em tiras abaixo do joelho."""
    m = _pano()
    tset = set(tronco)
    bm = bmesh.new()
    mapa = {}
    for f in fs:
        if all(i in tset for i in f):
            for i in f:
                if i not in mapa:
                    mapa[i] = bm.verts.new(vs[i])
            try:
                bm.faces.new([mapa[i] for i in f])
            except ValueError:
                pass
    bm.normal_update()
    for v in bm.verts:
        v.co += v.normal * 0.018
    me = bpy.data.meshes.new('criatura_corpete')
    bm.to_mesh(me)
    bm.free()
    cima = bpy.data.objects.new('criatura_corpete', me)
    bpy.context.scene.collection.objects.link(cima)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(m)
    # a saia
    larg = max(abs(vs[i].x - quadril.x) for i in tronco if abs(vs[i].z - quadril.z) < 0.08) + 0.04
    fundo = max(abs(vs[i].y - quadril.y) for i in tronco if abs(vs[i].z - quadril.z) < 0.08) + 0.04
    n_alt, n_vol = 30, 48
    bm = bmesh.new()
    grade = []
    for k in range(n_alt):
        u = k / (n_alt - 1)
        z = quadril.z + 0.06 - (quadril.z + 0.06 - z_barra) * u
        abre = 1 + 0.9 * u ** 1.3
        c = quadril.lerp(joelho, min(1, u * 1.2))
        fila = []
        for j in range(n_vol):
            a = 2 * math.pi * j / n_vol
            r = abre * (1 + 0.05 * math.sin(a * 11) * u + 0.015 * rnd.uniform(-1, 1))
            fila.append(bm.verts.new((c.x + larg * r * math.cos(a), c.y + fundo * r * math.sin(a), z)))
        grade.append(fila)
    faces = {}
    for k in range(n_alt - 1):
        for j in range(n_vol):
            faces[(k, j)] = bm.faces.new((grade[k][j], grade[k][(j + 1) % n_vol], grade[k + 1][(j + 1) % n_vol], grade[k + 1][j]))
    corte = [rnd.randint(int(n_alt * 0.7), n_alt - 1) for _ in range(n_vol)]
    bmesh.ops.delete(bm, geom=[f for (k, j), f in faces.items() if k >= corte[j]], context='FACES')
    me = bpy.data.meshes.new('criatura_saia')
    bm.to_mesh(me)
    bm.free()
    saia = bpy.data.objects.new('criatura_saia', me)
    bpy.context.scene.collection.objects.link(saia)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(m)
    for o in (cima, saia):
        so = o.modifiers.new('espessura', 'SOLIDIFY')
        so.thickness = 0.006
        sd = o.modifiers.new('liso', 'SUBSURF')
        sd.levels = sd.render_levels = 1
    return cima, saia


def criar(qual='scp'):
    raiz, arm, corpo = _corpo()
    vs, fs = _malha_avaliada(corpo)
    bvh = BVHTree.FromPolygons(vs, fs)
    if qual == 'mulher':
        cab = _pontos_do_osso(corpo, vs, {'head_065', 'Face.Jaw_066'}, 0.6)
        c = sum((vs[i] for i in cab), Vector()) / len(cab)
        raio = sorted((vs[i] - c).length for i in cab)[int(len(cab) * 0.8)]
        _fios(bvh, c, raio)
        tronco = _pontos_do_osso(corpo, vs, {'Spine01_015', 'Spine02_016', 'Spine03_062', 'Hips_04', 'L.Shoulder_017', 'R.Shoulder_039'}, 0.6)
        P = lambda n: arm.matrix_world @ arm.pose.bones[n].head  # noqa: E731
        quadril, joelho = P('Hips_04'), (P('L.Calf_06') + P('R.Calf_011')) / 2
        pe = min(v.z for v in vs)
        _vestido(vs, fs, tronco, quadril, joelho, joelho.z - (joelho.z - pe) * 0.55)
    return raiz, vs


def estudio(saida, qual, res=(1080, 1350), amostras=96):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = 'GPU', amostras, True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.view_settings.view_transform, sc.view_settings.look = 'AgX', 'AgX - Medium High Contrast'
    w = bpy.data.worlds.new('mundo')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.045, 0.05, 0.055, 1)
    raiz, vs = criar(qual)
    mn = Vector([min(v[i] for v in vs) for i in range(3)])
    mx = Vector([max(v[i] for v in vs) for i in range(3)])
    c, h = (mn + mx) / 2, mx.z - mn.z
    bpy.ops.mesh.primitive_plane_add(size=40, location=(c.x, c.y, mn.z))
    ch = bpy.data.materials.new('chao')
    ch.use_nodes = True
    ch.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.04, 0.045, 0.05, 1)
    bpy.context.object.data.materials.append(ch)
    for nm, d, en, cor, tam in (('chave', Vector((-0.8, -1.0, 0.9)), 900, (0.95, 0.95, 1.0), 1.5), ('recorte', Vector((0.9, 0.9, 0.7)), 700, (0.7, 0.8, 1.0), 1.2),
                                ('frente', Vector((0.2, -1.4, -0.1)), 120, (0.9, 0.95, 1.0), 2.5)):
        l = bpy.data.lights.new(nm, 'AREA')
        l.energy, l.color, l.size = en * h * h / 9, cor, tam * h / 2
        x = bpy.data.objects.new(nm, l)
        sc.collection.objects.link(x)
        x.location = c + d * h * 1.2
        x.rotation_euler = (c - x.location).to_track_quat('-Z', 'Y').to_euler()
    cam_d = bpy.data.cameras.new('cam')
    cam = bpy.data.objects.new('cam', cam_d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    topo = Vector((c.x, c.y, mx.z))
    rosto = max(((v for v in vs if v.z > mx.z - h * 0.15)), key=lambda v: -v.y)
    for nome, loc, mira, lente in (('1-corpo', c + Vector((0.55, -1.0, 0.1)) * h * 1.6, c, 50), ('2-frente', c + Vector((0, -1, 0)) * h * 1.6, c, 50),
                                   ('3-rosto', rosto + Vector((0.25, -1, 0.05)) * h * 0.45, rosto + Vector((0, 0, -h * 0.03)), 60)):
        cam.location = loc
        cam.rotation_euler = (mira - loc).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = lente
        sc.render.filepath = os.path.join(saida, f'{qual}-{nome}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    r = a[a.index('--res') + 1].split('x') if '--res' in a else (1080, 1350)
    estudio(os.path.abspath(a[0]), a[1], (int(r[0]), int(r[1])), int(a[a.index('--amostras') + 1]) if '--amostras' in a else 96)
