"""S18, "A corda mais longe": a vila para o motor dos bonecos (25/12/2026).

Mesma vila das fotos (`vila18.py`): 11 casas em roda, o moinho no meio, cordas de porta em porta e até o moinho, o campo de grama e a névoa pintada.
O que muda para o vídeo:
- a casa do Kromo (7) e a do ancião (8) são feitas aqui, ocas: janela de verdade com veneziana aberta, porta que abre, sala acesa por dentro;
- todas as outras casas ganham porta de tábuas com dobradiça (para "uma porta bateu, dez portas, todas") e luz quente atrás;
- a corda mais longe sai da porta do ancião [historia.md: "Segurando a ponta da corda na porta dele"], passa pelo vão entre as casas 7 e 8 e vai 1300 u
  para o campo; no fim, um toco (Poly Haven) com a corda amarrada;
- os goblins: o anel de cópias paradas (`vila18.monstro_base`) e uma turma com esqueleto que anda, corre e fica parado com tiques (`GOB`).
Tudo o que tem sorteio usa `vila18.rnd` na mesma ordem: todos os Blenders montam a mesma vila.
"""
import math
import os
import random
import sys

import bpy
import bmesh
from mathutils import Matrix, Quaternion, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's15-criatura'), os.path.join(AQUI, '..', 's11-rolo')]
import vila18 as V18  # noqa: E402
import goblin_rig as GR  # noqa: E402

V = Vector
N_CASAS, R_CASAS = 11, V18.CASAS_R
K_KROMO, K_ANCIAO = 7, 8
ALT_GOB = 14.0                                     # uns 4 m, como na ficha
ESC_GOB = ALT_GOB / 2.08
LONGE_R = 1300.0                                    # o fim da corda mais longe (o toco)


def ang(k):
    return 2 * math.pi * k / N_CASAS + 0.25


def _medidas(i):
    r = random.Random(i * 13 + 5)
    return r.uniform(14, 18), r.uniform(13, 16)


def centro_casa(k):
    a = ang(k)
    return V((R_CASAS * math.cos(a), R_CASAS * math.sin(a), 0))


def frente(k):
    """Para onde a frente da casa k olha (o meio da vila)."""
    return (-centro_casa(k)).normalized()


def lado(k):
    """A direita de quem olha a casa de frente (de fora para dentro da casa)."""
    f = frente(k)
    return V((-f.y, f.x, 0))


def porta(k):
    """O chão na frente da porta (onde chega a corda)."""
    w, d = _medidas(k % 6)
    return centro_casa(k) + frente(k) * (d / 2 + 2.0)


def porta_x(k):
    """Onde fica a porta na frente da casa k (x da casa; + = lado(k)). Repete os sorteios do molde_casa (ilha_s15) até a porta."""
    if k in (K_KROMO, K_ANCIAO):
        return -_medidas(k % 6)[0] * 0.22
    i = k % 6
    w, d = _medidas(i)
    r = random.Random(i * 13 + 5)
    r.random()                                                          # sobra
    r.uniform(0.75, 1.25)                                               # altura do telhado
    r.random()                                                          # cumeeira
    for _ in range(2):                                                  # janelas dos dois andares
        for larg in (w, w, d, d):
            for _ in range(max(1, int(larg / 7.5))):
                if r.random() < 0.18:
                    continue
                r.random()
    return r.uniform(-w / 4, w / 4)


def na_porta(k, fora=3.0):
    """O chão bem na frente da porta da casa k, `fora` u para fora da parede."""
    w, d = _medidas(k % 6)
    return centro_casa(k) + lado(k) * porta_x(k) + frente(k) * (d / 2 + fora)


def janela(k):
    """O meio da janela do térreo das casas ocas (z 6)."""
    w, d = _medidas(k % 6)
    return centro_casa(k) + lado(k) * (w * 0.18) + frente(k) * (d / 2) + V((0, 0, 6.0))


