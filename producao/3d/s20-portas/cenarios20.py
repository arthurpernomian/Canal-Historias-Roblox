"""Os cenários do S20 "Escolha uma porta" (25/12/2026 [usuário: "aprovado, pode seguir com os cenários"]).

- sala3: a sala das três portas, com o relógio no teto (um círculo que esvazia, sem números).
- salao: o salão sem fim de portas coloridas, chão de xadrez, a porta gigante de três fechaduras e o mesmo relógio; atrás de três portas, a neve,
  a piscina de bolinhas e o quarto escuro do monstro (que só vira a cabeça).
- escola: o corredor do S04 (aprovado) com bancos, o sinal na parede, o banheiro e a porta vermelha que dá no salão.
- navio: o convés do cruzeiro em cima do mar, com amurada, cabine, boias, a vara de pesca grande, o peixão e a porta azul em pé no convés.
Nada da referência (palhaço, festa, pizza, monstro de quatro patas); nenhum texto ou número.
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's18-corda'), os.path.join(AQUI, '..', 's11-rolo'), os.path.join(AQUI, '..', 's04-armario')]
import lugares as Lg  # noqa: E402
import motor as M  # noqa: E402
import mundo_grande as MG  # noqa: E402
import peixao as PX  # noqa: E402
import vila18 as V18  # noqa: E402
from motor import caixa, copia, forma, luz, mat, prende, texturas  # noqa: E402

V = Vector
QPS = 30
OBJ = {}
texturas.REGRAS = (('portac_', texturas._metal_pintado), ('parede20', texturas._pintada), ('azulejo', texturas._plastico), ('banco_', lambda m: texturas._madeira(m, 2, 0.8)),
                   *texturas.REGRAS)
M.CEUS.update({
    'sala': ((0.85, 0.80, 0.95), (0.70, 0.66, 0.90), 0.45, 0.0),
    'salao': ((0.93, 0.88, 1.0), (0.80, 0.78, 1.0), 0.55, 0.010),         # a névoa clara faz o salão sumir ao longe
    'mar': ((0.70, 0.88, 1.0), (0.18, 0.48, 1.0), 1.5, 0.0),
})
CORES = ['#e8413c', '#f39a1e', '#f6cf2a', '#3cb4e6', '#2a62c8', '#8a4fd8', '#ef6fae', '#2ec4a6', '#ffffff', '#c25a2a']


def f_de(t):
    return round(t * QPS) + 1


def _xadrez(nome, c1, c2, lado=2.0):
    """Xadrez em metros (coordenadas do mundo), com verniz: serve para chão de qualquer tamanho."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc, ch, ns, bp = (nt.nodes.new(t) for t in ('ShaderNodeTexCoord', 'ShaderNodeTexChecker', 'ShaderNodeTexNoise', 'ShaderNodeBump'))
    ch.inputs['Scale'].default_value = 1.0 / lado
    for k, c in (('Color1', c1), ('Color2', c2)):
        h = c.lstrip('#')
        ch.inputs[k].default_value = (*[(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)], 1)
    nt.links.new(tc.outputs['Object'], ch.inputs['Vector'])
    nt.links.new(ch.outputs['Color'], b.inputs['Base Color'])
    ns.inputs['Scale'].default_value = 3.0
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    bp.inputs['Strength'].default_value = 0.05
    nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.18
    b.inputs['Coat Weight'].default_value = 0.3
    m['vestido'] = True
    return m


