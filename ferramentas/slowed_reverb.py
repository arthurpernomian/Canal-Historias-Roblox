# Uso: python3 -I ferramentas/slowed_reverb.py ENTRADA SAIDA.wav [--vel 0.85] [--reverb 0.35] [--cauda 2.8] [--corte 5000]
#
# Faz a versão "slowed + reverb" de uma música (o estilo das músicas que o usuário guardou na pasta Músicas do Drive,
# 17/12/2026): mais lenta e mais grave ao mesmo tempo (como um disco girando devagar), com um reverb de sala grande e sem os
# agudos (som quente e abafado). Use só em música livre (Mixkit, Kevin MacLeod CC BY...), porque é uma obra derivada.
#   --vel     velocidade (0.85 = 15% mais lenta e uns 2,8 semitons mais grave)
#   --reverb  quanto do reverb entra na mistura (0 a 1)
#   --cauda   duração do reverb, em segundos
#   --corte   frequência acima da qual o som é cortado (Hz)
import argparse
import subprocess

import numpy as np
import soundfile as sf
from scipy.signal import fftconvolve

SR = 44100


def ler(caminho, sr):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', caminho, '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).reshape(-1, 2).copy()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('entrada')
    ap.add_argument('saida')
    ap.add_argument('--vel', type=float, default=0.85)
    ap.add_argument('--reverb', type=float, default=0.35)
    ap.add_argument('--cauda', type=float, default=2.8)
    ap.add_argument('--corte', type=float, default=5000)
    a = ap.parse_args()
    # lido a SR*vel e tratado como SR: fica mais lento e mais grave junto
    y = ler(a.entrada, int(round(SR / a.vel)))
    # resposta de impulso de uma sala grande: ruído que cai devagar, diferente em cada lado (estéreo largo)
    rng = np.random.default_rng(7)
    n = int(a.cauda * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)) * np.exp(-6.9 * t / a.cauda)[:, None]  # cai 60 dB na cauda
    ir[: int(0.02 * SR)] = 0  # pré-atraso de 20 ms
    ir /= np.sqrt(np.sum(ir ** 2, axis=0))
    molhado = np.stack([fftconvolve(y[:, c], ir[:, c])[: len(y)] for c in range(2)], axis=1)
    molhado *= np.sqrt(np.mean(y ** 2) / (np.mean(molhado ** 2) + 1e-12))
    x = (1 - a.reverb) * y + a.reverb * molhado
    tmp = a.saida + '.tmp.wav'
    sf.write(tmp, x.astype(np.float32), SR, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af',
                    f'lowpass=f={a.corte}:p=2,lowpass=f={a.corte * 1.4:.0f},bass=g=2:f=110,loudnorm=I=-16:TP=-1.5:LRA=11',
                    '-ar', str(SR), a.saida], check=True)
    subprocess.run(['rm', '-f', tmp])
    print(f'ok: {a.saida} (velocidade {a.vel}, reverb {a.reverb}, cauda {a.cauda} s, corte {a.corte:.0f} Hz)')


if __name__ == '__main__':
    main()
