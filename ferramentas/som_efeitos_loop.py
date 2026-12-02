# Uso: python3 -I som_efeitos_loop.py PASTA_DAS_FAIXAS PERIODO_S cortes.csv stt.json SAIDA.json [LIMIAR_DB]
# Efeitos sonoros por comparação com o loop: o som do fundo no instante t é comparado com o mesmo ponto do loop
# 1 ciclo antes e 1 ciclo depois (t-P e t+P). O que só existe em t é efeito (ou música nova).
import sys, csv, json, numpy as np, librosa
pasta, P_s, cortesp, sttp, saida = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
SR, HOP = 11025, 256; fps = SR / HOP
y = sum(librosa.load(f"{pasta}/{n}.wav", sr=SR, mono=True)[0] for n in ("bass", "other", "drums"))
M = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=SR, n_fft=1024, hop_length=HOP, n_mels=64), ref=1.0)
M = np.maximum(M, M.max() - 90)
nb, n = M.shape; P = int(round(P_s * fps))
def dif(viz):  # diferença positiva média, com folga de +-2 quadros
    best = np.full(n, np.inf)
    for d in range(-2, 3):
        idx = np.arange(n) + viz + d
        ok = (idx >= 0) & (idx < n)
        v = np.full(n, np.inf)
        v[ok] = np.maximum(0, M[:, ok] - M[:, idx[ok]]).mean(0)
        best = np.minimum(best, v)
    return best
r = np.minimum(dif(-P), dif(P))
r[np.isinf(r)] = np.nan
print("resíduo (dB) percentis 50/90/99/99.9:", np.round(np.nanpercentile(r, [50, 90, 99, 99.9]), 1))
T = float(sys.argv[6]) if len(sys.argv) > 6 else 6.0
m = np.nan_to_num(r) > T
ev, i = [], 0
while i < n:
    if m[i]:
        j = i
        while j < n and m[j]: j += 1
        if ev and (i - ev[-1][1]) / fps < 0.06: ev[-1][1] = j
        else: ev.append([i, j])
        i = j
    else: i += 1
ev = [(a, b) for a, b in ev if 0.05 <= (b - a) / fps]
longos = [(a, b) for a, b in ev if (b - a) / fps > 3]
ev = [(a, b) for a, b in ev if (b - a) / fps <= 3]
fmt = lambda s: f"{int(s//60)}:{s%60:04.1f}"
dur = n / fps
print(f"limiar {T} dB: {len(ev)} efeitos ({len(ev)/(dur/60):.1f} por minuto); trechos longos sem repetição (>3 s): {len(longos)}, somando {sum(b-a for a,b in longos)/fps:.0f} s")
fr = librosa.mel_frequencies(n_mels=64, fmax=SR / 2)
info = []
for a, b in ev:
    R = np.maximum(0, M[:, a:b] - np.minimum(M[:, max(0, a - P):max(0, a - P) + (b - a)] if a - P >= 0 else M[:, a + P:b + P], M[:, a + P:b + P] if b + P <= n else M[:, a - P:b - P]))
    w = R.mean(1); cen = float((w * fr).sum() / (w.sum() + 1e-9))
    lo = float(w[fr < 300].mean()); hi = float(w[fr > 3000].mean())
    cc = (R * fr[:, None]).sum(0) / (R.sum(0) + 1e-9)
    incl = float(np.polyfit(np.arange(len(cc)), cc, 1)[0] * fps) if len(cc) > 3 else 0.0
    info.append(dict(inicio=round(a / fps, 2), duracao=round((b - a) / fps, 2), forca=round(float(np.nanmax(r[a:b])), 1), centro_hz=round(cen), grave=round(lo, 1), agudo=round(hi, 1), subida_hz_s=round(incl)))
C = np.array([float(x["inicio"]) for x in csv.DictReader(open(cortesp))][1:])
for e in info: e["dist_corte"] = round(float(np.min(np.abs(C - e["inicio"]))), 2)
rng = np.random.default_rng(0); base = np.mean([np.min(np.abs(C - x)) <= 0.25 for x in rng.uniform(0, dur, 5000)])
print(f"efeitos a até 0,25 s de um corte: {np.mean([e['dist_corte'] <= 0.25 for e in info])*100:.0f}% (por acaso: {base*100:.0f}%)")
pm = np.bincount([int(e["inicio"] // 60) for e in info], minlength=int(dur // 60) + 1)
print("por minuto:", " ".join(map(str, pm)))
print("duração mediana %.2f s; centro de frequência mediano %d Hz" % (np.median([e["duracao"] for e in info]), np.median([e["centro_hz"] for e in info])))
W = [w for w in json.load(open(sttp))["words"] if w.get("type") == "word"]
for e in info: e["fala"] = " ".join(w["text"] for w in W if e["inicio"] - 2.5 <= w["start"] <= e["inicio"] + 0.5)
json.dump(dict(limiar=T, periodo=P_s, efeitos=info, longos=[(round(a / fps, 1), round(b / fps, 1)) for a, b in longos]), open(saida, "w"), ensure_ascii=False, indent=0)
print("mais fortes:")
for e in sorted(info, key=lambda e: -e["forca"])[:20]:
    print(f"  {fmt(e['inicio'])} | {e['duracao']:.2f}s | força {e['forca']} | {e['centro_hz']} Hz | grave {e['grave']} agudo {e['agudo']} | subida {e['subida_hz_s']} Hz/s | corte a {e['dist_corte']}s | ...{e['fala'][-90:]}")
