# Testes do movimento.py. Rode com: python3 -I -m pytest -q ferramentas/test_movimento.py
import math
import pytest

from movimento import (batidas_da_fala, bezier, camera_de_perto, camera_no_instante, curva,
                       distancia_entre_poses, peca_no_instante, pecas_no_instante, pose, tem_movimento, valor_nas_chaves)

PARADA = {'x': 0.4, 'base': 1.0, 'altura': 0.8}


def test_curva_aceita_o_nome_o_texto_do_editor_e_numeros():
    assert curva('Passa e volta') == (0.34, 1.56, 0.64, 1.0)
    assert curva('cubic-bezier(.34,1.56,.64,1)') == (0.34, 1.56, 0.64, 1.0)
    assert curva(' EASE OUT ') == (0.0, 0.0, 0.58, 1.0)
    assert curva([0, 0, 1, 1]) == (0.0, 0.0, 1.0, 1.0)
    for ruim in ('pula-pula', 'cubic-bezier(1.2,0,0,1)', [1, 2, 3]):
        with pytest.raises(ValueError):
            curva(ruim)


def test_todas_as_curvas_do_editor_existem():
    assert curva('Geo All Day') == (0.37, 0.0, 0.33, 0.98)
    for nome in ('Pico', 'Pico suave', 'Arranque tardio', 'Freio longo', 'Geo All Day', 'Easy Ease',
                 'Suave', 'Ease In', 'Ease Out', 'Estalo', 'Passa e volta', 'Linear', 'Avança e respira',
                 'Dois picos', 'Três picos', 'Segura no meio', 'Freia e deriva', 'Elástico'):
        p = curva(nome)
        assert bezier(p, 0) == 0.0 and bezier(p, 1) == 1.0, nome
    assert curva('tres picos') == curva('Três picos') and curva('overshoot') == curva('Passa e volta')


def test_curvas_de_varias_chaves_passam_pelas_chaves_do_editor():
    segura = curva('Segura no meio')            # 6 s: chega a 50 em 2,5 s, segura até 3,5 s
    assert bezier(segura, 2.5 / 6) == pytest.approx(0.5, abs=1e-3)
    assert bezier(segura, 3.0 / 6) == pytest.approx(0.5, abs=1e-3)
    assert bezier(segura, 3.5 / 6) == pytest.approx(0.5, abs=1e-3)
    assert bezier(curva('Avança e respira'), 0.5) == pytest.approx(0.55, abs=1e-3)
    assert bezier(curva('Freia e deriva'), 2.2 / 5) == pytest.approx(0.80, abs=1e-3)
    assert bezier(curva('Dois picos'), 0.5) == pytest.approx(0.5, abs=1e-3)
    tres = curva('Três picos')
    assert bezier(tres, 1 / 3) == pytest.approx(1 / 3, abs=1e-3)
    assert bezier(tres, 2 / 3) == pytest.approx(2 / 3, abs=1e-3)
    for nome in ('Avança e respira', 'Dois picos', 'Três picos', 'Segura no meio', 'Freia e deriva'):
        vals = [bezier(curva(nome), i / 200) for i in range(201)]
        assert all(b >= a - 1e-9 for a, b in zip(vals, vals[1:])), nome


def test_elastico_balanca_e_assenta():
    p = curva('elastico')
    vals = [bezier(p, i / 100) for i in range(101)]
    assert max(vals) > 1.1 and min(vals[20:]) < 1.0
    assert vals[-1] == 1.0


def test_bezier_vai_de_0_a_1_seguindo_a_curva():
    for nome in ('linear', 'Easy Ease', 'Passa e volta', 'Pico'):
        p = curva(nome)
        assert bezier(p, 0) == 0.0 and bezier(p, 1) == 1.0
        assert bezier(p, -0.5) == 0.0 and bezier(p, 1.5) == 1.0
    assert bezier(curva('linear'), 0.3) == pytest.approx(0.3, abs=1e-6)
    assert bezier(curva('Easy Ease'), 0.5) == pytest.approx(0.5, abs=1e-6)
    assert bezier(curva('Ease In'), 0.25) < 0.25 < bezier(curva('Ease Out'), 0.25)
    assert max(bezier(curva('Passa e volta'), i / 100) for i in range(101)) > 1.05


