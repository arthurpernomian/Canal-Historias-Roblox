"""S20: o capitão do cruzeiro no estilo vale da estranheza [usuário, 26/12/2026: "O capitão ta muito parado. Ele tem que se mexer mais para
parecer uma pessoa. Deixe ele com 2,5 metros e eu quero que troque. Coloque um capitão com cara de humano mas no estilo vale da estranheza.
O mesmo que fizemos com o gigante"].

O mesmo modelo e o mesmo tratamento do gigante do S15 (`s15-criatura/vale.py`: "John McStrong", Jungle Jim, CC BY; pele de cera, sorriso
esticado, olhos arregalados, pescoço comprido), vestido de capitão: suéter de tricô azul-marinho, quepe branco de aba preta com emblema dourado.
Ele se mexe o tempo todo como gente (respira, muda o peso de perna, olha em volta, gesticula) e tem os tiques do gigante (trancos de cabeça).
No P31 os antebraços dobram para a frente e as mãos dão o nó da corda no colete do Teteu, de verdade.

`cria(pos, giro, altura)` monta; `mexe(cap, f, t, olhar=None, amarra=0, curva=0)` põe a pose do quadro f.
Teste sozinho: blender -b --python capitao_vale.py -- SAIDA [--res 540]
"""
import math
import os
import random
import sys

import bpy
from mathutils import Euler, Matrix, Quaternion, Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
S15 = os.path.join(AQUI, '..', 's15-criatura')
if S15 not in sys.path:
    sys.path.append(S15)
os.environ.setdefault('VALE_CAMISA', '0.018,0.026,0.075')               # suéter de capitão azul-marinho
import vale  # noqa: E402

M2U = 1 / 0.28
ALTURA = 2.5 * M2U                                                      # 2,5 m [usuário]
E = os.environ.get
BOCA, CABECA_LADO = float(E('CAP_BOCA', '20')), float(E('CAP_CABECA', '18'))      # boca entreaberta e cabeça de lado, como o gigante
_v = lambda k, d: tuple(float(x) for x in E(k, d).split(','))
UP_D, FORE_D = _v('CAP_UP_D', '0,0,0'), _v('CAP_FORE_D', '80,0,0')            # amarrando: braço um pouco à frente, antebraço dobrado para a frente
UP_E, FORE_E = _v('CAP_UP_E', '0,0,0'), _v('CAP_FORE_E', '80,0,0')
CABECA_FIXA = ('CC_Base_Head_038', 'CC_Base_NeckTwist01_036', 'CC_Base_NeckTwist02_037')
PB_GIRO = ('CC_Base_Hip_02', 'CC_Base_Waist_033', 'CC_Base_Spine01_034', 'CC_Base_Spine02_035',
           'CC_Base_NeckTwist01_036', 'CC_Base_Head_038', 'CC_Base_JawRoot_040')


def _m(nome, cor, rug=0.5, metal=0.0, ruido=0.0, esc=60.0):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    b.inputs['Metallic'].default_value = metal
    if ruido:                                                           # trama do tecido / riscos do metal: relevo fino
        nz = nt.nodes.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value, nz.inputs['Detail'].default_value = esc, 8.0
        bp = nt.nodes.new('ShaderNodeBump')
        bp.inputs['Strength'].default_value = ruido
        nt.links.new(nz.outputs['Fac'], bp.inputs['Height'])
        nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    m['vestido'] = True
    return m


def _malha(nome, verts, faces, m, pai, liso=True):
    me = bpy.data.meshes.new(nome)
    me.from_pydata(verts, [], faces)
    me.update()
    if liso:
        for p in me.polygons:
            p.use_smooth = True
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(m)
    o.parent = pai
    o['vestido'] = True
    return o


def _anel(r0, r1, z0, z1, n=48, rx=1.0):
    """Anel de parede (tubo aberto) de raio r0 em z0 a r1 em z1; rx achata em x/y para seguir a cabeça."""
    vs, fs = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        vs += [(r0 * math.cos(a) * rx, r0 * math.sin(a), z0), (r1 * math.cos(a) * rx, r1 * math.sin(a), z1)]
    for i in range(n):
        j = (i + 1) % n
        fs.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
    return vs, fs


