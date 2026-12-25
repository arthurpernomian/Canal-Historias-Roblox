"""Os personagens do Short S20 ("Escolha uma porta"): o Léo, o Teteu e a Inspetora. O Kromo já existe.
Descrições em roteiros/s20-escolha-uma-porta/historia.md. Regras: topete e camiseta verde só do Kromo; roupa com volume; cabelo natural."""
import math
import os
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', 's10-labirinto'), os.path.join(AQUI, '..', 's09-ilha'), os.path.join(AQUI, '..', 's04-armario')]
import gente as G  # noqa: E402
import gente10 as G10  # noqa: E402
import motor as M  # noqa: E402
from motor import B, forma, mat, prende, rv  # noqa: E402

V, L, E, menina, Lg = Vector, G.L, G.E, G.menina, G.Lg
FX = math.pi / 2
E.CORES.update({'grafite': ('#0c0c10', '#26252c', '#5d5a66')})
rv.POSES.update({
    'esperto': rv._p(cima=40, baixo=44, cima_e=70, iris=50, dx=-24, s_dentro=150, s_fora=96, s_sobe_e=40, s_curva=12, bw=96, btopo=-20, bbase=40, bred=0.55, dentes=0.5),
    'guloso': rv._p(cima=-36, baixo=-44, larg=118, s_dentro=140, s_fora=124, s_curva=24, bw=150, btopo=-36, bbase=110, lingua=1, rubor=0.8),
    'rigida': rv._p(cima=30, baixo=30, larg=98, cai=-26, iris=36, s_dentro=10, s_fora=140, s_curva=2, s_esp=56, bw=96, btopo=30, bbase=-36, ruga=1)})
M.MODELO['inspetora'] = ('castanho', ('suave', 'suave'))


def leo(nome):
    """O espertinho: boné roxo para trás com aba amarela, cabelo preto solto saindo do boné, jaqueta de time azul-marinho e laranja, jeans e tênis."""
    F, az, la, pele, j = 0.32, '#1f2f6a', '#f07a22', '#c98a5a', '#3f5f96'
    J = G._tronco(nome, '#f7f5f3', F, pele, B._membro([(0.82, az), (1, pele)], az, pele, F), B._membro([(0.86, j), (1, '#f2f2f2')], j, '#e8e8e8', F))
    G.solto_do_bone(J, 'negro')
    G.bone_tras(J, '#6a3fc8', '#f0c030', '#120d0a')
    G10.jaqueta(J, az, la, '#f7f5f3', '#f7f5f3')
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'jeans_' + l, (1.03, 1.15, 1.62), (s * 0.516, 0, 1.36), j, 'quadril_' + l, G._jeans, 0.06)
    L.calcado(J, '#f7f5f3', '#f07a22', 0.5, (250, 250, 250))
    return G.escala(J, 0.95)


def teteu(nome):
    """O comilão: redondo e feliz, camiseta listrada vermelha e creme, suspensório, bermuda cáqui, meião e tênis; cabelo castanho em tigela."""
    F, ve, cr, pele, k = 0.32, '#d8343a', '#fff1d6', '#f0b88c', '#b99a62'
    J = G._tronco(nome, G.listras((ve, cr), 10), F, pele, B._membro([(0.40, ve), (1, pele)], ve, pele, F), B._membro([(0.5, k), (0.70, pele), (0.92, '#f7f5f3'), (1, '#2a62c8')], k, '#2a62c8', F))
    G.tigela(J, 'castanho')
    L.mangas(J, ve, 3.1, cr)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'berm_' + l, (1.04, 1.16, 1.06), (s * 0.516, 0, 1.50), k, 'quadril_' + l, redondo=0.06)
        L.peca(J, 'meiao_' + l, (1.01, 1.03, 0.36), (s * 0.505, 0, 0.62), '#f7f5f3', 'quadril_' + l, redondo=0.05)
        L.peca(J, f'susp_f{s}', (0.16, 0.06, 2.0), (s * 0.55, -0.535, 3.0), '#2a62c8', redondo=0.02)          # o suspensório, na frente e atrás
        L.peca(J, f'susp_t{s}', (0.16, 0.06, 2.0), (s * 0.55, 0.535, 3.0), '#2a62c8', redondo=0.02)
        L.peca(J, f'susp_o{s}', (0.16, 1.12, 0.06), (s * 0.55, 0, 4.0), '#2a62c8', redondo=0.02)
        L.botao(J, (s * 0.55, -0.58, 2.10), 0.06, '#e8c040')
    L.peca(J, 'cos', (2.08, 1.12, 0.22), (0, 0, 2.08), k, redondo=0.05)
    L.calcado(J, '#2a62c8', '#f7f5f3', 0.40, (250, 250, 250))
    J = G.escala(J, 1.30, 1.34, 0.92)

    def bochechas(c):
        for s in (-1, 1):
            forma(nome + '_boch', 'esfera', c + V((s * 0.42, -0.50, -0.18)), mat('pele_boch', '#f39a86', 0.6), (1, 0.5, 0.8), radius=0.12, segments=16, ring_count=10)
    G.na_cabeca(J, bochechas)
    return J


