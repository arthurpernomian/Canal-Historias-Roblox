# Testes do montar_teste.py que não precisam de narração nem de vídeo.
# Rode com: python3 -I -m pytest -q ferramentas/test_montar_teste.py
import os

import numpy as np
import pytest
from PIL import Image

from montar_teste import (RAIZ, TELA, colar_peca_fundindo, desenhar_nota, desenhar_tela, desenhar_titulo,
                          montar_plano, pastas_das_pecas)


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


def _telao(cinza):
    """Um cenário claro com um telão cinza-escuro no meio (como o da cena 3, que é cinza 55) e
    uma sombra mais escura num canto dele (lá, só um pedacinho passa de 50)."""
    fundo = Image.new('RGBA', TELA, (120, 170, 230, 255))
    fundo.paste((cinza, cinza, cinza, 255), (TELA[0] // 4, TELA[1] // 4, 3 * TELA[0] // 4, 3 * TELA[1] // 4))
    fundo.paste((40, 40, 40, 255), (TELA[0] // 4, TELA[1] // 4, TELA[0] // 4 + 60, TELA[1] // 4 + 60))
    return fundo


def _tem_numero(tela):
    meio = tela.crop((TELA[0] * 3 // 8, TELA[1] * 3 // 8, TELA[0] * 5 // 8, TELA[1] * 5 // 8))
    return _vermelhos(meio) + int((np.asarray(meio.convert('L')) > 240).sum()) > 1000


def test_numero_no_telao_mais_claro_aparece_com_o_limiar_certo():
    fundo = _telao(55)
    c = {'tipo': 'tela', 'numero': '10', 'caixa': [0.25, 0.25, 0.75, 0.75], 'mascara_escura': True}
    sem_limiar = fundo.copy()
    desenhar_tela(sem_limiar, dict(c), 1.0, fundo)
    com_limiar = fundo.copy()
    desenhar_tela(com_limiar, dict(c, limiar=65), 1.0, fundo)
    assert not _tem_numero(sem_limiar)
    assert _tem_numero(com_limiar)


def test_titulo_sem_contorno_nem_sombra_nao_tem_preto():
    c = {'tipo': 'titulo', 'texto': 'FESTA', 'x': 0.5, 'y': 0.5, 'tamanho': 0.2, 'cor': [30, 100, 220]}
    com = Image.new('RGBA', TELA, (250, 240, 180, 255))
    desenhar_titulo(com, c)
    sem = Image.new('RGBA', TELA, (250, 240, 180, 255))
    desenhar_titulo(sem, dict(c, contorno=[255, 255, 255], sombra=False))
    pretos = lambda img: int((np.asarray(img.convert('L')) < 40).sum())
    assert pretos(com) > 1000
    assert pretos(sem) == 0


def test_pecas_de_outras_pastas_entram_na_lista():
    assert pastas_das_pecas({}) == [os.path.join(RAIZ, 'producao', 'avatar', 'oficial')]
    assert pastas_das_pecas({'folhas': ['roteiros/01-zero-vira-zumbi/imagens']}) == [
        os.path.join(RAIZ, 'producao', 'avatar', 'oficial'),
        os.path.join(RAIZ, 'roteiros/01-zero-vira-zumbi/imagens')]


def test_ponto_mais_quieto_acha_o_silencio_entre_as_palavras():
    from montar_teste import SR, ponto_mais_quieto
    t = np.arange(int(0.6 * SR)) / SR
    y = 0.5 * np.sin(2 * np.pi * 220 * t)
    y[int(0.40 * SR):int(0.43 * SR)] = 0.0
    k = ponto_mais_quieto(y, 0.2, 0.55)
    assert int(0.40 * SR) <= k <= int(0.43 * SR)


def test_abrir_pausa_poe_silencio_com_a_voz_sumindo_aos_poucos():
    from montar_teste import SR, abrir_pausa
    y = np.ones(SR)
    k = SR // 2
    z = abrir_pausa(y, k, 0.25)
    assert len(z) == len(y) + int(0.25 * SR)
    assert np.all(z[k:k + int(0.25 * SR)] == 0)
    assert z[k - 1] < 0.01 and z[k - int(0.02 * SR) - 1] == 1.0
    assert z[k + int(0.25 * SR)] < 0.01 and z[-1] == 1.0


def _palavras(texto, ini, passo, gap_depois=None):
    pal, t = [], ini
    for i, w in enumerate(texto.split()):
        pal.append({'texto': w, 'ini': t, 'fim': t + passo})
        t += passo + (gap_depois[1] if gap_depois and i == gap_depois[0] else 0.0)
    return pal


def test_fator_do_ritmo_acelera_a_voz_lenta_e_freia_a_rapida():
    from montar_teste import fator_do_ritmo
    # 10 palavras de 2 sílabas em 4 s: 5 sílabas por segundo; a meta 7 acelera (7 / 5 = 1,4, limitado a 1,25)
    lenta = _palavras(' '.join(['casa'] * 10), 0.0, 0.4)
    assert fator_do_ritmo(lenta, {'silabas_por_segundo': 7.0}) == pytest.approx(1.25)
    # 7 sílabas por segundo: não mexe
    certa = _palavras(' '.join(['casa'] * 7), 0.0, 2 / 7)
    assert fator_do_ritmo(certa, {'silabas_por_segundo': 7.0}) == pytest.approx(1.0)
    # 7,7 sílabas por segundo: freia um pouco (7 / 7,7)
    rapida = _palavras(' '.join(['casa'] * 7), 0.0, 2 / 7.7)
    assert fator_do_ritmo(rapida, {'silabas_por_segundo': 7.0}) == pytest.approx(7 / 7.7)


def test_fator_do_ritmo_nao_conta_as_pausas_longas():
    from montar_teste import fator_do_ritmo
    # 7 sílabas por segundo falando, com uma pausa de 1 s no meio: continua 1,0
    pal = _palavras(' '.join(['casa'] * 7), 0.0, 2 / 7, gap_depois=(3, 1.0))
    assert fator_do_ritmo(pal, {'silabas_por_segundo': 7.0}) == pytest.approx(1.0)
    # pelo jeito antigo (palavras por minuto), a pausa conta
    assert fator_do_ritmo(pal, {'ppm': 230}) != pytest.approx(1.0)
