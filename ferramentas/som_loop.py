# Uso: python3 -I som_loop.py PASTA_DAS_FAIXAS INICIO_S FIM_S
# Procura repetição (loop) da música: autocorrelação do envelope da faixa de fundo num trecho.
import sys, numpy as np, librosa
pasta, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
SR = 11025
y = sum(librosa.load(f"{pasta}/{n}.wav", sr=SR, mono=True, offset=a, duration=b - a)[0] for n in ("bass", "other"))
M = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=SR, n_fft=2048, hop_length=256, n_mels=48))
fps = SR / 256
M = (M - M.mean(1, keepdims=True))
res = []
for lag_s in np.arange(4, min(200, (b - a) / 2), 0.05):
    L = int(round(lag_s * fps))
    X, Y = M[:, :-L], M[:, L:]
    c = float((X * Y).sum() / np.sqrt((X * X).sum() * (Y * Y).sum()))
    res.append((c, lag_s))
res.sort(reverse=True)
top = []
for c, l in res:
    if all(abs(l - q) > 1.0 for _, q in top): top.append((c, l))
    if len(top) == 8: break
print(f"trecho {a:.0f}-{b:.0f}s, maiores correlações por atraso:", ", ".join(f"{l:.2f}s={c:.2f}" for c, l in top))
