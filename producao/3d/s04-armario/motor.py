"""Motor das cenas 3D do Kromo em blocos: o mesmo jeito da cena do armário aprovada, para qualquer lugar.

A história é uma lista de planos em segundos da narração. Cada plano diz o lugar, quem está, onde, o que faz, a cara e a câmera.
Cada lugar roda num Blender próprio; o número do quadro é o da história inteira, então tudo cai na mesma pasta.
Aqui ficam: corpo com mola, rosto vivo, câmera com chicote, três luzes de cinema, climas de luz, textura e tratamento de cor.

Uso: blender -b --python historia.py -- SAIDA --lugar rua [--tempos 5.6,8.2] [--qps 30] [--res 720x1280] [--amostras 24] [--tela ARQ]
"""
import argparse
import json
import math
import os
import random
import subprocess
import sys
import time

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Euler, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
PECAS = os.path.join(RAIZ, 'producao', 'testes', '2026-12-16-bonecos-blocos')
sys.path[:0] = [AQUI, PECAS, os.path.join(RAIZ, 'producao', 'testes', '2026-12-15-kromo-plano-unico'), os.path.join(RAIZ, 'producao', 'testes', '2026-12-15-kromo-r6')]
import blocos as B  # noqa: E402
import acabamento  # noqa: E402
import menina  # noqa: E402
import rosto_vivo as rv  # noqa: E402
import texturas  # noqa: E402
import cena_s04_armario as cs  # noqa: E402

V = Vector
estilo, r6 = B.estilo, B.r6
NARR = os.path.join(RAIZ, 'roteiros', 's04-preso-no-armario', 'narracao')
VOZ = os.path.join(NARR, '02-ana', 'narracao.mp3')                     # --voz PASTA troca a gravação e ajusta todos os tempos (ritmo.py)
FX, FR, W = math.pi / 2, math.pi, -math.pi / 2                      # olhar para +X, +Y e -X (0 = para -Y)

# ---------------------------------------------------------------- peças de cenário


def mat(nome, cor, rug=0.55, **k):
    m = bpy.data.materials.get(nome)
    return m or estilo.mat_cor(nome, cor, rug, **k)


def caixa(nome, tam, centro, m, giro=None, pai=None, chanfro=0.04):
    _conta()
    o = estilo.bloco(nome, tam, centro, m if isinstance(m, dict) else {'frente': m}, pai, chanfro=chanfro)
    if giro:
        o.rotation_euler = giro if isinstance(giro, tuple) else (0, 0, giro)
    return o


def forma(nome, tipo, pos, m, esc=(1, 1, 1), giro=(0, 0, 0), pai=None, **k):
    """Esfera, cilindro, cone ou anel, já liso e com material."""
    f = {'esfera': bpy.ops.mesh.primitive_uv_sphere_add, 'cilindro': bpy.ops.mesh.primitive_cylinder_add, 'cone': bpy.ops.mesh.primitive_cone_add, 'anel': bpy.ops.mesh.primitive_torus_add}[tipo]
    _conta()
    f(location=pos, rotation=giro, **k)
    o = bpy.context.object
    o.name, o.scale = nome, esc
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    if tipo in ('cilindro', 'cone'):
        b = o.modifiers.new('r', 'BEVEL')
        b.width, b.segments, b.limit_method = 0.03, 3, 'ANGLE'
    if pai:
        bpy.context.view_layer.update()
        o.parent = pai
        o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


def copia(o, pos, esc=None, giro=None):
    c = o.copy()
    bpy.context.scene.collection.objects.link(c)
    c.location = pos
    if esc:
        c.scale = esc
    if giro:
        c.rotation_euler = giro
    return c


def prende(o, pai):
    bpy.context.view_layer.update()
    o.parent = pai
    o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


def chave(o, caminho, f):
    o.keyframe_insert(caminho, frame=f)


# ---------------------------------------------------------------- luz por clima

EMIS = []                                                            # (entrada de material que brilha, {clima: força})
LUZES = []                                                           # (luz, {clima: (energia, cor)})


