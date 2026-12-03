# Testes do tratar_voz.py, do caminho novo da voz no montar_teste.py (preparar_tratada) e dos
# períodos do medir_voz.py. Rode com: python3 -I -m pytest -q ferramentas/test_tratar_voz.py
# O realce do tom precisa do praat-parselmouth (pip install praat-parselmouth); a velocidade, do ffmpeg.
import numpy as np
import pytest

import tratar_voz as tv
from montar_teste import SR


def _vogal(dur, f0=150.0, amp=0.3, sr=SR):
    """Um som de voz parado (o tom e 4 harmônicos), com entrada e saída de 10 ms."""
    t = np.arange(int(round(dur * sr))) / sr
    y = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in range(1, 6))
    y = amp * y / np.abs(y).max()
    n = int(0.01 * sr)
    y[:n] *= np.linspace(0, 1, n)
    y[-n:] *= np.linspace(1, 0, n)
    return y


def _periodo(textos, ini, passo=0.3):
    return [{'texto': w, 'ini': ini + i * passo, 'fim': ini + i * passo + 0.25} for i, w in enumerate(textos)]


def test_subida_sobe_no_trecho_e_volta_ao_normal_aos_poucos():
    r = [(1.0, 1.5, 3.0)]
    assert tv.subida(0.99, r) == 0.0
    assert tv.subida(1.2, r) == pytest.approx(3.0)
    assert tv.subida(1.5 + tv.DECAI / 2, r) == pytest.approx(1.5)
    assert tv.subida(1.5 + tv.DECAI + 0.001, r) == 0.0


def test_realces_sobem_o_comeco_ate_o_alvo_sem_passar_do_maximo():
    pal = (_periodo('Nesta cidade quem tira zero.'.split(), 0.0)
           + _periodo('E naquela sexta todos viraram.'.split(), 2.0)
           + _periodo('Ela já começou bem alto.'.split(), 4.0))
    tons = [200.0] * 15
    tons[5] = 200.0 * 2 ** (2 / 12)    # o 2º período já começa 2 semitons acima: sobe só 1,5
    tons[10] = 200.0 * 2 ** (5 / 12)   # o 3º já começa 5 acima: fica como está
    comecos = [list(range(0, 5)), list(range(5, 10)), list(range(10, 15))]
    r = tv.realces_dos_comecos(pal, tons, comecos, alvo_st=3.5, maximo_st=3.0)
    assert [round(s, 2) for _, _, s in r] == [3.0, 1.5]   # o 1º pediria 3,5: fica no máximo
    assert r[0][:2] == (pal[0]['ini'], pal[1]['fim'])     # as 2 primeiras palavras


def test_realce_deixa_como_esta_o_periodo_que_ja_comeca_com_pico_alto():
    pal = _periodo('Nesta cidade quem tira zero.'.split(), 0.0)
    tons = [200.0] * 5
    picos = [200.0 * 2 ** (6.5 / 12)] + [200.0] * 4
    assert tv.realces_dos_comecos(pal, tons, [list(range(5))], 3.5, 3.5, picos, teto_st=6.0) == []
    assert len(tv.realces_dos_comecos(pal, tons, [list(range(5))], 3.5, 3.5)) == 1


def test_realcar_comecos_sobe_o_tom_so_no_trecho_realcado():
    parselmouth = pytest.importorskip('parselmouth')
    y = _vogal(2.0)
    z, feitos = tv.realcar_comecos(y, SR, [(0.5, 0.8, 3.0)])
    assert len(feitos) == 1
    ini, fim = feitos[0]
    assert ini == pytest.approx(0.47) and fim <= 0.8 + tv.DECAI + 0.15
    assert np.array_equal(z[:int(ini * SR)], y[:int(ini * SR)])   # fora do trecho, intacta
    assert np.array_equal(z[int(fim * SR):], y[int(fim * SR):])
    tom = parselmouth.Sound(z[int(0.55 * SR):int(0.75 * SR)], sampling_frequency=SR).to_pitch(0.01, 75, 600)
    f = tom.selected_array['frequency']
    assert np.median(f[f > 0]) == pytest.approx(150 * 2 ** (3 / 12), rel=0.03)


