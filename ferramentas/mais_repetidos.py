# Uso: python3 -I mais_repetidos.py VIDEO.json transcricao.txt
# Mostra o gráfico de partes mais repetidas (heatmap do yt-dlp) e o que a narração diz em cada pico.
import json, sys, re
det_json, transc = sys.argv[1], sys.argv[2]
d = json.load(open(det_json))
hm = d.get('heatmap') or []
# transcricao: linhas "[mm:ss] texto"
lines = []
for l in open(transc, encoding='utf-8'):
    m = re.match(r'\[(\d+):(\d+)\]\s*(.*)', l.strip())
    if m:
        lines.append((int(m.group(1))*60+int(m.group(2)), m.group(3)))
def texto(a, b):
    return ' '.join(t for s, t in lines if a <= s < b)[:150]
def mmss(s): return f"{int(s)//60}:{int(s)%60:02d}"
vals = [h['value'] for h in hm]
print('segmentos', len(hm), 'dur seg', round(hm[0]['end_time'],2))
# curva resumida
for i, h in enumerate(hm):
    bar = '#' * int(h['value']*50)
    print(f"{mmss(h['start_time']):>6}-{mmss(h['end_time']):>6} {h['value']:.2f} {bar}")
print('--- picos locais (maiores que vizinhos), top 12 fora do inicio ---')
picos = []
for i in range(1, len(hm)-1):
    if vals[i] >= vals[i-1] and vals[i] >= vals[i+1]:
        picos.append((vals[i], i))
for v, i in sorted(picos, reverse=True)[:12]:
    h = hm[i]
    print(f"{mmss(h['start_time'])}-{mmss(h['end_time'])} {v:.2f} | {texto(h['start_time'], h['end_time'])}")
