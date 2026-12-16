"""Os 4 bonecos do Roblox Studio dentro do Blender, com esqueleto e dobra macia (15/12/2026).

Entrada: PASTA/<nome>/<nome>.obj (Studio > ExportSelection, ver LEIAME.md) + esqueletos.json (a posição de cada junta, lida do
Studio). As malhas ficam fora do git: são itens de criadores do Roblox e o repositório é público.

Devolve o mesmo dicionário J dos outros testes (raiz, tronco, pescoco, cabeca, ombro_d/e, quadril_d/e, pulso_d/e, dedos),
então `animar_r6`, `estilo.rosto` e as trilhas continuam valendo. De novo: cotovelo_d/e, joelho_d/e, pe_d/e, bacia.
Cada junta é um vazio sem giro; um osso da armadura copia cada vazio, e a malha dobra pelos pesos.
'd' = direita do boneco (x negativo); ele olha para -Y. 1 unidade = 1 stud.
"""
import heapq
import json
import math
import os
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '2026-12-15-kromo-plano-unico'))
import estilo  # noqa: E402

PASTA = os.environ.get('KROMO_BONECOS', os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..', 'bonecos-export')))
ESQ = json.load(open(os.path.join(AQUI, 'esqueletos.json'), encoding='utf-8'))
LADOS = (('d', 'Right'), ('e', 'Left'))
DEDOS = ('Index', 'Middle', 'Ring', 'Pinky')
BRACOS = ['braco_d', 'antebraco_d', 'braco_e', 'antebraco_e']
PERNAS = ['coxa_d', 'canela_d', 'coxa_e', 'canela_e']

# a que partes do corpo cada peça pode se prender (o resto do corpo vai pela parte mais perto)
PECAS = {
    'kromo': {'Handle1': ['pe_d'], 'Handle2': ['pe_e'], 'Handle3': ['bacia'] + PERNAS,
              'Handle4': ['torax', 'bacia'] + BRACOS, 'Handle5': ['torax'], 'Handle6': ['cabeca'], 'Handle7': ['cabeca']},
    'nina': {'Handle1': ['pe_d'], 'Handle2': ['pe_e'], 'Handle3': ['torax', 'bacia', 'coxa_d', 'coxa_e'],
             'Handle4': ['torax'] + BRACOS, 'Handle5': ['cabeca'], 'Handle6': ['cabeca']},
    'gervasio': {'Handle1': ['pe_d'], 'Handle2': ['pe_e'], 'Handle3': ['torax', 'bacia'] + BRACOS + PERNAS,
                 'Handle4': ['cabeca'], 'Handle5': ['cabeca']},
    'professora': {'Handle1': ['bacia', 'coxa_d', 'coxa_e'], 'Handle2': ['pe_d'], 'Handle3': ['pe_e'],
                   'Handle4': ['torax'] + BRACOS, 'Handle5': ['torax'] + BRACOS, 'Handle6': ['cabeca']},
}
PELES = {'kromo': '#e2ac80', 'nina': '#f0b88c', 'gervasio': '#e8a878', 'professora': '#c98a5a'}
CAIXAS = {'torax': 'UpperTorso', 'bacia': 'LowerTorso', 'cabeca': 'Head'}
for _l, _L in LADOS:
    CAIXAS.update({'braco_' + _l: _L + 'UpperArm', 'antebraco_' + _l: _L + 'LowerArm', 'mao_' + _l: _L + 'Hand',
                   'coxa_' + _l: _L + 'UpperLeg', 'canela_' + _l: _L + 'LowerLeg', 'pe_' + _l: _L + 'Foot'})
OSSO = {'torax': 'tronco', 'bacia': 'bacia', 'cabeca': 'pescoco'}
for _l, _L in LADOS:
    OSSO.update({'braco_' + _l: 'ombro_' + _l, 'antebraco_' + _l: 'cotovelo_' + _l, 'mao_' + _l: 'pulso_' + _l,
                 'coxa_' + _l: 'quadril_' + _l, 'canela_' + _l: 'joelho_' + _l, 'pe_' + _l: 'pe_' + _l})


def _dist_caixa(p, c, s):
    """Distância com sinal até a caixa (negativa do lado de dentro)."""
    q = [abs(p[i] - c[i]) - s[i] / 2 for i in range(3)]
    fora = math.sqrt(sum(max(v, 0.0) ** 2 for v in q))
    return fora + min(max(q), 0.0)


def _dist_seg(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-9)))
    return (p - a - ab * t).length


