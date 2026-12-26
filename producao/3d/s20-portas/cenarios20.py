"""Os cenários do S20 "Escolha uma porta" (25/12/2026 [usuário: "aprovado, pode seguir com os cenários"]).

- sala3: a sala das três portas, com o relógio no teto (um círculo que esvazia, sem números).
- salao: o salão sem fim de portas coloridas, chão de xadrez, a porta gigante de três fechaduras e o mesmo relógio; atrás de três portas, a neve,
  a piscina de bolinhas e o quarto escuro do monstro (que só vira a cabeça).
- escola: o corredor do S04 (aprovado) com bancos, o sinal na parede, o banheiro e a porta vermelha que dá no salão.
- navio: o convés do cruzeiro em cima do mar, com amurada, cabine, boias, a vara de pesca grande, o peixão e a porta azul em pé no convés.
Nada da referência (palhaço, festa, pizza, monstro de quatro patas); nenhum texto ou número.
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's18-corda'), os.path.join(AQUI, '..', 's11-rolo'), os.path.join(AQUI, '..', 's04-armario')]
import lugares as Lg  # noqa: E402
import motor as M  # noqa: E402
import mundo_grande as MG  # noqa: E402
import peixao as PX  # noqa: E402
import vila18 as V18  # noqa: E402
from motor import caixa, copia, forma, luz, mat, prende, texturas  # noqa: E402

V = Vector
QPS = 30
OBJ = {}
texturas.REGRAS = (('portac_', texturas._metal_pintado), ('parede20', texturas._pintada), ('azulejo', texturas._plastico), ('banco_', lambda m: texturas._madeira(m, 2, 0.8)),
                   *texturas.REGRAS)
M.CEUS.update({
    'sala': ((0.85, 0.80, 0.95), (0.70, 0.66, 0.90), 0.45, 0.0),
    'salao': ((0.93, 0.88, 1.0), (0.80, 0.78, 1.0), 0.9, 0.0035),         # a névoa clara faz o salão sumir ao longe
    'mar': ((0.70, 0.88, 1.0), (0.18, 0.48, 1.0), 1.5, 0.0),
})
CORES = ['#e8413c', '#f39a1e', '#f6cf2a', '#3cb4e6', '#2a62c8', '#8a4fd8', '#ef6fae', '#2ec4a6', '#ffffff', '#c25a2a']


SF = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'kromo3d-cache', 'sketchfab')
MODELOS = {'navio': 'bb782326932e4c179e34f3d6c8e36b86', 'vara': '86c77e3d23d341cd90245c21402f68b9', 'sinal': '3057e6d0e14d47308c5681da0cf233b8',
           'privada': '132a8ee2af3a40d39d270fbed3d3666c', 'celular': '4ff99cf17b164e7b9790638c5d2ef4ce',
           'capitao': '5e53229f144c4768ab453dc61cc16543', 'cadeado': '745c1c723d26498e9681cc0d7d065b3c', 'pinheiros': '6c588ea426904f0b91a9f1f3081014bf',
           'pinheiro': '363fe3444a5c42dbac9c8fe62a682002'}       # créditos em CREDITOS.md (CC BY)


def modelo(chave, alt, pos, giro=(0, 0, 0), eixo='z', nome=None):
    """Modelo pronto do Sketchfab [usuário, 25/12/2026: "os outros dessa lista o modelo pronto"]: base no chão em pos, escalado para a altura
    (ou comprimento, eixo='x') pedida. Devolve o vazio que segura tudo."""
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(SF, MODELOS[chave], 'scene.gltf'))
    novos = [o for o in bpy.data.objects if o not in antes]
    raiz = bpy.data.objects.new(nome or 'm_' + chave, None)
    bpy.context.scene.collection.objects.link(raiz)
    for o in novos:
        o['vestido'] = True
        for sl in getattr(o, 'material_slots', []):
            if sl.material:
                sl.material['vestido'] = True
        if not o.parent:
            o.parent = raiz
    raiz.rotation_euler = giro
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ V(c) for o in novos if o.type == 'MESH' for c in o.bound_box]
    mn = V([min(p[i] for p in pts) for i in range(3)])
    mx = V([max(p[i] for p in pts) for i in range(3)])
    tam = mx - mn
    k = alt / (max(tam.x, tam.y) if eixo == 'x' else tam.z)
    raiz.scale = (k, k, k)
    raiz.location = V(pos) - V(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z)) * k
    raiz['malhas'] = [o.name for o in novos if o.type == 'MESH']
    return raiz


def pinta(raiz, nome_mat, cor, metal=0.5, rug=0.3):
    """Troca a cor de um material do modelo (tira a textura de cor)."""
    for n in raiz['malhas']:
        for sl in bpy.data.objects[n].material_slots:
            m = sl.material
            if m and m.name.startswith(nome_mat):
                b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
                for l in list(b.inputs['Base Color'].links):
                    m.node_tree.links.remove(l)
                h = cor.lstrip('#')
                b.inputs['Base Color'].default_value = (*[(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)], 1)
                b.inputs['Metallic'].default_value, b.inputs['Roughness'].default_value = metal, rug


def ponta_de(raiz):
    """O ponto mais alto do modelo (a ponta da vara)."""
    bpy.context.view_layer.update()
    best = None
    for n in raiz['malhas']:
        o = bpy.data.objects[n]
        for v in o.data.vertices:
            p = o.matrix_world @ v.co
            if best is None or p.z > best.z:
                best = p
    return best


def f_de(t):
    return round(t * QPS) + 1


def _xadrez(nome, c1, c2, lado=2.0):
    """Xadrez em metros (coordenadas do mundo), com verniz: serve para chão de qualquer tamanho."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc, ch, ns, bp = (nt.nodes.new(t) for t in ('ShaderNodeTexCoord', 'ShaderNodeTexChecker', 'ShaderNodeTexNoise', 'ShaderNodeBump'))
    ch.inputs['Scale'].default_value = 1.0 / lado
    for k, c in (('Color1', c1), ('Color2', c2)):
        h = c.lstrip('#')
        ch.inputs[k].default_value = (*[(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)], 1)
    nt.links.new(tc.outputs['Object'], ch.inputs['Vector'])
    nt.links.new(ch.outputs['Color'], b.inputs['Base Color'])
    ns.inputs['Scale'].default_value = 3.0
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    bp.inputs['Strength'].default_value = 0.05
    nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.18
    b.inputs['Coat Weight'].default_value = 0.3
    m['vestido'] = True
    return m


