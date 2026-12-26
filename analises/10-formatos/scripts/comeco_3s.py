# Confere o começo de cada referência: cortes e movimento nos primeiros 3 s contra o resto, e quando entra a primeira fala.
import csv, json, os, statistics as st
import os
S = os.environ.get('PASTA', '.')  # pasta com lista.txt, grupos.json, medidas/ e saida/
res = []
for l in open(f'{S}/lista.txt'):
    vid, canal, _ = l.strip().split('|')
    b = f'{S}/medidas/{vid}'
    if not os.path.exists(b + '-pronto'): continue
    q = list(csv.DictReader(open(b + '-quadros.csv')))
    t = [float(x['t']) for x in q]; dur = t[-1]
    c3 = sum(int(x['corte']) for x, tt in zip(q, t) if tt < 3)
    cr = sum(int(x['corte']) for x, tt in zip(q, t) if tt >= 3)
    m3 = st.median(float(x['mexe']) for x, tt in zip(q, t) if tt < 3)
    mr = st.median(float(x['mexe']) for x, tt in zip(q, t) if tt >= 3)
    f = json.load(open(b + '-fala.json'))
    pal = [w for s in f['segmentos'] for w in s['palavras']]
    res.append((vid, canal, round(c3 / 3 * 60, 1), round(cr / (dur - 3) * 60, 1), round(m3, 3), round(mr, 3), pal[0][0] if pal else None))
print('id canal cortes/min_3s cortes/min_resto mexe_3s mexe_resto 1a_fala_s')
for r in res: print(*r)
print('vídeos com mais cortes no começo:', sum(1 for r in res if r[2] > r[3]), 'de', len(res))
print('vídeos com mais movimento no começo:', sum(1 for r in res if r[4] > r[5]), 'de', len(res))
print('fala começa antes de 0,5 s:', sum(1 for r in res if r[6] is not None and r[6] < 0.5), 'de', len(res))