def atras_da_janela(k, dentro=2.6):
    w, d = _medidas(k % 6)
    return centro_casa(k) + lado(k) * (w * 0.18) + frente(k) * (d / 2 - dentro)


A_VAO = 2 * math.pi * (K_KROMO + 0.5) / N_CASAS + 0.25            # o vão entre as casas 7 e 8, por onde a corda mais longe sai
DIR_LONGE = V((math.cos(A_VAO), math.sin(A_VAO), 0))
VAO = DIR_LONGE * (R_CASAS + 4)
TOCO = DIR_LONGE * LONGE_R


def na_corda(r):
    """Um ponto da corda mais longe a `r` do meio da vila (fora das casas)."""
    return DIR_LONGE * r


# ---------------------------------------------------------------- casas ocas (Kromo e ancião)

HEROI = {}                                          # k -> dict(janela, porta_obj, sala, ...)


def _frente_com_vaos(bm, w, y, esp, z0, z1, vaos, mi):
    """Parede de x=-w/2 a w/2 em y, com aberturas [(x0, x1, zb, zt)]: colunas entre os vãos, e acima/abaixo de cada vão."""
    import ilha_s15 as IL
    xs = sorted(vaos)
    cur = -w / 2
    for x0, x1, zb, zt in xs:
        if x0 > cur:
            IL._caixa(bm, ((cur + x0) / 2, y, (z0 + z1) / 2), (x0 - cur, esp, z1 - z0), mi)
        if zb > z0:
            IL._caixa(bm, ((x0 + x1) / 2, y, (z0 + zb) / 2), (x1 - x0, esp, zb - z0), mi)
        if zt < z1:
            IL._caixa(bm, ((x0 + x1) / 2, y, (zt + z1) / 2), (x1 - x0, esp, z1 - zt), mi)
        cur = x1
    if cur < w / 2:
        IL._caixa(bm, ((cur + w / 2) / 2, y, (z0 + z1) / 2), (w / 2 - cur, esp, z1 - z0), mi)


def _mats_casa():
    import ilha_s15 as IL
    if 'mats' not in HEROI:
        HEROI['mats'] = [V18._mat_tex('parede18', 'wood_plank_wall', 0.12, (0.85, 0.78, 0.68)), IL.mat_telhado(), IL.mat_janela(),
                         IL.mat_textura('casa_pedra', 'rock_wall_08', 0.06), V18._mat_tex('madeira18', 'weathered_planks', 0.08)]
    return HEROI['mats']


def _luz(nome, pos, energia, cor=(1.0, 0.62, 0.30), raio=1.2):
    d = bpy.data.lights.new(nome, 'POINT')
    d.energy, d.color, d.shadow_soft_size = energia, cor, raio
    d['s18_luz_casa'] = True
    o = bpy.data.objects.new(nome, d)
    bpy.context.scene.collection.objects.link(o)
    o.location = pos
    return o


