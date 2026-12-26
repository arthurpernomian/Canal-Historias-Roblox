# Junta as medidas frame a frame e a fala de cada referência numa tabela (CSV + Markdown) e lista os ganchos.
import csv, json, os, statistics as st, sys
import os
S = os.environ.get('PASTA', '.')  # pasta com lista.txt, grupos.json, medidas/ e saida/
saida = sys.argv[1]
linhas, ganchos = [], []
for l in open(f'{S}/lista.txt'):
    vid, canal, _ = l.strip().split('|')
    b = f'{S}/medidas/{vid}'
    if not os.path.exists(b + '-pronto'):
        continue
    q = list(csv.DictReader(open(b + '-quadros.csv')))
    p = list(csv.DictReader(open(b + '-planos.csv')))
    f = json.load(open(b + '-fala.json'))
    n = len(q); t_ult = float(q[-1]['t']); qps = (n - 1) / t_ult; dur = t_ult + 1 / qps
    durs = [float(x['dur']) for x in p]
    pal = [w for s in f['segmentos'] for w in s['palavras']]
    fala_t = sum(w[1] - w[0] for w in pal)
    pausas = [pal[i + 1][0] - pal[i][1] for i in range(len(pal) - 1)]
    texto = ' '.join(s['texto'] for s in f['segmentos'])
    frases = [x.strip() for x in texto.replace('?', '.').replace('!', '.').split('.') if x.strip()]
    linhas.append({'id': vid, 'canal': canal, 'idioma': f['idioma'], 'duracao_s': round(dur, 1), 'fps': round(qps, 1), 'frames': n,
                   'cortes': len(p) - 1, 'cortes_por_min': round((len(p) - 1) / dur * 60, 1),
                   'plano_mediano_s': round(st.median(durs), 2), 'plano_mais_longo_s': round(max(durs), 2),
                   'palavras': len(pal), 'palavras_por_min': round(len(pal) / dur * 60),
                   'fala_ocupa_pct': round(100 * fala_t / dur), 'pausas_maiores_1s': sum(1 for x in pausas if x > 1),
                   'primeira_fala_s': round(pal[0][0], 2) if pal else None,
                   'luma_mediana': round(st.median(float(x['luma']) for x in q), 3),
                   'saturacao_mediana': round(st.median(float(x['sat']) for x in q), 3),
                   'mexe_mediano': round(st.median(float(x['mexe']) for x in q), 3)})
    ganchos.append({'id': vid, 'canal': canal, 'primeiras_frases': '. '.join(frases[:3]) + '.', 'ultimas_frases': '. '.join(frases[-2:]) + '.',
                    'texto': texto})
os.makedirs(saida, exist_ok=True)
with open(f'{saida}/medidas.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)
json.dump(ganchos, open(f'{saida}/falas.json', 'w'), ensure_ascii=False, indent=1)
print(len(linhas), 'vídeos')
for k in ('duracao_s', 'cortes_por_min', 'plano_mediano_s', 'palavras_por_min', 'fala_ocupa_pct', 'primeira_fala_s'):
    v = [x[k] for x in linhas if x[k] is not None]
    print(k, 'mediana', round(st.median(v), 2), 'min', min(v), 'max', max(v))
