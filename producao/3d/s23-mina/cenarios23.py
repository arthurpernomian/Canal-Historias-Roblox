"""Os lugares do Short S23 ("Os dois do Nilo"), para o motor dos bonecos (../s04-armario/motor.py).

- 'mina' (e 'neve', o mesmo lugar no inverno): a cidade mineira (as casas da vila do S18, com as luzes de dentro) e, para fora dela, a boca da
  mina num paredão de pedra: vigas de madeira velha, trilhos com dormentes saindo do túnel até a praça, o carrinho de minério, barris, caixas e
  lampiões. O túnel por dentro (rocha, escoras a cada 6 u, trilhos) é o mesmo objeto: a câmera entra nele.
  Coordenadas: a boca do túnel em (0, MINA_Y, 0), o túnel vai para -Y, a praça e a cidade ficam para +Y.
- 'dentro': a casa do Kromo (sala com o videogame, quarto com a janela do trovão, cozinha) e a padaria da dona Rosa, cada uma longe da outra.
Texturas e modelos: Poly Haven (CC0), no cache local. OBJ guarda o que os planos mexem.
"""
import math
import os
import random
import sys

import bpy
import bmesh
from mathutils import Matrix, Vector, noise

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's04-armario'), os.path.join(AQUI, '..', 's18-corda'), os.path.join(AQUI, '..', 's15-criatura'), os.path.join(AQUI, '..', 's11-rolo')]
import motor as M  # noqa: E402
import mundo_grande as MG  # noqa: E402
import vila18 as V18  # noqa: E402
import vila_s18 as VS  # noqa: E402
from motor import caixa, forma, luz, mat  # noqa: E402

V, PI = Vector, math.pi
OBJ = {}
MINA_Y = -112.0                        # a boca do túnel
PRACA = V((0, -94, 0))                 # o meio da praça onde a cidade senta
TUNEL_W, TUNEL_H, TUNEL_FIM = 12.0, 15.0, -200.0
BITOLA = 3.0                           # entre os trilhos
GIRO_VILA = 1.5 * PI - VS.A_VAO
SEM = set(os.environ.get('S23_SEM', '').split(','))         # para medir o custo: pinheiros, penhascos, pedras, casas        # gira a vila para o vão entre as casas 7 e 8 ficar de frente para a mina


def tex(nome, chave, escala, tinta=None):
    return V18.tex_real(nome, chave, escala, tinta)


def _gira_novos(antes, ang):
    R = Matrix.Rotation(ang, 4, 'Z')
    for o in set(bpy.data.objects) - antes:
        if not o.parent and o.name in bpy.context.scene.objects:
            o.matrix_world = R @ o.matrix_world


# ---------------------------------------------------------------- o paredão e o túnel

