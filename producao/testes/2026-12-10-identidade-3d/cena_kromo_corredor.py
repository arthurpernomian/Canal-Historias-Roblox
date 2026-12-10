"""Teste da identidade visual 3D (10/12/2026): o Kromo de blocos andando num corredor de escola, no Blender.

Tudo é feito por código (bpy): o personagem (R6, peças soltas presas em juntas), o cenário, a animação e as câmeras.
Uso:  python3 cena_kromo_corredor.py SAIDA_DIR [--quadros 1-300] [--res 720x1280] [--amostras 24] [--salvar cena.blend]
Rende PNGs em SAIDA_DIR (q0001.png...). Junte com o ffmpeg (30 quadros por segundo).
"""
import argparse
import math
import os
import sys

import bpy
import addon_utils  # noqa: E402 (só existe depois do bpy)
from mathutils import Vector
from PIL import Image, ImageDraw

QPS = 30
PAR = 5.9          # quadro em que ele para (em segundos)
VEL = 3.2          # unidades por segundo
Y0 = 12.0
Y_PARA = Y0 - VEL * PAR
ARMARIO_Y = round(Y_PARA - 6)


def mat(nome, cor, rug=0.55, emissao=None, forca=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rug
    if emissao:
        b.inputs['Emission Color'].default_value = (*emissao, 1)
        b.inputs['Emission Strength'].default_value = forca
    return m


def hexa(h):
    h = h.lstrip('#')
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


def caixa(nome, tam, pos, m, pai=None, chanfro=0.0, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    o = bpy.context.object
    o.name = nome
    o.scale = tam
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot:
        o.rotation_euler = rot
    if chanfro:
        mod = o.modifiers.new('chanfro', 'BEVEL')
        mod.width, mod.segments = chanfro, 2
    o.data.materials.append(m)
    if pai:
        prender(o, pai)
    return o


def prender(o, pai):
    o.parent = pai
    o.matrix_parent_inverse = pai.matrix_world.inverted()


def junta(nome, pos, pai=None):
    e = bpy.data.objects.new(nome, None)
    e.location = pos
    bpy.context.collection.objects.link(e)
    bpy.context.view_layer.update()
    if pai:
        prender(e, pai)
    return e


def rosto(arq, tipo):
    """O rosto 2D do Kromo (como no Roblox: um desenho na frente da cabeça)."""
    L = 512
    im = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    preto, branco = (20, 16, 16, 255), (255, 255, 255, 255)
    if tipo == 'confiante':
        for x in (150, 362):
            d.ellipse((x - 34, 170, x + 34, 290), fill=preto)
            d.ellipse((x - 4, 186, x + 18, 212), fill=branco)
        d.line((92, 150, 200, 118), fill=preto, width=22)
        d.line((312, 128, 420, 128), fill=preto, width=22)
        d.chord((120, 250, 400, 450), 10, 170, fill=branco, outline=preto, width=14)
        for x in (190, 256, 322):
            d.line((x, 352, x, 440), fill=preto, width=6)
    else:  # susto
        for x in (150, 362):
            d.ellipse((x - 62, 120, x + 62, 270), fill=branco, outline=preto, width=14)
            d.ellipse((x - 20, 180, x + 20, 226), fill=preto)
        d.line((88, 92, 200, 70), fill=preto, width=20)
        d.line((312, 70, 424, 92), fill=preto, width=20)
        d.ellipse((200, 320, 312, 450), fill=(120, 30, 40, 255), outline=preto, width=14)
    im.save(arq)


def plano_rosto(nome, arq, pos, pai):
    bpy.ops.mesh.primitive_plane_add(size=1, location=pos, rotation=(math.radians(90), 0, 0))
    o = bpy.context.object
    o.name = nome
    o.scale = (1.5, 1.5, 1)
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(arq)
    nt.links.new(tex.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(tex.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.6
    o.data.materials.append(m)
    o.visible_shadow = False
    prender(o, pai)
    return o


def kromo(tmp):
    verde, verde_esc = hexa('#8fe01f'), hexa('#1f4a22')
    M = {'moletom': mat('moletom', verde), 'punho': mat('punho', verde_esc), 'pele': mat('pele', hexa('#f0a868')),
         'calca': mat('calca', hexa('#3a3a40'), 0.8), 'tenis': mat('tenis', hexa('#f2f2f2'), 0.4),
         'sola': mat('sola', hexa('#a6f03c'), 0.4), 'cabelo': mat('cabelo', hexa('#1c1a1a'), 0.7),
         'dente': mat('dente', hexa('#f3e6c4')), 'olho': mat('olho', hexa('#ffffff'), 0.3),
         'pupila': mat('pupila', hexa('#111111'), 0.3), 'curativo': mat('curativo', hexa('#f3b98a')),
         'cordao': mat('cordao', hexa('#1c1a1a'))}
    raiz = junta('kromo', (0, 0, 0))
    corpo = junta('corpo', (0, 0, 2.0), raiz)   # sobe e desce no passo
    J = {'raiz': raiz, 'corpo': corpo}
    caixa('tronco', (2.0, 1.05, 2.0), (0, 0, 3.0), M['moletom'], corpo, 0.06)
    caixa('bolso', (1.1, 0.12, 0.6), (0, -0.55, 2.45), M['moletom'], corpo, 0.04)
    for x in (-0.22, 0.22):
        caixa('cordao', (0.07, 0.07, 0.75), (x, -0.56, 3.5), M['cordao'], corpo)
    for lado, x in (('e', -0.5), ('d', 0.5)):
        q = junta('quadril_' + lado, (x, 0, 2.0), corpo)
        J['quadril_' + lado] = q
        caixa('perna', (0.98, 1.0, 1.75), (x, 0, 1.2), M['calca'], q, 0.05)
        caixa('tenis', (1.04, 1.45, 0.42), (x, -0.2, 0.3), M['tenis'], q, 0.1)
        caixa('sola', (1.1, 1.52, 0.13), (x, -0.2, 0.065), M['sola'], q, 0.03)
    for lado, x in (('e', -1.5), ('d', 1.5)):
        o = junta('ombro_' + lado, (x, 0, 3.85), corpo)
        J['ombro_' + lado] = o
        caixa('braco', (0.98, 1.0, 1.55), (x, 0, 3.22), M['moletom'], o, 0.06)
        caixa('punho', (1.06, 1.08, 0.32), (x, 0, 2.38), M['punho'], o, 0.04)
        caixa('mao', (0.86, 0.9, 0.36), (x, 0, 2.1), M['pele'], o, 0.08)
    pesc = junta('pescoco', (0, 0, 4.0), corpo)
    J['pescoco'] = pesc
    caixa('cabeca', (1.7, 1.6, 1.6), (0, 0, 4.85), M['pele'], pesc, 0.22)
    # o capuz de zumbi: uma bola de poucas faces com a frente aberta
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.38, location=(0, 0.12, 5.0))
    capuz = bpy.context.object
    capuz.name = 'capuz'
    me = capuz.data
    tirar = [p.index for p in me.polygons if p.center.y < -0.62 and p.center.z < 0.72]
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in tirar], context='FACES')
    bm.to_mesh(me)
    bm.free()
    capuz.modifiers.new('grosso', 'SOLIDIFY').thickness = 0.1
    capuz.data.materials.append(M['moletom'])
    prender(capuz, pesc)
    for k in range(14):  # os dentes em volta da abertura
        a = math.radians(-205 + k * (230 / 13))
        caixa('dente', (0.17, 0.14, 0.2), (1.05 * math.cos(a), -0.92 + 0.25 * abs(math.cos(a)), 5.0 + 0.82 * math.sin(a) - 0.1),
              M['dente'], pesc, 0.03, rot=(0, -a + math.radians(90), 0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.36, segments=16, ring_count=8, location=(-0.52, -0.72, 6.02))
    olho = bpy.context.object
    olho.data.materials.append(M['olho'])
    prender(olho, pesc)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, segments=12, ring_count=6, location=(-0.5, -1.04, 5.98))
    pup = bpy.context.object
    pup.data.materials.append(M['pupila'])
    prender(pup, pesc)
    for g in (40, -40):
        caixa('curativo', (0.62, 0.06, 0.2), (0.55, -0.9, 5.9), M['curativo'], pesc, 0.03, rot=(math.radians(-38), math.radians(g), 0))
    for k, x in enumerate((-0.72, -0.42, -0.1, 0.22, 0.52, 0.78)):  # o cabelo espetado na testa
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.26, depth=0.6, location=(x, -0.78, 5.42 - 0.05 * (k % 2)),
                                        rotation=(math.radians(200), math.radians((x) * 25), 0))
        c = bpy.context.object
        c.data.materials.append(M['cabelo'])
        prender(c, pesc)
    caixa('cabelo_base', (1.72, 1.5, 0.35), (0, 0.05, 5.55), M['cabelo'], pesc, 0.1)
    rosto(os.path.join(tmp, 'rosto-confiante.png'), 'confiante')
    rosto(os.path.join(tmp, 'rosto-susto.png'), 'susto')
    J['rosto_a'] = plano_rosto('rosto_confiante', os.path.join(tmp, 'rosto-confiante.png'), (0, -0.815, 4.82), pesc)
    J['rosto_b'] = plano_rosto('rosto_susto', os.path.join(tmp, 'rosto-susto.png'), (0, -0.815, 4.82), pesc)
    return J


