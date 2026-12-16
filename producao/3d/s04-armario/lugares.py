"""Os lugares do Short S04 em 3D. As cores e a arrumação seguem os cenários do Short 2D (roteiros/s04-preso-no-armario/imagens).

Cada função monta um lugar inteiro, com as luzes de cada clima. OBJ guarda os objetos que os planos mexem.
"""
import math
import os
import random

import bpy
from mathutils import Vector

import motor as M
from motor import B, caixa, copia, forma, luz, mat, texturas

V = Vector
OBJ = {}
FONTE = os.path.join(M.RAIZ, 'ferramentas', 'fontes')


# ---------------------------------------------------------------- texturas novas

def _grama(m):
    nt = m.node_tree
    p = texturas._mundo(nt)
    a, b = texturas._ruido(nt, p, 0.5, 6), texturas._ruido(nt, p, 16.0, 4)
    c = texturas._multiplica(nt, texturas._multiplica(nt, texturas._cor(m), a, 0.72, 1.15), b, 0.66, 1.18)
    texturas._liga(m, c, None, b, 0.6, 0.06)
    _fosco(m)


def _fosco(m):
    """Chão de fora: sem isso a luz de cinema deixava uma mancha branca na grama."""
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Coat Weight'].default_value, b.inputs['Specular IOR Level'].default_value, b.inputs['Roughness'].default_value = 0.0, 0.08, 0.95


def _folha(m):
    nt = m.node_tree
    p = texturas._obj(nt)
    a, b = texturas._ruido(nt, p, 1.2, 4), texturas._ruido(nt, p, 9.0, 4)
    texturas._liga(m, texturas._multiplica(nt, texturas._multiplica(nt, texturas._cor(m), a, 0.72, 1.2), b, 0.78, 1.1), None, b, 0.5, 0.05)


def _tijolo(m):
    texturas._pintada(m, 1.25, 0.56)


def _placas(m):
    nt = m.node_tree
    p = texturas._mundo(nt)
    j, a = texturas._tijolo(nt, p, 3.0, 3.5, 0.05, 0.0, 0.3), texturas._ruido(nt, p, 6.0, 6)
    c = texturas._multiplica(nt, texturas._multiplica(nt, texturas._cor(m), a, 0.84, 1.06), j, 1.0, 0.6, 0, 1)
    texturas._liga(m, c, None, texturas._soma(nt, texturas._faixa(nt, j, 1, 0, 0, 1), a, 0.2), 0.5, 0.05)
    _fosco(m)


def _reboco(m):
    """Tábuas deitadas pintadas, como nas casas do 2D."""
    texturas._pintada(m, 60.0, 0.72)


def _telha(m):
    nt = m.node_tree
    tc = texturas._obj(nt)
    j, a = texturas._tijolo(nt, tc, 0.9, 0.7, 0.06, 0.5, 0.5), texturas._ruido(nt, tc, 1.5, 6)
    c = texturas._multiplica(nt, texturas._multiplica(nt, texturas._cor(m), a, 0.78, 1.1), j, 1.0, 0.62, 0, 1)
    texturas._liga(m, c, None, texturas._faixa(nt, j, 1, 0, 0, 1), 0.6, 0.06)


def _balao(m):
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value, b.inputs['Coat Weight'].default_value = 0.16, 0.6
    b.inputs['Subsurface Weight'].default_value = 0.35


texturas.REGRAS = (('placar', lambda m: None), ('grama', _grama), ('folha', _folha), ('tijolo', _tijolo), ('calcada', _placas), ('asfalto', texturas._concreto), ('reboco', _reboco), ('telha', _telha), ('balao', _balao),
                   ('tronco', lambda m: texturas._madeira(m, 2)), ('movel', texturas._madeira), ('plast', texturas._plastico), ('ferro', texturas._metal_pintado), *texturas.REGRAS)


# ---------------------------------------------------------------- peças