def _paredao(neve):
    """A face do morro: uma malha vertical com relevo de rocha, com o buraco do túnel. O relevo cresce longe da boca (a boca fica reta para as vigas)."""
    bm = bmesh.new()
    nx, nz, W, H = 120, 50, 240.0, 70.0
    vs = {}
    for i in range(nx + 1):
        for k in range(nz + 1):
            x, z = -W / 2 + W * i / nx, -2 + H * k / nz
            vs[i, k] = bm.verts.new((x, MINA_Y, z))
    for i in range(nx):
        for k in range(nz):
            q = [vs[i, k], vs[i + 1, k], vs[i + 1, k + 1], vs[i, k + 1]]
            cx = sum(v.co.x for v in q) / 4
            cz = sum(v.co.z for v in q) / 4
            if abs(cx) < TUNEL_W / 2 and cz < TUNEL_H:
                continue
            bm.faces.new(q)
    for v in bm.verts:
        x, z = v.co.x, v.co.z
        d = max(0.0, max(abs(x) - TUNEL_W / 2 - 1.5, z - TUNEL_H - 1.5))
        k = min(1.0, d / 6.0)
        n = noise.noise(V((x * 0.06, z * 0.06, 3.1))) * 7 + noise.noise(V((x * 0.25, z * 0.25, 9.7))) * 1.6
        v.co.y = MINA_Y - k * (4 + n) - 0.02 * abs(x) ** 1.35 * (1 if abs(x) > 20 else 0)
        v.co.z += k * noise.noise(V((x * 0.04, 7.0, z * 0.04))) * 3.0
    me = bpy.data.meshes.new('paredao')
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new('paredao', me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(tex('rocha_mina', 'rock_wall_08', 0.07, (0.85, 0.80, 0.76) if not neve else (0.92, 0.92, 0.95)))
    for p in me.polygons:
        p.use_smooth = True
    # o alto do morro, para trás (silhueta contra o céu) e os penhascos dos lados
    for x, y, e, g in () if 'penhascos' in SEM else ((-60, MINA_Y - 40, 0.26, 0.4), (58, MINA_Y - 44, 0.28, 2.6), (-5, MINA_Y - 85, 0.34, 1.3), (110, MINA_Y - 20, 0.22, 3.6), (-112, MINA_Y - 18, 0.24, 5.0)):
        MG.poe(MG.kit('coastal_cliff_01'), (x, y, -4), g, e, 'penhasco')
    return o


def _escora(y, larg=TUNEL_W, alto=TUNEL_H, grossa=1.0, nome='escora'):
    mad = tex('madeira_mina', 'weathered_planks', 0.25, (0.62, 0.50, 0.40))
    for s in (-1, 1):
        caixa(nome, (grossa, grossa, alto), (s * (larg / 2 - grossa / 2), y, alto / 2), mad, chanfro=0.12)
    caixa(nome + '_viga', (larg + 1.2, grossa * 1.15, grossa * 1.2), (0, y, alto + grossa * 0.4), mad, chanfro=0.12)
    for s in (-1, 1):                                  # mão-francesa nos cantos
        o = caixa(nome + '_mf', (0.5, 0.5, 2.6), (s * (larg / 2 - 1.3), y, alto - 0.95), mad, chanfro=0.08)
        o.rotation_euler = (0, s * 0.78, 0)


def _tunel(neve):
    rocha = tex('rocha_tunel', 'rock_wall_08', 0.09, (0.70, 0.64, 0.58))
    chao = tex('chao_tunel', 'dry_ground_rocks', 0.08, (0.55, 0.50, 0.45))
    comp = MINA_Y - TUNEL_FIM
    yc = (MINA_Y + TUNEL_FIM) / 2
    for s in (-1, 1):
        caixa('tunel_par', (1.0, comp, TUNEL_H + 2), (s * (TUNEL_W / 2 + 0.5), yc, TUNEL_H / 2), rocha, chanfro=0)
    caixa('tunel_teto', (TUNEL_W + 2, comp, 1.0), (0, yc, TUNEL_H + 1.0), rocha, chanfro=0)
    caixa('tunel_chao', (TUNEL_W, comp, 0.4), (0, yc, -0.2), chao, chanfro=0)
    caixa('tunel_fundo', (TUNEL_W + 2, 1.0, TUNEL_H + 2), (0, TUNEL_FIM - 0.5, TUNEL_H / 2), mat('breu', '#020203', 1.0), chanfro=0)
    # pedras soltas e o relevo das paredes (para não ficar caixa lisa)
    r = random.Random(23)
    pedra = MG.kit('rock_09')
    for k in range(0 if 'pedras' in SEM else 70):
        s = r.choice((-1, 1))
        y = r.uniform(TUNEL_FIM + 4, MINA_Y - 1)
        MG.poe(pedra, (s * r.uniform(TUNEL_W / 2 - 1.2, TUNEL_W / 2 - 0.4), y, r.uniform(-0.3, TUNEL_H * 0.8)), r.uniform(0, 6.3), r.uniform(0.35, 0.9), 'pedra_t')
    for y in range(int(MINA_Y) - 2, int(TUNEL_FIM) + 4, -6):
        _escora(y, nome='escora_t')
    # a entrada: escora mais grossa, com o lintel de tábuas e duas lanternas penduradas
    _escora(MINA_Y + 0.4, TUNEL_W + 0.4, TUNEL_H + 0.2, 1.4, 'boca')
    mad = tex('tabua_boca', 'weathered_planks', 0.25, (0.55, 0.44, 0.36))
    for k in range(5):
        caixa('tabua_boca', (TUNEL_W + 3.5, 0.3, 0.7), (0, MINA_Y + 1.25, TUNEL_H + 1.9 + 0.72 * k), mad, chanfro=0.05)
    for s in (-1, 1):
        MG.poe(MG.kit('Lantern_01'), (s * 6.2, MINA_Y + 1.4, 7.0), 0.3 * s, 2.0, 'lampiao_boca')
        luz(f'lampiao_boca{s}', 'POINT', (s * 6.2, MINA_Y + 2.0, 7.8), (0, 0, 0), 0.4,
            {'noite': (260, (1.0, 0.62, 0.30)), 'noite_n': (260, (1.0, 0.62, 0.30)), 'manha': (60, (1.0, 0.62, 0.30)), 'tarde': (0, (1, 1, 1))}, nevoa=0.0)


def _trilhos(neve):
    aco = mat('metal_trilho', '#6e6660', 0.35, metal=1.0)
    mad = tex('dormente', 'weathered_planks', 0.3, (0.48, 0.40, 0.32))
    y0, y1 = TUNEL_FIM + 2, MINA_Y + 13
    for s in (-1, 1):
        caixa('trilho', (0.28, y1 - y0, 0.36), (s * BITOLA / 2, (y0 + y1) / 2, 0.42), aco, chanfro=0.04)
        caixa('trilho_pe', (0.6, y1 - y0, 0.08), (s * BITOLA / 2, (y0 + y1) / 2, 0.26), aco, chanfro=0.02)
    y = y0
    r = random.Random(5)
    while y < y1:
        o = caixa('dormente', (4.6, 0.75, 0.32), (r.uniform(-0.1, 0.1), y, 0.08), mad, chanfro=0.06)
        o.rotation_euler.z = r.uniform(-0.04, 0.04)
        y += 1.7
    caixa('batente', (4.4, 0.9, 0.6), (0, y1 + 0.6, 0.3), mad, chanfro=0.1)
    OBJ['trilho_fim'] = y1


def carrinho(pos, giro=0.0, nome='carrinho'):
    """O carrinho de minério: caçamba de chapa enferrujada com rebites e reforços, quatro rodas de ferro e o minério dentro."""
    ferro = mat('metal_ferrugem', '#5a4232', 0.6, metal=0.6)
    escuro = mat('metal_roda', '#2c2a28', 0.4, metal=1.0)
    raiz = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(raiz)
    partes = []
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= 3.6 if v.co.z > 0 else 3.0
        v.co.y *= 4.6 if v.co.z > 0 else 4.0
        v.co.z *= 2.0
    top = [f for f in bm.faces if f.normal.z > 0.9]
    bmesh.ops.delete(bm, geom=top, context='FACES_ONLY')
    me = bpy.data.meshes.new(nome + '_cacamba')
    bm.to_mesh(me)
    bm.free()
    c = bpy.data.objects.new(nome + '_cacamba', me)
    bpy.context.scene.collection.objects.link(c)
    c.location = (0, 0, 2.2)
    me.materials.append(ferro)
    so = c.modifiers.new('esp', 'SOLIDIFY')
    so.thickness = 0.12
    c.modifiers.new('b', 'BEVEL').width = 0.04
    partes.append(c)
    for z in (1.5, 2.9):
        partes.append(caixa(nome + '_cinta', (3.3 + 0.6 * (z - 1.2) / 2, 0.16, 0.22), (0, -2.15 - 0.3 * (z - 1.5) / 1.4, z), escuro, chanfro=0.03))
        partes.append(caixa(nome + '_cinta', (3.3 + 0.6 * (z - 1.2) / 2, 0.16, 0.22), (0, 2.15 + 0.3 * (z - 1.5) / 1.4, z), escuro, chanfro=0.03))
    for k in range(7):
        partes.append(forma(nome + '_rebite', 'esfera', (-1.5 + 0.5 * k, -2.3, 2.9), escuro, radius=0.07, segments=10, ring_count=6))
    partes.append(forma(nome + '_minerio', 'esfera', (0, 0, 3.0), tex('minerio', 'dry_ground_rocks', 0.5, (0.32, 0.30, 0.30)), (1.6, 2.1, 0.5), radius=1.0, segments=24, ring_count=12))
    for sx in (-1, 1):
        for sy in (-1, 1):
            partes.append(forma(nome + '_roda', 'cilindro', (sx * BITOLA / 2, sy * 1.6, 0.85), escuro, giro=(0, PI / 2, 0), vertices=24, radius=0.65, depth=0.3))
            partes.append(forma(nome + '_cubo', 'cilindro', (sx * (BITOLA / 2 + 0.2), sy * 1.6, 0.85), ferro, giro=(0, PI / 2, 0), vertices=16, radius=0.22, depth=0.2))
    partes.append(caixa(nome + '_chassi', (2.8, 4.4, 0.4), (0, 0, 1.05), escuro, chanfro=0.05))
    for p in partes:
        p.parent = raiz
    raiz.location, raiz.rotation_euler.z = pos, giro
    return raiz


def _praca(neve):
    chao = tex('praca', 'snow_field_aerial' if neve else 'stony_dirt_path', 0.05, (0.95, 0.96, 1.0) if neve else (0.70, 0.64, 0.56))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, MINA_Y + 24, 0.02))
    bpy.context.object.scale = (80, 52, 1)
    p = bpy.context.object
    p.name = 'praca_chao'
    p.data.materials.append(chao)
    carrinho((14.5, MINA_Y + 10.0, 0), 0.45)
    for x, y, k, e, g in ((-15, MINA_Y + 4, 'wooden_barrels_01', 1.9, 0.4), (16, MINA_Y + 3, 'wooden_crate_01', 2.2, 0.2), (17, MINA_Y + 6.5, 'wooden_crate_01', 1.8, 1.0),
                          (-17, MINA_Y + 8, 'wooden_crate_01', 2.0, 0.6), (21, MINA_Y + 12, 'wooden_barrels_01', 1.7, 2.0), (-20, MINA_Y + 3, 'tree_stump_01', 2.4, 1.0)):
        MG.poe(MG.kit(k), (x, y, 0), g, e * 0.55, k)
    # postes com lampião na beira da praça
    mad = tex('poste_mina', 'weathered_planks', 0.3, (0.50, 0.40, 0.32))
    for k, (x, y) in enumerate(((-17, PRACA.y - 6), (17, PRACA.y - 6), (-19, PRACA.y + 10), (19, PRACA.y + 10))):
        caixa('poste_l', (0.6, 0.6, 9.0), (x, y, 4.5), mad, chanfro=0.08)
        caixa('poste_b', (2.4, 0.4, 0.4), (x + (1.0 if x < 0 else -1.0), y, 8.8), mad, chanfro=0.05)
        MG.poe(MG.kit('Lantern_01'), (x + (1.9 if x < 0 else -1.9), y, 6.8), 0.0, 1.7, 'lampiao_poste')
        luz(f'lampiao_poste{k}', 'POINT', (x + (1.9 if x < 0 else -1.9), y, 7.6), (0, 0, 0), 0.4,
            {'noite': (220, (1.0, 0.62, 0.30)), 'noite_n': (220, (1.0, 0.62, 0.30)), 'manha': (40, (1.0, 0.62, 0.30))}, nevoa=0.0)
    r = random.Random(11)
    for k in range(0 if 'pinheiros' in SEM else int(os.environ.get('S23_PINHEIROS', '0'))):    # pinheiros nas encostas (poucos: cada um pesa no Eevee)
        s = r.choice((-1, 1))
        MG.poe(MG.kit(os.environ.get('S23_PINHO', 'fir_tree_01')), (s * r.uniform(28, 70), r.uniform(MINA_Y - 6, MINA_Y + 25), 0), r.uniform(0, 6.3), r.uniform(0.55, 0.85), 'pinheiro')


