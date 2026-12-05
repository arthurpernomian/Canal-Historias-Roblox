import numpy as np

from avatar_pecas import juntar_por_quarto


def _mascara(forma, y0, y1, x0, x1):
    m = np.zeros(forma, bool)
    m[y0:y1, x0:x1] = True
    return m


def test_coracao_solto_vai_para_o_desenho_do_seu_quarto():
    forma = (100, 100)
    desenhos = [_mascara(forma, 10, 40, 10, 40), _mascara(forma, 10, 40, 60, 90),
                _mascara(forma, 60, 90, 10, 40), _mascara(forma, 60, 90, 60, 90)]
    coracao = _mascara(forma, 2, 6, 42, 46)  # em cima, à esquerda do meio
    partes = juntar_por_quarto(desenhos + [coracao], forma)
    assert len(partes) == 4
    assert any(p[3, 43] and p[20, 20] for p in partes)


def test_quarto_vazio_devolve_menos_de_quatro():
    forma = (100, 100)
    partes = juntar_por_quarto([_mascara(forma, 10, 40, 10, 40), _mascara(forma, 60, 90, 60, 90)], forma)
    assert len(partes) == 2
