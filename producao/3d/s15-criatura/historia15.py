"""S15, "A CRIATURA QUE CANTA": os planos depois da cena 1 (9,6 a 132,6 s), pelo motor dos bonecos de blocos (../s04-armario/motor.py).

O usuário pediu em 24/12/2026 [usuário: "vamos fazer o video do monstro que se aproxima toda dia da ilha", "faça a versão completa já. use 2 blenders"].
A tabela de planos está em `roteiros/s15-a-criatura-que-canta/planos.md`; os tempos vêm de `narracao/palavras.json`.

Lugares (cada um roda num Blender; o número do quadro é o da história inteira, então tudo cai na mesma pasta):
- `dia`, `noite`, `aurora`: a ilha da cena 1 (casas, beira, mar), ela no mar, o quarto do Kromo, a praia e o píer;
- `mar`: a noite no mar, com o barco do avô, o Davi nadando e ela perto;
- `sala`: a sala da casa (a porta com a tranca, a vó no tricô, a mãe), fechada.
A névoa é a "pintada" (`nevoa_pintada.py`, aprovada em 24/12/2026: "pode seguir com a névoa pintada"); render no Cycles com OptiX.

Uso: blender -b --python historia15.py -- SAIDA --lugar dia [--planos 0,3] [--tempos 12.5,20] [--res 1080x1920] [--amostras 32]
Variáveis: AMOSTRAS_C (amostras do Cycles, padrão 32), FILA (cache de rostos separado por Blender).
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's11-rolo'), os.path.join(AQUI, '..', 's10-labirinto'), os.path.join(AQUI, '..', 's09-ilha'),
                os.path.join(AQUI, '..', 's04-armario')]
import gente as G  # noqa: E402
import gente10 as G10  # noqa: E402
import lugares2  # noqa: E402,F401  (a mãe do Kromo e a da Ana entram no Lg.QUEM)
import motor as M  # noqa: E402
import objetos as Ob  # noqa: E402
import mundo_grande as MG  # noqa: E402
import cena1 as C1  # noqa: E402
import ilha_s15 as ILHA  # noqa: E402
import criatura_scp as CR  # noqa: E402
import nevoa_pintada as NP  # noqa: E402
from motor import ator, caixa, chave, forma, mat, plano  # noqa: E402

V = Vector
NARR = os.path.join(M.RAIZ, 'roteiros', 's15-a-criatura-que-canta', 'narracao')
M.VOZ = os.path.join(NARR, 'narracao.mp3')
LUGAR = sys.argv[sys.argv.index('--lugar') + 1] if '--lugar' in sys.argv else 'dia'
FR, FX, W = math.pi, math.pi / 2, -math.pi / 2                      # olhar para +Y (o mar), +X e -X (0 = para -Y)
rnd = random.Random(15)

# ---------------------------------------------------------------- medidas da ilha (1 unidade ~ 0,28 m; o boneco tem ~5)
J0 = V((0, 400, ILHA.chao(0, 400) + 5.2))                          # o meio da janela do Kromo (a mesma da cena 1)
PISO = J0.z - 4.5                                                   # o chão do quarto
TERRACO = 39.0                                                      # o patamar na frente da casa (y 401 a 418)
PRAIA = 0.0                                                         # a areia (y 488 a 512), depois desce no mar
LONGE = C1.LONGE                                                    # onde ela fica, no começo (4800)
VIZ = V((31, 405, TERRACO))
PORTA = V((-15.5, 401.0, TERRACO))                                 # a porta da casa ao lado da do Kromo (P08)                                         # a fachada da vizinha (a janela do bebê)
ESCOLA = V((-86, 492, 0))                                           # a escola, de costas para o mar
PIER_X = 24.0                                                       # o píer do pescador
LIVRES = [(-38, 38, 380, 1200), (-27, 27, 352, 412), (20, 45, 380, 428), (-125, -48, 455, 540), (14, 36, 480, 700)]
BARCO_COMP, BARCO_CALADO = 13.0, 0.9                               # o barco: comprimento (com os remos abertos) e quanto afunda
BARCO_Y = 1250.0                                                    # no mar, onde o Kromo alcança o Davi
ELA_MAR = 3000.0                                                    # no mar, onde ela está


def g(t, **k):
    return (t, k)


def alterna(t0, t1, a, b, passo=0.32):
    """Duas caras trocando no ritmo (cantar): a boca abre e fecha."""
    r, t, k = [], t0, 0
    while t < t1:
        r.append((t, a if k % 2 == 0 else b))
        t += passo
        k += 1
    return r


def braçada(t0, t1, passo=0.45):
    r, t, k = [], t0, 0
    while t < t1:
        r.append(g(t, ombro_d=3.0 if k % 2 == 0 else 0.4, ombro_e=0.4 if k % 2 == 0 else 3.0, cab=-0.6))
        t += passo
        k += 1
    return r


def remada(t0, t1, passo=0.7, sentado=True):
    r, t, k = [], t0, 0
    base = dict(quadril_d=1.45, quadril_e=1.45) if sentado else {}
    while t < t1:
        r.append(g(t, ombro_d=1.35 if k % 2 == 0 else 0.55, ombro_e=1.35 if k % 2 == 0 else 0.55, tronco=0.35 if k % 2 == 0 else -0.15, **base))
        t += passo
        k += 1
    return r


SENTA = dict(quadril_d=1.45, quadril_e=1.45)

# ---------------------------------------------------------------- quem é quem

M.rv.R.CORES.update({'branco': ((236, 240, 245, 255), (200, 206, 214, 255), (255, 255, 255, 255))})    # o Davi hipnotizado: olho todo branco
M.rv.POSES.update({
    'hipno': M.rv._p(cima=96, baixo=92, iris=0, pup=0.0, dy=0, s_dentro=120, s_fora=120, s_curva=10, bw=40, btopo=10, bbase=20, bred=0.5, dentes=0),
    'encanto': M.rv._p(cima=60, baixo=-30, iris=60, dy=-20, s_dentro=150, s_fora=150, s_curva=30, bw=60, btopo=-10, bbase=40, bred=0.6, rubor=0.7, dentes=0),
    'cantar_a': M.rv._p(cima=90, baixo=-50, s_dentro=130, s_fora=110, s_curva=24, bw=120, btopo=40, bbase=170, bred=0.45, lingua=0.6, rubor=0.4),
    'cantar_b': M.rv._p(cima=80, baixo=-44, s_dentro=124, s_fora=112, s_curva=24, bw=70, btopo=20, bbase=70, bred=0.5, lingua=0.3, rubor=0.4)})
for n in ('davi', 'davi2', 'davi_h', 'mae', 'vo', 'vizinha', 'pescador', 'kid1', 'kid2', 'kid3', 'kid4', 'gente1', 'gente2', 'gente3', 'gente4', 'gente5'):
    M.MODELO.setdefault(n, ('castanho', ('classico', 'classica')))
M.MODELO['davi_h'] = ('branco', ('classico', 'classica'))
for n in ('mae', 'vo', 'vizinha', 'kid2', 'kid4', 'gente2', 'gente4'):
    M.MODELO[n] = ('castanho', ('suave', 'suave'))


def _oculos(J, cor='#2b2b30'):
    m = mat('aro_' + cor, cor, 0.3)

    vidro = mat('lente_oculos', '#cfe6ff', 0.05)
    bv = next((n for n in vidro.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if vidro.use_nodes else None
    if bv:
        bv.inputs['Alpha'].default_value = 0.12                        # vidro quase invisível: só o brilho

    def poe(c):
        """Óculos redondos de armação grossa, à frente do rosto (os aros finos de antes cortavam os olhos como cílios, 24/12/2026)."""
        for s in (-1, 1):
            forma(J['nome'] + '_lente', 'anel', c + V((s * 0.26, -0.66, 0.06)), m, giro=(math.pi / 2, 0, 0), major_radius=0.25, minor_radius=0.045, major_segments=40, minor_segments=10)
            v = forma(J['nome'] + '_vidro', 'cilindro', c + V((s * 0.26, -0.655, 0.06)), vidro, giro=(math.pi / 2, 0, 0), vertices=32, radius=0.24, depth=0.01)
            v.visible_shadow = False
            forma(J['nome'] + '_haste', 'cilindro', c + V((s * 0.52, -0.30, 0.10)), m, giro=(math.pi / 2, 0, 0), vertices=8, radius=0.03, depth=0.72)
        forma(J['nome'] + '_ponte', 'cilindro', c + V((0, -0.68, 0.10)), m, giro=(0, math.pi / 2, 0), vertices=10, radius=0.035, depth=0.12)
    G.na_cabeca(J, poe)
    return J


def pijama(nome, c1, c2, cabelo, cor_cab, pele, menina_=False, oculos=False):
    """Pijama listrado de manga comprida e calça comprida, com chinelo (barriga e pernas cobertas)."""
    F = 0.32
    J = G._tronco(nome, G.listras((c1, c2), 6), F, pele, M.B._membro([(1, c1)], c1, pele, F), M.B._membro([(0.9, c1), (1, '#f2f2f2')], c1, '#e8e8e8', F))
    cabelo(J, cor_cab)
    if cabelo is G.de_lado:                                            # uma touca da cor do cabelo por baixo: fecha os vãos entre as mechas e a cabeça [usuário, 24/12/2026]
        tom = {'castanho': '#3a2516', 'negro': '#120d0a'}.get(cor_cab, '#3a2516')

        def touca(c):
            o = forma(J['nome'] + '_touca', 'esfera', c + V((0, 0.10, 0.22)), mat('touca_' + tom, tom, 0.6), segments=32, ring_count=16, radius=1.0)
            o.scale = (0.64, 0.62, 0.52)
        G.na_cabeca(J, touca)
    G.L.peca(J, 'gola_pij', (2.08, 1.10, 0.18), (0, 0, 3.92), c2, redondo=0.06)
    for z in (3.5, 3.0, 2.5):
        G.L.botao(J, (0, -0.56, z), 0.05, '#f7f5f3')
    if oculos:
        _oculos(J)
    if menina_:
        J = G.menina.afina(J)
    return J


QUEM = dict(G.Lg.QUEM)
QUEM.update({
    'davi': lambda nome: pijama(nome, '#3f78c8', '#d8e4f4', G.de_lado, 'castanho', '#e8b48c', oculos=True),
    'davi2': lambda nome: pijama(nome, '#3f78c8', '#d8e4f4', G.de_lado, 'castanho', '#e8b48c', oculos=True),
    'davi_h': lambda nome: pijama(nome, '#3f78c8', '#d8e4f4', G.de_lado, 'castanho', '#e8b48c', oculos=True),
    'mae': lambda nome: G.Lg.QUEM['mae_kromo'](nome=nome),
    'vo': lambda nome: G.cida(nome),
    'vizinha': lambda nome: G.Lg.QUEM['mae_ana'](nome=nome),
    'pescador': lambda nome: G.Lg.QUEM['gervasio'](nome=nome),
    'kid1': lambda nome: pijama(nome, '#c8342c', '#f4d8d4', G.espetado, 'castanho', '#c98a5a'),
    'kid2': lambda nome: pijama(nome, '#8a4fc8', '#eadcf6', G10.liso_franja, 'chocolate', '#f0c8a8', menina_=True),
    'kid3': lambda nome: pijama(nome, '#2fa06a', '#d8f0e4', G.tigela, 'negro', '#8a5a3a'),
    'kid4': lambda nome: pijama(nome, '#f08a2a', '#fde4cc', G10.liso_franja, 'loiro', '#f4d4bc', menina_=True),
    'gente1': lambda nome: G10.colega(nome, '#2f7de1', '#34405c', G10.curto, 'negro', '#c98a5a'),
    'gente2': lambda nome: G.Lg.QUEM['mae_ana'](nome=nome),
    'gente3': lambda nome: G.marcao(nome),
    'gente4': lambda nome: G10.aluna(nome, G10.liso_franja, 'loiro', '#a884e4', '#7a55c0', '#3a3560', '#ff7aa8'),
    'gente5': lambda nome: G.Lg.QUEM['gervasio'](nome=nome),
})


# ---------------------------------------------------------------- o céu e a luz de cada hora

HORA = {  # tinta do céu (multiplica o HDR), força, sol (energia, cor, altura, rumo), cor da névoa (linear), densidade
    'dia': ((0.55, 0.80, 0.74), 0.9, (1.2, (0.75, 0.95, 0.9), 58, 200), NP.COR, NP.K_ALTO),
    'noite': ((0.20, 0.30, 0.55), 0.16, (0.7, (0.55, 0.65, 1.0), 40, 160), (0.012, 0.020, 0.040), 0.00016),
    'aurora': ((1.0, 0.72, 0.50), 0.75, (2.6, (1.0, 0.62, 0.32), 7, 10), (0.30, 0.20, 0.13), 0.00012),
}
HORA['mar'] = HORA['noite']


def ceu15(cena, hora):
    tinta, forca, (e_sol, c_sol, alt, rumo), _, _ = HORA[hora]
    w = bpy.data.worlds.new('ceu_s15_' + hora)
    cena.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    en = nt.nodes.new('ShaderNodeTexEnvironment')
    en.image = bpy.data.images.load(os.path.join(MG.PHM.replace('modelos', ''), 'kloofendal_48d_partly_cloudy_puresky_4k.hdr'), check_existing=True)
    hs = nt.nodes.new('ShaderNodeHueSaturation')
    hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = 0.25, 0.42
    nt.links.new(en.outputs['Color'], hs.inputs['Color'])
    mi = nt.nodes.new('ShaderNodeMix')
    mi.data_type, mi.blend_type = 'RGBA', 'MULTIPLY'
    mi.inputs['Factor'].default_value = 1.0
    mi.inputs[7].default_value = (*tinta, 1)
    nt.links.new(hs.outputs[0], mi.inputs[6])
    nt.links.new(mi.outputs[2], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = forca
    sol = bpy.data.lights.new('sol_s15', 'SUN')
    sol.energy, sol.color, sol.angle = e_sol, c_sol, math.radians(12 if hora != 'noite' else 4)
    o = bpy.data.objects.new('sol_s15', sol)
    cena.collection.objects.link(o)
    o.rotation_euler = (math.radians(90 - alt), 0, math.radians(rumo))
    if False:                                                          # a lua: a névoa pintada deixava um anel no céu (24/12/2026)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=900, location=(-9000, 60000, 14000))
        lua = bpy.context.object
        lua.name = 'lua'
        lua.data.materials.append(mat('lua', '#dfe6ff', 0.5, emite=3.0) if False else _emite('lua', (0.85, 0.9, 1.0), 6.0))


def _emite(nome, cor, forca):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m['vestido'] = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Emission Color'].default_value = (*cor, 1)
    b.inputs['Emission Strength'].default_value = forca
    return m


# ---------------------------------------------------------------- ela

ELA = {}


def ela():
    """A criatura da cena 1 (o mesmo boneco), com dois brilhos nos olhos para a noite."""
    raiz, cabeca, s = C1.gigante()
    ELA['raiz'], ELA['y0'], ELA['s'] = raiz, raiz.location.y, s
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    ELA['arm'] = arm
    olhos = [o for o in bpy.data.objects if o.name.startswith('olhar')]
    ELA['olhos'] = olhos
    brilho = _emite('olho_brilho', (0.75, 0.92, 1.0), 0.0)
    ELA['brilho'] = brilho.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    ELA['k_olho'] = float(os.environ.get('S15_OLHO_K', '0.8' if os.environ.get('S15_CRIATURA', 'vale') == 'vale' else '1.0'))   # olhos do gigante novo: menos claridade [usuário, 25/12/2026]
    bpy.context.view_layer.update()
    for o in olhos:
        r = o.get('raio', 0.05)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=24, ring_count=12, location=o.matrix_world.translation)
        b = bpy.context.object
        b.name = 'olho_luz'
        b.scale = (r * s * 1.08,) * 3
        b.data.materials.append(brilho)
        b.visible_shadow = False
        if ELA.get('k_olho', 1.0) != 1.0 or os.environ.get('S15_CRIATURA', 'vale') == 'vale':   # o brilho não clareia a pele em volta [usuário, 25/12/2026]
            b.visible_diffuse = b.visible_glossy = b.visible_transmission = False
        b.parent = o
        b.matrix_parent_inverse = o.matrix_world.inverted()
    return raiz


def ela_em(dist, anda=0.0, olhos=0.0, some=False, olhos_de=None):
    """Ação de plano: ela a `dist` da praia (y), andando `anda` para a ilha durante o plano; `olhos` = força do brilho."""
    def acao(ctx, f, t, dist=dist):
        p = next(p for p in ctx['meus'] if p['f'][0] <= f <= p['f'][1])
        u = (f - p['f'][0]) / max(1, p['f'][1] - p['f'][0])
        r = ELA['raiz']
        y = ELA['y0'] + (dist - LONGE) - anda * u
        r.location.y = y if not some else 900000
        r.location.z = ELA.get('z0', r.location.z) + (anda and 6 * math.sin(u * math.pi * 3) or 0)
        ELA.setdefault('z0', r.location.z)
        chave(r, 'location', f)
        e = (olhos if olhos_de is None else olhos_de(t)) * ELA.get('k_olho', 1.0)
        ELA['brilho'].default_value = e
        ELA['brilho'].keyframe_insert('default_value', frame=f)
    return acao


def junto(*fs):
    def acao(ctx, f, t):
        for a in fs:
            if a:
                a(ctx, f, t)
    return acao


# ---------------------------------------------------------------- cenários

PROPS = {}


def quarto_e_casa(cena):
    C1.JANELA = J0
    C1.quarto(com_kromo=False)
    cama = bpy.data.objects.get('cama')                                # a cama sobe nos pés: dá para se esconder embaixo
    if cama:
        for n in ('cama', 'colchao', 'coberta', 'travesseiro'):
            o = bpy.data.objects.get(n)
            if o:
                o.location.z += 6.0
        for sx in (-1, 1):
            for sy in (-1, 1):
                caixa('pe_cama', (1.2, 1.2, 6.2), (cama.location.x + sx * 7, cama.location.y + sy * 12, cama.location.z - 5.4), cama.data.materials[0])
    PROPS['cama'] = cama


def janela_vizinha():
    """A fachada da vizinha no patamar: reboco, vigas, uma janela grande acesa por dentro e um quartinho atrás."""
    reb = C1.mat('viz_reboco', (0.62, 0.56, 0.48), 0.9)
    viga = C1.madeira('viz_viga', (0.12, 0.07, 0.04), 3)
    x, y, z = VIZ
    caixa('viz_fach_e', (5, 1, 16), (x - 7.5, y, z + 8), reb)
    caixa('viz_fach_d', (5, 1, 16), (x + 7.5, y, z + 8), reb)
    caixa('viz_fach_b', (10, 1, 2.6), (x, y, z + 1.3), reb)
    caixa('viz_fach_c', (10, 1, 6), (x, y, z + 13), reb)
    for k in (-5, 5):
        caixa('viz_viga', (0.8, 1.3, 16), (x + k, y + 0.1, z + 8), viga)
    caixa('viz_peitoril', (11, 2, 0.6), (x, y + 0.6, z + 2.6), viga)
    caixa('viz_fundo', (20, 1, 16), (x, y - 9, z + 8), C1.madeira('viz_parede', (0.36, 0.24, 0.15), 8))
    caixa('viz_chao', (20, 10, 0.5), (x, y - 4.5, z + 0.2), C1.madeira('viz_assoalho', (0.25, 0.16, 0.09), 7, giro=True))
    for k in (-1, 1):
        caixa('viz_lado', (0.5, 10, 16), (x + k * 10, y - 4.5, z + 8), reb)
    caixa('viz_teto', (20, 10, 0.5), (x, y - 4.5, z + 16), reb)
    l = bpy.data.lights.new('viz_luz', 'POINT')
    l.energy, l.color, l.shadow_soft_size = 900, (1.0, 0.66, 0.36), 1.2
    o = bpy.data.objects.new('viz_luz', l)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.visible_camera = (x - 4, y - 5, z + 12), False
    MG.poe(MG.kit('ClassicNightstand_01'), (x - 5, y - 7.5, z + 0.45), 0.0, 1.0, 'viz_criado')
    MG.poe(MG.kit('Lantern_01'), (x - 5, y - 7.5, z + 0.45 + 0.70 * 3.5714), 0.3, 1.5, 'viz_lampiao')
    for sx in (-1, 1):                                                 # o caixilho da janela (cruz de madeira e moldura)
        caixa('viz_caixilho', (0.35, 0.5, 8.4), (x + sx * 0.0, y + 0.3, z + 6.8), viga) if sx < 0 else caixa('viz_caixilho', (10, 0.5, 0.35), (x, y + 0.3, z + 6.8), viga)


def escola():
    """A escola de costas para o mar: a parede do lado do mar é lisa, sem janela; as janelas ficam do outro lado e nas pontas."""
    reb = C1.mat('esc_reboco', (0.70, 0.62, 0.50), 0.9)
    ard = ILHA.mat_telhado()
    jan = C1.mat('esc_janela', (0.05, 0.06, 0.07), 0.1)
    mold = C1.mat('esc_moldura', (0.85, 0.83, 0.78), 0.6)
    x, y, z = ESCOLA
    caixa('esc_corpo', (48, 22, 22), (x, y - 6, z + 11), reb)
    caixa('esc_base', (50, 24, 3), (x, y - 6, z + 1.5), ILHA.mat_textura('esc_pedra', 'rock_wall_08', 0.08))
    for sy in (-1, 1):
        t = caixa('esc_telhado', (52, 15, 1.2), (x, y - 6 + sy * 6, z + 25), ard)
        t.rotation_euler.x = -sy * math.radians(35)
    caixa('esc_torre', (7, 7, 14), (x, y - 6, z + 31), reb)
    forma('esc_sino_teto', 'cone', (x, y - 6, z + 41.5), ard, vertices=4, radius1=6, radius2=0.2, depth=7, giro=(0, 0, math.pi / 4))
    for k in range(6):                                                 # as janelas: do lado da terra e nas pontas
        xx = x - 20 + k * 8
        caixa('esc_jan', (4.5, 0.6, 7), (xx, y - 17.2, z + 12), jan)
        caixa('esc_jan_m', (5.4, 0.8, 0.6), (xx, y - 17.3, z + 15.8), mold)
    for sx in (-1, 1):
        for k in range(2):
            caixa('esc_jan_p', (0.6, 4.5, 7), (x + sx * 24.2, y - 12 + k * 8, z + 12), jan)
    caixa('esc_marca', (36, 0.4, 8), (x, y + 5.1, z + 12), C1.mat('esc_tapado', (0.52, 0.44, 0.34), 0.95))   # as janelas antigas, tapadas com tábuas
    for k in range(5):
        caixa('esc_tabua', (6, 0.6, 1.0), (x - 14 + k * 7, y + 5.4, z + 12 + (k % 2) * 1.2), C1.madeira('esc_tabua_m', (0.28, 0.18, 0.1), 4))


def porta_acesa():
    """P08: a porta da casa vizinha à do Kromo, aberta, com a luz quente de dentro."""
    x, y, z = PORTA
    y = J0.y + 0.85
    mad = C1.madeira('porta_viga', (0.12, 0.07, 0.04), 3)
    caixa('porta_luz_dentro', (3.4, 0.2, 6.6), (x, y, z + 3.3), C1.mat('porta_dentro', (1.0, 0.7, 0.4), 0.5, emite=(1.0, 0.62, 0.30), forca=3.0))
    for sx in (-1, 1):
        caixa('porta_batente', (0.5, 0.7, 7.2), (x + sx * 1.95, y + 0.2, z + 3.6), mad)
    caixa('porta_verga', (4.4, 0.7, 0.6), (x, y + 0.2, z + 7.2), mad)
    folha = caixa('porta_folha', (3.3, 0.3, 6.5), (0, 0, 0), C1.madeira('porta_folha', (0.22, 0.13, 0.07), 5))
    pivo = bpy.data.objects.new('porta_pivo', None)
    bpy.context.scene.collection.objects.link(pivo)
    pivo.location = (x - 1.7, y + 0.35, z + 3.25)
    folha.parent = pivo
    folha.location = (1.65, 0, 0)
    pivo.rotation_euler.z = math.radians(-75)                          # aberta para fora
    l = bpy.data.lights.new('porta_luz', 'AREA')
    l.size, l.energy, l.color = 3, 600, (1.0, 0.66, 0.36)
    o = bpy.data.objects.new('porta_luz', l)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.visible_camera = (x, y + 0.6, z + 5), False
    o.rotation_euler = (V((x, y + 12, z)) - o.location).to_track_quat('-Z', 'Y').to_euler()


def escola_detalhes():
    """A parede da escola do lado do mar com vigas aparentes (enxaimel), rodapé de pedra e um lampião: não fica um bloco liso."""
    x, y, z = ESCOLA
    viga = C1.madeira('esc_viga', (0.12, 0.07, 0.04), 3)
    fy = y + 5.15
    for k in range(7):
        caixa('esc_viga_v', (0.9, 0.6, 22), (x - 24 + k * 8, fy, z + 11), viga)
    for zz in (3.5, 11, 21.5):
        caixa('esc_viga_h', (49, 0.6, 0.9), (x, fy, z + zz), viga)
    for k in range(6):
        d = caixa('esc_viga_d', (0.8, 0.5, 10), (x - 20 + k * 8, fy + 0.05, z + 16.2), viga)
        d.rotation_euler.y = math.radians(38 if k % 2 else -38)
    MG.poe(MG.kit('street_lamp_01'), (x + 30, y + 8, z), 0.0, 1.0, 'esc_poste')


def pier():
    """O píer do pescador: tábuas sobre estacas, saindo da areia para o mar."""
    tab = C1.madeira('pier15', (0.22, 0.15, 0.09), 9, giro=True)
    for k in range(8):
        y = 500 + k * 8
        caixa('pier_tabua', (7, 7.6, 0.6), (PIER_X, y, 2.6), tab)
        for sx in (-1, 1):
            forma('pier_estaca', 'cilindro', (PIER_X + sx * 3.2, y, -2), tab, vertices=8, radius=0.45, depth=10)
    MG.poe(MG.kit('wooden_barrels_01'), (PIER_X - 2.5, 503, 2.9), 0.4, 1.8, 'carga')


def barcos_do_porto():
    navio = MG.kit('dutch_ship_medium')
    for x, y, giro in ((-70, 640, 0.3), (75, 620, -0.4), (160, 700, 0.1)):
        MG.poe(navio, (x, y, -2), giro, 0.85, 'barco')


def ilha_toda(cena, hora):
    MG.oceano(cena, 600, z=0.0)
    ela()
    if not os.environ.get('SO_CASA'):                                  # SO_CASA=1: prova rápida da casa, sem a ilha
        ILHA.monta((0, 430), LIVRES)
    else:
        ILHA.terreno()
    quarto_e_casa(cena)
    janela_vizinha()
    escola()
    escola_detalhes()
    porta_acesa()
    pier()
    barcos_do_porto()
    MG.poe(MG.kit('wooden_crate_01'), (0, 500, 0.0), 0.15, 1.3, 'caixote_praia')     # caixote de verdade (Poly Haven), não um bloco liso
    assoalho('viz_chao', VIZ.x - 9.8, VIZ.x + 9.8, VIZ.y - 9.3, VIZ.y + 0.3, VIZ.z + 0.45, semente=7)   # o piso de tábuas também no quartinho da vizinha
    if hora == 'noite':
        janelas_em_contagem()


def janelas_em_contagem():
    """As janelas acesas da ilha passam por um limiar (0 = nenhuma, 1 = todas), cada casa com o seu número: a contagem do P31."""
    m = bpy.data.materials.get('casa_janela')
    if not m:
        return
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    lk = b.inputs['Emission Strength'].links[0]
    de = lk.from_socket
    oi = nt.nodes.new('ShaderNodeObjectInfo')
    lt = nt.nodes.new('ShaderNodeMath')
    lt.operation = 'LESS_THAN'
    nt.links.new(oi.outputs['Random'], lt.inputs[0])
    lt.inputs[1].default_value = 1.0
    mu = nt.nodes.new('ShaderNodeMath')
    mu.operation = 'MULTIPLY'
    nt.links.new(de, mu.inputs[0])
    nt.links.new(lt.outputs[0], mu.inputs[1])
    nt.links.new(mu.outputs[0], b.inputs['Emission Strength'])
    PROPS['limiar'] = lt.inputs[1]


def limiar(pontos):
    """pontos = [(t, valor)]: as janelas acesas da ilha ao longo do plano."""
    def acao(ctx, f, t):
        if 'limiar' not in PROPS:
            return
        v = pontos[0][1]
        for (ta, va), (tb, vb) in zip(pontos, pontos[1:]):
            if ta <= t <= tb:
                v = va + (vb - va) * min(1.0, (t - ta) / max(0.05, min(0.25, tb - ta)))
                break
            if t > tb:
                v = vb
        PROPS['limiar'].default_value = v
        PROPS['limiar'].keyframe_insert('default_value', frame=f)
    return acao


def barco_do_avo():
    """O barco do avô: "Old Rowboat", de TooManyDemons (Sketchfab, CC BY), preparado por preparar_barco.py. Frente para +y; remos do próprio modelo."""
    arq = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 's15', 'barco.blend')
    with bpy.data.libraries.load(arq) as (de, para):
        para.objects = ['barco_remo']
    b = para.objects[0]
    bpy.context.scene.collection.objects.link(b)
    raiz = bpy.data.objects.new('barco', None)
    bpy.context.scene.collection.objects.link(raiz)
    k = BARCO_COMP / max(b.dimensions.y, 1e-6)
    b.scale = (k, k, k)
    b.rotation_euler.z = math.pi                                        # a proa do modelo aponta para -y
    b.location = (0, 0, -BARCO_CALADO)
    b.parent = raiz
    PROPS['barco'], PROPS['remos'] = raiz, []
    raiz.location = (0, -5000, -60)                                    # fora de vista até o plano dele
    return raiz

def mar_noite(cena):
    MG.oceano(cena, 600, z=0.0)
    ela()
    if not os.environ.get('SO_CASA'):
        ILHA.monta((0, 430), LIVRES)
    C1.JANELA = J0
    barco_do_avo()
    realista()


def sala(cena):
    """A sala da casa do Kromo (fechada): parede de tábuas, a porta de frente com a tranca, a janela do lado do mar com a cortina fechada,
    a cadeira de balanço da vó, o tricô, a mesa e o lampião. Fica longe da ilha: nada de fora aparece."""
    o0 = V((0, -9000, 0))
    pa, ch = C1.madeira('sala_parede', (0.36, 0.24, 0.15), 10), C1.madeira('sala_chao', (0.25, 0.16, 0.09), 8, giro=True)
    caixa('sala_chao', (40, 32, 0.5), o0 + V((0, 0, -0.25)), ch)
    caixa('sala_teto', (40, 32, 0.5), o0 + V((0, 0, 13)), pa)
    caixa('sala_fundo', (40, 0.6, 13), o0 + V((0, 16, 6.5)), pa)
    caixa('sala_frente', (40, 0.6, 13), o0 + V((0, -16, 6.5)), pa)
    caixa('sala_e', (0.6, 32, 13), o0 + V((-20, 0, 6.5)), pa)
    caixa('sala_d', (0.6, 32, 13), o0 + V((20, 0, 6.5)), pa)
    # a porta (no fundo, y = +16) com a tranca
    caixa('porta', (5, 0.5, 9), o0 + V((8, 15.6, 4.5)), C1.madeira('porta', (0.22, 0.13, 0.07), 5))
    for z in (1.5, 7.5):
        caixa('porta_ferro', (5.2, 0.3, 0.4), o0 + V((8, 15.3, z)), C1.mat('ferro_s', (0.05, 0.05, 0.05), 0.4, 1.0))
    for sx in (-1, 1):
        caixa('tranca_suporte', (0.6, 0.6, 1.0), o0 + V((8 + sx * 3.4, 15.1, 4.8)), C1.mat('ferro_s', (0.05, 0.05, 0.05), 0.4, 1.0))
    PROPS['tranca'] = caixa('tranca', (6.8, 0.5, 0.5), o0 + V((8, 14.8, 4.8)), C1.madeira('tranca', (0.32, 0.2, 0.1), 3))
    # a janela do lado do mar, com a cortina fechada e um pano de prato pendurado
    caixa('sala_jan', (7, 0.3, 6), o0 + V((-9, 15.7, 7)), C1.mat('sala_vidro', (0.02, 0.03, 0.04), 0.1))
    cort = C1.mat('sala_cortina', (0.42, 0.10, 0.10), 0.9)
    for k in range(12):
        forma('sala_cort', 'cilindro', o0 + V((-12.6 + k * 0.65, 15.2 - 0.15 * (k % 2), 7)), cort, vertices=10, radius=0.4, depth=7.5)
    # móveis
    caixa('mesa', (8, 5, 0.5), o0 + V((-6, -2, 4.2)), C1.madeira('mesa', (0.40, 0.25, 0.14), 4))
    for sx in (-1, 1):
        for sy in (-1, 1):
            caixa('mesa_pe', (0.5, 0.5, 4), o0 + V((-6 + sx * 3.5, -2 + sy * 2, 2)), C1.madeira('mesa', (0.40, 0.25, 0.14), 4))
    forma('bule', 'esfera', o0 + V((-7, -2, 5.2)), C1.mat('bule', (0.15, 0.32, 0.55), 0.3), segments=16, ring_count=10, radius=0.7)
    caixa('tapete_s', (12, 8, 0.1), o0 + V((4, 2, 0.05)), C1.mat('tapete_s', (0.40, 0.16, 0.12), 0.95))
    caixa('estante', (8, 2, 10), o0 + V((-15, -14.5, 5)), C1.madeira('estante', (0.34, 0.22, 0.12), 3))
    for k in range(9):
        caixa('pote', (0.9, 0.9, 1.4), o0 + V((-18.5 + k * 0.85, -14, 6.2 + (k % 3) * 2.6)), C1.mat(f'pote{k % 3}', ((0.6, 0.3, 0.2), (0.2, 0.4, 0.5), (0.7, 0.6, 0.3))[k % 3], 0.5))
    # a cadeira de balanço da vó e o novelo
    mad = C1.madeira('cadeira', (0.30, 0.18, 0.10), 3)
    cb = V((-10, 6, 0))
    caixa('cad_assento', (4, 3.6, 0.5), o0 + cb + V((0, 0, 2.2)), mad)
    caixa('cad_encosto', (4, 0.5, 5), o0 + cb + V((0, 1.9, 4.6)), mad)
    for sx in (-1, 1):
        a = forma('cad_balanco', 'anel', o0 + cb + V((sx * 1.8, 0, 3.2)), mad, giro=(0, math.pi / 2, 0), major_radius=3.4, minor_radius=0.18, major_segments=32, minor_segments=6)
        a.scale = (1, 1, 1)
    forma('novelo', 'esfera', o0 + cb + V((2.6, -1.5, 0.5)), C1.mat('novelo', (0.75, 0.25, 0.45), 0.9), segments=16, ring_count=10, radius=0.6)
    for nome, pos, en, cor in (('sala_luz', V((0, 0, 9.5)), 2000, (1.0, 0.72, 0.45)), ('sala_lampiao', V((-6, -2, 6.5)), 500, (1.0, 0.65, 0.35))):
        l = bpy.data.lights.new(nome, 'POINT')
        l.energy, l.color, l.shadow_soft_size = en, cor, 1.5
        o = bpy.data.objects.new(nome, l)
        bpy.context.scene.collection.objects.link(o)
        o.location, o.visible_camera = o0 + pos, False
    forma('lampiao_s', 'cilindro', o0 + V((-6, -2, 5.6)), C1.mat('lampiao_s', (1, 0.8, 0.5), 0.3, emite=(1.0, 0.65, 0.3), forca=10), vertices=12, radius=0.4, depth=1.2)
    moveis_sala()
    moveis2_sala()
    realista()


# ---------------------------------------------------------------- texturas de verdade na casa [usuário, 24/12/2026: "Deixe a casa com uma textura melhor,
# deixe o chão, portas, janelas... mais realista"]. Poly Haven (CC0), em coordenadas do mundo (as caixas são cubos esticados: em coordenadas do
# objeto a textura esticava). 1 unidade = 0,28 m.

PH = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'polyhaven')
TROCA = {  # material (nome sem o .001) -> (textura, escala, tinta)
    'parede_quarto': ('wood_plank_wall', 0.16, None), 'teto': ('wood_plank_wall', 0.16, (0.8, 0.75, 0.7)),
    'assoalho': ('old_wood_floor', 0.16, None), 'moldura': ('plastered_wall_04', 0.3, (1.15, 1.12, 1.05)),
    'cortina': ('fabric_pattern_07', 0.5, (1.0, 0.32, 0.30)), 'cama': ('wood_table_worn', 0.25, None), 'mesinha': ('wood_table_worn', 0.25, None),
    'prat': ('wood_table_worn', 0.25, None), 'tapete': ('poly_wool_herringbone', 0.4, (0.9, 0.45, 0.35)),
    'kromo_reboco': ('plastered_wall_04', 0.10, (1.05, 1.0, 0.92)), 'kromo_viga': ('weathered_planks', 0.25, (0.45, 0.35, 0.28)),
    'kromo_veneziana': ('wood_shutter', 0.30, (0.35, 0.75, 0.40)), 'kromo_moldura': ('plastered_wall_04', 0.3, (1.15, 1.12, 1.05)),
    'sala_parede': ('wood_plank_wall', 0.16, None), 'sala_chao': ('old_wood_floor', 0.16, None), 'porta': ('rough_pine_door', 0.11, None),
    'mesa': ('wood_table_worn', 0.25, None), 'tapete_s': ('poly_wool_herringbone', 0.4, (0.9, 0.42, 0.32)), 'estante': ('wood_table_worn', 0.25, (0.8, 0.7, 0.6)),
    'cadeira': ('wood_table_worn', 0.3, None), 'sala_cortina': ('fabric_pattern_07', 0.5, (1.0, 0.32, 0.30)), 'tranca': ('weathered_planks', 0.4, (0.7, 0.55, 0.4)),
    'cortina_fora': ('fabric_pattern_07', 0.5, (1.0, 0.32, 0.30)),
    'viz_reboco': ('plastered_wall_04', 0.10, (1.0, 0.92, 0.82)), 'viz_viga': ('weathered_planks', 0.25, (0.45, 0.35, 0.28)),
    'viz_parede': ('wood_plank_wall', 0.16, None), 'viz_assoalho': ('old_wood_floor', 0.16, None),
    'esc_reboco': ('plastered_wall_04', 0.08, (1.05, 0.98, 0.88)), 'esc_tabua_m': ('weathered_planks', 0.3, None), 'esc_tapado': ('weathered_planks', 0.2, (0.8, 0.7, 0.6)),
    'pier15': ('weathered_planks', 0.25, None), 'caixote': ('weathered_planks', 0.4, None),
}


def tex_real(nome, chave, escala, tinta=None):
    m = bpy.data.materials.new(nome + '_real')
    m.use_nodes, m['vestido'] = True, True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    vm = nt.nodes.new('ShaderNodeVectorMath')
    vm.operation = 'SCALE'
    nt.links.new(geo.outputs['Position'], vm.inputs[0])
    vm.inputs['Scale'].default_value = escala
    for suf in ('diff', 'rough', 'nor_gl'):
        im = nt.nodes.new('ShaderNodeTexImage')
        im.image = bpy.data.images.load(os.path.join(PH, f'{chave}_{suf}_2k.jpg'), check_existing=True)
        im.projection, im.projection_blend = 'BOX', 0.25
        if suf != 'diff':
            im.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(vm.outputs['Vector'], im.inputs['Vector'])
        if suf == 'diff':
            cor = im.outputs['Color']
            if tinta:
                mx = nt.nodes.new('ShaderNodeMix')
                mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
                mx.inputs['Factor'].default_value = 1.0
                nt.links.new(cor, mx.inputs[6])
                mx.inputs[7].default_value = (*tinta, 1)
                cor = mx.outputs[2]
            nt.links.new(cor, b.inputs['Base Color'])
        elif suf == 'rough':
            nt.links.new(im.outputs['Color'], b.inputs['Roughness'])
        else:
            nm = nt.nodes.new('ShaderNodeNormalMap')
            nm.inputs['Strength'].default_value = 1.2
            nt.links.new(im.outputs['Color'], nm.inputs['Color'])
            nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m


def realista():
    novos = {}
    for o in bpy.data.objects:
        if o.type != 'MESH':
            continue
        for sl in o.material_slots:
            m = sl.material
            if not m:
                continue
            base = m.name.split('.')[0]
            if base in TROCA:
                if base not in novos:
                    novos[base] = tex_real(base, *TROCA[base])
                sl.material = novos[base]
    print('texturas reais em', len(novos), 'materiais', flush=True)


# ---------------------------------------------------------------- móveis de verdade [usuário, 24/12/2026: "A cama também, objetos. tente aproximar do
# realismo com textura, luz sombra profundidade e modelos gratuitos, mas sem usar elementos muito pesados"]. Poly Haven (CC0), texturas 1k, malhas leves.

CAMA_ESC = 1.15


def _tira(pred):
    for o in list(bpy.data.objects):
        if pred(o):
            bpy.data.objects.remove(o)


def _mats(o):
    return {sl.material.name.split('.')[0] for sl in o.material_slots if sl.material} if o.type == 'MESH' else set()


def luz_area(nome, pos, alvo, tam, energia, cor):
    l = bpy.data.lights.new(nome, 'AREA')
    l.size, l.energy, l.color = tam, energia, cor
    o = bpy.data.objects.new(nome, l)
    bpy.context.scene.collection.objects.link(o)
    o.location = pos
    o.rotation_euler = (V(alvo) - V(pos)).to_track_quat('-Z', 'Y').to_euler()
    o.visible_camera = False
    return o


def assoalho(nome_velho, x0, x1, y0, y1, z, semente=3):
    """Piso de tábuas de verdade [usuário, 24/12/2026: "o chão está parecendo um tampo plano [...] deixe o chão com algum modelo de piso"]: cada tábua é
    uma peça com a borda arredondada, juntas escuras entre elas, emendas desencontradas e um desnível de poucos milímetros. Textura old_wood_floor."""
    r = random.Random(semente)
    _tira(lambda o: o.name.split('.')[0] == nome_velho)
    caixa(nome_velho + '_base', (x1 - x0, y1 - y0, 0.3), ((x0 + x1) / 2, (y0 + y1) / 2, z - 0.2), C1.mat('junta_piso', (0.02, 0.015, 0.01), 0.9))
    larg, alt = 0.62, 0.16
    mad = tex_real('tabua_piso', 'old_wood_floor', 0.16)
    n = 0
    x = x0
    while x < x1 - 0.05:
        y = y0 - r.uniform(0, 4.0)
        while y < y1:
            comp = r.uniform(4.5, 8.0)
            ya, yb = max(y, y0), min(y + comp, y1)
            if yb - ya > 0.4:
                t = caixa('tabua', (larg - 0.035, yb - ya - 0.035, alt), (x + larg / 2, (ya + yb) / 2, z - alt / 2 + r.uniform(-0.012, 0.012)), mad, chanfro=0.03)
                t.rotation_euler = (r.uniform(-0.004, 0.004), r.uniform(-0.004, 0.004), 0)
                n += 1
            y += comp
        x += larg
    print('tábuas do piso:', n, flush=True)


def moveis_quarto(hora):
    velhos = ('cama', 'colchao', 'coberta', 'travesseiro', 'pe_cama', 'mesinha', 'prateleira', 'livro')
    assoalho('chao_quarto', J0.x - 11.9, J0.x + 11.9, J0.y - 17.9, J0.y - 0.3, PISO)
    for o in bpy.data.objects:                                         # a base de pedra da casa passava 8 cm acima do chão do quarto (era a "tampa" cinza)
        if o.name.split('.')[0] == 'k_base':
            o.location.z -= 1.5
    _tira(lambda o: o.name.split('.')[0] in velhos or 'abajur' in _mats(o))
    k = MG.kit
    cm = MG.poe(k('GothicBed_01'), (CAMA[0], CAMA[1], PISO), 0.0, CAMA_ESC, 'cama_real')
    cm.scale.z *= CAMA_ALTA
    MG.poe(k('ClassicNightstand_01'), (CAMA[0], J0.y - 3.4, PISO), 0.0, 1.0, 'criado')
    MG.poe(k('Lantern_01'), (CAMA[0] - 0.4, J0.y - 3.4, PISO + 0.70 * 3.5714), 0.4, 1.4, 'lampiao_mesa')
    MG.poe(k('jug_01'), (CAMA[0] + 0.6, J0.y - 3.3, PISO + 0.70 * 3.5714), 1.2, 1.0, 'jarra')
    MG.poe(k('Shelf_01'), (8.6, J0.y - 0.35, PISO), 0.0, 1.0, 'estante_q')
    MG.poe(k('ceramic_vase_01'), (8.0, J0.y - 1.1, PISO + 2.08 * 3.5714), 0.0, 1.0, 'vaso')
    MG.poe(k('decorative_book_set_01'), (9.6, J0.y - 1.0, PISO + 2.08 * 3.5714), math.pi / 2, 1.0, 'livros')
    MG.poe(k('hanging_picture_frame_01'), (-2.0, J0.y - 17.7, PISO + 6.2), math.pi, 1.0, 'quadro')
    for o in bpy.data.objects:                                         # a luz do abajur vai para o lampião do criado-mudo
        if o.name.startswith('luz_abajur'):
            o.location = (CAMA[0] - 0.4, J0.y - 3.4, PISO + 3.3)
            o.data.energy = 120 if hora == 'noite' else 40
    # luz que entra pela janela: de dia, branca e fria; de noite, azul e fraca (sombra macia no chão e na cama)
    if hora == 'noite':
        luz_area('janela_luz', (J0.x, J0.y + 6, J0.z + 3), (J0.x - 2, J0.y - 10, PISO), 6, 120, (0.55, 0.65, 1.0))
    else:
        luz_area('janela_luz', (J0.x, J0.y + 6, J0.z + 4), (J0.x - 2, J0.y - 10, PISO), 6, 1600, (0.85, 0.95, 1.0))


def moveis_sala():
    o0 = V((0, -9000, 0))
    _tira(lambda o: o.name.split('.')[0] in ('mesa', 'mesa_pe', 'bule', 'estante', 'pote', 'cad_assento', 'cad_encosto', 'cad_balanco', 'lampiao_s'))
    assoalho('sala_chao', o0.x - 19.7, o0.x + 19.7, o0.y - 15.7, o0.y + 15.7, 0.0, semente=5)
    k = MG.kit
    MG.poe(k('Rockingchair_01'), o0 + V((-10, 6, 0)), 0.0, 1.0, 'cadeira_vo')
    MG.poe(k('WoodenTable_01'), o0 + V((-6, -2, 0)), 0.0, 1.0, 'mesa_real')
    MG.poe(k('jug_01'), o0 + V((-7, -2, 0.55 * 3.5714)), 0.5, 1.2, 'jarra_s')
    MG.poe(k('Lantern_01'), o0 + V((-4.5, -2, 0.55 * 3.5714)), 0.0, 1.6, 'lampiao_s2')
    MG.poe(k('Shelf_01'), o0 + V((-15, -15.4, 0)), math.pi, 1.0, 'estante_s')
    MG.poe(k('ceramic_vase_01'), o0 + V((-14, -14.8, 2.08 * 3.5714)), 0.0, 1.2, 'vaso_s')
    MG.poe(k('ClassicNightstand_01'), o0 + V((-15.5, 6, 0)), math.pi / 2, 1.2, 'comoda_s')
    for x in (-2, 8):
        MG.poe(k('hanging_picture_frame_01'), o0 + V((x, -15.6, 7.5)), 0.0, 1.1, 'quadro_s')
    for o in bpy.data.objects:
        if o.name.startswith('sala_lampiao'):
            o.location = o0 + V((-4.5, -2, 3.2))
    luz_area('sala_janela', o0 + V((-9, 13, 9)), o0 + V((-6, -4, 0)), 5, 150, (1.0, 0.75, 0.55))   # luz quente rebatida da cortina


# ---------------------------------------------------------------- mais móveis prontos e o tapete persa [usuário, 24/12/2026: "Coloque umas mobilias prontas
# na casa e mude o tapete para o nosso padrão"]. Ligado só com MOVEIS2=1 até o usuário aprovar a foto (as filas em andamento não pegam).

def _tapete(pos, giro, comp):
    arq = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 's15', 'tapete.blend')
    with bpy.data.libraries.load(arq) as (de, para):
        para.objects = ['tapete_persa']
    t = para.objects[0].copy()
    bpy.context.scene.collection.objects.link(t)
    k = comp / max(t.dimensions.y, 1e-6) if t.dimensions.y else 1.0
    t.scale = (k, k, k * 0.6)
    t.location, t.rotation_euler.z = pos, giro
    return t


def moveis2_quarto():
    if os.environ.get('MOVEIS2', '1') == '0':                          # aprovado pelo usuário em 24/12/2026 ("pode aplicar os móveis e o tapete")
        return
    _tira(lambda o: o.name.split('.')[0] == 'tapete')
    _tapete((J0.x, J0.y - 6.0, PISO + 0.01), math.pi / 2, 8.0)
    k = MG.kit
    MG.poe(k('ArmChair_01'), (9.0, J0.y - 15.0, PISO), math.radians(200), 1.0, 'poltrona_q')
    MG.poe(k('calathea_orbifolia_01'), (10.6, J0.y - 4.0, PISO), 0.6, 1.3, 'planta_q')
    MG.poe(k('fancy_picture_frame_01'), (6.0, J0.y - 17.7, PISO + 6.4), math.pi, 1.0, 'quadro_q2')
    MG.poe(k('brass_candleholders'), (-11.0, J0.y - 16.5, PISO), 0.3, 1.0, 'castical_q')


def moveis2_sala():
    if os.environ.get('MOVEIS2', '1') == '0':                          # aprovado pelo usuário em 24/12/2026 ("pode aplicar os móveis e o tapete")
        return
    o0 = V((0, -9000, 0))
    _tira(lambda o: o.name.split('.')[0] == 'tapete_s')
    _tapete(o0 + V((3, 2, 0.01)), math.pi / 2, 10.0)
    k = MG.kit
    MG.poe(k('Sofa_01'), o0 + V((17.5, 2, 0)), -math.pi / 2, 1.1, 'sofa_s')
    MG.poe(k('GothicCabinet_01'), o0 + V((-2, 15.0, 0)), 0.0, 1.0, 'armario_s')
    MG.poe(k('ArmChair_01'), o0 + V((14, -10, 0)), math.radians(-140), 1.0, 'poltrona_s')
    MG.poe(k('calathea_orbifolia_01'), o0 + V((18.5, 14.5, 0)), 0.0, 1.4, 'planta_s')
    MG.poe(k('fancy_picture_frame_01'), o0 + V((-19.6, -2, 7.5)), -math.pi / 2, 1.2, 'quadro_s2')
    MG.poe(k('brass_candleholders'), o0 + V((-6.8, -2.4, 0.55 * 3.5714)), 0.0, 0.5, 'castical_s')


def tranca(t0, t1):
    """A tranca desce nos suportes da porta (P07a)."""
    def acao(ctx, f, t):
        o = PROPS.get('tranca')
        if not o:
            return
        if 'z0' not in PROPS:
            PROPS['z0'] = o.location.z
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        o.location.z = PROPS['z0'] + 2.5 * (1 - u * u * (3 - 2 * u))
        chave(o, 'location', f)
    return acao


def barco_segue(trilha_b, remar=True):
    """O barco acompanha a trilha (a mesma do Kromo, mais à frente nos pés) e os remos giram quando ele rema."""
    def acao(ctx, f, t):
        b = PROPS.get('barco')
        if not b:
            return
        x, y, giro = M.cs.trilha(t, trilha_b)
        b.location = (x, y, 0.05 + 0.12 * math.sin(t * 2.1))
        b.rotation_euler = (0.03 * math.sin(t * 1.7), 0.04 * math.sin(t * 1.3), giro + FR)
        chave(b, 'location', f)
        chave(b, 'rotation_euler', f)
        for k, r in enumerate(PROPS['remos']):
            s = 1 if k else -1
            r.rotation_euler = (0, 0, s * (0.5 * math.sin(t * 2 * math.pi / 1.4) if remar else 0.1))
            chave(r, 'rotation_euler', f)
    return acao


# ---------------------------------------------------------------- objetos de mão

def props(J, meus):
    C1._contorno_so_na_camera()
    if 'vizinha' in J:                                                  # o bebê enrolado na manta, no colo
        b = M.r6.vazio('bebe', (0, 0, 0))
        forma('bebe_manta', 'esfera', (0, 0, 0), tex_real('manta', 'knitted_fleece', 0.9, (0.85, 0.95, 1.15)), segments=20, ring_count=12, radius=0.9).parent = b
        bpy.data.objects['bebe_manta'].scale = (1.0, 0.8, 1.35)
        forma('bebe_cabeca', 'esfera', (0, -0.2, 1.05), C1.mat('bebe_pele', (0.95, 0.72, 0.58), 0.6), segments=16, ring_count=10, radius=0.48).parent = b
        Ob.poe_em(b, J['vizinha'], 'tronco', (0.25, -1.0, 2.75), (0, math.radians(-60), 0))
    if 'pescador' in J:                                                 # a vara por cima do ombro, apontando para trás (para o mar)
        v = forma('vara', 'cilindro', (0, 0, 0), C1.mat('vara', (0.25, 0.16, 0.08), 0.5), vertices=8, radius=0.07, depth=12, giro=(math.radians(-55), 0, 0))
        Ob.poe_em(v, J['pescador'], 'ombro_d', (-1.5, 3.5, 6.0))
    if 'davi' in J:                                                     # o livro (P09): um livro de verdade do Poly Haven, não um bloco
        lv = MG.poe(MG.kit('decorative_book_set_01', 'book_softcover_01_cover88'), (0, 0, 0), 0.0, 1.7, 'livro_davi')
        Ob.poe_em(lv, J['davi'], 'tronco', (0, -1.25, 2.75), (math.radians(-60), 0, math.pi / 2))
    if 'vo' in J:                                                       # o tricô no colo: pano de tricô de verdade (malha caída), agulhas e o novelo
        la = tex_real('trico_la', 'knitted_fleece', 0.9, (1.1, 0.45, 0.7))
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=16, y_subdivisions=12, size=1, location=(0, 0, 0))
        pano = bpy.context.object
        pano.name, pano.scale = 'trico', (1.7, 1.2, 1)
        for v in pano.data.vertices:                                    # cai pelos lados do colo, com ondas
            v.co.z = -0.55 * (abs(v.co.x) * 2) ** 2 + 0.04 * math.sin(v.co.y * 19) + 0.03 * math.sin(v.co.x * 23)
        pano.modifiers.new('grossura', 'SOLIDIFY').thickness = 0.06
        pano.modifiers.new('liso', 'SUBSURF').levels = 1
        bpy.ops.object.shade_smooth()
        pano.data.materials.append(la)
        Ob.poe_em(pano, J['vo'], 'tronco', (0, -1.2, 2.15), (math.radians(-15), 0, 0))
        metal = C1.mat('agulha', (0.75, 0.72, 0.68), 0.25, 1.0)
        for sx in (-1, 1):
            ag = forma('agulha', 'cilindro', (0, 0, 0), metal, giro=(0, math.radians(90 + sx * 25), 0), vertices=8, radius=0.04, depth=1.8)
            Ob.poe_em(ag, J['vo'], 'tronco', (sx * 0.25, -1.45, 2.55))
        nov = forma('novelo_vo', 'esfera', (0, 0, 0), la, segments=24, ring_count=16, radius=0.45)
        nov.modifiers.new('fios', 'DISPLACE').texture = bpy.data.textures.new('fios_novelo', 'WOOD')
        nov.modifiers['fios'].strength = 0.05
        MG.poe(MG.kit('wicker_basket_02'), (J['vo']['raiz'].location.x + 2.6, J['vo']['raiz'].location.y - 1.0, 0), 0.4, 2.2, 'cesto_la')
    if 'kromo' in J and any(p['nome'] in ('P29 contei', ) for p in meus):
        pass


# ---------------------------------------------------------------- os planos

def T(*a):
    return a


EP, EB = 1.0, -1.0
K_JAN = (J0.x - 1.2, J0.y - 2.0, FR)                                   # o Kromo na janela, olhando o mar
CAM_OMBRO = [(J0.x + 3.6, J0.y - 13.0, J0.z + 0.6), (J0.x + 3.2, J0.y - 11.5, J0.z + 0.5)]   # por cima do ombro, de dentro do quarto
MIRA_MAR = [(J0.x - 2, J0.y + 400, J0.z + 30), (J0.x - 2, J0.y + 400, J0.z + 34)]
CAMA = (-7.8, J0.y - 9.6)
CAMA_ALTA = 1.5                                                     # a cama é antiga e alta: o Kromo cabe embaixo sem atravessar o cobertor [usuário, 24/12/2026]
CAMA_TOPO = PISO + 0.52 * 3.5714 * 1.15 * CAMA_ALTA                 # o colchão da cama nova (GothicBed_01)
ANDA = 1.3                                                             # passo de quem anda devagar (unidades por segundo ~ 5)


def anda(x0, y0, x1, y1, t0, t1, giro=None):
    gr = giro if giro is not None else math.atan2(-(x1 - x0), (y1 - y0)) + FR
    return [(t0 - 1, x0, y0, gr), (t0, x0, y0, gr), (t1, x1, y1, gr), (t1 + 1, x1, y1, gr)]


H = [
    # 2. os costumes ------------------------------------------------------------------
    plano(9.58, 11.98, 'dia', [(-6, 452, 44), (-4, 446, 47)], [(3, 402, 52), (4, 402, 53)], (30, 34), (-3, 1), 0, 1, nome='P02 cortinas',
          acao=junto(ela_em(LONGE), 'cortina')),
    plano(12.02, 13.98, 'dia', [(-40, 560, 8), (-58, 548, 9)], [(-86, 486, 12), (-90, 480, 13)], (26, 28), (2, -1), 0, -1, nome='P03 escola', acao=ela_em(LONGE)),
    plano(14.02, 15.64, 'dia', [(PIER_X + 1.5, 545, 4.2), (PIER_X + 1.0, 541, 4.4)], [(PIER_X, 556, 5.5), (PIER_X, 556, 5.8)], (24, 26), (2, 0), 220, 1, nome='P04 pescador',
          acao=ela_em(LONGE), quem=dict(pescador=ator((PIER_X, 556, 0), cara=[(0, 'calma')], gestos=[g(-1, **SENTA, ombro_d=0.9)], z=2.9 - 1.5))),
    plano(15.68, 18.44, 'dia', [(6, 403.5, 43.2), (2, 403.5, 43.6)], [(0, 440, 44.5), (0, 460, 48)], (22, 24), (0, -2), 240, 1, nome='P05 de dia', soco=[(17.24, 0.06)], acao=ela_em(LONGE),
          quem=dict(kromo=ator(trilha=anda(-14, 411, 6, 411.5, 15.5, 18.6), cara=alterna(15.68, 18.44, 'cantar_a', 'cantar_b'), z=TERRACO),
                    gente1=ator(trilha=anda(14, 414, -6, 414.5, 15.5, 18.6), cara=[(0, 'simpatico')], z=TERRACO),
                    gente4=ator(trilha=anda(18, 408, 2, 408.5, 15.5, 18.6), cara=[(0, 'riso')], z=TERRACO),
                    gente3=ator(trilha=anda(-20, 416, -4, 416.5, 15.5, 18.6), cara=[(0, 'calma')], z=TERRACO))),
    plano(18.52, 21.88, 'noite', [(0, 2300, 30), (0, 2400, 40)], [(0, 4300, 700), (0, 4250, 690)], (30, 36), (0, 0), 0, 1, nome='P06 de noite ela anda', curva='suave',
          acao=ela_em(4600, anda=220, olhos_de=lambda t: min(1.0, max(0.0, (t - 18.6) / 0.8)) * 80)),
    plano(23.62, 25.48, 'noite', [(CAMA[0] + 11.0, CAMA[1] - 2.0, PISO + 4.6), (CAMA[0] + 10.0, CAMA[1] - 1.5, PISO + 4.2)], [(CAMA[0] + 4.2, CAMA[1], PISO + 1.2), (CAMA[0] + 4.2, CAMA[1], PISO + 1.2)], (22, 24), (0, 0), 120, 1,
          nome='P07b debaixo da cama', clima='noite', acao=ela_em(LONGE),
          quem=dict(kromo=ator((CAMA[0] - 1.0, CAMA[1], FX), cara=[(0, 'psiu')], gestos=[g(-1, ombro_d=2.5, ombro_e=2.5, abre_d=0.25, abre_e=0.25, cab=-1.3)],
                               deita=FX, z=PISO + 0.75, treme=0.02))),   # de bruços debaixo da cama, a cabeça para fora, olhando a câmera [usuário: "ele está deitado errado"]
    plano(25.56, 29.23, 'noite', [(-13, 403.8, 44.5), (-12.5, 405, 45)], [(-12, 420, 41.5), (-10, 440, 41)], (26, 30), (1, -1), 260, 1, nome='P08 uma crianca sai', soco=[(28.4, 0.08)],
          acao=ela_em(LONGE, olhos=30), quem=dict(kid1=ator(trilha=anda(PORTA.x, PORTA.y + 1.5, -9, 417.5, 25.5, 29.4), cara=[(0, 'hipno')], z=TERRACO))),
    # 3. a família e a pista ----------------------------------------------------------
    plano(29.26, 32.27, 'dia', [(13, 428, 42), (12, 425, 41.5)], [(9, 416, 41.8), (9, 416, 41.6)], (30, 34), (-2, 2), 220, 1, nome='P09 o Davi', acao=ela_em(LONGE),
          quem=dict(davi=ator((9, 416, FR), cara=[(0, 'calma'), (30.7, 'simpatico')], gestos=[g(-1, **SENTA, ombro_d=1.1, ombro_e=1.1, cab=0.25)], z=TERRACO - 1.2, olha=[(30.7, 0, 30)]))),
    plano(32.35, 34.42, 'dia', [(J0.x - 3, J0.y - 14, PISO + 4.5), (J0.x - 2, J0.y - 12, PISO + 4.2)], [(J0.x, J0.y - 5, PISO + 4), (J0.x, J0.y - 5, PISO + 4)], (24, 26), (3, -3), 200, 1,
          nome='P10a eu canto', acao=ela_em(LONGE),
          quem=dict(kromo=ator((J0.x, J0.y - 5, 0.3), cara=alterna(32.35, 34.42, 'cantar_a', 'riso'), gestos=[g(-1, ombro_d=1.6, abre_d=1.1), g(33.2, ombro_d=1.8, ombro_e=1.4, abre_d=1.2, abre_e=1.1, vira=0.2),
                                                                                                         g(33.9, ombro_d=2.0, ombro_e=0.4, abre_d=1.3, vira=-0.2)], z=PISO, pulos=[(33.25, 0.35, 0.6)]))),
    plano(34.46, 35.22, 'noite', [(CAMA[0] + 2.5, CAMA[1] - 1.5, CAMA_TOPO + 5.0), (CAMA[0] + 2.2, CAMA[1] - 1.0, CAMA_TOPO + 4.7)], [(CAMA[0], CAMA[1] + 1.6, CAMA_TOPO + 0.6), (CAMA[0], CAMA[1] + 1.6, CAMA_TOPO + 0.6)], (26, 30), (0, 0), 100, 1,
          nome='P10b ate dormindo', acao=ela_em(LONGE),
          quem=dict(kromo=ator((CAMA[0], CAMA[1] - 3.0, 0), cara=alterna(34.46, 35.22, 'dorme', 'cantarola', 0.25), deita=-FX, z=CAMA_TOPO + 0.5))),
    plano(35.30, 36.90, 'sala', [(4, -9012, 5.6), (3.5, -9010.5, 5.4)], [(2, -9003, 5.6), (2, -9003, 5.6)], (28, 32), (-2, 2), 220, 1, nome='P11 a mae', soco=[(35.9, 0.07)],
          quem=dict(mae=ator((2, -9003, 0.0), cara=[(0, 'bravo')], gestos=[g(-1, ombro_d=0.15, ombro_e=0.15, abre_d=0.38, abre_e=0.38, tronco=-0.1)], fala=(35.3, 36.9)))),
    plano(36.93, 40.98, 'sala', [(-3.5, -8998.6, 5.4), (-4.6, -8997.8, 5.1)], [(-10, -8994, 5.0), (-10, -8994, 4.8)], (30, 34), (2, -1), 220, -1, nome='P12 a vo',
          quem=dict(vo=ator((-10, -8994, 0.0), cara=[(0, 'simpatico'), (38.7, 'calma')], gestos=[g(-1, **SENTA, ombro_d=0.8, ombro_e=0.8)], z=0.25, fala=(37.4, 40.98)))),
    plano(41.02, 46.72, 'noite', [(VIZ.x + 1.5, VIZ.y + 15, VIZ.z + 6), (VIZ.x + 0.8, VIZ.y + 9.5, VIZ.z + 5.8)], [(VIZ.x, VIZ.y - 4, VIZ.z + 5.2), (VIZ.x, VIZ.y - 4, VIZ.z + 5.2)], (30, 34), (0, 0), 120, 1,
          nome='P13 o bebe da vizinha', acao=ela_em(LONGE),
          quem=dict(vizinha=ator(trilha=[(40, VIZ.x - 1, VIZ.y - 4, FR + 0.25), (42.5, VIZ.x + 1, VIZ.y - 4, FR - 0.25), (45, VIZ.x - 1, VIZ.y - 4, FR + 0.25), (48, VIZ.x + 1, VIZ.y - 4, FR - 0.25)],
                                 cara=alterna(41.02, 46.72, 'cantar_b', 'cantarola', 0.45), gestos=[g(-1, ombro_d=1.3, ombro_e=1.1, abre_d=-0.2, abre_e=-0.3, cab=0.2)], z=VIZ.z + 0.5))),
    plano(46.75, 52.78, 'noite', [(J0.x + 1.2, J0.y + 9.0, J0.z + 0.6), (J0.x + 0.6, J0.y + 6.5, J0.z + 0.4)], [(J0.x - 1.2, J0.y - 2.0, J0.z + 0.2), (J0.x - 1.2, J0.y - 2.0, J0.z + 0.3)], (30, 36), (0, 0), 120, 1, nome='P14 nunca ouvi',
          acao=ela_em(LONGE, olhos=40),
          quem=dict(kromo=ator(K_JAN, cara=alterna(46.75, 52.78, 'cantar_a', 'cantar_b', 0.34), z=PISO, gestos=[g(-1, ombro_d=0.3, ombro_e=0.3)], olha=[(48.7, 30, 0), (49.7, 0, 0)]))),
    # 4. a escalada (da janela) --------------------------------------------------------
    plano(52.82, 54.86, 'dia', CAM_OMBRO, MIRA_MAR, (30, 36), (0, 0), 180, 1, nome='P15 primeiro dia', acao=ela_em(9000),
          quem=dict(kromo=ator(K_JAN, cara=[(0, 'desconfiado')], z=PISO))),
    plano(54.90, 57.02, 'dia', CAM_OMBRO, [(J0.x - 2, 3400, 760), (J0.x - 2, 3400, 780)], (38, 50), (0, 0), 180, 1, nome='P16 segundo dia', acao=ela_em(3400),
          quem=dict(kromo=ator(K_JAN, cara=[(0, 'choque2')], z=PISO, treme=0.01))),
    plano(57.06, 60.14, 'dia', [(4, 492, 4), (2, 484, 6)], [(0, 900, 300), (0, 900, 420)], (22, 20), (0, 0), 0, 1, nome='P17 terceiro dia', soco=[(58.8, 0.08)], acao=ela_em(1450)),
    plano(60.18, 62.70, 'dia', [(CAMA[0] + 5, CAMA[1] - 7, CAMA_TOPO + 3.5), (CAMA[0] + 4, CAMA[1] - 5.5, CAMA_TOPO + 3.0)], [(CAMA[0], CAMA[1], CAMA_TOPO), (CAMA[0] - 0.5, CAMA[1] + 2, CAMA_TOPO + 0.4)], (26, 30), (2, 0), 160, 1,
          nome='P18 cama vazia', acao=ela_em(1450)),
    # 5. a crise ---------------------------------------------------------------------
    plano(62.74, 65.26, 'noite', [(CAMA[0] + 4, CAMA[1] - 4, CAMA_TOPO + 3.6), (CAMA[0] + 3.2, CAMA[1] - 3, CAMA_TOPO + 3.5)], [(CAMA[0], CAMA[1] + 2, CAMA_TOPO + 3.0), (CAMA[0], CAMA[1] + 2, CAMA_TOPO + 3.2)], (26, 30), (0, 0), 90, 1,
          nome='P19 acordei', acao=ela_em(1450, olhos=40),
          quem=dict(kromo=ator((CAMA[0], CAMA[1] + 2, 0), cara=[(0, 'dorme'), (63.4, 'tonto'), (64.6, 'neutro')], gestos=[g(-1, **SENTA), g(63.3, **SENTA, tronco=-0.1)], z=CAMA_TOPO - 1.5))),
    plano(65.34, 67.18, 'noite', [(1.6 - 0, J0.y - 9.0 - 500, J0.z - 0.2), (1.2, J0.y - 7.0 - 500, J0.z - 0.3)], [(0, 0, 3.5), (0, 0, 3.5)], (55, 80), (0, 0), 100, 1, nome='P20 vi o Davi', acao=ela_em(1450, olhos=40), segue='davi_h',
          quem=dict(kromo=ator(K_JAN, cara=[(0, 'neutro'), (66.4, 'choque')], z=PISO), davi_h=ator(trilha=anda(-6, 492, 0, 508, 64.5, 68.0)))),
    plano(67.26, 70.14, 'noite', [(1.5, 6.5, 4.6), (1.2, 6.0, 4.5)], [(0, 0, 4.4), (0, 0, 4.4)], (32, 36), (0, 0), 160, 1, nome='P21 olhos brancos', segue='davi_h', acao=ela_em(1450, olhos=40),
          quem=dict(davi_h=ator(trilha=anda(0, 494, 0, 512, 66.8, 70.6), cara=[(0, 'hipno')]))),
    plano(70.18, 73.09, 'mar', [(2.5, -9, 2.6), (2.0, -7, 2.4)], [(0, 4, 0.4), (0, 40, 5)], (30, 28), (0, 0), 140, 1, nome='P22 nadou', segue='davi_h',
          acao=ela_em(ELA_MAR, olhos=45), quem=dict(davi_h=ator(trilha=anda(0, BARCO_Y - 108, 0, BARCO_Y - 96, 70.0, 73.3), cara=[(0, 'hipno')], gestos=braçada(70.0, 73.3), deita=1.25, z=-1.4))),
    plano(73.13, 75.25, 'mar', [(10, BARCO_Y - 203, 5), (9, BARCO_Y - 184, 5)], [(0, BARCO_Y - 207, 2.5), (0, BARCO_Y - 189, 2.5)], (24, 26), (2, -1), 220, -1, nome='P23 o barco do avo',
          acao=junto(ela_em(ELA_MAR, olhos=45), barco_segue(anda(0, BARCO_Y - 206, 0, BARCO_Y - 185, 73.0, 75.5))),
          quem=dict(kromo=ator(trilha=anda(0, BARCO_Y - 208.5, 0, BARCO_Y - 187.5, 73.0, 75.5), cara=[(0, 'bravo')], gestos=remada(73.0, 75.5), z=-1.0))),
    plano(75.29, 80.44, 'mar', [(3, BARCO_Y - 12, 2.5), (2, BARCO_Y - 9, 2.6)], [(0, BARCO_Y + 100, 55), (0, BARCO_Y + 100, 58)], (30, 34), (0, 0), 160, 1, nome='P24 era linda',
          soco=[(77.77, 0.07)], acao=junto(ela_em(ELA_MAR, olhos=60), barco_segue(anda(0, BARCO_Y + 0.5, 0, BARCO_Y + 1.0, 75.0, 80.6), remar=False)),
          quem=dict(kromo=ator(trilha=anda(0, BARCO_Y - 2.0, 0, BARCO_Y - 1.5, 75.0, 80.6), cara=[(0, 'neutro'), (76.6, 'encanto')], gestos=remada(75.0, 76.6) + [g(76.7, **SENTA, ombro_d=0.9, ombro_e=0.9, cab=-0.25)],
                                 z=-1.0))),
    # 6. a sacada (lembranças entram na montagem) ------------------------------------
    plano(80.52, 82.04, 'mar', [(2.2, BARCO_Y + 4.5, 4.6), (1.8, BARCO_Y + 3.6, 4.5)], [(0, BARCO_Y - 1.5, 4.3), (0, BARCO_Y - 1.5, 4.3)], (34, 42), (0, 0), 160, 1, nome='P25 lembrei',
          acao=junto(ela_em(ELA_MAR, olhos=60), barco_segue(anda(0, BARCO_Y + 1, 0, BARCO_Y + 1, 80, 82.2), remar=False)),
          quem=dict(kromo=ator(trilha=anda(0, BARCO_Y - 1.5, 0, BARCO_Y - 1.5, 80, 82.2), cara=[(0, 'encanto'), (81.0, 'choque2')], gestos=[g(-1, **SENTA, ombro_d=0.9, ombro_e=0.9)], z=-1.0, olha=[(81.0, 0, 20)]))),
    plano(90.07, 95.27, 'mar', [(7, BARCO_Y + 10, 3.5), (5, BARCO_Y + 7, 2.8)], [(0, BARCO_Y - 1.5, 5.0), (0, BARCO_Y - 1.5, 5.4)], (26, 30), (-3, 3), 240, 1, nome='P26 cantei',
          soco=[(92.84, 0.08), (93.59, 0.06), (94.39, 0.08)], acao=junto(ela_em(ELA_MAR, olhos_de=lambda t: 60 if t < 93.5 else max(0, 60 - (t - 93.5) * 30)), barco_segue(anda(0, BARCO_Y + 1, 0, BARCO_Y + 1, 90, 95.5), remar=False)),
          quem=dict(kromo=ator(trilha=anda(0, BARCO_Y - 1.5, 0, BARCO_Y - 1.5, 90, 95.5), cara=[(0, 'desconfiado'), (91.3, 'orgulho')] + alterna(92.84, 95.27, 'berro', 'cantar_a', 0.3),
                               gestos=[g(-1, **SENTA), g(92.3, abre_d=1.3, abre_e=1.3, ombro_d=0.3, ombro_e=0.3), g(93.6, abre_d=1.5, abre_e=1.5, ombro_d=1.0, ombro_e=1.0, tronco=-0.15)],
                               pulos=[(92.2, 0.3, 0.4)], z=-0.4))),
    plano(95.31, 99.11, 'mar', [(2.5, BARCO_Y + 9, 1.8), (2.0, BARCO_Y + 10.5, 1.7)], [(0, BARCO_Y + 16, 1.0), (0, BARCO_Y + 16, 1.0)], (34, 40), (0, 0), 200, 1, nome='P27 o Davi piscou',
          soco=[(97.16, 0.06)], acao=ela_em(ELA_MAR, olhos=0),
          quem=dict(davi2=ator((0, BARCO_Y + 16, 0.0), cara=[(0, 'tonto'), (96.2, 'choque2'), (97.16, 'vergonha')], gestos=[g(-1, ombro_d=0.3, ombro_e=0.3, abre_d=0.7, abre_e=0.7)], z=-3.0,
                                fala=(97.16, 99.11)))),
    plano(99.15, 101.10, 'mar', [(5, 12, 6), (4, 10, 5.5)], [(0, -20, 3), (0, -22, 3)], (26, 24), (0, 0), 200, -1, nome='P28 voltamos', segue='kromo',
          acao=junto(ela_em(ELA_MAR, olhos=0), barco_segue(anda(0, BARCO_Y - 20, 0, BARCO_Y - 60, 99.0, 101.3, giro=0.0))),
          quem=dict(kromo=ator(trilha=anda(0, BARCO_Y - 17.5, 0, BARCO_Y - 57.5, 99.0, 101.3, giro=0.0), cara=alterna(99.15, 101.1, 'cantar_a', 'riso'), gestos=remada(99.0, 101.3), z=-1.0),
                    davi2=ator(trilha=anda(0, BARCO_Y - 23.5, 0, BARCO_Y - 63.5, 99.0, 101.3, giro=0.0), cara=alterna(99.15, 101.1, 'cantar_b', 'riso', 0.4), gestos=[g(-1, **SENTA)], z=-1.0))),
    # 7. a revelação em contagem -----------------------------------------------------
    plano(101.14, 103.02, 'dia', [(4, 487, 8.5), (2.5, 486, 9.0)], [(0, 500, 5.6), (0, 500, 5.9)], (24, 26), (2, -2), 240, 1, nome='P29 contei', acao=ela_em(1450),
          quem=dict(kromo=ator((0, 500, 0.0), cara=[(0, 'orgulho'), (102.2, 'empolgado')], gestos=[g(-1, ombro_d=2.4, abre_d=0.3), g(102.1, ombro_d=2.6, ombro_e=2.0, abre_e=0.4)], z=PRAIA + 1.6),
                    gente1=ator((-6, 490, FX + 0.4), cara=[(0, 'choque2')]), gente2=ator((6, 491, W - 0.4), cara=[(0, 'desconfiado')]),
                    gente3=ator((-9, 484, FX + 0.6), cara=[(0, 'uau')]), gente5=ator((8, 485, W - 0.6), cara=[(0, 'calma')]))),
    plano(103.10, 105.10, 'noite', [(0, 1300, 6), (0, 1360, 8)], [(0, 3350, 760), (0, 3350, 780)], (34, 40), (0, 0), 0, 1, nome='P30 ela cantou',
          acao=junto(ela_em(3350, olhos_de=lambda t: min(1.0, max(0.0, (t - 103.3) / 0.6)) * 45), limiar([(0, 0.0)]))),
    plano(105.18, 109.69, 'noite', [(10, 560, 12), (30, 820, 260)], [(0, 420, 30), (0, 250, 40)], (24, 22), (0, 2), 0, 1, nome='P31 contagem', soco=[(106.78, 0.04), (107.69, 0.05), (108.52, 0.06)],
          acao=junto(ela_em(3350, olhos=40), limiar([(105.0, 0.0), (105.25, 0.004), (106.78, 0.03), (107.69, 0.25), (108.52, 1.0)]))),
    plano(109.77, 112.79, 'noite', [(VIZ.x - 2.5, VIZ.y + 8.5, VIZ.z + 5.4), (VIZ.x + 2.0, VIZ.y + 7.5, VIZ.z + 5.4)], [(VIZ.x - 0.5, VIZ.y - 4, VIZ.z + 5.0), (VIZ.x + 0.5, VIZ.y - 4, VIZ.z + 5.0)], (28, 32), (-2, 2), 140, 1,
          nome='P32 desafinados', acao=junto(ela_em(3350, olhos=40), limiar([(0, 1.0)])),
          quem=dict(vizinha=ator((VIZ.x - 3, VIZ.y - 4, FR), cara=alterna(109.77, 112.79, 'berro', 'cantar_a', 0.28), z=VIZ.z + 0.5, gestos=[g(-1, ombro_d=1.3, ombro_e=1.1)]),
                    gente3=ator((VIZ.x + 3, VIZ.y - 4.5, FR), cara=alterna(109.77, 112.79, 'cantar_b', 'riso', 0.36), z=VIZ.z + 0.5, gestos=[g(-1, abre_d=1.0, abre_e=1.0)]))),
    plano(112.84, 114.30, 'noite', [(0, 1500, 4), (0, 1530, 4)], [(0, 3350, 650), (0, 3350, 650)], (36, 38), (0, 0), 0, 1, nome='P33 nem um passo', acao=junto(ela_em(3350, olhos=30), limiar([(0, 1.0)]))),
    plano(114.34, 116.21, 'dia', CAM_OMBRO, MIRA_MAR, (30, 34), (0, 0), 180, 1, nome='P34a mais longe', acao=ela_em(6500),
          quem=dict(kromo=ator(K_JAN, cara=[(0, 'desconfiado'), (115.4, 'simpatico')], z=PISO))),
    plano(116.29, 117.65, 'dia', CAM_OMBRO, MIRA_MAR, (30, 32), (0, 0), 180, -1, nome='P34b mais ainda', acao=ela_em(11000),
          quem=dict(kromo=ator(K_JAN, cara=[(0, 'riso')], z=PISO, pulos=[(116.6, 0.3, 0.5)]))),
    plano(117.73, 119.73, 'aurora', [(0, 470, 16), (0, 480, 30)], [(0, 1500, 30), (0, 1500, 60)], (24, 22), (0, 0), 0, 1, nome='P35 mar vazio', acao=ela_em(0, some=True)),
    plano(119.77, 123.79, 'aurora', [(3, 484, 4.5), (1, 480, 5.0)], [(0, 512, 3.5), (0, 506, 4.0)], (26, 28), (0, 0), 220, 1, nome='P36 as criancas voltaram', soco=[(123.2, 0.07)],
          acao=ela_em(0, some=True),
          quem=dict(kid1=ator(trilha=anda(-5, 512, -4, 496, 119.3, 124.0), cara=[(0, 'parado_bocejo') if False else (0, 'dorme'), (121.5, 'calma')], passo=0.6),
                    kid2=ator(trilha=anda(4, 513, 3, 499, 119.6, 124.0), cara=[(0, 'calma')], passo=0.6),
                    kid3=ator(trilha=anda(-11, 514, -9, 502, 119.9, 124.0), cara=[(0, 'dorme')], passo=0.6),
                    kid4=ator(trilha=anda(10, 515, 8, 503, 120.2, 124.0), cara=[(0, 'tonto')], passo=0.6),
                    vizinha=ator((-2, 488, FR), cara=[(0, 'choro'), (123.2, 'riso')], gestos=[g(-1, abre_d=1.2, abre_e=1.2, ombro_d=1.0, ombro_e=1.0)]))),
    # 8. o final ---------------------------------------------------------------------
    plano(123.87, 128.34, 'noite', [(50, 760, 30), (35, 700, 34)], [(0, 380, 70), (0, 380, 74)], (28, 30), (0, -1), 0, 1, nome='P37 a ilha canta', acao=junto(ela_em(0, some=True), limiar([(0, 1.0)]))),
    plano(128.38, 132.60, 'dia', [(J0.x - 4, J0.y - 13, PISO + 5.0), (J0.x - 3, J0.y - 11, PISO + 4.8)], [(J0.x - 0.5, J0.y - 5, PISO + 4.2), (J0.x - 0.5, J0.y - 5, PISO + 4.2)], (26, 30), (2, -2), 200, 1,
          nome='P38 mas o Davi manda', soco=[(131.01, 0.08)], acao=ela_em(0, some=True),
          quem=dict(kromo=ator((J0.x - 1.6, J0.y - 5, 0.4), cara=alterna(128.38, 131.0, 'cantar_a', 'berro', 0.3) + [(131.1, 'vergonha')], gestos=[g(-1, ombro_d=2.4, abre_d=0.3), g(131.0, ombro_d=0.2)], z=PISO),
                    davi2=ator((J0.x + 1.8, J0.y - 5, -0.5), cara=[(0, 'desconfiado'), (130.95, 'bravo')], gestos=[g(-1), g(131.0, ombro_e=1.9, abre_e=-0.5, tronco=0.1)], z=PISO))),
]

# P07a: a mãe passa a tranca (sala, de noite); fica no lugar da sala
H.append(plano(21.92, 23.58, 'sala', [(3.5, -8999, 5.6), (4.0, -8997, 6.0)], [(8, -8984.5, 4.8), (8, -8984.5, 4.8)], (28, 34), (0, 0), 200, 1, nome='P07a a tranca', clima='noite', soco=[(22.4, 0.06)],
               acao=tranca(22.0, 22.6),
               quem=dict(mae=ator((7, -8987.5, FR), cara=[(0, 'psiu')], gestos=[g(-1, ombro_d=2.2, ombro_e=2.2), g(22.7, ombro_d=0.2, ombro_e=0.2), g(23.0, ombro_d=2.9, ombro_e=2.9, abre_d=-0.4, abre_e=-0.4)]))))
# o clima de cada plano pelo lugar
for p in H:
    if p['lugar'] in ('noite', 'mar') or p['nome'].startswith('P07a'):
        p['clima'] = 'noite'
    elif p['lugar'] == 'sala':
        p['clima'] = 'dentro'
    else:
        p['clima'] = 'dia'
    if isinstance(p['acao'], tuple):
        p['acao'] = None


def _cortina_acao():
    """P02: a cortina vermelha fecha na janela do 1º andar da casa do Kromo."""
    def acao(ctx, f, t):
        c = PROPS.get('cortina')
        if not c:
            return
        u = min(1.0, max(0.0, (t - 10.2) / 0.9))
        for k, o in enumerate(c):
            o.scale.x = 0.15 + 0.85 * (u * u * (3 - 2 * u))
            chave(o, 'scale', f)
    return acao


for p in H:
    if p['lugar'] == 'noite' and p['nome'][:3] not in ('P30', 'P31', 'P32', 'P33', 'P37'):
        p['acao'] = junto(p['acao'], limiar([(0, 1.0)]))
    if p['nome'] == 'P02 cortinas':
        p['acao'] = junto(ela_em(LONGE), _cortina_acao())


def cortinas_da_casa():
    """Nas janelas do lado do mar da casa do Kromo: duas já fechadas e uma que fecha no P02."""
    cort = C1.mat('cortina_fora', (0.45, 0.08, 0.08), 0.9)
    s, objs = 0.3, []
    for k, (xl, fecha) in enumerate(((-48, True), (-16, True), (16, False), (48, True))):
        kk = 1
        y = J0.y + (1.6 + 4 * kk + 0.8 + 0.7) * s
        z = J0.z + (-15 + 34 * kk + 34 * 0.52) * s
        for sx in (-1, 1):
            pivo = bpy.data.objects.new('cortina_pivo', None)
            bpy.context.scene.collection.objects.link(pivo)
            pivo.location = (xl * s + sx * 5 * s, y, z)
            pa = caixa('cortina_pano', (5 * s, 0.2, 15 * s), (xl * s + sx * 2.5 * s, y, z), cort, chanfro=0.02)
            pa.parent = pivo
            pa.location -= pivo.location
            if not fecha:                                              # a que fecha no P02 começa aberta
                objs.append(pivo)
                pivo.scale.x = 0.15
    PROPS['cortina'] = objs


# ---------------------------------------------------------------- lugares, mundo e render

def lugar_ilha(hora):
    def f(cena):
        ilha_toda(cena, hora)
        cortinas_da_casa()
        moveis_quarto(hora)
        moveis2_quarto()
        realista()
    return f


CENA = {'dia': lugar_ilha('dia'), 'noite': lugar_ilha('noite'), 'aurora': lugar_ilha('aurora'), 'mar': mar_noite, 'sala': sala, 'quem': QUEM, 'mostra': props}

_camera, _climas, _roda_acao = M.camera, M.climas, None


def _camera_s15(cena, historia, meus, qps):
    c = _camera(cena, historia, meus, qps)
    c.data.clip_start, c.data.clip_end = 0.1, 200000
    return c


def _climas_s15(cena, meus, w):
    _climas(cena, meus, w)
    if LUGAR == 'sala':
        w2 = bpy.data.worlds.new('sala_escuro')
        w2.use_nodes = True
        w2.node_tree.nodes['Background'].inputs['Color'].default_value = (0.05, 0.04, 0.03, 1)
        cena.world = w2
    else:
        ceu15(cena, LUGAR)
    MG.cycles(cena, int(os.environ.get('AMOSTRAS_C', '32')))
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'                                  # sem névoa de volume o OptiX roda (medido em 24/12/2026)
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    cena.cycles.device = 'GPU'
    cena.cycles.denoising_use_gpu = True
    cena.render.use_persistent_data = True


M.camera, M.climas = _camera_s15, _climas_s15
_trat = M.acabamento.tratamento


def _trat_s15(cena):
    _trat(cena)
    if LUGAR != 'sala':
        cor, k = HORA[LUGAR][3], HORA[LUGAR][4]
        NP.aplica(cena, cor, k_alto=k)
    if os.environ.get('SALVA'):
        bpy.ops.wm.save_as_mainfile(filepath=os.environ['SALVA'], compress=False)
        print('cena salva:', os.environ['SALVA'], flush=True)


M.acabamento.tratamento = _trat_s15


def _ve_gigante(cena, meus, J, qps, arq):
    """--tela ARQ com S15_VE=1: em que planos o gigante entra no quadro (sem contar o que tapa a vista). Para refazer só esses planos."""
    import json
    from bpy_extras.object_utils import world_to_camera_view
    raiz = ELA['raiz']
    filhos = [o for o in raiz.children_recursive if o.type == 'MESH']
    out = {}
    for p in meus:
        visto = 0
        for f in range(p['f'][0], p['f'][1] + 1, 4):
            cena.frame_set(f)
            if raiz.location.y > 100000:
                continue
            for o in filhos:
                for c in o.bound_box:
                    v = world_to_camera_view(cena, cena.camera, o.matrix_world @ V(c))
                    if v.z > 0 and -0.05 < v.x < 1.05 and -0.05 < v.y < 1.05:
                        visto += 1
                        break
                else:
                    continue
                break
        out[p['nome']] = [p['f'][0], p['f'][1], visto]
    json.dump(out, open(arq, 'w'), ensure_ascii=False, indent=0)
    print('VE', out, flush=True)


if os.environ.get('S15_VE'):
    M.tela = _ve_gigante

# a ação de cada plano recebe também a lista dos planos deste Blender (ela_em precisa saber onde começa o plano)
_roda = M.roda


def _roda15(historia, lugares):
    for p in historia:
        a = p['acao']
        if a:
            def emb(ctx, f, t, a=a, hist=historia):
                ctx.setdefault('meus', hist)
                a(ctx, f, t)
            p['acao'] = emb
    return _roda(historia, lugares)


if __name__ == '__main__':
    _roda15(H, CENA)