def _ceu_luzes():
    luz('lua', 'SUN', (40, 120, 120), (0, MINA_Y, 0), 0.03,
        {'noite': (6.0, (0.55, 0.66, 1.0)), 'noite_n': (6.0, (0.65, 0.72, 1.0)), 'manha': (3.2, (1.0, 0.62, 0.36)), 'dia': (4.5, (1.0, 0.95, 0.86)), 'tarde': (3.4, (1.0, 0.66, 0.40))})
    luz('lua_ceu', 'AREA', (0, 40, 70), (0, MINA_Y, 0), 80,
        {'noite': (30000, (0.30, 0.38, 0.75)), 'noite_n': (36000, (0.45, 0.50, 0.80)), 'manha': (4000, (0.9, 0.62, 0.50)), 'dia': (9000, (0.80, 0.88, 1.0)), 'tarde': (6000, (0.95, 0.70, 0.55))}, sombra=False, nevoa=0.0)
    luz('tunel_frio', 'AREA', (0, MINA_Y - 40, TUNEL_H - 0.6), (0, MINA_Y - 40, 0), 8,
        {'noite': (900, (0.40, 0.48, 0.80)), 'noite_n': (900, (0.40, 0.48, 0.80)), 'manha': (900, (0.40, 0.48, 0.80))}, sombra=False, nevoa=0.0)


