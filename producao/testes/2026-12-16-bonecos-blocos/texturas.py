"""Textura em tudo o que é do cenário (16/12/2026): "Adicione textura nas bolas do armário e em todos os outros objetos".

As bolas ganham gomos desenhados aqui (futebol, basquete, vôlei, handebol, praia e queimada), com relevo nas costuras.
O resto ganha, por cima da cor que já tinha: desenho do material, variação de brilho, marcas de uso e relevo.
Tudo feito por conta no Blender, sem baixar nada.
"""
import os
import random

import bpy
import numpy as np

import blocos as B

TMP = B.estilo.TMP
Image = B.Image


# ---------------------------------------------------------------- bolas

def _direcoes(W=1024, H=512):
    lon, lat = np.meshgrid((np.arange(W) + 0.5) / W * 2 * np.pi, (0.5 - (np.arange(H) + 0.5) / H) * np.pi)
    return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)


def _suave(a, lo, hi):
    u = np.clip((a - lo) / (hi - lo), 0, 1)
    return u * u * (3 - 2 * u)


def _cubo(d):
    """Seis faces com três gomos cada (vôlei, handebol): índice do gomo e distância até a costura."""
    ab = np.abs(d)
    eixo = ab.argmax(-1)
    m = ab.max(-1)
    u, v = (np.arctan2(np.take_along_axis(d, ((eixo + k) % 3)[..., None], -1)[..., 0], m) / (np.pi / 4) for k in (1, 2))
    tira = np.clip(((u + 1) * 1.5).astype(int), 0, 2)
    corte = np.minimum(np.abs((u + 1) * 1.5 - 1), np.abs((u + 1) * 1.5 - 2)) / 1.5
    return eixo * 3 + tira, np.minimum(np.minimum(corte, 1 - np.abs(u)), 1 - np.abs(v))


def _futebol(d):
    f = (1 + 5 ** 0.5) / 2
    V = np.array([p for a in (-1, 1) for b in (-f, f) for p in ((0, a, b), (a, b, 0), (b, 0, a))], float)
    V /= np.linalg.norm(V, axis=1)[:, None]
    viz = [(i, j, k) for i in range(12) for j in range(i) for k in range(j) if min(V[i] @ V[j], V[j] @ V[k], V[i] @ V[k]) > 0.4]
    C = np.array([V[list(t)].sum(0) for t in viz])
    C /= np.linalg.norm(C, axis=1)[:, None]
    N = np.concatenate([V, C * 1.0275])                              # a distância de cada face do icosaedro truncado
    p = d @ N.T
    s = np.sort(p, -1)
    return p.argmax(-1) < 12, s[..., -1] - s[..., -2]


def _bola(tipo):
    """(cor, altura) da bola aberta num retângulo."""
    d = _direcoes()
    x, y, z = d[..., 0], d[..., 1], d[..., 2]

    def cor(h):
        return np.array(B.r6.rgb(h), float)
    if tipo == 'futebol':
        preto, borda = _futebol(d)
        c = np.where(preto[..., None], cor('#1d1f26'), cor('#f1f1ee'))
        costura = 1 - _suave(borda, 0.004, 0.016)
    elif tipo == 'basquete':
        linhas = np.stack([np.abs(x), np.abs(z), np.abs(np.abs(y) - 0.50 - 0.42 * x ** 2)], -1).min(-1)
        costura = 1 - _suave(linhas, 0.012, 0.026)
        c = np.broadcast_to(cor('#e8731c'), d.shape).copy()
    elif tipo in ('volei', 'handebol'):
        gomo, borda = _cubo(d)
        pal = ('#ffd02e', '#f7f4ea', '#2f6fd6') if tipo == 'volei' else ('#7c3fc6', '#c9b2ee', '#7c3fc6')
        c = np.stack([cor(h) for h in pal])[gomo % 3]
        costura = 1 - _suave(borda, 0.012, 0.05)
    elif tipo == 'praia':
        lon = (np.arctan2(y, x) / (2 * np.pi) + 0.5) * 6
        c = np.stack([cor(h) for h in ('#2f7de1', '#f4f6fa')])[lon.astype(int) % 2]
        c = np.where((np.abs(z) > 0.95)[..., None], cor('#ffd02e'), c)
        costura = 1 - _suave(np.abs((lon + 0.5) % 1 - 0.5) * np.sqrt(np.maximum(0, 1 - z * z)), 0.006, 0.03)
    else:                                                            # queimada: borracha vermelha com frisos
        friso = np.abs(((np.arcsin(z) / np.pi + 0.5) * 11) % 1 - 0.5) * 2
        costura = (1 - _suave(friso, 0.0, 0.22)) * (np.abs(z) < 0.80)
        costura = np.maximum(costura, 1 - _suave(np.abs(np.abs(z) - 0.84), 0.008, 0.02))
        c = np.broadcast_to(cor('#de2626'), d.shape).copy()
    forca = {'basquete': 0.9, 'futebol': 0.62, 'queimada': 0.35}.get(tipo, 0.45)
    c = c * (1 - costura[..., None] * forca)
    return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), Image.fromarray((255 * (1 - costura)).astype(np.uint8))


