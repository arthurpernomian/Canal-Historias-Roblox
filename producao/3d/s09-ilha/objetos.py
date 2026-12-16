"""A rosquinha (inteira e mordida) e os objetos de mão do S09. Só aparecem nos planos que pedem (historia.MOSTRA)."""
import math
import os
import random

import bpy
from mathutils import Vector

import gente as G
import motor as M
from motor import B, caixa, forma, mat, prende

V = Vector
AQUI = os.path.dirname(os.path.abspath(__file__))


def _rosca(nome, R, r, m, dentro, cortes, cobertura=False, semente=1):
    """Anel em pé no plano XZ (a cara para -Y). cortes = [(x, z, raio)] das mordidas; a parte mordida fica com a massa clara."""
    A, K = 260, 46
    vs, fs, ms, mordido = [], [], [], []
    for i in range(A):
        a = 2 * math.pi * i / A
        for k in range(K):
            b = 2 * math.pi * k / K
            y = -r * math.cos(b) * (0.98 if cobertura else 0.92)
            q = R + r * math.sin(b)
            if cobertura:                                               # só a frente, com a borda escorrida
                lim = r * (0.10 + 0.16 * math.sin(a * 7 + semente) + 0.10 * math.sin(a * 13))
                if y > lim:
                    y, q = lim, R + r * 0.90 * math.sin(b)
            lim, tocou = 9.0, False
            for cx, cz, cr in cortes:                                    # até onde vai a massa neste raio: a borda da mordida
                p = cx * math.cos(a) + cz * math.sin(a)
                d2 = cx * cx + cz * cz - p * p
                if p > 0 and d2 < cr * cr:
                    lim = min(lim, p - math.sqrt(cr * cr - d2))
            if q > lim:
                q, tocou = max(lim, R * 0.56), True
            vs.append((q * math.cos(a), y, q * math.sin(a)))
            mordido.append(tocou)
    for i in range(A):
        for k in range(K):
            f = (i * K + k, i * K + (k + 1) % K, ((i + 1) % A) * K + (k + 1) % K, ((i + 1) % A) * K + k)
            fs.append(f)
            ms.append(int(all(mordido[j] for j in f)))
    me = bpy.data.meshes.new(nome)
    me.from_pydata(vs, [], fs)
    me.materials.append(m)
    me.materials.append(dentro)
    me.polygons.foreach_set('material_index', ms)
    me.polygons.foreach_set('use_smooth', [True] * len(fs))
    me.validate()
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def rosquinha(nome, mordida=False, raio=0.62, cor='#ff5fa2', brilho=0.0):
    """Cobertura colorida com granulado. Devolve o vazio que carrega tudo, na origem, com a cara para -Y."""
    e = M.r6.vazio(nome, (0, 0, 0))
    R, r = raio, raio * 0.50
    massa, miolo = mat('massa_rosq', '#d98f45', 0.7), mat('massa_miolo', '#f7dba0', 0.85)
    cob = mat(f'cobertura{cor}{brilho}', cor, 0.12, emissao=brilho, relevo=False)
    cortes = []
    if mordida:
        for g in (28, 52, 76):
            a = math.radians(g)
            cortes.append((1.46 * R * math.cos(a), 1.46 * R * math.sin(a), 0.62 * R))
    partes = [_rosca(nome + '_massa', R, r, massa, miolo, cortes), _rosca(nome + '_cob', R, r * 1.10, cob, miolo, [(x, z, c * 1.04) for x, z, c in cortes], True, len(nome))]
    rnd = random.Random(4)
    for k in range(46):
        a, b = rnd.uniform(0, 2 * math.pi), rnd.uniform(-1.0, 1.0)
        x, z = (R + r * 1.1 * math.sin(b)) * math.cos(a), (R + r * 1.1 * math.sin(b)) * math.sin(a)
        if any(math.hypot(x - cx, z - cz) < cr * 1.14 for cx, cz, cr in cortes):
            continue
        c = ('#ffffff', '#ffe14a', '#4fd0ff', '#7be04a', '#b06bff')[k % 5]
        partes.append(forma(nome + '_gr', 'cilindro', (x, -r * 1.08 * math.cos(b), z), mat('plast_gr' + c, c, 0.35), giro=(b * math.sin(a) * 0.9, rnd.uniform(0, 3.1), 0), vertices=8, radius=raio * 0.04, depth=raio * 0.21))
    for o in partes:
        prende(o, e)
    return e


def poe_em(e, J, junta, pos, giro=(0, 0, 0), esc=1.0):
    """Prende um objeto numa junta do boneco. pos = relativa ao chão dele, na pose parada."""
    bpy.context.view_layer.update()
    e.location = J['raiz'].matrix_world @ V(pos)
    e.rotation_euler, e.scale = giro, (esc,) * 3
    return prende(e, J[junta])