def test_mudar_velocidade_encurta_sem_mudar_o_tom(tmp_path):
    y = 0.5 * np.sin(2 * np.pi * 220 * np.arange(2 * SR) / SR)
    z = tv.mudar_velocidade(y, SR, 1.25, str(tmp_path))
    assert len(z) / SR == pytest.approx(1.6, abs=0.02)
    pico = np.fft.rfftfreq(len(z), 1 / SR)[np.argmax(np.abs(np.fft.rfft(z)))]
    assert pico == pytest.approx(220, abs=3)
    assert len(tv.mudar_velocidade(y, SR, 1.0, str(tmp_path))) == len(y)   # fator 1: não mexe


def _tres_palavras(meio):
    sil = np.zeros(int(0.1 * SR))
    y = np.concatenate([sil, _vogal(0.3, amp=0.2), sil, meio, sil, _vogal(0.3, amp=0.1), sil])
    pal = [{'ini': 0.1, 'fim': 0.4}, {'ini': 0.5, 'fim': 0.8}, {'ini': 0.9, 'fim': 1.2}]
    return y, pal


def test_nivelar_iguala_a_silaba_forte_das_palavras():
    # a palavra do meio tem uma sílaba forte curta (60 ms) e o resto fraco: pela média ela
    # parece fraca e subiria; pelo pico (o que o ouvido compara), ela já está no nível certo
    y, pal = _tres_palavras(np.concatenate([_vogal(0.06, amp=0.2), _vogal(0.24, amp=0.03)]))
    z, _ = tv.nivelar(y, SR, pal, forca=1.0, limite=12.0)
    pico = tv.nivel_das_palavras(z, SR, pal)
    assert max(pico) - min(pico) < 1.0
    z, _ = tv.nivelar(y, SR, pal, forca=1.0, limite=12.0, medida='media')
    pico = tv.nivel_das_palavras(z, SR, pal)
    assert max(pico) - min(pico) > 3.0


def test_nivelar_nao_deixa_a_palavra_curta_mandar_no_volume():
    # um "E" de 50 ms em que o alinhamento só pegou o começo fraco da vogal: pela medida, ele
    # subiria 12 dB e o ganho vazaria para as vizinhas; ele segue o ganho delas
    sil = np.zeros(int(0.1 * SR))
    y = np.concatenate([sil, _vogal(0.3, amp=0.2), _vogal(0.05, amp=0.01), _vogal(0.3, amp=0.2), sil])
    pal = [{'ini': 0.1, 'fim': 0.4}, {'ini': 0.4, 'fim': 0.45}, {'ini': 0.45, 'fim': 0.75}]
    z, ganhos = tv.nivelar(y, SR, pal, forca=1.0, limite=12.0)
    assert abs(ganhos[1]) < 0.5
    assert np.abs(z).max() <= np.abs(y).max() * 1.06


def _pico_db(y, a, b):
    w = int(0.03 * SR)
    seg = y[int(a * SR):int(b * SR)]
    return 20 * np.log10(max(np.sqrt(np.mean(seg[i:i + w] ** 2)) for i in range(0, len(seg) - w, int(0.01 * SR))))


def test_nivelar_da_a_vogal_fora_do_alinhamento_o_ganho_da_palavra_dela():
    # o alinhamento deu ao "E" só o começo fraco (60 ms); a vogal ficou no vão antes de "naquela",
    # que precisa subir 6 dB: a vogal não pode levar esse ganho
    sil = np.zeros(int(0.1 * SR))
    y = np.concatenate([sil, _vogal(0.3, amp=0.2), _vogal(0.06, amp=0.01), _vogal(0.08, amp=0.2),
                        np.zeros(int(0.02 * SR)), _vogal(0.3, amp=0.1), sil, _vogal(0.3, amp=0.2), sil])
    pal = [{'ini': 0.1, 'fim': 0.4}, {'ini': 0.4, 'fim': 0.46}, {'ini': 0.56, 'fim': 0.86},
           {'ini': 0.96, 'fim': 1.26}]
    z, ganhos = tv.nivelar(y, SR, pal, forca=1.0, limite=12.0)
    assert ganhos[2] == pytest.approx(6.0, abs=0.5)
    referencia = _pico_db(z, 0.1, 0.4)
    assert _pico_db(z, 0.46, 0.54) == pytest.approx(referencia, abs=1.0)   # a vogal do "E"
    assert _pico_db(z, 0.56, 0.86) == pytest.approx(referencia, abs=1.0)   # "naquela" subiu