TIPOS = ('futebol', 'basquete', 'volei', 'handebol', 'praia', 'queimada')      # a ordem das cores que as bolas já tinham


def bolas():
    feitos = {}
    for tipo in TIPOS:
        a = [os.path.join(TMP, f'gomos_{tipo}_{n}.png') for n in ('cor', 'alt')]
        for im, arq in zip(_bola(tipo), a):
            im.save(arq)
        feitos[tipo] = a
    rnd = random.Random(8)
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or not o.data.materials or not (o.data.materials[0] and o.data.materials[0].name.startswith('bola')):
            continue
        m = o.data.materials[0]
        tipo = TIPOS[int(m.name[4:].split('.')[0]) % 6]
        nt = m.node_tree
        b, n, L = nt.nodes['Principled BSDF'], nt.nodes.new, nt.links.new
        for s in ('Base Color', 'Normal'):
            for l in list(b.inputs[s].links):
                nt.links.remove(l)
        tc, tx, tr = n('ShaderNodeTexCoord'), n('ShaderNodeTexImage'), n('ShaderNodeTexImage')
        tx.image, tr.image = (bpy.data.images.load(a, check_existing=True) for a in feitos[tipo])
        tr.image.colorspace_settings.name = 'Non-Color'
        for t in (tx, tr):
            t.interpolation = 'Cubic'
            L(tc.outputs['UV'], t.inputs[0])
        sujo = _ruido(nt, tc.outputs['Object'], 3.0, 6)
        L(_multiplica(nt, tx.outputs[0], sujo, 0.80, 1.08), b.inputs['Base Color'])
        grao = n('ShaderNodeTexVoronoi')                             # a bolinha do couro
        grao.inputs['Scale'].default_value = {'basquete': 30, 'queimada': 24}.get(tipo, 46)
        L(tc.outputs['Object'], grao.inputs['Vector'])
        b1, b2 = n('ShaderNodeBump'), n('ShaderNodeBump')
        b1.inputs['Strength'].default_value, b1.inputs['Distance'].default_value = {'basquete': 0.35, 'praia': 0.0}.get(tipo, 0.14), 0.02
        b2.inputs['Strength'].default_value, b2.inputs['Distance'].default_value = 0.8, 0.03
        L(grao.outputs['Distance'], b1.inputs['Height'])
        L(tr.outputs[0], b2.inputs['Height'])
        L(b1.outputs[0], b2.inputs['Normal'])
        L(b2.outputs[0], b.inputs['Normal'])
        L(_faixa(nt, sujo, *((0.22, 0.4) if tipo == 'praia' else (0.42, 0.68))), b.inputs['Roughness'])
        b.inputs['Coat Weight'].default_value = 0.5 if tipo == 'praia' else 0.1
        o.modifiers.new('liso', 'SUBSURF').render_levels = 2
        o.rotation_euler = [rnd.uniform(0, 6.28) for _ in range(3)]


# ---------------------------------------------------------------- nós de apoio

def _ruido(nt, vetor, escala, det=5, estica=(1, 1, 1)):
    n, L = nt.nodes.new, nt.links.new
    mp, rz = n('ShaderNodeMapping'), n('ShaderNodeTexNoise')
    mp.inputs['Scale'].default_value = estica
    rz.inputs['Scale'].default_value, rz.inputs['Detail'].default_value = escala, det
    L(vetor, mp.inputs[0])
    L(mp.outputs[0], rz.inputs['Vector'])
    return rz.outputs['Fac']


def _faixa(nt, ent, lo, hi, de=0.35, ate=0.65):
    r = nt.nodes.new('ShaderNodeMapRange')
    r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = de, ate
    r.inputs['To Min'].default_value, r.inputs['To Max'].default_value = lo, hi
    nt.links.new(ent, r.inputs['Value'])
    return r.outputs[0]


def _multiplica(nt, cor, fator, lo, hi, de=0.35, ate=0.65):
    m = nt.nodes.new('ShaderNodeMix')
    m.data_type, m.blend_type, m.clamp_result = 'RGBA', 'MULTIPLY', False
    m.inputs['Factor'].default_value = 1.0
    if hasattr(cor, 'links'):
        nt.links.new(cor, m.inputs[6])
    else:
        m.inputs[6].default_value = cor
    nt.links.new(_faixa(nt, fator, lo, hi, de, ate), m.inputs[7])
    return m.outputs[2]