def chao_plano(nome, tam, centro, m):
    bpy.ops.mesh.primitive_plane_add(size=1, location=centro)
    o = bpy.context.object
    o.name, o.scale = nome, (tam[0], tam[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    return o


# ---------------------------------------------------------------- a porta (molduras, almofadas, maçaneta, dobradiça)

def porta(nome, pos, giro, cor, larg=3.4, alt=6.6, lado=1, batente='#f6f2ea'):
    """Porta de verdade numa parede: batente, folha com 4 almofadas em relevo, maçaneta de metal. pos = centro da base, giro = para onde ela olha
    (0 = a frente para -Y). Devolve o eixo da dobradiça (gire em z para abrir: + lado * ângulo)."""
    c, s = math.cos(giro), math.sin(giro)

    def w(x, y, z):                                                          # do espaço da porta para o mundo
        return V((pos[0] + x * c - y * s, pos[1] + x * s + y * c, pos[2] + z))
    bm = mat('portac_batente' + batente, batente, 0.5)
    for x, tx, tz, z in ((-larg / 2 - 0.22, 0.44, alt + 0.4, (alt + 0.4) / 2), (larg / 2 + 0.22, 0.44, alt + 0.4, (alt + 0.4) / 2), (0, larg + 0.88, 0.44, alt + 0.22)):
        caixa(nome + '_batente', (tx, 0.55, tz), w(x, 0, z), bm, giro=(0, 0, giro), chanfro=0.05)
    eixo = bpy.data.objects.new(nome + '_eixo', None)
    bpy.context.scene.collection.objects.link(eixo)
    eixo.location = w(-lado * larg / 2, -0.05, 0)
    eixo.rotation_euler = (0, 0, giro)
    pm = mat('portac_' + cor, cor, 0.45)
    escuro = mat('portac_e' + cor, '#' + ''.join(f'{int(int(cor[i:i + 2], 16) * 0.78):02x}' for i in (1, 3, 5)), 0.5)
    folha = caixa(nome + '_folha', (larg, 0.22, alt), w(0, -0.05, alt / 2), pm, giro=(0, 0, giro), chanfro=0.05)
    pecas = [folha]
    for zx, zz in ((-0.72, 0.30), (0.72, 0.30), (-0.72, 0.73), (0.72, 0.73)):
        for sy in (-1, 1):
            pecas.append(caixa(nome + '_almofada', (larg * 0.33, 0.06, alt * (0.30 if zz < 0.5 else 0.36)), w(zx * larg * 0.3, -0.05 + sy * 0.13, alt * zz), escuro, giro=(0, 0, giro), chanfro=0.04))
    metal = mat('metal_macaneta', '#d9b45a', 0.25, metal=1.0)
    for sy in (-1, 1):
        pecas.append(forma(nome + '_macaneta', 'esfera', w(lado * larg * 0.38, -0.05 + sy * 0.24, alt * 0.47), metal, radius=0.17, segments=16, ring_count=8))
        pecas.append(forma(nome + '_espelho', 'cilindro', w(lado * larg * 0.38, -0.05 + sy * 0.12, alt * 0.47), metal, giro=(math.pi / 2, 0, giro), radius=0.13, depth=0.04, vertices=16))
    for p in pecas:
        prende(p, eixo)
    return eixo


def abre(eixo, pts, lado=1):
    """pts = [(t, fração aberta 0..1)], chaves de quadro na rotação da dobradiça (90 graus = 1)."""
    g0 = eixo.rotation_euler.z if '_g0' not in eixo else eixo['_g0']
    eixo['_g0'] = g0
    for t, q in pts:
        eixo.rotation_euler.z = g0 + lado * q * math.radians(100)
        eixo.keyframe_insert('rotation_euler', index=2, frame=f_de(t))


# ---------------------------------------------------------------- o relógio do teto: um círculo que esvazia

def relogio(nome, centro, raio, pontos, n=60):
    """Aro de metal, fundo escuro e n fatias que brilham; a fatia i some quando o que sobra fica abaixo de i/n. pontos = [(t, fração)] (decrescente)."""
    aro = forma(nome + '_aro', 'anel', centro, mat('metal_relogio', '#c9ced6', 0.22, metal=1.0), major_radius=raio + 0.25, minor_radius=0.22, major_segments=64, minor_segments=12)
    fundo = forma(nome + '_fundo', 'cilindro', V(centro) + V((0, 0, 0.12)), mat('plast_relogio_fundo', '#15131c', 0.5), radius=raio + 0.1, depth=0.12, vertices=64)
    cor = mat('luz_relogio', '#ffd23a', 0.3, emissao=3.0)
    fat = []
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.92) / n
        vs = [(0, 0, 0)] + [(raio * math.sin(a0 + (a1 - a0) * k / 3), raio * math.cos(a0 + (a1 - a0) * k / 3), 0) for k in range(4)]
        me = bpy.data.meshes.new(f'{nome}_f{i}')
        me.from_pydata(vs, [], [(0, 1, 2, 3, 4)])
        o = bpy.data.objects.new(f'{nome}_f{i}', me)
        bpy.context.scene.collection.objects.link(o)
        o.location = V(centro) + V((0, 0, 0.0))
        o.data.materials.append(cor)
        fat.append(o)
    for i, o in enumerate(fat):                                              # some do fim para o começo, como um ponteiro que leva a luz
        lim = i / n
        vis = True
        o.hide_render = False
        o.keyframe_insert('hide_render', frame=1)
        for (t0, q0), (t1, q1) in zip(pontos, pontos[1:]):
            if q0 > lim >= q1:
                tc = t0 + (t1 - t0) * (q0 - lim) / (q0 - q1)
                o.hide_render = True
                o.keyframe_insert('hide_render', frame=f_de(tc))
                vis = False
                break
        if vis and pontos[0][1] <= lim:
            o.hide_render = True
            o.keyframe_insert('hide_render', frame=1)
    for o in (aro, fundo):
        o.rotation_euler = (math.pi, 0, 0)                                    # virado para baixo: quem olha do chão vê o mostrador
    for o in fat:
        o.rotation_euler = (math.pi, 0, 0)
    return fat


# ---------------------------------------------------------------- 1. a sala das três portas

SALA3 = dict(portas=[(-5.2, '#f6cf2a'), (0.0, '#8a4fd8'), (5.2, '#2a62c8')])       # escola, a do Kromo, o cruzeiro


def sala3(cena):
    pw = mat('parede20_sala', '#d9d2e8', 0.85)
    chao_plano('chao', (22, 22), (0, 0, 0), _xadrez('xadrez_sala', '#efe9f6', '#3a3346', 2.2))
    caixa('teto', (22, 22, 0.3), (0, 0, 11.2), mat('parede20_teto', '#c8c0da', 0.9), chanfro=0)
    caixa('par_f', (22, 0.4, 11.4), (0, 8.2, 5.6), pw, chanfro=0)
    caixa('par_t', (22, 0.4, 11.4), (0, -11, 5.6), pw, chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, 22, 11.4), (s * 10, 0, 5.6), pw, chanfro=0)
        caixa('rodape', (0.15, 22, 0.5), (s * 9.78, 0, 0.25), mat('portac_rodape', '#5a4f6e', 0.5), chanfro=0.02)
    caixa('rodape_f', (22, 0.15, 0.5), (0, 7.98, 0.25), mat('portac_rodape', '#5a4f6e', 0.5), chanfro=0.02)
    OBJ['sala_portas'] = []
    for k, (x, cor) in enumerate(SALA3['portas']):
        OBJ['sala_portas'].append(porta(f'p3_{k}', (x, 8.0, 0), math.pi, cor, lado=-1))
    # atrás da porta da escola: um pedaço do corredor (armários); atrás da do cruzeiro: o sol e o céu
    caixa('vao_escola', (4.0, 0.2, 7.0), (-5.2, 9.6, 3.5), mat('vao_escola', '#9fb6d8', 0.6, emissao=1.2), chanfro=0)
    caixa('vao_kromo', (4.0, 0.2, 7.0), (0.0, 9.6, 3.5), mat('vao_kromo', '#fbe9ff', 0.6, emissao=2.4), chanfro=0)
    caixa('vao_mar', (4.0, 0.2, 7.0), (5.2, 9.6, 3.5), mat('vao_mar', '#ffe9a8', 0.6, emissao=4.0), chanfro=0)
    luz('sol_porta3', 'AREA', (5.2, 9.2, 3.5), (5.2, 0, 1), 3.5, {'sala': (900, (1.0, 0.86, 0.55))})
    relogio('rel3', (0, 0, 11.0), 3.0, [(0.0, 1.0), (6.6, 1.0), (17.6, 0.0)])
    for k, x in enumerate((-6, 0, 6)):
        caixa(f'lumi{k}', (3.4, 1.2, 0.12), (x, -5.5, 11.0), mat('painel_sala', '#fff4e0', 0.5, emissao=5.0), chanfro=0.02)
        luz(f'lumi_l{k}', 'AREA', (x, -5.5, 10.8), (x, -5.5, 0), 3.0, {'sala': (700, (1.0, 0.92, 0.82))})
    luz('rebate_sala', 'AREA', (0, 0, 0.3), (0, 0, 9), 12.0, {'sala': (500, (0.95, 0.90, 1.0))}, sombra=False, nevoa=0.0)


