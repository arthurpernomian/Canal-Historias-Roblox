# Uso: python3 -I roteiro.py stt.json SAIDA.txt DURACAO_SEG
import json, sys, statistics as st
d = json.load(open(sys.argv[1])); out = sys.argv[2]; dur = float(sys.argv[3])
ws = d.get("words", [])
words = [w for w in ws if w.get("type") == "word"]
events = [w for w in ws if w.get("type") == "audio_event"]
def ts(t): return f"{int(t)//60:02d}:{int(t)%60:02d}"
lines, cur = [], None
for w in ws:
    if w.get("type") == "spacing": continue
    spk = w.get("speaker_id") or "?"
    gap = (w["start"] - cur["end"]) if cur else 99
    if cur is None or spk != cur["spk"] or gap > 0.8 or (cur["text"].rstrip().endswith((".", "?", "!")) and gap > 0.35):
        if cur: lines.append(cur)
        cur = {"spk": spk, "start": w["start"], "end": w["end"], "text": w["text"]}
    else:
        cur["text"] += " " + w["text"]; cur["end"] = w["end"]
if cur: lines.append(cur)
with open(out, "w") as f:
    for l in lines: f.write(f"[{ts(l['start'])}] ({l['spk']}) {l['text']}\n")
spk = {}
for w in words: spk[w.get("speaker_id")] = spk.get(w.get("speaker_id"), 0) + 1
gaps = [words[i+1]["start"] - words[i]["end"] for i in range(len(words) - 1)]
speech = sum(min(g, 0.35) for g in gaps) + sum(w["end"] - w["start"] for w in words)
print(f"palavras: {len(words)} | duração do vídeo {dur/60:.1f} min | palavras/min no vídeo todo: {len(words)/(dur/60):.0f} | palavras/min só falando: {len(words)/(speech/60):.0f}")
print("vozes (palavras por falante):", dict(sorted(spk.items(), key=lambda x: -x[1])))
print("pausas > 0,5 s:", sum(1 for g in gaps if g > 0.5), "| > 1 s:", sum(1 for g in gaps if g > 1), "| > 2 s:", sum(1 for g in gaps if g > 2))
for a0 in range(0, int(dur), 120):
    n = sum(1 for w in words if a0 <= w["start"] < a0 + 120)
    print(f"  {a0//60:>2}-{a0//60+2:<2} min: {n/2:.0f} palavras/min")
print("sons marcados:", len(events), "|", ", ".join(sorted(set(e["text"] for e in events)))[:400])
print("linhas:", len(lines))
