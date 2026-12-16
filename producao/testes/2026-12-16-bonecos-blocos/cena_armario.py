"""A cena do armário (S04, plano único de 29 s) com os bonecos de blocos e a colisão conferida (16/12/2026).

A história, a luz e as expressões são as de `2026-12-15-bonecos-blender/cena.py`; aqui trocam os bonecos e os caminhos.
Colisão: em vez de simular física, `--colisao` confere, quadro a quadro, se alguma parte do corpo entra na porta, na parede, no
batente, nos armários, nos móveis da sala ou em outro boneco. Não pesa no render. O armário do cenário só serve de limite.
Uso: blender -b --python cena_armario.py -- SAIDA [--colisao] [--previa] [--tempos 0.5,3.6] [--quadros 1-300]
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', '2026-12-15-bonecos-blender'), os.path.join(AQUI, '..', '2026-12-15-kromo-plano-unico')]
import blocos as B  # noqa: E402
import cena  # noqa: E402

cpu, cs, r6 = cena.cpu, cena.cs, cena.r6
FX, FR, W = math.pi / 2, math.pi, -math.pi / 2                     # olhando para dentro do corredor, para o fundo e para a parede

# ---------------------------------------------------------------- caminhos (o boneco tem 4 de largura e o vão da porta, 4,5)
cpu.KROMO[:] = [(0.0, 0.5, -10.6, FR), (1.5, 0.5, -2.6, FR), (1.95, -1.6, 0.0, W), (2.5, -6.6, 0.0, W), (2.9, -11.1, -0.6, W),
                (3.3, -12.5, -1.3, FX), (11.7, -12.5, -1.3, FX), (12.8, -10.1, -1.5, FX), (20.35, -10.1, -1.5, FX), (20.85, -12.6, -1.3, FX)]
cpu.NINA[:] = [(0.0, -3.9, -10.0, FR), (1.15, -3.8, -3.4, FR), (1.45, -3.8, -3.0, FR), (1.8, -4.2, 0.0, W), (2.3, -10.6, 0.0, W),
               (2.65, -14.0, 2.2, W), (3.2, -14.2, 2.45, FX), (11.9, -14.2, 2.45, FX), (12.9, -11.9, 1.3, FX), (20.35, -11.9, 1.3, FX),
               (20.85, -14.2, 1.9, FX)]
cpu.GER[:] = [(18.0, -3.9, -14.0, FR), (19.9, -2.4, -1.6, FR), (20.2, -2.3, -0.3, W), (20.3, -2.3, -0.3, W), (20.85, -5.8, -0.6, W),
              (22.6, -5.8, -0.6, W), (23.1, -3.6, -3.4, 0.0), (27.5, -3.6, -22.0, 0.0)]
cs.PORTA = [(0, 0), (1.0, 0), (1.45, 105), (3.0, 105), (3.4, 25), (12.0, 25), (12.8, 50), (20.28, 50), (20.62, 0)]

# ---------------------------------------------------------------- poses: bloco não tem cotovelo nem dedo


def pose(J, f, **p):
    t = (f - 1) / cs.QPS
    if J['nome'] == 'nina':
        p['ombro_d'] = min(p.get('ombro_d', 0.0), 0.25) if 12.5 <= t or 2.9 <= t <= 3.4 else p.get('ombro_d', 0.0)   # o braço de trás do Kromo
    if J['nome'] == 'professora':
        p['ombro_d'] = p['ombro_e'] = 1.35
    r6._pose_crua(J, f, **p)


def pizza(J):
    t = J['tronco']
    c = t.matrix_world.translation
    return cs.bloco('pizza', (2.0, 1.9, 0.3), (c.x, c.y - 1.45, c.z + 0.55), {'frente': cs.mat_cor('pizza', '#f4f1e8', 0.7)}, t, chanfro=0.03)


def chaveiro(J):
    antes = set(bpy.data.objects)
    cena.chaveiro_r6(J)
    for o in set(bpy.data.objects) - antes:                        # no cinto, na frente do macacão
        o.location += Vector((-0.45, -0.62, 0.35))


# ---------------------------------------------------------------- a ventilação: o furo limpo, de ponta a ponta
furo_antes = cpu.furo_ventilacao


def furo_ventilacao():
    furo_antes()
    cpu.apagar(lambda o: o.name.startswith('sala_xpar_c'))         # ia até y = 3 e tapava a borda do furo
    parede = bpy.data.materials['sala_parede']
    cpu.estilo.bloco('sala_xpar_c', (0.08, 2.75 + 2.6, 2.8), (-8.42, (2.6 - 2.75) / 2, 8.2 + 1.4), {'frente': parede}, chanfro=0)


cena.pose = pose
r6._pose_crua = cena.pose_r6
r6.pose = cs.r6.pose = pose
cs.pizza, cs.chaveiro, cpu.furo_ventilacao = pizza, chaveiro, furo_ventilacao
cpu.boneco.dedos = lambda *a, **k: None
cpu.kromo_novo.kromo = B.kromo
for _n in ('nina', 'gervasio', 'professora'):
    setattr(cpu.personagens, _n, getattr(B, _n))

# ---------------------------------------------------------------- a colisão

PARTES = ('_torso', '_braco_d', '_braco_e', '_perna_d', '_perna_e', '_cabeca')
NOMES = ('kromo', 'nina', 'gervasio', 'professora')
FIXOS = ('par_', 'sala_x', 'sala_y', 'sala_f', 'batente', 'arm', 'prat', 'cone_base', 'colch', 'porta_prof', 'argola')


def caixa(o):
    """Centro, eixos e meias medidas do objeto, no mundo."""
    v = np.array([o.matrix_world @ Vector(c) for c in o.bound_box])
    e = np.array([v[4] - v[0], v[3] - v[0], v[1] - v[0]]) / 2
    h = np.linalg.norm(e, axis=1)
    return v.mean(0), e / np.maximum(h, 1e-6)[:, None], h


def entra(a, b):
    """Quanto a caixa a entra na caixa b (0 = não encosta). Teste dos eixos separadores."""
    d = b[0] - a[0]
    if np.linalg.norm(d) > np.linalg.norm(a[2]) + np.linalg.norm(b[2]):
        return 0.0
    eixos = [*a[1], *b[1], *(np.cross(x, y) for x in a[1] for y in b[1])]
    menor = 9.0
    for x in eixos:
        n = np.linalg.norm(x)
        if n < 1e-4:
            continue
        x = x / n
        s = (a[2] * np.abs(a[1] @ x)).sum() + (b[2] * np.abs(b[1] @ x)).sum() - abs(d @ x)
        if s <= 0:
            return 0.0
        menor = min(menor, s)
    return menor


def colisao(passo=2, folga=0.06):
    cena_ = bpy.context.scene
    corpo = {n: [bpy.data.objects[n + p] for p in PARTES] for n in NOMES}
    fixos = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(FIXOS)]
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:    # só as caixas importam: o resto não precisa ser calculado
        o.hide_viewport = not (o in fixos or o.name == 'porta' or any(o in c for c in corpo.values()))
    cena_.frame_set(1)
    cf = [(o.name, caixa(o)) for o in fixos]
    ruins = {}
    for f in range(1, cena_.frame_end + 1, passo):
        cena_.frame_set(f)
        t = (f - 1) / cs.QPS
        cx = {n: [(o.name, caixa(o)) for o in c] if c[0].matrix_world.translation.x < 100 else [] for n, c in corpo.items()}
        alvos = cf + [('porta', caixa(bpy.data.objects['porta']))]
        for i, n in enumerate(NOMES):
            outros = alvos + [c for m in NOMES[i + 1:] for c in cx[m]]
            for na, a in cx[n]:
                for nb, b in outros:
                    s = entra(a, b)
                    if s > folga:
                        r = ruins.get((na, nb))
                        if not r or t - r[1] > 0.2:                # outro momento: conta separado
                            if r:
                                ruins[na, nb + f' ({r[0]:.1f} s)'] = r
                            r = ruins[na, nb] = [t, t, 0.0]
                        r[1], r[2] = t, max(r[2], s)
    for (a, b), (t0, t1, s) in sorted(ruins.items(), key=lambda x: x[1][0]):
        print(f'COLIDE {a} x {b}: {t0:.2f} a {t1:.2f} s, entra até {s:.2f}')
    print(f'COLISOES: {len(ruins)}', flush=True)
    return len(ruins)


if __name__ == '__main__':
    if '--porta-antiga' in sys.argv:                               # prova do verificador: tem de acusar a Nina na porta
        sys.argv.remove('--porta-antiga')
        cs.PORTA[:3] = [(0, 0), (1.85, 0), (2.3, 105)]
    if '--colisao' in sys.argv:
        sys.argv.remove('--colisao')
        cpu.camera = lambda c: None                                # sem câmera nem render: só o teste
        cs.pos = lambda c: (colisao(), os._exit(0))
    cpu.main()