def casa_oca(k, semente):
    """Casa de dois andares com o térreo oco: porta (folha com dobradiça), janela aberta com venezianas, sala com mesa, prateleira e lampião aceso.
    Montada em coordenadas da casa (frente para -y) e depois girada para o lugar."""
    import ilha_s15 as IL
    import mundo_grande as MG
    r = random.Random(semente)
    w, d = _medidas(k % 6)
    h, alt_tel = 23.0, w * 0.85
    PAREDE, TELHA, JANELA, PEDRA, MADEIRA = range(5)
    me = bpy.data.meshes.new(f'casa_oca_{k}')
    ob = bpy.data.objects.new(f'casa_oca_{k}', me)
    for m in _mats_casa():
        me.materials.append(m)
    bm = bmesh.new()
    e, T = 0.6, 10.0                                                    # espessura da parede, altura do térreo
    IL._caixa(bm, (0, 0, -20), (w + 1.0, d + 1.0, 40.6), PEDRA)        # a base de pedra até um pouco acima do chão (z 0,3)
    px, jx = -w * 0.22, w * 0.18                                        # porta à esquerda, janela à direita (de quem olha de fora)
    PW, PH = 4.2, 7.6
    JW, JB, JT = 4.4, 3.6, 8.4
    _frente_com_vaos(bm, w, -d / 2 + e / 2, e, 0.3, T, [(px - PW / 2, px + PW / 2, 0.3, 0.3 + PH), (jx - JW / 2, jx + JW / 2, JB, JT)], PAREDE)
    IL._caixa(bm, (0, d / 2 - e / 2, (0.3 + T) / 2), (w, e, T - 0.3), PAREDE)
    for sx in (-1, 1):
        IL._caixa(bm, (sx * (w / 2 - e / 2), 0, (0.3 + T) / 2), (e, d, T - 0.3), PAREDE)
    IL._caixa(bm, (0, 0, (T + h) / 2), (w + 1.2, d + 1.2, h - T), PAREDE)     # o andar de cima (maciço), avançando um pouco
    IL._caixa(bm, (0, 0, T - 0.3), (w + 1.8, d + 1.8, 0.7), MADEIRA)       # viga entre os andares
    IL._empena(bm, (0, 0, h), w + 1.2, d + 1.2, alt_tel, PAREDE)
    IL._telhado(bm, (0, 0, h), w + 1.2, d + 1.2, alt_tel, 1.6, TELHA)
    IL._caixa(bm, (w * 0.3, d * 0.2, h + alt_tel * 0.7), (2.6, 2.6, alt_tel * 1.1), PEDRA)
    jan_cima = []
    for x in (-w * 0.25, w * 0.25):                                     # janelas do andar de cima (umas acesas)
        jan_cima.append(IL._caixa(bm, (x, -(d + 1.2) / 2 - 0.15, T + (h - T) * 0.5), (3.0, 0.4, 4.6), JANELA))
        IL._caixa(bm, (x, -(d + 1.2) / 2 - 0.2, T + (h - T) * 0.5 - 2.6), (3.9, 0.6, 0.6), MADEIRA)
        IL._caixa(bm, (x, -(d + 1.2) / 2 - 0.2, T + (h - T) * 0.5 + 2.6), (3.9, 0.6, 0.6), MADEIRA)
    # molduras da porta e da janela, peitoril
    for c, t in (((px - PW / 2 - 0.3, -d / 2 - 0.1, 0.3 + PH / 2), (0.6, 0.9, PH)), ((px + PW / 2 + 0.3, -d / 2 - 0.1, 0.3 + PH / 2), (0.6, 0.9, PH)),
                 ((px, -d / 2 - 0.1, 0.3 + PH + 0.3), (PW + 1.2, 0.9, 0.6)),
                 ((jx - JW / 2 - 0.25, -d / 2 - 0.1, (JB + JT) / 2), (0.5, 0.9, JT - JB + 0.6)), ((jx + JW / 2 + 0.25, -d / 2 - 0.1, (JB + JT) / 2), (0.5, 0.9, JT - JB + 0.6)),
                 ((jx, -d / 2 - 0.35, JB - 0.2), (JW + 1.4, 1.4, 0.4)), ((jx, -d / 2 - 0.1, JT + 0.25), (JW + 1.0, 0.9, 0.5)),
                 ((jx, -d / 2 + 0.3, (JB + JT) / 2), (0.25, 0.3, JT - JB)), ((jx, -d / 2 + 0.3, (JB + JT) / 2 + 0.6), (JW, 0.3, 0.25))):   # a cruz do caixilho
        IL._caixa(bm, c, t, MADEIRA)
    IL._caixa(bm, (0, 0, 0.35), (w - 2 * e, d - 2 * e, 0.1), MADEIRA)     # o assoalho
    IL._caixa(bm, (0, 0, T - 0.75), (w - 2 * e, d - 2 * e, 0.2), MADEIRA)  # o forro
    bm.to_mesh(me)
    bm.free()
    at = me.attributes.new('acesa', 'FLOAT', 'FACE')
    jan = [p.index for p in me.polygons if p.material_index == JANELA]
    val = [0.0] * len(me.polygons)
    for j in jan[:6]:
        val[j] = 1.0
    at.data.foreach_set('value', val)
    ob['vestido'] = True
    bpy.context.scene.collection.objects.link(ob)
    giro = math.atan2(frente(k).y, frente(k).x) + math.pi / 2      # o -y da casa vai para a frente
    M = Matrix.Translation(centro_casa(k)) @ Matrix.Rotation(giro, 4, 'Z')
    ob.matrix_world = M
    # a folha da porta: tábuas, com a dobradiça no lado de fora da porta
    pf = _folha(f'porta_oca_{k}', PW - 0.15, PH - 0.1)
    pf.matrix_world = M @ Matrix.Translation((px - PW / 2 + 0.05, -d / 2 + 0.15, 0.35))
    # venezianas abertas para fora, coladas na parede
    for s in (-1, 1):
        vz = _folha(f'veneziana_{k}_{s}', JW / 2, JT - JB, ripas=True)
        vz.matrix_world = M @ Matrix.Translation((jx + s * (JW / 2 + 0.55), -d / 2 - 0.55, JB)) @ Matrix.Rotation(0 if s > 0 else math.pi, 4, 'Z')
    # a sala: lampião aceso, mesa, prateleira e uma cadeira (Poly Haven), longe da janela para o rosto caber nela
    def poe(nome, xl, yl, giro_l, esc, filtro=None):
        p = M @ V((xl, yl, 0.4))
        return MG.poe(MG.kit(nome, filtro), (p.x, p.y, p.z), giro + giro_l, esc)
    poe('WoodenTable_01', w * 0.05, d * 0.12, 0.0, 1.15)
    poe('WoodenChair_01', -w * 0.18, d * 0.14, 1.2, 1.15)
    poe('Shelf_01', w * 0.25, d / 2 - 1.4, 0.0, 1.15)
    _luz(f'lampiao_{k}', M @ V((w * 0.05, d * 0.05, 6.2)), 900)
    _luz(f'lampiao2_{k}', M @ V((-w * 0.3, d * 0.25, 7.5)), 400)
    HEROI[k] = dict(M=M, giro=giro, porta=pf, janela=M @ V((jx, -d / 2, (JB + JT) / 2)), dentro_janela=M @ V((jx, -d / 2 + 2.6, 0.4)),
                    soleira=M @ V((px, -d / 2 + 1.2, 0.4)), fora_porta=M @ V((px, -d / 2 - 3.0, 0.0)), w=w, d=d)
    return ob


