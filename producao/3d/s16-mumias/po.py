"""S16: os monstros virando pó [história do S16: "O kromo vai ver eles virarem pó e não vai entender o porque isso acontecia"].

Público infantil: nada de pele, osso ou sangue; o boneco se desfaz de cima para baixo em areia, que o vento leva. Cada peça do boneco ganha um
"apagar" por ruído (o que já virou pó fica transparente, com uma borda de areia brilhando) e solta grãos de areia (partículas) na hora em que some.

Teste: blender -b --python po.py -- SAIDA [--quadros 1,30,50,70,90] [--res 540x960] [--amostras 24]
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

COMECA, ACABA = 20, 110                                     # quadros: de quando o primeiro grão sai até o último boneco sumir
MONSTROS = [('pm1', 'mumia', (-3.5, -121), 0.2, 0), ('pz1', 'zumbi', (2, -114), -0.15, 12), ('pm2', 'mumia2', (7.5, -124), 0.4, 24)]


def _grao():
    """O grão de areia das partículas."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1.0, location=(0, 0, -500))
    g = bpy.context.object
    g.name = 'grao_areia'
    g.data.materials.append(MU.mat_cor('grao', (0.62, 0.42, 0.22), 0.9))
    return g


def _parte(o, J):
    """De que parte do corpo é a peça: braço, perna, cabeça ou tronco (subindo pelos pais)."""
    p = o
    while p is not None:
        if p in (J['ombro_d'], J['ombro_e']):
            return 'braco'
        if p in (J['quadril_d'], J['quadril_e']):
            return 'perna'
        if p == J['pescoco']:
            return 'cabeca'
        p = p.parent
    return 'tronco'


# [usuário, 23/12/2026: "Os bonecos quando viram po parecem robos. tem que dar movimeto para eles, um pouco. olhar para os bracos sumindo"]:
# primeiro somem as mãos e os braços (da ponta para o ombro), depois as pernas, o tronco e por último a cabeça (fração do tempo de cada uma)
HORAS = {'braco': (0.0, 0.45), 'perna': (0.30, 0.70), 'tronco': (0.40, 0.85), 'cabeca': (0.55, 1.0)}


def desfaz(objs, ini, fim, grao, semente, J=None):
    """Cada material das peças ganha o 'apagar' animado (ruído contra um limite) na hora da parte do corpo dela, e cada peça solta areia."""
    feitos = {}
    dur = fim - ini
    for o in objs:
        parte = _parte(o, J) if J else 'tronco'
        a, b = HORAS[parte]
        i0, i1 = int(ini + dur * a), int(ini + dur * b)
        if o.type != 'MESH':                                           # cabelo e outras peças que não são malha: somem junto com a cabeça
            if o.type in ('CURVES', 'CURVE'):
                quando = int(ini + dur * 0.75)
                o.hide_render = False
                o.keyframe_insert('hide_render', frame=quando - 1)
                o.hide_render = True
                o.keyframe_insert('hide_render', frame=quando)
            continue
        for i, m in enumerate(o.data.materials):
            if m is None:
                continue
            chave = (m.name, parte)
            if chave not in feitos:
                n = m.copy()
                n.name = m.name + f'_po{semente}_{parte}'
                _apaga(n, i0, i1, parte == 'braco')
                feitos[chave] = n
            o.data.materials[i] = feitos[chave]
        if '_cabelo' in o.name or '_barba' in o.name:                   # o cabelo some junto com a cabeça
            quando = int(ini + dur * 0.75)
            o.hide_render = False
            o.keyframe_insert('hide_render', frame=quando - 1)
            o.hide_render = True
            o.keyframe_insert('hide_render', frame=quando)
        ps = o.modifiers.new('po', 'PARTICLE_SYSTEM').particle_system.settings
        area = max(1.0, o.dimensions.x * o.dimensions.y + o.dimensions.y * o.dimensions.z + o.dimensions.x * o.dimensions.z)
        ps.count = int(min(2500, 160 * area))
        ps.frame_start, ps.frame_end = i0, i1 + 4
        ps.lifetime, ps.lifetime_random = 55, 0.5
        ps.normal_factor, ps.factor_random = 0.6, 0.8
        ps.object_align_factor = (1.5, 0, 1.2)                         # o vento leva para o lado e para cima
        ps.effector_weights.gravity = 0.05
        ps.render_type, ps.instance_object = 'OBJECT', grao
        ps.particle_size, ps.size_random = 0.07, 0.7
        ps.use_rotations = True
        ps.emit_from = 'FACE'
        o.particle_systems[0].seed = semente
        o.show_instancer_for_render = True