def _quepe(arm, centro, raio, rx, frente, nome='quepe'):
    """O quepe de capitão: copa branca larga com o tampo levemente abaulado, faixa preta, aba preta envernizada curvada, cordão dourado
    trançado em cima da aba e o emblema dourado (âncora numa coroa de louros, em relevo). Preso ao osso da cabeça."""
    pai = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(pai)
    pai.parent, pai.parent_type, pai.parent_bone = arm, 'BONE', 'CC_Base_Head_038'
    bpy.context.view_layer.update()
    pai.matrix_world = Matrix.Translation(centro) @ Matrix.Rotation(math.atan2(frente.x, -frente.y), 4, 'Z')
    branco = _m('quepe_lona', (0.92, 0.92, 0.9), 0.62, ruido=0.08, esc=260)
    preto = _m('quepe_faixa', (0.015, 0.015, 0.018), 0.7, ruido=0.12, esc=300)
    verniz = _m('quepe_aba', (0.01, 0.01, 0.012), 0.12)
    ouro = _m('quepe_ouro', (0.85, 0.62, 0.22), 0.28, metal=1.0, ruido=0.05, esc=500)
    r = raio
    # faixa preta (parte que encosta na cabeça)
    vs, fs = _anel(r * 1.02, r * 1.04, 0.0, r * 0.42, rx=rx)
    _malha(nome + '_faixa', vs, fs, preto, pai)
    # copa: sobe abrindo até um tampo mais largo que a cabeça, com borda arredondada
    vs, fs = [], []
    perfil = [(r * 1.04, r * 0.42), (r * 1.16, r * 0.62), (r * 1.32, r * 0.8), (r * 1.36, r * 0.86), (r * 1.3, r * 0.92), (r * 0.9, r * 0.97), (0.0, r * 0.99)]
    n = 48
    for rr, z in perfil:
        for i in range(n):
            a = 2 * math.pi * i / n
            inc = 0.07 * r * math.cos(a + math.pi / 2)                  # a copa fica um tico mais alta na frente (como o quepe de verdade)
            vs.append((rr * math.cos(a) * rx, rr * math.sin(a), z + max(0.0, -inc)))
    for k in range(len(perfil) - 1):
        for i in range(n):
            j = (i + 1) % n
            fs.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
    o = _malha(nome + '_copa', vs, fs, branco, pai)
    o.modifiers.new('sub', 'SUBSURF').levels = 1
    # aba: meia-lua na frente (-y), curvada para baixo, com espessura
    vs, fs = [], []
    m_ = 24
    for k, (rr, dz) in enumerate(((r * 1.03, 0.0), (r * 1.62, -0.16 * r))):
        for i in range(m_ + 1):
            a = math.pi + math.pi * i / m_                              # de 180° a 360°: o lado da frente (-y)
            esp = 0.5 + 0.5 * math.sin(math.pi * i / m_)                # mais funda no meio
            rrr = r * 1.03 + (rr - r * 1.03) * esp
            vs.append((rrr * math.cos(a) * rx, rrr * math.sin(a), dz * esp + 0.02 * r))
    for i in range(m_):
        fs.append((i, i + 1, m_ + 1 + i + 1, m_ + 1 + i))
    o = _malha(nome + '_aba', vs, fs, verniz, pai)
    o.modifiers.new('esp', 'SOLIDIFY').thickness = 0.035 * r
    o.modifiers.new('sub', 'SUBSURF').levels = 1
    # cordão dourado trançado sobre a faixa, de um botão a outro
    for s in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07 * r, segments=12, ring_count=8)
        bt = bpy.context.object
        bt.name, bt.parent = nome + '_botao', pai
        a = math.pi + (0.18 if s < 0 else math.pi - 0.18)
        bt.location = (r * 1.06 * math.cos(a) * rx, r * 1.06 * math.sin(a), r * 0.2)
        bt.data.materials.append(ouro)
        bt['vestido'] = True
    for fio in (0, 1):
        cv = bpy.data.curves.new(nome + '_cordao', 'CURVE')
        cv.dimensions, cv.bevel_depth, cv.bevel_resolution = '3D', 0.022 * r, 3
        sp = cv.splines.new('POLY')
        pts = []
        for i in range(41):
            a = math.pi + 0.18 + (math.pi - 0.36) * i / 40
            tw = 0.03 * r * math.sin(i * 1.4 + fio * math.pi)             # dois fios torcidos um no outro
            pts.append((r * 1.07 * math.cos(a) * rx, r * 1.07 * math.sin(a), r * 0.2 + tw))
        sp.points.add(len(pts) - 1)
        for p, c in zip(sp.points, pts):
            p.co = (*c, 1)
        o = bpy.data.objects.new(nome + '_cordao', cv)
        bpy.context.scene.collection.objects.link(o)
        o.parent = pai
        o.data.materials.append(ouro)
        o['vestido'] = True
    # emblema: coroa de louros (duas fileiras de folhas) e a âncora no meio, na frente da copa
    em = bpy.data.objects.new(nome + '_emblema', None)
    bpy.context.scene.collection.objects.link(em)
    em.parent = pai
    em.location = (0, -r * 1.2, r * 0.62)
    em.rotation_euler = (math.radians(80), 0, 0)
    for s in (-1, 1):
        for i in range(7):
            a = math.radians(200 + 20 * i) if s < 0 else math.radians(-20 - 20 * i)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 * r, segments=10, ring_count=6)
            f = bpy.context.object
            f.name, f.parent = nome + '_louro', em
            f.location = (0.22 * r * math.cos(a), 0.22 * r * math.sin(a) - 0.02 * r, 0)
            f.scale = (1.0, 0.45, 0.35)
            f.rotation_euler = (0, 0, a + s * 0.6)
            f.data.materials.append(ouro)
            f['vestido'] = True
    for nm, loc, esc in (('haste', (0, 0, 0), (0.025, 0.17, 0.03)), ('barra', (0, 0.1, 0), (0.1, 0.022, 0.03))):
        bpy.ops.mesh.primitive_cube_add(size=2)
        c = bpy.context.object
        c.name, c.parent, c.location, c.scale = nome + '_ancora_' + nm, em, tuple(x * r for x in loc), tuple(x * r for x in esc)
        c.modifiers.new('b', 'BEVEL').width = 0.012 * r
        c.data.materials.append(ouro)
        c['vestido'] = True
    bpy.ops.mesh.primitive_torus_add(major_radius=0.11 * r, minor_radius=0.022 * r, major_segments=24, minor_segments=8)
    c = bpy.context.object
    c.name, c.parent = nome + '_ancora_curva', em
    c.location = (0, -0.07 * r, 0)
    c.scale = (1, 0.7, 1)
    c.data.materials.append(ouro)
    c['vestido'] = True
    return pai


