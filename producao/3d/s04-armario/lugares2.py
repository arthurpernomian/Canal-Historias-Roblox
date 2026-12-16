"""Lugares e personagens da segunda metade do S04: o armário por dentro, o corredor em todos os estados, a cantina, a quadra, o portão e a
sala de aula; as duas mães, os alunos e o Turbinho."""
import math
import os
import random

import bpy
from mathutils import Vector

import lugares as Lg
import motor as M
from lugares import OBJ, arvore, baloes, janela, moita, nuvem
from motor import B, caixa, chave, copia, forma, luz, mat, prende, texturas

V = Vector
cs, menina, estilos = M.cs, M.menina, None
L = menina.L                                                         # elenco: roupas e cabelos
texturas.REGRAS = (('biscoito', texturas._concreto), ('lona', texturas._emborrachado), ('quadra_piso', texturas._concreto), *texturas.REGRAS)


def _limpa(*nomes):
    """Tira a animação antiga dos objetos e luzes que vieram da cena do armário."""
    for n in nomes:
        o = bpy.data.objects.get(n)
        if o:
            o.animation_data_clear()
            if getattr(o, 'data', None) and hasattr(o.data, 'animation_data_clear'):
                o.data.animation_data_clear()


# ---------------------------------------------------------------- o armário por dentro

def armario(cena):
    """A sala do material de educação física, com a porta fechada, as dobradiças do lado de dentro e a lanterna."""
    antes = set(bpy.data.objects)
    cs.sala_ed_fisica()
    for o in set(bpy.data.objects) - antes:                                                     # as luzes antigas saem; entram as daqui
        if o.type == 'LIGHT':
            bpy.data.objects.remove(o, do_unlink=True)
    lamp = bpy.data.materials['lampada']
    lamp.node_tree.animation_data_clear()
    M.EMIS.append((lamp.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], {'lampada': 25.0}))
    M.acabamento.decorar()
    # parede da porta: fecha o vão, com a porta azul e duas dobradiças grandes
    pq = bpy.data.materials['sala_parede']
    caixa('par_cima', (0.3, 5.2, 3.0), (-8.3, 0, 9.5), pq, chanfro=0)
    azul, met = mat('porta_azul', '#2f7de1', 0.4), mat('liso_dob', '#d5d9e0', 0.25, metal=1.0)
    for y in (-2.5, 2.5):
        caixa('batente', (0.6, 0.5, 8.4), (-8.15, y, 4.2), azul)
    caixa('batente', (0.6, 5.5, 0.5), (-8.15, 0, 8.25), azul)
    e = M.r6.vazio('eixo_porta', (-8.1, 2.25, 0))
    OBJ['porta_dentro'] = e
    caixa('porta', (0.22, 4.5, 8.0), (-8.1, 0, 4.0), azul, pai=e)
    for z in (2.2, 5.8):
        caixa('almofada', (0.1, 3.3, 2.8), (-8.24, 0, z), mat('porta_azul2', '#3f8dee', 0.4), pai=e, chanfro=0.05)
    OBJ['pinos'] = []
    for z in (1.5, 4.1, 6.7):
        caixa('dob_chapa', (0.06, 1.1, 0.75), (-8.26, 1.72, z), met, pai=e, chanfro=0.02)
        caixa('dob_chapa', (0.06, 0.5, 0.75), (-8.47, 2.55, z), met, chanfro=0.02)
        for k in (-1, 0, 1):
            forma('dob_anel', 'cilindro', (-8.36, 2.25, z + 0.26 * k), met, vertices=24, radius=0.15, depth=0.22)
        p = forma('pino', 'cilindro', (-8.36, 2.25, z + 0.06), mat('metal_pino', '#e8c04a', 0.22, metal=1.0), vertices=20, radius=0.075, depth=1.0)
        forma('pino_cabeca', 'esfera', (-8.36, 2.25, z + 0.58), mat('metal_pino', '#e8c04a', 0.22, metal=1.0), pai=p, radius=0.13)
        p['z'] = p.location.z
        OBJ['pinos'].append(p)
    # grade de ventilação
    caixa('vent_fundo', (0.1, 2.0, 1.3), (-8.46, 4.2, 9.0), mat('vidro_vent', '#26305f', 0.6), chanfro=0)
    for k in range(5):
        caixa('vent_al', (0.18, 2.0, 0.09), (-8.5, 4.2, 8.5 + 0.26 * k), mat('vent2', '#c3cad3', 0.5), chanfro=0)
    # objetos: a bola que cai, a lanterna, as bolachas e a régua
    OBJ['bola_cai'] = forma('bola_cai', 'esfera', (500, 500, 0), mat('bola1', '#f07a1a', 0.5), radius=0.62, segments=32, ring_count=16)
    am, pr = mat('plast_lanterna', '#ffc21c', 0.4), mat('plast_preto', '#1a1b20', 0.5)
    t = forma('lanterna', 'cilindro', (-11.0, -0.1, 0.25), am, giro=(0, math.pi / 2, 0.15), vertices=28, radius=0.2, depth=1.1)
    forma('lanterna_boca', 'cone', (-11.68, -0.2, 0.27), pr, giro=(0, -math.pi / 2, 0.15), pai=t, vertices=28, radius1=0.2, radius2=0.36, depth=0.4)
    forma('lanterna_luz', 'cilindro', (-11.89, -0.23, 0.27), mat('lanterna_l', '#fff2c0', 0.2, emissao=18.0), giro=(0, math.pi / 2, 0.15), pai=t, vertices=28, radius=0.31, depth=0.03)
    OBJ['lanche'] = []
    for k, x in enumerate((-0.75, -0.28, 0.28, 0.75)):
        o = forma('bolacha', 'cilindro', (-11.2, x, 0.62), mat('biscoito', '#c98a4a', 0.8), vertices=32, radius=0.2, depth=0.1)
        OBJ['lanche'].append(o)
        for j in range(5):
            a = j * 1.3 + k
            OBJ['lanche'].append(forma('gota', 'esfera', (-11.2 + 0.11 * math.cos(a), x + 0.11 * math.sin(a), 0.68), mat('plast_choco', '#4a2612', 0.5), radius=0.035, segments=10, ring_count=6))
    r = caixa('regua', (0.26, 2.3, 0.05), (-10.78, 0, 0.60), mat('movel_regua', '#f0b050', 0.5), chanfro=0.01)
    OBJ['lanche'] += [r, caixa('caixote', (1.5, 2.7, 0.55), (-11.05, 0, 0.28), mat('caixa_lanche', '#b98a55', 0.8))]
    for k in range(12):
        OBJ['lanche'].append(caixa('risco', (0.12 if k % 3 == 0 else 0.07, 0.02, 0.01), (-10.72, -1.05 + 0.19 * k, 0.63), pr, chanfro=0))
    luz('lampada_l', 'POINT', (-14, 0, 9.1), (0, 0, 0), 0.3, {'lampada': (2200, (1.0, 0.85, 0.6))})
    luz('teto_a', 'AREA', (-14, 0, 10.7), (-14, 0, 0), 8.0, {'lampada': (700, (1.0, 0.9, 0.75)), 'lanterna': (420, (0.46, 0.54, 1.0))})
    luz('rebate_a', 'AREA', (-14, 0, 0.25), (-14, 0, 9), 10.0, {'lampada': (170, (1.0, 0.86, 0.70)), 'lanterna': (150, (0.55, 0.58, 1.0))}, sombra=False, nevoa=0.0)
    luz('lanterna_spot', 'SPOT', (-11.9, -0.23, 0.35), (-18.5, -1.0, 3.4), 64, {'lanterna': (3200, (1.0, 0.80, 0.46))})
    luz('lanterna_volta', 'AREA', (-17.5, 0, 3.0), (-12, 0, 3.2), 5.0, {'lanterna': (420, (1.0, 0.78, 0.48))}, sombra=False, nevoa=0.0)
    luz('vent_luar', 'SPOT', (-8.8, 4.2, 9.2), (-15, 0.5, 1.5), 38, {'lanterna': (800, (0.45, 0.6, 1.0))})


