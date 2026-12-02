# Uso: python3 -I quadros_lista.py VIDEO SAIDA PREFIXO "t1,t2,...;t1,t2,..." (cada grupo vira uma linha do painel)
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
video, out, pref, grupos = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
os.makedirs(out, exist_ok=True)
linhas = [[float(t) for t in g.split(',')] for g in grupos.split(';')]
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
W, H, cols, rows = 384, 216, 6, 5
tmp = os.path.join(out, f"_{pref}"); os.makedirs(tmp, exist_ok=True)
def frame(t):
    p = os.path.join(tmp, f"{t:08.2f}.jpg")
    if not os.path.exists(p):
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(t), "-i", video,
                        "-frames:v", "1", "-vf", "scale=384:-2", "-q:v", "3", p], check=True)
    return p
for s in range(0, len(linhas), rows):
    sheet = Image.new("RGB", (cols * W, rows * H), "black"); d = ImageDraw.Draw(sheet)
    for r, ts in enumerate(linhas[s:s + rows]):
        for c, t in enumerate(ts[:cols]):
            im = Image.open(frame(t)).resize((W, H)); x, y = c * W, r * H
            sheet.paste(im, (x, y)); lab = f"{int(t)//60}:{int(t)%60:02d}"
            d.rectangle([x, y, x + 62, y + 22], fill="black"); d.text((x + 3, y + 1), lab, fill="yellow", font=font)
    sheet.save(os.path.join(out, f"{pref}_painel{s//rows+1:02d}.jpg"), quality=80)
print("ok", len(linhas), "linhas")