def test_valor_nas_chaves():
    chaves = [{'t': 0, 'x': 0.2}, {'t': 1, 'x': 0.6, 'curva': 'linear'}, {'t': 2, 'altura': 0.9}]
    assert valor_nas_chaves(chaves, 'x', -1) == 0.2
    assert valor_nas_chaves(chaves, 'x', 0.5) == pytest.approx(0.4)
    assert valor_nas_chaves(chaves, 'x', 3) == 0.6
    assert valor_nas_chaves(chaves, 'altura', 0) == 0.9
    assert valor_nas_chaves(chaves, 'angulo', 0, padrao=5) == 5
    segura = [{'t': 0, 'x': 0}, {'t': 1, 'x': 1, 'curva': 'segura'}]
    assert valor_nas_chaves(segura, 'x', 0.99) == 0 and valor_nas_chaves(segura, 'x', 1) == 1
    suave = [{'t': 0, 'x': 0}, {'t': 1, 'x': 1}]
    assert valor_nas_chaves(suave, 'x', 0.25) < 0.25


def test_batidas_da_fala_pulam_palavras_muito_juntas():
    assert batidas_da_fala([0.0, 0.1, 0.3, 0.5, 0.9]) == [0.0, 0.3, 0.9]
    assert batidas_da_fala([]) == []


def test_sem_movimento_a_peca_fica_parada():
    assert not tem_movimento(PARADA)
    assert tem_movimento(dict(PARADA, respira=True))
    assert pose(PARADA, 1.234) == {'x': 0.4, 'base': 1.0, 'altura': 0.8, 'angulo': 0.0,
                                   'esticar': 1.0, 'sobe': 0.0, 'lx': 1.0}


def test_entra_de_baixo_comeca_fora_passa_do_ponto_e_assenta():
    c = dict(PARADA, entra='baixo')
    assert pose(c, 0)['base'] == pytest.approx(1.0 + 0.8 * 1.05)
    assert pose(c, 0.35)['base'] == pytest.approx(1.0)
    assert min(pose(c, i / 100)['base'] for i in range(36)) < 0.99
    assert pose(dict(PARADA, entra='esquerda'), 0)['x'] < 0
    assert pose(dict(PARADA, entra='direita'), 0)['x'] > 1
    assert pose(dict(PARADA, entra={'de': 'pulo', 'duracao': 0.5}), 0)['altura'] < 0.1
    with pytest.raises(ValueError):
        pose(dict(PARADA, entra='cima'), 0)


def test_pulo_agacha_sobe_e_volta_ao_chao():
    c = dict(PARADA, acoes=[{'tipo': 'pulo', 'em': 1.0}])
    assert pose(c, 0.9)['sobe'] == 0 and pose(c, 0.9)['esticar'] == 1
    agachado = pose(c, 1.05)
    assert agachado['sobe'] == 0 and agachado['esticar'] < 1
    assert pose(c, 1.3)['sobe'] == pytest.approx(0.10, abs=0.002)
    assert pose(c, 1.6) == pose(PARADA, 1.6)


def test_anda_chega_no_destino_balancando():
    c = dict(PARADA, x=0.2, acoes=[{'tipo': 'anda', 'em': 0, 'duracao': 2, 'ate': 0.8}])
    assert pose(c, 0)['x'] == pytest.approx(0.2)
    assert 0.2 < pose(c, 1)['x'] < 0.8
    assert pose(c, 2)['x'] == pytest.approx(0.8) and pose(c, 3)['x'] == pytest.approx(0.8)
    assert any(pose(c, i / 10)['sobe'] > 0 for i in range(1, 20))
    assert any(pose(c, i / 10)['angulo'] != 0 for i in range(1, 20))


