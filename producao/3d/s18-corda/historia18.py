"""S18, "A CORDA MAIS LONGE": o vídeo inteiro (0 a 134,8 s) pelo motor dos bonecos de blocos (../s04-armario/motor.py).

História e narração: `roteiros/s18-a-corda-mais-longe/` (NUVEM, 23/12/2026). Monstro: o goblin preto só de corpo, com esqueleto (25/12/2026 [usuário]).
Cenário: `vila_s18.py` (a vila das fotos de 24/12, com as casas do Kromo e do ancião ocas). Plano de cenas: `roteiros/s18-a-corda-mais-longe/planos.md`.

Lugares (horas da mesma vila; cada um roda num Blender, o número do quadro é o da história inteira):
- `dia`: cinza e frio, com névoa (a regra, os costumes, as pistas, a escalada, o fim);
- `manha`: o sol saindo, quente e falso (a partida);
- `nevoa`: o fim da corda, a névoa fechando e escurecendo;
- `noite`: a vila de noite, janelas acesas (o ancião sente, o moinho, as portas, o final).

Uso: blender -b --python historia18.py -- SAIDA --lugar dia [--planos P01] [--tempos 3,12.5] [--res 1080x1920] [--amostras 32]
Variáveis: AMOSTRAS_C (amostras do Cycles, padrão 32), FILA (cache de rostos separado por Blender).
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's16-mumias'), os.path.join(AQUI, '..', 's15-criatura'), os.path.join(AQUI, '..', 's11-rolo'),
                os.path.join(AQUI, '..', 's10-labirinto'), os.path.join(AQUI, '..', 's09-ilha'), os.path.join(AQUI, '..', 's04-armario')]
import gente as G  # noqa: E402
import gente10 as G10  # noqa: E402
import gente16 as G16  # noqa: E402,F401  (a pose 'velho' e a barba)
import lugares2  # noqa: E402,F401
import motor as M  # noqa: E402
import mundo_grande as MG  # noqa: E402
import nevoa_pintada as NP  # noqa: E402
import vila18 as V18  # noqa: E402
import vila_s18 as VS  # noqa: E402
from motor import ator, forma, mat, plano, prende  # noqa: E402

V = Vector
NARR = os.path.join(M.RAIZ, 'roteiros', 's18-a-corda-mais-longe', 'narracao')
M.VOZ = os.path.join(NARR, 'narracao.mp3')
LUGAR = sys.argv[sys.argv.index('--lugar') + 1] if '--lugar' in sys.argv else 'dia'
FX = math.pi / 2
K, A = VS.K_KROMO, VS.K_ANCIAO


def g(t, **k):
    return (t, k)


def gf(u):
    """O giro do boneco para olhar na direção u (0 = olhando para -Y)."""
    return math.atan2(-u.x, u.y) + math.pi


def direita(u):
    """A direita de quem anda na direção u."""
    u = u.normalized()
    return V((u.y, -u.x, 0))


def T(v, z=None):
    return (v.x, v.y, v.z if z is None else z)


def em(v, giro):
    return (v.x, v.y, giro)


def anda(a, b, t0, t1, giro=None):
    a, b = V(a), V(b)
    gr = giro if giro is not None else gf(b - a)
    return [(t0 - 1, a.x, a.y, gr), (t0, a.x, a.y, gr), (t1, b.x, b.y, gr), (t1 + 1, b.x, b.y, gr)]


def corda_lado(a, b, dist=3.0):
    """Para andar com a corda de a até b na mão direita: o caminho do boneco, `dist` à esquerda da corda."""
    a, b = V(a), V(b)
    d = direita(b - a)
    return a - d * dist, b - d * dist


SEGURA = dict(abre_d=0.95, ombro_d=0.35)                               # a mão direita na corda, do lado
SEGURA2 = dict(abre_d=0.95, ombro_d=0.35, abre_e=-0.1, ombro_e=0.2)
PUXA = dict(ombro_d=1.25, ombro_e=1.25, abre_d=0.15, abre_e=0.15)       # as duas mãos na frente, segurando
VOA = dict(ombro_d=3.0, ombro_e=3.0, abre_d=0.1, abre_e=0.1, cab=-0.6)  # de bruços, os braços esticados para a frente (puxado pela corda)

# ---------------------------------------------------------------- quem é quem

M.rv.POSES.update({
    'sorriso_mau': M.rv._p(cima=70, baixo=40, iris=60, dy=10, s_dentro=200, s_fora=90, s_curva=10, bw=110, btopo=10, bbase=40, bred=0.5, dentes=0.6),
})


def _remendos(im, d, W, H):
    """Túnica de lã com dois remendos e a costura da frente."""
    d.rectangle((W * 0.47, 0, W * 0.53, H), fill='#3e2f20')
    d.rectangle((W * 0.12, H * 0.55, W * 0.32, H * 0.75), fill='#6b5a3e')
    d.rectangle((W * 0.70, H * 0.20, W * 0.86, H * 0.34), fill='#4a5a3a')


def _barba_longa(J, cor='prata'):
    """Barba branca até a cintura [ficha: "barba branca até a cintura"], em mechas largas com lascas (a mesma técnica dos cabelos)."""
    import elenco
    h = elenco.E.Malha(78, 0.15, 0.55)
    r = h.r
    for i in range(17):
        u = i / 16 - 0.5
        x0 = u * 0.74
        comp = 2.35 - abs(u) * 1.2 + r.uniform(-0.1, 0.1)
        h.tufo([(x0, -0.60, -0.22), (x0 * 1.05, -0.72, -0.48), (x0 * 0.85, -0.78, -0.48 - comp * 0.55), (x0 * 0.5 + r.uniform(-0.04, 0.04), -0.70, -0.48 - comp)],
               0.12, 2, 0.03, ponta=1.8, inicio=0.3, raiz=0.7, centro=(0, 0, -0.1))
    elenco._fecha(J, h, cor, '_barba')


def _cajado(J, lado='e'):
    """Cajado de galho torto, com nó em cima (curva com espessura e textura de madeira), na mão esquerda."""
    b = J['raiz'].matrix_world.translation
    s = 1 if lado == 'e' else -1
    pts = [V((s * 1.56, -0.25, -0.05)), V((s * 1.60, -0.30, 1.3)), V((s * 1.52, -0.26, 2.6)), V((s * 1.62, -0.33, 3.9)), V((s * 1.5, -0.28, 5.0)), V((s * 1.35, -0.2, 5.5))]
    cu = bpy.data.curves.new(J['nome'] + '_cajado', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', 0.13, 3
    sp = cu.splines.new('NURBS')
    sp.points.add(len(pts) - 1)
    for p_, q in zip(sp.points, pts):
        p_.co = (*(b + q), 1)
    sp.use_endpoint_u, sp.order_u = True, 3
    o = bpy.data.objects.new(J['nome'] + '_cajado', cu)
    o.data.materials.append(V18._mat_tex('cajado', 'weathered_planks', 0.9, (0.55, 0.40, 0.28)))
    bpy.context.scene.collection.objects.link(o)
    no = forma(J['nome'] + '_cajado_no', 'esfera', b + pts[-1] + V((0.0, 0, 0.1)), o.data.materials[0], (1.2, 1.0, 0.9), radius=0.24, segments=16, ring_count=10)
    prende(o, J['ombro_' + lado])
    prende(no, J['ombro_' + lado])


def _gorro(J, cor='#7a2a22'):
    """Gorro de lã caído para trás, com barra dobrada e pompom."""
    m = V18._mat_tex('la_gorro', 'weathered_planks', 1.6, (0.62, 0.20, 0.16)) if False else mat('la_' + cor, cor, 0.95)

    def poe(c):
        o = forma(J['nome'] + '_gorro', 'esfera', c + V((0, 0.12, 0.42)), m, (0.80, 0.84, 0.78), segments=32, ring_count=16, radius=1.0)
        for v in o.data.vertices:
            v.co.z = max(v.co.z, -0.1)
            if v.co.z > 0.4:
                v.co.y += (v.co.z - 0.4) * 0.9                        # a ponta cai para trás
        aro = forma(J['nome'] + '_gorro_aro', 'anel', c + V((0, 0.10, 0.36)), mat('la_aro_' + cor, '#5e1e18', 0.95), major_radius=0.70, minor_radius=0.12, major_segments=32, minor_segments=8)
        pom = forma(J['nome'] + '_pompom', 'esfera', c + V((0, 0.95, 1.05)), mat('la_pom', '#efe6d8', 1.0), radius=0.2, segments=16, ring_count=8)
        tx = bpy.data.textures.new('tricô', 'STUCCI')
        tx.noise_scale = 0.08
        for x in (o, pom):
            md = x.modifiers.new('fios', 'DISPLACE')
            md.texture, md.strength = tx, 0.03
        return o
    G.na_cabeca(J, poe)


def anciao(nome, tesoura=False):
    """O ancião da vila: túnica de lã marrom remendada, cinto de corda, barba branca até a cintura, bigode, gorro de lã e cajado."""
    import elenco
    F, tun, pele = 0.32, '#5a4632', '#e6b994'
    f = M.B.face
    J = M.B.corpo(nome, (0, 0, 0), f(2, 2, [(1, tun)], F, 0, 4, _remendos), f(2, 2, [(1, tun)], F), f(1, 2, [(1, tun)], F), f(2, 1, [(1, tun)], F),
                  M.B._membro([(0.85, tun), (1, pele)], tun, pele, F), M.B._membro([(0.92, '#3c2e22'), (1, '#2a1e14')], '#3c2e22', '#2a1e14', F), pele, F, 'castanho')
    elenco.calvo_com_bigode(J, 'prata')
    _barba_longa(J, 'prata')
    _gorro(J)
    G.L.peca(J, 'cinto_corda', (2.12, 1.12, 0.18), (0, 0, 2.15), '#b89a64', redondo=0.08)
    G.L.mangas(J, tun, 2.44, '#4a3826')
    _cajado(J)
    if tesoura:
        _tesoura(J)
    return J


def _tesoura(J):
    """A tesourinha de unha (o fim): duas lâminas curvas de metal e os dois aros, na mão direita."""
    b = J['raiz'].matrix_world.translation
    aco = mat('aco_tesoura', '#c9ced6', 0.18, metal=1.0)
    c = b + V((-1.55, -0.55, 2.05))
    for s in (-1, 1):
        la = forma(J['nome'] + '_lamina', 'cone', c + V((0, -0.25, 0.02 * s)), aco, (0.35, 1.0, 0.12), giro=(FX, 0, 0.18 * s), vertices=12, radius1=0.14, radius2=0.0, depth=0.55)
        aro = forma(J['nome'] + '_aro', 'anel', c + V((0.07 * s, 0.12, 0)), mat('aro_tesoura', '#2b2b30', 0.4), giro=(0, 0, 0), major_radius=0.10, minor_radius=0.03, major_segments=16, minor_segments=6)
        prende(la, J['ombro_d'])
        prende(aro, J['ombro_d'])


def carteiro(nome):
    """O carteiro, o mais forte da vila: largo, uniforme azul com bolsa de couro a tiracolo e boné."""
    J = G10.colega(nome, '#2a4f8a', '#22283a', G10.curto, 'negro', '#c98a5a')
    G.bone(J, '#2a4f8a', '#1a3460')
    G.L.peca(J, 'bolsa', (0.8, 0.55, 0.85), (-1.15, -0.35, 2.3), '#6a4424', redondo=0.1)
    G.L.peca(J, 'alca', (0.16, 0.12, 2.6), (0.1, -0.62, 3.0), '#4e3018', redondo=0.03, giro=(0, 0.72, 0))
    return G.escala(J, 1.28, 1.2, 1.12)


def crianca(nome):
    J = G10.colega(nome, '#f08a2a', '#34405c', G.espetado, 'castanho', '#e8b48c')
    return G.escala(J, 0.6)


QUEM = dict(G.Lg.QUEM)
QUEM.update({
    'mae': lambda nome: G.Lg.QUEM['mae_kromo'](nome=nome),
    'anciao': lambda nome: anciao(nome),
    'anciao_t': lambda nome: anciao(nome, tesoura=True),
    'padeiro': lambda nome: G.bento(nome),
    'carteiro': carteiro,
    'crianca': crianca,
    'mae_cr': lambda nome: G.Lg.QUEM['mae_ana'](nome=nome),
    'nam1': lambda nome: G10.colega(nome, '#c8342c', '#2b2b30', G10.curto, 'castanho', '#e8b48c'),
    'nam2': lambda nome: G10.aluna(nome, G10.liso_franja, 'chocolate', '#f2a7b8', '#d06a86', '#3a3560', '#ff7aa8'),
    'viz1': lambda nome: G.marcao(nome),
    'viz2': lambda nome: G.Lg.QUEM['mae_ana'](nome=nome),
    'viz3': lambda nome: G.Lg.QUEM['gervasio'](nome=nome),
    'viz4': lambda nome: G10.aluna(nome, G10.liso_franja, 'loiro', '#a884e4', '#7a55c0', '#3a3560', '#ff7aa8'),
    'viz5': lambda nome: G.tito(nome),
})
for n in list(QUEM):
    if n in ('kromo',):
        continue
    if n.startswith(('viz', 'mae', 'nam', 'anc', 'pad', 'car', 'cri')):
        QUEM[n + '_v'] = (lambda base: (lambda nome: QUEM[base](nome)))(n)          # o mesmo, com mala (a partida)
QUEM['kromo_v'] = lambda nome: G.Lg.QUEM['kromo'](nome=nome)
for n in QUEM:
    M.MODELO.setdefault(n, ('castanho', ('classico', 'classica')))
for n in ('mae', 'mae_cr', 'nam2', 'viz2', 'viz4', 'mae_v', 'mae_cr_v', 'nam2_v', 'viz2_v', 'viz4_v'):
    M.MODELO[n] = ('castanho', ('suave', 'suave'))
M.MODELO['kromo_v'] = M.MODELO['kromo']

# ---------------------------------------------------------------- objetos nas mãos

MAO_D, MAO_E = V((-1.55, -0.2, 2.05)), V((1.55, -0.2, 2.05))


def _na_mao(J, kit, esc, lado='e', giro=0.0, ajuste=(0, 0, 0)):
    b = J['raiz'].matrix_world.translation
    p = b + (MAO_E if lado == 'e' else MAO_D) + V(ajuste)
    o = MG.poe(MG.kit(kit), (p.x, p.y, p.z), giro, esc, nome=J['nome'] + '_' + kit)
    prende(o, J['ombro_' + lado])
    return o


def props(J, meus):
    for n, j in J.items():
        if n.endswith('_v') and n != 'anciao_v':
            _na_mao(j, 'vintage_suitcase', 0.55, 'e', 0.0, (0.15, 0, -1.6))
        if n == 'padeiro':
            _na_mao(j, 'wicker_basket_01', 1.1, 'd', 0.0, (0.6, -0.5, -0.4))
        if n == 'carteiro':
            _na_mao(j, 'wooden_crate_01', 0.75, 'e', 0.3, (0.2, 0, 1.2))
        if n == 'viz1':
            _na_mao(j, 'flower_gazania', 0.7, 'd', 0.0, (0, -0.2, 0.0))


# ---------------------------------------------------------------- a luz de cada hora

HORA = {  # céu (cor linear, força), sol (energia, cor, altura, rumo), névoa (cor, k_alto, k_baixo, h_baixo)
    'dia': (((0.52, 0.58, 0.62), 0.9), (1.6, (0.95, 0.96, 1.0), 35, 35), ((0.50, 0.56, 0.58), 0.0011, 0.0018, (6.0, 45.0))),
    'manha': (((0.95, 0.72, 0.52), 0.8), (3.2, (1.0, 0.68, 0.38), 10, 200), ((0.70, 0.56, 0.42), 0.0007, 0.0012, (6.0, 40.0))),
    'nevoa': (((0.30, 0.33, 0.37), 0.55), (0.6, (0.80, 0.85, 1.0), 25, 60), ((0.25, 0.28, 0.31), 0.0040, 0.0060, (6.0, 40.0))),
    'noite': (((0.05, 0.07, 0.13), 0.35), (0.35, (0.55, 0.65, 1.0), 40, 160), ((0.02, 0.03, 0.05), 0.0016, 0.0024, (6.0, 40.0))),
}


def ceu18(cena, hora):
    (cor, forca), (e_sol, c_sol, alt, rumo), _ = HORA[hora]
    w = bpy.data.worlds.new('ceu18_' + hora)
    cena.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    rgb = w.node_tree.nodes.new('ShaderNodeRGB')
    rgb.outputs[0].default_value = (*cor, 1)
    w.node_tree.links.new(rgb.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = forca
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN']:
        bpy.data.objects.remove(o)
    s = bpy.data.lights.new('sol18', 'SUN')
    s.energy, s.color, s.angle = e_sol, c_sol, math.radians(12)
    o = bpy.data.objects.new('sol18', s)
    cena.collection.objects.link(o)
    o.rotation_euler = (math.radians(90 - alt), 0, math.radians(rumo))


def lugar(hora):
    def f(cena):
        VS.vila(cena, hora)
        for i in range(1, 5):
            VS.goblin(f'g{i}', fase=i * 1.37)
    return f


CENA = {h: lugar(h) for h in HORA}
CENA.update({'quem': QUEM, 'mostra': props})

# ---------------------------------------------------------------- ações de plano

def junto(*fs):
    def acao(ctx, f, t):
        for a in fs:
            if a:
                a(ctx, f, t)
    return acao


def portas(abre):
    """abre = {k: [(t, quanto)]}: a porta da casa k vai abrindo/fechando por esses pontos (batida = de 1 a 0 em 0,12 s)."""
    def acao(ctx, f, t):
        for k, pts in abre.items():
            q = pts[0][1]
            for (t0, a0), (t1, a1) in zip(pts, pts[1:]):
                if t0 <= t <= t1:
                    u = (t - t0) / max(1e-6, t1 - t0)
                    q = a0 + (a1 - a0) * (u * u if a1 < a0 else 1 - (1 - u) ** 2)
                    break
                if t > t1:
                    q = a1
            VS.porta_aberta(k, q, f)
    return acao


def roda(q):
    def acao(ctx, f, t):
        VS.roda_sobe(q(t) if callable(q) else q, f)
    return acao


def moinho_gira(vel_de):
    """As pás giram (rad/s pela função do tempo)."""
    est = {}

    def acao(ctx, f, t):
        pa = est.get('pa') or VS.pas_do_moinho()
        if not pa:
            return
        if 'eixo' not in est:
            est['pa'] = pa
            bb = [V(c) for c in pa.bound_box]
            dims = [max(c[i] for c in bb) - min(c[i] for c in bb) for i in range(3)]
            est['eixo'] = dims.index(min(dims))
            est['r0'] = pa.rotation_euler[est['eixo']]
            est['ang'] = 0.0
        est['ang'] += vel_de(t) / 30
        e = pa.rotation_euler.copy()
        e[est['eixo']] = est['r0'] + est['ang']
        pa.rotation_euler = e
        pa.keyframe_insert('rotation_euler', frame=f)
    return acao


GOBS0 = {}


def gobs(spec):
    return VS.gobs(spec)


# ---------------------------------------------------------------- lugares que os planos usam (números já da vila)

F7, L7, F8, L8 = VS.frente(K), VS.lado(K), VS.frente(A), VS.lado(A)
JAN7, JAN8 = VS.janela(K), VS.janela(A)
DENTRO7, DENTRO8 = VS.atras_da_janela(K, 2.2), VS.atras_da_janela(A, 2.2)
PORTA7, PORTA8 = VS.na_porta(K, 0.0), VS.na_porta(A, 0.0)        # o vão da porta (no chão)
POSTE = {k: VS.porta(k) for k in range(VS.N_CASAS)}               # onde a corda chega na frente de cada casa
U78 = (POSTE[A] - POSTE[K]).normalized()
DL = VS.DIR_LONGE
DR = direita(DL)                                                    # andando para fora, a corda fica à direita
CL = VS.na_corda                                                    # um ponto da corda mais longe, pelo raio
TOCO = VS.TOCO
Z = V((0, 0, 1))


def fila(r0, t0, t1, quem, vel=4.2, gap=7.0, para_fora=True):
    """A fila andando na corda mais longe: cada um `gap` atrás do outro, a corda na mão direita."""
    out = {}
    u = DL if para_fora else -DL
    d = direita(u)
    for i, (n, cara) in enumerate(quem):
        r = r0 - i * gap if para_fora else r0 + i * gap
        a = CL(r) - d * 3.0
        b = a + u * vel * (t1 - t0)
        out[n] = ator(trilha=anda(a, b, t0 - 0.5, t1 + 0.5), cara=cara, gestos=[g(-1, **SEGURA)])
    return out


# ---------------------------------------------------------------- os planos

ABRE7 = {K: [(0, 0.0), (9.55, 0.0), (10.0, 1.0)]}

H = [
    # 1. a regra ---------------------------------------------------------------------
    plano(0.0, 9.28, 'dia', [T(JAN7 + F7 * 3.2 + L7 * 8.5, 7.2), T(JAN7 + F7 * 120 + L7 * 30, 105)], [T(JAN7 + F7 * 1.6 - L7 * 0.6, 6.6), (0, 0, 4)], (24, 24), (0, 0), 160, 1,
          nome='P01 a regra', curva='suave', soco=[(5.08, 0.06)],
          acao=gobs({'g1': dict(trilha=[(0, *(JAN7 + F7 * 8.6).xy, gf(-F7))], modo='parado', boca=0.35, curva=1.35, ergue=1.15, tomba=0.25),
                     'g2': dict(trilha=[(0, *(POSTE[6] + VS.frente(6) * 16).xy, gf(-VS.frente(6)))], modo='parado', boca=0.2)}),
          quem=dict(kromo=ator(em(DENTRO7, gf(F7)), cara=[(0, 'choque'), (3.5, 'psiu'), (6.3, 'desconfiado')], gestos=[g(-1, ombro_d=0.2, ombro_e=0.2)], z=0.4, treme=0.01))),
    plano(9.32, 11.84, 'dia', [T(POSTE[K] + F7 * 11 + U78 * 4, 4.6), T(POSTE[K] + F7 * 9.5 + U78 * 3.5, 4.6)], [T((PORTA7 + POSTE[K] - U78 * 1.0 - direita(U78) * 3.0) / 2, 3.6), T(POSTE[K] - U78 * 1.0 - direita(U78) * 3.0, 3.8)], (24, 28), (0, 0), 220, 1,
          nome='P02 segurando', soco=[(11.4, 0.07)], acao=portas(ABRE7),
          quem=dict(kromo=ator(trilha=anda(PORTA7 - F7 * 1.2, POSTE[K] - U78 * 1.0 - direita(U78) * 3.0, 9.7, 11.0), cara=[(0, 'psiu'), (11.2, 'desconfiado')],
                               gestos=[g(-1), g(11.05, **SEGURA)], olha=[(10.2, -30, 0), (10.8, 30, 0), (11.3, 0, 0)]))),
    plano(11.88, 14.56, 'dia', [T(POSTE[K] + U78 * 22 - direita(U78) * 6, 5.0), T(POSTE[K] + U78 * 24 - direita(U78) * 6.5, 5.2)], [T(POSTE[K] + U78 * 3 - direita(U78) * 5, 7.0), T(POSTE[K] + U78 * 9 - direita(U78) * 5, 7.5)],
          (20, 20), (0, 0), 220, 1, nome='P03 nao encostam',
          acao=gobs({'g1': dict(trilha=anda(POSTE[K] - direita(U78) * 8.0, POSTE[K] + U78 * 11 - direita(U78) * 8.0, 11.6, 14.8, gf(U78) + 0.5), modo='anda', boca=0.55,
                                olha=-0.6, curva=0.45, tomba=0.3)}),
          quem=dict(kromo=ator(trilha=anda(POSTE[K] - direita(U78) * 3, POSTE[K] + U78 * 11 - direita(U78) * 3, 11.6, 14.8), cara=[(0, 'desconfiado'), (13.0, 'psiu')],
                               gestos=[g(-1, **SEGURA)], olha=[(12.4, -40, 0), (13.6, 0, 0)], treme=0.012))),
    # 2. os costumes -----------------------------------------------------------------
    plano(14.64, 16.80, 'dia', [T(VS.na_porta(9, 9) + VS.lado(9) * 5, 5.0), T(VS.na_porta(9, 8) + VS.lado(9) * 4, 4.8)], [T(VS.na_porta(9, 1.5), 4.6), T(VS.na_porta(9, 1.5), 4.6)],
          (26, 30), (0, 0), 220, 1, nome='P04 a padaria', acao=portas({9: [(0, 1.0)]}),
          quem=dict(padeiro=ator(em(VS.na_porta(9, 0.6), gf(VS.frente(9))), cara=[(0, 'simpatico'), (15.6, 'riso')], gestos=[g(-1, ombro_d=1.2, abre_d=0.1)]),
                    viz2=ator(em(VS.na_porta(9, 4.2) + VS.lado(9) * 0.6, gf(-VS.frente(9))), cara=[(0, 'calma'), (15.8, 'riso')], gestos=[g(-1, ombro_e=1.25, abre_d=0.95, ombro_d=0.4)]))),
    plano(16.84, 18.96, 'dia', [T(POSTE[10] + (POSTE[0] - POSTE[10]).normalized() * 24 - direita(POSTE[0] - POSTE[10]) * 5.5, 5.4), T(POSTE[10] + (POSTE[0] - POSTE[10]).normalized() * 23 - direita(POSTE[0] - POSTE[10]) * 5.5, 5.2)],
          [T(POSTE[10] + (POSTE[0] - POSTE[10]).normalized() * 2 - direita(POSTE[0] - POSTE[10]) * 3, 5.0), T(POSTE[10] + (POSTE[0] - POSTE[10]).normalized() * 12 - direita(POSTE[0] - POSTE[10]) * 3, 5.0)], (24, 26), (0, 0), 240, 1, nome='P05 o carteiro', soco=[(18.2, 0.06)],
          acao=gobs({'g2': dict(trilha=anda(POSTE[10] - direita(POSTE[0] - POSTE[10]) * 7.5 - (POSTE[0] - POSTE[10]).normalized() * 8,
                                            POSTE[10] - direita(POSTE[0] - POSTE[10]) * 7.5 + (POSTE[0] - POSTE[10]).normalized() * 10, 16.5, 19.2), modo='anda', boca=0.5, olha=-0.5)}),
          quem=dict(carteiro=ator(trilha=anda(*corda_lado(POSTE[10] - (POSTE[0] - POSTE[10]).normalized() * 2, POSTE[10] + (POSTE[0] - POSTE[10]).normalized() * 16), 16.5, 19.2),
                                  cara=[(0, 'orgulho'), (18.2, 'riso')], gestos=[g(-1, **SEGURA, ombro_e=2.5, abre_e=0.2)]))),
    plano(19.00, 21.92, 'dia', [T(POSTE[1] + VS.frente(1) * 6 + (POSTE[2] - POSTE[1]).normalized() * 10, 2.4), T(POSTE[1] + VS.frente(1) * 5.5 + (POSTE[2] - POSTE[1]).normalized() * 9, 2.3)],
          [T(POSTE[1] + VS.frente(1) * 2.5 + (POSTE[2] - POSTE[1]).normalized() * 2.0, 2.6), T(POSTE[1] + VS.frente(1) * 2.5 + (POSTE[2] - POSTE[1]).normalized() * 2.5, 2.6)], (26, 30), (0, 0), 220, 1, nome='P06 a crianca',
          quem=dict(crianca=ator(trilha=anda(*corda_lado(POSTE[1] + (POSTE[2] - POSTE[1]).normalized() * 1.0, POSTE[1] + (POSTE[2] - POSTE[1]).normalized() * 3.0, 1.6), 19.0, 21.9),
                                 cara=[(0, 'uau'), (20.4, 'empolgado')], gestos=[g(-1, ombro_d=2.4, abre_d=0.6)], treme=0.03, passo=0.6),
                    mae_cr=ator(em(POSTE[1] + (POSTE[2] - POSTE[1]).normalized() * 2.0 - direita(POSTE[2] - POSTE[1]) * 4.6, gf(direita(POSTE[2] - POSTE[1]))),
                                cara=[(0, 'simpatico'), (20.8, 'riso')], gestos=[g(-1, ombro_d=1.0, ombro_e=1.0, abre_d=0.3, abre_e=0.3)]))),
    plano(21.96, 24.24, 'dia', [T(POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 16 - direita((POSTE[3] - POSTE[2]).normalized()) * 7, 5.0), T(POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 14.5 - direita((POSTE[3] - POSTE[2]).normalized()) * 6.5, 4.8)],
          [T(POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 5 - direita((POSTE[3] - POSTE[2]).normalized()) * 4.2, 4.6), T(POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 6.5 - direita((POSTE[3] - POSTE[2]).normalized()) * 4.2, 4.6)], (26, 30), (0, 0), 200, 1, nome='P07 namorar',
          quem=dict(nam1=ator(trilha=anda(*corda_lado(POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 3, POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 7), 21.8, 24.4),
                              cara=[(0, 'vergonha'), (23.0, 'apaixonado')], gestos=[g(-1, **SEGURA)], olha=[(22.6, 40, 0)], passo=0.5),
                    nam2=ator(trilha=anda(*corda_lado(POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 1, POSTE[2] + (POSTE[3] - POSTE[2]).normalized() * 5, 5.6), 21.8, 24.4),
                              cara=[(0, 'riso'), (23.2, 'vergonha')], gestos=[g(-1, abre_d=0.6, ombro_d=0.9)], olha=[(22.9, 40, 0)], passo=0.5))),
    plano(24.32, 25.68, 'dia', [T(POSTE[A] + F8 * 22 + L8 * 10, 22), T(POSTE[A] + F8 * 16 + L8 * 6, 16)], [T(VS.VAO, 2), T(VS.VAO + DL * 20, 2)], (28, 30), (0, 0), 0, 1,
          nome='P08 uma corda diferente', soco=[(24.9, 0.05)]),
    plano(25.72, 29.42, 'dia', [T(CL(68) - DR * 4, 3.6), T(CL(150) - DR * 4, 4.4)], [T(CL(90), 3.4), T(CL(260), 3.0)], (24, 26), (0, 0), 0, 1, nome='P09 some na nevoa'),
    plano(29.46, 33.82, 'dia', [T(CL(150) - DR * 30, 40), T(CL(230) - DR * 22, 34)], [T(CL(300), 0), T(CL(420), 0)], (30, 34), (0, 0), 0, 1, nome='P10 sem nenhum monstro'),
    # 3. a família e a pista ---------------------------------------------------------
    plano(33.90, 36.94, 'dia', [T(JAN7 + F7 * 6.0 + L7 * 1.5, 6.0), T(JAN8 + F8 * 6.0 + L8 * 2.0, 6.0)], [T(JAN7 - F7 * 1.5 + L7 * 0.9, 5.8), T(JAN8 - F8 * 1.5 + L8 * 0.9, 5.8)], (28, 30), (0, 0), 140, 1,
          nome='P11 do lado do anciao', curva='suave',
          quem=dict(kromo=ator(em(DENTRO7 + L7 * 0.9, gf(F7)), cara=[(0, 'simpatico'), (34.6, 'riso')], gestos=[g(-1, ombro_d=2.7, abre_d=0.4), g(34.4, ombro_d=2.9, abre_d=0.7), g(34.8, ombro_d=2.7, abre_d=0.3)], z=0.4),
                    anciao=ator(em(DENTRO8 + L8 * 0.9, gf(F8)), cara=[(0, 'velho'), (35.62, 'desconfiado')], gestos=[g(-1, ombro_e=0.6)], z=0.4))),
    plano(36.98, 41.97, 'dia', [T(PORTA8 + F8 * 8.0 + L8 * 5.5, 5.4), T(PORTA8 + F8 * 5.0 + L8 * 3.6, 5.3)], [T(PORTA8 + F8 * 1.8 - L8 * 0.6, 5.0), T(PORTA8 + F8 * 0.2, 5.3)], (24, 32), (0, 0), 200, 1,
          nome='P12 tres vezes', soco=[(41.0, 0.05), (41.35, 0.05), (41.7, 0.05)],
          acao=portas({A: [(0, 1.0)]}),
          quem=dict(anciao=ator(em(PORTA8 - F8 * 0.8, gf(F8)), cara=[(0, 'velho'), (39.06, 'desconfiado'), (40.9, 'bravo')], fala=(39.06, 41.97),
                                gestos=[g(-1, ombro_d=1.1, abre_d=0.2), g(41.0, ombro_d=1.6), g(41.18, ombro_d=0.9), g(41.35, ombro_d=1.6), g(41.53, ombro_d=0.9), g(41.7, ombro_d=1.6), g(41.88, ombro_d=0.9)], z=0.4),
                    kromo=ator(em(PORTA8 + F8 * 3.6 - L8 * 1.8, gf(-F8) - 0.35), cara=[(0, 'neutro'), (39.5, 'uau')], gestos=[g(-1, **SEGURA)]))),
    plano(42.01, 46.53, 'dia', [T(POSTE[5] + VS.frente(5) * 6 + VS.lado(5) * 5, 5.0), T(POSTE[5] + VS.frente(5) * 3.5 + VS.lado(5) * 2.5, 4.2)], [T(POSTE[5], 3.9), T(POSTE[5], 3.9)],
          (30, 46), (0, 0), 200, 1, nome='P13 a corda nova', soco=[(45.81, 0.06)],
          quem=dict(kromo=ator(em(POSTE[5] + VS.frente(5) * 2.2 - VS.lado(5) * 2.6, gf(-VS.frente(5)) - 0.7), cara=[(0, 'neutro'), (43.7, 'desconfiado')],
                               gestos=[g(-1), g(44.6, ombro_d=1.3, abre_d=0.5)], olha=[(43.7, 30, -20)]))),
    plano(46.57, 48.68, 'dia', [T(POSTE[5] + VS.frente(5) * 0.3 + VS.lado(5) * 2.2, 5.0), T(POSTE[5] + VS.frente(5) * 0.5 + VS.lado(5) * 1.8, 5.0)], [T(POSTE[5] + VS.frente(5) * 4 + VS.lado(5) * 0.2, 5.0), T(POSTE[5] + VS.frente(5) * 4 - VS.lado(5) * 0.2, 5.0)], (22, 24), (-2, 2), 200, 1,
          nome='P14 aquele no',
          quem=dict(viz1=ator(em(POSTE[5] + VS.frente(5) * 2.5 + VS.lado(5) * 3.2, gf(-VS.frente(5)) + 0.6), cara=[(0, 'tonto')], gestos=[g(-1, ombro_d=2.6, abre_d=0.3)]),
                    viz3=ator(em(POSTE[5] + VS.frente(5) * 3.0 - VS.lado(5) * 3.0, gf(-VS.frente(5)) - 0.6), cara=[(0, 'desconfiado')], gestos=[g(-1, ombro_e=1.6, abre_e=0.1)]),
                    padeiro=ator(em(POSTE[5] + VS.frente(5) * 5.2, gf(-VS.frente(5))), cara=[(0, 'uau')], gestos=[g(-1, ombro_d=0.5)]))),
    plano(48.72, 53.31, 'dia', [T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 24 - direita((POSTE[4] - POSTE[3]).normalized()) * 8, 6.0), T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 26 - direita((POSTE[4] - POSTE[3]).normalized()) * 9, 6.4)],
          [T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 6 - direita((POSTE[4] - POSTE[3]).normalized()) * 5, 6.5), T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 12 - direita((POSTE[4] - POSTE[3]).normalized()) * 5, 7.0)], (18, 18), (0, 0), 220, 1, nome='P15 vem do lado sorrindo',
          acao=gobs({'g1': dict(trilha=anda(POSTE[3] - direita(POSTE[4] - POSTE[3]) * 10.5 - (POSTE[4] - POSTE[3]).normalized() * 3,
                                            POSTE[3] - direita(POSTE[4] - POSTE[3]) * 10.5 + (POSTE[4] - POSTE[3]).normalized() * 16, 48.5, 53.5), modo='anda', boca=0.6, olha=-0.7, curva=0.4, tomba=0.3),
                     'g2': dict(trilha=anda(POSTE[3] + direita(POSTE[4] - POSTE[3]) * 7 - (POSTE[4] - POSTE[3]).normalized() * 9,
                                            POSTE[3] + direita(POSTE[4] - POSTE[3]) * 7 + (POSTE[4] - POSTE[3]).normalized() * 10, 48.5, 53.5), modo='anda', boca=0.5, olha=0.8, curva=0.3)}),
          quem=dict(kromo=ator(trilha=anda(*corda_lado(POSTE[3], POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 18), 48.5, 53.5), cara=[(0, 'desconfiado'), (51.99, 'psiu')],
                               gestos=[g(-1, **SEGURA)], olha=[(50.0, -40, 0), (52.0, 0, 0)]),
                    mae=ator(trilha=anda(*corda_lado(POSTE[3] - (POSTE[4] - POSTE[3]).normalized() * 6, POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 12), 48.5, 53.5), cara=[(0, 'calma')],
                             gestos=[g(-1, **SEGURA)]))),
    plano(53.35, 57.22, 'dia', [T(JAN8 + F8 * 5.5 + L8 * 2.0, 5.8), T(JAN8 + F8 * 4.4 + L8 * 1.4, 5.7)], [T(JAN8 - F8 * 2.0 - L8 * 0.9, 5.7), T(JAN8 - F8 * 2.0 - L8 * 0.9, 5.7)], (30, 36), (0, 0), 160, 1,
          nome='P16 monstro com fome', soco=[(55.8, 0.05)],
          quem=dict(anciao=ator(em(DENTRO8, gf(F8)), cara=[(0, 'velho'), (54.75, 'desconfiado')], fala=(54.75, 57.22), gestos=[g(-1), g(55.2, ombro_d=2.3, abre_d=0.1)], z=0.4))),
    # 4. a escalada --------------------------------------------------------------------
    plano(57.26, 61.05, 'dia', [T(VS.VAO - DL * 12 + DR * 9, 5.0), T(VS.VAO - DL * 14 + DR * 6, 4.6)], [T(VS.VAO + DL * 6, 5.0), T(VS.VAO - DL * 2, 5.2)], (26, 28), (0, 0), 220, 1,
          nome='P17 viu flores', soco=[(60.3, 0.06)],
          quem=dict(viz1=ator(trilha=anda(*corda_lado(CL(78), CL(64)), 57.0, 60.0), cara=[(0, 'empolgado'), (59.85, 'riso')], gestos=[g(-1, abre_e=0.95, ombro_e=0.35), g(59.85, ombro_d=2.6, abre_e=0.95)]),
                    viz3=ator(em(VS.VAO - DL * 6 - DR * 5, gf(DL)), cara=[(0, 'neutro'), (60.0, 'uau')]),
                    viz2=ator(em(VS.VAO - DL * 8 + DR * 3, gf(DL) + 0.4), cara=[(0, 'calma'), (60.2, 'uau')]))),
    plano(61.09, 63.29, 'dia', [T(VS.VAO + DL * 10, 6.5), T(VS.VAO + DL * 7, 6.0)], [T(VS.VAO - DL * 9, 4), T(VS.VAO - DL * 9, 4)], (24, 26), (0, 0), 220, 1, nome='P18 dez pessoas',
          quem={n: ator(em(VS.VAO - DL * (4 + (i % 4) * 4) + DR * ((i // 4) * 5 - 5), gf(-DL) + (i % 3 - 1) * 0.3), cara=[(0, c)], gestos=[g(-1, ombro_d=2.4 if i % 3 == 0 else 0.2)], olha=[(0, 0, 0)],
                        pulos=[(61.6 + i * 0.13, 0.3, 0.5)] if i % 2 else ())
                for i, (n, c) in enumerate((('viz1_v', 'empolgado'), ('viz2_v', 'riso'), ('viz3_v', 'uau'), ('viz4_v', 'empolgado'), ('viz5_v', 'riso'),
                                            ('nam1_v', 'riso'), ('nam2_v', 'empolgado'), ('padeiro_v', 'riso'), ('carteiro_v', 'orgulho'), ('mae_cr_v', 'riso')))}),
    plano(63.37, 66.11, 'dia', [T(-DL * 40, 120), T(-DL * 30, 105)], [T(DL * 25, 0), T(DL * 25, 0)], (24, 26), (0, 0), 0, 1, nome='P19 a vila inteira',
          acao=portas({k: [(0, 0.0), (63.5 + 0.2 * i, 0.0), (63.8 + 0.2 * i, 1.0)] for i, k in enumerate((0, 1, 2, 3, 4, 5, 6, 9, 10))}),
          quem={n: ator(trilha=anda(VS.na_porta(k, 2), VS.na_porta(k, 2).lerp(V((0, 0, 0)), 0.12) + (VS.VAO - VS.na_porta(k, 2)).normalized() * 6, 63.6 + 0.2 * i, 66.4), cara=[(0, 'empolgado')])
                for i, (n, k) in enumerate((('viz1_v', 0), ('viz2_v', 1), ('viz3_v', 2), ('viz4_v', 3), ('viz5_v', 4), ('nam1_v', 5), ('nam2_v', 6), ('padeiro_v', 9), ('carteiro_v', 10)))}),
    # 5. a crise ---------------------------------------------------------------------
    plano(66.23, 70.03, 'manha', [T(CL(120) + DL * 10 - DR * 9, 4.6), T(CL(112) + DL * 6 - DR * 8, 4.4)], [T(CL(110), 4.8), T(CL(96), 4.8)], (28, 26), (0, 0), 240, -1,
          nome='P20 todo mundo foi', soco=[(68.07, 0.05), (69.7, 0.06)],
          quem=fila(112, 66.0, 70.3, [('mae_v', [(0, 'simpatico')]), ('kromo_v', [(0, 'desconfiado'), (69.7, 'psiu')]), ('viz2_v', [(0, 'riso')]), ('viz1_v', [(0, 'empolgado')]),
                                      ('nam1_v', [(0, 'riso')]), ('nam2_v', [(0, 'riso')]), ('carteiro_v', [(0, 'orgulho')])], gap=6.5)),
    plano(70.11, 73.39, 'manha', [T(PORTA8 + F8 * 8 - L8 * 3, 5.0), T(PORTA8 + F8 * 6 - L8 * 2, 4.8)], [T(PORTA8 - F8 * 0.6, 5.0), T(PORTA8 - F8 * 0.6, 5.0)], (28, 34), (0, 0), 200, 1,
          nome='P21 so o anciao ficou', acao=portas({A: [(0, 1.0)]}),
          quem=dict(anciao=ator(em(PORTA8 - F8 * 0.8, gf(F8) + 0.5), cara=[(0, 'velho')], gestos=[g(-1, ombro_d=1.1, abre_d=0.25)], z=0.4, olha=[(71.4, 40, 0)]))),
    plano(73.43, 76.22, 'nevoa', [T(CL(700) + DR * 26 - DL * 6, 16), T(CL(712) + DR * 24, 14)], [T(CL(705), 3), T(CL(718), 3)], (26, 28), (0, 0), 160, 1, nome='P22 a nevoa fechando',
          acao=gobs({'g1': dict(trilha=anda(CL(688) + DR * 9, CL(688) + DR * 9 + DL * 13, 73.2, 76.5), modo='anda', boca=0.4, olha=0.6),
                     'g2': dict(trilha=anda(CL(670) - DR * 13, CL(670) - DR * 13 + DL * 13, 73.2, 76.5), modo='anda', boca=0.5, olha=-0.6),
                     'g3': dict(trilha=anda(CL(650) + DR * 10, CL(650) + DR * 10 + DL * 13, 73.2, 76.5), modo='anda', boca=0.3, olha=0.5)}),
          quem=fila(712, 73.2, 76.5, [('kromo_v', [(0, 'desconfiado')]), ('mae_v', [(0, 'calma')]), ('viz2_v', [(0, 'calma')]), ('viz1_v', [(0, 'neutro')]), ('nam1_v', [(0, 'calma')])],
                    vel=4.0, gap=7.0)),
    plano(76.24, 81.39, 'nevoa', [T(TOCO + DL * 5 - DR * 6, 4.8), T(TOCO - DL * 9 + DR * 6, 3.4)], [T(CL(1288) - DR * 3, 4.6), T(TOCO, 1.5)], (28, 32), (0, 0), 200, 1,
          nome='P23 o toco', soco=[(77.5, 0.05), (79.6, 0.07)], acao=roda(0.0),
          quem=dict(kromo_v=ator(trilha=anda(CL(1284) - DR * 3, CL(1294) - DR * 3, 76.0, 78.0), cara=[(0, 'desconfiado'), (77.47, 'choque'), (79.6, 'choque2')], gestos=[g(-1, **SEGURA)],
                                 olha=[(79.6, 20, -30)]),
                    mae_v=ator(trilha=anda(CL(1276) - DR * 3, CL(1286) - DR * 3, 76.0, 78.2), cara=[(0, 'calma'), (78.4, 'desconfiado')], gestos=[g(-1, **SEGURA)]),
                    viz1_v=ator(trilha=anda(CL(1268) - DR * 2, CL(1279) - DR * 6, 76.0, 78.4), cara=[(0, 'neutro'), (78.4, 'tonto')]))),
    plano(81.47, 86.03, 'nevoa', [T(TOCO - DL * 28 + DR * 9, 7), T(TOCO - DL * 12 + DR * 3, 62)], [T(TOCO - DL * 10, 4), T(TOCO - DL * 8, 0)], (26, 22), (0, 0), 160, 1,
          nome='P24 fizeram uma roda', soco=[(83.76, 0.06)], acao=junto(roda(1.0), gobs({
              'g1': dict(trilha=anda(TOCO - DL * 10 + DR * 9, TOCO - DL * 10 + DR * 20, 81.3, 83.5, gf(-DR)), modo='anda', boca=0.6, olha=0.0),
              'g2': dict(trilha=anda(TOCO - DL * 20 - DR * 9, TOCO - DL * 26 - DR * 17, 81.3, 83.5, gf(DR + DL)), modo='anda', boca=0.6),
              'g3': dict(trilha=anda(TOCO - DL * 4 - DR * 10, TOCO + DL * 6 - DR * 19, 81.3, 83.5, gf(DR - DL)), modo='anda', boca=0.7),
              'g4': dict(trilha=anda(TOCO - DL * 30 + DR * 6, TOCO - DL * 34 + DR * 14, 81.3, 83.5, gf(-DR + DL)), modo='anda', boca=0.5)})),
          quem=dict(kromo_v=ator(em(TOCO - DL * 8 - DR * 1, gf(-DL)), cara=[(0, 'choque2'), (84.0, 'panico')], treme=0.02, olha=[(82.0, 40, 0), (83.0, -40, 0)]),
                    mae_v=ator(em(TOCO - DL * 10 - DR * 3, gf(-DL) + 0.6), cara=[(0, 'panico')], treme=0.03, gestos=[g(-1, ombro_d=1.5, ombro_e=1.5)]),
                    viz1_v=ator(em(TOCO - DL * 11 + DR * 2.5, gf(-DL) - 0.8), cara=[(0, 'grito')], treme=0.03),
                    viz2_v=ator(em(TOCO - DL * 13 - DR * 0.5, gf(DL)), cara=[(0, 'panico')], treme=0.03),
                    nam1_v=ator(em(TOCO - DL * 7 + DR * 3.5, gf(DR)), cara=[(0, 'choque')], treme=0.03))),
    # 6. a sacada --------------------------------------------------------------------
    plano(86.11, 90.43, 'nevoa', [T(TOCO - DL * 3.5 - DR * 2.2, 5.2), T(TOCO - DL * 4.4 - DR * 1.5, 5.0)], [T(TOCO - DL * 8 - DR * 1, 4.6), T(TOCO - DL * 8 - DR * 1, 4.6)], (34, 50), (0, 0), 180, 1,
          nome='P25a entendi tudo', acao=junto(roda(1.0), gobs({'g1': dict(trilha=[(0, *(TOCO - DL * 10 + DR * 20).xy, gf(-DR))], modo='parado', boca=0.6)})),
          quem=dict(kromo_v=ator(em(TOCO - DL * 8 - DR * 1, gf(DL) + 0.2), cara=[(0, 'choque2'), (87.63, 'desconfiado'), (89.19, 'bravo')], olha=[(87.63, -30, 10), (89.2, 0, 0)]))),
    plano(90.48, 93.79, 'nevoa', [T(TOCO - DL * 10 + DR * 14.5, 12.6), T(TOCO - DL * 10 + DR * 15.0, 12.2)], [T(TOCO - DL * 10 + DR * 20, 12.8), T(TOCO - DL * 10 + DR * 20, 12.8)], (36, 46), (0, 0), 120, 1,
          nome='P25b sorriam', curva='suave',
          acao=junto(roda(1.0), gobs({'g1': dict(trilha=[(0, *(TOCO - DL * 10 + DR * 20).xy, gf(-DR))], modo='parado', boca=lambda t: 0.4 + 0.5 * min(1, max(0, (t - 91.2) / 1.2)),
                                              tomba=lambda t: 0.15 + 0.35 * min(1, max(0, (t - 91.0) / 1.5)))}))),
    plano(93.87, 98.02, 'nevoa', [T(TOCO - DL * 20 + DR * 6, 7.0), T(TOCO - DL * 18 + DR * 4, 6.6)], [T(TOCO - DL * 10, 4.8), T(TOCO - DL * 10, 4.8)], (26, 30), (0, 0), 180, 1,
          nome='P26a fizeram a gente sair', acao=junto(roda(1.0), gobs({'g2': dict(trilha=anda(TOCO - DL * 26 - DR * 17, TOCO - DL * 22 - DR * 15, 93.6, 98.4, gf(DR + DL)), modo='anda', boca=0.6)})),
          quem=dict(mae_v=ator(em(TOCO - DL * 10 - DR * 3, gf(-DL) + 0.6), cara=[(0, 'choro')], treme=0.03, gestos=[g(-1, ombro_d=1.5, ombro_e=1.5)]),
                    viz2_v=ator(em(TOCO - DL * 12 - DR * 0.5, gf(DL)), cara=[(0, 'panico')], treme=0.03),
                    nam1_v=ator(em(TOCO - DL * 9 + DR * 3.5, gf(-DL) - 0.4), cara=[(0, 'choque')], treme=0.03, gestos=[g(-1, ombro_e=1.2)]),
                    nam2_v=ator(em(TOCO - DL * 10 + DR * 5.0, gf(-DL) + 0.5), cara=[(0, 'choro')], treme=0.03))),
    plano(98.06, 101.60, 'nevoa', [T(TOCO - DL * 4 - DR * 1, 6.0), T(TOCO - DL * 3 - DR * 0.5, 6.6)], [T(TOCO - DL * 60, 3), T(TOCO - DL * 200, 3)], (30, 34), (0, 0), 160, 1,
          nome='P26b era no comeco', soco=[(100.61, 0.07)], acao=roda(1.0),
          quem=dict(kromo_v=ator(em(TOCO - DL * 8 - DR * 1, gf(-DL)), cara=[(0, 'desconfiado'), (100.61, 'bravo')], gestos=[g(-1, **SEGURA)]))),
    plano(101.68, 104.23, 'nevoa', [T(CL(1290) - DL * 7 + DR * 2.5, 4.8), T(CL(1290) - DL * 5.5 + DR * 1.8, 4.6)], [T(CL(1290) - DR * 1.2, 4.2), T(CL(1290) - DR * 1.2, 4.2)], (28, 34), (0, 0), 200, 1,
          nome='P27 puxei tres vezes', soco=[(102.95, 0.07), (103.45, 0.07), (103.95, 0.08)], acao=roda(1.0),
          quem=dict(kromo_v=ator(em(CL(1290) - DR * 1.2, gf(-DL)), cara=[(0, 'bravo'), (102.74, 'berro')],
                                 gestos=[g(-1, ombro_d=1.0, abre_d=0.6), g(102.0, **PUXA), g(102.95, **PUXA, tronco=-0.35), g(103.2, **PUXA), g(103.45, **PUXA, tronco=-0.35), g(103.7, **PUXA),
                                         g(103.95, **PUXA, tronco=-0.4)]))),
    # 7. a revelação em contagem -----------------------------------------------------
    plano(104.27, 105.98, 'noite', [T(PORTA8 + F8 * 5 - L8 * 2.5, 5.0), T(PORTA8 + F8 * 3.8 - L8 * 1.8, 5.0)], [T(PORTA8 - F8 * 0.6, 4.8), T(PORTA8 - F8 * 0.6, 4.8)], (30, 40), (0, 0), 160, 1,
          nome='P28 o anciao sentiu', soco=[(104.6, 0.05), (105.0, 0.05), (105.4, 0.06)], acao=portas({A: [(0, 1.0)]}),
          quem=dict(anciao=ator(em(PORTA8 - F8 * 0.8, gf(F8) + 0.4), cara=[(0, 'velho'), (104.6, 'choque'), (105.5, 'bravo')], z=0.4,
                                gestos=[g(-1, ombro_d=1.1, abre_d=0.25), g(104.6, ombro_d=1.5, tronco=0.2), g(104.8, ombro_d=1.1), g(105.0, ombro_d=1.5, tronco=0.2), g(105.2, ombro_d=1.1),
                                        g(105.4, ombro_d=1.5, tronco=0.2), g(105.6, ombro_d=1.1)]))),
    plano(106.02, 107.98, 'noite', [T(PORTA8 + F8 * 12 + L8 * 6, 4.0), T(PORTA8 + F8 * 14 + L8 * 10, 9.0)], [T(PORTA8, 5), (0, 18, 30)], (24, 22), (0, 0), 160, 1, nome='P29 as pas do moinho',
          acao=junto(portas({A: [(0, 1.0)]}), moinho_gira(lambda t: 0.15)),
          quem=dict(anciao=ator(em(PORTA8 - F8 * 0.4, gf(F8)), cara=[(0, 'bravo')], z=0.4, gestos=[g(-1, ombro_d=2.4, abre_d=0.2), g(106.6, ombro_d=3.0, abre_d=0.1, tronco=-0.2), g(107.0, ombro_d=1.0)]))),
    plano(108.01, 109.02, 'noite', [(28, -40, 6), (24, -34, 8)], [(0, 18, 26), (0, 18, 28)], (22, 22), (0, 0), 0, 1, nome='P30 o vento puxou', soco=[(108.3, 0.07)],
          acao=moinho_gira(lambda t: 0.2 + 3.5 * min(1, max(0, (t - 108.1) / 0.6)))),
    plano(109.10, 113.72, 'nevoa', [T(TOCO - DL * 2 + DR * 6, 4.0), T(TOCO - DL * 6 + DR * 7, 5.0)], [T(TOCO - DL * 14, 3.5), T(TOCO - DL * 30, 3.0)], (26, 24), (0, 0), 200, 1,
          nome='P31 primeiro eu', soco=[(109.10, 0.07), (109.9, 0.07), (111.1, 0.06), (112.1, 0.08)], acao=junto(roda(1.0), gobs({
              'g1': dict(trilha=[(0, *(TOCO - DL * 10 + DR * 20).xy, gf(-DR))], modo='parado', boca=1.0, olha=lambda t: -0.8 if t > 109.3 else 0.0),
              'g3': dict(trilha=[(0, *(TOCO + DL * 6 - DR * 19).xy, gf(DR - DL))], modo='parado', boca=1.0)})),
          quem=dict(kromo_v=ator(trilha=[(108, *(TOCO - DL * 8 - DR * 1).xy, gf(-DL)), (109.1, *(TOCO - DL * 8 - DR * 1).xy, gf(-DL)), (109.6, *(TOCO - DL * 20 - DR * 2).xy, gf(-DL)),
                                         (110.6, *(TOCO - DL * 70 - DR * 2).xy, gf(-DL))], cara=[(0, 'bravo'), (109.1, 'grito')], gestos=[g(-1, **PUXA), g(109.15, **VOA)], deita=FX * 0.9, z=0.8),
                    mae_v=ator(trilha=[(108, *(TOCO - DL * 10 - DR * 3).xy, gf(-DL)), (109.9, *(TOCO - DL * 10 - DR * 3).xy, gf(-DL)), (110.4, *(TOCO - DL * 24 - DR * 3).xy, gf(-DL)),
                                       (111.4, *(TOCO - DL * 80 - DR * 3).xy, gf(-DL))], cara=[(0, 'panico'), (109.9, 'grito2')], gestos=[g(-1, **PUXA), g(109.95, **VOA)], deita=FX * 0.9, z=0.8),
                    viz1_v=ator(trilha=[(108, *(TOCO - DL * 12 + DR * 2.5).xy, gf(-DL)), (111.1, *(TOCO - DL * 12 + DR * 2.5).xy, gf(-DL)), (111.6, *(TOCO - DL * 26 + DR * 2.5).xy, gf(-DL)),
                                        (112.6, *(TOCO - DL * 90).xy, gf(-DL))], cara=[(0, 'panico'), (111.1, 'grito')], gestos=[g(-1, **PUXA), g(111.15, **VOA)], deita=FX * 0.9, z=0.8),
                    viz2_v=ator(trilha=[(108, *(TOCO - DL * 13 - DR * 0.5).xy, gf(-DL)), (111.2, *(TOCO - DL * 13 - DR * 0.5).xy, gf(-DL)), (111.7, *(TOCO - DL * 28).xy, gf(-DL)),
                                        (112.7, *(TOCO - DL * 92).xy, gf(-DL))], cara=[(0, 'panico'), (111.2, 'grito2')], gestos=[g(-1, **PUXA), g(111.25, **VOA)], deita=FX * 0.9, z=0.8),
                    nam1_v=ator(trilha=[(108, *(TOCO - DL * 7 + DR * 3.5).xy, gf(-DL)), (112.1, *(TOCO - DL * 7 + DR * 3.5).xy, gf(-DL)), (112.6, *(TOCO - DL * 22 + DR * 3).xy, gf(-DL)),
                                        (113.6, *(TOCO - DL * 90).xy, gf(-DL))], cara=[(0, 'choque'), (112.1, 'grito')], gestos=[g(-1, **PUXA), g(112.15, **VOA)], deita=FX * 0.9, z=0.8),
                    nam2_v=ator(trilha=[(108, *(TOCO - DL * 10 + DR * 5).xy, gf(-DL)), (112.15, *(TOCO - DL * 10 + DR * 5).xy, gf(-DL)), (112.65, *(TOCO - DL * 24 + DR * 4).xy, gf(-DL)),
                                        (113.65, *(TOCO - DL * 92).xy, gf(-DL))], cara=[(0, 'choro'), (112.15, 'grito2')], gestos=[g(-1, **PUXA), g(112.2, **VOA)], deita=FX * 0.9, z=0.8))),
    plano(113.80, 118.11, 'nevoa', [(-4.0, 18.0, 3.0), (-4.0, 18.0, 3.4)], [(0, -6, 1.8), (0, -6, 2.0)], (24, 24), (0, 0), 200, 1, nome='P32 voando de volta', segue='kromo_v',
          soco=[(116.0, 0.05)], acao=gobs({n: dict(trilha=anda(CL(560) + DR * s, CL(560) + DR * s - DL * 170, 113.6, 118.3), modo='corre', boca=1.0)
                                           for n, s in (('g1', -18), ('g2', 4), ('g3', -9), ('g4', 12))}),
          quem={n: ator(trilha=anda(CL(560 - i * 9) - DR * (3 + (i % 3) * 1.5 - 1.5), CL(560 - i * 9) - DR * (3 + (i % 3) * 1.5 - 1.5) - DL * 170, 113.6, 118.3),
                        cara=[(0, c)], gestos=[g(-1, **VOA)], deita=FX * 0.9, z=0.8, passo=0.0)
                for i, (n, c) in enumerate((('kromo_v', 'grito'), ('mae_v', 'grito2'), ('viz1_v', 'berro'), ('viz2_v', 'grito'), ('nam1_v', 'riso'), ('nam2_v', 'grito2')))}),
    plano(118.15, 119.18, 'noite', [T(PORTA7 + F7 * 7 + L7 * 2, 4.2), T(PORTA7 + F7 * 6.2 + L7 * 1.6, 4.2)], [T(PORTA7, 4.0), T(PORTA7, 4.0)], (30, 32), (0, 0), 160, 1,
          nome='P33a uma porta bateu', soco=[(118.4, 0.09)], acao=portas({K: [(0, 1.0), (118.3, 1.0), (118.42, 0.0)]})),
    plano(119.22, 120.82, 'noite', [(-32, 14, 30), (-30, 10, 32)], [(18, -38, 4), (20, -40, 4)], (18, 18), (0, 0), 0, 1, nome='P33b dez portas todas',
          soco=[(119.4, 0.05), (120.23, 0.08)],
          acao=portas({k: [(0, 1.0), (119.3 + 0.09 * i if i < 6 else 120.23, 1.0), ((119.3 + 0.09 * i if i < 6 else 120.23) + 0.12, 0.0)] for i, k in enumerate((A, 9, 10, 0, 1, 2, 3, 4, 5, 6))})),
    plano(120.85, 124.50, 'noite', [T(POSTE[3] + VS.frente(3) * 40 + V((0, 0, 0)), 12), T(POSTE[3] + VS.frente(3) * 30, 11)], [T(POSTE[3], 8), T(POSTE[3], 8)], (26, 28), (0, 0), 0, 1,
          nome='P34 parados olhando', acao=gobs({'g1': dict(trilha=[(0, *(POSTE[3] + VS.frente(3) * 16 + VS.lado(3) * 7).xy, gf(-VS.frente(3)))], modo='parado', boca=0.3),
                                                'g2': dict(trilha=[(0, *(POSTE[3] + VS.frente(3) * 22 - VS.lado(3) * 9).xy, gf(-VS.frente(3)) + 0.3)], modo='parado', boca=0.2),
                                                'g3': dict(trilha=[(0, *(POSTE[3] + VS.frente(3) * 34 + VS.lado(3) * 2).xy, gf(-VS.frente(3)))], modo='parado', boca=0.25)})),
    # 8. o final ---------------------------------------------------------------------
    plano(124.58, 129.52, 'noite', [T(JAN8 + F8 * 5.5 + L8 * 2.0, 5.8), T(JAN8 + F8 * 4.4 + L8 * 1.4, 5.7)], [T(JAN8 - F8 * 2.0 - L8 * 0.9, 5.7), T(JAN8 - F8 * 2.0 - L8 * 0.9, 5.7)], (30, 36), (0, 0), 160, 1,
          nome='P35 chama casa', soco=[(128.65, 0.07)],
          quem=dict(anciao=ator(em(DENTRO8, gf(F8)), cara=[(0, 'velho'), (126.38, 'simpatico'), (128.65, 'orgulho')], fala=(126.38, 129.52), z=0.4, gestos=[g(-1, ombro_d=0.6), g(127.0, ombro_d=1.8, abre_d=0.2)]))),
    plano(129.60, 131.52, 'dia', [T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 18 + VS.frente(3) * 6, 6), T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 20 + VS.frente(3) * 8, 7)],
          [T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 6, 5), T(POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 11, 5)], (24, 24), (0, 0), 220, 1, nome='P36 ainda usa as cordas',
          acao=gobs({'g1': dict(trilha=anda(POSTE[3] - direita(POSTE[4] - POSTE[3]) * 10.5, POSTE[3] - direita(POSTE[4] - POSTE[3]) * 10.5 + (POSTE[4] - POSTE[3]).normalized() * 10, 129.4, 131.7), modo='anda', boca=0.4, olha=-0.6)}),
          quem=dict(kromo=ator(trilha=anda(*corda_lado(POSTE[3], POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 10), 129.4, 131.7), cara=[(0, 'riso')], gestos=[g(-1, **SEGURA)]),
                    mae=ator(trilha=anda(*corda_lado(POSTE[3] - (POSTE[4] - POSTE[3]).normalized() * 5, POSTE[3] + (POSTE[4] - POSTE[3]).normalized() * 5), 129.4, 131.7), cara=[(0, 'simpatico')], gestos=[g(-1, **SEGURA)]))),
    plano(131.60, 134.80, 'dia', [T(PORTA8 + F8 * 7 + L8 * 4.5, 5.2), T(PORTA8 + F8 * 6 + L8 * 4, 5.0)], [T(PORTA8 + F8 * 1.4 - L8 * 1.0, 4.6), T(PORTA8 + F8 * 1.2 - L8 * 0.8, 4.6)], (24, 28), (0, 0), 200, 1,
          nome='P37 tesoura de unha', soco=[(133.6, 0.08)], acao=portas({A: [(0, 1.0)]}),
          quem=dict(anciao_t=ator(em(PORTA8 - F8 * 0.6, gf(F8) - 0.3), cara=[(0, 'velho'), (133.2, 'orgulho')], z=0.4,
                                  gestos=[g(-1, ombro_d=1.3, abre_d=0.2), g(133.3, ombro_d=1.45, abre_d=0.15), g(133.5, ombro_d=1.3, abre_d=0.2), g(133.7, ombro_d=1.45, abre_d=0.15)]),
                    kromo=ator(em(PORTA8 + F8 * 3.4 - L8 * 2.0, gf(-F8) + 0.4), cara=[(0, 'riso'), (133.0, 'choque2'), (134.2, 'riso')], gestos=[g(-1, **SEGURA)]))),
]
for p in H:
    p['clima'] = 'noite' if p['lugar'] == 'noite' else 'dia'

# ---------------------------------------------------------------- mundo e render

_camera, _climas = M.camera, M.climas


def _camera18(cena, historia, meus, qps):
    c = _camera(cena, historia, meus, qps)
    c.data.clip_start, c.data.clip_end = 0.1, 20000
    return c


def _climas18(cena, meus, w):
    _climas(cena, meus, w)
    ceu18(cena, LUGAR)
    MG.cycles(cena, int(os.environ.get('AMOSTRAS_C', '32')))
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    cena.cycles.device = 'GPU'
    cena.cycles.denoising_use_gpu = True
    cena.render.use_persistent_data = True


M.camera, M.climas = _camera18, _climas18
_trat = M.acabamento.tratamento


def _trat18(cena):
    _trat(cena)
    cor, ka, kb, hb = HORA[LUGAR][2]
    NP.aplica(cena, cor, k_alto=ka, k_baixo=kb, h_baixo=hb)
    if os.environ.get('SALVA'):
        bpy.ops.wm.save_as_mainfile(filepath=os.environ['SALVA'], compress=False)


M.acabamento.tratamento = _trat18

if __name__ == '__main__':
    M.roda(H, CENA)
