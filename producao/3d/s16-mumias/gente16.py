"""Os personagens do S16, o muro das múmias (22/12/2026). Múmia de blocos enrolada em faixas, cansada e triste [usuário: "eles sempre pareciam
cansados e estavam sempre tristes"], com picareta. Público infantil: nada de pele podre, osso ou sangue; só pano velho e sujo."""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, '..', 's10-labirinto'), os.path.join(AQUI, '..', 's09-ilha'), os.path.join(AQUI, '..', 's04-armario')]
import gente as G  # noqa: E402
import motor as M  # noqa: E402
from motor import B, caixa, forma, mat, prende, rv  # noqa: E402

V, L, Lg = Vector, G.L, G.Lg
G.E.CORES.update({'negro': ('#040404', '#17130f', '#4a3c30')})
rv.POSES.update({
    'cansado': rv._p(cima=30, baixo=46, iris=58, dy=18, s_dentro=170, s_fora=80, s_curva=10, s_esp=34, bw=70, btopo=20, bbase=-24, bred=0.5, dentes=0, olheira=1),
    'cansado_fala': rv._p(cima=40, baixo=48, iris=58, dy=14, s_dentro=176, s_fora=84, s_curva=10, s_esp=34, bw=72, btopo=30, bbase=40, bred=0.5, dentes=0.3, olheira=1)})

rv.POSES.update({
    'mumia_olhar': rv._p(cima=52, baixo=44, iris=74, pup=0.22, dy=10, s_dentro=150, s_fora=70, s_curva=10, s_esp=38, bw=70, btopo=20, bbase=-24, bred=0.5, dentes=0, olheira=1),
    'velho': rv._p(cima=34, baixo=40, iris=48, dy=10, s_dentro=96, s_fora=120, s_curva=10, s_esp=44, bw=90, btopo=-6, bbase=14, bred=0.5, olheira=1, ruga=1),
    'zumbi': rv._p(cima=58, baixo=50, iris=30, pup=0.9, dy=16, s_dentro=210, s_fora=60, s_curva=8, s_esp=36, bw=96, btopo=46, bbase=-46, bred=0.5, dentes=0, olheira=1, ruga=0.3)})   # zumbi triste [usuário, 23/12/2026: "A cara do zumbi não é de triste, está estranho"]; antes era careta de dentes cerrados
rv.R.CORES.update({'vermelho': ((236, 28, 18, 255), (120, 0, 0, 255), (255, 150, 120, 255)),     # múmias: olhos vermelhos ou amarelos [usuário, 22/12/2026]
                   'amarelo': ((255, 206, 20, 255), (160, 96, 0, 255), (255, 244, 150, 255))})

TONS = [('#d8ccb0', '#bfb08f', '#a8987a'), ('#cfc6b4', '#b4aa94', '#958a74'), ('#d9c9a0', '#c0ad80', '#9c8a62')]


def _panos(tons, semente):
    """Desenho de faixas enroladas: tiras quase retas, cada uma com um tom, borda clara em cima e sombra embaixo; umas cruzam na diagonal."""
    def des(im, d, W, H):
        r = random.Random(semente * 31 + W + H)
        h = W / 4.2
        y = -h * r.random()
        while y < H:
            hh, a = h * r.uniform(0.8, 1.25), r.uniform(-0.18, 0.18) * W
            cor = r.choice(tons[:2])
            d.polygon([(0, y), (W, y + a), (W, y + a + hh), (0, y + hh)], fill=cor)
            d.line((0, y + hh, W, y + a + hh), fill=tons[2], width=max(3, int(W / 60)))
            d.line((0, y + 2, W, y + a + 2), fill='#ece3cc', width=max(2, int(W / 110)))
            y += hh * r.uniform(0.72, 0.9)
        for _ in range(r.randint(0, 2)):                                 # uma faixa cruzada
            x0, y0 = r.uniform(0, W), r.uniform(0, H)
            d.line((x0 - W, y0 - W * 0.8, x0 + W, y0 + W * 0.8), fill=tons[1], width=int(h * 0.8))
            d.line((x0 - W, y0 - W * 0.8 + h * 0.42, x0 + W, y0 + W * 0.8 + h * 0.42), fill=tons[2], width=max(3, int(W / 60)))
    return des