# ---------------------------------------------------------------- o corredor em todos os estados

def corredor(cena):
    Lg.corredor(cena)
    for mt in bpy.data.materials:                                                               # a janela do fundo também apaga à noite
        b = mt.node_tree.nodes.get('Principled BSDF') if mt.node_tree else None
        if b and mt.name != 'painel_c' and b.inputs['Emission Strength'].default_value > 0.2 and b.inputs['Emission Color'].default_value[0] + b.inputs['Emission Color'].default_value[2] > 0.05:
            v = b.inputs['Emission Strength'].default_value
            M.EMIS.append((b.inputs['Emission Strength'], {'dentro': v, 'manha_c': v, 'noite_c': 0.10 * v}))
    for o, c in M.LUZES:                                                                        # os mesmos painéis, apagados à noite e acesos na segunda
        if o.name.startswith(('painel_l', 'rebate_c', 'sol_c')):
            c['manha_c'] = (c['dentro'][0] * (1.15 if 'sol' in o.name else 0.9), c['dentro'][1])
    M.EMIS.append((bpy.data.materials['painel_c'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], {'dentro': 8.0, 'manha_c': 8.0, 'noite_c': 0.03}))
    for k, y in enumerate((-16.0, -3.0, 10.0)):
        luz(f'luar_c{k}', 'AREA', (-1.0, y, 11.5), (-1.0, y, 0), 7.0, {'noite_c': (420, (0.42, 0.50, 1.0))}, sombra=False, nevoa=0.3)
    luz('janela_c', 'AREA', (0, 36, 7), (0, 0, 3), 6.0, {'noite_c': (2600, (0.55, 0.62, 1.0))})
    luz('saida_c', 'POINT', (0, 8, 11.6), (0, 0, 0), 0.3, {'noite_c': (260, (0.25, 1.0, 0.45))})
    caixa('saida_placa', (1.8, 0.2, 0.7), (0, 8, 12.2), mat('saida_m', '#38ff7a', 0.4, emissao=2.5))
    d = OBJ['dobradica']
    prende(bpy.data.objects['cadeado'], d)
    # o vão do armário tem a sala atrás (para quando a porta cai)
    pq = mat('sala_parede_esc2', '#8f98ad', 0.9)
    caixa('prat_fundo', (0.4, 9, 0.3), (-14.0, 0, 3.0), mat('prateleira', '#b07a46', 0.7))
    caixa('prat_fundo', (0.4, 9, 0.3), (-14.0, 0, 5.6), mat('prateleira', '#b07a46', 0.7))
    for k in range(8):
        forma('bola_f', 'esfera', (-13.9, -3.4 + 1.0 * k, 3.75 + 2.6 * (k % 2)), mat(f'bola{k % 6}', '#ffffff', 0.5), radius=0.5, segments=20, ring_count=10)
    caixa('fundo_claro', (0.1, 9, 9), (-14.3, 0, 4.6), pq, chanfro=0)
    # a porta da sala dos professores vira uma porta que abre
    p = bpy.data.objects['porta_prof']
    e = M.r6.vazio('eixo_prof', (7.9, 2.1, 0))
    prende(p, e)
    prende(bpy.data.objects['janela_prof'], e)
    OBJ['porta_prof'] = e
    caixa('vao_prof', (0.2, 4.2, 8), (8.18, 0, 4), mat('liso_vao', '#ffd98a', 0.9, emissao=0.6), chanfro=0)
    OBJ['cascata'] = baloes(190, (500, 501, 500, 501, 0, 1), 12, (0.7, 1.15))
    turbinho()
    OBJ['cobre'] = baloes(26, (500, 501, 500, 501, 0, 1), 5, (0.5, 0.8))


