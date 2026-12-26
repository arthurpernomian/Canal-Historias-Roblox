"""Os personagens do Short S20 ("Escolha uma porta"): o Léo, o Teteu e a Inspetora. O Kromo já existe.
Descrições em roteiros/s20-escolha-uma-porta/historia.md. Regras: topete e camiseta verde só do Kromo; roupa com volume; cabelo natural."""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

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
    'cansado': rv._p(cima=30, baixo=46, iris=58, dy=18, s_dentro=170, s_fora=80, s_curva=10, s_esp=34, bw=70, btopo=20, bbase=-24, bred=0.5, dentes=0, olheira=1),   # o mesmo do S16
    'esperto': rv._p(cima=40, baixo=44, cima_e=70, iris=50, dx=-24, s_dentro=150, s_fora=96, s_sobe_e=40, s_curva=12, bw=96, btopo=-20, bbase=40, bred=0.55, dentes=0.5),
    'guloso': rv._p(cima=-36, baixo=-44, larg=118, s_dentro=140, s_fora=124, s_curva=24, bw=150, btopo=-36, bbase=110, lingua=1, rubor=0.8),
    'rigida': rv._p(cima=30, baixo=30, larg=98, cai=-26, iris=36, s_dentro=10, s_fora=140, s_curva=2, s_esp=56, bw=96, btopo=30, bbase=-36, ruga=1),
    # dúvida, "hã?": uma sobrancelha lá em cima e a outra franzida, um olho mais fechado, boquinha torta e fechada [usuário, 26/12/2026: "coloque
    # expressões de dúvida neles. Como se tivessem tentando entender o que está acontecendo"]
    'duvida': rv._p(cima=34, baixo=30, cima_e=96, baixo_e=40, iris=46, dx=-30, dy=-6, s_dentro=40, s_fora=110, s_sobe_e=200, s_curva=24, bw=40, btopo=16, bbase=0, btorta=70, bx=-16, dentes=0),
    'duvida_d': rv._p(cima=34, baixo=30, cima_e=96, baixo_e=40, iris=46, dx=30, dy=-6, s_dentro=40, s_fora=110, s_sobe_e=200, s_curva=24, bw=40, btopo=16, bbase=0, btorta=-70, bx=16, dentes=0),
    'acordando': rv._p(cima=22, baixo=40, iris=56, dy=12, s_dentro=120, s_fora=104, s_curva=10, bw=56, btopo=10, bbase=-10, dentes=0)})
M.MODELO['inspetora'] = ('castanho', ('suave', 'suave'))


def _fone_e_corrente(J, nome, cor_fone, metal=True, fone=True):
    """Os acessórios mais vistos nos avatares do Roblox: fone grande no pescoço e corrente prateada grossa."""
    b = J['raiz'].matrix_world.translation
    mf = mat('plast_fone_' + cor_fone, cor_fone, 0.35)
    if fone:
        prende(forma(nome + '_fone_arco', 'anel', b + V((0, 0.05, 4.30)), mf, (1.0, 0.85, 1.0), giro=(0.30, 0, 0), major_radius=0.62, minor_radius=0.05, major_segments=40, minor_segments=10), J['tronco'])
    for s in ((-1, 1) if fone else ()):
        prende(forma(nome + '_fone_concha', 'cilindro', b + V((s * 0.60, -0.34, 4.30)), mf, giro=(0.5, s * FX, 0), vertices=24, radius=0.22, depth=0.16), J['tronco'])
        prende(forma(nome + '_fone_almo', 'cilindro', b + V((s * 0.50, -0.37, 4.32)), mat('couro_almofada', '#18181c', 0.6), giro=(0.5, s * FX, 0), vertices=24, radius=0.17, depth=0.08), J['tronco'])
    if metal:
        mm = mat('metal_corrente', '#d6d9e0', 0.18, metal=1.0)
        for k in range(22):                                              # a corrente: elos de verdade, caindo em U no peito
            u = math.pi * (0.10 + 0.80 * k / 21)
            x, z = -0.50 * math.cos(u), 3.98 - 0.55 * math.sin(u)
            prende(forma(nome + '_elo', 'anel', b + V((x, -0.60, z)), mm, giro=(FX * (k % 2), 0, u), major_radius=0.045, minor_radius=0.014, major_segments=12, minor_segments=6), J['tronco'])