# ---------------------------------------------------------------- 2. o salão das portas

LARG, COMP, PASSO = 13.0, 150.0, 5.6       # meia largura, comprimento, distância entre portas
NEVE, BOLAS, MONSTRO, VERMELHA, AZUL, AZUL_FIM = (-1, 3), (-1, 4), (1, 4), (1, 12), (-1, 13), (-1, 24)     # (lado, índice) das portas que importam
SAIDA_Y = 142.0


def y_porta(i):
    return 8.0 + i * PASSO


def em_porta(lado, i, recuo=2.4):
    """O ponto no chão do salão em frente à porta (lado, i), a `recuo` dela."""
    return V((lado * (LARG - recuo), y_porta(i), 0))


def _bolas(centro, tam, n=520, semente=4):
    r = random.Random(semente)
    base = {}
    for k, c in enumerate(('#e8413c', '#f6cf2a', '#3cb4e6', '#2ec4a6', '#ef6fae', '#f39a1e')):
        base[k] = forma(f'bola_b{k}', 'esfera', (centro[0], centro[1], -50), mat(f'plast_bola{k}', c, 0.25), radius=0.42, segments=20, ring_count=10)
    for i in range(n):
        x = centro[0] + r.uniform(-tam[0] / 2, tam[0] / 2)
        y = centro[1] + r.uniform(-tam[1] / 2, tam[1] / 2)
        copia(base[i % 6], (x, y, 0.3 + 0.62 * (i % 4) + r.uniform(0, 0.2)))


