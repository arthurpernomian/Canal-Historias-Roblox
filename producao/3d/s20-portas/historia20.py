"""S20, "ESCOLHA UMA PORTA": o vídeo inteiro (0 a 131,2 s) pelo motor dos bonecos de blocos (../s04-armario/motor.py), em Eevee como o S04.

História e voz: `roteiros/s20-escolha-uma-porta/` (NUVEM, 24/12/2026). Bonecos: `gente20.py` (aprovados em 25/12). Cenários: `cenarios20.py`.
Lugares (cada um roda num Blender; o número do quadro é o da história inteira): sala3, salao, escola, navio.

Uso: blender -b --python historia20.py -- SAIDA --lugar salao [--planos 3,4] [--tempos 3,12.5] [--res 1080x1920] [--amostras 24]
"""
import math
import os
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import cenarios20 as C  # noqa: E402
import gente20 as G20  # noqa: E402
import motor as M  # noqa: E402
from motor import ator, forma, mat, plano, prende  # noqa: E402

V = Vector
NARR = os.path.join(M.RAIZ, 'roteiros', 's20-escolha-uma-porta', 'narracao')
M.VOZ = os.path.join(NARR, 'narracao-vozes.mp3')                       # a boca dos amigos segue as vozes deles
G = C.G = None
PI = math.pi


def g(t, **k):
    return (t, k)


def gf(u):
    """Giro do boneco para olhar na direção u (0 = olhando para -Y)."""
    u = V(u)
    return math.atan2(-u.x, u.y) + PI


def anda(a, b, t0, t1, giro=None):
    a, b = V((a[0], a[1])), V((b[0], b[1]))
    gr = giro if giro is not None else gf(b - a)
    return [(t0 - 1, a.x, a.y, gr), (t0, a.x, a.y, gr), (t1, b.x, b.y, gr), (t1 + 1, b.x, b.y, gr)]


def em(p, giro):
    return (p[0], p[1], giro)


TEL = dict(ombro_d=1.3, abre_d=0.15, cab=0.1)               # o celular na frente do rosto, no viva-voz (mão direita); o braço não tapa a cara
GRITA = dict(ombro_d=2.0, ombro_e=2.0, abre_d=0.9, abre_e=0.9)
CORRE = dict(ombro_d=0.4, ombro_e=0.4)
SENTA = dict(quadril_d=1.45, quadril_e=1.45)
PUXA = dict(ombro_d=1.25, ombro_e=1.25, abre_d=0.15, abre_e=0.15, tronco=-0.15)
CAI = PI / 2                                                      # olhando para +X
FRENTE = PI                                                       # olhando para +Y (o fundo do salão)

# ---------------------------------------------------------------- quem é quem (com os objetos)

QUEM = dict(G20.QUEM)
for base in ('kromo', 'leo', 'teteu'):
    QUEM[base + '_tel'] = (lambda b: (lambda nome: QUEM[b](nome)))(base)
QUEM['teteu_colete'] = lambda nome: QUEM['teteu'](nome)
QUEM['teteu_tel_colete'] = lambda nome: QUEM['teteu'](nome)
QUEM['teteu_sand'] = lambda nome: QUEM['teteu'](nome)
QUEM['teteu_pudim'] = lambda nome: QUEM['teteu'](nome)
QUEM['inspetora2'] = lambda nome: G20.inspetora(nome)


def capitao(nome):
    """O capitão do cruzeiro: jaqueta de time branca e azul-marinho, quepe branco de aba preta com o emblema dourado, barba grisalha."""
    J = G20.G10.colega(nome, '#f4f6f8', '#1f2f6a', G20.G10.curto, 'castgris', '#e3b494')
    def quepe(c):
        forma(nome + '_quepe', 'cilindro', c + V((0, 0.02, 0.62)), mat('lona_quepe', '#f7f7f5', 0.6), (1.05, 1.0, 1.0), vertices=32, radius=0.66, depth=0.34)
        forma(nome + '_quepe_aba', 'cilindro', c + V((0, -0.50, 0.46)), mat('plast_aba', '#101014', 0.3), (1.0, 0.55, 1.0), vertices=32, radius=0.55, depth=0.06)
        forma(nome + '_quepe_emb', 'esfera', c + V((0, -0.66, 0.66)), mat('metal_emb', '#d9b45a', 0.25, metal=1.0), (1, 0.3, 0.8), radius=0.13, segments=16, ring_count=8)
    G20.G.na_cabeca(J, quepe)
    return J


QUEM['capitao'] = capitao
for k in range(1, 6):
    QUEM[f'al{k}'] = QUEM[('colega1', 'colega2', 'colega3', 'colega4', 'lia')[k - 1]]
# a escola inteira: 24 alunos (os 5 de antes + 19 novos), roupas, cabelos e peles variados [usuário, 26/12/2026: "corrige a escola junto na v6";
# a regra das ações reais: "a escola inteira" = 20 a 30 pessoas na tela]
_G10 = G20.G10
_PELES = ('#f1c7a5', '#e8a878', '#c98a5a', '#a86a42', '#7a4a2c', '#f6d2b8', '#d99a6c')
_MENINOS = [('#e2483a', '#2c3650', _G10.curto, 'castanho'), ('#3fb37a', '#3a3a44', G20.G.tigela, 'negro'), ('#f08a2a', '#34405c', _G10.curto, 'loiro'),
            ('#7a5ad8', '#2a2a30', G20.G.tigela, 'chocolate'), ('#e9e9ee', '#1f2f6a', _G10.curto, 'negro'), ('#2ab0c8', '#4a3a2c', _G10.curto, 'chocolate'),
            ('#d8c22a', '#2c3650', G20.G.tigela, 'castanho'), ('#c83a7a', '#34343c', _G10.curto, 'noite'), ('#5a7a2a', '#3a3d5c', G20.G.tigela, 'loiro'),
            ('#1f4fa8', '#7a5a34', _G10.curto, 'castgris')]
_MENINAS = [('chocolate', '#7fd0a0', '#3a9a6a', '#2c3a4a', '#ff6a6a'), ('negro', '#f6a85a', '#d0783a', '#3a2c2c', '#3a7ae8'), ('loiro', '#ff9ac0', '#e06a98', '#3a3560', '#ffd23a'),
            ('castanho', '#8ac0f6', '#4a88d0', '#2a3050', '#ff8a3a'), ('noite', '#f6e07a', '#d0b03a', '#3a3a3a', '#d8283e'), ('chocolate', '#c0a0f0', '#8a60d0', '#2c2a4a', '#3ad8a8'),
            ('castanho', '#f07a7a', '#c04a4a', '#30303a', '#fbf2e0'), ('loiro', '#7ae0e0', '#3aa8b0', '#2a3a48', '#ff7aa8'), ('negro', '#f0f0f0', '#9aa0b0', '#2a2a3a', '#e84a3a')]
ALUNOS = ['al1', 'al2', 'al3', 'al4', 'al5']
for _k, _m in enumerate(_MENINOS):
    QUEM[f'es{_k}'] = (lambda m, pe: (lambda nome: _G10.colega(nome, m[0], m[1], m[2], m[3], pe)))(_m, _PELES[_k % len(_PELES)])
    ALUNOS.append(f'es{_k}')
for _k, _m in enumerate(_MENINAS):
    QUEM[f'ea{_k}'] = (lambda m: (lambda nome: _G10.aluna(nome, _G10.liso_franja, m[0], m[1], m[2], m[3], m[4])))(_m)
    M.MODELO[f'ea{_k}'] = ('castanho', ('suave', 'suave'))
    ALUNOS.append(f'ea{_k}')
for n in QUEM:
    M.MODELO.setdefault(n, ('castanho', ('classico', 'classica')))
for n in ('inspetora', 'inspetora2', 'inspetora_estica', 'al2', 'al4', 'al5'):
    M.MODELO[n] = ('castanho', ('suave', 'suave'))
for n in ('kromo_tel',):
    M.MODELO[n] = M.MODELO['kromo']

MAO_D = V((-1.55, -0.25, 2.0))


def _cel(J):
    b = J['raiz'].matrix_world.translation
    r = C.modelo('celular', 0.55, b + MAO_D + V((0, -0.15, -0.3)), (PI / 2, 0, 0), nome=J['nome'] + '_cel')
    prende(r, J['ombro_d'])


def _colete(J):
    """Colete salva-vidas laranja com faixas refletivas, e a corda amarrada nele."""
    for s in (-1, 1):
        G20.L.peca(J, f'colete{s}', (0.95, 0.40, 1.7), (s * 0.55, -0.62, 3.05), '#f06a1a', redondo=0.14)
        G20.L.peca(J, f'colete_f{s}', (0.97, 0.42, 0.12), (s * 0.55, -0.62, 3.2), '#e8e8e8', redondo=0.04)
    G20.L.peca(J, 'colete_c', (2.0, 0.45, 1.7), (0, 0.62, 3.05), '#f06a1a', redondo=0.14)


def _sanduiche(J):
    b = J['raiz'].matrix_world.translation
    p = b + MAO_D + V((0, -0.3, 0.1))
    o = [forma(J['nome'] + '_pao', 'esfera', p + V((0, 0, dz)), mat('pao_s', '#d89a52', 0.7), (1.0, 0.7, 0.32), radius=0.45, segments=20, ring_count=10) for dz in (-0.14, 0.16)]
    o.append(forma(J['nome'] + '_alface', 'cilindro', p, mat('folha_alface', '#6fc23a', 0.6), vertices=12, radius=0.48, depth=0.06))
    o.append(forma(J['nome'] + '_queijo', 'cilindro', p + V((0, 0, 0.06)), mat('queijo_s', '#f6c62a', 0.5), vertices=4, radius=0.52, depth=0.05))
    for x in o:
        prende(x, J['ombro_d'])


def _pudim(J):
    b = J['raiz'].matrix_world.translation
    p = b + MAO_D + V((0, -0.9, -0.1))
    pu = forma(J['nome'] + '_pudim', 'cone', p, mat('doce_pudim', '#f0b54a', 0.25), vertices=32, radius1=0.62, radius2=0.42, depth=0.6)
    ca = forma(J['nome'] + '_calda', 'cilindro', p + V((0, 0, 0.32)), mat('doce_calda', '#7a3a10', 0.15), vertices=32, radius=0.44, depth=0.08)
    for x in (pu, ca):
        prende(x, J['ombro_d'])
    J['pudim'] = (pu, ca)


def mostra(J, meus):
    for n, j in J.items():
        if n.endswith('_tel') or n == 'teteu_tel_colete':
            _cel(j)
        if 'colete' in n or n == 'teteu_sand':
            _colete(j)
        if n == 'teteu_sand':
            _sanduiche(j)
        if n == 'teteu_pudim':
            _pudim(j)


# ---------------------------------------------------------------- ações

def junto(*fs):
    def acao(ctx, f, t):
        for a in fs:
            if a:
                a(ctx, f, t)
    return acao


def portas(lista):
    """lista = [(eixo_ou_nome, [(t, q)], lado)]: grava a abertura uma vez (no primeiro quadro do plano)."""
    feito = {}

    def acao(ctx, f, t):
        if feito:
            return
        feito[1] = True
        for e, pts, lado in lista:
            ob = C.OBJ['portas'][e] if isinstance(e, tuple) else (C.OBJ[e][0] if isinstance(C.OBJ.get(e), list) else C.OBJ[e])
            C.abre(ob, pts, lado)
    return acao