def _soma(nt, a, b, kb):
    """a + b * kb"""
    m = nt.nodes.new('ShaderNodeMath')
    m.operation = 'MULTIPLY_ADD'
    m.inputs[1].default_value = kb
    nt.links.new(b, m.inputs[0])
    nt.links.new(a, m.inputs[2])
    return m.outputs[0]


def _tijolo(nt, vetor, larg, alt, junta, desloca, macio=0.6):
    tj = nt.nodes.new('ShaderNodeTexBrick')
    tj.offset = desloca
    for k, v in (('Scale', 1.0), ('Mortar Size', junta), ('Mortar Smooth', macio), ('Brick Width', larg), ('Row Height', alt)):
        tj.inputs[k].default_value = v
    nt.links.new(vetor, tj.inputs['Vector'])
    return tj.outputs['Fac']


def _liga(m, cor=None, rug=None, altura=None, forca=0.4, dist=0.03):
    nt = m.node_tree
    b, L = nt.nodes['Principled BSDF'], nt.links.new
    for s, v in (('Base Color', cor), ('Roughness', rug)):
        if v is not None:
            L(v, b.inputs[s])
    if altura is not None:
        for l in list(b.inputs['Normal'].links):
            nt.links.remove(l)
        bp = nt.nodes.new('ShaderNodeBump')
        bp.inputs['Strength'].default_value, bp.inputs['Distance'].default_value = forca, dist
        L(altura, bp.inputs['Height'])
        L(bp.outputs[0], b.inputs['Normal'])


def _cor(m):
    e = m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
    return e.links[0].from_socket if e.links else tuple(e.default_value)


def _obj(nt):
    return nt.nodes.new('ShaderNodeTexCoord').outputs['Object']


def _mundo(nt):
    return nt.nodes.new('ShaderNodeNewGeometry').outputs['Position']


# ---------------------------------------------------------------- os materiais

def _madeira(m, eixo=1, escala=1.0):
    nt = m.node_tree
    tc = _obj(nt)
    est = [7.0 * escala] * 3
    est[eixo] = 0.35 * escala
    veio = _ruido(nt, tc, 1.6, 8, est)
    fino = _ruido(nt, tc, 9.0, 4, [v if i != eixo else v * 0.5 for i, v in enumerate(est)])
    c = _multiplica(nt, _cor(m), veio, 0.50, 1.28, 0.36, 0.62)
    c = _multiplica(nt, c, fino, 0.86, 1.08)
    _liga(m, c, _faixa(nt, veio, 0.62, 0.40), _soma(nt, veio, fino, 0.4), 0.35)


def _pintada(m, larg=3.2, alt=1.6):
    """Parede de bloco de concreto pintado, com junta funda, manchas e poros."""
    nt = m.node_tree
    n, L = nt.nodes.new, nt.links.new
    pos = _mundo(nt)
    sp, so, cb = n('ShaderNodeSeparateXYZ'), n('ShaderNodeMath'), n('ShaderNodeCombineXYZ')
    L(pos, sp.inputs[0])
    L(sp.outputs['X'], so.inputs[0])
    L(sp.outputs['Y'], so.inputs[1])
    L(so.outputs[0], cb.inputs['X'])
    L(sp.outputs['Z'], cb.inputs['Y'])
    junta = _tijolo(nt, cb.outputs[0], larg, alt, 0.045, 0.5)
    mancha, poro = _ruido(nt, pos, 0.35, 6), _ruido(nt, pos, 7.0, 5)
    c = _multiplica(nt, _cor(m), mancha, 0.82, 1.06)
    c = _multiplica(nt, c, junta, 1.0, 0.66, 0, 1)
    h = _soma(nt, _faixa(nt, junta, 1, 0, 0, 1), poro, 0.22)
    _liga(m, c, _faixa(nt, mancha, 0.75, 0.5), h, 0.55, 0.06)


def _piso(m):
    nt = m.node_tree
    pos = _mundo(nt)
    grao, marca, risco = _ruido(nt, pos, 14.0, 3), _ruido(nt, pos, 0.5, 8), _ruido(nt, pos, 2.2, 8, (6, 0.5, 1))
    c = _multiplica(nt, _cor(m), grao, 0.84, 1.06)
    c = _multiplica(nt, c, marca, 0.80, 1.04)
    _liga(m, c, _soma(nt, _faixa(nt, marca, 0.34, 0.12), risco, 0.12), grao, 0.06, 0.02)