def flocos(n=2600, caixa_=(-40, 40, MINA_Y - 2, MINA_Y + 60, 0, 30)):
    """A neve caindo: muitos flocos numa malha só; a ação `neve_cai` desce a malha (e volta) a cada quadro."""
    r = random.Random(4)
    bm = bmesh.new()
    x0, x1, y0, y1, z0, z1 = caixa_
    for _ in range(n):
        c = V((r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1 + 30)))
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r.uniform(0.05, 0.12), matrix=Matrix.Translation(c))
    me = bpy.data.meshes.new('flocos')
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new('flocos', me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(mat('neve_floco', '#ffffff', 0.6, emissao=0.6))
    o.visible_shadow = False
    OBJ['flocos'] = o
    return o


def mina(cena, neve=False):
    antes = set(bpy.data.objects)
    if 'casas' not in SEM:
        VS.casas_com_portas()
        VS.acende('noite')
    _gira_novos(antes, GIRO_VILA)
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, 0))
    o = bpy.context.object
    o.name = 'campo'
    o.data.materials.append(tex('campo23', 'snow_02' if neve else 'aerial_grass_rock', 0.05, (0.92, 0.94, 1.0) if neve else (0.62, 0.70, 0.52)))
    _paredao(neve)
    _tunel(neve)
    _trilhos(neve)
    _praca(neve)
    _ceu_luzes()
    if neve:
        flocos()
    ganso()
    OBJ['ganso']['raiz'].location = (0, 0, -80)
    OBJ['luzes_casas'] = sorted([o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.get('s18_luz_casa')], key=lambda o: o.location.x)