def movimento(J, ini, fim, lado=1, semente=1):
    """O boneco percebe: levanta o braço que está sumindo na frente do rosto e olha para ele, depois o outro; treme; os joelhos cedem."""
    r = random.Random(semente)
    dur = fim - ini
    d1, d2 = ('d', 'e') if lado > 0 else ('e', 'd')
    vira = -0.45 if d1 == 'd' else 0.45                                  # a cabeça vira para o lado do braço
    for n in ('ombro_d', 'ombro_e', 'pescoco', 'tronco', 'quadril_d', 'quadril_e'):
        J[n].rotation_mode = 'XYZ'

    def chave(o, idx, pares):
        for f, v in pares:
            o.rotation_euler[idx] = v
            o.keyframe_insert('rotation_euler', index=idx, frame=int(f))
    R_ = math.radians
    chave(J['ombro_' + d1], 0, [(ini - 14, R_(-8)), (ini - 2, R_(-88)), (ini + dur * 0.25, R_(-96)), (ini + dur * 0.45, R_(-90))])
    chave(J['ombro_' + d1], 1, [(ini - 14, 0.0), (ini - 2, R_(-25 if d1 == 'd' else 25))])          # traz a mão para a frente do rosto
    chave(J['ombro_' + d2], 0, [(ini + dur * 0.12, R_(-8)), (ini + dur * 0.25, R_(-70)), (ini + dur * 0.45, R_(-78))])
    chave(J['pescoco'], 2, [(ini - 10, 0.0), (ini + 2, vira), (ini + dur * 0.22, vira), (ini + dur * 0.32, -vira * 0.7), (ini + dur * 0.5, 0.0)])
    chave(J['pescoco'], 0, [(ini - 10, 0.0), (ini + 2, R_(10)), (ini + dur * 0.5, R_(16)), (ini + dur * 0.7, R_(-8))])   # olha para baixo; no fim, para o céu
    tremor = [(ini + k * 3, R_(r.uniform(-2.5, 2.5))) for k in range(int(dur / 3))]                  # treme
    chave(J['tronco'], 1, [(ini - 1, 0.0)] + tremor + [(fim, 0.0)])
    chave(J['tronco'], 0, [(ini - 1, 0.0), (ini + dur * 0.5, R_(-6)), (ini + dur * 0.8, R_(4))])      # recua com susto, depois desaba
    for l in ('d', 'e'):
        chave(J['quadril_' + l], 0, [(ini + dur * 0.3, 0.0), (ini + dur * 0.6, R_(-18))])
    z0 = J['raiz'].location.z
    J['raiz'].keyframe_insert('location', index=2, frame=int(ini + dur * 0.3))
    J['raiz'].location.z = z0 - 0.5
    J['raiz'].keyframe_insert('location', index=2, frame=int(ini + dur * 0.6))
    J['raiz'].location.z = z0