def salao(cena, monstro=True):
    pw = mat('parede20_salao', '#f3e9ff', 0.85)
    chao_plano('chao', (2 * LARG + 2, COMP + 30), (0, COMP / 2, 0), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6))
    caixa('teto', (2 * LARG + 2, COMP + 30, 0.3), (0, COMP / 2, 12.5), mat('parede20_teto2', '#efe4fb', 0.9), chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, COMP + 30, 12.6), (s * (LARG + 0.2), COMP / 2, 6.3), pw, chanfro=0)
        caixa('rodape', (0.15, COMP + 30, 0.5), (s * (LARG - 0.02), COMP / 2, 0.25), mat('portac_rodape2', '#6b5a8a', 0.5), chanfro=0.02)
    caixa('par_atras', (2 * LARG + 2, 0.4, 12.6), (0, -2, 6.3), pw, chanfro=0)
    OBJ['portas'] = {}
    k = 0
    for i in range(int((SAIDA_Y - 12) / PASSO)):
        for s in (-1, 1):
            cor = CORES[(k * 3 + i) % len(CORES)]
            if (s, i) in (VERMELHA,):
                cor = '#d8202c'
            if (s, i) in (AZUL, AZUL_FIM):
                cor = '#2a62c8'
            OBJ['portas'][(s, i)] = porta(f'ps_{s}_{i}', (s * LARG, y_porta(i), 0), -s * math.pi / 2, cor, lado=1)
            k += 1
    # a saída: porta gigante dupla com as três fechaduras
    caixa('par_fundo', (2 * LARG + 2, 0.6, 12.6), (0, SAIDA_Y + 1.0, 6.3), pw, chanfro=0)
    madeira = V18._mat_tex('saida_madeira', 'rough_pine_door', 0.3, (0.55, 0.36, 0.22))
    ferro = mat('metal_ferro', '#2c2c33', 0.35, metal=1.0)
    OBJ['saida'] = []
    for s in (-1, 1):
        e = bpy.data.objects.new(f'saida_eixo{s}', None)
        bpy.context.scene.collection.objects.link(e)
        e.location = (s * 5.4, SAIDA_Y, 0)
        caixa(f'saida_folha{s}', (5.3, 0.6, 11.0), (s * 2.7, SAIDA_Y, 5.5), madeira, chanfro=0.08)
        pecas = [bpy.data.objects[f'saida_folha{s}']]
        for z in (1.5, 5.5, 9.5):
            pecas.append(caixa(f'saida_cinta{s}', (5.3, 0.75, 0.45), (s * 2.7, SAIDA_Y - 0.05, z), ferro, chanfro=0.05))
            for x in (0.8, 2.7, 4.6):
                pecas.append(forma(f'saida_rebite{s}', 'esfera', (s * x, SAIDA_Y - 0.45, z), ferro, radius=0.13, segments=12, ring_count=6))
        for p in pecas:
            prende(p, e)
        OBJ['saida'].append(e)
    caixa('saida_arco', (12.2, 0.9, 0.9), (0, SAIDA_Y, 11.4), ferro, chanfro=0.1)
    for s in (-1, 1):
        caixa('saida_pilar', (0.9, 0.9, 11.8), (s * 5.85, SAIDA_Y, 5.9), ferro, chanfro=0.1)
    OBJ['fechaduras'] = []
    for k, (x, cor) in enumerate(((-1.6, '#2ec44a'), (0.0, '#f07a22'), (1.6, '#e8a93a'))):      # Kromo, Léo, Teteu
        pl = caixa(f'fech_placa{k}', (1.1, 0.25, 1.6), (x, SAIDA_Y - 0.45, 5.6), mat('metal_latao', '#c9a04a', 0.25, metal=1.0), chanfro=0.08)
        an = forma(f'fech_anel{k}', 'anel', (x, SAIDA_Y - 0.62, 5.8), mat(f'luz_fech{k}', cor, 0.3, emissao=0.6), giro=(math.pi / 2, 0, 0), major_radius=0.32, minor_radius=0.07, major_segments=24, minor_segments=8)
        caixa(f'fech_furo{k}', (0.14, 0.1, 0.5), (x, SAIDA_Y - 0.62, 5.6), mat('plast_furo', '#050505', 0.6), chanfro=0.02)
        prende(pl, OBJ['saida'][0 if x < 0.1 else 1])
        prende(an, OBJ['saida'][0 if x < 0.1 else 1])
        OBJ['fechaduras'].append(an)
    caixa('saida_luz', (10.6, 0.2, 10.8), (0, SAIDA_Y + 0.8, 5.4), mat('vao_saida', '#fff6d8', 0.5, emissao=8.0), chanfro=0)
    relogio('relS', (0, 34, 12.3), 4.0, [(0.0, 1.0), (20.0, 1.0), (62.8, 0.55), (116.0, 0.05), (120.6, 0.0)])
    for k, y in enumerate(range(4, int(COMP), 12)):
        caixa(f'lustre{k}', (4.0, 1.4, 0.15), (0, y, 12.3), mat('painel_salao', '#fff8ea', 0.5, emissao=5.0), chanfro=0.03)
        if k < 7:
            luz(f'lustre_l{k}', 'AREA', (0, y, 12.0), (0, y, 0), 4.0, {'salao': (900, (1.0, 0.94, 0.86))})
    luz('rebate_salao', 'AREA', (0, 30, 0.3), (0, 30, 9), 24.0, {'salao': (900, (1.0, 0.94, 1.0))}, sombra=False, nevoa=0.0)
    luz('saida_l', 'AREA', (0, SAIDA_Y - 1.0, 6), (0, SAIDA_Y - 10, 3), 8.0, {'salao': (1200, (1.0, 0.93, 0.75))})
    # atrás das portas: a neve, a piscina de bolinhas e o quarto escuro
    xs = -(LARG + 6.5)
    y = y_porta(NEVE[1])
    chao_plano('neve_chao', (12, 5.2), (xs, y, 0.02), mat('neve_m', '#f4f8ff', 0.6))
    for i in range(14):
        forma('neve_monte', 'esfera', (xs + random.Random(i).uniform(-5, 5), y + random.Random(i + 9).uniform(-2.2, 2.2), 0), mat('neve_m', '#f4f8ff', 0.6), (2.0, 1.4, 0.6), radius=1.0, segments=24, ring_count=12)
    caixa('neve_ceu', (0.2, 5.4, 12), (xs - 6, y, 6), mat('vao_neve', '#dfeeff', 0.5, emissao=2.5), chanfro=0)
    luz('neve_l', 'AREA', (xs - 3, y, 10), (xs + 6, y, 0), 6.0, {'salao': (1600, (0.80, 0.90, 1.0))})
    y = y_porta(BOLAS[1])
    _bolas((xs, y), (11, 4.6))
    caixa('bolas_par', (0.2, 5.4, 12), (xs - 6, y, 6), mat('parede20_bolas', '#ffd6ec', 0.8), chanfro=0)
    luz('bolas_l', 'AREA', (xs, y, 10), (xs, y, 0), 5.0, {'salao': (1300, (1.0, 0.92, 0.88))})
    for yy in (y_porta(NEVE[1]) + 2.8, y_porta(BOLAS[1]) + 2.8, y_porta(NEVE[1]) - 2.8):
        caixa('divisa', (12.6, 0.3, 12.6), (xs, yy, 6.3), pw, chanfro=0)
    xm = LARG + 6.5
    y = y_porta(MONSTRO[1])
    chao_plano('escuro_chao', (12, 5.2), (xm, y, 0.02), V18._mat_tex('escuro_tabua', 'old_wood_floor', 0.4, (0.25, 0.22, 0.2)))
    for yy in (y - 2.8, y + 2.8):
        caixa('escuro_par', (12.6, 0.3, 12.6), (xm, yy, 6.3), mat('parede20_escura', '#1a1720', 0.9), chanfro=0)
    caixa('escuro_fundo', (0.3, 5.6, 12.6), (xm + 6, y, 6.3), mat('parede20_escura', '#1a1720', 0.9), chanfro=0)
    if monstro:
        import monstro_porta as MP
        import goblin_rig as GR
        objs, arm = GR.monta()
        GR.pose_parado(arm)
        arm.location, arm.rotation_euler, arm.scale = (xm + 2.5, y, 0), (0, 0, -math.pi / 2), (2.6, 2.6, 2.6)   # de costas para a porta
        OBJ['monstro'] = arm
        for o in objs:
            o['vestido'] = True
        MP.cabeca_vira(arm, 0, 1)
    luz('escuro_l', 'SPOT', (LARG + 0.5, y, 7.5), (xm + 2.5, y, 3), 40, {'salao': (900, (1.0, 0.80, 0.6))})