def _concreto(m):
    nt = m.node_tree
    pos = _mundo(nt)
    mancha, poro = _ruido(nt, pos, 0.55, 9), _ruido(nt, pos, 9.0, 6)
    c = _multiplica(nt, _multiplica(nt, _cor(m), mancha, 0.62, 1.12), poro, 0.82, 1.08)
    _liga(m, c, _faixa(nt, mancha, 0.35, 0.75), _soma(nt, mancha, poro, 0.5), 0.3)


def _forro(m):
    """Placas de forro com furinhos."""
    nt = m.node_tree
    pos = _mundo(nt)
    junta, furo = _tijolo(nt, pos, 2.66, 2.66, 0.05, 0.0, 0.2), _ruido(nt, pos, 11.0, 2)
    c = _multiplica(nt, _cor(m), furo, 0.70, 1.0, 0.30, 0.42)
    c = _multiplica(nt, c, junta, 1.0, 0.6, 0, 1)
    _liga(m, c, None, _soma(nt, _faixa(nt, junta, 1, 0, 0, 1), furo, 0.5), 0.5)


def _metal_pintado(m):
    """Chapa pintada: casca de laranja fina, manchas de mão e tinta gasta."""
    nt = m.node_tree
    tc = _obj(nt)
    casca, uso, risco = _ruido(nt, tc, 22.0, 2), _ruido(nt, tc, 0.9, 8), _ruido(nt, tc, 2.0, 9, (1, 5, 0.4))
    c = _multiplica(nt, _cor(m), uso, 0.78, 1.08)
    c = _multiplica(nt, c, risco, 0.72, 1.0, 0.27, 0.34)
    _liga(m, c, _soma(nt, _faixa(nt, uso, 0.24, 0.52), risco, 0.1), casca, 0.07, 0.02)


def _emborrachado(m):
    """Lona do colchonete: trama fina, dobras e marcas de pé."""
    nt = m.node_tree
    tc = _obj(nt)
    ch = nt.nodes.new('ShaderNodeTexChecker')
    ch.inputs['Scale'].default_value = 26
    nt.links.new(tc, ch.inputs['Vector'])
    uso, dobra = _ruido(nt, tc, 0.8, 8), _ruido(nt, tc, 1.3, 3, (0.4, 2.0, 1.0))
    c = _multiplica(nt, _cor(m), uso, 0.66, 1.16)
    _liga(m, c, _faixa(nt, uso, 0.38, 0.66), _soma(nt, dobra, ch.outputs['Fac'], 0.05), 0.5, 0.06)


def _plastico(m):
    nt = m.node_tree
    tc = _obj(nt)
    uso, poro = _ruido(nt, tc, 2.4, 8), _ruido(nt, tc, 30.0, 3)
    _liga(m, _multiplica(nt, _cor(m), uso, 0.72, 1.08), _faixa(nt, uso, 0.3, 0.6), poro, 0.12, 0.02)


def _metal(m):
    nt = m.node_tree
    esc = _ruido(nt, _obj(nt), 14.0, 6, (1, 1, 9))
    _liga(m, _multiplica(nt, _cor(m), esc, 0.68, 1.1), _faixa(nt, esc, 0.14, 0.42), esc, 0.06, 0.01)


def _papelao(m):
    nt = m.node_tree
    tc = _obj(nt)
    fibra, mancha = _ruido(nt, tc, 8.0, 6, (9, 1, 1)), _ruido(nt, tc, 1.2, 6)
    c = _multiplica(nt, _multiplica(nt, _cor(m), fibra, 0.86, 1.06), mancha, 0.84, 1.05)
    _liga(m, c, None, fibra, 0.15, 0.02)


REGRAS = (('prateleira', _madeira), ('madeira', lambda m: _madeira(m, 2, 0.8)), ('sala_parede', lambda m: _pintada(m, 2.6, 1.3)),
          ('parede', _pintada), ('piso', _piso), ('sala_chao', _concreto), ('teto', _forro), ('porta_azul', _metal_pintado),
          ('arm_', _metal_pintado), ('vent', _metal_pintado), ('duto', _metal_pintado), ('faixa', lambda m: _madeira(m, 1, 0.6)),
          ('colchonete', _emborrachado), ('cone', _plastico), ('placa', _plastico), ('xicara', _plastico), ('alarme', _plastico),
          ('metal', _metal), ('cadeado', _metal), ('chaves', _metal), ('pizza', _papelao), ('caixa_', _papelao))


def vestir_cenario():
    bolas()
    n = 0
    for m in list(bpy.data.materials):
        if not m.use_nodes or 'Principled BSDF' not in m.node_tree.nodes or m.get('vestido'):
            continue
        f = next((f for nome, f in REGRAS if m.name.startswith(nome)), None)
        if f:
            f(m)
            m['vestido'] = True
            n += 1
    print(f'texturas: {n} materiais e as bolas', flush=True)
