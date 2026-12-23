"""S17: tempos das palavras (faster-whisper na placa), pausas de no máximo 0,15 s, menos nos pontos [pausa] do roteiro (0,45 s).
Uso (Python do kromo3d-venv): python preparar.py kile-v4-bruta.mp3  ->  narracao.mp3 e palavras.json nesta pasta."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, torch, librosa
os.environ['PATH'] = os.path.join(os.path.dirname(torch.__file__), 'lib') + os.pathsep + os.environ['PATH']
from faster_whisper import WhisperModel
AQUI = os.path.dirname(os.path.abspath(__file__))
ent = sys.argv[1]
tmp = os.path.join(AQUI, '_tmp.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ent, '-ar', '44100', '-ac', '1', tmp], check=True)
texto = open(os.path.join(AQUI, '..', 'historia.md'), encoding='utf-8').read().split('## A narração')[1].split('## O som')[0]
m = WhisperModel('large-v3-turbo', device='cuda', compute_type='float16')
y16, _ = librosa.load(tmp, sr=16000)
segs, _ = m.transcribe(y16, language='pt', word_timestamps=True, condition_on_previous_text=False, vad_filter=True)  # com initial_prompt ele inventava frases repetidas
W = [dict(w=x.word.strip(), start=x.start, end=x.end) for s in segs for x in s.words]
def limpa(s): return ''.join(c for c in s.lower() if c.isalnum() or c in 'áéíóúâêôãõçà')
PAUSAS = [('feito', 'de', 'gelo'), ('boneco', 'de', 'neve'), ('obedecer', 'a', 'ele'), ('noite', 'eu', 'abri'), ('em', 'mil', 'pedaços')]
y, sr = sf.read(tmp)
# cada intervalo entre palavras vira o alvo: 0,15 s no máximo; nos pontos [pausa], 0,45 s (aumenta com silêncio se a voz veio curta)
edits = []                                                  # (meio do intervalo em s, segundos a mais (+) ou a menos (-))
for i, (a, b) in enumerate(zip(W, W[1:])):
    g = b['start'] - a['end']
    fim = tuple(limpa(w['w']) for w in W[max(0, i - 3):i + 1])
    alvo = 0.45 if any(fim[-len(p):] == p for p in PAUSAS) else min(g, 0.15)
    if abs(alvo - g) > 0.01:
        edits.append(((a['end'] + b['start']) / 2, alvo - g))
out, last, fd = [], 0, int(0.005 * sr)
for meio, d in edits:
    if d < 0:
        c0, c1 = int((meio + d / 2) * sr), int((meio - d / 2) * sr)
        seg = y[last:c0].copy(); last = c1
    else:
        c0 = int(meio * sr); seg = y[last:c0].copy(); last = c0
    if len(seg) > 2 * fd:
        seg[-fd:] *= np.linspace(1, 0, fd)
        if out: seg[:fd] *= np.linspace(0, 1, fd)
    out.append(seg)
    if d > 0: out.append(np.zeros(int(d * sr)))
seg = y[last:].copy(); seg[:fd] *= np.linspace(0, 1, fd); out.append(seg)
sf.write(tmp, np.concatenate(out), sr)
def t(x): return x + sum(d for meio, d in edits if x > meio)
P = [[round(t(w['start']), 3), round(t(w['end']), 3), w['w']] for w in W]
json.dump({'palavras': P}, open(os.path.join(AQUI, 'palavras.json'), 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-b:a', '320k',
                os.path.join(AQUI, 'narracao.mp3')], check=True)
os.remove(tmp)
dur = len(np.concatenate(out)) / sr
print(len(edits), 'pausas mudadas; duração', round(dur, 2), 's;', len(P), 'palavras;', round(len(P) / dur * 60), 'por minuto')
print(' '.join(w['w'] for w in W))