# ---------------------------------------------------------------- 3. a escola

def sinal(nome, pos, giro=0.0):
    """O sinal da escola: campainha redonda vermelha com cúpula de metal e o martelinho."""
    c = V(pos)
    caixa(nome + '_base', (0.9, 0.25, 0.9), c, mat('portac_sinal_base', '#2b2b30', 0.5), giro=(0, 0, giro), chanfro=0.06)
    cup = forma(nome + '_cupula', 'esfera', c + V((0, -0.35, 0)), mat('metal_sinal', '#d8202c', 0.25, metal=0.6), (1, 0.5, 1), giro=(0, 0, giro), radius=0.55, segments=32, ring_count=16)
    mart = forma(nome + '_martelo', 'esfera', c + V((0, -0.62, -0.62)), mat('metal_martelo', '#c9ced6', 0.2, metal=1.0), radius=0.12, segments=12, ring_count=6)
    OBJ[nome] = (cup, mart)
    return cup, mart


def toca(nome, t0, t1):
    """O martelinho bate rápido na cúpula entre t0 e t1 (tremidinha de 15 Hz)."""
    cup, mart = OBJ[nome]
    z0 = mart.location.z
    for f in range(f_de(t0), f_de(t1) + 1):
        mart.location.z = z0 + (0.10 if f % 2 else 0.0)
        mart.keyframe_insert('location', index=2, frame=f)
    mart.location.z = z0
    mart.keyframe_insert('location', index=2, frame=f_de(t1) + 1)


