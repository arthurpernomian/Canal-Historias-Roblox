"""S15 v2: o gigante do mar no estilo vale da estranheza [usuário, 24/12/2026: "Use esse outro modelo aqui. Deixe ele no estilo Vale da estranhezas"].

Modelo: "John McStrong", de Jungle Jim (Sketchfab, CC BY), com a animação dele.
Vale da estranheza = quase humano, mas errado: pele pálida de cera, olhos arregalados com íris clara e parada,
sorriso fechado largo demais, pescoço e braços compridos demais. Tudo no próprio modelo (formas dele, ossos e texturas), nada colado.

`gigante(altura, longe)` devolve o mesmo que `cena1.gigante()`; `espasmos` repete os tiques da criatura antiga nos ossos dele.
Teste sozinho: blender -b --python vale.py -- SAIDA [--res 1080x1920]
"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector as V

import criatura_scp as _CR
_ESPASMOS_ORIGINAL = _CR.espasmos                                    # guardado antes de cena1 trocar CR.espasmos por este módulo

UID = '03274bbaf8f1463bad686b95dd487e29'
ARQ = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-cache', 'sketchfab', UID, 'scene.gltf')
ALTURA_HUMANA = 1.7
ENV = os.environ.get
# formas do rosto (shape keys do modelo, achadas pelo movimento de cada uma, 24/12/2026)
# sorriso esticado de boca aberta e olhar estranho [usuário, 24/12/2026: "Tem que ser um sorriso e olhar estranhos"]
FORMAS = {
    'target_66': 1.9, 'target_67': 1.9,        # cantos da boca puxados para cima e para fora (cada lado)
    'target_68': 1.1, 'target_69': 1.1,        # o sorriso sobe mais nas bochechas
    'target_20': 1.7, 'target_21': 1.15,       # olhos arregalados, um mais que o outro (assimetria estranha)
}
if ENV('VALE_FORMAS'):
    FORMAS.update({k: float(v) for k, v in (p.split('=') for p in ENV('VALE_FORMAS').split(','))})


def _formas(objs):
    for o in objs:
        sk = o.data.shape_keys if o.type == 'MESH' else None
        if not sk or any(m and m.name == 'Std_Tongue' for m in o.data.materials):   # a língua sai pela boca com essas formas
            continue
        for n, v in FORMAS.items():
            if n in sk.key_blocks:
                kb = sk.key_blocks[n]
                kb.slider_max = max(kb.slider_max, 3.0)
                kb.value = v


def _hsv(mat, sat, val, hue=0.5):
    """Põe um Hue/Saturation entre a textura de cor e o Base Color."""
    if not mat or not mat.use_nodes:
        return
    nt = mat.node_tree
    bs = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not bs or not bs.inputs['Base Color'].links:
        return
    lk = bs.inputs['Base Color'].links[0]
    hs = nt.nodes.new('ShaderNodeHueSaturation')
    hs.inputs['Hue'].default_value, hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = hue, sat, val
    nt.links.new(lk.from_socket, hs.inputs['Color'])
    nt.links.new(hs.outputs['Color'], bs.inputs['Base Color'])
    return bs


def _camisa(m):
    """Tira a estampa natalina e deixa o tricô liso, cinza-areia; o relevo do tricô (normal map do modelo) continua."""
    nt = m.node_tree
    bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    for lk in list(bs.inputs['Base Color'].links):
        nt.links.remove(lk)
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value, nz.inputs['Detail'].default_value = 180.0, 6.0
    cr = nt.nodes.new('ShaderNodeValToRGB')
    c = tuple(float(x) for x in ENV('VALE_CAMISA', '0.13,0.12,0.105').split(','))
    cr.color_ramp.elements[0].color = (c[0] * 0.82, c[1] * 0.82, c[2] * 0.82, 1)
    cr.color_ramp.elements[1].color = (c[0] * 1.08, c[1] * 1.08, c[2] * 1.08, 1)
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac'])
    nt.links.new(cr.outputs['Color'], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = 0.85
    bs.inputs['Sheen Weight'].default_value = 0.4


def _pele(objs):
    feitos = set()
    for o in objs:
        if o.type != 'MESH':
            continue
        for m in o.data.materials:
            if not m or m.name in feitos:
                continue
            feitos.add(m.name)
            n = m.name
            if n.startswith('Std_Skin') or n == 'Std_Nails':
                bs = _hsv(m, float(ENV('VALE_SAT', '0.45')), float(ENV('VALE_VAL', '1.12')), 0.49)   # pálida, um pouco fria
                if bs:
                    bs.inputs['Roughness'].default_value = 0.32                                       # brilho de cera
                    bs.inputs['Subsurface Weight'].default_value = 0.25
            elif n.startswith('FABRIC_'):                                                            # camisa neutra [usuário, 24/12/2026]
                _camisa(m)
            elif n == 'Irises':                                                                       # íris cinza-clara, quase da cor do branco
                bs = _hsv(m, 0.08, 7.0, 0.55)
                if bs:
                    bs.inputs['Roughness'].default_value = 0.2                                                                    # íris quase branca, parada
            elif n == 'Sclera':
                _hsv(m, 0.6, 1.05)


def _ossos(arm):
    pb = arm.pose.bones
    k_pesc = float(ENV('VALE_PESCOCO', '1.35'))
    k_braco = float(ENV('VALE_BRACO', '1.12'))
    for n in ('CC_Base_NeckTwist01_036', 'CC_Base_NeckTwist02_037'):
        pb[n].scale = (1.0, k_pesc, 1.0)
    for lado in ('L', 'R'):
        for n in (f'CC_Base_{lado}_Upperarm', f'CC_Base_{lado}_Forearm'):
            b = next(b for b in pb if b.name.startswith(n + '_'))
            b.scale = (1.0, k_braco, 1.0)
    for n in ('CC_Base_R_Eye_045', 'CC_Base_L_Eye_046'):
        pb[n].scale = (1.08,) * 3                                                                     # olhos um tico grandes demais


def _fcs(act):
    if hasattr(act, 'layers'):
        return act.layers[0].strips[0].channelbags[0].fcurves if act.layers else []
    return act.fcurves


def _gira_na_animacao(act, osso, eixo, graus):
    """Multiplica o giro do osso em todas as chaves da animação (a pose base vira boca aberta / cabeça de lado)."""
    from mathutils import Quaternion
    if not graus:
        return
    fc = {f.array_index: f for f in _fcs(act) if f.data_path == f'pose.bones["{osso}"].rotation_quaternion'}
    if len(fc) < 4:
        return
    d = Quaternion({'x': (1, 0, 0), 'y': (0, 1, 0), 'z': (0, 0, 1)}[eixo], math.radians(graus))
    for i in range(len(fc[0].keyframe_points)):
        q = Quaternion([fc[k].keyframe_points[i].co[1] for k in range(4)]) @ d
        for k in range(4):
            fc[k].keyframe_points[i].co[1] = q[k]
            fc[k].keyframe_points[i].handle_left[1] = q[k]
            fc[k].keyframe_points[i].handle_right[1] = q[k]
    for f in fc.values():
        f.update()


def carrega():
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=ARQ)
    for o in [o for o in bpy.data.objects if o not in antes and o.name.startswith('Icosphere')]:
        bpy.data.objects.remove(o)
    novos = [o for o in bpy.data.objects if o not in antes]
    arm = next(o for o in novos if o.type == 'ARMATURE')
    ad = arm.animation_data
    if ad and ad.action:                                               # a animação dele vai para uma faixa NLA, em laço
        jx = ENV('VALE_QUEIXO', 'z,20').split(',')
        cx_ = ENV('VALE_CABECA', 'z,24').split(',')
        _gira_na_animacao(ad.action, 'CC_Base_JawRoot_040', jx[0], float(jx[1]))
        _gira_na_animacao(ad.action, 'CC_Base_Head_038', cx_[0], float(cx_[1]))
        for f in list(_fcs(ad.action)):                                # sem andar para fora do lugar: raiz e quadril parados no 1º valor
            if f.data_path.endswith('.location') and any(n in f.data_path for n in ('_rootJoint', 'BoneRoot', 'Hip_02')):
                v0 = f.keyframe_points[0].co[1]
                for k in f.keyframe_points:
                    k.co[1] = k.handle_left[1] = k.handle_right[1] = v0
                f.update()
        tr = ad.nla_tracks.new()
        st = tr.strips.new('anda', 1, ad.action)
        if ENV('VALE_ANIMA', '0') != '1':                              # parado na pose do 1º quadro, como a antiga: ele olha para a câmera
            st.action_frame_start, st.action_frame_end = 1, 2         # (a animação dele vira o corpo e a cabeça para longe)
            st.extrapolation = 'HOLD'
        else:
            st.repeat = 30
        ad.action = None
    for o in novos:                                                    # a animação do glTF prende as formas do rosto: solta
        if o.type == 'MESH' and o.data.shape_keys and o.data.shape_keys.animation_data:
            o.data.shape_keys.animation_data_clear()
    _formas(novos)
    _pele(novos)
    _ossos(arm)
    bpy.context.view_layer.update()
    return novos, arm


def _pontos(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in objs:
        if o.type == 'MESH' and not o.hide_render:
            e = o.evaluated_get(dg)
            me = e.to_mesh()
            pts += [o.matrix_world @ v.co for v in list(me.vertices)[::3]]
            e.to_mesh_clear()
    return pts


def gigante(altura, longe):
    novos, arm = carrega()
    cena = bpy.context.scene
    raiz = bpy.data.objects.new('gigante', None)
    cena.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            mw = o.matrix_world.copy()
            o.parent = raiz
            o.matrix_world = mw
    bpy.context.view_layer.update()
    pts = _pontos(novos)
    zmin, zmax = min(p.z for p in pts), max(p.z for p in pts)
    h = zmax - zmin
    s = altura / h
    pb = arm.pose.bones
    quadril = (arm.matrix_world @ pb['CC_Base_Hip_02'].head).z
    olhos = (arm.matrix_world @ pb['CC_Base_R_Eye_045'].head + arm.matrix_world @ pb['CC_Base_L_Eye_046'].head) / 2
    cx = sum(p.x for p in pts) / len(pts)
    cy = sum(p.y for p in pts) / len(pts)
    # o modelo olha para -Y como vem: já de frente para a ilha
    raiz.matrix_world = Matrix.Translation(V((0, longe, -(quadril - zmin) * s * float(ENV('VALE_AFUNDA', '1.0')) - zmin * s))) @ Matrix.Scale(s, 4) @ Matrix.Translation(V((-cx, -cy, 0)))
    bpy.context.view_layer.update()
    for lado, osso in (('d', 'CC_Base_R_Eye_045'), ('e', 'CC_Base_L_Eye_046')):   # os olhos que acendem de noite
        v = bpy.data.objects.new('olhar_' + lado, None)
        cena.collection.objects.link(v)
        v.parent, v.parent_type, v.parent_bone = arm, 'BONE', osso
        bpy.context.view_layer.update()
        v.matrix_world = Matrix.Translation(arm.matrix_world @ pb[osso].head)
        v['raio'] = 0.0085 * h * s / (altura / ALTURA_HUMANA)
    om = raiz.matrix_world @ olhos
    k = altura / ALTURA_HUMANA
    return raiz, om + V((0, 0.12 * k, 0.02 * k)), k


def espasmos(arm, de, ate, qps=30, semente=7):
    """Os mesmos tiques e espasmos da criatura antiga [usuário, 24/12/2026: "Mantenha os tiques e espasmos que a gente usou"]:
    feitos num boneco de mentira (os mesmos sorteios e tempos de criatura_scp.espasmos) e postos numa faixa NLA em COMBINE,
    por cima da animação dele (que guarda a boca aberta e a cabeça de lado)."""
    import criatura_scp as CR
    from mathutils import Quaternion

    class _PB:
        def __init__(self, nome):
            self.nome, self.rotation_mode, self.rotation_quaternion, self.chaves = nome, 'QUATERNION', Quaternion(), []

        def keyframe_insert(self, prop, frame):
            self.chaves.append((frame, self.rotation_quaternion.copy()))

    class _F:
        pass
    falso = _F()
    falso.pose = _F()
    ossos = {'head_065': _PB('CC_Base_Head_038'), 'Neck02_064': _PB('CC_Base_NeckTwist02_037')}
    falso.pose.bones = ossos
    act0 = bpy.data.actions.new('_vazia')
    falso.animation_data = _F()
    falso.animation_data.action = act0
    try:
        _ESPASMOS_ORIGINAL(falso, de, ate, qps, semente)
    except AttributeError:
        pass                                                           # a parte final (curvas) é feita aqui embaixo
    act = bpy.data.actions.new('espasmos_vale')
    ad = arm.animation_data or arm.animation_data_create()
    ad.action = act
    for pbf in ossos.values():
        pb = arm.pose.bones[pbf.nome]
        pb.rotation_mode = 'QUATERNION'
        for f, q in pbf.chaves:
            pb.rotation_quaternion = q
            pb.keyframe_insert('rotation_quaternion', frame=f)
    ad.action = None
    tr = ad.nla_tracks.new()
    st = tr.strips.new('espasmos', 1, act)
    st.blend_type = 'COMBINE'
    st.extrapolation = 'HOLD_FORWARD'
    for f in _fcs(act):
        for k in f.keyframe_points:
            k.interpolation = 'BEZIER'
            k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'


def olhar_para(olhares, alvo):
    return None


def _estudio(saida, rx):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples = 'GPU', 96
    sc.render.resolution_x, sc.render.resolution_y = rx, rx * 16 // 9
    sc.view_settings.view_transform = 'AgX'
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.14, 0.18, 0.22, 1)
    novos, arm = carrega()
    sc.frame_set(1)
    pts = _pontos(novos)
    mn = V([min(p[i] for p in pts) for i in range(3)])
    mx = V([max(p[i] for p in pts) for i in range(3)])
    h = mx.z - mn.z
    pb = arm.pose.bones
    ol = (arm.matrix_world @ pb['CC_Base_R_Eye_045'].head + arm.matrix_world @ pb['CC_Base_L_Eye_046'].head) / 2
    for nm, d, en in (('k', V((-0.7, -1, 0.6)), 900), ('r', V((0.8, 0.5, 0.6)), 400)):
        l = bpy.data.lights.new(nm, 'AREA')
        l.energy, l.size = en * h * h / 9, h
        o = bpy.data.objects.new(nm, l)
        sc.collection.objects.link(o)
        o.location = ol + d * h * 1.3
        o.rotation_euler = (ol - o.location).to_track_quat('-Z', 'Y').to_euler()
    cd = bpy.data.cameras.new('c')
    cam = bpy.data.objects.new('c', cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cd.lens = 50
    centro = (mn + mx) / 2
    for i, (loc, mira) in enumerate(((ol + V((0.05, -1, 0.02)) * h * 0.22, ol - V((0, 0, 0.02)) * h),
                                     (centro + V((0.2, -1, 0.05)) * h * 1.9, centro),
                                     (ol + V((0.7, -1, 0.05)) * h * 0.3, ol - V((0, 0, 0.03)) * h))):
        cam.location = loc
        cam.rotation_euler = (mira - loc).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(saida, f'vale{i}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    rx = int(a[a.index('--res') + 1].split('x')[0]) if '--res' in a else 540
    _estudio(os.path.abspath(a[0]), rx)