def leo(nome):
    """O descolado [usuário, 25/12/2026]: moreno, estilo jogador de futebol americano, no jeito dos avatares "drip" do Roblox. 2ª versão ("o léo tá
    estranho, refaça"): sem ombreira gigante nem fone; camisa de jogo justa no corpo, manga curta de faixas, manguito branco num braço só, munhequeira,
    corrente prateada, jeans largo e tênis de cano alto; duas riscas finas de tinta preta embaixo dos olhos."""
    F, az, la, pele, j = 0.32, '#1f2f6a', '#f07a22', '#b07a52', '#4a6a9e'          # moreno claro [usuário, 25/12/2026: "deixe o léo mais claro"]
    J = G._tronco(nome, az, F, pele, B._membro([(0.40, az), (1, pele)], az, pele, F), B._membro([(0.86, j), (1, '#f7f5f3')], j, '#f7f5f3', F))
    G10.curto(J, 'negro')
    L.peca(J, 'camisa_jogo', (2.10, 1.16, 2.06), (0, 0, 3.04), az, redondo=0.06)
    L.peca(J, 'barra_jogo', (2.12, 1.18, 0.12), (0, 0, 2.04), la, redondo=0.04)
    L.peca(J, 'gola_v', (0.66, 0.08, 0.14), (0, -0.585, 3.93), la, redondo=0.04)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'manga_j_' + l, (1.10, 1.14, 0.95), (s * 1.516, 0, 3.52), az, 'ombro_' + l, redondo=0.06)
        for k, z in enumerate((3.22, 3.11)):                                                           # as duas faixas da manga de time
            L.peca(J, f'faixa{k}_' + l, (1.12, 1.16, 0.06), (s * 1.516, 0, z), (la, '#f7f5f3')[k], 'ombro_' + l, redondo=0.025)
        L.peca(J, 'jeans_' + l, (1.10, 1.20, 1.62), (s * 0.516, 0, 1.32), j, 'quadril_' + l, G._jeans, 0.07)
        for k, z in enumerate((0.60, 0.74)):                                                           # o jeans amontoado em cima do tênis
            L.peca(J, f'dobra{k}_' + l, (1.15 - 0.03 * k, 1.25 - 0.03 * k, 0.12), (s * 0.516, 0, z), j, 'quadril_' + l, G._jeans, 0.05)
    L.peca(J, 'manguito', (1.04, 1.07, 0.95), (-1.516, 0, 2.62), '#f7f5f3', 'ombro_d', redondo=0.05)          # o manguito de jogador, só num braço
    L.peca(J, 'munheq', (1.06, 1.09, 0.22), (1.516, 0, 2.26), la, 'ombro_e', redondo=0.05)
    L.calcado(J, '#f7f5f3', la, 0.62, (30, 30, 34))
    _fone_e_corrente(J, nome, '#141418', fone=False)

    def tinta(c):
        m = mat('tinta_olho', '#0b0b0d', 0.9)
        for s in (-1, 1):
            forma(nome + '_tinta', 'esfera', c + V((s * 0.21, -0.53, -0.15)), m, (1.0, 0.12, 0.22), radius=0.09, segments=16, ring_count=8)
    G.na_cabeca(J, tinta)
    return J


