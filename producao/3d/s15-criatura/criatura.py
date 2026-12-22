"""A criatura do S15 ("A criatura que canta"), boneco do nosso padrão (22/12/2026).

Pedido: "O monstro eu quero que você faça não use o realismo. Crie um modelo inspirado no que eu te mandei, mas em 3D de boneco" [usuário].
A referência dele: mulher magra demais, pele cinza-esverdeada, braços e pernas compridos, cabelo preto e liso até as costas, olhos claros e
riscos escuros no rosto. Aqui: o corpo de blocos de sempre (blocos.corpo + menina.afina), esticado; vestido escuro rasgado (público
infantil: nada de corpo nu); cabelo comprido da biblioteca com mechas até a cintura; rosto desenhado no traço do rostos.py, mas NOSSO
(não é a Momo): olhos redondos e claros, sem íris de cor, com pupila de ponto, olheira funda, riscos escuros descendo e sorriso fino e
comprido demais, com dentinhos. Sem sobrancelha. Parada, sem piscar.

Uso: blender -b --python criatura.py -- SAIDA_PASTA [--res 1080x1350] [--amostras 64]
criar(nome) devolve o J de sempre; a cena do mar escala a raiz e põe a água pela cintura.
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, '..', '..', 'testes', '2026-12-16-bonecos-blocos')
sys.path[:0] = [PASTA]
import blocos as B  # noqa: E402
import elenco as L  # noqa: E402
import estilos as E  # noqa: E402
import menina as Mn  # noqa: E402
import rostos as R  # noqa: E402
import rosto_vivo as rv  # noqa: E402
from estilos import cranio, polar  # noqa: E402

PELE, VEST, VEST2 = '#d9dcd6', '#3a413d', '#262b28'
TMP = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s15')


# ---------------------------------------------------------------- o rosto (desenho fixo: ela não pisca)

def rosto_png(arq, boca_aberta=0.0):
    im = R._tela()
    sombra = R.Image.new('RGBA', im.size, (0, 0, 0, 0))                      # olheira funda, borrada
    for x in R.OX:
        R._oval(sombra, x, R.OY + 10, 150, 140, (34, 30, 40, 235))
    sombra = sombra.filter(B.ImageFilter.GaussianBlur(26 * R.K))
    im = R.Image.alpha_composite(im, sombra)
    riscos = R.Image.new('RGBA', im.size, (0, 0, 0, 0))                       # riscos escuros descendo dos olhos (não é sangue)
    rnd = random.Random(15)
    for s, x in zip((-1, 1), R.OX):
        for k in range(3):
            x0 = x + s * (-40 + 40 * k) + rnd.uniform(-8, 8)
            pts = [(x0, R.OY + 95), (x0 + s * 6 + rnd.uniform(-6, 6), R.OY + 170), (x0 + s * 2 + rnd.uniform(-8, 8), R.OY + 240 + 40 * rnd.random())]
            R._traco(riscos, pts, lambda t: 14 * (1 - 0.8 * t), (40, 34, 40, 170))
    im = R.Image.alpha_composite(im, riscos.filter(B.ImageFilter.GaussianBlur(2 * R.K)))
    for s, x in zip((-1, 1), R.OX):                                            # olhos de predador: redondos, pupila de ponto, pálpebra pesada caindo para dentro
        o = R.Image.new('RGBA', im.size, (232, 234, 226, 255))
        R._oval(o, x - s * 8, R.OY + 12, 38, 38, (196, 202, 192, 255))
        R._oval(o, x - s * 8, R.OY + 12, 8, 12, R.P)
        R._oval(o, x - 28, R.OY - 4, 8, 8, (255, 255, 255, 255))
        dentro, fora = x - s * 120, x + s * 120
        pal = [(dentro, R.OY - 140), (fora, R.OY - 140), (fora, R.OY - 70), (x, R.OY - 52), (dentro, R.OY - 4)]
        R.ImageDraw.Draw(o).polygon(R._pts(pal), fill=(30, 26, 32, 255))
        R._traco(o, [(dentro, R.OY + 2), (x, R.OY - 47), (fora, R.OY - 64)], 8, (12, 10, 14, 255))
        m = R.Image.new('L', im.size, 0)
        R.ImageDraw.Draw(m).ellipse(((x - 96) * R.K, (R.OY - 100) * R.K, (x + 96) * R.K, (R.OY + 100) * R.K), fill=255)
        R._oval(im, x, R.OY, 108, 112, R.P)
        im.paste(o, (0, 0), m)
    # o sorriso: de orelha a orelha, aberto, com duas fileiras de dentes finos e pontudos
    n = 40
    ts = [i / n for i in range(n + 1)]
    sup = [(55 + 890 * t, R.BY - 210 + 190 * math.sin(math.pi * t) ** 0.5) for t in ts]
    gap = 120 + 60 * boca_aberta
    inf = [(px, py + gap * math.sin(math.pi * t) ** 0.9) for (px, py), t in zip(sup, ts)]
    m = R.Image.new('L', im.size, 0)
    R.ImageDraw.Draw(m).polygon(R._pts(sup + inf[::-1]), fill=255)
    f = R.Image.new('RGBA', im.size, (40, 8, 14, 255))
    d = R.ImageDraw.Draw(f)
    DEN = (236, 230, 208, 255)
    for i in range(1, n - 1):                                                  # muitos dentes, finos, de cima e de baixo
        (x1, y1), (x2, y2) = sup[i], sup[i + 1]
        h = gap * math.sin(math.pi * ts[i]) ** 0.9
        d.polygon(R._pts([(x1, y1 - 4), (x2, y2 - 4), ((x1 + x2) / 2, (y1 + y2) / 2 + h * 0.62)]), fill=DEN)
        (x1, y1), (x2, y2) = inf[i], inf[i + 1]
        d.polygon(R._pts([(x1, y1 + 4), (x2, y2 + 4), ((x1 + x2) / 2, (y1 + y2) / 2 - h * 0.5)]), fill=DEN)
    im.paste(f, (0, 0), m)
    R._traco(im, sup, lambda t: 8 + 6 * math.sin(math.pi * t))
    R._traco(im, inf, lambda t: 6 + 6 * math.sin(math.pi * t))
    for s, p in ((-1, sup[0]), (1, sup[-1])):                                  # o canto sobe e vira uma ruga fina
        R._traco(im, [(p[0], p[1]), (p[0] + s * 14, p[1] - 40), (p[0] + s * 6, p[1] - 80)], lambda t: 10 * (1 - 0.7 * t))
    R._fim(im).save(arq)


# ---------------------------------------------------------------- o corpo

def _cabelo_comprido(J):
    """Mechas largas, lisas e pesadas por cima do cabelo_longo: a cortina das costas até a cintura e duas de cada lado na frente do peito."""
    h = E.Malha(41, 0.10, 0.50)
    r = h.r
    k = dict(ponta=2.4, inicio=0.55, raiz=0.75)
    for i in range(16):                                                        # costas
        th = 110 + 140 * i / 15 + r.uniform(-3, 3)
        q = abs(th - 180)
        fim = -2.55 + 0.012 * q + r.uniform(-0.12, 0.12)
        a, b = polar(th, 0.70, 0.2), polar(th, 0.70, -0.4)
        p1, p2 = polar(th, 0.74, -1.2), polar(th, 0.72, fim)
        for p in (p1, p2):
            p[1] = max(p[1], 0.58)
        h.tufo([(0.1, 0.1, 0.66), cranio(th, 50, 0.07), a, b, p1, p2], 0.17 * r.uniform(0.9, 1.1), 3, 0.025, **k)
    for s in (-1, 1):                                                          # na frente, caindo por cima do peito
        for d, w, z in ((0.0, 0.13, -2.05), (0.12, 0.11, -1.75), (-0.1, 0.09, -1.55)):
            h.tufo([(0.14, -0.2, 0.70), (s * (0.46 + d * 0.4), -0.52, 0.58), (s * (0.70 + d * 0.4), -0.44 + d * 0.3, 0.15), (s * (0.66 + d), -0.62, -0.5),
                    (s * (0.58 + d), -0.66, z + r.uniform(-0.08, 0.08))], w, 3, 0.02, **k)
    L._fecha(J, h, 'preto', '_cabelo_longo2')


def _vestido(J):
    """Vestido comprido, escuro e rasgado na barra; mangas fofas até o cotovelo."""
    for l, s in (('d', -1), ('e', 1)):
        Mn._afunila(L.peca(J, 'manga_' + l, (1.06, 1.12, 1.15), (s * 1.53, 0, 3.45), VEST, 'ombro_' + l, redondo=0.1), (0, 0, 0, 0), (0.06, 0.06, 0.06, 0.06))
        L.peca(J, 'punho_' + l, (1.10, 1.14, 0.16), (s * 1.53, 0, 2.86), VEST2, 'ombro_' + l, redondo=0.06)
        Mn._afunila(L.peca(J, 'saia_' + l, (1.04, 1.16, 1.70), (s * 0.515, 0, 1.15), VEST, 'quadril_' + l, redondo=0.07), (0, 0, 0, 0),
                    (0.0 if s > 0 else 0.24, 0.0 if s < 0 else 0.24, 0.24, 0.24))
    rnd = random.Random(3)
    for k in range(22):                                                        # a barra rasgada: tiras de tamanhos diferentes
        a = 2 * math.pi * k / 22
        x, y = 1.25 * math.sin(a), 0.86 * -math.cos(a)
        alt = rnd.uniform(0.22, 0.6)
        L.peca(J, f'trapo{k}', (0.30, 0.07, alt), (x, y, 0.32 - alt / 2), VEST2 if k % 3 else VEST, 'quadril_' + ('d' if x < 0 else 'e'),
               redondo=0.03, giro=(0, 0, -a))
    for k in range(5):
        L.botao(J, (0, -0.55, 3.75 - 0.3 * k), 0.05, '#1a1d1b')


def criar(nome='criatura'):
    F, f = 0.32, B.face
    J = B.corpo(nome, (0, 0, 0), f(2, 2, [(1, VEST)], F, 0, 1), f(2, 2, [(1, VEST)], F), f(1, 2, [(1, VEST)], F), f(2, 1, [(1, VEST)], F),
                B._membro([(0.32, VEST), (1, PELE)], VEST, PELE, F), B._membro([(1, PELE)], PELE, PELE, F), PELE, F)
    L.cabelo_longo(J, 'preto')
    _cabelo_comprido(J)
    _vestido(J)
    Mn.PELE = PELE                                                             # o pescoço novo do afina sai com a pele dela
    J = Mn.afina(J)
    # o rosto fixo
    os.makedirs(TMP, exist_ok=True)
    rosto_png(os.path.join(TMP, f'{nome}_0001.png'))
    rv.aplicar(J, TMP, nome, 1)
    # magra e comprida demais: braços até o joelho, pernas e pescoço compridos, cabeça um pouco esticada
    for l in ('d', 'e'):
        J['ombro_' + l].scale = (0.72, 0.8, 2.05)
        J['ombro_' + l].location.z -= 0.5 * 1.05                              # o alto do braço continua no ombro
        J['quadril_' + l].scale = (0.8, 0.85, 1.65)
    J['tronco'].scale = (0.8, 0.85, 1.0)                                       # tronco estreito; a cabeça volta à largura dela
    J['pescoco'].scale = (1 / 0.8, 1 / 0.85, 1.0)
    J['raiz'].location.z = 1.3
    J['pescoco'].location.z += 0.28
    J['cabeca'].scale = (J['cabeca'].scale[0] * 0.98, J['cabeca'].scale[1], J['cabeca'].scale[2] * 1.12)
    pesc = bpy.data.objects.get(nome + '_gola_pele')
    if pesc:
        pesc.scale.z, pesc.location.z = 2.6, pesc.location.z + 0.14
    J['tronco'].rotation_euler.x = math.radians(7)                            # um pouco curvada para a frente
    J['pescoco'].rotation_euler = (math.radians(6), math.radians(-11), 0)    # a cabeça tombada de lado
    for l, s in (('d', -1), ('e', 1)):
        J['ombro_' + l].rotation_euler = (math.radians(-6), math.radians(s * 4), 0)
    return J


# ---------------------------------------------------------------- fotos para aprovar o rosto

def estudio(saida, res=(1080, 1350), amostras=64):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'
    pr.get_devices()
    for d in pr.devices:
        d.use = d.type != 'CPU'
    sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = 'GPU', amostras, True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.view_settings.view_transform, sc.view_settings.look = 'AgX', 'AgX - Medium High Contrast'
    w = bpy.data.worlds.new('mundo')
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.11, 0.13, 0.16, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 0.7
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    m = bpy.data.materials.new('chao')
    m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.10, 0.12, 0.14, 1)
    bpy.context.object.data.materials.append(m)
    for nm, loc, en, cor, tam in (('chave', (-5, -7, 10), 1500, (0.80, 0.88, 1.0), 5), ('recorte', (5, 6, 9), 2200, (0.55, 0.70, 1.0), 4),
                                  ('frente', (0, -8, 5), 400, (0.9, 0.95, 1.0), 6)):
        l = bpy.data.lights.new(nm, 'AREA')
        l.energy, l.color, l.size = en, cor, tam
        o = bpy.data.objects.new(nm, l)
        sc.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector((0, 0, 4)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    J = criar()
    bpy.context.view_layer.update()
    c = J['cabeca'].matrix_world.translation.copy()
    cam_d = bpy.data.cameras.new('cam')
    cam = bpy.data.objects.new('cam', cam_d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam_d.dof.use_dof, cam_d.dof.aperture_fstop = True, 5.6
    for nome, loc, mira, lente in (('1-frente', c + Vector((0, -5.5, 0.1)), c + Vector((0, 0, -0.25)), 60), ('2-tres-quartos', c + Vector((3.2, -4.4, 0.3)), c + Vector((0, 0, -0.25)), 60),
                                   ('3-corpo', Vector((2.6, -14, 4.2)), Vector((0, 0, 3.9)), 48), ('4-de-baixo', Vector((1.0, -4.5, 1.0)), c, 22)):
        cam.location = loc
        cam.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = lente
        cam_d.dof.focus_distance = (c - Vector(loc)).length - 0.5
        sc.render.filepath = os.path.join(saida, f'criatura-{nome}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]
    r = a[a.index('--res') + 1].split('x') if '--res' in a else (1080, 1350)
    estudio(os.path.abspath(a[0]), (int(r[0]), int(r[1])), int(a[a.index('--amostras') + 1]) if '--amostras' in a else 64)
