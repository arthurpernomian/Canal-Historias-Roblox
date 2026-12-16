"""Os lugares do Short S09 em 3D: o lago (margem, cais, pedalinho e a ilha ao longe), a ilha por dentro, a praça, a padaria e as vidas.

O que aparece só em alguns planos fica em GRUPOS[nome]; quem diz onde é a lista MOSTRA da história. OBJ guarda o que os planos mexem.
"""
import math
import random

import bpy
from mathutils import Vector

import gente as G
import motor as M
import objetos as Ob
from lugares import OBJ, arvore, casa, janela, moita, nuvem
from motor import caixa, copia, forma, luz, mat, prende, texturas

V = Vector
cs = M.cs
GRUPOS = {}
texturas.REGRAS = (('areia', texturas._concreto), ('pao', texturas._concreto), ('lua_chao', texturas._concreto), ('tabua', lambda m: texturas._madeira(m, 0, 0.6)), *texturas.REGRAS)

M.CEUS.update({
    'sonho': ((1.0, 0.36, 0.72), (0.10, 0.05, 0.42), 0.75, 0.0), 'dia_i': M.CEUS['dia'], 'noite_l': ((0.34, 0.22, 0.78), (0.02, 0.04, 0.22), 0.62, 0.0),
    'aurora': ((1.0, 0.56, 0.34), (0.30, 0.42, 0.95), 1.05, 0.0), 'padaria': ((0.85, 0.78, 0.66), (0.85, 0.78, 0.66), 0.42, 0.004),
    'lua': ((0.02, 0.02, 0.07), (0.005, 0.005, 0.03), 0.6, 0.0), 'parque_c': ((1.0, 0.60, 0.34), (0.24, 0.30, 0.90), 1.1, 0.0), 'campo_c': M.CEUS['dia'], 'palco_c': ((0.12, 0.03, 0.22), (0.03, 0.01, 0.10), 0.4, 0.004),
    'posse': M.CEUS['dia'], 'quintal_c': M.CEUS['dia'], 'cama_c': ((1.0, 0.40, 0.74), (0.12, 0.06, 0.48), 0.8, 0.0)})
M.NOITE = (*M.NOITE, 'noite_l', 'lua')


def grupo(nome, fz):
    """Guarda as malhas e luzes criadas por fz, para aparecerem só nos planos de MOSTRA[...]."""
    antes = set(bpy.data.objects)
    r = fz()
    GRUPOS.setdefault(nome, []).extend(o for o in bpy.data.objects if o not in antes and o.type in ('MESH', 'LIGHT'))
    return r


def girado(fz, pos, ang):
    """Monta fz em volta da origem e leva para pos, girado."""
    antes = set(bpy.data.objects)
    fz()
    e = M.r6.vazio('girado', (0, 0, 0))
    for o in set(bpy.data.objects) - antes:
        if o is not e and not o.parent:
            prende(o, e)
    e.location, e.rotation_euler = pos, (0, 0, ang)
    return e


# ---------------------------------------------------------------- peças

def agua(cor='#1580c8', z=-0.7, tam=700, pos=(0, 0)):
    """Água com ondinhas que andam com o tempo."""
    m = bpy.data.materials.get('agua' + cor)
    if not m:
        m = mat('agua' + cor, cor, 0.07, relevo=False)
        nt = m.node_tree
        b = nt.nodes['Principled BSDF']
        b.inputs['Coat Weight'].default_value = 0.4
        n, L = nt.nodes.new, nt.links.new
        p = n('ShaderNodeNewGeometry').outputs['Position']
        mp = n('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (0.55, 0.9, 1)
        L(p, mp.inputs[0])
        r1, r2, so, bp = n('ShaderNodeTexNoise'), n('ShaderNodeTexNoise'), n('ShaderNodeMath'), n('ShaderNodeBump')
        for r, e, v in ((r1, 0.55, 0.45), (r2, 2.1, 0.9)):
            r.noise_dimensions = '4D'
            r.inputs['Scale'].default_value, r.inputs['Detail'].default_value = e, 2
            L(mp.outputs[0], r.inputs['Vector'])
            d = r.inputs['W'].driver_add('default_value').driver
            d.expression = f'frame*{v / cs.QPS:.5f}'
        so.operation, so.inputs[1].default_value = 'MULTIPLY_ADD', 0.35
        L(r2.outputs['Fac'], so.inputs[0])
        L(r1.outputs['Fac'], so.inputs[2])
        L(so.outputs[0], bp.inputs['Height'])
        bp.inputs['Strength'].default_value, bp.inputs['Distance'].default_value = 0.5, 0.5
        L(bp.outputs[0], b.inputs['Normal'])
        rp = n('ShaderNodeValToRGB')                                    # crista mais clara
        c = M.estilo.lin(cor)
        e = rp.color_ramp.elements
        e[0].position, e[0].color = 0.42, (*(v * 0.55 for v in c), 1)
        e[1].position, e[1].color = 0.80, (*(min(1, v * 1.7 + 0.06) for v in c), 1)
        L(so.outputs[0], rp.inputs[0])
        L(rp.outputs[0], b.inputs['Base Color'])
    caixa('agua', (tam, tam, 0.2), (*pos, z - 0.1), m, chanfro=0)
    return m


def brilha(m, climas):
    """A força do brilho de um material muda com o clima."""
    M.EMIS.append((m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], climas))
    return m


NOITES = {'sonho': 1.0, 'noite_l': 1.0, 'cama_c': 1.0, 'dia': 0.35, 'dia_i': 0.3, 'aurora': 0.45, 'tarde': 0.6}


def _mb(nome, cor, f, rug=0.6):
    m = bpy.data.materials.get(nome)
    return m or brilha(mat(nome, cor, rug, emissao=f, relevo=False), {k: f * v for k, v in NOITES.items()})


COPAS = (('#25d6c8', '#7af5e4'), ('#ff6fb8', '#ffb0dc'), ('#9a6bff', '#cdb0ff'), ('#ffb62e', '#ffe08a'))


def arvore_magica(x, y, alt=9.0, k=0, esc=1.0, z=0.0):
    """Árvore de sonho: tronco torto e copa de nuvem que brilha, com lanterninhas penduradas."""
    r = random.Random(k * 7 + 1)
    tr, (c1, c2) = mat('tronco_m', '#5a3a6a', 0.85), COPAS[k % 4]
    pts = [V((x + 0.5 * esc * math.sin(i * 0.8 + k), y, z + alt * 0.72 * i / 6)) for i in range(7)]
    for i in range(6):
        a, b = pts[i], pts[i + 1]
        o = forma('tronco_m', 'cone', (a + b) / 2, tr, vertices=14, radius1=(0.75 - 0.07 * i) * esc, radius2=(0.68 - 0.07 * i) * esc, depth=(b - a).length * 1.12)
        o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()
    for i in range(9):
        a, d = i * 2.4, r.uniform(0.2, 2.1) * esc * (i > 0)
        t = r.uniform(1.3, 2.1) * esc
        forma('copa_m', 'esfera', (pts[-1].x + d * math.cos(a), y + d * 0.8 * math.sin(a), z + alt * 0.78 + r.uniform(-0.3, 1.8) * esc), _mb(f'copa_{k % 4}_{i % 2}', (c1, c2)[i % 2], (0.42, 0.65)[i % 2]), (1, 1, 0.82), radius=t, segments=24, ring_count=14)
    for i in range(4):
        a = i * 1.7 + k
        p = V((pts[-1].x + 2.1 * esc * math.cos(a), y + 1.7 * esc * math.sin(a), z + alt * 0.62 - r.uniform(0, 1.0)))
        forma('fio_m', 'cilindro', p + V((0, 0, 0.7)), tr, vertices=6, radius=0.025, depth=1.4)
        forma('lanterna_m', 'esfera', p, _mb('lanterna_m' + c2, c2, 5.0, 0.3), radius=0.17 * esc, segments=14, ring_count=8)


def nuvem_sonho(x, y, z, esc=1.0, k=0, nome='nuvem_s'):
    """A nuvem de sonho: bolas cor-de-rosa e lilás que brilham. Devolve o vazio que carrega tudo."""
    r = random.Random(k + 11)
    e = M.r6.vazio(nome, (x, y, z))
    cor = (('#ff9ad2', 0.75), ('#c9a0ff', 0.7), ('#ffe0f4', 0.95), ('#9adfff', 0.7))
    for i in range(11):
        a, d = i * 2.4, (i / 10) ** 0.6
        c, f = cor[(i + k) % 4]
        forma(nome, 'esfera', (x + 2.3 * esc * d * math.cos(a), y + 0.9 * esc * d * math.sin(a), z + (0.5 * math.sin(a * 1.3) + 0.35 * (1 - d)) * esc), _mb('nuvem_s' + c, c, f, 0.9), (1.15, 0.9, 0.82), pai=e, radius=r.uniform(0.75, 1.25) * esc * (1.15 - 0.45 * d), segments=24, ring_count=14)
    return e


def estrelinhas(n, caixa_, tam=0.16, semente=3, cores=('#fff2b0', '#ffc8ea', '#b0f4ff')):
    """Brilhos que boiam. OBJ['brilhos'] recebe todos."""
    r = random.Random(semente)
    moldes = [forma(f'brilho_m{i}', 'esfera', (0, 0, -400), _mb('brilho_m' + c, c, 9.0, 0.3), radius=tam, segments=8, ring_count=6) for i, c in enumerate(cores)]
    for k in range(n):
        p = V([r.uniform(caixa_[2 * i], caixa_[2 * i + 1]) for i in range(3)])
        q = r.uniform(0.4, 1.2)
        o = copia(moldes[k % 3], p, (q, q, q))
        o['p'] = tuple(p)
        OBJ.setdefault('brilhos', []).append(o)