def chao_plano(nome, tam, centro, m):
    bpy.ops.mesh.primitive_plane_add(size=1, location=centro)
    o = bpy.context.object
    o.name, o.scale = nome, (tam[0], tam[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    return o


# ---------------------------------------------------------------- a porta (molduras, almofadas, maçaneta, dobradiça)

def porta(nome, pos, giro, cor, larg=3.4, alt=6.6, lado=1, batente='#f6f2ea'):
    """Porta de verdade numa parede: batente, folha com 4 almofadas em relevo, maçaneta de metal. pos = centro da base, giro = para onde ela olha
    (0 = a frente para -Y). Devolve o eixo da dobradiça (gire em z para abrir: + lado * ângulo)."""
    c, s = math.cos(giro), math.sin(giro)

    def w(x, y, z):                                                          # do espaço da porta para o mundo
        return V((pos[0] + x * c - y * s, pos[1] + x * s + y * c, pos[2] + z))
    bm = mat('portac_batente' + batente, batente, 0.5)
    for x, tx, tz, z in ((-larg / 2 - 0.22, 0.44, alt + 0.4, (alt + 0.4) / 2), (larg / 2 + 0.22, 0.44, alt + 0.4, (alt + 0.4) / 2), (0, larg + 0.88, 0.44, alt + 0.22)):
        caixa(nome + '_batente', (tx, 0.55, tz), w(x, 0, z), bm, giro=(0, 0, giro), chanfro=0.05)
    eixo = bpy.data.objects.new(nome + '_eixo', None)
    bpy.context.scene.collection.objects.link(eixo)
    eixo.location = w(-lado * larg / 2, -0.05, 0)
    eixo.rotation_euler = (0, 0, giro)
    pm = mat('portac_' + cor, cor, 0.45)
    escuro = mat('portac_e' + cor, '#' + ''.join(f'{int(int(cor[i:i + 2], 16) * 0.78):02x}' for i in (1, 3, 5)), 0.5)
    folha = caixa(nome + '_folha', (larg, 0.22, alt), w(0, -0.05, alt / 2), pm, giro=(0, 0, giro), chanfro=0.05)
    pecas = [folha]
    for zx, zz in ((-0.72, 0.30), (0.72, 0.30), (-0.72, 0.73), (0.72, 0.73)):
        for sy in (-1, 1):
            pecas.append(caixa(nome + '_almofada', (larg * 0.33, 0.06, alt * (0.30 if zz < 0.5 else 0.36)), w(zx * larg * 0.3, -0.05 + sy * 0.13, alt * zz), escuro, giro=(0, 0, giro), chanfro=0.04))
    metal = mat('metal_macaneta', '#d9b45a', 0.25, metal=1.0)
    for sy in (-1, 1):
        pecas.append(forma(nome + '_macaneta', 'esfera', w(lado * larg * 0.38, -0.05 + sy * 0.24, alt * 0.47), metal, radius=0.17, segments=16, ring_count=8))
        pecas.append(forma(nome + '_espelho', 'cilindro', w(lado * larg * 0.38, -0.05 + sy * 0.12, alt * 0.47), metal, giro=(math.pi / 2, 0, giro), radius=0.13, depth=0.04, vertices=16))
    for p in pecas:
        prende(p, eixo)
    return eixo


def abre(eixo, pts, lado=1):
    """pts = [(t, fração aberta 0..1)], chaves de quadro na rotação da dobradiça (90 graus = 1)."""
    g0 = eixo.rotation_euler.z if '_g0' not in eixo else eixo['_g0']
    eixo['_g0'] = g0
    for t, q in pts:
        eixo.rotation_euler.z = g0 + lado * q * math.radians(100)
        eixo.keyframe_insert('rotation_euler', index=2, frame=f_de(t))


# ---------------------------------------------------------------- o relógio do teto: um círculo que esvazia

def relogio(nome, centro, raio, pontos, n=60):
    """Aro de metal, fundo escuro e n fatias que brilham; a fatia i some quando o que sobra fica abaixo de i/n. pontos = [(t, fração)] (decrescente)."""
    aro = forma(nome + '_aro', 'anel', centro, mat('metal_relogio', '#c9ced6', 0.22, metal=1.0), major_radius=raio + 0.25, minor_radius=0.22, major_segments=64, minor_segments=12)
    fundo = forma(nome + '_fundo', 'cilindro', V(centro) + V((0, 0, 0.12)), mat('plast_relogio_fundo', '#15131c', 0.5), radius=raio + 0.1, depth=0.12, vertices=64)
    cor = mat('luz_relogio', '#ffd23a', 0.3, emissao=3.0)
    fat = []
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.92) / n
        vs = [(0, 0, 0)] + [(raio * math.sin(a0 + (a1 - a0) * k / 3), raio * math.cos(a0 + (a1 - a0) * k / 3), 0) for k in range(4)]
        me = bpy.data.meshes.new(f'{nome}_f{i}')
        me.from_pydata(vs, [], [(0, 1, 2, 3, 4)])
        o = bpy.data.objects.new(f'{nome}_f{i}', me)
        bpy.context.scene.collection.objects.link(o)
        o.location = V(centro) + V((0, 0, 0.0))
        o.data.materials.append(cor)
        fat.append(o)
    for i, o in enumerate(fat):                                              # some do fim para o começo, como um ponteiro que leva a luz
        lim = i / n
        vis = True
        o.hide_render = False
        o.keyframe_insert('hide_render', frame=1)
        for (t0, q0), (t1, q1) in zip(pontos, pontos[1:]):
            if q0 > lim >= q1:
                tc = t0 + (t1 - t0) * (q0 - lim) / (q0 - q1)
                o.hide_render = True
                o.keyframe_insert('hide_render', frame=f_de(tc))
                vis = False
                break
        if vis and pontos[0][1] <= lim:
            o.hide_render = True
            o.keyframe_insert('hide_render', frame=1)
    for o in (aro, fundo):
        o.rotation_euler = (math.pi, 0, 0)                                    # virado para baixo: quem olha do chão vê o mostrador
    for o in fat:
        o.rotation_euler = (math.pi, 0, 0)
    return fat


def parede_com_vaos(nome, eixo, fixo, de, ate, vaos, alt, m, esp=0.4, larg=3.4, alt_vao=6.6):
    """Parede de `de` a `ate` (ao longo de x se eixo='x', senão y), na posição `fixo` do outro eixo, com vãos de porta centrados em `vaos`."""
    cortes = [de] + [c for v in sorted(vaos) for c in (v - larg / 2, v + larg / 2)] + [ate]
    for a, b in zip(cortes[0::2], cortes[1::2]):
        if b - a > 0.01:
            c, t = (a + b) / 2, b - a
            caixa(nome, (t, esp, alt) if eixo == 'x' else (esp, t, alt), (c, fixo, alt / 2) if eixo == 'x' else (fixo, c, alt / 2), m, chanfro=0)
    for v in vaos:
        caixa(nome + '_verga', (larg, esp, alt - alt_vao) if eixo == 'x' else (esp, larg, alt - alt_vao),
              (v, fixo, (alt + alt_vao) / 2) if eixo == 'x' else (fixo, v, (alt + alt_vao) / 2), m, chanfro=0)


# ---------------------------------------------------------------- o relógio de bomba (cronômetro digital) [usuário, 26/12/2026]

SEGS = {'a': (0, 2, 1), 'b': (0.5, 1.5, 0), 'c': (0.5, 0.5, 0), 'd': (0, 0, 1), 'e': (-0.5, 0.5, 0), 'f': (-0.5, 1.5, 0), 'g': (0, 1, 1)}   # (x, z, deitado)
DIGITOS = {0: 'abcdef', 1: 'bc', 2: 'abdeg', 3: 'abcdg', 4: 'bcfg', 5: 'acdfg', 6: 'acdefg', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg'}


def bomba(nome, pos, giro=0.0, esc=1.0, pendurada=None):
    """Cronômetro digital no estilo de bomba, mas SEM a bomba [usuário, 26/12/2026: "Não é para por a bomba. é so o relogio"]: caixa de metal com
    parafusos e o visor preto com 4 dígitos vermelhos de 7 segmentos e os dois pontos. Olha para -Y (gire com giro). pendurada = altura do teto: correntes até lá. Devolve os segmentos {(dígito, seg): obj}."""
    raiz = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(raiz)
    caixa_m, preto = mat('metal_bomba', '#3a3d44', 0.35, metal=0.7), mat('plast_visor', '#060607', 0.15)
    pecas = [caixa(nome + '_caixa', (7.4, 1.4, 3.4), (0, 0.2, 0), caixa_m, chanfro=0.18), caixa(nome + '_visor', (6.4, 0.2, 2.5), (0, -0.55, 0.05), preto, chanfro=0.06)]
    for x in (-3.4, 3.4):
        for z in (-1.4, 1.4):
            pecas.append(forma(nome + '_parafuso', 'cilindro', (x, -0.52, z), mat('metal_parafuso', '#c9ced6', 0.25, metal=1.0), giro=(math.pi / 2, 0, 0), radius=0.14, depth=0.1, vertices=12))
    aceso, apagado = mat('luz_bomba', '#ff1a12', 0.3, emissao=9.0), mat('plast_seg_off', '#2a0605', 0.4)
    segs = {}
    for d, x0 in enumerate((-2.25, -0.85, 0.85, 2.25)):
        for s, (x, z, deit) in SEGS.items():
            tam = (0.78, 0.08, 0.16) if deit else (0.16, 0.08, 0.78)
            p = (x0 + x * 0.95, -0.68, -0.95 + z * 0.95)
            pecas.append(caixa(nome + '_off', tam, (p[0], p[1] + 0.02, p[2]), apagado, chanfro=0.03))
            segs[(d, s)] = caixa(nome + f'_seg{d}{s}', tam, p, aceso, chanfro=0.03)
            pecas.append(segs[(d, s)])
    for z in (-0.35, 0.45):                                                  # os dois pontos
        pecas.append(caixa(nome + '_pontos', (0.18, 0.08, 0.18), (0, -0.68, z), aceso, chanfro=0.03))
    if pendurada is not None:
        for x in (-2.8, 2.8):
            pecas.append(forma(nome + '_corrente', 'cilindro', (x, 0.2, (pendurada - pos[2]) / esc / 2 + 0.85), mat('metal_corrente2', '#9aa0aa', 0.3, metal=1.0),
                               radius=0.06, depth=(pendurada - pos[2]) / esc - 1.7, vertices=8))
    for p in pecas:
        p.parent = raiz
    raiz.location, raiz.rotation_euler, raiz.scale = pos, (0, 0, giro), (esc, esc, esc)
    return segs


def conta(segs, pontos, f_fim=3940, centesimos_ate=None):
    """O cronômetro mostra MM:SS do valor (em segundos) que cai pelos pontos [(t, valor)], arredondado para cima. Grava só as trocas.
    centesimos_ate = t: até ali mostra SS:cc (segundos e centésimos correndo) [usuário, 26/12/2026: "eu quero o cronômetro mais rápido com aquela
    parte dos centésimos"]; depois volta a MM:SS (o fim do vídeo, já aprovado, fica igual)."""
    def valor(t):
        if t <= pontos[0][0]:
            return pontos[0][1]
        for (t0, a), (t1, b) in zip(pontos, pontos[1:]):
            if t0 <= t <= t1:
                return a + (b - a) * (t - t0) / (t1 - t0)
        return pontos[-1][1]
    ant = {}
    for f in range(1, f_fim + 1):
        t = (f - 1) / QPS
        if centesimos_ate is not None and t < centesimos_ate:
            c = max(0, math.ceil(valor(t) * 100 - 1e-6))
            s, cc = divmod(int(c), 100)
            ds = (s // 10 % 10, s % 10, cc // 10, cc % 10)
        else:
            v = max(0, math.ceil(valor(t) - 1e-6))
            m, s = divmod(int(v), 60)
            ds = (m // 10 % 10, m % 10, s // 10, s % 10)
        for (d, sg), o in segs.items():
            ligado = sg in DIGITOS[ds[d]]
            if ant.get((d, sg)) != ligado:
                o.hide_render = not ligado
                o.keyframe_insert('hide_render', frame=f)
                ant[(d, sg)] = ligado


# ---------------------------------------------------------------- 1. a sala das três portas

F_OLHO = 54                                                           # o olho existe até o quadro 54 (1,77 s): depois do chicote ninguém mais vê
OLHO_ENCARA = 1.05                                                    # quando ele para de olhar em volta e encara a câmera
PORTA_B_BATE = [(0.0, 0.95), (1.38, 0.95), (1.50, -0.02), (1.56, 0.03), (1.63, 0.0)]   # aberta, e bate de repente (com o tranco de volta)
SALA3 = dict(portas=[(-5.2, '#f6cf2a'), (0.0, '#8a4fd8'), (5.2, '#2a62c8')])       # escola, a do Kromo, o cruzeiro


def _nuvem(nome, c, esc=1.0, semente=1):
    r = random.Random(semente)
    m = mat('nuvem_sonho', '#ffffff', 0.9)
    for k in range(9):
        forma(nome, 'esfera', (c[0] + r.uniform(-3, 3) * esc, c[1] + r.uniform(-1.5, 1.5) * esc, c[2] + r.uniform(-0.6, 1.4) * esc), m,
              (1.0, 1.0, 0.8), radius=r.uniform(1.6, 2.6) * esc, segments=24, ring_count=12)


def _ceu(nome, pos, tam, de, ate):
    """Painel de céu em degradê (de embaixo para cima), que brilha sozinho."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc, sp, cr = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeSeparateXYZ'), nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'], sp.inputs[0])
    nt.links.new(sp.outputs['Z'], cr.inputs['Fac'])
    for el, h in zip(cr.color_ramp.elements, (de, ate)):
        h = h.lstrip('#')
        el.color = (*[(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)], 1)
    nt.links.new(cr.outputs['Color'], b.inputs['Emission Color'])
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Emission Strength'].default_value = 1.6
    m['vestido'] = True
    caixa(nome, tam, pos, m, chanfro=0)


def _terreno(nome, x0, x1, y0, y1, passo, altura, mat_de):
    """Chão de verdade (malha com relevo, não bloco liso): altura(x, y) dá o z; mat_de(x, y) = índice do material da face (lista mats)."""
    import bmesh
    nx, ny = max(2, int(abs(x1 - x0) / passo)), max(2, int(abs(y1 - y0) / passo))
    bm = bmesh.new()
    vs = [[bm.verts.new((x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, 0)) for j in range(ny + 1)] for i in range(nx + 1)]
    for col in vs:
        for v in col:
            v.co.z = altura(v.co.x, v.co.y)
    mats = []
    for i in range(nx):
        for j in range(ny):
            f = bm.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
            c = f.calc_center_median()
            f.material_index = mat_de(c.x, c.y)
            f.smooth = True
    me = bpy.data.meshes.new(nome)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    o['vestido'] = True
    return o


_ARV = {}


def kit_arvore(nome, variante, lod='LOD1'):
    """Uma árvore só (variante a, b ou c) de um modelo do Poly Haven, na versão leve (LOD1: ~0,2 a 0,8 milhão de triângulos em vez de 4 a 7),
    centrada na origem, como coleção para cópias leves."""
    chave = (nome, variante, lod)
    if chave in _ARV:
        return _ARV[chave]
    import glob
    bl = glob.glob(os.path.join(MG.PHM, nome, '*.blend'))[0]
    alvo = f'{nome}_{variante}_{lod}'
    with bpy.data.libraries.load(bl, link=False) as (a, b):
        b.objects = [n for n in a.objects if n == alvo]
    o = b.objects[0]
    o.location = (0, 0, 0)
    o['vestido'] = True
    for m in o.data.materials:
        if m:
            m['vestido'] = True
    col = bpy.data.collections.new('arv_' + alvo)
    col.objects.link(o)
    _ARV[chave] = col
    return col


def _fiapos_grama():
    """Os fiapos soltos do grass_bermuda_01 (Poly Haven, CC0): folhas médias, brotos, deitadas e secas, cada um centrado na origem."""
    if 'fiapos' in _ARV:
        return _ARV['fiapos']
    import glob
    bl = glob.glob(os.path.join(MG.PHM, 'grass_bermuda_01', '*.blend'))[0]
    with bpy.data.libraries.load(bl, link=False) as (a, b):
        b.objects = [n for n in a.objects if '_geometry_' in n and not n.endswith('_nodes')]
    col = bpy.data.collections.new('fiapos_grama')
    for o in b.objects:
        o.location = (0, 0, 0)
        o['vestido'] = True
        for m in o.data.materials:
            if m:
                m['vestido'] = True
        col.objects.link(o)
        if 'medium' in o.name:                                             # as folhas médias contam mais (grama cheia, poucas secas)
            for k in range(3):
                c = o.copy()
                col.objects.link(c)
    _ARV['fiapos'] = col
    return col


def _grama(chao, dens, densidade, semente, esc=(0.8, 1.5)):
    """Milhares de fiapos de grama de verdade em cima do chão (nós de geometria: espalha pontos nas faces e põe um fiapo em cada um).
    dens(x, y) de 0 a 1 diz onde nasce (vai num atributo dos vértices)."""
    me = chao.data
    at = me.attributes.new('dens_grama', 'FLOAT', 'POINT')
    mw = chao.matrix_world
    for i, v in enumerate(me.vertices):
        w = mw @ v.co
        at.data[i].value = dens(w.x, w.y)
    ng = bpy.data.node_groups.new('grama_espalha', 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N = ng.nodes
    gi, go = N.new('NodeGroupInput'), N.new('NodeGroupOutput')
    dist = N.new('GeometryNodeDistributePointsOnFaces')
    attr = N.new('GeometryNodeInputNamedAttribute')
    attr.data_type = 'FLOAT'
    attr.inputs['Name'].default_value = 'dens_grama'
    mul = N.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    mul.inputs[1].default_value = densidade
    ci = N.new('GeometryNodeCollectionInfo')
    ci.inputs['Collection'].default_value = _fiapos_grama()
    ci.inputs['Separate Children'].default_value = True
    ci.inputs['Reset Children'].default_value = True
    iop = N.new('GeometryNodeInstanceOnPoints')
    iop.inputs['Pick Instance'].default_value = True
    def aleat(tipo, a, b, k):
        rv = N.new('FunctionNodeRandomValue')
        rv.data_type = tipo
        ent = lambda n: [x for x in rv.inputs if x.name == n and x.enabled][0]
        ent('Min').default_value, ent('Max').default_value = a, b
        ent('Seed').default_value = semente + k
        return [x for x in rv.outputs if x.enabled][0]
    ri = aleat('INT', 0, 99, 1)
    rr = aleat('FLOAT_VECTOR', (-0.12, -0.12, 0.0), (0.12, 0.12, 6.283), 2)
    rs = aleat('FLOAT', esc[0] * MG.M2U, esc[1] * MG.M2U, 3)
    dist.inputs['Seed'].default_value = semente
    junta = N.new('GeometryNodeJoinGeometry')
    L = ng.links.new
    L(gi.outputs[0], dist.inputs['Mesh'])
    L(attr.outputs[0], mul.inputs[0])
    L(mul.outputs[0], dist.inputs['Density'])
    L(dist.outputs['Points'], iop.inputs['Points'])
    L(ci.outputs[0], iop.inputs['Instance'])
    L(ri, iop.inputs['Instance Index'])
    L(rr, iop.inputs['Rotation'])
    L(rs, iop.inputs['Scale'])
    L(gi.outputs[0], junta.inputs[0])
    L(iop.outputs[0], junta.inputs[0])
    L(junta.outputs[0], go.inputs[0])
    md = chao.modifiers.new('grama', 'NODES')
    md.node_group = ng
    return md


def kit_pecas(nome):
    """Cada peça (LOD0 ou sem LOD) de um modelo do Poly Haven vira uma planta/pedra separada, centrada na origem e com a base no chão
    (no arquivo elas ficam enfileiradas longe da origem, e a cópia leve sairia deslocada)."""
    if ('pecas', nome) in _ARV:
        return _ARV[('pecas', nome)]
    import glob
    bl = glob.glob(os.path.join(MG.PHM, nome, '*.blend'))[0]
    with bpy.data.libraries.load(bl, link=False) as (a, b):
        b.objects = a.objects
    cols = []
    for o in b.objects:
        if not o or o.type != 'MESH' or o.parent or ('_LOD' in o.name and '_LOD0' not in o.name):
            continue
        mw = o.matrix_world.copy()
        cs = [mw @ V(c) for c in o.bound_box]
        cx, cy, zmin = sum(c.x for c in cs) / 8, sum(c.y for c in cs) / 8, min(c.z for c in cs)
        o.location = (o.location.x - cx, o.location.y - cy, o.location.z - zmin)
        o['vestido'] = True
        for m in o.data.materials:
            if m:
                m['vestido'] = True
        col = bpy.data.collections.new('peca_' + o.name)
        col.objects.link(o)
        cols.append(col)
    _ARV[('pecas', nome)] = cols
    return cols


def _espalha(nomes, n, area, altura, esc, semente, evita=None, nome='planta'):
    """n cópias leves de modelos prontos do Poly Haven espalhadas na área (x0, x1, y0, y1), em cima do relevo; mais densas perto da porta."""
    r = random.Random(semente)
    ks = [c for k in nomes for c in kit_pecas(k)]
    x0, x1, y0, y1 = area
    feitos = 0
    while feitos < n:
        u = r.random() ** 1.6                                 # mais perto da porta (x0), onde a câmera vê de perto
        x, y = x0 + (x1 - x0) * u, r.uniform(y0, y1)
        if evita and evita(x, y):
            continue
        MG.poe(r.choice(ks), (x, y, altura(x, y) - 0.02), r.uniform(0, 6.3), r.uniform(*esc), nome=nome)
        feitos += 1


def _gramado(nome, cor):
    """Gramado curto e uniforme: verde com fiapos finos (ruído bem miúdo) e relevo baixo; nada de tufos soltos."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc, ns, cr, bp = (nt.nodes.new(t) for t in ('ShaderNodeTexCoord', 'ShaderNodeTexNoise', 'ShaderNodeValToRGB', 'ShaderNodeBump'))
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 60.0, 4.0
    nt.links.new(ns.outputs['Fac'], cr.inputs['Fac'])
    h = cor.lstrip('#')
    base = [(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)]
    cr.color_ramp.elements[0].color = (*[v * 0.7 for v in base], 1)
    cr.color_ramp.elements[1].color = (*[min(1.0, v * 1.15) for v in base], 1)
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp.inputs['Strength'].default_value = 0.35
    nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.85
    b.inputs['Sheen Weight'].default_value = 0.4
    m['vestido'] = True
    return m


def _tinta(nome, cor):
    """Tinta passada a pincel: fosca, com falhas e marcas de pincel (a cor da porta aparece um pouco nas falhas)."""
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    h = cor.lstrip('#')
    b.inputs['Base Color'].default_value = (*[(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)], 1)
    b.inputs['Roughness'].default_value = 0.92
    tc, mp, ns, cr = (nt.nodes.new(t) for t in ('ShaderNodeTexCoord', 'ShaderNodeMapping', 'ShaderNodeTexNoise', 'ShaderNodeValToRGB'))
    mp.inputs['Scale'].default_value = (2.0, 9.0, 2.0)                    # riscos compridos, como pinceladas
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], ns.inputs['Vector'])
    ns.inputs['Scale'].default_value, ns.inputs['Detail'].default_value = 3.0, 6.0
    nt.links.new(ns.outputs['Fac'], cr.inputs['Fac'])
    cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = 0.30, 0.42
    nt.links.new(cr.outputs['Color'], b.inputs['Alpha'])
    bp = nt.nodes.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = 0.25
    nt.links.new(ns.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    if hasattr(m, 'surface_render_method'):
        m.surface_render_method = 'DITHERED'
    m['vestido'] = True
    return m


def sala3(cena):
    """A sala das três portas no estilo "sonho estranho" das referências do usuário (26/12/2026, `referencias/sala-sonho-*.jpg`): parede rosa,
    a parede da esquerda que vira céu com nuvens e morros, grama entrando no chão, escada rosa que não leva a nada, batente solto com pôr do sol,
    luminária de globo; o cronômetro de bomba em cima das portas; A, B e C nas portas."""
    rosa, rosa2 = mat('parede20_rosa', '#f2b6c4', 0.85), mat('parede20_rosa2', '#e79aae', 0.85)
    chao_plano('chao', (22, 22), (0, 0, 0), _xadrez('xadrez_sala', '#fbe3ea', '#e7a6b8', 2.2))
    caixa('teto', (22, 22, 0.3), (0, 0, 11.2), mat('parede20_teto', '#b9b3cf', 0.9), chanfro=0)
    parede_com_vaos('par_f', 'x', 8.2, -11, 11, [x for x, _ in SALA3['portas']], 11.4, rosa)
    caixa('par_t', (22, 0.4, 11.4), (0, -11, 5.6), rosa, chanfro=0)
    caixa('par_d', (0.4, 22, 11.4), (10, 0, 5.6), rosa, chanfro=0)
    for y, t in ((6.9, 2.6), (-9.9, 2.4)):                                   # a esquerda: só as quinas e a verga; o resto vira paisagem
        caixa('par_e', (0.4, t, 11.4), (-10, y, 5.6), rosa, chanfro=0)
    caixa('par_e_verga', (0.4, 22, 1.6), (-10, 0, 10.6), rosa, chanfro=0)
    caixa('rodape_f', (22, 0.15, 0.5), (0, 7.98, 0.25), rosa2, chanfro=0.02)
    caixa('rodape_d', (0.15, 22, 0.5), (9.78, 0, 0.25), rosa2, chanfro=0.02)
    grama = _gramado('grama_sonho', '#6fcf4a')                              # grama rasteira e aparada [usuário, 26/12/2026: "uma graminha rasteira e organizada"]
    chao_plano('grama_fora', (140, 160), (-80, 0, -0.02), grama)
    chao_plano('grama_dentro', (4.0, 16.6), (-8.0, -1.4, 0.012), grama)        # uma faixa reta junto da parede aberta
    caixa('grama_borda', (0.12, 16.6, 0.06), (-6.0, -1.4, 0.03), mat('portac_borda', '#f6f0e6', 0.6), chanfro=0.02)
    morro = mat('grama_morro', '#d8c43a', 0.9)
    for k, (x, y, rx, rz) in enumerate(((-45, 10, 24, 14), (-60, -14, 30, 20), (-38, -30, 18, 9))):
        forma('morro', 'esfera', (x, y, -2), morro, (rx, rx * 0.9, rz), radius=1.0, segments=48, ring_count=24)
    _ceu('ceu_sonho', (-95, 0, 25), (0.5, 200, 60), '#ffd2df', '#6ea2ec')
    for k, (x, y, z, e) in enumerate(((-30, 4, 16, 1.4), (-48, -12, 22, 2.0), (-24, -8, 12, 0.9), (-55, 18, 26, 2.2))):
        _nuvem('nuvem', (x, y, z), e, k)
    forma('lua_sonho', 'esfera', (-80, -20, 38), mat('lua_menta', '#bfe8d8', 0.6, emissao=1.2), radius=4.0, segments=32, ring_count=16)
    sol = luz('sol_sonho', 'SUN', (-40, -40, 40), (0, 0, 0), 0.05, {'sala': (3.0, (1.0, 0.92, 0.85))})
    sol.rotation_euler = V((0.8, 0.3, -0.7)).to_track_quat('-Z', 'Y').to_euler()
    # a parede da direita: escada rosa que sobe e acaba na parede; o batente solto com o pôr do sol
    for k in range(6):
        caixa('degrau', (1.6, 2.4, 0.7), (9.0, -6.5 + 1.0 * k, 0.35 + 0.7 * k), mat('portac_degrau', '#f29bb5', 0.6), chanfro=0.05)
    caixa('vao_sonho', (0.2, 3.2, 6.4), (9.85, 2.4, 3.2), mat('vao_por_do_sol', '#ff9a5a', 0.5, emissao=3.0), chanfro=0)
    for dy, tz, z in ((-1.8, 6.8, 3.4), (1.8, 6.8, 3.4)):
        caixa('batente_solto', (0.6, 0.35, tz), (9.6, 2.4 + dy, z), mat('portac_batente_s', '#f6f0e6', 0.5), chanfro=0.05)
    caixa('batente_solto', (0.6, 3.95, 0.35), (9.6, 2.4, 6.85), mat('portac_batente_s', '#f6f0e6', 0.5), chanfro=0.05)
    # a luminária de globo, o espelho que flutua e o vaso
    forma('globo', 'esfera', (2.0, -3.0, 8.9), mat('luz_globo', '#fff6ea', 0.3, emissao=4.0), radius=0.9, segments=32, ring_count=16)
    forma('fio_globo', 'cilindro', (2.0, -3.0, 10.1), mat('plast_fio_g', '#202020', 0.5), radius=0.03, depth=2.2, vertices=6)
    luz('globo_l', 'POINT', (2.0, -3.0, 8.6), (0, 0, 0), 0.5, {'sala': (900, (1.0, 0.92, 0.82))})
    forma('espelho_aro', 'anel', (6.0, 4.0, 6.6), mat('metal_dourado', '#c9a04a', 0.25, metal=1.0), (0.8, 1.0, 1.2), giro=(math.pi / 2, 0, 0.5), major_radius=0.6, minor_radius=0.08)
    forma('espelho', 'cilindro', (6.0, 4.0, 6.6), mat('metal_espelho2', '#dfe8ee', 0.05, metal=1.0), (0.8, 1.0, 1.2), giro=(math.pi / 2, 0, 0.5), radius=0.55, depth=0.04, vertices=32)
    # as portas com A, B e C nelas, e o cronômetro em cima
    OBJ['sala_portas'] = []
    fonte = os.path.join(M.RAIZ, 'ferramentas', 'fontes', 'Montserrat-Black.ttf')
    for k, ((x, cor), letra) in enumerate(zip(SALA3['portas'], 'ABC')):     # [usuário, 26/12/2026: "coloca A, B e C"]
        e = porta(f'p3_{k}', (x, 8.0, 0), math.pi, cor, lado=-1)
        OBJ['sala_portas'].append(e)
        cu = bpy.data.curves.new(f'letra_{letra}', 'FONT')
        cu.body, cu.align_x, cu.size, cu.extrude, cu.bevel_depth = letra, 'CENTER', 4.76, 0.0, 0.0     # 2,8 x 1,7 [usuário, 26/12/2026: "Faça as letras 70% maiores"]; pintada
        if os.path.exists(fonte):
            cu.font = bpy.data.fonts.load(fonte, check_existing=True)
        o = bpy.data.objects.new(f'letra_{letra}', cu)
        bpy.context.scene.collection.objects.link(o)
        o.location, o.rotation_euler = (x, 7.83, 1.9), (math.pi / 2, 0, 0)
        o.data.materials.append(_tinta('tinta_letra', '#fdf8ef'))
        prende(o, e)
    OBJ['bomba_sala'] = bomba('bomba_sala', (0, 7.55, 9.1), 0.0, 0.62)
    conta(OBJ['bomba_sala'], [(0.0, 10), (3.0, 10), (19.9, 0), (119.95, 0), (119.96, 1)], centesimos_ate=60.0)   # 10:00 parado até aparecer (P02), depois corre com centésimos até 00:00 quando o Kromo cai
    caixa('vao_escola', (4.0, 0.2, 7.0), (-5.2, 9.6, 3.5), mat('vao_escola', '#9fb6d8', 0.6, emissao=1.2), chanfro=0)
    vk = caixa('vao_kromo', (4.0, 0.2, 7.0), (0.0, 9.6, 3.5), mat('vao_kromo', '#fbe9ff', 0.6, emissao=2.4), chanfro=0)
    # a abertura nova [usuário, 26/12/2026: "Eu quero que a câmera comece dentro da porta B (que é a do meio) e vá saindo. Quando sair a ponto de ver
    # a porta, a porta vai fechar de repente [...] Dentro da porta eu quero um olho gigante assustador se mexendo"]: o olho e o túnel de carne só
    # existem nos primeiros quadros; depois a porta B volta a dar na luz rosa de sempre.
    import olho_porta as OP
    tudo = []
    PORTA_B = os.environ.get('S20_PORTA_B', 'gigante')                       # o gigante homem do S15 [usuário, 26/12/2026: "Coloque aquele gigante do vídeo da mulher da música. O gigante homem. Mesma expressão que ele está lá e o braço fechado a porta"]
    if PORTA_B == 'velho':
        # o gigante velho [usuário, 26/12/2026: "Free old man head"; "Principalmente o olho dele vidrado e mexendo. Não rápido. Só um espasmos e
        # movimento leves"]
        OP.paredes('olho_parede', 8.45, 40.0, 10.0, 10.0, tudo, mat('olho_breu', '#07060a', 0.8))     # largo e alto: o rosto não atravessa nada
        for o in [o for o in tudo if o.name.startswith('olho_parede') and o.location.z < 0.1]:   # sem chão perto da porta: o braço sobe do escuro
            o.scale.y, o.location.y = (40.0 - 11.5), (11.5 + 40.0) / 2
        tudo.append(caixa('olho_breu_fundo', (10.0, 0.3, 10.0), (0.0, 40.0, 5.0), mat('olho_breu', '#07060a', 0.8), chanfro=0))
        vh = OP.velho('d56a7cdda5e9452b847a8139d939b4d3', (0.3, 14.0, 3.5), 7.8)   # mais para o fundo (lugar para o braço) e maior na mesma medida     # um pouco maior [usuário, 26/12/2026: "Um pouco maior o rosto dele"]
        OP.velho_anima(vh, 1, F_OLHO, QPS)
        tudo += vh['tudo']
    elif PORTA_B.startswith('modelo:'):
        OP.paredes('olho_parede', 8.25, 40.0, 3.5, 6.7, tudo, mat('olho_breu', '#07060a', 0.8))
        tudo.append(caixa('olho_breu_fundo', (6.0, 0.3, 8.0), (0.0, 40.0, 3.5), mat('olho_breu', '#07060a', 0.8), chanfro=0))
        raiz, malhas = OP.gigante_modelo(os.environ['S20_PORTA_B'].split(':')[1], (0.0, 12.6, 3.6), float(os.environ.get('S20_CABECA', '4.6')),
                                         float(os.environ.get('S20_FRAC', '0.13')))
        OP.treme_tudo(raiz, 1, F_OLHO, QPS)
        tudo += malhas
    elif PORTA_B == 'gigante':      # o gigante do S15 (vale), com a mesma expressão de lá e os espasmos
        OP.paredes('olho_parede', 8.25, 40.0, 3.5, 6.7, tudo, mat('olho_breu', '#07060a', 0.8))     # atrás dele, só escuro (nada do mar nem do peixão)
        tudo.append(caixa('olho_breu_fundo', (6.0, 0.3, 8.0), (0.0, 40.0, 3.5), mat('olho_breu', '#07060a', 0.8), chanfro=0))
        # a outra opção [usuário, 26/12/2026: "Mande um teste também de um gigante que apareça o rosto no estilo vale da estranheza. Mesma posição que a
        # gente usa, sorriso, rosto inclinado e espasmos. Só trocar o personagem"]: o gigante do S15 (vale), com o rosto enchendo o vão da porta
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's15-criatura'))
        import vale
        raiz, om, k = vale.gigante(34.0, 30.0)
        raiz.location += V((0.0, 0.0, 0.0)) + (V((0.0, 13.6, 3.7)) - om)
        bpy.context.view_layer.update()
        arm = next(o for o in raiz.children_recursive if o.type == 'ARMATURE')
        vale.espasmos(arm, 1, F_OLHO + 5)
        tudo += [o for o in raiz.children_recursive if o.type in ('MESH', 'CURVE')]
        OBJ['gigante_b'] = raiz
    else:
        OBJ['olho_b'] = ob = OP.olho('olho_b', (0.0, 11.5, 3.4), 3.4)      # a pele fica colada na porta (y 8,6): sem caixa atrás
        OP.anima(ob, 1, F_OLHO, QPS, olha_camera=OLHO_ENCARA)
        tudo += ob['tudo']
    OP.so_entre(tudo, 1, F_OLHO)
    OP.so_entre([vk], F_OLHO + 1, 99999)
    OP.so_entre([luz('olho_l', 'AREA', (0.3, 7.6, 5.2), (0.0, 11.4, 3.4), 2.0, {'sala': (220, (1.0, 0.9, 0.8))}, sombra=False, nevoa=0.0),
                 luz('olho_rim', 'POINT', (-1.2, 8.6, 6.2), (0, 0, 0), 0.4, {'sala': (160, (0.75, 0.85, 1.0))}, sombra=False, nevoa=0.0)], 1, F_OLHO)
    abre(OBJ['sala_portas'][1], PORTA_B_BATE, -1)
    if os.environ.get('S20_PORTA_B', 'gigante') in ('velho', 'gigante'):    # a mão dele fecha a porta [usuário, 26/12/2026: "eu quero que ele feche a porta com a mão dele"]
        import mao_velho as MV
        OBJ['mao_velho'] = mv = MV.criar()
        MV.anima(mv, OBJ['sala_portas'][1], 1, F_OLHO, QPS)
        OP.so_entre(mv['tudo'], 32, 47)                                   # depois que a porta fecha, a mão (atrás dela) some
    # atrás da porta C (o cruzeiro): o mar aberto e, no fim, o olho do peixão
    # mar aberto de verdade atrás da parede das portas (sem corredor): o mar até o horizonte e o céu inteiro
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 160, -1.4))
    mo = bpy.context.object
    mo.name, mo.scale = 'mar_sala', (600, 300, 1)
    mo.data.materials.append(MG.mat_mar())
    _ceu('ceu_mar_sala', (0, 305, 40), (700, 1.0, 120), '#ffe6c8', '#5f9ae6')
    luz('sol_mar_sala', 'AREA', (5.2, 30, 30), (5.2, 12, 0), 30.0, {'sala': (9000, (1.0, 0.94, 0.85))})
    # o peixão mais alto, com a cabeça e a boca aberta fora da água [usuário, 26/12/2026: "deixe o tubarão mais alto. quase não da para entender que é ele"]
    OBJ['peixe_sala'] = ps = PX.peixao('peixe_sala', (5.2, 19.0, PEIXE_SALA_Z), esc=1.3, giro=-math.pi / 2)
    ps['raiz'].rotation_euler.y = -PEIXE_SALA_EMPINA                        # o focinho (+X do peixão) para cima
    ps['boca'].rotation_euler.y = math.radians(38)
    import olho_porta as OP2                                                # na abertura o quarto escuro do velho é largo: o peixão some nesses quadros
    OP2.so_entre([o for o in ps['raiz'].children_recursive if o.type == 'MESH'], F_OLHO + 1, 99999)
    luz('sol_porta3', 'AREA', (5.2, 9.2, 3.5), (5.2, 0, 1), 3.5, {'sala': (900, (1.0, 0.86, 0.55))})
    luz('bomba_l', 'AREA', (0, 3.5, 9.5), (0, 7.5, 9.5), 3.0, {'sala': (300, (1.0, 0.5, 0.45))}, sombra=False)
    luz('rebate_sala', 'AREA', (0, 0, 0.3), (0, 0, 9), 12.0, {'sala': (500, (1.0, 0.90, 0.95))}, sombra=False, nevoa=0.0)