def teteu(nome):
    """O comilão, loiro [usuário, 25/12/2026], no estilo "cozy" dos avatares do Roblox: moletom oversized mostarda com capuz caído, bolso canguru e
    cordões, calça cargo marrom larga com bolsos laterais e tênis branco grosso; cabelo loiro em tigela."""
    F, mo, mo2, pele, k = 0.32, '#e8a93a', '#c98a22', '#f0c09a', '#5a4632'
    J = G._tronco(nome, mo, F, pele, B._membro([(0.90, mo), (1, pele)], mo, pele, F), B._membro([(0.88, k), (1, '#f7f5f3')], k, '#f7f5f3', F))
    G.tigela(J, 'loiro')
    L.peca(J, 'moletom', (2.12, 1.20, 2.08), (0, 0, 3.02), mo, redondo=0.12)
    L.peca(J, 'barra_mol', (2.14, 1.22, 0.20), (0, 0, 2.00), mo2, redondo=0.07)
    L.peca(J, 'capuz', (1.40, 0.55, 0.55), (0, 0.62, 3.98), mo, redondo=0.24)                           # o capuz caído nas costas
    L.peca(J, 'bolso', (1.20, 0.09, 0.56), (0, -0.66, 2.48), mo2, redondo=0.06)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'manga_m_' + l, (1.12, 1.16, 1.66), (s * 1.516, 0, 3.12), mo, 'ombro_' + l, redondo=0.10)
        L.peca(J, 'punho_m_' + l, (1.10, 1.14, 0.22), (s * 1.516, 0, 2.22), mo2, 'ombro_' + l, redondo=0.06)
        L.peca(J, 'cargo_' + l, (1.10, 1.20, 1.62), (s * 0.516, 0, 1.32), k, 'quadril_' + l, redondo=0.08)
        L.peca(J, 'bolso_c_' + l, (0.12, 0.56, 0.50), (s * 1.10, 0, 1.18), '#4a3a28', 'quadril_' + l, redondo=0.04)
        L.peca(J, 'aba_c_' + l, (0.14, 0.58, 0.10), (s * 1.11, 0, 1.44), '#4a3a28', 'quadril_' + l, redondo=0.03)
        L.peca(J, 'barra_c_' + l, (1.10, 1.20, 0.14), (s * 0.516, 0, 0.58), '#4a3a28', 'quadril_' + l, redondo=0.05)
    b = J['raiz'].matrix_world.translation
    cord, ponta = mat('lona_cordao_t', '#f7f5f3', 0.8), mat('metal_ponta', '#c9ced6', 0.2, metal=1.0)
    for s in (-1, 1):
        prende(forma(nome + '_cordao', 'cilindro', b + V((s * 0.20, -0.67, 3.62)), cord, vertices=8, radius=0.025, depth=0.55), J['tronco'])
        prende(forma(nome + '_ponta', 'cilindro', b + V((s * 0.20, -0.67, 3.30)), ponta, vertices=8, radius=0.032, depth=0.10), J['tronco'])
    L.calcado(J, '#f7f5f3', '#e8e2d4', 0.50, (200, 200, 205))
    J = G.escala(J, 0.92, 0.94, 1.0)               # um pouco mais magro que o Kromo e da mesma altura [usuário, 25/12/2026]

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
    """Altíssima e magra, no estilo "dark academia / gótico" dos avatares do Roblox [regra do usuário, 25/12/2026]: casaco longo preto de lã até a
    canela, transpassado, com forro e punhos vermelhos, cinto de fivela prateada, camisa branca de gola alta com laço preto, botas de cano alto, coque,
    óculos de gatinho e apito no cordão. O pescoço é uma peça própria que estica (estica_pescoco)."""
    F, pr, pr2, ve, br, P = 0.32, '#1e1c23', '#141218', '#8a1c2a', '#f6f3ee', '#e3b494'
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, pr)], F, 0, 1, _pied), f(2, 2, [(1, pr)], F, 0, 1, _pied), f(1, 2, [(1, pr)], F), f(2, 1, [(1, pr)], F),
                B._membro([(0.88, pr), (1, P)], pr, P, F), B._membro([(0.55, pr2), (1, '#0c0b0e')], pr2, '#0c0b0e', F), P, F)
    G.coque_fofo(J, 'grafite')
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'manga_' + l, (1.05, 1.08, 1.70), (s * 1.516, 0, 3.10), pr, 'ombro_' + l, _pied, 0.07)
        L.peca(J, 'punho_' + l, (1.10, 1.13, 0.24), (s * 1.516, 0, 2.32), ve, 'ombro_' + l, redondo=0.05)          # o punho virado mostra o forro
        aba = L.peca(J, 'aba_' + l, (1.06, 1.20, 1.55), (s * 0.53, 0, 1.30), pr, 'quadril_' + l, _pied, 0.05)       # a saia do casaco, abrindo para baixo
        menina._afunila(aba, (0, 0, 0, 0), (0.06, 0.06, 0.10, 0.14))
        L.peca(J, 'forro_' + l, (0.06, 0.08, 1.50), (s * 0.06, -0.66, 1.30), ve, 'quadril_' + l, redondo=0.02)       # a abertura da frente mostra o forro vermelho
        L.peca(J, f'lapela{s}', (0.46, 0.10, 1.05), (s * 0.42, -0.56, 3.42), pr2, redondo=0.04, giro=(0, s * 0.35, 0))
        L.peca(J, f'debrum{s}', (0.05, 0.11, 1.05), (s * 0.62, -0.565, 3.42), ve, redondo=0.02, giro=(0, s * 0.35, 0))
        L.peca(J, f'gola{s}', (0.42, 0.13, 0.36), (s * 0.24, -0.50, 4.00), br, redondo=0.08, giro=(0, s * 0.18, 0))   # gola alta em pé
        for z in (3.15, 2.75, 2.35):                                                                                     # transpassado: duas fileiras de botões
            L.botao(J, (s * 0.32, -0.60, z), 0.05, '#c9ced6')
    L.peca(J, 'camisa', (0.44, 0.06, 0.90), (0, -0.525, 3.45), br, redondo=0.03)
    for s in (-1, 1):                                                                                                   # o laço preto na gola
        L.peca(J, f'laco{s}', (0.20, 0.08, 0.14), (s * 0.11, -0.59, 3.82), '#0c0b0e', redondo=0.05, giro=(0, s * 0.3, 0))
    L.peca(J, 'no', (0.08, 0.09, 0.10), (0, -0.60, 3.82), '#0c0b0e', redondo=0.03)
    L.peca(J, 'cinto', (2.06, 1.16, 0.16), (0, 0, 2.18), '#0c0b0e', redondo=0.03)
    L.peca(J, 'fivela', (0.26, 0.06, 0.20), (0, -0.60, 2.18), '#c9ced6', redondo=0.03)
    L.calcado(J, '#0c0b0e', '#050507', 0.85)                                                                            # bota de cano alto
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
    pele = _borracha('borracha_pescoco', P)                              # o pescoço parece borracha [usuário, 26/12/2026]
    z0 = pe.matrix_world.translation.z - b.z
    # o pescoço de borracha "igual o braço do Luffy" [usuário, 26/12/2026]: uma corrente de gomos que segue uma curva da base até a cabeça;
    # o corpo fica parado e só a cabeça vai longe (curva_pescoco)
    base = bpy.data.objects.new(nome + '_pesc_base', None)
    bpy.context.scene.collection.objects.link(base)
    base.location = b + V((0, 0, z0 - 0.15))
    prende(base, J['tronco'])
    segs = []
    for i in range(N_GOMOS):
        o = forma(nome + f'_gomo{i}', 'cilindro', base.location, pele, vertices=20, radius=0.21, depth=1.0)
        o.modifiers.clear()
        segs.append(prende(o, J['tronco']))
    J['pesc_base'], J['gomos'], J['pesc_z0'] = base, segs, pe.location.z
    G.escala(J, 1.12, 1.12, 1.24)      # alta e fina; a cabeça estica só uns 10%
    estica_pescoco(J, estica)
    return J