MAT_TABUA = None


def _folha(nome, larg, alt, ripas=False):
    """Folha de porta (ou veneziana) de tábuas com travessas e textura; origem na dobradiça (canto de baixo, lado x=0)."""
    global MAT_TABUA
    MAT_TABUA = MAT_TABUA or V18._mat_tex('tabua_porta', 'weathered_planks', 0.30, (0.62, 0.45, 0.32))
    me = bpy.data.meshes.new(nome)
    bm = bmesh.new()
    import ilha_s15 as IL
    n = max(3, int(larg / 0.75))
    for i in range(n):
        lx = larg / n
        IL._caixa(bm, (lx * (i + 0.5), 0, alt / 2), (lx * 0.94, 0.22, alt * (0.985 if not ripas else 1)), 0)
    if ripas:
        for j in range(int(alt / 0.55)):
            IL._caixa(bm, (larg / 2, -0.16, 0.3 + j * 0.55), (larg * 0.96, 0.08, 0.32), 0)
    else:
        for z in (alt * 0.18, alt * 0.82):
            IL._caixa(bm, (larg / 2, -0.17, z), (larg * 0.92, 0.12, 0.5), 0)
        IL._caixa(bm, (larg * 0.86, -0.32, alt * 0.48), (0.18, 0.3, 0.18), 0)    # a maçaneta
    bm.to_mesh(me)
    bm.free()
    me.materials.append(MAT_TABUA)
    o = bpy.data.objects.new(nome, me)
    o['vestido'] = True
    bpy.context.scene.collection.objects.link(o)
    return o


