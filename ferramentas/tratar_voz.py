# O tratamento da voz do narrador, para ela soar limpa, sem pressa e sem distorção.
# Quem usa é o montar_teste.py (o "tratamento" da "narracao" no montagem.json); veja
# ferramentas/LEIAME.md. Três partes:
# - realcar_comecos(): sobe o tom do começo dos períodos pelo método PSOLA do Praat (biblioteca
#   praat-parselmouth), só no trecho realçado; o resto da voz fica intacto (refazer a voz
#   inteira pelo PSOLA trocou o tom de 1 em cada 10 palavras, num teste de 03/12/2026);
# - mudar_velocidade(): acelera ou freia a voz pelo atempo do ffmpeg, sem o som metálico do
#   esticador de antes (rubberband);
# - nivelar(): iguala o volume das palavras, como quem mexe no volume palavra por palavra, com
#   rampas suaves; no lugar do compressor rápido, que achatava a voz e subia os chiados;
# - passa_altas(): tira o ronco de baixo (abaixo de 70 Hz).
import numpy as np
from scipy import signal

DECAI = 0.15     # segundos para o tom voltar ao normal depois do realce
RAMPA = 0.025    # segundos da rampa do volume entre uma palavra e a seguinte
CURTA = 0.08     # palavras mais curtas que isso ("e", "a", "um") não mandam no volume: o tempo
                 # delas no alinhamento é incerto, e o ganho delas vazava para a sílaba vizinha


def subida(t, realces, decai=DECAI):
    """Quantos semitons o tom sobe no instante t: `s` dentro de (ini, fim, s) e voltando ao normal
    em `decai` segundos depois de fim, numa curva suave. Vale o maior dos realces."""
    melhor = 0.0
    for a, b, s in realces:
        if a <= t <= b:
            melhor = max(melhor, s)
        elif b < t < b + decai:
            melhor = max(melhor, s * 0.5 * (1 + np.cos(np.pi * (t - b) / decai)))
    return melhor


def tom_das_palavras(y, sr, pal):
    """O tom de cada palavra, pelo Praat: (medianas, picos) em Hz, o pico sendo o 90º percentil;
    nan quando a palavra não tem voz."""
    import parselmouth
    p = parselmouth.Sound(np.asarray(y, np.float64), sampling_frequency=sr).to_pitch(
        time_step=0.01, pitch_floor=75, pitch_ceiling=600)
    f0 = p.selected_array['frequency']
    t = p.xs()
    medianas, picos = [], []
    for w in pal:
        sel = f0[(t >= w['ini']) & (t <= w['fim']) & (f0 > 0)]
        medianas.append(float(np.median(sel)) if len(sel) >= 3 else np.nan)
        picos.append(float(np.percentile(sel, 90)) if len(sel) >= 3 else np.nan)
    return medianas, picos


def realces_dos_comecos(pal, tons, comecos, alvo_st, maximo_st, picos=None, teto_st=6.0):
    """Para cada período (lista dos índices das palavras), quanto subir o tom das 2 primeiras
    palavras para o começo ficar `alvo_st` semitons acima do tom mediano do período, sem passar
    de `maximo_st` e sem nunca descer. O período cujo começo já tem um pico `teto_st` semitons
    acima do período (`picos`, o pico de cada palavra) fica como está: ele já começa forte.
    Devolve [(ini, fim, semitons)]."""
    realces = []
    for g in comecos:
        tons_g = [tons[i] for i in g if not np.isnan(tons[i])]
        inicio = [tons[i] for i in g[:2] if not np.isnan(tons[i])]
        if len(g) < 4 or len(tons_g) < 3 or not inicio:
            continue
        agora = 12 * np.log2(max(inicio) / np.median(tons_g))
        if picos is not None:
            pico = [picos[i] for i in g[:2] if not np.isnan(picos[i])]
            if pico and 12 * np.log2(max(pico) / np.median(tons_g)) >= teto_st:
                continue
        s = float(np.clip(alvo_st - agora, 0.0, maximo_st))
        if s > 0.05:
            realces.append((pal[g[0]]['ini'], pal[g[min(1, len(g) - 1)]]['fim'], s))
    return realces


def _tom_limpo(valores_st, janela=5, salto=4.0):
    """Os pontos do tom (em semitons) com os saltos de oitava consertados: um ponto que foge mais
    de `salto` semitons da mediana dos vizinhos vira essa mediana."""
    v = np.asarray(valores_st, float)
    saida = v.copy()
    m = janela // 2
    for i in range(len(v)):
        viz = np.median(v[max(0, i - m):i + m + 1])
        if abs(v[i] - viz) > salto:
            saida[i] = viz
    return saida


