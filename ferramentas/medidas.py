# Uso: python3 -I medidas.py planos.csv stt.json transcricao.txt DURACAO_SEG
# Cortes e palavras por minuto a cada 2 min, pausas, palavras por frase e % do texto em falas entre aspas.
import csv, json, sys, statistics, re
planos, stt, transc, dur = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
P = list(csv.DictReader(open(planos, encoding='utf-8')))
ds = [float(p['duracao_s']) for p in P]
def sec(t): m, s = t.split(':'); return int(m)*60+int(s)
print('planos', len(ds), 'cortes/min', round(len(ds)/(dur/60),1), 'mediana', statistics.median(ds),
      'entre 1 e 4 s', round(100*sum(1<=x<=4 for x in ds)/len(ds)), '%', '>8 s', sum(x>8 for x in ds))
blocos = {}
for p in P: blocos.setdefault(sec(p['inicio'])//120, 0); blocos[sec(p['inicio'])//120] += 1
print('cortes/min por bloco de 2 min', [round(v/2,1) for k, v in sorted(blocos.items())])
W = [w for w in json.load(open(stt))['words'] if w.get('type') == 'word']
print('palavras', len(W), 'ppm', round(len(W)/(dur/60)))
b = {}
for w in W: b.setdefault(int(w['start'])//120, 0); b[int(w['start'])//120] += 1
print('ppm por bloco', [round(v/2) for k, v in sorted(b.items())][:-1], 'ultimo bloco parcial', list(b.values())[-1])
gaps = [W[i+1]['start']-W[i]['end'] for i in range(len(W)-1)]
print('pausas >0.5 s', sum(g > 0.5 for g in gaps), 'maior pausa', round(max(gaps),2))
txt = ' '.join(re.sub(r'^\[\d+:\d+\]\s*', '', l.strip()) for l in open(transc, encoding='utf-8'))
txt = txt.replace('“', '"').replace('”', '"')
dentro = sum(len(m.split()) for m in re.findall(r'"([^"]*)"', txt)); total = len(txt.split())
linhas = sum(1 for l in open(transc, encoding='utf-8') if l.strip())
print('palavras entre aspas', dentro, 'de', total, round(100*dentro/total), '%', 'frases', linhas, 'palavras/frase', round(total/linhas, 1))
