"""Base definitiva dos bonecos 3D (15/12/2026): "Use esse modelo como base definitiva para os modelos 3D roblox.
Gosto das mãos, o corpo tem uma proporção boa e lembra bem os bonecos do roblox" [usuário], com a imagem em
cerebro/biblia/referencias-r6/base-definitiva.jpg (o boneco de terno e cartola).

O que vem dela [observado]:
- medidas do R6, com tecido macio de quinas bem arredondadas;
- punho largo na ponta da manga;
- mão de verdade, com palma, 4 dedos de 2 gomos e polegar: ela aponta, fecha e segura;
- cabeça clássica (cilindro arredondado de 1,25) com rosto de sobrancelha forte.

Juntas (o boneco olha para -Y): raiz, tronco, pescoco, cabeca, ombro_d/e, quadril_d/e, pulso_d/e e os dedos
dedo_<lado><0..3>a/b (0 = indicador, na frente) e polegar_<lado>.
'd' = direita do boneco (x negativo). Medidas em studs (1 unidade do Blender = 1 stud).
"""
import math

import bpy

import estilo

r6 = estilo.r6


def _mat(nome, v, rug=0.6):
    """v = '#rrggbb' (cor) ou um material pronto ou uma imagem PIL (pintura)."""
    if isinstance(v, bpy.types.Material):
        return v
    if isinstance(v, str):
        return estilo.mat_cor(nome, v, rug)
    return estilo.mat_imagem(nome, v, rug)


def mao(nome, J, lado, sx, pulso_pos, pele):
    """Mão de luva de brinquedo: palma com o lado de dentro virado para o corpo (braço caído), 4 dedos em fila
    da frente para trás e o polegar na frente. Cada dedo tem 2 gomos (base e ponta)."""
    bloco, vazio = r6.bloco, r6.vazio
    x, y, z = pulso_pos
    pulso = vazio(f'{nome}_pulso_{lado}', (x, y, z), J['ombro_' + lado])
    J['pulso_' + lado] = pulso
    bloco(f'{nome}_palma_{lado}', (0.36, 0.62, 0.42), (x, y, z - 0.2), {'frente': pele}, pulso, chanfro=0.12)
    for i in range(4):
        fy = y - 0.225 + i * 0.15
        a = vazio(f'{nome}_dedo_{lado}{i}a', (x, fy, z - 0.39), pulso)
        bloco(f'{nome}_dedo_{lado}{i}g1', (0.2, 0.14, 0.24), (x, fy, z - 0.5), {'frente': pele}, a, chanfro=0.065)
        b = vazio(f'{nome}_dedo_{lado}{i}b', (x, fy, z - 0.6), a)
        bloco(f'{nome}_dedo_{lado}{i}g2', (0.19, 0.135, 0.2), (x, fy, z - 0.69), {'frente': pele}, b, chanfro=0.065)
        J[f'dedo_{lado}{i}a'], J[f'dedo_{lado}{i}b'] = a, b
    pol = vazio(f'{nome}_polegar_{lado}', (x - 0.06 * sx, y - 0.3, z - 0.12), pulso)
    bloco(f'{nome}_polegar_{lado}g', (0.17, 0.18, 0.3), (x - 0.06 * sx, y - 0.36, z - 0.27), {'frente': pele}, pol,
          chanfro=0.075)
    J['polegar_' + lado] = pol