def janela(x, y, z, larg=1.8, alt=1.5, vira=0.0, nome='janela'):
    """Janela clara com moldura branca e reflexo do céu."""
    v, b = mat('vidro_' + nome, '#8fd0f5', 0.08), mat('plast_moldura', '#fbfbf7', 0.5)
    caixa(nome + '_v', (larg, 0.1, alt), (x, y, z), v, vira)
    for dx, dz, tx, tz in ((0, alt / 2, larg + 0.3, 0.16), (0, -alt / 2, larg + 0.4, 0.2), (larg / 2, 0, 0.16, alt), (-larg / 2, 0, 0.16, alt), (0, 0, 0.1, alt), (0, 0.05, larg, 0.1)):
        c, s = math.cos(vira), math.sin(vira)
        caixa(nome + '_m', (tx, 0.24, tz), (x + dx * c, y + dx * s, z + dz), b, vira, chanfro=0.03)


def arvore(x, y, alt=6.5, semente=1, esc=1.0):
    r = random.Random(semente)
    forma('tronco', 'cone', (x, y, alt * 0.32), mat('tronco', '#8a5430', 0.85), vertices=10, radius1=0.6 * esc, radius2=0.38 * esc, depth=alt * 0.66)
    for k in range(13):
        t = r.uniform(1.4, 2.5) * esc
        a, d = k * 2.4, r.uniform(0.3, 1.9) * esc
        caixa('copa', (t, t, t * 0.9), (x + d * math.cos(a), y + d * math.sin(a), alt * 0.74 + r.uniform(-0.6, 1.9) * esc), mat(f'folha{k % 3}', ('#59b82e', '#7ad13a', '#3f9a2a')[k % 3], 0.8), (0, 0, r.uniform(0, 1.5)), chanfro=0.22)


def moita(x, y, z=0.0, esc=1.0, semente=1, flor='#ffd23a'):
    r = random.Random(semente)
    for k in range(7):
        t = r.uniform(0.7, 1.15) * esc
        a = k * 2.4
        caixa('moita', (t, t, t), (x + 0.6 * esc * math.cos(a) * (k > 0), y + 0.4 * esc * math.sin(a) * (k > 0), z + t * 0.45 + r.uniform(0, 0.5) * esc), mat(f'folha{k % 3}', '#59b82e', 0.8), (0, 0, r.uniform(0, 1.5)), chanfro=0.16)
    for k in range(6):
        a = r.uniform(3.4, 6.0)
        forma('flor', 'esfera', (x + 0.95 * esc * math.cos(a), y + 0.85 * esc * math.sin(a), z + r.uniform(0.4, 1.15) * esc), mat('plast_flor' + flor, flor, 0.5), radius=0.13 * esc, segments=12, ring_count=8)


def nuvem(x, y, z, esc=1.0, semente=1):
    r = random.Random(semente)
    m = mat('nuvem', '#ffffff', 0.9, emissao=0.75)
    for k in range(6):
        forma('nuvem', 'esfera', (x + (k - 2.5) * 2.2 * esc, y + r.uniform(-1, 1) * esc, z + r.uniform(-0.5, 0.9) * esc), m, (1.25, 0.9, 0.75), radius=r.uniform(1.6, 2.5) * esc, segments=24, ring_count=12)


