# Testes do montagem.py. Rode com: python3 -I -m pytest -q ferramentas/test_montagem.py
import numpy as np
import pytest

from montagem import (envelope_da_musica, janela_do_zoom, janelas_da_legenda, mapear,
                      marcar_chaves, palavras_do_alinhamento, planos,
                      primeira_palavra_das_linhas, silencios, texto_da_legenda,
                      trechos_mantidos)


def _alinhamento(texto, dur=0.1):
    return {'characters': list(texto),
            'character_start_times_seconds': [i * dur for i in range(len(texto))],
            'character_end_times_seconds': [(i + 1) * dur for i in range(len(texto))]}


def test_palavras_nao_contam_a_pontuacao():
    p = palavras_do_alinhamento(_alinhamento('Oi, tu. — “Já!”'))
    assert [x['texto'] for x in p] == ['Oi,', 'tu.', '“Já!”']
    assert (p[0]['ini'], p[0]['fim']) == pytest.approx((0.0, 0.2))
    assert (p[1]['ini'], p[1]['fim']) == pytest.approx((0.4, 0.6))
    assert (p[2]['ini'], p[2]['fim']) == pytest.approx((1.1, 1.3))


def test_silencios():
    sr = 1000
    y = np.concatenate([np.ones(500), np.zeros(300), np.ones(200)]) * 0.5
    s = silencios(y, sr, limiar_db=-30, minimo=0.1, janela=0.02, passo=0.01)
    assert len(s) == 1
    assert s[0] == pytest.approx((0.5, 0.8), abs=0.02)
    assert silencios(y, sr, limiar_db=-30, minimo=0.5, janela=0.02, passo=0.01) == []


def test_trechos_mantidos_encurtam_so_as_pausas_longas():
    t = trechos_mantidos([(1.0, 1.5), (2.0, 2.05)], duracao=3.0, max_pausa=0.2)
    assert t == pytest.approx([(0.0, 1.1), (1.4, 3.0)])


def test_mapear():
    t = [(0.0, 1.1), (1.4, 3.0)]
    assert mapear(0.5, t) == pytest.approx(0.5)
    assert mapear(1.2, t) == pytest.approx(1.1)
    assert mapear(2.0, t) == pytest.approx(1.7)
    assert mapear(3.0, t) == pytest.approx(2.7)


def test_texto_da_legenda():
    assert texto_da_legenda('prazer:') == 'PRAZER'
    assert texto_da_legenda('“Atenção,') == 'ATENÇÃO'
    assert texto_da_legenda('alto-falante') == 'ALTO-FALANTE'
    assert texto_da_legenda('casa.”') == 'CASA'


def test_marcar_chaves_so_a_expressao_inteira():
    textos = ['Minha', 'média', 'era', 'um', 'e', 'meio,', 'e', 'o', 'meio', 'ponto']
    assert marcar_chaves(textos, ['UM E MEIO']) == [False] * 3 + [True] * 3 + [False] * 4
    assert marcar_chaves(['o', 'Kromo,'], ['kromo']) == [False, True]


def test_janelas_da_legenda():
    p = [{'ini': 0.0, 'fim': 0.3}, {'ini': 0.35, 'fim': 0.6}, {'ini': 2.0, 'fim': 2.2}]
    assert janelas_da_legenda(p, folga=0.4) == pytest.approx([(0.0, 0.35), (0.35, 1.0), (2.0, 2.6)])


def test_primeira_palavra_das_linhas():
    linhas = ['Ah, eu sou o Kromo.', 'Minha média —', '“Atenção!”']
    assert primeira_palavra_das_linhas(linhas) == [0, 5, 7]
    textos = ['Ah,', 'eu', 'sou', 'o', 'Kromo.', 'Minha', 'média', '“Atenção!”']
    assert primeira_palavra_das_linhas(linhas, textos) == [0, 5, 7]
    with pytest.raises(ValueError):
        primeira_palavra_das_linhas(['Oi tu'], ['Oi', 'vós'])


def test_planos():
    assert planos([0.0, 1.0, 2.5], fim=4.0, antecipa=0.05) == pytest.approx(
        [(0.0, 0.95), (0.95, 2.45), (2.45, 4.0)])


def test_janela_do_zoom_fica_dentro_da_imagem():
    assert janela_do_zoom(2000, 1000, 1.0, 0.5, 0.5) == pytest.approx((0, 0, 2000, 1000))
    assert janela_do_zoom(2000, 1000, 2.0, 0.5, 0.5) == pytest.approx((500, 250, 1500, 750))
    assert janela_do_zoom(2000, 1000, 2.0, 1.0, 0.0) == pytest.approx((1000, 0, 2000, 500))


def test_envelope_da_musica():
    sr = 100
    g = envelope_da_musica(1000, sr, paradas=[(2.0, 3.0)], desce=0.1, sobe=0.1, fim_some=1.0)
    assert g[150] == pytest.approx(1.0)
    assert g[250] == pytest.approx(0.0)
    assert g[450] == pytest.approx(1.0)
    assert g[999] < 0.05
