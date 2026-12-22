"""A ilha do S15 no arranjo das imagens do usuário (22/12/2026).

Pedido: "Quero uma ilha nesse estilo. Não o estilo de desenho, mas a disposição das casas e ambientação mais misteriosa";
"A ilha está muito simples. Faça no estilo das imagens que eu te mandei. Não precisa mostra a ilha toda, mas quando ela aparecer ou partes dela
aparecer, tem que dar a impressão de realmente ela estar cheia. faça casas mais perto uma das outras, preenca com mais arvores, becos. Se tiver uma
cena que mostre a ilha toda, não precisa renderizar extramente bonito, use modelos mais simples."

Um morro de pedra em degraus, coberto de casas altas e estreitas grudadas umas nas outras, com becos entre elas, árvores nos vãos, o farol no alto,
píeres sobre estacas na beira, barcos, guindastes e lampiões. As casas são feitas aqui (moldes de malha com materiais realistas: reboco, pedra,
ardósia, madeira), copiadas com a malha compartilhada. Perto do `foco` entram os moldes detalhados (molduras, portas, chaminés, beirais);
longe, os simples (corpo, telhado e janelas acesas).
Medida: 1 unidade = 0,28 m (a mesma do S11).
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 's11-rolo'))
import mundo_grande as MG  # noqa: E402

rnd = random.Random(1515)
CENTRO = V((0, -260))                       # o pé do farol
DEGRAU = 13.0                               # altura de cada terraço
PRAIA_Y = 505                               # a beira do lado do mar (o lado que a câmera vê)
CASA_KROMO = V((0, 392))                    # o quarto do Kromo (a janela fica em y = 400)
_PAD = None


def _bruto(x, y):
    d = math.hypot(x / 1.25, (y - CENTRO.y) * 1.0 if y < CENTRO.y else (y - CENTRO.y))
    return 185 * (1 - (d / 770) ** 1.7)


def _degraus(h):
    t = h / DEGRAU
    f = t - math.floor(t)
    s = min(1.0, max(0.0, (f - 0.72) / 0.28))
    return DEGRAU * (math.floor(t) + s * s * (3 - 2 * s))


def chao(x, y):
    """O morro em terraços; perto da casa do Kromo o chão é um patamar plano; no mar desce até -8."""
    global _PAD
    h = _bruto(x, y)
    if h < 0:
        return max(-8.0, h * 0.6)
    hd = _degraus(h)
    if _PAD is None:
        _PAD = _degraus(_bruto(CASA_KROMO.x, CASA_KROMO.y))
    d = math.hypot(x - CASA_KROMO.x, y - CASA_KROMO.y)
    if d < 60:
        k = min(1.0, max(0.0, (d - 38) / 22))
        hd = _PAD * (1 - k) + hd * k
    return hd


# ---------------------------------------------------------------- materiais

def _no(nt, tipo, **kw):
    n = nt.nodes.new(tipo)
    for k, v in kw.items():
        setattr(n, k, v)
    return n


def mat_reboco():
    """Reboco velho e manchado; a cor de cada casa vem de uma paleta apagada (verde-azulado, cinza, ocre, madeira escura)."""
    m = bpy.data.materials.new('casa_reboco')
    m.use_nodes, m['vestido'] = True, True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    info = _no(nt, 'ShaderNodeObjectInfo')
    rp = _no(nt, 'ShaderNodeValToRGB')
    el = rp.color_ramp.elements
    rp.color_ramp.interpolation = 'CONSTANT'
    cores = [(0.20, 0.27, 0.27), (0.34, 0.33, 0.29), (0.16, 0.20, 0.22), (0.38, 0.30, 0.20), (0.22, 0.17, 0.13), (0.30, 0.34, 0.33), (0.25, 0.22, 0.25)]
    el[0].color = (*cores[0], 1)
    el[1].position, el[1].color = 1 / len(cores), (*cores[1], 1)
    for i, c in enumerate(cores[2:], start=2):
        e = el.new(i / len(cores))
        e.color = (*c, 1)
    nt.links.new(info.outputs['Random'], rp.inputs[0])
    ns = _no(nt, 'ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 0.35, 8
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 0.55
    nt.links.new(rp.outputs[0], mx.inputs[6])
    nt.links.new(ns.outputs['Color'], mx.inputs[7])
    # escorrido escuro de baixo para cima (umidade do mar)
    tc = _no(nt, 'ShaderNodeTexCoord')
    sz = _no(nt, 'ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Generated'], sz.inputs[0])
    um = _no(nt, 'ShaderNodeMapRange')
    nt.links.new(sz.outputs['Z'], um.inputs[0])
    um.inputs[1].default_value, um.inputs[2].default_value, um.inputs[3].default_value, um.inputs[4].default_value = 0.0, 0.45, 0.55, 1.0
    mu = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mu.inputs['Factor'].default_value = 1.0
    nt.links.new(mx.outputs[2], mu.inputs[6])
    cv = _no(nt, 'ShaderNodeCombineColor')
    for i in range(3):
        nt.links.new(um.outputs[0], cv.inputs[i])
    nt.links.new(cv.outputs[0], mu.inputs[7])
    nt.links.new(mu.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.92
    bp = _no(nt, 'ShaderNodeBump')
    bp.inputs['Strength'].default_value = 0.25
    nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_telhado():
    """Ardósia escura em fileiras."""
    m = bpy.data.materials.new('casa_ardosia')
    m.use_nodes, m['vestido'] = True, True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = _no(nt, 'ShaderNodeTexCoord')
    br = _no(nt, 'ShaderNodeTexBrick')
    br.inputs['Scale'].default_value = 0.9
    br.inputs['Color1'].default_value, br.inputs['Color2'].default_value = (0.07, 0.08, 0.09, 1), (0.11, 0.11, 0.12, 1)
    br.inputs['Mortar'].default_value = (0.02, 0.02, 0.02, 1)
    br.inputs['Mortar Size'].default_value = 0.015
    br.offset, br.squash = 0.5, 1.0
    br.inputs['Brick Width'].default_value, br.inputs['Row Height'].default_value = 0.45, 0.18
    nt.links.new(tc.outputs['Object'], br.inputs['Vector'])
    nt.links.new(br.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.7
    bp = _no(nt, 'ShaderNodeBump')
    bp.inputs['Strength'].default_value = 0.4
    nt.links.new(br.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_janela():
    """Janela acesa por dentro (luz quente); umas apagadas, pelo atributo 'acesa' de cada face."""
    m = bpy.data.materials.new('casa_janela')
    m.use_nodes, m['vestido'] = True, True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.03, 0.03, 0.03, 1)
    b.inputs['Roughness'].default_value = 0.08
    b.inputs['Emission Color'].default_value = (1.0, 0.62, 0.28, 1)
    at = _no(nt, 'ShaderNodeAttribute', attribute_name='acesa')
    mu = _no(nt, 'ShaderNodeMath', operation='MULTIPLY')
    nt.links.new(at.outputs['Fac'], mu.inputs[0])
    mu.inputs[1].default_value = 7.0
    nt.links.new(mu.outputs[0], b.inputs['Emission Strength'])
    return m


def mat_simples(nome, cor, rug=0.8, emite=None, forca=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes, m['vestido'] = True, True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    if emite:
        b.inputs['Emission Color'].default_value = (*emite, 1)
        b.inputs['Emission Strength'].default_value = forca
    return m


def mat_textura(nome, chave, escala):
    """Textura do Poly Haven (cor, rugosidade e relevo) em coordenadas do mundo."""
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'polyhaven')
    m = bpy.data.materials.new(nome)
    m.use_nodes, m['vestido'] = True, True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = _no(nt, 'ShaderNodeTexCoord')
    mp = _no(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (escala,) * 3
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    for suf, ent in (('diff', 'Base Color'), ('rough', 'Roughness'), ('nor_gl', None)):
        im = _no(nt, 'ShaderNodeTexImage')
        im.image = bpy.data.images.load(os.path.join(pasta, f'{chave}_{suf}_2k.jpg'), check_existing=True)
        im.projection, im.projection_blend = 'BOX', 0.3
        if suf != 'diff':
            im.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs[0], im.inputs[0])
        if ent:
            nt.links.new(im.outputs['Color'], b.inputs[ent])
        else:
            nm = _no(nt, 'ShaderNodeNormalMap')
            nt.links.new(im.outputs['Color'], nm.inputs['Color'])
            nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m


# ---------------------------------------------------------------- moldes de casa

def _caixa(bm, c, tam, mi):
    """Uma caixa na malha `bm`, com o material de índice `mi`. Devolve as faces."""
    r = bmesh.ops.create_cube(bm, size=1.0)
    vs = r['verts']
    for v in vs:
        v.co = V((c[0] + v.co.x * tam[0], c[1] + v.co.y * tam[1], c[2] + v.co.z * tam[2]))
    fs = list({f for v in vs for f in v.link_faces})
    for f in fs:
        f.material_index = mi
    return fs


def _telhado(bm, c, w, d, h, beiral, mi):
    """Telhado de duas águas (cumeeira ao longo de x), com beiral."""
    x0, x1 = c[0] - w / 2 - beiral, c[0] + w / 2 + beiral
    y0, y1 = c[1] - d / 2 - beiral, c[1] + d / 2 + beiral
    z0, z1 = c[2], c[2] + h
    e = 0.8                                                             # espessura
    pts = [(x0, y0, z0), (x1, y0, z0), (x1, c[1], z1), (x0, c[1], z1), (x0, y1, z0), (x1, y1, z0)]
    vv = [bm.verts.new(p) for p in pts]
    vb = [bm.verts.new((p[0], p[1], p[2] - e)) for p in pts]
    fs = [bm.faces.new((vv[0], vv[1], vv[2], vv[3])), bm.faces.new((vv[3], vv[2], vv[5], vv[4])),
          bm.faces.new((vb[3], vb[2], vb[1], vb[0])), bm.faces.new((vb[4], vb[5], vb[2], vb[3])),
          bm.faces.new((vv[0], vb[0], vb[1], vv[1])), bm.faces.new((vv[4], vv[5], vb[5], vb[4]))]
    for f in fs:
        f.material_index = mi
    return fs


def _empena(bm, c, w, d, h, mi):
    """Os triângulos de parede sob o telhado, nas duas pontas."""
    for sx in (-1, 1):
        x = c[0] + sx * w / 2
        a, b_, t = bm.verts.new((x, c[1] - d / 2, c[2])), bm.verts.new((x, c[1] + d / 2, c[2])), bm.verts.new((x, c[1], c[2] + h))
        f = bm.faces.new((a, b_, t) if sx > 0 else (b_, a, t))
        f.material_index = mi


def molde_casa(nome, w, d, h, andares, detalhe, mats, semente):
    """Uma casa alta e estreita. Frente para -y (o lado de fora do morro). Base de pedra que desce 45 u (para pousar em desnível)."""
    r = random.Random(semente)
    me = bpy.data.meshes.new(nome)
    ob = bpy.data.objects.new(nome, me)
    for m in mats:
        me.materials.append(m)
    PAREDE, TELHA, JANELA, PEDRA, MADEIRA = range(5)
    bm = bmesh.new()
    _caixa(bm, (0, 0, -20), (w + 1.0, d + 1.0, 46), PEDRA)                   # base de pedra, enterrada
    sobra = r.random() < 0.55                                            # o andar de cima avança um pouco (casa medieval)
    ha = (h - 3) / andares
    for k in range(andares):
        ww, dd = (w + 1.6, d + 1.6) if (sobra and k == andares - 1 and andares > 1) else (w, d)
        _caixa(bm, (0, 0, 3 + ha * k + ha / 2), (ww, dd, ha), PAREDE)
        if detalhe:
            _caixa(bm, (0, 0, 3 + ha * (k + 1) - 0.3), (ww + 0.6, dd + 0.6, 0.7), MADEIRA)   # viga entre andares
    alt_tel = r.uniform(0.75, 1.25) * w * 0.9
    ww, dd = (w + 1.6, d + 1.6) if (sobra and andares > 1) else (w, d)
    gira = r.random() < 0.5                                              # cumeeira de frente ou de lado
    if gira:
        _empena(bm, (0, 0, h), ww, dd, alt_tel, PAREDE)
        _telhado(bm, (0, 0, h), ww, dd, alt_tel, 1.6, TELHA)
    else:
        bm2 = bmesh.new()
        _empena(bm2, (0, 0, h), dd, ww, alt_tel, PAREDE)
        _telhado(bm2, (0, 0, h), dd, ww, alt_tel, 1.6, TELHA)
        bmesh.ops.rotate(bm2, verts=bm2.verts, cent=(0, 0, 0), matrix=__import__('mathutils').Matrix.Rotation(math.pi / 2, 3, 'Z'))
        tmp = bpy.data.meshes.new('tmp')
        bm2.to_mesh(tmp)
        bm2.free()
        bm.from_mesh(tmp)
        bpy.data.meshes.remove(tmp)
    # janelas nas quatro paredes, por andar
    acesas = []
    for k in range(andares):
        z = 3 + ha * k + ha * 0.55
        for lado, (nx, ny, larg) in enumerate(((0, -1, w), (0, 1, w), (-1, 0, d), (1, 0, d))):
            n = max(1, int(larg / 7.5))
            for i in range(n):
                if r.random() < 0.18:
                    continue
                t = (i + 0.5) / n - 0.5
                prof = (d if ny else w) / 2 + (0.8 if (sobra and k == andares - 1 and andares > 1) else 0)
                cx = t * larg if ny else nx * (prof + 0.15)
                cy = ny * (prof + 0.15) if ny else t * larg
                tam = (3.0, 0.4, 4.6) if ny else (0.4, 3.0, 4.6)
                fs = _caixa(bm, (cx, cy, z), tam, JANELA)
                acesas.append((fs, 1.0 if r.random() < 0.45 else 0.0))
                if detalhe:
                    moldura = (3.9, 0.6, 0.6) if ny else (0.6, 3.9, 0.6)
                    _caixa(bm, (cx, cy, z - 2.6), moldura, MADEIRA)             # peitoril
                    _caixa(bm, (cx, cy, z + 2.6), moldura, MADEIRA)
    if detalhe:
        _caixa(bm, (r.uniform(-w / 4, w / 4), -d / 2 - 0.25, 4.8), (4.2, 0.6, 7.6), MADEIRA)   # porta
        if r.random() < 0.7:
            _caixa(bm, (w * 0.3 * r.choice((-1, 1)), d * 0.2, h + alt_tel * 0.7), (2.6, 2.6, alt_tel * 1.1), PEDRA)  # chaminé
    bm.to_mesh(me)
    bm.free()
    at = me.attributes.new('acesa', 'FLOAT', 'FACE')
    val = [0.0] * len(me.polygons)
    # as janelas vêm depois na ordem das faces; marca pelas faces de material JANELA em blocos de 6
    jan = [p.index for p in me.polygons if p.material_index == JANELA]
    for i, (fs, a) in enumerate(acesas):
        for j in jan[i * 6:(i + 1) * 6]:
            val[j] = a
    at.data.foreach_set('value', val)
    ob['vestido'] = True
    return ob, h + alt_tel


def moldes(n, detalhe, mats):
    """`n` moldes variados (largura, fundo, altura, andares)."""
    out = []
    for i in range(n):
        r = random.Random(i * 31 + 7)
        andares = r.choice((2, 2, 3, 3, 3, 4))
        w, d = r.uniform(14, 22), r.uniform(14, 20)
        h = 3 + andares * r.uniform(10.5, 12.5)
        ob, alto = molde_casa(f'molde{"D" if detalhe else "S"}{i}', w, d, h, andares, detalhe, mats, i * 31 + 7)
        out.append((ob, w, d, alto))
    return out


def _copia(ob, pos, giro, esc=1.0):
    o = ob.copy()                                                       # a malha é compartilhada
    bpy.context.scene.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = pos, (0, 0, giro), (esc, esc, esc * random.uniform(0.95, 1.12))
    o['vestido'] = True
    return o


# ---------------------------------------------------------------- a ilha

def _paralelepipedo(nt):
    """Chão de paralelepípedo [usuário: "pedras de paralelepipedo no chão"]: pedras de uns 15 cm (Voronoi), cada uma num tom,
    rejunte escuro e fundo, relevo. Feito em nós, sem baixar textura."""
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tc = _no(nt, 'ShaderNodeTexCoord')
    mp = _no(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1.0, 1.6, 1.0)
    nt.links.new(tc.outputs['Object'], mp.inputs[0])
    vo = _no(nt, 'ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE')
    vo.inputs['Scale'].default_value, vo.inputs['Randomness'].default_value = 1.7, 0.85
    nt.links.new(mp.outputs[0], vo.inputs['Vector'])
    vc = _no(nt, 'ShaderNodeTexVoronoi')
    vc.inputs['Scale'].default_value, vc.inputs['Randomness'].default_value = 1.7, 0.85
    nt.links.new(mp.outputs[0], vc.inputs['Vector'])
    junta = _no(nt, 'ShaderNodeMapRange')
    nt.links.new(vo.outputs['Distance'], junta.inputs[0])
    junta.inputs[1].default_value, junta.inputs[2].default_value = 0.03, 0.12
    tom = _no(nt, 'ShaderNodeValToRGB')
    el = tom.color_ramp.elements
    el[0].color, el[1].color = (0.10, 0.10, 0.10, 1), (0.30, 0.29, 0.26, 1)
    x = el.new(0.5)
    x.color = (0.18, 0.19, 0.18, 1)
    nt.links.new(vc.outputs['Color'], tom.inputs[0])
    ns = _no(nt, 'ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 0.4, 6
    sujo = _no(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    sujo.inputs['Factor'].default_value = 0.6
    nt.links.new(tom.outputs[0], sujo.inputs[6])
    nt.links.new(ns.outputs['Color'], sujo.inputs[7])
    rj = _no(nt, 'ShaderNodeMix', data_type='RGBA')
    nt.links.new(junta.outputs[0], rj.inputs['Factor'])
    rj.inputs[6].default_value = (0.03, 0.03, 0.025, 1)
    nt.links.new(sujo.outputs[2], rj.inputs[7])
    nt.links.new(rj.outputs[2], b.inputs['Base Color'])
    rg = _no(nt, 'ShaderNodeMapRange')                                   # pedra úmida brilha um pouco, o rejunte não
    nt.links.new(junta.outputs[0], rg.inputs[0])
    rg.inputs[3].default_value, rg.inputs[4].default_value = 0.95, 0.5
    nt.links.new(rg.outputs[0], b.inputs['Roughness'])
    bp = _no(nt, 'ShaderNodeBump')
    bp.inputs['Strength'].default_value, bp.inputs['Distance'].default_value = 0.8, 0.3
    nt.links.new(junta.outputs[0], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return b


def terreno():
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=420, y_subdivisions=300, size=1, location=(0, -120, 0))
    g = bpy.context.object
    g.name = 'ilha_chao'
    g.scale = (2200, 1500, 1)
    bpy.ops.object.transform_apply(scale=True)
    for v in g.data.vertices:
        w = g.matrix_world @ v.co
        v.co.z = chao(w.x, w.y)
    g.data.update()
    bpy.ops.object.shade_smooth()
    # pedra nas paredes dos degraus, chão de terra e pedrinha nos patamares
    m = bpy.data.materials.new('ilha_chao_s15')
    m.use_nodes, m['vestido'] = True, True
    pedra, terra = mat_textura('pedra_tmp', 'rock_wall_08', 0.03), mat_textura('terra_tmp', 'stony_dirt_path', 0.02)
    nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    out = nt.nodes['Material Output']

    def copia_arvore(src):
        mapa = {}
        for n in src.node_tree.nodes:
            if n.type == 'OUTPUT_MATERIAL':
                mapa[n.name] = None
                continue
            k = nt.nodes.new(n.bl_idname)
            for att in ('image', 'projection', 'projection_blend'):
                if hasattr(n, att):
                    setattr(k, att, getattr(n, att))
            for i, s in enumerate(n.inputs):
                if hasattr(s, 'default_value'):
                    try:
                        k.inputs[i].default_value = s.default_value
                    except (TypeError, AttributeError):
                        pass
            mapa[n.name] = k
        for l in src.node_tree.links:
            a, b = mapa.get(l.from_node.name), mapa.get(l.to_node.name)
            if a and b:
                nt.links.new(a.outputs[l.from_socket.identifier], b.inputs[l.to_socket.identifier])
        return next(mapa[n.name] for n in src.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')

    bp, bt, bc = copia_arvore(pedra), copia_arvore(terra), _paralelepipedo(nt)
    bpy.data.materials.remove(terra)
    # terra e paralelepípedo misturados em manchas [usuário: "o chão misture esse chão de terra com o paralelepipedo"]
    tcm = _no(nt, 'ShaderNodeTexCoord')
    nm = _no(nt, 'ShaderNodeTexNoise')
    nm.inputs['Scale'].default_value, nm.inputs['Detail'].default_value, nm.inputs['Roughness'].default_value = 0.035, 4, 0.6
    nt.links.new(tcm.outputs['Object'], nm.inputs['Vector'])
    mm = _no(nt, 'ShaderNodeMapRange')
    nt.links.new(nm.outputs['Fac'], mm.inputs[0])
    mm.inputs[1].default_value, mm.inputs[2].default_value = 0.46, 0.54
    br = _no(nt, 'ShaderNodeMixShader')
    nt.links.new(mm.outputs[0], br.inputs[0])
    nt.links.new(bt.outputs[0], br.inputs[1])
    nt.links.new(bc.outputs[0], br.inputs[2])
    bpy.data.materials.remove(pedra)
    geo = _no(nt, 'ShaderNodeNewGeometry')
    sz = _no(nt, 'ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Normal'], sz.inputs[0])
    rg = _no(nt, 'ShaderNodeMapRange')
    nt.links.new(sz.outputs['Z'], rg.inputs[0])
    rg.inputs[1].default_value, rg.inputs[2].default_value, rg.inputs[3].default_value, rg.inputs[4].default_value = 0.55, 0.85, 1.0, 0.0
    mix = _no(nt, 'ShaderNodeMixShader')
    nt.links.new(rg.outputs[0], mix.inputs[0])
    nt.links.new(br.outputs['Shader'], mix.inputs[1])
    nt.links.new(bp.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    g.data.materials.append(m)
    g['vestido'] = True
    return g


def _livre(x, y, cam_livre):
    """Becos e o caminho da câmera ficam vazios."""
    for (a, b, c, d) in cam_livre:
        if a <= x <= b and c <= y <= d:
            return False
    ang = math.atan2(y - CENTRO.y, x - CENTRO.x)
    dist = math.hypot(x - CENTRO.x, y - CENTRO.y)
    if (ang * 7 / math.pi) % 1.0 < 0.09:                                 # 14 becos que descem do farol
        return False
    if dist < 110:                                                       # a praça do farol
        return False
    return True


def vila(foco, raio_detalhe, cam_livre):
    """Casas apertadas pelo morro inteiro (as do lado do mar primeiro), árvores nos vãos, lampiões nos becos."""
    mats = [mat_reboco(), mat_telhado(), mat_janela(), mat_textura('casa_pedra', 'rock_wall_08', 0.06),
            MG_madeira()]
    det, simp = moldes(12, True, mats), moldes(12, False, mats)
    for ob, *_ in det + simp:
        pass                                                             # os moldes ficam fora da cena
    casas, livres, cargas = [], [], []
    passo = 21.0                                                         # grudadas umas nas outras
    y = -1050.0
    fila = 0
    while y < PRAIA_Y + 10:
        x = -1100.0 + (fila % 2) * passo / 2
        while x < 1100:
            px, py = x + rnd.uniform(-4, 4), y + rnd.uniform(-4, 4)
            z = chao(px, py)
            if z > 0.8 and _livre(px, py, cam_livre):
                perto = (V((px, py)) - foco).length < raio_detalhe
                if rnd.random() < (0.93 if py > CENTRO.y else 0.68):           # atrás do morro, mais árvores
                    ob, w, d, alto = rnd.choice(det if perto else simp)
                    fora = math.atan2(py - CENTRO.y, px - CENTRO.x) + math.pi / 2   # frente para fora do morro
                    giro = math.atan2(math.sin(fora), math.cos(fora)) + rnd.uniform(-0.18, 0.18)
                    casas.append(_copia(ob, (px, py, z - 0.5), giro + math.pi, rnd.uniform(0.92, 1.1)))
                    if perto and rnd.random() < 0.4:                              # barris e caixotes na frente das casas
                        f = V((math.cos(giro - math.pi / 2), math.sin(giro - math.pi / 2)))
                        cargas.append((px + f.x * (d / 2 + 5), py + f.y * (d / 2 + 5)))
                else:
                    livres.append((px, py, z))
            elif z > 0.8:
                livres.append((px, py, z))
            x += passo
        y += passo * 0.9
        fila += 1
    for (x, y_) in [(l[0], l[1]) for l in livres if (V((l[0], l[1])) - foco).length < raio_detalhe] + cargas:
        rua_cheia(x, y_, cam_livre)
    return casas, livres


def rua_cheia(x, y, cam_livre):
    """Um grupinho de barris, caixotes e sacos no chão da rua [usuário: "preencha com barris, caixotes"]."""
    if any(a <= x <= b and c <= y <= d for (a, b, c, d) in cam_livre) or chao(x, y) < 1:
        return
    kits = [MG.kit('wooden_barrels_01'), MG.kit('wooden_crate_01'), MG.kit('wicker_basket_01')]
    for i in range(rnd.randint(1, 4)):
        px, py = x + rnd.uniform(-5, 5), y + rnd.uniform(-5, 5)
        k = rnd.choices(kits, (5, 4, 2))[0]
        MG.poe(k, (px, py, chao(px, py)), rnd.uniform(0, 6.3), rnd.uniform(0.85, 1.1), 'carga')


def MG_madeira():
    m = bpy.data.materials.new('casa_madeira')
    m.use_nodes, m['vestido'] = True, True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.09, 0.06, 0.04, 1)
    b.inputs['Roughness'].default_value = 0.8
    return m


def arvores(livres, cam_livre):
    arv = [MG.kit('island_tree_01'), MG.kit('island_tree_02'), MG.kit('island_tree_03')]
    arb = [MG.kit('shrub_01'), MG.kit('shrub_02')]
    for (x, y, z) in livres:
        if any(a <= x <= b and c <= y <= d for (a, b, c, d) in cam_livre):
            continue
        dist = math.hypot(x - CENTRO.x, y - CENTRO.y)
        if dist < 110:
            continue
        if rnd.random() < 0.75:
            MG.poe(rnd.choice(arv), (x, y, z - 1), rnd.uniform(0, 6.3), rnd.uniform(1.0, 1.7), 'arvore')
        else:
            MG.poe(rnd.choice(arb), (x, y, z - 0.5), rnd.uniform(0, 6.3), rnd.uniform(2.5, 4.0), 'arbusto')


def lampioes(cam_livre, foco, n=90):
    """Postes de lampião acesos pelos becos e pela beira; os perto do foco iluminam de verdade."""
    poste = MG.kit('street_lamp_01')
    vidro = mat_simples('lampiao_luz', (1.0, 0.8, 0.5), 0.3, (1.0, 0.65, 0.3), 12.0)
    for k in range(n):
        ang = (rnd.randrange(14) + 0.045) * math.pi / 7
        d = rnd.uniform(130, 760)
        x, y = CENTRO.x + math.cos(ang) * d, CENTRO.y + math.sin(ang) * d
        z = chao(x, y)
        if z < 2 or any(a <= x <= b and c <= y <= dd for (a, b, c, dd) in cam_livre):
            continue
        MG.poe(poste, (x, y, z), rnd.uniform(0, 6.3), 1.0, 'lampiao')
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, location=(x, y, z + 14.5))
        bpy.context.object.data.materials.append(vidro)
        if (V((x, y)) - foco).length < 260:
            l = bpy.data.lights.new('lampiao', 'POINT')
            l.energy, l.color, l.shadow_soft_size = 2500, (1.0, 0.62, 0.3), 1.0
            o = bpy.data.objects.new('lampiao', l)
            bpy.context.scene.collection.objects.link(o)
            o.location = (x, y, z + 13)
            o.visible_camera = False


def farol():
    """O farol de pedra no alto do morro, com a lanterna acesa."""
    base = V((CENTRO.x, CENTRO.y, chao(CENTRO.x, CENTRO.y)))
    pedra = mat_textura('farol_pedra', 'rock_wall_08', 0.05)
    branco = mat_simples('farol_cal', (0.55, 0.57, 0.55), 0.85)
    for k in range(7):
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=26 - 2.2 * k, radius2=26 - 2.2 * (k + 1), depth=30, location=base + V((0, 0, 15 + 30 * k)))
        o = bpy.context.object
        o.name = 'farol'
        o.data.materials.append(pedra if k < 2 else branco)
        bpy.ops.object.shade_smooth()
    topo = base + V((0, 0, 210))
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=14, depth=2, location=topo)
    bpy.context.object.data.materials.append(mat_simples('ferro', (0.04, 0.04, 0.045), 0.5))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=8, depth=14, location=topo + V((0, 0, 8)))
    bpy.context.object.data.materials.append(mat_simples('farol_lanterna', (1, 0.9, 0.6), 0.1, (1.0, 0.82, 0.45), 25.0))
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=10, radius2=0.5, depth=12, location=topo + V((0, 0, 21)))
    bpy.context.object.data.materials.append(mat_simples('farol_cupula', (0.05, 0.07, 0.07), 0.4))
    l = bpy.data.lights.new('farol_luz', 'POINT')
    l.energy, l.color, l.shadow_soft_size = 400000, (1.0, 0.82, 0.5), 6
    o = bpy.data.objects.new('farol_luz', l)
    bpy.context.scene.collection.objects.link(o)
    o.location = topo + V((0, 0, 8))
    o.visible_camera = False
    for k in range(30):                                                  # casinhas grudadas no pé do farol
        pass


def beira(cam_livre, foco):
    """Píeres sobre estacas em volta da beira do lado do mar, casas em palafitas, barcos, guindastes e caixotes."""
    mad = mat_textura('pier_madeira', 'rock_wall_08', 0.02)
    tab = bpy.data.materials.new('pier_tabua')
    tab.use_nodes, tab['vestido'] = True, True
    b = tab.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.13, 0.09, 0.06, 1)
    b.inputs['Roughness'].default_value = 0.85
    estaca = bpy.data.meshes.new('estaca')
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=1.1, radius2=1.0, depth=40)
    bm.to_mesh(estaca)
    bm.free()
    estaca.materials.append(tab)
    barco = MG.kit('dutch_ship_medium')
    caixa_k, barril_k = MG.kit('wooden_crate_01'), MG.kit('wooden_barrels_01')
    mats = [mat_reboco(), mat_telhado(), mat_janela(), mad, MG_madeira()]
    pal = moldes(6, True, mats)
    for k in range(26):                                                  # em volta da beira do lado do mar
        a = math.radians(18 + k * (144 / 25)) + rnd.uniform(-0.03, 0.03)
        rumo = V((math.cos(a), math.sin(a), 0))
        beira_p = V((CENTRO.x + 1.25 * 770 * math.cos(a), CENTRO.y + 770 * math.sin(a), 0))
        if any(a0 <= beira_p.x <= b0 and c0 <= beira_p.y + 60 <= d0 for (a0, b0, c0, d0) in cam_livre) or \
           any(a0 <= beira_p.x <= b0 and c0 <= beira_p.y <= d0 for (a0, b0, c0, d0) in cam_livre):
            continue
        giro = math.atan2(rumo.y, rumo.x) - math.pi / 2
        for j in range(3):                                               # o deque avança para o mar
            c = beira_p + rumo * (j * 24 - 10)
            bpy.ops.mesh.primitive_cube_add(size=1, location=(c.x, c.y, 3.2), rotation=(0, 0, giro))
            dq = bpy.context.object
            dq.name, dq.scale = 'deque', (40, 24, 1.2)
            dq.data.materials.append(tab)
            dq['vestido'] = True
            for sx in (-1, 1):
                for sy in (-1, 1):
                    e = bpy.data.objects.new('estaca', estaca)
                    bpy.context.scene.collection.objects.link(e)
                    off = V((sx * 18, sy * 10, 0))
                    off.rotate(__import__('mathutils').Euler((0, 0, giro)))
                    e.location = (c.x + off.x, c.y + off.y, -14)
                    e['vestido'] = True
        ponta = beira_p + rumo * 40
        if rnd.random() < 0.5:                                            # casa em palafita no píer
            ob, w, d, alto = rnd.choice(pal)
            _copia(ob, (ponta.x, ponta.y, 3.8), giro + math.pi + rnd.uniform(-0.15, 0.15), 0.8)
        if rnd.random() < 0.4:
            q = beira_p + rumo * rnd.uniform(110, 170)
            MG.poe(barco, (q.x, q.y, -2), giro + rnd.uniform(-0.4, 0.4), 0.85, 'barco')
        for i in range(rnd.randint(1, 4)):
            q = beira_p + rumo * rnd.uniform(-5, 40)
            MG.poe(rnd.choice((caixa_k, barril_k)), (q.x + rnd.uniform(-12, 12), q.y + rnd.uniform(-6, 6), 3.8), rnd.uniform(0, 6.3), 2.6, 'carga')
        if rnd.random() < 0.3:
            q = beira_p + rumo * 25
            guindaste((q.x + 12, q.y, 3.8), tab)


def guindaste(p, m):
    p = V(p)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.9, depth=34, location=p + V((0, 0, 17)))
    bpy.context.object.data.materials.append(m)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.6, depth=30, location=p + V((0, 11, 30)), rotation=(math.radians(-70), 0, 0))
    bpy.context.object.data.materials.append(m)
    ferro = mat_simples('gancho', (0.05, 0.05, 0.05), 0.4)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.12, depth=16, location=p + V((0, 25, 27)))
    bpy.context.object.data.materials.append(ferro)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.4, minor_radius=0.35, location=p + V((0, 25, 18)), rotation=(math.pi / 2, 0, 0))
    bpy.context.object.data.materials.append(ferro)


def monta(foco, cam_livre, raio_detalhe=420):
    """A ilha inteira. `foco`: ponto (x, y) onde a câmera chega perto; `cam_livre`: retângulos (x0, x1, y0, y1) sem nada."""
    terreno()
    farol()
    casas, livres = vila(V(foco), raio_detalhe, cam_livre)
    arvores(livres, cam_livre)
    lampioes(cam_livre, V(foco))
    beira(cam_livre, V(foco))
    return casas
