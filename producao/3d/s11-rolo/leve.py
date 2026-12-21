# Faz a cena leve (cena-s11-leve.blend): junta imagens e materiais idênticos, simplifica malhas enormes de fundo e já aplica o chão e a ponta do rolo.
import bpy, hashlib, os, sys, time
from collections import defaultdict
sys.path.insert(0, 'C:/Users/Pichau/Desktop/Projetos/Kromo3D/Canal-Historias-Roblox/producao/3d/s11-rolo')
import solo_e_ponta
c = bpy.context.scene
def mem():
    import ctypes, ctypes.wintypes as w
    class P(ctypes.Structure): _fields_ = [('cb', w.DWORD), ('pf', w.DWORD)] + [(x, ctypes.c_size_t) for x in ('pw','ws','a','b','c','d','pu','pp')]
    p = P(); p.cb = ctypes.sizeof(p); k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = w.HANDLE
    ctypes.windll.psapi.GetProcessMemoryInfo(w.HANDLE(k.GetCurrentProcess()), ctypes.byref(p), p.cb)
    return f'RAM {p.pu/2**30:.1f} GB'
print('P aberta', mem(), flush=True)
solo_e_ponta.melhora(2.96, 3.98)
grupos = defaultdict(list)
for i in bpy.data.images:
    if i.source == 'FILE' and i.filepath:
        a = bpy.path.abspath(i.filepath)
        if os.path.exists(a): grupos[(hashlib.md5(open(a, 'rb').read()).hexdigest(), i.colorspace_settings.name, i.alpha_mode)].append(i)
troca, fora = {}, []
for v in grupos.values():
    for i in v[1:]: troca[i.as_pointer()] = v[0]; fora.append(i)
for t in [m.node_tree for m in bpy.data.materials if m.node_tree] + [w.node_tree for w in bpy.data.worlds if w.node_tree] + list(bpy.data.node_groups):
    for x in t.nodes:
        i = getattr(x, 'image', None)
        if i and i.as_pointer() in troca: x.image = troca[i.as_pointer()]
n = len(fora)
print('P trocas de imagem feitas', n, flush=True)
bpy.data.batch_remove(fora)
print('P imagens juntadas', n, 'ficaram', len(bpy.data.images), flush=True)
def assina(m):
    nt = m.node_tree; ix = {x.name: k for k, x in enumerate(nt.nodes)}; r = []
    for x in nt.nodes:
        props = []
        for p in x.bl_rna.properties:
            if p.identifier in ('name', 'location', 'location_absolute', 'select', 'width', 'height', 'dimensions', 'parent', 'label', 'warning_propagation') or p.is_readonly: continue
            v = getattr(x, p.identifier)
            props.append((p.identifier, v.name if hasattr(v, 'name') else tuple(v) if hasattr(v, '__len__') and not isinstance(v, str) else str(v)))
        if hasattr(x, 'color_ramp'): props.append([(e.position, tuple(e.color)) for e in x.color_ramp.elements])
        r.append((x.bl_idname, props, [(tuple(s.default_value) if hasattr(s.default_value, '__len__') and not isinstance(s.default_value, str) else str(s.default_value)) if hasattr(s, 'default_value') else None for s in list(x.inputs) + list(x.outputs)]))
    r.append(sorted((ix[l.from_node.name], l.from_socket.identifier, ix[l.to_node.name], l.to_socket.identifier) for l in nt.links))
    return hashlib.md5(repr(r).encode()).hexdigest()
mats = defaultdict(list)
for m in bpy.data.materials:
    if m.name.startswith('mul_') and m.node_tree and not m.node_tree.animation_data and not m.animation_data: mats[assina(m)].append(m)
troca, fora = {}, []
for v in mats.values():
    for m in v[1:]: troca[m.as_pointer()] = v[0]; fora.append(m)
for me in bpy.data.meshes:
    for k, m in enumerate(me.materials):
        if m and m.as_pointer() in troca: me.materials[k] = troca[m.as_pointer()]
usados = [m for m in fora if m.users - m.use_fake_user]
print('P materiais ainda em uso (ficam)', len(usados), flush=True)
fora = [m for m in fora if not (m.users - m.use_fake_user)]
n = len(fora)
bpy.data.batch_remove(fora)
print('P materiais juntados', n, 'ficaram', len(bpy.data.materials), flush=True)
for nome, r in (('coastal_cliff', 0.12), ('island_tree', 0.30), ('mesh.', 0.45)):
    for me in list(bpy.data.meshes):
        if me.users and me.name.startswith(nome) and len(me.polygons) > 150000:
            o = bpy.data.objects.new('dec', me); c.collection.objects.link(o)
            d = o.modifiers.new('d', 'DECIMATE'); d.ratio = r
            bpy.context.view_layer.update()
            dg = bpy.context.evaluated_depsgraph_get()
            nova = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
            print('P malha', me.name, len(me.polygons), '->', len(nova.polygons), flush=True)
            bpy.data.objects.remove(o); me.user_remap(nova)
bpy.data.orphans_purge(do_recursive=True)
c['leve'] = True
bpy.ops.wm.save_as_mainfile(filepath='C:/Users/Pichau/Desktop/Projetos/Kromo3D/render-s11/cena-s11-leve.blend', compress=False)
print('P salva', round(os.path.getsize(bpy.data.filepath) / 2**30, 2), 'GB', mem(), flush=True)