def corredor():
    piso = bpy.data.materials.new('piso')
    piso.use_nodes = True
    nt = piso.node_tree
    xad = nt.nodes.new('ShaderNodeTexChecker')
    xad.inputs['Scale'].default_value = 30
    xad.inputs['Color1'].default_value = (*hexa('#f4f1fb'), 1)
    xad.inputs['Color2'].default_value = (*hexa('#b9b3e6'), 1)
    coord = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(coord.outputs['Object'], xad.inputs['Vector'])
    b = nt.nodes['Principled BSDF']
    nt.links.new(xad.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.25
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0))
    ch = bpy.context.object
    ch.scale = (8, 60, 1)
    ch.data.materials.append(piso)
    amarelo, laranja = mat('parede', hexa('#ffc928'), 0.7), mat('faixa', hexa('#ff8a1e'), 0.7)
    azul, azul_esc = mat('armario', hexa('#2f7de1'), 0.35), mat('armario_det', hexa('#1c56a8'), 0.4)
    teto = mat('teto', hexa('#f6efe2'), 0.9)
    for x in (-4.05, 4.05):
        caixa('parede', (0.1, 60, 9), (x, 0, 4.5), amarelo)
        caixa('faixa', (0.14, 60, 0.6), (x, 0, 6.6), laranja)
        caixa('rodape', (0.16, 60, 0.35), (x, 0, 0.17), laranja)
    caixa('teto', (8.2, 60, 0.1), (0, 0, 9.05), teto)
    caixa('fundo', (8.2, 0.1, 9), (0, -30, 4.5), amarelo)
    caixa('porta_fundo', (3.2, 0.14, 6.2), (0, -29.95, 3.1), mat('porta_azul', hexa('#2f7de1'), 0.4))
    caixa('fundo2', (8.2, 0.1, 9), (0, 30, 4.5), amarelo)
    luz = mat('luz', (1, 1, 1), 0.5, emissao=(1, 0.97, 0.9), forca=1.6)
    for y in range(-26, 30, 6):
        caixa('luminaria', (2.6, 1.2, 0.12), (0, y, 8.95), luz)
        bpy.ops.object.light_add(type='AREA', location=(0, y, 8.7))
        a = bpy.context.object
        a.data.shape, a.data.size, a.data.size_y = 'RECTANGLE', 2.6, 1.2
        a.data.energy, a.data.color = 130, (1, 0.96, 0.88)
    especial = None
    for y in range(-28, 29):  # os armários na parede da esquerda
        if y % 9 == 4:
            continue
        o = caixa('armario', (0.6, 0.94, 5.4), (-3.7, y, 2.7), azul, chanfro=0.04)
        caixa('grade', (0.04, 0.5, 0.5), (-3.39, y, 4.5), azul_esc)
        caixa('puxador', (0.08, 0.1, 0.3), (-3.37, y + 0.3, 2.8), mat('metal', (0.6, 0.6, 0.65), 0.3) if y == -28 else bpy.data.materials['metal'])
        if y == ARMARIO_Y:
            especial = o
    porta, vidro = mat('porta', hexa('#f07818'), 0.5), mat('vidro', (0.5, 0.8, 1.0), 0.1, emissao=(0.45, 0.75, 1.0), forca=1.3)
    for y in range(-24, 28, 12):  # portas e janelas na parede da direita
        caixa('porta', (0.14, 2.6, 6.0), (3.98, y, 3.0), porta, chanfro=0.03)
        caixa('visor', (0.16, 0.9, 1.2), (3.97, y, 4.6), vidro)
        caixa('janela', (0.14, 3.6, 2.6), (3.98, y + 6, 4.6), vidro)
        caixa('moldura', (0.12, 3.9, 0.2), (3.97, y + 6, 3.2), mat('branco', (0.9, 0.9, 0.9)) if y == -24 else bpy.data.materials['branco'])
    # a luz verde que sai do armário
    bpy.ops.object.light_add(type='POINT', location=(-3.1, ARMARIO_Y, 2.8))
    lv = bpy.context.object
    lv.data.color, lv.data.energy, lv.data.shadow_soft_size = (0.3, 1.0, 0.25), 0, 0.4
    brilho = caixa('brilho', (0.06, 1.02, 5.46), (-3.42, ARMARIO_Y, 2.7), mat('brilho', (0, 0, 0), 0.5, emissao=(0.3, 1.0, 0.25), forca=0.0))
    return especial, lv, brilho


