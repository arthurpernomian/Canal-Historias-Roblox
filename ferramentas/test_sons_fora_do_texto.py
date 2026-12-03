# Testes do sons_fora_do_texto.py. Rode com: python3 -I -m pytest -q ferramentas/test_sons_fora_do_texto.py
import numpy as np
import pytest

SR = 48000


def _tom(f0, a, b, n):
    """Uma voz de mentira: um tom com harmônicos de a até b segundos, num áudio de n amostras."""
    y = np.zeros(n)
    t = np.arange(int(a * SR), int(b * SR)) / SR
    y[int(a * SR):int(b * SR)] = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in range(1, 6)) * 0.2
    return y


def test_acha_o_hum_grave_no_vao_e_nao_o_comeco_da_palavra():
    from sons_fora_do_texto import sons_nos_vaos
    n = int(2.4 * SR)
    y = _tom(200, 0.1, 0.5, n) + _tom(200, 1.0, 1.4, n) + _tom(200, 1.8, 2.2, n)
    y += _tom(120, 0.65, 0.85, n)  # o "hum" grave no meio do vão
    y += _tom(120, 1.78, 1.8, n)  # só o comecinho da palavra seguinte: não conta
    pal = [dict(texto='lento...', ini=0.1, fim=0.5), dict(texto='e', ini=1.0, fim=1.4),
           dict(texto='LOUCO', ini=1.8, fim=2.2)]
    achados, normal = sons_nos_vaos(y, SR, pal)
    assert normal == pytest.approx(200, rel=0.05)
    assert len(achados) == 1
    a = achados[0]
    assert a['palavra'] == 1 and a['de'] == pytest.approx(0.65, abs=0.04) and a['ate'] == pytest.approx(0.85, abs=0.04)
    assert a['tom'] == pytest.approx(0.6, abs=0.05)


def test_vao_em_silencio_ou_com_respiro_nao_aparece():
    from sons_fora_do_texto import sons_nos_vaos
    n = int(1.6 * SR)
    rng = np.random.default_rng(1)
    y = _tom(200, 0.1, 0.5, n) + _tom(200, 1.0, 1.4, n)
    y[int(0.6 * SR):int(0.8 * SR)] += rng.standard_normal(int(0.2 * SR)) * 0.02  # um respiro, sem tom
    pal = [dict(texto='Verde...', ini=0.1, fim=0.5), dict(texto='lento...', ini=1.0, fim=1.4)]
    assert sons_nos_vaos(y, SR, pal)[0] == []
