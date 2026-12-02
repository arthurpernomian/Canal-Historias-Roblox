# Uso: python3 -I frases_planos.py stt.json cortes.csv SAIDA_transcricao.txt SAIDA_planos.csv
import json, sys, csv
stt, cortes, out_t, out_p = sys.argv[1:5]
ws = [w for w in json.load(open(stt))["words"] if w.get("type") == "word"]
def ts(t): return f"{int(t)//60:02d}:{int(t)%60:02d}"
with open(out_t, "w") as f:
    cur, start = [], None
    for w in ws:
        if not cur: start = w["start"]
        cur.append(w["text"])
        if w["text"].rstrip().endswith((".", "?", "!", '."', '?"', '!"')):
            f.write(f"[{ts(start)}] {' '.join(cur)}\n"); cur = []
    if cur: f.write(f"[{ts(start)}] {' '.join(cur)}\n")
shots = list(csv.DictReader(open(cortes)))
with open(out_p, "w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["plano", "inicio", "fim", "duracao_s", "narracao_durante_o_plano"])
    i = 0
    for s in shots:
        a, b = float(s["inicio"]), float(s["fim"]); txt = []
        while i < len(ws) and ws[i]["start"] < b:
            if ws[i]["start"] >= a - 0.05: txt.append(ws[i]["text"])
            i += 1
        wr.writerow([s["plano"], ts(a), ts(b), s["duracao"], " ".join(txt)])
print("ok")
