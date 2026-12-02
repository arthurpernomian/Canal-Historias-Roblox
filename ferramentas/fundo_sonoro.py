# Uso: python3 -I fundo_sonoro.py VIDEO stt.json
# Mede o som de fundo (música/efeitos) nas pausas curtas entre palavras: volume e se é tonal (música) ou ruído.
import sys, json, subprocess, numpy as np, statistics as st
video, sttp = sys.argv[1], sys.argv[2]
sr = 16000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
W = [w for w in json.load(open(sttp))["words"] if w.get("type") == "word"]
def db(seg): return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)
def planura(seg):  # spectral flatness: perto de 0 = tonal (música), perto de 1 = ruído
    s = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) + 1e-9
    s = s[(np.fft.rfftfreq(len(seg), 1 / sr) > 80)]
    return float(np.exp(np.mean(np.log(s))) / np.mean(s))
gaps, fala = [], []
for a, b in zip(W, W[1:]):
    g0, g1 = a["end"] + 0.04, b["start"] - 0.04
    if g1 - g0 >= 0.10:
        seg = x[int(g0 * sr):int(g1 * sr)]
        gaps.append((a["end"], db(seg), planura(seg)))
for w in W[::5]:
    seg = x[int(w["start"] * sr):int(w["end"] * sr)]
    if len(seg) > 400: fala.append(db(seg))
lv = [g[1] for g in gaps]; fl = [g[2] for g in gaps]
print(f"pausas medidas: {len(gaps)} | fala: mediana {st.median(fala):.1f} dBFS")
print(f"fundo nas pausas: mediana {st.median(lv):.1f} dBFS | 10% {np.percentile(lv,10):.1f} | 90% {np.percentile(lv,90):.1f}")
print(f"pausas com fundo acima de -45 dBFS: {100*sum(v > -45 for v in lv)/len(lv):.0f}% | acima de -35: {100*sum(v > -35 for v in lv)/len(lv):.0f}%")
print(f"planura espectral (0 = tonal/música, 1 = ruído): mediana {st.median(fl):.2f}")
por_min = {}
for t, v, f in gaps: por_min.setdefault(int(t // 60), []).append(v)
print("fundo por minuto (dBFS):", ' '.join(f"{m}:{st.median(v):.0f}" for m, v in sorted(por_min.items())))