def turbinho():
    """O aspirador robô: redondo, cinza-claro, carinha feliz e luz vermelha na frente. Olha para -X."""
    e = M.r6.vazio('turbinho', (0, 0, 0))
    cz, es = mat('plast_turbo', '#d3d8e0', 0.35), mat('plast_turbo2', '#7b8494', 0.4)
    forma('tb_corpo', 'cilindro', (0, 0, 0.5), cz, pai=e, vertices=48, radius=1.25, depth=0.7)
    forma('tb_aro', 'anel', (0, 0, 0.32), es, pai=e, major_radius=1.25, minor_radius=0.09, major_segments=48, minor_segments=10)
    forma('tb_tampa', 'cilindro', (0.1, 0, 0.92), es, pai=e, vertices=40, radius=0.42, depth=0.16)
    pr, br, rs = mat('plast_preto', '#17181c', 0.25), mat('plast_moldura', '#fbfbf7', 0.4), mat('plast_rosa', '#ff8a9a', 0.5)
    for s in (-1, 1):
        a = s * 0.30
        forma('tb_olho', 'esfera', (-1.22 * math.cos(a), 1.22 * math.sin(a), 0.62), pr, (0.45, 1, 1.35), pai=e, radius=0.11)
        forma('tb_brilho', 'esfera', (-1.275 * math.cos(a), 1.275 * math.sin(a) - 0.03, 0.69), br, pai=e, radius=0.035)
        a = s * 0.55
        forma('tb_boche', 'esfera', (-1.21 * math.cos(a), 1.21 * math.sin(a), 0.47), rs, (0.3, 1, 0.7), pai=e, radius=0.10)
        OBJ.setdefault('escovas', []).append(forma('tb_escova', 'cilindro', (-0.95, s * 0.85, 0.08), mat('plast_escova', '#2f7de1', 0.6), pai=e, vertices=6, radius=0.42, depth=0.05))
    forma('tb_boca', 'esfera', (-1.24, 0, 0.45), mat('plast_boca', '#8a1f2c', 0.5), (0.3, 1.3, 0.8), pai=e, radius=0.10)
    forma('tb_luz', 'esfera', (-1.24, 0, 0.22), mat('tb_luz', '#ff2a2a', 0.3, emissao=14.0), (0.5, 2.0, 0.7), pai=e, radius=0.09)
    l = luz('tb_luz_l', 'POINT', (-1.7, 0, 0.4), (0, 0, 0), 0.15, {'noite_c': (45, (1.0, 0.10, 0.06))})
    prende(l, e)
    e.location = (500, 500, 0)
    OBJ['turbinho'] = e


# ---------------------------------------------------------------- a cantina

