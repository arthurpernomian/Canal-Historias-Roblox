"""S16: os planos de perto (roteiros/s16-muro-dos-monstros/planos.md: P12, P13, P14, P16, P17).

Um pedaço da base do muro (kit), a areia e o céu, sem a multidão (render leve): só os bonecos completos do plano, posados e animados aqui.
Planos:
  escadas  (P06, 111 q): escadas no muro, o óleo escorre e eles escorregam
  tunel    (P07, 87 q): o zumbi sai do buraco e a água joga ele para cima
  torre    (P08, 108 q): a torre de múmias tomba
  livro    (P10, 157 q): o livro-manual na areia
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
    J['raiz'].scale = tuple(v * MU.ALTURA_COMUM * esc for v in J['raiz'].scale)   # mantém o tamanho próprio (gigante = 4 m)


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
    J['raiz'].location.z -= 1.45 * MU.ALTURA_COMUM
    import gente16 as G16
    G16.caixa('curativo', (0.55, 0.06, 0.4), J['raiz'].matrix_world.translation + V((0.5, -1.6, 1.0)), G16.mat('curativo', '#e9c9a0', 0.8), chanfro=0.03)
    for k, (t, x) in enumerate((('m1', -10), ('z1', 8), ('m3', 16))):
        _monstro(t, f'fundo{k}', (x, -58), math.pi + 0.1, fase=k * 11)
    return [(1, (4, -90, 3.2), (0, -78, 2.6), 40), (58, (3.5, -88, 3.0), (0, -78, 2.6), 45)]


def plano_olha(cena):
    _kromo((0, -78), math.pi - 1.1, 'uau')
    G = _monstro('gz', 'gzolha', (6, -64), math.pi + 0.5, cara='cansado', olhos='castanho', cava=False)
    tr, cab = G['tronco'], G['pescoco']
    _chave(tr, 'rotation_euler', [(1, 0.0), (30, math.radians(32)), (70, math.radians(32)), (100, 0.0)], 0)   # se curva, olha, volta
    _chave(cab, 'rotation_euler', [(1, 0.0), (30, math.radians(20)), (70, math.radians(20)), (100, 0.0)], 0)
    _chave(G['raiz'], 'rotation_euler', [(1, math.pi + 0.5), (30, math.pi - 0.35), (75, math.pi - 0.35), (105, math.pi + 0.5)], 2)
    return [(1, (-16, -100, 4), (3, -70, 12), 26), (113, (-18, -97, 4.5), (3, -70, 13), 26)]


def plano_rostos(cena):
    for k, (t, x, cara) in enumerate((('m1', -6, 'cansado'), ('z2', 0, 'zumbi'), ('m2', 6, 'cansado'))):
        _monstro(t, f'rosto{k}', (x, -70 - k), -0.15 + k * 0.15, cara=cara, cava=False)
    z = 6.4
    return [(1, (-6.5, -79, z), (-6, -70, z - 0.3), 55), (75, (-5, -79, z), (-5, -70, z - 0.3), 55),
            (85, (0.5, -80, z), (0, -71, z - 0.3), 55), (150, (1.5, -80, z), (1, -71, z - 0.3), 55),
            (160, (6.5, -81, z), (6, -72, z - 0.3), 55), (223, (7.5, -81.5, z), (7, -72, z - 0.3), 55)]


def plano_para(cena):
    J = _monstro('m1', 'mpara', (0, -62), 0.9, cara='cansado', cava=False)
    om = J['ombro_d']
    _chave(om, 'rotation_euler', [(1, math.radians(-175)), (10, math.radians(-60)), (20, math.radians(-175)), (30, math.radians(-60)),
                                  (55, math.radians(-10)), (74, math.radians(-8))], 0)     # duas batidas fracas, depois o braço cai
    _chave(J['pescoco'], 'rotation_euler', [(40, 0.0), (60, math.radians(18))], 0)          # a cabeça abaixa
    for k, (t, x) in enumerate((('z1', -9), ('m3', 9))):
        _monstro(t, f'pfundo{k}', (x, -56), math.pi, fase=k * 13)
    return [(1, (6, -78, 6.5), (0, -62, 6.0), 34), (74, (5, -76, 6.2), (0, -62, 5.8), 38)]


def plano_senta(cena):
    J = _monstro('z1', 'zsenta', (0, -64), 0.8, cara='cansado', olhos='castanho', cava=False)
    for l in ('d', 'e'):
        _chave(J['quadril_' + l], 'rotation_euler', [(10, 0.0), (40, math.radians(-85))], 0)
    z0 = J['raiz'].location.z
    _chave(J['raiz'], 'location', [(10, z0), (40, z0 - 1.9 * MU.ALTURA_COMUM)], 2)
    _chave(J['ombro_d'], 'rotation_euler', [(10, math.radians(-60)), (40, math.radians(-5))], 0)
    for k, (t, x) in enumerate((('m1', -9), ('m2', 9))):
        _monstro(t, f'sfundo{k}', (x, -56), math.pi, fase=k * 17)
    return [(1, (6, -80, 5.5), (0, -64, 4.5), 34), (92, (5, -78, 4.5), (0, -64, 3.2), 38)]


def _escada(nome, base, altura_, giro):
    """Escada de madeira encostada no muro (dois trilhos e degraus)."""
    mad = MU.mat_cor('madeira_escada', (0.30, 0.15, 0.06), 0.75)
    pecas = []
    for sx in (-1, 1):
        pecas.append(MU.caixa(nome + '_trilho', (0.35, 0.35, altura_), V(base) + V((sx * 1.2, 0, altura_ / 2)), mad))
    for k in range(int(altura_ / 1.4)):
        pecas.append(MU.caixa(nome + '_degrau', (2.4, 0.28, 0.28), V(base) + V((0, 0, 0.8 + k * 1.4)), mad))
    raiz = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(raiz)
    raiz.location = base
    bpy.context.view_layer.update()                                      # sem isto a escada ia para o dobro da distância
    for o in pecas:
        o.parent = raiz
        o.matrix_parent_inverse = raiz.matrix_world.inverted()
    raiz.rotation_euler = (math.radians(-14), 0, giro)                 # encostada: o topo vai para o muro
    return raiz


def plano_escadas(cena):
    """P06: múmias subindo escadas no muro; o óleo de cozinha escorre lá de cima e elas escorregam."""
    import gente16 as G16
    escorrega = []
    for k, x in enumerate((-7, 4)):
        _escada(f'escada{k}', (x, -50, MU.altura(x, -50)), 30, 0)
        for j, z in enumerate((5, 13, 21)):
            J = _monstro(('m1', 'z1', 'm3')[(k + j) % 3], f'sobe{k}{j}', (x, -51.5 + z * 0.24), math.pi, cava=False)
            J['raiz'].location.z += z
            for l, s_ in (('d', -1), ('e', 1)):
                J['ombro_' + l].rotation_euler.x = math.radians(-160 + 20 * s_)
            escorrega.append(J)
    mo = bpy.data.materials.new('oleo')                                  # óleo de cozinha: amarelo translúcido e brilhante
    mo.use_nodes = True
    bo = mo.node_tree.nodes['Principled BSDF']
    bo.inputs['Base Color'].default_value = (0.95, 0.62, 0.08, 1)
    bo.inputs['Transmission Weight'].default_value = 0.7
    bo.inputs['Roughness'].default_value = 0.02
    bo.inputs['Coat Weight'].default_value = 1.0
    oleo = MU.caixa('oleo', (16, 0.5, 1), V((-1.5, -46.6, 46)), mo)
    for k in range(9):                                                   # pingos escorrendo na frente
        g = MU.caixa(f'pingo{k}', (0.8, 0.6, 3.0), V((-9 + k * 1.9, -47.0, 44)), mo)
        _chave(g, 'location', [(40, V((-9 + k * 1.9, -47.0, 47))), (80 + k % 3 * 5, V((-9 + k * 1.9, -47.0, 2 + (k % 4))))])
    _chave(oleo, 'scale', [(40, (1, 1, 0.01)), (80, (1, 1, 46))])
    _chave(oleo, 'location', [(40, (-1.5, -46.6, 46)), (80, (-1.5, -46.6, 23))])
    for J in escorrega:                                                 # escorregam e caem sentados
        r0 = J['raiz']
        z0 = r0.location.z
        _chave(r0, 'location', [(70, r0.location.copy()), (95, r0.location + V((0, -3, -(z0 - MU.altura(r0.location.x, r0.location.y)))))])
        _chave(r0, 'rotation_euler', [(70, (0, 0, math.pi)), (95, (math.radians(-60), 0, math.pi))])
    return [(1, (0, -95, 8), (-1, -50, 22), 26), (111, (0, -90, 6), (-1, -50, 16), 26)]


def plano_tunel(cena):
    """P07: um zumbi sai de um buraco na areia; a água jorra e joga ele para cima."""
    import gente16 as G16
    z = MU.altura(0, -66)
    G16.forma('buraco', 'cilindro', V((0, -66, z + 0.02)), G16.mat('buraco_escuro', '#120c08', 1.0), vertices=24, radius=2.2, depth=0.08)
    J = _monstro('z1', 'ztunel', (0, -66), math.pi * 0.95, cara='uau', olhos='castanho', cava=False)
    r0 = J['raiz']
    _chave(r0, 'location', [(1, V((0, -66, z - 6))), (25, V((0, -66, z - 2.5))), (45, V((0, -66, z - 2.5))), (60, V((0, -66, z + 14))), (87, V((2, -70, z + 22)))])
    _chave(r0, 'rotation_euler', [(45, (0, 0, math.pi * 0.95)), (87, (math.radians(70), 0.4, math.pi * 0.95))])
    ma = bpy.data.materials.new('agua_jato')                              # água: azul-clara translúcida com espuma branca
    ma.use_nodes = True
    ba = ma.node_tree.nodes['Principled BSDF']
    ba.inputs['Base Color'].default_value = (0.55, 0.8, 1.0, 1)
    ba.inputs['Transmission Weight'].default_value = 0.85
    ba.inputs['Roughness'].default_value = 0.05
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=1.9, depth=1, location=(0, -66, z))
    agua = bpy.context.object
    agua.data.materials.append(ma)
    d = agua.modifiers.new('ondas', 'DISPLACE')
    tx = bpy.data.textures.new('ondas_agua', 'CLOUDS')
    tx.noise_scale = 0.6
    d.texture, d.strength = tx, 0.6
    bpy.ops.object.shade_smooth()
    espuma = MU.mat_cor('espuma', (0.92, 0.96, 1.0), 0.6)
    r = random.Random(7)
    for k in range(14):                                                  # espuma e gotas no topo do jato
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r.uniform(0.5, 1.2), location=(0, -66, z))
        g = bpy.context.object
        g.data.materials.append(espuma if k % 2 else ma)
        alvo = V((r.uniform(-4, 4), -66 + r.uniform(-4, 4), z + r.uniform(18, 30)))
        _chave(g, 'location', [(45, V((0, -66, z - 1))), (60, alvo - V((0, 0, 6))), (87, alvo)])
    _chave(agua, 'scale', [(45, (1, 1, 0.01)), (60, (1, 1, 26)), (87, (1.15, 1.15, 40))])
    _chave(agua, 'location', [(45, V((0, -66, z))), (60, V((0, -66, z + 13))), (87, V((0, -66, z + 20)))])
    return [(1, (6, -92, 5), (0, -66, 3), 30), (87, (5, -96, 8), (0, -66, 14), 26)]


def plano_torre(cena):
    """P08: cinco múmias empilhadas no muro; a torre balança e tomba (o empurrãozinho)."""
    base = bpy.data.objects.new('torre', None)
    cena.collection.objects.link(base)
    z0 = MU.altura(0, -48)
    base.location = (0, -48, z0)
    for k in range(5):
        J = _monstro(('m1', 'm2', 'm3', 'm1', 'm2')[k], f'torre{k}', (0, -48), math.pi + (k % 2) * 0.2, cava=False)
        J['raiz'].location.z = z0 + k * 5.6 * MU.ALTURA_COMUM
        for l in ('d', 'e'):
            J['ombro_' + l].rotation_euler.x = math.radians(-170)
        bpy.context.view_layer.update()
        J['raiz'].parent = base
        J['raiz'].matrix_parent_inverse = base.matrix_world.inverted()
    _chave(base, 'rotation_euler', [(1, (0, 0, 0)), (30, (0, math.radians(3), 0)), (45, (0, math.radians(-5), 0)), (60, (0, math.radians(8), 0)),
                                    (108, (0, math.radians(88), 0))])
    return [(1, (10, -84, 9), (0, -48, 18), 30), (108, (12, -86, 7), (6, -48, 9), 28)]


def plano_livro(cena):
    """P10: o livro-manual velho aberto na areia; a câmera chega nele. Sem letra: só um desenho de monstro na página."""
    import gente16 as G16
    z = MU.altura(0, -80)
    couro, papel = G16.mat('couro', '#5a3018', 0.7), G16.mat('papel_velho', '#d9c49a', 0.9)
    for sx in (-1, 1):
        capa = G16.caixa(f'capa{sx}', (2.2, 3.0, 0.12), V((sx * 1.12, -80, z + 0.15)), couro, (0, sx * math.radians(-6), 0), chanfro=0.04)
        folhas = G16.caixa(f'folhas{sx}', (2.05, 2.85, 0.18), V((sx * 1.08, -80, z + 0.3)), papel, (0, sx * math.radians(-6), 0), chanfro=0.03)
    tinta = G16.mat('tinta_desenho', '#2a1a10', 0.8)
    pg = V((1.05, -80, z + 0.42))                                       # o desenho: um bonequinho de monstro de braços para a frente
    for tam, d in (((0.5, 0.5, 0.02), (0, 0.55, 0)), ((0.6, 0.8, 0.02), (0, -0.1, 0)), ((0.6, 0.18, 0.02), (0.45, 0.15, 0)), ((0.18, 0.6, 0.02), (-0.12, -0.8, 0)),
                   ((0.18, 0.6, 0.02), (0.15, -0.8, 0))):
        G16.caixa('desenho', tam, pg + V(d), tinta, chanfro=0.0)
    G16.forma('gota', 'esfera', pg + V((-0.55, 0.5, 0)), G16.mat('gota', '#8a1a1a', 0.5), esc=(1, 1.4, 0.2), radius=0.13)
    for k, (t, x) in enumerate((('m1', -12), ('z1', 10))):
        _monstro(t, f'lfundo{k}', (x, -56), math.pi, fase=k * 9)
    return [(1, (0.6, -88, 4.5), (0.4, -80, 0.5), 32), (157, (0.8, -83.5, 3.2), (0.6, -80, 0.4), 40)]


def plano_gigante(cena):
    import gente16 as G16
    G = _monstro('gm', 'gmolhos', (0, -66), math.pi, cara='mumia_olhar', olhos='amarelo', cava=False) if False else None
    J = G16.gigante('gmolhos', 'mumia', 9, 'mao', pega=16)
    _rosto(J, 'gmolhos', 'mumia_olhar', 'amarelo')
    _poe(J, (0, -66), 0.15)
    for k, (t, x) in enumerate((('z1', -10), ('m3', 10))):
        _monstro(t, f'gfundo{k}', (x, -56), math.pi, fase=k * 9)
    return [(1, (2, -92, 2), (0, -66, 14), 26), (88, (1, -84, 3), (0, -66, 15.5), 34)]   # de baixo, chegando nos olhos


PLANOS = {'escadas': plano_escadas, 'tunel': plano_tunel, 'torre': plano_torre, 'livro': plano_livro, 'gigante': plano_gigante, 'joelho': plano_joelho, 'olha': plano_olha, 'rostos': plano_rostos, 'para': plano_para, 'senta': plano_senta}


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