def casa(x, y, cor, telhado, porta, nome):
    """Frente virada para -Y. 9,5 de largura, dois andares e telhado de duas águas."""
    p, br = mat('reboco_' + nome, cor, 0.7), mat('plast_moldura', '#fbfbf7', 0.5)
    caixa(nome, (9.5, 8, 8.6), (x, y + 4, 4.3), p)
    caixa(nome + '_faixa', (9.8, 8.3, 0.4), (x, y + 4, 4.7), br)
    me = bpy.data.meshes.new(nome + '_oitao')
    vs = [(-4.75, 0, 0), (4.75, 0, 0), (0, 0, 4.0), (-4.75, 8, 0), (4.75, 8, 0), (0, 8, 4.0)]
    me.from_pydata(vs, [], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)])
    me.materials.append(p)
    o = bpy.data.objects.new(nome + '_oitao', me)
    bpy.context.scene.collection.objects.link(o)
    o.location = (x, y, 8.6)
    for s in (-1, 1):
        caixa(nome + '_agua', (6.9, 9.4, 0.45), (x + s * 2.55, y + 3.8, 10.65), mat('telha_' + nome, telhado, 0.7), (0, s * math.atan2(4.0, 4.75), 0))
        janela(x + s * 2.8, y - 0.05, 2.9, 1.9, 1.7)
    janela(x, y - 0.05, 7.4, 3.0, 1.8)
    caixa(nome + '_porta', (2.0, 0.25, 3.7), (x, y - 0.08, 1.95), mat('movel_porta_' + nome, porta, 0.5))
    forma('macaneta', 'esfera', (x + 0.7, y - 0.3, 1.9), mat('metal_macaneta', '#e8c04a', 0.25, metal=1.0), radius=0.12)
    caixa(nome + '_toldo', (3.4, 1.4, 0.25), (x, y - 0.75, 4.3), mat('telha_' + nome, telhado, 0.7), (0.32, 0, 0))
    caixa('degrau', (3.0, 1.4, 0.3), (x, y - 0.8, 0.15), mat('calcada', '#d9d2c8', 0.8))


def placar(a, b):
    """O placar pintado no muro: os dois números, cada um na cor do dono."""
    im = B.Image.new('RGB', (1024, 384), (250, 248, 240))
    d = B.ImageDraw.Draw(im)
    from PIL import ImageFont
    arq = next((os.path.join(FONTE, f) for f in sorted(os.listdir(FONTE)) if 'Black' in f and f.lower().endswith('.ttf')), None)
    fo = ImageFont.truetype(arq, 230) if arq else ImageFont.load_default(size=230)
    for txt, x, cor in ((str(a), 250, (24, 150, 60)), ('x', 512, (40, 40, 46)), (str(b), 774, (122, 70, 190))):
        c = d.textbbox((0, 0), txt, font=fo)
        d.text((x - (c[0] + c[2]) / 2, 192 - (c[1] + c[3]) / 2), txt, font=fo, fill=cor)
    import random as rd
    r = rd.Random(3)
    for x, cor in ((250, (24, 150, 60)), (774, (122, 70, 190))):                  # a tinta que escorreu
        for _ in range(4):
            xx = x + r.randint(-150, 150)
            d.line((xx, 270, xx, 270 + r.randint(20, 70)), fill=cor, width=9)
    return im


# ---------------------------------------------------------------- a rua, o muro e as duas casas

