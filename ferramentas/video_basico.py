# Uso: python3 -I video_basico.py VIDEO SAIDA
# Gera: info.json, scores.txt (mudança de cena por quadro), loudness.txt, silencio.txt, audio.mp3
import subprocess, sys, os, json
video, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)
info = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", video]).stdout
open(os.path.join(out, "info.json"), "w").write(info)
# pontuação de mudança de cena (0 a 1) para todos os quadros, amostrado a 10 qps
run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vf",
     f"fps=10,scale=480:-2,select='gte(scene,0)',metadata=print:file={os.path.join(out,'scores.txt')}",
     "-an", "-f", "null", "-"])
r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vn", "-af", "ebur128=framelog=quiet", "-f", "null", "-"])
open(os.path.join(out, "loudness.txt"), "w").write(r.stderr[-1500:])
r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vn", "-af", "silencedetect=n=-40dB:d=0.35", "-f", "null", "-"])
open(os.path.join(out, "silencio.txt"), "w").write("\n".join(l for l in r.stderr.splitlines() if "silence_" in l))
run(["ffmpeg", "-hide_banner", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", os.path.join(out, "audio.mp3")])
print("ok", out)