def escola(cena):
    Lg.corredor(cena)
    sinal('sinal', (7.85, -6.0, 8.2), giro=math.pi / 2)
    for k, y in enumerate((-22, -12, 2, 14)):                                 # os bancos onde todo mundo senta quando o sinal toca
        caixa(f'banco_{k}', (1.4, 6.0, 0.3), (-6.4, y, 1.6), mat('banco_madeira', '#b07a46', 0.6), chanfro=0.06)
        for dy in (-2.5, 2.5):
            caixa(f'banco_pe{k}', (1.2, 0.3, 1.5), (-6.4, y + dy, 0.75), mat('metal_pe_banco', '#3b3f4a', 0.4, metal=0.8), chanfro=0.03)
    # a porta vermelha no fim do corredor, que dá no salão (cor de cada lado igual à do salão)
    OBJ['vermelha_escola'] = porta('pv', (0, -30.0, 0), 0.0, '#d8202c', lado=1)
    caixa('pv_salao', (5.0, 0.3, 8.0), (0, -33.5, 4.0), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6), chanfro=0)
    chao_plano('pv_chao', (6, 5), (0, -32.5, 0.01), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6))
    for k, (x, cor) in enumerate(((-2.2, '#f6cf2a'), (2.2, '#3cb4e6'))):
        caixa(f'pv_porta_fundo{k}', (1.8, 0.2, 6.0), (x, -33.3, 3.0), mat('portac_' + cor, cor, 0.45), chanfro=0.04)
    luz('pv_l', 'AREA', (0, -32.5, 7.5), (0, -32.5, 0), 4.0, {'dentro': (700, (1.0, 0.94, 0.86))})
    banheiro((60, 0, 0))


