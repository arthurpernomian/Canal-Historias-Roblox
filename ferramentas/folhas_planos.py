# Uso: python3 -I ferramentas/folhas_planos.py VIDEO PLANOS.csv FALA.json PASTA_SAIDA
# Um frame do meio de cada plano, em folhas de 6x3, com o número do plano e o tempo: serve para olhar a estética
# (identidade visual) e a encenação (câmera, atuação) de um vídeo inteiro de uma vez. Criado em 26/12/2026.
import csv, json, os, subprocess, sys
video, planos, fala, out = sys.argv[1:5]
pl = list(csv.DictReader(open(planos)))
os.makedirs(out, exist_ok=True)
fr = []
for i, p in enumerate(pl):
    t = float(p['t_ini']) + float(p['dur']) / 2
    q = f'{out}/p{i:03d}.jpg'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1', '-vf',
                    f"scale=240:426,drawtext=text='{i+1} {t:.1f}s':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black", q],
                   check=True, stdin=subprocess.DEVNULL)
    fr.append(q)
for k in range(0, len(fr), 18):
    g = fr[k:k + 18]
    ent = sum([['-i', x] for x in g], [])
    flt = (''.join(f'[{j}:v]' for j in range(len(g))) + f'concat=n={len(g)}:v=1:a=0,tile=6x3:padding=3') if len(g) > 1 else '[0:v]tile=6x3:padding=3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', flt, '-frames:v', '1', f'{out}/folha-{k//18:02d}.jpg'],
                   check=True, stdin=subprocess.DEVNULL)
print(len(pl), 'planos,', (len(fr) + 17) // 18, 'folhas em', out)
