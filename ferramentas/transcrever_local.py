# Uso: python3 -I ferramentas/transcrever_local.py VIDEO SAIDA.json [modelo]
# Transcreve a fala com o tempo de cada palavra, de graça e sem créditos (faster-whisper no processador).
# Instalar antes: pip install faster-whisper. Modelo padrão: small (bom em inglês e português).
# Saída: {"idioma": "en", "segmentos": [{"ini", "fim", "texto", "palavras": [[ini, fim, palavra], ...]}]}
# Criado em 26/12/2026 para a análise frame a frame das 43 referências de Roblox.
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                     capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768   # decodifica pelo ffmpeg (o av do faster-whisper falhou nesta máquina)
m = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else 'small', device='cpu', compute_type='int8')
segs, info = m.transcribe(audio, word_timestamps=True, vad_filter=True)
out = {'idioma': info.language, 'segmentos': []}
for s in segs:
    out['segmentos'].append({'ini': round(s.start, 2), 'fim': round(s.end, 2), 'texto': s.text.strip(),
                             'palavras': [[round(w.start, 2), round(w.end, 2), w.word.strip()] for w in (s.words or [])]})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
