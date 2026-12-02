# Uso: python3 -I csv_export.py CANAL.videos.json SAIDA.csv  -> lista de vídeos em CSV
import json, sys, csv, datetime as dt
src, dst = sys.argv[1], sys.argv[2]
d = json.load(open(src)); es = [e for e in d["entries"] if e]
with open(dst, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["posicao_no_canal", "id", "titulo", "visualizacoes", "duracao_seg", "data_aproximada", "link"])
    for i, e in enumerate(es, 1):
        ts = e.get("timestamp")
        day = dt.datetime.utcfromtimestamp(ts).date().isoformat() if ts else ""
        w.writerow([i, e["id"], e.get("title"), e.get("view_count"), e.get("duration"), day, f"https://www.youtube.com/watch?v={e['id']}"])
print(dst, len(es))
