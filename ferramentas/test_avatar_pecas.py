import numpy as np

from avatar_pecas import folhas_da_pasta, juntar_por_metade, juntar_por_quarto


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


def test_folha_de_2_junta_o_solto_ao_desenho_da_sua_metade():
    forma = (100, 200)
    desenhos = [_mascara(forma, 10, 90, 10, 80), _mascara(forma, 10, 90, 120, 190)]
    gota = _mascara(forma, 5, 8, 150, 153)  # uma gota solta, na metade da direita
    partes = juntar_por_metade(desenhos + [gota], forma)
    assert len(partes) == 2
    assert any(p[6, 151] and p[50, 150] for p in partes)


def test_pasta_ampliada_usa_o_folhas_json_da_pasta_imagens(tmp_path):
    (tmp_path / 'imagens').mkdir()
    (tmp_path / 'imagens-ampliadas').mkdir()
    (tmp_path / 'imagens' / 'folhas.json').write_text('{"a.png": ["s02-x", "s02-y"]}', encoding='utf-8')
    assert folhas_da_pasta(str(tmp_path / 'imagens-ampliadas')) == {'a.png': ['s02-x', 's02-y']}
    assert folhas_da_pasta(str(tmp_path)) == {}
