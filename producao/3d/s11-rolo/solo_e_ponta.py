"""S11: o rolo maciço e o chão melhor (pedido do usuário, 20/12/2026: "Melhore o chao e tire esse cinza do rolo... ele tem que parecer um cilindro maciço de pedra").

melhora() serve para a cena nova (historia.py) e para a cena já salva (lote.py, subida.py). Texturas CC0 do Poly Haven."""
import math
import os
import random

import bpy
from mathutils import Vector, noise

PH = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'polyhaven')


def _solo(m, tinta):
    """Terra seca com pedras + trilha pedregosa, em dois tamanhos e com manchas largas, para a textura não virar ladrilho visto de longe."""
    nt = m.node_tree
    nt.nodes.clear()
    n, L = nt.nodes.new, nt.links.new
    sai, b, tc = n('ShaderNodeOutputMaterial'), n('ShaderNodeBsdfPrincipled'), n('ShaderNodeTexCoord')
    L(b.outputs[0], sai.inputs['Surface'])

    def camada(base, esc, giro):
        mp = n('ShaderNodeMapping')
        mp.inputs['Scale'].default_value, mp.inputs['Rotation'].default_value = (esc,) * 3, (0, 0, giro)
        L(tc.outputs['Object'], mp.inputs['Vector'])
        r = []
        for suf in ('_diff_2k.jpg', '_nor_gl_2k.jpg', '_rough_2k.jpg'):
            t = n('ShaderNodeTexImage')
            t.image = bpy.data.images.load(os.path.join(PH, base + suf), check_existing=True)
            if suf != '_diff_2k.jpg':
                t.image.colorspace_settings.name = 'Non-Color'
            L(mp.outputs[0], t.inputs['Vector'])
            r.append(t.outputs['Color'])
        return r

    def ruido(esc, a, z, det=4.0):
        ns, mr = n('ShaderNodeTexNoise'), n('ShaderNodeMapRange')
        ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = esc, det
        mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = a, z
        L(tc.outputs['Object'], ns.inputs['Vector'])
        L(ns.outputs[0], mr.inputs['Value'])
        return mr.outputs[0]

    def mix(fac, a, c, modo='MIX'):
        x = n('ShaderNodeMix')
        x.data_type, x.blend_type = 'RGBA', modo
        if isinstance(fac, float):
            x.inputs['Factor'].default_value = fac
        else:
            L(fac, x.inputs['Factor'])
        for s, v in ((x.inputs[6], a), (x.inputs[7], c)):
            if isinstance(v, tuple):
                s.default_value = (*v, 1)
            else:
                L(v, s)
        return x.outputs[2]
    A, B, C = camada('dry_ground_rocks', 0.070, 0.0), camada('dry_ground_rocks', 0.043, 1.1), camada('rocky_trail_02', 0.11, 0.5)
    f1, f2 = ruido(0.045, 0.46, 0.54), ruido(0.018, 0.50, 0.62)
    cor, nor, rug = (mix(f2, mix(f1, A[i], B[i]), C[i]) for i in range(3))
    cor = mix(ruido(0.0075, 0.35, 0.65), mix(1.0, cor, (0.66, 0.60, 0.55), 'MULTIPLY'), mix(1.0, cor, (1.08, 1.0, 0.92), 'MULTIPLY'))   # manchas largas
    cor = mix(ruido(0.09, 0.56, 0.72), cor, mix(1.0, cor, (0.62, 0.55, 0.5), 'MULTIPLY'))                                         # terra pisada
    L(mix(1.0, cor, tinta, 'MULTIPLY'), b.inputs['Base Color'])
    L(rug, b.inputs['Roughness'])
    nm, bp, ns = n('ShaderNodeNormalMap'), n('ShaderNodeBump'), n('ShaderNodeTexNoise')
    nm.inputs['Strength'].default_value = 1.4
    L(nor, nm.inputs['Color'])
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 0.35, 5.0                                                # ondulado de tanta gente correr
    L(tc.outputs['Object'], ns.inputs['Vector'])
    bp.inputs['Strength'].default_value, bp.inputs['Distance'].default_value = 0.5, 0.9
    L(ns.outputs[0], bp.inputs['Height'])
    L(nm.outputs[0], bp.inputs['Normal'])
    L(bp.outputs[0], b.inputs['Normal'])


