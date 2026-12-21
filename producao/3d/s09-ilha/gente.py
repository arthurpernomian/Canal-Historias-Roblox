"""Os personagens do Short S09 em 3D: Seu Bento, Tito, Seu Zeca, Dona Cida, Marcão, Juca, o prefeito, o cachorro de capa e as vidas do Kromo.
Descrições em roteiros/s09-ilha-dos-sonhos/historia.md. Os objetos de mão ficam em objetos.py."""
import hashlib
import math
import os
import random
import sys

import bpy
import numpy as np
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 's04-armario'))
import motor as M  # noqa: E402
import lugares as Lg  # noqa: E402
import lugares2 as L2  # noqa: E402
import estilos as E  # noqa: E402
from motor import B, caixa, forma, mat, prende, rv, texturas  # noqa: E402

V, L, menina = Vector, L2.L, M.menina
OBJ = Lg.OBJ
E.CORES.update({'loiro': ('#8a5a06', '#f2b81e', '#ffe27a'), 'castgris': ('#2c2019', '#6e5848', '#b5a596'), 'prata': ('#6f6a86', '#c9c5da', '#ffffff')})
texturas.REGRAS = (('massa', texturas._concreto), *texturas.REGRAS)

rv.POSES.update({
    'sono': rv._p(cima=10, baixo=44, dy=14, s_dentro=112, s_fora=78, s_curva=20, bw=60, btopo=12, bbase=26, bred=0.5, dentes=0, lingua=0.3, olheira=0.8),
    'bocejo': rv._p(cima=26, baixo=-30, s_dentro=176, s_fora=104, s_curva=26, bw=112, btopo=96, bbase=200, bred=0.4, lingua=1, dentes=0.6, lagrima=0.35),
    'ai': rv._p(cima=-60, baixo=60, cima_e=210, baixo_e=60, larg=120, iris=34, s_dentro=60, s_fora=170, s_sobe_e=70, bw=170, btopo=60, bbase=140, cerra=1, rubor=0.6, treme=0.7, suor=0.5),
    'choro_feliz': rv._p(cima=104, baixo=-62, larg=118, s_dentro=214, s_fora=130, s_curva=20, s_esp=34, bw=186, btopo=-34, bbase=190, lingua=1, lagrima=1, rubor=1, treme=0.4),
    'berreiro': rv._p(cima=96, baixo=-64, larg=118, s_dentro=232, s_fora=110, s_curva=8, s_esp=36, bw=176, btopo=84, bbase=205, bred=0.42, lingua=1, dbaixo=0.6, lagrima=1, rubor=0.8, treme=1),
    'emocionado': rv._p(cima=124, baixo=104, larg=130, red=0.6, iris=88, pup=0.52, dy=6, brilho=1, s_dentro=222, s_fora=136, s_curva=14, bw=88, btopo=34, bbase=34, bred=0.6, dentes=0.4, lagrima=0.8, rubor=0.7, treme=0.6),
    'perdido': rv._p(cima=44, baixo=48, iris=46, dx=-26, dy=-16, s_dentro=170, s_fora=96, s_curva=14, bw=58, btopo=14, bbase=10, bred=0.5, dentes=0, olheira=0.9),
    'severo': rv._p(cima=34, baixo=34, larg=102, cai=-20, iris=42, s_dentro=22, s_fora=132, s_curva=4, s_esp=52, bw=104, btopo=34, bbase=-30, ruga=1),
    'triste': rv._p(cima=58, baixo=54, iris=56, dy=16, s_dentro=176, s_fora=88, s_curva=10, s_esp=36, bw=88, btopo=34, bbase=-30, brilho=0.6),
    'cheio': rv._p(cima=128, baixo=112, larg=126, red=0.58, iris=40, s_dentro=176, s_fora=164, s_curva=26, bw=70, btopo=8, bbase=16, bred=0.5, rubor=1.2),
    'caido': rv._p(cima=172, baixo=160, larg=154, red=0.53, iris=40, pup=0.6, s_dentro=240, s_fora=228, s_curva=34, s_esp=28, bw=104, btopo=56, bbase=235, bred=0.4, lingua=1, rubor=0.4)})
M.MODELO['cida'] = ('castanho', ('suave', 'suave'))
for n_ in ('astro', 'parque', 'jogador', 'cantor', 'presidente', 'caokromo'):
    M.MODELO[n_] = ('azul', ('classico', 'classica'))


def _guardado(f):
    """Guarda em disco as faces de tecido já pintadas: montar um boneco levava uns 25 s."""
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'faces')
    os.makedirs(pasta, exist_ok=True)

    def g(w, h, faixas, forte, dobras=0, semente=1, desenho=None):
        d = desenho and (desenho.__code__.co_code, repr(desenho.__code__.co_consts).split(' at 0x')[0], repr([c.cell_contents for c in desenho.__closure__ or ()]))
        a = os.path.join(pasta, hashlib.md5(repr((w, h, faixas, forte, dobras, semente, d)).encode()).hexdigest())
        if os.path.exists(a + '_r.png'):
            im = B.Image.open(a + '.png').convert('RGB')
            im.altura = B.Image.open(a + '_r.png').convert('L')
            return im
        im = f(w, h, faixas, forte, dobras, semente, desenho)
        im.save(a + '.png', compress_level=1)
        im.altura.save(a + '_r.png', compress_level=1)
        return im
    return g


B.face = _guardado(B.face)


def _olhar_com_limite(f):
    """A íris nunca sai do olho (sem isso, 'psiu' olhando para o lado ficava só com o branco)."""
    def n(*a, **k):
        q = f(*a, **k)
        lim = max(20, 0.80 * q['larg'] - 0.9 * q['iris'])
        q['dx'] = max(-lim, min(lim, q['dx']))
        return q
    return n


rv.numeros = _olhar_com_limite(rv.numeros)


class NomeK(str):
    """Nome próprio de cada vida do Kromo; o resto do código ainda o trata como 'kromo' (borda forte no tecido)."""
    def __eq__(self, o):
        return o == 'kromo' or str.__eq__(self, o)
    __hash__ = str.__hash__


def escala(J, x, y=None, z=None):
    J['raiz'].scale = (x, y or x, z or x)
    return J


def listras(cores, n):
    return [((i + 1) / n, cores[i % len(cores)]) for i in range(n)]


# ---------------------------------------------------------------- roupas e cabelos novos

def _tronco(nome, frente, F, pele, braco, perna, iris='castanho', desenho=None):
    f = B.face
    fx = [(1, frente)] if isinstance(frente, str) else frente
    return B.corpo(nome, (0, 0, 0), f(2, 2, fx, F, 0, 1, desenho), f(2, 2, fx, F), f(1, 2, fx, F), f(2, 1, [(1, fx[0][1])], F), braco, perna, pele, F, iris)