GRUPOS = {'tronco': {'torax', 'bacia'}, 'braco_d': {'braco_d', 'antebraco_d'}, 'braco_e': {'braco_e', 'antebraco_e'},
          'perna_d': {'coxa_d', 'canela_d'}, 'perna_e': {'coxa_e', 'canela_e'}}


def _membros(verts, faces, caixas, local, permit):
    """De que membro é cada ponto da roupa. Manga e tronco se encostam, então a distância no espaço engana (a lateral
    da blusa ia junto com o braço e rasgava). Aqui a distância anda pelas arestas da malha, a partir dos pontos que
    com certeza são de cada membro."""
    chave, rep = {}, []
    for p in verts:
        rep.append(chave.setdefault(tuple(round(x, 3) for x in p), len(chave)))
    pos = [None] * len(chave)
    for i, p in enumerate(verts):
        pos[rep[i]] = p
    viz = [{} for _ in pos]
    for f in faces:
        for i, j in zip(f, f[1:] + f[:1]):
            i, j = rep[i], rep[j]
            if i != j:
                viz[i][j] = viz[j][i] = (pos[i] - pos[j]).length
    grupos = [g for g, ps in GRUPOS.items() if ps & set(permit)]
    c, t = caixas['braco_d']
    dentro_braco, larg_braco = abs(c.x) - t.x / 2, t.x
    larg_perna = caixas['coxa_d'][1].x
    quadril = local['quadril_d'].z
    tem_braco = 'braco_d' in grupos
    punho = local['pulso_d'].z - 0.3                # abaixo disso é barra de calça larga, não manga
    sementes = {g: [] for g in grupos}
    for i, p in enumerate(pos):
        lado = 'd' if p.x < 0 else 'e'
        if tem_braco and abs(p.x) > dentro_braco + 0.3 * larg_braco and p.z > punho:
            g = 'braco_' + lado
        elif p.z > quadril + 0.05 and (not tem_braco or abs(p.x) < 0.8 * dentro_braco):
            g = 'tronco'
        elif p.z < quadril - 0.25 and abs(p.x) > 0.3 * larg_perna:
            g = 'perna_' + lado
        else:
            continue
        if g in sementes:
            sementes[g].append(i)
    dist = {}
    for g in grupos:
        d = [1e9] * len(pos)
        fila = [(0.0, i) for i in sementes[g]]
        for _, i in fila:
            d[i] = 0.0
        heapq.heapify(fila)
        while fila:
            x, i = heapq.heappop(fila)
            if x > d[i]:
                continue
            for j, l in viz[i].items():
                if x + l < d[j]:
                    d[j] = x + l
                    heapq.heappush(fila, (x + l, j))
        dist[g] = d
    out = []
    for i, p in enumerate(pos):
        ds = {g: dist[g][i] for g in grupos}
        m = min(ds.values())
        if m > 1e8:                                 # pedaço solto (botão, zíper): vai pela distância comum
            ds = {g: min(_dist_caixa(p, *caixas[k]) for k in GRUPOS[g] & set(permit)) for g in grupos}
            m = min(ds.values())
        w = {g: math.exp(-(d - m) / 0.07) for g, d in ds.items() if d - m < 0.5}
        tot = sum(w.values())
        out.append({g: x / tot for g, x in w.items()})
    return [out[r] for r in rep]


def _ler_mtl(arq):
    mats, m = {}, None
    for linha in open(arq, encoding='utf-8', errors='replace'):
        p = linha.split()
        if not p:
            continue
        if p[0] == 'newmtl':
            m = mats[p[1]] = {}
        elif m is not None:
            m[p[0]] = p[1:]
    return mats