def banheiro(o):
    """O banheiro da escola, ao lado: azulejo, cabines e a privada onde o Léo se esconde."""
    ox, oy, _ = o
    az = mat('azulejo_b', '#dfeef2', 0.25)
    chao_plano('ban_chao', (16, 16), (ox, oy, 0.01), _xadrez('xadrez_ban', '#eef3f6', '#9fb6c4', 0.8))
    for x, y, tx, ty in ((ox, oy + 6, 16, 0.3), (ox - 6, oy, 0.3, 16), (ox + 6, oy, 0.3, 16), (ox, oy - 8, 16, 0.3)):
        caixa('ban_parede', (tx, ty, 11), (x, y, 5.5), az, chanfro=0)
    caixa('ban_teto', (16, 16, 0.3), (ox, oy, 11), mat('parede20_tetob', '#f2f2f0', 0.9), chanfro=0)
    for k, x in enumerate((-3.0, 1.0)):
        caixa(f'ban_divisa{k}', (0.15, 4.4, 6.0), (ox + x - 1.8, oy + 3.6, 3.6), mat('portac_cabine', '#5fa8d8', 0.4), chanfro=0.03)
    caixa('ban_divisa2', (0.15, 4.4, 6.0), (ox + 3.0, oy + 3.6, 3.6), mat('portac_cabine', '#5fa8d8', 0.4), chanfro=0.03)
    porc = mat('plast_porcelana', '#f6f6f2', 0.12)
    caixa('privada_base', (1.2, 1.6, 1.4), (ox + 1.0, oy + 4.6, 0.7), porc, chanfro=0.25)
    caixa('privada_tampa', (1.5, 1.9, 0.18), (ox + 1.0, oy + 4.5, 1.5), porc, chanfro=0.08)
    caixa('privada_caixa', (2.0, 0.8, 2.0), (ox + 1.0, oy + 5.6, 2.4), porc, chanfro=0.15)
    caixa('ban_pia', (2.4, 1.4, 0.5), (ox - 5.1, oy - 3.0, 3.2), porc, chanfro=0.15)
    caixa('ban_espelho', (0.1, 2.6, 2.2), (ox - 5.8, oy - 3.0, 5.6), mat('metal_espelho', '#d8e4ea', 0.05, metal=1.0), chanfro=0.02)
    caixa('ban_lumi', (3, 1, 0.1), (ox, oy, 10.9), mat('painel_ban', '#f4fbff', 0.5, emissao=6.0), chanfro=0.02)
    luz('ban_l', 'AREA', (ox, oy, 10.6), (ox, oy, 0), 4.0, {'dentro': (900, (0.92, 0.97, 1.0))})


BANHEIRO = V((60, 0, 0))

# ---------------------------------------------------------------- 4. o navio

