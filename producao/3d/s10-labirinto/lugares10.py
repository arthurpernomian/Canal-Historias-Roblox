"""Os lugares do S10: a sala de aula (com o tempo parado), o quarto branco com o tapete, a tela e a porta, e o labirinto de pedra lá fora."""
import math
import random

import bpy
from mathutils import Vector

import gente10 as G10
import motor as M
from lugares import OBJ, nuvem
from motor import B, caixa, forma, luz, mat, prende, texturas

V, r6 = Vector, M.r6
GRUPOS = {}
texturas.REGRAS = (('pedra', lambda m: texturas._pintada(m, 5.2, 2.6)), ('laje', texturas._concreto), ('painel_b', lambda m: texturas._pintada(m, 6.0, 3.0)), *texturas.REGRAS)
M.CEUS.update({'aula': M.CEUS['dentro'], 'parado': ((0.46, 0.63, 0.95), (0.46, 0.63, 0.95), 0.45, 0.003), 'breu': ((0.01, 0.01, 0.02), (0.01, 0.01, 0.02), 0.05, 0.0),
               'branco': ((0.90, 0.94, 1.0), (0.90, 0.94, 1.0), 0.62, 0.0), 'vermelho': ((0.55, 0.04, 0.05), (0.40, 0.02, 0.05), 0.22, 0.004),
               'labirinto': ((0.86, 0.90, 0.96), (0.22, 0.48, 0.92), 1.15, 0.0)})


def brilha(m, climas):
    M.EMIS.append((m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], climas))
    return m


def grupo(nome, fz):
    antes = set(bpy.data.objects)
    r = fz()
    GRUPOS.setdefault(nome, []).extend(o for o in bpy.data.objects if o not in antes and o.type in ('MESH', 'LIGHT'))
    return r


def ponteiro(nome, pos, comp, larg, m):
    """Ponteiro do relógio, que gira em volta de pos (o relógio fica de frente para +Y)."""
    e = r6.vazio(nome, pos)
    caixa(nome + '_c', (larg, 0.05, comp), V(pos) + V((0, 0, comp * 0.42)), m, pai=e, chanfro=0.01)
    return e


# ---------------------------------------------------------------- a sala de aula

LOUSA, PORTA_Y = -13.0, -7.6


