# Junta as medidas frame a frame e a fala de cada referência numa tabela (CSV) e lista os ganchos.
# Bíblia padrão (26/12/2026): R01 cortes da lista única (retidos); R23 ocupação pela união dos intervalos, com a
# sobreposição guardada e as pausas de início e de cauda à parte; R14 erro se faltar vídeo.
import csv, json, os, statistics as st, sys
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # com python3 -I a pasta do script não entra sozinha
from _comum import S, bc, lista, medida, terminar

saida = sys.argv[1]
linhas, ganchos, falhas = [], [], []
for vid, canal in lista():
    try:
        m = medida(vid)
    except FileNotFoundError as e:
        falhas.append(str(e)); continue
    dur, fala = m['dur'], m['fala']
    durs = [float(x['dur']) for x in m['p']]
    occ, sobre = bc.ocupacao([(w['ini'], w['fim']) for w in fala], dur)
    pz = bc.pausas(fala)
    frases = [x.strip() for x in m['texto'].replace('?', '.').replace('!', '.').split('.') if x.strip()]
    n_cortes = bc.contar(m['eventos'], 'retido')
    linhas.append({'id': vid, 'canal': canal, 'idioma': m['idioma'], 'duracao_s': round(dur, 2), 'fps': round(m['qps'], 2),
                   'frames': len(m['q']), 'cortes': n_cortes, 'cortes_por_min': round(bc.taxa_por_minuto(n_cortes, dur), 1),
                   'plano_mediano_s': round(st.median(durs), 2), 'plano_mais_longo_s': round(max(durs), 2),
                   'palavras': len(fala), 'palavras_por_min': round(len(fala) / dur * 60),
                   'fala_ocupa_pct': None if occ is None else round(100 * occ, 1),
                   'fala_sobreposta_s': None if sobre is None else round(sobre, 2),
                   'pausas_maiores_ou_iguais_1s': sum(1 for x in pz if x >= 1.0),
                   'pausa_inicio_s': round(fala[0]['ini'], 2) if fala else None,
                   'cauda_s': round(dur - max(w['fim'] for w in fala), 2) if fala else None,
                   'primeira_fala_s': round(fala[0]['ini'], 2) if fala else None,
                   'luma_mediana': round(st.median(float(x['luma']) for x in m['q']), 3),
                   'saturacao_mediana': round(st.median(float(x['sat']) for x in m['q']), 3),
                   'mexe_mediano': (lambda v: None if v is None else round(v, 3))(
                       st.median([float(x['mexe']) for x in m['q'] if x['mexe'] not in ('', None)] or [float('nan')]))})
    ganchos.append({'id': vid, 'canal': canal, 'primeiras_frases': '. '.join(frases[:3]) + '.',
                    'ultimas_frases': '. '.join(frases[-2:]) + '.', 'texto': m['texto']})
os.makedirs(saida, exist_ok=True)
with open(f'{saida}/medidas.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)
json.dump(ganchos, open(f'{saida}/falas.json', 'w'), ensure_ascii=False, indent=1)
print(len(linhas), 'vídeos')
for k in ('duracao_s', 'cortes_por_min', 'plano_mediano_s', 'palavras_por_min', 'fala_ocupa_pct', 'primeira_fala_s'):
    v = [x[k] for x in linhas if x[k] is not None]
    print(k, 'mediana', round(st.median(v), 2), 'min', min(v), 'max', max(v))
terminar(len(linhas), falhas)