def rua(cena):
    caixa('grama', (90, 60, 0.4), (0, 30, -0.2), mat('grama', '#5fc22c', 0.9), chanfro=0)
    caixa('calcada', (90, 4.2, 0.5), (0, -2.1, -0.16), mat('calcada', '#d9d2c8', 0.8), chanfro=0.04)
    caixa('asfalto', (90, 40, 0.3), (0, -24.2, -0.22), mat('asfalto', '#59627c', 0.8), chanfro=0)
    for x in range(-40, 41, 5):
        caixa('faixa_rua', (2.4, 0.3, 0.02), (x, -13, -0.06), mat('plast_faixa', '#f4f1e6', 0.7), chanfro=0)
    tj, topo = mat('tijolo', '#e8772e', 0.75), mat('calcada_topo', '#f1ead9', 0.7)
    # muro da frente, com o placar; portões dos dois lados; o muro do meio separa os quintais
    for x0, x1 in ((-5.6, 5.6), (-30, -9.4), (9.4, 30)):
        caixa('muro', (x1 - x0, 0.8, 3.0), ((x0 + x1) / 2, 0.3, 1.5), tj)
        caixa('muro_topo', (x1 - x0 + 0.3, 1.1, 0.32), ((x0 + x1) / 2, 0.3, 3.12), topo)
    for x in (-9.4, -5.6, 5.6, 9.4):
        caixa('pilar', (1.1, 1.1, 3.7), (x, 0.3, 1.85), tj)
        caixa('pilar_topo', (1.45, 1.45, 0.35), (x, 0.3, 3.85), topo)
    for s, cor in ((-1, '#f4f6ee'), (1, '#b388e8')):
        for k in range(6):
            caixa('grade', (0.24, 0.14, 2.3), (s * (6.45 + 0.42 * k), 0.3, 1.3), mat(f'ferro_grade{s}', cor, 0.4))
        for z in (0.6, 2.0):
            caixa('grade_h', (2.7, 0.16, 0.2), (s * 7.5, 0.3, z), mat(f'ferro_grade{s}', cor, 0.4))
    caixa('muro_meio', (0.9, 17, 3.3), (0, 9.2, 1.65), tj)
    caixa('muro_meio_topo', (1.25, 17.2, 0.32), (0, 9.2, 3.42), topo)
    OBJ['placar'] = {}
    for a, b in ((147, 148), (148, 148)):
        OBJ['placar'][a] = caixa(f'placar{a}', (6.4, 0.08, 2.4), (0, -0.16, 1.62), {'frente': B.estilo.mat_imagem(f'placar_{a}', placar(a, b), 0.7), 'tras': tj, 'lado': tj}, chanfro=0)
    casa(-11.5, 14, '#a5dd4a', '#f0b92e', '#e8772e', 'casa_k')
    casa(11.5, 14, '#b99be6', '#f0842e', '#ffd23a', 'casa_a')
    for x, y, a, s in ((-21, 9, 8, 1), (21.5, 8, 8.5, 2), (-3.4, 22, 9, 3), (4.5, 23, 10, 4), (-30, 20, 10, 5), (31, 22, 9, 6)):
        arvore(x, y, a, s, 1.35)
    for x, y, s, c in ((-6.4, -0.6 + 2.6, 1, '#ffd23a'), (6.6, 2.2, 2, '#ff7aa8'), (-15, 1.9, 3, '#ff9a3a'), (14.6, 2.0, 4, '#ffd23a'), (-2.4, 3.0, 5, '#ff7aa8'), (2.6, 4.4, 6, '#ffd23a')):
        moita(x, y, 0, 1.15, s, c)
    # botão da campainha no pilar da casa da Ana
    caixa('campainha_base', (0.5, 0.12, 0.7), (5.6, -0.3, 2.5), mat('plast_moldura', '#fbfbf7', 0.5))
    OBJ['campainha'] = forma('campainha', 'cilindro', (5.6, -0.4, 2.5), mat('plast_botao', '#ffb21c', 0.35), giro=(math.pi / 2, 0, 0), radius=0.15, depth=0.12)
    for k, (x, y, z, e) in enumerate(((-26, 70, 30, 1.6), (8, 80, 36, 1.9), (34, 66, 27, 1.4), (-60, 60, 38, 2.0), (62, 70, 34, 1.8), (-8, 90, 24, 1.3))):
        nuvem(x, y, z, e, k)
    # nuvem de pum (aparece no plano da campainha)
    OBJ['pum'] = []
    r = random.Random(5)
    vm = mat('plast_pum', '#b9e04a', 0.9, emissao=0.35)
    for k in range(9):
        OBJ['pum'].append(forma('pum', 'esfera', (500, 500, 0), vm, radius=r.uniform(0.22, 0.42), segments=20, ring_count=10))
    luz('sol', 'SUN', (-18, -26, 30), (0, 4, 0), 0.02, {'dia': (6.2, (1.0, 0.94, 0.82)), 'tarde': (5.5, (1.0, 0.62, 0.34))})
    luz('ceu_apoio', 'AREA', (0, -20, 26), (0, 6, 0), 30, {'dia': (4200, (0.70, 0.85, 1.0)), 'tarde': (2000, (0.75, 0.62, 0.95))}, sombra=False)


# ---------------------------------------------------------------- o quarto do Kromo, com a porta de cabeça para baixo