def _face(w, h, tons, semente, F=0.32):
    return B.face(w, h, [(1, tons[0])], F, 0, semente, _panos(tons, semente))


def mumia(nome, tons=TONS[0], semente=1, porte=(1.0, 1.0, 1.06), picareta_=True, chifres_=True, pega=16):
    F = 0.32

    def membro(n):
        return lambda q: B.face(1, 2, [(1, tons[0])], F, 0, semente + n, _panos(tons, semente + n)) if q in ('frente', 'lado') else B.face(1, 1, [(1, tons[1])], F)
    J = B.corpo(nome, (0, 0, 0), _face(2, 2, tons, semente), _face(2, 2, tons, semente + 5), _face(1, 2, tons, semente + 6), _face(2, 1, tons, semente + 7),
                membro(1), membro(2), tons[1], F, 'castanho')
    # faixas em volta da cabeça, por cima e por baixo da faixa dos olhos e da boca
    bpy.context.view_layer.update()
    c = J['cabeca'].matrix_world.translation.copy()
    r = random.Random(semente)
    pano = [mat(f'pano_{nome}_{k}', t, 0.95) for k, t in enumerate(tons)]
    for k, (z, inc) in enumerate(((0.56, 0.08), (0.46, -0.12), (0.36, 0.10), (-0.40, -0.07), (-0.05, 0.62))):
        o = forma(f'{nome}_volta{k}', 'anel', c + V((0, 0, z)), pano[k % 3], (1.0, 1.0, 0.75), (inc, r.uniform(-0.1, 0.1), r.uniform(0, 6.3)),
                  major_radius=0.6 - (0.07 if z > 0.5 else 0), minor_radius=0.07, major_segments=40, minor_segments=8)
        prende(o, J['cabeca'])
    pon = caixa(f'{nome}_ponta', (0.12, 0.03, 0.55), c + V((0.45, 0.38, -0.25)), pano[1], (0.15, 0, 0.6), chanfro=0.005)
    prende(pon, J['cabeca'])
    for l, s in (('d', -1), ('e', 1)):                                   # pontas de faixa soltas nos pulsos
        o = caixa(f'{nome}_solta_{l}', (0.14, 0.03, 0.5), V((s * 1.55, 0.42, 1.9)) + J['raiz'].matrix_world.translation, pano[2], (0.25, 0, 0), chanfro=0.005)
        prende(o, J['ombro_' + l])
    if chifres_:
        chifres(J, c, semente)
    if picareta_:
        picareta(J, graus=pega)
    return G.escala(J, *porte)


def chifres(J, c, semente=1):
    """Chifres [usuário, 22/12/2026: "coloque chifres nelas"]: saem dos lados da cabeça por entre as faixas, abrem para fora e sobem
    curvando, cor de osso velho com a ponta escura. Cada múmia com um tamanho e uma curva um pouco diferentes."""
    r = random.Random(semente * 7)
    osso = mat('chifre_osso', '#cdbb94', 0.55)
    ponta = mat('chifre_ponta', '#3b2f25', 0.45)
    tam = r.uniform(0.85, 1.15)
    for s in (-1, 1):
        p = c + V((s * 0.56, 0.02, 0.30))
        d = V((s * 1.0, -0.15, -0.05)).normalized()
        raio = 0.27 * tam
        for i in range(8):
            passo = 0.19 * tam
            fim = p + d * passo
            meio = (p + fim) / 2
            m = ponta if i >= 6 else osso
            o = forma(J['nome'] + '_chifre', 'cone', meio, m, giro=d.to_track_quat('Z', 'Y').to_euler(), vertices=14,
                      radius1=raio, radius2=raio * 0.82, depth=passo * 1.08)
            prende(o, J['cabeca'])
            p, raio = fim, raio * 0.84
            ang = math.radians(r.uniform(13, 17))                          # vira para cima aos poucos
            d = (d * math.cos(ang) + V((0, 0, 1)) * math.sin(ang) + V((0, -0.08, 0))).normalized()