def _material(nome, d, pasta):
    """diff = cor; spec = metal no vermelho e aspereza no verde; nmap = relevo (DirectX não: o Studio exporta em OpenGL)."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    n, ln = nt.nodes, nt.links
    b = n['Principled BSDF']

    def tex(k, dados=False):
        t = n.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(os.path.join(pasta, d[k][0]), check_existing=True)
        if dados:
            t.image.colorspace_settings.name = 'Non-Color'
        return t
    kd = [float(v) for v in d.get('Kd', (0.8, 0.8, 0.8))]
    b.inputs['Roughness'].default_value = 0.62
    t = tex('map_Kd')
    if 'rbx_alphamode' in d:                       # o transparente da figura mostra a cor da peça
        mix = n.new('ShaderNodeMix')
        mix.data_type = 'RGBA'
        cor = [float(v) for v in d['rbx_color']] if 'rbx_color' in d else kd
        mix.inputs[6].default_value = (*cor, 1)
        ln.new(t.outputs['Alpha'], mix.inputs['Factor'])
        ln.new(t.outputs['Color'], mix.inputs[7])
        ln.new(mix.outputs[2], b.inputs['Base Color'])
    elif d['map_Kd'][0].startswith('Sarda'):       # peça simples feita por código: só a cor
        b.inputs['Base Color'].default_value = (*kd, 1)
    else:
        ln.new(t.outputs['Color'], b.inputs['Base Color'])
    if 'map_Ns' in d:
        s = tex('map_Ns', True)
        sep = n.new('ShaderNodeSeparateColor')
        ln.new(s.outputs['Color'], sep.inputs[0])
        fosco = n.new('ShaderNodeMath')                # tecido: nunca brilha como plástico molhado
        fosco.operation = 'MAXIMUM'
        fosco.inputs[1].default_value = 0.55
        ln.new(sep.outputs['Green'], fosco.inputs[0])
        ln.new(fosco.outputs[0], b.inputs['Roughness'])
        ln.new(sep.outputs['Red'], b.inputs['Metallic'])
    if 'map_Bump' in d and 'map_Ns' in d:
        nm = n.new('ShaderNodeNormalMap')
        ln.new(tex('map_Bump', True).outputs['Color'], nm.inputs['Color'])
        ln.new(nm.outputs[0], b.inputs['Normal'])
    return m


def _ler_obj(arq):
    v, vt, vn, grupos, g = [], [], [], [], None
    for linha in open(arq, encoding='utf-8', errors='replace'):
        p = linha.split()
        if not p:
            continue
        if p[0] == 'v':
            v.append(tuple(float(x) for x in p[1:4]))
        elif p[0] == 'vt':
            vt.append((float(p[1]), float(p[2])))
        elif p[0] == 'vn':
            vn.append(tuple(float(x) for x in p[1:4]))
        elif p[0] == 'g':
            g = {'nome': p[1], 'mat': None, 'faces': []}
            grupos.append(g)
        elif p[0] == 'usemtl':
            g['mat'] = p[1]
        elif p[0] == 'f':
            g['faces'].append([tuple(int(x) if x else 0 for x in c.split('/')) for c in p[1:]])
    return v, vt, vn, grupos


def importar(nome, base=(0, 0, 0)):
    dados = ESQ[nome.capitalize()]
    pasta = os.path.join(PASTA, nome)
    cx = dados['partes']['HumanoidRootPart']['p'][0]
    x0, y0, z0 = base

    def P(p):                                      # Studio (Y para cima, olhando para -Z) -> Blender (Z para cima, -Y)
        return Vector((cx - p[0], p[2], p[1]))

    origem = Vector(base)
    raiz = bpy.data.objects.new(nome, None)
    raiz.empty_display_size = 0.1
    bpy.context.scene.collection.objects.link(raiz)
    raiz.location = origem
    J = {'raiz': raiz, 'nome': nome, 'studio': True}
    local = {'raiz': Vector((0, 0, 0))}

    def junta(chave, pos, pai):
        o = bpy.data.objects.new(f'{nome}_{chave}', None)
        o.empty_display_size = 0.08
        bpy.context.scene.collection.objects.link(o)
        o.parent = J[pai]
        o.location = pos - local[pai]
        local[chave] = pos
        J[chave] = o

    jt = {k: P(p) for k, p in dados['juntas'].items()}
    os_ = {k.split('/')[1]: P(p) for k, p in dados['ossos'].items()}
    junta('bacia', jt['Root'], 'raiz')
    junta('tronco', jt['Waist'], 'bacia')
    junta('pescoco', jt['Neck'], 'tronco')
    for l, L in LADOS:
        junta('ombro_' + l, jt[L + 'Shoulder'], 'tronco')
        junta('cotovelo_' + l, jt[L + 'Elbow'], 'ombro_' + l)
        junta('pulso_' + l, jt[L + 'Wrist'], 'cotovelo_' + l)
        for i, D in enumerate(DEDOS):
            pai = 'pulso_' + l
            for k, s in enumerate('abc'):
                junta(f'dedo_{l}{i}{s}', os_[f'{L}Hand{D}{k + 1}'], pai)
                pai = f'dedo_{l}{i}{s}'
        junta('polegar_' + l, os_[L + 'HandThumb1'], 'pulso_' + l)
        junta(f'polegar_{l}b', os_[L + 'HandThumb2'], 'polegar_' + l)
        junta(f'polegar_{l}c', os_[L + 'HandThumb3'], f'polegar_{l}b')
        junta('quadril_' + l, jt[L + 'Hip'], 'bacia')
        junta('joelho_' + l, jt[L + 'Knee'], 'quadril_' + l)
        junta('pe_' + l, jt[L + 'Ankle'], 'joelho_' + l)

    # a armadura: um osso por junta, deitado em +Y e sem giro, para ter a mesma orientação do vazio
    ad = bpy.data.armatures.new(nome + '_esq')
    arm = bpy.data.objects.new(nome + '_esq', ad)
    bpy.context.scene.collection.objects.link(arm)
    arm.location = origem
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    ossos = [k for k in local if k != 'raiz']
    for k in ossos:
        e = ad.edit_bones.new(k)
        e.head, e.tail, e.roll = local[k], local[k] + Vector((0, 0.1, 0)), 0.0
    bpy.ops.object.mode_set(mode='OBJECT')
    for k in ossos:
        c = arm.pose.bones[k].constraints.new('COPY_TRANSFORMS')
        c.target = J[k]
    arm.hide_render = True
    J['esqueleto'] = arm

    caixas = {k: (P(dados['partes'][v]['p']), Vector([dados['partes'][v]['s'][i] for i in (0, 2, 1)]))
              for k, v in CAIXAS.items()}

    def pesos_mao(p, l):
        segs = []
        pu = local['pulso_' + l]
        for i in range(4):
            a, b, c = (local[f'dedo_{l}{i}{s}'] for s in 'abc')
            segs += [(f'dedo_{l}{i}a', a, b), (f'dedo_{l}{i}b', b, c), (f'dedo_{l}{i}c', c, c + (c - b) * 0.8)]
            segs.append(('pulso_' + l, pu.lerp(a, 0.1), a))
        a, b, c = (local[k] for k in ('polegar_' + l, f'polegar_{l}b', f'polegar_{l}c'))
        segs += [('polegar_' + l, a, b), (f'polegar_{l}b', b, c), (f'polegar_{l}c', c, c + (c - b) * 0.8)]
        segs.append(('pulso_' + l, pu, a))
        ds = [(_dist_seg(p, a, b), k) for k, a, b in segs]
        m = min(d for d, _ in ds)
        w = {}
        for d, k in ds:
            w[k] = max(w.get(k, 0.0), math.exp(-(d - m) / 0.018))
        return w

    def pesos(p, permitidas, sigma):
        ds = [(_dist_caixa(p, *caixas[k]), k) for k in permitidas]
        m = min(d for d, _ in ds)
        w = {}
        for d, k in ds:
            w[OSSO[k]] = w.get(OSSO[k], 0.0) + math.exp(-(d - m) / sigma)
        tot = sum(w.values())
        return {k: x / tot for k, x in w.items()}

    v, vt, vn, grupos = _ler_obj(os.path.join(pasta, nome + '.obj'))
    mtl = _ler_mtl(os.path.join(pasta, nome + '.mtl'))
    mats, J['malhas'] = {}, []
    for g in grupos:
        if g['nome'].startswith('Sarda') or not g['faces']:
            continue                                # as sardas já vão pintadas no rosto
        idx, verts, faces, uvs, normais = {}, [], [], [], []
        for f in g['faces']:
            fc = []
            for c in f:
                if c[0] not in idx:
                    idx[c[0]] = len(verts)
                    verts.append(P(v[c[0] - 1]))
                fc.append(idx[c[0]])
            if len(set(fc)) < 3:
                continue
            faces.append(fc)
            for c in f:
                uvs.append(vt[c[1] - 1] if len(c) > 1 and c[1] else (0, 0))
                q = vn[c[2] - 1] if len(c) > 2 and c[2] else (0, 1, 0)
                normais.append(Vector((-q[0], q[2], q[1])))
        centro = sum(verts, Vector()) / len(verts)
        if not g['nome'].startswith('Handle'):
            achada = min(caixas, key=lambda k: _dist_caixa(centro, *caixas[k]))
            if achada == 'cabeca' and len(verts) > 300:
                continue                            # a cabeça é trocada pela do rosto animado (mesmo tamanho)
        me = bpy.data.meshes.new(f"{nome}_{g['nome']}")
        me.from_pydata(verts, [], faces)
        uv = me.uv_layers.new(name='uv')
        for i, t in enumerate(uvs):
            uv.data[i].uv = t
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        me.normals_split_custom_set(normais)
        if g['mat'] not in mats:
            mats[g['mat']] = _material(f"{nome}_{g['mat']}", mtl[g['mat']], pasta)
        me.materials.append(mats[g['mat']])
        o = bpy.data.objects.new(me.name, me)
        bpy.context.scene.collection.objects.link(o)
        o.parent = arm
        permit = PECAS[nome].get(g['nome'])
        grupos_v = {}
        membro = _membros(verts, faces, caixas, local, permit) if permit and len(permit) > 1 else None
        for i, p in enumerate(verts):
            if membro:
                w = {}
                for gr, x in membro[i].items():
                    for k, y in pesos(p, GRUPOS[gr] & set(permit), 0.07).items():
                        w[k] = w.get(k, 0.0) + x * y
            elif permit:
                w = {OSSO[permit[0]]: 1.0}
            elif achada.startswith('mao_'):
                w = pesos_mao(p, achada[-1])
            else:                                   # corpo e meias: cada parte inteira, como no R15
                w = {OSSO[achada]: 1.0}
            tot = sum(w.values())
            for k, x in w.items():
                if x / tot > 0.01:
                    if k not in grupos_v:
                        grupos_v[k] = o.vertex_groups.new(name=k)
                    grupos_v[k].add([i], x / tot, 'REPLACE')
        mod = o.modifiers.new('esq', 'ARMATURE')
        mod.object = arm
        J['malhas'].append(o)

    # a cabeça clássica com o rosto em camadas (7 olhos e 8 bocas), no tamanho da do Studio
    bpy.context.view_layer.update()
    c, t = caixas['cabeca']
    camadas = [estilo.sardas()] if nome == 'nina' else []
    cab = estilo.cabeca(nome + '_cabeca', PELES[nome], camadas, J['pescoco'], tuple(c + origem))
    cab = cab or bpy.data.objects[nome + '_cabeca']
    cab.scale = (t.x / 1.2, t.y / 1.2, t.z / 1.2)
    J['cabeca'] = cab
    return J


MAOS = {   # (curva dos dedos, curva do indicador, polegar); a mão do Studio já nasce meio fechada
    'solta': (0.05, 0.0, 0.0),
    'aberta': (-0.35, -0.35, -0.35),
    'punho': (1.1, 1.1, 0.6),
    'aponta': (1.1, -0.3, 0.5),
    'segura': (0.65, 0.6, 0.4),
}


def dedos(J, f, lado, tipo='solta'):
    curva, ind, pol = MAOS[tipo]
    sx = -1 if lado == 'd' else 1
    for i in range(4):
        c = ind if i == 0 else curva
        for k, fator in (('a', 1.0), ('b', 1.0), ('c', 0.7)):
            o = J[f'dedo_{lado}{i}{k}']
            o.rotation_euler = (0, sx * c * fator, 0)
            o.keyframe_insert('rotation_euler', frame=f)
    for k in ('', 'b'):
        o = J[f'polegar_{lado}{k}']
        o.rotation_euler = (0.25 * pol, -sx * pol * 0.5, 0)
        o.keyframe_insert('rotation_euler', frame=f)


def dobra(J, f, cotovelo_d=0.0, cotovelo_e=0.0, joelho_d=0.0, joelho_e=0.0):
    """Cotovelo para a frente e joelho para trás (radianos, positivos)."""
    for k, a in (('cotovelo_d', -cotovelo_d), ('cotovelo_e', -cotovelo_e), ('joelho_d', joelho_d), ('joelho_e', joelho_e)):
        J[k].rotation_euler = (a, 0, 0)
        J[k].keyframe_insert('rotation_euler', frame=f)
