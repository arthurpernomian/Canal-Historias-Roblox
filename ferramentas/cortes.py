# Uso: python3 -I cortes.py scores.txt LIMIAR SAIDA.csv
import sys, re, csv, statistics as st
path, thr, outp = sys.argv[1], float(sys.argv[2]), sys.argv[3]
t = None; pts = []
for line in open(path):
    m = re.search(r"pts_time:([\d.]+)", line)
    if m: t = float(m.group(1)); continue
    m = re.search(r"lavfi.scene_score=([\d.]+)", line)
    if m and t is not None: pts.append((t, float(m.group(1))))
dur = pts[-1][0] if pts else 0
cuts = [0.0]
for tt, s in pts:
    if s >= thr and tt - cuts[-1] >= 0.4: cuts.append(tt)
shots = [(cuts[i], (cuts[i+1] if i + 1 < len(cuts) else dur)) for i in range(len(cuts))]
with open(outp, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["plano", "inicio", "fim", "duracao"])
    for i, (a, b) in enumerate(shots, 1): w.writerow([i, round(a, 2), round(b, 2), round(b - a, 2)])
lens = [b - a for a, b in shots]
print(f"limiar {thr}: {len(shots)} planos em {dur/60:.1f} min | {len(shots)/(dur/60):.1f} cortes/min | plano médio {st.mean(lens):.1f}s | mediana {st.median(lens):.1f}s")
for a0 in range(0, int(dur), 120):
    n = sum(1 for a, b in shots if a0 <= a < a0 + 120)
    print(f"  {a0//60:>2}-{a0//60+2:<2} min: {n/2:.1f} cortes/min")