def mina_neve(cena):
    mina(cena, True)


# ---------------------------------------------------------------- a casa do Kromo e a padaria

SALA, QUARTO, COZINHA, PADARIA = V((0, 0, 0)), V((300, 0, 0)), V((600, 0, 0)), V((900, 0, 0))


def _comodo(o, larg, fundo, alto, parede, piso, janela=None):
    """Chão, três paredes e teto (a frente aberta para a câmera, em -Y). janela = (x, z, w, h) na parede do fundo, com céu atrás."""
    caixa('piso', (larg, fundo, 0.3), o + V((0, 0, -0.15)), piso, chanfro=0)
    caixa('teto', (larg, fundo, 0.3), o + V((0, 0, alto + 0.15)), mat('teto_casa', '#d9cbb4', 0.9), chanfro=0)
    for s in (-1, 1):
        caixa('par_l', (0.4, fundo, alto), o + V((s * larg / 2, 0, alto / 2)), parede, chanfro=0)
    if janela:
        x, z, w, h = janela
        y = fundo / 2
        for (a, b, c, d) in ((-larg / 2, x - w / 2, 0, alto), (x + w / 2, larg / 2, 0, alto), (x - w / 2, x + w / 2, 0, z - h / 2), (x - w / 2, x + w / 2, z + h / 2, alto)):
            caixa('par_f', (b - a, 0.4, d - c), o + V(((a + b) / 2, y, (c + d) / 2)), parede, chanfro=0)
        mad = tex('moldura_jan', 'wood_shutter', 0.3, (0.7, 0.6, 0.5))
        for dx, dz, tx, tz in ((0, h / 2, w + 0.5, 0.35), (0, -h / 2, w + 0.5, 0.35), (w / 2, 0, 0.35, h), (-w / 2, 0, 0.35, h), (0, 0, 0.18, h)):
            caixa('moldura_j', (tx, 0.5, tz), o + V((x + dx, y, z + dz)), mad, chanfro=0.04)
        ceu = caixa('ceu_jan', (w + 4, 0.1, h + 4), o + V((x, y + 6, z)), mat('ceu_janela', '#1a2244', 0.9, emissao=0.6), chanfro=0)
        OBJ.setdefault('ceu_jan', []).append(ceu)
    else:
        caixa('par_f', (larg, 0.4, alto), o + V((0, fundo / 2, alto / 2)), parede, chanfro=0)
    caixa('rodape', (larg, 0.15, 0.5), o + V((0, fundo / 2 - 0.25, 0.25)), mat('madeira_rodape', '#5a3a24', 0.6), chanfro=0.02)


def _kit(nome, pos, giro=0.0, esc=1.0):
    return MG.poe(MG.kit(nome), tuple(pos), giro, esc, nome)


