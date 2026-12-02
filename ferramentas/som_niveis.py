# Uso: python3 -I som_niveis.py PASTA_DAS_FAIXAS stt.json SAIDA.npz
# Carrega as faixas separadas, mede níveis e a presença de música. Salva um .npz para as próximas etapas.
import sys, json, numpy as np, librosa
pasta, sttp, saida = sys.argv[1], sys.argv[2], sys.argv[3]
SR, HOP = 22050, 512
st = {}
for nome in ("vocals", "drums", "bass", "other"):
    st[nome], _ = librosa.load(f"{pasta}/{nome}.wav", sr=SR, mono=True)
n = min(len(v) for v in st.values())
for k in st: st[k] = st[k][:n]
fundo = st["drums"] + st["bass"] + st["other"]
def db(y):
    r = librosa.feature.rms(y=y, frame_length=2048, hop_length=HOP)[0]
    return 20 * np.log10(r + 1e-9)
D = {k: db(v) for k, v in st.items()}
D["fundo"] = db(fundo)
nf = len(D["fundo"]); t = librosa.frames_to_time(np.arange(nf), sr=SR, hop_length=HOP)
W = [w for w in json.load(open(sttp))["words"] if w.get("type") == "word"]
fala = np.zeros(nf, bool); perto = np.zeros(nf, bool)
for w in W:
    fala[(t >= w["start"]) & (t <= w["end"])] = True
    perto[(t >= w["start"] - 0.15) & (t <= w["end"] + 0.15)] = True
pausa = ~perto
med = lambda x: float(np.median(x))
print(f"duração {n/SR/60:.1f} min; quadros de fala {fala.mean()*100:.0f}%, de pausa {pausa.mean()*100:.0f}%")
print(f"voz na fala: {med(D['vocals'][fala]):.1f} dBFS | fundo na fala: {med(D['fundo'][fala]):.1f} | fundo nas pausas: {med(D['fundo'][pausa]):.1f}")
for k in ("drums", "bass", "other"):
    print(f"  {k}: na fala {med(D[k][fala]):.1f}, nas pausas {med(D[k][pausa]):.1f}")
# piso do fundo a cada segundo (percentil 20): a música sustenta o piso; efeitos curtos não
fps = SR / HOP; seg = int(round(fps)); ns = nf // seg
piso = np.array([np.percentile(D["fundo"][i*seg:(i+1)*seg], 20) for i in range(ns)])
pico = np.array([np.percentile(D["fundo"][i*seg:(i+1)*seg], 95) for i in range(ns)])
print("piso do fundo por segundo, percentis 5/25/50/75/95:", np.round(np.percentile(piso, [5, 25, 50, 75, 95]), 1))
h, e = np.histogram(piso, bins=range(-90, -5, 5))
print("histograma do piso:", " ".join(f"{int(a)}:{c}" for a, c in zip(e[:-1], h) if c))
np.savez_compressed(saida, t=t, fala=fala, pausa=pausa, piso=piso, pico=pico, **{f"db_{k}": v for k, v in D.items()})