def luz(nome, tipo, pos, alvo, tam, climas, sombra=True, nevoa=1.0):
    """climas = {'dia': (energia, (r, g, b)), ...}; clima que falta = apagada."""
    d = bpy.data.lights.new(nome, tipo)
    if tipo == 'AREA':
        d.size = tam
    elif tipo == 'SUN':
        d.angle = tam
    elif tipo == 'SPOT':
        d.spot_size, d.spot_blend, d.shadow_soft_size = math.radians(tam), 0.5, 0.3
    else:
        d.shadow_soft_size = tam
    d.use_shadow, d.volume_factor = sombra, nevoa
    o = bpy.data.objects.new(nome, d)
    bpy.context.scene.collection.objects.link(o)
    o.location = pos
    o.rotation_euler = (V(alvo) - V(pos)).to_track_quat('-Z', 'Y').to_euler()
    LUZES.append((o, climas))
    return o


CEU = {}                                                             # clima -> (cor do horizonte, cor do alto, força, névoa)
CEUS = {'dia': ((0.66, 0.90, 1.0), (0.10, 0.42, 1.0), 1.35, 0.0), 'tarde': ((1.0, 0.62, 0.36), (0.34, 0.34, 0.80), 1.15, 0.0), 'manha': ((1.0, 0.72, 0.42), (0.16, 0.46, 0.98), 1.1, 0.0),
        'noite': ((0.16, 0.14, 0.42), (0.02, 0.025, 0.12), 0.55, 0.0), 'dentro': ((0.55, 0.62, 0.8), (0.55, 0.62, 0.8), 0.25, 0.005), 'escuro': ((0.10, 0.13, 0.30), (0.05, 0.07, 0.2), 0.16, 0.004)}
CEUS.update({'lampada': CEUS['dentro'], 'manha_c': CEUS['dentro'], 'noite_i': ((0.5, 0.45, 0.6), (0.4, 0.4, 0.7), 0.2, 0.005), 'lanterna': ((0.16, 0.16, 0.42), (0.10, 0.11, 0.34), 0.5, 0.005),
             'noite_c': ((0.16, 0.18, 0.48), (0.09, 0.11, 0.36), 0.25, 0.006)})
NOITE = ('noite', 'escuro', 'lanterna', 'noite_c')