def navio(cena):
    deck = V18._mat_tex('deck_madeira', 'old_wood_floor', 0.25, (0.85, 0.70, 0.52))
    chao_plano('convés', (30, 70), (0, 0, 0), deck)
    branco = mat('portac_casco', '#f4f6f8', 0.35)
    azul = mat('portac_faixa', '#1f3f8a', 0.4)
    for s in (-1, 1):                                                         # o casco: borda branca com faixa azul, descendo até a água
        caixa('casco', (0.8, 70, 14), (s * 15.4, 0, -6.5), branco, chanfro=0.1)
        caixa('casco_faixa', (0.85, 70, 1.0), (s * 15.4, 0, -2.2), azul, chanfro=0.05)
        for y in range(-33, 34, 3):                                           # a amurada: balaústres e dois corrimãos
            forma('balaustre', 'cilindro', (s * 14.7, y, 1.25), branco, radius=0.09, depth=2.5, vertices=10)
        for z in (1.2, 2.5):
            caixa('corrimao', (0.25, 70, 0.22), (s * 14.7, 0, z), mat('banco_corrimao', '#b07a46', 0.4), chanfro=0.06)
    # a cabine com escotilhas
    caixa('cabine', (8, 22, 7.5), (-9.5, 8, 3.75), branco, chanfro=0.2)
    caixa('cabine_teto', (9, 23, 0.5), (-9.5, 8, 7.75), azul, chanfro=0.15)
    for y in range(0, 17, 4):
        forma('escotilha', 'anel', (-5.45, y, 4.6), mat('metal_latao2', '#c9a04a', 0.25, metal=1.0), giro=(0, math.pi / 2, 0), major_radius=0.55, minor_radius=0.12, major_segments=24, minor_segments=8)
        forma('escotilha_vidro', 'cilindro', (-5.48, y, 4.6), mat('vidro_escotilha', '#6fb6e8', 0.05, emissao=0.3), giro=(0, math.pi / 2, 0), radius=0.5, depth=0.06, vertices=24)
    for k, (y, z) in enumerate(((-6, 3.2), (20, 3.2))):
        MG.poe(MG.kit('lifebuoy'), (-5.35, y + 4, z), math.pi / 2, 1.6, nome=f'boia{k}')
    for k, y in enumerate((-24, -20)):
        MG.poe(MG.kit('wooden_barrels_01'), (-11.0, y, 0), 0.3 * k, 1.3, nome=f'barril{k}')
    for k, y in enumerate((-12, -4)):                                       # espreguiçadeiras de lona listrada
        caixa(f'banco_espreg{k}', (2.4, 5.0, 0.25), (8.5, y, 1.1), mat('banco_madeira', '#b07a46', 0.6), giro=(0.18, 0, 0), chanfro=0.05)
        caixa(f'lona_espreg{k}', (2.2, 3.0, 0.12), (8.5, y + 1.6, 1.9), mat('lona_azul', '#3c8ad8', 0.8), giro=(0.9, 0, 0), chanfro=0.03)
    # o mar e o céu
    bpy.ops.mesh.primitive_plane_add(size=2400, location=(0, 0, -12))
    mar = bpy.context.object
    mar.name = 'mar'
    mar.data.materials.append(MG.mat_mar())
    sol = luz('sol_mar', 'SUN', (40, -60, 60), (0, 0, 0), 0.03, {'mar': (4.5, (1.0, 0.95, 0.85))})
    sol.rotation_euler = V((-0.4, 0.6, -0.7)).to_track_quat('-Z', 'Y').to_euler()
    # a vara de pesca grande presa na amurada, a ponta lá fora em cima do mar
    pts = [V((13.2, 0, 1.0)), V((14.6, 0, 3.2)), V((18.0, 0, 6.8)), V((22.5, 0, 9.0)), V((26.0, 0, 9.4))]
    cu = bpy.data.curves.new('vara', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', 0.12, 3
    sp = cu.splines.new('NURBS')
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (*q, 1)
    sp.use_endpoint_u, sp.order_u = True, 3
    vara = bpy.data.objects.new('vara', cu)
    vara.data.materials.append(mat('metal_vara', '#2a2a30', 0.3, metal=0.6))
    bpy.context.scene.collection.objects.link(vara)
    forma('carretilha', 'cilindro', (14.0, 0, 2.2), mat('metal_carretilha', '#c9ced6', 0.2, metal=1.0), giro=(math.pi / 2, 0, 0), radius=0.55, depth=0.5, vertices=24)
    OBJ['ponta'] = V((26.0, 0, 9.4))
    linha = forma('linha', 'cilindro', (26.0, 0, 7.0), mat('lona_linha', '#f2f2f2', 0.5), radius=0.03, depth=1.0, vertices=6)
    for v in linha.data.vertices:                                          # origem no alto: escalar em z desce a linha
        v.co.z -= 0.5
    linha.location = OBJ['ponta']
    OBJ['linha'] = linha
    # a sombra no mar e o peixão
    bpy.ops.mesh.primitive_circle_add(vertices=48, radius=1.0, fill_type='NGON', location=(30, 6, -11.9))
    sombra = bpy.context.object
    sombra.name, sombra.scale = 'sombra_peixe', (26, 9, 1)
    ms = bpy.data.materials.new('sombra_peixe')
    ms.use_nodes = True
    b = ms.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.0, 0.01, 0.015, 1)
    b.inputs['Alpha'].default_value = 0.0
    ms['vestido'] = True
    if hasattr(ms, 'surface_render_method'):
        ms.surface_render_method = 'BLENDED'
    sombra.data.materials.append(ms)
    OBJ['sombra'] = b.inputs['Alpha']
    P = PX.peixao('peixao', (30, 0, -60), esc=2.2, giro=math.pi)
    OBJ['peixe'] = P
    # a porta azul em pé no convés (dá no salão)
    OBJ['azul_navio'] = porta('pa', (-2.0, -26.0, 0), 0.0, '#2a62c8', lado=1)
    caixa('pa_salao', (4.0, 0.3, 7.0), (-2.0, -26.9, 3.5), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6), chanfro=0)
    # o respingo (some até a hora do splash)
    OBJ['respingo'] = []
    r = random.Random(7)
    for i in range(40):
        a = r.uniform(0, 2 * math.pi)
        o = forma('respingo', 'esfera', (30 + 4 * math.cos(a), 0 + 4 * math.sin(a), -60), mat('agua_espuma', '#eef6fa', 0.2), radius=r.uniform(0.6, 1.4), segments=12, ring_count=6)
        OBJ['respingo'].append((o, a, r.uniform(6, 16), r.uniform(4, 10)))


def splash(t0, centro=(30, 0, -12)):
    """Respingos sobem e caem em volta do ponto (1,1 s)."""
    for o, a, alt, ab in OBJ['respingo']:
        for k in range(12):
            u = k / 11
            t = t0 + 1.1 * u
            o.location = (centro[0] + math.cos(a) * ab * u, centro[1] + math.sin(a) * ab * u, centro[2] + 4 * alt * u * (1 - u))
            o.keyframe_insert('location', frame=f_de(t))
        o.location = (centro[0], centro[1], -60)
        o.keyframe_insert('location', frame=f_de(t0) - 1)
        o.keyframe_insert('location', frame=f_de(t0 + 1.2) + 1)
