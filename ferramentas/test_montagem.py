# Testes do montagem.py. Rode com: python3 -I -m pytest -q ferramentas/test_montagem.py
import numpy as np
import pytest

from montagem import (envelope_da_musica, faixas_de_musica, hora_no_instante, janela_do_zoom,
                      janelas_da_legenda, mapear, marcar_chaves, palavras_do_alinhamento,
                      palavras_entre_aspas, planos, primeira_palavra_com,
                      primeira_palavra_das_linhas, sem_marcas, silencios, tempo_rebobinado,
                      texto_da_legenda, texto_na_tela, trechos_mantidos, juntar_com_base)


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


def test_texto_na_tela_em_minusculas_como_no_video_modelo():
    assert texto_na_tela('“Atenção,', 'baixa') == 'atenção'
    assert texto_na_tela('SEGUNDA-FEIRA.', 'baixa') == 'segunda-feira'
    assert texto_na_tela('são', 'alta') == 'SÃO'
    assert texto_na_tela('Kromo!') == 'KROMO'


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
    # com qps, o corte cai num quadro: o primeiro quadro do plano é o começo dele (tl = 0), e o
    # soco no corte começa inteiro (entre dois quadros, a parte mais rápida dele se perdia)
    cortes = planos([0.0, 1.0, 2.5], fim=4.0, antecipa=0.06, qps=30)  # 0,94 e 2,44 s
    assert cortes == [(0.0, 28 / 30), (28 / 30, 73 / 30), (73 / 30, 4.0)]
    assert [i for i in range(120) if i / 30 == cortes[1][0]] == [28]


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


def test_sem_marcas_tira_as_marcas_de_emocao_da_voz():
    s = sem_marcas(_alinhamento('[x] Oi [yy] tu'))
    assert ''.join(s['characters']) == 'Oi tu'
    assert s['character_start_times_seconds'][0] == pytest.approx(0.4)
    assert s['character_start_times_seconds'][3] == pytest.approx(1.2)
    assert len(s['character_end_times_seconds']) == 5
    assert ''.join(sem_marcas(_alinhamento('Oi [x]'))['characters']) == 'Oi '


def test_trechos_mantidos_com_pausa_maior_numa_excecao():
    t = trechos_mantidos([(1.0, 2.0), (3.0, 4.0)], duracao=5.0, max_pausa=0.2, excecoes=[(3.5, 0.6)])
    assert t == pytest.approx([(0.0, 1.1), (1.9, 3.3), (3.7, 5.0)])


def test_palavras_entre_aspas():
    assert palavras_entre_aspas('A diretora pegou o megafone: “Alguém espalhou um gabarito falso '
                                'nesta escola.”') == [(5, 11)]
    assert palavras_entre_aspas('“Dez.”') == [(0, 0)]
    assert palavras_entre_aspas('Ele disse "oi" e "tchau, tu".') == [(2, 2), (4, 5)]
    assert palavras_entre_aspas('sem aspas aqui') == []


def test_hora_no_instante_anda_devagar_nas_pontas():
    assert hora_no_instante((9, 0), (10, 15), 0.0) == pytest.approx(540)
    assert hora_no_instante((9, 0), (10, 15), 0.5) == pytest.approx(577.5)
    assert hora_no_instante((9, 0), (10, 15), 1.0) == pytest.approx(615)
    assert hora_no_instante((9, 0), (10, 15), 0.1) < 540 + 0.1 * 75


def test_faixas_de_musica():
    assert faixas_de_musica([(0.0, 'tensa'), (30.2, 'cidade')], fim=40.0) == [
        ('tensa', 0.0, 30.2), ('cidade', 30.2, 40.0)]


def test_tempo_rebobinado_volta_no_tempo():
    assert tempo_rebobinado(10.0, a=10.0, dur=1.0, de=6.0) == pytest.approx(10.0, abs=0.01)
    assert tempo_rebobinado(10.5, a=10.0, dur=1.0, de=6.0) == pytest.approx(7.0, abs=0.01)
    assert tempo_rebobinado(11.0, a=10.0, dur=1.0, de=6.0) == pytest.approx(4.0, abs=0.01)
    assert tempo_rebobinado(10.9, a=1.0, dur=10.0, de=6.0) == 0.0
    assert tempo_rebobinado(10.0, a=10.0, dur=1.0, de=6.0) < 10.0


def test_primeira_palavra_com():
    t = ['ou', 'não', 'tem', 'festa', 'pra', 'ninguém.”', 'não', 'tem']
    assert primeira_palavra_com(t, 'não tem') == 1
    assert primeira_palavra_com(t, 'NÃO TEM', desde=2) == 6
    assert primeira_palavra_com(t, 'festa', desde=0, ate=3) is None
    assert primeira_palavra_com(['voltar', 'pra', 'segunda-feira.'], 'segunda-feira') == 2


def test_juntar_com_base_o_video_vale_por_cima_da_receita():
    base = {'camera': {'soco': 0.025, 'profundidade': 1.5}, 'legenda': {'fonte': 'Montserrat Black'},
            'final': 1.5, 'sobre': 'a receita'}
    video = {'base': 'cerebro/modelo/montagem-base.json', 'legenda': {'chaves': ['ZERO']},
             'camera': {'profundidade': 1.0}, 'planos': [{'fundo': 'a.png'}], 'sobre': 'o vídeo'}
    m = juntar_com_base(base, video)
    assert m['legenda'] == {'fonte': 'Montserrat Black', 'chaves': ['ZERO']}
    assert m['camera'] == {'soco': 0.025, 'profundidade': 1.0}
    assert m['final'] == 1.5 and m['planos'] == [{'fundo': 'a.png'}] and m['sobre'] == 'o vídeo'
    assert 'base' not in m
    assert base['camera'] == {'soco': 0.025, 'profundidade': 1.5}     # a base não muda


def test_janela_vertical_dos_shorts():
    # Shorts: o recorte tem a proporção 9:16, a altura toda (dividida pelo zoom) e fica dentro da imagem
    x0, y0, x1, y1 = janela_do_zoom(2304, 1296, 1.0, 0.5, 0.5, 9 / 16)
    assert abs((x1 - x0) / (y1 - y0) - 9 / 16) < 1e-9 and y1 - y0 == 1296
    assert abs((x0 + x1) / 2 - 1152) < 1e-9
    x0, _, x1, _ = janela_do_zoom(2304, 1296, 1.0, 0.98, 0.5, 9 / 16)
    assert x1 == 2304 and x0 > 0
    assert janela_do_zoom(2304, 1296, 1.2, 0.3, 0.5) == janela_do_zoom(2304, 1296, 1.2, 0.3, 0.5, None)