def sala_t(cena):
    """Os alunos olham para -Y, onde fica a lousa. A porta é na parede da direita (+X), na frente; as janelas, na esquerda."""
    am, md, pe = mat('sala_parede_s', '#ffd257', 0.8), mat('movel_carteira', '#e0a05a', 0.5), mat('plast_pe', '#6b7384', 0.5)
    piso = M.cs.textura_checker('piso_sa', '#f3f0fb', '#a9bdec', 18)
    caixa('chao', (24, 28, 0.3), (0, 0.5, -0.15), {'frente': piso, 'cima': piso}, chanfro=0)
    caixa('teto_sa', (24, 28, 0.3), (0, 0.5, 11.2), mat('teto_sa', '#f6e6d2', 0.9), chanfro=0)
    caixa('par_f', (24, 0.4, 11.4), (0, 12.4, 5.6), am, chanfro=0)
    caixa('par_l', (24, 0.4, 11.4), (0, LOUSA - 0.2, 5.6), am, chanfro=0)
    caixa('par_j', (0.4, 28, 11.4), (-12, 0.5, 5.6), am, chanfro=0)
    caixa('par_p1', (0.4, 17.6, 11.4), (12, 3.7, 5.6), am, chanfro=0)                          # dos dois lados e em cima da porta
    caixa('par_p2', (0.4, 3.2, 11.4), (12, -11.7, 5.6), am, chanfro=0)
    caixa('par_p3', (0.4, 5.2, 3.4), (12, PORTA_Y, 9.6), am, chanfro=0)
    for s in (-1, 1):
        caixa('batente', (0.7, 0.3, 8.0), (12, PORTA_Y + s * 2.65, 4.0), md)
    caixa('batente', (0.7, 5.6, 0.3), (12, PORTA_Y, 8.0), md)
    e = r6.vazio('porta_s', (11.8, PORTA_Y - 2.5, 0))
    caixa('porta_s_c', (0.24, 4.9, 7.7), (11.8, PORTA_Y, 3.9), mat('porta_azul_s', '#2f7de1', 0.45), pai=e)
    forma('macaneta', 'esfera', (11.5, PORTA_Y + 2.0, 3.7), mat('metal_mac', '#d9dce2', 0.25, metal=1.0), pai=e, radius=0.2)
    OBJ['porta_s'] = e
    caixa('corr_c', (14, 14, 0.3), (19, PORTA_Y, -0.15), mat('laje_corr', '#9aa6c4', 0.8), chanfro=0)
    caixa('corr_f', (0.3, 14, 12), (25, PORTA_Y, 6), mat('corr_luz', '#cfe6ff', 0.8, emissao=1.1, relevo=False), chanfro=0)
    caixa('lousa', (13, 0.2, 5.0), (0, LOUSA + 0.05, 5.9), mat('lousa_m', '#1f6b45', 0.75))
    for dx, dz, tx, tz in ((0, 2.6, 13.6, 0.3), (0, -2.6, 13.6, 0.3), (6.65, 0, 0.3, 5.2), (-6.65, 0, 0.3, 5.2)):
        caixa('lousa_mo', (tx, 0.4, tz), (dx, LOUSA + 0.12, 5.9 + dz), md)
    caixa('lousa_cal', (6, 0.5, 0.12), (0, LOUSA + 0.4, 3.35), md)
    riscos_da_lousa()
    relogio_de_parede()
    for y in (-7, 0.5, 8):
        janela_s(-11.75, y)
        caixa('painel', (7, 1.6, 0.12), (0, y, 11.0), mat('painel_sa', '#fff3d8', 0.5, emissao=5.0), chanfro=0.02)
    brilha(mat('painel_sa', '#fff3d8'), {'aula': 5.0, 'parado': 1.6})
    brilha(mat('vidro_ceu', '#9fdcff'), {'aula': 1.6, 'parado': 0.9})
    for k, (x, c) in enumerate(((-8.2, '#ff7aa8'), (-5.0, '#4fb0ff'), (5.4, '#ffd23a'), (8.6, '#7ad13a'))):   # desenhos no mural do fundo
        caixa('folha_m', (2.3, 0.06, 2.8), (x, 12.15, 6.6 + 0.3 * (k % 2)), mat('caixa_m' + c, c, 0.85), (0, 0.06 * (-1) ** k, 0), chanfro=0.02)
        forma('folha_d', 'esfera', (x, 12.1, 6.7 + 0.3 * (k % 2)), mat('liso_md', '#fff8ee', 0.8), (1, 0.06, 1), radius=0.72, segments=28, ring_count=14)
    caixa('estante', (6.4, 1.2, 4.6), (0, 11.5, 2.3), md)
    for k in range(14):
        caixa('livro', (0.32, 0.8, 1.25 + 0.2 * (k % 3)), (-2.7 + 0.41 * k, 10.75, 5.25), mat(f'plast_livro{k % 5}', ('#e8433a', '#2f7de1', '#ffd23a', '#8a4fc8', '#ff8a1e')[k % 5], 0.5))
    az = mat('plast_azul', '#4f8fe8', 0.45)
    for y in (-2.0, 4.6):
        for x in (-5.7, -1.9, 1.9, 5.7):
            caixa('carteira', (3.2, 2.0, 0.28), (x, y - 1.75, 2.75), md)
            q = (x > 0) + (y > 0)
            caixa('caderno_c', (1.1, 0.8, 0.10), (x + 0.4, y - 1.8, 2.94), mat(f'plast_cad{q}', ('#e8433a', '#2f7de1', '#ffd23a')[q], 0.5), (0, 0, 0.15))
            for dx in (-1.35, 1.35):
                caixa('carteira_pe', (0.22, 1.6, 2.6), (x + dx, y - 1.75, 1.3), pe)
            caixa('cadeira', (2.2, 1.4, 0.25), (x, y + 0.25, 1.45), az, chanfro=0.1)
            caixa('cadeira_e', (2.2, 0.25, 2.0), (x, y + 1.0, 2.8), az, chanfro=0.1)
    m, m2 = mat('lona_moc', '#f0702a', 0.7), mat('lona_moc2', '#2f62c8', 0.7)           # a mochila do Juca, no caminho
    caixa('moc', (1.7, 1.2, 1.5), (-3.8, -6.4, 0.75), m, 0.4, chanfro=0.3)
    caixa('moc_b', (1.2, 0.5, 0.8), (-3.55, -7.05, 0.6), m2, 0.4, chanfro=0.18)
    forma('moc_a', 'anel', (-3.8, -6.4, 1.55), m2, giro=(math.pi / 2, 0, 0.4), major_radius=0.3, minor_radius=0.07)
    e = r6.vazio('giz', (0, 0, 0))
    forma('giz_c', 'cilindro', (0, 0, 0), mat('giz_am', '#ffd83a', 0.9), giro=(0, math.pi / 2, 0), pai=e, vertices=24, radius=0.13, depth=0.85)
    OBJ['giz'] = e
    r = random.Random(9)
    OBJ['po'] = [forma('giz_po', 'esfera', (0, 0, -40), mat('giz_am', '#ffd83a', 0.9), radius=r.uniform(0.012, 0.034), segments=8, ring_count=6) for _ in range(26)]
    OBJ['mosca'] = mosca()
    e = r6.vazio('saco', (0, 0, 0))
    saco(e)
    OBJ['saco'] = e
    forma('bolinha', 'esfera', (-3.4, 0.8, 6.4), mat('caixa_bola', '#fbf8ee', 0.9), (1, 0.9, 1.1), radius=0.28, segments=9, ring_count=6)      # parada no ar
    aviao()
    luz('janela_l', 'AREA', (-10.8, -1, 7.0), (0, -3, 2), 9.0, {'aula': (4200, (1.0, 0.90, 0.70)), 'parado': (4200, (0.55, 0.75, 1.0))})
    luz('teto_l', 'AREA', (0, -1, 10.7), (0, -1, 0), 9.0, {'aula': (3400, (1.0, 0.92, 0.80)), 'parado': (2000, (0.74, 0.85, 1.0))})
    luz('rebate_l', 'AREA', (0, -2, 0.3), (0, -2, 9), 14.0, {'aula': (1300, (1.0, 0.92, 0.82)), 'parado': (950, (0.66, 0.80, 1.0))}, sombra=False, nevoa=0.0)
    luz('corredor_l', 'SPOT', (22, PORTA_Y, 7.5), (6, PORTA_Y, 1), 50, {'parado': (9000, (0.80, 0.92, 1.0))})


