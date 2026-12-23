"""S16: os planos de perto (roteiros/s16-muro-dos-monstros/planos.md: P12, P13, P14, P16, P17).

Um pedaço da base do muro (kit), a areia e o céu, sem a multidão (render leve): só os bonecos completos do plano, posados e animados aqui.
Planos:
  gigante  (P11, 88 q): a múmia gigante vista de baixo, a câmera chegando nos olhos
  joelho   (P12, 58 q): o Kromo sentado na areia, curativo no joelho, monstros cavando atrás
  olha     (P13, 113 q): o zumbi gigante se curva para o Kromo, olha... e volta a cavar
  rostos   (P14, 223 q): três rostos cansados e tristes, a câmera passando de um para o outro
  para     (P16, 74 q): uma múmia abaixa a picareta e para
  senta    (P17, 92 q): um zumbi senta na areia e fica

Uso: blender -b --python perto.py -- SAIDA --plano joelho [--quadros 1-58] [--res 1080x1920] [--amostras 40]
"""
import argparse
import math
import os
import random
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import muro as MU  # noqa: E402

PASTA_ROSTOS = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s16')


def _rosto(J, nome, cara, olhos):
    import gente16 as G16
    rv = G16.rv
    rv.modelo('classico', 'classica')
    rv.R.cor_dos_olhos(olhos)
    arq = os.path.join(PASTA_ROSTOS, f'{nome}_0001.png')
    rv.desenhar(rv.POSES[cara], 0).resize((640, 640)).save(arq)
    rv.aplicar(J, PASTA_ROSTOS, nome, 1)
    for n in J['cabeca'].data.materials[0].node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image.source = 'FILE'


def _poe(J, pos, giro, esc=1.0):
    J['raiz'].location = (*pos, MU.altura(*pos))
    J['raiz'].rotation_euler.z = giro
    J['raiz'].scale = (MU.ALTURA_COMUM * esc,) * 3


def _chave(o, prop, quadros_valores, indice=None):
    for f, v in quadros_valores:
        if indice is None:
            setattr(o, prop, v)
            o.keyframe_insert(prop, frame=f)
        else:
            getattr(o, prop)[indice] = v
            o.keyframe_insert(prop, index=indice, frame=f)


