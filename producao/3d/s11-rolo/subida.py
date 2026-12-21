# A subida (quadros 1926 a 2009) com a câmera nova, na cena já salva. Uso: blender -b cena-s11.blend --python subida.py -- PASTA f1,f2|todos [ESCALA%]
import sys, os, bpy
a = sys.argv[sys.argv.index('--') + 1:]
REPO = 'C:/Users/Pichau/Desktop/Projetos/Kromo3D/Canal-Historias-Roblox/producao/3d/s11-rolo'
sys.path.insert(0, REPO)
import historia as H
c = bpy.context.scene
pr = bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type != 'CPU'
c.cycles.device, c.cycles.samples, c.cycles.denoising_use_gpu = 'GPU', 24, True
c.render.use_motion_blur, c.render.use_persistent_data = False, True
if len(a) > 2: c.render.resolution_percentage = int(a[2])
cam = c.camera
for x in (cam, cam.data): x.animation_data_clear()
luzes = [bpy.data.objects[n] for n in ('cine_apoio', 'cine_principal', 'cine_contraluz')]
for o in luzes: o.animation_data_clear(); o.data.animation_data_clear()
V = H.V
if not c.get('leve'): H.SP.melhora(H.fi(0) - 0.05, H.fi(H.T_PARA1) + 0.2)
for f in (range(1926, 2010) if a[1] == 'todos' else [int(x) for x in a[1].split(',')]):
    arq = os.path.join(a[0], f'q{f:05d}.png')
    if os.path.exists(arq) and os.path.getsize(arq): continue
    c.frame_set(f)
    loc, mira, lente = H.cam_subida((f - 1) / 30)
    cam.location, cam.rotation_euler = loc, H.M.cs.mirar(loc, mira)
    cam.data.lens, cam.data.dof.focus_distance, cam.data.dof.aperture_fstop = lente, (mira - loc).length, 5.6
    m = cam.rotation_euler.to_matrix(); dr, up = m @ V((1, 0, 0)), V((0, 0, 1)); tr = m @ V((0, 0, 1)); tr = V((tr.x, tr.y, 0)).normalized()
    for o, p, e in zip(luzes, (loc + dr * .5 + up * 1.1, mira - dr * 5 + up * 4 + tr * 6, mira + dr * 5 + up * 6), (700, 2600, 1200)):
        o.location, o.rotation_euler, o.data.energy = p, (mira - p).to_track_quat('-Z', 'Y').to_euler(), e
    c.render.filepath = arq
    bpy.ops.render.render(write_still=True)
    k = [o for o in bpy.data.objects if o.name.startswith('kromo') and o.parent is None and o.type == 'EMPTY']
    print('OK', f, 'kromo', [(o.name, tuple(round(v, 1) for v in o.matrix_world.translation)) for o in k][:3], 'mira', tuple(round(v, 1) for v in mira), flush=True)
