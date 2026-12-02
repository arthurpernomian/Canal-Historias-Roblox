# Uso: python3 -I resumo.py CANAL.videos.json [...]  -> resumo do canal (visualizações, duração, frequência, top e recentes)
import json, sys, statistics as st, datetime as dt
def fmt(s):
    if not s: return "?"
    s=int(s); return f"{s//60}:{s%60:02d}"
def day(e):
    if e.get("timestamp"): return dt.datetime.utcfromtimestamp(e["timestamp"]).date()
    if e.get("upload_date"): return dt.datetime.strptime(e["upload_date"],"%Y%m%d").date()
for path in sys.argv[1:]:
    d=json.load(open(path))
    es=[e for e in d.get("entries",[]) if e]
    print("="*100)
    print(d.get("channel") or d.get("title"), "| inscritos:", d.get("channel_follower_count"), "| vídeos longos:", len(es))
    print("descrição:", (d.get("description") or "").replace("\n"," ")[:300])
    v=[e.get("view_count") or 0 for e in es]
    durs=[e.get("duration") for e in es if e.get("duration")]
    if v: print(f"views: mediana {int(st.median(v)):,} | média {int(st.mean(v)):,} | máx {max(v):,}")
    if durs:
        q=st.quantiles(durs,n=4); print(f"duração: mediana {fmt(st.median(durs))} | 25% {fmt(q[0])} | 75% {fmt(q[2])}")
    ds=[day(e) for e in es if day(e)]
    if ds:
        today=max(ds); 
        print("datas: mais antigo", min(ds), "| mais recente", max(ds), "| últimos 30d:", sum(1 for x in ds if (today-x).days<=30), "| últimos 90d:", sum(1 for x in ds if (today-x).days<=90))
    print("-- TOP 12 por views")
    for e in sorted(es,key=lambda e:-(e.get("view_count") or 0))[:12]:
        print(f"  {e.get('view_count') or 0:>12,} | {fmt(e.get('duration')):>6} | {day(e)} | {e['id']} | {e.get('title')}")
    print("-- 12 MAIS RECENTES")
    for e in es[:12]:
        print(f"  {e.get('view_count') or 0:>12,} | {fmt(e.get('duration')):>6} | {day(e)} | {e['id']} | {e.get('title')}")