def _cava(J, fase=0, ate=300, batida=36):
    om = J['ombro_d']
    om.rotation_mode = 'XYZ'
    for ciclo in range(-1, ate // batida + 2):
        f0 = ciclo * batida + fase
        for df, ang in ((0, -60), (int(batida * 0.62), -175), (int(batida * 0.8), -178), (batida, -60)):
            om.rotation_euler.x = math.radians(ang)
            om.keyframe_insert('rotation_euler', index=0, frame=f0 + df)


def _monstro(tipo, nome, pos, giro, cara=None, olhos=None, cava=True, fase=0):
    import gente16 as G16
    faz = {'m1': lambda n: G16.mumia(n, G16.TONS[0], 1, pega=150), 'm2': lambda n: G16.mumia(n, G16.TONS[1], 2, (1.1, 1.05, 1.12), pega=150),
           'm3': lambda n: G16.mumia(n, G16.TONS[2], 3, pega=150), 'z1': lambda n: G16.zumbi(n, '#5b6b7a', '#3a3f48', '#7f9a7a', 4, pega=150),
           'z2': lambda n: G16.zumbi(n, '#7a6a52', '#2f3a4a', '#8aa088', 5, pega=150), 'gz': lambda n: G16.gigante(n, 'zumbi', 6, 'mao', pega=150)}
    J = faz[tipo](nome)
    padrao = ('zumbi', 'castanho') if tipo[0] in 'zg' else ('mumia_olhar', 'vermelho' if tipo != 'm2' else 'amarelo')
    _rosto(J, nome, cara or padrao[0], olhos or padrao[1])
    _poe(J, pos, giro)
    if cava:
        _cava(J, fase)
    return J


def _kromo(pos, giro, cara='triste'):
    import gente16 as G16
    J = G16.B.kromo(nome='kromo')
    _rosto(J, 'kromo', cara, 'azul')
    _poe(J, pos, giro)
    return J


def cenario(cena):
    r = random.Random(16)
    MU.TORRES.clear()
    MU.muro(MU.mat_muro(), r)
    MU.chao()
    MU.ceu(cena)


# a parede fica em y ~ -40 perto de x = 0; os bonecos ficam a uns 30 dela
def plano_joelho(cena):
    J = _kromo((0, -78), 0.35, 'choro')
    for l in ('d', 'e'):                                                # sentado: pernas para a frente
        J['quadril_' + l].rotation_euler.x = math.radians(-85)
    J['raiz'].location.z -= 1.9 * MU.ALTURA_COMUM
    import gente16 as G16
    G16.caixa('curativo', (0.55, 0.06, 0.4), J['raiz'].matrix_world.translation + V((0.5, -1.6, 1.0)), G16.mat('curativo', '#e9c9a0', 0.8), chanfro=0.03)
    for k, (t, x) in enumerate((('m1', -10), ('z1', 8), ('m3', 16))):
        _monstro(t, f'fundo{k}', (x, -58), math.pi + 0.1, fase=k * 11)
    return [(1, (10, -104, 5.5), (0, -78, 2.4), 40), (58, (8, -100, 5), (0, -78, 2.6), 44)]


def plano_olha(cena):
    _kromo((0, -78), math.pi - 0.3, 'uau')
    G = _monstro('gz', 'gzolha', (6, -64), math.pi + 0.5, cara='cansado', olhos='castanho', cava=False)
    tr, cab = G['tronco'], G['pescoco']
    _chave(tr, 'rotation_euler', [(1, 0.0), (30, math.radians(32)), (70, math.radians(32)), (100, 0.0)], 0)   # se curva, olha, volta
    _chave(cab, 'rotation_euler', [(1, 0.0), (30, math.radians(20)), (70, math.radians(20)), (100, 0.0)], 0)
    _chave(G['raiz'], 'rotation_euler', [(1, math.pi + 0.5), (30, math.pi - 0.35), (75, math.pi - 0.35), (105, math.pi + 0.5)], 2)
    return [(1, (-10, -96, 3), (3, -70, 10), 26), (113, (-12, -92, 3.5), (3, -70, 11), 28)]


def plano_rostos(cena):
    for k, (t, x, cara) in enumerate((('m1', -6, 'cansado'), ('z2', 0, 'zumbi'), ('m2', 6, 'cansado'))):
        _monstro(t, f'rosto{k}', (x, -70 - k), math.pi - 0.15 + k * 0.15, cara=cara, cava=False)
    z = 6.4
    return [(1, (-6.5, -79, z), (-6, -70, z - 0.3), 55), (75, (-5, -79, z), (-5, -70, z - 0.3), 55),
            (85, (0.5, -80, z), (0, -71, z - 0.3), 55), (150, (1.5, -80, z), (1, -71, z - 0.3), 55),
            (160, (6.5, -81, z), (6, -72, z - 0.3), 55), (223, (7.5, -81.5, z), (7, -72, z - 0.3), 55)]


def plano_para(cena):
    J = _monstro('m1', 'mpara', (0, -62), math.pi + 0.2, cara='cansado', cava=False)
    om = J['ombro_d']
    _chave(om, 'rotation_euler', [(1, math.radians(-175)), (10, math.radians(-60)), (20, math.radians(-175)), (30, math.radians(-60)),
                                  (55, math.radians(-10)), (74, math.radians(-8))], 0)     # duas batidas fracas, depois o braço cai
    _chave(J['pescoco'], 'rotation_euler', [(40, 0.0), (60, math.radians(18))], 0)          # a cabeça abaixa
    for k, (t, x) in enumerate((('z1', -9), ('m3', 9))):
        _monstro(t, f'pfundo{k}', (x, -56), math.pi, fase=k * 13)
    return [(1, (4, -84, 6), (0, -62, 6.5), 36), (74, (3, -80, 6.2), (0, -62, 6.3), 40)]


def plano_senta(cena):
    J = _monstro('z1', 'zsenta', (0, -64), math.pi + 0.3, cara='cansado', olhos='castanho', cava=False)
    for l in ('d', 'e'):
        _chave(J['quadril_' + l], 'rotation_euler', [(10, 0.0), (40, math.radians(-85))], 0)
    z0 = J['raiz'].location.z
    _chave(J['raiz'], 'location', [(10, z0), (40, z0 - 1.9 * MU.ALTURA_COMUM)], 2)
    _chave(J['ombro_d'], 'rotation_euler', [(10, math.radians(-60)), (40, math.radians(-5))], 0)
    for k, (t, x) in enumerate((('m1', -9), ('m2', 9))):
        _monstro(t, f'sfundo{k}', (x, -56), math.pi, fase=k * 17)
    return [(1, (6, -86, 5), (0, -64, 4), 34), (92, (5, -82, 4.5), (0, -64, 3.5), 38)]


def plano_gigante(cena):
    import gente16 as G16
    G = _monstro('gm', 'gmolhos', (0, -66), math.pi, cara='mumia_olhar', olhos='amarelo', cava=False) if False else None
    J = G16.gigante('gmolhos', 'mumia', 9, 'mao', pega=16)
    _rosto(J, 'gmolhos', 'mumia_olhar', 'amarelo')
    _poe(J, (0, -66), math.pi + 0.15)
    for k, (t, x) in enumerate((('z1', -10), ('m3', 10))):
        _monstro(t, f'gfundo{k}', (x, -56), math.pi, fase=k * 9)
    return [(1, (2, -92, 2), (0, -66, 14), 26), (88, (1, -84, 3), (0, -66, 15.5), 34)]   # de baixo, chegando nos olhos


PLANOS = {'gigante': plano_gigante, 'joelho': plano_joelho, 'olha': plano_olha, 'rostos': plano_rostos, 'para': plano_para, 'senta': plano_senta}


def monta(plano):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    os.makedirs(PASTA_ROSTOS, exist_ok=True)
    cenario(cena)
    chaves = PLANOS[plano](cena)
    c = bpy.data.cameras.new('cam')
    c.clip_end = 40000
    o = bpy.data.objects.new('cam', c)
    cena.collection.objects.link(o)
    for f, pos, mira, lente in chaves:
        pos = V((pos[0], pos[1], pos[2] + MU.altura(pos[0], pos[1])))
        mira = V((mira[0], mira[1], mira[2] + MU.altura(mira[0], mira[1])))
        o.location = pos
        o.rotation_euler = (mira - pos).to_track_quat('-Z', 'Y').to_euler()
        c.lens = lente
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_euler', frame=f)
        c.keyframe_insert('lens', frame=f)
    cena.camera = o
    cena.frame_start, cena.frame_end = 1, chaves[-1][0]
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'GPU'
    cena.cycles.use_denoising = True
    cena.view_settings.view_transform, cena.view_settings.look = 'AgX', 'AgX - Punchy'
    pref = bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type = 'OPTIX'
    pref.get_devices()
    for d in pref.devices:
        d.use = d.type == 'OPTIX'
    return cena


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--plano', required=True, choices=list(PLANOS))
    ap.add_argument('--res', default='540x960')
    ap.add_argument('--amostras', type=int, default=24)
    ap.add_argument('--quadros', default='')
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    cena = monta(a.plano)
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    os.makedirs(a.saida, exist_ok=True)
    if '-' in a.quadros:
        i, j = map(int, a.quadros.split('-'))
        lista = range(i, j + 1)
    else:
        lista = [int(x) for x in a.quadros.split(',')] if a.quadros else range(1, cena.frame_end + 1)
    for f in lista:
        arq = os.path.join(a.saida, f'q{f:04d}.png')
        if os.path.exists(arq):
            continue
        cena.frame_set(f)
        cena.render.filepath = arq
        bpy.ops.render.render(write_still=True)
        print('OK', f, flush=True)
