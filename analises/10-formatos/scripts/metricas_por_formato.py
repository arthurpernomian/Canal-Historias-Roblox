# Métricas frame a frame por formato de história (mediana e faixa), sílabas por segundo e o começo (3 s).
# Bíblia padrão (26/12/2026):
# - R41: tabela impressa e JSON saem do MESMO dicionário, com os valores por vídeo também gravados (sem recontar);
# - R22: sílabas por biblia_comum.silabas; só português e inglês têm regra; aproximado (não cruzar línguas sem calibrar);
# - R30: razão de movimento 3 s x resto só com base positiva (senão None, e conta quantos ficaram sem);
# - R40: pan = módulo do vetor (x, y) por plano, mesma fórmula em todos; R01 cortes da lista única; R17 branco_faixa.
import json, statistics as st, sys
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # com python3 -I a pasta do script não entra sozinha
from _comum import S, bc, medida, terminar

g = json.load(open(f'{S}/grupos.json'))
out, por_video, falhas = {}, {}, []
for nome, ids in g.items():
    linhas = []
    for v in ids:
        try:
            m = medida(v)
        except FileNotFoundError as e:
            falhas.append(f'{nome}: {e}'); continue
        lang = 'pt' if m['idioma'] == 'pt' else ('en' if m['idioma'] == 'en' else None)
        fala, dur, q, p = m['fala'], m['dur'], m['q'], m['p']
        sil = [bc.silabas(w['palavra'], lang) for w in fala] if lang else []
        uni = bc.uniao_intervalos([(w['ini'], w['fim']) for w in fala])
        falando = sum(b - a for a, b in uni)
        mex = [(float(x['t']), float(x['mexe'])) for x in q if x['mexe'] not in ('', None)]
        m3 = [x for t, x in mex if bc.dentro(t, 0, 3)]; mr = [x for t, x in mex if bc.dentro(t, 3, dur)]
        branco = 'branco_faixa' if 'branco_faixa' in p[0] else 'legenda'
        pan = [(float(x['pan_x_por_s']) ** 2 + float(x['pan_y_por_s']) ** 2) ** .5 for x in p if x['pan_x_por_s'] not in ('', None)]
        zoom = [abs(float(x['zoom_por_s'])) for x in p if x['zoom_por_s'] not in ('', None)]
        occ, _ = bc.ocupacao(uni, dur)
        n_cortes = bc.contar(m['eventos'], 'retido')
        d = {'duracao_s': dur, 'cortes_por_min': bc.taxa_por_minuto(n_cortes, dur),
             'plano_mediano_s': st.median(float(x['dur']) for x in p),
             'silabas_por_s_falando': (sum(sil) / falando) if sil and falando else None,
             'fala_ocupa_pct': None if occ is None else 100 * occ,
             'saturacao': st.median(float(x['sat']) for x in q), 'brilho': st.median(float(x['luma']) for x in q),
             'movimento_mediano': st.median(x for _, x in mex) if mex else None,
             'movimento_3s_vs_resto': bc.razao_segura(st.median(m3) if m3 else None, st.median(mr) if mr else None),
             'cortes_nos_3s': bc.contar(m['eventos'], 'retido', 0, 3),
             'zoom_por_s_mediano': st.median(zoom) if zoom else None, 'pan_por_s_mediano': st.median(pan) if pan else None,
             'branco_faixa': st.median(float(x[branco]) for x in p if x[branco] not in ('', None))}
        linhas.append(d); por_video[v] = {'formato': nome, 'idioma': m['idioma'], **d}
    res = {'videos': len(linhas)}
    for k in (linhas[0] if linhas else {}):
        v = [x[k] for x in linhas if x[k] is not None]
        res[k] = [round(st.median(v), 3), round(min(v), 3), round(max(v), 3), len(v)] if v else None
    out[nome] = res
json.dump({'grupos': out, 'por_video': por_video, 'nota': 'cada lista é [mediana, mínimo, máximo, n válidos]; '
           'sílabas aproximadas (R22); razão sem base positiva = null (R30)'}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for n, d in out.items():
    print(n, d['videos'], 'vídeos')
    for k, v in d.items():
        if k != 'videos':
            print('   ', k, 'indisponível' if v is None else f'mediana {v[0]} faixa {v[1]} – {v[2]} (n={v[3]})')
terminar(sum(d['videos'] for d in out.values()), falhas)
