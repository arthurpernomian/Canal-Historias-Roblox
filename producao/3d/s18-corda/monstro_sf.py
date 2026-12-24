"""O monstro do S18, versão nossa (24/12/2026): "Realistic creepy skinny monster" de DiploDog (https://sketchfab.com/filt7013, CC BY 4.0),
fora do git (`kromo3d-cache/sketchfab/6e9d592c005c444f84f43ec10497aed2`). Bate com a ficha: careca, branco, magrelo, sorriso fechado comprido
demais. Não é personagem com dono (o corpo do SCP-096 foi largado: "a regra do projeto proíbe copiar personagem que tem dono").
Mudanças: sem vermelho (o canal não mostra sangue; vira pele pálida, como no S15), de frente para -y, uns 4 m (14 unidades), braços mais
compridos se houver esqueleto.

Uso: blender -b --python monstro_sf.py -- SAIDA_PASTA [--res 1080x1920] [--amostras 64]
criar() devolve (raiz, vértices no mundo).
"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', 's15-criatura')]
import criatura_scp as C  # noqa: E402

MODELO = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'sketchfab', '6e9d592c005c444f84f43ec10497aed2', 'scene.gltf')
ALTURA = float(os.environ.get('S18_ALTURA', '2.4'))


def _sem_vermelho(m):
    """Tira a cor da textura (o vermelho some) mas guarda o claro e o escuro: o sorriso e as costelas continuam desenhados."""
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b or not b.inputs['Base Color'].links:
        return
    tex = b.inputs['Base Color'].links[0].from_socket
    hs = nt.nodes.new('ShaderNodeHueSaturation')
    hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = 0.12, 1.05
    nt.links.new(tex, hs.inputs['Color'])
    nt.links.new(hs.outputs[0], b.inputs['Base Color'])


def _bracos_para_baixo(ms, graus=float(os.environ.get('S18_BRACO', '46')), estica=float(os.environ.get('S18_ESTICA', '1.75'))):
    """O modelo vem em T, sem esqueleto: cada braço gira no ombro para baixo (perto do corpo) e estica, com passagem suave no ombro."""
    vs = [v for o in ms for v in o.data.vertices]
    zs = [v.co.z for v in vs]
    h = max(zs) - min(zs)
    z_ = min(zs)
    w0 = max(abs(v.co.x) for v in vs if z_ + 0.40 * h <= v.co.z < z_ + 0.50 * h)   # meia largura do tronco (o braço em A fica acima)
    zo = z_ + 0.82 * h                                                         # o ombro
    rampa = 0.05 * h
    for v in vs:
        ax = abs(v.co.x)
        if ax <= w0 or v.co.z < z_ + 0.5 * h:
            continue
        s = 1 if v.co.x > 0 else -1
        k = min(1.0, (ax - w0) / rampa)
        k = k * k * (3 - 2 * k)
        piv = Vector((s * w0, v.co.y, zo))
        d = v.co - piv
        d.x *= 1 + (estica - 1) * k
        a = math.radians(graus) * k * s                                         # gira em volta de y: a ponta desce
        r = Matrix.Rotation(a, 3, 'Y')
        v.co = piv + r @ d
    for o in ms:
        o.data.update()


def criar(qual='s18'):
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=MODELO)
    novos = [o for o in bpy.data.objects if o not in antes]
    raiz = bpy.data.objects.new('monstro_raiz', None)                              # um pai só para todas as raízes do arquivo
    bpy.context.scene.collection.objects.link(raiz)
    for o in novos:
        if o.parent is None:
            o.parent = raiz
    ms = [o for o in novos if o.type == 'MESH']
    for o in ms:
        for m in o.data.materials:
            if m and m.use_nodes:
                _sem_vermelho(m)
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]
    h = max(p.z for p in pts) - min(p.z for p in pts)
    raiz.scale = raiz.scale * (ALTURA / h)
    raiz.rotation_euler.z += math.radians(float(os.environ.get('S18_GIRO', '-90')))
    bpy.context.view_layer.update()
    for o in ms:                                                                     # malha no mundo, sem pais (para dobrar os braços)
        mw = o.matrix_world.copy()
        o.parent = None
        o.data.transform(mw)
        o.matrix_world = Matrix.Identity(4)
    _bracos_para_baixo(ms)
    dg = bpy.context.evaluated_depsgraph_get()
    vs = []
    for o in ms:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        vs += [e.matrix_world @ v.co for v in me.vertices]
        e.to_mesh_clear()
    z0 = min(v.z for v in vs)
    for o in ms:
        o.data.transform(Matrix.Translation((0, 0, -z0)))
    vs = [v - Vector((0, 0, z0)) for v in vs]
    return raiz, vs


C.criar = criar

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    r = a[a.index('--res') + 1].split('x') if '--res' in a else (1080, 1920)
    C.estudio(os.path.abspath(a[0]), 's18', (int(r[0]), int(r[1])), int(a[a.index('--amostras') + 1]) if '--amostras' in a else 64)
