"""A cena em plano único do S04 (armário) com os bonecos do Roblox Studio (15/12/2026).

A história, a câmera, as trilhas e as expressões são as do `cena_plano_unico.py`; aqui só trocam os bonecos e entram as
dobras de cotovelo e joelho. Mesmas opções: blender -b --python cena.py -- SAIDA [--previa] [--tempos 0.5,3.6] [--quadros 1-300]
"""
import os
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', '2026-12-15-kromo-plano-unico')]
import cena_plano_unico as cpu  # noqa: E402
import bonecos_studio as bs  # noqa: E402
import kromo_cartola  # noqa: E402

cs, r6 = cpu.cs, cpu.r6
pose_r6, pizza_r6, chaveiro_r6 = r6.pose, cs.pizza, cs.chaveiro


def pose(J, f, **p):
    """A pose do R6 mais as dobras: o joelho da perna que vem de trás sobe; o cotovelo acompanha o balanço."""
    if not J.get('studio'):
        return pose_r6(J, f, **p)
    t = (f - 1) / cs.QPS
    susto = J['nome'] in ('kromo', 'nina') and (17.5 <= t <= 20.35 or t >= cs.APAGA)
    d = {}
    for l in 'de':
        o, q = p.get('ombro_' + l, 0.0), p.get('quadril_' + l, 0.0)
        d['joelho_' + l] = 0.06 + 1.3 * max(0.0, -q) + 0.25 * max(0.0, q)
        d['cotovelo_' + l] = 0.18 + 0.6 * max(0.0, o) if o < 1.0 else 0.08
        if J['nome'] == 'professora' and o > 1.0:          # leva a pizza com o antebraço deitado
            p['ombro_' + l], d['cotovelo_' + l] = 0.7, 0.8
        if susto:                                          # as mãos sobem para perto do peito, sem tapar o rosto do outro
            p['ombro_' + l], d['cotovelo_' + l] = 0.5 * o, 2.4 * o
    pose_r6(J, f, **p)
    bs.dobra(J, f, **d)


def pizza(J):
    caixa = pizza_r6(J)
    caixa.location.z += 1.12
    return caixa


def chaveiro(J):
    antes = set(bpy.data.objects)
    chaveiro_r6(J)
    for o in set(bpy.data.objects) - antes:                # o cinto fica mais baixo nas medidas do Studio
        o.location.z += 0.35


# ---------------------------------------------------------------- trilhas, porta, câmera e luz nas medidas novas

FX = cpu.FX
cpu.KROMO[7:9] = [(12.8, -10.2, -1.6, FX), (20.35, -10.2, -1.6, FX)]
cpu.NINA[7:9] = [(12.9, -9.9, 0.95, FX), (20.35, -9.9, 0.95, FX)]
for trilha, dy in ((cpu.KROMO, -0.5), (cpu.NINA, 0.45)):       # o Kromo ficou mais largo: no fim, os dois mais afastados
    trilha[9:] = [(k[0], k[1], k[2] + dy, *k[3:]) for k in trilha[9:]]
cpu.KROMO[:3] = [(k[0], k[1] + 0.7, *k[2:]) for k in cpu.KROMO[:3]]     # na corrida, sem esbarrar na Nina
W = -cpu.math.pi / 2
cpu.GER[1:6] = [(20.1, -4.2, -1.4, cpu.FR), (20.3, -4.2, -0.9, W), (20.75, -5.7, 0.0, W), (22.6, -5.7, 0.0, W),
                (23.0, -4.6, -3.6, 0.0)]
cs.PORTA = [(0, 0), (1.85, 0), (2.3, 105), (3.0, 105), (3.35, 25), (12.0, 25), (12.8, 50), (20.3, 50), (20.6, 0)]

TROCAS = {                                                 # tempo da chave -> (posição, alvo, lente)
    3.55: ((-9.3, -2.1, 4.9), (-12.5, -1.2, 4.35), 24),    # "Calma": cabe o rosto, a cartola e a gravata, com a legenda embaixo
    5.3: ((-9.6, -2.0, 4.85), (-12.5, -1.2, 4.3), 25),
    7.0: ((-9.5, -4.4, 6.6), (-16.8, 0.8, 3.4), 20),       # o material, com os dois no quadro
    12.9: ((-13.0, -1.0, 7.3), (-8.4, -1.9, 4.2), 20),     # por cima das cabeças, olhando a porta entreaberta
    13.5: ((-11.0, -1.4, 6.9), (-7.0, -1.9, 4.6), 22),
    14.0: ((-8.9, -1.5, 5.6), (-4.0, -2.4, 4.6), 22),
    14.45: ((-7.2, -1.6, 4.9), None, 22),
    16.4: ((-4.9, -2.2, 5.0), (-10.0, -0.7, 4.5), 23),     # vira para os dois na porta
    17.5: ((-5.2, -2.0, 4.85), (-10.0, -0.7, 4.55), 23),  # "cancelada"
    18.4: ((-4.4, -3.0, 5.1), (-10.0, -0.8, 4.5), 24),
    21.2: ((-4.0, -5.6, 4.9), cpu.CAD, 28),
    22.15: ((-5.0, -4.7, 4.2), cpu.CAD, 44),              # "Clec": o cadeado, com a mão dele entrando pela direita
    22.6: ((-4.4, -5.8, 4.8), cpu.CAD + Vector((0, 0, 0.3)), 30),
    28.25: ((-9.7, 2.8, 8.0), (-13.0, 0.0, 4.2), 24),
    29.1: ((-9.4, 0.9, 5.9), (-13.0, -0.1, 4.2), 25),      # os rostos com medo
}
chaves_antes = cpu.chaves_camera


