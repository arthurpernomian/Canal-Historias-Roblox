# Confere o começo de cada referência: cortes e movimento nos primeiros 3 s contra o resto, e quando entra a 1ª fala.
# Bíblia padrão (26/12/2026): R01 os cortes saem da lista única de eventos (estado retido) nas duas janelas; R08/F12
# janelas [0, 3) e [3, fim); R30 razão de movimento só com base positiva; R14 lote incompleto termina com erro.
import statistics as st
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # com python3 -I a pasta do script não entra sozinha
from _comum import bc, lista, medida, terminar

res, falhas = [], []
for vid, canal in lista():
    try:
        m = medida(vid)
    except FileNotFoundError as e:
        falhas.append(str(e)); continue
    dur = m['dur']
    c3 = bc.taxa_por_minuto(bc.contar(m['eventos'], 'retido', 0, 3), min(3, dur))
    cr = bc.taxa_por_minuto(bc.contar(m['eventos'], 'retido', 3, dur), dur - 3)
    mex = [(float(x['t']), float(x['mexe'])) for x in m['q'] if x['mexe'] not in ('', None)]
    m3 = [v for t, v in mex if bc.dentro(t, 0, 3)]
    mr = [v for t, v in mex if bc.dentro(t, 3, dur)]
    m3, mr = (st.median(m3) if m3 else None), (st.median(mr) if mr else None)
    res.append((vid, canal, None if c3 is None else round(c3, 1), None if cr is None else round(cr, 1), m3, mr,
                bc.razao_segura(m3, mr), m['fala'][0]['ini'] if m['fala'] else None))
print('id canal cortes/min_[0,3) cortes/min_[3,fim) mexe_3s mexe_resto razao 1a_fala_s')
for r in res:
    print(*r)
valid = [r for r in res if r[2] is not None and r[3] is not None]
print('vídeos com mais cortes no começo:', sum(1 for r in valid if r[2] > r[3]), 'de', len(valid))
mv = [r for r in res if r[4] is not None and r[5] is not None]
print('vídeos com mais movimento no começo:', sum(1 for r in mv if r[4] > r[5]), 'de', len(mv),
      f'(razão indisponível, base sem movimento: {sum(1 for r in mv if r[6] is None)})')
print('fala começa antes de 0,5 s:', sum(1 for r in res if r[7] is not None and r[7] < 0.5), 'de', len(res))
terminar(len(res), falhas)