def solto_do_bone(J, cor):
    """O cabelo do Tito: cheio e solto, saindo de baixo do boné. A técnica do topete do Kromo: camadas, mechas largas com lascas, vizinhas no mesmo
    rumo [usuário, 17/12/2026: cabelo natural em todos]."""
    h = E.Malha(17, 0.14, 0.55)
    r = h.r
    k = dict(N=30, inicio=0.35, raiz=0.7, ponta=1.45)
    for c, (de, ate, n, abre, w, vm, vp) in enumerate(((6, -33, 13, 80, 0.12, 0.05, 0.02), (22, -24, 12, 92, 0.15, 0.085, 0.06), (36, -12, 11, 100, 0.165, 0.115, 0.11))):      # nuca e atrás, de baixo para cima
        for i in range(n):
            u = 2 * (i + 0.5 * (c % 2)) / (n - 1) - 1
            th, vira = 180 + abre * u + r.uniform(-3, 3), (-8 if c < 2 else 8) * u + r.uniform(-5, 5)
            fim = ate + (6 if i % 2 else -5) + r.uniform(-3, 3)
            h.tufo([E.cranio(th, de, 0.0), E.cranio(th, de + (fim - de) * 0.35, vm), E.cranio(th + vira * 0.5, de + (fim - de) * 0.7, vm * 1.05), E.cranio(th + vira, fim, vp)], w, 3, 0.05, **k)
    for l in (-1, 1):                                                    # lados: cobrem o alto da orelha e viram para trás
        for c, (z1, v, w) in enumerate(((-0.16, 0.055, 0.12), (-0.02, 0.095, 0.125))):
            for i in range(5):
                th, o = 58 + 13 * i + 6 * c, math.sin(i * 1.7 + c)
                h.tufo([E.polar(l * (th - 5), 0.60, 0.44), E.polar(l * (th - 3), 0.645 + v, 0.28), E.polar(l * (th + 3), 0.64 + v, 0.08), E.polar(l * (th + 12), 0.625 + v, z1 + 0.04 * o)], w, 3, 0.045, **k)
    for c, (n, z1, v, w) in enumerate(((9, 0.25, 0.045, 0.105), (8, 0.31, 0.085, 0.115))):      # a franja: duas camadas varridas para a esquerda dele
        for i in range(n):
            th, o = -58 + 104 * (i + 0.5 * c) / (n - 1), math.sin(i * 1.9 + c)
            h.tufo([E.polar(th - 12, 0.56, 0.48), E.polar(th - 6, 0.615 + v * 0.6, 0.42), E.polar(th + 4, 0.645 + v, 0.33), E.polar(th + 17, 0.625 + v * 0.8, z1 + 0.035 * o + 0.00003 * th * th)], w, 3, 0.045, **k)
    L._fecha(J, h, cor, '_cabelo', (46, 0, 20))


def coque_fofo(J, cor):
    """O cabelo da Dona Cida: ondas largas penteadas para trás, com volume, risca de lado e um coque enrolado."""
    h = E.Malha(29, 0.14, 0.45)
    r = h.r
    k = dict(N=34, inicio=0.5, raiz=0.75, ponta=3.2)
    alvo = np.array((0.0, 0.42, 0.66))
    for c, vol in enumerate((0.07, 0.125)):                              # atrás e dos lados, subindo da nuca até o coque
        for i in range(15):
            th = 78 + 204 * (i + 0.5 * c) / 14.5
            b = -38 + 34 * abs(th - 180) / 102
            h.tufo([E.cranio(th, b + 10 * c, 0.01), E.cranio(th, b + 26, vol), E.cranio(th, 34, vol + 0.02), alvo + 0.13 * E.polar(th, 1, 0)], 0.15, 3, 0.02, **k)
    for l, n, x0 in ((1, 9, -0.22), (-1, 6, -0.22)):                     # a frente: sai da risca, sobe em onda e vai para trás da orelha
        for i in range(n):
            u = i / (n - 1)
            y = -0.50 + 0.62 * u
            lado = 0.60 if l > 0 else -0.60
            o = 0.02 * math.sin(i * 1.4)
            h.tufo([(x0, y * 0.92, 0.62 + 0.06 * u), (x0 + (lado - x0) * 0.40, y - 0.16 * (1 - u), (0.76 if l > 0 else 0.69) + o), (x0 + (lado - x0) * 0.82, y - 0.12 * (1 - u), (0.60 if l > 0 else 0.54) + o), (lado * 1.11, y * 0.80 + 0.04, 0.26), (lado * 1.07, 0.10 + 0.18 * u, 0.02)], 0.125, 3, 0.03, **k)
    c = np.array((0.0, 0.44, 0.94))
    for i in range(12):                                                  # o coque: mechas torcidas em volta de uma bola
        a0, P = 30 * i, []
        for j in range(6):
            e = math.radians(-62 + 135 * j / 5)
            P.append(c + E.polar(a0 + 165 * j / 5, 0.34 * math.cos(e), 0.29 * math.sin(e)))
        h.mecha(P, 0.14 * r.uniform(0.9, 1.1), ponta=4.0, inicio=0.6, raiz=0.8, centro=tuple(c))
    for s in (-1, 1):                                                    # mechinhas soltas em curva no rosto
        h.tufo([(s * 0.42, -0.44, 0.56), (s * 0.64, -0.50, 0.36), (s * 0.69, -0.42, 0.06), (s * 0.60, -0.50, -0.16), (s * 0.66, -0.46, -0.30)], 0.06, 2, 0.02, ponta=1.4, inicio=0.3)
    L._fecha(J, h, cor, '_cabelo', (50, 6, 22))


def _escova(h, n, linhas, w, **k):
    """Mechas em volta da cabeça: linhas = [(altura da raiz, altura da ponta, volume da ponta)]."""
    for c, (de, ate, vol) in enumerate(linhas):
        for i in range(n):
            th = 62 + 236 * (i + 0.5 * (c % 2)) / (n - 0.5)
            h.tufo([E.cranio(th, de, 0.0), E.cranio(th, de + (ate - de) * 0.5, vol), E.cranio(th + h.r.uniform(-4, 4), ate, vol * 0.8)], w, 1, 0.02, ponta=2.4, inicio=0.5, raiz=0.75, **k)


