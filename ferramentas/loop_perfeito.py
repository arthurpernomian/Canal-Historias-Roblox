# Uso: python3 -I ferramentas/loop_perfeito.py ENTRADA SAIDA.wav [--min 20] [--max 45] [--de 0] [--ate FIM]
#                                              [--demo DEMO.mp3 --vezes 3]
#
# Faz um loop perfeito de uma música: um trecho que, tocado em seguida dele mesmo, não deixa ouvir onde emenda.
# Criado em 17/12/2026 (pedido do usuário: "Crie loopings perfeitos de música").
#
# Como faz:
#  1. acha as batidas (librosa) e só aceita cortes em cima de uma batida, com um número inteiro de compassos (4 batidas);
#  2. para cada começo e fim possíveis (entre --min e --max segundos), compara o som que vem DEPOIS do fim com o que vem
#     DEPOIS do começo (cor do som e notas, 2 s); o melhor par é aquele em que pular do fim para o começo soa como a música
#     continuando;
#  3. corta, e nos últimos 80 ms mistura o fim com o que vem logo antes do começo (cruzamento de potência igual), para a emenda
#     não ter estalo;
#  4. mede a emenda: a mudança de som no ponto da emenda, comparada com as mudanças normais dentro do loop
#     ("emenda/batida normal": a mudança na emenda contra a mudança numa batida comum de dentro do loop; perto de 1 ou abaixo,
#     ou abaixo da batida mais forte, = não se percebe).
# Com --demo, grava o loop tocado --vezes seguidas, para ouvir a emenda.
import argparse
import subprocess

import librosa
import numpy as np
import soundfile as sf

SR = 44100


def ler(caminho):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', caminho, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).reshape(-1, 2).copy()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('entrada')
    ap.add_argument('saida')
    ap.add_argument('--min', type=float, default=20)
    ap.add_argument('--max', type=float, default=45)
    ap.add_argument('--de', type=float, default=0)
    ap.add_argument('--ate', type=float, default=None)
    ap.add_argument('--demo')
    ap.add_argument('--vezes', type=int, default=3)
    ap.add_argument('--cruza_ms', type=float, default=80)
    a = ap.parse_args()

    y = ler(a.entrada)
    mono = y.mean(1)
    hop = 512
    yb = librosa.resample(mono, orig_sr=SR, target_sr=22050)
    tempo, batidas = librosa.beat.beat_track(y=yb, sr=22050, hop_length=hop, units='time')
    tempo = float(np.atleast_1d(tempo)[0])
    fim_util = a.ate if a.ate else len(y) / SR - 3
    batidas = np.array([b for b in batidas if a.de <= b <= fim_util])
    if len(batidas) < 16:
        raise SystemExit('poucas batidas achadas nesse trecho')
    # características por quadro: cor do som (mel) e notas (chroma)
    mel = librosa.power_to_db(librosa.feature.melspectrogram(y=yb, sr=22050, hop_length=hop, n_mels=48))
    cro = librosa.feature.chroma_stft(y=yb, sr=22050, hop_length=hop)
    feat = np.vstack([(mel - mel.mean()) / (mel.std() + 1e-9), 2 * (cro - cro.mean()) / (cro.std() + 1e-9)])
    qps = 22050 / hop
    janela = int(2.0 * qps)

    def depois(t):
        i = int(t * qps)
        v = feat[:, i:i + janela]
        return v if v.shape[1] == janela else None

    melhor = None
    for i, b0 in enumerate(batidas):
        f0 = depois(b0)
        if f0 is None:
            continue
        for j in range(i + 4, len(batidas), 4):  # compassos inteiros
            d = batidas[j] - b0
            if d < a.min:
                continue
            if d > a.max:
                break
            f1 = depois(batidas[j])
            if f1 is None:
                continue
            dist = float(np.mean((f0 - f1) ** 2))
            if melhor is None or dist < melhor[0]:
                melhor = (dist, b0, batidas[j])
    if melhor is None:
        raise SystemExit('nenhum par de começo e fim no tamanho pedido')
    _, t0, t1 = melhor
    i0, i1 = int(round(t0 * SR)), int(round(t1 * SR))
    loop = y[i0:i1].copy()
    n = int(a.cruza_ms / 1000 * SR)
    if i0 >= n:
        k = np.linspace(0, np.pi / 2, n)[:, None]
        loop[-n:] = loop[-n:] * np.cos(k) + y[i0 - n:i0] * np.sin(k)
    sf.write(a.saida, loop, SR, subtype='PCM_16')

    # medida da emenda: diferença de som entre os 50 ms antes e depois de cada ponto
    def salto(x, p):
        w = int(0.05 * SR)
        A = np.abs(np.fft.rfft(x[p - w:p].mean(1) * np.hanning(w)))
        B = np.abs(np.fft.rfft(x[p:p + w].mean(1) * np.hanning(w)))
        return float(np.sum((np.log1p(A) - np.log1p(B)) ** 2))
    dois = np.concatenate([loop, loop])
    # compara com os pontos em que a música já muda sozinha: as outras batidas de dentro do loop
    dentro = [b for b in batidas if t0 + 0.5 < b < t1 - 0.5]
    normais = [salto(loop, int((b - t0) * SR)) for b in dentro] or [salto(loop, p) for p in range(int(0.5 * SR), len(loop) - int(0.5 * SR), int(0.25 * SR))]
    emenda = salto(dois, len(loop))
    print(f'loop: {t0:.2f} a {t1:.2f} s da música ({t1 - t0:.2f} s, {round((t1 - t0) * tempo / 60)} batidas a {tempo:.0f} BPM); '
          f'emenda/batida normal = {emenda / np.median(normais):.2f} (a batida mais forte de dentro do loop: {max(normais) / np.median(normais):.2f})')
    if a.demo:
        demo = np.concatenate([loop] * a.vezes)
        p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-b:a', '192k', a.demo],
                           input=demo.astype(np.float32).tobytes(), check=True)


if __name__ == '__main__':
    main()