def _pontos_mat(objs, prefixo, arm=None):
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in objs:
        if o.type != 'MESH':
            continue
        ids = {i for i, m in enumerate(o.data.materials) if m and m.name.startswith(prefixo)}
        if not ids:
            continue
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        vs = set()
        for p in me.polygons:
            if p.material_index in ids:
                vs.update(p.vertices)
        pts += [o.matrix_world @ me.vertices[i].co for i in vs]
        e.to_mesh_clear()
    return pts


def cria(pos=(0, 0, 0), giro=0.0, altura=ALTURA, nome='capitao'):
    novos, arm = vale.carrega()
    cena = bpy.context.scene
    ad = arm.animation_data                                            # a animação do modelo (em pé, olhando em volta) vira a base de cada quadro
    base = None
    for tr in list(ad.nla_tracks):
        for st in tr.strips:
            if st.name == 'anda':
                base = st.action                                       # (com a boca aberta e a cabeça de lado do gigante já postas)
        ad.nla_tracks.remove(tr)
    ad.action = None
    curvas = {}
    for fc in vale._fcs(base):
        if '"]' not in fc.data_path:
            continue
        osso = fc.data_path.split('"')[1]
        prop = fc.data_path.rsplit('.', 1)[1]
        curvas.setdefault((osso, prop), {})[fc.array_index] = fc
    for b_ in arm.pose.bones:
        b_.rotation_mode = 'QUATERNION'
    raiz = bpy.data.objects.new(nome, None)
    cena.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            mw = o.matrix_world.copy()
            o.parent = raiz
            o.matrix_world = mw
    cena.frame_set(1)
    bpy.context.view_layer.update()
    pts = vale._pontos(novos)
    zmin, zmax = min(p.z for p in pts), max(p.z for p in pts)
    cx = sum(p.x for p in pts) / len(pts)
    cy = sum(p.y for p in pts) / len(pts)
    # o quepe no tamanho da cabeça (medida na pele da cabeça, acima dos olhos)
    pb = arm.pose.bones
    olho = (arm.matrix_world @ pb['CC_Base_R_Eye_045'].head + arm.matrix_world @ pb['CC_Base_L_Eye_046'].head) / 2
    cab = [p for p in _pontos_mat(novos, 'Std_Skin_Head') if p.z > olho.z + 0.02 * (zmax - zmin)]
    topo = max(p.z for p in cab)
    hx = (max(p.x for p in cab) - min(p.x for p in cab)) / 2
    hy = (max(p.y for p in cab) - min(p.y for p in cab)) / 2
    ccx = (max(p.x for p in cab) + min(p.x for p in cab)) / 2
    ccy = (max(p.y for p in cab) + min(p.y for p in cab)) / 2
    r = hy * 0.98
    z_q = topo - 0.62 * r
    _quepe(arm, V((ccx, ccy, z_q)), r, hx / hy, V((0, -1, 0)), nome=nome + '_quepe')
    # escala para 2,5 m (com o quepe) e base no chão em pos, olhando para giro (o modelo olha para -Y)
    s = altura / (topo + 0.45 * r - zmin)
    raiz['_esc'] = s
    raiz['_mira'] = list(-V((cx, cy, zmin)))
    raiz.matrix_world = Matrix.Translation(V(pos)) @ Matrix.Rotation(giro, 4, 'Z') @ Matrix.Scale(s, 4) @ Matrix.Translation(V((-cx, -cy, -zmin)))
    act = bpy.data.actions.new(nome + '_vivo')
    ad.action = act
    alvo = bpy.data.objects.new(nome + '_olhar', None)                  # para onde a cabeça aponta (o rosto é o eixo Z do osso da cabeça)
    cena.collection.objects.link(alvo)
    dt = pb['CC_Base_Head_038'].constraints.new('DAMPED_TRACK')
    dt.target, dt.track_axis, dt.influence = alvo, 'TRACK_Z', 0.0
    raiz['_alt'] = altura
    cena.frame_set(1)
    formas = [o.data.shape_keys.key_blocks for o in novos if o.type == 'MESH' and o.data.shape_keys and 'target_66' in o.data.shape_keys.key_blocks
              and not any(m and m.name == 'Std_Tongue' for m in o.data.materials)]
    return {'raiz': raiz, 'arm': arm, 'curvas': curvas, 'novos': novos, 'rng': random.Random(11), 'tiques': _tiques(11), 'tiques2': _tiques(23), 'formas': formas, 'alvo': alvo, 'dt': dt}


