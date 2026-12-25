"""S15 v2: a criatura nova, o ciclope branco [usuário, 24/12/2026: escolheu "a caveira magra branca", de frente, "Sim"].

Modelo: "Lesser Cyclops Variant Rig", de DM-913 (Sketchfab, CC BY), com a animação "Lurk" dele.
Fica do tamanho de uma montanha, no mar, de frente para a ilha, com a água na cintura; o olho grande acende de noite.
`gigante()` devolve o mesmo que `cena1.gigante()` (raiz, ponto dos olhos, escala) para as câmeras antigas servirem.
"""
import math
import os

import bpy
from mathutils import Matrix, Vector as V

UID = '40d31731af1b46b59addd81ed5750db0'
ARQ = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-cache', 'sketchfab', UID, 'scene.gltf')
FD = V((-1, 0.6, 0)).normalized()            # para onde o rosto olha, no modelo como vem
ALTURA_HUMANA = 1.7                          # a escala `s` que as câmeras antigas esperam (boneco de 1,7 de altura)


def _pontos(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in objs:
        if o.type == 'MESH' and not o.hide_render:
            e = o.evaluated_get(dg)
            me = e.to_mesh()
            pts += [o.matrix_world @ v.co for v in me.vertices]
            e.to_mesh_clear()
    return pts


def gigante(altura, longe):
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=ARQ)
    novos = [o for o in bpy.data.objects if o not in antes]
    for o in novos:
        if o.name.startswith('Icosphere'):
            bpy.data.objects.remove(o)
    novos = [o for o in bpy.data.objects if o not in antes]
    arm = next(o for o in novos if o.type == 'ARMATURE')
    corpo = [o for o in novos if o.type == 'MESH']
    cena = bpy.context.scene
    ad = arm.animation_data
    if ad and ad.action:                                               # o "Lurk" vai para uma faixa NLA, repetido o vídeo todo
        lurk = ad.action
        tr = ad.nla_tracks.new()
        st = tr.strips.new('lurk', 1, lurk)
        st.repeat = 30
        ad.action = None
    raiz = bpy.data.objects.new('gigante', None)
    cena.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            mw = o.matrix_world.copy()
            o.parent = raiz
            o.matrix_world = mw
    bpy.context.view_layer.update()
    pts = _pontos(corpo)
    zmin, zmax = min(p.z for p in pts), max(p.z for p in pts)
    alto = sorted(pts, key=lambda p: -p.z)[:max(50, len(pts) // 25)]
    cab = V([sum(p[i] for p in alto) / len(alto) for i in range(3)])
    h = zmax - zmin
    # o olho: raio de frente, um pouco abaixo do alto da cabeça
    mira = cab + V((-0.05, 0.0, -0.10)) * h
    ok, olho, nor, *_ = cena.ray_cast(bpy.context.evaluated_depsgraph_get(), mira + FD * h, -FD)
    if not ok:
        olho = mira
    pelve = arm.matrix_world @ arm.pose.bones['Pelvis_49'].head
    s = altura / h
    giro = math.atan2(-1, 0) - math.atan2(FD.y, FD.x)                 # o rosto vira para -Y (a ilha)
    R = Matrix.Rotation(giro, 4, 'Z')
    c0 = V((sum(p.x for p in pts) / len(pts), sum(p.y for p in pts) / len(pts), 0))
    raiz.matrix_world = Matrix.Translation(V((0, longe, -(pelve.z - zmin) * s * float(os.environ.get("CIC_AFUNDA", "1.25")) - zmin * s))) @ Matrix.Scale(s, 4) @ R @ Matrix.Translation(-c0)
    bpy.context.view_layer.update()
    # o olho que acende de noite: um vazio preso no osso da cabeça, com o raio do olho
    vazio = bpy.data.objects.new('olhar_ciclope', None)
    cena.collection.objects.link(vazio)
    vazio.parent, vazio.parent_type, vazio.parent_bone = arm, 'BONE', 'Head_30'
    bpy.context.view_layer.update()
    vazio.matrix_world = raiz.matrix_world @ Matrix.Translation(olho - nor.normalized() * 0.012 * h if ok else olho)
    vazio['raio'] = 0.022 * h * s / (altura / ALTURA_HUMANA)        # o brilho usa raio × escala devolvida
    olhos_mundo = raiz.matrix_world @ olho
    return raiz, olhos_mundo + V((0, 0.12 * altura / ALTURA_HUMANA, 0.02 * altura / ALTURA_HUMANA)), altura / ALTURA_HUMANA


def espasmos(arm, de, ate, qps=30, semente=7):
    """Os mesmos tiques e espasmos da criatura antiga [usuário, 24/12/2026: "Mantenha os tiques e espasmos que a gente usou"],
    nos ossos do ciclope (cabeça e pescoço), por cima do "Lurk" (ação própria em modo COMBINE)."""
    import criatura_scp as CR
    ad = arm.animation_data or arm.animation_data_create()
    ad.action_blend_type = 'COMBINE'
    pose = arm.pose.bones
    for velho, novo in (('head_065', 'Head_30'), ('Neck02_064', 'Neck4_32')):
        pb = pose[novo]
        pb.rotation_mode = 'QUATERNION'
        pb.rotation_quaternion = (1, 0, 0, 0)
    class _Ossos(dict):
        pass
    class _Arm:
        pass
    falso = _Arm()
    falso.pose = _Arm()
    falso.pose.bones = {'head_065': pose['Head_30'], 'Neck02_064': pose['Neck4_32']}
    falso.animation_data = ad
    CR.espasmos(falso, de, ate, qps, semente)


def olhar_para(olhares, alvo):
    return None