# ---------------------------------------------------------------- as outras casas, com porta que bate

PORTAS = {}                                          # k -> objeto da folha (dobradiça); rotation_euler.z: 0 fechada, giro0 + 1,5 aberta


def casas_com_portas():
    import ilha_s15 as IL
    mats = _mats_casa()
    moldes = []
    for i in range(6):
        r = random.Random(i * 13 + 5)
        w, d = r.uniform(14, 18), r.uniform(13, 16)
        ob, alto = IL.molde_casa(f'casa18_{i}', w, d, 3 + 2 * r.uniform(9.5, 11), 2, True, mats, i * 13 + 5)
        # a porta do molde: a caixa de madeira na frente, de z 1 a 8,6
        vs = [v.co for v in ob.data.vertices if abs(v.co.z - 1.0) < 0.02 and v.co.y < -d / 2 - 0.4]
        x0, x1 = (min(v.x for v in vs), max(v.x for v in vs)) if vs else (-2.1, 2.1)
        moldes.append((ob, w, d, (x0 + x1) / 2))
    brilho = _brilho_porta()
    for k in range(N_CASAS):
        if k in (K_KROMO, K_ANCIAO):
            casa_oca(k, 700 + k)
            PORTAS[k] = HEROI[k]['porta']
            continue
        ob, w, d, pxm = moldes[k % len(moldes)]
        o = ob.copy()
        bpy.context.scene.collection.objects.link(o)
        giro = math.atan2(frente(k).y, frente(k).x) + math.pi / 2
        M = Matrix.Translation(centro_casa(k)) @ Matrix.Rotation(giro, 4, 'Z')
        o.matrix_world = M
        # luz quente "de dentro" na frente da porta pintada, e a folha de tábuas na frente dela
        bpy.ops.mesh.primitive_plane_add(size=1)
        g = bpy.context.object
        g.name = f'vao_porta_{k}'
        g.data.materials.append(brilho)
        g.matrix_world = M @ Matrix.Translation((pxm, -d / 2 - 0.62, 4.8)) @ Matrix.Rotation(math.pi / 2, 4, 'X') @ Matrix.Diagonal((3.9, 7.4, 1, 1))
        g.visible_shadow = False
        f = _folha(f'porta_{k}', 4.0, 7.5)
        f.matrix_world = M @ Matrix.Translation((pxm - 2.0, -d / 2 - 0.72, 1.05))
        PORTAS[k] = f
    for k, f in PORTAS.items():
        f['giro0'] = f.rotation_euler.z


def _brilho_porta():
    m = bpy.data.materials.new('vao_porta_luz')
    m.use_nodes, m['vestido'] = True, True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.05, 0.03, 0.02, 1)
    b.inputs['Emission Color'].default_value = (1.0, 0.58, 0.26, 1)
    b.inputs['Emission Strength'].default_value = 2.5
    return m


def porta_aberta(k, quanto, f):
    """quanto: 0 fechada, 1 aberta (para fora, uns 100 graus). Grava a chave no quadro f."""
    o = PORTAS[k]
    o.rotation_euler.z = o['giro0'] - quanto * math.radians(100)
    o.keyframe_insert('rotation_euler', frame=f)


# ---------------------------------------------------------------- cordas, moinho, campo