def espetado(J, cor):
    """Espetado em todas as direções (o Juca): pontas retas e grossas, como raios."""
    h = E.Malha(5, 0.08, 0.55)
    r = h.r
    _escova(h, 15, ((14, -18, 0.06), (36, 2, 0.10)), 0.12)
    for el, n, comp, w in ((34, 15, 0.42, 0.17), (52, 12, 0.52, 0.18), (70, 8, 0.60, 0.18), (88, 3, 0.62, 0.17)):
        for i in range(n):
            th = 360 * (i + 0.5 * (el == 52)) / n + r.uniform(-5, 5)
            testa = min(th, 360 - th) < 50
            if el == 34 and testa:
                continue
            b = E.cranio(th, el, 0.0)
            d = E.uni(b - np.array((0, 0.02, -0.15))) + np.array((0, 0, 0.35))
            c = comp * r.uniform(0.85, 1.15)
            h.tufo([b - d * 0.10, b + d * c * 0.35, b + d * c * 0.72, b + d * c], w, 1, 0.0, ponta=1.05, inicio=0.12, raiz=0.95)
    for i, x in enumerate((-0.46, -0.27, -0.08, 0.12, 0.31, 0.48)):                    # franja em dentes
        h.tufo([(x * 0.7, -0.40, 0.66), (x * 0.95, -0.66, 0.60), (x * 1.02, -0.70, 0.46), (x * 1.06, -0.645, 0.27 + 0.05 * (i % 2))], 0.115, 1, 0.0, ponta=1.1, inicio=0.3, raiz=0.8)
    L._fecha(J, h, cor, '_cabelo', (44, 4, 18))


def de_lado(J, cor):
    """Risca de lado e tudo penteado para a outra ponta, baixo e arrumado (o prefeito)."""
    h = E.Malha(9, 0.12, 0.36)
    _escova(h, 17, ((12, -20, 0.03), (34, -2, 0.05), (58, 18, 0.07)), 0.12)
    rx = -0.30                                                         # a risca, na direita dele
    for i in range(12):
        y = -0.52 + 0.92 * i / 11
        f = max(0.0, 1 - i / 4)
        h.tufo([(rx, y * 0.95, 0.58 + 0.08 * (1 - abs(y))), (rx + 0.22, y - 0.08 * f, 0.80), (rx + 0.62, y - 0.10 * f, 0.76), (0.60, y * 0.92 - 0.03 * f, 0.48), (0.655, y * 0.80, 0.22)], 0.125, 2, 0.02, ponta=3.5, inicio=0.6, raiz=0.8)
        h.tufo([(rx, y * 0.95, 0.58 + 0.08 * (1 - abs(y))), (rx - 0.12, y, 0.66), (-0.58, y * 0.9, 0.50), (-0.655, y * 0.80, 0.22)], 0.115, 1, 0.01, ponta=3.5, inicio=0.6, raiz=0.8)
    L._fecha(J, h, cor, '_cabelo', (46, 4, 18))


def tigela(J, cor):
    """Liso e cheio, com franja comprida jogada para um lado (o Marcão)."""
    h = E.Malha(13, 0.11, 0.45)
    r = h.r
    for c, vol in enumerate((0.06, 0.115)):
        for i in range(22):
            th = 52 + 256 * (i + 0.5 * c) / 21.5
            h.tufo([(0.10, 0.06, 0.70), E.cranio(th, 56, vol + 0.02), E.polar(th, 0.68 + vol, 0.34), E.polar(th + r.uniform(-2, 2), 0.655 + vol * 0.8, -0.10 - 0.05 * c + r.uniform(-0.03, 0.03))], 0.15, 2, 0.02, ponta=4.5, inicio=0.65, raiz=0.75)
    for i in range(8):                                                   # a franja: nasce na esquerda dele e varre a testa
        u = i / 7
        h.tufo([(0.34 - 0.10 * u, -0.22 - 0.16 * u, 0.74 - 0.04 * u), (0.22 - 0.34 * u, -0.60, 0.74 - 0.08 * u), (-0.02 - 0.46 * u, -0.72 + 0.14 * u, 0.50 - 0.04 * u), (-0.22 - 0.40 * u, -0.66 + 0.24 * u, 0.26 - 0.16 * u)], 0.135, 2, 0.02, ponta=2.4, inicio=0.5, raiz=0.75)
    for x, z in ((0.40, 0.34), (0.54, 0.24)):
        h.tufo([(0.34, -0.24, 0.74), (x + 0.02, -0.56, 0.64), (x + 0.06, -0.60 + (x > 0.5) * 0.10, 0.44), (x + 0.07, -0.54 + (x > 0.5) * 0.12, z - 0.14)], 0.12, 2, 0.02, ponta=2.4, inicio=0.5)
    L._fecha(J, h, cor, '_cabelo', (46, 0, 20))


def na_cabeca(J, fz):
    """Monta enfeites em volta do centro da cabeça e prende nela."""
    bpy.context.view_layer.update()
    c = J['cabeca'].matrix_world.translation.copy()
    antes = set(bpy.data.objects)
    fz(c)
    for o in set(bpy.data.objects) - antes:
        if not o.parent:
            prende(o, J['cabeca'])


def bone(J, cor, aba):
    def f(c):
        m, m2 = mat('lona_bone' + cor, cor, 0.75), mat('lona_bone' + aba, aba, 0.75)
        o = forma(J['nome'] + '_bone', 'esfera', c + V((0, 0.02, 0.36)), m, (1, 1, 0.74), radius=0.755, segments=48, ring_count=24)
        for v in o.data.vertices:
            v.co.z = max(v.co.z, 0.0)
        forma(J['nome'] + '_bone_b', 'anel', c + V((0, 0.02, 0.37)), m2, (1, 1, 1.5), major_radius=0.745, minor_radius=0.035, major_segments=48, minor_segments=10)
        forma(J['nome'] + '_aba', 'esfera', c + V((0, 0.92, 0.33)), m2, (1, 0.98, 0.13), giro=(-0.16, 0, 0), radius=0.5, segments=32, ring_count=16)
        forma(J['nome'] + '_bone_t', 'esfera', c + V((0, 0.02, 0.92)), m2, (1, 1, 0.5), radius=0.09)
    na_cabeca(J, f)


def touca_padeiro(J, esc=1.0):
    def f(c):
        m = mat('liso_touca', '#fbfaf6', 0.85)
        forma(J['nome'] + '_faixa', 'cilindro', c + V((0, 0, 0.62 + 0.18 * esc)), m, vertices=48, radius=0.68, depth=0.62 * esc)
        for k in range(8):
            a = 2 * math.pi * k / 8
            forma(J['nome'] + '_fofo', 'esfera', c + V((0.40 * math.cos(a), 0.40 * math.sin(a), 0.62 + 0.68 * esc)), m, (1, 1, 0.92), radius=0.46, segments=28, ring_count=14)
        forma(J['nome'] + '_fofo', 'esfera', c + V((0, 0, 0.62 + 0.86 * esc)), m, (1, 1, 0.8), radius=0.56, segments=28, ring_count=14)
    na_cabeca(J, f)


