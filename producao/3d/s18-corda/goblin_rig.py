"""Esqueleto do goblin do S18 (25/12/2026 [usuário]: "Sim, pode montar o esqueleto").
O modelo vem sem ossos, de braços abertos para baixo (pose em A), rosto para -Y, corcunda (cabeça à frente).
Os pontos dos ossos saíram das medidas da malha (fatias em x e z do Body). Pesos automáticos do Blender;
dentes presos ao osso da cabeça.

Uso (foto de teste): blender -b --python goblin_rig.py -- SAIDA_PASTA [--res 540]
monta() devolve (objetos, armadura).
"""
import math
import os
import sys

import bpy
from mathutils import Vector as V

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import goblin  # noqa: E402

# (nome, cabeça, cauda, pai); lado esquerdo do goblin = +x, espelhado para .R
CENTRO = (
    ('quadril', (0, 0.0, 0.86), (0, 0.01, 1.05), None),
    ('coluna', (0, 0.01, 1.05), (0, 0.03, 1.30), 'quadril'),
    ('peito', (0, 0.03, 1.30), (0, 0.0, 1.60), 'coluna'),
    ('pescoco', (0, 0.0, 1.60), (0, -0.10, 1.74), 'peito'),
    ('cabeca', (0, -0.10, 1.74), (0, -0.16, 2.06), 'pescoco'),
    ('queixo', (0, -0.12, 1.80), (0, -0.31, 1.76), 'cabeca'),
)
LADO = (
    ('ombro', (0.06, 0.02, 1.57), (0.22, 0.03, 1.61), 'peito'),
    ('braco', (0.22, 0.03, 1.61), (0.52, 0.08, 1.48), 'ombro'),
    ('antebraco', (0.52, 0.08, 1.48), (0.74, 0.06, 1.31), 'braco'),
    ('mao', (0.74, 0.06, 1.31), (0.95, 0.05, 1.08), 'antebraco'),
    ('coxa', (0.13, -0.01, 0.88), (0.14, -0.05, 0.47), 'quadril'),
    ('canela', (0.14, -0.05, 0.47), (0.14, -0.01, 0.10), 'coxa'),
    ('pe', (0.14, -0.01, 0.10), (0.14, -0.30, 0.02), 'canela'),
)


def _ossos():
    for n, c, t, p in CENTRO:
        yield n, c, t, p
    for s, sx in (('L', 1), ('R', -1)):
        for n, c, t, p in LADO:
            yield (f'{n}.{s}', (c[0] * sx, c[1], c[2]), (t[0] * sx, t[1], t[2]),
                   p if p in ('peito', 'quadril') else f'{p}.{s}')