def picareta(J, lado='d', graus=16, esc=1.0):
    """Cabo de madeira saindo da mão para cima e para a frente; ferro curvo atravessado no alto."""
    b = J['raiz'].matrix_world.translation
    s = -1 if lado == 'd' else 1
    mao = b + V((s * 1.52, -0.62, 2.15))
    mad, fer = mat('picareta_cabo', '#6b4a2b', 0.7), mat('picareta_ferro', '#3d3f44', 0.4, metal=1.0)
    th = math.radians(graus)                                          # 16: cabo para cima (parada); 150: para a frente e para baixo (cavando)
    eixo = V((0, -math.sin(th), math.cos(th)))
    cabo = forma(J['nome'] + '_cabo', 'cilindro', mao + eixo * 1.2 * esc, mad, giro=(th, 0, 0), vertices=12, radius=0.08 * esc, depth=3.0 * esc)
    prende(cabo, J['ombro_' + lado])
    topo = mao + eixo * 2.65 * esc
    lado_y = V((0, math.cos(th), math.sin(th)))                            # perpendicular ao cabo, no plano dele
    for i in range(-3, 4):
        t = i / 3
        p = topo + lado_y * (0.24 * i * esc) - eixo * (0.12 * t * t * esc)
        o = caixa(J['nome'] + '_ferro', (0.15 * esc, 0.28 * esc, (0.19 - 0.07 * abs(t)) * esc), p, fer, (th - 0.25 * t, 0, 0), chanfro=0.02)
        prende(o, J['ombro_' + lado])


def zumbi(nome, roupa='#5b6b7a', calca='#3a3f48', pele='#7f9a7a', semente=4, porte=(1.0, 1.0, 1.0), picareta_=True, pega=16):
    """Zumbi no estilo da referência do usuário ("Zombies Chase Sounds", no Drive): pele cinza-esverdeada, cabelo escuro bagunçado,
    olho branco de pupila pequena, boca aberta com dentes, roupa desbotada rasgada e manchada."""
    F = 0.32
    r0 = random.Random(semente)

    def rasgado(cor_buraco):
        def des(im, d, W, H):
            r = random.Random(semente * 13 + W + H)
            for _ in range(r.randint(1, 3)):                                # manchas de terra, tortas e escorridas
                x, y, s_ = r.uniform(0, W), r.uniform(0, H), r.uniform(W * 0.08, W * 0.2)
                pts = [(x + s_ * math.cos(a) * r.uniform(0.5, 1.2), y + s_ * math.sin(a) * r.uniform(0.4, 1.0) + (s_ * 0.8 if math.sin(a) > 0.5 else 0))
                       for a in [k * 0.7 for k in range(9)]]
                d.polygon(pts, fill='#4a4536')
            for _ in range(r.randint(1, 3)):                                # rasgos mostrando a pele
                x, y, s_ = r.uniform(0, W), r.uniform(0, H), r.uniform(W * 0.05, W * 0.12)
                d.polygon([(x, y - s_), (x + s_ * 0.8, y), (x + s_ * 0.2, y + s_ * 1.2), (x - s_ * 0.7, y + s_ * 0.3)], fill=cor_buraco)
            for i in range(14):                                             # barra esfiapada
                x = W * i / 14
                d.polygon([(x, H), (x + W / 28, H - r.uniform(0.02, 0.09) * H), (x + W / 14, H)], fill=cor_buraco)
        return des

    def membro(cor, ate, n):
        return lambda q: B.face(1, 2, [(ate, cor), (1, pele)], F, 0, semente + n, rasgado(pele)) if q in ('frente', 'lado') else B.face(1, 1, [(1, cor if q == 'cima' else pele)], F)
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, roupa)], F, 0, semente, rasgado(pele)), f(2, 2, [(1, roupa)], F, 0, semente + 1, rasgado(pele)),
                f(1, 2, [(1, roupa)], F, 0, semente + 2, rasgado(pele)), f(2, 1, [(1, roupa)], F), membro(roupa, 0.55, 3), membro(calca, 0.92, 4), pele, F, 'castanho')
    (G.espetado if r0.random() < 0.5 else G.tigela)(J, 'negro')
    if picareta_:
        picareta(J, graus=pega)
    return G.escala(J, *porte)


