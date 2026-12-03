import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contar_enquadramentos as ce  # noqa: E402


def miniatura(semente, legenda=0):
    m = np.random.default_rng(semente).integers(0, 255, (27, 48)).astype(np.float32)
    m[22:] = legenda  # a faixa da legenda muda a cada palavra
    return m


def test_o_mesmo_quadro_com_outra_legenda_e_o_mesmo_enquadramento():
    a, b = ce.vetor(miniatura(1, legenda=0)), ce.vetor(miniatura(1, legenda=255))
    assert ce.agrupar([a, b]) == [0, 0]


def test_quadros_diferentes_sao_enquadramentos_diferentes_e_a_volta_e_reconhecida():
    um, outro = ce.vetor(miniatura(1)), ce.vetor(miniatura(2))
    assert ce.agrupar([um, outro, um]) == [0, 1, 0]


def test_a_mesma_imagem_mais_clara_continua_igual():
    m = miniatura(3)
    assert ce.agrupar([ce.vetor(m), ce.vetor(m * 0.7 + 40)]) == [0, 0]
