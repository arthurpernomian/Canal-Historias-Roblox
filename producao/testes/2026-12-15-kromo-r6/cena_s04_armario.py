"""Teste "Kromo R6": o trecho de 0:39 a 0:59 do Short S04 (preso no armário) em 3D, com a voz já gravada.

Feito a partir da medição quadro a quadro do Ryex e do Custki (analises/07-quadro-a-quadro/) e da Bíblia de
produção (cerebro/biblia/). O método e o porquê de cada escolha estão em METODO.md, nesta pasta.
- Personagens R6 no padrão exato do Roblox (r6.py): 5,2 studs de altura num mundo de escala Roblox
  (corredor de 16 de largura e 13 de altura, portas de 8). Era o "boneco muito grande" do teste de 10/12.
- 16 planos em 29 s (33 cortes por minuto; Ryex: 21 a 41, mediana 35), todos com câmera em movimento
  (Ryex: 0 planos parados), soco de 4% no corte (Ryex: 68% dos planos, mediana 2 a 5,6%).
- O áudio (voz do S04, música e efeitos) e a legenda entram depois, no montar.py.

Uso: blender -b --python cena_s04_armario.py -- SAIDA_DIR [--previa] [--quadros 1-870] [--salvar cena.blend]
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r6  # noqa: E402
from r6 import bloco, mat_cor, lin, vazio  # noqa: E402

QPS = 60
DUR = 29.0
N = round(DUR * QPS)
PORTA_Y0, PORTA_Y1 = -2.25, 2.25      # a porta do armário de educação física, na parede x = -8
ALARME = 24.73                        # "alarme"
APAGA = 23.66                         # "apagou"
CLEC = 22.22


def q(t):
    return round(t * QPS) + 1


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def trilha(t, chaves):
    """chaves = [(t, x, y, giro)]; interpola suave entre as chaves (o giro pelo caminho mais curto)."""
    if t <= chaves[0][0]:
        return chaves[0][1:]
    for a, b in zip(chaves, chaves[1:]):
        if t <= b[0]:
            u = suave((t - a[0]) / (b[0] - a[0])) if b[0] > a[0] else 1
            dg = (b[3] - a[3] + math.pi) % (2 * math.pi) - math.pi
            return (a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, a[3] + dg * u)
    return chaves[-1][1:]


def degrau(t, chaves):
    """Valor que muda suave entre chaves [(t, valor)]."""
    if t <= chaves[0][0]:
        return chaves[0][1]
    for a, b in zip(chaves, chaves[1:]):
        if t <= b[0]:
            return a[1] + (b[1] - a[1]) * suave((t - a[0]) / (b[0] - a[0]))
    return chaves[-1][1]


FRENTE_X = math.radians(90)     # olhando para +X (para a porta, de dentro do armário)
PARA_Y = math.pi                # olhando para +Y (andando pelo corredor rumo à porta)
PARA_MENOS_X = -math.pi / 2

# ---------------------------------------------------------------- as trilhas dos personagens (tempo em segundos)

KROMO = [(0.0, -4.2, -10.5, PARA_Y), (1.65, -4.2, -3.0, PARA_Y), (2.55, -4.2, -3.0, PARA_Y),
         (2.9, -7.6, -1.0, math.radians(-120)), (3.25, -11.0, -1.2, math.radians(-100)), (3.3, -12.5, -1.2, FRENTE_X),
         (12.8, -12.5, -1.2, FRENTE_X), (12.85, -10.8, -2.9, FRENTE_X), (20.3, -10.8, -2.9, FRENTE_X),
         (20.35, -13.0, -0.9, FRENTE_X)]
NINA = [(0.0, -6.0, -11.0, PARA_Y), (1.65, -6.0, -3.2, PARA_Y), (1.95, -6.0, -3.2, PARA_Y),
        (2.35, -7.5, -0.6, math.radians(-110)), (2.8, -11.0, 1.0, math.radians(-95)), (3.3, -13.5, 1.2, FRENTE_X),
        (12.8, -13.5, 1.2, FRENTE_X), (12.85, -10.6, -1.3, FRENTE_X), (20.3, -10.6, -1.3, FRENTE_X),
        (20.35, -13.0, 0.9, FRENTE_X)]
PROF = [(12.85, 2.0, 3.5, 0.0), (15.4, 2.0, -9.5, 0.0)]
GER = [(18.0, -4.6, -14.0, PARA_Y), (20.15, -5.6, -2.0, PARA_Y), (20.3, -5.6, -2.0, PARA_MENOS_X),
       (20.75, -5.9, -1.9, PARA_MENOS_X)]
PORTA = [(0, 0), (1.85, 0), (2.3, 105), (3.0, 105), (3.35, 25), (20.3, 25), (20.55, 0)]   # entreaberta para espiar


def animar_r6(J, chaves, ini, fim, extra=None, sumir=None, passo=3.0, amp=0.6):
    """Anda pelas chaves com o passo do R6 (braço e perna balançam opostos, sem balanço do tronco, como no Roblox).
    extra(t) devolve um dict de pose que soma ao passo. sumir=(ini, fim): fora disso o personagem fica longe."""
    dist, ant = 0.0, None
    for f in range(q(ini), q(fim) + 1):
        t = (f - 1) / QPS
        x, y, g = trilha(t, chaves)
        if sumir and not (sumir[0] <= t <= sumir[1]):
            x, y = 500.0, 500.0
        if ant:
            vel = math.hypot(x - ant[0], y - ant[1]) * QPS
            dist += vel / QPS if vel < 60 else 0
        else:
            vel = 0.0
        ant = (x, y)
        a = amp * min(1.0, vel / 3.0) if vel < 60 else 0.0
        s = math.sin(dist / passo * math.pi)
        p = {'ombro_d': a * s, 'ombro_e': -a * s, 'quadril_d': -a * s, 'quadril_e': a * s}
        if extra:
            for k, v in extra(t).items():
                p[k] = p.get(k, 0.0) + v if isinstance(v, float) else v
        r6.lugar(J, f, x, y, g)
        r6.pose(J, f, **p)


# ---------------------------------------------------------------- o cenário

def textura_checker(nome, c1, c2, escala):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    ch = nt.nodes.new('ShaderNodeTexChecker')
    ch.inputs['Scale'].default_value = escala
    ch.inputs['Color1'].default_value = (*lin(c1), 1)
    ch.inputs['Color2'].default_value = (*lin(c2), 1)
    co = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(co.outputs['Generated'], ch.inputs['Vector'])
    nt.links.new(ch.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.22
    return m


def armario_aluno(cor):
    """A frente de um armário de aluno (PIL): grades de ventilação em cima e a maçaneta."""
    from PIL import ImageDraw
    im = r6.tecido(cor, 3 * 64, 7 * 64, facetas=False)
    d = ImageDraw.Draw(im)
    esc = r6.rgb(r6.escurecer(cor, 0.62))
    for k in range(4):
        d.rounded_rectangle((60, 30 + k * 18, 132, 38 + k * 18), 3, fill=esc)
    d.rounded_rectangle((140, 190, 156, 250), 4, fill=r6.rgb('#cfd3da'))
    d.rectangle((0, 0, 191, 447), outline=esc, width=6)
    return im


def corredor():
    """Corredor de escola em escala Roblox: 16 de largura, 13 de altura, 80 de comprimento. Armário de educação
    física na parede x = -8 (atrás dele, uma sala de 12 x 12), sala dos professores em frente (x = +8)."""
    W, H, Y0, Y1 = 8.0, 13.0, -40.0, 40.0
    amarelo, laranja = mat_cor('parede', '#ffc928', 0.75), mat_cor('faixa', '#ff8a1e', 0.7)
    piso = textura_checker('piso', '#f1eef9', '#b7b0e3', 20)
    bloco('piso', (2 * W, Y1 - Y0, 0.2), (0, 0, -0.1), {'frente': piso, 'cima': piso}, chanfro=0)
    bloco('teto', (2 * W + 0.4, Y1 - Y0, 0.3), (0, 0, H + 0.15), {'frente': mat_cor('teto', '#f6efe2', 0.9)}, chanfro=0)
    # parede esquerda (x = -8) com o vão da porta do armário
    bloco('par_e1', (0.4, PORTA_Y0 - Y0, H), (-W - 0.2, (Y0 + PORTA_Y0) / 2, H / 2), {'frente': amarelo}, chanfro=0)
    bloco('par_e2', (0.4, Y1 - PORTA_Y1, H), (-W - 0.2, (PORTA_Y1 + Y1) / 2, H / 2), {'frente': amarelo}, chanfro=0)
    bloco('par_e3', (0.4, PORTA_Y1 - PORTA_Y0, H - 8), (-W - 0.2, 0, 8 + (H - 8) / 2), {'frente': amarelo}, chanfro=0)
    bloco('par_d', (0.4, Y1 - Y0, H), (W + 0.2, 0, H / 2), {'frente': amarelo}, chanfro=0)
    for x in (-W + 0.05, W - 0.05):
        bloco('faixa', (0.12, Y1 - Y0, 0.6), (x, 0, 9.2), {'frente': laranja}, chanfro=0)
        bloco('rodape', (0.14, Y1 - Y0, 0.4), (x, 0, 0.2), {'frente': laranja}, chanfro=0)
    bloco('fundo', (2 * W, 0.4, H), (0, Y0 - 0.2, H / 2), {'frente': amarelo}, chanfro=0)
    # a janela grande no fim do corredor (+Y): céu de fim de tarde
    bloco('par_fim_e', (5, 0.4, H), (-5.5, Y1 + 0.2, H / 2), {'frente': amarelo}, chanfro=0)
    bloco('par_fim_d', (5, 0.4, H), (5.5, Y1 + 0.2, H / 2), {'frente': amarelo}, chanfro=0)
    bloco('par_fim_b', (6, 0.4, 3), (0, Y1 + 0.2, 1.5), {'frente': amarelo}, chanfro=0)
    bloco('par_fim_c', (6, 0.4, 2), (0, Y1 + 0.2, 12), {'frente': amarelo}, chanfro=0)
    bloco('ceu', (6, 0.1, 8), (0, Y1 + 3, 7), {'frente': mat_cor('ceu', '#ffb36b', 0.9, emissao=6.0)}, chanfro=0)
    # armários de aluno nas duas paredes (cores do S04: laranja, amarelo, azul, verde)
    cores = ['#ff8a1e', '#ffd02a', '#2f7de1', '#3fbf5a']
    mats = [(r6.mat_imagem(f'arm_{i}', armario_aluno(c), 0.35), mat_cor(f'arm_l{i}', r6.escurecer(c, 0.85), 0.4))
            for i, c in enumerate(cores)]
    k = 0
    for lado in (-1, 1):
        y = Y0 + 2
        while y < Y1 - 4:
            if not (lado == -1 and -6 < y < 6) and not (lado == 1 and -4 < y < 4):
                mf, ml = mats[k % 4]
                face = 'xpos' if lado == -1 else 'xneg'
                bloco(f'arm{k}', (1.8, 3.0, 7.5), (lado * (W - 0.9), y + 1.5, 3.75),
                      {face: mf, 'frente': ml, 'tras': ml, 'xneg' if face == 'xpos' else 'xpos': ml, 'cima': ml,
                       'baixo': ml}, chanfro=0.04)
                k += 1
            y += 3.1
    # sala dos professores (em frente): porta de madeira com janelinha e uma placa com uma xícara (sem texto)
    madeira = mat_cor('madeira', '#8a5a34', 0.6)
    bloco('porta_prof', (0.25, 4.2, 8), (W - 0.1, 0, 4), {'frente': madeira}, chanfro=0.04)
    bloco('janela_prof', (0.27, 1.6, 2.0), (W - 0.12, 0, 5.6), {'frente': mat_cor('vidro', '#bfe3ff', 0.1, emissao=0.6)},
          chanfro=0.02)
    bloco('placa_prof', (0.1, 1.4, 1.0), (W - 0.15, 0, 9.0), {'frente': mat_cor('placa', '#2c6ed5', 0.5)}, chanfro=0.03)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=0.1, location=(W - 0.22, 0, 9.0),
                                        rotation=(0, math.radians(90), 0))
    bpy.context.object.data.materials.append(mat_cor('xicara', '#ffffff', 0.4))
    # o batente da porta do armário de educação física e a lâmpada de alarme em cima dela
    azul = mat_cor('porta_azul', '#2f7de1', 0.4)
    for y in (PORTA_Y0 - 0.25, PORTA_Y1 + 0.25):
        bloco('batente', (0.6, 0.5, 8.4), (-W + 0.05, y, 4.2), {'frente': azul}, chanfro=0.05)
    bloco('batente_c', (0.6, 5.0, 0.5), (-W + 0.05, 0, 8.25), {'frente': azul}, chanfro=0.05)
    alarme_m = mat_cor('alarme', '#ff1a1a', 0.3)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(-W + 0.25, 0, 9.6))
    bpy.context.object.scale = (0.6, 1, 0.8)
    bpy.context.object.data.materials.append(alarme_m)
    return azul, alarme_m


def lampadas_corredor():
    """Painéis de luz no teto a cada 8 studs, com luz de área (apagam de longe para perto em 'apagou')."""
    rows = []
    for i, y in enumerate(range(-36, 37, 8)):
        m = mat_cor(f'painel{i}', '#fff6e0', 0.5, emissao=8.0)
        bloco(f'painel{i}', (5, 1.6, 0.12), (0, y, 12.9), {'frente': m}, chanfro=0.02)
        bpy.ops.object.light_add(type='AREA', location=(0, y, 12.6))
        L = bpy.context.object
        L.data.energy, L.data.size, L.data.color = 900, 4.0, (1.0, 0.93, 0.82)
        rows.append((y, m, L))
    for y, m, L in rows:   # longe (+Y) apaga primeiro
        t_off = APAGA + 0.05 + (36 - y) / 72 * 0.55
        for f, ligado in ((q(t_off) - 1, True), (q(t_off), False)):
            L.data.energy = 900 if ligado else 0
            L.data.keyframe_insert('energy', frame=f)
            no = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            no.default_value = 8.0 if ligado else 0.0
            no.keyframe_insert('default_value', frame=f)
    return rows


def sala_ed_fisica():
    """O armário do material de educação física: uma sala de 12 x 12 x 11 atrás da porta (x de -8 a -20)."""
    X0, X1, Y0, Y1, H = -20.0, -8.4, -6.0, 6.0, 11.0
    parede = mat_cor('sala_parede', '#cfd8e6', 0.85)
    chao = mat_cor('sala_chao', '#8e8f96', 0.6)
    bloco('sala_chao', (X1 - X0, Y1 - Y0, 0.2), ((X0 + X1) / 2, 0, -0.09), {'frente': chao}, chanfro=0)
    bloco('sala_teto', (X1 - X0, Y1 - Y0, 0.3), ((X0 + X1) / 2, 0, H + 0.15), {'frente': parede}, chanfro=0)
    bloco('sala_fundo', (0.4, Y1 - Y0, H), (X0 - 0.2, 0, H / 2), {'frente': parede}, chanfro=0)
    bloco('sala_y0', (X1 - X0, 0.4, H), ((X0 + X1) / 2, Y0 - 0.2, H / 2), {'frente': parede}, chanfro=0)
    bloco('sala_y1', (X1 - X0, 0.4, H), ((X0 + X1) / 2, Y1 + 0.2, H / 2), {'frente': parede}, chanfro=0)
    # prateleiras com bolas no fundo
    pr = mat_cor('prateleira', '#b07a46', 0.7)
    for z in (2.2, 4.6, 7.0):
        bloco('prat', (1.8, 10, 0.25), (X0 + 0.9, 0, z), {'frente': pr}, chanfro=0.03)
    for y in (-5, 0, 5):
        bloco('prat_p', (1.8, 0.25, 8), (X0 + 0.9, y, 4), {'frente': pr}, chanfro=0.03)
    bolas = [('#f2f2f2', 0.55), ('#f07a1a', 0.62), ('#ffd23a', 0.55), ('#7a3fc0', 0.5), ('#2f7de1', 0.55),
             ('#e02424', 0.5)]
    k = 0
    for z in (2.35, 4.75, 7.15):
        for y in (-4.0, -2.7, -1.3, 1.2, 2.6, 3.9):
            c, r = bolas[k % len(bolas)]
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=24, ring_count=12, location=(X0 + 0.95, y, z + r))
            o = bpy.context.object
            o.data.materials.append(mat_cor(f'bola{k}', c, 0.45))
            bpy.ops.object.shade_smooth()
            k += 1
    # cones laranja empilhados e colchonetes azuis
    cone_m, faixa_m = mat_cor('cone', '#ff6a10', 0.5), mat_cor('cone_f', '#ffffff', 0.5)
    for k, (x, y) in enumerate(((-17.0, 4.5), (-16.0, 4.6), (-17.0, 3.2))):
        for j in range(3):
            bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.55, radius2=0.08, depth=1.5,
                                            location=(x, y, 0.75 + j * 0.25))
            bpy.context.object.data.materials.append(cone_m)
        bloco('cone_base', (1.3, 1.3, 0.12), (x, y, 0.06), {'frente': cone_m}, chanfro=0.02)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.36, depth=0.2, location=(x, y, 1.2 + 0.5))
        bpy.context.object.data.materials.append(faixa_m)
    azul = mat_cor('colchonete', '#2a62d0', 0.6)
    for j in range(5):
        bloco('colch', (3.6, 5.5, 0.55), (-16.5, -3.4, 0.28 + j * 0.56), {'frente': azul}, chanfro=0.12)
    # a lâmpada pendurada (com grade) e a grade de ventilação na parede do corredor, no alto
    fio = mat_cor('fio', '#111111', 0.6)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=1.4, location=(-14, 0, H - 0.7))
    bpy.context.object.data.materials.append(fio)
    lamp_m = mat_cor('lampada', '#fff1c4', 0.2, emissao=25.0)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(-14, 0, H - 1.6))
    bpy.context.object.data.materials.append(lamp_m)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.45, depth=0.6, location=(-14, 0, H - 1.55))
    grade = bpy.context.object
    grade.modifiers.new('arame', 'WIREFRAME').thickness = 0.04
    grade.data.materials.append(fio)
    bpy.ops.object.light_add(type='POINT', location=(-14, 0, H - 1.9))
    lamp = bpy.context.object
    lamp.data.energy, lamp.data.color, lamp.data.shadow_soft_size = 2200, (1.0, 0.85, 0.6), 0.3
    bpy.ops.object.light_add(type='AREA', location=(-14, 0, H - 0.3))
    teto = bpy.context.object       # a luz que rebate no teto claro (preenche os rostos)
    teto.data.energy, teto.data.size, teto.data.color = 700, 8.0, (1.0, 0.9, 0.75)
    for f, v in ((q(APAGA) - 1, 700), (q(APAGA), 0)):
        teto.data.energy = v
        teto.data.keyframe_insert('energy', frame=f)
    for f, v in ((q(APAGA) - 1, 2200), (q(APAGA), 0)):
        lamp.data.energy = v
        lamp.data.keyframe_insert('energy', frame=f)
        no = lamp_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        no.default_value = 25.0 if v else 0.0
        no.keyframe_insert('default_value', frame=f)
    rosto = luz('luz_rosto', 'AREA', (-9.0, -2.6, 5.6), (-12.5, -1.2, 4.7), 0, (1.0, 0.92, 0.82), 1.5)
    for f, v in ((1, 0), (q(3.3) - 1, 0), (q(3.3), 260), (q(5.55), 260), (q(5.55) + 1, 0)):
        rosto.data.energy = v
        rosto.data.keyframe_insert('energy', frame=f)
    fresta = luz('fresta', 'SPOT', (-8.6, -2.05, 4.9), (-10.7, -2.1, 4.6), 0, (1.0, 0.9, 0.75), 40)   # a faixa de luz da fresta
    for f, v in ((1, 0), (q(12.85) - 1, 0), (q(12.85), 380), (q(20.3), 380), (q(20.55), 0)):
        fresta.data.energy = v
        fresta.data.keyframe_insert('energy', frame=f)
    # o lado de dentro da parede do corredor, na cor da sala (antes aparecia o amarelo do corredor)
    for y0, y1 in ((Y0, PORTA_Y0 - 0.5), (PORTA_Y1 + 0.5, Y1)):
        bloco('sala_xpar', (0.08, y1 - y0, H), (X1 - 0.02, (y0 + y1) / 2, H / 2), {'frente': parede}, chanfro=0)
    bloco('sala_xpar_c', (0.08, 6, H - 8.2), (X1 - 0.02, 0, 8.2 + (H - 8.2) / 2), {'frente': parede}, chanfro=0)
    vent = mat_cor('vent', '#9aa3ad', 0.5)
    bloco('vent_moldura', (0.2, 2.2, 1.4), (X1 - 0.1, 3.5, 9.0), {'frente': vent}, chanfro=0.03)
    for j in range(5):
        bloco('vent_aleta', (0.25, 2.0, 0.08), (X1 - 0.15, 3.5, 8.45 + j * 0.27), {'frente': vent}, chanfro=0)
    return lamp


def porta_armario(azul):
    """A porta azul (abre para o corredor), com a lingueta do cadeado; e o cadeado."""
    dob = vazio('dobradica', (-8.0, PORTA_Y1, 0))
    bloco('porta', (0.22, PORTA_Y1 - PORTA_Y0, 8.0), (-8.0, 0, 4.0), {'frente': azul}, dob, chanfro=0.04)
    metal = mat_cor('metal', '#c9ccd2', 0.25, metal=1.0)
    bloco('lingueta', (0.08, 0.7, 0.28), (-7.84, PORTA_Y0 + 0.45, 4.2), {'frente': metal}, dob, chanfro=0.02)
    bloco('macaneta', (0.25, 0.2, 0.6), (-7.8, PORTA_Y0 + 0.6, 3.6), {'frente': metal}, dob, chanfro=0.05)
    bloco('argola', (0.3, 0.12, 0.3), (-7.8, PORTA_Y0 - 0.32, 4.2), {'frente': metal}, chanfro=0.02)
    ouro = mat_cor('cadeado', '#e2b23a', 0.3, metal=1.0)
    cad = vazio('cadeado', (-7.62, PORTA_Y0 - 0.1, 3.85))
    bloco('cad_corpo', (0.26, 0.55, 0.48), (-7.62, PORTA_Y0 - 0.1, 3.85), {'frente': ouro}, cad, chanfro=0.06)
    arco = vazio('cad_arco', (-7.62, PORTA_Y0 - 0.1, 4.1), cad)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.18, minor_radius=0.045, location=(-7.62, PORTA_Y0 - 0.1, 4.12),
                                     rotation=(math.radians(90), 0, math.radians(90)))
    t = bpy.context.object
    t.data.materials.append(metal)
    t.parent = arco
    t.matrix_parent_inverse = arco.matrix_world.inverted()
    for f, s in ((1, 0.0), (q(20.75), 0.0), (q(20.8), 1.0)):
        cad.scale = (s, s, s)
        cad.keyframe_insert('scale', frame=f)
    for f, z in ((1, 0.22), (q(CLEC) - 2, 0.22), (q(CLEC), 0.0)):
        arco.location.z = 4.1 + z
        arco.keyframe_insert('location', frame=f)
    for f in range(1, N + 2):
        t_ = (f - 1) / QPS
        dob.rotation_euler = (0, 0, math.radians(degrau(t_, PORTA)))
        dob.keyframe_insert('rotation_euler', frame=f)
    return dob, cad


def pizza(J):
    t = J['tronco']
    c = t.matrix_world.translation
    caixa = bloco('pizza', (1.8, 1.8, 0.28), (c.x, c.y - 1.7, c.z + 0.1), {'frente': mat_cor('pizza', '#f4f1e8', 0.7)},
                  t, chanfro=0.03)
    return caixa


def chaveiro(J):
    t = J['tronco']
    c = t.matrix_world.translation
    metal = mat_cor('chaves', '#d7b23e', 0.3, metal=1.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.04, location=(c.x + 1.05, c.y, c.z - 0.95),
                                     rotation=(0, math.radians(90), 0))
    o = bpy.context.object
    o.data.materials.append(metal)
    o.parent = t
    o.matrix_parent_inverse = t.matrix_world.inverted()
    for k in range(4):
        ch = bloco('chave', (0.06, 0.12, 0.5), (c.x + 1.08, c.y - 0.15 + k * 0.1, c.z - 1.35), {'frente': metal}, t,
                   chanfro=0.01)
        ch.rotation_euler = (math.radians(-20 + k * 13), 0, 0)


# ---------------------------------------------------------------- luz, mundo, alarme

def luz(nome, tipo, pos, alvo, energia, cor, tam=1.0):
    bpy.ops.object.light_add(type=tipo, location=pos)
    o = bpy.context.object
    o.name = nome
    o.data.energy, o.data.color = energia, cor
    if tipo == 'AREA':
        o.data.size = tam
    if tipo == 'SPOT':
        o.data.spot_size = math.radians(tam)
    o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    return o


def luzes(alarme_m):
    sol = luz('sol', 'SUN', (0, 60, 20), (0, 0, 0), 4.0, (1.0, 0.72, 0.45))
    sol.data.angle = math.radians(2)
    sol.rotation_euler = (Vector((-0.25, -1.0, -0.32))).to_track_quat('-Z', 'Y').to_euler()
    for f, e in ((q(APAGA) - 1, 4.0), (q(APAGA + 0.6), 0.6)):   # o fim de tarde vira noite quando a escola apaga
        sol.data.energy = e
        sol.data.keyframe_insert('energy', frame=f)
    # a luz vermelha do alarme: no corredor (em cima da porta) e a que entra pela grade de ventilação
    verm = luz('alarme_luz', 'POINT', (-7.2, 0, 9.4), (0, 0, 0), 0, (1.0, 0.08, 0.05))
    verm.data.shadow_soft_size = 0.2
    dentro = luz('alarme_dentro', 'SPOT', (-8.75, 3.5, 9.0), (-13, 0, 4.0), 0, (1.0, 0.1, 0.06), 80)   # pela grade
    luar = luz('luar', 'AREA', (-9.6, 0, 8.0), (-13, 0, 4.0), 0, (0.45, 0.6, 1.0), 3.0)
    em = alarme_m.node_tree.nodes['Principled BSDF']
    em.inputs['Emission Color'].default_value = (1.0, 0.05, 0.03, 1)
    for f in range(1, N + 2):
        t = (f - 1) / QPS
        pulso = 0.0
        if t >= ALARME:
            fase = ((t - ALARME) * 2.5) % 1.0
            pulso = max(0.0, math.cos(fase * 2 * math.pi)) ** 2
        verm.data.energy = 2600 * pulso
        verm.data.keyframe_insert('energy', frame=f)
        dentro.data.energy = 1600 * pulso
        dentro.data.keyframe_insert('energy', frame=f)
        em.inputs['Emission Strength'].default_value = 30 * pulso
        em.inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
        luar.data.energy = 140 if t > APAGA else 0
        luar.data.keyframe_insert('energy', frame=f)


def mundo(cena):
    w = bpy.data.worlds.new('mundo')
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes['Background'].inputs['Color'].default_value = (0.55, 0.62, 0.8, 1)
    nt.nodes['Background'].inputs['Strength'].default_value = 0.25
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value = (1.0, 0.92, 0.82, 1)
    vol.inputs['Density'].default_value = 0.006
    vol.inputs['Anisotropy'].default_value = 0.45
    nt.links.new(vol.outputs['Volume'], nt.nodes['World Output'].inputs['Volume'])
    cena.world = w


# ---------------------------------------------------------------- câmeras

def olho(J):
    return lambda t: (Vector(r6_pos(J, t)) + Vector((0, 0, 4.6)))


POS = {}


def r6_pos(J, t):
    x, y, _ = trilha(t, POS[J['raiz'].name])
    return (x, y, 0)


def planos(K, Nn, G):
    """Os 16 planos: (ini, fim, lente, f-stop, soco, função(u, t) -> (câmera, alvo, foco))."""
    def mid(t):
        a, b = r6_pos(K, t), r6_pos(Nn, t)
        return Vector(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 4.4))

    def mistura(a, b, u):
        return Vector(a).lerp(Vector(b), suave(u))

    cad = Vector((-7.62, PORTA_Y0 - 0.1, 3.95))
    return [
        (0.0, 1.7, 22, 0, 0.0, lambda u, t: (mistura((-5.0, 3.4, 1.8), (-5.0, 1.4, 2.0), u), mid(t) + Vector((0, 0, 0.4)), None)),
        (1.7, 3.3, 24, 0, 0.04, lambda u, t: (mistura((-1.6, -9.6, 4.6), (-2.4, -8.8, 4.6), u), Vector((-7.4, -0.8, 3.8)), None)),
        (3.3, 5.55, 30, 2.8, 0.04, lambda u, t: (mistura((-8.8, -2.3, 4.9), (-9.4, -2.1, 4.8), u),
                                                 Vector((-12.5, -1.7, 4.9)), Vector((-12.0, -1.2, 4.6)))),
        (5.55, 7.1, 26, 4, 0.04, lambda u, t: (mistura((-15.2, -4.2, 5.2), (-15.2, 0.8, 5.0), u),
                                               mistura((-19.5, -2.8, 4.6), (-19.5, 2.2, 4.6), u), None)),
        (7.1, 8.7, 22, 0, 0.04, lambda u, t: (mistura((-11.8, 5.3, 1.3), (-13.0, 5.1, 1.4), u), Vector((-17.0, 4.0, 1.3)), None)),
        (8.7, 10.4, 16, 0, 0.04, lambda u, t: (mistura((-8.9, -5.6, 10.4), (-9.1, -5.4, 9.6), u), Vector((-14.4, 0.6, 2.2)), None)),
        (10.4, 11.2, 28, 0, 0.04, lambda u, t: (mistura((-12.0, -2.4, 7.6), (-12.4, -2.0, 7.8), u), Vector((-14.0, 0.0, 9.4)), None)),
        (11.2, 12.85, 30, 0, 0.04, lambda u, t: (mistura((-11.4, 0.6, 6.8), (-10.6, 1.4, 7.4), u), Vector((-8.4, 3.5, 9.0)), None)),
        (12.85, 15.4, 26, 0, 0.0, lambda u, t: (mistura((-8.8, -2.05, 4.6), (-8.7, -2.05, 4.55), u), Vector((3.0, -2.5, 4.3)), None)),
        (15.4, 18.35, 15, 2.8, 0.04, lambda u, t: (mistura((-8.6, -2.6, 5.1), (-8.75, -2.3, 5.0), u),
                                                   Vector((-10.7, -2.1, 4.6)), Vector((-10.7, -2.1, 4.6)))),
        (18.35, 20.3, 24, 0, 0.04, lambda u, t: (Vector(r6_pos(G, t)) + Vector((3.2, 5.5, 4.3)),
                                                 Vector(r6_pos(G, t)) + Vector((0, 0.4, 4.2)), None)),
        (20.3, 22.2, 26, 3.5, 0.04, lambda u, t: (mistura((-4.4, -4.9, 6.5), (-4.7, -4.5, 6.3), u), Vector((-7.5, -2.2, 4.0)),
                                                  Vector((-6.4, -1.9, 4.2)))),
        (22.2, 23.2, 35, 2.0, 0.09, lambda u, t: (mistura((-5.7, -3.9, 4.4), (-5.95, -3.7, 4.3), u), cad, cad)),
        (23.2, 25.0, 20, 0, 0.04, lambda u, t: (mistura((1.5, -30.0, 6.5), (1.5, -27.0, 6.2), u), Vector((-1.5, 6.0, 5.0)), None)),
        (25.0, 26.2, 28, 0, 0.04, lambda u, t: (mistura((-3.6, -4.6, 7.6), (-4.2, -4.0, 8.0), u), Vector((-7.6, -0.4, 8.6)), None)),
        (26.2, 29.0, 22, 2.8, 0.05, lambda u, t: (mistura((-8.6, 0.0, 4.9), (-9.3, 0.0, 4.7), u), Vector((-13.0, 0.0, 4.4)),
                                                  Vector((-13.0, 0.0, 4.6)))),
    ]


def mirar(loc, alvo):
    d = Vector(alvo) - Vector(loc)
    return d.to_track_quat('-Z', 'Y').to_euler()


def tremor(t, graus):
    a = math.radians(graus)
    return (a * (0.6 * math.sin(2 * math.pi * 0.9 * t + 1.3) + 0.4 * math.sin(2 * math.pi * 2.3 * t + 0.4)),
            a * (0.6 * math.sin(2 * math.pi * 0.7 * t + 2.1) + 0.4 * math.sin(2 * math.pi * 1.9 * t + 3.3)))


def cameras(cena, lista):
    pref = bpy.context.preferences.edit
    pref.keyframe_new_interpolation_type = 'LINEAR'
    for i, (ini, fim, lente, fstop, soco, fn) in enumerate(lista, 1):
        cd = bpy.data.cameras.new(f'c{i}')
        cd.sensor_fit, cd.sensor_width, cd.sensor_height = 'VERTICAL', 36, 36
        cd.clip_start, cd.clip_end = 0.05, 300
        cd.dof.use_dof = fstop > 0
        if fstop:
            cd.dof.aperture_fstop = fstop
        cam = bpy.data.objects.new(f'c{i}', cd)
        cena.collection.objects.link(cam)
        fi, ff = q(ini), q(fim) - 1
        ant = None
        for f in range(max(1, fi - 1), min(N + 1, ff + 1) + 1):
            t = (f - 1) / QPS
            u = min(1.0, max(0.0, (t - ini) / (fim - ini)))
            loc, alvo, foco = fn(u, t)
            rot = mirar(loc, alvo)
            if ant is not None:     # sem pulo de +180° para -180° (o borrão via uma volta inteira da câmera)
                rot.make_compatible(ant)
            ant = rot.copy()
            tp, ty = tremor(t, 0.35 if i != 13 else 0.9)
            rot.x += tp
            rot.z += ty
            cam.location, cam.rotation_euler = loc, rot
            cam.keyframe_insert('location', frame=f)
            cam.keyframe_insert('rotation_euler', frame=f)
            cd.lens = lente * (1 + soco * suave(min(1.0, (t - ini) / 0.15))) if f >= fi else lente   # soco: entra
            cd.keyframe_insert('lens', frame=f)                                                      # 4% e firma
            if foco is not None:
                cd.dof.focus_distance = (Vector(foco) - Vector(loc)).length
                cd.dof.keyframe_insert('focus_distance', frame=f)
        mk = cena.timeline_markers.new(cam.name, frame=fi)
        mk.camera = cam
    pref.keyframe_new_interpolation_type = 'BEZIER'


# ---------------------------------------------------------------- motor, cor e pós (do teste de 15/12)

def ajustar(obj, **v):
    for k, val in v.items():
        try:
            setattr(obj, k, val)
        except (AttributeError, TypeError, ValueError) as e:
            print(f'  aviso: {type(obj).__name__}.{k} = {val!r} não deu ({e})', flush=True)


def entrada(no, nome, tipo=None):
    for s in no.inputs:
        if s.name == nome and (tipo is None or s.type == tipo):
            return s
    raise KeyError(f'{no.bl_idname} sem a entrada {nome}')


def motor(cena, amostras):
    cena.render.engine = 'BLENDER_EEVEE'
    e = cena.eevee
    ajustar(e, taa_render_samples=amostras, use_raytracing=True, ray_tracing_method='SCREEN', use_fast_gi=True,
            fast_gi_distance=2.0, use_shadows=True, volumetric_tile_size='4', volumetric_samples=48,
            volumetric_end=120.0, use_volumetric_shadows=True)
    cena.render.use_motion_blur = True
    cena.render.motion_blur_shutter = 0.5
    ajustar(cena.render, motion_blur_position='START')
    cena.render.use_persistent_data = True
    cena.view_settings.view_transform = 'AgX'
    for look in ('AgX - Punchy', 'Punchy'):
        try:
            cena.view_settings.look = look
            break
        except TypeError:
            continue
    cena.view_settings.exposure = 0.2


def pos(cena):
    """Brilho (bloom), vinheta e saturação: o acabamento medido no Ryex (saturação mediana 0,47 a 0,84)."""
    g = bpy.data.node_groups.new('pos_r6', 'CompositorNodeTree')
    g.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    n, ln = g.nodes, g.links
    rl = n.new('CompositorNodeRLayers')
    glare = n.new('CompositorNodeGlare')
    ajustar(entrada(glare, 'Type'), default_value='Bloom')
    ajustar(entrada(glare, 'Threshold'), default_value=0.9)
    ajustar(entrada(glare, 'Strength'), default_value=0.5)
    elipse = n.new('CompositorNodeEllipseMask')
    ajustar(entrada(elipse, 'Size'), default_value=(0.95, 0.85))
    borra = n.new('CompositorNodeBlur')
    ajustar(entrada(borra, 'Size'), default_value=(300, 300))
    vinheta = n.new('ShaderNodeMix')
    vinheta.data_type, vinheta.blend_type = 'RGBA', 'MULTIPLY'
    ajustar(entrada(vinheta, 'Factor', 'VALUE'), default_value=0.35)
    sat = n.new('CompositorNodeHueSat')
    ajustar(entrada(sat, 'Saturation'), default_value=1.18)
    saida = n.new('NodeGroupOutput')
    ln.new(rl.outputs['Image'], entrada(glare, 'Image'))
    ln.new(glare.outputs['Image'], entrada(vinheta, 'A', 'RGBA'))
    ln.new(elipse.outputs['Mask'], entrada(borra, 'Image'))
    ln.new(borra.outputs['Image'], entrada(vinheta, 'B', 'RGBA'))
    ln.new(vinheta.outputs[2], entrada(sat, 'Image'))
    ln.new(sat.outputs['Image'], saida.inputs[0])
    cena.compositing_node_group = g


# ---------------------------------------------------------------- tudo junto

def main():
    global QPS, N
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument('saida')
    p.add_argument('--previa', action='store_true', help='30 qps, 540x960, 16 amostras (rodada de ajuste)')
    p.add_argument('--quadros')
    p.add_argument('--res')
    p.add_argument('--amostras', type=int)
    p.add_argument('--salvar')
    a = p.parse_args(argv)
    QPS = 30 if a.previa else 60
    N = round(DUR * QPS)
    res = a.res or ('540x960' if a.previa else '1080x1920')
    amostras = a.amostras or (16 if a.previa else 32)
    os.makedirs(a.saida, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cena = bpy.context.scene
    motor(cena, amostras)
    L, A = (int(v) for v in res.split('x'))
    cena.render.resolution_x, cena.render.resolution_y, cena.render.resolution_percentage = L, A, 100
    cena.render.fps = QPS
    cena.frame_start, cena.frame_end = 1, N
    ajustar(cena.render.image_settings, file_format='PNG', color_mode='RGB', color_depth='8')
    mundo(cena)
    azul, alarme_m = corredor()
    lampadas_corredor()
    sala_ed_fisica()
    porta_armario(azul)
    luzes(alarme_m)

    K = r6.r6('kromo', r6.roupa_kromo(), '#f0a868',
              [r6.rosto('travesso'), r6.rosto('explica'), r6.rosto('susto'), r6.rosto('medo'), r6.rosto('sorriso')])
    r6.capuz_zumbi(K)
    Nn = r6.r6('nina', r6.roupa_nina(), '#f0b080',
               [r6.rosto('travesso', 'sardas'), r6.rosto('susto', 'sardas'), r6.rosto('medo', 'sardas'),
                r6.rosto('sorriso', 'sardas')])
    r6.cabelo_nina(Nn)
    G = r6.r6('gervasio', r6.roupa_gervasio(), '#e8a878', [r6.rosto('cantando'), r6.rosto('sorriso')])
    r6.cabelo_gervasio(G)
    chaveiro(G)
    P = r6.r6('prof', r6.roupa_professora(), '#c98a5a', [r6.rosto('sorriso')])
    r6.coque(P)
    pizza(P)
    POS.update({'kromo': KROMO, 'nina': NINA, 'gervasio': GER, 'prof': PROF})

    def kromo_extra(t):
        d = {}
        if 1.95 <= t <= 2.5:                                     # olha para trás, travesso
            d['cabeca'] = (0.0, math.radians(70) * math.sin(math.pi * (t - 1.95) / 0.55))
        if 3.3 <= t <= 5.3:                                      # "Calma": dedo (braço) para cima
            d['ombro_d'] = 2.5 * suave((t - 3.3) / 0.2) * (1 - suave((t - 5.05) / 0.25))
        if 8.7 <= t <= 10.4:                                     # olha a sala
            d['cabeca'] = (0.15, math.radians(35) * math.sin((t - 8.7) * 3.2))
        if 26.2 <= t:                                            # treme de medo
            d['tronco'] = 0.03 * math.sin(t * 47)
            d['ombro_d'] = d['ombro_e'] = 0.35
        return d

    def nina_extra(t):
        d = {}
        if 1.7 <= t <= 2.1:                                      # alcança a porta
            d['ombro_e'] = 1.3 * math.sin(math.pi * (t - 1.7) / 0.4)
        if 8.7 <= t <= 10.4:
            d['cabeca'] = (0.1, -math.radians(30) * math.sin((t - 8.7) * 2.7))
        if 26.2 <= t:
            d['tronco'] = 0.03 * math.sin(t * 41 + 1)
            d['ombro_d'] = d['ombro_e'] = 0.35
        return d

    def ger_extra(t):
        d = {'cabeca': (0.12 * math.sin(t * 9), 0.0)}            # cantarolando, balança a cabeça
        if 20.3 <= t <= 20.62:                                   # empurra a porta
            d['ombro_d'] = d['ombro_e'] = 1.45 * math.sin(math.pi * (t - 20.3) / 0.32)
        if 20.75 <= t <= 22.5:                                   # segura o cadeado na lingueta
            d['ombro_d'] = d['ombro_e'] = 1.4 * suave((t - 20.75) / 0.15) * (1 - suave((t - 22.3) / 0.2))
            d['cabeca'] = (0.25, 0.0)
        return d

    def prof_extra(t):
        return {'ombro_d': 1.45, 'ombro_e': 1.45}                # carrega a pizza

    pref = bpy.context.preferences.edit
    pref.keyframe_new_interpolation_type = 'LINEAR'
    animar_r6(K, KROMO, 0, DUR, kromo_extra)
    animar_r6(Nn, NINA, 0, DUR, nina_extra)
    animar_r6(G, GER, 0, DUR, ger_extra, sumir=(18.0, DUR))
    animar_r6(P, PROF, 0, DUR, prof_extra, sumir=(12.85, 15.4))
    pref.keyframe_new_interpolation_type = 'BEZIER'
    # expressões (índices na lista de rostos de cada um)
    for J, trocas in ((K, [(0, 0), (3.3, 1), (5.4, 4), (12.85, 0), (17.6, 2), (22.3, 2), (26.2, 3)]),
                      (Nn, [(0, 0), (12.85, 0), (17.6, 1), (26.2, 2)]),
                      (G, [(0, 0)]), (P, [(0, 0)])):
        for t, i in trocas:
            r6.expressao(J, q(t), i)

    cameras(cena, planos(K, Nn, G))
    pos(cena)
    if a.salvar:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.salvar))
    quadros = a.quadros or f'1-{N}'
    import time
    t0 = time.time()
    if ',' in quadros:      # lista de quadros soltos (conferência)
        for f in (int(x) for x in quadros.split(',')):
            cena.frame_set(f)
            cena.render.filepath = os.path.join(os.path.abspath(a.saida), f'q{f:04d}.png')
            bpy.ops.render.render(write_still=True)
        print(f'total: {time.time() - t0:.0f} s', flush=True)
        return
    ini, _, fim = quadros.partition('-')
    cena.frame_start, cena.frame_end = int(ini), int(fim or ini)
    cena.render.filepath = os.path.join(os.path.abspath(a.saida), 'q')
    cena.render.use_overwrite, cena.render.use_placeholder = False, True
    bpy.ops.render.render(animation=True)
    n = cena.frame_end - cena.frame_start + 1
    print(f'total: {time.time() - t0:.0f} s ({(time.time() - t0) / n:.2f} s por quadro)', flush=True)


if __name__ == '__main__':
    main()