def _pied(im, d, W, H):
    """Tweed de espinha de peixe: riscos finos inclinados, alternando a cada faixa."""
    for y in range(0, int(H), 14):
        for x in range(0, int(W), 10):
            s = 1 if (y // 14) % 2 else -1
            d.line((x, y, x + 6 * s, y + 12), fill=(74, 70, 82), width=2)


def inspetora(nome, estica=0.0):
    """Altíssima e magra: tailleur cinza-grafite de tweed com gola branca, saia longa, broche, apito no cordão, coque preto e óculos de gatinho.
    O pescoço é uma peça própria que estica (estica(J, metros))."""
    F, gr, gr2, br, P = 0.32, '#3b3942', '#2a2830', '#f6f3ee', '#e3b494'
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, gr)], F, 0, 1, _pied), f(2, 2, [(1, gr)], F, 0, 1, _pied), f(1, 2, [(1, gr)], F), f(2, 1, [(1, gr)], F),
                B._membro([(0.88, gr), (1, P)], gr, P, F), B._membro([(0.92, gr2), (1, '#141218')], gr2, '#141218', F), P, F)
    G.coque_fofo(J, 'grafite')
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'manga_' + l, (1.05, 1.08, 1.70), (s * 1.516, 0, 3.10), gr, 'ombro_' + l, _pied, 0.07)
        L.peca(J, 'punho_' + l, (1.10, 1.13, 0.16), (s * 1.516, 0, 2.30), br, 'ombro_' + l, redondo=0.05)
        for k in range(4):                                              # a saia de pregas até abaixo do joelho: cada prega abre para baixo
            x = s * (0.13 + 0.25 * k)
            menina._afunila(L.peca(J, f'prega{k}_{l}', (0.28, 1.18 + 0.06 * (k % 2), 1.45), (x, 0, 1.35), gr2, 'quadril_' + l, redondo=0.03), (0, 0, 0, 0), (0.03, 0.03, 0.16, 0.16))
        L.peca(J, f'lapela{s}', (0.40, 0.10, 1.00), (s * 0.40, -0.55, 3.45), gr2, redondo=0.04, giro=(0, s * 0.35, 0))
        L.peca(J, f'gola{s}', (0.50, 0.13, 0.30), (s * 0.30, -0.54, 3.93), br, redondo=0.08, giro=(0, s * 0.30, 0))
    L.peca(J, 'blusa', (0.50, 0.06, 0.90), (0, -0.525, 3.40), br, redondo=0.03)
    for z in (3.10, 2.70, 2.30):
        L.botao(J, (0, -0.60, z), 0.05, '#c9ced6')
    L.calcado(J, '#141218', '#050507', 0.30)
    J = menina.afina(J)
    b = J['raiz'].matrix_world.translation
    metal = mat('metal_apito', '#c9ced6', 0.2, metal=1.0)
    cord = mat('lona_cordao', '#a8262c', 0.8)
    for s in (-1, 1):                                                    # o cordão do apito, do pescoço até o peito
        prende(forma(nome + '_cordao', 'cilindro', b + V((s * 0.16, -0.52, 3.55)), cord, giro=(0, s * 0.30, 0), vertices=8, radius=0.018, depth=0.85), J['tronco'])
    prende(forma(nome + '_apito', 'cilindro', b + V((0, -0.58, 3.10)), metal, giro=(FX, 0, 0), vertices=16, radius=0.07, depth=0.24), J['tronco'])
    prende(forma(nome + '_broche', 'esfera', b + V((0.55, -0.60, 3.62)), mat('pedra_broche', '#7a1830', 0.15), (1, 0.4, 1), radius=0.08, segments=16, ring_count=10), J['tronco'])

    def oculos(c):
        m = mat('plast_oculos_i', '#141218', 0.25)
        for s in (-1, 1):
            forma(nome + '_lente', 'anel', c + V((s * 0.19, -0.53, 0.05)), m, (1.15, 1, 0.80), giro=(FX, 0, s * 0.30), major_radius=0.16, minor_radius=0.022, major_segments=40, minor_segments=8)
            forma(nome + '_ponta', 'cone', c + V((s * 0.38, -0.47, 0.15)), m, giro=(0, s * 0.9, 0), vertices=8, radius1=0.05, radius2=0.0, depth=0.14)
        forma(nome + '_ponte', 'cilindro', c + V((0, -0.56, 0.07)), m, giro=(0, FX, 0), vertices=10, radius=0.016, depth=0.08)
    G.na_cabeca(J, oculos)
    pe = J['pescoco']
    pele = mat('pele_pescoco_' + nome, P, 0.55)
    z0 = pe.matrix_world.translation.z - b.z
    pesc = forma(nome + '_pescoco_m', 'cilindro', b + V((0, 0, z0 - 0.05)), pele, vertices=24, radius=0.22, depth=1.0)
    for v in pesc.data.vertices:                                         # a origem embaixo: escalar em z estica para cima
        v.co.z += 0.5
    pesc.scale = (1, 1, 0.12)
    prende(pesc, J['tronco'])
    J['pesc_m'], J['pesc_z0'] = pesc, pe.location.z
    G.escala(J, 1.24)
    estica_pescoco(J, estica)
    return J


def estica_pescoco(J, d, f=None):
    """Estica o pescoço d unidades (0 = normal). Com f, grava a chave no quadro f."""
    pe, pm = J['pescoco'], J['pesc_m']
    pe.location.z = J['pesc_z0'] + d
    pm.scale.z = 0.12 + d
    if f is not None:
        pe.keyframe_insert('location', index=2, frame=f)
        pm.keyframe_insert('scale', index=2, frame=f)


QUEM = dict(Lg.QUEM)
QUEM.update({'leo': leo, 'teteu': teteu, 'inspetora': inspetora, 'inspetora_estica': lambda nome: inspetora(nome, 2.6)})
