"""S20: a mão do gigante velho fecha a porta B [usuário, 26/12/2026: "eu quero que ele feche a porta com a mão dele"; "Pode baixar a rigged hand"].

Modelo: "Rigged hand", de Elena FF (Sketchfab, CC BY-SA 4.0), com a animação dela de abrir e fechar os dedos ("Open/Close").
A mão sai do escuro pelo vão da porta, vai até a maçaneta de dentro (a que fica virada para o vão quando a porta está aberta), fecha os dedos nela e
puxa: a porta bate e a mão acaba atrás dela. Pele pálida de cera como a do rosto; o antebraço some no escuro. Nada atravessa nada.
"""
import math
import os

import bpy
from mathutils import Matrix, Vector as V

UID = 'eae97cc2a742413cb5338ab942b12c1e'
HINGE = V((-1.7, 8.05, 0.0))                        # a dobradiça da porta B (cenarios20.porta: pos (0, 8), giro π, lado −1)
KNOB0 = V((1.292, 8.29, 3.10))                      # a maçaneta de dentro com a porta fechada
COMP = float(os.environ.get('S20_MAO', '2.4'))      # o comprimento da mão (gigante, mas cabendo no vão)
T_SAI, T_PEGA, T_FECHA = 0.80, 1.12, 1.24          # sai do escuro, chega na maçaneta, os dedos fecham


def criar():
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'sketchfab', UID, 'scene.gltf'),
                              guess_original_bind_pose=False)
    novos = [o for o in bpy.data.objects if o not in antes]
    for o in novos:
        if o.name.startswith('Icosphere') or o.type in ('LIGHT', 'CAMERA'):
            o.hide_render = o.hide_viewport = True
    arm = next(o for o in novos if o.type == 'ARMATURE')
    pele = [o for o in novos if o.type == 'MESH' and not o.name.startswith('Icosphere')]
    raiz = bpy.data.objects.new('mao_raiz', None)
    bpy.context.scene.collection.objects.link(raiz)
    raiz.rotation_mode = 'XYZ'
    for o in novos:
        if o.parent is None:
            o.parent = raiz
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in pele:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        pts += [e.matrix_world @ v.co for v in me.vertices]
        e.to_mesh_clear()
    mn = V((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = V((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    s = COMP / (mx.z - mn.z)
    # o pivô da mão fica no meio da palma (um terço de baixo para cima): é ele que vai na maçaneta
    centro = V(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z + (mx.z - mn.z) * 0.55))
    for o in novos:
        if o.parent is raiz:
            o.location = (o.location - centro) * 1.0
    raiz.scale = (s, s, s)
    pulso_local = V(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z)) - centro
    # pele de cera: menos saturada e mais clara, como o rosto
    for o in pele:
        for m in o.data.materials:
            nt = m.node_tree
            bs = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
            if bs and bs.inputs['Base Color'].links:
                lk = bs.inputs['Base Color'].links[0]
                hs = nt.nodes.new('ShaderNodeHueSaturation')
                hs.inputs['Hue'].default_value, hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = 0.5, 0.42, 2.1
                nt.links.new(lk.from_socket, hs.inputs['Color'])
                nt.links.new(hs.outputs['Color'], bs.inputs['Base Color'])
                bs.inputs['Subsurface Weight'].default_value = 0.3
    # os dedos: a animação dela vira uma faixa NLA com o tempo controlado (0 = aberta, 20 = fechada)
    ad = arm.animation_data
    act = ad.action
    ad.action = None
    tr = ad.nla_tracks.new()
    st = tr.strips.new('abre_fecha', 0, act)
    st.use_animated_time = True
    # o antebraço: um cilindro de pele que vai do pulso até o escuro
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.5, depth=1.0)
    braco = bpy.context.object
    braco.name = 'mao_braco'
    m = bpy.data.materials.get('olho_pele_braco') or bpy.data.materials.new('olho_pele_braco')
    m.use_nodes = True
    m['vestido'] = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = (0.62, 0.46, 0.42, 1), 0.5
    b.inputs['Subsurface Weight'].default_value = 0.3
    braco.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    braco.rotation_mode = 'QUATERNION'
    return dict(raiz=raiz, arm=arm, strip=st, pele=pele, braco=braco, pulso=pulso_local, s=s,
                tudo=pele + [braco])


def _porta_angulo(eixo, f):
    """O quanto a porta está girada no quadro f (lido da curva da dobradiça), relativo à porta fechada."""
    import vale
    fc = next(c for c in vale._fcs(eixo.animation_data.action) if c.data_path == 'rotation_euler' and c.array_index == 2)
    return fc.evaluate(f) - eixo['_g0']


def _suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def anima(M, eixo, f0, f1, qps):
    """Quadro a quadro: a mão vai do escuro até a maçaneta, fecha os dedos, e depois gira junto com a porta em volta da dobradiça."""
    raiz, st, braco = M['raiz'], M['strip'], M['braco']
    # o braço desce do alto, pelo lado esquerdo do vão, na frente da testa dele: não atravessa o rosto, a parede de cima nem a porta
    ombro = V((-0.8, 13.5, 9.5))                                           # por cima da cabeça dele, escondido pela parede acima da porta
    # a mão na maçaneta (porta fechada): palma virada para a porta (−Y), dedos para baixo; o modelo tem os dedos em +Z e a palma em ±X
    pal = float(os.environ.get('S20_MAO_PALMA', '1'))
    base = Matrix(((0, -1, 0), (-1, 0, 0), (0, 0, -1))).to_4x4() @ Matrix.Rotation(0 if pal > 0 else math.pi, 4, 'Z')
    inicio = V((-0.9, 11.0, 9.0))                                           # escondida acima do vão até descer
    for f in range(f0, f1 + 1):
        t = (f - 1) / qps
        th = _porta_angulo(eixo, f)
        Rz = Matrix.Rotation(th, 4, 'Z')
        knob = HINGE + (Rz @ (KNOB0 - HINGE).to_4d()).to_3d()
        alvo = knob + (Rz @ V((0.0, 0.45, 0.0)).to_4d()).to_3d()               # a palma encosta na maçaneta pelo lado de dentro
        rot_pega = Rz @ base
        r0 = (Matrix.Rotation(math.radians(-60), 4, 'X') @ base)               # saindo do escuro, os dedos ainda meio para a frente
        if t < T_SAI:
            pos, rot = inicio, r0
        elif t < T_PEGA:
            u = _suave((t - T_SAI) / (T_PEGA - T_SAI))
            pos = inicio.lerp(alvo, u)
            rot = r0.to_quaternion().slerp(rot_pega.to_quaternion(), u).to_matrix().to_4x4()
        else:
            pos, rot = alvo, rot_pega
        raiz.matrix_world = Matrix.Translation(pos) @ rot @ Matrix.Scale(M['s'], 4)
        raiz.keyframe_insert('location', frame=f)
        raiz.keyframe_insert('rotation_euler', frame=f)
        raiz.keyframe_insert('scale', frame=f)
        st.strip_time = 15.0 * _suave((t - T_PEGA + 0.04) / (T_FECHA - T_PEGA + 0.04))
        st.keyframe_insert('strip_time', frame=f)
        # o antebraço: do pulso até o ombro no escuro
        pulso = raiz.matrix_world @ M['pulso']
        d = ombro - pulso
        braco.location = (pulso + ombro) / 2
        braco.rotation_quaternion = V((0, 0, 1)).rotation_difference(d.normalized())
        braco.scale = (0.20 * COMP, 0.20 * COMP, d.length)
        for c in ('location', 'rotation_quaternion', 'scale'):
            braco.keyframe_insert(c, frame=f)