def quarto(cena):
    am, az = mat('liso_q', '#ffd257', 0.8), mat('plast_rodape', '#3f8fe0', 0.5)
    caixa('chao', (20, 16, 0.3), (0, 0, -0.15), mat('piso_q', '#b98a5e', 0.5), chanfro=0)
    caixa('par_f', (20, 0.4, 11), (0, 6.2, 5.5), am, chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, 16, 11), (s * 8.2, 0, 5.5), am, chanfro=0)
        caixa('rodape', (0.12, 16, 0.5), (s * 7.95, 0, 0.25), az, chanfro=0.02)
    caixa('rodape', (20, 0.12, 0.5), (0, 5.95, 0.25), az, chanfro=0.02)
    caixa('teto_q', (20, 16, 0.3), (0, 0, 11.1), mat('teto_q', '#f6efe2', 0.9), chanfro=0)
    # a porta: placa laranja embaixo e maçaneta no alto, porque está virada
    br = mat('liso_porta_q', '#f3efe9', 0.5)
    for dx, dz, tx, tz in ((-2.05, 0, 0.35, 7.6), (2.05, 0, 0.35, 7.6), (0, 3.75, 4.45, 0.4)):
        caixa('batente_q', (tx, 0.5, tz), (0.6 + dx, 5.95, 3.75 + dz), br)
    caixa('porta_q', (3.8, 0.25, 7.3), (0.6, 5.85, 3.65), br)
    for z in (1.6, 5.3):
        caixa('porta_q_al', (2.8, 0.1, 2.4), (0.6, 5.70, z), mat('liso_porta_q2', '#e6dfd4', 0.5))
    caixa('placa_q', (2.2, 0.06, 1.5), (0.6, 5.62, 2.0), mat('plast_placa', '#ff7a1c', 0.5), (0, 0.06, 0))
    OBJ['macaneta'] = forma('macaneta_q', 'esfera', (2.1, 5.5, 5.7), mat('metal_macaneta', '#e8c04a', 0.25, metal=1.0), radius=0.2)
    # cama, estante e janela
    caixa('cama', (4.2, 8, 1.5), (-6.0, 1.6, 0.85), mat('liso_cama', '#f3efe9', 0.5))
    caixa('colcha', (4.4, 6.2, 0.8), (-6.0, 0.8, 1.85), mat('colchonete_q', '#59c22c', 0.8), chanfro=0.25)
    caixa('travesseiro', (3.0, 1.6, 0.7), (-6.0, 4.7, 2.0), mat('liso_t', '#ffffff', 0.8), chanfro=0.3)
    caixa('estante', (3.0, 1.6, 6.6), (5.6, 5.0, 3.3), mat('liso_estante', '#fbf8f2', 0.6))
    for k, z in enumerate((1.0, 3.0, 5.0)):
        caixa('vao', (2.6, 0.2, 1.6), (5.6, 4.18, z + 0.3), mat('liso_fundo', '#cfc6b8', 0.7), chanfro=0)
        for j in range(3):
            c = ('#e8433a', '#2f7de1', '#ffd23a', '#59c22c')[(k + j) % 4]
            caixa('brinquedo', (0.55, 0.5, 0.6 + 0.2 * ((j + k) % 2)), (4.8 + 0.8 * j, 4.0, z - 0.1), mat('plast_br' + c, c, 0.4), 0.2 * j)
    janela(-4.4, 5.95, 6.2, 3.2, 3.0)
    luz('janela_q', 'AREA', (-4.4, 5.0, 6.6), (0, -2, 2), 3.0, {'dia': (260, (1.0, 0.93, 0.80))})
    luz('teto_luz', 'AREA', (0, -1, 10.6), (0, 0, 0), 7.0, {'dia': (560, (1.0, 0.92, 0.80))})


# ---------------------------------------------------------------- a sala dos professores, com os mil balões

CORES_BALAO = ('#f0302a', '#ffcf1f', '#2f7de1', '#58c322', '#ff8a1e', '#f25aa8')


