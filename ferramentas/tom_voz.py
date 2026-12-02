# Uso: python3 -I tom_voz.py AUDIO.mp3 stt.json  -> tom médio (F0) da voz por falante, por autocorrelação
import sys, json, subprocess, numpy as np
audio, sttp = sys.argv[1], sys.argv[2]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
sr = 16000; win = int(0.04 * sr)
words = [w for w in json.load(open(sttp))["words"] if w.get("type") == "word"]
by = {}
for w in words[::3]:
    a = int(w["start"] * sr); b = int(w["end"] * sr)
    if b - a < win: continue
    seg = x[a:a + win] - x[a:a + win].mean()
    if np.sqrt((seg ** 2).mean()) < 0.02: continue
    ac = np.correlate(seg, seg, "full")[win - 1:]
    lo, hi = sr // 450, sr // 70
    lag = lo + int(np.argmax(ac[lo:hi]))
    if ac[lag] / ac[0] < 0.45: continue
    by.setdefault(w.get("speaker_id"), []).append(sr / lag)
for k, v in by.items():
    v = np.array(v); print(f"{k}: tom mediano {np.median(v):.0f} Hz | faixa central {np.percentile(v,25):.0f}-{np.percentile(v,75):.0f} Hz | amostras {len(v)}")
