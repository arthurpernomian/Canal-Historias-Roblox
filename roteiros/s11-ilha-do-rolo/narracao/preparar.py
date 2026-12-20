"""S11: tempos das palavras (faster-whisper), velocidade do canal e pausas curtas, menos nas pausas marcadas no roteiro.
Uso: python preparar.py BRUTA.mp3 FATOR [REFERENCIA.mp3] [PASTA_SAIDA]  ->  narracao.mp3 e palavras.json
REFERENCIA: tira os tempos e os cortes dessa outra gravação (a mesma fala com outro timbre), para as duas versões caberem nos mesmos quadros."""
import json, subprocess, sys, numpy as np, soundfile as sf
ent, f = sys.argv[1], float(sys.argv[2])
ref = sys.argv[3] if len(sys.argv) > 3 else ent
sai = sys.argv[4] if len(sys.argv) > 4 else '.'
os_ = __import__('os'); os_.makedirs(sai, exist_ok=True)
import os, torch, librosa
os.environ['PATH'] = os.path.join(os.path.dirname(torch.__file__), 'lib') + os.pathsep + os.environ['PATH']
from faster_whisper import WhisperModel
subprocess.run(['ffmpeg','-v','error','-y','-i',ref,'-af',f'atempo={f}','-ar','44100','-ac','1','tmp.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',ent,'-af',f'atempo={f}','-ar','44100','-ac','1','tmp_ent.wav'],check=True)
m = WhisperModel('large-v3-turbo', device='cuda', compute_type='float16')
y16, _ = librosa.load('tmp.wav', sr=16000)
segs, _ = m.transcribe(y16, language='pt', word_timestamps=True, initial_prompt=open('texto.txt',encoding='utf-8').read()[:600])
W = [dict(w=x.word.strip(), start=x.start, end=x.end) for s in segs for x in s.words]
y, sr = sf.read('tmp_ent.wav')
LONGAS = {'panqueca': 0.55, 'ronca': 0.5, 'não': 0.0, 'dele': 0.6, 'centímetro': 0.55, 'dormindo': 0.5}
MARCA = ['panqueca', 'ronca', 'também não', 'dele', 'centímetro', 'dormindo']
def limpa(s): return ''.join(c for c in s.lower() if c.isalnum() or c in 'áéíóúâêôãõç')
cortes = []
for i, (a, b) in enumerate(zip(W, W[1:])):
    g = b['start'] - a['end']
    k = limpa(a['w']); maxp = float(os_.environ.get('PAUSA', '0.2'))
    if k in ('panqueca', 'ronca', 'centímetro', 'dormindo') or (k == 'dele' and limpa(W[i-1]['w']) == 'bateria') or (k == 'não' and limpa(W[i-1]['w']) == 'também'):
        maxp = float(os_.environ.get('PAUSA_LONGA', '0.6'))
    if g > maxp:
        mm = (a['end'] + b['start']) / 2; t = g - maxp; cortes.append((mm - t/2, mm + t/2))
out, last, fd = [], 0, int(0.005*sr)
for c0, c1 in cortes:
    i0, i1 = int(c0*sr), int(c1*sr); seg = y[last:i0].copy()
    if len(seg) > 2*fd: seg[-fd:] *= np.linspace(1, 0, fd)
    if out and len(seg) > 2*fd: seg[:fd] *= np.linspace(0, 1, fd)
    out.append(seg); last = i1
seg = y[last:].copy(); seg[:fd] *= np.linspace(0, 1, fd); out.append(seg)
sf.write('tmp2.wav', np.concatenate(out), sr)
def t(x): return x - sum(c1 - c0 for c0, c1 in cortes if x >= c1)
P = [[round(t(w['start']), 3), round(t(w['end']), 3), w['w']] for w in W]
json.dump({'palavras': P}, open(os_.path.join(sai, 'palavras.json'), 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-i','tmp2.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','44100','-b:a','320k',os_.path.join(sai, 'narracao.mp3')],check=True)
dur = len(np.concatenate(out))/sr
print(len(cortes), 'pausas encurtadas; duração', round(dur, 2), 's;', len(P), 'palavras;', round(len(P)/dur*60), 'por minuto')