def test_vira_deixa_a_peca_virada():
    c = dict(PARADA, acoes=[{'tipo': 'vira', 'em': 0.5}])
    assert pose(c, 0.4)['lx'] == 1
    assert abs(pose(c, 0.625)['lx']) == pytest.approx(0.05)
    assert pose(c, 1.0)['lx'] == pytest.approx(-1)


def test_sai_para_a_direita():
    c = dict(PARADA, acoes=[{'tipo': 'sai', 'em': 0, 'para': 'direita'}])
    assert pose(c, 0)['x'] == pytest.approx(0.4) and pose(c, 0.3)['x'] > 1


def test_fala_pulsa_nas_batidas():
    c = dict(PARADA, fala=True)
    assert pose(c, 0.1, batidas=[0.0])['esticar'] > 1.02
    assert pose(c, 0.1, batidas=[0.0])['sobe'] > 0
    assert pose(c, 0.5, batidas=[0.0])['esticar'] == 1
    assert pose(c, 0.1)['esticar'] == 1


def test_susto_pula_e_treme_sempre_igual():
    c = dict(PARADA, acoes=[{'tipo': 'susto', 'em': 0}])
    assert pose(c, 0.1) == pose(c, 0.1)
    assert any(pose(c, i / 30)['x'] != 0.4 for i in range(1, 15))
    assert any(pose(c, i / 30)['sobe'] > 0 for i in range(1, 8))
    assert pose(c, 0.6) == pose(PARADA, 0.6)


def test_respira_e_balanca_oscilam():
    r = dict(PARADA, respira={'forca': 0.02, 'periodo': 2.0})
    assert pose(r, 0.5)['esticar'] == pytest.approx(1.02)
    assert pose(r, 1.5)['esticar'] == pytest.approx(0.98)
    b = dict(PARADA, balanca=True)
    assert pose(b, 0.6)['angulo'] == pytest.approx(3.5)


def test_acao_desconhecida_avisa():
    with pytest.raises(ValueError):
        pose(dict(PARADA, acoes=[{'tipo': 'danca', 'em': 0}]), 0.1)


def test_trocas_mudam_a_peca_no_meio_do_plano_de_uma_vez():
    c = dict(PARADA, peca='feliz', trocas=[{'em': 2.0, 'peca': 'assustado'}, {'em': 1.0, 'peca': 'surpreso'}])
    assert tem_movimento(c)
    assert peca_no_instante(c, 0.5) == 'feliz'
    assert peca_no_instante(c, 1.0) == 'surpreso' and peca_no_instante(c, 2.5) == 'assustado'
    assert pose(c, 1.06)['esticar'] == 1          # como no Custki: troca seca, sem pulinho
    com_pulinho = dict(c, trocas=[{'em': 1.0, 'peca': 'surpreso', 'pulinho': True}])
    assert pose(com_pulinho, 1.06)['esticar'] < 1 and pose(com_pulinho, 1.5)['esticar'] == 1