def cordas():
    portas = [porta(k) for k in range(N_CASAS)]
    for k, p in enumerate(portas):
        V18.linha_de_corda(p, V((0, 8, 0)), nome=f'corda_m{k}')
        V18.linha_de_corda(p, portas[(k + 1) % len(portas)], nome=f'corda_v{k}')
    # a corda mais longe: da porta do ancião até o vão, e do vão até o toco
    V18.linha_de_corda(porta(K_ANCIAO), VAO, passo=8.0, nome='corda_longe_a')
    V18.linha_de_corda(VAO, TOCO - DIR_LONGE * 2.0, passo=13.0, nome='corda_longe')
    for k, nome in ((K_ANCIAO, 'corda_ponta'), (9, 'corda_padaria')):       # a corda entra até a mão de quem está na porta
        V18.corda([porta(k) + V((0, 0, V18.CORDA_Z + 0.5)), na_porta(k, 0.6) + V((0, 0, V18.CORDA_Z - 0.4))], nome=nome, caida=0.3)
    # a corda nova da manhã (pista 1): sai da casa 5 para o campo, com um nó grande e caprichado no poste
    a5 = 2 * math.pi * 5.5 / N_CASAS + 0.25
    V18.linha_de_corda(porta(5), V((math.cos(a5), math.sin(a5), 0)) * 80, passo=10.0, nome='corda_nova')
    no(porta(5) + V((0, 0, V18.CORDA_Z + 0.2)))


def no(c):
    """Um nó de marinheiro no poste: voltas apertadas de corda em volta do poste e uma alça caída."""
    for i in range(4):
        z = c.z - 0.25 * i
        pts = [V((c.x + 0.5 * math.cos(a), c.y + 0.5 * math.sin(a), z + 0.06 * math.sin(a * 2))) for a in [2 * math.pi * j / 14 for j in range(15)]]
        V18.corda(pts, raio=0.12, nome=f'no_{i}', caida=0.0)
    V18.corda([c + V((0.5, 0, -0.1)), c + V((0.9, 0.2, -0.9)), c + V((0.6, 0.5, -1.5)), c + V((0.35, 0.3, -1.0)), c + V((0.5, 0, -0.3))], raio=0.12, nome='no_alca', caida=0.0)


def toco():
    import mundo_grande as MG
    col = MG.kit('tree_stump_01')
    o = MG.poe(col, (TOCO.x, TOCO.y, 0), A_VAO, 2.2, nome='toco')
    return o


ANEL = {}


def anel_de_goblins(col):
    """As cópias paradas em volta da vila (as mesmas das fotos) e a roda no fim da corda (sobe só quando eles fecham a roda)."""
    for i in range(260):
        a = V18.rnd.uniform(0, 2 * math.pi)
        r = V18.rnd.uniform(110, 620) if i > 20 else V18.rnd.uniform(88, 120)
        p = V((r * math.cos(a), r * math.sin(a), 0))
        if (p - p.project(DIR_LONGE)).length < 9 and p.dot(DIR_LONGE) > 0:     # o corredor da corda mais longe fica livre
            continue
        V18.monstro(col, (p.x, p.y, 0), (0, 0), V18.rnd.uniform(0.92, 1.1))
    roda = bpy.data.objects.new('roda_fim', None)
    bpy.context.scene.collection.objects.link(roda)
    roda.location = (TOCO.x, TOCO.y, 0)
    for i in range(22):
        a = 2 * math.pi * i / 22 + 0.1
        rr = 34 + 6 * math.sin(i * 2.3)
        e = V18.monstro(col, (TOCO.x + rr * math.cos(a), TOCO.y + rr * math.sin(a), 0), (TOCO.x, TOCO.y), 0.95 + 0.1 * math.sin(i))
        e.parent = roda
        e.location = (rr * math.cos(a), rr * math.sin(a), 0)
    ANEL['roda'] = roda
    return roda


def roda_sobe(quanto, f):
    """0 = a roda do fim da corda escondida debaixo do chão; 1 = em pé em volta da gente."""
    r = ANEL['roda']
    r.location.z = -40 * (1 - quanto)
    r.keyframe_insert('location', frame=f)