PEIXE_SALA_Z, PEIXE_SALA_EMPINA = 2.6, 0.35


# ---------------------------------------------------------------- 2. o salão das portas

LARG, COMP, PASSO = 13.0, 150.0, 5.6       # meia largura, comprimento, distância entre portas
GRAMA_DENS = 60.0                           # fiapos de grama por unidade quadrada, perto da porta
NEVE, BOLAS, MONSTRO, VERMELHA, AZUL, AZUL_FIM = (-1, 3), (-1, 4), (1, 4), (1, 12), (-1, 13), (-1, 21)     # (lado, índice) das portas que importam
SAIDA_Y = 142.0


def y_porta(i):
    return 8.0 + i * PASSO


def em_porta(lado, i, recuo=2.4):
    """O ponto no chão do salão em frente à porta (lado, i), a `recuo` dela."""
    return V((lado * (LARG - recuo), y_porta(i), 0))


def _bolas(centro, tam, n=520, semente=4):
    r = random.Random(semente)
    base = {}
    for k, c in enumerate(('#e8413c', '#f6cf2a', '#3cb4e6', '#2ec4a6', '#ef6fae', '#f39a1e')):
        base[k] = forma(f'bola_b{k}', 'esfera', (centro[0], centro[1], -50), mat(f'plast_bola{k}', c, 0.25), radius=0.42, segments=20, ring_count=10)
    for i in range(n):
        x = centro[0] + r.uniform(-tam[0] / 2, tam[0] / 2)
        y = centro[1] + r.uniform(-tam[1] / 2, tam[1] / 2)
        copia(base[i % 6], (x, y, 0.3 + 0.62 * (i % 4) + r.uniform(0, 0.2)))


