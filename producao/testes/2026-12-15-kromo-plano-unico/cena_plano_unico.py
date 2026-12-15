"""Teste "plano único" (15/12/2026): o mesmo trecho do S04 do teste R6 (29 s, do "Então…" até "…segunda"),
agora SEM CORTES, com os bonecos na base definitiva e o Kromo novo (só no 3D).

Pedido do usuário: "O mais importante é a expressão dos personagens, movimentação da camera, quero um vídeo sem
cortes, movimentos fluidos, ritmo da edição."
- Uma câmera só, num caminho em curva contínua (Hermite com tangentes de Catmull-Rom no tempo: sem trancos de
  velocidade), com o foco acompanhando o alvo e um tremor leve de mão.
- O ritmo sem cortes vem de empurrões rápidos de zoom nas palavras fortes (Calma, cancelada, Clec, apagou,
  alarme, segunda), dos efeitos e da legenda (o montar.py do teste R6, sem mudança).
- Os bonecos piscam a cada 2,5 a 4 s; o Kromo mexe a boca pelo volume da voz quando fala para a câmera.
- O cenário é o do teste R6 (cena_s04_armario.py), com um furo na parede para a câmera voar pela ventilação.

Uso: blender -b --python cena_plano_unico.py -- SAIDA_DIR [--previa] [--quadros 1-870 | --tempos 0.5,3.6]
"""
import argparse
import math
import os
import random
import subprocess
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import estilo  # noqa: E402

estilo.instalar()                      # antes de importar a cena: ela pega o bloco e os materiais novos
import boneco  # noqa: E402
import kromo_novo  # noqa: E402
import personagens  # noqa: E402

sys.path.insert(0, os.path.join(AQUI, '..', '2026-12-15-kromo-r6'))
import cena_s04_armario as cs  # noqa: E402

r6 = estilo.r6
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
VOZ = os.path.join(RAIZ, 'roteiros', 's04-preso-no-armario', 'narracao', '01-inteira', 'narracao-bruta.mp3')
T0_VOZ = 48.2
DUR = 29.0
QPS = 60
N = round(DUR * QPS)
FX, FR = math.radians(90), math.pi          # olhando para +X / para +Y
CAD = Vector((-7.62, cs.PORTA_Y0 - 0.1, 3.95))

# ---------------------------------------------------------------- trilhas dos personagens (sem teletransporte:
# no teste R6 eles pulavam de lugar escondidos pelos cortes; aqui tudo anda)

KROMO = [(0.0, -4.2, -10.5, FR), (1.65, -4.2, -3.0, FR), (2.45, -4.2, -3.0, FR), (2.9, -7.6, -1.0, math.radians(-120)),
         (3.2, -11.0, -1.2, math.radians(-100)), (3.55, -12.5, -1.2, FX), (11.7, -12.5, -1.2, FX),
         (12.8, -10.4, -2.0, FX), (20.35, -10.4, -2.0, FX), (20.85, -13.0, -0.9, FX)]
NINA = [(0.0, -6.0, -11.0, FR), (1.65, -6.0, -3.2, FR), (1.95, -6.0, -3.2, FR), (2.35, -7.5, -0.6, math.radians(-110)),
        (2.8, -11.0, 1.0, math.radians(-95)), (3.3, -13.5, 1.2, FX), (11.9, -13.5, 1.2, FX),
        (12.9, -10.6, -0.8, FX), (20.35, -10.6, -0.8, FX), (20.85, -13.0, 0.9, FX)]
PROF = [(13.6, 2.0, 6.0, 0.0), (16.2, 2.0, -9.5, 0.0)]
GER = [(18.0, -4.6, -14.0, FR), (20.15, -5.6, -2.0, FR), (20.3, -5.6, -2.0, -math.pi / 2),
       (20.75, -5.9, -1.9, -math.pi / 2), (22.6, -5.9, -1.9, -math.pi / 2), (23.0, -4.6, -3.6, 0.0),
       (27.5, -4.6, -22.0, 0.0)]


def pos(trilha, t, z=0.0):
    x, y, _ = cs.trilha(t, trilha)
    return Vector((x, y, z))


def meio(t):
    return (pos(KROMO, t) + pos(NINA, t)) / 2


# ---------------------------------------------------------------- a câmera: chaves (tempo, posição, alvo, lente)

