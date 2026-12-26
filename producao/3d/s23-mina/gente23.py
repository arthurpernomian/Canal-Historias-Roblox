"""Os personagens do Short S23 ("Os dois do Nilo"). História: roteiros/s23-os-dois-do-nilo/historia.md. O Kromo já existe.

- Nilo, 6 anos, metade do tamanho do Kromo [narração: "Ele é da metade do meu tamanho"], moletom vermelho largo, boné amarelo de aba para a frente.
  Dois iguais: 'nilo' (o de verdade, o que vai para o túnel no fim) e 'nilo2'; nos planos da mina os dois estão sem boné (a mãe está com ele).
- Juca da padaria: o 'juca' loiro de óculos azuis (gente.py), menor; dois iguais.
- Dona Rosa: a avó elegante ('cida') com avental de padeira.
- A mãe: 'mae_kromo'. O pai: camisa xadrez vinho de mineiro, colete jeans, botina. Um mineiro de capacete (o que fica cego).
- A cidade: 28 pessoas de roupas e cabelos variados, no estilo dos avatares do Roblox (jaqueta de time, moletom, cardigã).
- O Minerador: duas vezes a altura de um adulto [historia.md], braços compridos demais (vale da estranheza), macacão velho e rasgado com
  remendos, suspensório, luvas de couro, botas pesadas; o capacete amarelo arranhado com uma lanterna enorme; no lugar do rosto, só a luz
  branca [narração: "ninguém nunca viu o rosto dele, porque a lanterna cega quem olha"].
Regras: topete e camiseta verde só do Kromo; roupa com volume; cabelo natural.
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's20-portas')]
import gente20 as G20  # noqa: E402
import motor as M  # noqa: E402
from motor import B, forma, mat, prende, rv  # noqa: E402

V, PI = Vector, math.pi
G, G10, L, menina = G20.G, G20.G10, G20.L, G20.menina
Lg = G.Lg
FX = PI / 2

ESC_NILO = 0.56            # metade do Kromo
ESC_ADULTO = 1.16
ESC_MINERADOR = 2.3        # duas vezes um adulto (1,16 x 2 = 2,32)
BRACO_MINERADOR = 1.55     # braço comprido demais (o vale da estranheza)

rv.POSES.update({
    # o olhar parado do falso: olho aberto demais, íris pequena e fixa, boca reta, sem piscar de verdade
    'parado': rv._p(cima=120, baixo=112, larg=104, iris=30, pup=0.66, s_dentro=110, s_fora=110, s_curva=4, bw=48, btopo=4, bbase=0, dentes=0),
    'parado_sorri': rv._p(cima=118, baixo=104, larg=104, iris=28, pup=0.68, s_dentro=110, s_fora=118, s_curva=8, bw=86, btopo=-14, bbase=22, dentes=0),
    'chama': rv._p(cima=120, baixo=90, iris=50, dy=-10, s_dentro=200, s_fora=120, s_curva=18, bw=120, btopo=20, bbase=150, bred=0.5, lingua=0.6, lagrima=0.6),
    'culpa': rv._p(cima=46, baixo=52, iris=46, dx=-30, dy=18, s_dentro=176, s_fora=90, s_curva=10, s_esp=30, bw=52, btopo=10, bbase=-10, suor=0.5),
})


def _gorro_lanterna(J, cor='#e8b72a', lamp=0.42, luz_cap=True, nome_luz=None, cego=False):
    """Capacete de mineiro de verdade: casco abaulado com friso no meio, aba toda em volta, suporte e a lanterna redonda com vidro e refletor."""
    nome = J['nome']

    def f(c):
        cs = mat('plast_capacete' + cor, cor, 0.42)
        o = forma(nome + '_capacete', 'esfera', c + V((0, 0, 0.40)), cs, (1.06, 1.12, 0.86), radius=0.80, segments=48, ring_count=24)
        for v in o.data.vertices:
            v.co.z = max(v.co.z, -0.05)
        forma(nome + '_cap_friso', 'cilindro', c + V((0, 0, 0.92)), cs, (0.16, 1.18, 0.30), giro=(0, 0, 0), vertices=24, radius=0.8, depth=0.5)
        forma(nome + '_cap_aba', 'cilindro', c + V((0, 0, 0.36)), cs, (1.20, 1.30, 1.0), vertices=48, radius=0.84, depth=0.07)
        forma(nome + '_cap_sup', 'cilindro', c + V((0, -0.86, 0.66)), mat('metal_suporte', '#5d5f66', 0.35, metal=1.0), giro=(FX, 0, 0), vertices=24, radius=0.18, depth=0.16)
        forma(nome + '_lamp_corpo', 'cilindro', c + V((0, -0.98, 0.66)), mat('metal_lamp', '#7a7d84', 0.3, metal=1.0), giro=(FX, 0, 0), vertices=32, radius=lamp, depth=0.22)
        forma(nome + '_lamp_aro', 'anel', c + V((0, -1.09, 0.66)), mat('metal_lamp_aro', '#b9bcc4', 0.25, metal=1.0), giro=(FX, 0, 0), major_radius=lamp, minor_radius=0.05, major_segments=40, minor_segments=8)
        forma(nome + '_lamp_vidro', 'cilindro', c + V((0, -1.10, 0.66)), mat('vidro_lamp_acesa' if luz_cap else 'vidro_lamp_apagada', '#fff7e0' if luz_cap else '#b8b2a0', 0.1, emissao=40.0 if luz_cap else 0.0), giro=(FX, 0, 0), vertices=32, radius=lamp * 0.86, depth=0.03)
        forma(nome + '_cap_correia', 'anel', c + V((0, 0.05, 0.30)), mat('couro_correia', '#3a2a1c', 0.7), (1.08, 1.14, 0.4), major_radius=0.78, minor_radius=0.04, major_segments=40, minor_segments=8)
        if cego:
            # no lugar do rosto, só luz: um disco que ofusca e um halo largo, macio
            # embaixo da aba, onde seria o rosto: só breu (ninguém nunca viu); quem olha só vê a lanterna
            forma(nome + '_breu', 'cilindro', c + V((0, -0.60, -0.08)), mat('breu_rosto', '#000000', 1.0), giro=(FX, 0, 0), vertices=48, radius=0.60, depth=0.03)
    G.na_cabeca(J, f)
    if luz_cap:
        d = bpy.data.lights.new((nome_luz or nome) + '_facho', 'SPOT')
        d.energy, d.spot_size, d.spot_blend, d.color, d.shadow_soft_size = 1800.0, math.radians(38), 0.35, (1.0, 0.96, 0.86), 0.2
        d.volume_factor = 0.6
        o = bpy.data.objects.new((nome_luz or nome) + '_facho', d)
        bpy.context.scene.collection.objects.link(o)
        c = J['cabeca'].matrix_world.translation
        o.location = c + V((0, -1.2, 0.66))
        o.rotation_euler = (FX + 0.18, 0, 0)          # para a frente (-Y) e um pouco para baixo
        prende(o, J['cabeca'])
        J['facho'] = o


def nilo(nome, com_bone=True):
    """6 anos, moletom vermelho oversized com capuz caído e bolso canguru, jogger cinza, tênis branco grosso, boné amarelo (o boné da mina)."""
    F, ve, ve2, pele, ca = 0.32, '#d8342c', '#a8221c', '#e8b48c', '#4a4c58'
    J = G._tronco(nome, ve, F, pele, B._membro([(0.90, ve), (1, pele)], ve, pele, F), B._membro([(0.88, ca), (1, '#f7f5f3')], ca, '#f7f5f3', F))
    G.espetado(J, 'castanho')
    L.peca(J, 'moletom', (2.12, 1.20, 2.08), (0, 0, 3.02), ve, redondo=0.12)
    L.peca(J, 'barra_mol', (2.14, 1.22, 0.20), (0, 0, 2.00), ve2, redondo=0.07)
    L.peca(J, 'capuz', (1.40, 0.55, 0.55), (0, 0.62, 3.98), ve, redondo=0.24)
    L.peca(J, 'bolso', (1.20, 0.09, 0.56), (0, -0.66, 2.48), ve2, redondo=0.06)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'manga_m_' + l, (1.12, 1.16, 1.66), (s * 1.516, 0, 3.12), ve, 'ombro_' + l, redondo=0.10)
        L.peca(J, 'punho_m_' + l, (1.10, 1.14, 0.22), (s * 1.516, 0, 2.22), ve2, 'ombro_' + l, redondo=0.06)
        L.peca(J, 'jog_' + l, (1.08, 1.16, 1.62), (s * 0.516, 0, 1.32), ca, 'quadril_' + l, redondo=0.08)
        L.peca(J, 'punho_j_' + l, (1.06, 1.14, 0.18), (s * 0.516, 0, 0.60), '#33343c', 'quadril_' + l, redondo=0.05)
    L.calcado(J, '#f7f5f3', '#d8d2c4', 0.50, (200, 200, 205))
    if com_bone:
        G.bone(J, '#f2c02a', '#c8901a')
    J = G.escala(J, ESC_NILO)

    def sardas(c):
        for s in (-1, 1):
            forma(nome + '_boch', 'esfera', c + V((s * 0.42, -0.50, -0.18)), mat('pele_boch_n', '#f39a86', 0.6), (1, 0.5, 0.8), radius=0.12, segments=16, ring_count=10)
    G.na_cabeca(J, sardas)
    return J


def juca(nome):
    return G.escala(Lg.QUEM['juca'](nome=nome), 0.62)


def rosa(nome):
    """A dona Rosa, padeira: a avó do cardigã e o avental branco de padaria por cima."""
    J = Lg.QUEM['cida'](nome=nome)
    L.peca(J, 'avental', (1.60, 0.10, 1.4), (0, -0.60, 3.0), '#f6f1e6', redondo=0.05)
    L.peca(J, 'avental_s', (2.00, 0.12, 1.3), (0, -0.64, 1.62), '#f6f1e6', redondo=0.05)
    L.peca(J, 'avental_bolso', (0.9, 0.06, 0.5), (0, -0.70, 1.9), '#e8dfcc', redondo=0.03)
    return J


def pai(nome):
    """O pai: camisa de flanela vinho com xadrez, colete jeans, calça de trabalho marrom, botina, barba curta."""
    F, vi, pele, ca = 0.32, '#7a2a30', '#d9a07a', '#5a4632'
    J = G._tronco(nome, vi, F, pele, B._membro([(0.85, vi), (1, pele)], vi, pele, F), B._membro([(0.86, ca), (1, '#3a2a1c')], ca, '#3a2a1c', F), desenho=G._xadrez)
    G10.curto(J, 'castanho')
    L.peca(J, 'colete', (2.10, 1.18, 1.95), (0, 0, 3.05), '#4a6a9e', desenho=G._jeans, redondo=0.07)
    L.peca(J, 'colete_abre', (0.30, 0.06, 1.9), (0, -0.62, 3.05), vi, redondo=0.02)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'calca_' + l, (1.10, 1.20, 1.62), (s * 0.516, 0, 1.32), ca, 'quadril_' + l, redondo=0.08)
    L.calcado(J, '#3a2a1c', '#1e140c', 0.75)

    def barba(c):
        forma(nome + '_barba', 'esfera', c + V((0, -0.42, -0.42)), mat('cabelo_barba', '#3a2618', 0.8), (1.0, 0.6, 0.55), radius=0.55, segments=24, ring_count=12)
    G.na_cabeca(J, barba)
    return G.escala(J, ESC_ADULTO)


def mineiro(nome):
    """Um mineiro: macacão azul de trabalho, capacete com lanterna (apagada), luvas."""
    J = G10.colega(nome, '#3a5a8a', '#2c3e5e', G10.curto, 'negro', '#c98a5a')
    _gorro_lanterna(J, '#e0a82a', 0.30, luz_cap=False)
    return G.escala(J, ESC_ADULTO)


def mae(nome):
    return G.escala(Lg.QUEM['mae_kromo'](nome=nome), 1.08)


# ---------------------------------------------------------------- o Minerador

def _rasgos(im, d, W, H):
    """O macacão velho: manchas de terra, rasgos escuros com fiapos e costuras de remendo."""
    r = random.Random(23)
    for _ in range(26):
        x, y, rr = r.uniform(0, W), r.uniform(0, H), r.uniform(12, 48)
        d.ellipse((x - rr, y - rr * 0.7, x + rr, y + rr * 0.7), fill=(58, 50, 40))
    for _ in range(9):
        x, y = r.uniform(0.1, 0.9) * W, r.uniform(0.1, 0.9) * H
        w, h = r.uniform(30, 70), r.uniform(10, 22)
        d.polygon([(x - w, y), (x - w * 0.3, y - h), (x + w, y - h * 0.2), (x + w * 0.2, y + h)], fill=(14, 12, 10))
        for k in range(6):
            a = r.uniform(0, 2 * math.pi)
            d.line((x, y, x + math.cos(a) * w * 0.9, y + math.sin(a) * h * 1.6), fill=(150, 140, 118), width=2)


def minerador(nome):
    """Duas vezes um adulto, braços compridos demais; macacão velho rasgado; o capacete com a lanterna enorme no lugar do rosto."""
    F, mc, mc2, luva, bota = 0.32, '#5d6a74', '#46515a', '#6a4a2a', '#2a2420'
    pele = '#8a7a6a'
    J = G._tronco(nome, mc, F, pele, B._membro([(0.70, mc), (1, luva)], mc, luva, F), B._membro([(0.80, mc), (1, bota)], mc, bota, F), desenho=_rasgos)
    L.peca(J, 'macacao', (2.14, 1.22, 2.10), (0, 0, 3.02), mc, desenho=_rasgos, redondo=0.08)
    L.peca(J, 'peitilho', (1.30, 0.10, 1.00), (0, -0.66, 3.40), mc2, redondo=0.04)
    L.peca(J, 'bolso_peito', (0.60, 0.06, 0.48), (0.25, -0.72, 3.45), '#3c464e', redondo=0.03)
    for s in (-1, 1):
        L.peca(J, f'susp{s}', (0.22, 1.26, 0.20), (s * 0.55, 0, 3.98), '#2a2420', redondo=0.04)
        L.peca(J, f'susp_f{s}', (0.22, 0.08, 1.0), (s * 0.55, -0.66, 3.50), '#2a2420', redondo=0.03)
        L.botao(J, (s * 0.55, -0.72, 3.02), 0.08, '#9a8a6a')
        L.peca(J, f'remendo{s}', (0.55, 0.06, 0.50), (s * 0.62, -0.64, 2.35 + 0.3 * s), ('#7a6a4a', '#4a5a3a')[s > 0], redondo=0.03)
    for l, s in (('d', -1), ('e', 1)):
        L.peca(J, 'manga_' + l, (1.12, 1.18, 1.40), (s * 1.516, 0, 3.25), mc, 'ombro_' + l, redondo=0.08)
        L.peca(J, 'luva_' + l, (1.14, 1.20, 0.70), (s * 1.516, 0, 1.85), luva, 'ombro_' + l, redondo=0.10)
        L.peca(J, 'perna_m_' + l, (1.12, 1.22, 1.62), (s * 0.516, 0, 1.40), mc, 'quadril_' + l, _rasgos, 0.08)
        L.peca(J, 'bota_' + l, (1.18, 1.40, 0.75), (s * 0.516, -0.08, 0.38), bota, 'quadril_' + l, redondo=0.10)
    _gorro_lanterna(J, '#c9a23a', 0.46, luz_cap=True, cego=True)
    for l in 'de':
        J['ombro_' + l].scale = (1.0, 1.0, BRACO_MINERADOR)
    return G.escala(J, ESC_MINERADOR, ESC_MINERADOR * 0.95, ESC_MINERADOR)


# ---------------------------------------------------------------- a cidade

_PELES = ('#f1c7a5', '#e8a878', '#c98a5a', '#a86a42', '#7a4a2c', '#f6d2b8', '#d99a6c')
_HOMENS = [('#e2483a', '#2c3650', 'curto', 'castanho'), ('#3f7ab3', '#3a3a44', 'tigela', 'negro'), ('#f08a2a', '#34405c', 'curto', 'loiro'),
           ('#7a5ad8', '#2a2a30', 'espetado', 'chocolate'), ('#e9e9ee', '#1f2f6a', 'curto', 'negro'), ('#2ab0c8', '#4a3a2c', 'curto', 'chocolate'),
           ('#d8c22a', '#2c3650', 'tigela', 'castanho'), ('#c83a7a', '#34343c', 'curto', 'noite'), ('#8a5a2a', '#3a3d5c', 'espetado', 'loiro'),
           ('#1f4fa8', '#7a5a34', 'curto', 'castgris'), ('#5a3a6a', '#2c2c34', 'curto', 'castgris'), ('#b0402a', '#3a3a44', 'tigela', 'negro')]
_MULHERES = [('chocolate', '#7fd0a0', '#3a9a6a', '#2c3a4a', '#ff6a6a'), ('negro', '#f6a85a', '#d0783a', '#3a2c2c', '#3a7ae8'), ('loiro', '#ff9ac0', '#e06a98', '#3a3560', '#ffd23a'),
             ('castanho', '#8ac0f6', '#4a88d0', '#2a3050', '#ff8a3a'), ('noite', '#f6e07a', '#d0b03a', '#3a3a3a', '#d8283e'), ('chocolate', '#c0a0f0', '#8a60d0', '#2c2a4a', '#3ad8a8'),
             ('castanho', '#f07a7a', '#c04a4a', '#30303a', '#fbf2e0'), ('loiro', '#7ae0e0', '#3aa8b0', '#2a3a48', '#ff7aa8'), ('negro', '#f0f0f0', '#9aa0b0', '#2a2a3a', '#e84a3a'),
             ('castanho', '#e0b080', '#b08050', '#3a2c20', '#7a2a30')]
_CAB = {'curto': G10.curto, 'tigela': G.tigela, 'espetado': G.espetado}
CIDADE = []
QUEM = {}
for _k, _m in enumerate(_HOMENS):
    _e = ESC_ADULTO if _k < 9 else 0.72                      # 9 homens e 3 meninos
    QUEM[f'h{_k}'] = (lambda m, pe, e: (lambda nome: G.escala(G10.colega(nome, m[0], m[1], _CAB[m[2]], m[3], pe), e)))(_m, _PELES[_k % len(_PELES)], _e)
    CIDADE.append(f'h{_k}')
for _k, _m in enumerate(_MULHERES):
    _e = 1.10 if _k < 7 else 0.70                            # 7 mulheres e 3 meninas
    QUEM[f'm{_k}'] = (lambda m, e: (lambda nome: G.escala(G10.aluna(nome, G10.liso_franja, m[0], m[1], m[2], m[3], m[4]), e)))(_m, _e)
    M.MODELO[f'm{_k}'] = ('castanho', ('suave', 'suave'))
    CIDADE.append(f'm{_k}')
for _n, _f in (('bento', lambda nome: G.escala(G.bento(nome), 1.05)), ('marcao', lambda nome: G.escala(G.marcao(nome), 1.12)), ('prefeito', lambda nome: G.escala(G.prefeito(nome), 1.10)),
               ('tito', lambda nome: G.escala(G.tito(nome), 0.75)), ('viz_cida', lambda nome: G.escala(Lg.QUEM['mae_ana'](nome=nome), 1.08)),
               ('parque', lambda nome: G.escala(G.parque(nome), 1.10))):
    QUEM[_n] = _f
    CIDADE.append(_n)
M.MODELO['viz_cida'] = ('castanho', ('suave', 'suave'))

QUEM.update({
    'kromo': Lg.QUEM['kromo'],
    'nilo': lambda nome: nilo(nome, True), 'nilo_sb': lambda nome: nilo(nome, False), 'nilo2': lambda nome: nilo(nome, False),
    'nilo_cama': lambda nome: nilo(nome, False),
    'juca': juca, 'juca2': juca, 'rosa': rosa, 'mae': mae, 'pai': pai, 'mineiro': mineiro, 'minerador': minerador,
    'cr': lambda nome: G.escala(G10.colega(nome, '#3a7ae8', '#34405c', G10.curto, 'castanho', '#e8b48c'), 0.58),
    'cr2': lambda nome: G.escala(G10.colega(nome, '#3a7ae8', '#34405c', G10.curto, 'castanho', '#e8b48c'), 0.58),
    'mae_cr': lambda nome: G.escala(Lg.QUEM['mae_ana'](nome=nome), 1.08),
})
for n in QUEM:
    M.MODELO.setdefault(n, ('castanho', ('classico', 'classica')))
for n in ('mae', 'rosa', 'mae_cr'):
    M.MODELO[n] = ('castanho', ('suave', 'suave'))
M.MODELO['kromo'] = ('azul', ('classico', 'classica'))