def gigante(nome, base='mumia', semente=9, ferramenta='mao', pega=16):
    """Gigante do meio da horda [usuário, 22/12/2026: "é só fazer o boneco maior e um pouco mais forte, com uma ferramenta maior nas costas
    ou sendo segurada na mão"]: o mesmo boneco com ombros e braços mais grossos, 1,35 vez mais alto (2,30 m contra 1,70 m), e uma
    picareta enorme na mão ou uma marreta nas costas. Altura: 4 m (mudou em 22/12/2026; antes 2,30 m)."""
    if base == 'mumia':
        tons = TONS[semente % 3]
        J = mumia(nome, tons, semente, (1, 1, 1), picareta_=False)
        cor, des = tons[0], _panos(tons, semente + 20)
    else:
        J = zumbi(nome, '#4b5a3c', '#2e3238', '#7a9474', semente, picareta_=False)
        cor, des = '#4b5a3c', None
    for l, x in (('d', -1), ('e', 1)):
        L.peca(J, 'ombrao_' + l, (1.2, 1.22, 0.75), (x * 1.55, 0, 3.72), cor, 'ombro_' + l, des, redondo=0.2)
        L.peca(J, 'braco_g_' + l, (1.12, 1.14, 1.1), (x * 1.55, 0, 2.75), cor, 'ombro_' + l, des, redondo=0.18)
    b = J['raiz'].matrix_world.translation
    mad, fer = mat('picareta_cabo', '#6b4a2b', 0.7), mat('picareta_ferro', '#3d3f44', 0.4, metal=1.0)
    if ferramenta == 'mao':                                                 # picareta enorme na mão
        picareta(J, graus=pega, esc=1.7)
    else:                                                                   # marreta enorme atravessada nas costas
        cabo = forma(nome + '_marreta_cabo', 'cilindro', b + V((0, 0.75, 3.1)), mad, giro=(0, math.radians(50), 0), vertices=12, radius=0.12, depth=4.6)
        prende(cabo, J['tronco'])
        cab = caixa(nome + '_marreta', (1.2, 0.9, 0.9), b + V((1.55, 0.75, 4.55)), fer, (0, math.radians(50), 0), chanfro=0.08)
        prende(cab, J['tronco'])
    return G.escala(J, 2.45, 2.4, 2.35)                               # 4 m contra 1,70 m dos comuns [usuário, 22/12/2026: "faça os nossos bonecos gigantes com 4 metros"]


def radio(J, lado='e'):
    """O rádio do Kromo [história do S16: "eu aviso todo mundo de lá por um rádio"]: rádio comunicador preto e amarelo, com antena e
    luzinha verde, na mão; o braço sobe até o lado da boca."""
    b = J['raiz'].matrix_world.translation
    s = 1 if lado == 'e' else -1
    om = J['ombro_' + lado]
    corpo = caixa(J['nome'] + '_radio', (0.42, 0.26, 0.85), b + V((s * 1.52, -0.55, 1.95)), mat('radio_preto', '#1b1c20', 0.45), chanfro=0.06)
    prende(corpo, om)
    faixa = caixa(J['nome'] + '_radio_f', (0.44, 0.27, 0.22), b + V((s * 1.52, -0.55, 2.2)), mat('radio_amarelo', '#f2c230', 0.4), chanfro=0.03)
    prende(faixa, om)
    ant = forma(J['nome'] + '_antena', 'cilindro', b + V((s * 1.62, -0.55, 2.7)), mat('radio_preto', '#1b1c20', 0.45), vertices=8, radius=0.045, depth=0.7)
    prende(ant, om)
    luz = forma(J['nome'] + '_radio_luz', 'esfera', b + V((s * 1.44, -0.69, 2.32)), mat('radio_luz', '#3dff6a', 0.3, emissao=3.0), radius=0.05, segments=10, ring_count=6)
    prende(luz, om)
    om.rotation_euler.x = math.radians(-118)                           # o braço sobe e traz o rádio para perto da boca
    om.rotation_euler.z = math.radians(-s * 28)
    return J