def chaves_camera():
    C = []
    for t in (0.0, 0.8, 1.6):                                    # segue os dois na ponta do pé, por trás e de cima
        m = meio(t)
        C.append((t, m + Vector((0.4, -6.8, 6.0)), m + Vector((-0.3, 5.0, 4.0)), 22))
    C += [
        (2.3, Vector((-5.4, -5.6, 5.3)), Vector((-7.6, -0.6, 4.3)), 22),       # a porta abre
        (2.85, Vector((-6.6, -2.6, 5.1)), Vector((-11.0, -0.5, 4.4)), 22),     # entra junto
        (3.2, Vector((-8.5, -1.6, 5.0)), Vector((-12.0, -1.2, 4.7)), 26),
        (3.55, Vector((-9.3, -2.1, 4.9)), Vector((-12.5, -1.2, 4.8)), 30),     # "Calma": ele vira e aponta
        (5.3, Vector((-9.7, -2.0, 4.85)), Vector((-12.5, -1.2, 4.8)), 32),     # empurra devagar
        (7.0, Vector((-13.0, -4.6, 5.6)), Vector((-19.5, 0.0, 4.6)), 24),      # "material de educação física"
        (8.8, Vector((-9.6, -5.0, 9.2)), Vector((-15.0, 1.0, 2.5)), 16),       # "do tamanho de um quarto"
        (10.6, Vector((-11.8, -2.2, 7.7)), Vector((-14.0, 0.0, 9.3)), 26),     # "luz"
        (11.7, Vector((-11.0, 1.0, 7.5)), Vector((-8.4, 3.5, 9.0)), 28),       # "ventilação"
        (12.9, Vector((-12.6, -1.6, 7.1)), Vector((-8.6, -2.0, 5.0)), 22),     # passa por cima das cabeças
        (13.5, Vector((-10.6, -1.6, 6.7)), Vector((-7.0, -2.1, 4.8)), 22),
        (14.0, Vector((-8.9, -2.0, 5.1)), Vector((-4.0, -2.6, 4.6)), 22),      # desce na frente deles
        (14.45, Vector((-7.4, -2.0, 4.75)), pos(PROF, 14.6, 4.4), 22),          # sai pela fresta
        (15.3, Vector((-5.4, -2.9, 4.6)), pos(PROF, 15.4, 4.4), 24),            # a professora com a pizza
        (16.4, Vector((-6.3, -2.3, 5.0)), Vector((-10.5, -1.4, 4.7)), 26),     # vira para a fresta
        (17.5, Vector((-6.7, -2.15, 4.95)), Vector((-10.5, -1.4, 4.75)), 30),  # "cancelada": os rostos na fresta
        (18.4, Vector((-5.5, -3.0, 5.2)), Vector((-10.5, -1.4, 4.7)), 26),
        (19.2, Vector((0.8, -3.2, 5.6)), pos(GER, 19.3, 4.2), 24),              # o Seu Gervásio chegando
        (20.2, Vector((0.6, -3.6, 5.4)), Vector((-6.6, -1.4, 4.2)), 24),       # fecha a porta
        (21.2, Vector((-4.6, -3.9, 4.6)), CAD, 30),
        (22.15, Vector((-5.95, -3.7, 4.3)), CAD, 35),                          # "Clec"
        (22.6, Vector((-5.4, -4.6, 5.0)), CAD + Vector((0, 0, 0.3)), 30),
        (23.4, Vector((-2.0, -11.0, 6.0)), Vector((-3.0, 6.0, 5.0)), 22),      # recua: a escola apaga
        (25.4, Vector((1.2, -19.5, 6.8)), Vector((-3.0, 8.0, 5.5)), 20),       # o alarme
        (26.6, Vector((-2.4, -3.0, 8.3)), Vector((-8.2, 3.5, 9.0)), 22),       # voa para a ventilação
        (27.5, Vector((-7.0, 3.35, 9.0)), Vector((-9.5, 3.5, 9.0)), 22),
        (27.85, Vector((-8.2, 3.45, 8.95)), Vector((-11.5, 2.0, 7.0)), 23),    # atravessa o furo
        (28.25, Vector((-9.4, 3.3, 8.7)), Vector((-13.0, 0.0, 4.4)), 24),
        (29.1, Vector((-10.0, 3.0, 8.4)), Vector((-13.0, 0.0, 4.4)), 26),      # os rostos com medo, no vermelho
    ]
    return C