def salao(cena, monstro=True):
    pw = mat('parede20_salao', '#f3e9ff', 0.85)
    chao_plano('chao', (2 * LARG + 2, COMP + 30), (0, COMP / 2, 0), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6))
    caixa('teto', (2 * LARG + 2, COMP + 30, 0.3), (0, COMP / 2, 12.5), mat('parede20_teto2', '#efe4fb', 0.9), chanfro=0)
    n_portas = int((SAIDA_Y - 12) / PASSO)
    fundo_escuro = mat('parede20_armario', '#1c1726', 0.9)
    salas = {NEVE, BOLAS, MONSTRO, AZUL_FIM}
    for s in (-1, 1):                                                        # as paredes com o vão de cada porta, e um fundo escuro atrás das portas comuns
        parede_com_vaos('par_l', 'y', s * (LARG + 0.2), -2, COMP + 15, [y_porta(i) for i in range(n_portas)], 12.6, pw)
        for i in range(n_portas):
            if (s, i) in salas:
                continue
            fm = mat('vao_sol_azul', '#cfeaff', 0.5, emissao=4.0) if (s, i) == AZUL else fundo_escuro
            caixa('vao_fundo', (0.3, 3.8, 7.0), (s * (LARG + 1.4), y_porta(i), 3.5), fm, chanfro=0)
        caixa('rodape', (0.15, COMP + 30, 0.5), (s * (LARG - 0.02), COMP / 2, 0.25), mat('portac_rodape2', '#6b5a8a', 0.5), chanfro=0.02)
    caixa('par_atras', (2 * LARG + 2, 0.4, 12.6), (0, -2, 6.3), pw, chanfro=0)
    OBJ['portas'] = {}
    k = 0
    for i in range(n_portas):
        for s in (-1, 1):
            cor = CORES[(k * 3 + i) % len(CORES)]
            if (s, i) in (VERMELHA,):
                cor = '#d8202c'
            if (s, i) in (AZUL, AZUL_FIM):
                cor = '#2a62c8'
            OBJ['portas'][(s, i)] = porta(f'ps_{s}_{i}', (s * LARG, y_porta(i), 0), -s * math.pi / 2, cor, lado=1)
            k += 1
    # a saída: porta gigante dupla com as três fechaduras
    parede_com_vaos('par_fundo', 'x', SAIDA_Y + 1.0, -(LARG + 1), LARG + 1, [0.0], 12.6, pw, esp=0.6, larg=10.8, alt_vao=11.0)
    madeira = V18._mat_tex('saida_madeira', 'rough_pine_door', 0.3, (0.55, 0.36, 0.22))
    ferro = mat('metal_ferro', '#2c2c33', 0.35, metal=1.0)
    OBJ['saida'] = []
    for s in (-1, 1):
        e = bpy.data.objects.new(f'saida_eixo{s}', None)
        bpy.context.scene.collection.objects.link(e)
        e.location = (s * 5.4, SAIDA_Y, 0)
        caixa(f'saida_folha{s}', (5.3, 0.6, 11.0), (s * 2.7, SAIDA_Y, 5.5), madeira, chanfro=0.08)
        pecas = [bpy.data.objects[f'saida_folha{s}']]
        for z in (1.5, 5.5, 9.5):
            pecas.append(caixa(f'saida_cinta{s}', (5.3, 0.75, 0.45), (s * 2.7, SAIDA_Y - 0.05, z), ferro, chanfro=0.05))
            for x in (0.8, 2.7, 4.6):
                pecas.append(forma(f'saida_rebite{s}', 'esfera', (s * x, SAIDA_Y - 0.45, z), ferro, radius=0.13, segments=12, ring_count=6))
        for p in pecas:
            prende(p, e)
        OBJ['saida'].append(e)
    caixa('saida_arco', (12.2, 0.9, 0.9), (0, SAIDA_Y, 11.4), ferro, chanfro=0.1)
    for s in (-1, 1):
        caixa('saida_pilar', (0.9, 0.9, 11.8), (s * 5.85, SAIDA_Y, 5.9), ferro, chanfro=0.1)
    # a tranca: barra de ferro atravessando as duas folhas, com três argolas; os cadeados ficam pendurados nelas [usuário, 26/12/2026]
    ferro2 = V18._mat_tex('ferro_tranca', 'rough_pine_door', 0.6, (0.16, 0.16, 0.18))
    OBJ['tranca'] = tr = caixa('tranca_barra', (8.6, 0.35, 0.55), (0, SAIDA_Y - 0.55, 6.6), ferro2, chanfro=0.08)
    pecas_tr = []
    for x in (-4.5, 4.5):                                                   # os suportes presos nas folhas
        pecas_tr.append(caixa('tranca_suporte', (0.6, 0.45, 1.1), (x, SAIDA_Y - 0.48, 6.6), ferro, chanfro=0.06))
    for x in (-3.4, -1.2, 1.2, 3.4):
        pecas_tr.append(forma('tranca_rebite', 'esfera', (x, SAIDA_Y - 0.74, 6.6), ferro, radius=0.1, segments=12, ring_count=6))
    for k, x in enumerate((-2.0, 0.0, 2.0)):                                # as argolas onde passa a alça do cadeado
        pecas_tr.append(forma(f'tranca_argola{k}', 'anel', (x, SAIDA_Y - 0.78, 6.35), ferro, giro=(0, math.pi / 2, 0), major_radius=0.32, minor_radius=0.07, major_segments=24, minor_segments=8))
    for p in pecas_tr:
        prende(p, tr)
    OBJ['cadeados'] = []                                                    # cadeados prontos [usuário, 26/12/2026: "Eu já falei para pegar modelo pronto"]
    for k, x in enumerate((-2.0, 0.0, 2.0)):
        r = modelo('cadeado', 1.5, (x, SAIDA_Y - 0.8, 5.05), (0, 0, 0), nome=f'cadeado{k}')
        for n in r['malhas']:                                               # latão liso: tira a textura (tinha uma marca escrita) e o relevo dela
            for sl in bpy.data.objects[n].material_slots:
                m = sl.material
                if m and not m.get('sem_marca'):
                    b = next(x_ for x_ in m.node_tree.nodes if x_.type == 'BSDF_PRINCIPLED')
                    for k_ in ('Base Color', 'Normal', 'Roughness', 'Metallic'):
                        for l_ in list(b.inputs[k_].links):
                            m.node_tree.links.remove(l_)
                    b.inputs['Base Color'].default_value = (0.62, 0.42, 0.12, 1)
                    b.inputs['Metallic'].default_value, b.inputs['Roughness'].default_value = 1.0, 0.28
                    m['sem_marca'] = True
        prende(r, tr)
        alca = next((bpy.data.objects[n] for n in r['malhas'] if n.startswith('Shakle')), None)
        chave_ = next((bpy.data.objects[n] for n in r['malhas'] if n.startswith('Key')), None)
        if chave_:
            chave_.hide_render = True
            chave_.keyframe_insert('hide_render', frame=1)
        OBJ['cadeados'].append((r, alca, chave_))
    # atrás da saída: a sala rosa do começo [usuário, 26/12/2026: "Atrás da porta final que passam os três, eles tem que voltar para a sala pequena do começo"]
    rosa = mat('parede20_rosa', '#f2b6c4', 0.85)
    chao_plano('rosa_chao', (16, 16), (0, SAIDA_Y + 9.0, 0.01), _xadrez('xadrez_sala', '#fbe3ea', '#e7a6b8', 2.2))
    for x in (-8, 8):
        caixa('rosa_par', (0.4, 16, 11.4), (x, SAIDA_Y + 9.0, 5.7), rosa, chanfro=0)
    caixa('rosa_teto', (16, 16, 0.3), (0, SAIDA_Y + 9.0, 11.4), mat('parede20_teto', '#b9b3cf', 0.9), chanfro=0)
    caixa('rosa_fundo', (16, 0.4, 11.4), (0, SAIDA_Y + 17.0, 5.7), rosa, chanfro=0)
    for x, cor in SALA3['portas']:
        porta(f'rosa_p{x}', (x, SAIDA_Y + 16.8, 0), math.pi, cor, lado=-1)
    luz('rosa_l', 'AREA', (0, SAIDA_Y + 9.0, 11.0), (0, SAIDA_Y + 9.0, 0), 8.0, {'salao': (2400, (1.0, 0.92, 0.95))})
    OBJ['bomba_salao'] = bomba('bomba_salao', (0, SAIDA_Y - 1.0, 11.35), 0.0, 0.5)      # na porta de saída [usuário, 26/12/2026]; de 60:00 até sobrar 1 segundo
    conta(OBJ['bomba_salao'], [(0.0, 3600), (28.9, 3600), (118.9, 1), (131.5, 1)])
    for k, y in enumerate(range(4, int(COMP), 12)):
        caixa(f'lustre{k}', (4.0, 1.4, 0.15), (0, y, 12.3), mat('painel_salao', '#fff8ea', 0.5, emissao=5.0), chanfro=0.03)
        luz(f'lustre_l{k}', 'AREA', (0, y, 12.0), (0, y, 0), 6.0, {'salao': (2200, (1.0, 0.94, 0.86))})
    luz('rebate_salao', 'AREA', (0, 30, 0.3), (0, 30, 9), 24.0, {'salao': (2000, (1.0, 0.94, 1.0))}, sombra=False, nevoa=0.0)
    luz('saida_l', 'AREA', (0, SAIDA_Y - 14.0, 10), (0, SAIDA_Y, 5), 10.0, {'salao': (5000, (1.0, 0.93, 0.80))})
    # atrás das portas: a neve, a piscina de bolinhas e o quarto escuro
    xs = -(LARG + 6.5)
    # a neve e o campo da privada [usuário, 26/12/2026: "o campo que vai ficar a privada tem que ser realista. grama com detalhes parecendo o mais real
    # possível. use modelos prontos. a neve também"]. Cada um passa da porta por um vão curto e abre para um lado (a neve para -Y, o campo para +Y),
    # por trás das portas vizinhas (que só têm um fundo fino): parece um lugar aberto, com paredes pintadas de céu bem longe.
    from mathutils import noise as NZ
    X0, XV, XF, LADO = -(LARG + 0.3), -(LARG + 1.8), -(LARG + 55), 13.0
    yn, yc = y_porta(NEVE[1]), y_porta(BOLAS[1])
    for nome, y, s, (de, ate) in (('neve', yn, -1, ('#eef6ff', '#8fb6e6')), ('campo', yc, 1, ('#ffe7c8', '#7fb3ee'))):
        fora, dentro = y + s * LADO, y - s * 2.8                              # a parede de fora (longe) e a de dentro (a divisa entre os dois)
        meio, larg = (fora + dentro) / 2, abs(fora - dentro)
        _ceu(f'ceu_dentro_{nome}', ((X0 + XF) / 2, dentro, 12), (abs(XF - X0), 0.3, 26), de, ate)
        _ceu(f'ceu_fora_{nome}', ((XV + XF) / 2, fora, 12), (abs(XF - XV), 0.3, 26), de, ate)
        _ceu(f'ceu_vao_{nome}', ((X0 + XV) / 2, y + s * 2.8, 12), (abs(XV - X0), 0.3, 26), de, ate)
        _ceu(f'ceu_fundo_{nome}', (XF, meio, 12), (0.3, larg, 26), de, ate)
        caixa(f'teto_fora_{nome}', (abs(XF - X0), larg, 0.3), ((X0 + XF) / 2, meio, 25), mat('vao_ceu_alto', ate, 0.5, emissao=1.5), chanfro=0)

    def area(y, s):                                                        # retângulo (x0, x1, y0, y1) de cada lugar, já aberto
        a, b = sorted((y - s * 2.8, y + s * LADO))
        return X0, XF, a, b

    def dentro_vao(x, yy, y):                                             # no vãozinho junto da porta, só a largura da porta
        return x > XV and abs(yy - y) > 2.6

    # a neve: chão de neve de verdade (snow_02 numa malha com montes), pinheiros prontos do Poly Haven (versão leve), pedras, flocos caindo
    def h_neve(x, yy):
        d = X0 - x
        sobe = min(1.0, max(0.0, (d - 1.5) / 6.0))
        borda = max(0.0, abs(yy - (yn - LADO / 2 + 1.4)) - 4.5) * 0.25        # a neve sobe nas bordas, como um vale
        return sobe * (0.55 + 0.55 * NZ.noise(V((x * 0.16, yy * 0.30, 3.0))) + 0.25 * NZ.noise(V((x * 0.6, yy * 0.6, 7.0))) + borda) + max(0.0, d - 38) * 0.22
    neve = V18._mat_tex('neve_real', 'snow_02', 0.09, (1.0, 1.0, 1.0))
    # neve branca [usuário, 26/12/2026: "deixe a neve branca"]: a cor da textura vai quase toda para branco; o relevo (normal) continua
    nb = neve.node_tree
    bs = nb.nodes['Principled BSDF']
    mx = [n for n in nb.nodes if n.bl_idname == 'ShaderNodeMix'][0]
    mx.blend_type, mx.inputs['Factor'].default_value = 'MIX', 0.85
    mx.inputs[7].default_value = (0.97, 0.98, 1.0, 1)
    bs.inputs['Subsurface Weight'].default_value = 0.25
    bs.inputs['Roughness'].default_value = 0.55
    for l in list(nb.links):
        if l.to_socket == bs.inputs['Roughness']:
            nb.links.remove(l)
    x0, x1, y0, y1 = area(yn, -1)
    _terreno('neve_chao', x0, x1, y0, y1, 0.35, h_neve, lambda x, yy: 0).data.materials.append(neve)
    r = random.Random(5)
    for i in range(14):                                                    # pinheiros nevados na borda de fora e no fundo; o meio fica aberto
        k, v = ('fir_tree_01', 'pine_tree_01')[i % 2], 'abc'[i % 3]
        x = -(LARG + 6 + 3.4 * i + r.uniform(-1, 1))
        yy = yn - LADO + 2.5 + r.uniform(0, 3.5) if i % 3 else yn - LADO + 6.5 + r.uniform(0, 2.0)
        MG.poe(kit_arvore(k, v), (x, yy, h_neve(x, yy) - 0.4), r.uniform(0, 6.3), r.uniform(0.24, 0.34), nome=f'pinheiro{i}')
    for i, dx in enumerate((5.5, 9.5, 14, 21, 26, 33)):
        x, yy = -(LARG + dx), yn - r.uniform(0.0, 9.0)
        MG.poe(kit_pecas('rock_09')[0], (x, yy, h_neve(x, yy) - 0.05), r.uniform(0, 6.3), r.uniform(4.0, 9.0), nome=f'pedra_neve{i}')
    OBJ['flocos'] = []
    for i in range(110):
        o = forma('floco', 'esfera', (-(LARG + r.uniform(1, 30)), yn + r.uniform(-LADO + 0.5, 2.6), r.uniform(0, 12)), mat('neve_floco', '#ffffff', 0.4, emissao=0.6), radius=r.uniform(0.05, 0.11), segments=8, ring_count=4)
        z0, v = o.location.z, r.uniform(1.0, 2.0)
        for t in (30.0, 33.0):
            o.location.z = (z0 - v * (t - 30.0)) % 12
            o.keyframe_insert('location', index=2, frame=f_de(t))
    luz('neve_l', 'SUN', (0, 0, 0), (0, 0, 0), 0.1, {'salao': (0.0, (1, 1, 1))})
    luz('neve_l2', 'AREA', (-(LARG + 14), yn - 4, 18), (-(LARG + 14), yn - 4, 0), 26.0, {'salao': (8000, (0.85, 0.92, 1.0))})
    # o campo: grama de verdade (leafy_grass) com milhares de fiapos de grama baixinha (grass_bermuda, Poly Haven), dentes-de-leão, flores, pedrinhas
    # e o morrinho com terra em cima onde está a privada
    MX, MY = -(LARG + 11.0), yc

    def h_campo(x, yy):
        d = X0 - x
        sobe = min(1.0, max(0.0, (d - 1.5) / 6.0))
        morro = 1.7 * math.exp(-((x - MX) ** 2 + (yy - MY) ** 2) / (2 * 1.9 ** 2))
        longe = 1.2 * (1 + NZ.noise(V((x * 0.05, yy * 0.08, 5.0)))) * min(1.0, max(0.0, (d - 26) / 20))      # colinas suaves ao fundo
        return sobe * (0.25 + 0.3 * NZ.noise(V((x * 0.10, yy * 0.18, 11.0)))) + morro + longe

    def na_terra(x, yy):
        return (x - MX) ** 2 + (yy - MY) ** 2 < 1.55 ** 2
    grama = V18._mat_tex('campo_real', 'leafy_grass', 0.10, (0.75, 1.15, 0.55))
    terra = V18._mat_tex('terra_morro', 'dirt_aerial_03', 0.35, (0.85, 0.7, 0.55))
    x0, x1, y0, y1 = area(yc, 1)
    ch = _terreno('campo_chao', x0, x1, y0, y1, 0.3, h_campo, lambda x, yy: 1 if na_terra(x, yy) else 0)
    ch.data.materials.append(grama)
    ch.data.materials.append(terra)

    def dens(x, yy):                                                       # onde nasce grama: muita perto, menos longe; nada na terra do morrinho
        if na_terra(x, yy) or dentro_vao(x, yy, yc):
            return 0.0
        return max(0.25, 1.0 - (X0 - x) / 40.0)
    _grama(ch, dens, GRAMA_DENS, 31)
    modelo('privada', 2.6, (MX, MY, h_campo(MX, MY) - 0.05), (0, 0, math.pi / 2), nome='privada_campo')
    fl = (X0 - 1.5, -(LARG + 32), yc - 2.6, yc + LADO - 1.0)
    _espalha(['dandelion_01', 'flower_ursinia'], 45, fl, h_campo, (0.9, 1.3), 22, lambda x, yy: dens(x, yy) == 0, 'flor_campo')
    _espalha(['rock_09'], 10, fl, h_campo, (3.0, 6.0), 23, lambda x, yy: dens(x, yy) == 0, 'pedrinha')
    luz('campo_l', 'AREA', (-(LARG + 12), yc + 4, 18), (-(LARG + 12), yc + 4, 0), 26.0, {'salao': (12000, (1.0, 0.97, 0.88))})
    for yy in (yn + 2.8, yc + 2.8, yn - 2.8):
        caixa('divisa', (0.6, 0.3, 12.6), (-(LARG + 0.7), yy, 6.3), pw, chanfro=0)
    xm = LARG + 6.5
    y = y_porta(MONSTRO[1])
    chao_plano('escuro_chao', (12, 5.2), (xm, y, 0.02), V18._mat_tex('escuro_tabua', 'old_wood_floor', 0.4, (0.25, 0.22, 0.2)))
    for yy in (y - 2.8, y + 2.8):
        caixa('escuro_par', (12.6, 0.3, 12.6), (xm, yy, 6.3), mat('parede20_escura', '#1a1720', 0.9), chanfro=0)
    caixa('escuro_fundo', (0.3, 5.6, 12.6), (xm + 6, y, 6.3), mat('parede20_escura', '#1a1720', 0.9), chanfro=0)
    if monstro:
        import monstro_porta as MP
        import goblin_rig as GR
        objs, arm = GR.monta()
        GR.pose_parado(arm)
        arm.location, arm.rotation_euler, arm.scale = (xm + 2.5, y, 0), (0, 0, -math.pi / 2), (2.6, 2.6, 2.6)   # de costas para a porta
        OBJ['monstro'] = arm
        for o in objs:
            o['vestido'] = True
        MP.cabeca_vira(arm, 0, 1)
    luz('escuro_l', 'SPOT', (LARG + 0.5, y, 7.5), (xm + 2.5, y, 3), 40, {'salao': (900, (1.0, 0.80, 0.6))})
    # atrás da última porta azul: o mar de dia e o olho do peixão espiando (o gancho)
    y = y_porta(AZUL_FIM[1])
    for yy in (y - 2.8, y + 2.8):
        caixa('mar_par', (12.6, 0.3, 12.6), (xs, yy, 6.3), pw, chanfro=0)
    chao_plano('mar_porta', (40, 30), (xs - 12, y, -1.0), MG.mat_mar())
    caixa('mar_ceu', (0.2, 30, 30), (xs - 30, y, 10), mat('vao_mar2', '#bfe6ff', 0.5, emissao=2.5), chanfro=0)
    luz('mar_porta_l', 'AREA', (xs - 2, y, 10), (xs - 8, y, 0), 8.0, {'salao': (2400, (1.0, 0.95, 0.85))})
    OBJ['peixe_fim'] = PX.peixao('peixe_fim', (xs - 5.5, y, -1.6), esc=1.0, giro=0.0)