def controle(nome='controle', quebrado=False):
    """O controle do videogame: corpo de plástico com as duas alças, direcional, botões coloridos e os analógicos."""
    pl = mat('plast_controle', '#22242a', 0.35)
    raiz = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(raiz)
    ps = [caixa(nome + '_corpo', (1.4, 0.7, 0.28), (0, 0, 0), pl, chanfro=0.12)]
    for s in (-1, 1):
        o = forma(nome + '_alca', 'esfera', (s * 0.72, 0.25, -0.02), pl, (0.42, 0.62, 0.28), radius=0.6, segments=20, ring_count=10)
        ps.append(o)
        ps.append(forma(nome + '_anal', 'cilindro', (s * 0.28, 0.12, 0.17), mat('plast_anal', '#3a3c44', 0.5), vertices=16, radius=0.13, depth=0.1))
    for k, (dx, dy, c) in enumerate(((0.62, -0.08, '#3ad86a'), (0.75, 0.04, '#e8433a'), (0.49, 0.04, '#3a7ae8'), (0.62, 0.16, '#f0c030'))):
        ps.append(forma(nome + f'_bt{k}', 'cilindro', (dx, dy, 0.16), mat('plast_bt' + c, c, 0.3), vertices=12, radius=0.06, depth=0.06))
    ps.append(caixa(nome + '_dir', (0.32, 0.1, 0.05), (-0.62, 0.04, 0.16), mat('plast_anal', '#3a3c44', 0.5), chanfro=0.02))
    ps.append(caixa(nome + '_dir2', (0.1, 0.32, 0.05), (-0.62, 0.04, 0.16), mat('plast_anal', '#3a3c44', 0.5), chanfro=0.02))
    for p in ps:
        p.parent = raiz
    OBJ[nome] = raiz
    return raiz