def chave(o, quadro, **v):
    for k, val in v.items():
        setattr(o, k, val)
        o.keyframe_insert(k, frame=quadro)


def animar(J, especial, lv, brilho):
    quadro_para = round(PAR * QPS)
    for f in range(1, 301):
        t = f / QPS
        andando = f < quadro_para
        y = Y0 - VEL * min(t, PAR)
        fase = 2 * math.pi * t / 0.62
        amp = 1.0 if andando else max(0.0, 1 - (f - quadro_para) / 4)
        pulo = 0.0
        if quadro_para <= f < quadro_para + 9:  # o pulinho de susto
            u = (f - quadro_para) / 9
            pulo = 0.45 * math.sin(math.pi * u)
        chave(J['raiz'], f, location=(0, y, pulo))
        chave(J['corpo'], f, location=(0, 0, 2.0 + 0.09 * abs(math.sin(fase)) * amp),
              rotation_euler=(math.radians(-4) * amp, 0, math.radians(3) * math.sin(fase) * amp))
        g = math.radians(38) * math.sin(fase) * amp
        chave(J['quadril_e'], f, rotation_euler=(g, 0, 0))
        chave(J['quadril_d'], f, rotation_euler=(-g, 0, 0))
        susto = 0.0 if andando else min(1.0, (f - quadro_para) / 5)
        chave(J['ombro_e'], f, rotation_euler=(-g * 0.9 * (1 - susto), math.radians(-28) * susto, 0))
        chave(J['ombro_d'], f, rotation_euler=(g * 0.9 * (1 - susto), math.radians(28) * susto, 0))
        vira = 0.0
        if f > 226:  # olha para o armário
            vira = math.radians(28) * min(1.0, (f - 226) / 8)
        chave(J['pescoco'], f, rotation_euler=(math.radians(3) * math.sin(fase * 2) * amp, 0, vira - math.radians(4) * math.sin(fase) * amp))
        for nome, some in (('rosto_a', not andando), ('rosto_b', andando)):
            J[nome].hide_render = some
            J[nome].keyframe_insert('hide_render', frame=f)
        # o armário treme e brilha depois que ele para
        if f >= quadro_para - 6:
            k = (f - (quadro_para - 6))
            forca = 0.5 + 0.5 * math.sin(k * 1.3)
            chave(especial, f, rotation_euler=(0, math.radians(1.6) * math.sin(k * 2.9), math.radians(2.2) * math.sin(k * 2.3)))
            lv.data.energy = 900 * (0.5 + 0.5 * forca)
            lv.data.keyframe_insert('energy', frame=f)
            b = brilho.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            b.default_value = 3 + 5 * forca
            b.keyframe_insert('default_value', frame=f)
        else:
            chave(especial, f, rotation_euler=(0, 0, 0))
            lv.data.energy = 0
            lv.data.keyframe_insert('energy', frame=f)


