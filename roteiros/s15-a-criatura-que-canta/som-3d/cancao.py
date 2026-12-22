"""A canção da criatura (S15): melodia nossa, de ninar, em lá menor, numa caixinha de música desafinada com eco. Feita por código (sem créditos).
Uso: python3 -I cancao.py SAIDA.wav"""
import sys, numpy as np, soundfile as sf
SR = 44100
def nota(n): return 440 * 2 ** ((n - 69) / 12)
# (nota MIDI, duração em tempos); 0 = pausa. Melodia original, 8 compassos 3/4, lenta.
MEL = [(76,1),(74,1),(72,1),(71,2),(69,1),(72,1),(71,1),(69,1),(68,3),
       (76,1),(77,1),(76,1),(74,2),(72,1),(71,1),(72,1),(68,1),(69,3),
       (64,1),(69,1),(72,1),(76,2),(74,1),(72,1),(71,1),(69,1),(71,3),
       (72,1),(71,1),(69,1),(68,1),(69,1),(71,1),(69,4),(0,2)]
BPM = 66; T = 60 / BPM
def sino(f, d):
    t = np.arange(int(SR * (d + 1.8))) / SR
    det = f * (1 + 0.004 * np.sin(2 * np.pi * 0.7 * t))  # desafinada, como caixinha velha
    s = sum(a * np.sin(2 * np.pi * det * k * t) * np.exp(-t * (2.2 + k)) for k, a in [(1, 1), (2.01, .35), (3.98, .18), (5.4, .07)])
    return s * np.minimum(1, t / .004)
tot = sum(d for _, d in MEL) * T
y = np.zeros(int(SR * (tot * 2 + 6)))
pos = 0.0
for rep in range(2):
    for n, d in MEL:
        if n:
            s = sino(nota(n), d * T); i = int(pos * SR); y[i:i + len(s)] += s * (0.85 if rep else 1)
            # a mesma nota uma oitava abaixo, bem baixa: fica mais estranha
            s2 = sino(nota(n - 12) * 1.003, d * T) * .18; y[i:i + len(s2)] += s2
        pos += d * T
# eco longo (vários reflexos) = "lá longe, no mar"
out = y.copy()
for k, (dl, g) in enumerate([(.23, .45), (.41, .33), (.67, .25), (1.1, .18), (1.6, .12), (2.3, .08)]):
    i = int(dl * SR); out[i:] += y[:-i] * g
# drone grave do mar
t = np.arange(len(out)) / SR
out += 0.05 * np.sin(2 * np.pi * 55 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.08 * t))
out /= np.abs(out).max() * 1.12
fade = int(3 * SR); out[-fade:] *= np.linspace(1, 0, fade)
sf.write(sys.argv[1], np.stack([out, np.roll(out, int(.012 * SR))], 1), SR)
print(round(len(out) / SR, 1), 's')
