# Uso: python3 -I som_trocas.py PASTA_DAS_FAIXAS SAIDA.npz (o .npz feito pelo som_niveis.py)
# Na faixa "other" (onde está a música), acha trechos sem música, trocas de música, andamento e tom de cada trecho.
import sys, numpy as np, librosa
pasta, npz = sys.argv[1], sys.argv[2]
SR = 22050
E = np.load(npz); piso = E["piso"]
y, _ = librosa.load(f"{pasta}/other.wav", sr=SR, mono=True)
fmt = lambda s: f"{int(s//60)}:{int(s%60):02d}"
# (a) segundos com o piso do fundo muito baixo (música parada ou quase)
baixo = piso < -48
runs, i = [], 0
while i < len(baixo):
    if baixo[i]:
        j = i
        while j < len(baixo) and baixo[j]: j += 1
        runs.append((i, j)); i = j
    else: i += 1
print(f"segundos com fundo abaixo de -48 dBFS: {baixo.sum()} de {len(piso)}; trechos >= 2 s:")
print("  " + ", ".join(f"{fmt(a)}–{fmt(b)} ({b-a}s, {piso[a:b].min():.0f} dB)" for a, b in runs if b - a >= 2))
# (b) características a cada 0,5 s
HOP = 2048
C = librosa.feature.chroma_stft(y=y, sr=SR, n_fft=4096, hop_length=HOP)
M = librosa.feature.mfcc(y=y, sr=SR, n_mfcc=13, n_fft=4096, hop_length=HOP)
F = librosa.feature.spectral_flatness(y=y, n_fft=4096, hop_length=HOP)[0]
Cn = librosa.feature.spectral_centroid(y=y, sr=SR, n_fft=4096, hop_length=HOP)[0]
O = librosa.onset.onset_strength(y=y, sr=SR, hop_length=512)
fr = SR / HOP; passo = int(round(fr * 0.5)); DT = passo * HOP / SR
def agrega(X):
    k = X.shape[-1] // passo
    return X[..., :k*passo].reshape(*X.shape[:-1], k, passo).mean(-1)
Ca, Ma, Fa, Cna = agrega(C), agrega(M), agrega(F), agrega(Cn)
Z = np.vstack([Ca / (np.linalg.norm(Ca, axis=0) + 1e-9), (Ma - Ma.mean(1, keepdims=True)) / (Ma.std(1, keepdims=True) + 1e-9) * 0.3])
Z = Z / (np.linalg.norm(Z, axis=0) + 1e-9)
# (c) novidade de Foote com núcleo de 2x12 s
L = 24; nk = Z.shape[1]
g = np.outer(np.r_[-np.ones(L), np.ones(L)], np.r_[-np.ones(L), np.ones(L)])
w = np.hanning(2 * L); g = g * np.outer(w, w)
nov = np.zeros(nk)
for i in range(L, nk - L):
    B = Z[:, i - L:i + L]; Sm = B.T @ B
    nov[i] = (Sm * g).sum()
nov = np.maximum(nov, 0); nov /= nov.max() + 1e-9
picos = [i for i in range(1, nk - 1) if nov[i] >= nov[i-1] and nov[i] > nov[i+1] and nov[i] > 0.25]
# junta picos a menos de 8 s
sel = []
for p in sorted(picos, key=lambda i: -nov[i]):
    if all(abs(p - q) * DT > 8 for q in sel): sel.append(p)
sel = sorted(sel)
print(f"possíveis trocas de música (novidade > 0,25): {len(sel)}")
print("as 25 trocas mais fortes:", " ".join(f"{fmt(i*DT)}:{nov[i]:.2f}" for i in sorted(sel, key=lambda i: -nov[i])[:25]))
bordas = [0] + sel + [nk]
nomes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
maior = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
menor = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
def tom(c):
    best = max(((np.corrcoef(np.roll(p, k), c)[0, 1], nomes[k] + (" maior" if m else " menor")) for m, p in ((1, maior), (0, menor)) for k in range(12)))
    return best[1], best[0]
fo = 512 / SR
print("trecho | duração | nível | andamento | tom (confiança) | brilho | planura")
for a, b in zip(bordas, bordas[1:]):
    t0, t1 = a * DT, b * DT
    o = O[int(t0 / fo):int(t1 / fo)]
    bpm = float(librosa.feature.tempo(onset_envelope=o, sr=SR, hop_length=512, aggregate=np.median)[0]) if len(o) > 200 else float("nan")
    k, r = tom(Ca[:, a:b].mean(1))
    nivel = np.median(piso[int(t0):max(int(t1), int(t0) + 1)])
    print(f"{fmt(t0)}–{fmt(t1)} | {t1-t0:5.0f}s | {nivel:6.1f} | {bpm:5.0f} | {k} ({r:.2f}) | {np.median(Cna[a:b]):5.0f} Hz | {np.median(Fa[a:b]):.3f}")
np.savez_compressed(npz.replace(".npz", "-trocas.npz"), nov=nov, sel=np.array(sel), Ca=Ca, Fa=Fa, Cna=Cna, O=O)