def realcar_comecos(y, sr, realces, folga=0.06, fade=0.012):
    """Sobe o tom nos `realces` [(ini, fim, semitons)] pelo PSOLA do Praat, só no trecho de cada
    realce (do começo da primeira palavra até o tom voltar ao normal, terminando no ponto mais
    quieto); o resto da voz fica intacto. Devolve a voz e os trechos refeitos [(ini, fim)]."""
    import parselmouth
    from parselmouth.praat import call
    y = np.asarray(y, np.float64).copy()
    feitos = []
    for a, b, s in realces:
        ini = max(a - 0.03, 0.0)
        procura = int((b + DECAI) * sr), int(min(b + DECAI + 0.15, len(y) / sr) * sr)
        if procura[1] - procura[0] > int(0.01 * sr):
            e = np.convolve(y[procura[0]:procura[1]] ** 2, np.ones(int(0.01 * sr)), 'valid')
            fim = (procura[0] + int(np.argmin(e)) + int(0.005 * sr)) / sr
        else:
            fim = min(b + DECAI, len(y) / sr)
        c0, c1 = max(ini - folga, 0.0), min(fim + folga, len(y) / sr)
        trecho = y[int(c0 * sr):int(c1 * sr)]
        snd = parselmouth.Sound(trecho, sampling_frequency=sr)
        man = call(snd, 'To Manipulation', 0.01, 75, 600)
        tier = call(man, 'Extract pitch tier')
        n = int(call(tier, 'Get number of points'))
        if n < 3:
            continue
        ts = np.array([call(tier, 'Get time from index', i) for i in range(1, n + 1)])
        fs = np.array([call(tier, 'Get value at index', i) for i in range(1, n + 1)])
        limpo = _tom_limpo(12 * np.log2(fs / 100.0))
        novo = call('Create PitchTier', 'realce', snd.xmin, snd.xmax)
        for t, v in zip(ts, limpo):
            call(novo, 'Add point', t, 100.0 * 2 ** ((v + subida(t + c0, [(a, b, s)])) / 12))
        call([man, novo], 'Replace pitch tier')
        out = np.asarray(call(man, 'Get resynthesis (overlap-add)').values[0], np.float64)
        i0, i1 = int(ini * sr), int(fim * sr)
        j0 = i0 - int(c0 * sr)
        pedaco = out[j0:j0 + (i1 - i0)]
        if len(pedaco) < i1 - i0:
            continue
        nf = int(fade * sr)
        peso = np.ones(i1 - i0)
        peso[:nf] = np.linspace(0, 1, nf)
        peso[-nf:] = np.linspace(1, 0, nf)
        y[i0:i1] = y[i0:i1] * (1 - peso) + pedaco * peso
        feitos.append((ini, fim))
    return y, feitos