def uma_vez(fn):
    feito = {}

    def acao(ctx, f, t):
        if not feito:
            feito[1] = True
            fn(ctx)
    return acao


def pescoco(nome, pts):
    """O pescoço da Inspetora estica pelos pontos [(t, d)] (interpolado, com estirão no fim)."""
    def acao(ctx, f, t):
        J = ctx['J'].get(nome)
        if not J:
            return
        d = pts[0][1]
        for (t0, a0), (t1, a1) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / max(1e-6, t1 - t0)
                d = a0 + (a1 - a0) * (1 - (1 - u) ** 3)
                break
            if t > t1:
                d = a1
        ctx['cena'].frame_set(f)
        G20.estica_pescoco(J, d, f)
    return acao


def casa(ctx, J):
    """Onde a cabeça fica com o pescoço normal (corpo parado)."""
    tr = J['tronco']
    return J['pesc_base'].matrix_world.translation + (tr.matrix_world.to_3x3() @ V((0, 0, 1))).normalized() * 0.35


def atras_de(nome, off=(0, 2.5, 0.6)):
    """Um ponto logo atrás da cabeça de quem está fugindo (a cabeça da Inspetora persegue)."""
    return lambda ctx, f: ctx['J'][nome]['cabeca'].matrix_world.translation + V(off)


def cabeca_vai(nome, pts, sag=0.8, onda=0.15):
    """Só a cabeça da Inspetora sai do lugar, "igual o braço do Luffy" [usuário, 26/12/2026]: o corpo fica parado e o pescoço de borracha
    estica numa curva até ela. pts = [(t, alvo)], alvo = (x, y, z), 'casa' ou função (ctx, f) -> ponto (para perseguir alguém)."""
    def ponto(ctx, J, f, a):
        if a == 'casa':
            return casa(ctx, J)
        return a(ctx, f) if callable(a) else V(a)

    def acao(ctx, f, t):
        J = ctx['J'].get(nome)
        if not J:
            return
        ctx['cena'].frame_set(f)
        bpy.context.view_layer.update()
        if t <= pts[0][0]:
            p = ponto(ctx, J, f, pts[0][1])
        elif t >= pts[-1][0]:
            p = ponto(ctx, J, f, pts[-1][1])
        else:
            for (t0, a0), (t1, a1) in zip(pts, pts[1:]):
                if t0 <= t <= t1:
                    u = (t - t0) / max(1e-6, t1 - t0)
                    u = u * u * (3 - 2 * u)
                    p = ponto(ctx, J, f, a0).lerp(ponto(ctx, J, f, a1), u)
                    break
        comp = (p - J['pesc_base'].matrix_world.translation).length
        k = min(1.0, max(0.0, (comp - 1.0) / 4.0))                  # perto de casa, sem barriga nem tremida
        G20.curva_pescoco(J, p, f, sag=sag * k, onda=onda * k, t=t)
    return acao


def cabeca_monstro(t0, t1):
    def acao(ctx, f, t):
        arm = C.OBJ.get('monstro')
        if not arm:
            return
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        import monstro_porta as MP
        MP.cabeca_vira(arm, 180 * (1 - (1 - u) ** 4), f)
    return acao


def pendurado(nome, comp, sobe=None, balanco=0.25):
    """O Teteu pendurado na linha embaixo da ponta da vara; sobe = (t0, t1, quanto) quando o Kromo puxa."""
    def acao(ctx, f, t):
        J = ctx['J'].get(nome)
        if not J or 'ponta' not in C.OBJ:
            return
        p = C.OBJ['ponta']
        L = comp
        if sobe and t > sobe[0]:
            L -= sobe[2] * min(1.0, (t - sobe[0]) / (sobe[1] - sobe[0]))
        x = p.x + balanco * math.sin(t * 2.2)
        J['raiz'].location = (x, p.y, p.z - L - 5.6)
        J['raiz'].keyframe_insert('location', frame=f)
        ln = C.OBJ['linha']
        ln.location = p
        ln.scale = (1, 1, L)
        ln.keyframe_insert('location', frame=f)
        ln.keyframe_insert('scale', frame=f)
    return acao


def peixe(pts, boca):
    """O peixão do mar: pts = [(t, (x, y, z), giro_y)] e boca = [(t, graus)]."""
    def acao(ctx, f, t):
        P = C.OBJ.get('peixe')
        if not P:
            return
        for (t0, a, ra), (t1, b, rb) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / (t1 - t0)
                P['raiz'].location = V(a).lerp(V(b), u)
                P['raiz'].rotation_euler.y = ra + (rb - ra) * u
                break
        for (t0, a), (t1, b) in zip(boca, boca[1:]):
            if t0 <= t <= t1:
                P['boca'].rotation_euler.y = math.radians(a + (b - a) * (t - t0) / (t1 - t0))
        P['rabo'].rotation_euler.z = 0.4 * math.sin(t * 9)
        for o, c in ((P['raiz'], 'location'), (P['raiz'], 'rotation_euler'), (P['boca'], 'rotation_euler'), (P['rabo'], 'rotation_euler')):
            o.keyframe_insert(c, frame=f)
    return acao


BOCA = V((8.8, 0, 2.0))                    # do centro do peixão (virado para -X, escala 2,2) até a boca


def _cabeca(ctx, nome, f):
    ctx['cena'].frame_set(f)
    J = ctx['J'][nome]
    return J['pescoco'].matrix_world.translation.copy() + V((0, 0, 0.6)), J['raiz'].matrix_world.translation.copy()


def morde(nome, t0, t1, boca):
    """O peixão chega pela frente e fecha a boca na cabeça (pescoço) da Inspetora entre t0 e t1."""
    def acao(ctx, f, t):
        P = C.OBJ.get('peixe')
        if not P or nome not in ctx['J']:
            return
        h, _ = _cabeca(ctx, nome, f)
        u = min(1.0, max(0.0, (t - t0) / 0.45))
        alvo = h + BOCA
        P['raiz'].location = alvo + V((4.0, 0, -6.0)) * (1 - u)
        P['raiz'].rotation_euler.y = -0.3 * (1 - u)
        for (a, x), (b, y) in zip(boca, boca[1:]):
            if a <= t <= b:
                P['boca'].rotation_euler.y = math.radians(x + (y - x) * (t - a) / (b - a))
        for o, c in ((P['raiz'], 'location'), (P['raiz'], 'rotation_euler'), (P['boca'], 'rotation_euler')):
            o.keyframe_insert(c, frame=f)
    return acao


def leva(nome, pts):
    """O peixão desce para o mar com a Inspetora presa na boca: pts = [(t, deslocamento a partir da mordida)]."""
    est = {}

    def acao(ctx, f, t):
        P = C.OBJ.get('peixe')
        if not P or nome not in ctx['J']:
            return
        J = ctx['J'][nome]
        if 'h' not in est:
            est['h'], est['r'] = _cabeca(ctx, nome, f)
        d = V(pts[0][1])
        for (a, x), (b, y) in zip(pts, pts[1:]):
            if a <= t <= b:
                d = V(x).lerp(V(y), (t - a) / (b - a))
        P['raiz'].location = est['h'] + BOCA + d
        P['raiz'].rotation_euler.y = 0.9 * min(1.0, d.length / 20)
        J['raiz'].location = est['r'] + d
        for o, c in ((P['raiz'], 'location'), (P['raiz'], 'rotation_euler'), (J['raiz'], 'location')):
            o.keyframe_insert(c, frame=f)
    return acao


def _teteu(ctx):
    return next((J for n, J in ctx['J'].items() if n.startswith('teteu') and J['raiz'].location.x < 400), None)


CAP_CANTO = ((-3.0, 16.0), -0.5)


def _camera_em(ctx, f):
    """Onde a câmera está no quadro f (lido das chaves dela, sem trocar de quadro)."""
    cam = ctx['cena'].camera
    ad = cam.animation_data
    if not ad or not ad.action:
        return cam.matrix_world.translation.copy()
    import vale
    fcs = {fc.array_index: fc for fc in vale._fcs(ad.action) if fc.data_path == 'location'}
    if len(fcs) < 3:
        return cam.matrix_world.translation.copy()
    return V([fcs[i].evaluate(f) for i in range(3)])


def capitao_em(pos, giro, t0, t1, amarra=None, gesto=1.0, encara=True, teteu='teteu_tel_colete'):
    """O capitão (capitao_vale) em pos olhando giro, vivo: a animação dele, respiração, peso de uma perna para outra, os tiques e a cabeça que
    segue o Teteu [usuário, 26/12/2026: "O capitão ta muito parado. Ele tem que se mexer mais para parecer uma pessoa"].
    amarra = t de começo: ele vai para trás do Teteu e dá o nó da corda no colete dele (a corda passa pela cintura do Teteu e sobe até as mãos)."""
    import capitao_vale as CV
    est = {}

    def acao(ctx, f, t):
        cap = C.OBJ.get('capitao_v')
        if not cap:
            return
        T = ctx['J'].get(teteu) if amarra is not None else _teteu(ctx)   # no render inteiro há vários Teteus: o do plano vai pelo nome
        if amarra is not None:
            ctx['cena'].frame_set(f)                                    # as posições de agora (o Teteu do plano no lugar dele)
        olho = _camera_em(ctx, f) if encara else (T['cabeca'].matrix_world.translation if T else None)   # encara a câmera: o rosto aparece
        if amarra is None or T is None:
            CV.poe(cap, (pos[0], pos[1], 0), giro, f)
            CV.mexe(cap, f, t, olhar=olho, gesto=gesto)
            return
        tl = T['raiz'].matrix_world.translation
        costas = T['raiz'].matrix_world @ V((0, 1.1, 2.9))               # atrás do colete, na cintura
        d = (costas - tl).xy
        d = (d / d.length) if d.length > 1e-6 else V((0, 1))
        g_ = math.atan2(-d.x, d.y)
        if 'off' not in est:                                         # mede onde caem as mãos dele e encosta as mãos nas costas do Teteu
            CV.poe(cap, (costas.x + d.x * 3.0, costas.y + d.y * 3.0, 0), g_, f)
            CV.mexe(cap, f, t, olhar=olho, amarra=1.0, curva=0.25)
            ctx['cena'].frame_set(f)
            arm = cap['arm']
            m = (arm.matrix_world @ arm.pose.bones['CC_Base_R_Hand_083'].head + arm.matrix_world @ arm.pose.bones['CC_Base_L_Hand_055'].head) / 2
            est['off'] = V((costas.x + d.x * 3.0 - m.x, costas.y + d.y * 3.0 - m.y))
            est['mao_z'] = m.z
        u = min(1.0, max(0.0, (t - amarra) / 0.5))
        base = V((costas.x, costas.y)) + est['off'] + d * 0.25          # as mãos um tico atrás do colete: a corda fica entre os dois
        CV.poe(cap, (base.x, base.y, 0), g_, f)
        CV.mexe(cap, f, t, olhar=olho if t > amarra + 0.35 else costas, amarra=u, curva=0.25 * u)   # olha o nó e depois levanta a cara para a câmera
        _corda_nele(ctx, T, cap, f, t, amarra)
    return acao