def dentro(cena):
    piso = tex('piso_casa', 'old_wood_floor', 0.12, (0.85, 0.75, 0.62))
    parede = tex('parede_casa', 'wood_plank_wall', 0.10, (0.88, 0.80, 0.68))
    reboco = tex('parede_reboco', 'plastered_wall_04', 0.08, (0.95, 0.88, 0.76))
    # a sala: sofá, poltrona, a TV num rack, o videogame
    _comodo(SALA, 30, 22, 13, reboco, piso, (6, 7.5, 6, 4.5))
    _kit('Sofa_01', SALA + V((-12, 0, 0)), -PI / 2, 1.0)
    _kit('ArmChair_01', SALA + V((10, 4, 0)), PI / 2 + 0.5, 1.0)
    _kit('Shelf_01', SALA + V((10, 9.5, 0)), PI, 1.0)
    rack = tex('rack', 'wood_table_worn', 0.3, (0.7, 0.55, 0.42))
    caixa('rack', (8, 2.4, 2.6), SALA + V((-3, 9.4, 1.3)), rack, chanfro=0.08)
    caixa('tv', (7.0, 0.4, 4.2), SALA + V((-3, 9.9, 5.0)), {'frente': mat('tela_tv', '#0e1220', 0.2, emissao=0.4), 'tras': mat('plast_tv', '#18181c', 0.4), 'lado': mat('plast_tv', '#18181c', 0.4)}, chanfro=0.06)
    caixa('console', (2.4, 1.6, 0.5), SALA + V((-3, 9.2, 2.85)), mat('plast_console', '#e8e8ec', 0.3), chanfro=0.08)
    controle('controle')
    OBJ['controle'].location = SALA + V((0, 0, -50))
    for k in range(5):
        OBJ[f'caco{k}'] = caixa(f'caco{k}', (0.3 + 0.1 * k, 0.25, 0.12), SALA + V((0, 0, -50)), mat('plast_controle', '#22242a', 0.35), chanfro=0.03)
    luz('sala_janela', 'AREA', SALA + V((6, 9, 7.5)), SALA + V((0, 0, 2)), 6, {'dentro': (900, (1.0, 0.92, 0.80)), 'noite_i': (60, (0.5, 0.6, 1.0))})
    luz('sala_teto', 'AREA', SALA + V((0, 0, 12.4)), SALA, 8, {'dentro': (900, (1.0, 0.90, 0.76)), 'noite_i': (700, (1.0, 0.78, 0.52))})
    # o quarto: a cama do Kromo, a janela do trovão, o criado-mudo
    _comodo(QUARTO, 26, 20, 12, parede, piso, (3, 7.0, 5, 4.5))
    _kit('GothicBed_01', QUARTO + V((-4, 3, 0)), PI, 1.0)
    _kit('ClassicNightstand_01', QUARTO + V((2.5, 7, 0)), PI, 1.0)
    _kit('Lantern_01', QUARTO + V((2.5, 7, 2.2)), 0.3, 1.0)
    OBJ['coberta'] = caixa('coberta', (5.6, 4.6, 0.5), QUARTO + V((-4, 1.2, 2.4)), tex('coberta', 'knitted_fleece', 0.4, (0.35, 0.55, 0.85)), chanfro=0.22)
    OBJ['raio'] = luz('raio', 'AREA', QUARTO + V((3, 16, 9)), QUARTO + V((0, 0, 2)), 10, {}, sombra=True, nevoa=0.0)
    luz('quarto_abajur', 'POINT', QUARTO + V((5, 7, 4.0)), QUARTO, 0.5, {'noite_i': (380, (1.0, 0.62, 0.30)), 'dentro': (80, (1.0, 0.62, 0.30))}, nevoa=0.0)
    luz('quarto_lua', 'AREA', QUARTO + V((3, 8, 7)), QUARTO, 5, {'noite_i': (700, (0.5, 0.6, 1.0))}, sombra=False)
    luz('quarto_teto', 'AREA', QUARTO + V((0, -2, 11.4)), QUARTO, 8, {'noite_i': (350, (0.7, 0.72, 0.95))}, sombra=False)
    # a cozinha: mesa com quatro cadeiras, pratos, o lampião
    _comodo(COZINHA, 26, 20, 12, parede, piso, (-6, 7.5, 5, 4))
    _kit('WoodenTable_01', COZINHA + V((0, 1, 0)), 0.0, 1.0)
    for k, (dx, dy, g) in enumerate(((-3.6, 1, PI / 2), (3.6, 1, -PI / 2), (0, 4.6, PI))):
        _kit('WoodenChair_01', COZINHA + V((dx, dy, 0)), g, 1.0)
    _kit('jug_01', COZINHA + V((1.0, 1.5, 2.75)), 0.0, 1.0)
    louca = mat('louca_prato', '#f2efe6', 0.25)
    OBJ['pratos'] = []
    for k, (dx, dy) in enumerate(((-1.8, 1), (1.8, 1), (0, 3.0), (0, -0.8))):
        pr = forma('prato', 'cilindro', COZINHA + V((dx, dy, 2.78)), louca, vertices=32, radius=0.75, depth=0.08)
        OBJ['pratos'].append(pr)
    _kit('Lantern_01', COZINHA + V((-1, 2, 2.75)), 0.0, 1.0)
    luz('coz_lampiao', 'POINT', COZINHA + V((-1, 2, 4.2)), COZINHA, 0.5, {'noite_i': (600, (1.0, 0.62, 0.30)), 'dentro': (80, (1.0, 0.62, 0.30))}, nevoa=0.0)
    luz('coz_teto', 'AREA', COZINHA + V((0, 0, 11.4)), COZINHA, 6, {'noite_i': (1100, (1.0, 0.74, 0.48)), 'dentro': (700, (1.0, 0.92, 0.80))})
    # a padaria da dona Rosa: balcão, prateleiras de pão, o forno, a mesa do Juca
    _comodo(PADARIA, 30, 22, 13, tex('parede_pad', 'plastered_wall_04', 0.08, (1.0, 0.86, 0.66)), tex('piso_pad', 'old_wood_floor', 0.12, (0.80, 0.68, 0.55)))
    mad = tex('balcao_pad', 'wood_table_worn', 0.25, (0.75, 0.58, 0.42))
    caixa('balcao', (14, 2.6, 3.0), PADARIA + V((-5, 6, 1.5)), mad, chanfro=0.08)
    for z in (5.0, 7.2, 9.4):
        caixa('prat_pad', (12, 1.4, 0.3), PADARIA + V((-5, 10.2, z)), mad, chanfro=0.05)
        for k in range(8):
            forma('pao', 'esfera', PADARIA + V((-10.2 + 1.45 * k, 10.0, z + 0.55)), mat(f'pao_casca{k % 2}', ('#c47a32', '#a8642a')[k % 2], 0.75), (1.2, 0.7, 0.6), radius=0.62, segments=20, ring_count=10)
    caixa('forno_pad', (6, 3.5, 7), PADARIA + V((9, 8.5, 3.5)), tex('forno_tijolo', 'rock_wall_08', 0.12, (0.80, 0.50, 0.38)), chanfro=0.2)
    caixa('forno_boca', (3, 0.3, 2.2), PADARIA + V((9, 6.7, 3.2)), mat('forno_brasa', '#ff7a2a', 0.6, emissao=3.0), chanfro=0.05)
    _kit('WoodenTable_01', PADARIA + V((2, -2, 0)), 0.0, 1.0)
    _kit('wicker_basket_01', PADARIA + V((-8, 6, 3.0)), 0.0, 1.0)
    OBJ['prato_pad'] = forma('prato_pad', 'cilindro', PADARIA + V((2, -2.4, 2.62)), louca, vertices=32, radius=0.75, depth=0.08)
    OBJ['pao_mao'] = forma('pao_mao', 'esfera', PADARIA + V((0, 0, -50)), mat('pao_casca0', '#c47a32', 0.75), (1.2, 0.7, 0.6), radius=0.62, segments=20, ring_count=10)
    luz('pad_forno', 'AREA', PADARIA + V((9, 6.0, 3.4)), PADARIA + V((0, -2, 2)), 3, {'noite_i': (260, (1.0, 0.5, 0.2)), 'dentro': (200, (1.0, 0.5, 0.2))}, sombra=False)
    luz('pad_teto', 'AREA', PADARIA + V((0, 0, 12.4)), PADARIA, 9, {'noite_i': (1500, (1.0, 0.72, 0.45)), 'dentro': (1400, (1.0, 0.90, 0.74))})
    luz('pad_janela', 'AREA', PADARIA + V((0, -10, 8)), PADARIA + V((0, 4, 2)), 10, {'dentro': (900, (1.0, 0.92, 0.80))}, sombra=False)


