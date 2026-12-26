# Testes do medir_voz.py com os achados da revisão de 26/12/2026 (R19, R20, R22, R23).
# Sinais sintéticos (numpy + ffmpeg), nada é baixado. Rode: python3 -I -m pytest -q ferramentas/test_medir_voz.py
import json
import os
import subprocess
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(__file__))
import medir_voz as mv  # noqa: E402

SR = 16000


def _wav(caminho, y, sr=SR):
    import soundfile as sf
    sf.write(caminho, y.astype(np.float32), sr)
    return str(caminho)


def _palavras_em(blocos):
    """5 palavras de 0,3 s com 0,1 s entre elas em cada bloco de 2 s."""
    out = []
    for b in blocos:
        for k in range(5):
            ini = b + 0.05 + 0.4 * k
            out.append([round(ini, 3), round(ini + 0.3, 3), f'pa{k}.' if k == 4 else f'pa{k}'])
    return out


# ------------------------------------------------------------------ R20

def test_r20_janelas_leem_o_proprio_trecho(tmp_path):
    # 2 s a 200 Hz e 2 s a 400 Hz: cada janela de 2 s tem de dar o tom do próprio trecho (antes: 200 e 200)
    t = np.arange(int(4 * SR)) / SR
    y = 0.4 * np.where(t < 2, np.sin(2 * np.pi * 200 * t), np.sin(2 * np.pi * 400 * t))
    audio = _wav(tmp_path / 'tom.wav', y)
    fala = tmp_path / 'fala.json'
    fala.write_text(json.dumps({'palavras': _palavras_em([0, 2])}), encoding='utf-8')
    saida = mv.main([audio, str(fala), '--ate', '4', '--janela', '2', '--json', str(tmp_path / 'o.json')])
    j1, j2 = saida['janelas']
    assert abs(j1['tom_mediano_hz'] - 200) <= 200 * 0.03
    assert abs(j2['tom_mediano_hz'] - 400) <= 400 * 0.03
    # a 2ª janela concorda com o corte isolado (o mesmo trecho lido sozinho)
    isolado = mv.main([audio, str(fala), '--de', '2', '--ate', '4'])
    assert abs(isolado['total']['tom_mediano_hz'] - j2['tom_mediano_hz']) <= 400 * 0.03


def test_r20_quatro_palavras_volta_sem_dado(tmp_path):
    t = np.arange(int(2 * SR)) / SR
    audio = _wav(tmp_path / 'curto.wav', 0.3 * np.sin(2 * np.pi * 220 * t))
    fala = tmp_path / 'fala.json'
    fala.write_text(json.dumps({'palavras': _palavras_em([0])[:4]}), encoding='utf-8')
    saida = mv.main([audio, str(fala), '--janela', '1', '--json', str(tmp_path / 'o.json')])   # antes: None.items
    assert 'sem_dado' in saida['total'] and saida['total']['palavras'] == 4
    assert all('sem_dado' in j for j in saida['janelas'])
    assert mv.medidas([], np.array([]), np.array([]), 0, 1)['sem_dado']


# ------------------------------------------------------------------ R19

def test_r19_todos_os_formatos_e_indice_fora(tmp_path):
    base = [[0.1, 0.4, 'oi'], [0.5, 0.9, 'mãe']]
    formatos = {
        'narracao': {'palavras': base},
        'transcritor': {'idioma': 'pt', 'versao': 'x', 'modelo': 'small',
                        'segmentos': [{'ini': 0.1, 'fim': 0.9, 'texto': 'oi mãe', 'palavras': base}]},
        'comum': {'fala': [{'ini': a, 'fim': b, 'palavra': w} for a, b, w in base]},
        'elevenlabs': {'words': [{'text': w, 'start': a, 'end': b, 'type': 'word'} for a, b, w in base]
                       + [{'text': ' ', 'start': 0.4, 'end': 0.5, 'type': 'spacing'}]},
        'alinhamento': {'characters': list('oi mãe'),
                        'character_start_times_seconds': [0.1, 0.25, 0.4, 0.5, 0.6, 0.75],
                        'character_end_times_seconds': [0.25, 0.4, 0.5, 0.6, 0.75, 0.9]},
    }
    for nome, dados in formatos.items():
        arq = tmp_path / f'{nome}.json'
        arq.write_text(json.dumps(dados, ensure_ascii=False), encoding='utf-8')
        pal = mv.ler_palavras(str(arq))
        assert [p['texto'] for p in pal] == ['oi', 'mãe'], nome
        if nome != 'alinhamento':
            assert [(p['ini'], p['fim']) for p in pal] == [(0.1, 0.4), (0.5, 0.9)], nome
    _, idioma = mv.ler_palavras(str(tmp_path / 'transcritor.json'), com_idioma=True)
    assert idioma == 'pt'
    audio = _wav(tmp_path / 'a.wav', np.zeros(SR))
    with pytest.raises(SystemExit):
        mv.main([audio, str(tmp_path / 'narracao.json'), '--palavra', '99'])
    assert mv.main([audio, str(tmp_path / 'narracao.json'), '--palavra', '1'])['total']['palavras'] == 2