def mundo(cena):
    w = bpy.data.worlds.new('mundo')
    w.use_nodes = True
    nt = w.node_tree
    n, L = nt.nodes.new, nt.links.new
    bg, sai = nt.nodes['Background'], nt.nodes['World Output']
    tc, sp, mr, mx = n('ShaderNodeTexCoord'), n('ShaderNodeSeparateXYZ'), n('ShaderNodeMapRange'), n('ShaderNodeMix')
    mx.data_type = 'RGBA'
    mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = -0.02, 0.62
    L(tc.outputs['Generated'], sp.inputs[0])
    L(sp.outputs['Z'], mr.inputs['Value'])
    L(mr.outputs[0], mx.inputs['Factor'])
    L(mx.outputs[2], bg.inputs['Color'])
    vol = n('ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value, vol.inputs['Anisotropy'].default_value = (1.0, 0.94, 0.86, 1), 0.45
    cena.world = w
    return w, mx, bg, vol, sai


# ---------------------------------------------------------------- corpo com mola (como na cena aprovada)

CANAIS = ('ombro_d', 'ombro_e', 'abre_d', 'abre_e', 'quadril_d', 'quadril_e', 'tronco', 'lado', 'cab', 'vira', 'tomba', 'z')
MOLA = {'ombro_d': (2.9, 0.42), 'ombro_e': (2.6, 0.42), 'abre_d': (2.9, 0.45), 'abre_e': (2.6, 0.45), 'quadril_d': (9, 0.9), 'quadril_e': (9, 0.9), 'tronco': (2.6, 0.55), 'lado': (2.4, 0.5),
        'cab': (3.6, 0.5), 'vira': (3.4, 0.55), 'tomba': (2.8, 0.45), 'z': (14, 0.9)}
# expressões que só esta história usa
rv.POSES.update({
    'dorme': rv._p(cima=-34, baixo=34, s_dentro=96, s_fora=84, s_curva=22, bw=46, btopo=16, bbase=34, bred=0.5, dentes=0, lingua=0.3),
    'vergonha': rv._p(cima=58, baixo=40, dx=34, dy=14, s_dentro=176, s_fora=110, s_curva=10, bw=62, btopo=-16, bbase=18, btorta=26, rubor=1.3, suor=0.7),
    'apaixonado': rv._p(cima=118, baixo=104, larg=118, red=0.6, iris=84, brilho=1, s_dentro=190, s_fora=160, s_curva=30, bw=120, btopo=-40, bbase=96, lingua=0.8, rubor=1),
    'tonto': rv._p(cima=60, baixo=52, iris=34, dx=-20, dy=18, s_dentro=150, s_fora=90, s_sobe_e=40, bw=96, btopo=26, bbase=52, btorta=40, treme=0.5, lingua=0.8),
    'berro': rv._p(cima=104, baixo=-70, larg=112, s_dentro=60, s_fora=170, s_curva=8, s_esp=40, bw=182, btopo=56, bbase=215, bred=0.42, dbaixo=1, lingua=1, treme=0.4, rubor=0.5),
    'choque2': rv._p(cima=160, baixo=146, larg=146, red=0.54, iris=44, pup=0.55, dy=0, s_dentro=226, s_fora=214, s_curva=32, s_esp=28, bw=64, btopo=44, bbase=84, bred=0.5, rubor=0.8),
    'grito2': rv._p(cima=150, baixo=130, larg=142, red=0.55, iris=34, s_dentro=232, s_fora=190, s_curva=20, bw=170, btopo=-10, bbase=215, bred=0.45, lingua=1, dbaixo=0.6)})
JUNTAS = ('raiz', 'tronco', 'pescoco', 'ombro_d', 'ombro_e', 'quadril_d', 'quadril_e')


def ator(em=None, trilha=None, gestos=(), cara=(), pulos=(), olha=(), treme=0.0, fala=None, deita=None, passo=0.95, z=0.0, escala=1.0):
    """em = (x, y, giro) parado, ou trilha = [(t, x, y, giro)]; gestos = [(t, dict(ombro_d=..., ...))]; cara = [(t, expressão)];
    pulos = [(t, duração, altura)]; olha = [(t, dx, dy)]; fala = (t0, t1): a boca segue a voz; deita = giro do corpo inteiro em X."""
    return dict(trilha=trilha or [(0, *em)], gestos=sorted(gestos, key=lambda g: g[0]) or [(0, {})], cara=list(cara) or [(0, 'neutro')], pulos=pulos, olha=list(olha), treme=treme, fala=fala, deita=deita, passo=passo, z=z)


def _alvo(a, t, dist, vel, fase):
    q = dict.fromkeys(CANAIS, 0.0)
    ant = [g for s, g in a['gestos'] if s <= t]
    q.update(ant[-1] if ant else a['gestos'][0][1])
    m = a['passo'] * min(1.0, vel / 5.0)
    s = math.sin(dist / 3.0 * math.pi)
    livre = [1 - min(1.0, abs(q['ombro_' + l])) for l in 'de']
    q['ombro_d'] += m * s * livre[0]
    q['ombro_e'] -= m * s * livre[1]
    q['quadril_d'] += -m * 0.85 * s
    q['quadril_e'] += m * 0.85 * s
    q['lado'] += 0.05 * m * s
    q['tronco'] += 0.05 * m + 0.012 * math.sin(t * 2.6 + fase)
    q['z'] += 0.22 * m * abs(math.cos(dist / 3.0 * math.pi))
    for t0, d, h in a['pulos']:
        u = (t - t0) / d
        if 0 < u < 1:
            q['z'] += 4 * h * u * (1 - u)
            q['quadril_d'] += 0.35 * math.sin(math.pi * u)
            q['quadril_e'] -= 0.35 * math.sin(math.pi * u)
    if a['treme']:
        q['vira'] += a['treme'] * math.sin(t * 52 + fase)
        q['lado'] += a['treme'] * 0.5 * math.sin(t * 47)
    return q


def anima(J, a, f0, f1, qps, fase):
    """Do quadro f0 ao f1. Começa 0,4 s antes (sem gravar), para a mola já entrar em movimento."""
    x, v = None, dict.fromkeys(CANAIS, 0.0)
    dist, ant, dt = 0.0, None, 1 / qps
    for f in range(f0 - round(0.4 * qps), f1 + 1):
        t = (f - 1) * dt
        px, py, giro = cs.trilha(t, a['trilha'])
        vel = math.hypot(px - ant[0], py - ant[1]) / dt if ant else 0.0
        ant = (px, py)
        dist += vel * dt
        alv = _alvo(a, t, dist, vel, fase)
        x = x or dict(alv)
        for c in CANAIS:
            w, z = 2 * math.pi * MOLA[c][0], MOLA[c][1]
            for _ in range(4):
                v[c] += (w * w * (alv[c] - x[c]) - 2 * z * w * v[c]) * dt / 4
                x[c] += v[c] * dt / 4
        if f < f0:
            continue
        for l, s in (('d', 1), ('e', -1)):
            J['ombro_' + l].rotation_euler = (-x['ombro_' + l], s * max(0.0, x['abre_' + l]), 0)
            J['quadril_' + l].rotation_euler = (-x['quadril_' + l], 0, 0)
        J['pescoco'].rotation_euler = (x['cab'], x['tomba'], x['vira'])
        J['tronco'].rotation_euler = (x['tronco'], x['lado'], 0)
        J['raiz'].location = (px, py, a['z'] + max(0.0, x['z']))
        J['raiz'].rotation_euler = (a['deita'] or 0, 0, giro)
        chave(J['raiz'], 'location', f)
        for o in JUNTAS:
            chave(J[o], 'rotation_euler', f)


# ---------------------------------------------------------------- rostos

MODELO = {'ana': ('castanho', ('suave', 'suave')), 'mae_ana': ('castanho', ('suave', 'suave')), 'mae_kromo': ('castanho', ('suave', 'suave')), 'kromo': ('azul', ('classico', 'classica'))}


def envelope(t0, t1, qps):
    import numpy as np
    sr = 16000
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-t', f'{t1 - t0:.3f}', '-i', VOZ, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768
    p = sr // qps
    e = np.array([np.sqrt(np.mean(a[i:i + p] ** 2)) for i in range(0, len(a) - p, p)])
    e = np.convolve(e, np.ones(3) / 3, mode='same')
    return e / (e.max() or 1)


def rostos(J, nome, planos, qps, so, pasta):
    iris, mod = MODELO.get(nome, ('castanho', ('classico', 'classica')))
    guarda = os.path.join(pasta, 'guarda')
    os.makedirs(guarda, exist_ok=True)
    for a in os.listdir(pasta):
        if a.startswith(nome + '_'):
            os.remove(os.path.join(pasta, a))
    fonte = b''.join(open(a, 'rb').read() for a in (rv.__file__, rv.R.__file__))
    import hashlib
    lista, rnd = [], random.Random(len(nome) * 7)
    for p in planos:
        if nome not in p['quem']:
            continue
        a = p['quem'][nome]
        t0, t1 = p['t']
        falas = [(t0 - 1 if i == 0 else t, c, 0.22) for i, (t, c) in enumerate(a['cara'])]
        pis, t = [], t0 + rnd.uniform(0.3, 1.3)
        while t < t1:
            pis.append(t)
            t += rnd.uniform(1.6, 3.2)
        olha = [(t0 - 1, 0, 0), *a['olha']]
        voz = (*a['fala'], envelope(*a['fala'], qps)) if a['fala'] else None
        for f in range(p['f'][0], p['f'][1] + 1):
            if so and f not in so:
                continue
            t = (f - 1) / qps
            q = rv.numeros(t, falas, pis, olha, voz, qps)
            fase = int(t * 15) if q['treme'] > 0.1 or q['lagrima'] > 0.2 or q['suor'] > 0.1 else 0
            h = hashlib.md5(fonte + repr((sorted(q.items()), fase, iris, mod)).encode()).hexdigest()
            lista.append((f, (q, fase, iris, os.path.join(guarda, h + '.png'), mod), os.path.join(pasta, f'{nome}_{f:05d}.png')))
    return lista


# ---------------------------------------------------------------- câmera e luzes de cinema

SAI, ENTRA, GRAUS = 0.10, 0.17, 34


def plano(t0, t1, lugar, cam, mira, lente=(24, 26), giro=(0, 0), luz=250, sai=1, curva='suave', clima='dia', quem=None, segue=None, soco=(), acao=None, foco=0.0, treme=0.0, nome='', entra=True):
    """cam e mira = (começo, fim); segue = nome de quem a câmera acompanha; soco = [(t, quanto)] de zoom; acao(f, t) mexe nos objetos."""
    return dict(t=(t0, t1), lugar=lugar, cam=[V(p) for p in cam], mira=[V(p) for p in mira], lente=lente, giro=giro, luz=luz, sai=sai, curva=curva, clima=clima, quem=quem or {}, segue=segue, soco=soco, acao=acao,
                foco=foco, treme=treme, nome=nome, entra=entra)


def _soco(t, lista):
    s = 0.0
    for t0, a in lista:
        d = t - t0
        if 0 <= d < 0.08:
            s += a * cs.suave(d / 0.08)
        elif 0.08 <= d < 0.78:
            s += a * (1 - cs.suave((d - 0.08) / 0.7))
    return s


def camera(cena, historia, meus, qps):
    cd = bpy.data.cameras.new('cam')
    cd.sensor_fit, cd.sensor_width, cd.sensor_height = 'VERTICAL', 36, 36
    cd.clip_start, cd.clip_end = 0.05, 400
    cd.dof.use_dof, cd.dof.aperture_fstop = True, 4.0
    cam = bpy.data.objects.new('cam', cd)
    cena.collection.objects.link(cam)
    cena.camera = cam
    nova = {}
    for nome, tam, sombra in (('cine_apoio', 2.4, False), ('cine_principal', 1.8, True), ('cine_contraluz', 1.4, False)):
        d = bpy.data.lights.new(nome, 'AREA')
        d.size, d.use_shadow, d.volume_factor = tam, sombra, 0.0
        nova[nome] = bpy.data.objects.new(nome, d)
        cena.collection.objects.link(nova[nome])
    cores = {'cine_principal': ((1.0, 0.86, 0.68), (0.5, 0.64, 1.0)), 'cine_contraluz': ((0.62, 0.80, 1.0), (0.45, 0.55, 1.0)), 'cine_apoio': ((1.0, 0.93, 0.84), (0.7, 0.78, 1.0))}
    ant_l = {}
    for p in meus:
        k = historia.index(p)
        f0, f1 = p['f']
        t0, t1 = p['t']
        ant = None
        for f in range(f0, f1 + 1):
            t = (f - 1) / qps
            u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
            e = 0.82 * (1 - (1 - min(1.0, u / 0.3)) ** 3) + 0.18 * u if p['curva'] == 'bate' else 0.35 * u + 0.65 * cs.suave(u)
            b = V((*cs.trilha(t, p['quem'][p['segue']]['trilha'])[:2], p['quem'][p['segue']]['z'])) if p['segue'] else V()
            loc, mira = b + p['cam'][0].lerp(p['cam'][1], e), b + p['mira'][0].lerp(p['mira'][1], e)
            lente = p['lente'][0] + (p['lente'][1] - p['lente'][0]) * e
            gx = gy = 0.0
            if k + 1 < len(historia) and t1 - t < SAI:
                a = math.radians(GRAUS) * (1 - (t1 - t) / SAI) ** 2
                gx, gy = (a, 0) if p['sai'] == 'cima' else (0, -p['sai'] * a)
            if k and p['entra'] and t - t0 < ENTRA:
                a = math.radians(GRAUS) * (1 - (t - t0) / ENTRA) ** 3
                s = historia[k - 1]['sai']
                gx, gy = (-a, 0) if s == 'cima' else (0, s * a)
            tp, ty = cs.tremor(t, 0.35)
            rolo = math.radians(p['giro'][0] + (p['giro'][1] - p['giro'][0]) * e)
            m = cs.mirar(loc, mira).to_matrix() @ Euler((gx + tp + p['treme'] * math.sin(t * 61), gy + ty + p['treme'] * math.sin(t * 53), rolo)).to_matrix()
            rot = m.to_euler('XYZ', ant) if ant else m.to_euler('XYZ')
            ant = rot.copy()
            cam.location, cam.rotation_euler = loc, rot
            cd.lens = lente * (1 + _soco(t, p['soco']))
            cd.dof.focus_distance = max(0.5, (mira - loc).length - p['foco'])
            for o, c in ((cam, 'location'), (cam, 'rotation_euler'), (cd, 'lens'), (cd.dof, 'focus_distance')):
                chave(o, c, f)
            mt = rot.to_matrix()
            dr, ci, tr = mt @ V((1, 0, 0)), V((0, 0, 1)), mt @ V((0, 0, 1))
            tr = V((tr.x, tr.y, 0)).normalized()
            noite = p['clima'] in NOITE
            for nome, desl, q in (('cine_apoio', None, 0.38), ('cine_principal', -dr * 2.6 + ci * 2.3 + tr * 2.4, 1.7), ('cine_contraluz', dr * 2.2 + ci * 2.6 - tr * 2.6, 2.4)):
                o = nova[nome]
                if desl is None:
                    o.location, d = loc + dr * 0.5 + ci * 1.1, mira - loc
                else:
                    o.location, d = mira + desl, -desl
                qt = d.to_track_quat('-Z', 'Y')
                o.rotation_euler = qt.to_euler('XYZ', ant_l[nome]) if nome in ant_l else qt.to_euler()
                ant_l[nome] = o.rotation_euler.copy()
                o.data.energy, o.data.color = p['luz'] * q * (1.15 if p['clima'] == 'lanterna' else 0.8 if p['clima'] == 'noite_c' else 0.55 if noite else 1.0), cores[nome][noite]
                for dono, c in ((o, 'location'), (o, 'rotation_euler'), (o.data, 'energy'), (o.data, 'color')):
                    chave(dono, c, f)
    return cam


# ---------------------------------------------------------------- rodar


def climas(cena, meus, w):
    _, mx, bg, vol, sai = w
    densa = any((CEU.get(p['clima']) or CEUS[p['clima']])[3] for p in meus)
    if densa:
        cena.world.node_tree.links.new(vol.outputs['Volume'], sai.inputs['Volume'])
    for p in meus:
        hor, alto, forca, nevoa = CEU.get(p['clima']) or CEUS[p['clima']]
        f = p['f'][0]
        for s, v in ((mx.inputs[6], (*hor, 1)), (mx.inputs[7], (*alto, 1)), (bg.inputs['Strength'], forca), (vol.inputs['Density'], nevoa)):
            s.default_value = v
            s.keyframe_insert('default_value', frame=f)
        for s, c in EMIS:
            s.default_value = c.get(p['clima'], 0.0)
            s.keyframe_insert('default_value', frame=f)
        for o, c in LUZES:
            e, cor = c.get(p['clima'], (0.0, (1, 1, 1)))
            o.data.energy, o.data.color = e, cor
            chave(o.data, 'energy', f)
            chave(o.data, 'color', f)


def segura_cortes(meus):
    """No último quadro de cada plano, tudo fica parado até o próximo: sem isso um plano borra no outro."""
    fins = {p['f'][1] for p in meus}
    for grupo in (bpy.data.objects, bpy.data.cameras, bpy.data.lights, bpy.data.worlds, bpy.data.node_groups, bpy.data.materials):
        for d in grupo:
            for dono in (d, getattr(d, 'node_tree', None)):
                if dono and getattr(dono, 'animation_data', None) and dono.animation_data.action:
                    for fc in r6.curvas(dono):
                        poucos = len(fc.keyframe_points) <= len(meus) + 1 and grupo not in (bpy.data.objects, bpy.data.cameras)
                        for kp in fc.keyframe_points:
                            if poucos or round(kp.co.x) in fins:
                                kp.interpolation = 'CONSTANT'


MONTANDO = {'sim': False, 'n': 0}


def cenario(liga):
    """Guarda o que já foi montado numa coleção fora da conta: senão cada peça nova recalcula a cena inteira. liga = True põe tudo de volta."""
    cena, nome = bpy.context.scene, 'cenario'
    col = bpy.data.collections.get(nome)
    if not col:
        col = bpy.data.collections.new(nome)
        cena.collection.children.link(col)
    if not liga:
        bpy.context.view_layer.update()
        for o in list(cena.collection.objects):
            col.objects.link(o)
            cena.collection.objects.unlink(o)
    bpy.context.view_layer.layer_collection.children[nome].exclude = not liga


SIMPLES = {'BEVEL', 'SOLIDIFY', 'SUBSURF', 'WEIGHTED_NORMAL'}


def cozinha():
    """Grava na malha as bordas arredondadas e as espessuras, que eram recalculadas em todo quadro. A forma não muda (conferido em 17/12)."""
    bpy.context.view_layer.update()
    dg, pares, feitas = bpy.context.evaluated_depsgraph_get(), [], {}
    for o in bpy.context.view_layer.objects:
        if o.type != 'MESH' or not o.modifiers or {m.type for m in o.modifiers} - SIMPLES or o.data.shape_keys:
            continue
        if o.animation_data and any('modifiers' in fc.data_path for fc in r6.curvas(o)):
            continue
        c = (o.data.name, tuple(m and (m.type, *(repr(getattr(m, k)) for k in ('width', 'segments', 'thickness', 'render_levels', 'offset', 'material_offset', 'use_flip_normals') if hasattr(m, k))) for m in o.modifiers))
        if c not in feitas:
            feitas[c] = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        pares.append((o, feitas[c]))
    for o, me in pares:
        o.data = me
        o.modifiers.clear()
    print(f'peças com a forma gravada: {len(pares)}', flush=True)


def _conta():
    MONTANDO['n'] += 1
    if MONTANDO['sim'] and MONTANDO['n'] % 40 == 0:
        cenario(False)


def roda(historia, lugares):
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--lugar', required=True)
    ap.add_argument('--tempos')
    ap.add_argument('--planos', help='nomes ou números (a partir de 0) separados por vírgula')
    ap.add_argument('--qps', type=int, default=30)
    ap.add_argument('--res', default='540x960')
    ap.add_argument('--amostras', type=int, default=24)
    ap.add_argument('--tela')
    ap.add_argument('--voz', help='pasta da gravação dentro de narracao/, com narracao.mp3 e palavras.json')
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    qps = a.qps
    if a.voz:
        global VOZ
        import ritmo
        VOZ = os.path.join(NARR, a.voz, 'narracao.mp3')
        r = ritmo.Ritmo(os.path.join(NARR, '02-ana', 'palavras.json'), os.path.join(NARR, a.voz, 'palavras.json'))
        print(f'voz {a.voz}: {r.iguais:.0%} das palavras iguais')
        historia = [r.plano(p) for p in historia]
    historia = sorted(historia, key=lambda p: p['t'][0])
    for k, p in enumerate(historia):
        fim = historia[k + 1]['t'][0] if k + 1 < len(historia) and abs(historia[k + 1]['t'][0] - p['t'][1]) < 0.2 else p['t'][1]
        p['f'] = (round(p['t'][0] * qps) + 1, max(round(p['t'][0] * qps) + 1, round(fim * qps)))
    meus = [p for p in historia if p['lugar'] == a.lugar]
    if a.planos:
        quer = a.planos.split(',')
        meus = [p for p in meus if p['nome'] in quer or str(historia.index(p)) in quer]
    so = {round(float(x) * qps) + 1 for x in a.tempos.split(',')} if a.tempos else None
    if so:
        meus = [p for p in meus if any(p['f'][0] <= f <= p['f'][1] for f in so)]
    assert meus, 'nenhum plano neste lugar'
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cena = bpy.context.scene
    cs.QPS, cs.N, cs.DUR, cs.APAGA = qps, 99999, 999.0, 9999.0
    cs.motor(cena, a.amostras)
    L, A = (int(v) for v in a.res.split('x'))
    cena.render.resolution_x, cena.render.resolution_y, cena.render.resolution_percentage = L, A, 100
    cena.render.fps = qps
    cena.render.use_persistent_data = os.environ.get('GUARDA', '0') == '1'     # medido em 17/12: guardar a cena entre os quadros não ajudou
    cena.render.motion_blur_shutter = 0.5 * qps / 30 * (0.95 if qps > 30 else 1)
    cena.frame_start, cena.frame_end = 1, 99999
    cs.ajustar(cena.render.image_settings, file_format='PNG', color_mode='RGB', color_depth='8')
    w = mundo(cena)
    MONTANDO['sim'] = True
    lugares[a.lugar](cena)
    MONTANDO['sim'] = False
    texturas.vestir_cenario()
    pref = bpy.context.preferences.edit
    pref.keyframe_new_interpolation_type = 'LINEAR'
    cenario(False)
    nomes = sorted({n for p in meus for n in p['quem']})
    J = {n: lugares['quem'][n](nome=n) for n in nomes}
    if 'mostra' in lugares:
        lugares['mostra'](J, meus)
    cenario(True)
    if os.environ.get('COZINHA', '1') == '1':
        cozinha()
    for k, n in enumerate(nomes):
        for p in meus:
            if n in p['quem']:
                anima(J[n], p['quem'][n], *p['f'], qps, k * 1.7)
            else:
                J[n]['raiz'].location = (500 + 20 * k, 500, 0)
                for f in p['f']:
                    chave(J[n]['raiz'], 'location', f)
    camera(cena, historia, meus, qps)
    climas(cena, meus, w)
    os.makedirs(a.saida, exist_ok=True)
    json.dump([(p['nome'], p['lugar'], *p['t']) for p in historia], open(os.path.join(a.saida, 'planos.json'), 'w', encoding='utf-8'))
    ctx = dict(J=J, cena=cena, qps=qps)
    for p in meus:
        if p['acao']:
            for f in range(p['f'][0], p['f'][1] + 1):
                p['acao'](ctx, f, (f - 1) / qps)
    segura_cortes(meus)
    pref.keyframe_new_interpolation_type = 'BEZIER'
    if a.tela:
        return tela(cena, meus, J, qps, a.tela)
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s04-' + a.lugar + os.environ.get('FILA', ''))
    lista = []
    for n in nomes:
        lista += rostos(J[n], n, meus, qps, so, pasta)
    rv.desenhar_todos(lista, pasta)
    for n in nomes:
        rv.aplicar(J[n], pasta, n, 99998)
        acabamento.pele_e_olhos(J[n])
    e = cena.eevee
    for k, v in (('fast_gi_distance', 4.0), ('shadow_ray_count', 2), ('shadow_step_count', 8), ('shadow_pool_size', '1024')):
        if hasattr(e, k):
            setattr(e, k, v)
    cs.pos(cena)
    acabamento.tratamento(cena)
    os.makedirs(a.saida, exist_ok=True)
    ini, n = time.time(), 0
    for p in meus:
        for f in sorted(so) if so else range(p['f'][0], p['f'][1] + 1):
            if so and not p['f'][0] <= f <= p['f'][1]:
                continue
            arq = os.path.join(os.path.abspath(a.saida), f't{(f - 1) / qps:06.2f}.png' if so else f'q{f:05d}.png')
            if not so and os.path.exists(arq) and os.path.getsize(arq):
                continue
            cena.frame_set(f)
            cena.render.filepath = arq
            bpy.ops.render.render(write_still=True)
            n += 1
    print(f'total: {n} quadros em {time.time() - ini:.0f} s', flush=True)


def tela(cena, meus, J, qps, arq):
    """Onde cada rosto está na tela, para os grafismos."""
    out = {}
    for p in meus:
        for f in range(p['f'][0], p['f'][1] + 1):
            cena.frame_set(f)
            d = {}
            for n in p['quem']:
                c = world_to_camera_view(cena, cena.camera, J[n]['cabeca'].matrix_world.translation)
                if c.z > 0 and -0.3 < c.x < 1.3 and -0.3 < c.y < 1.3:
                    d[n] = [round(c.x, 4), round(1 - c.y, 4)]
            out[f] = d
    json.dump(out, open(arq, 'w'))