def riscos_da_lousa():
    """Contas e um triângulo de giz: só riscos, sem letras. Cada risco = (x, z, tamanho, inclinação)."""
    gz = mat('giz_risco', '#f3ecc8', 0.95)
    riscos = []
    for x, z, t in ((-5.6, 7.4, 'x'), (-4.4, 7.4, 'o'), (-5.0, 7.4, '+'), (-3.6, 7.4, '='), (-2.7, 7.4, '1'), (-5.6, 6.2, 'o'), (-4.9, 6.2, '-'), (-4.2, 6.2, 'x'), (-3.4, 6.2, '='), (-2.6, 6.2, 'o')):
        if t == 'o':
            forma('risco', 'anel', (x, LOUSA + 0.17, z), gz, (0.8, 1.1, 0.3), giro=(math.pi / 2, 0, 0), major_radius=0.24, minor_radius=0.03, major_segments=28, minor_segments=6)
        riscos += {'x': [(x, z, 0.55, 0.7), (x, z, 0.55, -0.7)], '+': [(x, z, 0.45, 0), (x, z, 0.45, 1.57)], '-': [(x, z, 0.4, 1.57)], '=': [(x, z + 0.1, 0.45, 1.57), (x, z - 0.1, 0.45, 1.57)], '1': [(x, z, 0.6, 0)]}.get(t, [])
    riscos += [(3.0, 6.6, 2.4, 0.5), (4.15, 6.6, 2.4, -0.5), (3.57, 5.55, 2.4, 1.57)]
    for x, z, c, a in riscos:
        caixa('risco', (0.06, 0.02, c), (x, LOUSA + 0.17, z), gz, (0, a, 0), chanfro=0)


def relogio_de_parede():
    R = V((-9.0, LOUSA + 0.2, 8.0))
    forma('rel_aro', 'cilindro', R, mat('plast_rel_aro', '#e8433a', 0.35), giro=(math.pi / 2, 0, 0), vertices=64, radius=1.15, depth=0.3)
    forma('rel_f', 'cilindro', R + V((0, 0.12, 0)), mat('liso_rel', '#fbfaf6', 0.6), giro=(math.pi / 2, 0, 0), vertices=64, radius=0.98, depth=0.14)
    pr = mat('plast_preto', '#17181c', 0.5)
    for k in range(12):
        a = math.pi * k / 6
        caixa('rel_t', (0.06, 0.04, 0.22 if k % 3 == 0 else 0.12), R + V((0.82 * math.sin(a), 0.21, 0.82 * math.cos(a))), pr, (0, a, 0), chanfro=0)
    ponteiro('p_hora', R + V((0, 0.23, 0)), 0.48, 0.10, pr).rotation_euler = (0, -2.0, 0)
    ponteiro('p_min', R + V((0, 0.26, 0)), 0.72, 0.07, pr).rotation_euler = (0, -0.9, 0)
    OBJ['p_seg'] = ponteiro('p_seg', R + V((0, 0.29, 0)), 0.80, 0.035, mat('plast_seg', '#e8433a', 0.4))
    OBJ['rel_c'] = tuple(R)