def test_r19_fala_ausente_e_aceita(tmp_path):
    audio = _wav(tmp_path / 'a.wav', np.zeros(SR))
    fala = tmp_path / 'vazia.json'
    fala.write_text(json.dumps({'words': []}), encoding='utf-8')
    saida = mv.main([audio, str(fala)])
    assert saida['total']['palavras'] == 0 and 'sem_dado' in saida['total']


# ------------------------------------------------------------------ R23

def test_r23_ocupacao_pela_uniao():
    sel = [{'ini': 0.0, 'fim': 2.5}, {'ini': 2.0, 'fim': 3.7}]
    op = mv.ocupacao_e_pausas(sel, 0.0, 4.0)
    assert op['ocupacao'] == pytest.approx(0.925)        # antes: 105%
    assert op['sobreposicao_s'] == pytest.approx(0.5)
    assert op['pausa_inicio_s'] == pytest.approx(0.0)
    assert op['pausa_cauda_s'] == pytest.approx(0.3)


def test_r23_pausa_igual_ao_limite_conta():
    sel = [{'ini': 0.5, 'fim': 1.0}, {'ini': 1.4, 'fim': 2.0}, {'ini': 3.0, 'fim': 3.5}]   # lacunas 0,4 e 1,0
    assert len(mv.ocupacao_e_pausas(sel, 0, 4, limiar=0.4)['pausas']) == 2
    assert len(mv.ocupacao_e_pausas(sel, 0, 4, limiar=1.0)['pausas']) == 1
    assert len(mv.ocupacao_e_pausas(sel, 0, 4, limiar=1.0 + 1e-3)['pausas']) == 0
    op = mv.ocupacao_e_pausas(sel, 0, 4)
    assert op['pausa_inicio_s'] == pytest.approx(0.5) and op['pausa_cauda_s'] == pytest.approx(0.5)


# ------------------------------------------------------------------ R22

def test_r22_silabas_idioma_e_articulacao_separada():
    assert mv.silabas_medida('saúde') == 3 and mv.silabas_medida('país') == 2
    assert mv.silabas_medida('10') == 1                  # "dez" (antes: zero)
    assert mv.silabas_medida('Hund', 'de') is None       # sem regra: não inventa
    assert mv.silabas('saúde') == 2                      # o contador antigo continua para quem o importa
    pal = [{'texto': w, 'ini': 0.5 * k, 'fim': 0.5 * k + 0.4, 'fala': False} for k, w in
           enumerate(['casa', 'bola', 'pato', 'gato', 'mala.'])]
    f0 = np.full(400, np.nan)
    db = np.full(400, -20.0)
    mv.medir_palavras(pal, f0, db, 0.0, 'pt')
    m = mv.medidas(pal, f0, db, 0.0, 4.0)
    assert m['idioma'] == 'pt' and m['silabas_aproximadas'] is True
    assert m['articulacao_silabas_por_segundo'] == pytest.approx(10 / 2.4, abs=0.01)   # 10 sílabas falando 2,4 s
    assert m['silabas_por_segundo_no_total'] == pytest.approx(10 / 4.0, abs=0.01)      # sobre os 4 s da janela
    mv.medir_palavras(pal, f0, db, 0.0, 'de')
    m = mv.medidas(pal, f0, db, 0.0, 4.0, idioma='de')
    assert m['articulacao_silabas_por_segundo'] is None and 'de' in m['silabas_motivo']
