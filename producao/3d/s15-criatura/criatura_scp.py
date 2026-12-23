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


def _gira_osso(arm, nome, eixo, graus):
    """Gira o osso em volta de `eixo` (mundo), pela base dele."""
    pb = arm.pose.bones[nome]
    bpy.context.view_layer.update()
    mw = arm.matrix_world @ pb.matrix
    c = mw.translation.copy()
    g = Matrix.Rotation(math.radians(graus), 4, eixo)
    pb.matrix = arm.matrix_world.inverted() @ (Matrix.Translation(c) @ g @ Matrix.Translation(-c) @ mw)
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
    # a cabeça tombada uns 60 graus para o lado [usuário, 22/12/2026]: parte no pescoço, parte na cabeça
    for nome, graus in (('Neck02_064', -5), ('head_065', -8)):          # o rosto sobe e olha para a frente (curvada, ele olhava o chão)
        _gira_osso(arm, nome, Vector((1, 0, 0)), graus)
    for nome, graus in (('Neck02_064', 12), ('head_065', 38)):
        _gira_osso(arm, nome, Vector((0, 1, 0)), graus)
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


def _fios(vs, fs, cab_idx, bvh, cabeca, raio, cima):
    """Cabelo preto, liso e comprido, com colisão: nasce no couro cabeludo (nunca na testa nem no rosto), cai reto pelo peso,
    bate no corpo sem atravessar e não entra na frente do rosto (escorrega pela lateral). Tudo nas direções da própria cabeça."""
    nariz = max((vs[i] for i in cab_idx), key=lambda v: -(v - cabeca).y)
    f = (nariz - cabeca) - cima * (nariz - cabeca).dot(cima)
    f.normalize()                                                      # para onde o rosto olha
    r = cima.cross(f).normalized()                                     # o lado da cabeça
    loc = lambda q: ((q - cabeca).dot(r), (q - cabeca).dot(f), (q - cabeca).dot(cima))  # noqa: E731
    tras = -f
    tras.z = min(tras.z, 0.0)
    tras.normalize()                                                   # "para trás" nunca aponta para cima
    cset = set(cab_idx)
    couro, touca = [], []
    for fc in fs:
        if all(i in cset for i in fc):
            x, y, z = loc(sum((vs[i] for i in fc), Vector()) / len(fc))
            if z > -raio * 0.1 and not (y > -raio * 0.05 and z < raio * 0.80):    # raízes: sem testa, sem rosto, sem orelha da frente
                couro.append(fc)
            if z > -raio * 0.1 and not (y > -raio * 0.05 and z < raio * 0.68 and abs(x) < raio * 0.52):   # a touca cobre também as têmporas, sem descer na testa
                touca.append(fc)
    m = bpy.data.materials.new('criatura_cabelo_fio')
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.008, 0.008, 0.009, 1)
    b.inputs['Roughness'].default_value, b.inputs['Coat Weight'].default_value = 0.3, 0.6
    bm = bmesh.new()                                                   # a touca: a cabeça inteira, cortada por um plano na linha do cabelo (corte liso)
    mapa = {}
    for fc in fs:
        if all(i in cset for i in fc):
            for i in fc:
                if i not in mapa:
                    mapa[i] = bm.verts.new(vs[i])
            try:
                bm.faces.new([mapa[i] for i in fc])
            except ValueError:
                pass
    bm.normal_update()
    for v in bm.verts:
        v.co += v.normal * raio * 0.035
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1, use_grid_fill=True, smooth=1.0)
    for no, ponto in ((f * 1.0 - cima * 0.3, cabeca + f * raio * 0.3 + cima * raio * 0.70),   # testa e rosto
                      (-cima, cabeca - cima * raio * 0.10)):                                # embaixo da cabeça
        no = no.normalized()
        r_ = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=ponto, plane_no=no, clear_outer=True)
    me = bpy.data.meshes.new('criatura_touca')
    bm.to_mesh(me)
    bm.free()
    t = bpy.data.objects.new('criatura_touca', me)
    t.modifiers.new('liso', 'SUBSURF').levels = 1
    bpy.context.scene.collection.objects.link(t)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(m)

    folga = raio * 0.07

    def colide(q):
        for _ in range(4):                                             # bate no corpo e não atravessa
            hh = bvh.find_nearest(q)
            if hh[0] is None or hh[3] >= folga:
                break
            dentro = (q - hh[0]).dot(hh[1]) < 0
            q = hh[0] + hh[1] * folga * (1.0 if not dentro else 1.2)
        return q

    def no_rosto(q):                                                   # a frente do rosto é proibida para o fio
        x, y, z = loc(q)
        return y > -raio * 0.25 and abs(x) < raio * 1.0 and -raio * 2.4 < z < raio * 0.7

    cu = bpy.data.curves.new('criatura_fios', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = '3D', raio * 0.0045, 1, 4
    passo = raio * 0.2
    feitos = 0
    for k in range(26000):
        if feitos >= 9000:
            break
        fc = rnd.choice(couro)
        w = [rnd.random() for _ in fc]
        p = sum((vs[i] * a for i, a in zip(fc, w)), Vector()) / sum(w)
        if (p - (cabeca + f * raio * 0.3 + cima * raio * 0.70)).dot((f - cima * 0.3).normalized()) > -raio * 0.12:
            continue                                                   # longe da linha do cabelo: lá só a touca lisa
        hh = bvh.find_nearest(p)
        nrm = hh[1] if hh[0] is not None else (p - cabeca).normalized()
        p = p + nrm * raio * 0.04
        _, py, _ = loc(p)
        g = Vector((0, 0, -1)) if py < -raio * 0.3 else (tras * 0.8 + Vector((0, 0, -0.3)))   # a frente do couro vai penteada para trás
        v = g - nrm * g.dot(nrm)
        v = (v.normalized() if v.length > 1e-3 else nrm) * passo
        comp = raio * rnd.uniform(5.5, 7.0)
        pts, q, anda = [p.copy()], p.copy(), 0.0
        while anda < comp:
            if loc(q)[1] > -raio * 0.3 and loc(q)[2] > -raio * 0.2:   # ainda no alto: segue para trás, colado
                v = v * 0.8 + (tras * 0.5 + Vector((0, 0, -0.15))) * passo
            else:
                v = v * 0.55 + Vector((rnd.uniform(-1, 1) * passo * 0.02, rnd.uniform(-1, 1) * passo * 0.02, -passo * 0.9))   # liso: cai reto pelo peso
            v = v.normalized() * passo
            q = colide(q + v)
            pts.append(q.copy())
            anda += passo
        for _ in range(3):                                             # alisa o fio e confere a colisão de novo (sem degraus)
            pts = [pts[0]] + [colide((pts[n - 1] + pts[n] * 2 + pts[n + 1]) / 4) for n in range(1, len(pts) - 1)] + [colide(pts[-1])]
        if any(no_rosto(q) for q in pts[1:]) or any(b.z > a.z + passo * 0.3 for a, b in zip(pts[2:], pts[3:])):
            continue                                                   # passaria na frente do rosto ou subiria: esse fio não nasce
        feitos += 1
        s = cu.splines.new('NURBS')
        s.points.add(len(pts) - 1)
        for n, (pt, qq) in enumerate(zip(s.points, pts)):
            pt.co = (*qq, 1)
            pt.radius = 1.0 - 0.6 * n / len(pts)
        s.use_endpoint_u, s.order_u = True, 3
    ob = bpy.data.objects.new('criatura_fios', cu)
    bpy.context.scene.collection.objects.link(ob)
    cu.materials.append(m)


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


SEM_CABELO = bool(os.environ.get('SEM_CABELO'))
OLHOS = os.environ.get('CRIATURA_OLHOS', 'leitoso')                # 'leitoso' ou 'preto'


# ---------------------------------------------------------------- olhos que observam, boca com cor e dentes [usuário, 22/12/2026]
# "coloque um olho assustador como de alguém que fica observando e coloque cor na lingua e dentro da boca. coloque dentes também"
# Os pontos da boca foram marcados numa foto de frente (ortográfica, 0,5 de largura em 600 px, centrada no ponto mais à frente do rosto).

BOCA = [(156, 372), (175, 350), (200, 330), (225, 312), (250, 306), (266, 318), (264, 345), (252, 372), (232, 392), (205, 400), (178, 396), (160, 385)]
DENTES_CIMA = [(160, 370), (178, 348), (205, 327), (230, 312), (252, 308), (264, 322)]
DENTES_BAIXO = [(165, 388), (190, 398), (215, 396), (238, 384), (255, 366)]
CENTRO_BOCA = (215, 358)


def _rosto(vs):
    mx = max(v.z for v in vs)
    h = mx - min(v.z for v in vs)
    return max((v for v in vs if v.z > mx - h * 0.15), key=lambda v: -v.y)


def _px(rosto, x, z):
    return (x - rosto.x) / 0.5 * 600 + 300, 300 - (z - rosto.z) / 0.5 * 600


def _de_px(rosto, bvh, px, py):
    """O ponto da pele que aparece no pixel (px, py) da foto de frente."""
    o = Vector((rosto.x + (px - 300) / 600 * 0.5, rosto.y - 1.0, rosto.z - (py - 300) / 600 * 0.5))
    hit = bvh.ray_cast(o, Vector((0, 1, 0)))[0]
    return hit


def _dentro(pt, poli):
    x, y = pt
    d = False
    for (x1, y1), (x2, y2) in zip(poli, poli[1:] + poli[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            d = not d
    return d


def _mat(nome, cor, rug, sss=0.0, coat=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    b.inputs['Subsurface Weight'].default_value = sss
    b.inputs['Coat Weight'].default_value = coat
    return m


def _seg_dist(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / (ax * ax + ay * ay)))
    return math.hypot(p[0] - a[0] - ax * t, p[1] - a[1] - ay * t)


def _boca(corpo, rosto):
    """Dentro da boca vermelho-escuro e língua rosada, com passagem suave (atributos 'boca' e 'lingua' em cada ponto, misturados no material da pele)."""
    dg = bpy.context.evaluated_depsgraph_get()
    mats = set()
    for o in corpo:
        if o.name.startswith('Object_106'):
            continue
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        wb, wl = [0.0] * len(me.vertices), [0.0] * len(me.vertices)
        for v in me.vertices:
            c = e.matrix_world @ v.co
            pt = _px(rosto, c.x, c.z)
            if not _dentro(pt, BOCA):
                continue
            borda = min(_seg_dist(pt, a, b) for a, b in zip(BOCA, BOCA[1:] + BOCA[:1]))
            fundo = min(1.0, max(0.0, (c.y - rosto.y - 0.03) / 0.03))         # só atrás dos lábios
            wb[v.index] = min(1.0, borda / 7) * fundo
            linha = 382 - (pt[0] - 160) * 0.22
            wl[v.index] = wb[v.index] * min(1.0, max(0.0, (pt[1] - linha + 4) / 10))
        e.to_mesh_clear()
        for nome, w in (('boca', wb), ('lingua', wl)):
            at = o.data.attributes.get(nome) or o.data.attributes.new(nome, 'FLOAT', 'POINT')
            at.data.foreach_set('value', w)
        mats.update(m for m in o.data.materials if m)
    for m in mats:
        nt = m.node_tree
        b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
        base = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
        ultimo = base
        for nome, cor in (('boca', (0.15, 0.02, 0.025, 1)), ('lingua', (0.52, 0.12, 0.14, 1))):
            at = nt.nodes.new('ShaderNodeAttribute')
            at.attribute_name = nome
            mx = nt.nodes.new('ShaderNodeMix')
            mx.data_type = 'RGBA'
            nt.links.new(at.outputs['Fac'], mx.inputs['Factor'])
            if ultimo is not None:
                nt.links.new(ultimo, mx.inputs[6])
            else:
                mx.inputs[6].default_value = b.inputs['Base Color'].default_value
            mx.inputs[7].default_value = cor
            ultimo = mx.outputs[2]
        nt.links.new(ultimo, b.inputs['Base Color'])
        at = nt.nodes.new('ShaderNodeAttribute')                         # molhado dentro da boca
        at.attribute_name = 'boca'
        rg = nt.nodes.new('ShaderNodeMapRange')
        nt.links.new(at.outputs['Fac'], rg.inputs[0])
        rg.inputs[3].default_value, rg.inputs[4].default_value = b.inputs['Roughness'].default_value, 0.3
        if not b.inputs['Roughness'].links:
            nt.links.new(rg.outputs[0], b.inputs['Roughness'])


def _dentes(rosto, bvh):
    """Dentes de verdade (3D), finos e pontudos, nas duas arcadas, apontando para dentro da boca."""
    esmalte = _mat('dente', (0.82, 0.77, 0.64), 0.28, 0.15, 0.4)
    cen = _de_px(rosto, bvh, *CENTRO_BOCA)
    out = []
    for linha, n in ((DENTES_CIMA, 15), (DENTES_BAIXO, 12)):
        segs = list(zip(linha, linha[1:]))
        tot = sum(math.dist(a, b) for a, b in segs)
        for k in range(n):
            t, alvo = (k + 0.5) / n * tot, None
            for a, b in segs:
                L = math.dist(a, b)
                if t <= L:
                    alvo = (a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L)
                    break
                t -= L
            alvo = alvo or linha[-1]
            dx, dy = CENTRO_BOCA[0] - alvo[0], CENTRO_BOCA[1] - alvo[1]
            dd = math.hypot(dx, dy) or 1
            q = _de_px(rosto, bvh, alvo[0] + dx / dd * 4, alvo[1] + dy / dd * 4)
            if q is None or cen is None:
                continue
            q = q + Vector((0, 0.004, 0))                               # um pouco para dentro da gengiva
            rumo = (cen - q).normalized()
            tam = rnd.uniform(0.8, 1.25)
            bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.0042 * tam, radius2=0.0004, depth=0.016 * tam, location=q + rumo * 0.006 * tam)
            d = bpy.context.object
            d.name = 'dente'
            d.rotation_euler = rumo.to_track_quat('Z', 'Y').to_euler()
            d.scale.y = 0.7
            bpy.ops.object.shade_smooth()
            d.data.materials.append(esmalte)
            out.append(d)
    return out


def _olhos(corpo):
    """Branco úmido nos globos e uma íris escura com pupila, que giram para olhar a câmera (o `olhar` em cada olho)."""
    eo = next(o for o in corpo if o.name.startswith('Object_106'))
    dg = bpy.context.evaluated_depsgraph_get()
    e = eo.evaluated_get(dg)
    me = e.to_mesh()
    pts = [e.matrix_world @ v.co for v in me.vertices]
    e.to_mesh_clear()
    xs = sorted(p.x - p.z for p in pts)                                # a cabeça tombada: um olho fica acima e à esquerda do outro
    corte = xs[len(xs) // 2]
    branco = _mat('olho_branco', (0.70, 0.67, 0.58), 0.15, 0.1, 1.0)
    if OLHOS == 'preto':                                                 # olho todo preto e molhado [usuário: "deixe os olhos totalmente pretos para eu ver"]
        branco = _mat('olho_preto', (0.004, 0.004, 0.005), 0.08, 0.0, 1.0)
        eo.data.materials.clear()
        eo.data.materials.append(branco)
        olhares = []
        for lado in (0, 1):
            g = [p for p in pts if (p.x - p.z > corte) == bool(lado)]
            c = sum(g, Vector()) / len(g)
            olhar = bpy.data.objects.new('olhar', None)
            bpy.context.scene.collection.objects.link(olhar)
            olhar.location = c
            olhar['raio'] = sum((p - c).length for p in g) / len(g)
            olhares.append(olhar)
        return olhares
    eo.data.materials.clear()
    eo.data.materials.append(branco)
    iris_m = bpy.data.materials.new('iris')
    iris_m.use_nodes = True
    nt = iris_m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value, b.inputs['Coat Weight'].default_value = 0.2, 1.0
    tc = nt.nodes.new('ShaderNodeTexCoord')
    gr = nt.nodes.new('ShaderNodeTexGradient')
    gr.gradient_type = 'SPHERICAL'
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (2.0, 0.0, 2.0)                   # só a largura e a altura do disco contam
    mp.inputs['Location'].default_value = (-1.0, 0.0, -1.0)
    nt.links.new(tc.outputs['Generated'], mp.inputs[0])
    nt.links.new(mp.outputs[0], gr.inputs[0])
    rp = nt.nodes.new('ShaderNodeValToRGB')                              # estranheza [usuário: "os olhos redondos são simpaticos"]:
    el = rp.color_ramp.elements                                          # íris branca-leitosa e uma pupila que é só um ponto preto
    el[0].position, el[0].color = 0.0, (0.50, 0.53, 0.54, 1)
    el[1].position, el[1].color = 0.80, (0.40, 0.42, 0.43, 1)
    x = el.new(0.86)
    x.color = (0.0, 0.0, 0.0, 1)
    x = el.new(1.0)
    x.color = (0.0, 0.0, 0.0, 1)
    nt.links.new(gr.outputs['Fac'], rp.inputs[0])
    nt.links.new(rp.outputs[0], b.inputs['Base Color'])
    olhares = []
    for lado in (0, 1):
        g = [p for p in pts if (p.x - p.z > corte) == bool(lado)]
        c = sum(g, Vector()) / len(g)
        r = sum((p - c).length for p in g) / len(g)
        olhar = bpy.data.objects.new('olhar', None)
        bpy.context.scene.collection.objects.link(olhar)
        olhar.location = c
        olhar.rotation_euler = Vector((0, -1, 0)).to_track_quat('Y', 'Z').to_euler()   # olha para a frente (-y) até ganhar o alvo
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r * (0.50 if lado else 0.40), location=c)   # uma maior que a outra
        ir = bpy.context.object
        ir.name = 'iris'
        ir.scale = (1, 0.32, 1)
        ir.data.materials.append(iris_m)
        bpy.ops.object.shade_smooth()
        ir.parent = olhar
        ir.location = Vector((0, r * 0.93, 0))
        ir.rotation_euler = (0, 0, 0)
        olhar['raio'] = r
        olhares.append(olhar)
    return olhares


def olhar_para(olhares, alvo):
    """Os dois olhos seguem `alvo` (a câmera): é ela observando."""
    for k, o in enumerate(olhares):
        t = o.constraints.new('DAMPED_TRACK')
        t.target, t.track_axis = alvo, 'TRACK_Y'
        t.influence = 1.0 if k == 0 else 0.7                            # o outro olho fica um pouco para trás: olhar torto


def _olheiras(corpo, olhares):
    """Olheiras fundas e escuras em volta dos dois olhos (atributo 'olheira' misturado na cor da pele)."""
    dg = bpy.context.evaluated_depsgraph_get()
    mats = set()
    for o in corpo:
        if o.name.startswith('Object_106'):
            continue
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        w = [0.0] * len(me.vertices)
        for v in me.vertices:
            c = e.matrix_world @ v.co
            for ol in olhares:
                d = (c - ol.location).length / ol['raio']
                w[v.index] = max(w[v.index], min(1.0, max(0.0, (2.3 - d) / 1.0)))
        e.to_mesh_clear()
        at = o.data.attributes.get('olheira') or o.data.attributes.new('olheira', 'FLOAT', 'POINT')
        at.data.foreach_set('value', w)
        mats.update(m for m in o.data.materials if m)
    for m in mats:
        nt = m.node_tree
        b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
        if not b.inputs['Base Color'].links:
            continue
        ant = b.inputs['Base Color'].links[0].from_socket
        at = nt.nodes.new('ShaderNodeAttribute')
        at.attribute_name = 'olheira'
        mx = nt.nodes.new('ShaderNodeMix')
        mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
        nt.links.new(at.outputs['Fac'], mx.inputs['Factor'])
        nt.links.new(ant, mx.inputs[6])
        mx.inputs[7].default_value = (0.32, 0.26, 0.30, 1)
        nt.links.new(mx.outputs[2], b.inputs['Base Color'])


def _prende_na_cabeca(arm):
    """Cabelo, dentes e olhos seguem o osso da cabeça (para os tiques)."""
    bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o.parent is None and o.name.split('.')[0] in ('criatura_touca', 'criatura_fios', 'dente', 'olhar')]:
        mw = o.matrix_world.copy()
        o.parent, o.parent_type, o.parent_bone = arm, 'BONE', 'head_065'
        bpy.context.view_layer.update()
        o.matrix_world = mw


def espasmos(arm, de, ate, qps=30, semente=7):
    """Tiques e espasmos [usuário, 22/12/2026: "pequenos movimentos estilo tique e espasmos"]: trancos rápidos da cabeça e do
    pescoço (2 quadros para ir), uma pausa parada, volta em 4 quadros; no meio, tremidinhas de 1 quadro."""
    from mathutils import Quaternion
    r = random.Random(semente)
    ossos = {n: arm.pose.bones[n] for n in ('head_065', 'Neck02_064')}
    base = {}
    for n, pb in ossos.items():
        pb.rotation_mode = 'QUATERNION'
        base[n] = pb.rotation_quaternion.copy()

    def chave(f, giros):
        for n, pb in ossos.items():
            q = base[n].copy()
            for eixo, g in giros.get(n, []):
                q = q @ Quaternion(eixo, math.radians(g))
            pb.rotation_quaternion = q
            pb.keyframe_insert('rotation_quaternion', frame=f)

    f = de
    chave(f, {})
    primeiro = True                                                     # o 1º tranco já no quadro 1 [usuário: "um espasmo literalmente no começo do vídeo"]
    while f < ate - 12:
        if not primeiro:
            f += r.randint(int(qps * 0.35), int(qps * 1.1))
        if f >= ate - 12:
            break
        eixo = Vector((r.uniform(-1, 1), r.uniform(-0.4, 0.4), r.uniform(-1, 1))).normalized()
        g = r.choice((-1, 1)) * r.uniform(5, 11)
        if primeiro:
            g = math.copysign(12, g)
        chave(f, {})
        if r.random() < 0.35 and not primeiro:                                           # tremida: vai e volta várias vezes, rápido
            for k in range(1, 5):
                chave(f + k, {'head_065': [(eixo, g * 0.45 * (1 if k % 2 else -1))]})
            chave(f + 5, {})
            f += 5
        else:                                                           # tranco: vai em 2 quadros, segura, volta devagar
            alvo = {'head_065': [(eixo, g)], 'Neck02_064': [(eixo, g * 0.35)]}
            chave(f + 2, alvo)
            segura = r.randint(3, 8)
            chave(f + 2 + segura, alvo)
            chave(f + 6 + segura, {})
            f += 6 + segura
        primeiro = False
    chave(ate, {})
    for a in (arm.animation_data.action,):
        fcs = a.layers[0].strips[0].channelbags[0].fcurves if hasattr(a, 'layers') and a.layers else a.fcurves
        for fc in fcs:
            for k in fc.keyframe_points:
                k.interpolation = 'BEZIER'
                k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'


def criar_longe():
    """A criatura de longe [usuário, 22/12/2026: "Quando ela estiver de longe, substitua por um modelo bem ruim que só lembre a sombra dela"]:
    o mesmo corpo com 15% das faces, um material cinza fosco só, e o cabelo em 14 mechas grossas (sem os 9 mil fios, sem dentes nem olheiras)."""
    raiz, arm, corpo = _corpo()
    cinza = _mat('criatura_longe', (0.30, 0.31, 0.32), 0.9)
    bpy.context.view_layer.update()
    vs, fs = _malha_avaliada(corpo)
    pts = _pontos_do_osso(corpo, vs, {'head_065', 'Face.Jaw_066'}, 0.6)
    c = sum((vs[i] for i in pts), Vector()) / len(pts)
    raio = sorted((vs[i] - c).length for i in pts)[int(len(pts) * 0.8)]
    negro = _mat('cabelo_longe', (0.012, 0.012, 0.014), 0.6)
    pe = min(v.z for v in vs)
    comprimento = (c.z - pe) * 0.5
    for i in range(16):                                                 # mechas grossas caindo reto em volta da cabeça
        a = 2 * math.pi * i / 16
        if abs(math.sin(a) + 1) < 0.35:                                  # deixa o rosto (lado -y) de fora
            continue
        base = c + Vector((math.cos(a) * raio * 0.85, math.sin(a) * raio * 0.85, raio * 0.6))
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=raio * 0.42, depth=comprimento, location=base - Vector((0, 0, comprimento / 2)))
        o = bpy.context.object
        o.scale = (1.0, 0.55, 1.0)
        o.rotation_euler.z = a
        o.data.materials.append(negro)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=raio * 1.05, location=c + Vector((0, raio * 0.1, raio * 0.15)))
    bpy.context.object.data.materials.append(negro)                     # a calota do cabelo
    for o in corpo:                                                     # só depois de medir a cabeça: a malha fica leve
        d = o.modifiers.new('leve', 'DECIMATE')
        d.ratio = 0.15
        o.data.materials.clear()
        o.data.materials.append(cinza)
    return raiz, vs


