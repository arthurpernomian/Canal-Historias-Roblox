# Refaz os 3 planos com defeito (21/12/2026) na cena já salva: a câmera entrava na cabeça do vovô (37 a 41 s) e a multidão tapava
# o Kromo (55 s) e o tio (114 s). Uso: blender -b cena-s11-leve.blend --python refaz.py -- PASTA todos|f1,f2 [ESCALA%]
import sys, os, math, bpy
a = sys.argv[sys.argv.index('--') + 1:]
sys.path.insert(0, 'C:/Users/Pichau/Desktop/Projetos/Kromo3D/Canal-Historias-Roblox/producao/3d/s11-rolo')
import historia as H
c = bpy.context.scene
pr = bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type != 'CPU'
c.cycles.device, c.cycles.samples, c.cycles.denoising_use_gpu = 'GPU', 24, True
c.render.use_motion_blur, c.render.use_persistent_data = False, True
if len(a) > 2: c.render.resolution_percentage = int(a[2])
V, cam, multi = H.V, c.camera, bpy.data.objects['multidao_s11']
FAIXAS = [('vovo', 1118, 1243), ('acelerou', 1667, 1700), ('tio', 3431, 3496)]


def cam_acelerou(f):
    """Baixa, na frente do Kromo, com o rolo subindo atrás dele; treme com a pedra."""
    t = (f - 1) / 30
    u = (t - 55.54) / (56.66 - 55.54)
    tr = 0.05 * math.sin(f * 2.1)
    loc = V(H.mundo_de(t, H.S_K + 15 - 4 * u, H.R_K - 5 + 1.5 * u, 1.9 + tr))
    mira = V(H.mundo_de(t, H.S_K - 6, H.R_K + 1.0, 10.5 + 1.5 * u - tr))
    cam.location, cam.rotation_euler = loc, H.M.cs.mirar(loc, mira)
    cam.rotation_euler.rotate_axis('Z', math.radians(-5 + 10 * u))
    cam.data.lens, cam.data.dof.focus_distance = 19, (V(H.mundo_de(t, H.S_K, H.R_K, 4)) - loc).length
    k = V(H.mundo_de(t, H.S_K, H.R_K, 4.5))
    m = cam.rotation_euler.to_matrix(); dr, up = m @ V((1, 0, 0)), V((0, 0, 1)); ca = loc - k; ca.z = 0; ca.normalize()
    for n, p, e in (('cine_apoio', k + ca * 7 + dr * 3 + up * 2, 500), ('cine_principal', k + ca * 6 - dr * 5 + up * 5, 1900), ('cine_contraluz', k - ca * 5 + dr * 4 + up * 7, 1200)):
        o = bpy.data.objects[n]
        o.animation_data_clear(); o.data.animation_data_clear()
        o.location, o.rotation_euler, o.data.energy = p, (k - p).to_track_quat('-Z', 'Y').to_euler(), e


def limpa(faixa, raio):
    """Tira da multidão, só neste plano, quem fica entre a câmera e o boneco (ou colado nela)."""
    fora = set()
    me = multi.data
    for f in range(faixa[1], faixa[2] + 1, 3):
        c.frame_set(f)
        if faixa[0] == 'acelerou': cam_acelerou(f); bpy.context.view_layer.update()
        alvo = bpy.data.objects[{'acelerou': 'kromo', 'tio': 'marcao'}[faixa[0]]].matrix_world.translation.copy()
        p, q = cam.matrix_world.translation.copy(), alvo
        p.z = q.z = 0
        m, d = multi.matrix_world, (q - p)
        for i, v in enumerate(me.vertices):
            w = m @ v.co; w.z = 0
            u = max(-0.15, min(1.1, (w - p).dot(d) / d.length_squared))
            if (w - p - d * u).length < raio: fora.add(i)
    pos = {i: me.vertices[i].co.copy() for i in fora}
    for i in fora: me.vertices[i].co.z = -5000          # some por baixo do chão
    me.update()
    print('tirados', faixa[0], len(fora), flush=True)
    return pos


quais = None if a[1] == 'todos' else [int(x) for x in a[1].split(',')]
for fx in sorted(FAIXAS, key=lambda x: ('tio', 'vovo', 'acelerou').index(x[0])):   # a câmera e as luzes perdem as chaves pelo caminho
    fs = [f for f in range(fx[1], fx[2] + 1) if quais is None or f in quais]
    fs = [f for f in fs if not os.path.exists(os.path.join(a[0], f'q{f:05d}.png'))]
    if not fs: continue
    if fx[0] != 'tio':
        for x in (cam, cam.data): x.animation_data_clear()
    pos = limpa(fx, 9.0) if fx[0] != 'vovo' else {}
    for f in fs:
        c.frame_set(f)
        if fx[0] == 'acelerou': cam_acelerou(f)
        if fx[0] == 'vovo':
            t = (f - 1) / 30
            u = (t - 37.24) / (41.42 - 37.24)
            loc = V(H.mundo_de(t, H.SV + 8.6 - 1.5 * u, H.RV + 1.6 - 0.6 * u, 4.7))
            mira = V(H.mundo_de(t, H.SV, H.RV, 4.35))
            soco = 1 + 0.08 * math.exp(-max(0, t - 41.12) * 8) * (t >= 41.12)
            cam.location, cam.rotation_euler = loc, H.M.cs.mirar(loc, mira)
            cam.data.lens = (32 + 3 * u) * soco
            cam.data.dof.focus_distance = (mira - loc).length - 0.7
        c.render.filepath = os.path.join(a[0], f'q{f:05d}.png')
        bpy.ops.render.render(write_still=True)
        print('OK', f, flush=True)
    for i, p in pos.items(): multi.data.vertices[i].co = p
    multi.data.update()
