# Testes do montar_teste.py que não precisam de narração nem de vídeo.
# Rode com: python3 -I -m pytest -q ferramentas/test_montar_teste.py
import numpy as np
import pytest
from PIL import Image

from montar_teste import TELA, colar_peca_fundindo, desenhar_nota, montar_plano


def _saturacao(img):
    return float(np.asarray(img.convert('HSV'))[..., 1].mean())


def test_saturacao_do_cenario(tmp_path):
    Image.new('RGB', (64, 36), (200, 120, 100)).save(tmp_path / 'f.png')
    pasta = str(tmp_path)
    como_esta = montar_plano(pasta, None, {'fundo': 'f.png'})
    mais_viva = montar_plano(pasta, None, {'fundo': 'f.png'}, {'saturacao': 1.5})
    plano_manda = montar_plano(pasta, None, {'fundo': 'f.png', 'saturacao': 1.0}, {'saturacao': 1.5})
    assert _saturacao(mais_viva['parada']) > _saturacao(como_esta['parada']) + 20
    assert _saturacao(plano_manda['parada']) == pytest.approx(_saturacao(como_esta['parada']))


def _vermelhos(img):
    a = np.asarray(img.convert('RGB')).astype(int)
    return int(((a[..., 0] > 180) & (a[..., 1] < 90) & (a[..., 2] < 90)).sum())


def test_nota_vai_sendo_escrita():
    c = {'tipo': 'nota', 'x': 0.5, 'y': 0.5, 'tamanho': 0.2, 'duracao': 0.4}
    contagens = []
    for tl in (-0.1, 0.0, 0.1, 0.2, 0.4, 1.0):
        tela = Image.new('RGBA', TELA, (255, 255, 255, 255))
        desenhar_nota(tela, c, tl)
        contagens.append(_vermelhos(tela))
    assert contagens[0] == contagens[1] == 0
    assert contagens[2] < contagens[3] < contagens[4]
    assert contagens[4] == contagens[5] > 0


def test_fusao_de_duas_pecas_no_meio_fica_misturada(tmp_path):
    Image.new('RGBA', (40, 80), (255, 0, 0, 255)).save(tmp_path / 'a.png')
    Image.new('RGBA', (40, 80), (0, 0, 255, 255)).save(tmp_path / 'b.png')
    c = {'tipo': 'peca', 'peca': 'a', 'x': 0.5, 'base': 0.9, 'altura': 0.5, 'obturador': 0}
    pose = {'x': 0.5, 'base': 0.9, 'altura': 0.5, 'angulo': 0.0, 'esticar': 1.0, 'sobe': 0.0, 'lx': 1.0}
    tela = Image.new('RGBA', TELA, (0, 0, 0, 255))
    colar_peca_fundindo(tela, None, str(tmp_path), c, [pose], [('a', 0.5), ('b', 0.5)])
    r, g, b, _ = tela.getpixel((TELA[0] // 2, round(0.65 * TELA[1])))
    assert abs(r - 128) < 6 and g < 6 and abs(b - 128) < 6