def cantina(cena):
    am = mat('sala_parede_c', '#ffcf4a', 0.8)
    piso = cs.textura_checker('piso_ct', '#f3f0fb', '#a9bdec', 14)
    caixa('chao', (20, 24, 0.3), (0, 0, -0.15), {'frente': piso, 'cima': piso}, chanfro=0)
    caixa('teto_ct', (20, 24, 0.3), (0, 0, 10.2), mat('teto_ct', '#f6e6d2', 0.9), chanfro=0)
    caixa('par_f', (20, 0.4, 10.4), (0, 8.2, 5.2), am, chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, 24, 10.4), (s * 9.8, 0, 5.2), am, chanfro=0)
    caixa('balcao', (14, 2.2, 3.2), (0, 6.4, 1.6), mat('ferro_balcao', '#2f7de1', 0.45))
    caixa('balcao_topo', (14.4, 2.6, 0.25), (0, 6.3, 3.3), mat('calcada_balcao', '#f1ead9', 0.4))
    janela(-4.6, 7.95, 6.6, 4.6, 2.8, nome='jn')
    caixa('ceu_noite', (4.3, 0.06, 2.5), (-4.6, 7.86, 6.6), mat('vidro_noite', '#2a2f86', 0.3, emissao=0.9), chanfro=0)
    # o forno aceso, com a bandeja de pão de queijo
    fr, pr = mat('metal_forno', '#b9c0ca', 0.3, metal=1.0), mat('plast_preto', '#1a1b20', 0.4)
    caixa('forno', (4.4, 2.2, 3.4), (3.2, 6.6, 5.1), fr, chanfro=0.1)
    caixa('forno_vao', (3.6, 0.2, 2.2), (3.2, 5.46, 5.0), mat('forno_luz', '#ff9a3a', 0.6, emissao=2.2), chanfro=0.02)
    for k in range(5):
        forma('botao_f', 'cilindro', (1.6 + 0.8 * k, 5.45, 6.5), pr, giro=(math.pi / 2, 0, 0), vertices=20, radius=0.16, depth=0.12)
    b = M.r6.vazio('bandeja', (3.2, 4.6, 3.75))
    OBJ['bandeja'] = b
    caixa('bandeja_c', (3.3, 1.7, 0.14), (3.2, 4.6, 3.55), mat('metal_bandeja', '#8f97a3', 0.35, metal=1.0), pai=b)
    r = random.Random(2)
    for i in range(5):
        for j in range(3):
            o = forma('pao', 'esfera', (2.05 + 0.58 * i, 4.08 + 0.52 * j, 3.8), mat('biscoito_pao', '#e8b45a', 0.75), (1, 1, 0.78), pai=b, radius=0.27 * r.uniform(0.9, 1.1), segments=22, ring_count=12)
    vp = mat('vapor_m', '#ffffff', 0.9, emissao=0.5)
    vp.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.16
    vp.surface_render_method = 'BLENDED'
    OBJ['vapor'] = [forma('vapor', 'esfera', (500, 500, 0), vp, radius=0.42, segments=14, ring_count=8) for _ in range(7)]
    for s in (-1, 1):
        caixa('mesa', (4.6, 2.4, 0.3), (s * 6.4, -2.5, 2.6), mat('plast_mesa', '#ffc928', 0.45))
        caixa('mesa_pe', (0.5, 1.6, 2.5), (s * 6.4, -2.5, 1.25), mat('plast_pe', '#6b7384', 0.5))
        caixa('banco', (4.6, 0.9, 0.25), (s * 6.4, -4.6, 1.5), mat('plast_cadeira', '#2f7de1', 0.45))
    luz('forno_l', 'AREA', (3.2, 5.0, 5.0), (2.0, 0, 4.0), 3.0, {'noite_i': (330, (1.0, 0.58, 0.22))})
    luz('teto_ct1', 'AREA', (0, 1, 9.9), (0, 1, 0), 6.0, {'noite_i': (420, (1.0, 0.85, 0.66))})
    luz('apoio_ct', 'AREA', (3, -6.5, 7.5), (3, 2, 3.5), 5.0, {'noite_i': (650, (1.0, 0.80, 0.60))}, sombra=False)
    luz('luar_ct', 'AREA', (-4.6, 7.4, 6.6), (0, -3, 1), 3.5, {'noite_i': (280, (0.45, 0.55, 1.0))})


# ---------------------------------------------------------------- a quadra à noite