def rolo(nome='rolo'):
    """O rolo de massa, no eixo Y."""
    e = M.r6.vazio(nome, (0, 0, 0))
    m, m2 = mat('madeira_rolo', '#d9a05a', 0.5), mat('madeira_rolo2', '#8a4f24', 0.5)
    forma(nome + '_c', 'cilindro', (0, 0, 0), m, giro=(math.pi / 2, 0, 0), pai=e, vertices=36, radius=0.27, depth=1.9)
    for s in (-1, 1):
        forma(nome + '_p', 'cilindro', (0, s * 1.2, 0), m2, giro=(math.pi / 2, 0, 0), pai=e, vertices=24, radius=0.11, depth=0.6)
        forma(nome + '_b', 'esfera', (0, s * 1.5, 0), m2, pai=e, radius=0.14)
    return e


def vaso(nome='vaso'):
    e = M.r6.vazio(nome, (0, 0, 0))
    forma('vaso_c', 'cone', (0, 0, 0.5), mat('massa_vaso', '#d0642e', 0.8), pai=e, vertices=32, radius1=0.45, radius2=0.66, depth=1.0)
    forma('vaso_b', 'anel', (0, 0, 1.0), mat('massa_vaso', '#d0642e', 0.8), pai=e, major_radius=0.64, minor_radius=0.09)
    r = random.Random(6)
    for k in range(13):
        a, i = k * 2.4, r.uniform(0.25, 0.9)
        forma('vaso_f', 'esfera', (0.5 * math.cos(a) * i, 0.5 * math.sin(a) * i, 1.5 + 0.55 * (1 - i)), folha(k), (0.28, 0.12, 0.85), giro=(math.sin(a) * -i, math.cos(a) * i, a), pai=e, radius=0.7, segments=18, ring_count=10)
    for s in (-1, 1):                                                   # duas florzinhas: parece um rosto olhando para ele
        forma('vaso_fl', 'esfera', (s * 0.24, -0.42, 1.65), mat('plast_flor#ff7aa8', '#ff7aa8', 0.5), pai=e, radius=0.15)
        forma('vaso_fm', 'esfera', (s * 0.24, -0.55, 1.65), mat('plast_flor#ffd23a', '#ffd23a', 0.5), pai=e, radius=0.07)
    return e


def folha(k):
    return mat(f'folha{k % 3}', ('#59b82e', '#7ad13a', '#3f9a2a')[k % 3], 0.8)


def medalha(J):
    ou, fi = mat('metal_coroa', '#f0c030', 0.22, metal=1.0), mat('lona_fita', '#2f62c8', 0.7)
    for s in (-1, 1):
        caixa('med_f', (0.18, 0.07, 1.15), (s * 0.30, -0.60, 3.48), fi, (0, s * 0.50, 0), pai=J['tronco'], chanfro=0.02)
    forma('med_d', 'cilindro', (0, -0.68, 2.78), ou, giro=(math.pi / 2, 0, 0), pai=J['tronco'], vertices=40, radius=0.40, depth=0.13)


def medalha_mao(J):
    """A medalha pendurada na mão do prefeito."""
    ou, fi = mat('metal_coroa', '#f0c030', 0.22, metal=1.0), mat('lona_fita', '#2f62c8', 0.7)
    e = M.r6.vazio('med_p', (0, 0, 0))
    for s in (-1, 1):
        caixa('med_pf', (0.14, 0.06, 1.2), (s * 0.28, 0, -0.55), fi, (0, s * 0.42, 0), pai=e, chanfro=0.02)
    forma('med_pd', 'cilindro', (0, 0, -1.35), ou, giro=(math.pi / 2, 0, 0), pai=e, vertices=40, radius=0.42, depth=0.12)
    return poe_em(e, J, 'ombro_d', (-1.5, 0.35, 1.9), (math.pi / 2, 0, 0))


def microfone(J, nome):
    e = M.r6.vazio(nome, (0, 0, 0))
    forma(nome + '_c', 'cilindro', (0, -0.35, 0), mat('plast_preto', '#17181c', 0.5), giro=(math.pi / 2, 0, 0), pai=e, vertices=24, radius=0.12, depth=1.0)
    forma(nome + '_b', 'esfera', (0, -0.98, 0), mat('metal_mic', '#c9ccd2', 0.3, metal=1.0), pai=e, radius=0.25)
    return poe_em(e, J, 'ombro_d', (-1.5, -0.3, 1.95))


def cetro(J):
    """O cetro do rei: um desentupidor."""
    e = M.r6.vazio('cetro', (0, 0, 0))
    forma('cetro_c', 'cilindro', (0, -0.9, 0), mat('madeira_rolo', '#d9a05a', 0.5), giro=(math.pi / 2, 0, 0), pai=e, vertices=24, radius=0.09, depth=3.0)
    forma('cetro_b', 'esfera', (0, -2.5, 0), mat('plast_desent', '#d8302c', 0.4), (1, 0.8, 1), pai=e, radius=0.46)
    return poe_em(e, J, 'ombro_d', (-1.5, -0.1, 2.0))