def test_camera_com_soco_no_corte_e_deriva():
    cam = {'soco': 0.022, 'soco_duracao': 0.2, 'deriva_zoom': 0.007, 'deriva_pan': 0.014}
    pl = {'zoom': [1.05, 1.15]}
    z, cx, cy = camera_no_instante(pl, cam, 0.0, 2.0, 0)
    assert z == pytest.approx(1.05 / 1.022) and (cx, cy) == (0.5, 0.5)
    assert camera_no_instante(pl, cam, 0.2, 2.0, 0)[0] == pytest.approx(1.06)
    assert camera_no_instante(pl, cam, 2.0, 2.0, 0)[0] == pytest.approx(1.15)
    z, cx, _ = camera_no_instante({}, cam, 2.0, 2.0, 0)          # sem zoom no plano: a deriva
    assert z == pytest.approx(1.014 * 1.022) and cx == pytest.approx(0.5 + 0.028 / 1.007)  # com a folga do soco
    assert camera_no_instante({}, cam, 2.0, 2.0, 1)[1] == pytest.approx(0.5 - 0.028 / 1.007)
    z = camera_no_instante({}, dict(cam, zoom_base=1.06), 2.0, 2.0, 0)[0]  # a deriva parte do zoom_base
    assert z == pytest.approx(1.06 * 1.014)
    assert camera_no_instante({'zoom': [1.0, 1.1]}, {}, 0.0, 2.0, 0)[0] == 1.0   # sem "camera": como antes
    assert camera_no_instante({'zoom': [1.1, 1.2], 'soco': 0.03}, {}, 0.0, 2.0, 0)[0] == pytest.approx(1.1 / 1.03)
    assert camera_no_instante({'zoom': [1.0, 1.1], 'soco': 0}, cam, 0.0, 2.0, 0)[0] == 1.0
    assert camera_no_instante({'zoom': [1.0, 1.1]}, cam, 0.0, 2.0, 0)[0] == 1.0  # nunca abaixo de 1
    # o soco precisa de folga: num plano que começa no zoom 1, a câmera fica (1 + soco) mais perto
    # no plano todo, para o soco aparecer (antes, ele ficava abaixo de 1 e sumia)
    assert camera_no_instante({'zoom': [1.0, 1.1]}, cam, 0.2, 2.0, 0)[0] == pytest.approx(1.01 * 1.022)
    assert camera_no_instante({'zoom': [1.0, 1.1]}, cam, 2.0, 2.0, 0)[0] == pytest.approx(1.1 * 1.022)
    assert camera_no_instante({'zoom': [1.01, 1.1]}, cam, 0.0, 2.0, 0)[0] == pytest.approx(1.0)
    z, cx, cy = camera_no_instante({'zoom': [1, 1.2], 'centro': [0.4, 0.5], 'centro_fim': [0.6, 0.5],
                                    'curva_zoom': 'linear'}, {}, 1.0, 2.0, 0)
    assert z == pytest.approx(1.1) and cx == pytest.approx(0.5)


def test_o_pan_anda_o_mesmo_tanto_na_tela_em_qualquer_zoom():
    """A deriva do pan é medida na tela, como nas referências: com zoom 2, a tela mostra metade da
    imagem, então a câmera anda metade na imagem para andar o mesmo 0,6% na tela. Antes, ela
    andava o mesmo tanto na imagem, e os planos de perto pareciam deslizar mais rápido."""
    cam = {'deriva_pan': 0.006}
    def na_tela(pl, indice=0):
        z, cx, _ = camera_no_instante(pl, cam, 2.0, 2.0, indice)
        return (cx - pl.get('centro', (0.5, 0.5))[0]) * z
    assert na_tela({'zoom': [1.0, 1.0]}) == pytest.approx(0.012)
    assert na_tela({'zoom': [2.0, 2.0]}) == pytest.approx(0.012)
    assert na_tela({'zoom': [1.6, 1.6], 'centro': [0.69, 0.4]}, indice=1) == pytest.approx(-0.012)
    # com o zoom mudando no plano, a conta usa o zoom do meio do plano
    _, cx, _ = camera_no_instante({'zoom': [1.0, 1.4], 'curva_zoom': 'linear'}, cam, 2.0, 2.0, 0)
    assert cx == pytest.approx(0.5 + 0.012 / 1.2)
    # sem zoom no plano: a deriva do zoom_base, como na receita
    _, cx, _ = camera_no_instante({}, dict(cam, zoom_base=1.06, deriva_zoom=0.02), 2.0, 2.0, 0)
    assert cx == pytest.approx(0.5 + 0.012 / (1.06 * 1.02))


