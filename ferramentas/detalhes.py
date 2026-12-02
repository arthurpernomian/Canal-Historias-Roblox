# Uso: python3 -I detalhes.py VIDEO.json [...]  -> números, descrição, capítulos e comentários mais curtidos
import json, sys, os
for p in sys.argv[1:]:
    try: d = json.load(open(p))
    except Exception: continue
    if not isinstance(d, dict) or not d.get("id"): continue
    v = d.get("view_count") or 0; l = d.get("like_count"); c = d.get("comment_count")
    print("=" * 90)
    print(f"{d.get('channel')} | {d['id']} | {d.get('title')}")
    print(f"  views {v:,} | likes {l} | comentários {c} | likes/1000 views {round(1000*(l or 0)/max(v,1),1)} | idade {d.get('age_limit')} | data {d.get('upload_date')} | dur {d.get('duration_string')}")
    print(f"  idioma {d.get('language')} | categorias {d.get('categories')} | tags {(d.get('tags') or [])[:12]}")
    ch = d.get("chapters") or []
    if ch: print("  capítulos:", " / ".join(f"{int(x['start_time'])//60}:{int(x['start_time'])%60:02d} {x['title']}" for x in ch[:25]))
    desc = (d.get("description") or "").replace("\n", " ⏎ ")
    print("  descrição:", desc[:700])
    cs = d.get("comments") or []
    print(f"  top comentários ({len(cs)} baixados):")
    for x in sorted(cs, key=lambda x: -(x.get("like_count") or 0))[:15]:
        t = (x.get("text") or "").replace("\n", " ")
        print(f"    [{x.get('like_count')}] {t[:220]}")