def _tiques(semente, ate=200.0):
    """Os trancos de cabeça do gigante: a cada 0,8 a 2,2 s, um tranco rápido (3 quadros) para um lado e a volta mais lenta."""
    r = random.Random(semente)
    t, ts = 0.5, []
    while t < ate:
        ts.append((t, r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0.6, 1.0)))
        t += r.uniform(0.45, 1.3)                                       # espasmos frequentes [usuário, 26/12/2026: "ele ter espasmos também"]
    return ts


def _tique(ts, t):
    yaw = rol = 0.0
    for t0, a, b, k in ts:
        d = t - t0
        if 0 <= d < 0.6:
            env = (d / 0.1) if d < 0.1 else math.exp(-(d - 0.1) * 7)
            yaw += a * k * env
            rol += b * k * env
    return yaw, rol


def _q(x=0.0, y=0.0, z=0.0):
    return Euler((math.radians(x), math.radians(y), math.radians(z))).to_quaternion()


def mexe(cap, f, t, olhar=None, amarra=0.0, curva=0.0, fala=False, gesto=1.0, vel=0.8):
    """A pose do quadro f (tempo t): a animação do próprio modelo (em laço, vel = velocidade) com, por cima, a respiração, o peso de uma perna
    para a outra, a cabeça que procura o olhar (ponto no mundo) com os tiques do gigante e o braço que gesticula.
    amarra (0 a 1): os antebraços dobram para a frente e as mãos trabalham na altura da cintura (amarrando a corda); curva = quanto ele se
    curva para a frente. fala = a boca abre e fecha."""
    arm, raiz = cap['arm'], cap['raiz']
    pb = arm.pose.bones
    fb = 1.0 + (t * 30.0 * vel) % 520.0
    resp = math.sin(t * 2 * math.pi / 3.4)
    peso = math.sin(t * 2 * math.pi / 7.0)
    yaw_t, rol_t = _tique(cap['tiques'], t)
    yaw_o = pit_o = 0.0
    if olhar is not None:
        inv = raiz.matrix_world.inverted()
        d = inv @ V(olhar) - inv @ (arm.matrix_world @ pb['CC_Base_Head_038'].head)
        yaw_o = max(-50.0, min(50.0, math.degrees(math.atan2(-d.x, -d.y))))
        pit_o = max(-35.0, min(20.0, math.degrees(math.atan2(d.z, math.hypot(d.x, d.y)))))
    yaw = yaw_o + 6 * math.sin(t * 0.7) + 24 * yaw_t
    pit = pit_o + 3 * math.sin(t * 1.1) - 8 * curva - 4 * amarra + 8 * abs(rol_t)
    rol = 3 * math.sin(t * 0.9) + 22 * rol_t
    om_t, br_t = _tique(cap['tiques2'], t)                             # o ombro que pula e o braço que treme, em outros tempos
    g_ = gesto * (max(0.0, math.sin(t * 2 * math.pi / 5.0 - 1.0)) ** 2) * (1 - amarra)
    mao = math.sin(t * 9.0)                                            # as mãos dando o nó
    delta = {
        'CC_Base_Waist_033': _q(4 * curva, 0, 2.0 * peso),
        'CC_Base_Spine01_034': _q(1.3 * resp + 12 * curva + 5 * amarra + 4 * abs(om_t), 0.2 * yaw, -1.0 * peso),
        'CC_Base_Spine02_035': _q(1.6 * resp + 10 * curva + 5 * amarra, 0.15 * yaw, 3 * om_t),
        'CC_Base_R_Clavicle_077': _q(0, 0, 14 * max(0.0, om_t)),
        'CC_Base_L_Clavicle_049': _q(0, 0, -14 * max(0.0, -om_t)),
        'CC_Base_NeckTwist01_036': _q(0, 0, 0.3 * rol),
        'CC_Base_Head_038': _q(0, 0, 0.7 * rol),
        'CC_Base_JawRoot_040': _q(0, 0, 10 * max(0.0, math.sin(t * 13)) * (1 if fala else 0)),
        'CC_Base_R_Upperarm_078': _q(*(v * (g_ + amarra) for v in UP_D)),
        'CC_Base_R_Forearm_079': _q(*(v * (g_ + amarra) for v in FORE_D)) @ _q(6 * amarra * mao, 0, 0),
        'CC_Base_L_Upperarm_050': _q(*(v * amarra for v in UP_E)) @ _q(2 * resp, 0, 0),
        'CC_Base_L_Forearm_051': _q(*(v * amarra for v in FORE_E)) @ _q(-6 * amarra * mao, 0, 0),
        'CC_Base_R_Hand_083': _q(18 * br_t, 0, 12 * math.sin(t * 2.1) + 15 * amarra * mao),
        'CC_Base_L_Hand_055': _q(0, 0, 10 * math.sin(t * 1.7 + 2) - 15 * amarra * mao),
    }
    for (osso, prop), fcs in cap['curvas'].items():
        if osso not in pb:
            continue
        b = pb[osso]
        if prop == 'rotation_quaternion' and len(fcs) == 4:
            q = Quaternion([fcs[i].evaluate(1.0 if osso in CABECA_FIXA else fb) for i in range(4)])   # a cabeça: só o olhar e os tiques mandam
            if osso in delta:
                q = q @ delta[osso]
            b.rotation_quaternion = q
            b.keyframe_insert('rotation_quaternion', frame=f)
        elif prop == 'location' and len(fcs) == 3:
            b.location = [fcs[i].evaluate(fb) for i in range(3)]
            b.keyframe_insert('location', frame=f)
    olho_t, boca_t = abs(yaw_t), abs(om_t)                              # o olho que pisca/aperta e o canto da boca que repuxa no tranco
    for kb in cap['formas']:
        for nome_k, v in (('target_20', vale.FORMAS['target_20'] - 1.2 * olho_t), ('target_66', vale.FORMAS['target_66'] + 0.9 * boca_t),
                          ('target_21', vale.FORMAS['target_21'] + 0.6 * olho_t * (0.5 + 0.5 * math.sin(t * 40)))):
            if nome_k in kb:
                kb[nome_k].value = v
                kb[nome_k].keyframe_insert('value', frame=f)
    # o olhar: a cabeça aponta para o alvo; os tiques empurram o alvo para o lado e para cima num tranco (a cabeça dá o tranco junto)
    dt, alvo = cap['dt'], cap['alvo']
    if olhar is not None:
        cab = arm.matrix_world @ pb['CC_Base_Head_038'].head
        ida = V(olhar) - cab
        dist = max(1.0, ida.length)
        lado = ida.cross(V((0, 0, 1)))
        lado = lado / lado.length if lado.length > 1e-6 else V((1, 0, 0))
        alvo.location = V(olhar) + lado * dist * (0.45 * yaw_t + 0.05 * math.sin(t * 0.7)) + V((0, 0, dist * 0.25 * abs(rol_t)))
        dt.influence = 0.9
    else:
        dt.influence = 0.0
    alvo.keyframe_insert('location', frame=f)
    dt.keyframe_insert('influence', frame=f)
    for osso, q in delta.items():                                      # ossos sem curva na animação: só o nosso giro
        if (osso, 'rotation_quaternion') not in cap['curvas']:
            pb[osso].rotation_quaternion = q
            pb[osso].keyframe_insert('rotation_quaternion', frame=f)