def olhar(cam, alvo):
    d = Vector(alvo) - cam.location
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def cameras(cena):
    def nova(nome, lente):
        c = bpy.data.cameras.new(nome)
        c.lens, c.sensor_fit, c.sensor_width = lente, 'VERTICAL', 36
        c.sensor_height = 36
        o = bpy.data.objects.new(nome, c)
        cena.collection.objects.link(o)
        return o
    yk = lambda f: Y0 - VEL * min(f / QPS, PAR)  # noqa: E731
    soco = lambda f, ini: 1 + 0.035 * max(0.0, 1 - (f - ini) / 5)  # noqa: E731  (o soco de zoom no corte)
    c1, c2, c3, c4 = nova('c1', 26), nova('c2', 22), nova('c3', 34), nova('c4', 20)
    for f in range(1, 301):
        if f <= 75:      # de frente e de baixo, ele vem andando
            c1.location = (0.7, -2.6 + 0.6 * f / 75, 1.1)
            olhar(c1, (0, yk(f) - 1, 3.9))
            c1.data.lens = 26 / soco(f, 1) * (1 + 0.04 * f / 75)
            c, o = c1.data, c1
        elif f <= 150:   # de lado, a câmera anda junto
            c2.location = (3.5, yk(f) - 2.4, 3.4)
            olhar(c2, (0, yk(f) - 0.5, 3.9))
            c2.data.lens = 22 / soco(f, 76) * (1 + 0.05 * (f - 76) / 75)
            c, o = c2.data, c2
        elif f <= 225:   # o rosto de perto; ele para e leva o susto
            c3.location = (0.25, yk(f) - 5.2, 4.9)
            olhar(c3, (0, yk(f), 4.95))
            k = 1.0 if f < 177 else 1.22 - 0.06 * max(0.0, 1 - (f - 177) / 5)
            c3.data.lens = 34 / soco(f, 151) * k * (1 + 0.04 * (f - 151) / 75)
            c, o = c3.data, c3
        else:            # da frente: o armário tremendo e brilhando, ele olhando
            c4.location = (3.2, ARMARIO_Y - 5.0 + 0.5 * (f - 226) / 75, 3.0)
            olhar(c4, (-1.33, ARMARIO_Y + 1.6, 3.5))
            c4.data.lens = 20 / soco(f, 226) * (1 + 0.06 * (f - 226) / 75)
            c, o = c4.data, c4
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_euler', frame=f)
        c.keyframe_insert('lens', frame=f)
    for f, o in ((1, c1), (76, c2), (151, c3), (226, c4)):
        mk = cena.timeline_markers.new(o.name, frame=f)
        mk.camera = o