def coroa(J, cor='#c9965a', raio=0.64, pontas=8, z=0.62, metal=False, esc=1.0):
    def f(c):
        m = mat('metal_coroa', cor, 0.22, metal=1.0) if metal else mat('caixa_coroa', cor, 0.85)
        vs, fs = [], []
        n = pontas * 2
        for i in range(n):
            a = 2 * math.pi * i / n
            for q, h in ((raio, 0), (raio * 1.06, 0.62 * esc if i % 2 else 0.30 * esc)):
                vs.append((q * math.cos(a), q * math.sin(a), h))
        for i in range(n):
            j = (i + 1) % n
            fs.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
        me = bpy.data.meshes.new('coroa')
        me.from_pydata(vs, [], fs)
        me.materials.append(m)
        o = bpy.data.objects.new(J['nome'] + '_coroa', me)
        bpy.context.scene.collection.objects.link(o)
        o.location = c + V((0, 0, z))
        s = o.modifiers.new('s', 'SOLIDIFY')
        s.thickness = 0.07 * esc
        for k in range(pontas):
            a = 2 * math.pi * (2 * k + 1) / n
            co = ('#e8433a', '#2f7de1', '#ffd23a', '#59c22c')[k % 4]
            forma(J['nome'] + '_joia', 'esfera', c + V((raio * 1.10 * math.cos(a), raio * 1.10 * math.sin(a), z + 0.18 * esc)), mat('plast_br' + co, co, 0.3), radius=0.075 * esc, segments=16, ring_count=8)
    na_cabeca(J, f)


def capa(J, cor='#c8202c', larg=2.3, alt=3.1, z=2.45):
    L.peca(J, 'capa', (larg, 0.16, alt), (0, 0.66, z), cor, redondo=0.06)
    L.peca(J, 'capa_b', (larg + 0.06, 0.22, 0.34), (0, 0.66, z - alt / 2), '#f7f5f3', redondo=0.1)
    L.peca(J, 'capa_g', (2.35, 1.35, 0.34), (0, 0.03, 4.0), '#f7f5f3', redondo=0.14)


def casaco(J, cor, barra):
    """O casaco aberto do elenco, com a tira da borda em outra cor."""
    L.casaco(J, cor)
    for s in (-1, 1):
        bpy.data.objects.remove(bpy.data.objects[f"{J['nome']}_barra_frente{s}"], do_unlink=True)
        L.peca(J, f'tira{s}', (0.13, 0.15, 2.04), (s * 0.43, -0.545, 2.99), barra, redondo=0.05)


def gravata(J, cor='#d8202c'):
    L.peca(J, 'grav_no', (0.26, 0.12, 0.2), (0, -0.60, 3.84), cor, redondo=0.04)
    L.peca(J, 'grav', (0.30, 0.07, 1.15), (0, -0.60, 3.18), cor, redondo=0.03)


def terno(J, cor, faixa):
    for s in (-1, 1):
        L.peca(J, f'frente{s}', (0.72, 0.11, 2.02), (s * 0.66, -0.535, 2.99), cor, redondo=0.05)
        L.peca(J, f'lapela{s}', (0.30, 0.10, 0.9), (s * 0.34, -0.60, 3.50), cor, redondo=0.04, giro=(0, s * 0.20, 0))
    L.peca(J, 'terno_c', (2.02, 0.09, 2.02), (0, 0.53, 2.99), cor, redondo=0.04)
    L.botao(J, (0.36, -0.62, 2.75), 0.06)
    L.peca(J, 'faixa', (0.46, 0.06, 2.6), (0, -0.67, 3.02), faixa[0], redondo=0.02, giro=(0, 0.74, 0))
    L.peca(J, 'faixa2', (0.16, 0.08, 2.62), (0, -0.68, 3.02), faixa[1], redondo=0.02, giro=(0, 0.74, 0))


# ---------------------------------------------------------------- os personagens novos

def _xadrez(im, d, W, H):
    q = W / 5
    for i in range(5):
        for j in range(int(H / q) + 1):
            if (i + j) % 2:
                d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=(24, 24, 28))


def bento(nome):
    """O padeiro: grande e largo, touca alta, dólmã branca, avental com farinha, calça xadrez e bigode cheio."""
    F, br, p = 0.32, '#f7f5f3', '#e8a878'

    def perna(q):
        return B.face(1, 1, [(1, '#1d1b20')], F) if q in ('cima', 'baixo') else B.face(1, 2, [(1, '#f1efe8')], F, 0, 1, _xadrez)
    J = _tronco(nome, br, F, p, B._membro([(0.78, br), (1, p)], br, p, F), perna)
    L.calvo_com_bigode(J, 'castgris')
    touca_padeiro(J, 1.25)
    L.mangas(J, br, 2.44, '#e2e0e2')
    L.peca(J, 'avental', (1.62, 0.12, 1.55), (0, -0.57, 3.02), '#f1efe8', redondo=0.05)
    L.peca(J, 'avental_s', (2.12, 0.16, 1.55), (0, -0.62, 1.62), '#f1efe8', redondo=0.05)
    L.peca(J, 'avental_c', (2.10, 1.20, 0.2), (0, 0, 2.38), '#d8d6ce', redondo=0.05)
    L.peca(J, 'lenco', (0.9, 0.16, 0.26), (0, -0.56, 3.93), '#c8342c', redondo=0.07)
    for s in (-1, 1):
        for z in (3.45, 3.0, 2.65):
            L.botao(J, (s * 0.42, -0.64, z), 0.055, '#2a2a30')
    L.calcado(J, '#1d1b20', '#0b0b0d', 0.40)
    return escala(J, 1.22, 1.18, 1.14)


