"""A criatura do S15 em 3D detalhado (22/12/2026), sobre o modelo "Ghost Woman A-Pose" (fluxium3d, Sketchfab, CC BY 4.0).

Pedidos do usuário: "não quero ela estilo boneco Roblox"; "Quero um rosto assim. O cabelo bem detalhado e descabelado" (olhos pretos e fundos,
boca aberta comprida e cheia de dentes finos); "Os olhos e boca tem que ser 3D, não podem ser desenhados por código".
Tudo aqui é geometria: a boca é um buraco na malha com a cavidade para dentro e dentes 3D; os olhos são órbitas afundadas na malha com olhos
3D pretos e molhados; o cabelo ganha centenas de fios soltos. A pele fica pálida pelo material.

O modelo fica fora do git (repositório público): %LOCALAPPDATA%/kromo3d-cache/sketchfab/f4f4f2f59f124f54a787438bb3ed9ab0.
Uso: blender -b --python criatura_ghost.py -- SAIDA_PASTA [--res 1080x1350] [--amostras 96]
criar() devolve o objeto raiz (vazio) com o corpo, os olhos, os dentes e os fios; a cena do mar escala a raiz.
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

MODELO = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'sketchfab', 'f4f4f2f59f124f54a787438bb3ed9ab0', 'scene.gltf')
BOCA = (0.0, 0.700, 0.029, 0.042)               # centro x, z; meia largura; meia altura (medidas do modelo, que tem 1,87 de altura)
OLHOS = ((-0.0326, 0.7964), (0.033, 0.7933))
rnd = random.Random(15)


def _mat(nome, cor, rug=0.5, coat=0.0, sss=0.0, emis=None):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Subsurface Weight'].default_value = sss
    if emis:
        b.inputs['Emission Color'].default_value = (*emis[0], 1)
        b.inputs['Emission Strength'].default_value = emis[1]
    return m


def _palida(o):
    """Pele pálida e fria: tira cor e clareia os claros; cabelo e vestido, que são escuros, quase não mudam."""
    for m in o.data.materials:
        nt = m.node_tree
        b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
        tex = b.inputs['Base Color'].links[0].from_socket
        hs = nt.nodes.new('ShaderNodeHueSaturation')
        hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = 0.45, 1.0
        cu = nt.nodes.new('ShaderNodeRGBCurve')
        c = cu.mapping.curves[3]
        c.points[0].location, c.points[1].location = (0, 0), (1, 1)
        c.points.new(0.5, 0.62)
        cu.mapping.update()
        mi = nt.nodes.new('ShaderNodeMix')
        mi.data_type, mi.blend_type = 'RGBA', 'MULTIPLY'
        mi.inputs['Factor'].default_value = 1.0
        mi.inputs[7].default_value = (0.90, 1.0, 0.95, 1)                 # um toque verde-frio, como na referência
        nt.links.new(tex, hs.inputs['Color'])
        nt.links.new(hs.outputs[0], cu.inputs['Color'])
        nt.links.new(cu.outputs[0], mi.inputs[6])
        nt.links.new(mi.outputs[2], b.inputs['Base Color'])
        tc, sep = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeSeparateXYZ')
        nt.links.new(tc.outputs['Object'], sep.inputs[0])
        fator = None
        for ex, ez in OLHOS:                                           # órbita funda e escura em volta do olho 3D
            dx = nt.nodes.new('ShaderNodeMath'); dx.operation = 'SUBTRACT'; nt.links.new(sep.outputs['X'], dx.inputs[0]); dx.inputs[1].default_value = ex
            dz = nt.nodes.new('ShaderNodeMath'); dz.operation = 'SUBTRACT'; nt.links.new(sep.outputs['Z'], dz.inputs[0]); dz.inputs[1].default_value = ez
            cb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(dx.outputs[0], cb.inputs[0]); nt.links.new(dz.outputs[0], cb.inputs[2])
            le = nt.nodes.new('ShaderNodeVectorMath'); le.operation = 'LENGTH'; nt.links.new(cb.outputs[0], le.inputs[0])
            mr = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(le.outputs['Value'], mr.inputs[0])
            mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = 0.012, 0.034, 0.93, 0.0
            mr.interpolation_type = 'SMOOTHSTEP'
            if fator is None:
                fator = mr.outputs[0]
            else:
                mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; nt.links.new(fator, mx.inputs[0]); nt.links.new(mr.outputs[0], mx.inputs[1]); fator = mx.outputs[0]
        fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'LESS_THAN'; nt.links.new(sep.outputs['Y'], fr.inputs[0]); fr.inputs[1].default_value = -0.05
        so = nt.nodes.new('ShaderNodeMath'); so.operation = 'MULTIPLY'; nt.links.new(fator, so.inputs[0]); nt.links.new(fr.outputs[0], so.inputs[1])
        mi2 = nt.nodes.new('ShaderNodeMix'); mi2.data_type = 'RGBA'
        nt.links.new(so.outputs[0], mi2.inputs['Factor']); nt.links.new(mi.outputs[2], mi2.inputs[6]); mi2.inputs[7].default_value = (0.01, 0.01, 0.012, 1)
        nt.links.new(mi2.outputs[2], b.inputs['Base Color'])
        b.inputs['Subsurface Weight'].default_value = 0.08
        b.inputs['Subsurface Radius'].default_value = (0.006, 0.003, 0.002)


def _dentro_boca(x, z, k=1.0):
    cx, cz, a, b = BOCA
    u, w = (x - cx) / (a * k), (z - cz) / (b * k)
    if w < 0:
        u /= (1 - 0.3 * min(1, -w))                                    # mais estreita embaixo
    return u * u + w * w


def _boca_e_olhos(o):
    """Subdivide o rosto, abre a boca e afunda a cavidade e as órbitas."""
    me = o.data
    bm = bmesh.new()
    bm.from_mesh(me)
    rosto = [f for f in bm.faces if abs(f.calc_center_median().x) < 0.085 and 0.64 < f.calc_center_median().z < 0.86 and f.calc_center_median().y < -0.03]
    bordas = list({e for f in rosto for e in f.edges})
    bmesh.ops.subdivide_edges(bm, edges=bordas, cuts=3, use_grid_fill=True, smooth=0.6)
    bm.faces.ensure_lookup_table()
    # a boca: tira as faces da frente que caem dentro do contorno
    fora = [f for f in bm.faces if f.calc_center_median().y < -0.04 and _dentro_boca(f.calc_center_median().x, f.calc_center_median().z) < 1.0]
    bmesh.ops.delete(bm, geom=fora, context='FACES')
    borda = [e for e in bm.edges if e.is_boundary and _dentro_boca(*(e.verts[0].co.x, e.verts[0].co.z), k=1.0) < 1.8]
    # lábios: a pele em volta afunda para dentro, como boca esticada
    for v in bm.verts:
        if v.co.y < -0.04:
            r = _dentro_boca(v.co.x, v.co.z)
            if 0.6 < r < 2.4:
                v.co.y += 0.006 * max(0, 1 - (r - 0.6) / 1.8) ** 1.5
    # a cavidade: três anéis para dentro, até fechar
    cx, cz = BOCA[0], BOCA[1]
    anel = borda
    novas = []
    for dy, esc in ((0.010, 0.85), (0.016, 0.6), (0.014, 0.25)):
        r = bmesh.ops.extrude_edge_only(bm, edges=anel)
        vs = [g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)]
        novas += [g for g in r['geom'] if isinstance(g, bmesh.types.BMFace)]
        for v in vs:
            v.co.x = cx + (v.co.x - cx) * esc
            v.co.z = cz + (v.co.z - cz) * esc
            v.co.y += dy
        anel = [g for g in r['geom'] if isinstance(g, bmesh.types.BMEdge) and all(v in vs for v in g.verts)]
    fecho = bmesh.ops.contextual_create(bm, geom=anel)
    novas += fecho['faces']
    me.materials.append(_mat('criatura_boca', (0.035, 0.004, 0.008), 0.3, coat=0.7))
    for f in novas:
        f.material_index = len(me.materials) - 1
    # as órbitas: afundam
    for v in bm.verts:
        if v.co.y < -0.04:
            for ex, ez in OLHOS:
                d = math.hypot(v.co.x - ex, (v.co.z - ez) * 1.15)
                if d < 0.024:
                    v.co.y += 0.011 * (1 - (d / 0.024) ** 2) ** 1.6
    bm.to_mesh(me)
    bm.free()
    me.update()
    for p in me.polygons:
        p.use_smooth = True


def _frente(bvh, x, z):
    h = bvh.ray_cast(Vector((x, -1.0, z)), Vector((0, 1, 0)))
    return h[0]


def _dentes(o, bvh, raiz):
    den = _mat('criatura_dente', (0.80, 0.77, 0.64), 0.28, coat=0.5, sss=0.15)
    cx, cz, a, b = BOCA
    for fila, (t0, t1, n, sinal) in enumerate(((math.radians(196), math.radians(344), 24, -1), (math.radians(16), math.radians(164), 19, 1))):
        for i in range(n):
            t = t0 + (t1 - t0) * (i + 0.5) / n
            st, ct = math.sin(t), math.cos(t)
            larg = a * (1 - 0.3 * max(0, -(-st)))
            x = cx + larg * 0.96 * ct
            z = cz + b * 0.96 * (-st) if fila == 0 else cz - b * 0.96 * st
            if fila == 1:
                x = cx + a * 0.7 * 0.96 * ct
            p = _frente(bvh, x, z)
            if p is None:
                continue
            meio = 1 - abs((i + 0.5) / n - 0.5) * 2
            comp = (0.014 + 0.016 * meio) * rnd.uniform(0.75, 1.2)
            base = p + Vector((0, 0.0045, 0))
            dire = Vector(((cx - x) * 3, 0.35, sinal * 1.0)).normalized()
            bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.0019 * rnd.uniform(0.8, 1.15), radius2=0.0, depth=comp, location=base + dire * comp / 2)
            c = bpy.context.object
            c.name = f'criatura_dente{fila}_{i}'
            c.rotation_euler = dire.to_track_quat('Z', 'Y').to_euler()
            c.data.materials.append(den)
            bpy.ops.object.shade_smooth()
            c.parent = raiz


def _olhos(o, bvh, raiz):
    preto = _mat('criatura_olho', (0.006, 0.007, 0.008), 0.04, coat=1.0)
    for ex, ez in OLHOS:
        p = _frente(bvh, ex, ez)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.0125, location=p + Vector((0, 0.0085, 0)))
        e = bpy.context.object
        e.name = 'criatura_olho'
        e.scale = (1.0, 0.8, 0.92)
        e.data.materials.append(preto)
        bpy.ops.object.shade_smooth()
        e.parent = raiz


def _fios(bvh, raiz):
    """Cabelo descabelado: fios soltos saindo do alto da cabeça, caindo pela cara, pelos ombros e pelas costas, com mechas embaraçadas."""
    cu = bpy.data.curves.new('criatura_fios', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = '3D', 0.00045, 1, 3
    topo = Vector((0, 0.005, 0.80))
    for i in range(1400):
        th = rnd.uniform(-math.pi, math.pi)
        fi = rnd.uniform(0.15, 1.15)
        dir0 = Vector((math.sin(fi) * math.sin(th), -math.sin(fi) * math.cos(th), math.cos(fi)))
        h = bvh.ray_cast(topo + dir0 * 0.5, -dir0)
        if h[0] is None:
            continue
        p = h[0] + h[1] * 0.004
        frente = -dir0.y > 0.55 and abs(dir0.x) < 0.55
        if frente and rnd.random() < 0.93:
            continue
        comp = rnd.uniform(0.18, 0.32) if frente else rnd.uniform(0.3, 0.75)
        pts = [p.copy()]
        g = Vector((0, 0, -1))
        v = (g - h[1] * g.dot(h[1])).normalized() * 0.03 if abs(h[1].z) < 0.98 else Vector((h[1].x, h[1].y, 0)).normalized() * 0.03   # nasce deitado, para baixo
        if p.y < -0.02 and not frente:                               # risca no meio: a frente abre para os lados e deixa o rosto
            v = (v + Vector((math.copysign(0.035, p.x if abs(p.x) > 1e-4 else 1), 0.01, 0))).normalized() * 0.03
        q = p.copy()
        anda = 0.0
        while anda < comp:
            v = v * 0.7 + Vector((rnd.uniform(-0.005, 0.005), rnd.uniform(-0.005, 0.005), -0.012))
            v = v.normalized() * 0.03
            q = q + v
            for _ in range(3):                                         # não entra na cabeça nem no corpo
                hh = bvh.find_nearest(q)
                if hh[0] is not None and hh[3] < 0.004:
                    q = hh[0] + hh[1] * 0.005
            if frente and q.z < 0.82 and q.y > -0.11:
                q.y = min(q.y, -0.11 - 0.01 * rnd.random())             # na frente, cai por cima da cara
            pts.append(q.copy())
            anda += 0.03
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
    nt = m.node_tree
    out = nt.nodes['Material Output']
    b = nt.nodes['Principled BSDF']                                    # preto e molhado
    b.inputs['Base Color'].default_value = (0.008, 0.008, 0.009, 1)
    b.inputs['Roughness'].default_value, b.inputs['Coat Weight'].default_value = 0.3, 0.6
    cu.materials.append(m)
    ob.parent = raiz


def criar():
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=MODELO)
    novos = [x for x in bpy.data.objects if x not in antes]
    o = next(x for x in novos if x.type == 'MESH')
    mw = o.matrix_world.copy()
    o.parent = None
    o.matrix_world = mw
    for x in novos:
        if x != o:
            bpy.data.objects.remove(x)
    o.name = 'criatura_corpo'
    raiz = bpy.data.objects.new('criatura', None)
    bpy.context.scene.collection.objects.link(raiz)
    _palida(o)
    _boca_e_olhos(o)
    bpy.context.view_layer.update()
    bvh = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get())
    _dentes(o, bvh, raiz)
    _olhos(o, bvh, raiz)
    _fios(bvh, raiz)
    o.parent = raiz
    return raiz


def estudio(saida, res=(1080, 1350), amostras=96):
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
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.05, 0.07, 0.065, 1)
    for nm, loc, en, cor, tam in (('chave', (-1.2, -1.6, 1.6), 160, (0.80, 0.95, 0.90), 1.2), ('recorte', (1.0, 1.2, 1.5), 140, (0.6, 0.85, 0.8), 1.0),
                                  ('frente', (0.3, -2.0, 0.6), 25, (0.85, 0.95, 0.95), 2.0)):
        l = bpy.data.lights.new(nm, 'AREA')
        l.energy, l.color, l.size = en, cor, tam
        x = bpy.data.objects.new(nm, l)
        sc.collection.objects.link(x)
        x.location = loc
        x.rotation_euler = (Vector((0, 0, 0.7)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    criar()
    cam_d = bpy.data.cameras.new('cam')
    cam = bpy.data.objects.new('cam', cam_d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam_d.dof.use_dof, cam_d.dof.aperture_fstop = True, 4.0
    rosto = Vector((0, -0.1, 0.75))
    for nome, loc, mira, lente in (('1-frente', Vector((0, -1.0, 0.77)), rosto, 70), ('2-tres-quartos', Vector((0.6, -0.8, 0.80)), rosto, 70),
                                   ('3-corpo', Vector((0.5, -3.6, 0.35)), Vector((0, 0, 0.0)), 40)):
        cam.location = loc
        cam.rotation_euler = (mira - loc).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = lente
        cam_d.dof.focus_distance = (mira - loc).length
        sc.render.filepath = os.path.join(saida, f'criatura-{nome}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    r = a[a.index('--res') + 1].split('x') if '--res' in a else (1080, 1350)
    estudio(os.path.abspath(a[0]), (int(r[0]), int(r[1])), int(a[a.index('--amostras') + 1]) if '--amostras' in a else 96)
