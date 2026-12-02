# Uso: python3 -I marcos.py stt.json "frase 1" "frase 2" ...  -> tempo em que cada frase começa
import json, sys, re, unicodedata
def norm(s): return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
d = json.load(open(sys.argv[1])); ws = [w for w in d["words"] if w.get("type") == "word"]
text, starts = "", []
for w in ws:
    t = norm(w["text"]) + " "
    starts += [w["start"]] * len(t); text += t
for ph in sys.argv[2:]:
    i = text.find(norm(ph))
    print(f"{int(starts[i])//60:02d}:{int(starts[i])%60:02d}  {ph}" if i >= 0 else f"  ??   {ph}")
