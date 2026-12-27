"""S23, "OS DOIS DO NILO": o vídeo inteiro (0 a 156,5 s) pelo motor dos bonecos de blocos (../s04-armario/motor.py), em Eevee como o S20.

História e voz: `roteiros/s23-os-dois-do-nilo/` (NUVEM, 26/12/2026). Ficha de planos (64): `roteiros/s23-os-dois-do-nilo/planos.md`.
Bonecos: `gente23.py`. Cenários: `cenarios23.py`. Lugares: mina (noite, madrugada, dia, a lembrança), neve (o inverno do Juca), dentro (casa e padaria).

Uso: blender -b --python historia23.py -- SAIDA --lugar mina [--planos P01,P02] [--tempos 3,12.5] [--res 1080x1920] [--amostras 24]
Quem é quem: 'nilo' é o de verdade (o segundo, que não conta e volta para o túnel); 'nilo2' é o falso (o primeiro, que diz "tropecei" e fica).
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's04-armario')]
import cenarios23 as C  # noqa: E402
import gente23 as G23  # noqa: E402
import motor as M  # noqa: E402
from motor import ator, forma, mat, plano, prende  # noqa: E402

V, PI = Vector, math.pi
NARR = os.path.join(M.RAIZ, 'roteiros', 's23-os-dois-do-nilo', 'narracao')
M.VOZ = os.path.join(NARR, 'narracao.mp3')
M.CEUS['noite_n'] = ((0.30, 0.32, 0.55), (0.08, 0.09, 0.22), 2.0, 0.0)
M.CEUS['manha'] = ((1.0, 0.62, 0.40), (0.22, 0.30, 0.62), 0.9, 0.0)
M.CEUS['noite'] = ((0.22, 0.24, 0.55), (0.04, 0.05, 0.16), 1.8, 0.0)
M.NOITE = M.NOITE + ('noite_n', 'noite_i')
B0 = C.MINA_Y                                    # a boca do túnel (y)


def g(t, **k):
    return (t, k)


def gf(u):
    """Giro do boneco para olhar na direção u (0 = olhando para -Y)."""
    u = V(u)
    return math.atan2(-u.x, u.y) + PI


def para(de, alvo):
    return gf(V(alvo) - V(de))


def anda(a, b, t0, t1, giro=None):
    a, b = V((a[0], a[1])), V((b[0], b[1]))
    gr = giro if giro is not None else gf(b - a)
    return [(t0 - 1, a.x, a.y, gr), (t0, a.x, a.y, gr), (t1, b.x, b.y, gr), (t1 + 1, b.x, b.y, gr)]


def em(p, giro):
    return (p[0], p[1], giro)


SENTA = dict(quadril_d=1.45, quadril_e=1.45)
CHAO = -1.7                                       # sentado no chão: o corpo desce até o quadril encostar (escala 1)
LANT = dict(ombro_e=0.45, abre_e=0.08)
LANT_S = dict(ombro_e=1.25, abre_e=0.12)          # sentado: o lampião erguido na frente do peito (no colo ele some atrás das pernas)           # segurando o lampião na mão esquerda
TCAM = PI                                         # olhando para +Y (a cidade)
TMINA = 0.0                                       # olhando para -Y (a mina)

QUEM = dict(G23.QUEM)
for _b in ('juca_pao', 'nilo_galho', 'mae_bone'):
    QUEM[_b] = (lambda b: (lambda nome: QUEM[b](nome)))(_b.split('_')[0])
    M.MODELO[_b] = M.MODELO.get(_b.split('_')[0], ('castanho', ('classico', 'classica')))
ESC = {n: 1.0 for n in QUEM}
ESC.update({n: G23.ESC_ADULTO for n in ('pai', 'mineiro')})
ESC.update({'mae': 1.08, 'mae_bone': 1.08, 'mae_cr': 1.08, 'rosa': 1.0, 'juca': 0.62, 'juca2': 0.62, 'juca_pao': 0.62, 'cr': 0.58, 'cr2': 0.58,
            'nilo': 0.56, 'nilo2': 0.56, 'nilo_sb': 0.56, 'nilo_galho': 0.56, 'nilo_cama': 0.56, 'minerador': G23.ESC_MINERADOR})
ESC.update({f'h{k}': (G23.ESC_ADULTO if k < 9 else 0.72) for k in range(12)})
ESC.update({f'm{k}': (1.10 if k < 7 else 0.70) for k in range(10)})
ESC.update({'bento': 1.05, 'marcao': 1.12, 'prefeito': 1.10, 'tito': 0.75, 'viz_cida': 1.08, 'parque': 1.10})


def z_senta(n):
    return CHAO * ESC.get(n, 1.0)


# ---------------------------------------------------------------- mãos e contato (a regra das ações reais)

def mao(J, l):
    """A ponta da mão (o fim do bloco do braço), no mundo."""
    return J['ombro_' + l].matrix_world @ V((0, 0, -1.5))


ERROS = {}


def segura(quem, lq, de, ld, sobe=0.45):
    """`quem` fica com a mão lq na mão ld de `de` (o corpo de quem é levado vai junto da mão de quem leva). sobe = quanto quem é levado pode
    ficar na ponta do pé; passou disso, o erro vai para o registro (para ajustar o braço)."""
    def acao(ctx, f, t):
        A, Bj = ctx['J'].get(quem), ctx['J'].get(de)
        if not A or not Bj:
            return
        ctx['cena'].frame_set(f)
        d = mao(Bj, ld) - mao(A, lq)
        r = A['raiz']
        z = r.location.z + d.z
        if z > sobe or z < -0.05:
            ERROS[(quem, de)] = max(ERROS.get((quem, de), 0.0), abs(z - max(-0.05, min(sobe, z))))
        r.location = (r.location.x + d.x, r.location.y + d.y, max(-0.05, min(sobe, z)))
        if os.environ.get('S23_DBG') and f % 30 == 0:
            print('DBG', quem, f, tuple(round(v, 2) for v in r.location), tuple(round(v, 2) for v in mao(Bj, ld)), flush=True)
        M.chave(r, 'location', f)
    return acao


def segue_mao(nome_obj, quem, l, desl=(0, 0, 0), rot=(0, 0, 0), t0=-1, t1=999):
    """Um objeto (boné, pão, controle) preso na ponta da mão entre t0 e t1."""
    def acao(ctx, f, t):
        J, o = ctx['J'].get(quem), C.OBJ.get(nome_obj)
        if not J or o is None or not (t0 <= t <= t1):
            return
        ctx['cena'].frame_set(f)
        o.location = mao(J, l) + V(desl)
        o.rotation_euler = rot
        M.chave(o, 'location', f)
        M.chave(o, 'rotation_euler', f)
    return acao


def poe_obj(nome_obj, pos, rot=(0, 0, 0)):
    def acao(ctx, f, t):
        o = C.OBJ.get(nome_obj)
        if o is None:
            return
        o.location, o.rotation_euler = pos, rot
        M.chave(o, 'location', f)
        M.chave(o, 'rotation_euler', f)
    return acao


def junto(*fs):
    def acao(ctx, f, t):
        for a in fs:
            if a:
                a(ctx, f, t)
    return acao


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- a lanterna do Minerador, os lampiões e as casas

def lampada(ligada):
    """ligada(t) -> 0..1: a lanterna do capacete (vidro, o clarão no rosto e o facho)."""
    def acao(ctx, f, t):
        J = ctx['J'].get('minerador')
        if not J:
            return
        k = ligada(t)
        for nm, forca in (('vidro_lamp_acesa', 40.0),):
            m = bpy.data.materials.get(nm)
            if m:
                s = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
                s.default_value = forca * k
                s.keyframe_insert('default_value', frame=f)
        if 'facho' in J:
            J['facho'].data.energy = 1800.0 * k
            J['facho'].data.keyframe_insert('energy', frame=f)
    return acao


def sempre(v):
    return lambda t: v


def acende_em(t0, dur=0.12):
    return lambda t: suave((t - t0) / dur)


LAMPIOES = {}                                     # nome do boneco -> (luz, material da chama)


def lampioes(apaga=None):
    """apaga = (t0, passo): os lampiões da cidade apagam um por um, das pontas para o meio (pela posição x de quem segura)."""
    def acao(ctx, f, t):
        if not LAMPIOES:
            return
        ctx['cena'].frame_set(f)
        for n, (luzo, mt, o, ch, e) in LAMPIOES.items():
            if n not in ctx['J']:
                continue
            h = mao(ctx['J'][n], 'e')
            base = max(0.02, h.z - 0.75 * e)          # sentado, a mão fica no colo: o lampião fica no chão, ao lado da mão
            for ob, dz in ((o, 0.0), (ch, 0.68 * e), (luzo, 0.8 * e)):
                ob.location = (h.x, h.y, base + dz)
                M.chave(ob, 'location', f)
        ordem = sorted(LAMPIOES, key=lambda n: -abs(ctx['J'][n]['raiz'].location.x) if n in ctx['J'] else 0)
        for i, n in enumerate(ordem):
            luzo, mt = LAMPIOES[n][:2]
            k = 1.0 if not apaga else 1.0 - suave((t - (apaga[0] + i * apaga[1])) / 0.10)
            luzo.data.energy = 150.0 * k
            luzo.data.keyframe_insert('energy', frame=f)
            if os.environ.get('S23_DBG') and i < 2:
                ob = LAMPIOES[n][2]
                print('DBGL', n, f, tuple(round(v, 2) for v in luzo.location), tuple(round(v, 2) for v in ob.location), ob.type, ob.hide_render, [c.name for c in ob.users_collection], ob.parent and ob.parent.name, tuple(round(v, 2) for v in ob.dimensions), luzo.hide_render, [c.name for c in luzo.users_collection], luzo.data.energy, flush=True)
            s = mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            s.default_value = 14.0 * k
            s.keyframe_insert('default_value', frame=f)
    return acao


def casas_acendem(t0=None, passo=0.22):
    """As luzes de dentro das casas: todas acesas (t0 None) ou acendendo uma a uma a partir de t0."""
    def acao(ctx, f, t):
        for i, o in enumerate(C.OBJ.get('luzes_casas', [])):
            base = o.get('e0')
            if base is None:
                o['e0'] = base = o.data.energy
            k = 1.0 if t0 is None else suave((t - (t0 + i * passo)) / 0.08)
            o.data.energy = base * k
            o.data.keyframe_insert('energy', frame=f)
        m = bpy.data.materials.get('vao_porta_luz')
        if m:
            s = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            s.default_value = 4.0 * (1.0 if t0 is None else suave((t - t0 - 1.0) / 0.5))
            s.keyframe_insert('default_value', frame=f)
    return acao


def neve_cai(ctx, f, t):
    o = C.OBJ.get('flocos')
    if o:
        o.location = (0.6 * math.sin(t * 0.7), 0, -((t * 2.2) % 30.0))
        M.chave(o, 'location', f)


def raio(ts):
    def acao(ctx, f, t):
        o = C.OBJ.get('raio')
        if o is None:
            return
        k = 0.0
        for a in ts:
            d = t - a
            if 0 <= d < 0.45:
                k = max(k, (1.0 if d < 0.06 else 0.35 if d < 0.12 else 0.0) + (0.8 if 0.18 < d < 0.24 else 0.0))
        o.data.energy, o.data.color = 9000 * k, (0.75, 0.82, 1.0)
        o.data.keyframe_insert('energy', frame=f)
        for c in C.OBJ.get('ceu_jan', []):
            m = c.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            m.default_value = 0.6 + 8 * k
            m.keyframe_insert('default_value', frame=f)
    return acao


def lanterna_caida(t0, t1):
    def acao(ctx, f, t):
        o = C.OBJ.get('lant_caida_luz')
        if o is None:
            return
        u = (t - t0) / (t1 - t0)
        pisca = 1.0 if u < 0.55 else (0.0 if int(t * 13) % 2 else 0.6) if u < 0.85 else 0.0
        o.data.energy = 120 * pisca
        o.data.keyframe_insert('energy', frame=f)
    return acao


def ganso_corre(pts, asa=0.9):
    """O ganso: pts = [(t, (x, y), giro)]; asas abertas e batendo, bico aberto."""
    def acao(ctx, f, t):
        G_ = C.OBJ.get('ganso')
        if not G_:
            return
        p = pts[0]
        for a, b in zip(pts, pts[1:]):
            if a[0] <= t <= b[0]:
                u = (t - a[0]) / (b[0] - a[0])
                p = (t, V(a[1]).lerp(V(b[1]), u), a[2] + (b[2] - a[2]) * u)
                break
            if t > b[0]:
                p = b
        r = G_['raiz']
        r.location = (p[1][0], p[1][1], 0.15 * abs(math.sin(t * 14)))
        r.rotation_euler = (0, 0, p[2])
        M.chave(r, 'location', f)
        M.chave(r, 'rotation_euler', f)
        for s, o in zip((-1, 1), G_['asas']):
            o.rotation_euler = (0, s * (asa * (0.8 + 0.4 * math.sin(t * 18))), 0)
            M.chave(o, 'rotation_euler', f)
    return acao


def cai(nome, t0, t1, ang=-1.4, anda_=(0, 0, 0)):
    """O boneco cai (gira o corpo inteiro em volta dos pés) entre t0 e t1 e vai junto anda_ (mundo)."""
    base = {}

    def acao(ctx, f, t):
        J = ctx['J'].get(nome)
        if not J:
            return
        r = J['raiz']
        if 'p' not in base:
            ctx['cena'].frame_set(f)
            base['p'] = r.location.copy()
        u = suave((t - t0) / (t1 - t0)) if t >= t0 else 0.0
        r.rotation_euler.x = ang * u * u
        r.location = base['p'] + V(anda_) * u
        M.chave(r, 'rotation_euler', f)
        M.chave(r, 'location', f)
    return acao


def desce(nome, t0, quanto, dur=0.3):
    """O corpo desce (ajoelha/senta) a partir de t0, junto com as pernas dobrando."""
    base = {}

    def acao(ctx, f, t):
        J = ctx['J'].get(nome)
        if not J:
            return
        r = J['raiz']
        if 'z' not in base:
            base['z'] = r.location.z
        r.location.z = base['z'] + quanto * suave((t - t0) / dur)
        M.chave(r, 'location', f)
    return acao


# ---------------------------------------------------------------- a cidade: onde cada um senta na frente da mina

def _lugares_cidade():
    r = random.Random(23)
    out, nomes = [], list(G23.CIDADE)
    cen = V((0, B0 + 3.5))
    for raio, n in ((11.5, 8), (15.0, 10), (18.5, 10)):
        angs = [math.radians(32 + (148 - 32) * (k + 0.5) / n) for k in range(n)]
        for a in angs:
            p = cen + V((-raio * math.cos(a), raio * math.sin(a))) + V((r.uniform(-0.5, 0.5), r.uniform(-0.4, 0.4)))
            if abs(p.x) < 3.4:
                p.x = 3.4 * (1 if p.x >= 0 else -1)
            out.append((nomes.pop(0), p))
    return out


LUG_CIDADE = _lugares_cidade()
K_S, MAE_S, ROSA_S, JUCA_S = V((-4.2, B0 + 8.0)), V((-6.8, B0 + 8.3)), V((4.6, B0 + 8.1)), V((7.0, B0 + 8.6))


def cidade(caras=('medo_c',), sentada=True, olha_kromo=None, lanterna=True, z_extra=0.0):
    """As 28 pessoas da cidade sentadas na frente da mina, de lampião na mão. olha_kromo = t em que todos viram para o Kromo."""
    out = {}
    r = random.Random(5)
    for k, (n, p) in enumerate(LUG_CIDADE):
        alvo = V((0, B0))
        giro = para(p, alvo)
        gest = [g(-1, **SENTA, **(LANT_S if lanterna else {}))]
        cara = [(0, caras[k % len(caras)])]
        olha = []
        if olha_kromo is not None:
            ts = olha_kromo + r.uniform(0, 0.25)
            dk = (K_S - p)
            vira = max(-1.2, min(1.2, (gf(dk) - giro + PI) % (2 * PI) - PI))
            gest.append(g(ts, **SENTA, **(LANT_S if lanterna else {}), vira=vira * 0.8))
            cara.append((ts, 'choque'))
        out[n] = ator(em(p, giro), z=(z_senta(n) if sentada else 0.0) + z_extra, cara=cara, gestos=gest, olha=olha, treme=0.004)
    return out


rv = M.rv
rv.POSES['medo_c'] = rv._p(cima=120, baixo=110, iris=44, dy=-6, s_dentro=200, s_fora=120, s_curva=14, bw=60, btopo=10, bbase=30, bred=0.5, suor=0.4)
rv.POSES['medo_c2'] = rv._p(cima=96, baixo=90, iris=40, dx=-16, s_dentro=190, s_fora=110, s_curva=10, bw=48, btopo=12, bbase=8, bred=0.5)


def cidade_anda(t0, t1):
    """A cidade procurando pelas ruas da vila, de lampião, em grupos."""
    out = {}
    r = random.Random(9)
    for k, n in enumerate(G23.CIDADE):
        a = V((-30 + 4.2 * (k % 7) + r.uniform(-1, 1), -26 + 4.5 * (k // 7) + r.uniform(-1, 1)))
        b = a + V((16 + r.uniform(-2, 2), 9 + r.uniform(-2, 2)))
        out[n] = ator(trilha=anda(a, b, t0, t1), cara=[(0, ('medo_c', 'medo_c2', 'triste')[k % 3])], gestos=[g(-1, **LANT)],
                      olha=[(t0 + r.uniform(0, 1), r.choice((-40, 40)), 0)])
    return out


# ---------------------------------------------------------------- o que cada um leva na mão

MAO_E = V((1.55, -0.2, 2.05))


def mostra(J, meus):
    _mostra(J, meus)
    # luz pequena (lampiões, casas, a boca da mina) sem sombra: cada sombra no Eevee custa caro e aqui não aparece
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'POINT':
            o.data.use_shadow = False


def _mostra(J, meus):
    for n, j in J.items():
        if n in G23.CIDADE:
            e = ESC.get(n, 1.0)
            bpy.context.view_layer.update()
            p = mao(j, 'e') + V((0, 0, 0.55 * e))          # o lampião pendurado na ponta da mão (antes ficava abaixo do chão)
            o = C.MG.poe(C.MG.kit('Lantern_01'), (p.x, p.y, p.z - 1.3 * e), 0.0, 1.3 * e, n + '_lampiao')
            mt = mat('chama_' + n, '#ffb24a', 0.3, emissao=14.0)
            ch = forma(n + '_chama', 'esfera', (p.x, p.y, p.z - 0.62 * e), mt, (0.7, 0.7, 1.2), radius=0.12 * e, segments=12, ring_count=8)
            ch.visible_shadow = False
            d = bpy.data.lights.new(n + '_lampiao_luz', 'POINT')
            d.energy, d.color, d.shadow_soft_size, d.volume_factor = 70.0, (1.0, 0.62, 0.30), 0.2, 0.0
            lo = bpy.data.objects.new(n + '_lampiao_luz', d)
            bpy.context.scene.collection.objects.link(lo)
            lo.location = (p.x, p.y, p.z - 0.5 * e)
            LAMPIOES[n] = (lo, mt, o, ch, e)          # seguem a mão quadro a quadro em lampioes() (preso no ombro, ficavam na origem)
        if n == 'juca_pao':
            b = j['raiz'].matrix_world.translation
            o = forma('pao_juca', 'esfera', b + V((-1.55 * 0.62, -0.45, 1.05 * 0.62)), mat('pao_casca0', '#c47a32', 0.75), (1.2, 0.7, 0.6), radius=0.45, segments=20, ring_count=10)
            prende(o, j['ombro_d'])
        if n == 'nilo_galho':
            b = j['raiz'].matrix_world.translation
            mg = mat('madeira_galho', '#6a4a2a', 0.8)
            o = forma('galho', 'cilindro', b + V((0, -0.9, 1.5)), mg, giro=(0.3, 0.0, 1.57), vertices=10, radius=0.09, depth=3.2)
            for k, (dx, a) in enumerate(((-0.6, 0.7), (0.4, -0.8), (1.1, 0.5))):
                o2 = forma('galho_r', 'cilindro', b + V((dx, -0.95, 1.65)), mg, giro=(a, 0.4, 1.57), vertices=8, radius=0.04, depth=0.8)
                prende(o2, j['ombro_d'])
                forma('galho_f', 'esfera', b + V((dx + 0.2, -0.95, 1.95)), mat('folha_galho', '#4a7a2a', 0.8), (1, 0.5, 0.6), radius=0.22, segments=10, ring_count=6).parent = o2
            prende(o, j['ombro_d'])


def bone_solto():
    """O boné do Nilo, solto (o mesmo modelo do que ele usa na cabeça), para a mãe achar e segurar."""
    if 'bone' in C.OBJ:
        return C.OBJ['bone']
    raiz = bpy.data.objects.new('bone_solto', None)
    bpy.context.scene.collection.objects.link(raiz)
    m, m2 = mat('lona_bone#f2c02a', '#f2c02a', 0.75), mat('lona_bone#c8901a', '#c8901a', 0.75)
    e = 0.42
    o = forma('bone_s', 'esfera', (0, 0, 0), m, (1 * e, 1 * e, 0.74 * e), radius=0.755, segments=48, ring_count=24)
    for v in o.data.vertices:
        v.co.z = max(v.co.z, 0.0)
    ps = [o, forma('bone_s_b', 'anel', (0, 0, 0.01 * e), m2, (e, e, 1.5 * e), major_radius=0.745, minor_radius=0.035, major_segments=48, minor_segments=10),
          forma('bone_s_aba', 'esfera', (0, 0.9 * e, -0.03 * e), m2, (e, 0.98 * e, 0.13 * e), giro=(-0.16, 0, 0), radius=0.5, segments=32, ring_count=16)]
    for p in ps:
        p.parent = raiz
    raiz.location = (0, 0, -60)
    C.OBJ['bone'] = raiz
    return raiz


def lugar_mina(neve=False):
    def f(cena):
        C.mina(cena, neve)
        bone_solto()
        C.controle('controle_f')
        C.OBJ['controle_f'].location = (0, 0, -60)
        # a lanterna caída no túnel (o último segundo antes de sumir)
        C.MG.poe(C.MG.kit('Lantern_01'), (0.9, B0 - 24, 0.55), 0.6, 1.0, 'lant_caida').rotation_euler = (1.45, 0.0, 0.6)
        d = bpy.data.lights.new('lant_caida_luz', 'POINT')
        d.energy, d.color, d.shadow_soft_size, d.volume_factor = 0.0, (1.0, 0.62, 0.30), 0.15, 0.0
        o = bpy.data.objects.new('lant_caida_luz', d)
        cena.collection.objects.link(o)
        o.location = (0.9, B0 - 24, 0.9)
        C.OBJ['lant_caida_luz'] = o
        # o sol nascendo atrás do morro (só na madrugada)
        M.luz('sol_nasce', 'SUN', (0, B0 - 150, 20), (0, B0 + 40, 0), 0.05, {'manha': (2.6, (1.0, 0.55, 0.30)), 'tarde': (2.2, (1.0, 0.60, 0.35))})
    return f


CENA = {'mina': lugar_mina(False), 'neve': lugar_mina(True), 'dentro': C.dentro, 'quem': QUEM, 'mostra': mostra}

# ---------------------------------------------------------------- os planos (tempos da ficha)

S, P = C.SALA, C.PADARIA
Q, CZ = C.QUARTO, C.COZINHA
GIG = G23.ESC_MINERADOR
LEVA = dict(ombro_d=0.12, abre_d=0.14, ombro_e=0.12, abre_e=0.14)          # o Minerador com os dois braços para fora, segurando as crianças
PEGA_E = dict(ombro_e=0.35, abre_e=2.0, tronco=0.08)                       # a criança com a mão esquerda para cima, na mão dele
PEGA_D = dict(ombro_d=0.35, abre_d=2.0, tronco=0.08)


def gigante(pos, giro, t0=None, t1=None, ate=None, gest=None, cara=None):
    tr = [(0, pos[0], pos[1], giro)] if ate is None else anda(pos, ate, t0, t1, giro)
    return ator(trilha=tr, gestos=gest or [g(-1, **LEVA)], cara=cara or [(0, 'neutro')], passo=0.12, treme=0.006,
                olha=[(0, 0, 0)])


def levadas(a, b, giro, perto, cara=('neutro', 'neutro'), lado_gig=('d', 'e'), extra=None):
    """As duas crianças nas mãos do Minerador. perto = posição dele (para começar perto)."""
    out = {}
    for n, s, lq, cr in ((a, 1, 'e', cara[0]), (b, -1, 'd', cara[1])):
        p = V((perto[0] + s * 3.6 * (1 if giro == TCAM else -1), perto[1] + 0.3))
        out[n] = ator(em(p, giro), cara=[(0, cr)], gestos=[g(-1, **{**(PEGA_E if lq == 'e' else PEGA_D), **(extra or {})})], passo=0.5)
    return out


def pegas(a, b, giro):
    """As ações de segurar as mãos (quem fica de qual lado depende para onde ele olha)."""
    if giro == TCAM:
        return junto(segura(a, 'e', 'minerador', 'd'), segura(b, 'd', 'minerador', 'e'))
    return junto(segura(a, 'e', 'minerador', 'e'), segura(b, 'd', 'minerador', 'd'))


def fr(gi):
    return V((math.sin(gi), -math.cos(gi), 0))


def C2(p, gi, d, hc, hm, lado=0.0, push=0.15, mira=None):
    """Câmera na frente do rosto de quem está em p olhando para gi (lado = graus para o lado), d de distância; aproxima `push`."""
    a = math.radians(lado)
    f = fr(gi)
    f = V((f.x * math.cos(a) - f.y * math.sin(a), f.x * math.sin(a) + f.y * math.cos(a), 0))
    b = V((p[0], p[1], 0))
    m = V(mira) if mira else V((p[0], p[1], hm))
    c1, c0 = b + f * d, b + f * d * (1 + push)
    c1.z, c0.z = hc, hc + 0.1
    return [c0, c1], [m, m]


KP1 = V((5.5, B0 + 7.0))


H = [
    # 1. a regra -------------------------------------------------------------------------------
    plano(0.00, 2.43, 'mina', [(3.2, B0 + 14.5, 3.4), (3.0, B0 + 13.2, 3.3)], [(2.4, B0 + 2.0, 3.0), (2.2, B0 + 2.0, 2.9)], (20, 22), (0, -2), 200, 1, clima='noite', nome='P01 a crianca some',
          acao=junto(lampada(sempre(0.0)), casas_acendem()),
          quem=dict(kromo=ator(em((4.0, B0 + 7.0), TCAM + 0.5), cara=[(0, 'choque2')], gestos=[g(-1, ombro_d=0.5, ombro_e=0.5, abre_d=0.3, abre_e=0.3, vira=0.35)], treme=0.02),
                    cr=ator(trilha=anda((1.6, B0 + 12.0), (0.6, B0 - 9.0), 0.05, 2.4, TMINA), cara=[(0, 'uau')], passo=0.9))),
    plano(2.43, 3.99, 'mina', [(0.0, B0 + 18.0, 2.0), (0.0, B0 + 16.5, 2.2)], [(0.0, B0, 7.0), (0.0, B0 + 1.0, 8.0)], (20, 22), (0, 0), 220, 1, clima='noite', nome='P02 devolve duas', soco=[(3.47, 0.06)],
          acao=junto(lampada(sempre(1.0)), casas_acendem(), pegas('cr', 'cr2', TCAM)),
          quem=dict(minerador=gigante((0, B0 - 5.0), TCAM, 2.2, 4.1, (0, B0 + 1.5)), **levadas('cr', 'cr2', TCAM, (0, B0 - 5.0), ('panico', 'parado')))),
    plano(3.99, 5.97, 'mina', [(-2.2, B0 + 12.0, 2.9), (2.2, B0 + 12.0, 2.9)], [(-1.2, B0 + 5.0, 2.6), (1.2, B0 + 5.0, 2.6)], (32, 34), (0, 0), 220, 1, clima='noite', nome='P03 uma de verdade',
          acao=junto(lampada(sempre(1.0)), casas_acendem()),
          quem=dict(cr=ator(em((1.7, B0 + 5.0), TCAM), cara=[(0, 'medo_c')]), cr2=ator(em((-1.7, B0 + 5.0), TCAM), cara=[(0, 'parado')]))),
    plano(5.97, 7.51, 'mina', [(11.0, B0 + 8.6, 3.4), (10.4, B0 + 8.6, 3.2)], [(1.8, B0 + 7.6, 2.4), (1.8, B0 + 7.6, 2.4)], (20, 20), (0, 2), 220, 1, clima='noite', nome='P04 so fica com uma',
          acao=junto(lampada(sempre(1.0)), casas_acendem(), segura('cr', 'e', 'mae_cr', 'd', sobe=0.3)),
          quem=dict(mae_cr=ator(trilha=[(0, 3.4, B0 + 8.6, para((3.4, B0 + 8.6), (1.7, B0 + 5.0))), (6.4, 3.4, B0 + 8.6, para((3.4, B0 + 8.6), (1.7, B0 + 5.0))),
                                         (7.4, 2.9, B0 + 10.2, para((3.4, B0 + 8.6), (1.7, B0 + 5.0)))], cara=[(0, 'choro')], gestos=[g(-1, ombro_d=0.45, abre_d=0.1), g(6.6, ombro_d=0.25)]),
                    cr=ator(em((1.7, B0 + 5.6), TCAM), cara=[(0, 'choro_feliz')], gestos=[g(-1, ombro_e=1.9, tronco=0.25)]),
                    cr2=ator(em((-1.7, B0 + 5.0), TCAM), cara=[(0, 'parado')]))),
    plano(7.51, 9.74, 'mina', [(0.0, B0 + 25.0, 1.8), (0.0, B0 + 23.5, 2.1)], [(0.0, B0 + 6.0, 7.0), (0.0, B0 + 6.0, 7.5)], (17, 18), (0, 0), 220, 1, clima='manha', nome='P05 dois do meu irmao',
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM)),
          quem=dict(kromo=ator(em((-1.2, B0 + 15.0), TCAM), cara=[(0, 'panico')], gestos=[g(-1, ombro_d=0.3, ombro_e=0.3, tronco=0.15, cab=0.15)], treme=0.03),
                    minerador=gigante((0, B0 + 4.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 + 4.0), ('parado', 'triste')))),
    # 2. o monstro (rajada de detalhe) --------------------------------------------------------
    plano(9.74, 11.35, 'mina', [(0.0, B0 - 22.0, 1.0), (0.0, B0 - 23.0, 5.0)], [(0.0, B0 - 33.0, 1.6), (0.0, B0 - 33.0, 8.0)], (22, 22), (0, 0), 200, 1, clima='noite', nome='P06 macacao velho',
          acao=lampada(sempre(1.0)),
          quem=dict(minerador=gigante((0, B0 - 42.0), TCAM, 9.5, 11.6, (0, B0 - 35.0), gest=[g(-1)]))),
    plano(11.35, 12.75, 'mina', [(2.4, B0 - 26.0, 6.5), (2.0, B0 - 26.5, 7.0)], [(0.0, B0 - 33.0, 11.2), (0.0, B0 - 33.0, 11.3)], (30, 34), (0, 3), 200, 1, clima='noite', nome='P07 capacete com lanterna',
          acao=lampada(acende_em(11.9, 0.08)),
          quem=dict(minerador=gigante((0, B0 - 33.0), TCAM, gest=[g(-1, vira=0.6), g(11.6, vira=0.0)]))),
    plano(12.75, 14.47, 'mina', [(0.0, B0 + 24.0, 2.6), (0.0, B0 + 23.0, 6.5)], [(0.0, B0 + 6.0, 4.0), (0.0, B0 + 6.0, 9.5)], (22, 22), (0, 0), 220, 1, clima='noite', nome='P08 o dobro do meu pai',
          acao=junto(lampada(sempre(1.0)), casas_acendem()),
          quem=dict(minerador=gigante((1.9, B0 + 5.5), TCAM, gest=[g(-1)]), pai=ator(em((-2.6, B0 + 7.0), para((-2.6, B0 + 7.0), (1.9, B0 + 5.5))), cara=[(0, 'medo_c')], treme=0.01))),
    plano(14.47, 16.13, 'mina', [(0.0, B0 + 14.0, 9.6), (0.0, B0 + 12.0, 10.0)], [(0.0, B0 + 3.0, 10.4), (0.0, B0 + 3.0, 10.6)], (28, 32), (0, 0), 160, 1, clima='noite', nome='P09 ninguem viu o rosto',
          acao=lampada(sempre(1.0)),
          quem=dict(minerador=gigante((0, B0 + 3.0), TCAM, gest=[g(-1, tomba=0.12)]))),
    plano(16.13, 17.83, 'mina', [(-10.0, B0 + 12.6, 4.6), (-9.4, B0 + 12.9, 4.8)], [(0.4, B0 + 12.6, 5.4), (0.4, B0 + 12.9, 5.6)], (20, 22), (0, -3), 220, 1, clima='noite', nome='P10 cega quem olha',
          acao=junto(lampada(sempre(1.0)), casas_acendem()),
          quem=dict(minerador=gigante((0, B0 + 8.0), TCAM, gest=[g(-1, cab=0.25)]),
                    mineiro=ator(trilha=[(0, 0.6, B0 + 15.0, TMINA), (16.4, 0.6, B0 + 15.0, TMINA), (17.4, 0.8, B0 + 16.6, TMINA), (18.4, 0.8, B0 + 16.6, TMINA)],
                                 cara=[(0, 'uau'), (16.35, 'ai')], gestos=[g(-1), g(16.35, ombro_d=2.7, abre_d=0.2, tronco=-0.2, cab=-0.2)], passo=0.5))),
    # 3. o caso do Juca (inverno) -------------------------------------------------------------
    plano(17.83, 20.62, 'neve', [(4.5, B0 + 24.0, 5.2), (3.6, B0 + 22.0, 4.8)], [(1.5, B0 + 8.0, 3.0), (0.5, B0, 3.2)], (24, 26), (0, 0), 200, 1, clima='noite_n', nome='P11 o juca sumiu',
          acao=junto(neve_cai, lampada(sempre(0.0)), casas_acendem()),
          quem=dict(juca_pao=ator(trilha=anda((3.0, B0 + 16.0), (0.5, B0 - 2.0), 17.9, 20.7, TMINA), cara=[(0, 'calma')], gestos=[g(-1, ombro_d=0.6)]))),
    plano(20.62, 24.22, 'neve', [(0.0, B0 + 23.0, 2.2), (0.0, B0 + 17.0, 2.6)], [(0.0, B0 + 4.0, 5.0), (0.0, B0 + 7.0, 5.6)], (18, 18), (0, 0), 200, 1, clima='noite_n', nome='P12 puxando dois jucas', curva='bate',
          acao=junto(neve_cai, lampada(sempre(1.0)), casas_acendem(), pegas('juca', 'juca2', TCAM)),
          quem=dict(minerador=gigante((0, B0 - 6.0), TCAM, 20.6, 24.3, (0, B0 + 7.0)), **levadas('juca', 'juca2', TCAM, (0, B0 - 6.0), ('choro', 'choro'), extra=dict(tronco=0.3, quadril_d=-0.3, quadril_e=-0.3)))),
    plano(24.22, 25.98, 'neve', [(0.0, B0 + 19.5, 2.4), (0.0, B0 + 18.5, 2.4)], [(0.0, B0 + 6.0, 3.2), (0.0, B0 + 6.0, 3.2)], (16, 17), (0, 0), 200, 1, clima='noite_n', nome='P13 os dois gritaram',
          acao=junto(neve_cai, lampada(sempre(1.0)), casas_acendem(), pegas('juca', 'juca2', TCAM)),
          quem=dict(minerador=gigante((0, B0 + 7.0), TCAM), **levadas('juca', 'juca2', TCAM, (0, B0 + 7.0), ('berro', 'berro')),
                    rosa=ator(trilha=anda((3.5, B0 + 14.5), (0.0, B0 + 12.6), 24.2, 25.3), cara=[(0, 'choque2')], gestos=[g(-1), g(24.9, ombro_d=2.4, ombro_e=2.4, abre_d=0.0, abre_e=0.0)]))),
    plano(25.98, 29.88, 'neve', [(-16.0, B0 + 24.0, 8.0), (-8.0, B0 + 27.0, 7.0)], [(0.0, B0 + 8.0, 5.0), (0.0, B0 + 8.0, 5.0)], (20, 20), (0, 0), 200, 1, clima='manha', nome='P14 antes do sol',
          acao=junto(neve_cai, lampada(sempre(1.0)), pegas('juca', 'juca2', TCAM)),
          quem=dict(minerador=gigante((0, B0 + 6.0), TCAM), **levadas('juca', 'juca2', TCAM, (0, B0 + 6.0), ('medo_c', 'medo_c')),
                    rosa=ator(em((0.0, B0 + 12.6), TMINA), cara=[(0, 'choro')], olha=[(26.5, -50, 0), (27.6, 50, 0), (28.7, -50, 0)], gestos=[g(-1, ombro_d=0.4, ombro_e=0.4)]))),
    plano(29.88, 32.16, 'neve', [(5.6, B0 + 12.0, 4.2), (4.8, B0 + 12.0, 4.0)], [(0.4, B0 + 11.9, 3.4), (0.4, B0 + 11.9, 3.4)], (26, 28), (0, 0), 200, 1, clima='manha', nome='P15 abracou mais forte',
          acao=junto(neve_cai, lampada(sempre(1.0)), segura('juca2', 'd', 'minerador', 'e')),
          quem=dict(minerador=gigante((0, B0 + 6.0), TCAM, gest=[g(-1, ombro_e=0.12, abre_e=0.14)]),
                    juca2=ator(em((-3.6, B0 + 6.3), TCAM), cara=[(0, 'parado')], gestos=[g(-1, **PEGA_D)]),
                    juca=ator(em((0.4, B0 + 11.2), TCAM), cara=[(0, 'choro_feliz')], gestos=[g(-1, ombro_d=1.35, ombro_e=1.35, abre_d=0.18, abre_e=0.18)]),
                    rosa=ator(em((0.4, B0 + 12.6), TMINA), cara=[(0, 'choro_feliz')], gestos=[g(-1, ombro_d=1.0, ombro_e=1.0, abre_d=0.25, abre_e=0.25, tronco=0.25)]))),
    plano(32.16, 34.84, 'neve', [(0.0, B0 + 20.0, 6.0), (0.0, B0 + 16.0, 6.0)], [(0.0, B0 + 2.0, 6.0), (0.0, B0 - 6.0, 5.0)], (22, 24), (0, 0), 200, 1, clima='manha', nome='P16 voltou pro tunel',
          acao=junto(neve_cai, lampada(sempre(1.0)), segura('juca2', 'e', 'minerador', 'd')),
          quem=dict(minerador=gigante((0, B0 + 5.0), TMINA, 32.0, 35.0, (0, B0 - 6.0), gest=[g(-1, ombro_d=0.12, abre_d=0.14)]),
                    juca2=ator(em((-3.6, B0 + 5.0), TMINA), cara=[(0, 'triste')], gestos=[g(-1, **PEGA_E)]))),
    plano(34.84, 37.44, 'neve', [(-7.4, B0 - 2.0, 2.0), (-7.4, B0 - 9.5, 1.9)], [(-5.6, B0 - 6.5, 1.8), (-5.6, B0 - 13.8, 1.6)], (22, 24), (0, 0), 160, 1, clima='noite_n', nome='P17 a escuridao engoliu',
          acao=junto(lampada(sempre(1.0)), segura('juca2', 'd', 'minerador', 'd')),
          quem=dict(minerador=gigante((0, B0 - 6.0), TMINA, 34.8, 37.5, (0, B0 - 15.0), gest=[g(-1, ombro_d=0.12, abre_d=0.14)]),
                    juca2=ator(em((-3.6, B0 - 6.0), TMINA - 2.5), cara=[(0, 'chama')], gestos=[g(-1, **PEGA_D)]))),
    # 4. a pista: o falso não sabe o último segundo ---------------------------------------------
    plano(37.44, 40.40, 'dentro', [P + V((2.5, -2.8, 4.4)), P + V((1.6, -2.7, 4.2))], [P + V((-4.0, -2.8, 3.4)), P + V((-4.0, -2.8, 3.4))], (24, 28), (0, 0), 320, 1, clima='noite_i', nome='P18 como se perdeu',
          quem=dict(rosa=ator(em(P + V((-4.0, -2.55, 0)), TMINA), cara=[(0, 'triste')], gestos=[g(-1, ombro_d=0.8, ombro_e=0.8, abre_d=0.05, abre_e=0.05, tronco=0.35)]),
                    juca=ator(em(P + V((-4.0, -3.9, 0)), TCAM), cara=[(0, 'neutro'), (39.6, 'parado')]))),
    plano(40.40, 42.91, 'dentro', [P + V((-4.0, -8.8, 2.6)), P + V((-4.0, -7.7, 2.6))], [P + V((-4.0, -3.9, 2.5)), P + V((-4.0, -3.9, 2.5))], (32, 36), (0, 0), 300, 1, clima='noite_i', nome='P19 o falso sabe tudo',
          quem=dict(juca=ator(em(P + V((-4.0, -3.9, 0)), TMINA), cara=[(0, 'perdido'), (41.3, 'parado_sorri')], gestos=[g(-1, ombro_d=0.2, ombro_e=0.2, z=0.15), g(41.2)]))),
    plano(42.91, 45.14, 'mina', [(0.6, B0 - 14.0, 0.9), (0.6, B0 - 19.0, 0.8)], [(0.9, B0 - 24.0, 0.5), (0.9, B0 - 25.0, 0.5)], (30, 34), (0, 0), 120, 1, clima='noite', nome='P20 o ultimo segundo',
          acao=junto(lampada(sempre(0.0)), lanterna_caida(42.91, 45.14))),
    plano(45.14, 49.06, 'dentro', [P + V((13.0, -2.2, 5.6)), P + V((11.5, -2.0, 5.0))], [P + V((2.0, -2.0, 3.2)), P + V((2.0, -2.2, 3.0))], (20, 24), (0, 0), 300, 1, clima='dentro', nome='P21 o pao dele',
          acao=junto(segue_mao('pao_mao', 'rosa', 'd', (0, -0.2, 0.2), t1=45.9), poe_obj('pao_mao', P + V((2.0, -2.4, 2.75)))),
          quem=dict(rosa=ator(trilha=[(0, P.x + 2.0, P.y + 0.4, TMINA), (46.9, P.x + 2.0, P.y + 0.4, TMINA), (47.4, P.x + 2.6, P.y + 1.8, TCAM), (50, P.x + 2.6, P.y + 1.8, TCAM)], cara=[(0, 'triste')],
                               gestos=[g(-1, ombro_d=1.4, tronco=0.2), g(46.0, ombro_d=0.3)]),
                    juca=ator(em(P + V((2.0, -4.5, 0)), TCAM), cara=[(0, 'parado')]))),
    # 5. o Nilo ---------------------------------------------------------------------------------
    plano(49.06, 52.43, 'dentro', [S + V((0.0, -16.0, 4.4)), S + V((0.0, -13.5, 4.2))], [S + V((0.0, -2.0, 3.4)), S + V((0.0, -2.0, 3.4))], (24, 28), (0, 0), 240, 1, clima='dentro', nome='P22 o meu irmao',
          quem=dict(kromo=ator(em(S + V((-0.6, -0.6, 0)), TMINA), cara=[(0, 'riso')], gestos=[g(-1), g(50.4, ombro_e=1.35, abre_e=0.05)]),
                    nilo=ator(trilha=anda(S + V((2.4, -2.0, 0)), S + V((0.4, -2.4, 0)), 49.2, 49.9, TMINA), cara=[(0, 'empolgado')], pulos=[(49.9, 0.35, 0.9)],
                              gestos=[g(-1, ombro_d=2.7, abre_d=0.5), g(50.8, ombro_d=2.9, abre_d=0.2), g(51.2, ombro_d=2.4, abre_d=0.6), g(51.6, ombro_d=2.9, abre_d=0.2)]))),
    plano(52.43, 55.99, 'dentro', [S + V((-6.0, -13.0, 3.0)), S + V((-1.0, -14.0, 4.6))], [S + V((-2.4, -4.4, 0.8)), S + V((3.6, -0.8, 3.6))], (24, 26), (0, 0), 240, 1, clima='dentro', nome='P23 o controle quebrou', soco=[(52.85, 0.07)],
          acao=junto(segue_mao('controle', 'kromo', 'd', (0.5, -0.4, 0.15), (0, 0, 0), t1=52.7),
                     lambda ctx, f, t: (poe_obj('controle', S + V((-2.4, -4.8, 0.2)), (0.3, 0.2, 0.6))(ctx, f, t) if t > 52.85 else None),
                     lambda ctx, f, t: [poe_obj(f'caco{k}', (S + V((-2.4 + 0.5 * math.cos(k * 1.3) * (k + 1) * 0.4, -4.8 + 0.4 * math.sin(k * 1.7) * (k + 1) * 0.4, 0.06))) if t > 52.85 else S + V((0, 0, -50)),
                                        (0, 0, k))(ctx, f, t) for k in range(5)]),
          quem=dict(kromo=ator(em(S + V((-2.0, -3.6, 0)), TMINA), cara=[(0, 'neutro'), (52.8, 'choque2'), (54.6, 'vergonha')], gestos=[g(-1, ombro_d=1.2, ombro_e=1.2), g(52.75, ombro_d=0.8, ombro_e=0.8, abre_d=0.4, abre_e=0.4)]),
                    nilo=ator(trilha=anda(S + V((0.8, -3.0, 0)), S + V((4.2, -0.4, 0)), 53.3, 54.4), cara=[(0, 'uau'), (54.5, 'travesso')], gestos=[g(-1), g(54.5, ombro_d=1.6, abre_d=0.0)], passo=1.0),
                    pai=ator(em(S + V((6.0, 1.4, 0)), para(S + V((6.0, 1.4, 0)), S + V((-2.0, -3.6, 0)))), cara=[(0, 'neutro'), (54.6, 'bravo')], gestos=[g(-1, ombro_d=1.0, ombro_e=1.0, abre_d=0.05, abre_e=0.05)]))),
    plano(55.99, 58.26, 'dentro', [Q + V((2.0, -12.0, 9.0)), Q + V((1.0, -10.0, 7.0))], [Q + V((-4.0, 2.0, 2.0)), Q + V((-4.0, 2.0, 2.4))], (24, 28), (0, 0), 420, 1, clima='noite_i', nome='P24 o trovao',
          acao=junto(raio([56.1, 57.3]), desce('nilo_cama', 56.55, 1.9, 0.3)),
          quem=dict(kromo=ator(em(Q + V((-5.0, 2.0, 0)), TMINA), z=1.2, cara=[(0, 'sono'), (56.2, 'choque')], gestos=[g(-1, **SENTA)]),
                    nilo_cama=ator(trilha=anda(Q + V((0.4, -2.0, 0)), Q + V((-2.6, 2.0, 0)), 56.1, 56.9, TMINA), cara=[(0, 'panico'), (57.2, 'medo_c')], pulos=[(56.6, 0.4, 2.2)],
                                   gestos=[g(-1, ombro_d=2.6, ombro_e=2.6), g(57.0, ombro_d=1.2, ombro_e=1.2, **SENTA)], olha=[(0, 0, 0)]))),
    plano(58.26, 61.30, 'mina', [(-16.0, -6.0, 3.6), (8.0, -6.0, 3.6)], [(-12.0, -18.0, 3.0), (12.0, -18.0, 3.0)], (22, 22), (0, 0), 260, 1, clima='dia', nome='P25 o ganso',
          acao=ganso_corre([(58.2, (-18.0, -18.0), PI / 2), (61.4, (6.0, -18.0), PI / 2)]),
          quem=dict(kromo=ator(trilha=anda((-13.0, -18.0), (11.5, -18.0), 58.2, 61.4), cara=[(0, 'panico')], gestos=[g(-1, ombro_d=0.6, ombro_e=0.6)], passo=1.2))),
    plano(61.30, 62.81, 'mina', [(2.5, -13.5, 2.2), (3.2, -14.2, 2.2)], [(7.8, -18.0, 2.0), (7.8, -18.0, 2.0)], (24, 28), (0, 0), 260, 1, clima='dia', nome='P26 entrou na frente com um galho', soco=[(61.5, 0.07)],
          acao=ganso_corre([(61.3, (3.0, -18.0), PI / 2), (62.8, (4.4, -18.0), PI / 2)]),
          quem=dict(kromo=ator(em((11.5, -18.0), -PI / 2), cara=[(0, 'panico')], gestos=[g(-1, ombro_d=0.4, ombro_e=0.4)]),
                    nilo_galho=ator(trilha=anda((10.6, -15.0), (7.6, -18.0), 61.3, 61.7, -PI / 2), cara=[(0, 'bravo')], pulos=[(61.35, 0.35, 0.8)], gestos=[g(-1, ombro_d=1.6, ombro_e=1.6, abre_d=0.0, abre_e=0.0)]))),
    plano(62.81, 65.14, 'mina', [(4.0, -15.5, 2.6), (4.6, -16.2, 2.5)], [(7.6, -18.0, 2.6), (7.6, -18.0, 2.6)], (30, 34), (0, 0), 260, 1, clima='dia', nome='P27 ganso eu resolvo',
          acao=ganso_corre([(62.8, (4.4, -18.0), PI / 2), (63.6, (4.4, -18.0), PI / 2), (65.2, (0.0, -21.0), -PI / 2)], asa=0.6),
          quem=dict(nilo_galho=ator(em((7.6, -18.0), -PI / 2), cara=[(0, 'bravo'), (63.9, 'riso')], fala=(62.83, 65.04),
                                    gestos=[g(-1, ombro_d=1.6, ombro_e=1.6), g(63.0, ombro_d=2.4, ombro_e=2.4), g(63.3, ombro_d=1.2, ombro_e=1.2), g(63.6, ombro_d=2.4, ombro_e=2.4), g(64.0, ombro_d=1.4, ombro_e=1.4, vira=-0.8)]),
                    kromo=ator(em((11.0, -18.0), -PI / 2), cara=[(0, 'uau')]))),
    # 6. o sumiço ---------------------------------------------------------------------------------
    plano(65.14, 66.82, 'dentro', [CZ + V((3.0, -9.0, 5.0)), CZ + V((2.0, -8.0, 4.4))], [CZ + V((0.0, 3.0, 2.8)), CZ + V((0.0, 3.6, 2.8))], (24, 28), (0, 0), 320, 1, clima='noite_i', nome='P28 nao voltou pro jantar',
          quem=dict(mae=ator(em(CZ + V((1.2, 6.2, 0)), para(CZ + V((1.2, 6.2, 0)), CZ + V((0, 3.0, 0)))), cara=[(0, 'triste')], gestos=[g(-1, ombro_d=1.3, tronco=0.25)]),
                    kromo=ator(em(CZ + V((-3.6, 1.0, 0)), -PI / 2), z=-0.9, cara=[(0, 'triste')], gestos=[g(-1, **SENTA)]))),
    plano(66.82, 68.49, 'mina', [(-10.0, -48.0, 30.0), (-6.0, -46.0, 28.0)], [(-20.0, -18.0, 0.0), (-16.0, -16.0, 0.0)], (24, 24), (0, 0), 220, 1, clima='noite', nome='P29 procurou a cidade inteira',
          acao=junto(lampioes(), casas_acendem(), lampada(sempre(0.0))),
          quem=cidade_anda(66.6, 68.7)),
    plano(68.49, 70.89, 'mina', [(-0.2, B0 - 3.5, 2.2), (-0.4, B0 - 3.0, 3.6)], [(-1.4, B0 + 3.2, 1.0), (-1.4, B0 + 4.6, 4.0)], (24, 26), (0, 0), 220, 1, clima='noite', nome='P30 o bone na entrada',
          acao=junto(casas_acendem(), lampada(sempre(0.0)), poe_obj('bone', (-1.4, B0 + 3.0, 0.05), (0, 0, 0.6)), segue_mao('bone', 'mae_bone', 'd', (0, -0.1, -0.1), t0=69.55)),
          quem=dict(mae_bone=ator(em((-1.4, B0 + 4.6), TMINA), cara=[(0, 'medo_c'), (69.6, 'choque2')], gestos=[g(-1, ombro_d=1.2, tronco=0.75, cab=-0.3), g(69.7, ombro_d=1.5, tronco=0.0, cab=0.0)]),
                    kromo=ator(em((-4.2, B0 + 6.8), para((-4.2, B0 + 6.8), (-1.4, B0 + 3.0))), cara=[(0, 'medo_c')]))),
    plano(70.89, 73.84, 'mina', [(0.0, B0 - 1.0, 1.4), (0.0, B0 - 0.5, 1.8)], [(-1.2, B0 + 12.0, 5.5), (-1.2, B0 + 20.0, 7.0)], (22, 24), (0, 0), 220, 1, clima='noite', nome='P31 a cidade acendeu',
          acao=junto(casas_acendem(71.4), lampada(sempre(0.0)), segue_mao('bone', 'mae_bone', 'd', (0, -0.1, -0.1))),
          quem=dict(mae_bone=ator(em((-1.2, B0 + 4.5), TMINA), cara=[(0, 'berro')], gestos=[g(-1, ombro_d=0.6, ombro_e=0.9, abre_e=0.4, tronco=-0.15, cab=-0.35)], treme=0.03))),
    plano(73.84, 75.73, 'mina', [(0.0, B0 - 4.0, 4.5), (0.0, B0 - 9.0, 4.3)], [(0.0, B0 - 28.0, 3.5), (0.0, B0 - 33.0, 3.5)], (24, 26), (0, 0), 120, 1, clima='noite', nome='P32 so sai de madrugada',
          acao=lampada(sempre(0.0))),
    plano(75.73, 79.45, 'mina', [(0.0, B0 + 1.5, 3.0), (0.0, B0 + 1.0, 10.0)], [(0.0, B0 + 14.0, 1.5), (0.0, B0 + 14.0, 1.5)], (18, 20), (0, 0), 240, 1, clima='noite', nome='P33 a cidade toda sentou',
          acao=junto(lampioes(), casas_acendem(), lampada(sempre(0.0))),
          quem=dict(**cidade(('medo_c', 'medo_c2', 'triste')), kromo=ator(em(K_S, TMINA), z=z_senta('kromo'), cara=[(0, 'medo_c')], gestos=[g(-1, **SENTA)]),
                    mae_bone=ator(em(MAE_S, TMINA), z=z_senta('mae'), cara=[(0, 'triste')], gestos=[g(-1, **SENTA, ombro_d=1.1, ombro_e=1.1)]),
                    rosa=ator(em(ROSA_S, TMINA), z=z_senta('rosa'), cara=[(0, 'triste')], gestos=[g(-1, **SENTA)]),
                    juca=ator(em(JUCA_S, TMINA), z=z_senta('juca'), cara=[(0, 'parado')], gestos=[g(-1, **SENTA)]))),
    plano(79.45, 81.88, 'mina', *C2(MAE_S, 0.0, 4.0, 3.2, 3.0, lado=20), (30, 34), (0, 0), 220, 1, clima='noite', nome='P34 nao soltou o bone',
          acao=junto(lampioes(), lampada(sempre(0.0)), segue_mao('bone', 'mae_bone', 'd', (0.6, -0.25, 0.4), (1.3, 0, 0))),
          quem=dict(mae_bone=ator(em(MAE_S, TMINA), z=z_senta('mae'), cara=[(0, 'choro')], gestos=[g(-1, **SENTA, ombro_d=1.25, ombro_e=1.25, abre_d=0.0, abre_e=0.0)], treme=0.01),
                    kromo=ator(em(K_S, TMINA), z=z_senta('kromo'), cara=[(0, 'triste')], gestos=[g(-1, **SENTA)]))),
    plano(81.88, 86.00, 'mina', [(-5.5, B0 + 3.2, 3.0), (-5.5, B0 + 3.8, 3.0)], [(-5.5, B0 + 8.2, 2.8), (-5.5, B0 + 8.2, 2.8)], (26, 30), (0, 3), 220, 1, clima='noite', nome='P35 quem escolhe e voce',
          acao=junto(lampioes(), lampada(sempre(0.0)), segue_mao('bone', 'mae_bone', 'd', (0.6, -0.25, 0.4), (1.3, 0, 0))),
          quem=dict(mae_bone=ator(em(MAE_S, 1.0), z=z_senta('mae'), cara=[(0, 'triste')], fala=(81.90, 85.98), gestos=[g(-1, **SENTA, ombro_d=1.2), g(82.3, **SENTA, ombro_d=1.2, ombro_e=1.9, abre_e=0.0)]),
                    kromo=ator(em(K_S, -1.0), z=z_senta('kromo'), cara=[(0, 'medo_c'), (84.4, 'psiu')], gestos=[g(-1, **SENTA), g(84.4, **SENTA, cab=0.2, vira=0.6)]))),
    # 7. o Juca falso e a dona Rosa -------------------------------------------------------------
    plano(86.00, 88.50, 'mina', [(6.0, B0 + 4.0, 2.8), (6.2, B0 + 4.4, 3.2)], [(7.0, B0 + 8.6, 2.6), (7.0, B0 + 8.6, 3.4)], (24, 28), (0, 0), 220, 1, clima='noite', nome='P36 o juca falso levantou',
          acao=junto(lampioes(), lampada(sempre(0.0)), desce('juca', 87.6, -z_senta('juca'), 0.4)),
          quem=dict(**{k: v for k, v in cidade(('medo_c', 'medo_c2')).items()}, rosa=ator(em(ROSA_S, TMINA), z=z_senta('rosa'), cara=[(0, 'triste')], gestos=[g(-1, **SENTA)]),
                    juca=ator(em(JUCA_S, TMINA), z=z_senta('juca'), cara=[(0, 'parado')], gestos=[g(-1, **SENTA), g(87.6)]))),
    plano(88.50, 91.91, 'mina', [(0.4, B0 - 14.0, 3.0), (0.4, B0 - 12.5, 3.0)], [(1.0, B0, 2.4), (1.0, B0, 2.4)], (28, 32), (0, 0), 160, 1, clima='noite', nome='P37 ate a cintura no escuro',
          acao=lampada(sempre(0.0)),
          quem=dict(juca=ator(trilha=anda((4.0, B0 + 6.0), (1.0, B0 - 2.2), 88.4, 90.3, TMINA), cara=[(0, 'parado_sorri')],
                              gestos=[g(-1), g(90.6, ombro_d=2.5, abre_d=0.2), g(90.9, ombro_d=2.0, abre_d=0.6), g(91.2, ombro_d=2.5, abre_d=0.2), g(91.5, ombro_d=2.0, abre_d=0.6)]))),
    plano(91.91, 93.70, 'mina', [(7.5, B0 + 5.5, 3.4), (7.0, B0 + 5.2, 3.2)], [(1.8, B0 + 1.0, 2.6), (1.8, B0 + 1.4, 2.6)], (24, 26), (0, 0), 200, 1, clima='noite', nome='P38 puxou ele de volta',
          acao=junto(lampioes(), lampada(sempre(0.0)), segura('juca', 'd', 'rosa', 'e', sobe=0.2)),
          quem=dict(rosa=ator(trilha=[(0, 2.6, B0 + 1.4, para((2.6, B0 + 1.4), (1.0, B0 - 2.2))), (92.4, 2.6, B0 + 1.4, para((2.6, B0 + 1.4), (1.0, B0 - 2.2))),
                                       (93.4, 3.4, B0 + 4.0, para((2.6, B0 + 1.4), (1.0, B0 - 2.2)))], cara=[(0, 'bravo')], gestos=[g(-1, ombro_e=0.9, abre_e=0.0, tronco=-0.25)], passo=0.5),
                    juca=ator(em((1.0, B0 - 2.2), TMINA), cara=[(0, 'parado'), (92.6, 'bravo')], gestos=[g(-1, ombro_d=1.9, tronco=-0.3, quadril_d=-0.2, quadril_e=0.2)], passo=0.3))),
    plano(93.70, 97.59, 'mina', [(0.5, B0 + 0.2, 3.6), (0.8, B0 + 0.6, 3.6)], [(2.6, B0 + 4.0, 3.6), (1.6, B0 + 4.6, 3.6)], (26, 28), (0, 0), 220, 1, clima='noite', nome='P39 quer voltar pra casa dele',
          acao=junto(lampioes(), lampada(sempre(0.0)), segue_mao('bone', 'mae_bone', 'd', (0.6, -0.25, 0.4), (1.3, 0, 0))),
          quem=dict(rosa=ator(em((3.4, B0 + 4.0), para((3.4, B0 + 4.0), (2.0, B0 + 2.6))), cara=[(0, 'cansado')], fala=(93.72, 96.28),
                               gestos=[g(-1, ombro_e=1.2, abre_e=0.0), g(96.3, ombro_e=1.2, vira=-1.0)]),
                    juca=ator(em((2.0, B0 + 2.6), TMINA), cara=[(0, 'parado')]),
                    mae_bone=ator(em((-1.6, B0 + 6.4), para((-1.6, B0 + 6.4), (3.4, B0 + 4.0))), cara=[(0, 'triste')], gestos=[g(-1, ombro_d=1.25, ombro_e=1.25)]))),
    plano(97.59, 99.97, 'mina', [(-3.2, B0 + 8.6, 5.4), (-2.6, B0 + 8.2, 5.3)], [(3.4, B0 + 4.0, 4.4), (3.4, B0 + 4.0, 4.4)], (30, 34), (0, 0), 220, 1, clima='noite', nome='P40 nao erra igual eu',
          acao=junto(lampada(sempre(0.0)), segue_mao('bone', 'mae_bone', 'd', (0.6, -0.25, 0.4), (1.3, 0, 0))),
          quem=dict(rosa=ator(em((3.4, B0 + 4.0), para((3.4, B0 + 4.0), (-1.6, B0 + 6.4))), cara=[(0, 'severo')], fala=(97.61, 99.93), gestos=[g(-1, ombro_d=1.3, abre_d=0.0)]),
                    mae_bone=ator(em((-1.6, B0 + 6.4), para((-1.6, B0 + 6.4), (3.4, B0 + 4.0))), cara=[(0, 'medo_c')], gestos=[g(-1, ombro_d=1.25, ombro_e=1.25)]))),
    # 8. a escada: a luz vem --------------------------------------------------------------------
    plano(99.97, 103.83, 'mina', [(0.0, B0 + 2.0, 4.6), (0.0, B0 + 20.0, 5.6)], [(0.0, B0 - 40.0, 4.0), (0.0, B0 - 40.0, 4.0)], (30, 24), (0, 0), 160, 1, clima='noite', nome='P41 uma luz acendeu',
          acao=junto(lampioes(), lampada(acende_em(102.28, 0.15)), casas_acendem()),
          quem=dict(minerador=gigante((0, B0 - 80.0), TCAM, gest=[g(-1)]), **cidade(('medo_c', 'choque')), kromo=ator(em(K_S, TMINA), z=z_senta('kromo'), cara=[(0, 'choque')], gestos=[g(-1, **SENTA)]),
                    mae_bone=ator(em(MAE_S, TMINA), z=z_senta('mae'), cara=[(0, 'choque')], gestos=[g(-1, **SENTA, ombro_d=1.1, ombro_e=1.1)]))),
    plano(103.83, 106.10, 'mina', [(0.9, B0 - 28.0, 0.8), (0.9, B0 - 29.0, 0.8)], [(0.0, B0 - 58.0, 2.5), (0.0, B0 - 56.0, 3.0)], (30, 32), (0, 0), 120, 1, clima='noite', nome='P42 andou pelos trilhos',
          acao=lampada(sempre(1.0)),
          quem=dict(minerador=gigante((0, B0 - 76.0), TCAM, 103.8, 106.1, (0, B0 - 62.0), gest=[g(-1)]))),
    plano(106.10, 108.29, 'mina', [(2.6, B0 + 1.6, 2.2), (2.4, B0 + 2.2, 2.2)], [(-4.2, B0 + 8.0, 2.8), (-4.2, B0 + 8.0, 2.8)], (30, 34), (0, 0), 160, 1, clima='noite', nome='P43 veio na nossa direcao',
          acao=junto(lampioes(), lampada(sempre(1.0))),
          quem=dict(minerador=gigante((0, B0 - 50.0), TCAM, 106.5, 108.4, (0, B0 - 30.0), gest=[g(-1)]),
                    kromo=ator(em(K_S, TMINA), z=z_senta('kromo'), cara=[(0, 'choque'), (106.6, 'panico')], gestos=[g(-1, **SENTA)], treme=0.03),
                    mae_bone=ator(em(MAE_S, TMINA), z=z_senta('mae'), cara=[(0, 'choque')], gestos=[g(-1, **SENTA, ombro_d=1.1, ombro_e=1.1)]))),
    plano(108.29, 111.02, 'mina', [(-0.6, B0 + 3.4, 2.0), (2.6, B0 + 3.4, 2.0)], [(0.4, B0 + 10.0, 1.4), (3.4, B0 + 10.0, 1.4)], (20, 20), (0, 0), 90, 1, clima='noite', nome='P44 as lanternas apagando',
          acao=junto(lampioes(apaga=(108.5, 0.085)), lampada(sempre(1.0)), casas_acendem()),
          quem=dict(**cidade(('choque', 'panico', 'medo_c')), kromo=ator(em(K_S, TMINA), z=z_senta('kromo'), cara=[(0, 'panico')], gestos=[g(-1, **SENTA)]),
                    mae_bone=ator(em(MAE_S, TMINA), z=z_senta('mae'), cara=[(0, 'choque')], gestos=[g(-1, **SENTA, ombro_d=1.1, ombro_e=1.1)]))),
    # 9. a volta dos dois Nilos -----------------------------------------------------------------
    plano(111.02, 113.09, 'mina', [(0.0, B0 + 10.0, 0.8), (0.0, B0 + 9.0, 1.0)], [(0.0, B0, 10.0), (0.0, B0 + 1.0, 10.5)], (20, 22), (0, 0), 200, 1, clima='noite', nome='P45 o capacete apareceu', soco=[(112.2, 0.07)],
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM)),
          quem=dict(minerador=gigante((0, B0 - 12.0), TCAM, 110.8, 113.1, (0, B0 - 1.0)), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 12.0), ('parado', 'triste')))),
    plano(113.09, 114.46, 'mina', [(-5.6, B0 + 6.5, 3.0), (-5.2, B0 + 6.0, 2.9)], [(-4.6, B0 + 1.0, 2.7), (-4.6, B0 + 1.0, 2.7)], (32, 36), (0, 0), 200, 1, clima='noite', nome='P46 na mao esquerda o nilo',
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM)),
          quem=dict(minerador=gigante((0, B0 - 1.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 1.0), ('parado', 'triste')))),
    plano(114.46, 115.88, 'mina', [(5.6, B0 + 6.5, 3.0), (5.2, B0 + 6.0, 2.9)], [(4.6, B0 + 1.0, 2.7), (4.6, B0 + 1.0, 2.7)], (32, 36), (0, 0), 200, 1, clima='noite', nome='P47 na mao direita o nilo',
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM)),
          quem=dict(minerador=gigante((0, B0 - 1.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 1.0), ('parado', 'triste')))),
    plano(115.88, 117.97, 'mina', [(1.0, B0 + 14.0, 3.0), (0.8, B0 + 13.0, 2.9)], [(0.0, B0 + 1.0, 2.2), (0.0, B0 + 1.0, 2.2)], (16, 17), (0, 0), 200, 1, clima='noite', nome='P48 caiu de joelho',
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM), desce('mae_bone', 116.99, -1.5, 0.3), segue_mao('bone', 'mae_bone', 'd', (0, -0.1, -0.1))),
          quem=dict(minerador=gigante((0, B0 - 1.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 1.0), ('berro', 'berro')),
                    mae_bone=ator(em((0.0, B0 + 5.2), TMINA), cara=[(0, 'choque2'), (117.0, 'choro')], gestos=[g(-1, ombro_d=0.4, ombro_e=0.4), g(117.0, **SENTA, ombro_d=0.9, ombro_e=0.9)]))),
    plano(117.97, 119.72, 'mina', [(0.0, B0 + 1.6, 2.4), (0.0, B0 + 2.0, 2.4)], [(0.0, B0 + 5.2, 3.0), (0.0, B0 + 5.2, 3.0)], (28, 32), (0, 0), 200, 1, clima='noite', nome='P49 como voce se perdeu',
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM), segue_mao('bone', 'mae_bone', 'd', (0, -0.1, -0.1))),
          quem=dict(minerador=gigante((0, B0 - 1.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 1.0), ('parado', 'triste')),
                    mae_bone=ator(em((0.0, B0 + 5.2), TMINA), z=-1.5, cara=[(0, 'choro')], fala=(117.99, 119.71), gestos=[g(-1, **SENTA, ombro_d=1.3, ombro_e=1.3, abre_d=0.35, abre_e=0.35)]))),
    plano(119.72, 121.61, 'mina', *C2((5.75, B0 - 0.7), TCAM, 3.4, 2.3, 2.1, lado=-30, mira=(6.1, B0 - 0.7, 2.1)), (32, 36), (0, 0), 200, 1, clima='noite', nome='P50 eu tropecei',
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM)),
          quem=dict(minerador=gigante((0, B0 - 1.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 1.0), ('parado', 'triste'))), ),
    plano(121.61, 124.46, 'mina', *C2((-5.75, B0 - 0.7), TCAM, 3.4, 2.3, 2.1, lado=30, mira=(-6.1, B0 - 0.7, 2.1)), (32, 38), (0, 0), 200, 1, clima='noite', nome='P51 eu nao lembro',
          acao=junto(lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM)),
          quem=dict(minerador=gigante((0, B0 - 1.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 1.0), ('parado', 'triste')))),
    plano(124.46, 127.69, 'mina', [(-12.0, B0 + 1.0, 7.5), (-11.0, B0 + 1.8, 7.0)], [(-2.0, B0 + 8.5, 1.8), (-2.0, B0 + 8.5, 1.8)], (20, 22), (0, 0), 220, 1, clima='noite', nome='P52 todo mundo olhou pra mim',
          acao=junto(lampioes(apaga=(0.0, 0.0)), lampada(sempre(1.0)), pegas('nilo2', 'nilo', TCAM)),
          quem=dict(**cidade(('medo_c', 'medo_c2'), olha_kromo=124.6), minerador=gigante((0, B0 - 1.0), TCAM), **levadas('nilo2', 'nilo', TCAM, (0, B0 - 1.0), ('parado', 'triste')),
                    kromo=ator(em((-4.2, B0 + 7.0), para((-4.2, B0 + 7.0), (-3.6, B0 - 0.7))), cara=[(0, 'medo_c'), (125.6, 'culpa')], gestos=[g(-1), g(126.6, ombro_d=1.55, abre_d=0.0)]))),
    plano(127.69, 130.30, 'mina', [(-1.5, B0 + 3.0, 3.6), (-2.0, B0 + 3.5, 3.5)], [(-3.6, B0 + 6.5, 3.0), (-3.6, B0 + 6.5, 3.0)], (26, 30), (0, 0), 200, 1, clima='noite', nome='P53 ele me abracou',
          acao=junto(lampada(sempre(1.0)), segura('nilo2', 'e', 'minerador', 'd')),
          quem=dict(minerador=gigante((0, B0 - 1.0), TCAM, gest=[g(-1, ombro_d=0.12, abre_d=0.14)]), nilo2=ator(em((-3.6, B0 - 0.7), TCAM), cara=[(0, 'parado')], gestos=[g(-1, **PEGA_E)]),
                    nilo=ator(trilha=anda((3.6, B0 + 1.3), (-3.6, B0 + 6.1), 128.0, 129.3, TCAM), cara=[(0, 'triste'), (129.4, 'calma')], gestos=[g(-1), g(129.3, ombro_d=1.35, ombro_e=1.35, abre_d=0.2, abre_e=0.2)]),
                    kromo=ator(em((-3.6, B0 + 7.0), TCAM + PI), cara=[(0, 'culpa'), (129.5, 'choque')]))),
    plano(130.30, 132.78, 'mina', [(-3.0, B0 + 4.2, 4.0), (-3.2, B0 + 4.6, 3.9)], [(-3.6, B0 + 6.6, 3.6), (-3.6, B0 + 6.6, 3.6)], (34, 38), (0, 0), 200, 1, clima='noite', nome='P54 nosso segredo',
          acao=lampada(sempre(1.0)),
          quem=dict(nilo=ator(em((-3.6, B0 + 6.1), TCAM), cara=[(0, 'calma')], fala=(130.32, 132.64), gestos=[g(-1, ombro_d=1.35, ombro_e=1.35, abre_d=0.2, abre_e=0.2)]),
                    kromo=ator(em((-3.6, B0 + 7.0), TMINA), cara=[(0, 'choque2')], gestos=[g(-1, cab=0.35)], treme=0.02))),
    plano(132.78, 135.33, 'mina', [(0.0, B0 + 16.0, 5.0), (0.0, B0 + 13.0, 5.0)], [(0.0, B0 + 2.0, 5.0), (0.0, B0 - 4.0, 4.5)], (24, 26), (0, 0), 200, 1, clima='noite', nome='P55 de mao dada com o minerador',
          acao=junto(lampada(sempre(1.0)), segura('nilo', 'e', 'minerador', 'd')),
          quem=dict(minerador=gigante((0, B0 - 1.0), TMINA, 133.0, 135.5, (0, B0 - 10.0), gest=[g(-1, ombro_d=0.12, abre_d=0.14)]),
                    nilo=ator(em((-3.6, B0 - 1.0), TMINA), cara=[(0, 'calma')], gestos=[g(-1, **PEGA_E)]))),
    # 10. a virada -----------------------------------------------------------------------------
    plano(135.33, 137.72, 'mina', [(3.0, B0 + 15.0, 4.2), (2.4, B0 + 14.0, 4.0)], [(-1.0, B0 + 7.0, 3.6), (-1.0, B0 + 7.0, 3.6)], (24, 28), (0, 0), 240, 1, clima='manha', nome='P56 voce salvou o seu irmao',
          quem=dict(mae=ator(em((0.0, B0 + 7.0), TCAM), cara=[(0, 'choro_feliz')], fala=(135.35, 137.59), gestos=[g(-1, ombro_d=1.1, ombro_e=1.1, abre_d=0.2, abre_e=0.2, tronco=0.2)]),
                    nilo2=ator(em((0.0, B0 + 8.3), TMINA), cara=[(0, 'parado')]),
                    kromo=ator(em((-3.6, B0 + 10.0), para((-3.6, B0 + 10.0), (0, B0 + 7.0))), cara=[(0, 'culpa')]))),
    plano(137.72, 139.84, 'mina', [(-3.6, B0 + 14.0, 4.6), (-3.6, B0 + 13.0, 4.6)], [(-3.6, B0 + 10.0, 4.5), (-3.6, B0 + 10.0, 4.5)], (34, 42), (0, 0), 220, 1, clima='manha', nome='P57 nao tropecou',
          quem=dict(kromo=ator(em((-3.6, B0 + 10.0), TCAM), cara=[(0, 'culpa'), (138.9, 'severo')]))),
    plano(139.84, 141.84, 'mina', [(-0.9, B0 + 13.0, 3.6), (-0.9, B0 + 12.0, 3.4)], [(-0.9, B0 + 3.6, 2.6), (-0.9, B0 + 3.6, 2.6)], (28, 30), (0, 0), 220, 1, clima='tarde', nome='P58 a gente brigou',
          acao=lambda ctx, f, t: _controle_meio(ctx, f),
          quem=dict(kromo=ator(em((-2.4, B0 + 3.6), PI / 2), cara=[(0, 'bravo')], gestos=[g(-1, ombro_d=1.15, ombro_e=1.15, abre_d=0.0, abre_e=0.0, tronco=-0.2)]),
                    nilo=ator(em((0.6, B0 + 3.6), -PI / 2), cara=[(0, 'bravo')], gestos=[g(-1, ombro_d=1.5, ombro_e=1.5, abre_d=0.0, abre_e=0.0, tronco=-0.25)]))),
    plano(141.84, 143.16, 'mina', [(2.5, B0 + 9.5, 4.2), (2.0, B0 + 8.5, 4.0)], [(0.0, B0 + 1.6, 2.0), (0.0, B0 + 0.4, 1.6)], (28, 30), (0, 0), 200, 1, clima='tarde', nome='P59 eu empurrei ele no tunel', soco=[(142.0, 0.08)],
          acao=cai('nilo', 142.1, 142.9, -1.3, (0, -3.4, 0)),
          quem=dict(kromo=ator(trilha=[(0, 0.0, B0 + 3.6, TMINA), (141.9, 0.0, B0 + 3.6, TMINA), (142.15, 0.0, B0 + 2.6, TMINA), (145, 0.0, B0 + 2.6, TMINA)], cara=[(0, 'bravo')],
                               gestos=[g(-1, ombro_d=0.75, ombro_e=0.75, abre_d=0.0, abre_e=0.0)]),
                    nilo=ator(em((0.0, B0 + 1.2), TCAM), cara=[(0, 'bravo'), (142.1, 'choque2')], gestos=[g(-1), g(142.15, ombro_d=2.4, ombro_e=2.4, abre_d=0.6, abre_e=0.6)]))),
    plano(143.16, 147.07, 'mina', [(-3.2, B0 + 3.5, 4.4), (-3.4, B0 + 4.5, 4.4)], [(-3.0, B0 + 11.0, 4.0), (-3.0, B0 + 11.0, 4.0)], (26, 30), (0, 0), 220, 1, clima='manha', nome='P60 eu entreguei ele',
          acao=segura('nilo2', 'e', 'mae', 'd', sobe=0.2),
          quem=dict(kromo=ator(em((-3.6, B0 + 10.0), TMINA), cara=[(0, 'culpa')]),
                    mae=ator(em((0.4, B0 + 13.6), para((0.4, B0 + 13.6), (-3.6, B0 + 10.0))), cara=[(0, 'calma')], gestos=[g(-1, ombro_d=0.4)]),
                    nilo2=ator(em((-1.0, B0 + 13.0), para((-1.0, B0 + 13.0), (-3.6, B0 + 10.0))), cara=[(0, 'parado')], gestos=[g(-1, ombro_e=1.8)]))),
    # 11. o fim ---------------------------------------------------------------------------------
    plano(147.07, 150.06, 'mina', [(5.0, B0 + 14.0, 4.0), (4.0, B0 + 12.5, 3.8)], [(0.0, B0 + 2.5, 2.4), (-0.6, B0 + 4.0, 2.6)], (24, 26), (0, 0), 200, 1, clima='noite', nome='P61 me chamou na boca da mina',
          acao=junto(casas_acendem(), lampada(sempre(0.0))),
          quem=dict(nilo2=ator(em((0.0, B0 + 1.6), TCAM), cara=[(0, 'parado_sorri')], gestos=[g(-1), g(147.6, ombro_d=2.4, abre_d=0.3), g(148.0, ombro_d=1.6, abre_d=0.3), g(148.4, ombro_d=2.4, abre_d=0.3)]),
                    kromo=ator(trilha=anda((-4.0, B0 + 12.0), (-0.6, B0 + 4.0), 148.2, 150.0), cara=[(0, 'culpa')]))),
    plano(150.06, 153.31, 'mina', [(5.5, B0 + 2.4, 3.0), (5.0, B0 + 2.6, 3.0)], [(-0.2, B0 + 2.6, 2.4), (-0.2, B0 + 2.6, 2.8)], (24, 24), (0, 0), 200, 1, clima='noite', nome='P62 onde eu tropecei',
          acao=lampada(sempre(0.0)),
          quem=dict(nilo2=ator(em((0.0, B0 + 1.6), TCAM), cara=[(0, 'parado')], fala=(150.08, 152.13)),
                    kromo=ator(em((-0.6, B0 + 4.0), TMINA), cara=[(0, 'culpa'), (152.25, 'medo_c')], gestos=[g(-1), g(152.3, ombro_d=0.9, abre_d=0.0)]))),
    plano(153.31, 155.80, 'mina', [(3.0, B0 + 10.0, 4.4), (2.5, B0 + 7.5, 3.4)], [(0.0, B0 + 2.6, 2.4), (0.0, B0 - 2.0, 1.6)], (26, 24), (0, 0), 160, 1, clima='noite', nome='P63 duas maozinhas', soco=[(154.6, 0.08)],
          acao=cai('kromo', 154.65, 155.5, 1.3, (0, -5.0, -0.4)),
          quem=dict(nilo2=ator(trilha=[(0, 0.0, B0 + 4.2, TMINA), (154.3, 0.0, B0 + 4.2, TMINA), (154.65, 0.0, B0 + 3.4, TMINA), (157, 0.0, B0 + 3.4, TMINA)], cara=[(0, 'parado_sorri')],
                               gestos=[g(-1, ombro_d=1.0, ombro_e=1.0, abre_d=0.0, abre_e=0.0), g(154.6, ombro_d=1.5, ombro_e=1.5, abre_d=0.0, abre_e=0.0)]),
                    kromo=ator(em((0.0, B0 + 2.4), TMINA), cara=[(0, 'medo_c'), (154.7, 'grito2')], gestos=[g(-1), g(154.7, ombro_d=2.4, ombro_e=2.4, abre_d=0.6, abre_e=0.6)]))),
    plano(155.80, 156.50, 'mina', [(0.0, B0 + 8.0, 2.7), (0.0, B0 + 7.6, 2.7)], [(0.0, B0 + 3.4, 2.6), (0.0, B0 + 3.4, 2.6)], (38, 42), (0, 0), 120, 1, clima='noite', nome='P64 aqui',
          quem=dict(nilo2=ator(em((0.0, B0 + 3.4), TCAM), cara=[(0, 'parado_sorri')], fala=(155.84, 156.44)))),
]


for _p in H:
    if _p['clima'] in ('noite', 'noite_n'):
        _p['luz'] = max(_p['luz'], 650)


def _controle_meio(ctx, f):
    """O controle entre as mãos dos dois (os dois puxando)."""
    a, b = ctx['J'].get('kromo'), ctx['J'].get('nilo')
    o = C.OBJ.get('controle_f')
    if not a or not b or o is None:
        return
    ctx['cena'].frame_set(f)
    p = (mao(a, 'd') + mao(a, 'e') + mao(b, 'd') + mao(b, 'e')) / 4
    o.location, o.rotation_euler = p, (0, 0, PI / 2)
    M.chave(o, 'location', f)
    M.chave(o, 'rotation_euler', f)


_roda0 = M.roda


def _roda(historia, lugares):
    try:
        _roda0(historia, lugares)
    finally:
        if ERROS:
            print('CONTATO fora (quem, de): ' + ', '.join(f'{k}={v:.2f}' for k, v in ERROS.items()), flush=True)


if __name__ == '__main__':
    _roda(H, CENA)