def pas_do_moinho():
    """O objeto das pás (o que gira) do moinho importado; None se não achar."""
    m = bpy.data.objects.get('moinho')
    if not m:
        return None
    o = bpy.data.objects.get('bois_pale_LP')
    if o:
        return o
    cand = [o for o in m.children_recursive if o.type in ('MESH', 'EMPTY') and any(s in o.name.lower() for s in ('blade', 'wing', 'pa', 'sail', 'rotor', 'propel', 'wheel', 'vane'))]
    return cand[0] if cand else None


def vila(cena, hora):
    V18._mundo(cena)
    V18.chao()
    casas_com_portas()
    V18.moinho()
    cordas()
    toco()
    col = V18.monstro_base()
    for o in col.objects:
        o['vestido'] = True
    anel_de_goblins(col)
    acende(hora)
    return col


def acende(hora):
    """De dia as luzes de dentro das casas ficam fracas; de noite, fortes."""
    k = {'dia': 0.35, 'manha': 0.25, 'nevoa': 0.5, 'noite': 1.6}.get(hora, 1.0)
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.get('s18_luz_casa'):
            o.data.energy *= k
    m = bpy.data.materials.get('vao_porta_luz')
    if m:
        m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.5 * k


# ---------------------------------------------------------------- goblins com esqueleto (os que andam perto da câmera)

GOB = {}                                             # nome -> dict(arm, fase)


def goblin(nome, fase=0.0):
    _, arm = GR.monta()
    arm.name = 'gob_' + nome
    arm.scale = (ESC_GOB,) * 3
    arm.location = (0, 0, -900)
    for o in arm.children:
        o['vestido'] = True
    for pb in arm.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    GOB[nome] = dict(arm=arm, fase=fase)
    return arm


def _q_arm(arm, osso, q_mundo):
    """Rotação dada no espaço do esqueleto, passada para o espaço do osso (sem contar o pai)."""
    b = arm.data.bones[osso].matrix_local.to_quaternion()
    return b.inverted() @ q_mundo @ b


EIXO_X, EIXO_Y, EIXO_Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))


def pose_gob(nome, t, modo='parado', vel=0.0, dist=0.0, boca=0.15, olha=0.0, tomba=0.12, braco=55.0, curva=0.0, ergue=0.0):
    """Põe a pose no instante t. modo: 'parado' (balança e tem tiques), 'anda' (de lado, devagar, braços compridos), 'corre' (passo largo, inclinado).
    dist = quanto já andou (o passo segue o chão); olha = giro da cabeça (rad); boca = 0 fechada a 1 aberta;
    curva = quanto o tronco se debruça para a frente (rad, dividido entre coluna e peito); ergue = a cabeça levanta de volta (para olhar a janela)."""
    G = GOB[nome]
    arm, fs = G['arm'], G['fase']
    pb = arm.pose.bones
    Q = Quaternion
    passo = {'anda': 9.0, 'corre': 14.0}.get(modo, 9.0)
    ph = dist / passo * 2 * math.pi + fs
    a_coxa = {'anda': 0.42, 'corre': 0.75}.get(modo, 0.0)
    a_brac = {'anda': 0.35, 'corre': 0.8}.get(modo, 0.0)
    incl = {'anda': 0.12, 'corre': 0.38}.get(modo, 0.05)
    # tiques: trancos curtos da cabeça (como os espasmos do S15)
    tique = 0.0
    if modo == 'parado':
        r = random.Random(int(t * 2.3 + fs * 10))
        u = (t * 2.3 + fs * 10) % 1.0
        if r.random() < 0.35:
            tique = r.uniform(-0.35, 0.35) * math.exp(-u * 7)
    sway = 0.04 * math.sin(t * 1.3 + fs)
    for s, sg in (('L', 1), ('R', -1)):
        c = math.sin(ph) * sg
        pb[f'coxa.{s}'].rotation_quaternion = _q_arm(arm, f'coxa.{s}', Q(EIXO_X, -a_coxa * c))
        pb[f'canela.{s}'].rotation_quaternion = _q_arm(arm, f'canela.{s}', Q(EIXO_X, (0.9 if modo == 'corre' else 0.6) * max(0.0, c) * (a_coxa > 0)))
        desce = Q(EIXO_Y, math.radians(braco) * sg)
        bal = Q(EIXO_X, a_brac * c + (0.0 if modo != 'corre' else -0.5) - curva * 0.9)      # debruçado, os braços continuam caindo para o chão
        pb[f'braco.{s}'].rotation_quaternion = _q_arm(arm, f'braco.{s}', bal @ desce)
        pb[f'antebraco.{s}'].rotation_quaternion = _q_arm(arm, f'antebraco.{s}', Q(EIXO_X, -0.18 - (0.6 if modo == 'corre' else 0.0)))
    pb['coluna'].rotation_quaternion = _q_arm(arm, 'coluna', Q(EIXO_X, incl * 0.5 + curva * 0.55) @ Q(EIXO_Y, sway))
    pb['peito'].rotation_quaternion = _q_arm(arm, 'peito', Q(EIXO_X, incl * 0.5 + curva * 0.45))
    pb['cabeca'].rotation_quaternion = _q_arm(arm, 'cabeca', Q(EIXO_X, -ergue) @ Q(EIXO_Z, olha + tique) @ Q(EIXO_Y, tomba + tique * 0.6))
    pb['queixo'].rotation_quaternion = _q_arm(arm, 'queixo', Q(EIXO_X, math.radians(4 + 26 * boca)))
    for b in ('coxa.L', 'coxa.R', 'canela.L', 'canela.R', 'braco.L', 'braco.R', 'antebraco.L', 'antebraco.R', 'coluna', 'peito', 'cabeca', 'queixo'):
        pb[b].keyframe_insert('rotation_quaternion', frame=bpy.context.scene.frame_current)