def quadra(cena):
    caixa('quadra_chao', (70, 70, 0.3), (0, 0, -0.15), mat('quadra_piso', '#1f7a5a', 0.6), chanfro=0)
    br = mat('plast_linha', '#f1ead9', 0.7)
    forma('garrafao', 'cilindro', (0, -9.5, 0.004), mat('quadra_piso2', '#e8662a', 0.6), vertices=96, radius=7.0, depth=0.02)
    for r_, y in ((7.0, -9.5), (15.5, -9.5)):
        forma('linha', 'anel', (0, y, 0.0), br, (1, 1, 0.12), major_radius=r_, minor_radius=0.11, major_segments=128, minor_segments=6)
    caixa('linha_r', (60, 0.22, 0.02), (0, 17, 0.005), br, chanfro=0)
    caixa('muro_q', (70, 0.8, 3.2), (0, 26, 1.6), mat('tijolo', '#e8772e', 0.75))
    for s in (-1, 1):
        caixa('poste', (0.5, 0.5, 9), (s * 13, 22, 4.5), mat('ferro_poste', '#2f7de1', 0.45))
        caixa('tabela', (4.2, 0.25, 2.8), (s * 11.4, 21.4, 9.0), mat('plast_moldura', '#fbfbf7', 0.5), s * 0.35)
        forma('aro', 'anel', (s * 11.0, 20.2, 8.1), mat('plast_aro', '#ff5a1c', 0.4), major_radius=0.75, minor_radius=0.07)
        caixa('poste_luz', (0.3, 0.3, 10), (s * 18, 24, 5), mat('plast_preto', '#2a2d3a', 0.5))
        forma('luminaria', 'esfera', (s * 18, 24, 10.3), mat('luminaria_m', '#ffd98a', 0.3, emissao=9.0), radius=0.55)
        luz(f'poste_l{s}', 'POINT', (s * 17, 22, 9.6), (0, 0, 0), 0.5, {'noite': (1500, (1.0, 0.72, 0.38))})
        arvore(s * 24, 32, 9, 5 + s, 1.3)
        arvore(s * 8, 33, 8, 9 + s, 1.2)
    # o céu: lua e estrelas de verdade, que aparecem quando a câmera olha para cima
    forma('lua', 'esfera', (26, 120, 92), mat('lua_m', '#fff3c4', 0.8, emissao=3.5), radius=8.5, segments=48, ring_count=24)
    r = random.Random(7)
    molde = forma('estrela', 'esfera', (0, 0, -300), mat('estrela_m', '#ffffff', 0.5, emissao=7.0), radius=0.34, segments=8, ring_count=6)
    for k in range(260):
        a, e = r.uniform(0, 2 * math.pi), math.asin(r.uniform(0.08, 1.0))
        q = r.uniform(0.5, 1.35)
        copia(molde, V((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * 170, (q, q, q))
    luz('luar_q', 'SUN', (20, 30, 50), (0, 0, 0), 0.04, {'noite': (1.5, (0.55, 0.66, 1.0))})
    luz('ceu_q', 'AREA', (0, 0, 24), (0, 0, 0), 26, {'noite': (1500, (0.42, 0.40, 1.0))}, sombra=False)


# ---------------------------------------------------------------- o portão da escola

def portao(cena):
    caixa('grama', (90, 40, 0.4), (0, 26, -0.25), mat('grama', '#5fc22c', 0.9), chanfro=0)
    caixa('calcada', (90, 8, 0.5), (0, -4, -0.2), mat('calcada', '#d9d2c8', 0.8))
    caixa('calcada', (9, 34, 0.5), (0, 17, -0.2), mat('calcada', '#d9d2c8', 0.8))
    caixa('asfalto', (90, 30, 0.3), (0, -23, -0.22), mat('asfalto', '#59627c', 0.8), chanfro=0)
    az, am = mat('ferro_portao', '#2f7de1', 0.45), mat('reboco_escola', '#ffc93a', 0.7)
    for s in (-1, 1):
        caixa('pilar_e', (1.5, 1.5, 7.5), (s * 5.6, 0.5, 3.75), am)
        caixa('pilar_et', (1.9, 1.9, 0.4), (s * 5.6, 0.5, 7.7), mat('calcada_topo', '#f1ead9', 0.7))
        caixa('muro_e', (24, 0.9, 4.0), (s * 18.4, 0.5, 2.0), am)
        caixa('muro_et', (24, 1.3, 0.35), (s * 18.4, 0.5, 4.1), mat('telha_e', '#f0842e', 0.7))
        for k in range(7):                                                                      # folhas do portão, abertas para dentro
            caixa('grade_p', (0.16, 0.16, 5.0), (s * 4.8, 1.4 + 0.6 * k, 2.8), az)
        for z in (0.6, 5.1):
            caixa('grade_ph', (0.2, 4.0, 0.25), (s * 4.8, 3.2, z), az)
        arvore(s * 15, 8, 8, 3 + s, 1.4)
        arvore(s * 24, 14, 9, 7 + s, 1.4)
        moita(s * 8, 3.0, 0, 1.2, 4 + s, '#ff9a3a')
    caixa('arco', (12.6, 0.8, 0.7), (0, 0.5, 8.3), az)
    forma('sino', 'cone', (0, 0.4, 7.2), mat('metal_sino', '#e8c04a', 0.25, metal=1.0), vertices=32, radius1=0.6, radius2=0.25, depth=0.9)
    caixa('predio', (30, 8, 9), (0, 36, 4.5), am)
    caixa('predio_t', (31, 9, 0.8), (0, 36, 9.3), mat('telha_e', '#f0842e', 0.7))
    caixa('predio_p', (5, 0.3, 5.5), (0, 31.9, 2.75), mat('ferro_portao', '#2f7de1', 0.45))
    for x in (-11, -6.5, 6.5, 11):
        janela(x, 31.9, 5, 3.0, 2.8)
    for k, (x, y, z, e) in enumerate(((-30, 90, 34, 1.7), (12, 95, 40, 2.0), (42, 86, 30, 1.5), (-8, 100, 28, 1.3))):
        nuvem(x, y, z, e, k)
    carro()
    luz('sol_p', 'SUN', (-26, -24, 22), (0, 4, 0), 0.02, {'manha': (4.0, (1.0, 0.80, 0.55))})
    luz('ceu_p', 'AREA', (0, -18, 26), (0, 6, 0), 30, {'manha': (2000, (0.70, 0.82, 1.0))}, sombra=False)


def carro():
    """O carrinho azul do zelador, redondinho e meio enferrujado. Anda para +X."""
    e = M.r6.vazio('carro', (0, 0, 0))
    az, pr, v = mat('ferro_carro', '#3fa9dc', 0.35), mat('plast_preto', '#1a1b20', 0.6), mat('vidro_carro', '#cdefff', 0.08)
    caixa('lataria', (8.2, 3.9, 1.7), (0, 0, 1.75), az, pai=e, chanfro=0.5)
    for x in (-2.45, 2.45):
        forma('paralama', 'esfera', (x, 0, 1.75), az, (1.35, 2.02, 1.05), pai=e, radius=1.0, segments=36, ring_count=18)
    caixa('cabine', (4.4, 3.4, 2.1), (-0.3, 0, 3.4), az, pai=e, chanfro=0.7)
    for s in (-1, 1):
        for x in (-1.3, 0.75):
            caixa('vidro', (1.65, 0.1, 1.15), (x, s * 1.70, 3.5), v, pai=e, chanfro=0.1)
        for x in (-2.5, 2.5):
            forma('roda', 'cilindro', (x, s * 1.75, 0.85), pr, giro=(math.pi / 2, 0, 0), pai=e, vertices=36, radius=0.85, depth=0.6)
            forma('calota', 'cilindro', (x, s * 2.06, 0.85), mat('metal_calota', '#d5d9e0', 0.25, metal=1.0), giro=(math.pi / 2, 0, 0), pai=e, vertices=28, radius=0.42, depth=0.08)
        forma('farol', 'esfera', (4.0, s * 1.2, 2.0), mat('farol_m', '#fff0b8', 0.2, emissao=3.0), pai=e, radius=0.35)
    caixa('para_brisa', (0.1, 2.9, 1.2), (1.92, 0, 3.5), v, (0, -0.25, 0), pai=e, chanfro=0.1)
    caixa('para_choque', (0.4, 4.1, 0.45), (4.35, 0, 1.15), mat('metal_calota', '#d5d9e0', 0.25, metal=1.0), pai=e, chanfro=0.12)
    e.location = (500, 500, 0)
    OBJ['carro'] = e
    OBJ['fumaca'] = [forma('fumaca', 'esfera', (500, 500, 0), mat('plast_fumaca', '#c9ced6', 0.9), radius=0.35, segments=14, ring_count=8) for _ in range(6)]


# ---------------------------------------------------------------- a sala de aula

def sala_aula(cena):
    am = mat('sala_parede_s', '#ffd257', 0.8)
    piso = cs.textura_checker('piso_sa', '#f3f0fb', '#a9bdec', 16)
    caixa('chao', (22, 30, 0.3), (0, 0, -0.15), {'frente': piso, 'cima': piso}, chanfro=0)
    caixa('teto_sa', (22, 30, 0.3), (0, 0, 10.6), mat('teto_sa', '#f6e6d2', 0.9), chanfro=0)
    caixa('par_f', (22, 0.4, 10.8), (0, 12.2, 5.4), am, chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, 30, 10.8), (s * 10.8, 0, 5.4), am, chanfro=0)
    caixa('lousa', (11, 0.2, 4.2), (0, 11.9, 6.0), mat('lousa_m', '#1f6b45', 0.7))
    for dx, dz, tx, tz in ((0, 2.2, 11.6, 0.3), (0, -2.2, 11.6, 0.3), (5.65, 0, 0.3, 4.4), (-5.65, 0, 0.3, 4.4)):
        caixa('lousa_m', (tx, 0.35, tz), (dx, 11.85, 6.0 + dz), mat('movel_lousa', '#c98a4a', 0.5))
    for y in (-4, 3):
        janela(-10.5, y, 6.2, 4.6, 3.6, math.pi / 2, nome='ja')
        caixa('ceu_dia', (0.06, 4.2, 3.2), (-10.42, y, 6.2), mat('vidro_ceu', '#9fdcff', 0.3, emissao=1.6), chanfro=0)
        caixa('painel', (6, 1.6, 0.12), (0, y, 10.4), mat('painel_sa', '#fff3d8', 0.5, emissao=6.0), chanfro=0.02)
    md, pe = mat('movel_carteira', '#e0a05a', 0.5), mat('plast_pe', '#6b7384', 0.5)
    for y in (-2.0, 3.6):
        for x in (-5.6, -1.9, 1.9, 5.6):
            caixa('carteira', (3.2, 2.0, 0.28), (x, y - 1.75, 2.75), md)
            for dx in (-1.35, 1.35):
                caixa('carteira_pe', (0.22, 1.6, 2.6), (x + dx, y - 1.75, 1.3), pe)
            caixa('cadeira', (2.2, 1.4, 0.25), (x, y + 0.25, 1.45), mat('plast_verde', '#7ad13a', 0.45), chanfro=0.1)
            caixa('cadeira_e', (2.2, 0.25, 2.2), (x, y + 1.0, 2.9), mat('plast_verde', '#7ad13a', 0.45), chanfro=0.1)
    luz('janela_s', 'AREA', (-9.6, 0, 6.6), (0, -1, 2), 8.0, {'dentro': (1100, (1.0, 0.90, 0.70))})
    luz('teto_s', 'AREA', (0, 0, 10.2), (0, 0, 0), 8.0, {'dentro': (900, (1.0, 0.92, 0.80))})
    luz('rebate_s', 'AREA', (0, 0, 0.3), (0, 0, 9), 14.0, {'dentro': (420, (1.0, 0.92, 0.82))}, sombra=False, nevoa=0.0)


# ---------------------------------------------------------------- gente

def _com_cor(cor, fz, J):
    """Usa um cabelo da Ana ou da outra menina em outra cor."""
    antes = L._fecha
    L._fecha = lambda J_, h, _c, nome, base=None: antes(J_, h, cor, nome, base)
    try:
        fz(J)
        menina._segue_corpo(J)
    finally:
        L._fecha = antes


def _mulher(nome, blusa, calca, barra, cabelo, cor_cabelo, sapato):
    F, P = 0.32, menina.PELE
    b = B.face
    J = B.corpo(nome, (0, 0, 0), b(2, 2, [(1, blusa)], F), b(2, 2, [(1, blusa)], F), b(1, 2, [(1, blusa)], F), b(2, 1, [(1, blusa)], F), B._membro([(0.45, blusa), (1, P)], blusa, P, F), B._membro([(0.9, calca), (1, sapato)], calca, sapato, F), P, F)
    _com_cor(cor_cabelo, cabelo, J)
    L.mangas(J, blusa, 3.05, blusa)
    L.peca(J, 'decote', (0.8, 0.06, 0.2), (0, -0.50, 3.92), P, redondo=0.03)
    L.peca(J, 'cos', (2.03, 1.12, 0.3), (0, 0, 2.14), calca, redondo=0.05)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'calca_' + l, (1.0, 1.10, 1.62), (s * 0.508, 0, 1.22), calca, 'quadril_' + l, redondo=0.06)
        L.peca(J, 'dobra_' + l, (1.02, 1.17, 0.2), (s * 0.512, 0, 0.5), barra, 'quadril_' + l, redondo=0.06)
    L.calcado(J, sapato, '#8a5f40', 0.2)
    return J


