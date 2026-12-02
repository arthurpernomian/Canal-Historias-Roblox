# Uso: python3 -I som_loop_minutos.py PASTA_DAS_FAIXAS PERIODO_S
# Mostra, minuto a minuto, o quanto a música é igual à de 1 ciclo antes ou depois.
# Perto de 0,9 ou mais: o loop é o mesmo, e os efeitos achados pelo som_efeitos_loop.py nesse minuto são confiáveis.
import sys, numpy as np, librosa
pasta, P_s = sys.argv[1], float(sys.argv[2])
SR, HOP = 11025, 256; fps = SR / HOP
y = sum(librosa.load(f"{pasta}/{n}.wav", sr=SR, mono=True)[0] for n in ("bass", "other", "drums"))
M = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=SR, n_fft=1024, hop_length=HOP, n_mels=64))
n = M.shape[1]; P = int(round(P_s * fps)); w = int(4 * fps)
def corr(a, b):
    a = a - a.mean(); b = b - b.mean(); return float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9))
out = []
for m in range(int(n / fps // 60) + 1):
    vals = []
    for s in range(m * 60, min((m + 1) * 60, int(n / fps) - 4), 2):
        i = int(s * fps); j = i + w; cs = []
        for v in (-P, P):
            if 0 <= i + v and j + v <= n: cs.append(corr(M[:, i:j], M[:, i + v:j + v]))
        if cs: vals.append(max(cs))
    out.append(f"{m}:{np.median(vals):.2f}" if vals else f"{m}:-")
print("igualdade com o loop por minuto (mediana):"); print(" ".join(out))