# ---------------------------------------------------------------- o ganso

def ganso(nome='ganso'):
    """Ganso branco bravo, no estilo dos bonecos: corpo oval de penas, pescoço comprido em S, bico laranja aberto, asas que abrem, patas laranja."""
    br = mat('pena_ganso', '#f4f2ec', 0.8)
    la = mat('plast_bico', '#f08a1a', 0.4)
    raiz = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(raiz)
    corpo = forma(nome + '_corpo', 'esfera', (0, 0, 2.0), br, (1.0, 1.6, 0.85), radius=1.2, segments=32, ring_count=16)
    rabo = forma(nome + '_rabo', 'cone', (0, 2.0, 2.4), br, giro=(-1.2, 0, 0), vertices=24, radius1=0.6, radius2=0.1, depth=1.0)
    pesc = []
    for k in range(6):
        u = k / 5
        pesc.append(forma(nome + f'_pesc{k}', 'esfera', (0, -1.3 - 0.35 * u, 2.6 + 1.6 * u), br, radius=0.42 - 0.06 * u, segments=20, ring_count=10))
    cab = forma(nome + '_cab', 'esfera', (0, -1.9, 4.45), br, (0.9, 1.15, 0.9), radius=0.5, segments=24, ring_count=12)
    bico_c = forma(nome + '_bico', 'cone', (0, -2.6, 4.45), la, giro=(PI / 2, 0, 0), vertices=16, radius1=0.24, radius2=0.08, depth=0.8)
    bico_b = forma(nome + '_bico_b', 'cone', (0, -2.55, 4.25), la, giro=(PI / 2 + 0.35, 0, 0), vertices=16, radius1=0.18, radius2=0.06, depth=0.7)
    olhos = [forma(nome + '_olho', 'esfera', (s * 0.36, -2.05, 4.6), mat('olho_ganso', '#0b0b0d', 0.2), radius=0.09) for s in (-1, 1)]
    asas = []
    for s in (-1, 1):
        a = forma(nome + f'_asa{s}', 'esfera', (s * 1.05, 0.2, 2.25), mat('pena_asa', '#e6e3da', 0.8), (0.25, 1.3, 0.6), radius=1.0, segments=24, ring_count=12)
        asas.append(a)
    patas = []
    for s in (-1, 1):
        patas.append(forma(nome + '_perna', 'cilindro', (s * 0.45, 0, 0.6), la, vertices=10, radius=0.1, depth=1.2))
        patas.append(forma(nome + '_pe', 'cone', (s * 0.45, -0.35, 0.05), la, (1.0, 1.4, 0.2), vertices=3, radius1=0.45, radius2=0.1, depth=0.2))
    for o in [corpo, rabo, cab, bico_c, bico_b, *pesc, *olhos, *asas, *patas]:
        o.parent = raiz
    OBJ['ganso'] = dict(raiz=raiz, asas=asas, bico_b=bico_b)
    return raiz


def dia_vila(cena):
    """A vila de dia (o gramado do ganso) é o mesmo lugar da mina; o ganso entra aqui."""
    mina(cena)
    ganso()