def boneco(nome, pele='#e9bd94', torso=None, manga='#888888', punho=None, calca='#222226', sapato='#161618',
           sola='#f1f0ec', base=(0, 0, 0)):
    """Monta o corpo base. torso = cor, material, imagem ou dict de faces (frente/tras/lado/cima) com cores ou
    imagens. manga e calca: cor, material ou imagem (a imagem cobre a manga ou a calça inteira)."""
    bloco, vazio = r6.bloco, r6.vazio
    x0, y0, z0 = base
    pele_m = _mat(nome + '_pele', pele, 0.42)
    raiz = vazio(nome, base)
    tronco = vazio(nome + '_tronco', (x0, y0, z0 + 3.0), raiz)
    J = {'raiz': raiz, 'tronco': tronco, 'nome': nome}
    torso = torso or '#777777'
    if isinstance(torso, dict):
        faces = {k: _mat(f'{nome}_torso_{k}', v) for k, v in torso.items()}
    else:
        faces = {'frente': _mat(nome + '_torso', torso)}
    bloco(nome + '_torso', (2, 1, 2), (x0, y0, z0 + 3.0), faces, tronco, chanfro=0.16)
    manga_m = _mat(nome + '_manga', manga)
    punho_m = _mat(nome + '_punho', punho) if punho else None
    calca_m = _mat(nome + '_calca', calca)
    sapato_m, sola_m = _mat(nome + '_sapato', sapato, 0.35), _mat(nome + '_sola', sola, 0.4)
    for lado, sx in (('d', -1), ('e', 1)):
        om = vazio(f'{nome}_ombro_{lado}', (x0 + 1.5 * sx, y0, z0 + 3.5), tronco)
        J['ombro_' + lado] = om
        fim_manga = 2.62 if punho_m else 2.4
        bloco(f'{nome}_manga_{lado}', (1, 1, 4.0 - fim_manga), (x0 + 1.5 * sx, y0, z0 + (4.0 + fim_manga) / 2),
              {'frente': manga_m}, om, chanfro=0.18)
        if punho_m:
            bloco(f'{nome}_punho_{lado}', (1.04, 1.04, 0.26), (x0 + 1.5 * sx, y0, z0 + 2.52), {'frente': punho_m}, om,
                  chanfro=0.1)
        mao(nome, J, lado, sx, (x0 + 1.5 * sx, y0, z0 + 2.4), pele_m)
        qd = vazio(f'{nome}_quadril_{lado}', (x0 + 0.5 * sx, y0, z0 + 2.0), tronco)
        J['quadril_' + lado] = qd
        bloco(f'{nome}_calca_{lado}', (0.98, 1, 1.56), (x0 + 0.5 * sx, y0, z0 + 1.24), {'frente': calca_m}, qd,
              chanfro=0.12)
        bloco(f'{nome}_sapato_{lado}', (1.0, 1.22, 0.36), (x0 + 0.5 * sx, y0 - 0.09, z0 + 0.32), {'frente': sapato_m}, qd,
              chanfro=0.14)
        bloco(f'{nome}_sola_{lado}', (1.04, 1.26, 0.15), (x0 + 0.5 * sx, y0 - 0.09, z0 + 0.075), {'frente': sola_m}, qd,
              chanfro=0.06)
    pesc = vazio(nome + '_pescoco', (x0, y0, z0 + 4.0), tronco)
    J['pescoco'] = pesc
    return J, pele


def cabeca(J, pele, camadas=()):
    x, y, z = J['pescoco'].matrix_world.translation
    J['cabeca'] = estilo.cabeca(J['nome'] + '_cabeca', pele, list(camadas), J['pescoco'], (x, y, z + 0.63))
    return J['cabeca']


# ---------------------------------------------------------------- mãos: poses

MAOS = {   # (curva dos 4 dedos, curva do indicador, polegar)
    'solta': (0.35, 0.25, 0.1),
    'aberta': (0.05, 0.05, -0.3),
    'punho': (1.45, 1.45, 0.9),
    'aponta': (1.45, 0.0, 0.7),
    'segura': (1.1, 1.0, 0.6),
}


def dedos(J, f, lado, tipo='solta'):
    curva, ind, pol = MAOS[tipo]
    sx = -1 if lado == 'd' else 1
    for i in range(4):
        c = ind if i == 0 else curva
        for k, fator in (('a', 1.0), ('b', 0.85)):
            o = J[f'dedo_{lado}{i}{k}']
            o.rotation_euler = (0, sx * c * fator, 0)
            o.keyframe_insert('rotation_euler', frame=f)
    p = J['polegar_' + lado]
    p.rotation_euler = (-0.35 + 0.3 * pol, sx * pol * 0.9, 0)
    p.keyframe_insert('rotation_euler', frame=f)


def punho_gira(J, f, lado, ang):
    """Gira o pulso (para a mão virar a palma para a frente ou para cima)."""
    J['pulso_' + lado].rotation_euler = (0, 0, ang)
    J['pulso_' + lado].keyframe_insert('rotation_euler', frame=f)