def main():
    p = argparse.ArgumentParser()
    p.add_argument('saida')
    p.add_argument('--quadros', default='1-300')
    p.add_argument('--res', default='720x1280')
    p.add_argument('--amostras', type=int, default=24)
    p.add_argument('--salvar')
    a = p.parse_args(sys.argv[1:])
    os.makedirs(a.saida, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    addon_utils.enable('cycles')
    cena = bpy.context.scene
    cena.render.engine = 'CYCLES'
    cena.cycles.device = 'CPU'
    cena.cycles.samples = a.amostras
    cena.cycles.use_adaptive_sampling = True
    cena.cycles.use_denoising = True
    cena.cycles.max_bounces = 4
    cena.cycles.diffuse_bounces = 2
    cena.cycles.glossy_bounces = 2
    cena.cycles.caustics_reflective = cena.cycles.caustics_refractive = False
    cena.render.use_persistent_data = True
    L, A = (int(x) for x in a.res.split('x'))
    cena.render.resolution_x, cena.render.resolution_y, cena.render.resolution_percentage = L, A, 100
    cena.render.fps = QPS
    cena.frame_start, cena.frame_end = 1, 300
    cena.view_settings.view_transform = 'Standard'
    cena.view_settings.look = 'None'
    mundo = bpy.data.worlds.new('mundo')
    mundo.use_nodes = True
    fundo = mundo.node_tree.nodes['Background']
    fundo.inputs['Color'].default_value = (0.75, 0.85, 1.0, 1)
    fundo.inputs['Strength'].default_value = 0.35
    cena.world = mundo
    J = kromo(a.saida)
    especial, lv, brilho = corredor()
    for o in bpy.data.objects:
        if o.type == 'MESH':
            for pol in o.data.polygons:
                pol.use_smooth = False
    animar(J, especial, lv, brilho)
    cameras(cena)
    if a.salvar:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.salvar))
    ini, fim = (int(x) for x in a.quadros.split('-'))
    import time
    for f in range(ini, fim + 1):
        arq = os.path.join(a.saida, f'q{f:04d}.png')
        if os.path.exists(arq):
            continue
        t0 = time.time()
        cena.frame_set(f)
        cena.render.filepath = arq
        bpy.ops.render.render(write_still=True)
        print(f'quadro {f}: {time.time() - t0:.1f} s', flush=True)


if __name__ == '__main__':
    main()