def bone_tras(J, cor, aba, cabelo):
    """Boné para trás: gomos com costura, botão, a abertura com a tira na testa e a aba curva na nuca."""
    def f(c):
        m, m2, cs = mat('lona_bone' + cor, cor, 0.75), mat('lona_bone' + aba, aba, 0.75), mat('lona_cost' + cor, '#8e141c', 0.8)
        o = forma(J['nome'] + '_bone', 'esfera', c + V((0, 0.04, 0.42)), m, (1, 1.02, 0.76), radius=0.775, segments=48, ring_count=24)
        for v in o.data.vertices:
            v.co.z = max(v.co.z, 0.0)
        for k in range(3):                                               # as costuras dos gomos
            g = forma(J['nome'] + '_gomo', 'anel', c + V((0, 0.04, 0.42)), cs, (1, 0.76, 1), giro=(math.pi / 2, 0, math.pi * (k + 0.5) / 3), major_radius=0.778, minor_radius=0.009, major_segments=96, minor_segments=6)
            for v in g.data.vertices:
                v.co.y = max(v.co.y, 0.0)
        forma(J['nome'] + '_bone_b', 'anel', c + V((0, 0.04, 0.43)), m2, (1, 1.02, 1.7), major_radius=0.768, minor_radius=0.036, major_segments=48, minor_segments=10)
        vao = forma(J['nome'] + '_vao', 'esfera', c + V((0, -0.60, 0.44)), mat('liso_vao', cabelo, 0.8), (1.0, 0.72, 1.05), giro=(-0.18, 0, 0), radius=0.25, segments=28, ring_count=16)      # a abertura, com o cabelo aparecendo
        arco = forma(J['nome'] + '_vao_b', 'anel', c + V((0, -0.735, 0.45)), m2, (1, 1.02, 1), giro=(math.pi / 2 - 0.30, 0, 0), major_radius=0.245, minor_radius=0.028, major_segments=48, minor_segments=8)
        for v in vao.data.vertices:
            v.co.z = max(v.co.z, 0.0)
        for v in arco.data.vertices:
            v.co.y = max(v.co.y, 0.0)
        forma(J['nome'] + '_aba', 'esfera', c + V((0, 0.94, 0.37)), m2, (1, 0.98, 0.12), giro=(-0.20, 0, 0), radius=0.52, segments=32, ring_count=16)
        forma(J['nome'] + '_bone_t', 'esfera', c + V((0, 0.04, 1.01)), m2, (1, 1, 0.5), radius=0.085)
    na_cabeca(J, f)


def _jeans(im, d, W, H):
    """Pesponto claro em volta da peça."""
    for x in (10, W - 10):
        for y in range(8, int(H), 16):
            d.line((x, y, x, y + 9), fill=(232, 178, 92), width=3)


def tito(nome):
    """11 anos, roupa de vinte anos atrás: boné para trás, camiseta listrada, jaqueta jeans aberta com gola de pelinho, jeans dobrado e cano alto vermelho."""
    F, am, az, p, j, j2, cr = 0.32, '#ffc83a', '#2f62c8', '#e8a878', '#4f86cc', '#35619f', '#f6ecd8'
    lis = listras((am, '#fff3d6', az, '#fff3d6'), 12)
    J = _tronco(nome, lis, F, p, B._membro([(0.82, j), (1, p)], j, p, F), B._membro([(0.66, j2), (0.94, '#d8262c'), (1, '#f7f5f3')], j2, '#e8e8e8', F))
    solto_do_bone(J, 'chocolate')
    bone_tras(J, '#d8262c', '#2f62c8', '#4a2514')
    L.mangas(J, j, 2.62)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'dobra_m' + l, (1.12, 1.18, 0.30), (s * 1.545, 0, 2.62), cr, 'ombro_' + l, redondo=0.10)      # o punho dobrado, com o forro claro
        L.peca(J, 'ombreira_' + l, (1.10, 1.14, 0.10), (s * 1.54, 0, 3.52), j2, 'ombro_' + l, redondo=0.04)
        L.peca(J, f'jq{s}', (0.60, 0.17, 1.72), (s * 0.73, -0.55, 3.10), j, desenho=_jeans, redondo=0.07)
        L.peca(J, f'jq_b{s}', (0.63, 0.21, 0.22), (s * 0.73, -0.55, 2.28), j2, redondo=0.07)
        L.peca(J, f'jq_bolso{s}', (0.40, 0.07, 0.40), (s * 0.76, -0.645, 3.12), j2, redondo=0.04)
        L.peca(J, f'jq_aba{s}', (0.43, 0.09, 0.15), (s * 0.76, -0.655, 3.32), j, redondo=0.04)
        L.botao(J, (s * 0.76, -0.71, 3.30), 0.045)
        L.peca(J, f'gola_p{s}', (0.44, 0.34, 0.62), (s * 0.60, -0.53, 3.82), cr, redondo=0.13, giro=(0, s * 0.42, 0))      # a gola de pelinho
        L.peca(J, 'jeans_' + l, (1.03, 1.15, 1.50), (s * 0.516, 0, 1.40), j2, 'quadril_' + l, _jeans, 0.06)
        L.peca(J, 'dobra_' + l, (1.06, 1.22, 0.24), (s * 0.52, 0, 0.74), '#b9d3f0', 'quadril_' + l, redondo=0.07)
    for z in (2.90, 2.55):
        L.botao(J, (0.52, -0.65, z), 0.05)
    L.peca(J, 'jq_c', (2.07, 0.17, 1.72), (0, 0.54, 3.10), j, desenho=_jeans, redondo=0.07)
    L.peca(J, 'jq_bc', (2.09, 0.21, 0.22), (0, 0.54, 2.28), j2, redondo=0.07)
    L.peca(J, 'gola_pc', (1.50, 0.40, 0.30), (0, 0.42, 3.98), cr, redondo=0.14)
    L.peca(J, 'decote', (0.66, 0.08, 0.14), (0, -0.50, 3.95), '#d8262c', redondo=0.05)
    L.calcado(J, '#d8262c', '#f7f5f3', 0.62, (250, 250, 250))
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'bico_' + l, (0.96, 0.30, 0.26), (s * 0.508, -0.50, 0.24), '#f7f5f3', 'quadril_' + l, redondo=0.11)
    return escala(J, 0.93)


def zeca(nome):
    """O Seu Zeca: pijama listrado, coroa de papelão, capa de cobertor."""
    F, a, b, p = 0.32, '#9fc8ee', '#f7f5f3', '#f0b88c'
    J = _tronco(nome, listras((a, b), 8), F, p, B._membro([(0.8, a), (1, p)], a, p, F), B._membro([(0.9, a), (1, '#8a5f40')], a, '#8a5f40', F))
    L.calvo_com_bigode(J, 'grisalho')
    coroa(J, z=0.50, raio=0.66)
    L.mangas(J, a, 2.44, b)
    capa(J)
    L.calcado(J, '#8a5f40', '#3c2414', 0.3)
    return J