LACO = (1.25, 1.1)


def _corda_nele(ctx, T, cap, f, t, t0):
    """A corda: um laço em volta da cintura do Teteu (no colete) e a ponta que sobe até as mãos do capitão (as duas mãos seguram)."""
    cena = ctx['cena']
    if 'corda_laco' not in C.OBJ:
        m = mat('corda_sisal', '#e2c27e', 0.8)
        cv = bpy.data.curves.new('corda_laco', 'CURVE')
        cv.dimensions, cv.bevel_depth, cv.bevel_resolution = '3D', 0.15, 4
        sp = cv.splines.new('POLY')
        sp.points.add(63)
        for i, pt in enumerate(sp.points):                           # duas voltas, uma um tico acima da outra
            a = 4 * math.pi * i / 63
            pt.co = (LACO[0] * math.cos(a), LACO[1] * math.sin(a), 0.3 * i / 63 + 0.04 * math.sin(3 * a), 1)
        laco = bpy.data.objects.new('corda_laco', cv)
        cena.collection.objects.link(laco)
        laco.data.materials.append(m)
        laco.parent = T['raiz']
        laco.location = (0, 0, 2.6)                                 # em volta do colete, embaixo (aparece de frente)
        cp = bpy.data.curves.new('corda_ponta', 'CURVE')
        cp.dimensions, cp.bevel_depth, cp.bevel_resolution = '3D', 0.14, 4
        sp = cp.splines.new('BEZIER')
        sp.bezier_points.add(2)
        ponta = bpy.data.objects.new('corda_ponta', cp)
        cena.collection.objects.link(ponta)
        ponta.data.materials.append(m)
        for o in (laco, ponta):
            o.hide_render = True
            o.keyframe_insert('hide_render', frame=1)
            o.hide_render = False
            o.keyframe_insert('hide_render', frame=C.f_de(t0))
        C.OBJ['corda_laco'], C.OBJ['corda_ponta'] = laco, ponta
    cena.frame_set(f)
    arm = cap['arm']
    pb = arm.pose.bones
    mao = (arm.matrix_world @ pb['CC_Base_R_Hand_083'].tail + arm.matrix_world @ pb['CC_Base_L_Hand_055'].tail) / 2
    ml = T['raiz'].matrix_world.inverted() @ mao                   # o nó fica no ponto do laço mais perto das mãos dele
    an = math.atan2(ml.y / LACO[1], ml.x / LACO[0])
    no = T['raiz'].matrix_world @ V((LACO[0] * math.cos(an), LACO[1] * math.sin(an), 2.75 + 0.15))
    ponta = C.OBJ['corda_ponta']
    pts = ponta.data.splines[0].bezier_points
    meio = (no + mao) / 2 - V((0, 0, 0.35))
    for i, c in enumerate((no, meio, mao)):
        pts[i].co = c
        pts[i].handle_left_type = pts[i].handle_right_type = 'AUTO'
        pts[i].keyframe_insert('co', frame=f)


def cai(nome, t0, t1, ang=-1.45, levanta=None):
    """O boneco cai de cara (gira o corpo inteiro para a frente, em volta dos pés) entre t0 e t1; levanta = (t2, t3) para ficar de pé de novo."""
    def acao(ctx, f, t):
        J = ctx['J'].get(nome)
        if not J:
            return
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0))) ** 2
        if levanta and t > levanta[0]:
            u *= 1 - min(1.0, (t - levanta[0]) / (levanta[1] - levanta[0]))
        J['raiz'].rotation_euler.x = ang * u
        J['raiz'].keyframe_insert('rotation_euler', index=0, frame=f)
    return acao


def _boca_rot(rot_y):
    """O deslocamento da boca girado junto com o peixão (ele inclina o focinho)."""
    c, sn = math.cos(rot_y), math.sin(rot_y)
    return V((BOCA.x * c + BOCA.z * sn, 0, -BOCA.x * sn + BOCA.z * c))


def peixe_vem(nome, t0, t1):
    """O peixão sobe do mar num arco e chega com a boca aberta na cabeça da Inspetora no fim do plano."""
    def acao(ctx, f, t):
        P = C.OBJ.get('peixe')
        if not P or nome not in ctx['J']:
            return
        h, _ = _cabeca(ctx, nome, f)
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        e = 1 - (1 - u) ** 2
        rot = -0.7 * (1 - e)
        alvo = h + _boca_rot(rot)
        P['raiz'].location = alvo + V((6.0, 0, -26.0)) * (1 - e) + V((0, 0, 5.0 * math.sin(math.pi * u) * (1 - u)))
        P['raiz'].rotation_euler.y = rot
        P['boca'].rotation_euler.y = math.radians(42)
        P['rabo'].rotation_euler.z = 0.5 * math.sin(t * 12)
        for o, c in ((P['raiz'], 'location'), (P['raiz'], 'rotation_euler'), (P['boca'], 'rotation_euler'), (P['rabo'], 'rotation_euler')):
            o.keyframe_insert(c, frame=f)
    return acao


def arrasta(nome, t0):
    """O peixão mergulha com a cabeça dela na boca: primeiro o pescoço de borracha estica e verga para o mar, depois o corpo é puxado por cima
    da amurada, tombando, e os dois somem na água. O peixão segue a cabeça dela o tempo todo (sem teleporte, sem corpo duro)."""
    est = {}

    def acao(ctx, f, t):
        P, J = C.OBJ.get('peixe'), ctx['J'].get(nome)
        if not P or not J:
            return
        ctx['cena'].frame_set(f)
        if 'h0' not in est:
            est['h0'] = J['pescoco'].matrix_world.translation.copy()
        u1 = min(1.0, max(0.0, (t - t0) / 0.9))                    # o pescoço estica e verga para o mar (o corpo ainda parado)
        u2 = min(1.0, max(0.0, (t - t0 - 0.9) / 1.2))              # só no fim o corpo é arrancado
        e1, e2 = 1 - (1 - u1) ** 2, u2 * u2
        J['raiz'].location = (INSP2[0] + 11.0 * e2, INSP2[1], -18.0 * e2 * e2 + 1.5 * math.sin(math.pi * u2))
        J['raiz'].rotation_euler = (1.3 * u2, 0, CAI)
        J['raiz'].keyframe_insert('location', frame=f)
        J['raiz'].keyframe_insert('rotation_euler', frame=f)
        cab = est['h0'] + V((4.0, 0, -9.0)) * e1 + V((7.0, 0, -9.0)) * e2
        G20.curva_pescoco(J, cab, f, sag=1.5 * (1 - e2), onda=0.3 * (1 - u1), t=t)
        h, _ = _cabeca(ctx, nome, f)
        rot = 0.9 * max(u1 * 0.6, u2)
        P['raiz'].location = h + _boca_rot(rot)
        P['raiz'].rotation_euler.y = rot
        P['boca'].rotation_euler.y = math.radians(4)
        P['rabo'].rotation_euler.z = 0.6 * math.sin(t * 14)
        for o, c in ((P['raiz'], 'location'), (P['raiz'], 'rotation_euler'), (P['boca'], 'rotation_euler'), (P['rabo'], 'rotation_euler')):
            o.keyframe_insert(c, frame=f)
    return acao


def segura_vara(nome, lado=1.5, mao=(1.9, 2.8)):
    """O Kromo segura a vara de verdade [regra das ações reais]: fica do lado da vara (y = lado), olhando para o mar, com a mão direita
    no ponto da vara que está na altura da mão (mao = quanto a mão fica à frente e no alto)."""
    def acao(ctx, f, t):
        J, b, p = ctx['J'].get(nome), C.OBJ.get('vara_base'), C.OBJ.get('ponta')
        if not J or b is None:
            return
        u = (mao[1] - b.z) / max(1e-3, p.z - b.z)
        x = b.x + u * (p.x - b.x) - mao[0]
        J['raiz'].location = (x, b.y + lado, 0.0)
        J['raiz'].keyframe_insert('location', frame=f)
    return acao


def peixe_fundo():
    """O peixão fica escondido no fundo do mar até pular."""
    def acao(ctx, f, t):
        P = C.OBJ.get('peixe')
        if P:
            P['raiz'].location = (30, 0, -60)
            P['raiz'].keyframe_insert('location', frame=f)
    return acao


def sombra(t0, t1, a0, a1):
    def acao(ctx, f, t):
        s = C.OBJ.get('sombra')
        if s is None:
            return
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        s.default_value = a0 + (a1 - a0) * u
        s.keyframe_insert('default_value', frame=f)
    return acao


def segue_peixe(nome, desde, dz=-3.0):
    """A Inspetora vai junto com o peixão (abocanhada pelo pescoço)."""
    def acao(ctx, f, t):
        J, P = ctx['J'].get(nome), C.OBJ.get('peixe')
        if not J or not P or t < desde:
            return
        J['raiz'].location = P['raiz'].location + V((-19.5, 0, -11.0))
        J['raiz'].keyframe_insert('location', frame=f)
    return acao


def abre_cadeados(tempos):
    """Três chaves, três cadeados (modelo pronto): a chave aparece enfiada, e o cadeado aberto cai da porta, girando."""
    feito = {}

    def acao(ctx, f, t):
        if feito:
            return
        feito[1] = True
        for (r, alca, chave_), tk in zip(C.OBJ['cadeados'], tempos):
            z0, g0 = r.location.z, r.rotation_euler.copy()
            r.keyframe_insert('location', frame=C.f_de(tk + 0.2))
            r.keyframe_insert('rotation_euler', frame=C.f_de(tk + 0.2))
            for k in range(1, 8):
                u = k / 7
                r.location.z = z0 - (z0 - 0.4) * u * u
                r.rotation_euler = (g0.x + 1.2 * u, g0.y + 0.8 * u, g0.z)
                r.keyframe_insert('location', frame=C.f_de(tk + 0.2 + 0.35 * u))
                r.keyframe_insert('rotation_euler', frame=C.f_de(tk + 0.2 + 0.35 * u))
        tr = C.OBJ.get('tranca')
        if tr:                                                              # sem cadeados, a barra cai e a porta pode abrir
            z0 = tr.location.z
            tr.keyframe_insert('location', frame=C.f_de(tempos[-1] + 0.4))
            for k in range(1, 7):
                u = k / 6
                tr.location.z = z0 - (z0 - 0.3) * u * u
                tr.rotation_euler.x = 0.25 * u
                tr.keyframe_insert('location', frame=C.f_de(tempos[-1] + 0.4 + 0.3 * u))
                tr.keyframe_insert('rotation_euler', frame=C.f_de(tempos[-1] + 0.4 + 0.3 * u))
    return acao


def saida_abre(t0, t1):
    def acao(ctx, f, t):
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        for k, e in enumerate(C.OBJ['saida']):
            e.rotation_euler.z = (1 if k else -1) * math.radians(95) * (1 - (1 - u) ** 2)
            e.keyframe_insert('rotation_euler', index=2, frame=f)
    return acao


def toca(t0, t1):
    return uma_vez(lambda ctx: C.toca('sinal', t0, t1))


def splash(t0):
    return uma_vez(lambda ctx: C.splash(t0, (33, 0, -12)))


