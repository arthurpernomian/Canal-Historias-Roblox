# Uso: python3 -I transcrever.py AUDIO SAIDA.json [idioma]
# ElevenLabs Speech-to-Text com separação de vozes e marcação de sons.
import sys, json, requests
audio, out = sys.argv[1], sys.argv[2]
lang = sys.argv[3] if len(sys.argv) > 3 else None
data = {"model_id": "scribe_v1", "diarize": "true", "tag_audio_events": "true", "timestamps_granularity": "word"}
if lang: data["language_code"] = lang
with open(audio, "rb") as f:
    r = requests.post("https://api.elevenlabs.io/v1/speech-to-text",
                      headers={"xi-api-key": "proxy-injected"}, data=data,
                      files={"file": (audio.split("/")[-1], f, "audio/mpeg")}, timeout=1800)
print(r.status_code, r.text[:300] if r.status_code != 200 else "")
if r.status_code == 200:
    json.dump(r.json(), open(out, "w"), ensure_ascii=False)
    print("ok", out)
