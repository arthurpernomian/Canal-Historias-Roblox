# Métricas frame a frame por formato de história (mediana e faixa), mais sílabas por segundo e o começo (3 s).
import csv, json, re, statistics as st, sys
import os
S = os.environ.get('PASTA', '.')  # pasta com lista.txt, grupos.json, medidas/ e saida/
g = json.load(open(f'{S}/grupos.json'))
med = {r['id']: r for r in csv.DictReader(open(f'{S}/saida/medidas.csv'))}
def sil(w, lang):
    w = re.sub(r'[^a-zà-úç]', '', w.lower())
    if not w: return 0
    if lang == 'en':
        if len(w) > 2: w = re.sub(r'e$', '', w)
        return max(1, len(re.findall(r'[aeiouy]+', w)))
    return max(1, len(re.findall(r'[aeiouáéíóúâêôãõà]+', w)))
out = {}
for nome, ids in g.items():
    linhas = []
    for v in ids:
        r = med[v]; f = json.load(open(f'{S}/medidas/{v}-fala.json'))
        pal = [w for s in f['segmentos'] for w in s['palavras']]; lang = 'pt' if f['idioma'] == 'pt' else 'en'
        q = list(csv.DictReader(open(f'{S}/medidas/{v}-quadros.csv'))); t = [float(x['t']) for x in q]
        m3 = st.median(float(x['mexe']) for x, tt in zip(q, t) if tt < 3); mr = st.median(float(x['mexe']) for x, tt in zip(q, t) if tt >= 3)
        c3 = sum(int(x['corte']) for x, tt in zip(q, t) if tt < 3)
        p = list(csv.DictReader(open(f'{S}/medidas/{v}-planos.csv')))
        linhas.append({'duracao_s': float(r['duracao_s']), 'cortes_por_min': float(r['cortes_por_min']), 'plano_mediano_s': float(r['plano_mediano_s']),
                       'silabas_por_s_falando': sum(sil(w[2], lang) for w in pal) / max(1e-6, sum(w[1] - w[0] for w in pal)),
                       'fala_ocupa_pct': float(r['fala_ocupa_pct']), 'saturacao': float(r['saturacao_mediana']), 'brilho': float(r['luma_mediana']),
                       'movimento_mediano': float(r['mexe_mediano']), 'movimento_3s_vs_resto': m3 / max(1e-4, mr), 'cortes_nos_3s': c3,
                       'zoom_por_s_mediano': st.median(abs(float(x['zoom_por_s'])) for x in p), 'pan_por_s_mediano': st.median((float(x['pan_x_por_s'])**2 + float(x['pan_y_por_s'])**2) ** .5 for x in p),
                       'legenda': float(st.median(float(x['legenda']) for x in p))})
    out[nome] = {'videos': len(ids), **{k: [round(st.median(x[k] for x in linhas), 3), round(min(x[k] for x in linhas), 3), round(max(x[k] for x in linhas), 3)] for k in linhas[0]}}
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for n, d in out.items():
    print(n, d['videos'], 'vídeos')
    for k, v in d.items():
        if k != 'videos': print('   ', k, 'mediana', v[0], 'faixa', v[1], '–', v[2])
