"""S20: muda de leve a voz dos amigos do Kromo, sem mudar os tempos (24/12/2026).
Léo: -2 semitons (mais grave). Teteu: +2 semitons (mais fino). Invertido a pedido do usuário em 24/12. Uso: python3 -I vozes_amigos.py (dentro de narracao/)."""
import json, subprocess, numpy as np, soundfile as sf
SR = 44100
P = json.load(open('palavras.json'))['palavras']
LEO = [(55, 60), (140, 154), (160, 168), (173, 177), (383, 384)]
TETEU = [(42, 44), (185, 199), (205, 216), (221, 229), (359, 365)]
def ler(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()
def tom(seg, st):
    r = 2 ** (st / 12)
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                        f'asetrate={SR*r:.0f},aresample={SR},atempo={1/r:.5f}', '-f', 'f32le', '-'], input=seg.tobytes(), capture_output=True, check=True)
    o = np.frombuffer(p.stdout, np.float32)
    o = np.pad(o, (0, max(0, len(seg) - len(o))))[:len(seg)]
    return o
y = ler('narracao.mp3'); fd = int(0.012 * SR)
for spans, st in ((LEO, -2.0), (TETEU, 2.0)):
    for a, b in spans:
        i0, i1 = int((P[a][0] - 0.03) * SR), int((P[b][1] + 0.06) * SR)
        novo = tom(y[i0:i1], st); w = np.ones(len(novo)); w[:fd] = np.linspace(0, 1, fd); w[-fd:] = np.linspace(1, 0, fd)
        y[i0:i1] = y[i0:i1] * (1 - w) + novo * w
sf.write('tmp.wav', y, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'tmp.wav', '-b:a', '320k', 'narracao-vozes.mp3'], check=True)
__import__('os').remove('tmp.wav'); print('ok', round(len(y) / SR, 2), 's')