def baloes(n, caixa_, semente=1, esc=(0.75, 1.1), livre=None):
    """n balões dentro da caixa (x0, x1, y0, y1, z0, z1). Uma malha só por cor: leve de renderizar."""
    r = random.Random(semente)
    moldes = []
    for k, c in enumerate(CORES_BALAO):
        o = forma(f'balao{k}', 'esfera', (500, 500, 0), mat('balao' + str(k), c, 0.2), radius=0.8, segments=28, ring_count=16)
        for v in o.data.vertices:                                                 # afina embaixo e faz o nó
            z = v.co.z / 0.8
            e = 1 - 0.20 * max(0.0, -z) ** 2
            v.co.x *= e
            v.co.y *= e
            v.co.z *= 1.16 if z < 0 else 1.05
        moldes.append(o)
    todos = []
    for k in range(n):
        e = r.uniform(*esc)
        p = V([r.uniform(caixa_[2 * i], caixa_[2 * i + 1]) for i in range(3)])
        while livre and livre(p):
            p = V([r.uniform(caixa_[2 * i], caixa_[2 * i + 1]) for i in range(3)])
        o = copia(moldes[k % 6], p, (e, e, e), (r.uniform(-0.5, 0.5), r.uniform(-0.5, 0.5), r.uniform(0, 6)))
        o['p'] = tuple(p)
        todos.append(o)
    return todos