def _barba(J, cor='prata'):
    """Barba branca comprida, até o meio do peito (o homem de 500 anos)."""
    import elenco
    h = elenco.E.Malha(77, 0.15, 0.55)
    r = h.r
    for i in range(15):
        u = i / 14 - 0.5
        x0 = u * 0.7
        comp = 1.25 - abs(u) * 0.9 + r.uniform(-0.08, 0.08)
        h.tufo([(x0, -0.60, -0.22), (x0 * 1.05, -0.70, -0.45), (x0 * 0.8, -0.74, -0.45 - comp * 0.6), (x0 * 0.45 + r.uniform(-0.03, 0.03), -0.72, -0.45 - comp)],
               0.11, 2, 0.03, ponta=1.8, inicio=0.3, raiz=0.7, centro=(0, 0, -0.1))
    elenco._fecha(J, h, cor, '_barba')


def _bordado(im, d, W, H):
    """Barra dourada e uma faixa no meio do manto."""
    d.rectangle((W * 0.42, 0, W * 0.58, H), fill='#e2b23a')
    for y in (0.08, 0.92):
        d.rectangle((0, H * (y - 0.03), W, H * (y + 0.03)), fill='#e2b23a')


def rico(nome, manto='#8e1e2a', pele='#e0b08a'):
    """O homem mais rico da cidade, que vive 500 anos por causa da joia [história do S16]: careca com os lados grisalhos, bigodão e barba
    branca comprida, manto vermelho com bordado dourado, coroa e anéis. Rosto bem velho (olheira e rugas)."""
    F = 0.32
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, manto)], F, 0, 3, _bordado), f(2, 2, [(1, manto)], F), f(1, 2, [(1, manto)], F), f(2, 1, [(1, manto)], F),
                B._membro([(0.85, manto), (1, pele)], manto, pele, F), B._membro([(1, manto)], manto, '#5a3a1a', F), pele, F, 'castanho')
    import elenco
    elenco.calvo_com_bigode(J, 'prata')
    _barba(J, 'prata')
    L.peca(J, 'capa', (2.3, 0.18, 3.3), (0, 0.6, 2.45), '#5e1018', redondo=0.06)            # a capa caindo nas costas
    L.peca(J, 'gola', (2.35, 1.3, 0.35), (0, 0, 3.95), '#e2b23a', redondo=0.12)
    bpy.context.view_layer.update()
    c = J['cabeca'].matrix_world.translation
    ouro = mat('ouro_coroa', '#f0c040', 0.25, metal=1.0)
    aro = forma(nome + '_coroa', 'cilindro', c + V((0, 0, 0.62)), ouro, vertices=24, radius=0.56, depth=0.28)
    prende(aro, J['cabeca'])
    for k in range(6):                                                  # as pontas da coroa, com uma pedra em cada
        a_ = 2 * math.pi * k / 6
        ponta = forma(nome + '_ponta', 'cone', c + V((math.cos(a_) * 0.5, math.sin(a_) * 0.5, 0.88)), ouro, vertices=4, radius1=0.12, radius2=0.0, depth=0.32)
        prende(ponta, J['cabeca'])
        pedra = forma(nome + '_pedra', 'esfera', c + V((math.cos(a_) * 0.57, math.sin(a_) * 0.57, 0.62)), mat('rubi', '#d81030', 0.1), radius=0.06, segments=10, ring_count=6)
        prende(pedra, J['cabeca'])
    b = J['raiz'].matrix_world.translation
    for l, s_ in (('d', -1), ('e', 1)):                                 # anéis de ouro nas mãos
        anel = forma(nome + '_anel', 'anel', b + V((s_ * 1.52, 0, 2.25)), ouro, major_radius=0.52, minor_radius=0.05, major_segments=20, minor_segments=6)
        prende(anel, J['ombro_' + l])
    return J