def _borracha(nome, cor):
    """Pele de borracha: brilhosa, um pouco translúcida, com anéis finos como uma mangueira de borracha."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    h = cor.lstrip('#')
    b.inputs['Base Color'].default_value = (*[(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)], 1)
    b.inputs['Roughness'].default_value = 0.22
    b.inputs['Coat Weight'].default_value = 0.6
    b.inputs['Subsurface Weight'].default_value = 0.35
    b.inputs['Subsurface Radius'].default_value = (0.6, 0.25, 0.15)
    tc, wv, bp = (nt.nodes.new(t) for t in ('ShaderNodeTexCoord', 'ShaderNodeTexWave', 'ShaderNodeBump'))
    wv.wave_type, wv.bands_direction = 'BANDS', 'Z'
    wv.inputs['Scale'].default_value, wv.inputs['Distortion'].default_value = 6.0, 1.5
    nt.links.new(tc.outputs['Generated'], wv.inputs['Vector'])
    bp.inputs['Strength'].default_value = 0.25
    nt.links.new(wv.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    m['vestido'] = True
    return m


N_GOMOS = 22


def curva_pescoco(J, alvo, f=None, sag=0.0, onda=0.0, t=0.0):
    """Leva a cabeça até o ponto `alvo` (mundo) e dobra o pescoço de borracha numa curva da base até ela (sag = quanto a borracha cai no meio,
    onda = tremidinha). O corpo não se mexe. Precisa da cena já no quadro certo (frame_set) antes de chamar."""
    bpy.context.view_layer.update()
    pe, tr = J['pescoco'], J['tronco']
    p0 = J['pesc_base'].matrix_world.translation.copy()
    p2 = V(alvo)
    pe.location = (tr.matrix_world @ pe.matrix_parent_inverse).inverted() @ p2
    comp = (p2 - p0).length
    meio = (p0 + p2) / 2 + V((0, 0, -sag)) + V((math.sin(t * 7.0), math.cos(t * 5.0), 0)) * onda
    pts = [(1 - u) ** 2 * p0 + 2 * (1 - u) * u * meio + u * u * p2 for u in (k / N_GOMOS for k in range(N_GOMOS + 1))]
    fino = max(0.75, 1.0 / math.sqrt(1.0 + 0.03 * max(0.0, comp - 1.0)))      # esticado afina um pouco, mas continua grosso como borracha
    for i, o in enumerate(J['gomos']):
        a, b_ = pts[i], pts[i + 1]
        d = b_ - a
        rot = d.to_track_quat('Z', 'Y').to_matrix().to_4x4() if d.length > 1e-5 else Matrix.Identity(4)
        o.matrix_world = Matrix.Translation((a + b_) / 2) @ rot @ Matrix.Diagonal((fino, fino, max(0.02, d.length * 1.25), 1.0))
        if f is not None:
            for c in ('location', 'rotation_euler', 'scale'):
                o.keyframe_insert(c, frame=f)
    if f is not None:
        pe.keyframe_insert('location', frame=f)


def estica_pescoco(J, d, f=None):
    """Estica o pescoço d unidades para cima (0 = normal), pela mesma curva de borracha."""
    bpy.context.view_layer.update()
    tr = J['tronco']
    cima = (tr.matrix_world.to_3x3() @ V((0, 0, 1))).normalized()
    p0 = J['pesc_base'].matrix_world.translation
    curva_pescoco(J, p0 + cima * (0.35 + d * 1.24), f)


QUEM = dict(Lg.QUEM)
QUEM.update({'leo': leo, 'teteu': teteu, 'inspetora': inspetora, 'inspetora_estica': lambda nome: inspetora(nome, 2.6)})
