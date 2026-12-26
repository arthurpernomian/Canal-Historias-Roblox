# Testes do audio_faixas.py com os achados da revisão de 26/12/2026 (R13, R19, R21, R44).
# Sinais sintéticos (numpy + ffmpeg); o Demucs e o faster-whisper são trocados por dublês (nada é baixado).
# Rode: python3 -I -m pytest -q ferramentas/test_audio_faixas.py
import json
import os
import subprocess
import sys
import types

import numpy as np
import pytest
import soundfile as sf

sys.path.insert(0, os.path.dirname(__file__))
import audio_faixas as af  # noqa: E402
import biblia_comum  # noqa: E402

SR = 44100


def _seno(f, dur, amp=0.5, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    return amp * np.sin(2 * np.pi * f * t)


def _cliques(bpm, dur, sr=SR):
    y = np.zeros(int(dur * sr))
    passo = int(sr * 60 / bpm)
    for i in range(0, len(y), passo):
        n = min(len(y) - i, 400)
        y[i:i + n] += 0.8 * np.exp(-np.arange(n) / 60.0) * np.sin(2 * np.pi * 1500 * np.arange(n) / sr)
    return y


def _video(caminho, estereo=None, sem_audio=False, dur=4.0):
    """Vídeo curto (mkv com PCM, para o som não mudar na codificação)."""
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', f'color=size=64x64:rate=30:duration={dur}']
    if not sem_audio:
        wav = str(caminho) + '.wav'
        sf.write(wav, estereo, SR, subtype='FLOAT')
        cmd += ['-i', wav, '-c:a', 'pcm_s16le', '-shortest']
    cmd += ['-c:v', 'mpeg4', str(caminho)]
    subprocess.run(cmd, check=True)
    return str(caminho)


def _dubla_demucs(monkeypatch, faixas_fn):
    """Troca o Demucs: faixas_fn(n_amostras) -> {'vocals': 2D, 'drums': 2D, 'bass': 2D, 'other': 2D}."""
    def falso(wav, tmp, dispositivo):
        n = len(sf.read(wav)[0])
        caminhos = {}
        for k, x in faixas_fn(n).items():
            c = os.path.join(tmp, f'{k}.wav')
            sf.write(c, x, SR, subtype='FLOAT')
            caminhos[k] = c
        return caminhos
    monkeypatch.setattr(af, 'separar_faixas', falso)


def _st(x):
    return np.stack([x, x], axis=1)


def _faixas_normais(n, encurta=0):
    voz = np.zeros(n)
    m = min(n, 2 * SR)
    voz[:m] = _seno(300, 2.0)[:m]
    resto = np.resize(_cliques(120, n / SR + 1), n) * 0.3
    z = np.zeros(n)
    return {'vocals': _st(voz), 'drums': _st(resto), 'bass': _st(z), 'other': _st(z)[:n - encurta]}


# ------------------------------------------------------------------ R13

def test_r13_com_som_depois_mudo_no_mesmo_destino(tmp_path, monkeypatch):
    pasta = tmp_path / 'saida'
    pasta.mkdir()
    (pasta / 'anotacao-minha.txt').write_text('não é do programa')
    _dubla_demucs(monkeypatch, _faixas_normais)
    som = _video(tmp_path / 'com_som.mkv', _st(_seno(300, 4.0, 0.3)))
    assert af.main([som, str(pasta), '--sem-voz', '--dispositivo', 'cpu']) == 0
    man = json.loads((pasta / 'manifesto.json').read_text())
    nomes = {d['arquivo'] for d in man['arquivos']}
    assert {'resumo.json', 'eventos.csv', 'batidas.csv', 'volume_por_quadro.csv'} <= nomes
    assert man['entrada']['sha256'] == biblia_comum.hash_arquivo(som) and man['versao'] == af.VERSAO
    for d in man['arquivos']:
        assert biblia_comum.hash_arquivo(str(pasta / d['arquivo'])) == d['sha256']
    # agora um vídeo mudo (faixa de áudio com zeros) no mesmo destino
    mudo = _video(tmp_path / 'mudo.mkv', np.zeros((4 * SR, 2)))
    assert af.main([mudo, str(pasta), '--sem-voz', '--dispositivo', 'cpu']) == 2
    assert not (pasta / 'eventos.csv').exists()            # nenhum evento antigo aparece como atual
    assert not (pasta / 'volume_por_quadro.csv').exists()
    r = json.loads((pasta / 'resumo.json').read_text())
    assert r['estado'] == 'mudo' and r['db_mediano']['vocals'] is None and r['bpm'] is None
    man = json.loads((pasta / 'manifesto.json').read_text())
    assert [d['arquivo'] for d in man['arquivos']] == ['resumo.json'] and man['estado'] == 'mudo'
    assert man['entrada']['sha256'] == biblia_comum.hash_arquivo(mudo)
    assert (pasta / 'anotacao-minha.txt').exists()          # material alheio fica
    assert not [x for x in os.listdir(pasta) if x.startswith('.audio_faixas-preparo-')]
    # e sem faixa de áudio nenhuma
    sem = _video(tmp_path / 'sem.mkv', sem_audio=True)
    assert af.main([sem, str(pasta), '--sem-voz']) == 2
    assert json.loads((pasta / 'resumo.json').read_text())['estado'] == 'sem faixa na origem'


def test_r13_uma_amostra_de_diferenca_e_alinhada(tmp_path, monkeypatch):
    pasta = tmp_path / 'saida'
    _dubla_demucs(monkeypatch, lambda n: _faixas_normais(n, encurta=1))
    som = _video(tmp_path / 'com_som.mkv', _st(_seno(300, 4.0, 0.3)))
    assert af.main([som, str(pasta), '--sem-voz', '--dispositivo', 'cpu']) == 0
    r = json.loads((pasta / 'resumo.json').read_text())
    assert r['alinhamento']['amostras_cortadas']['mix'] == 1 and r['alinhamento']['amostras_cortadas']['other'] == 0
    # diferença acima da tolerância para com erro, e não deixa manifesto nem resultado velho
    _dubla_demucs(monkeypatch, lambda n: _faixas_normais(n, encurta=int(0.2 * SR)))
    with pytest.raises(SystemExit):
        af.main([som, str(pasta), '--sem-voz', '--dispositivo', 'cpu'])
    assert not (pasta / 'manifesto.json').exists() and not (pasta / 'eventos.csv').exists()


def test_r13_alinhar_regra():
    a = {'mix': (np.zeros((100, 2)), SR), 'vocals': (np.zeros((99, 2)), SR)}
    out, reg = af.alinhar(a, SR)
    assert len(out['mix']) == len(out['vocals']) == 99 and reg['amostras_cortadas'] == {'mix': 1, 'vocals': 0}
    with pytest.raises(SystemExit):
        af.alinhar({'mix': (np.zeros(SR), SR), 'vocals': (np.zeros(SR // 2), SR)}, SR)


# ------------------------------------------------------------------ R21

def test_r21_tom_puro_fica_sem_bpm_e_cliques_tem_pulso():
    sr = 22050
    t = np.arange(8 * sr) / sr
    bpm, bat, motivo, _ = af.estimar_bpm(0.5 * np.sin(2 * np.pi * 440 * t), sr)
    assert bpm is None and bat == [] and motivo                      # antes: 117,5 BPM
    bpm, bat, motivo, forca = af.estimar_bpm(_cliques(120, 8, sr), sr)
    assert bpm is not None and 110 <= bpm <= 130 and motivo is None and forca >= af.PULSO_MIN


def test_r21_diferenca_pareada_12db():
    # voz forte nos 2 primeiros segundos; resto 12,04 dB abaixo nesse trecho e forte depois
    voz = np.concatenate([_seno(300, 2.0, 1.0), np.zeros(2 * SR)])
    resto = np.concatenate([_seno(500, 2.0, 0.25), _seno(500, 2.0, 1.0)])
    dv, dr = af.db_por_quadro(voz, SR, 30), af.db_por_quadro(resto, SR, 30)
    dif, pares = af.diferenca_pareada(dv, dr)
    assert dif == pytest.approx(12.04, abs=0.05) and pares == 60
    assert af.diferenca_pareada(np.full(5, -100.0), np.zeros(5)) == (None, 0)


def test_r21_transcricao_respeita_dispositivo_e_grava_fala(tmp_path, monkeypatch):
    usados = {}

    class Palavra:
        def __init__(self, s, e, w):
            self.start, self.end, self.word, self.probability = s, e, w, 0.9

    class Seg:
        start, end, text = 0.1, 0.9, ' oi mãe'
        words = [Palavra(0.1, 0.4, ' oi'), Palavra(0.5, 0.9, ' mãe')]

    class Modelo:
        def __init__(self, nome, device, compute_type):
            usados.update(nome=nome, device=device, compute_type=compute_type)

        def transcribe(self, audio, **kw):
            return [Seg()], types.SimpleNamespace(language='pt')
    monkeypatch.setitem(sys.modules, 'faster_whisper', types.SimpleNamespace(WhisperModel=Modelo))
    a = types.SimpleNamespace(dispositivo='cpu', modelo='small', idioma=None)
    n = af.transcrever(a, _st(_seno(300, 1.0)), SR, 30, str(tmp_path))
    assert n == 2 and usados['device'] == 'cpu' and usados['compute_type'] == 'int8'   # antes: sempre CUDA
    fala = json.loads((tmp_path / 'fala.json').read_text())
    assert fala['modelo'] == 'small' and fala['versao'] == af.VERSAO and fala['idioma'] == 'pt'
    assert [p['palavra'] for p in biblia_comum.carregar_fala(fala)] == ['oi', 'mãe']   # R19: formato único


# ------------------------------------------------------------------ R44

def test_r44_fase_invertida_alerta_sem_chamar_de_silencioso(tmp_path):
    x = _seno(440, 3.0, 0.5)
    est = np.stack([x, -x], axis=1)
    f = af.fase(est)
    assert f['alerta'] and 'cancelamento de fase' in f['alerta']
    assert f['silencioso'] is False
    assert f['db_rms_por_canal']['canal_1'] == pytest.approx(-9.03, abs=0.05)
    assert f['db_rms_conjunto'] == pytest.approx(-9.03, abs=0.05)
    assert af.db_por_quadro(est, SR, 30).min() > -10          # o volume por quadro não some
    assert af.fase(np.stack([x, x], axis=1))['alerta'] is None
    wav = str(tmp_path / 'inv.wav')
    sf.write(wav, est, SR)
    conj = af.loudness(wav)
    c1 = af.loudness(wav, 'pan=mono|c0=c0')
    mono = af.loudness(wav, 'pan=mono|c0=0.5*c0+0.5*c1')
    assert conj['lufs'] is not None and conj['lufs'] > -20 and c1['lufs'] > -20
    assert conj['pico_real_dbtp'] is not None and conj['lra_lu'] is not None
    assert mono['lufs'] is None or mono['lufs'] < -60           # a escuta mono cancela, à parte