def test_distancia_entre_poses_em_pixels():
    p0 = pose(PARADA, 0)
    assert distancia_entre_poses(p0, p0, (2304, 1296)) == 0
    assert distancia_entre_poses(p0, dict(p0, x=p0['x'] + 0.01), (2304, 1296)) == pytest.approx(23.04)
    assert distancia_entre_poses(p0, dict(p0, sobe=0.01), (2304, 1296)) == pytest.approx(12.96)
    assert distancia_entre_poses(p0, dict(p0, angulo=1.0), (2304, 1296)) == pytest.approx(
        0.8 * 1296 * 0.017453, rel=1e-3)


def test_troca_com_fusao_mistura_as_duas_pecas():
    c = {'peca': 'aluna', 'trocas': [{'em': 1.0, 'peca': 'meio-zumbi', 'funde': 0.2},
                                     {'em': 2.0, 'peca': 'zumbi'}]}
    assert pecas_no_instante(c, 0.5) == [('aluna', 1.0)]
    (a, pa), (b, pb) = pecas_no_instante(c, 1.1)
    assert (a, b) == ('aluna', 'meio-zumbi') and pa == pytest.approx(0.5) and pb == pytest.approx(0.5)
    assert pecas_no_instante(c, 1.25) == [('meio-zumbi', 1.0)]
    assert pecas_no_instante(c, 2.05) == [('zumbi', 1.0)]          # sem "funde": troca seca


CAMERA_DO_MODELO = {'zoom_base': 1.06, 'deriva_zoom': 0.02, 'deriva_pan': 0.006, 'soco': 0.025,
                    'soco_duracao': 0.2}


def test_camera_de_perto_comeca_igual_a_do_cenario():
    for pl in ({}, {'zoom': [1.0, 1.25], 'curva_zoom': 'Ease In'}, {'centro': [0.4, 0.5], 'centro_fim': [0.6, 0.5]}):
        assert camera_de_perto(pl, CAMERA_DO_MODELO, 0.0, 2.4, 0, 1.5) == \
            pytest.approx(camera_no_instante(pl, CAMERA_DO_MODELO, 0.0, 2.4, 0))


def test_camera_de_perto_anda_o_fator_vezes_o_que_o_cenario_anda():
    pl, dur = {}, 2.4
    z0, cx0, _ = camera_no_instante(pl, CAMERA_DO_MODELO, 1.0, dur, 0)   # o soco já passou
    z1, cx1, _ = camera_no_instante(pl, CAMERA_DO_MODELO, dur, dur, 0)
    zp0, cxp0, _ = camera_de_perto(pl, CAMERA_DO_MODELO, 1.0, dur, 0, 1.5)
    zp1, cxp1, _ = camera_de_perto(pl, CAMERA_DO_MODELO, dur, dur, 0, 1.5)
    assert cxp1 - cxp0 == pytest.approx(1.5 * (cx1 - cx0))
    assert math.log(zp1 / zp0) == pytest.approx(1.5 * math.log(z1 / z0))


def test_camera_de_perto_tem_o_mesmo_soco_e_fator_1_e_a_camera_do_cenario():
    pl = {'zoom': [1.2, 1.3]}
    assert camera_de_perto(pl, CAMERA_DO_MODELO, 0.05, 2.0, 3, 1.0) == \
        pytest.approx(camera_no_instante(pl, CAMERA_DO_MODELO, 0.05, 2.0, 3))
    za, _, _ = camera_no_instante(pl, CAMERA_DO_MODELO, 0.05, 2.0, 3)
    zb, _, _ = camera_no_instante(dict(pl, soco=0), CAMERA_DO_MODELO, 0.05, 2.0, 3)
    zpa, _, _ = camera_de_perto(pl, CAMERA_DO_MODELO, 0.05, 2.0, 3, 1.5)
    zpb, _, _ = camera_de_perto(dict(pl, soco=0), CAMERA_DO_MODELO, 0.05, 2.0, 3, 1.5)
    assert zpa / zpb == pytest.approx(za / zb)