def sala_prof(cena):
    am = mat('sala_parede_p', '#ffcf4a', 0.8)
    piso = M.cs.textura_checker('piso_p', '#f3f0fb', '#9db4ea', 14)
    caixa('chao', (18, 22, 0.3), (0, 3, -0.15), {'frente': piso, 'cima': piso}, chanfro=0)
    caixa('teto_p', (18, 22, 0.3), (0, 3, 10.2), mat('teto_p', '#f6e6d2', 0.9), chanfro=0)
    caixa('par_f', (18, 0.4, 10.4), (0, 14, 5.2), am, chanfro=0)
    caixa('par_t', (18, 0.4, 10.4), (0, -8.2, 5.2), am, chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, 22, 10.4), (s * 9, 3, 5.2), am, chanfro=0)
        caixa('rodape', (0.14, 22, 0.5), (s * 8.75, 3, 0.25), mat('faixa_p', '#ff8a1e', 0.6), chanfro=0.02)
    janela(0, 13.75, 5.6, 8.0, 4.4)
    caixa('ceu_janela', (7.6, 0.06, 4.0), (0, 13.66, 5.6), mat('vidro_ceu', '#9fdcff', 0.3, emissao=1.6), chanfro=0)
    for k, x in enumerate((-2.7, 0, 2.7)):
        caixa('moldura', (0.16, 0.2, 4.2), (x, 13.6, 5.6), mat('plast_moldura', '#fbfbf7', 0.5))
    for y in (1.0, 8.0):
        caixa('painel', (5, 1.6, 0.12), (0, y, 10.0), mat('painel_p', '#fff3d8', 0.5, emissao=6.0), chanfro=0.02)
    caixa('mesa', (4.2, 8.5, 0.4), (0, 8.2, 2.5), mat('movel_mesa', '#d9853a', 0.5))
    for x, y in ((-1.7, 4.6), (1.7, 4.6), (-1.7, 11.8), (1.7, 11.8)):
        caixa('pe', (0.4, 0.4, 2.4), (x, y, 1.2), mat('movel_mesa', '#d9853a', 0.5))
    for s in (-1, 1):
        for y in (5.4, 8.2, 11.0):
            caixa('cadeira', (1.5, 1.5, 0.3), (s * 3.3, y, 1.6), mat('plast_cadeira', '#2f7de1', 0.45), chanfro=0.1)
            caixa('cadeira_enc', (0.3, 1.5, 2.0), (s * 4.0, y, 2.6), mat('plast_cadeira', '#2f7de1', 0.45), chanfro=0.1)
    forma('garrafa', 'cilindro', (0, 8, 3.5), mat('metal_garrafa', '#aab2bd', 0.25, metal=1.0), radius=0.4, depth=1.6)
    caixa('armario_p', (1.6, 9, 3.6), (-8.0, 8.5, 1.8), mat('ferro_arm_p', '#2f7de1', 0.45))
    # relógio marcando cinco horas, na parede da porta
    br, pr = mat('plast_moldura', '#fbfbf7', 0.5), mat('plast_preto', '#17181c', 0.5)
    forma('relogio_aro', 'cilindro', (-4.6, -7.9, 6.6), pr, giro=(math.pi / 2, 0, 0), vertices=48, radius=1.35, depth=0.25)
    forma('relogio', 'cilindro', (-4.6, -7.75, 6.6), br, giro=(math.pi / 2, 0, 0), vertices=48, radius=1.2, depth=0.2)
    for h in range(12):
        a = math.radians(30 * h)
        caixa('marca', (0.08, 0.06, 0.26 if h % 3 == 0 else 0.15), (-4.6 - 0.98 * math.sin(a), -7.62, 6.6 + 0.98 * math.cos(a)), pr, (0, -a, 0), chanfro=0)
    for nome, comp, larg in (('hora', 0.6, 0.13), ('minuto', 0.88, 0.08)):
        e = M.r6.vazio('eixo_' + nome, (-4.6, -7.56, 6.6))
        caixa('ponteiro_' + nome, (larg, 0.06, comp), (-4.6, -7.56, 6.6 + comp / 2), pr, pai=e, chanfro=0.01)
        OBJ['ponteiro_' + nome] = e
    caixa('porta_sp', (4.2, 0.25, 7.6), (2.4, -7.85, 3.8), mat('madeira_sp', '#9a6436', 0.5))
    caixa('porta_sp_v', (1.6, 0.3, 2.2), (2.4, -7.8, 5.4), mat('vidro_sp', '#bfe3ff', 0.1))
    forma('macaneta', 'esfera', (4.0, -7.6, 3.6), mat('metal_macaneta', '#e8c04a', 0.25, metal=1.0), radius=0.17)
    OBJ['baloes'] = baloes(230, (-7.6, 7.6, 2.2, 13.0, 1.0, 9.2), 3)
    OBJ['baloes_perto'] = baloes(34, (-7.8, 7.8, -6.5, 1.8, 0.8, 9.0), 9, livre=lambda p: abs(p.x - 0.6) < 4.3 and p.y < 1.2 and p.z > 1.3)   # sem balão colado na câmera
    luz('janela_p', 'AREA', (0, 12.6, 6.0), (0, 0, 3), 6.0, {'dentro': (900, (1.0, 0.80, 0.55))})
    luz('teto_p1', 'AREA', (0, 2, 9.8), (0, 2, 0), 6.0, {'dentro': (1100, (1.0, 0.92, 0.80))})
    luz('rebate_p', 'AREA', (0, 2, 0.3), (0, 2, 9), 12.0, {'dentro': (420, (1.0, 0.90, 0.80))}, sombra=False, nevoa=0.0)


# ---------------------------------------------------------------- o corredor (o mesmo da cena aprovada), com a porta do armário entreaberta