def chaves_camera():
    C = []
    for t, p, a, l in chaves_antes():
        if t in TROCAS:
            q, b, l = TROCAS[t]
            p, a = Vector(q), a if b is None else Vector(b)
        C.append((t, p, a, l))
    g = cpu.pos(cpu.GER, 18.9, 4.2)
    C.append((18.85, Vector((-0.9, -3.2, 5.4)), g, 24))
    C.append((10.95, Vector((-12.0, -0.4, 7.4)), Vector((-9.3, 3.6, 9.0)), 24))   # da lâmpada direto para a grade
    C.append((12.3, Vector((-12.8, 0.2, 7.5)), Vector((-8.5, 0.2, 6.0)), 22))
    return sorted(C, key=lambda c: c[0])


luzes_antes = cs.luzes


def luzes(alarme_m):
    luzes_antes(alarme_m)

    def rosto(nome, pos, alvo, cor, tam, chaves, sombra=True):
        bpy.ops.object.light_add(type='AREA', location=pos)
        o = bpy.context.object
        o.name = nome
        o.data.size, o.data.color, o.data.use_shadow = tam, cor, sombra
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        for t, e in chaves:
            o.data.energy = e
            o.data.keyframe_insert('energy', frame=cs.q(t))
    rosto('rosto_porta', (-5.2, -1.7, 5.9), (-10.0, -0.8, 4.4), (1.0, 0.88, 0.7), 0.9,
          [(0, 0), (15.6, 0), (16.6, 70), (20.3, 70), (20.6, 0)], sombra=False)   # sem sombra: a porta cortava a luz no rosto
    rosto('rosto_sala', (-9.0, -2.6, 7.6), (-13.0, 0.0, 4.3), (1.0, 0.9, 0.75), 1.6,
          [(0, 0), (5.2, 0), (6.2, 190), (12.0, 190), (12.8, 0)])
    rosto('vent_luz', (-11.6, 2.6, 7.6), (-8.4, 3.5, 9.0), (1.0, 0.9, 0.75), 1.0,
          [(0, 0), (10.6, 0), (11.2, 90), (12.1, 90), (12.6, 0)])
    rosto('cadeado_luz', (-4.2, -4.4, 6.6), cpu.CAD, (1.0, 0.92, 0.8), 1.2,
          [(0, 0), (20.6, 0), (21.2, 130), (23.0, 130), (cs.APAGA, 0)])
    rosto('rosto_medo', (-10.2, 1.0, 6.8), (-13.0, 0.0, 4.1), (0.5, 0.66, 1.0), 1.6,
          [(0, 0), (cs.APAGA - 0.02, 0), (cs.APAGA + 0.02, 150)])


    for k, y in enumerate((-14.0, -2.0, 10.0)):            # luar fraco no corredor apagado: no celular ficava preto
        rosto(f'luar_corredor{k}', (-1.0, y, 10.5), (-1.0, y, 0.0), (0.35, 0.5, 1.0), 7.0,
              [(0, 0), (cs.APAGA + 0.3, 0), (cs.APAGA + 0.8, 1300)], sombra=False)
    for nome in ('fresta',):                               # a da cena antiga batia só na borda do rosto do Kromo
        for o in bpy.data.objects:
            if o.type == 'LIGHT' and o.name.startswith(nome):
                o.hide_render = True


cpu.chaves_camera, cs.luzes = chaves_camera, luzes
r6.pose = cs.r6.pose = pose
cs.pizza, cs.chaveiro = pizza, chaveiro
cpu.boneco.dedos = bs.dedos
cpu.kromo_novo.kromo = lambda: kromo_cartola.importar()   # o Kromo de cartola; o de moletom: bs.importar('kromo')
for _n in ('nina', 'gervasio', 'professora'):
    setattr(cpu.personagens, _n, lambda n=_n: bs.importar(n))

if __name__ == '__main__':
    cpu.main()
