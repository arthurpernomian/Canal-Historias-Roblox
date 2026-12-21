# Mais 4 planos (21/12/2026) com a câmera andando junto de quem corre (na referência que gira), em vez de linha reta no mundo com arranque lento.
# Uso: blender -b cena-s11-leve.blend --python refaz2.py -- PASTA todos|f1,f2 [ESCALA%]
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
S, K, SV, RV, P, Z = H.S_K, H.R_K, H.SV, H.RV, H.R_POLT, H.Z_POLT
#   de, até, t0, t1, câmera (s, r, z) no começo e no fim, mira no começo e no fim, lente, giro, socos
T = [(944, 1060, 31.42, 35.32, (SV + 10, RV + 2.6, 4.2), (SV + 8, RV + 1.6, 4.5), (SV, RV - .6, 4.2), (SV, RV - .6, 4.3), (28, 32), (-4, 2), [(33.44, .06), (34.74, .08)]),
     (1062, 1117, 35.36, 37.20, (S + 19, K + 3.4, 4.8), (S + 17, K + 3.6, 4.6), (S + 1.7, K + 3.2, 4.0), (S + 1.7, K + 3.2, 4.0), (28, 31), (4, -2), []),
     (2716, 2812, 90.50, 93.72, (S + 17, K + 11.5, 4.3), (S + 15, K + 12.4, 4.5), (S + 8, K + 13, 4.4), (S + 8, K + 13, 4.4), (29, 32), (-4, 3), [(93.12, .1)]),
     (3247, 3358, 108.18, 111.92, (3, P + 8, Z + 5.4), (13, P + 34, Z + 12), (0, P, Z + 5.2), (0, P, Z + 5.0), (30, 28), (0, 0), [])]
cam = c.camera
for x in (cam, cam.data): x.animation_data_clear()
quais = None if a[1] == 'todos' else [int(x) for x in a[1].split(',')]
mix = lambda p, q, u: tuple(i + (j - i) * u for i, j in zip(p, q))
for de, ate, t0, t1, c0, c1, m0, m1, le, gi, so in T:
    for f in range(de, ate + 1):
        arq = os.path.join(a[0], f'q{f:05d}.png')
        if (quais and f not in quais) or os.path.exists(arq): continue
        c.frame_set(f)
        t = (f - 1) / 30
        u = max(0, min(1, (t - t0) / (t1 - t0)))
        loc, mira = H.V(H.mundo_de(t, *mix(c0, c1, u))), H.V(H.mundo_de(t, *mix(m0, m1, u)))
        cam.location, cam.rotation_euler = loc, H.M.cs.mirar(loc, mira)
        cam.rotation_euler.rotate_axis('Z', math.radians(gi[0] + (gi[1] - gi[0]) * u))
        cam.data.lens = (le[0] + (le[1] - le[0]) * u) * (1 + sum(k * math.exp(-(t - ts) * 8) for ts, k in so if t >= ts))
        cam.data.dof.focus_distance = (mira - loc).length - 0.7
        c.render.filepath = arq
        bpy.ops.render.render(write_still=True)
        print('OK', f, flush=True)