def folhas(J):
    """O Marcão árvore: folhas na cabeça e nos braços, e um passarinho."""
    r = random.Random(9)

    def galho(c, n, raio, junta):
        for k in range(n):
            a = k * 2.4
            o = forma('folha_m', 'esfera', c + V((raio * math.cos(a) * r.uniform(0.3, 1), raio * 0.8 * math.sin(a) * r.uniform(0.3, 1), r.uniform(0.0, 0.5))), folha(k), (0.5, 0.18, 1.0), giro=(math.sin(a) * -0.6, math.cos(a) * 0.8, a), radius=0.34, segments=14, ring_count=8)
            prende(o, J[junta])
    bpy.context.view_layer.update()
    galho(J['cabeca'].matrix_world.translation + V((0, 0, 0.85)), 26, 0.95, 'cabeca')
    for l, s in (('d', -1), ('e', 1)):
        galho(J['raiz'].matrix_world @ V((s * 1.5, 0, 1.9)), 11, 0.6, 'ombro_' + l)
    for o in B.pintinho(J):
        o.location.z += 0.40


def foto(J):
    """A foto antiga do Tito, que ele segura na frente do peito."""
    from PIL import Image, ImageOps
    arq = os.path.join(AQUI, 'foto-tito.jpg')
    im = Image.open(arq).convert('RGB') if os.path.exists(arq) else Image.new('RGB', (600, 700), (200, 170, 130))
    im = ImageOps.colorize(ImageOps.autocontrast(ImageOps.grayscale(im)), (58, 34, 20), (250, 226, 182))
    q = Image.new('RGB', (720, 860), (246, 238, 218))
    q.paste(im.resize((620, 690)), (50, 50))
    e, pp = M.r6.vazio('foto', (0, 0, 0)), mat('caixa_foto', '#e8dcc0', 0.8)
    caixa('foto_p', (1.9, 0.06, 2.27), (0, 0, 0), {'frente': B.estilo.mat_imagem('foto_tito', q, 0.6), 'tras': pp, 'lado': pp}, pai=e, chanfro=0)
    return poe_em(e, J, 'tronco', (0, -1.75, 2.45), (-0.12, 0, 0))


def bandeja(J):
    """A bandeja de rosquinhas, nas duas mãos."""
    e = M.r6.vazio('band', (0, 0, 0))
    caixa('band_c', (3.6, 1.7, 0.12), (0, 0, 0), mat('metal_bandeja', '#c9d0da', 0.3, metal=1.0), pai=e, chanfro=0.04)
    for k, (x, y, c) in enumerate(((-1.15, -0.1, '#ff5fa2'), (0, -0.1, '#6b3518'), (1.15, -0.1, '#ff5fa2'), (-0.55, 0.15, '#ffe9a8'), (0.6, 0.15, '#6b3518'))):
        o = rosquinha(f'band_r{k}', False, 0.46, c)
        o.location, o.rotation_euler = (x, y, 0.28 + 0.42 * (k > 2)), (-math.pi / 2 + 0.25, 0, k)
        prende(o, e)
    return poe_em(e, J, 'tronco', (0, -2.0, 2.95))


def objetos(J):
    """{nome: [malhas]}. O nome é o que aparece em MOSTRA."""
    out = {}

    def novo(dono, nome, fz):
        if dono in J:
            antes = set(bpy.data.objects)
            fz(J[dono])
            out[nome] = [o for o in bpy.data.objects if o not in antes and o.type == 'MESH']
    em_pe, boca = (math.pi / 2, 0, 0), (0, math.radians(38), 0)
    # 'em_pe': com o braço esticado para a frente, a rosquinha fica de pé, de cara para o dono
    novo('kromo', 'rosq_k', lambda k: poe_em(rosquinha('rosq_k'), k, 'ombro_d', (-1.5, -0.72, 2.05)))
    novo('kromo', 'rosq_km', lambda k: poe_em(rosquinha('rosq_km', True), k, 'ombro_d', (-1.5, 0, 1.45), em_pe))
    novo('kromo', 'rosq_boca', lambda k: poe_em(rosquinha('rosq_boca', True, 0.42), k, 'pescoco', (0.0, -1.0, 3.95), boca))
    novo('kromo', 'medalha', medalha)
    novo('kromo', 'microfone', lambda k: microfone(k, 'mic_k'))
    novo('tito', 'rosq_tm', lambda t: poe_em(rosquinha('rosq_tm', True), t, 'ombro_d', (-1.5, 0, 1.45), em_pe))
    novo('tito', 'rosq_tboca', lambda t: poe_em(rosquinha('rosq_tboca', True, 0.42), t, 'pescoco', (0.0, -1.0, 3.95), boca))
    novo('tito', 'foto_t', foto)
    novo('bento', 'rolo_b', lambda b: poe_em(rolo('rolo_b'), b, 'ombro_d', (-1.5, -0.55, 2.0)))
    novo('bento', 'bandeja_b', bandeja)
    novo('marcao', 'vaso_m', lambda m: poe_em(vaso('vaso_m'), m, 'tronco', (0, -1.45, 1.5)))
    novo('marcao', 'folhas_m', folhas)
    novo('zeca', 'cetro', cetro)
    novo('cantor', 'mic_c', lambda c: microfone(c, 'mic_c'))
    novo('prefeito', 'medalha_p', medalha_mao)
    return out