def janela_s(x, y):
    caixa('jan_v', (0.08, 4.8, 3.8), (x + 0.06, y, 6.6), mat('vidro_ceu', '#9fdcff', 0.3, emissao=1.5), chanfro=0)
    b = mat('plast_jan', '#fbfbf7', 0.5)
    for dy, dz, ty, tz in ((0, 2, 5.3, 0.3), (0, -2, 5.3, 0.3), (2.5, 0, 0.3, 4.2), (-2.5, 0, 0.3, 4.2), (0, 0, 0.16, 3.9)):
        caixa('jan_m', (0.4, ty, tz), (x + 0.15, y + dy, 6.6 + dz), b)


def mosca():
    e = r6.vazio('mosca', (0, 0, 0))
    p, o, a = mat('plast_mosca', '#2c3140', 0.3), mat('plast_olho_m', '#e8433a', 0.15), mat('vidro_asa', '#dff4ff', 0.1, emissao=0.3)
    forma('mosca_c', 'esfera', (0, 0, 0), p, (0.85, 1.3, 0.85), pai=e, radius=0.30)
    forma('mosca_h', 'esfera', (0, -0.42, 0.05), p, pai=e, radius=0.21)
    for s in (-1, 1):
        forma('mosca_o', 'esfera', (s * 0.14, -0.55, 0.12), o, pai=e, radius=0.14)
        forma('mosca_a', 'esfera', (s * 0.42, 0.18, 0.28), a, (1.4, 0.75, 0.10), giro=(0.2, -s * 0.45, s * 0.5), pai=e, radius=0.34)
        for k in range(3):
            forma('mosca_p', 'cilindro', (s * 0.22, -0.2 + 0.2 * k, -0.30), p, giro=(0, s * 0.5, 0), pai=e, vertices=8, radius=0.022, depth=0.34)
    return e


def malha(nome, vs, fs, m, liso=True):
    me = bpy.data.meshes.new(nome)
    me.from_pydata(vs, [], fs)
    me.materials.append(m)
    if liso:
        me.polygons.foreach_set('use_smooth', [True] * len(fs))
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def aviao():
    o = malha('aviao', [(0, -1, 0), (0.62, 0.7, 0.12), (0.07, 0.7, 0.05), (0, 0.7, -0.35), (-0.07, 0.7, 0.05), (-0.62, 0.7, 0.12)], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5)], mat('caixa_bola', '#fbf8ee', 0.9), False)
    o.modifiers.new('s', 'SOLIDIFY').thickness = 0.03
    o.location, o.rotation_euler, o.scale = (3.9, 0.6, 6.5), (0.15, 0.2, 0.7), (0.9,) * 3


# ---------------------------------------------------------------- o quarto branco

PY, PL, PH = 9.0, 5.6, 7.8                                            # a parede da porta; a largura e a altura da porta
TELA = V((-8.75, 0.5, 6.0))
BREU = V((300, 0, 0))