# ---------------------------------------------------------------- 3. a escola

def sinal(nome, pos, giro=0.0):
    """O sinal da escola: o modelo pronto (School Electric Bell), com o gongo pintado de vermelho [usuário: "modelo pronto é melhor, mas queria vermelho"].
    Preso na parede: giro = para onde a frente olha."""
    r = modelo('sinal', 1.3, (0, 0, 0), (math.pi / 2, 0, giro), nome=nome)
    pinta(r, 'Gong', '#d8202c', 0.6, 0.25)
    bpy.context.view_layer.update()
    r.location += V(pos) - r.location + V((0, 0, -0.65))
    OBJ[nome] = r
    return r


def toca(nome, t0, t1):
    """O sinal tremendo enquanto toca (15 Hz)."""
    r = OBJ[nome]
    r0 = r.rotation_euler.copy()
    for f in range(f_de(t0), f_de(t1) + 1):
        r.rotation_euler = (r0.x, r0.y + (0.06 if f % 2 else -0.06), r0.z)
        r.keyframe_insert('rotation_euler', frame=f)
    r.rotation_euler = r0
    r.keyframe_insert('rotation_euler', frame=f_de(t0) - 1)
    r.keyframe_insert('rotation_euler', frame=f_de(t1) + 1)


def escola(cena):
    Lg.corredor(cena)
    for o in [Lg.OBJ['dobradica']] + list(Lg.OBJ['dobradica'].children_recursive):     # a porta aberta do armário do S04 sai
        o.hide_render = True
    sinal('sinal', (7.85, -6.0, 8.2), giro=math.pi / 2)
    for k, y in enumerate((-22, -12, 2, 14)):                                 # os bancos onde todo mundo senta quando o sinal toca
        caixa(f'banco_{k}', (1.4, 6.0, 0.3), (-6.4, y, 1.6), mat('banco_madeira', '#b07a46', 0.6), chanfro=0.06)
        for dy in (-2.5, 2.5):
            caixa(f'banco_pe{k}', (1.2, 0.3, 1.5), (-6.4, y + dy, 0.75), mat('metal_pe_banco', '#3b3f4a', 0.4, metal=0.8), chanfro=0.03)
    # a porta vermelha no fim do corredor, que dá no salão (cor de cada lado igual à do salão)
    OBJ['vermelha_escola'] = porta('pv', (0, -30.0, 0), 0.0, '#d8202c', lado=1)
    # a porta fica numa parede de verdade no fim do corredor; só o vão dá no salão [usuário, 26/12/2026]
    parede_com_vaos('pv_parede', 'x', -30.35, -8.2, 8.2, [0.0], 13.2, mat('parede20_escola', '#e9b94a', 0.8), esp=0.5)
    caixa('pv_salao', (5.0, 0.3, 8.0), (0, -33.5, 4.0), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6), chanfro=0)
    chao_plano('pv_chao', (6, 5), (0, -32.5, 0.01), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6))
    for k, (x, cor) in enumerate(((-2.2, '#f6cf2a'), (2.2, '#3cb4e6'))):
        caixa(f'pv_porta_fundo{k}', (1.8, 0.2, 6.0), (x, -33.3, 3.0), mat('portac_' + cor, cor, 0.45), chanfro=0.04)
    luz('pv_l', 'AREA', (0, -32.5, 7.5), (0, -32.5, 0), 4.0, {'dentro': (700, (1.0, 0.94, 0.86))})
    banheiro((60, 0, 0))