def monta():
    novos, _ = goblin.carrega()
    sc = bpy.context.scene
    ad = bpy.data.armatures.new('gob_osso')
    arm = bpy.data.objects.new('gob_esqueleto', ad)
    sc.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    for n, c, t, p in _ossos():
        e = ad.edit_bones.new(n)
        e.head, e.tail = V(c), V(t)
        if p:
            e.parent = ad.edit_bones[p]
            e.use_connect = (V(c) - ad.edit_bones[p].tail).length < 1e-4
    bpy.ops.object.mode_set(mode='OBJECT')
    malhas = [o for o in novos if o.type == 'MESH']
    # as malhas vêm penduradas em vazios do glTF: solta guardando a posição
    for o in malhas:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
    bpy.ops.object.select_all(action='DESELECT')
    for o in malhas:
        bpy.context.view_layer.objects.active = o
        o.select_set(True)
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        o.select_set(False)
    for o in [o for o in novos if o.type == 'EMPTY']:
        bpy.data.objects.remove(o, do_unlink=True)
    import bmesh
    for o in malhas:   # as costuras que as faixas e a armadura escondiam (ombro, cintura): solda os pontos repetidos
        bm = bmesh.new(); bm.from_mesh(o.data)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0015)
        bm.to_mesh(o.data); bm.free()
    corpo = next(o for o in malhas if o.name.startswith('Body'))
    bm = bmesh.new(); bm.from_mesh(corpo.data)
    # as marcas na lateral da cintura, onde ficava o pano: alisa só ali, aos poucos
    cint = [v for v in bm.verts if 1.06 < v.co.z < 1.32 and 0.08 < abs(v.co.x) < 0.32]
    for _ in range(12):
        bmesh.ops.smooth_vert(bm, verts=cint, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.to_mesh(corpo.data); bm.free()
    corpo.data.update()
    dentes = [o for o in malhas if o.name.startswith('Teeth')]
    resto = [o for o in malhas if o not in dentes]
    bpy.ops.object.select_all(action='DESELECT')
    for o in resto:
        o.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    # dentes: cada dente inteiro num osso; os de cima (meio acima de z 1,85) na cabeça, os de baixo no queixo, para a boca abrir
    for o in dentes:
        bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
        cima, baixo, vis = [], [], set()
        for v in bm.verts:
            if v.index in vis:
                continue
            pilha, grupo = [v], []
            vis.add(v.index)
            while pilha:
                a = pilha.pop(); grupo.append(a.index)
                for e in a.link_edges:
                    b2 = e.other_vert(a)
                    if b2.index not in vis:
                        vis.add(b2.index); pilha.append(b2)
            zc = sum(bm.verts[i].co.z for i in grupo) / len(grupo)
            (cima if zc > 1.85 else baixo).extend(grupo)
        bm.free()
        o.vertex_groups.new(name='cabeca').add(cima, 1.0, 'REPLACE')
        o.vertex_groups.new(name='queixo').add(baixo, 1.0, 'REPLACE')
        o.parent = arm
        md = o.modifiers.new('esqueleto', 'ARMATURE')
        md.object = arm
    vazios = [o.name for o in resto if not o.vertex_groups]
    print('RIG ok; sem pesos:', vazios, flush=True)
    return [arm] + malhas, arm


def _gira_braco(arm, s, graus):
    from mathutils import Quaternion as Q
    pb = arm.pose.bones[f'braco.{s}']
    pb.rotation_mode = 'QUATERNION'
    b = arm.data.bones[f'braco.{s}']
    eixo = (b.matrix_local.inverted().to_3x3() @ V((0, 1, 0))).normalized()
    pb.rotation_quaternion = Q(eixo, math.radians(graus * (1 if s == 'L' else -1)))


def pose_parado(arm):
    """Os monstros parados no campo: braços caídos e compridos, cabeça um pouco de lado, boca entreaberta no sorriso de dentes."""
    pb = arm.pose.bones
    for o in pb:
        o.rotation_mode = 'XYZ'
    for s in ('L', 'R'):
        _gira_braco(arm, s, 55)
        pb[f'antebraco.{s}'].rotation_euler.x = math.radians(10)
    pb['peito'].rotation_euler.x = math.radians(8)
    pb['cabeca'].rotation_euler.y = math.radians(12)
    pb['queixo'].rotation_euler.x = math.radians(8)


def pose_teste(arm):
    """Braços descidos junto ao corpo, cabeça de lado, um joelho dobrado: mostra se a malha dobra bem."""
    pb = arm.pose.bones
    for o in pb:
        o.rotation_mode = 'XYZ'
    # o braço gira em torno do eixo da frente (Y do mundo): no espaço do osso usamos o rolar até achar o certo na foto
    for s, sx in (('L', 1), ('R', -1)):
        pb[f'braco.{s}'].rotation_mode = 'QUATERNION'
        b = arm.data.bones[f'braco.{s}']
        eixo = (b.matrix_local.inverted().to_3x3() @ V((0, 1, 0))).normalized()
        from mathutils import Quaternion as Q
        pb[f'braco.{s}'].rotation_quaternion = Q(eixo, math.radians(50 * sx))
        pb[f'antebraco.{s}'].rotation_euler.x = math.radians(25)
    pb['cabeca'].rotation_euler.y = math.radians(22)
    pb['queixo'].rotation_euler.x = math.radians(float(os.environ.get('GOB_QUEIXO', '22')))
    pb['coxa.L'].rotation_euler.x = math.radians(-25)
    pb['canela.L'].rotation_euler.x = math.radians(40)


def _foto(saida, rx, pose):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples = 'GPU', 64
    sc.render.resolution_x, sc.render.resolution_y = rx, rx * 16 // 9
    sc.view_settings.view_transform = 'AgX'
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.03, 0.035, 0.045, 1)
    objs, arm = monta()
    if pose:
        pose_teste(arm)
    h, centro = 2.08, V((0, -0.05, 1.04))
    for nm, d, en in (('k', V((-0.7, -1, 0.6)), 900), ('r', V((0.8, 0.6, 0.7)), 700), ('f', V((0.4, -1, -0.1)), 250)):
        l = bpy.data.lights.new(nm, 'AREA')
        l.energy, l.size = en * h * h / 30, h * 0.6
        o = bpy.data.objects.new(nm, l)
        sc.collection.objects.link(o)
        o.location = centro + d * h * 1.3
        o.rotation_euler = (centro - o.location).to_track_quat('-Z', 'Y').to_euler()
    cd = bpy.data.cameras.new('c')
    cam = bpy.data.objects.new('c', cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cd.lens = 50
    cab = V((0, -0.15, 1.88))
    vistas = ((centro + V((0.15, -1, 0.05)) * h * 1.9, centro), (centro + V((-0.8, -0.8, 0.1)) * h * 1.6, centro),
              (cab + V((0.15, -1, 0.0)) * h * 0.42, cab), (V((0.9, -0.6, 1.2)), V((0, 0, 1.15))))
    for i, (loc, mira) in enumerate(vistas):
        cam.location = loc
        cam.rotation_euler = (mira - loc).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(saida, f'rig{"p" if pose else "n"}{i}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    rx = int(a[a.index('--res') + 1]) if '--res' in a else 540
    _foto(os.path.abspath(a[0]), rx, '--sem-pose' not in a)
