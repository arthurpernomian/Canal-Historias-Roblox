"""O monstro do S18, opção B: o corpo do SCP-096 remodelado (Sealife Fan 3, Sketchfab, CC BY 4.0; personagem do SCP Wiki, CC BY-SA 3.0),
o mesmo usado no S15, mudado para a ficha do S18: careca, pele branca, braços compridos até o chão, olhos todos pretos e fundos.
Créditos na descrição. A opção A (corpo de blocos, `monstro.py`) ficou lisa demais (regra "nada de bloco liso").

Uso: blender -b --python monstro_scp.py -- SAIDA_PASTA [--res 1080x1920] [--amostras 64]
"""
import os
import sys

import bpy

os.environ.setdefault('CRIATURA_OLHOS', 'preto')
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', 's15-criatura')]
import criatura_scp as C  # noqa: E402


def criar(qual='s18'):
    raiz, arm, corpo = C._corpo()
    for nome in ('L.Arm_U_018', 'R.Arm_U_040', 'L.Arm_L_019', 'R.Arm_L_041'):      # braços compridos demais, as mãos chegam perto do chão
        if nome in arm.pose.bones:
            arm.pose.bones[nome].scale = (1.0, 1.1, 1.0)
    from mathutils import Vector
    # nosso, não o SCP: boca fechada (o queixo sobe) e a cabeça menos tombada, empurrada para a frente
    jaw = float(os.environ.get('S18_JAW', '-28'))
    C._gira_osso(arm, 'Face.Jaw_066', (arm.matrix_world.to_3x3() @ arm.pose.bones['Face.Jaw_066'].x_axis).normalized(), jaw)
    C._gira_osso(arm, 'head_065', Vector((0, 1, 0)), -22)
    C._gira_osso(arm, 'Neck02_064', Vector((1, 0, 0)), 10)
    for o in corpo:                                                                  # pele mais branca e fria
        for m in o.data.materials:
            for n in m.node_tree.nodes:
                if n.type == 'MIX' and n.data_type == 'RGBA' and n.blend_type == 'MULTIPLY':
                    n.inputs[7].default_value = (0.95, 0.94, 0.92, 1)
    bpy.context.view_layer.update()
    C._olheiras(corpo, C._olhos(corpo))
    C._prende_na_cabeca(arm)
    vs, fs = C._malha_avaliada(corpo)
    return raiz, vs


C.criar = criar

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    r = a[a.index('--res') + 1].split('x') if '--res' in a else (1080, 1920)
    C.estudio(os.path.abspath(a[0]), 's18', (int(r[0]), int(r[1])), int(a[a.index('--amostras') + 1]) if '--amostras' in a else 64)