def pudim_aparece(t0):
    def acao(ctx, f, t):
        J = ctx['J'].get('teteu_pudim')
        if J and 'pudim' in J:
            for o in J['pudim']:
                o.scale = (1, 1, 1) if t >= t0 else (0.001, 0.001, 0.001)
                o.keyframe_insert('scale', frame=f)
    return acao


# ---------------------------------------------------------------- lugares que os planos usam

E3 = [V((x, 8.0, 0)) for x, _ in C.SALA3['portas']]            # as três portas da sala
PN, PB, PM = C.em_porta(*C.NEVE), C.em_porta(*C.BOLAS), C.em_porta(*C.MONSTRO)
PV, PA, PF = C.em_porta(*C.VERMELHA), C.em_porta(*C.AZUL), C.em_porta(*C.AZUL_FIM)
SY = C.SAIDA_Y
BAN = C.BANHEIRO
KP = V((2.0, 20.0, 0))                                          # onde o Kromo fica nas ligações (no salão, encostado numa porta)
PONTA = V((24.0, 0, 15.5))                                     # a ponta da vara (aproximada; a de verdade vem do modelo)
TETEU_AR = PONTA - V((0, 0, 9.0))
RAIL = V((13.0, 0, 0))
INSP2 = (12.6, -5.0)                                            # a Inspetora na amurada, longe da vara (que fica em y = 0) [usuário, 26/12/2026]
SOB_TETEU = lambda ctx, f: V((C.OBJ['ponta'].x - 0.4, C.OBJ['ponta'].y, 2.2))   # a cabeça passa por baixo do Teteu pendurado

def agita(t0, t1, base=None, passo=0.2, alto=2.4, baixo=1.0, cab=0.12, vira=0.35, semente=0):
    """Os braços para cima e para baixo, um de cada vez, e a cabeça que vira de um lado para o outro: o desespero vivo da abertura
    [usuário, 26/12/2026: "as expressões deles são mais exageradas e os personagens são mais vivos e movimentam mais. Coloque so nesse começo"]."""
    import random as _r
    r = _r.Random(semente)
    out, t, k = [], t0, 0
    while t < t1:
        a, b = (alto, baixo) if k % 2 == 0 else (baixo, alto)
        out.append(g(t, **(base or {}), ombro_d=a + r.uniform(-0.3, 0.3), ombro_e=b + r.uniform(-0.3, 0.3), abre_d=0.7 + r.uniform(0, 0.5),
                     abre_e=0.7 + r.uniform(0, 0.5), cab=r.uniform(-cab, cab), vira=(vira if k % 2 else -vira) + r.uniform(-0.1, 0.1),
                     tronco=r.uniform(-0.15, 0.05)))
        t += passo * r.uniform(0.8, 1.2)
        k += 1
    return out


def susto(t, base=None):
    """O tranco do susto: o corpo vai para trás e os braços voam para cima."""
    return [g(t, **(base or {}), tronco=-0.45, ombro_d=2.6, ombro_e=2.6, abre_d=1.1, abre_e=1.1, cab=0.25)]


CHAO = float(os.environ.get('S20_CHAO', '-1.7'))                 # sentado no chão: o corpo desce até o quadril encostar
CHAO_CARA = 4.3 + CHAO                                          # a altura da cara sentado

def _lugares_escola():
    """Onde cada aluno senta: 3 em cada um dos 4 bancos (lado -X) e o resto no chão, encostado nos armários do outro lado."""
    banco = [(-5.6, y + dy) for y in (-22, -12, 2, 14) for dy in (-2.0, 0.0, 2.0)]
    chao = [(5.6, y) for y in (-25.0, -22.0, -19.0, -16.0, -13.0, -10.0, -1.0, 2.0, 5.0, 8.0, 11.0, 14.0)]
    import random as _r
    r = _r.Random(20)
    nomes = list(ALUNOS)
    r.shuffle(nomes)
    return [(n, p, 'banco') for n, p in zip(nomes[:12], banco)] + [(n, p, 'chao') for n, p in zip(nomes[12:], chao)]


LUGARES_ESCOLA = _lugares_escola()


def turma(senta=None, caras=('choque',)):
    """A escola inteira. senta = t em que todos sentam juntos (com uma diferença de até 0,15 s); None = já sentados."""
    import random as _r
    r = _r.Random(7)
    out = {}
    for k, (n, (x, y), onde) in enumerate(LUGARES_ESCOLA):
        giro = CAI if onde == 'banco' else CAI + PI                       # de frente para o meio do corredor
        z = 0.0 if onde == 'banco' else CHAO
        cara = [(0, caras[k % len(caras)])]
        if senta is None:
            out[n] = ator(em((x, y), giro), z=z, cara=cara, gestos=[g(-1, **SENTA)])
        else:
            ts = senta + r.uniform(0, 0.15)
            out[n] = ator(em((x, y), giro), z=0.0, cara=cara, gestos=[g(-1), g(ts, **SENTA)])
            if onde == 'chao':
                TS_CHAO[n] = (x, y, ts)
    return out


TS_CHAO = {}


def desce_chao(ctx, f, t):
    """Quem senta no chão desce o corpo junto com as pernas dobrando (o quadril encosta no chão), sem afundar antes."""
    for n, (x, y, ts) in TS_CHAO.items():
        J = ctx['J'].get(n)
        if not J:
            continue
        u = min(1.0, max(0.0, (t - ts) / 0.3))
        J['raiz'].location = (x, y, CHAO * (3 * u * u - 2 * u * u * u))
        M.chave(J['raiz'], 'location', f)