def banheiro(o):
    """O banheiro da escola, ao lado: azulejo, cabines e a privada onde o Léo se esconde."""
    ox, oy, _ = o
    az = mat('azulejo_b', '#dfeef2', 0.25)
    chao_plano('ban_chao', (16, 16), (ox, oy, 0.01), _xadrez('xadrez_ban', '#eef3f6', '#9fb6c4', 0.8))
    for x, y, tx, ty in ((ox, oy + 6, 16, 0.3), (ox - 6, oy, 0.3, 16), (ox + 6, oy, 0.3, 16), (ox, oy - 8, 16, 0.3)):
        caixa('ban_parede', (tx, ty, 11), (x, y, 5.5), az, chanfro=0)
    caixa('ban_teto', (16, 16, 0.3), (ox, oy, 11), mat('parede20_tetob', '#f2f2f0', 0.9), chanfro=0)
    for k, x in enumerate((-3.0, 1.0)):
        caixa(f'ban_divisa{k}', (0.15, 4.4, 6.0), (ox + x - 1.8, oy + 3.6, 3.6), mat('portac_cabine', '#5fa8d8', 0.4), chanfro=0.03)
    caixa('ban_divisa2', (0.15, 4.4, 6.0), (ox + 3.0, oy + 3.6, 3.6), mat('portac_cabine', '#5fa8d8', 0.4), chanfro=0.03)
    porc = mat('plast_porcelana', '#f6f6f2', 0.12)
    modelo('privada', 3.0, (ox + 1.0, oy + 4.4, 0), (0, 0, math.pi), nome='privada')
    caixa('ban_pia', (2.4, 1.4, 0.5), (ox - 5.1, oy - 3.0, 3.2), porc, chanfro=0.15)
    caixa('ban_espelho', (0.1, 2.6, 2.2), (ox - 5.8, oy - 3.0, 5.6), mat('metal_espelho', '#d8e4ea', 0.05, metal=1.0), chanfro=0.02)
    caixa('ban_lumi', (3, 1, 0.1), (ox, oy, 10.9), mat('painel_ban', '#f4fbff', 0.5, emissao=6.0), chanfro=0.02)
    luz('ban_l', 'AREA', (ox, oy, 10.6), (ox, oy, 0), 8.0, {'dentro': (2600, (0.92, 0.97, 1.0))})
    luz('ban_r', 'AREA', (ox, oy - 4, 0.3), (ox, oy - 4, 9), 10.0, {'dentro': (900, (0.95, 0.97, 1.0))}, sombra=False, nevoa=0.0)