def _ponta(g, junta, raio, x):
    """Fecha a ponta do rolo com pedra maciça: disco abaulado, áspero, com lascas; o mesmo material do rolo."""
    junta.hide_render = junta.hide_viewport = True
    NR, NA = 56, 160
    vs, fs = [(0.0, 0.0, 0.0)], []
    for i in range(1, NR + 1):
        for j in range(NA):
            a = 2 * math.pi * j / NA
            vs.append((0.0, raio * i / NR * math.cos(a), raio * i / NR * math.sin(a)))
    for j in range(NA):
        fs.append((0, 1 + j, 1 + (j + 1) % NA))
        for i in range(NR - 1):
            p, q = 1 + i * NA, 1 + (i + 1) * NA
            fs.append((p + j, q + j, q + (j + 1) % NA, p + (j + 1) % NA))

    def alto(y, z):
        u = math.hypot(y, z) / raio
        v = Vector((7.3, y, z))
        # abaulado no meio, some na borda; pedra irregular em dois tamanhos; degraus de lasca
        lasca = noise.voronoi(v / 26.0)[0]
        fenda = max(0.0, 1 - (lasca[1] - lasca[0]) / 0.09)
        return x + 5.0 * (1 - u ** 2) + (3.4 * noise.noise(v / 24) + 1.2 * noise.noise(v / 7) - 1.5 * fenda) * min(1.0, (1 - u) * 6) - 9.0 * max(0.0, (u - 0.93) / 0.07) ** 2
    vs = [(alto(y, z), y, z) for _, y, z in vs]
    me = bpy.data.meshes.new('ponta_rolo_s11')
    me.from_pydata(vs, [], fs)
    me.materials.append(bpy.data.materials['pedra_rolo_s11'])
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new('ponta_rolo_s11', me)
    bpy.context.scene.collection.objects.link(o)
    o.parent = g
    o['vestido'] = True


def _pedrinhas(ang0, ang1, r0, r1, quantas):
    """Pedrinhas de verdade na pista, só no arco por onde a câmera passa (cópias por nós: leves)."""
    rnd = random.Random(77)
    col = bpy.data.collections.new('pedrinhas_modelo_s11')
    m = bpy.data.materials.new('pedrinha_s11')
    m.use_nodes = True
    m['vestido'] = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    oi, cr = nt.nodes.new('ShaderNodeObjectInfo'), nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color, cr.color_ramp.elements[1].color = (0.13, 0.09, 0.06, 1), (0.40, 0.32, 0.24, 1)
    nt.links.new(oi.outputs['Random'], cr.inputs[0])
    nt.links.new(cr.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.9
    for k in range(5):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1)
        o = bpy.context.object
        for v in o.data.vertices:
            v.co *= 1 + 0.45 * noise.noise(v.co * 1.3 + Vector((k * 9, 0, 0)))
            v.co.z *= 0.6
        o.name = f'pedrinha_{k}'
        o.data.materials.append(m)
        o['vestido'] = True
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)
    pts = []
    for _ in range(quantas):
        a, r = rnd.uniform(ang0, ang1), rnd.uniform(r0, r1)
        pts.append((r * math.cos(a), r * math.sin(a), 0.0))
    me = bpy.data.meshes.new('pedrinhas_s11')
    me.from_pydata(pts, [], [])
    esc, gir = me.attributes.new('esc', 'FLOAT', 'POINT'), me.attributes.new('gir', 'FLOAT_VECTOR', 'POINT')
    for i in range(quantas):
        esc.data[i].value = 0.05 + 0.30 * rnd.random() ** 4
        gir.data[i].vector = (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), rnd.uniform(0, 6.28))
    o = bpy.data.objects.new('pedrinhas_s11', me)
    bpy.context.scene.collection.objects.link(o)
    ng = bpy.data.node_groups.new('pedrinhas_s11', 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    n, L = ng.nodes.new, ng.links.new
    e, s, ci, ip = n('NodeGroupInput'), n('NodeGroupOutput'), n('GeometryNodeCollectionInfo'), n('GeometryNodeInstanceOnPoints')
    ci.inputs['Collection'].default_value = col
    ci.inputs['Separate Children'].default_value = ci.inputs['Reset Children'].default_value = True
    ip.inputs['Pick Instance'].default_value = True
    ae, ag = n('GeometryNodeInputNamedAttribute'), n('GeometryNodeInputNamedAttribute')
    ae.data_type, ag.data_type = 'FLOAT', 'FLOAT_VECTOR'
    ae.inputs['Name'].default_value, ag.inputs['Name'].default_value = 'esc', 'gir'
    L(e.outputs[0], ip.inputs['Points'])
    L(ci.outputs[0], ip.inputs['Instance'])
    L(ae.outputs['Attribute'], ip.inputs['Scale'])
    L(ag.outputs['Attribute'], ip.inputs['Rotation'])
    L(ip.outputs[0], s.inputs[0])
    o.modifiers.new('gn', 'NODES').node_group = ng


def melhora(ang0, ang1, rho=90.0, r_pista=2240.0, pedrinhas=45000):
    _solo(bpy.data.materials['chao_s11'], (0.80, 0.86, 0.92))
    _solo(bpy.data.materials['terra_esmagada_s11'], (0.46, 0.47, 0.48))
    ult = max((o for o in bpy.data.objects if o.name.startswith('gomo_p0')), key=lambda o: o.name)
    i = ult.name[-2:]
    g, junta = bpy.data.objects[f'gomo_0_{i}'], bpy.data.objects[f'gomo_j0{i}']
    _ponta(g, junta, rho * 0.93 - 3.0, junta.location.x - 0.5)
    _pedrinhas(ang0, ang1, r_pista - 260, r_pista + 4, pedrinhas)
    print('rolo maciço e chão novo', flush=True)
