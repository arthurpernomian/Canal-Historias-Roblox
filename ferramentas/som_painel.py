# Uso: python3 -I som_painel.py PASTA_DAS_FAIXAS PERIODO_S SAIDA.jpg "t1,t2,..." (tempos em segundos)
# Painel de espectrogramas: cada evento (em cima) e o mesmo ponto do loop 1 ciclo antes ou depois (embaixo).
import sys, numpy as np, librosa
from PIL import Image, ImageDraw, ImageFont
pasta, P_s, saida = sys.argv[1], float(sys.argv[2]), sys.argv[3]
tempos = [float(x) for x in sys.argv[4].split(",")]
SR, HOP = 11025, 128; fps = SR / HOP
y = sum(librosa.load(f"{pasta}/{n}.wav", sr=SR, mono=True)[0] for n in ("bass", "other", "drums"))
M = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=SR, n_fft=1024, hop_length=HOP, n_mels=96), ref=np.max)
n = M.shape[1]; P = int(round(P_s * fps))
fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
cel = []
for t in tempos:
    a = int((t - 1.0) * fps); b = int((t + 2.0) * fps)
    v = -P if a - P >= 0 else P
    A, B = M[:, a:b], M[:, a + v:b + v]
    def img(X):
        X = np.clip((X + 80) / 80, 0, 1)[::-1]
        return Image.fromarray((X * 255).astype(np.uint8)).resize((360, 140))
    c = Image.new("RGB", (360, 310), "white"); d = ImageDraw.Draw(c)
    c.paste(img(A).convert("RGB"), (0, 22)); c.paste(img(B).convert("RGB"), (0, 168))
    d.text((4, 2), f"{int(t//60)}:{t%60:04.1f}  (evento em 1 s)", fill="black", font=fonte)
    d.line([(120, 22), (120, 162)], fill="red", width=1); d.line([(120, 168), (120, 308)], fill="red", width=1)
    cel.append(c)
cols = 4; rows = (len(cel) + cols - 1) // cols
P_img = Image.new("RGB", (cols * 370, rows * 320), "white")
for i, c in enumerate(cel): P_img.paste(c, ((i % cols) * 370, (i // cols) * 320))
P_img.save(saida, quality=90); print(P_img.size)