def poe(cap, pos, giro, f):
    raiz = cap['raiz']
    s = raiz['_esc']
    m0 = V(raiz['_mira'])
    raiz.matrix_world = Matrix.Translation(V(pos)) @ Matrix.Rotation(giro, 4, 'Z') @ Matrix.Scale(s, 4) @ Matrix.Translation(m0)
    raiz.keyframe_insert('location', frame=f)
    raiz.keyframe_insert('rotation_euler', frame=f)
    raiz.keyframe_insert('scale', frame=f)


def _estudio(saida, rx):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in {e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items} else 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x, sc.render.resolution_y = rx, rx * 16 // 9
    sc.view_settings.view_transform = 'AgX'
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.55, 0.75, 0.95, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 0.6
    cap = cria((0, 0, 0), 0.0)
    h = ALTURA
    alvo = V((0.0, -6.0, 3.0))
    poses = [('frente', 1, 0.0, 0.0), ('gesto', 75, 0.0, 0.0), ('amarra', 30, 1.0, 0.5)]
    for nm, l, d, en in (('k', V((-0.7, -1, 0.6)), 'SUN', 4.0), ('r', V((0.8, 0.6, 0.5)), 'SUN', 1.5)):
        li = bpy.data.lights.new(nm, d)
        li.energy = en
        o = bpy.data.objects.new(nm, li)
        sc.collection.objects.link(o)
        o.rotation_euler = (-l).to_track_quat('-Z', 'Y').to_euler()
    bpy.ops.mesh.primitive_plane_add(size=60)
    cd = bpy.data.cameras.new('c')
    cam = bpy.data.objects.new('c', cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    for i, (nm, f, am, curva) in enumerate(poses):
        mexe(cap, f, f / 30, olhar=alvo, amarra=am, curva=curva, fala=(nm == 'gesto'))
    for i, (nm, f, am, curva) in enumerate(poses):
        sc.frame_set(f)
        for j, (loc, mira, lens) in enumerate((((0.4, -h * 1.35, h * 0.55), (0, 0, h * 0.5), 35), ((1.2, -h * 0.55, h * 0.93), (0, 0, h * 0.88), 50))):
            cd.lens = lens
            cam.location = loc
            cam.rotation_euler = (V(mira) - V(loc)).to_track_quat('-Z', 'Y').to_euler()
            sc.render.filepath = os.path.join(saida, E('CAP_TAG', '') + f'cap_{nm}_{j}.png')
            bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    rx = int(a[a.index('--res') + 1]) if '--res' in a else 540
    _estudio(os.path.abspath(a[0]), rx)