def labirinto_img(n=13, px=44):
    """Um labirinto de verdade, sorteado sempre igual. Devolve a imagem do tapete velho."""
    r = random.Random(60)
    visto, livre, pilha = {(0, 0)}, set(), [(0, 0)]
    while pilha:
        x, y = pilha[-1]
        ops = [(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + a < n and 0 <= y + b < n and (x + a, y + b) not in visto]
        if not ops:
            pilha.pop()
            continue
        q = r.choice(ops)
        visto.add(q)
        livre |= {((x, y), q), (q, (x, y))}
        pilha.append(q)
    m, T = 96, n * px + 192
    im = B.Image.new('RGB', (T, T), (126, 44, 48))
    d = B.ImageDraw.Draw(im)
    for o, c, w in ((18, (226, 178, 92), 10), (34, (40, 52, 92), 22), (62, (226, 178, 92), 6)):
        d.rectangle((o, o, T - o, T - o), outline=c, width=w)
    fundo, L = (232, 214, 172), (72, 46, 52)
    d.rectangle((m - 12, m - 12, T - m + 12, T - m + 12), fill=fundo)
    for x in range(n):
        for y in range(n):
            a, b = m + x * px, m + y * px
            if x + 1 < n and ((x, y), (x + 1, y)) not in livre:
                d.line((a + px, b - 4, a + px, b + px + 4), fill=L, width=9)
            if y + 1 < n and ((x, y), (x, y + 1)) not in livre:
                d.line((a - 4, b + px, a + px + 4, b + px), fill=L, width=9)
    d.rectangle((m - 4, m - 4, T - m + 4, T - m + 4), outline=L, width=10)
    c = m + (n // 2) * px                                               # a entrada e a saída
    d.rectangle((c + 5, m - 10, c + px - 5, m + 7), fill=fundo)
    d.rectangle((c + 5, T - m - 7, c + px - 5, T - m + 10), fill=fundo)
    for i in r.sample(range(T * T), 9000):                              # gasto do tempo
        x, y = i % T, i // T
        d.rectangle((x, y, x + 2, y + 2), fill=tuple(int(v * 0.86) for v in im.getpixel((x, y))))
    return im


def fosco(m):
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Coat Weight'].default_value = b.inputs['Specular IOR Level'].default_value = 0.0
    return m


def tela_sombra():
    """A sombra sem rosto: o contorno de capuz e ombros, recortado na frente da tela acesa. O vazio fica na borda de baixo da tela."""
    c = TELA + V((0.18, 0, -2.42))
    e = r6.vazio('sombra', tuple(c))
    p = [(3.05, 0), (3.0, 0.75), (2.5, 1.35), (1.6, 1.62), (0.98, 1.85), (1.12, 2.35), (1.16, 2.95), (1.02, 3.5), (0.70, 3.95), (0.25, 4.22), (0, 4.26)]
    p = [(-x, z) for x, z in p] + [(x, z) for x, z in p[-2::-1]]
    for _ in range(3):                                                   # arredonda o contorno
        q = [p[0]]
        for (a, b), (c_, d) in zip(p, p[1:]):
            q += [(a * 0.75 + c_ * 0.25, b * 0.75 + d * 0.25), (a * 0.25 + c_ * 0.75, b * 0.25 + d * 0.75)]
        p = q + [p[-1]]
    n = len(p)
    o = malha('sombra_m', [(x, y, z) for x in (0.0, 0.05) for y, z in p], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], fosco(mat('liso_sombra_t', '#05060a', 1.0)), False)
    o.parent = e
    return e


def branco(cena):
    b, rod, bat = mat('painel_b1', '#f4f6fa', 0.75), mat('liso_rod', '#aeb7c6', 0.6), mat('metal_bat', '#6b7484', 0.45, metal=0.5)
    caixa('chao', (18, 18.4, 0.3), (0, 0, -0.15), mat('laje_b', '#d9dee8', 0.6), chanfro=0)
    caixa('teto_b', (18.6, 18.6, 0.3), (0, 0, 11.15), mat('liso_teto_b', '#e6eaf1', 0.8), chanfro=0)
    meia = (18.4 - PL) / 2
    for s in (-1, 1):
        caixa('par_b', (0.4, 18.4, 11.2), (s * 9.2, 0, 5.5), b, chanfro=0)
        caixa('par_b2', (meia, 0.5, 11.2), (s * (PL + meia) / 2, PY + 0.2, 5.5), b, chanfro=0)
        caixa('rodape', (0.12, 18, 0.4), (s * 8.95, 0, 0.2), rod, chanfro=0.02)
        caixa('rodape', (meia, 0.12, 0.4), (s * (PL + meia) / 2, 8.9, 0.2), rod, chanfro=0.02)
    caixa('par_b3', (PL, 0.5, 11.2 - PH), (0, PY + 0.2, (PH + 11.2) / 2), b, chanfro=0)
    grupo('parede_f', lambda: caixa('par_fr', (18.4, 0.4, 11.2), (0, -9.2, 5.5), b, chanfro=0))
    ft = brilha(mat('led_branco', '#ffffff', 0.4, emissao=6.0, relevo=False), {'branco': 5.0})
    fv = brilha(mat('led_verm', '#ff1a1a', 0.4, emissao=6.0, relevo=False), {'vermelho': 9.0, 'labirinto': 7.0})
    for s in (-1, 1):                                                   # luz em linha perto do teto; a vermelha acende embaixo da branca
        for z, m in ((10.75, ft), (10.35, fv)):
            caixa('led', (0.2, 18, 0.16), (s * 8.85, 0, z), m, chanfro=0)
            caixa('led', (meia, 0.2, 0.16), (s * (PL + meia) / 2, 8.8, z), m, chanfro=0)
    e = r6.vazio('porta_b', (-PL / 2 + 0.1, PY + 0.1, 0))             # a porta, sem maçaneta
    caixa('porta_b_c', (PL - 0.2, 0.45, PH - 0.5), (0, PY + 0.1, PH / 2 + 0.2), mat('metal_porta_b', '#9aa4b4', 0.45, metal=0.4), pai=e, chanfro=0.06)
    for z in (2.3, 5.8):
        caixa('porta_b_q', (PL - 1.5, 0.10, 2.7), (0, PY - 0.16, z), mat('metal_porta_b2', '#b9c2d0', 0.4, metal=0.4), pai=e, chanfro=0.08)
    for s in (-1, 1):
        for z in (0.8, 4.05, 7.35):
            forma('porta_b_r', 'esfera', (s * 2.35, PY - 0.14, z), mat('metal_rebite', '#6b7484', 0.35, metal=1.0), (1, 0.6, 1), pai=e, radius=0.14, segments=18, ring_count=10)
        caixa('bat_b', (0.4, 0.8, PH + 0.2), (s * (PL / 2 + 0.1), PY + 0.05, PH / 2), bat)
    OBJ['porta_b'] = e
    caixa('bat_b', (PL + 0.6, 0.8, 0.4), (0, PY + 0.05, PH + 0.1), bat)
    grupo('fresta', lambda: caixa('fresta_l', (PL - 0.4, 0.05, 0.42), (0, PY + 2.2, 0.21), mat('fresta', '#ffe9b0', 0.5, emissao=7.0, relevo=False), chanfro=0))
    OBJ['bicho'] = r6.vazio('bicho', (0, 0, 0))
    for dx, w in ((-1.5, 0.9), (0.2, 1.2), (1.9, 0.8)):                  # as patas enormes que passam na frente da luz
        forma('bicho_p', 'esfera', (dx, 0, 0.30), mat('liso_sombra_t', '#05060a', 1.0), (w, 0.5, 0.9), pai=OBJ['bicho'], radius=0.62, segments=24, ring_count=12)
    tapete()
    tela_e_som()
    e = r6.vazio('saco', (0, 0, 0))
    saco(e)
    OBJ['saco'] = e
    OBJ['coracao'] = coracao()
    e = r6.vazio('lapis_cai', (0, 0, 0))
    lapis(e)
    OBJ['lapis_cai'] = e
    caixa('chao_breu', (60, 60, 0.2), BREU + V((0, 0, -0.1)), mat('laje_breu', '#20222c', 0.9), chanfro=0)      # o breu: um chão escuro e uma luz só
    OBJ['luz_breu'] = luz('breu_l', 'SPOT', BREU + V((0.6, -1.5, 13)), BREU + V((0, 0, 1)), 34, {'breu': (5200, (0.75, 0.85, 1.0))})
    grupo('lab', labirinto)
    luz('teto_b1', 'AREA', (0, -1, 10.6), (0, -1, 0), 11.0, {'branco': (3000, (1.0, 0.99, 0.97)), 'vermelho': (60, (1.0, 0.2, 0.2))})
    luz('frente_b', 'AREA', (0, -12, 6), (0, 4, 3), 10.0, {'branco': (1100, (0.96, 0.98, 1.0)), 'vermelho': (260, (0.8, 0.40, 0.6)), 'labirinto': (420, (0.75, 0.40, 0.55))}, sombra=False)
    luz('alarme_b', 'AREA', (6, 2, 10.0), (0, 0, 1), 5.0, {'vermelho': (1500, (1.0, 0.05, 0.04)), 'labirinto': (2600, (1.0, 0.05, 0.04))})
    luz('alarme_b2', 'AREA', (-6, -5, 9.0), (1, 2, 2), 5.0, {'vermelho': (700, (1.0, 0.08, 0.10))}, sombra=False)


def tapete():
    """O tapete velho com o labirinto, e o 4 de giz amarelo no canto."""
    caixa('tapete', (9.2, 9.2, 0.12), (0, -1.4, 0.07), {'frente': mat('lona_tap', '#7e2c30', 0.9), 'cima': B.estilo.mat_imagem('tapete_img', labirinto_img(), 0.95)}, chanfro=0.02)
    for s in (-1, 1):
        for k in range(38):
            caixa('franja', (0.10, 0.42, 0.05), (-4.5 + 0.243 * k, -1.4 + s * 4.78, 0.05), mat('lona_fr', '#e2b25c', 0.9), chanfro=0)
    gm = mat('giz_am', '#ffd83a', 0.95, emissao=0.25)
    r = random.Random(2)
    Q = V((3.15, -4.55, 0.145))
    vs, fs = [], []
    for (x0, y0), (x1, y1) in (((0.10, 0.75), (-0.55, -0.12)), ((-0.62, -0.14), (0.62, -0.10)), ((0.26, 0.50), (0.20, -0.80))):      # três riscos grossos e falhados
        for i in range(90):
            u, h = i / 89, r.uniform(0.02, 0.06)
            x, y, a, k = x0 + (x1 - x0) * u + r.uniform(-0.07, 0.07), y0 + (y1 - y0) * u + r.uniform(-0.07, 0.07), r.uniform(0, 3), len(vs)
            vs += [(x + h * 1.5 * math.cos(a + j * math.pi / 2), y + h * 1.5 * math.sin(a + j * math.pi / 2), 0.001 * (i % 7)) for j in range(4)]
            fs.append((k, k + 1, k + 2, k + 3))
    o = malha('quatro', vs, fs, gm, False)
    o.location = Q
    OBJ['q'] = tuple(Q)


def tela_e_som():
    """A tela na parede da esquerda e o alto-falante no teto."""
    caixa('tela_m', (0.3, 8.6, 5.6), TELA + V((-0.12, 0, 0)), mat('plast_preto', '#17181c', 0.4), chanfro=0.1)
    caixa('tela_off', (0.04, 7.9, 4.9), TELA + V((0.05, 0, 0)), mat('liso_off', '#14161d', 0.5), chanfro=0)

    for dy, dz, ty, tz in ((0, 2.62, 8.5, 0.34), (0, -2.62, 8.5, 0.34), (4.1, 0, 0.34, 5.5), (-4.1, 0, 0.34, 5.5)):      # a moldura, na frente da imagem
        caixa('tela_b', (0.5, ty, tz), TELA + V((0.12, dy, dz)), mat('plast_preto', '#17181c', 0.4), chanfro=0.08)

    def acesa():
        caixa('tela_on', (0.04, 7.9, 4.9), TELA + V((0.09, 0, 0)), mat('tela_luz', '#8fe6ff', 0.4, emissao=2.2, relevo=False), chanfro=0)
        OBJ['linhas'] = [caixa('tela_linha', (0.02, 7.9, 0.07), TELA + V((0.13, 0, -2.3 + 0.35 * k)), mat('tela_risco', '#3fb0e0', 0.4, emissao=1.2, relevo=False), chanfro=0) for k in range(14)]
        luz('tela_l', 'AREA', TELA + V((0.5, 0, 0)), TELA + V((8, 0, -3)), 5.0, {'vermelho': (900, (0.45, 0.85, 1.0))})
    grupo('tela', acesa)
    OBJ['sombra'] = grupo('tela', tela_sombra)
    A = V((3.6, -0.5, 11.0))
    aro, reb = mat('metal_aro', '#2a2c33', 0.3, metal=1.0), mat('metal_rebite', '#6b7484', 0.35, metal=1.0)
    forma('af_aro', 'cilindro', A, mat('plast_preto', '#17181c', 0.4), vertices=48, radius=1.35, depth=0.35)
    OBJ['cone_af'] = forma('af_cone', 'cilindro', A + V((0, 0, -0.16)), mat('plast_turbo2', '#7b8494', 0.4), vertices=48, radius=1.12, depth=0.12)
    forma('af_g', 'esfera', A + V((0, 0, -0.24)), reb, (1, 1, 0.7), radius=0.36)
    for k in range(3):
        forma('af_anel', 'anel', A + V((0, 0, -0.24)), aro, major_radius=0.52 + 0.28 * k, minor_radius=0.035)
    caixa('af_alarme', (0.7, 0.7, 0.4), A + V((2.2, 0, -0.05)), brilha(mat('luz_alarme', '#ff2a1a', 0.3, emissao=1.0, relevo=False), {'vermelho': 10.0, 'branco': 0.4, 'labirinto': 6.0}), chanfro=0.15)


# ---------------------------------------------------------------- objetos soltos

def saco(e):
    """Saco de pano claro, folgado, com barra."""
    n, K = 48, 22
    vs, fs = [], []
    base = 1.02 - 0.10 * math.sin(2.16)
    for k in range(K + 1):
        u = k / K
        for i in range(n):
            a = 2 * math.pi * i / n
            q = 1.02 - 0.10 * math.sin(u * 3.0) if u < 0.72 else base * math.sqrt(max(0.0, 1 - ((u - 0.72) / 0.28) ** 2)) + 0.001
            q *= 1 + 0.045 * math.sin(a * 7 + u * 4) * (1 - 0.6 * u) + 0.03 * math.sin(a * 3 - u * 6)
            vs.append((q * math.cos(a), q * 0.96 * math.sin(a), -1.05 + 2.0 * u + 0.03 * math.sin(a * 5)))
    for k in range(K):
        for i in range(n):
            j = (i + 1) % n
            fs.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
    o = malha('saco_m', vs, fs, mat('lona_saco', '#cdb88e', 0.95))
    o.modifiers.new('s', 'SOLIDIFY').thickness = 0.06
    o.parent = e
    forma('saco_b', 'anel', (0, 0, -1.02), mat('lona_saco2', '#a98f62', 0.95), (1, 0.96, 1.4), pai=e, major_radius=1.02, minor_radius=0.065, major_segments=48, minor_segments=10)


def coracao():
    cu = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        cu.append((0.030 * 16 * math.sin(a) ** 3, 0.030 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
    n = len(cu)
    vs = [(x * e, y, z * e) for e, y in ((0.80, -0.26), (1.0, -0.12), (1.0, 0.12), (0.80, 0.26)) for x, z in cu]
    fs = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(3) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(3 * n, 4 * n))]
    return malha('coracao', vs, fs, mat('plast_cora', '#ff2f55', 0.18, emissao=0.35))


def lapis(e):
    """No eixo Y, com a ponta para -Y."""
    gi = (math.pi / 2, 0, 0)
    forma('lap_c', 'cilindro', (0, 0, 0), mat('plast_lapis', '#ffb62e', 0.4), giro=gi, pai=e, vertices=12, radius=0.085, depth=1.1)
    forma('lap_p', 'cone', (0, -0.66, 0), mat('liso_lapis_m', '#f0d2a4', 0.8), giro=gi, pai=e, vertices=12, radius1=0.085, radius2=0.015, depth=0.24)
    forma('lap_b', 'cilindro', (0, 0.62, 0), mat('plast_borracha', '#ff7aa8', 0.6), giro=gi, pai=e, vertices=12, radius=0.09, depth=0.18)


# ---------------------------------------------------------------- o labirinto

def labirinto():
    """Do outro lado da porta: paredes de pedra enormes, com entradas para os lados e nuvens passando no meio."""
    p, p2 = mat('pedra_l', '#8d8f86', 0.95), mat('pedra_l2', '#777a74', 0.95)
    caixa('chao_l', (70, 170, 0.3), (0, PY + 85.5, -0.2), mat('laje_l', '#a39f90', 0.95), chanfro=0)
    for s in (-1, 1):
        for y0, y1 in ((9.6, 26), (34, 62), (70, 118)):                # o corredor da frente, com passagens para os lados
            caixa('par_lab', (6, y1 - y0, 78), (s * 11.6, (y0 + y1) / 2, 39), p if y0 < 60 else p2, chanfro=0.25)
        caixa('par_lab2', (3, 120, 74), (s * 30, PY + 60, 37), p2, chanfro=0.25)
    caixa('par_fim', (40, 5, 34), (3, 128, 17), p2, chanfro=0.25)
    caixa('fachada', (18, 0.6, 66), (0, PY + 0.95, PH + 0.4 + 33), p, chanfro=0)
    for s in (-1, 1):
        caixa('fachada', (6.2, 0.6, PH + 0.6), (s * (PL / 2 + 0.35 + 3.1), PY + 0.95, PH / 2), p, chanfro=0)
    r = random.Random(12)
    for _ in range(46):                                                 # plantas caindo pelas pedras
        s, y, z = r.choice((-1, 1)), r.uniform(11, 60), r.uniform(5, 40)
        if 24 < y < 36:
            continue
        for i in range(r.randint(3, 6)):
            forma('hera', 'esfera', (s * 8.5, y + r.uniform(-0.6, 0.6), z - 0.85 * i), mat(f'folha{i % 3}', ('#59b82e', '#7ad13a', '#3f9a2a')[i % 3], 0.85), (0.35, 1, 1), radius=0.75 - 0.08 * i, segments=12, ring_count=8)
    for _ in range(26):
        caixa('pedrinha', tuple(r.uniform(0.2, 0.7) for _ in range(3)), (r.choice((-1, 1)) * r.uniform(5.2, 8), r.uniform(11, 60), 0.12), p2, (r.uniform(0, 1), 0, r.uniform(0, 3)), chanfro=0.05)
    OBJ['nuvens_l'] = []
    for k, (x, y, z, e) in enumerate(((-3, 36, 27, 1.3), (4, 50, 34, 1.7), (-3, 70, 31, 2.1), (3, 88, 42, 2.6), (-4, 60, 46, 2.0), (3, 34, 41, 1.4))):
        antes = set(bpy.data.objects)
        nuvem(0, 0, 0, e, k)
        v = r6.vazio(f'nuvem_l{k}', (0, 0, 0))
        for o in set(bpy.data.objects) - antes:
            if o is not v and not o.parent:
                prende(o, v)
        v.location, v['p'] = (x, y, z), (x, y, z)
        OBJ['nuvens_l'].append(v)
    OBJ['pedras_c'] = [caixa('pedra_cai', tuple(r.uniform(0.15, 0.42) for _ in range(3)), (0, 0, -60), p, chanfro=0.04) for _ in range(30)]
    luz('sol_l', 'SUN', (26, -20, 70), (-4, 44, 0), 0.03, {'labirinto': (5.5, (1.0, 0.90, 0.70))})
    luz('ceu_l', 'AREA', (0, 34, 24), (0, 22, 0), 14, {'labirinto': (5200, (0.72, 0.84, 1.0))}, sombra=False)
    luz('entra_l', 'AREA', (0, 15, 7), (0, 2, 1), 5.0, {'labirinto': (1300, (0.80, 0.90, 1.0))})


G10.Lg.LUGARES.update({'sala_t': sala_t, 'branco': branco})