def criar(qual='scp'):
    if qual == 'longe':
        return criar_longe()
    raiz, arm, corpo = _corpo()
    vs, fs = _malha_avaliada(corpo)
    bvh = BVHTree.FromPolygons(vs, fs)
    if qual == 'mulher':
        cab = _pontos_do_osso(corpo, vs, {'head_065', 'Face.Jaw_066'}, 0.6)
        c = sum((vs[i] for i in cab), Vector()) / len(cab)
        raio = sorted((vs[i] - c).length for i in cab)[int(len(cab) * 0.8)]
        cima = ((arm.matrix_world @ arm.pose.bones['head_065'].matrix).to_3x3() @ Vector((0, 1, 0))).normalized()
        if not SEM_CABELO:
            _fios(vs, fs, cab, bvh, c, raio, cima)
        tronco = _pontos_do_osso(corpo, vs, {'Spine01_015', 'Spine02_016', 'Spine03_062', 'Hips_04', 'L.Shoulder_017', 'R.Shoulder_039'}, 0.6)
        P = lambda n: arm.matrix_world @ arm.pose.bones[n].head  # noqa: E731
        quadril, joelho = P('Hips_04'), (P('L.Calf_06') + P('R.Calf_011')) / 2
        pe = min(v.z for v in vs)
        _vestido(vs, fs, tronco, quadril, joelho, joelho.z - (joelho.z - pe) * 0.55)
        rosto = _rosto(vs)
        _boca(corpo, rosto)
        _dentes(rosto, bvh)
        _olheiras(corpo, _olhos(corpo))
        _prende_na_cabeca(arm)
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