def conselheiro(nome):
    """Quem conversa com o rico na sala (o Kromo escuta escondido): túnica azul-escura com faixa dourada, turbante branco."""
    F, tun, pele = 0.32, '#23305a', '#c98a5a'
    f = B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, tun)], F, 0, 4, _bordado), f(2, 2, [(1, tun)], F), f(1, 2, [(1, tun)], F), f(2, 1, [(1, tun)], F),
                B._membro([(0.85, tun), (1, pele)], tun, pele, F), B._membro([(0.9, tun), (1, '#3c2414')], tun, '#3c2414', F), pele, F, 'castanho')
    bpy.context.view_layer.update()
    c = J['cabeca'].matrix_world.translation
    for k, (z, rr) in enumerate(((0.45, 0.66), (0.62, 0.6), (0.78, 0.48))):
        o = forma(nome + f'_turbante{k}', 'anel', c + V((0, 0, z)), mat('turbante', '#f1ebdd', 0.9), major_radius=rr - 0.12, minor_radius=0.15, major_segments=24, minor_segments=8)
        prende(o, J['cabeca'])
    return J


M.MODELO.update({'mumia1': ('vermelho', ('classico', 'classica')), 'mumia2': ('amarelo', ('classico', 'classica')), 'mumia3': ('vermelho', ('classico', 'classica')),
                 'zumbi1': ('castanho', ('classico', 'classica')), 'zumbi2': ('castanho', ('classico', 'classica')),
                 'gigante_m': ('amarelo', ('classico', 'classica')), 'gigante_z': ('castanho', ('classico', 'classica')),
                 'rico': ('castanho', ('classico', 'classica')), 'conselheiro': ('castanho', ('classico', 'classica'))})
Lg.QUEM.update({
    'mumia1': lambda nome: mumia(nome, TONS[0], 1),
    'mumia2': lambda nome: mumia(nome, TONS[1], 2, (1.1, 1.05, 1.12)),
    'mumia3': lambda nome: mumia(nome, TONS[2], 3, (0.95, 1.0, 0.98)),
    'zumbi1': lambda nome: zumbi(nome, '#5b6b7a', '#3a3f48', '#7f9a7a', 4),
    'zumbi2': lambda nome: zumbi(nome, '#7a6a52', '#2f3a4a', '#8aa088', 5, (1.05, 1.0, 1.03)),
    'gigante_m': lambda nome: gigante(nome, 'mumia', 9, 'mao'),
    'gigante_z': lambda nome: gigante(nome, 'zumbi', 6, 'costas'),
    'rico': rico, 'conselheiro': conselheiro})


def anima_cava(J, fase=0, batida=36, ciclos=40, lean=7.0):
    """Picaretada de verdade na parede [usuário, 23/12/2026: "Os zumbis e mumias não cavam a parede"]: os dois braços sobem por cima da
    cabeça (devagar), descem rápido até a picareta bater na pedra (quadro `fase` + k*batida), tremem no tranco e voltam a subir.
    O tronco inclina para a frente na batida e para trás no alto. Devolve a lista dos quadros de batida."""
    bate = []
    for l in ('d', 'e'):
        J['ombro_' + l].rotation_mode = 'XYZ'
    tr = J['tronco']
    tr.rotation_mode = 'XYZ'
    for ciclo in range(-1, ciclos):
        f0 = ciclo * batida + fase
        bate.append(f0)
        for df, ang, inc in ((0, -64, lean), (3, -58, lean * 0.8), (6, -66, lean * 0.6), (int(batida * 0.62), -192, -lean * 0.5),
                             (int(batida * 0.8), -196, -lean * 0.6), (batida, -64, lean)):
            for l in ('d', 'e'):
                J['ombro_' + l].rotation_euler.x = math.radians(ang + (0 if l == 'd' else 6))
                J['ombro_' + l].keyframe_insert('rotation_euler', index=0, frame=f0 + df)
            tr.rotation_euler.x = math.radians(inc)
            tr.keyframe_insert('rotation_euler', index=0, frame=f0 + df)
    return bate