def _florido(im, d, W, H):
    """Florzinhas espalhadas na saia."""
    r, q0 = random.Random(7), W / 3.2
    for k in range(int(W * H / (q0 * q0))):
        x, y, q = ((k % 3) + 0.6 + 0.5 * (k // 3 % 2) + r.uniform(-0.12, 0.12)) * q0, (k // 3 + 0.5 + r.uniform(-0.14, 0.14)) * q0 * 0.9, r.uniform(9, 13)
        c = ((255, 214, 228), (255, 236, 170), (214, 226, 255))[k % 3]
        for a in range(5):
            px, py = x + q * math.cos(a * 1.257), y + q * math.sin(a * 1.257)
            d.ellipse((px - q * 0.62, py - q * 0.62, px + q * 0.62, py + q * 0.62), fill=c)
        d.ellipse((x - q * 0.42, y - q * 0.42, x + q * 0.42, y + q * 0.42), fill=(240, 160, 40))


def _trico(im, d, W, H):
    """Tranças finas de tricô, de cima a baixo."""
    for x in range(14, int(W), 30):
        for y in range(0, int(H), 14):
            d.line((x - 7, y, x, y + 8), fill=(250, 190, 208), width=2)
            d.line((x + 7, y, x, y + 8), fill=(250, 190, 208), width=2)


def cida(nome):
    """Avó elegante: cabelo prateado com coque, óculos dourados, cardigã rosa de tricô, blusa de renda, pérolas e saia comprida florida."""
    F, P, ro, ro2, br, sa = 0.32, menina.PELE, '#e2749a', '#c4527c', '#fdf8f0', '#4b4a94'
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, br)], F), f(2, 2, [(1, ro)], F), f(1, 2, [(1, ro)], F), f(2, 1, [(1, br)], F), B._membro([(0.86, ro), (1, P)], ro, P, F), B._membro([(0.86, '#f1e4dc'), (1, '#8e2f52')], '#f1e4dc', '#8e2f52', F), P, F)
    coque_fofo(J, 'prata')
    for l, s in (('d', -1), ('e', 1)):
        menina._afunila(L.peca(J, 'manga_' + l, (1.05, 1.10, 1.50), (s * 1.53, 0, 3.28), ro, 'ombro_' + l, _trico, 0.09), (0, 0, 0, 0), (0.06, 0.06, 0.06, 0.06))
        L.peca(J, 'punho_' + l, (1.10, 1.14, 0.24), (s * 1.53, 0, 2.48), ro2, 'ombro_' + l, redondo=0.09)
        L.peca(J, 'renda_m' + l, (1.04, 1.08, 0.12), (s * 1.52, 0, 2.32), br, 'ombro_' + l, redondo=0.05)
        L.peca(J, f'card{s}', (0.62, 0.15, 2.10), (s * 0.72, -0.55, 2.94), ro, desenho=_trico, redondo=0.07)
        L.peca(J, f'card_b{s}', (0.14, 0.19, 2.10), (s * 0.42, -0.56, 2.94), ro2, redondo=0.06)
        L.peca(J, f'card_p{s}', (0.40, 0.08, 0.10), (s * 0.76, -0.64, 2.62), ro2, redondo=0.04)
        menina._afunila(L.peca(J, 'saia_' + l, (1.03, 1.14, 1.54), (s * 0.515, 0, 1.27), sa, 'quadril_' + l, _florido, 0.07), (0, 0, 0, 0), (0.0 if s > 0 else 0.20, 0.0 if s < 0 else 0.20, 0.20, 0.20))
        menina._afunila(L.peca(J, 'saia_b' + l, (1.05, 1.56, 0.12), (s * 0.52, 0, 0.52), '#f3d3de', 'quadril_' + l, redondo=0.05), (0, 0, 0, 0), (0.0 if s > 0 else 0.20, 0.0 if s < 0 else 0.20, 0, 0))
        menina._afunila(L.peca(J, f'gola{s}', (0.60, 0.15, 0.34), (s * 0.33, -0.57, 3.88), '#ffffff', redondo=0.10, giro=(0, s * 0.32, 0)), (0, 0, 0, 0), (0.04, 0.04, 0, 0))
    L.peca(J, 'card_c', (2.06, 0.15, 2.10), (0, 0.54, 2.94), ro, desenho=_trico, redondo=0.07)
    L.peca(J, 'card_bc', (2.10, 1.26, 0.22), (0, 0, 2.00), ro2, redondo=0.08)
    for k in range(4):
        L.botao(J, (0.42, -0.67, 3.38 - 0.36 * k), 0.05, '#f7e3a8')
    for k in range(6):                                                   # o babado de renda na frente da blusa
        L.peca(J, f'renda{k}', (0.74, 0.08 + 0.02 * (k % 2), 0.26), (0, -0.53, 3.46 - 0.21 * k), '#ffffff', redondo=0.05)
    L.calcado(J, '#8e2f52', '#4a1c30', 0.26)
    J = menina.afina(J)
    b = J['raiz'].matrix_world.translation
    per, ouro = mat('plast_perola', '#fff4ea', 0.16), mat('metal_coroa', '#f0c030', 0.22, metal=1.0)
    for k in range(13):                                                  # o colar de pérolas
        a = math.pi * (k / 12)
        prende(forma(nome + '_perola', 'esfera', b + V((0.31 * math.cos(a), -0.50 - 0.02 * math.sin(a), 3.94 - 0.36 * math.sin(a))), per, radius=0.042, segments=16, ring_count=10), J['tronco'])
    prende(forma(nome + '_broche', 'esfera', b + V((-0.46, -0.52, 3.42)), ouro, (1, 0.4, 1), radius=0.075, segments=20, ring_count=10), J['tronco'])
    prende(forma(nome + '_broche_p', 'esfera', b + V((-0.46, -0.55, 3.42)), mat('plast_rubi', '#c8143c', 0.1), (1, 0.5, 1), radius=0.045, segments=16, ring_count=8), J['tronco'])

    def enfeites(c):
        for s in (-1, 1):
            forma(nome + '_lente', 'anel', c + V((s * 0.185, -0.52, 0.04)), ouro, giro=(math.pi / 2, 0, s * 0.30), major_radius=0.160, minor_radius=0.015, major_segments=40, minor_segments=8)
            forma(nome + '_brinco', 'esfera', c + V((s * 0.50, -0.12, -0.17)), per, radius=0.05, segments=16, ring_count=10)
        forma(nome + '_ponte', 'cilindro', c + V((0, -0.555, 0.06)), ouro, giro=(0, math.pi / 2, 0), vertices=10, radius=0.014, depth=0.07)
    na_cabeca(J, enfeites)
    return J