def ceu_estrelado(n=240, centro=(0, 0), raio=230, climas=None):
    r = random.Random(7)
    m = mat('estrela_m', '#ffffff', 0.5, emissao=7.0)
    brilha(m, climas or {'sonho': 6.0, 'noite_l': 7.0, 'lua': 8.0, 'cama_c': 6.0})
    molde = forma('estrela', 'esfera', (0, 0, -300), m, radius=0.40, segments=8, ring_count=6)
    for _ in range(n):
        a, e, q = r.uniform(0, 2 * math.pi), math.asin(r.uniform(0.06, 1.0)), r.uniform(0.5, 1.5)
        copia(molde, V((centro[0], centro[1], 0)) + V((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * raio, (q, q, q))


def cisne():
    """O pedalinho de cisne, de frente para -Y. Os bancos ficam em x = -1,15 e 1,15; acordado ou dormindo (pálpebras)."""
    e = M.r6.vazio('cisne', (0, 0, 0))
    br, la, pr, az = mat('plast_cisne', '#fbfbf8', 0.3), mat('plast_bico', '#ff8a1e', 0.35), mat('plast_preto', '#17181c', 0.3), mat('plast_banco', '#2fb6d8', 0.45)
    forma('cisne_casco', 'esfera', (0, 0.2, 0.15), br, (2.9, 4.3, 1.25), pai=e, radius=1.0, segments=56, ring_count=28)
    caixa('cisne_piso', (4.2, 4.6, 0.3), (0, 0.3, 1.0), az, pai=e, chanfro=0.12)
    caixa('cisne_banco', (4.3, 1.5, 0.75), (0, 0.8, 1.45), az, pai=e, chanfro=0.2)
    caixa('cisne_encosto', (4.3, 0.45, 2.1), (0, 1.85, 2.3), az, pai=e, chanfro=0.2)
    for s in (-1, 1):
        for k in range(3):                                              # asas em camadas
            forma('cisne_asa', 'esfera', (s * (2.55 + 0.10 * k), 0.8 + 0.65 * k, 1.15 + 0.32 * k), br, (0.36, 2.0 - 0.28 * k, 0.95 - 0.16 * k), giro=(0.18 + 0.1 * k, 0, 0), pai=e, radius=1.0, segments=32, ring_count=16)
    forma('cisne_rabo', 'cone', (0, 4.1, 1.5), br, (1, 0.5, 1), giro=(-0.9, 0, 0), pai=e, vertices=32, radius1=0.95, radius2=0.15, depth=2.0)
    pesc = [(0, -2.9, 0.6), (0, -3.7, 1.5), (0, -3.8, 2.6), (0, -3.35, 3.6), (0, -3.15, 4.4), (0, -3.5, 5.1)]
    cab = M.r6.vazio('cisne_cabeca', (0, -3.8, 1.6), e)
    q = G.E.passa([V(p) for p in pesc], 22)
    for i, p in enumerate(q):
        forma('cisne_pescoco', 'esfera', tuple(p), br, pai=cab, radius=0.62 - 0.012 * i, segments=24, ring_count=12)
    forma('cisne_cab', 'esfera', (0, -3.75, 5.25), br, (0.9, 1.15, 0.88), pai=cab, radius=0.72, segments=36, ring_count=18)
    forma('cisne_bico', 'cone', (0, -4.85, 5.08), la, (1, 0.62, 1), giro=(math.pi / 2 + 0.12, 0, 0), pai=cab, vertices=32, radius1=0.36, radius2=0.10, depth=1.1)
    forma('cisne_bico2', 'esfera', (0, -4.42, 5.34), pr, (1, 1, 0.8), pai=cab, radius=0.2)
    for s in (-1, 1):
        def aberto(s=s):
            forma('cisne_olho', 'esfera', (s * 0.50, -4.12, 5.45), pr, (0.6, 1, 1.25), pai=cab, radius=0.17)
            forma('cisne_luz', 'esfera', (s * 0.60, -4.19, 5.53), mat('plast_moldura', '#fbfbf7', 0.4), pai=cab, radius=0.055)
        grupo('cisne_acordado', aberto)

        def fechado(s=s):
            forma('cisne_palpebra', 'anel', (s * 0.545, -4.12, 5.50), pr, (0.35, 1, 1), giro=(0, math.pi / 2, 0), pai=cab, major_radius=0.17, minor_radius=0.04)
        grupo('cisne_dormindo', fechado)
    OBJ['cisne'], OBJ['cisne_cabeca'] = e, cab
    # respingos: gotas que pulam quando ele bate na água
    OBJ['respingo'] = [forma('respingo', 'esfera', (500, 500, -50), mat('agua_gota', '#bfeaff', 0.08, relevo=False), radius=0.14 + 0.05 * (k % 4), segments=12, ring_count=8) for k in range(34)]
    return e


def morros(y, n=9, cor='#3f9a4a', larg=60, semente=2, z=-6):
    r = random.Random(semente)
    for k in range(n):
        x = (k - (n - 1) / 2) * larg * 0.62 + r.uniform(-9, 9)
        forma('morro', 'esfera', (x, y + r.uniform(-12, 12), z), mat('grama_morro' + cor, cor, 0.95), (larg * 0.55, 24, r.uniform(16, 30)), radius=1.0, segments=40, ring_count=20)


def ilha_longe(x, y):
    """A ilha vista de longe: areia, mato, árvores que brilham e a nuvem de sonho em cima."""
    forma('ilha_areia', 'esfera', (x, y, -1.4), mat('areia', '#f2d48e', 0.95), (21, 15, 2.6), radius=1.0, segments=64, ring_count=24)
    forma('ilha_mato', 'esfera', (x, y + 1, -0.8), mat('grama_ilha', '#2fae8c', 0.95), (17, 12, 5.0), radius=1.0, segments=64, ring_count=24)
    for k, (dx, dy, a) in enumerate(((-11, 0, 9), (-6, -4, 11), (-2.5, 3, 14), (3, -3, 12), (7.5, 2, 13), (11.5, -1, 9), (0.5, -7, 8))):
        arvore_magica(x + dx, y + dy, a, k, 1.35, 2.0 if abs(dx) < 9 else 0.8)
    OBJ['nuvem_ilha'] = nuvem_sonho(x, y, 30, 4.2, 1, 'nuvem_i')
    estrelinhas(90, (x - 18, x + 18, y - 10, y + 6, 4, 42), 0.30)


# ---------------------------------------------------------------- o lago

ILHA = (0, 92)


def lago(cena):
    agua()
    caixa('grama', (160, 60, 1.6), (0, -30.5, -0.8), mat('grama', '#5fc22c', 0.9), chanfro=0.3)
    caixa('areia_m', (160, 7, 1.2), (0, 2.6, -0.85), mat('areia', '#f2d48e', 0.95), (-0.09, 0, 0), chanfro=0.2)
    caixa('calcada', (160, 5, 0.3), (0, -8, -0.02), mat('calcada', '#d9d2c8', 0.8))
    tb, ps = mat('tabua_cais', '#b07a46', 0.7), mat('tabua_poste', '#7d5430', 0.8)
    for k in range(17):
        caixa('cais', (4.6, 1.12, 0.22), (10, -1.2 + 1.2 * k, 0.28), tb, 0.01 * (k % 3 - 1), chanfro=0.04)
    for k in range(5):
        for s in (-1, 1):
            caixa('cais_p', (0.45, 0.45, 3.0), (10 + s * 2.2, 0.4 + 4.4 * k, -0.1), ps)
    ilha_longe(*ILHA)
    morros(250, 9, '#4a9a86', 80)
    morros(-120, 7, '#4fae3a', 60, 5)
    for k, (x, y, c, t, p) in enumerate(((-22, -22, '#ffd257', '#e8772e', '#2f7de1'), (-9, -24, '#f29ac0', '#8a4fc8', '#ffd23a'), (5, -22, '#8fd0f5', '#e8433a', '#f7f5f3'), (18.5, -24, '#a5dd4a', '#f0842e', '#e8433a'), (32, -22, '#f7f0dc', '#2f7de1', '#e8772e'))):
        girado(lambda: casa(0, 0, c, t, p, f'casa_l{k}'), (x, y, 0), math.pi)
    for x, y, a, s in ((-17, -13, 8, 1), (24, -13, 8.5, 2), (-30, -4, 8, 3), (17, -3, 7.5, 4), (-13.5, -2, 7.5, 5), (34, -6, 9, 6)):
        arvore(x, y, a, s, 1.3)
    for x, y, s, c in ((-8.5, -1.2, 1, '#ff7aa8'), (4.6, -2.2, 2, '#ffd23a'), (14.8, -1.4, 3, '#ff9a3a'), (-20, -2, 4, '#ffd23a')):
        moita(x, y, 0, 1.0, s, c)
    for k, (x, y, z, e) in enumerate(((-60, 210, 60, 2.6), (70, 220, 70, 3.0), (-22, 240, 92, 2.6), (40, -100, 44, 2.0), (-44, -90, 40, 1.8))):
        nuvem(x, y, z, e, k)
    cisne()
    OBJ['rolo_cai'] = Ob.rolo('rolo_cai')
    OBJ['rolo_cai'].location = (500, 500, 0)
    grupo('noite', ceu_estrelado)
    grupo('noite', lambda: forma('lua', 'esfera', (-46, 190, 92), brilha(mat('lua_m', '#fff3c4', 0.8, emissao=3.5), {'noite_l': 3.5}), radius=10, segments=48, ring_count=24))
    luz('sol', 'SUN', (-18, -26, 30), (0, 4, 0), 0.02, {'dia': (5.6, (1.0, 0.94, 0.82)), 'tarde': (4.8, (1.0, 0.62, 0.34)), 'noite_l': (1.3, (0.50, 0.62, 1.0))})
    luz('sol_a', 'SUN', (40, 60, 16), (0, 0, 0), 0.03, {'aurora': (4.6, (1.0, 0.62, 0.32))})
    luz('ceu_apoio', 'AREA', (0, -14, 26), (0, 6, 0), 30, {'dia': (3600, (0.70, 0.85, 1.0)), 'tarde': (2400, (0.85, 0.62, 0.95)), 'noite_l': (1400, (0.42, 0.44, 1.0)), 'aurora': (3200, (0.80, 0.78, 1.0))}, sombra=False)
    luz('ilha_l', 'POINT', (ILHA[0], ILHA[1] - 16, 16), (0, 0, 0), 4, {'dia': (16000, (1.0, 0.7, 0.9)), 'noite_l': (42000, (1.0, 0.5, 0.85)), 'tarde': (26000, (1.0, 0.6, 0.85)), 'aurora': (14000, (1.0, 0.6, 0.85))}, sombra=False)


# ---------------------------------------------------------------- a ilha por dentro

PRAIA = -12                                                             # onde a areia encontra a água


def _icone(k, e):
    """O que há dentro de cada bolha de vida: foguete, bola, coroa, violão, peixe, estrela."""
    p = V(e.location)
    v, a, b, d = mat('plast_bolha_v', '#e8433a', 0.35), mat('plast_bolha_a', '#2f7de1', 0.35), mat('plast_moldura', '#fbfbf7', 0.5), mat('metal_coroa', '#f0c030', 0.22, metal=1.0)
    if k == 0:
        forma('ic', 'cilindro', p, b, pai=e, vertices=24, radius=0.24, depth=0.8)
        forma('ic', 'cone', p + V((0, 0, 0.60)), v, pai=e, vertices=24, radius1=0.25, radius2=0.02, depth=0.42)
        for s in (-1, 1):
            caixa('ic', (0.22, 0.08, 0.36), p + V((s * 0.30, 0, -0.30)), v, (0, s * 0.4, 0), pai=e, chanfro=0.02)
        forma('ic', 'esfera', p + V((0, -0.21, 0.12)), a, pai=e, radius=0.11)
    elif k == 1:
        forma('ic', 'esfera', p, b, pai=e, radius=0.46)
        for i in range(8):
            q = G.E.polar(i * 45, 0.40, 0.22 * (-1) ** i)
            forma('ic', 'esfera', p + V(q), mat('plast_preto', '#17181c', 0.3), pai=e, radius=0.11, segments=10, ring_count=6)
    elif k == 2:
        for i in range(10):
            x = G.E.polar(i * 36, 0.42, 0)
            forma('ic', 'cone', p + V(x) + V((0, 0, 0.1)), d, pai=e, vertices=8, radius1=0.15, radius2=0.01, depth=0.6)
        forma('ic', 'anel', p + V((0, 0, -0.15)), d, pai=e, major_radius=0.42, minor_radius=0.09)
    elif k == 3:
        m = mat('movel_violao', '#c9762e', 0.4)
        forma('ic', 'esfera', p + V((0, 0, -0.25)), m, (1, 0.4, 1), pai=e, radius=0.34)
        forma('ic', 'esfera', p + V((0, 0, 0.08)), m, (1, 0.4, 1), pai=e, radius=0.25)
        caixa('ic', (0.1, 0.08, 0.7), p + V((0, 0, 0.5)), mat('movel_braco', '#5a3018', 0.5), pai=e, chanfro=0.02)
    elif k == 4:
        m = mat('plast_peixe', '#ff8a1e', 0.35)
        forma('ic', 'esfera', p, m, (1.3, 0.5, 0.85), pai=e, radius=0.38)
        forma('ic', 'cone', p + V((0.62, 0, 0)), m, (1, 0.3, 1), giro=(0, -math.pi / 2, 0), pai=e, vertices=20, radius1=0.32, radius2=0.04, depth=0.42)
        forma('ic', 'esfera', p + V((-0.28, -0.17, 0.08)), mat('plast_preto', '#17181c', 0.3), pai=e, radius=0.07)
    else:
        for i in range(5):
            x = math.radians(72 * i + 90)
            forma('ic', 'cone', p + V((0.26 * math.cos(x), 0, 0.26 * math.sin(x))), d, (1, 1, 1), giro=(0, math.pi / 2 - x, 0), pai=e, vertices=12, radius1=0.20, radius2=0.01, depth=0.5)
        forma('ic', 'esfera', p, d, pai=e, radius=0.24)


def bolha(k, raio=1.05):
    """Uma bolha de sonho com uma vida dentro."""
    e = M.r6.vazio(f'bolha{k}', (0, 0, 0))
    g = bpy.data.materials.get('vidro_bolha')
    if not g:
        g = mat('vidro_bolha', '#ffd0f0', 0.03, relevo=False, emissao=0.25)
        g.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.20
        g.surface_render_method = 'BLENDED'
    forma('bolha_v', 'esfera', (0, 0, 0), g, pai=e, radius=raio, segments=36, ring_count=20).visible_shadow = False
    _icone(k % 6, e)
    e.location = (500, 500, 0)
    return e


def travesseiro(k):
    e = M.r6.vazio(f'trav{k}', (0, 0, 0))
    c = ('#fbfbf7', '#ffd0e6', '#cfe6ff')[k % 3]
    o = forma('travesseiro', 'esfera', (0, 0, 0), mat('lona_trav' + c, c, 0.85), pai=e, radius=1.0, segments=40, ring_count=24)
    for v in o.data.vertices:                                           # quadrado fofo, com quatro pontas
        x, y, z = v.co
        h = math.hypot(x, y) or 1e-6
        c, si = abs(x) / h, abs(y) / h
        q = max(1e-6, c ** 5 + si ** 5) ** -0.2                              # de círculo para quadrado de cantos redondos
        v.co = (x * q * 1.05, y * q * 0.78, z * 0.40 * (1 - 0.45 * max(0, h - 0.55)))
    e.location = (500, 500, 0)
    return e


def rede(nome, x0, x1, y, z, cor='#ff8a5a', cor2='#fff0d8'):
    """Rede listrada entre dois pontos, com cordas."""
    e = M.r6.vazio(nome, ((x0 + x1) / 2, y, z))
    n = 18
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        x, xb = x0 + 1.3 + (x1 - x0 - 2.6) * u0, x0 + 1.3 + (x1 - x0 - 2.6) * u1
        za, zb = (z - 1.7 * math.sin(math.pi * u) ** 0.8 for u in (u0, u1))
        c = mat('lona_rede' + (cor if i % 2 else cor2), cor if i % 2 else cor2, 0.85)
        for j in range(7):
            v = (j - 3) / 3
            borda = 0.75 * v * v
            caixa(nome + '_p', (math.hypot(xb - x, zb - za) + 0.05, 0.50, 0.08), ((x + xb) / 2, y + 1.35 * v, (za + zb) / 2 + borda), c, (0.75 * v, -math.atan2(zb - za, xb - x), 0), pai=e, chanfro=0.02)
    cd = mat('lona_corda', '#d8c08a', 0.9)
    for a, b in ((x0, x0 + 1.35), (x1, x1 - 1.35)):
        for dy in (-1.0, 0, 1.0):
            p, q = V((a, y, z + 1.0)), V((b, y + dy, z + 0.2 * abs(dy)))
            o = forma(nome + '_c', 'cilindro', (p + q) / 2, cd, pai=None, vertices=8, radius=0.05, depth=(q - p).length)
            o.rotation_euler = (q - p).to_track_quat('Z', 'Y').to_euler()
            prende(o, e)
    return e


def risquinhos(x, y, r):
    """O calendário da ilha: riscos no tronco, de cinco em cinco (sem nenhum número)."""
    m = _mb('risco_m', '#fff0b8', 1.6, 0.8)
    for lin in range(11):
        for col in range(5):
            for k in range(5):
                a = -math.pi / 2 + (col - 2) * 0.46 + (k - 1.5) * 0.072
                z = 1.6 + 0.62 * lin
                p = V((x + r * math.cos(a), y + r * math.sin(a), z))
                if k < 4:
                    caixa('risco', (0.045, 0.05, 0.42), p, m, (0, 0.06 * (k - 1.5), a + math.pi / 2), chanfro=0)
                else:
                    a0 = -math.pi / 2 + (col - 2) * 0.46
                    caixa('risco', (0.42, 0.06, 0.045), (x + (r + 0.015) * math.cos(a0), y + (r + 0.015) * math.sin(a0), z), m, (0, 0.55, a0 + math.pi / 2), chanfro=0)


def ilha(cena):
    agua('#2a6fd0', -0.8)
    forma('ilha_areia', 'cilindro', (0, 14, -1.0), mat('areia', '#f2d48e', 0.95), vertices=96, radius=28, depth=1.2)
    forma('ilha_chao', 'cilindro', (0, 16, -0.45), mat('grama_ilha', '#2fae8c', 0.95), vertices=96, radius=24, depth=0.9)
    for k, (x, y, a, e) in enumerate(((-7.2, 7, 10, 1.0), (7.2, 7, 10.5, 1.0), (-12, 0, 9, 1.0), (13, -1, 9.5, 1.1), (-11.5, 13, 12, 1.2), (11.5, 14, 12, 1.2), (-4.5, 18, 12.5, 1.2), (4.6, 19, 13, 1.25), (-17, 7, 11, 1.2), (18, 7, 11, 1.2), (0.5, 26, 14, 1.4), (-12, 24, 13, 1.3), (13, 25, 13, 1.3))):
        arvore_magica(x, y, a, k, e)
    for k, (x, y) in enumerate(((-9.2, -3.5), (9.6, -4.5), (-6.4, 12), (6.8, 12.5), (-15, 3), (15.5, 3), (-2.2, 14), (2.5, 15))):   # flores e cogumelos de luz
        c = COPAS[k % 4][1]
        forma('cogu_p', 'cilindro', (x, y, 0.4), mat('lona_cogu', '#f4ead8', 0.8), vertices=16, radius=0.16, depth=0.9)
        forma('cogu_c', 'esfera', (x, y, 0.85), _mb('cogu' + c, c, 1.3), (1, 1, 0.62), radius=0.58, segments=24, ring_count=12)
        forma('cogu_p', 'cilindro', (x + 0.8, y + 0.3, 0.25), mat('lona_cogu', '#f4ead8', 0.8), vertices=12, radius=0.10, depth=0.5)
        forma('cogu_c', 'esfera', (x + 0.8, y + 0.3, 0.52), _mb('cogu' + c, c, 1.3), (1, 1, 0.62), radius=0.34, segments=20, ring_count=10)
    grupo('rede', lambda: rede('rede', -7.0, 7.0, 7, 3.6))
    # o tronco grosso dos risquinhos
    forma('tronco_g', 'cone', (9.5, 4.2, 4.4), mat('tronco_m', '#5a3a6a', 0.85), vertices=48, radius1=2.0, radius2=1.75, depth=9.2)
    risquinhos(9.5, 4.2, 1.90)
    OBJ['nuvens'] = [nuvem_sonho(x, y, z, e, k) for k, (x, y, z, e) in enumerate(((-8, 12, 13, 1.3), (8.5, 10, 14.5, 1.4), (0, 22, 17, 2.0), (-15, 18, 18, 1.8), (16, 20, 19, 1.9), (2, 4, 18, 1.3)))]
    for n in OBJ['nuvens']:
        n['p'] = tuple(n.location)
    estrelinhas(150, (-17, 17, -10, 26, 1.0, 14), 0.085)
    OBJ['bolhas'] = [bolha(k) for k in range(12)]
    OBJ['trav'] = [travesseiro(k) for k in range(24)]
    e2 = rede('rede2', -4.2, 4.2, 0, 3.2, '#8a6bff', '#ffd0f0')
    OBJ['rede2'] = e2
    # o móbile de ninar: aro com estrelas e luas penduradas
    mb = M.r6.vazio('mobile', (0, 0, 0))
    ou, fi = _mb('mobile_o', '#ffd86a', 1.2, 0.3), mat('lona_corda', '#d8c08a', 0.9)
    forma('mob_aro', 'anel', (0, 0, 0), ou, pai=mb, major_radius=1.9, minor_radius=0.09, major_segments=48, minor_segments=10)
    for k in range(8):
        a = math.pi * k / 4
        q, h = V((1.9 * math.cos(a), 1.9 * math.sin(a), 0)), 0.9 + 0.5 * (k % 2)
        forma('mob_fio', 'cilindro', q + V((0, 0, -h / 2)), fi, pai=mb, vertices=6, radius=0.02, depth=h)
        if k % 2:
            for i in range(5):
                x = math.radians(72 * i + 90)
                forma('mob_est', 'cone', q + V((0.2 * math.cos(x), 0, -h - 0.3 + 0.2 * math.sin(x))), ou, giro=(0, math.pi / 2 - x, 0), pai=mb, vertices=12, radius1=0.15, radius2=0.01, depth=0.4)
        else:
            forma('mob_lua', 'anel', q + V((0, 0, -h - 0.3)), _mb('mobile_l', '#b0e8ff', 1.2, 0.3), (1, 1, 1), giro=(math.pi / 2, 0, 0), pai=mb, major_radius=0.25, minor_radius=0.12)
    mb.location = (500, 500, 0)
    OBJ['mobile'] = mb
    # a lembrança do pão: nuvem dourada com os pães quentinhos em cima
    np_ = M.r6.vazio('nuvem_pao', (0, 0, 0))
    for i in range(9):
        a, d = i * 2.4, (i / 8) ** 0.6
        forma('np_n', 'esfera', (2.0 * d * math.cos(a), 0.7 * d * math.sin(a), 0.4 * math.sin(a)), _mb('nuvem_ouro' + str(i % 2), ('#ffd88a', '#fff0c8')[i % 2], 0.9, 0.9), (1.15, 0.9, 0.8), pai=np_, radius=1.0 - 0.3 * d, segments=24, ring_count=14)
    for i, (x, y, g) in enumerate(((-0.85, -0.2, 0.3), (0.85, -0.2, -0.3), (0, -0.35, 0))):
        forma('np_pao', 'esfera', (x, y, 1.05 + 0.35 * (i == 2)), mat('pao_casca', '#d98a3a', 0.7), (1.15, 0.62, 0.55), giro=(0, 0, g), pai=np_, radius=0.75, segments=32, ring_count=16)
        for j in (-1, 0, 1):
            caixa('np_corte', (0.09, 0.6, 0.08), (x + 0.30 * j, y - 0.12, 1.43 + 0.35 * (i == 2) - 0.05 * abs(j)), mat('pao_miolo', '#f7dba0', 0.8), (0, 0, 0.5), pai=np_, chanfro=0.02)
    np_.location = (500, 500, 0)
    OBJ['nuvem_pao'] = np_
    vp = mat('vapor_o', '#ffe2a0', 0.9, emissao=1.4, relevo=False)
    vp.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.26
    vp.surface_render_method = 'BLENDED'
    OBJ['cheiro'] = [forma('cheiro', 'esfera', (500, 500, 0), vp, radius=0.15, segments=12, ring_count=8) for _ in range(44)]
    for o in OBJ['cheiro']:
        o.visible_shadow = False
    OBJ['rosq_i'], OBJ['rosq_m'] = Ob.rosquinha('rosq_i', False, 0.95, '#ff5fa2', 0.45), Ob.rosquinha('rosq_m', True, 0.95)
    for o in (OBJ['rosq_i'], OBJ['rosq_m']):
        o.location = (500, 500, 0)
    cisne()
    OBJ['cisne'].location = (4.5, PRAIA - 7.5, -0.7)

    def interdita():
        am, pr, me = mat('plast_zebra', '#ffcf1f', 0.45), mat('plast_preto', '#17181c', 0.45), mat('metal_corrente', '#aeb5c0', 0.3, metal=1.0)
        for s in (-1, 1):
            for j in range(6):
                caixa('int_poste', (0.7, 0.7, 0.72), (s * 4.4, PRAIA + 4, 0.35 + 0.72 * j), am if j % 2 else pr, chanfro=0.04)
            forma('int_luz', 'esfera', (s * 4.4, PRAIA + 4, 4.7), mat('int_luz', '#ff3a2a', 0.3, emissao=6.0), radius=0.36)
            forma('cone_i', 'cone', (s * 2.6, PRAIA + 2.4, 0.65), mat('cone_int', '#ff6a1e', 0.5), vertices=32, radius1=0.55, radius2=0.10, depth=1.4)
            forma('cone_ib', 'cone', (s * 2.6, PRAIA + 2.4, 0.72), mat('plast_moldura', '#fbfbf7', 0.5), vertices=32, radius1=0.425, radius2=0.315, depth=0.34)
        for z0, cai in ((3.3, 1.0), (2.0, 0.9)):
            for j in range(27):
                u = j / 26
                forma('int_elo', 'anel', (-4.1 + 8.2 * u, PRAIA + 4, z0 - cai * 4 * u * (1 - u)), me, (1.35, 1, 1), giro=(math.pi / 2 * (j % 2), 0.5 * (2 * u - 1), 0), major_radius=0.17, minor_radius=0.05, major_segments=16, minor_segments=8)
        forma('int_cad', 'cilindro', (0, PRAIA + 3.8, 1.95), mat('metal_coroa', '#f0c030', 0.22, metal=1.0), giro=(math.pi / 2, 0, 0), vertices=6, radius=0.48, depth=0.34)
        forma('int_cad2', 'anel', (0, PRAIA + 3.8, 2.4), me, giro=(math.pi / 2, 0, 0), major_radius=0.28, minor_radius=0.07)
    grupo('interdita', interdita)
    # a cidade, do outro lado do lago
    morros(-190, 9, '#2c5a78', 70, 4)
    r = random.Random(5)
    ml = _mb('janela_longe', '#ffd27a', 6.0, 0.5)
    for k in range(60):
        caixa('janela_l', (0.9, 0.2, 1.1), (r.uniform(-110, 110), -158 + r.uniform(-2, 2), r.uniform(1, 13)), ml, chanfro=0)
    grupo('noite', ceu_estrelado)
    luz('luar_i', 'SUN', (-20, -24, 40), (0, 0, 0), 0.05, {'sonho': (1.7, (0.75, 0.62, 1.0))})
    luz('sol_i', 'SUN', (-18, -26, 30), (0, 4, 0), 0.02, {'dia_i': (5.4, (1.0, 0.94, 0.82))})
    luz('ceu_i', 'AREA', (0, -8, 24), (0, 6, 0), 26, {'sonho': (2300, (0.88, 0.72, 1.0)), 'dia_i': (3200, (0.75, 0.86, 1.0))}, sombra=False)
    for k, (x, y, c) in enumerate(((-9, 9, (0.2, 1.0, 0.9)), (9, 9, (1.0, 0.45, 0.8)), (0, 17, (1.0, 0.75, 0.35)))):
        luz(f'magia{k}', 'POINT', (x, y, 5.5), (0, 0, 0), 1.0, {'sonho': (1500, c)}, sombra=False)


# ---------------------------------------------------------------- a praça, com a feira e a frente da padaria

def barraca(x, y, cor, fruta, lado):
    """Barraca de feira, virada para o meio da avenida."""
    def f():
        for dx in (-2.1, 2.1):
            for dy in (-1.2, 1.2):
                caixa('bar_pe', (0.22, 0.22, 5.0), (dx, dy, 2.5), mat('tabua_poste', '#7d5430', 0.8))
        caixa('bar_mesa', (4.6, 2.6, 0.9), (0, 0, 2.0), mat('tabua_cais', '#b07a46', 0.7))
        for j in range(8):
            caixa('bar_lona', (0.62, 3.6, 0.14), (-2.17 + 0.62 * j, -0.2, 5.1), mat('lona_b' + (cor if j % 2 else '#f7f5f3'), cor if j % 2 else '#f7f5f3', 0.8), (0.22, 0, 0), chanfro=0.03)
        r = random.Random(len(cor) + len(fruta) + int(x + y))
        for i in range(3):
            fc = fruta[i % len(fruta)]
            for k in range(13):
                forma('fruta', 'esfera', (-1.45 + 1.45 * i + r.uniform(-0.5, 0.5), -0.5 + r.uniform(-0.5, 0.6), 2.65 + 0.3 * (k % 2)), mat('plast_fr' + fc, fc, 0.35), radius=0.27, segments=16, ring_count=10)
    girado(f, (x, y, 0), lado)


def padaria_frente(x, y):
    """A fachada: toldo listrado, vitrine e uma rosquinha gigante em cima da porta (sem letreiro)."""
    cr, br = mat('reboco_pad', '#f6b26a', 0.7), mat('plast_moldura', '#fbfbf7', 0.5)
    caixa('pad', (15, 8, 11), (x, y + 4, 5.5), cr)
    caixa('pad_t', (15.8, 8.8, 0.8), (x, y + 4, 11.3), mat('telha_pad', '#c8442c', 0.7))
    caixa('pad_porta', (2.8, 0.3, 5.4), (x, y - 0.1, 2.7), mat('movel_porta_pad', '#8a4f24', 0.5))
    caixa('pad_pv', (1.9, 0.36, 2.6), (x, y - 0.1, 3.5), mat('vidro_pad', '#ffe6a8', 0.1, emissao=0.6))
    for s in (-1, 1):
        janela(x + s * 4.6, y - 0.05, 3.0, 4.4, 3.2, nome='jpad')
        for k in range(3):
            o = Ob.rosquinha(f'pad_r{s}{k}', False, 0.42, ('#ff5fa2', '#6b3518', '#ffe9a8')[k])
            o.location = (x + s * 4.6 - 1.3 + 1.3 * k, y - 0.35, 2.3)
    for j in range(22):
        c = '#e8433a' if j % 2 else '#f7f5f3'
        caixa('pad_toldo', (0.70, 2.6, 0.16), (x - 7.35 + 0.70 * j, y - 1.2, 6.0), mat('lona_b' + c, c, 0.8), (0.42, 0, 0), chanfro=0.03)
    o = Ob.rosquinha('pad_gigante', False, 1.25)
    o.location = (x, y - 0.8, 8.8)


def praca(cena):
    caixa('grama', (160, 160, 0.4), (0, 30, -0.25), mat('grama', '#5fc22c', 0.9), chanfro=0)
    caixa('calcada', (14, 110, 0.5), (0, 14, -0.2), mat('calcada', '#e2d6c2', 0.8))
    caixa('calcada', (60, 12, 0.5), (0, -6, -0.21), mat('calcada', '#e2d6c2', 0.8))
    padaria_frente(0, 46)
    cs_ = (('#ffd257', '#e8772e', '#2f7de1'), ('#f29ac0', '#8a4fc8', '#ffd23a'), ('#8fd0f5', '#e8433a', '#f7f5f3'), ('#a5dd4a', '#f0842e', '#e8433a'), ('#f7f0dc', '#2f7de1', '#e8772e'), ('#b99be6', '#f0842e', '#59c22c'))
    for k, (c, t, p) in enumerate(cs_):
        s, y = (-1 if k % 2 else 1), 10 + 13 * (k // 2)
        girado(lambda: casa(0, 0, c, t, p, f'casa_p{k}'), (s * 14.5, y, 0), -s * math.pi / 2)
    for k, (x, y, c, f) in enumerate(((9.2, 12, '#e8433a', ('#ff5a2a', '#ffd23a', '#7bd03a')), (9.2, 19, '#2f7de1', ('#ff8a1e', '#b03ad0', '#ff5a2a')), (-9.2, 15, '#59c22c', ('#ffd23a', '#ff5a2a', '#ff8a1e')), (-9.2, 22, '#ff8a1e', ('#7bd03a', '#ffd23a', '#b03ad0')), (9.2, 26, '#8a4fc8', ('#ff5a2a', '#ffd23a', '#7bd03a')), (-9.2, 29, '#e8433a', ('#ff8a1e', '#7bd03a', '#ffd23a')))):
        barraca(x, y, c, f, -math.pi / 2 if x > 0 else math.pi / 2)
    for x, y, a, s in ((-27, -2, 8, 1), (27, -3, 8.5, 2), (-12, 40, 9, 3), (12, 40, 9, 4), (-20, -20, 8, 5), (21, -22, 9, 6), (-34, 14, 10, 7), (34, 16, 10, 8)):
        arvore(x, y, a, s, 1.35)
    for x, y, s, c in ((-12, 1, 1, '#ffd23a'), (12.4, 1, 2, '#ff7aa8'), (-8.4, 8.4, 3, '#ff9a3a'), (8.4, 6.8, 4, '#ffd23a'), (19, 0, 5, '#ff7aa8'), (-19, 0.5, 6, '#ff9a3a')):
        moita(x, y, 0, 1.15, s, c)
    for k, (x, y, z, e) in enumerate(((-26, 120, 44, 2.2), (14, 130, 56, 2.6), (44, 116, 40, 2.0), (-60, 100, 50, 2.4))):
        nuvem(x, y, z, e, k)
    # o trono do Seu Zeca: caixotes
    mc, mc2 = mat('tabua_cx', '#c9925a', 0.8), mat('tabua_cx2', '#a8743e', 0.8)

    def trono():
        for (tx, ty, tz), p in (((3.0, 2.2, 1.6), (-9, -1.6, 0.8)), ((3.0, 0.5, 4.6), (-9, -0.5, 2.3)), ((0.5, 1.9, 2.5), (-10.7, -1.7, 1.25)), ((0.5, 1.9, 2.5), (-7.3, -1.7, 1.25))):
            caixa('trono', (tx, ty, tz), p, mc, chanfro=0.05)
            for j in range(3):
                caixa('trono_r', (tx + 0.06, ty + 0.06, 0.10), (p[0], p[1], p[2] - tz * 0.33 + tz * 0.33 * j), mc2, chanfro=0.02)
        for s in (-1, 1):
            forma('trono_b', 'esfera', (-9 + s * 1.3, -0.5, 4.9), mat('plast_bola_t', '#ffd23a', 0.3), radius=0.34)
        caixa('trono_alm', (2.3, 1.7, 0.35), (-9, -1.8, 1.72), mat('lona_capa', '#c8202c', 0.8), chanfro=0.14)
        caixa('tapete', (2.6, 9, 0.06), (-9, -6.2, 0.09), mat('lona_capa', '#c8202c', 0.8), chanfro=0.02)
    grupo('trono', trono)

    def almofada():
        caixa('almof', (3.2, 3.6, 0.8), (9, -3.0, 0.5), mat('lona_alm', '#8a4fc8', 0.8), chanfro=0.3)
        for s in (-1, 1):
            for t in (-1, 1):
                forma('almof_b', 'esfera', (9 + s * 1.55, -3.0 + t * 1.75, 0.5), mat('metal_coroa', '#f0c030', 0.22, metal=1.0), radius=0.2)
    grupo('almofada', almofada)

    def canteiro():
        caixa('cant', (7, 1.5, 0.9), (-18.5, -4.0, 0.45), mc)
        for k in range(4):
            o = Ob.vaso(f'vaso_p{k}')
            o.location, o.scale = (-21 + 1.7 * k, -4.0, 0.9), (0.9 + 0.12 * (k % 2),) * 3
    grupo('canteiro', canteiro)

    def festa():
        caixa('palco', (12, 6, 0.8), (0, 4, 0.3), mat('tabua_cais', '#b07a46', 0.7))
        caixa('palco_t', (3, 8, 0.06), (0, 2.4, 0.74), mat('lona_capa', '#c8202c', 0.8), chanfro=0.02)
        for s in (-1, 1):
            caixa('mastro', (0.3, 0.3, 10), (s * 6.4, 6.6, 5), mat('ferro_poste', '#f7f5f3', 0.4))
        cores = ('#e8433a', '#ffd23a', '#2f7de1', '#59c22c', '#f25aa8')
        for fi, (y, z0, cai) in enumerate(((6.6, 9.6, 1.5), (6.4, 8.0, 1.3))):
            for k in range(19):
                u = (k + 0.5) / 19
                o = forma('bandeirinha', 'cone', (-6.4 + 12.8 * u, y, z0 - cai * 4 * u * (1 - u) - 0.4), mat('lona_bd' + cores[(k + fi) % 5], cores[(k + fi) % 5], 0.7), (1, 0.12, 1), giro=(math.pi, 0, 0), vertices=3, radius1=0.42, radius2=0.01, depth=0.8)
                o.data.polygons.foreach_set('use_smooth', [False] * len(o.data.polygons))
    grupo('festa', festa)
    OBJ['confete'] = []
    for k in range(90):
        c = ('#e8433a', '#ffd23a', '#2f7de1', '#59c22c', '#f25aa8')[k % 5]
        OBJ['confete'].append(caixa('confete', (0.16, 0.02, 0.24), (500, 500, 0), mat('plast_cf' + c, c, 0.5), chanfro=0))
    OBJ['rosq_p'] = Ob.rosquinha('rosq_p', False, 0.62)
    OBJ['rosq_p'].location = (500, 500, 0)
    luz('sol', 'SUN', (-18, -26, 30), (0, 4, 0), 0.02, {'dia': (5.8, (1.0, 0.94, 0.82)), 'tarde': (5.0, (1.0, 0.62, 0.34))})
    luz('ceu_apoio', 'AREA', (0, -14, 26), (0, 6, 0), 30, {'dia': (3800, (0.70, 0.85, 1.0)), 'tarde': (2000, (0.75, 0.62, 0.95))}, sombra=False)


# ---------------------------------------------------------------- a padaria por dentro

def foto_velha():
    """A foto desbotada na parede: um homem grande e um menino, sem rosto nítido."""
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.new('RGB', (700, 820), (206, 178, 132))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 560, 700, 820), fill=(160, 128, 84))
    for x, y, k, c in ((250, 300, 1.0, (238, 226, 198)), (455, 440, 0.66, (186, 150, 98))):
        d.rectangle((x - 95 * k, y, x + 95 * k, y + 250 * k), fill=c)
        d.rectangle((x - 80 * k, y + 250 * k, x + 80 * k, y + 420 * k), fill=(96, 72, 46))
        d.rounded_rectangle((x - 62 * k, y - 125 * k, x + 62 * k, y + 5), 22, fill=(214, 170, 120))
    d.rectangle((250 - 60, 110, 250 + 60, 185), fill=(246, 238, 216))
    d.ellipse((250 - 80, 70, 250 + 80, 150), fill=(246, 238, 216))
    d.rounded_rectangle((455 - 46, 440 - 100, 455 + 46, 440 - 62), 16, fill=(130, 76, 52))
    return im.filter(ImageFilter.GaussianBlur(9))


def padaria(cena):
    piso = cs.textura_checker('piso_pd', '#fbf1dd', '#e2a86a', 14)
    caixa('chao', (20, 30, 0.3), (0, 0, -0.15), {'frente': piso, 'cima': piso}, chanfro=0)
    caixa('teto_pd', (20, 30, 0.3), (0, 0, 10.4), mat('teto_pd', '#f6e6d2', 0.9), chanfro=0)
    am = mat('liso_pd', '#ffdf9a', 0.8)
    caixa('par_f', (20, 0.4, 10.6), (0, 10.2, 5.3), am, chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, 30, 10.6), (s * 9.6, 0, 5.3), am, chanfro=0)
        caixa('barrado', (0.14, 30, 2.4), (s * 9.34, 0, 1.2), mat('tabua_cais', '#b07a46', 0.7), chanfro=0.02)
    # a parede da rua, com as janelas claras
    caixa('par_t', (20, 0.4, 10.6), (0, -14.8, 5.3), am, chanfro=0)
    for x in (-5.4, 5.4):
        caixa('ceu_pd', (5.6, 0.1, 4.6), (x, -14.5, 4.8), mat('vidro_ceu', '#bfe8ff', 0.3, emissao=1.7), chanfro=0)
        for dx, dz, tx, tz in ((0, 2.4, 6.1, 0.3), (0, -2.4, 6.1, 0.3), (2.9, 0, 0.3, 5), (-2.9, 0, 0.3, 5), (0, 0, 0.16, 4.8)):
            caixa('moldura_pd', (tx, 0.3, tz), (x + dx, -14.45, 4.8 + dz), mat('plast_moldura', '#fbfbf7', 0.5))
    caixa('porta_pd', (3.4, 0.3, 7.2), (0, -14.5, 3.6), mat('movel_porta_pad', '#8a4f24', 0.5))
    caixa('porta_pdv', (2.3, 0.36, 3.6), (0, -14.45, 4.8), mat('vidro_ceu', '#bfe8ff', 0.3, emissao=1.7))
    # balcão com a vitrine de vidro
    caixa('balcao', (17, 2.4, 2.2), (0, 2.2, 1.1), mat('tabua_cais', '#b07a46', 0.7))
    caixa('balcao_t', (17.3, 2.7, 0.2), (0, 2.2, 2.3), mat('calcada_balcao', '#f7efdf', 0.3))
    vd = mat('vidro_vitrine', '#dff4ff', 0.03, relevo=False)
    vd.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.10
    vd.surface_render_method = 'BLENDED'
    for s in (-1, 1):
        caixa('vitrine', (5.2, 2.0, 1.9), (s * 5.6, 2.2, 3.35), vd, chanfro=0.04).visible_shadow = False
        caixa('vitrine_t', (5.4, 2.2, 0.14), (s * 5.6, 2.2, 4.35), mat('metal_bandeja', '#c9d0da', 0.3, metal=1.0))
        for k in range(8):
            c = ('#ff5fa2', '#6b3518', '#ffe9a8', '#8fd8ff')[(k + (s > 0)) % 4]
            o = Ob.rosquinha(f'vit{s}{k}', False, 0.36, c)
            o.location, o.rotation_euler = (s * 5.6 - 1.8 + 1.2 * (k % 4), 1.75 + 0.9 * (k // 4), 2.75 + 0.5 * (k // 4)), (-0.6, 0, 0)
    # o pedestal da rosquinha da vitrine, no meio
    forma('pedestal', 'cilindro', (0, 1.7, 2.62), mat('plast_moldura', '#fbfbf7', 0.4), vertices=40, radius=0.8, depth=0.5)
    OBJ['rosq_v'] = Ob.rosquinha('rosq_v', False, 0.78)
    OBJ['rosq_v'].location = (500, 500, 0)
    # a parede do fundo: prateleiras de pão, o forno e a foto velha
    for z in (4.4, 6.4, 8.2):
        caixa('prat', (8.4, 1.1, 0.22), (-4.6, 9.4, z), mat('prateleira', '#b07a46', 0.7))
        for k in range(6):
            o = forma('pao', 'esfera', (-8.1 + 1.4 * k, 9.2, z + 0.48), mat(f'pao_casca{k % 2}', ('#d98a3a', '#c4722a')[k % 2], 0.7), (1.15, 0.7, 0.62) if z != 6.4 else (0.55, 0.55, 1.0), radius=0.58, segments=24, ring_count=12)
    fr = mat('metal_forno', '#b9c0ca', 0.3, metal=1.0)
    caixa('forno', (4.0, 2.2, 5.2), (7.2, 9.0, 2.6), fr, chanfro=0.1)
    caixa('forno_vao', (3.0, 0.2, 1.7), (7.2, 7.86, 3.3), mat('forno_luz', '#ff9a3a', 0.6, emissao=2.2), chanfro=0.02)
    caixa('foto_m', (2.5, 0.2, 2.9), (2.4, 9.9, 6.5), mat('movel_moldura', '#7a4a22', 0.5), chanfro=0.06)
    im = M.B.estilo.mat_imagem('foto_velha', foto_velha(), 0.6)
    caixa('foto_v', (2.1, 0.1, 2.5), (2.4, 9.78, 6.5), {'frente': im, 'tras': am, 'lado': am}, chanfro=0)
    for k, (x, y) in enumerate(((-3.2, -2), (3.2, -2))):
        forma('pendente_f', 'cilindro', (x, y, 9.2), mat('plast_preto', '#17181c', 0.5), vertices=8, radius=0.04, depth=2.4)
        forma('pendente', 'cone', (x, y, 8.0), mat('plast_pend', '#e8433a', 0.4), vertices=40, radius1=0.95, radius2=0.2, depth=0.8)
        forma('pendente_l', 'esfera', (x, y, 7.7), mat('pendente_l', '#ffe6a8', 0.3, emissao=9.0), radius=0.34)
    # a pilha de rosquinhas do fim
    OBJ['final_m'] = Ob.rosquinha('final_m', True, 0.95)
    OBJ['final_m'].location = (500, 500, 0)
    luz('janela_pd', 'AREA', (0, -13.6, 6.6), (0, 4, 2), 9.0, {'padaria': (2600, (1.0, 0.92, 0.78))})
    luz('teto_pd1', 'AREA', (0, 0, 10.0), (0, 0, 0), 8.0, {'padaria': (2300, (1.0, 0.86, 0.66))})
    luz('rebate_pd', 'AREA', (0, 0, 0.3), (0, 0, 9), 12.0, {'padaria': (1100, (1.0, 0.88, 0.74))}, sombra=False, nevoa=0.0)
    luz('forno_l', 'AREA', (6.8, 7.4, 3.4), (2, 2, 3), 2.0, {'padaria': (160, (1.0, 0.55, 0.2))}, sombra=False)


# ---------------------------------------------------------------- as vidas (cada cenário longe do outro)

LUA, PARQUE, CAMPO, PALCO, ESCOLA, QUINTAL, CAMA = (0, 600, 1200, 1800, 2400, 3000, 3600)


def vidas(cena):
    # a lua
    forma('lua_chao', 'esfera', (LUA, 0, -120), mat('lua_chao', '#c4c0cc', 0.95), radius=120, segments=160, ring_count=90)
    r = random.Random(3)
    for k in range(16):
        a, d = r.uniform(0, 6.28), r.uniform(7, 32)
        q = r.uniform(0.8, 2.6)
        x, y = d * math.cos(a), d * math.sin(a) + 8
        forma('cratera', 'anel', (LUA + x, y, -(x * x + y * y) / 240), mat('lua_chao2', '#a8a4b4', 0.95), (1, 1, 0.55), major_radius=q, minor_radius=q * 0.26, major_segments=40, minor_segments=12)
    forma('terra', 'esfera', (LUA + 22, 120, 46), mat('terra_a', '#2f86e8', 0.5, emissao=0.55), radius=17, segments=64, ring_count=32)
    for k in range(13):
        e, a = r.uniform(-1, 1), r.uniform(-2.9, -0.2)
        forma('continente', 'esfera', V((LUA + 22, 120, 46)) + V((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * 14.2, mat('terra_v', '#4fc04a', 0.7, emissao=0.45), radius=r.uniform(3.2, 5.6), segments=20, ring_count=10)
    pos = V((LUA - 8, 13, -0.6))                                        # o foguete
    b, v = mat('plast_moldura', '#fbfbf7', 0.4), mat('plast_bolha_v', '#e8433a', 0.35)
    forma('fog', 'cilindro', pos + V((0, 0, 5.5)), b, vertices=40, radius=1.8, depth=7)
    forma('fog_p', 'cone', pos + V((0, 0, 10.6)), v, vertices=40, radius1=1.85, radius2=0.1, depth=3.4)
    for k in range(3):
        a = 2.1 * k + 0.5
        caixa('fog_a', (2.4, 0.3, 3.0), pos + V((2.2 * math.cos(a), 2.2 * math.sin(a), 2.0)), v, (0, 0, a))
    forma('fog_j', 'anel', pos + V((0, -1.75, 7.0)), v, giro=(math.pi / 2, 0, 0), major_radius=0.8, minor_radius=0.16)
    forma('fog_jv', 'esfera', pos + V((0, -1.7, 7.0)), mat('vidro_fog', '#9fdcff', 0.1, emissao=0.8), (1, 0.3, 1), radius=0.75)
    grupo('noite', lambda: ceu_estrelado(260, (LUA, 0), 260))
    luz('sol_lua', 'SUN', (LUA - 20, -26, 22), (LUA, 0, 0), 0.01, {'lua': (4.2, (1.0, 0.97, 0.9))})

    # o parque de diversões
    X = PARQUE
    caixa('grama', (160, 120, 0.4), (X, 40, -0.25), mat('grama', '#5fc22c', 0.9), chanfro=0)
    caixa('calcada', (16, 90, 0.5), (X, 10, -0.2), mat('calcada', '#e2d6c2', 0.8))
    rg = M.r6.vazio('roda', (X - 9, 34, 17))
    cores = ('#e8433a', '#ffd23a', '#2f7de1', '#59c22c', '#f25aa8', '#8a4fc8')
    for q in (14, 12.4):
        forma('roda_a', 'anel', (X - 9, 34, 17), mat('ferro_roda', '#fbfbf7', 0.4), giro=(math.pi / 2, 0, 0), pai=rg, major_radius=q, minor_radius=0.28, major_segments=96, minor_segments=8)
    OBJ['cabines'] = []
    for k in range(12):
        a = math.pi * k / 6
        caixa('roda_r', (0.22, 0.22, 14), (X - 9 + 7 * math.cos(a), 34, 17 + 7 * math.sin(a)), mat('ferro_roda', '#fbfbf7', 0.4), (0, math.pi / 2 - a, 0), pai=rg)
        forma('roda_l', 'esfera', (X - 9 + 14 * math.cos(a), 33.6, 17 + 14 * math.sin(a)), mat('roda_luz', '#ffe9a0', 0.3, emissao=8.0), pai=rg, radius=0.34)
        c = caixa('cabine', (2.6, 2.2, 2.2), (X - 9 + 14 * math.cos(a), 34, 17 + 14 * math.sin(a) - 1.4), mat('plast_cab' + cores[k % 6], cores[k % 6], 0.35), chanfro=0.4)
        c['a'] = a
        OBJ['cabines'].append(c)
    OBJ['roda'] = rg
    for s in (-1, 1):
        caixa('roda_pe', (0.8, 0.8, 19), (X - 9 + s * 4.2, 35.4, 8.3), mat('ferro_rodap', '#2f7de1', 0.45), (0, s * 0.46, 0))
    for k in range(16):                                                 # a lona do carrossel
        a = 2 * math.pi * k / 16
        forma('tenda', 'cone', (X + 13 + 3.0 * math.cos(a), 24 + 3.0 * math.sin(a), 9.4), mat('lona_b' + ('#e8433a' if k % 2 else '#f7f5f3'), '#e8433a' if k % 2 else '#f7f5f3', 0.8), (1, 1, 1), vertices=14, radius1=2.1, radius2=0.1, depth=4.6).rotation_euler = (0, -0.52, a)
        if k % 2:
            forma('tenda_p', 'cilindro', (X + 13 + 5.2 * math.cos(a), 24 + 5.2 * math.sin(a), 3.8), mat('metal_coroa', '#f0c030', 0.22, metal=1.0), vertices=12, radius=0.14, depth=7.6)
    forma('tenda_b', 'cilindro', (X + 13, 24, 0.5), mat('plast_rosa_t', '#ff8ac0', 0.45), vertices=64, radius=6.4, depth=1.0)
    forma('tenda_c', 'cilindro', (X + 13, 24, 4), mat('plast_azul_t', '#4fb0ff', 0.45), vertices=40, radius=1.8, depth=7)
    tr = [V((X - 34 + 5 * i, 58, 8 + 11 * abs(math.sin(i * 0.62)))) for i in range(16)]        # a montanha-russa
    q = G.E.passa(tr, 90)
    for a, b2 in zip(q, q[1:]):
        a, b2 = V(a), V(b2)
        caixa('trilho', ((b2 - a).length + 0.1, 1.2, 0.35), (a + b2) / 2, mat('ferro_trilho', '#e8433a', 0.4), (0, -math.atan2(b2.z - a.z, b2.x - a.x), 0), chanfro=0)
    for p in q[::6]:
        caixa('trilho_p', (0.4, 0.4, p[2]), (p[0], p[1], p[2] / 2), mat('ferro_roda', '#fbfbf7', 0.4))
    r2 = random.Random(8)
    OBJ['balao_pq'] = [forma('balao_pq', 'esfera', (X + r2.uniform(-12, 12), r2.uniform(4, 22), r2.uniform(6, 16)), mat('balao_q' + c, c, 0.2), (1, 1, 1.15), radius=0.75, segments=24, ring_count=14) for c in cores * 4]
    for o in OBJ['balao_pq']:
        o['p'] = tuple(o.location)
    for k, (x, z) in enumerate(((-40, 46), (26, 56))):
        nuvem(X + x, 130, z, 2.2, k)

    # o campo de futebol
    X = CAMPO
    for k in range(14):
        caixa('campo', (120, 6, 0.4), (X, -30 + 6 * k, -0.2), mat(f'grama_c{k % 2}', ('#3fae2c', '#57c83a')[k % 2], 0.9), chanfro=0)
    br = mat('plast_linha', '#f1ead9', 0.7)
    for x, y, tx, ty in ((0, 20, 60, 0.25), (-14, 12, 0.25, 16), (14, 12, 0.25, 16), (0, 4, 28, 0.25)):
        caixa('linha_c', (tx, ty, 0.02), (X + x, y, 0.02), br, chanfro=0)
    for s in (-1, 1):
        forma('trave', 'cilindro', (X + s * 7, 20, 3.8), b, vertices=20, radius=0.26, depth=7.6)
    forma('trave', 'cilindro', (X, 20, 7.6), b, giro=(0, math.pi / 2, 0), vertices=20, radius=0.26, depth=14.4)
    for k in range(29):
        caixa('rede_g', (0.04, 0.04, 7.6), (X - 7 + 0.5 * k, 23, 3.8), b, chanfro=0)
    for k in range(16):
        caixa('rede_g', (14, 0.04, 0.04), (X, 23, 0.5 * k), b, chanfro=0)
    r3 = random.Random(4)
    for f in range(5):                                                  # a arquibancada, com a torcida
        caixa('arq', (90, 3, 1.6 + 2.0 * f), (X, 32 + 3 * f, 0.8 + 1.0 * f), mat('plast_arq', '#7b8ad0', 0.6), chanfro=0.02)
        for k in range(44):
            c = cores[r3.randrange(6)]
            OBJ.setdefault('torcida', []).append(caixa('torc', (1.1, 0.8, 1.5), (X - 43 + 2 * k + r3.uniform(-0.3, 0.3), 32 + 3 * f, 2.3 + 2.0 * f), mat('plast_cab' + c, c, 0.35), chanfro=0.08))
            OBJ['torcida'].append(caixa('torc_c', (0.75, 0.7, 0.8), (X - 43 + 2 * k, 32 + 3 * f, 3.5 + 2.0 * f), mat('liso_pele_t', ('#e8a878', '#c98a5a', '#f0b88c')[k % 3], 0.7), chanfro=0.12))
    for o in OBJ['torcida']:
        o['p'] = tuple(o.location)
    e = M.r6.vazio('bola_j', (0, 0, 0))
    _icone(1, e)
    e.scale = (1.5,) * 3
    e.location = (500, 500, 0)
    OBJ['bola_j'] = e

    # o palco
    X = PALCO
    caixa('palco_c', (40, 16, 2), (X, 4, -1), mat('tabua_palco', '#6a3a8a', 0.4))
    caixa('palco_f', (60, 0.5, 30), (X, 13, 12), mat('lona_cortina', '#7a1a5a', 0.8), chanfro=0)
    for k in range(16):
        forma('cortina', 'cilindro', (X - 22 + 3 * k, 12.4, 12), mat('lona_cortina', '#a8246e', 0.8), vertices=20, radius=1.2, depth=30)
    OBJ['leds'] = []
    for k in range(40):
        c = cores[k % 6]
        OBJ['leds'].append(forma('led', 'esfera', (X - 12 + 3 * (k % 9), 11.2, 2 + 3.2 * (k // 9)), mat('led' + c, c, 0.3, emissao=7.0), radius=0.4, segments=16, ring_count=10))
    for s in (-1, 1):
        caixa('caixa_som', (3, 2.4, 6), (X + s * 8, 7, 3), mat('plast_preto', '#17181c', 0.5))
        for z in (1.8, 4.3):
            forma('falante', 'cilindro', (X + s * 8, 5.75, z), mat('plast_turbo2', '#7b8494', 0.4), giro=(math.pi / 2, 0, 0), vertices=32, radius=1.0, depth=0.2)
        luz(f'spot_{s}', 'SPOT', (X + s * 9, -8, 17), (X, 2, 3), 26, {'palco_c': (9000, ((1.0, 0.35, 0.8), (0.3, 0.7, 1.0))[s > 0])})
    luz('palco_t', 'AREA', (X, 2, 16), (X, 2, 0), 8, {'palco_c': (2200, (0.8, 0.5, 1.0))})

    # a posse do presidente da escola
    X = ESCOLA
    caixa('grama', (120, 80, 0.4), (X, 20, -0.25), mat('grama', '#5fc22c', 0.9), chanfro=0)
    caixa('predio', (46, 8, 13), (X, 24, 6.5), mat('reboco_escola', '#ffc93a', 0.7))
    caixa('predio_t', (47, 9, 0.9), (X, 24, 13.4), mat('telha_e', '#f0842e', 0.7))
    for x in (-16, -9, 9, 16):
        janela(X + x, 19.9, 8.4, 3.8, 3.4)
    for x in (-5, 5):
        forma('coluna', 'cilindro', (X + x, 17, 5.5), b, vertices=32, radius=0.8, depth=11)
    caixa('palanque', (16, 10, 1.0), (X, 5, 0.5), mat('tabua_cais', '#b07a46', 0.7))
    caixa('palanque_t', (4, 11, 0.08), (X, 4, 1.03), mat('lona_capa', '#c8202c', 0.8), chanfro=0.02)
    caixa('pulpito', (2.8, 1.3, 2.3), (X, 0.6, 2.15), mat('madeira_pulpito', '#8a4f24', 0.5))
    forma('pulpito_d', 'cilindro', (X, -0.1, 2.4), mat('metal_coroa', '#f0c030', 0.22, metal=1.0), giro=(math.pi / 2, 0, 0), vertices=40, radius=0.6, depth=0.12)
    for s in (-1, 1):
        caixa('mastro', (0.25, 0.25, 11), (X + s * 7, 8, 6), mat('ferro_poste', '#f7f5f3', 0.4))
        caixa('bandeira', (3.4, 0.12, 2.2), (X + s * 7 - 1.7, 8, 10.2), mat('lona_band', '#12a832', 0.8))
        forma('bandeira_d', 'cilindro', (X + s * 7 - 1.7, 7.9, 10.2), mat('lona_bd#ffd23a', '#ffd23a', 0.7), giro=(math.pi / 2, 0, 0), vertices=32, radius=0.6, depth=0.12)
    OBJ['confete_v'] = []
    for k in range(80):
        c = cores[k % 6]
        OBJ['confete_v'].append(caixa('confete', (0.16, 0.02, 0.24), (500, 500, 0), mat('plast_cf' + c, c, 0.5), chanfro=0))

    # o quintal do cachorro
    X = QUINTAL
    caixa('grama', (120, 100, 0.4), (X, 20, -0.2), mat('grama', '#5fc22c', 0.9), chanfro=0)
    for k in range(40):
        caixa('cerca', (1.0, 0.25, 3.0), (X - 39 + 2 * k, 18, 1.5), b, chanfro=0.12)
    for z in (0.9, 2.2):
        caixa('cerca_h', (80, 0.2, 0.35), (X, 18.2, z), b)
    caixa('casinha', (4.4, 4.0, 3.2), (X - 6.4, 11, 1.6), mat('reboco_cao', '#e8433a', 0.7))
    for s in (-1, 1):
        caixa('casinha_t', (3.4, 4.8, 0.35), (X - 6.4 + s * 1.25, 11, 4.05), mat('telha_cao', '#2f7de1', 0.7), (0, s * 0.72, 0))
    forma('casinha_p', 'cilindro', (X - 6.4, 8.95, 1.35), mat('plast_preto', '#17181c', 0.5), giro=(math.pi / 2, 0, 0), vertices=40, radius=1.05, depth=0.12)
    for x, y, a, s in ((10, 14, 8, 1), (-16, 24, 9, 2), (17, 25, 9, 3), (2, 27, 10, 4)):
        arvore(X + x, y, a, s, 1.35)
    for x, y, s, c in ((5, 11, 1, '#ffd23a'), (-11.5, 12, 2, '#ff7aa8'), (12, 8, 3, '#ff9a3a')):
        moita(X + x, y, 0, 1.1, s, c)
    for k, (x, z) in enumerate(((-30, 40), (24, 48))):
        nuvem(X + x, 120, z, 2.0, k)
    o = M.r6.vazio('osso', (0, 0, 0))
    forma('osso_c', 'cilindro', (0, 0, 0), b, giro=(0, math.pi / 2, 0), pai=o, vertices=20, radius=0.15, depth=1.1)
    for s in (-1, 1):
        for t in (-1, 1):
            forma('osso_b', 'esfera', (s * 0.6, 0, t * 0.15), b, pai=o, radius=0.2)
    o.location = (500, 500, 0)
    OBJ['osso'] = o

    # a cama no céu dos sonhos
    X = CAMA
    cm = M.r6.vazio('cama', (X, 0, 0))
    caixa('cama_b', (5.4, 8.2, 1.0), (X, 0, 0.1), mat('tabua_cais', '#b07a46', 0.7), pai=cm, chanfro=0.2)
    caixa('cama_c', (5.0, 7.8, 0.9), (X, 0, 0.9), mat('liso_cama', '#fbfaf6', 0.8), pai=cm, chanfro=0.3)
    caixa('cama_cb', (5.6, 0.5, 4.2), (X, 4.2, 1.6), mat('tabua_palco', '#8a5ad0', 0.5), pai=cm, chanfro=0.25)
    caixa('cama_t', (3.6, 1.7, 0.7), (X, 2.9, 1.6), mat('lona_trav#fbfbf7', '#fbfbf7', 0.85), pai=cm, chanfro=0.3)
    caixa('cama_co', (5.3, 5.2, 0.9), (X, -1.5, 2.15), mat('colchonete_cm', '#6a7af0', 0.85), pai=cm, chanfro=0.3)
    caixa('cama_co2', (5.4, 0.8, 1.0), (X, 1.0, 2.17), mat('lona_cm2', '#ffd0f0', 0.85), pai=cm, chanfro=0.3)
    OBJ['cama'] = cm
    OBJ['nuvens_c'] = [nuvem_sonho(X + x, y, z, e, k) for k, (x, y, z, e) in enumerate(((0, 0, -2.6, 2.6), (-8, 6, 2, 1.8), (8.5, 5, 0, 1.9), (-5, 14, 8, 2.2), (7, 16, 10, 2.4), (0, 26, 2, 3.4), (-14, 20, -3, 3.0), (15, 22, -4, 3.0), (0, 8, -9, 4.5)))]
    for n in OBJ['nuvens_c']:
        n['p'] = tuple(n.location)
    OBJ['bolhas_c'] = [bolha(k, 1.15) for k in range(6)]
    estrelinhas(110, (X - 14, X + 14, -6, 22, -6, 15), 0.10, 5)
    grupo('noite', lambda: ceu_estrelado(170, (CAMA, 0), 240))
    luz('cama_l', 'AREA', (X - 4, -8, 12), (X, 0, 1), 6, {'cama_c': (1800, (1.0, 0.75, 0.95))})
    luz('cama_l2', 'AREA', (X + 8, 10, 6), (X, 0, 1), 6, {'cama_c': (900, (0.5, 0.8, 1.0))}, sombra=False)

    dias = {k: (5.6, (1.0, 0.94, 0.82)) for k in ('campo_c', 'posse', 'quintal_c')}
    luz('sol', 'SUN', (-18, -26, 30), (0, 4, 0), 0.02, {**dias, 'parque_c': (4.8, (1.0, 0.70, 0.42))})
    for k, X in (('parque_c', PARQUE), ('campo_c', CAMPO), ('posse', ESCOLA), ('quintal_c', QUINTAL)):
        luz('ceu_' + k, 'AREA', (X, -14, 26), (X, 6, 0), 30, {k: (3600, (0.72, 0.84, 1.0))}, sombra=False)


G.Lg.LUGARES.update({'lago': lago, 'ilha': ilha, 'praca': praca, 'padaria': padaria, 'vidas': vidas})