H = [
    # 1. a sala das três portas --------------------------------------------------------
    # a abertura como a do Jake's World: a reação primeiro, depois o relógio [usuário, 26/12/2026: "O começo tem que ser a reação do Kromo e dos
    # amigos e depois ir para o relógio. Faça igual a introdução do vídeo referência do Jake's world"]: close na cara do Kromo acordando no chão, o
    # olho arregala, a câmera recua e mostra o Léo e o Teteu acordando do lado; depois, de trás deles, as três portas; depois o relógio (P02).
    # 26/12/2026, refeito [usuário: "O começo tá muito falso a movimentação deles. Deixe a movimentação dos personagens normal, mas coloque
    # expressões de dúvida neles. Como se tivessem tentando entender o que está acontecendo. Olhando uns para os outros"; "Eu quero que o
    # espectador fique intrigado querendo entender o q está acontecendo"]: acordam, olham em volta e se olham, com cara de "hã?".
    # 26/12/2026, 4ª versão [usuário: "Não consegui chamar a atenção no começo. Preciso mudar os 5 primeiros segundo e as primeiras cenas de um jeito
    # que impacte o espectador de cara. Eu quero que a câmera comece dentro da porta B (que é a do meio) e vá saindo. Quando sair a ponto de ver a
    # porta, a porta vai fechar de repente e a câmera vai virar bruscamente para os meninos assustados. Dentro da porta eu quero um olho gigante
    # assustador se mexendo"]: P01 de dentro da porta B, de frente para o olho (cenarios20: olho_porta), recuando até a porta aparecer inteira; ela
    # bate (1,38–1,50 s) e a câmera vira num chicote para os três, sentados no chão, que levam o susto virados para a porta. Depois o cronômetro.
    plano(0.0, 1.0, 'sala3', [(0.0, 6.6, 3.4), (0.0, 2.6, 3.6)], [(0.0, 11.4, 3.4), (0.0, 9.0, 3.5)], (30, 20), (0, 0), 220, 0, clima='sala', nome='P01 o olho na porta B',
          entra=False),
    # a mão dele agarra a borda da porta e fecha [usuário, 26/12/2026: "eu quero que ele feche a porta com a mão dele"; "Ele agarra a porta e fecha"]:
    # close do lado da sala, na borda solta da porta aberta; os dedos gigantes dão a volta na borda, puxam e a porta bate
    plano(1.02, 1.47, 'sala3', [(-4.7, 6.2, 3.8), (-4.4, 5.9, 3.7)], [(-2.0, 4.8, 3.4), (-1.9, 5.0, 3.4)], (30, 34), (0, 0), 220, 1, clima='sala', nome='P01c a mao fecha a porta',
          entra=False, soco=[(1.50, 0.09)], treme=0.004),
    plano(1.49, 2.98, 'sala3', [(1.2, 3.9, 3.1), (0.8, 3.4, 3.3)], [(0.0, -1.0, 2.2), (0.0, -1.0, 2.3)], (18, 20), (0, 0), 220, 1, clima='sala', nome='P01b o susto',
          curva='bate', treme=0.012,
          quem=dict(kromo=ator(em((0, -1.2), PI + 0.1), z=CHAO, cara=[(0, 'choque'), (2.2, 'panico')], olha=[(0, 0, 10)], treme=0.025,
                               gestos=[g(-1, **SENTA, tronco=-0.45, ombro_d=1.9, ombro_e=1.9, abre_d=0.8, abre_e=0.8, cab=0.2), g(2.1, **SENTA, tronco=-0.25, ombro_d=1.2, ombro_e=1.2, abre_d=0.5, abre_e=0.5)]),
                    leo=ator(em((-3.4, -0.4), PI + 0.45), z=CHAO, cara=[(0, 'choque'), (2.3, 'panico')], treme=0.02,
                             gestos=[g(-1, **SENTA, tronco=-0.4, ombro_e=2.2, abre_e=0.6, ombro_d=0.9, cab=0.15), g(2.2, **SENTA, tronco=-0.3, ombro_e=1.4, ombro_d=0.6)]),
                    teteu=ator(em((3.4, -0.4), PI - 0.45), z=CHAO, cara=[(0, 'grito'), (2.4, 'panico')], treme=0.03,
                               gestos=[g(-1, **SENTA, tronco=-0.5, ombro_d=2.6, ombro_e=2.6, abre_d=1.0, abre_e=1.0, cab=0.25), g(2.3, **SENTA, tronco=-0.35, ombro_d=1.5, ombro_e=1.5, abre_d=0.6, abre_e=0.6)]))),
    plano(3.0, 4.66, 'sala3', [(1.6, 1.0, 8.0), (0.8, 2.4, 8.5)], [(0, 7.5, 9.1), (0, 7.5, 9.1)], (26, 30), (-4, 4), 120, 0, clima='sala', nome='P02 o cronometro correndo', soco=[(3.5, 0.06)]),     # sem chicote: o giro passava pelo teto branco [usuário, 26/12]
    plano(4.69, 7.94, 'sala3', [(8.0, -7.5, 4.6), (7.0, -6.0, 4.8)], [(-6.0, 0.5, 4.2), (-6.0, -0.5, 4.6)], (18, 20), (0, 0), 220, 1, clima='sala', nome='P03 a voz', soco=[(6.61, 0.05)], entra=False,
          quem=dict(kromo=ator(em((0, -1.2), 0), cara=[(0, 'uau'), (6.6, 'choque')], gestos=[g(-1, cab=-0.35), g(6.6, cab=0, ombro_d=0.6, ombro_e=0.6)], olha=[(4.7, 0, 40), (6.6, 0, 0)]),
                    leo=ator(em((-3.4, -0.4), 0.3), cara=[(0, 'desconfiado'), (6.8, 'esperto')], gestos=[g(-1, cab=-0.35), g(6.8, cab=0)]),
                    teteu=ator(em((3.4, -0.4), -0.3), cara=[(0, 'uau'), (6.7, 'choque')], gestos=[g(-1, cab=-0.4), g(6.7, cab=0)], treme=0.01))),
    plano(7.95, 12.08, 'sala3', [(-5.5, -9.0, 4.6), (-4.0, -7.0, 4.4)], [(3.5, 6.0, 3.6), (5.2, 7.5, 3.6)], (22, 24), (0, 0), 220, 1, clima='sala', nome='P04 cruzeiro', soco=[(10.4, 0.06)],
          acao=uma_vez(lambda ctx: C.abre(C.OBJ['sala_portas'][2], [(8.4, 0.0), (8.9, 0.95)], -1)),
          quem=dict(teteu=ator(trilha=anda((3.4, -0.4), (5.2, 9.6), 10.6, 12.0), cara=[(0, 'uau'), (9.3, 'empolgado'), (10.4, 'guloso')], fala=(10.4, 12.07),
                               gestos=[g(-1), g(10.4, **GRITA), g(11.0, **CORRE)], olha=[(8.4, 30, 0), (9.6, 0, 0)]),
                    kromo=ator(em((-1.0, -1.2), 0.4), cara=[(0, 'uau'), (10.6, 'choque')]),
                    leo=ator(em((-3.4, -0.4), 0.6), cara=[(0, 'desconfiado')]))),
    plano(12.10, 12.73, 'sala3', [(6.5, 2.0, 3.6), (6.2, 2.5, 3.6)], [(5.2, 8.0, 3.4), (5.2, 8.0, 3.4)], (24, 28), (0, 0), 200, 1, clima='sala', nome='P05 sumiu', soco=[(12.3, 0.08)],
          acao=uma_vez(lambda ctx: C.abre(C.OBJ['sala_portas'][2], [(12.1, 0.95), (12.28, 0.0)], -1))),
    plano(12.75, 16.57, 'sala3', [(-1.5, 2.5, 4.4), (-1.8, 3.2, 4.4)], [(-5.2, 7.2, 4.4), (-5.2, 7.0, 4.4)], (26, 30), (0, 0), 220, 1, clima='sala', nome='P06 so uma escola',
          quem=dict(leo=ator(trilha=[(0, -5.2, 6.9, FRENTE), (14.6, -5.2, 6.9, FRENTE), (14.9, -5.2, 6.9, FRENTE - 2.4)], cara=[(0, 'desconfiado'), (14.74, 'esperto')], fala=(14.74, 16.55),
                              gestos=[g(-1, cab=0.0, tomba=0.35), g(14.7, tomba=0, ombro_e=1.6, abre_e=0.3)]))),
    plano(16.59, 17.45, 'sala3', [(-1.0, -4.5, 4.4), (-1.0, -4.0, 4.4)], [(-1.5, 4.0, 4.6), (-1.5, 4.0, 4.6)], (30, 34), (0, 0), 220, 1, clima='sala', nome='P07 espera',
          quem=dict(kromo=ator(em((-1.5, 4.2), 0.3), cara=[(0, 'choque')], fala=(16.59, 17.43), gestos=[g(-1, ombro_d=1.6, abre_d=0.2)]))),
    plano(17.51, 20.03, 'sala3', [(5.5, -6.0, 5.0), (4.5, -5.0, 5.0)], [(-1.5, 6.0, 3.2), (-2.0, 7.0, 3.2)], (22, 24), (0, 0), 220, 1, clima='sala', nome='P08 empurrou', soco=[(18.2, 0.07)],
          acao=junto(uma_vez(lambda ctx: (C.abre(C.OBJ['sala_portas'][1], [(17.6, 0.0), (18.0, 0.95), (19.4, 0.95), (19.6, 0.0)], -1),
                                          C.abre(C.OBJ['sala_portas'][0], [(19.0, 0.0), (19.3, 0.95), (19.9, 0.95)], -1))),
                     cai('kromo', 18.25, 18.7)),
          quem=dict(kromo=ator(trilha=[(0, -1.5, 4.2, 0.3), (18.15, -1.5, 4.2, 0.3), (18.9, 0.0, 9.8, 0.3)], cara=[(0, 'choque'), (18.2, 'choque2')], gestos=[g(-1), g(18.2, **GRITA)]),
                    leo=ator(trilha=[(0, -3.2, 3.6, FRENTE - 0.9), (18.1, -2.0, 4.0, FRENTE - 0.9), (18.6, -2.4, 4.2, FRENTE + 0.6), (19.1, -4.0, 6.5, FRENTE), (19.8, -5.2, 9.8, FRENTE)],
                             cara=[(0, 'esperto'), (18.3, 'travesso')], gestos=[g(-1), g(18.0, ombro_d=1.7, ombro_e=1.7), g(18.5, **CORRE)]))),
    # 2. o salão -------------------------------------------------------------------------
    plano(20.07, 22.49, 'salao', [(0.5, 1.0, 9.5), (0.3, 3.0, 6.0)], [(0, 14, 1.5), (0, 40, 3.0)], (20, 22), (0, 0), 220, 1, clima='salao', nome='P09 salao sem fim', soco=[(20.3, 0.07)],
          acao=cai('kromo', 20.0, 20.07, -1.45, levanta=(20.9, 21.6)),
          quem=dict(kromo=ator(em((0, 7.5), FRENTE), cara=[(0, 'tonto'), (21.3, 'uau')], gestos=[g(-1, ombro_d=2.6, ombro_e=2.6), g(21.0)]))),
    plano(22.59, 23.61, 'salao', [(5.5, 12, 3.2), (5.5, 22, 3.6)], [(-13, 16, 3.4), (-13, 26, 3.4)], (22, 22), (0, 0), 0, 1, clima='salao', nome='P10 todas as cores'),
    plano(23.63, 27.37, 'salao', [(0.0, 18, 5.0), (0.0, 96, 5.5)], [(0, SY, 6), (0, SY, 6)], (20, 26), (0, 0), 0, 1, clima='salao', nome='P11 a saida', soco=[(26.67, 0.08)]),
    plano(27.39, 28.89, 'salao', [(-1.5, SY - 7.5, 6.3), (-0.8, SY - 6.0, 6.3)], [(0, SY - 0.6, 6.3), (0, SY - 0.6, 6.3)], (24, 28), (0, 0), 300, 1, clima='salao', nome='P12 tres fechaduras',
          ),
    plano(28.91, 30.33, 'salao', [(1.5, SY - 10.0, 6.0), (1.0, SY - 8.5, 6.6)], [(0, SY - 1.0, 10.2), (0, SY - 1.0, 10.4)], (24, 28), (0, 0), 200, 1, clima='salao', nome='P13 uma hora',
          quem=dict(kromo=ator(em((1.6, SY - 5.0), FRENTE), cara=[(0, 'desconfiado')], gestos=[g(-1, cab=-0.3)]))),
    plano(30.39, 31.70, 'salao', [(-4.0, PN.y - 8, 4.5), (-6.0, PN.y - 5.5, 4.4)], [(PN.x - 1, PN.y, 3.0), (PN.x - 2, PN.y, 3.0)], (22, 24), (0, 0), 220, 1, clima='salao', nome='P14 abrir porta',
          quem=dict(kromo=ator(trilha=anda((1.0, PN.y - 5), PN, 30.4, 31.5), cara=[(0, 'desconfiado'), (31.3, 'psiu')], gestos=[g(-1), g(31.4, ombro_e=1.4)]))),
    plano(31.70, 32.89, 'salao', [(PN.x + 3.2, PN.y - 0.6, 5.2), (PN.x + 2.6, PN.y - 0.6, 5.0)], [(PN.x - 14, PN.y - 5.0, 2.8), (PN.x - 14, PN.y - 5.5, 2.8)], (20, 22), (0, 0), 220, 1, clima='salao', nome='P15 neve',
          acao=portas([(C.NEVE, [(31.75, 0.0), (32.10, 0.95)], 1)]),
          quem=dict(kromo=ator(em(PN + V((0.2, 2.0, 0)), -CAI + 0.5), cara=[(0, 'uau'), (32.2, 'choque')], gestos=[g(-1, ombro_e=1.3), g(32.1, ombro_d=0.8, ombro_e=0.8)], treme=0.02))),
    plano(32.91, 34.73, 'salao', [(PB.x + 5.0, PB.y - 2.4, 4.6), (PB.x + 4.4, PB.y - 2.1, 4.4)], [(PB.x - 14, PB.y + 0.3, 2.2), (PB.x - 14, PB.y + 0.3, 2.2)], (20, 22), (0, 0), 220, 1, clima='salao', nome='P16 a privada no campo',
          acao=portas([(C.BOLAS, [(32.95, 0.0), (33.30, 0.95)], 1)]),
          quem=dict(kromo=ator(em(PB + V((0.2, 2.0, 0)), -CAI + 0.5), cara=[(0, 'uau'), (33.2, 'desconfiado'), (34.0, 'tonto')], fala=(32.89, 34.73),
                               gestos=[g(-1, ombro_e=1.3), g(33.4, tomba=0.35, ombro_d=1.9, abre_d=0.3)]))),
    plano(34.75, 35.45, 'salao', [(7.0, PM.y - 1.4, 6.2), (7.4, PM.y - 1.2, 6.1)], [(21.0, PM.y, 4.6), (21.0, PM.y, 4.6)], (26, 30), (0, 0), 120, 1, clima='salao', nome='P17 a terceira',
          acao=junto(portas([(C.MONSTRO, [(34.78, 0.0), (34.98, 0.9)], 1)]), cabeca_monstro(35.05, 35.32)),
          quem=dict(kromo=ator(em(PM + V((0.6, 1.5, 0)), CAI + 0.5), cara=[(0, 'desconfiado'), (35.3, 'choque2')], gestos=[g(-1, ombro_d=1.3)]))),
    plano(35.47, 36.57, 'salao', [(PM.x - 6.0, PM.y - 2.0, 3.8), (PM.x - 5.0, PM.y - 1.6, 3.8)], [(PM.x, PM.y, 3.8), (PM.x, PM.y, 3.8)], (26, 30), (0, 0), 220, 1, clima='salao', nome='P18 fechei', soco=[(35.6, 0.08)],
          acao=junto(portas([(C.MONSTRO, [(35.47, 0.9), (35.60, 0.0)], 1)]), cabeca_monstro(35.05, 35.32)),
          quem=dict(kromo=ator(em(PM + V((-0.6, 0, 0)), -CAI), cara=[(0, 'choque2'), (36.0, 'grito2')], gestos=[g(-1, ombro_d=0.5, ombro_e=0.5), g(35.6, ombro_d=0.9, ombro_e=0.9, abre_d=0.7, abre_e=0.7)], treme=0.035))),
    # 3. as ligações ----------------------------------------------------------------------
    plano(36.59, 38.48, 'salao', [(KP.x + 2.5, KP.y - 5.5, 4.4), (KP.x + 2.2, KP.y - 4.5, 4.4)], [(KP.x, KP.y, 4.4), (KP.x, KP.y, 4.4)], (28, 32), (0, 0), 220, 1, clima='salao', nome='P19 liguei leo',
          quem=dict(kromo_tel=ator(em(KP, 0.3), cara=[(0, 'desconfiado'), (37.35, 'neutro')], fala=(37.35, 38.47), gestos=[g(-1, ombro_d=1.2), g(36.9, **TEL)]))),
    plano(38.50, 42.41, 'escola', [(BAN.x + 1.0, BAN.y - 1.5, 4.3), (BAN.x + 1.0, BAN.y - 0.5, 4.3)], [(BAN.x + 1.0, BAN.y + 3.4, 4.3), (BAN.x + 1.0, BAN.y + 3.4, 4.3)], (28, 32), (0, 0), 220, 1, clima='dentro', nome='P20 a regra',
          quem=dict(leo_tel=ator(em(BAN + V((1.0, 3.0, 0)), 0), cara=[(0, 'psiu'), (40.0, 'esperto')], fala=(38.50, 42.39), gestos=[g(-1, **TEL)], olha=[(39.0, 30, 0), (40.5, -30, 0), (41.5, 0, 0)]))),
    plano(42.43, 43.21, 'salao', [(KP.x - 2.0, KP.y - 4.0, 4.6), (KP.x - 1.8, KP.y - 3.6, 4.6)], [(KP.x, KP.y, 4.4), (KP.x, KP.y, 4.4)], (32, 34), (0, 0), 220, 1, clima='salao', nome='P21 quem ta de pe',
          quem=dict(kromo_tel=ator(em(KP, 0.3), cara=[(0, 'desconfiado')], fala=(42.43, 43.19), gestos=[g(-1, **TEL)]))),
    plano(43.23, 46.17, 'escola', [(-5.5, -2.0, 3.6), (-5.0, -0.5, 3.8)], [(0.5, 12.0, 5.2), (1.6, 6.5, 4.8)], (20, 24), (0, 0), 160, 1, clima='dentro', nome='P22 a inspetora estica', soco=[(45.55, 0.07)],
          acao=cabeca_vai('inspetora', [(43.2, 'casa'), (44.0, 'casa'), (45.3, atras_de('al1', (0, 2.3, 0.4)))]),
          quem=dict(inspetora=ator(em((0, 16), 0), cara=[(0, 'rigida'), (45.55, 'maldoso')], gestos=[g(-1)]),
                    al1=ator(em((2.5, 4.0), PI), cara=[(0, 'neutro'), (44.6, 'choque')], gestos=[g(-1), g(45.0, **GRITA)], treme=0.02),
                    al2=ator(em((-6.4, -11.0), CAI + PI), cara=[(0, 'choque')], gestos=[g(-1, **SENTA)]))),
    plano(46.19, 47.13, 'salao', [(KP.x + 2.0, KP.y - 4.0, 4.4), (KP.x + 1.8, KP.y - 3.6, 4.4)], [(KP.x, KP.y, 4.4), (KP.x, KP.y, 4.4)], (32, 34), (0, 0), 220, 1, clima='salao', nome='P23 ta sentado',
          quem=dict(kromo_tel=ator(em(KP, 0.3), cara=[(0, 'desconfiado')], fala=(46.19, 47.11), gestos=[g(-1, **TEL)]))),
    plano(47.14, 48.25, 'escola', [(BAN.x + 0.5, BAN.y - 0.8, 4.4), (BAN.x + 0.8, BAN.y - 0.2, 4.4)], [(BAN.x + 1.0, BAN.y + 3.4, 4.3), (BAN.x + 1.0, BAN.y + 3.4, 4.3)], (32, 36), (0, 0), 220, 1, clima='dentro', nome='P24 banheiro',
          quem=dict(leo_tel=ator(em(BAN + V((1.0, 3.0, 0)), 0), cara=[(0, 'esperto'), (47.9, 'travesso')], fala=(47.14, 48.23), gestos=[g(-1, **TEL)]))),
    plano(48.27, 50.17, 'salao', [(KP.x - 2.4, KP.y - 5.0, 4.6), (KP.x - 2.0, KP.y - 4.2, 4.5)], [(KP.x, KP.y, 4.4), (KP.x, KP.y, 4.4)], (28, 32), (0, 0), 220, 1, clima='salao', nome='P25 liguei teteu',
          quem=dict(kromo_tel=ator(em(KP, -0.3), cara=[(0, 'cansado'), (49.15, 'neutro')], fala=(49.15, 50.15), gestos=[g(-1, ombro_d=1.2), g(48.5, **TEL)]))),
    plano(50.23, 51.45, 'navio', [(-760, 180, 40), (-740, 190, 36)], [(-900, 400, 8), (-900, 400, 8)], (30, 34), (0, 0), 0, 1, clima='mar', nome='P26 o cruzeiro'),
    plano(51.47, 55.21, 'navio', [(9.0, -9.0, 4.6), (9.5, -7.8, 4.5)], [(12.0, -3.0, 4.2), (12.0, -3.0, 4.2)], (28, 32), (0, 0), 220, 1, clima='mar', nome='P27 concurso de pesca', soco=[(54.2, 0.05)],
          quem=dict(teteu_tel=ator(em((12.0, -3.0), -0.6), cara=[(0, 'riso'), (53.5, 'guloso')], fala=(50.23, 55.19), gestos=[g(-1, **TEL)])),
          acao=capitao_em((14.2, 3.2), -0.39, 51.47, 55.21)),
    plano(55.23, 56.17, 'salao', [(KP.x + 2.0, KP.y - 4.0, 4.4), (KP.x + 1.8, KP.y - 3.6, 4.4)], [(KP.x, KP.y, 4.4), (KP.x, KP.y, 4.4)], (32, 34), (0, 0), 220, 1, clima='salao', nome='P28 qual o perigo',
          quem=dict(kromo_tel=ator(em(KP, -0.3), cara=[(0, 'desconfiado')], fala=(55.23, 56.15), gestos=[g(-1, **TEL)]))),
    plano(56.19, 59.05, 'navio', [(4.0, -9.0, 5.0), (4.6, -8.0, 5.0)], [(11.0, 0.5, 7.0), (11.0, 0.5, 7.5)], (22, 24), (0, 0), 220, 1, clima='mar', nome='P29 o capitao e um amor',
          quem=dict(teteu_tel_colete=ator(em((12.0, -3.0), -0.6), cara=[(0, 'riso'), (57.8, 'orgulho')], fala=(56.19, 59.03), gestos=[g(-1, **TEL)])),
          acao=capitao_em((10.0, 3.5), -0.6, 56.19, 59.05)),
    plano(59.07, 60.57, 'salao', [(KP.x - 2.0, KP.y - 3.6, 4.4), (KP.x - 1.6, KP.y - 3.0, 4.4)], [(KP.x, KP.y, 4.5), (KP.x, KP.y, 4.5)], (34, 38), (0, 0), 220, 1, clima='salao', nome='P30 colete pra que',
          quem=dict(kromo_tel=ator(em(KP, -0.3), cara=[(0, 'desconfiado'), (59.7, 'choque')], fala=(59.07, 60.55), gestos=[g(-1, **TEL)]))),
    plano(60.58, 62.81, 'navio', [(4.0, -9.5, 4.0), (4.6, -8.8, 4.2)], [(11.8, -1.5, 5.8), (11.8, -1.5, 6.0)], (19, 21), (0, 0), 220, 1, clima='mar', nome='P31 amarrando a corda',
          quem=dict(teteu_tel_colete=ator(em((12.0, -3.0), -0.6), cara=[(0, 'neutro'), (61.1, 'riso')], fala=(60.58, 62.79), gestos=[g(-1, **TEL)])),
          acao=capitao_em((10.5, 0.5), -1.2, 60.58, 62.81, amarra=60.9)),     # "Ele tá amarrando uma corda nele agora": o nó de verdade

    # 4. a busca ------------------------------------------------------------------------------
    plano(62.83, 65.92, 'salao', [(-5.0, 36, 3.6), (-5.0, 66, 3.6)], [(0, 46, 3.0), (0, 76, 3.0)], (20, 20), (0, 0), 220, 1, clima='salao', nome='P32 cem portas',
          acao=portas([((s, i), [(62.9 + 0.35 * j, 0.0), (63.1 + 0.35 * j, 0.9)], 1) for j, (s, i) in enumerate(((1, 7), (-1, 8), (1, 9), (-1, 10), (1, 11), (-1, 11), (1, 10)))]),
          quem=dict(kromo=ator(trilha=anda((0, 38), (0, 72), 62.83, 65.9), cara=[(0, 'cansado')], gestos=[g(-1, **CORRE)]))),
    plano(66.02, 69.28, 'salao', [(PV.x - 0.6, PV.y + 7.0, 4.6), (PV.x - 0.4, PV.y + 6.0, 4.6)], [(PV.x + 1.3, PV.y, 4.4), (PV.x + 1.3, PV.y, 4.4)], (26, 30), (0, 0), 220, 1, clima='salao', nome='P33 porta vermelha', soco=[(68.5, 0.06)],
          quem=dict(kromo=ator(trilha=anda((PV.x - 3, PV.y - 8), PV + V((1.5, 0, 0)), 66.0, 66.9, FRENTE), cara=[(0, 'cansado'), (67.4, 'psiu'), (68.6, 'uau')], gestos=[g(-1), g(67.0, tomba=0.45, ombro_e=1.3)]))),
    plano(69.34, 72.96, 'salao', [(PV.x - 2.4, PV.y + 7.0, 3.8), (PV.x - 2.2, PV.y + 6.2, 3.9)], [(PV.x + 1.2, PV.y, 4.6), (PV.x + 1.2, PV.y, 4.6)], (24, 28), (0, 0), 220, 1, clima='salao', nome='P34 faz barulho', soco=[(69.34, 0.07), (71.06, 0.05)],
          quem=dict(kromo=ator(em(PV + V((1.2, 0, 0)), gf((1, 1))), cara=[(0, 'berro'), (71.0, 'empolgado')], fala=(69.34, 72.94), gestos=[g(-1, ombro_d=0.9, ombro_e=0.9, abre_d=0.7, abre_e=0.7)]))),
    # 5. a escola ------------------------------------------------------------------------------
    plano(72.98, 74.56, 'escola', [(5.0, -11.5, 5.0), (5.2, -11.0, 5.2)], [(6.4, -5.2, 7.0), (6.6, -5.4, 7.3)], (20, 22), (0, 0), 220, 1, clima='dentro', nome='P35 olhou pro sinal',
          quem=dict(leo=ator(em((4.0, -3.0), gf((3.85, -3.0))), cara=[(0, 'esperto')], gestos=[g(-1, cab=-0.4)]))),
    plano(74.66, 75.68, 'escola', [(4.0, -5.0, 5.6), (4.0, -5.4, 5.6)], [(0, 12, 6), (0, 12, 6)], (24, 26), (0, 0), 220, 1, clima='dentro', nome='P36 pra inspetora',
          acao=cabeca_vai('inspetora', [(74.6, 'casa')]),
          quem=dict(leo=ator(em((5.0, -3.0), FRENTE + 0.3), cara=[(0, 'desconfiado')]),
                    inspetora=ator(em((0, 12), 0), cara=[(0, 'rigida')]))),
    plano(75.71, 77.36, 'escola', [(2.0, -0.5, 6.0), (2.3, -1.0, 6.2)], [(7.5, -6.0, 7.8), (7.5, -6.0, 7.9)], (24, 28), (0, 0), 220, 1, clima='dentro', nome='P37 tocou o sinal', soco=[(76.0, 0.07)],
          acao=toca(76.0, 77.3),
          quem=dict(leo=ator(em((5.2, -5.0), gf((1.0, -0.3))), cara=[(0, 'travesso')], gestos=[g(-1), g(75.9, ombro_d=3.1, abre_d=0.2)]))),
    plano(77.37, 78.79, 'escola', [(0.0, 16.5, 6.8), (0.0, 14.5, 7.2)], [(-0.5, -6.0, 1.6), (-0.5, -10.0, 1.6)], (17, 18), (0, 0), 220, 1, clima='dentro', nome='P38 todo mundo sentou',
          acao=junto(toca(77.37, 78.0), desce_chao),
          quem=turma(senta=77.55)),     # a escola inteira senta junta [usuário, 26/12/2026: "corrige a escola junto na v6"]
    plano(78.85, 80.58, 'escola', [(0.0, -16, 4.0), (0.0, -24, 3.6)], [(0, -4, 3.6), (0, -12, 3.6)], (22, 24), (0, 0), 220, 1, clima='dentro', nome='P39 so o leo de pe',
          quem=dict(leo=ator(trilha=anda((2.0, 2.0), (1.0, -16), 78.85, 80.6), cara=[(0, 'choque'), (80.0, 'panico')], gestos=[g(-1, **CORRE)]),
                    **turma())),
    plano(80.58, 83.38, 'escola', [(-3.0, -22, 1.6), (-2.0, -26, 1.8)], [(0, 0, 7.0), (0, -8, 7.0)], (18, 20), (0, 0), 180, 1, clima='dentro', nome='P40 o pescoco atras', soco=[(81.5, 0.06)],
          acao=cabeca_vai('inspetora', [(80.58, 'casa'), (81.0, 'casa'), (82.2, atras_de('leo', (-1.6, 2.6, 1.2)))]),
          quem=dict(leo=ator(trilha=anda((1.0, -10), (0.5, -27), 80.58, 83.3), cara=[(0, 'panico')], gestos=[g(-1, **CORRE)]),
                    inspetora=ator(em((0, 12), 0), cara=[(0, 'maldoso')], gestos=[g(-1)]), **turma(caras=('choque', 'panico')))),
    plano(83.44, 85.21, 'escola', [(1.5, -18, 5.0), (1.0, -21, 5.0)], [(0, -31.4, 4.3), (0, -31.4, 4.3)], (26, 30), (0, 0), 220, 1, clima='dentro', nome='P41 por aqui', soco=[(84.35, 0.06)],
          acao=uma_vez(lambda ctx: C.abre(C.OBJ['vermelha_escola'], [(83.45, 0.0), (83.75, 0.95)], 1)),
          quem=dict(kromo=ator(em((0, -31.6), PI), cara=[(0, 'uau'), (84.35, 'berro')], fala=(84.35, 85.19), gestos=[g(-1), g(84.3, ombro_e=2.6, abre_e=0.5)]))),
    plano(85.27, 88.64, 'escola', [(3.5, -21, 4.2), (3.0, -24, 4.2)], [(0, -31, 4.0), (0, -32, 4.0)], (20, 22), (0, 0), 220, 1, clima='dentro', nome='P42 passou por mim', soco=[(86.0, 0.06)],
          acao=junto(uma_vez(lambda ctx: C.abre(C.OBJ['vermelha_escola'], [(85.27, 0.95)], 1)), cabeca_vai('inspetora', [(85.27, atras_de('leo', (-1.2, 2.6, 1.6))), (86.6, atras_de('leo', (-1.2, 2.2, 1.5))), (88.6, (-1.4, -35.0, 5.6))])),
          quem=dict(kromo=ator(trilha=[(0, 1.6, -31.6, 0), (85.9, 1.6, -31.6, 0), (86.3, 1.6, -31.6, 2.6), (86.9, 1.6, -31.6, PI)], cara=[(0, 'uau'), (85.9, 'tonto')], treme=0.02),
                    leo=ator(trilha=anda((0, -18), (-0.6, -36), 85.3, 86.6), cara=[(0, 'panico')], gestos=[g(-1, **CORRE)]),
                    inspetora=ator(em((0, 12), 0), cara=[(0, 'maldoso')], gestos=[g(-1)]))),
    # 6. o navio --------------------------------------------------------------------------------
    plano(88.70, 90.40, 'salao', [(PA.x + 0.6, PA.y + 7.0, 4.6), (PA.x + 0.4, PA.y + 6.0, 4.6)], [(PA.x - 1.3, PA.y, 4.4), (PA.x - 1.3, PA.y, 4.4)], (26, 30), (0, 0), 220, 1, clima='salao', nome='P43 apito de navio',
          quem=dict(kromo=ator(trilha=anda((PA.x + 4, PA.y - 6), PA - V((1.5, 0, 0)), 88.7, 89.5, FRENTE), cara=[(0, 'psiu'), (89.6, 'uau')], gestos=[g(-1), g(89.6, tomba=-0.45, ombro_d=1.3)]))),
    plano(90.46, 91.44, 'salao', [(PA.x + 3.0, PA.y + 4.5, 5.0), (PA.x + 2.6, PA.y + 4.0, 5.0)], [(PA.x - 6, PA.y - 1.0, 3.0), (PA.x - 6, PA.y - 1.0, 3.0)], (22, 24), (0, 0), 220, 1, clima='salao', nome='P44 porta azul',
          acao=portas([(C.AZUL, [(90.5, 0.0), (90.8, 0.9)], 1)]),
          quem=dict(kromo=ator(em(PA + V((1.0, -1.8, 0)), -CAI - 0.4), cara=[(0, 'uau')], gestos=[g(-1, ombro_e=1.3)]))),
    plano(91.46, 95.60, 'navio', [(-1.0, -22.0, 6.0), (2.0, -18.0, 7.0)], [(TETEU_AR.x, 0, TETEU_AR.z + 2), (TETEU_AR.x, 0, TETEU_AR.z + 3)], (20, 22), (0, 0), 220, 1, clima='mar', nome='P45 pendurado',
          acao=junto(uma_vez(lambda ctx: C.abre(C.OBJ['azul_navio'], [(91.46, 0.95)], 1)), pendurado('teteu_sand', 6.0)),
          quem=dict(teteu_sand=ator(em((TETEU_AR.x, 0), CAI + PI), cara=[(0, 'guloso')], gestos=[g(-1, ombro_d=2.3, abre_d=0.3)]),
                    kromo=ator(em((-2.0, -24.0), PI + 0.6), cara=[(0, 'choque')]))),
    plano(95.62, 97.28, 'navio', [(8.0, -9.0, 4.6), (8.6, -8.2, 4.6)], [(12.5, -3.0, 4.6), (12.5, -3.0, 4.6)], (30, 34), (0, 0), 220, 1, clima='mar', nome='P46 voce e a isca',
          quem=dict(kromo=ator(em((12.5, -3.0), CAI + PI + 0.4), cara=[(0, 'berro')], fala=(95.62, 97.26), gestos=[g(-1, ombro_d=2.4, abre_d=0.6)]))),
    plano(97.31, 99.19, 'navio', [(TETEU_AR.x - 6, -5.0, TETEU_AR.z + 3.0), (TETEU_AR.x - 5, -4.0, TETEU_AR.z + 3.0)], [(TETEU_AR.x, 0, TETEU_AR.z + 4.0), (TETEU_AR.x, 0, TETEU_AR.z + 4.0)], (28, 30), (0, 0), 240, 1,
          clima='mar', nome='P47 o sanduiche e gratis', acao=pendurado('teteu_sand', 6.0),
          quem=dict(teteu_sand=ator(em((TETEU_AR.x, 0), CAI + PI + 0.3), cara=[(0, 'guloso'), (98.0, 'riso')], fala=(97.31, 99.18), gestos=[g(-1, ombro_d=2.4, abre_d=0.3)]))),
    plano(99.21, 102.24, 'navio', [(12.0, -14.0, 34.0), (14.0, -12.0, 40.0)], [(28, 4, -12), (28, 4, -12)], (18, 16), (0, 0), 0, 1, clima='mar', nome='P48 a sombra',
          acao=junto(pendurado('teteu_sand', 6.0), sombra(99.3, 101.8, 0.0, 0.7)),
          quem=dict(teteu_sand=ator(em((TETEU_AR.x, 0), CAI + PI), cara=[(0, 'guloso')], gestos=[g(-1, ombro_d=2.3)]))),
    plano(102.26, 103.99, 'navio', [(9.5, -14.0, 4.6), (9.0, -12.5, 4.6)], [(12.5, -3.0, 4.6), (12.5, -3.0, 4.6)], (28, 30), (0, 0), 220, 1, clima='mar', nome='P49 passa por baixo',
          acao=sombra(102.26, 102.3, 0.7, 0.7),
          quem=dict(kromo=ator(em((12.5, -3.0), gf((-3.0, -11.0))), cara=[(0, 'berro')], fala=(102.26, 103.98), gestos=[g(-1, ombro_e=2.6, abre_e=0.4)]))),
    plano(104.01, 104.55, 'navio', [(3.0, -16.0, 4.6), (3.0, -17.5, 4.6)], [(1.0, -23.0, 4.2), (1.0, -23.0, 4.2)], (30, 32), (0, 0), 220, 1, clima='mar', nome='P50 o que',
          quem=dict(leo=ator(trilha=anda((-2.0, -27.0), (2.0, -21.0), 103.9, 104.6), cara=[(0, 'panico')], fala=(104.01, 104.53), gestos=[g(-1, **CORRE)]))),
    plano(104.64, 105.27, 'navio', [(10.0, -6.5, 4.8), (10.2, -6.0, 4.8)], [(12.5, -3.0, 4.6), (12.5, -3.0, 4.6)], (34, 36), (0, 0), 220, 1, clima='mar', nome='P51 confia', soco=[(104.7, 0.07)],
          quem=dict(kromo=ator(em((12.5, -3.0), gf((-2.4, -3.2))), cara=[(0, 'esperto')], fala=(104.64, 105.25), gestos=[g(-1, ombro_d=2.0, abre_d=0.2)]))),
    plano(105.29, 108.54, 'navio', [(-7.0, -9.0, 5.5), (-7.0, -7.0, 6.5)], [(0, 0, 3.0), (0, 0, 3.5)], (20, 22), (0, 0), 220, 1, clima='mar', nome='P52 passou correndo', segue='leo',
          acao=junto(pendurado('teteu_sand', 6.0), peixe_fundo(), cabeca_vai('inspetora2', [(105.3, 'casa'), (106.3, 'casa'), (106.9, atras_de('leo', (0, -2.4, 0.3))), (107.9, atras_de('leo', (0, -2.6, 0.3))), (108.54, (17.0, -3.5, 3.5))])),
          quem=dict(leo=ator(trilha=anda((7.0, -18), (7.0, 18), 105.3, 107.6), cara=[(0, 'panico')], gestos=[g(-1, **CORRE)]),
                    inspetora2=ator(em(INSP2, CAI), cara=[(0, 'maldoso')], gestos=[g(-1)]),
                    teteu_sand=ator(em((TETEU_AR.x, 0), CAI + PI), cara=[(0, 'guloso')], gestos=[g(-1, ombro_d=2.3)]))),
    plano(108.56, 110.46, 'navio', [(-1.0, -19.0, 8.5), (-0.5, -18.5, 9.0)], [(19.0, 0.0, 4.0), (20.0, 0.0, 4.5)], (20, 22), (0, 0), 220, 1, clima='mar', nome='P53 o pescoco por baixo do teteu',
          acao=junto(pendurado('teteu_sand', 6.0, sobe=(108.8, 110.0, 4.5)), cabeca_vai('inspetora2', [(108.56, (17.0, -3.5, 3.5)), (109.6, SOB_TETEU)]), segura_vara('kromo'), peixe_fundo()),
          quem=dict(kromo=ator(em((5.0, -12.0), CAI), cara=[(0, 'bravo')], gestos=[g(-1, **PUXA), g(109.2, ombro_d=1.1, ombro_e=1.1, tronco=-0.25)]),
                    inspetora2=ator(em(INSP2, CAI), cara=[(0, 'maldoso')], gestos=[g(-1)]),
                    teteu_sand=ator(em((TETEU_AR.x, 0), CAI + PI), cara=[(0, 'choque')], gestos=[g(-1, ombro_d=2.3)]))),
    plano(110.47, 111.90, 'navio', [(-1.0, -22.0, 4.0), (0.0, -21.0, 4.0)], [(22, 0, 4), (22, 0, 5)], (18, 18), (0, 0), 220, 1, clima='mar', nome='P54 o peixao pulou', soco=[(110.9, 0.08)],
          acao=junto(pendurado('teteu_sand', 1.5), cabeca_vai('inspetora2', [(110.4, SOB_TETEU)]), splash(110.5), peixe_vem('inspetora2', 110.47, 111.9)),
          quem=dict(inspetora2=ator(em(INSP2, CAI), cara=[(0, 'maldoso'), (111.2, 'choque2')], gestos=[g(-1)]),
                    teteu_sand=ator(em((TETEU_AR.x, 0), CAI + PI), cara=[(0, 'panico')], gestos=[g(-1, ombro_d=2.6, ombro_e=2.6)]))),
    plano(111.91, 113.82, 'navio', [(-2.0, -20.0, 6.0), (-1.5, -19.5, 6.5)], [(17, -1, 5), (17, -1, 5.5)], (26, 28), (0, 0), 220, 1, clima='mar', nome='P55 abocanhou', soco=[(112.4, 0.09)],
          acao=junto(cabeca_vai('inspetora2', [(111.9, SOB_TETEU)], onda=0.35),
                     morde('inspetora2', 111.91, 113.82, [(111.91, 40), (112.35, 40), (112.45, 4), (113.82, 4)]), segura_vara('kromo')),
          quem=dict(inspetora2=ator(em(INSP2, CAI), cara=[(0, 'grito2')], gestos=[g(-1, ombro_d=2.0, ombro_e=2.0)], treme=0.03),
                    kromo=ator(em((5.0, -12.0), CAI), cara=[(0, 'choque2')], gestos=[g(-1, ombro_d=1.1, ombro_e=1.1, tronco=-0.25)]))),
    plano(113.88, 116.06, 'navio', [(0.0, -20.0, 9.0), (0.0, -22.0, 10.0)], [(20, 0, 2), (24, 0, -7)], (20, 20), (0, 0), 220, 1, clima='mar', nome='P56 splash', soco=[(115.32, 0.09)],
          acao=junto(arrasta('inspetora2', 113.88), splash(115.25), sombra(115.2, 116.0, 0.7, 0.0), segura_vara('kromo')),
          quem=dict(inspetora2=ator(em(INSP2, CAI), cara=[(0, 'grito2')],
                                    gestos=[g(-1, ombro_d=2.6, ombro_e=1.0)] + [g(113.9 + 0.18 * k, ombro_d=(2.6 if k % 2 else 1.0), ombro_e=(1.0 if k % 2 else 2.6), quadril_d=(0.6 if k % 2 else -0.3), quadril_e=(-0.3 if k % 2 else 0.6)) for k in range(12)]),
                    kromo=ator(em((7.0, -11.0), CAI), cara=[(0, 'choque2'), (115.4, 'riso')], gestos=[g(-1, ombro_d=1.1, ombro_e=1.1, tronco=-0.25)]),
                    leo=ator(em((10.5, 10.0), CAI + PI - 0.5), cara=[(0, 'choque2'), (115.5, 'uau')]))),
    # 7. a saída ----------------------------------------------------------------------------------
    plano(116.08, 117.66, 'salao', [(0, SY - 6, 3.6), (0, SY - 9, 3.4)], [(0, SY - 30, 3.4), (0, SY - 30, 3.4)], (20, 22), (0, 0), 220, 1, clima='salao', nome='P57 a gente correu',
          quem=dict(kromo=ator(trilha=anda((0, SY - 32), (0, SY - 11), 116.08, 117.7), cara=[(0, 'empolgado')], gestos=[g(-1, **CORRE)]),
                    leo=ator(trilha=anda((-2.6, SY - 34), (-2.4, SY - 12), 116.08, 117.7), cara=[(0, 'panico')], gestos=[g(-1, **CORRE)]),
                    teteu_colete=ator(trilha=anda((2.6, SY - 36), (2.4, SY - 13), 116.08, 117.7), cara=[(0, 'cansado')], gestos=[g(-1, **CORRE)]))),
    plano(117.72, 118.70, 'salao', [(-1.0, SY - 7.0, 6.8), (-0.6, SY - 6.0, 6.7)], [(0, SY - 0.6, 6.3), (0, SY - 0.6, 6.3)], (26, 30), (0, 0), 300, 1, clima='salao', nome='P58 tres chaves',
          acao=abre_cadeados([117.8, 118.1, 118.4]),
          quem=dict(kromo=ator(em((-1.6, SY - 2.0), FRENTE), gestos=[g(-1, ombro_d=1.6)]), leo=ator(em((0.0, SY - 2.2), FRENTE), gestos=[g(-1, ombro_d=1.6)]),
                    teteu_colete=ator(em((1.8, SY - 2.0), FRENTE), gestos=[g(-1, ombro_d=1.6)]))),
    plano(118.71, 120.77, 'salao', [(0, SY - 16, 3.4), (0, SY - 12, 3.6)], [(0, SY, 5.0), (0, SY + 4, 5.0)], (20, 22), (0, 0), 300, 1, clima='salao', nome='P59 a porta abriu', soco=[(119.0, 0.06)],
          acao=junto(abre_cadeados([117.8, 118.1, 118.4]), saida_abre(118.9, 119.9)),
          quem=dict(kromo=ator(trilha=anda((-1.6, SY - 3.0), (-1.6, SY + 7.0), 119.6, 120.7, FRENTE), cara=[(0, 'riso')], pulos=[(119.2, 0.4, 0.8)]),
                    leo=ator(trilha=anda((0.0, SY - 3.2), (0.0, SY + 6.5), 119.6, 120.7, FRENTE), cara=[(0, 'riso')], pulos=[(119.3, 0.4, 0.8)]),
                    teteu_colete=ator(trilha=anda((1.8, SY - 3.0), (1.8, SY + 6.0), 119.6, 120.7, FRENTE), cara=[(0, 'riso')], pulos=[(119.4, 0.4, 0.6)]))),
    plano(120.79, 122.29, 'sala3', [(0.4, -9.0, 4.6), (0.4, -8.0, 4.6)], [(0, -1.5, 4.2), (0, -1.5, 4.2)], (24, 26), (0, 0), 240, 1, clima='sala', nome='P60 de volta na sala, o pudim',
          acao=pudim_aparece(122.9),
          quem=dict(kromo=ator(em((-1.8, -1.6), 0.8), cara=[(0, 'desconfiado')], fala=(120.79, 122.27)),
                    teteu_pudim=ator(em((1.6, -1.8), -0.8), cara=[(0, 'travesso')]),
                    leo=ator(em((-4.2, -0.6), 0.4), cara=[(0, 'cansado')]))),
    plano(122.35, 124.21, 'sala3', [(2.6, -6.5, 4.2), (2.3, -5.6, 4.2)], [(1.6, -1.8, 3.4), (1.6, -1.8, 3.6)], (26, 30), (0, 0), 260, 1, clima='sala', nome='P61 o pudim', soco=[(123.0, 0.07)],
          acao=pudim_aparece(122.9),
          quem=dict(teteu_pudim=ator(em((1.6, -1.8), 0.6), cara=[(0, 'travesso'), (123.0, 'guloso')], gestos=[g(-1), g(122.8, ombro_d=1.9, abre_d=0.2)]),
                    kromo=ator(em((-1.8, -1.6), -0.9), cara=[(0, 'desconfiado'), (123.2, 'riso')]))),
    plano(124.23, 127.09, 'sala3', [(1.0, -4.0, 4.6), (2.6, -1.0, 4.4)], [(5.2, 8.0, 3.6), (5.2, 8.0, 3.6)], (22, 26), (0, 0), 220, 1, clima='sala', nome='P62 a porta C abre sozinha', soco=[(124.6, 0.06)],
          acao=uma_vez(lambda ctx: C.abre(C.OBJ['sala_portas'][2], [(124.3, 0.0), (124.9, 0.95)], -1))),
    plano(127.11, 128.21, 'sala3', [(4.6, 1.0, 4.2), (4.8, 3.2, 3.9)], [(5.2, 12.5, 1.6), (5.2, 12.5, 1.6)], (24, 28), (0, 0), 160, 1, clima='sala', nome='P63 o navio apitou', soco=[(127.2, 0.08)],
          acao=uma_vez(lambda ctx: C.abre(C.OBJ['sala_portas'][2], [(127.1, 0.95)], -1))),
    plano(128.23, 131.2, 'sala3', [(-1.0, -8.5, 4.8), (-0.8, -7.5, 4.7)], [(1.0, -1.0, 4.2), (1.0, -1.0, 4.2)], (24, 28), (0, 0), 240, 1, clima='sala', nome='P64 quer a isca de volta',
          acao=uma_vez(lambda ctx: C.abre(C.OBJ['sala_portas'][2], [(128.2, 0.95)], -1)),
          quem=dict(kromo=ator(em((-0.6, -1.4), gf((5.8, 9.4)) - 0.3), cara=[(0, 'desconfiado'), (129.0, 'psiu')], fala=(128.23, 130.27)),
                    teteu_pudim=ator(em((1.8, -1.8), gf((3.4, 9.8)) - 0.2), cara=[(0, 'choque2')], treme=0.03))),
]


def _com_capitao(p):
    """Nos planos do navio sem capitão marcado, ele fica no canto do convés, vivo (nunca parado)."""
    a0, a1 = p['acao'], capitao_em(CAP_CANTO[0], CAP_CANTO[1], *p['t'])
    p['acao'] = (lambda ctx, f, t: (a0(ctx, f, t) if a0 else None, a1(ctx, f, t)))


for _p in H:
    if _p['lugar'] == 'navio' and not (_p['acao'] and getattr(_p['acao'], '__qualname__', '').startswith('capitao_em')):
        _com_capitao(_p)


def salao_tudo(cena):
    C.salao(cena)


CENA = {'sala3': C.sala3, 'salao': salao_tudo, 'escola': C.escola, 'navio': C.navio, 'quem': QUEM, 'mostra': mostra}

if __name__ == '__main__':
    M.roda(H, CENA)