def marcao(nome):
    """Grandão, camiseta roxa, cabelo tigela. Camiseta verde é só do Kromo [usuário, 16/12/2026]."""
    F, rx, c, p = 0.32, '#7a48c8', '#8a5a34', '#e8a878'
    J = _tronco(nome, rx, F, p, B._membro([(0.45, rx), (1, p)], rx, p, F), B._membro([(0.85, c), (1, '#f2f2f2')], c, '#e8e8e8', F))
    tigela(J, 'chocolate')
    L.mangas(J, rx, 3.05, '#ffc928')
    L.peca(J, 'listra', (2.04, 1.04, 0.42), (0, 0, 3.0), '#ffc928', redondo=0.03)
    L.calcado(J, '#f2f2f2', '#c7c8d1', 0.4)
    return escala(J, 1.22, 1.16, 1.13)


def juca(nome):
    """Loiro espetado, óculos azuis no alto da cabeça, sardas, camiseta laranja e branca, bermuda verde, tênis azuis."""
    F, la, br, p, v = 0.32, '#f0702a', '#f7f5f3', '#f0b88c', '#6b8a3a'
    J = _tronco(nome, listras((la, br), 5), F, p, B._membro([(0.42, la), (1, p)], la, p, F), B._membro([(0.5, v), (0.74, p), (0.94, '#2f62c8'), (1, '#f2f2f2')], v, '#e8e8e8', F))
    espetado(J, 'loiro')
    L.mangas(J, la, 3.1, br)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'berm_' + l, (1.02, 1.14, 1.05), (s * 0.515, 0, 1.5), v, 'quadril_' + l, redondo=0.06)
    L.calcado(J, '#2f62c8', '#f2f2f2', 0.46, (250, 250, 250))

    def rosto(c):
        m, sd = mat('plast_oculos_j', '#1f5fd0', 0.3), mat('liso_sarda', '#b5683a', 0.8)
        for s in (-1, 1):
            forma(nome + '_oc', 'anel', c + V((s * 0.27, -0.80, 0.80)), m, giro=(math.pi / 2 - 0.5, 0, 0), major_radius=0.20, minor_radius=0.045, major_segments=32, minor_segments=10)
            forma(nome + '_ocl', 'cilindro', c + V((s * 0.27, -0.80, 0.80)), mat('vidro_oc', '#d6f0ff', 0.08), giro=(math.pi / 2 - 0.5, 0, 0), vertices=28, radius=0.19, depth=0.02)
            for dx, dz in ((0.27, -0.10), (0.34, -0.14), (0.31, -0.20)):
                forma(nome + '_sarda', 'esfera', c + V((s * dx, -math.sqrt(0.602 ** 2 - dx * dx), dz)), sd, radius=0.016, segments=8, ring_count=6)
        forma(nome + '_ocp', 'cilindro', c + V((0, -0.80, 0.80)), m, giro=(0, math.pi / 2, 0), vertices=10, radius=0.04, depth=0.16)
    na_cabeca(J, rosto)
    return J


def prefeito(nome):
    F, t, p = 0.32, '#3b4a86', '#c98a5a'
    J = _tronco(nome, '#f7f5f3', F, p, B._membro([(0.82, t), (0.88, '#f7f5f3'), (1, p)], t, p, F), B._membro([(0.9, t), (1, '#1d1b20')], t, '#1d1b20', F))
    de_lado(J, 'preto')
    L.mangas(J, t, 2.40, t)
    terno(J, t, ('#f0c030', '#2f9a4a'))
    gravata(J, '#c8342c')
    L.calcado(J, '#1d1b20', '#0b0b0d', 0.32)
    return escala(J, 1.12, 1.1, 1.08)


# ---------------------------------------------------------------- cachorros de blocos (mesmas juntas dos bonecos: patas da frente = braços)

def _cao(nome, pelo, pelo2, pele, orelha_d, orelha_e, iris='castanho'):
    v = M.r6.vazio
    m, m2 = mat('lona_pelo' + pelo, pelo, 0.9), mat('lona_pelo' + pelo2, pelo2, 0.9)
    raiz = v(nome, (0, 0, 0))
    tr = v(nome + '_tronco', (0, 0, 1.5), raiz)
    J = {'raiz': raiz, 'tronco': tr, 'nome': nome, 'blocos': True}
    caixa(nome + '_corpo', (1.5, 2.5, 1.35), (0, 0.15, 1.65), m, pai=tr, chanfro=0.22)
    caixa(nome + '_manta', (1.56, 1.0, 1.0), (0, 0.6, 1.9), m2, pai=tr, chanfro=0.2)
    for l, s in (('d', -1), ('e', 1)):
        for j, y in (('ombro_', -0.75), ('quadril_', 1.05)):
            e = v(nome + '_' + j + l, (s * 0.46, y, 1.25), tr)
            caixa(nome + '_pata', (0.52, 0.56, 1.28), (s * 0.46, y, 0.66), m if s < 0 else m2, pai=e, chanfro=0.1)
            caixa(nome + '_pe', (0.58, 0.72, 0.28), (s * 0.46, y - 0.07, 0.16), mat('lona_pe' + pele, pele, 0.9), pai=e, chanfro=0.1)
            J[j + l] = e
    J['pescoco'] = v(nome + '_pescoco', (0, -1.0, 2.2), tr)
    B.rostos.cor_dos_olhos(iris)
    cab = B.estilo.cabeca(nome + '_cabeca', pele, [], J['pescoco'], (0, -1.25, 2.95))
    J['cabeca'] = cab or bpy.data.objects[nome + '_cabeca']
    J['cabeca'].scale = (1.12, 1.05, 1.0)
    rabo = v(nome + '_rabo', (0, 1.4, 2.1), tr)
    caixa(nome + '_rabo_c', (0.3, 0.3, 1.1), (0, 1.55, 2.55), m2, (-0.45, 0, 0), pai=rabo, chanfro=0.12)
    OBJ['rabo_' + nome] = rabo

    def cara(c):
        forma(nome + '_focinho', 'esfera', c + V((0, -0.66, -0.06)), mat('plast_nariz', '#17120f', 0.2), (1.25, 0.8, 0.85), radius=0.105)
        for s, co in ((-1, orelha_d), (1, orelha_e)):
            forma(nome + '_orelha', 'esfera', c + V((s * 0.74, 0.02, 0.14)), mat('lona_pelo' + co, co, 0.9), (0.30, 0.62, 1.15), giro=(0, -s * 0.35, 0), radius=0.5, segments=28, ring_count=14)
    na_cabeca(J, cara)
    return J


