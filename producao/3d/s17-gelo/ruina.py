"""S17, o artefato de gelo: a ruína ancestral com o cristal [usuário, 22/12/2026: "Ele encontrou um artefato de gelo escondido em uma ruina
ancestral. A primeira cena é ele pegando um artefato de gelo estilo cristal que vai estar em um suporte rodeado por runas mágicas e levitando
rapidamente ao pegar a joia"].

Câmara de pedra antiga (peças do kit do deserto, gastas), luz entrando por uma fenda do teto, o suporte de pedra no meio com o cristal azul
flutuando, um anel de runas acesas no chão em volta, e o homem rico (o mesmo do S16).

Teste: blender -b --python ruina.py -- SAIDA [--res 540x960] [--amostras 24] [--vistas 1-camara,2-cristal,3-rico]
"""
import argparse
import math
import os
import random
import sys

import bpy
from mathutils import Vector as V

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 's16-mumias')]
import muro as MU  # noqa: E402
import sala as SA  # noqa: E402

CRISTAL = V((0, 20, 0))


def mat_gelo(nome='gelo', brilho=1.2, cor=(0.55, 0.85, 1.0)):
    """Gelo de cristal: vidro azulado com um pouco de luz própria por dentro e rachaduras (ruído) que brilham mais."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Transmission Weight'].default_value = 0.85
    b.inputs['Roughness'].default_value = 0.08
    b.inputs['IOR'].default_value = 1.31
    tc, ru = MU._no(nt, 'ShaderNodeTexCoord'), MU._no(nt, 'ShaderNodeTexVoronoi')
    ru.inputs['Scale'].default_value = 3.0
    nt.links.new(tc.outputs['Object'], ru.inputs['Vector'])
    rmp = MU._no(nt, 'ShaderNodeMapRange')
    rmp.inputs['From Min'].default_value, rmp.inputs['From Max'].default_value = 0.0, 0.12
    rmp.inputs['To Min'].default_value, rmp.inputs['To Max'].default_value = brilho * 2.5, brilho * 0.4
    nt.links.new(ru.outputs['Distance'], rmp.inputs['Value'])
    b.inputs['Emission Color'].default_value = (0.35, 0.8, 1.0, 1)
    nt.links.new(rmp.outputs['Result'], b.inputs['Emission Strength'])
    return m


def cristal(cena):
    """O artefato: cristal comprido de pontas duplas, com cristaizinhos em volta, girando devagar e subindo e descendo acima do suporte."""
    import bmesh
    pedra = SA.mat_ouro_lavrado()
    pedra.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.45, 0.48, 0.52, 1)
    pedra.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0.0
    for k, (r_, h) in enumerate(((3.4, 0.7), (2.6, 0.6), (1.5, 3.4), (2.2, 0.6))):     # o suporte de pedra velha
        z = sum(hh for _, hh in ((3.4, 0.7), (2.6, 0.6), (1.5, 3.4), (2.2, 0.6))[:k])
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=r_, depth=h, location=CRISTAL + V((0, 0, z + h / 2)))
        bpy.context.object.data.materials.append(pedra)
    topo = 0.7 + 0.6 + 3.4 + 0.6
    gelo = mat_gelo()

    def ponta_dupla(nome, alt, raio, pos, giro):
        bm = bmesh.new()
        lados = 6
        meio = [bm.verts.new((math.cos(2 * math.pi * i / lados) * raio, math.sin(2 * math.pi * i / lados) * raio, 0)) for i in range(lados)]
        cima = [bm.verts.new((v.co.x * 0.9, v.co.y * 0.9, alt * 0.35)) for v in meio]
        baixo = [bm.verts.new((v.co.x * 0.85, v.co.y * 0.85, -alt * 0.2)) for v in meio]
        pc, pb = bm.verts.new((0, 0, alt * 0.65)), bm.verts.new((0, 0, -alt * 0.45))
        for i in range(lados):
            j = (i + 1) % lados
            bm.faces.new((meio[i], meio[j], cima[j], cima[i]))
            bm.faces.new((baixo[i], baixo[j], meio[j], meio[i]))
            bm.faces.new((cima[i], cima[j], pc))
            bm.faces.new((baixo[j], baixo[i], pb))
        me = bpy.data.meshes.new(nome)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(gelo)
        o = bpy.data.objects.new(nome, me)
        o.location, o.rotation_euler = pos, giro
        cena.collection.objects.link(o)
        return o
    centro = CRISTAL + V((0, 0, topo + 2.6))
    art = ponta_dupla('artefato', 3.6, 0.75, centro, (0, 0, 0))
    r = random.Random(17)
    bpy.context.view_layer.update()
    for k in range(7):                                                   # cristaizinhos em volta
        a = 2 * math.pi * k / 7
        p = ponta_dupla(f'lasca{k}', r.uniform(0.6, 1.1), 0.14, centro + V((math.cos(a) * 1.4, math.sin(a) * 1.4, r.uniform(-0.8, 0.8))),
                        (r.uniform(-0.4, 0.4), r.uniform(-0.4, 0.4), a))
        bpy.context.view_layer.update()
        p.parent = art
        p.matrix_parent_inverse = art.matrix_world.inverted()
    for f, z, rz in ((1, 0.0, 0.0), (60, 0.35, 1.2), (120, 0.0, 2.4), (180, 0.35, 3.6)):
        art.location.z, art.rotation_euler.z = centro.z + z, rz
        art.keyframe_insert('location', index=2, frame=f)
        art.keyframe_insert('rotation_euler', index=2, frame=f)
    l = bpy.data.lights.new('luz_cristal', 'POINT')
    l.energy, l.color, l.shadow_soft_size = 3500, (0.45, 0.8, 1.0), 1.0
    lo = bpy.data.objects.new('luz_cristal', l)
    lo.location = centro + V((0, -2.5, 2.5))
    cena.collection.objects.link(lo)
    return art


def runas(cena, raio=9.0, n=16):
    """O anel de runas acesas no chão em volta do suporte: dois aros finos e símbolos feitos de tracinhos (desenho nosso, sem letra de verdade)."""
    import bmesh
    m = MU.mat_cor('runa', (0.10, 0.55, 1.0), 0.5, emite=2.5)
    r = random.Random(23)
    bm = bmesh.new()

    def traco(a, b, w=0.12):
        d = (b - a)
        lado = V((-d.y, d.x, 0)).normalized() * w / 2
        vs = [bm.verts.new(a - lado), bm.verts.new(b - lado), bm.verts.new(b + lado), bm.verts.new(a + lado)]
        bm.faces.new(vs)
    for rr in (raio - 1.2, raio + 1.2):                                   # os dois aros
        for i in range(96):
            a0, a1 = 2 * math.pi * i / 96, 2 * math.pi * (i + 1) / 96
            traco(V((math.cos(a0) * rr, math.sin(a0) * rr, 0)), V((math.cos(a1) * rr, math.sin(a1) * rr, 0)), 0.16)
    for k in range(n):                                                    # um símbolo entre os aros a cada 22,5 graus
        a = 2 * math.pi * k / n
        c = V((math.cos(a) * raio, math.sin(a) * raio, 0))
        t, nrm = V((-math.sin(a), math.cos(a), 0)), V((math.cos(a), math.sin(a), 0))
        pts = [c + t * x + nrm * y for x, y in ((-0.5, -0.7), (0.5, -0.7), (0.0, 0.7), (-0.5, 0.2), (0.5, 0.2), (0, -0.2))]
        for _ in range(4):
            i, j = r.sample(range(len(pts)), 2)
            traco(pts[i], pts[j])
    me = bpy.data.meshes.new('runas')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    o = bpy.data.objects.new('runas', me)
    o.location = CRISTAL + V((0, 0, 0.05))
    cena.collection.objects.link(o)
    return o


def camara(K):
    """A câmara da ruína: piso de pedra, paredes do kit em volta, colunas tombadas e uma fenda de luz no teto."""
    MU.caixa('piso', (90, 90, 1), (0, 20, -0.5), SA.mat_piso())
    for lado, (x0, y0, giro, comp) in {'fundo': (0, 20 + 40, math.pi, 90), 'esq': (-40, 20, -math.pi / 2, 90), 'dir': (40, 20, math.pi / 2, 90)}.items():
        n = 3
        for i in range(n):
            t = -comp / 2 + (i + 0.5) * comp / n
            for z in (0, 24):
                d = V((math.cos(giro), math.sin(giro), 0))
                SA._poe(K, 'kit_WallBlock', V((x0, y0, z)) + d * t, giro + math.pi)
    for x, y, tomb in ((-22, 0, 1.2), (24, 6, -1.35), (-20, 40, 0.0), (22, 42, 0.0)):   # colunas, duas caídas
        o = SA._poe(K, 'kit_Wall_Tall.001', (x, y, 0 if not tomb else 3), 0, SA.E * 1.1)
        o.rotation_euler.x = tomb
    MU.caixa('teto', (90, 90, 2), (0, 20, 50), MU.mat_cor('teto_ruina', (0.18, 0.15, 0.12), 0.9))
    sol = bpy.data.lights.new('fenda_teto', 'SPOT')                      # o raio de luz entrando por cima
    sol.energy, sol.spot_size, sol.color = 160000, math.radians(16), (1.0, 0.9, 0.75)
    o = bpy.data.objects.new('fenda_teto', sol)
    o.location = CRISTAL + V((4, -6, 48))
    o.rotation_euler = (CRISTAL - o.location).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(o)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 20, 25))      # um pouco de poeira no ar (aparece o raio de luz)
    nv = bpy.context.object
    nv.scale = (90, 90, 50)
    mv = bpy.data.materials.new('poeira_ruina')
    mv.use_nodes = True
    nt = mv.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    vol.inputs['Density'].default_value = 0.004
    nt.links.new(vol.outputs[0], nt.nodes['Material Output'].inputs['Volume'])
    nv.data.materials.append(mv)


VISTAS = {
    '1-camara': ((6, -30, 10), (0, 22, 6), 22),
    '2-cristal': ((3, 6, 8), (0, 20, 7.5), 35),
    '3-rico': ((-12, 6, 6.5), (-2, 15, 6), 28),
}


def monta():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    cena = bpy.context.scene
    K = SA._kit()
    camara(K)
    cristal(cena)
    runas(cena)
    pasta = os.path.join(os.environ['LOCALAPPDATA'], 'kromo3d-cache', 'rostos-s17')
    os.makedirs(pasta, exist_ok=True)
    import gente16 as G16
    SA._boneco('rico', G16.rico, 'velho', 'castanho', pasta, CRISTAL + V((-3.5, -6, 0)), math.pi + 0.5)   # de frente para o cristal, de lado para a câmera
    for nome, pos, en in (('preench_frente', V((0, -20, 14)), 9000), ('preench_lado', V((-20, 10, 10)), 5000)):
        l = bpy.data.lights.new(nome, 'AREA')
        l.energy, l.size, l.color = en, 12, (0.55, 0.7, 0.95)
        o = bpy.data.objects.new(nome, l)
        o.location = pos
        o.rotation_euler = (CRISTAL + V((0, 0, 5)) - pos).to_track_quat('-Z', 'Y').to_euler()
        cena.collection.objects.link(o)
    w = bpy.data.worlds.new('ruina')
    cena.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.10, 0.12, 0.15, 1)
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'GPU'
    cena.cycles.use_denoising = True
    cena.view_settings.view_transform, cena.view_settings.look = 'AgX', 'AgX - Punchy'
    pref = bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type = 'OPTIX'
    pref.get_devices()
    for d in pref.devices:
        d.use = d.type == 'OPTIX'
    return cena


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--res', default='540x960')
    ap.add_argument('--amostras', type=int, default=24)
    ap.add_argument('--vistas', default=','.join(VISTAS))
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    cena = monta()
    cena.render.resolution_x, cena.render.resolution_y = map(int, a.res.split('x'))
    cena.cycles.samples = a.amostras
    os.makedirs(a.saida, exist_ok=True)
    cena.frame_set(1)
    for nome in a.vistas.split(','):
        MU.camera(cena, *VISTAS[nome])
        cena.render.filepath = os.path.join(a.saida, nome + '.png')
        bpy.ops.render.render(write_still=True)
        print('FOTO', nome, flush=True)
