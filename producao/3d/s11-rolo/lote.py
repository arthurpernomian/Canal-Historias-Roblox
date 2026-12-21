# Renderiza um lote de quadros da cena salva (cena-s11.blend), pulando os que já existem. Uso: blender -b cena-s11.blend --python lote.py -- PASTA AMOSTRAS DE ATE [CUDA|OPTIX] [f1,f2|-] [ESCALA%]
# Os 608 quadros do refaz.py e do refaz2.py são pulados (aqui as câmeras são as antigas), a não ser que venham na lista.
import os, sys, time, bpy
a = sys.argv[sys.argv.index('--') + 1:]
pasta, amostras, de, ate = a[0], int(a[1]), int(a[2]), int(a[3])
c = bpy.context.scene
pr = bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type = a[4] if len(a) > 4 else 'OPTIX'
pr.get_devices()
for d in pr.devices:
    d.use = d.type != 'CPU'
c.cycles.device, c.cycles.samples = 'GPU', amostras
c.cycles.denoising_use_gpu = True
c.render.use_motion_blur = False
c.render.use_persistent_data = True
if len(a) > 6: c.render.resolution_percentage = int(a[6])
REFEITOS = {f for i, j in ((944, 1060), (1062, 1117), (1118, 1243), (1667, 1700), (2716, 2812), (3247, 3358), (3431, 3496)) for f in range(i, j + 1)}
# as ondas só andam nos planos em que o mar está em destaque; no resto ficam paradas ao longe (recalcular custa 2,2 s por quadro)
MAR = ((3.4, 9.2), (25.3, 29.2), (49.9, 53.1), (54.0, 55.6), (65.4, 67.0), (71.7, 75.0), (103.2, 108.2))
mar = bpy.data.objects['oceano_s11']
ondas = next(m for m in mar.modifiers if m.type == 'OCEAN')
mar.animation_data_clear()
sys.path.insert(0, 'C:/Users/Pichau/Desktop/Projetos/Kromo3D/Canal-Historias-Roblox/producao/3d/s11-rolo')
import solo_e_ponta
if not c.get('leve'): solo_e_ponta.melhora(2.96, 3.98)             # fi(0) - 0,05 a fi(102,9) + 0,2
for f in ([int(x) for x in a[5].split(',')] if len(a) > 5 and a[5] != '-' else [x for x in range(de, ate + 1) if x not in REFEITOS]):
    arq = os.path.join(pasta, f'q{f:05d}.png')
    if os.path.exists(arq) and os.path.getsize(arq):
        continue
    t0, t = time.time(), (f - 1) / 30
    if any(i <= t <= j for i, j in MAR):
        ondas.time = (f - 1) / 30                    # o mesmo relógio da cena: 60 s em 1800 quadros
    c.frame_set(f)
    c.render.filepath = arq
    bpy.ops.render.render(write_still=True)
    print('OK', f, f'{time.time() - t0:.1f}s', flush=True)