def mudar_velocidade(y, sr, fator, tmp):
    """A voz `fator` vezes mais rápida (acima de 1, acelera), sem mudar o tom, pelo atempo do
    ffmpeg, que trabalha no tempo (WSOLA) e não depende de medir o tom."""
    import os
    import subprocess
    import soundfile as sf
    if abs(fator - 1) < 0.005:
        return np.asarray(y, np.float64)
    a, b = os.path.join(tmp, 'vel-a.wav'), os.path.join(tmp, 'vel-b.wav')
    sf.write(a, y, sr, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', f'atempo={fator:.4f}', b], check=True)
    return sf.read(b)[0]


def janelas_das_palavras(y, sr, pal, folga=0.1):
    """O trecho de cada palavra para o volume: a palavra e, de cada lado, o vão até o ponto mais
    quieto entre ela e a vizinha (no máximo `folga` s). A vogal que o alinhamento deixou fora da
    palavra costuma estar nesse vão: no gancho, a do "E" de "E naquela" ficou num vão de 93 ms e
    recebia o ganho da palavra seguinte (03/12/2026). Devolve [(ini, fim)]."""
    y = np.asarray(y, np.float64)
    n = int(0.01 * sr)
    cortes = []
    for p, q in zip(pal, pal[1:]):
        a, b = int(p['fim'] * sr), int(q['ini'] * sr)
        if b - a > n:
            e = np.convolve(y[a:b] ** 2, np.ones(n), 'valid')
            cortes.append((a + int(np.argmin(e)) + n // 2) / sr)
        else:
            cortes.append((p['fim'] + q['ini']) / 2)
    janelas = []
    for i, p in enumerate(pal):
        ini = p['ini'] if i == 0 else max(min(p['ini'], cortes[i - 1]), p['ini'] - folga)
        fim = p['fim'] if i == len(pal) - 1 else min(max(p['fim'], cortes[i]), p['fim'] + folga)
        janelas.append((ini, fim))
    return janelas


def nivel_das_palavras(y, sr, pal, medida='pico', janelas=None):
    """O volume (dB) de cada palavra; nan para as mais curtas que 30 ms. medida='pico': o trecho
    de 30 ms mais forte da palavra (a sílaba forte), que é o que o ouvido compara de uma palavra
    para a outra e o que o medir_voz.py mede; medida='media': a palavra inteira. Igualar pela
    média deixou os picos variando 5,5 dB (o Custki varia 3,2), num teste de 03/12/2026.
    `janelas` [(ini, fim)]: mede nesses trechos (janelas_das_palavras), no lugar das palavras."""
    y = np.asarray(y, np.float64)
    w, h = int(0.03 * sr), int(0.01 * sr)
    soma = np.concatenate([[0.0], np.cumsum(y ** 2)])
    saida = []
    for ini, fim in (janelas or [(p['ini'], p['fim']) for p in pal]):
        a, b = max(int(ini * sr), 0), min(int(fim * sr), len(y))
        if b - a <= w:
            saida.append(np.nan)
            continue
        if medida == 'media':
            energia = (soma[b] - soma[a]) / (b - a)
        else:
            k = np.arange(a, b - w + 1, h)
            energia = float(((soma[k + w] - soma[k]) / w).max())
        saida.append(10 * np.log10(max(energia, 0.0) + 1e-24))
    return saida


def nivelar(y, sr, pal, forca=0.7, limite=6.0, extras=None, rampa=RAMPA, medida='pico',
            curta=CURTA, folga=0.1):
    """Cada palavra anda `forca` do caminho até o volume mediano das palavras, no máximo `limite`
    dB para cima ou para baixo; `extras` = {índice da palavra: dB a mais}; `medida`, como em
    nivel_das_palavras. O volume e o ganho valem para a palavra e para o vão até o ponto mais
    quieto entre ela e a vizinha (janelas_das_palavras, até `folga` s). A palavra mais curta que
    `curta` s não sobe nem desce além das vizinhas: o tempo dela no alinhamento é incerto. A
    troca de ganho de uma palavra para a outra cai nesse ponto quieto e é suave (média móvel de
    `rampa` s), sem estalo. Devolve (voz, ganho de cada palavra em dB)."""
    janelas = janelas_das_palavras(y, sr, pal, folga)
    niveis = nivel_das_palavras(y, sr, pal, medida, janelas)
    ok = [not np.isnan(n) for n in niveis]
    longa = [v and p['fim'] - p['ini'] >= curta for p, v in zip(pal, ok)]
    base = [n for n, v in zip(niveis, longa) if v] or [n for n, v in zip(niveis, ok) if v] or [0.0]
    med = float(np.median(base))
    ganhos = [float(np.clip((med - n) * forca, -limite, limite)) if v else np.nan
              for n, v in zip(niveis, ok)]
    for i in range(len(pal)):
        if ok[i] and not longa[i]:
            viz = [ganhos[j] for j in (_vizinha(longa, i, -1), _vizinha(longa, i, 1)) if j is not None]
            if viz:
                ganhos[i] = float(np.clip(ganhos[i], min(viz), max(viz)))
    for i, d in (extras or {}).items():
        if ok[i]:
            ganhos[i] += d
    passo = sr // 1000                      # a curva de ganho anda de milésimo em milésimo
    n = len(y) // passo + 2
    t = np.arange(n) * passo / sr
    nos = [(j, g) for j, g, v in zip(janelas, ganhos, ok) if v] or [((0.0, 0.0), 0.0)]
    nos_t = [x for j, _ in nos for x in j]
    nos_g = [g for _, g in nos for _ in (0, 1)]
    curva = np.interp(t, nos_t, nos_g)
    k = max(1, int(rampa * 1000))
    janela = np.hanning(k + 2)[1:-1]
    curva = np.convolve(np.pad(curva, k, mode='edge'), janela / janela.sum(), 'same')[k:-k]
    ganho = np.interp(np.arange(len(y)) / sr, t, curva)
    ganhos = [g if v else float(np.interp((p['ini'] + p['fim']) / 2, t, curva))
              for p, g, v in zip(pal, ganhos, ok)]
    return y * 10 ** (ganho / 20), ganhos


def _vizinha(longa, i, lado):
    j = i + lado
    while 0 <= j < len(longa):
        if longa[j]:
            return j
        j += lado
    return None


def passa_altas(y, sr, hz=70):
    sos = signal.butter(2, hz, btype='highpass', fs=sr, output='sos')
    return signal.sosfiltfilt(sos, y)


def agudos_db(y, sr):
    """Energia acima de 7 kHz em relação à faixa de 100 a 4000 Hz (dB). Sobe quando a voz ganha
    chiado ou distorção."""
    f, pot = signal.welch(y, sr, nperseg=4096)
    return float(10 * np.log10(pot[f > 7000].sum() / pot[(f > 100) & (f < 4000)].sum()))


def crista_db(y):
    """Pico em relação ao volume médio da fala (dB). Voz muito comprimida fica com crista baixa."""
    fala = y[np.abs(y) > 1e-4]
    return float(20 * np.log10(np.abs(y).max() / np.sqrt(np.mean(fala ** 2))))