def hermite(ts, vs, t):
    """Curva contínua pelos pontos vs nos tempos ts (tangentes de Catmull-Rom divididas pelo tempo)."""
    if t <= ts[0]:
        return vs[0]
    if t >= ts[-1]:
        return vs[-1]
    i = max(k for k in range(len(ts) - 1) if ts[k] <= t)

    def tang(k):
        a, b = max(0, k - 1), min(len(ts) - 1, k + 1)
        return (vs[b] - vs[a]) / (ts[b] - ts[a])
    dt = ts[i + 1] - ts[i]
    u = (t - ts[i]) / dt
    h00, h10 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u
    h01, h11 = -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return vs[i] * h00 + tang(i) * (h10 * dt) + vs[i + 1] * h01 + tang(i + 1) * (h11 * dt)


SOCOS = [(3.30, 0.07), (17.57, 0.10), (22.22, 0.16), (23.66, 0.07), (24.73, 0.08), (27.22, 0.06)]


def soco(t):
    """Empurrão de zoom: sobe em 0,08 s e volta em 0,7 s (o "corte" sem cortar)."""
    s = 0.0
    for t0, a in SOCOS:
        d = t - t0
        if 0 <= d < 0.08:
            s += a * cs.suave(d / 0.08)
        elif 0.08 <= d < 0.78:
            s += a * (1 - cs.suave((d - 0.08) / 0.7))
    return s


def camera(cena):
    C = chaves_camera()
    ts = [c[0] for c in C]
    P, A = [c[1] for c in C], [c[2] for c in C]
    L = [Vector((c[3], 0, 0)) for c in C]
    cd = bpy.data.cameras.new('cam')
    cd.sensor_fit, cd.sensor_width, cd.sensor_height = 'VERTICAL', 36, 36
    cd.clip_start, cd.clip_end = 0.05, 300
    cd.dof.use_dof = True
    cd.dof.aperture_fstop = 3.2
    cam = bpy.data.objects.new('cam', cd)
    cena.collection.objects.link(cam)
    cena.camera = cam
    pref = bpy.context.preferences.edit
    pref.keyframe_new_interpolation_type = 'LINEAR'
    ant = None
    for f in range(1, N + 2):
        t = (f - 1) / QPS
        loc, alvo = hermite(ts, P, t), hermite(ts, A, t)
        rot = cs.mirar(loc, alvo)
        if ant is not None:
            rot.make_compatible(ant)
        ant = rot.copy()
        tp, ty = cs.tremor(t, 0.3)
        rot.x += tp
        rot.z += ty
        cam.location, cam.rotation_euler = loc, rot
        cam.keyframe_insert('location', frame=f)
        cam.keyframe_insert('rotation_euler', frame=f)
        cd.lens = hermite(ts, L, t).x * (1 + soco(t))
        cd.keyframe_insert('lens', frame=f)
        cd.dof.focus_distance = (alvo - loc).length
        cd.dof.keyframe_insert('focus_distance', frame=f)
    pref.keyframe_new_interpolation_type = 'BEZIER'
    return cam


# ---------------------------------------------------------------- o furo da ventilação (a câmera passa por ele)

FURO_Y, FURO_Z = (2.6, 4.4), (8.4, 9.6)


def apagar(teste):
    for o in [o for o in bpy.data.objects if teste(o)]:
        bpy.data.objects.remove(o, do_unlink=True)