def test_nivelar_muda_o_ganho_aos_poucos_entre_as_palavras():
    y = np.ones(int(0.7 * SR))
    pal = [{'ini': 0.0, 'fim': 0.3}, {'ini': 0.35, 'fim': 0.65}]
    z, ganhos = tv.nivelar(y, SR, pal, extras={1: 10.0})
    assert ganhos == pytest.approx([0.0, 10.0])
    db = 20 * np.log10(z)
    assert np.abs(db[:int(0.28 * SR)]).max() < 0.01
    assert np.abs(db[int(0.37 * SR):int(0.65 * SR)] - 10.0).max() < 0.01
    # sem degrau: 10 dB espalhados em 25 ms, no máximo 0,03 dB de uma amostra para a outra
    assert np.abs(np.diff(db)).max() < 0.03


def test_periodos_fecham_no_ponto_e_nas_reticencias_antes_de_maiuscula():
    from medir_voz import periodos
    textos = ['Nesta', 'cidade', 'quem', 'tira', 'zero.', 'E', 'naquela...', 'sexta', 'foi.', 'a', 'semana',
              'inteira...', 'Fui', 'eu.', '“Dez.”', 'Quem', 'fez', 'isso?', 'Do', 'lado']
    grupos = [' '.join(p['texto'] for p in g) for g in periodos([{'texto': w} for w in textos])]
    assert grupos == ['Nesta cidade quem tira zero.', 'E naquela... sexta foi.', 'a semana inteira...',
                      'Fui eu.', '“Dez.”', 'Quem fez isso?', 'Do lado']


def _narracao(lacunas):
    """12 palavras em 3 períodos; lacunas[i] = o silêncio depois da palavra i."""
    textos = ['Nesta', 'cidade', 'tem', 'zumbi.', 'E', 'eu', 'também', 'sou.', 'Mas', 'ninguém', 'pode', 'saber.']
    partes, pal, t = [np.zeros(int(0.2 * SR))], [], 0.2
    for i, w in enumerate(textos):
        partes.append(_vogal(0.25))
        pal.append({'texto': w, 'ini': t, 'fim': t + 0.25})
        t += 0.25
        if i < len(lacunas):
            partes.append(np.zeros(int(round(lacunas[i] * SR))))
            t += lacunas[i]
    partes.append(np.zeros(int(0.2 * SR)))
    return np.concatenate(partes), pal


def test_preparar_tratada_poe_a_pausa_pedida_entre_os_periodos(tmp_path):
    from montar_teste import preparar_tratada
    lacunas = [0.1, 0.1, 0.1, 0.6, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]   # 0,6 s depois de "zumbi.", 0,1 s depois de "sou."
    cfg = {'max_pausa': 0.2, 'pausa_entre_periodos': 0.35, 'tratamento': {'forca': 0.85}}
    y, pal = _narracao(lacunas)
    avisos = []
    _, novas, fator = preparar_tratada(y, pal, {}, cfg, str(tmp_path), avisos)
    lac = [b['ini'] - a['fim'] for a, b in zip(novas, novas[1:])]
    assert fator == 1.0 and avisos == []
    assert lac[3] == pytest.approx(0.35, abs=0.02)   # a de 0,6 s encurtou
    assert lac[7] == pytest.approx(0.35, abs=0.02)   # a de 0,1 s abriu
    assert all(x == pytest.approx(0.1, abs=0.03) for i, x in enumerate(lac) if i not in (3, 7))
    # a pausa de suspense pedida (antes da palavra 8, "Mas") ganha da pausa entre períodos
    y, pal = _narracao(lacunas)
    _, novas, _ = preparar_tratada(y, pal, {8: 0.5}, cfg, str(tmp_path), [])
    assert novas[8]['ini'] - novas[7]['fim'] == pytest.approx(0.5, abs=0.02)
