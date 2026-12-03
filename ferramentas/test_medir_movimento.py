# Testes das contas do medir_movimento.py (sem vídeo e sem OpenCV).
# Rode com: python3 -I -m pytest -q ferramentas/test_medir_movimento.py
import math

import pytest

from medir_movimento import curva_mais_parecida, receita, resumir_planos
from movimento import CURVAS, bezier


def test_reconhece_a_curva_pelo_caminho():
    caminho = [bezier(CURVAS['ease out'], i / 20) for i in range(21)]
    nome, erro = curva_mais_parecida(caminho)
    assert nome == 'ease out' and erro < 1e-6


def linha(t, plano, zoom=1.0, dx=0.0, resto=0.0, corte=0):
    return {'t': t, 'plano': plano, 'corte': corte, 'zoom': zoom, 'dx': dx, 'dy': 0.0, 'giro': 0.0,
            'confianca': 100, 'resto': resto, 'cx0': '', 'cy0': '', 'cx1': '', 'cy1': ''}


def test_resume_os_planos():
    linhas = [linha(i / 30, 1, zoom=1.001) for i in range(60)]
    linhas += [linha(2 + i / 30, 2, resto=0.01, corte=int(i == 0)) for i in range(30)]
    p1, p2 = resumir_planos(30, linhas)
    assert p1['camera'] == 'zoom' and p1['zoom_total'] == pytest.approx(1.001 ** 59, abs=1e-4)
    assert p1['curva'] == 'linear' and p1['duracao'] == 2.0
    assert p2['camera'] == 'parada' and p2['resto_medio'] == pytest.approx(0.01)
    assert p2['quadros_parados'] == 0


def test_receita_soco_deriva_e_personagens():
    # plano 1 (2 s): soco de 2% nos 6 primeiros quadros e depois deriva de 0,3% por segundo
    soco = 1.02 ** (1 / 6)
    deriva = 1.003 ** (1 / 30)
    linhas = [linha(0, 1)] + [linha(i / 30, 1, zoom=soco if i <= 6 else deriva) for i in range(1, 60)]
    # plano 2 (1 s): parado, com uma troca seca de expressão (2 quadros mudando)
    linhas += [linha(2 + i / 30, 2, resto=0.02 if i in (10, 11) else 0.0, corte=int(i == 0)) for i in range(30)]
    # plano 3 (1 s): personagem se mexendo o plano todo
    linhas += [linha(3 + i / 30, 3, resto=0.01, corte=int(i == 0)) for i in range(30)]
    r = receita(30, linhas)
    assert r['planos_limpos'] == 3
    assert r['soco'] == pytest.approx(0.0, abs=1e-9)  # mediana de 3 planos: só o 1º tem soco
    assert r['planos_com_soco'] == pytest.approx(1 / 3)
    assert r['classes'] == {'parado': 1, 'troca': 1, 'mexendo': 1, 'pequenos': 0}
    r1 = receita(30, linhas[:60])
    assert r1['soco'] == pytest.approx(0.02, abs=1e-6)
    assert r1['deriva_zoom'] == pytest.approx(math.log(1.003), rel=1e-3)