def furo_ventilacao():
    W, H, Y1 = 8.0, 13.0, 40.0
    amarelo, laranja = bpy.data.materials['parede'], bpy.data.materials['faixa']
    parede = bpy.data.materials['sala_parede']
    apagar(lambda o: o.name.startswith(('par_e2', 'vent_aleta', 'vent_moldura')))
    apagar(lambda o: o.name.startswith('faixa') and o.location.x < 0)
    apagar(lambda o: o.name.startswith('sala_xpar') and not o.name.startswith('sala_xpar_c') and o.location.y > 0)
    (ya, yb), (za, zb) = FURO_Y, FURO_Z
    bl = estilo.bloco

    def recortado(nome, x, esp, y0, y1, z0, z1, mat, chanfro=0):
        """Parede de y0 a y1 e z0 a z1, sem o retângulo do furo."""
        pecas = [(y0, ya, z0, z1), (yb, y1, z0, z1), (ya, yb, z0, za), (ya, yb, zb, z1)]
        for k, (a, b, c, d) in enumerate(pecas):
            if b - a > 0.01 and d - c > 0.01:
                bl(f'{nome}{k}', (esp, b - a, d - c), (x, (a + b) / 2, (c + d) / 2), {'frente': mat}, chanfro=chanfro)

    recortado('par_e2_', -W - 0.2, 0.4, cs.PORTA_Y1, Y1, 0, H, amarelo)
    recortado('faixa_e', -W + 0.05, 0.12, -Y1, Y1, 8.9, 9.5, laranja)
    recortado('sala_xpar_v', -8.42, 0.08, cs.PORTA_Y1 + 0.5, 6.0, 0, 11.0, parede)
    # molduras cinza dos dois lados do furo (no corredor e na sala), com o miolo aberto
    vent = estilo.mat_cor('vent2', '#9aa3ad', 0.5)
    for x in (-7.96, -8.48):
        for k, (dy, dz, ty, tz) in enumerate(((0, 0.68, 2.2, 0.16), (0, -0.68, 2.2, 0.16), (1.02, 0, 0.16, 1.5),
                                              (-1.02, 0, 0.16, 1.5))):
            bl(f'vent_moldura2_{k}', (0.12, ty, tz), (x, 3.5 + dy, 9.0 + dz), {'frente': vent}, chanfro=0.03)
    # o duto: o vão na espessura da parede, escuro
    duto = estilo.mat_cor('duto', '#3a3f46', 0.6)
    for k, (dy, dz, ty, tz) in enumerate(((0, 0.63, 1.8, 0.06), (0, -0.63, 1.8, 0.06), (0.93, 0, 0.06, 1.2),
                                          (-0.93, 0, 0.06, 1.2))):
        bl(f'duto{k}', (0.5, ty, tz), (-8.22, 3.5 + dy, 9.0 + dz), {'frente': duto}, chanfro=0)


# ---------------------------------------------------------------- rostos: expressão, piscar e falar

def envelope_voz(t0, t1):
    """Volume da voz (0 a 1) por quadro, de t0 a t1 do vídeo, lido da narração do S04 pelo ffmpeg."""
    import numpy as np
    sr = 16000
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{T0_VOZ + t0:.3f}', '-t', f'{t1 - t0:.3f}', '-i', VOZ,
                        '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768
    passo = sr // QPS
    rms = np.array([np.sqrt(np.mean(a[i:i + passo] ** 2)) if len(a[i:i + passo]) else 0
                    for i in range(0, len(a), passo)])
    rms = np.convolve(rms, np.ones(3) / 3, mode='same')
    return rms / (rms.max() or 1)


def rostos(J, estados, semente, fala=None, canto=None):
    """estados = [(t, olhos, boca)], constante por trechos. Pisca a cada 2,5 a 4 s (0,12 s de olho fechado).
    fala = (t0, t1, envelope): a boca segue o volume. canto = (t0, t1): boca 'o'/'sorriso' a cada 0,28 s."""
    rnd = random.Random(semente)
    piscadas, t = [], rnd.uniform(0.6, 2.0)
    while t < DUR:
        piscadas.append(t)
        t += rnd.uniform(2.5, 4.0)
    ultimo = (None, None)
    for f in range(1, N + 2):
        t = (f - 1) / QPS
        olhos, boca = [e[1:] for e in estados if e[0] <= t][-1]
        if olhos not in ('fechado', 'feliz') and any(0 <= t - p < 0.12 for p in piscadas):
            olhos = 'fechado'
        if fala and fala[0] <= t < fala[1]:
            i = min(len(fala[2]) - 1, int((t - fala[0]) * QPS))
            v = fala[2][i]
            boca = 'aberta' if v > 0.55 else 'meia' if v > 0.16 else 'reta'
        if canto and canto[0] <= t < canto[1]:
            boca = 'o' if int((t - canto[0]) / 0.28) % 2 == 0 else 'sorriso'
        if (olhos, boca) != ultimo:
            estilo.rosto(J, f, olhos if olhos != ultimo[0] else None, boca if boca != ultimo[1] else None)
            ultimo = (olhos, boca)


def maos(J, trocas):
    """trocas = [(t, lado, tipo)]; segura cada pose até a próxima (a curva dos dedos vai suave em 0,15 s)."""
    for t, lado, tipo in trocas:
        boneco.dedos(J, max(1, cs.q(t)), lado, tipo)


# ---------------------------------------------------------------- tudo junto