def cao(nome):
    """O cachorro da Dona Cida, de capa de rei e coroinha."""
    J = _cao(nome, '#b9773a', '#f1e2c6', '#e0a868', '#7a4a22', '#7a4a22')
    coroa(J, '#f0c030', 0.42, 6, 0.56, True, 0.8)
    t, cp, ar = J['tronco'], mat('lona_capa', '#c8202c', 0.8), mat('lona_arminho', '#fbf8f0', 0.9)
    caixa(nome + '_capa', (1.9, 2.2, 0.16), (0, 0.55, 2.42), cp, pai=t, chanfro=0.07)
    for s in (-1, 1):
        caixa(nome + '_capa_l', (0.16, 2.2, 1.0), (s * 0.88, 0.55, 1.95), cp, pai=t, chanfro=0.07)
        caixa(nome + '_capa_b', (0.22, 2.3, 0.2), (s * 0.90, 0.55, 1.45), ar, pai=t, chanfro=0.09)
    caixa(nome + '_gola', (1.95, 0.4, 0.6), (0, -0.62, 2.25), ar, pai=t, chanfro=0.18)
    return escala(J, 0.92)


def caokromo(nome):
    """A vida doze: o Kromo cachorro, com o topete verde e branco."""
    J = _cao(nome, '#f4f2ec', '#59c22c', B.PELE, '#7cd62a', '#f4f2ec', 'azul')
    bpy.context.view_layer.update()
    E.topete(J)
    caixa(nome + '_coleira', (1.3, 1.1, 0.26), (0, -1.0, 2.28), mat('lona_col', '#12a832', 0.7), pai=J['tronco'], chanfro=0.08)
    forma(nome + '_med', 'cilindro', (0, -1.62, 2.12), mat('metal_coroa', '#f0c030', 0.22, metal=1.0), giro=(math.pi / 2, 0, 0), pai=J['tronco'], vertices=28, radius=0.2, depth=0.07)
    B.contorno(J, 0.03)
    return J


# ---------------------------------------------------------------- as vidas do Kromo

def _vida(nome, camisa, calca, sapato, veste, braco=0.80):
    nome = NomeK(nome)
    F, p = 1.0, B.PELE
    fx = [(1, camisa)] if isinstance(camisa, str) else camisa
    c0 = fx[0][1]
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, fx, F), f(2, 2, fx, F), f(1, 2, fx, F), f(2, 1, [(1, c0)], F), B._membro([(braco, c0), (1, p)], c0, p, F), B._membro([(0.74, calca), (0.93, sapato), (1, '#f1efe8')], calca, '#d8d6ce', F), p, F, 'azul')
    E.topete(J)
    veste(J)
    L.calcado(J, sapato, '#f1efe8', 0.46)
    B.contorno(J)
    return J


def astro(nome):
    def v(J):
        L.mangas(J, '#f7f5f3', 2.5, '#ff7a1a')
        L.peca(J, 'painel', (1.1, 0.16, 0.7), (0, -0.58, 3.1), '#c3c6cc', redondo=0.05)
        for k, c in enumerate(('#e8433a', '#ffd23a', '#59c22c')):
            L.peca(J, f'bt{k}', (0.2, 0.08, 0.2), (-0.32 + 0.32 * k, -0.70, 3.12), c, redondo=0.04)
        L.peca(J, 'mochila', (1.6, 0.7, 1.9), (0, 0.85, 3.1), '#c3c6cc', redondo=0.12)
        L.peca(J, 'cinto', (2.05, 1.12, 0.22), (0, 0, 2.25), '#ff7a1a', redondo=0.04)
        L.peca(J, 'gola', (1.75, 1.30, 0.26), (0, 0, 4.05), '#c3c6cc', redondo=0.1)
    J = _vida(nome, '#f7f5f3', '#f3f1f1', '#ff7a1a', v, 1.0)

    def capacete(c):
        g = B.estilo.mat_cor('vidro_capacete', '#cfeaff', 0.03, relevo=False)
        g.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.13
        g.surface_render_method = 'BLENDED'
        forma(nome + '_vidro', 'esfera', c + V((0, 0.02, 0.22)), g, radius=1.22, segments=48, ring_count=28).visible_shadow = False
    na_cabeca(J, capacete)
    return J


def parque(nome):
    def v(J):
        L.mangas(J, '#d8202c', 2.46, '#f0c030')
        casaco(J, '#d8202c', '#f0c030')

        def cartola(c):
            pr, ou, g = mat('lona_cartola', '#1b1b20', 0.6), mat('metal_coroa', '#f0c030', 0.22, metal=1.0), (0.0, 0.14, 0)
            forma(nome + '_ca', 'cilindro', c + V((0.10, 0.05, 1.02)), pr, giro=g, vertices=40, radius=1.0, depth=0.10)
            forma(nome + '_cb', 'cilindro', c + V((0.18, 0.05, 1.55)), pr, giro=g, vertices=40, radius=0.66, depth=1.05)
            forma(nome + '_cc', 'cilindro', c + V((0.12, 0.05, 1.17)), ou, giro=g, vertices=40, radius=0.685, depth=0.2)
        na_cabeca(J, cartola)
    return _vida(nome, '#f7f5f3', '#0b0b0d', '#1d1b20', v)


def jogador(nome):
    def v(J):
        L.mangas(J, '#2f7de1', 3.1, '#f7f5f3')
        for l, s in (('d', -1), ('e', 1)):
            L.peca(J, 'berm_' + l, (1.02, 1.12, 0.95), (s * 0.515, 0, 1.55), '#f7f5f3', 'quadril_' + l, redondo=0.06)
            L.peca(J, 'meia_' + l, (1.0, 1.08, 0.6), (s * 0.508, 0, 0.75), '#2f7de1', 'quadril_' + l, redondo=0.05)
    return _vida(nome, listras(('#2f7de1', '#f7f5f3'), 5), B.PELE, '#1d1b20', v, 0.42)


def cantor(nome):
    def v(J):
        L.mangas(J, '#b3127a', 2.46, '#f0c030')
        casaco(J, '#b3127a', '#f0c030')

        def oculos(c):
            m = mat('plast_oculos_c', '#f0c030', 0.15)
            for s in (-1, 1):
                menina._estrela(J, (s * 0.26, -0.66, 0.60), 0.24, (0.25, 0, s * 0.2), m)
        na_cabeca(J, oculos)
    return _vida(nome, '#1d1b20', '#0b0b0d', '#f0c846', v)


def presidente(nome):
    def v(J):
        L.mangas(J, '#24408a', 2.40, '#24408a')
        terno(J, '#24408a', ('#f0c030', '#12a832'))
        gravata(J)
    return _vida(nome, '#f7f5f3', '#1c2f6e', '#1d1b20', v)


Lg.QUEM.update({'bento': bento, 'tito': tito, 'zeca': zeca, 'cida': cida, 'marcao': marcao, 'juca': juca, 'prefeito': prefeito, 'cao': cao, 'caokromo': caokromo,
                'astro': astro, 'parque': parque, 'jogador': jogador, 'cantor': cantor, 'presidente': presidente})