def mae_kromo(nome):
    """Blusa amarela, avental verde-limão, jeans; cabelo preto liso e faixa verde."""
    J = _mulher(nome, '#f7c62f', '#3d6fb5', '#6f9bd6', menina.cabelo_liso, 'preto', '#59b82e')
    av = '#9be02c'
    L.peca(J, 'avental', (1.55, 0.10, 1.5), (0, -0.56, 3.0), av, redondo=0.05)
    L.peca(J, 'avental_s', (1.95, 0.12, 1.1), (0, -0.60, 1.72), av, redondo=0.05)
    L.peca(J, 'avental_b', (0.8, 0.06, 0.5), (0, -0.64, 2.75), '#7cc41f', redondo=0.03)
    for s in (-1, 1):
        L.peca(J, f'avental_a{s}', (0.18, 0.08, 0.5), (s * 0.55, -0.54, 3.85), av, redondo=0.03)
    return _tiara(menina.afina(J), '#9be02c')


def mae_ana(nome):
    """Blusa laranja, jeans, faixa vermelha e o mesmo cabelo marrom da filha."""
    return _tiara(menina.afina(_mulher(nome, '#f0762a', '#34548f', '#6f9bd6', menina.cabelo_liso, 'marrom', '#c8342c')), '#e0342c')