def main():
    global QPS, N
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument('saida')
    p.add_argument('--previa', action='store_true', help='30 qps, 540x960, 16 amostras (rodada de ajuste)')
    p.add_argument('--quadros')
    p.add_argument('--tempos', help='segundos soltos, para conferir (ex.: 0.5,3.6,14)')
    p.add_argument('--res')
    p.add_argument('--amostras', type=int)
    p.add_argument('--salvar')
    a = p.parse_args(argv)
    QPS = 30 if a.previa else 60
    N = round(DUR * QPS)
    cs.QPS, cs.N, cs.DUR = QPS, N, DUR
    res = a.res or ('540x960' if a.previa else '1080x1920')
    amostras = a.amostras or (16 if a.previa else 32)
    os.makedirs(a.saida, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cena = bpy.context.scene
    cs.motor(cena, amostras)
    L, A = (int(v) for v in res.split('x'))
    cena.render.resolution_x, cena.render.resolution_y, cena.render.resolution_percentage = L, A, 100
    cena.render.fps = QPS
    cena.frame_start, cena.frame_end = 1, N
    cs.ajustar(cena.render.image_settings, file_format='PNG', color_mode='RGB', color_depth='8')
    cs.mundo(cena)
    azul, alarme_m = cs.corredor()
    cs.lampadas_corredor()
    cs.sala_ed_fisica()
    cs.porta_armario(azul)
    cs.luzes(alarme_m)
    furo_ventilacao()
    sol = bpy.data.objects['sol']
    sol.data.color = (1.0, 0.6, 0.3)               # fim de tarde mais quente que no teste R6

    K = kromo_novo.kromo()
    Nn = personagens.nina()
    G = personagens.gervasio()
    P = personagens.professora()
    cs.chaveiro(G)
    cs.pizza(P)

    def kromo_extra(t):
        d = {}
        if t <= 1.65:                                            # na ponta do pé: curvado
            d['tronco'] = 0.12
        if 1.95 <= t <= 2.45:                                    # olha para trás, travesso
            d['cabeca'] = (0.0, math.radians(60) * math.sin(math.pi * (t - 1.95) / 0.5))
        if 3.35 <= t <= 5.4:                                     # "Calma": aponta para a câmera
            d['ombro_d'] = 1.45 * cs.suave((t - 3.35) / 0.25) * (1 - cs.suave((t - 5.1) / 0.3))
            d['cabeca'] = (0.04 * math.sin(t * 9), 0.0)
        if 5.6 <= t <= 11.6:                                     # mostra a sala, de braços abertos
            d['ombro_d'] = d['ombro_e'] = 0.9 * cs.suave((t - 5.6) / 0.4) * (1 - cs.suave((t - 7.6) / 0.5))
            d['cabeca'] = (0.1, math.radians(25) * math.sin((t - 5.6) * 1.1))
        if 12.8 <= t <= 20.35:                                   # espia pela fresta
            d['tronco'] = 0.14
            d['cabeca'] = (0.08, 0.0)
        if 17.57 <= t <= 20.35:                                  # susto: mãos para cima
            d['ombro_d'] = d['ombro_e'] = 0.7 * cs.suave((t - 17.57) / 0.15)
        if t >= 23.66:                                           # treme de medo
            d['tronco'] = 0.03 * math.sin(t * 47)
            d['ombro_d'] = d['ombro_e'] = 0.45
        return d

    def nina_extra(t):
        d = {}
        if t <= 1.65:
            d['tronco'] = 0.12
        if 1.65 <= t <= 2.1:                                     # abre a porta
            d['ombro_e'] = 1.3 * math.sin(math.pi * (t - 1.65) / 0.45)
        if 5.6 <= t <= 11.6:
            d['cabeca'] = (0.1, -math.radians(30) * math.sin((t - 5.6) * 0.9))
        if 12.9 <= t <= 20.35:
            d['tronco'] = 0.14
        if 17.6 <= t <= 20.35:
            d['ombro_d'] = d['ombro_e'] = 0.6 * cs.suave((t - 17.6) / 0.15)
        if t >= 23.66:
            d['tronco'] = 0.03 * math.sin(t * 41 + 1)
            d['ombro_d'] = d['ombro_e'] = 0.45
        return d

    def ger_extra(t):
        d = {'cabeca': (0.12 * math.sin(t * 9), 0.0)}            # cantarolando, balança a cabeça
        if 20.3 <= t <= 20.62:                                   # empurra a porta
            d['ombro_d'] = d['ombro_e'] = 1.45 * math.sin(math.pi * (t - 20.3) / 0.32)
        if 20.75 <= t <= 22.5:                                   # segura o cadeado na lingueta
            d['ombro_d'] = d['ombro_e'] = 1.4 * cs.suave((t - 20.75) / 0.15) * (1 - cs.suave((t - 22.3) / 0.2))
            d['cabeca'] = (0.25, 0.0)
        return d

    def prof_extra(t):
        return {'ombro_d': 1.45, 'ombro_e': 1.45, 'cabeca': (0.0, 0.15 * math.sin(t * 4))}   # carrega a pizza

    pref = bpy.context.preferences.edit
    pref.keyframe_new_interpolation_type = 'LINEAR'
    cs.animar_r6(K, KROMO, 0, DUR, kromo_extra, amp=0.5)
    cs.animar_r6(Nn, NINA, 0, DUR, nina_extra, amp=0.5)
    cs.animar_r6(G, GER, 0, DUR, ger_extra, sumir=(18.0, DUR))
    cs.animar_r6(P, PROF, 0, DUR, prof_extra, sumir=(13.6, 16.2))
    pref.keyframe_new_interpolation_type = 'BEZIER'

    for J in (K, Nn, G, P):
        maos(J, [(0, 'd', 'solta'), (0, 'e', 'solta')])
    maos(K, [(3.3, 'd', 'solta'), (3.45, 'd', 'aponta'), (5.2, 'd', 'aponta'), (5.4, 'd', 'solta'),
             (5.6, 'd', 'aberta'), (5.6, 'e', 'aberta'), (8.0, 'd', 'solta'), (8.0, 'e', 'solta'),
             (17.5, 'd', 'solta'), (17.65, 'd', 'aberta'), (17.5, 'e', 'solta'), (17.65, 'e', 'aberta'),
             (23.5, 'd', 'aberta'), (23.7, 'd', 'punho'), (23.5, 'e', 'aberta'), (23.7, 'e', 'punho')])
    maos(Nn, [(1.6, 'e', 'solta'), (1.75, 'e', 'segura'), (2.1, 'e', 'segura'), (2.3, 'e', 'solta'),
              (17.55, 'd', 'solta'), (17.7, 'd', 'aberta'), (17.55, 'e', 'solta'), (17.7, 'e', 'aberta'),
              (23.6, 'd', 'aberta'), (23.8, 'd', 'punho'), (23.6, 'e', 'aberta'), (23.8, 'e', 'punho')])
    maos(G, [(20.6, 'd', 'solta'), (20.75, 'd', 'segura'), (22.3, 'd', 'segura'), (22.5, 'd', 'solta')])
    maos(P, [(0, 'd', 'segura'), (0, 'e', 'segura')])

    fala = (3.3, 5.6, envelope_voz(3.3, 5.6))
    rostos(K, [(0, 'confiante', 'lado'), (3.3, 'aberto', 'sorriso'), (5.6, 'feliz', 'grin'), (8.6, 'aberto', 'grin'),
               (12.0, 'confiante', 'lado'), (17.55, 'arregalado', 'o'), (20.35, 'arregalado', 'medo'),
               (23.66, 'medo', 'medo')], 11, fala=fala)
    rostos(Nn, [(0, 'confiante', 'lado'), (3.3, 'aberto', 'sorriso'), (5.6, 'feliz', 'sorriso'), (12.0, 'aberto', 'lado'),
                (17.6, 'arregalado', 'o'), (20.35, 'medo', 'o'), (23.66, 'medo', 'medo')], 23)
    rostos(G, [(0, 'feliz', 'sorriso'), (20.3, 'aberto', 'sorriso'), (22.25, 'feliz', 'grin'), (22.8, 'feliz', 'sorriso')],
           5, canto=(18.0, 20.3))
    rostos(P, [(0, 'feliz', 'grin')], 7)

    camera(cena)
    cs.pos(cena)
    if a.salvar:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.salvar))
    import time
    t0 = time.time()
    if a.tempos:
        for tt in (float(x) for x in a.tempos.split(',')):
            f = round(tt * QPS) + 1
            cena.frame_set(f)
            cena.render.filepath = os.path.join(os.path.abspath(a.saida), f't{tt:05.2f}.png')
            bpy.ops.render.render(write_still=True)
        print(f'total: {time.time() - t0:.0f} s', flush=True)
        return
    quadros = a.quadros or f'1-{N}'
    ini, _, fim = quadros.partition('-')
    cena.frame_start, cena.frame_end = int(ini), int(fim or ini)
    cena.render.filepath = os.path.join(os.path.abspath(a.saida), 'q')
    cena.render.use_overwrite, cena.render.use_placeholder = False, True
    bpy.ops.render.render(animation=True)
    n = cena.frame_end - cena.frame_start + 1
    print(f'total: {time.time() - t0:.0f} s ({(time.time() - t0) / n:.2f} s por quadro)', flush=True)


if __name__ == '__main__':
    main()
