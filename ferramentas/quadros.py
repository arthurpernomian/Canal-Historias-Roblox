# Uso: python3 -I quadros.py VIDEO SAIDA INICIO FIM PASSO PREFIXO
# Extrai 1 quadro a cada PASSO segundos entre INICIO e FIM e monta painéis 6x5 com o tempo.
import subprocess, sys, os, glob
from PIL import Image, ImageDraw, ImageFont
video, out, a, b, step, pref = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
tmp = os.path.join(out, f"_{pref}"); os.makedirs(tmp, exist_ok=True)
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(a), "-to", str(b), "-i", video,
                "-vf", f"fps=1/{step}:round=near,scale=384:-2", "-q:v", "3", os.path.join(tmp, "%04d.jpg")], check=True)
fr = sorted(glob.glob(os.path.join(tmp, "*.jpg")))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
W, H, cols, rows = 384, 216, 6, 5
for s in range(0, len(fr), cols * rows):
    sheet = Image.new("RGB", (cols * W, rows * H), "black")
    for k, p in enumerate(fr[s:s + cols * rows]):
        im = Image.open(p).resize((W, H)); x, y = (k % cols) * W, (k // cols) * H
        sheet.paste(im, (x, y))
        t = a + (s + k) * step; lab = f"{int(t)//60}:{int(t)%60:02d}"
        d = ImageDraw.Draw(sheet); d.rectangle([x, y, x + 62, y + 22], fill="black"); d.text((x + 3, y + 1), lab, fill="yellow", font=font)
    sheet.save(os.path.join(out, f"{pref}_painel{s//(cols*rows)+1:02d}.jpg"), quality=80)
print(pref, len(fr), "quadros")