def _tiara(J, cor):
    import numpy as np
    c = J['cabeca'].matrix_world.translation
    k = menina.CABECA
    pts = [c + V((p[0] * k[0], p[1] * k[1], p[2] * k[2])) for p in menina._arco(0.185, -0.10)]
    menina._tubo(pts, 0.07, mat('plast_tiara' + cor, cor, 0.45), J['cabeca'], perfil=[0.5 + 0.5 * math.cos(a) for a in np.linspace(-1.3, 1.3, 25)])
    return J


def aluno(nome, blusa, calca, cor, estilo='a'):
    import estilos as E
    F, P = 0.32, ('#e8a878', '#c98a5a', '#f0b88c')[len(blusa + cor) % 3]
    b = B.face
    J = B.corpo(nome, (0, 0, 0), b(2, 2, [(1, blusa)], F), b(2, 2, [(1, blusa)], F), b(1, 2, [(1, blusa)], F), b(2, 1, [(1, blusa)], F), B._membro([(0.45, blusa), (1, P)], blusa, P, F), B._membro([(0.85, calca), (1, '#f2f2f2')], calca, '#e8e8e8', F), P, F)
    if estilo == 'a':
        E._a(cor, leve=True, fluido=True)(J)
    else:
        L.cabelo_longo(J, cor)
    L.mangas(J, blusa, 3.05, blusa)
    L.calcado(J, '#f2f2f2', '#c7c8d1', 0.4)
    return J


Lg.QUEM.update({
    'mae_kromo': mae_kromo, 'mae_ana': mae_ana,
    'aluno1': lambda nome: aluno(nome, '#2f7de1', '#34405c', 'castanho'), 'aluno2': lambda nome: aluno(nome, '#f25aa8', '#3d6fb5', 'chocolate', 'l'),
    'aluno3': lambda nome: aluno(nome, '#ff8a1e', '#34405c', 'grisalho'.replace('grisalho', 'castanho')), 'aluno4': lambda nome: aluno(nome, '#8a4fc8', '#3d6fb5', 'preto', 'l'),
})


# ---------------------------------------------------------------- objetos de mão

def mochila(J, cor):
    t = J['tronco']
    c = t.matrix_world.translation
    m = mat('lona' + cor, cor, 0.7)
    w = 0.72 if J['nome'] in ('ana',) else 1.0
    caixa('mochila', (1.7 * w, 0.85, 1.9), (c.x, c.y + 0.5 + 0.48 * w, c.z + 0.1), m, pai=t, chanfro=0.25)
    caixa('mochila_b', (1.2 * w, 0.35, 0.85), (c.x, c.y + 0.98 + 0.46 * w, c.z - 0.3), m, pai=t, chanfro=0.12)
    for s in (-1, 1):
        caixa('mochila_a', (0.24, 1.16 * w + 0.12, 1.9), (c.x + s * 0.62 * w, c.y - 0.02, c.z + 0.12), m, pai=t, chanfro=0.06)