def gob_trilha(t, trilha):
    """trilha = [(t, x, y, giro)]: posição e giro por interpolação linear (o giro pelo caminho mais curto)."""
    if t <= trilha[0][0]:
        return trilha[0][1:]
    for a, b in zip(trilha, trilha[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / max(1e-6, b[0] - a[0])
            dg = (b[3] - a[3] + math.pi) % (2 * math.pi) - math.pi
            return (a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, a[3] + dg * u)
    return trilha[-1][1:]


def gobs(spec):
    """Ação de plano para a turma com esqueleto. spec = {nome: dict(trilha=[(t,x,y,giro)], modo, boca, olha, tomba)}; quem não está no spec some."""
    def acao(ctx, f, t):
        cena = bpy.context.scene
        cena.frame_current = f
        for nome, G in GOB.items():
            arm = G['arm']
            s = spec.get(nome)
            if not s:
                arm.location = (0, 0, -900)
                arm.keyframe_insert('location', frame=f)
                continue
            tr = s['trilha']
            x, y, gr = gob_trilha(t, tr)
            x0, y0, _ = gob_trilha(t - 1 / 30, tr)
            G['dist'] = G.get('dist', 0.0) + math.hypot(x - x0, y - y0)
            modo = s.get('modo', 'parado')
            vel = math.hypot(x - x0, y - y0) * 30
            if vel < 0.2 and modo != 'parado':
                modo_ag = 'parado'
            else:
                modo_ag = modo
            pula = 0.6 * abs(math.sin(G['dist'] / {'anda': 9.0, 'corre': 14.0}.get(modo_ag, 9.0) * 2 * math.pi)) if modo_ag != 'parado' else 0.0
            arm.location = (x, y, s.get('z', 0.0) + pula)
            arm.rotation_euler = (0, 0, gr)
            arm.keyframe_insert('location', frame=f)
            arm.keyframe_insert('rotation_euler', frame=f)
            def v(k, d):
                x_ = s.get(k, d)
                return x_(t) if callable(x_) else x_
            pose_gob(nome, t, modo_ag, vel, G['dist'], v('boca', 0.15), v('olha', 0.0), v('tomba', 0.12), v('braco', 55.0), v('curva', 0.0), v('ergue', 0.0))
    return acao