def corredor(cena):
    cs = M.cs
    cs.PORTA = [(0, 26)]
    azul, _ = cs.corredor()
    for i, y in enumerate(range(-36, 37, 8)):
        caixa(f'painel{i}', (5, 1.6, 0.12), (0, y, 12.9), mat('painel_c', '#fff6e0', 0.5, emissao=8.0), chanfro=0.02)
        luz(f'painel_l{i}', 'AREA', (0, y, 12.6), (0, y, 0), 4.0, {'dentro': (900, (1.0, 0.93, 0.82))})
    n, cs.N = cs.N, 1
    cs.porta_armario(azul)
    cs.N = n
    for o in ('cadeado', 'cad_arco'):                                              # o cadeado aparece fechado desde o começo
        bpy.data.objects[o].animation_data_clear()
        bpy.data.objects[o].scale = (1, 1, 1)
    OBJ['dobradica'] = bpy.data.objects['dobradica']
    OBJ['dobradica'].animation_data_clear()
    OBJ['dobradica'].rotation_euler = (0, 0, math.radians(20))
    esc = mat('sala_parede_esc', '#39405a', 0.9)
    for tam, pos in (((0.3, 12, 11), (-14.5, 0, 5.5)), ((6, 0.3, 11), (-11.4, 4.6, 5.5)), ((6, 0.3, 11), (-11.4, -4.6, 5.5)), ((7, 12, 0.3), (-11.4, 0, -0.1)), ((7, 12, 0.3), (-11.4, 0, 9.4))):
        caixa('dentro', tam, pos, esc, chanfro=0)
    acabou = M.acabamento
    luz('sol_c', 'SUN', (0, 60, 20), (0, 0, 0), 0.03, {'dentro': (4.0, (1.0, 0.72, 0.45))}).rotation_euler = V((-0.25, -1.0, -0.32)).to_track_quat('-Z', 'Y').to_euler()
    luz('rebate_c', 'AREA', (0, -2, 0.25), (0, -2, 9), 13.0, {'dentro': (1500, (1.0, 0.90, 0.80))}, sombra=False, nevoa=0.0)
    for nome, fundo, des, x, y, z, g in (('cartaz1', '#2c6ed5', acabou._cesta, 7.9, -3.2, 5.8, 0.03), ('cartaz2', '#26305f', acabou._foguete, 7.9, 3.2, 5.6, -0.04), ('cartaz3', '#f3dc8a', acabou._planta, -7.92, 4.2, 5.2, 0.03)):
        caixa(nome, (0.05, 1.5, 2.0), (x, y, z), {'xpos' if x < 0 else 'xneg': acabou._cartaz(nome, fundo, des), 'frente': mat(nome + '_b', '#f5f2e8', 0.8)}, (g, 0, 0), chanfro=0)


# ---------------------------------------------------------------- objetos de mão

def caderno(J):
    """O caderno do Kromo, preso ao peito (abraçado)."""
    t = J['tronco']
    c = t.matrix_world.translation
    caixa('caderno', (1.15, 0.22, 1.45), (c.x, c.y - 0.75, c.z + 0.15), mat('plast_caderno', '#d8342c', 0.5), (0, 0.10, 0), t, chanfro=0.04)
    caixa('caderno_folhas', (1.06, 0.15, 1.36), (c.x + 0.05, c.y - 0.75, c.z + 0.15), mat('caixa_folhas', '#fbf8ee', 0.8), (0, 0.10, 0), t, chanfro=0.01)
    for k in range(6):
        forma('espiral', 'anel', (c.x - 0.56, c.y - 0.75, c.z - 0.4 + 0.22 * k), mat('metal_espiral', '#c9ccd2', 0.3, metal=1.0), giro=(0, 0, 0), pai=t, major_radius=0.09, minor_radius=0.02, major_segments=16, minor_segments=8)


def balao_na_boca(J, cor, nome):
    """O balão que a pessoa está enchendo: cresce a cada sopro."""
    p = J['pescoco']
    c = J['cabeca'].matrix_world.translation
    o = forma(nome, 'esfera', (c.x, c.y - 1.30, c.z - 0.42), mat('balao_' + nome, cor, 0.2), pai=p, radius=0.8, segments=32, ring_count=18)
    OBJ[nome] = o
    return o


QUEM = {
    'kromo': lambda nome: B.kromo(nome=nome),
    'ana': lambda nome: menina_ana(nome),
    'gervasio': lambda nome: B.gervasio(nome=nome),
    'professora': lambda nome: B.professora(nome=nome),
}


def menina_ana(nome):
    return M.menina.ana(nome=nome)


LUGARES = {'rua': rua, 'quarto': quarto, 'sala_prof': sala_prof, 'corredor': corredor, 'quem': QUEM}
