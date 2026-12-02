# Uso: python3 -I thumbs.py CANAL.videos.json PASTA  -> baixa as thumbnails e monta um painel (_painel.jpg)
import json, sys, os, urllib.request, io
from PIL import Image, ImageDraw, ImageFont
src, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
d = json.load(open(src)); es = [e for e in d["entries"] if e]
top = sorted(es, key=lambda e: -(e.get("view_count") or 0))[:10]
rec = [e for e in es[:8] if e not in top][:6]
sel = [("TOP", e) for e in top] + [("RECENTE", e) for e in rec]
W, H = 480, 270
cols = 4; rows = (len(sel) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 44)), "white")
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
for i, (tag, e) in enumerate(sel):
    img = None
    for q in ("maxresdefault", "hqdefault"):
        try:
            data = urllib.request.urlopen(f"https://i.ytimg.com/vi/{e['id']}/{q}.jpg", timeout=20).read()
            img = Image.open(io.BytesIO(data)).convert("RGB"); break
        except Exception: pass
    if img is None: continue
    img.save(os.path.join(outdir, f"{e['id']}.jpg"))
    x, y = (i % cols) * W, (i // cols) * (H + 44)
    sheet.paste(img.resize((W, H)), (x, y))
    dr = ImageDraw.Draw(sheet)
    dr.text((x + 4, y + H + 2), f"{tag} {(e.get('view_count') or 0):,} views", fill="black", font=font)
    dr.text((x + 4, y + H + 22), (e.get("title") or "")[:58], fill="black", font=font)
sheet.save(os.path.join(outdir, "_painel.jpg"), quality=85)
print(outdir, len(sel))