BANHEIRO = V((60, 0, 0))

# ---------------------------------------------------------------- 4. o navio

def navio(cena):
    deck = V18._mat_tex('deck_madeira', 'old_wood_floor', 0.25, (0.85, 0.70, 0.52))
    chao_plano('convés', (30, 70), (0, 0, 0), deck)
    branco = mat('portac_casco', '#f4f6f8', 0.35)
    azul = mat('portac_faixa', '#1f3f8a', 0.4)
    for s in (-1, 1):                                                         # o casco: borda branca com faixa azul, descendo até a água
        caixa('casco', (0.8, 70, 14), (s * 15.4, 0, -6.5), branco, chanfro=0.1)
        caixa('casco_faixa', (0.85, 70, 1.0), (s * 15.4, 0, -2.2), azul, chanfro=0.05)
        for y in range(-33, 34, 3):                                           # a amurada: balaústres e dois corrimãos
            forma('balaustre', 'cilindro', (s * 14.7, y, 1.25), branco, radius=0.09, depth=2.5, vertices=10)
        for z in (1.2, 2.5):
            caixa('corrimao', (0.25, 70, 0.22), (s * 14.7, 0, z), mat('banco_corrimao', '#b07a46', 0.4), chanfro=0.06)
    # a cabine com escotilhas
    caixa('cabine', (8, 22, 7.5), (-9.5, 8, 3.75), branco, chanfro=0.2)
    caixa('cabine_teto', (9, 23, 0.5), (-9.5, 8, 7.75), azul, chanfro=0.15)
    for y in range(0, 17, 4):
        forma('escotilha', 'anel', (-5.45, y, 4.6), mat('metal_latao2', '#c9a04a', 0.25, metal=1.0), giro=(0, math.pi / 2, 0), major_radius=0.55, minor_radius=0.12, major_segments=24, minor_segments=8)
        forma('escotilha_vidro', 'cilindro', (-5.48, y, 4.6), mat('vidro_escotilha', '#6fb6e8', 0.05, emissao=0.3), giro=(0, math.pi / 2, 0), radius=0.5, depth=0.06, vertices=24)
    for k, (y, z) in enumerate(((-6, 3.2), (20, 3.2))):
        MG.poe(MG.kit('lifebuoy'), (-5.35, y + 4, z), math.pi / 2, 1.6, nome=f'boia{k}')
    for k, y in enumerate((-24, -20)):
        MG.poe(MG.kit('wooden_barrels_01'), (-11.0, y, 0), 0.3 * k, 1.3, nome=f'barril{k}')
    for k, y in enumerate((-12, -4)):                                       # espreguiçadeiras de lona listrada
        caixa(f'banco_espreg{k}', (2.4, 5.0, 0.25), (8.5, y, 1.1), mat('banco_madeira', '#b07a46', 0.6), giro=(0.18, 0, 0), chanfro=0.05)
        caixa(f'lona_espreg{k}', (2.2, 3.0, 0.12), (8.5, y + 1.6, 1.9), mat('lona_azul', '#3c8ad8', 0.8), giro=(0.9, 0, 0), chanfro=0.03)
    # o mar e o céu
    bpy.ops.mesh.primitive_plane_add(size=2400, location=(0, 0, -12))
    mar = bpy.context.object
    mar.name = 'mar'
    mar.data.materials.append(MG.mat_mar())
    sol = luz('sol_mar', 'SUN', (40, -60, 60), (0, 0, 0), 0.03, {'mar': (4.5, (1.0, 0.95, 0.85))})
    sol.rotation_euler = V((-0.4, 0.6, -0.7)).to_track_quat('-Z', 'Y').to_euler()
    # a vara de pesca (modelo pronto) presa na amurada, a ponta lá fora em cima do mar
    vara = modelo('vara', 16.0, (19.0, 0, 0.6), (0, 0, math.pi / 2), nome='vara')
    OBJ['ponta'] = ponta_de(vara)
    bpy.context.view_layer.update()
    OBJ['vara_base'] = min((bpy.data.objects[n].matrix_world @ v.co for n in vara['malhas'] for v in bpy.data.objects[n].data.vertices), key=lambda p: p.z)
    modelo('navio', 260.0, (-900, 400, -12), (0, 0, 0.5), 'x', nome='navio_longe')       # o cruzeiro inteiro, para o plano de longe
    linha = forma('linha', 'cilindro', tuple(OBJ['ponta']), mat('lona_linha', '#f2f2f2', 0.5), radius=0.03, depth=1.0, vertices=6)
    for v in linha.data.vertices:                                          # origem no alto: escalar em z desce a linha
        v.co.z -= 0.5
    linha.location = OBJ['ponta']
    OBJ['linha'] = linha
    # a sombra no mar e o peixão
    bpy.ops.mesh.primitive_circle_add(vertices=48, radius=1.0, fill_type='NGON', location=(30, 6, -11.9))
    sombra = bpy.context.object
    sombra.name, sombra.scale = 'sombra_peixe', (26, 9, 1)
    ms = bpy.data.materials.new('sombra_peixe')
    ms.use_nodes = True
    b = ms.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.0, 0.01, 0.015, 1)
    b.inputs['Alpha'].default_value = 0.0
    ms['vestido'] = True
    if hasattr(ms, 'surface_render_method'):
        ms.surface_render_method = 'BLENDED'
    sombra.data.materials.append(ms)
    OBJ['sombra'] = b.inputs['Alpha']
    P = PX.peixao('peixao', (30, 0, -60), esc=2.2, giro=math.pi)
    OBJ['peixe'] = P
    # o capitão: pirata zumbi de 3 m (modelo pronto) [usuário, 26/12/2026: "O capitão do barco tem que ser assustador. pelo menos uns 3 metros"; "pode ser esse pirata"]
    # trocado em 26/12/2026 [usuário: "Deixe ele com 2,5 metros e eu quero que troque. Coloque um capitão com cara de humano mas no estilo vale da
    # estranheza. O mesmo que fizemos com o gigante"]: o homem do gigante do S15, de suéter azul-marinho e quepe, que se mexe (capitao_vale.py)
    import capitao_vale as CV
    OBJ['capitao_v'] = CV.cria((-3.0, 16.0, 0), -0.5)
    # a porta azul em pé no convés (dá no salão)
    OBJ['azul_navio'] = porta('pa', (-2.0, -26.0, 0), 0.0, '#2a62c8', lado=1)
    caixa('pa_salao', (4.0, 0.3, 7.0), (-2.0, -26.9, 3.5), _xadrez('xadrez_salao', '#f7f3ea', '#2b2734', 2.6), chanfro=0)
    # o respingo (some até a hora do splash)
    OBJ['respingo'] = []
    r = random.Random(7)
    for i in range(40):
        a = r.uniform(0, 2 * math.pi)
        o = forma('respingo', 'esfera', (30 + 4 * math.cos(a), 0 + 4 * math.sin(a), -60), mat('agua_espuma', '#eef6fa', 0.2), radius=r.uniform(0.6, 1.4), segments=12, ring_count=6)
        OBJ['respingo'].append((o, a, r.uniform(6, 16), r.uniform(4, 10)))


def splash(t0, centro=(30, 0, -12)):
    """Respingos sobem e caem em volta do ponto (1,1 s)."""
    for o, a, alt, ab in OBJ['respingo']:
        for k in range(12):
            u = k / 11
            t = t0 + 1.1 * u
            o.location = (centro[0] + math.cos(a) * ab * u, centro[1] + math.sin(a) * ab * u, centro[2] + 4 * alt * u * (1 - u))
            o.keyframe_insert('location', frame=f_de(t))
        o.location = (centro[0], centro[1], -60)
        o.keyframe_insert('location', frame=f_de(t0) - 1)
        o.keyframe_insert('location', frame=f_de(t0 + 1.2) + 1)