def desenho(foto, flor):
    """Uma página do caderno: a Ana a lápis de cor, feita a partir do retrato dela na biblioteca, com corações."""
    I = B.Image
    from PIL import ImageFilter, ImageOps
    im = I.open(os.path.join(M.RAIZ, 'cerebro', 'biblioteca', 'kromo-3d', 'fotos', foto)).convert('RGB').resize((600, 600 if 'cara' in foto else 860))
    im = im.crop((60, 70, 540, 600) if 'cara' in foto else (140, 90, 460, 820)).resize((560, 618) if 'cara' in foto else (320, 730), I.LANCZOS)
    cz = ImageOps.grayscale(im)
    inv = ImageOps.invert(cz).filter(ImageFilter.GaussianBlur(7))
    import numpy as np
    a, b = np.asarray(cz, float), np.asarray(inv, float)
    traco = np.clip(a * 255 / np.maximum(1, 255 - b), 0, 255) / 255
    traco = np.clip((traco - 0.55) / 0.42, 0, 1) ** 1.6
    cor = np.asarray(im.filter(ImageFilter.GaussianBlur(2)), float) / 255
    alvo = 0.45 + 0.55 * np.clip(cor.mean(-1, keepdims=True) + 1.9 * (cor - cor.mean(-1, keepdims=True)), 0, 1)
    cinza = np.abs(cor.max(-1) - cor.min(-1)) < 0.06
    fundo = cinza & (cor.mean(-1) > 0.5)
    livre = np.cumprod(fundo, 0).astype(bool) | np.cumprod(fundo, 1).astype(bool) | np.cumprod(fundo[:, ::-1], 1)[:, ::-1].astype(bool)
    fundo = livre
    alvo[fundo] = 1.0
    sai = np.clip(alvo * (0.25 + 0.75 * traco[..., None]), 0, 1) * np.array((0.995, 0.985, 0.95))
    p = I.new('RGB', (640, 820), (253, 250, 240))
    q = I.fromarray((sai * 255).astype('uint8'))
    p.paste(q, ((640 - q.width) // 2, 110 if 'cara' in foto else 50))
    d = B.ImageDraw.Draw(p)
    r = random.Random(flor)
    for k in range(9):
        x, y, t = r.choice((r.randint(40, 110), r.randint(530, 600))), r.randint(50, 770), r.uniform(14, 26)
        pts = [(x + t * 0.06 * 16 * math.sin(w) ** 3, y - t * 0.06 * (13 * math.cos(w) - 5 * math.cos(2 * w) - 2 * math.cos(3 * w) - math.cos(4 * w))) for w in (2 * math.pi * i / 30 for i in range(31))]
        d.line(pts, fill=(228, 70, 100), width=5)
    for x in range(2):
        d.line((8 + x * 620, 0, 8 + x * 620, 820), fill=(214, 206, 190), width=3)
    return p


def caderno_aberto():
    """O caderno aberto em cima do colchonete, com três folhas que viram. Fica em (-13, 0, 1) na sala."""
    e = M.r6.vazio('caderno_ab', (-13.0, 0, 1.0))
    capa, folha = mat('plast_caderno', '#d8342c', 0.5), mat('caixa_folhas', '#fbf8ee', 0.8)
    fotos = ('cara-ana-travesso.webp', 'ana-frente.webp', 'cara-ana-riso.webp', 'cara-ana-empolgado.webp', 'ana-lado.webp', 'cara-ana-simpatico.webp')
    pag = [B.estilo.mat_imagem(f'desenho{k}', desenho(f, k), 0.9) for k, f in enumerate(fotos)]
    for s in (-1, 1):
        caixa('capa', (2.75, 2.15, 0.08), (-13.0, s * 1.1, 1.0), capa, pai=e, chanfro=0.02)
        caixa('miolo', (2.6, 2.05, 0.12), (-13.0, s * 1.06, 1.09), {'frente': folha, 'cima': _gira(pag[0] if s > 0 else pag[5])}, pai=e, chanfro=0)
    OBJ['folhas'] = []
    for k in range(2):
        f = M.r6.vazio(f'folha{k}', (-13.0, 0, 1.17 + 0.01 * k), e)
        caixa('pagina', (2.6, 2.05, 0.012), (-13.0, 1.06, 1.17 + 0.01 * k), {'frente': folha, 'cima': _gira(pag[1 + k]), 'baixo': _gira(pag[3 + k])}, pai=f, chanfro=0)
        OBJ['folhas'].append(f)
    for k in range(9):
        forma('espiral_ab', 'anel', (-14.1 + 0.275 * k, 0, 1.12), mat('metal_espiral', '#c9ccd2', 0.3, metal=1.0), giro=(0, math.pi / 2, 0), pai=e, major_radius=0.12, minor_radius=0.022, major_segments=18, minor_segments=8)
    OBJ['caderno_ab'] = e
    return e


def _gira(m):
    """A página é lida por quem está do lado da porta (olhando para -X): gira o desenho."""
    nt = m.node_tree
    t = next(n for n in nt.nodes if n.type == 'TEX_IMAGE')
    uv, mp = nt.nodes.new('ShaderNodeUVMap'), nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Location'].default_value = (0.5, 0.5, 0)
    mp.inputs['Rotation'].default_value = (0, 0, math.radians(-90))
    s = nt.nodes.new('ShaderNodeVectorMath')
    s.operation, s.inputs[1].default_value = 'SUBTRACT', (0.5, 0.5, 0)
    nt.links.new(uv.outputs[0], s.inputs[0])
    nt.links.new(s.outputs[0], mp.inputs[0])
    nt.links.new(mp.outputs[0], t.inputs[0])
    return m


Lg.LUGARES.update({'armario': armario, 'corredor': corredor, 'cantina': cantina, 'quadra': quadra, 'portao': portao, 'sala_aula': sala_aula})