def _apaga(m, ini, fim, de_baixo=False):
    m.use_nodes = True
    m.blend_method = 'HASHED' if hasattr(m, 'blend_method') else None
    nt = m.node_tree
    saida = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    sup = saida.inputs['Surface'].links[0].from_socket if saida.inputs['Surface'].links else None
    if sup is None:
        return
    tc, ru = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeTexNoise')
    ru.inputs['Scale'].default_value = 9.0
    ru.inputs['Detail'].default_value = 6.0
    nt.links.new(tc.outputs['Object'], ru.inputs['Vector'])
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')                        # de cima para baixo: a altura entra junto com o ruído
    nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    soma = nt.nodes.new('ShaderNodeMath')
    soma.operation = 'MULTIPLY_ADD'
    if de_baixo:                                                      # braço: a mão (a ponta de baixo da peça) some primeiro
        inv = nt.nodes.new('ShaderNodeMath')
        inv.operation = 'SUBTRACT'
        inv.inputs[0].default_value = 1.0
        nt.links.new(sep.outputs['Z'], inv.inputs[1])
        nt.links.new(inv.outputs[0], soma.inputs[0])
    else:
        nt.links.new(sep.outputs['Z'], soma.inputs[0])
    soma.inputs[1].default_value = 0.7
    nt.links.new(ru.outputs['Fac'], soma.inputs[2])
    lim = nt.nodes.new('ShaderNodeValue')
    lim.outputs[0].default_value = 2.0
    lim.outputs[0].keyframe_insert('default_value', frame=ini)
    lim.outputs[0].default_value = 0.2
    lim.outputs[0].keyframe_insert('default_value', frame=fim)
    vivo = nt.nodes.new('ShaderNodeMath')
    vivo.operation = 'LESS_THAN'
    nt.links.new(soma.outputs[0], vivo.inputs[0])
    nt.links.new(lim.outputs[0], vivo.inputs[1])
    borda = nt.nodes.new('ShaderNodeMath')                             # a borda que está virando areia
    borda.operation = 'COMPARE'
    nt.links.new(soma.outputs[0], borda.inputs[0])
    nt.links.new(lim.outputs[0], borda.inputs[1])
    borda.inputs[2].default_value = 0.04
    areia = nt.nodes.new('ShaderNodeBsdfDiffuse')
    areia.inputs['Color'].default_value = (0.75, 0.52, 0.26, 1)
    mix_b = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(borda.outputs[0], mix_b.inputs[0])
    nt.links.new(sup, mix_b.inputs[1])
    nt.links.new(areia.outputs[0], mix_b.inputs[2])
    transp = nt.nodes.new('ShaderNodeBsdfTransparent')
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(vivo.outputs[0], mix.inputs[0])
    nt.links.new(transp.outputs[0], mix.inputs[1])
    nt.links.new(mix_b.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], saida.inputs['Surface'])


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    r = random.Random(16)
    mp = MU.mat_muro()
    MU.muro(mp, r)
    MU.chao()
    MU.ceu(cena)
    import gente16 as G16
    rv = G16.rv
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s16')
    os.makedirs(pasta, exist_ok=True)
    grao = _grao()
    faz = {'mumia': lambda n: G16.mumia(n, G16.TONS[0], 1, pega=150), 'mumia2': lambda n: G16.mumia(n, G16.TONS[2], 3, pega=150),
           'zumbi': lambda n: G16.zumbi(n, '#5b6b7a', '#3a3f48', '#7f9a7a', 4, pega=150)}
    for k, (nome, tipo, pos, giro, atraso) in enumerate(MONSTROS):
        antes = set(bpy.data.objects)
        J = faz[tipo](nome)
        rv.modelo('classico', 'classica')
        rv.R.cor_dos_olhos('castanho' if tipo == 'zumbi' else 'vermelho')
        arq = os.path.join(pasta, f'{nome}_0001.png')
        rv.desenhar(rv.POSES['cansado' if tipo != 'zumbi' else 'zumbi'], 0).resize((640, 640)).save(arq)   # cansados e tristes até o fim
        rv.aplicar(J, pasta, nome, 1)
        for n in J['cabeca'].data.materials[0].node_tree.nodes:
            if n.type == 'TEX_IMAGE':
                n.image.source = 'FILE'
        J['raiz'].location = (*pos, MU.altura(*pos))
        J['raiz'].rotation_euler.z = giro
        J['raiz'].scale = (MU.ALTURA_COMUM,) * 3
        MU.tira_picareta(J)
        bpy.context.view_layer.update()
        movimento(J, COMECA + atraso, ACABA - 24 + atraso, (1, -1, 1)[k], k + 1)
        desfaz([o for o in bpy.data.objects if o not in antes], COMECA + atraso, ACABA - 24 + atraso, grao, k + 1, J)
    cam = MU.camera(cena, (2, -141, 5.0), (2, -118, 4.6), 30)
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'GPU'
    cena.cycles.use_denoising = True
    cena.cycles.transparent_max_bounces = 16
    cena.view_settings.view_transform, cena.view_settings.look = 'AgX', 'AgX - Punchy'
    pref = bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type = 'OPTIX'
    pref.get_devices()
    for d in pref.devices:
        d.use = d.type == 'OPTIX'
    cena.frame_start, cena.frame_end = 1, ACABA + 20
    return cena


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--res', default='540x960')
    ap.add_argument('--amostras', type=int, default=24)
    ap.add_argument('--quadros', default='1,40,60,80,100,120')
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    cena = monta()
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    os.makedirs(a.saida, exist_ok=True)
    quero = {int(x) for x in a.quadros.split(',')}
    for f in range(1, max(quero) + 1):                                   # as partículas andam quadro a quadro
        cena.frame_set(f)
        if f not in quero:
            continue
        cena.render.filepath = os.path.join(a.saida, f'q{f:04d}.png')
        bpy.ops.render.render(write_still=True)
        print('OK', f, flush=True)
