import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))
import biblia_comum as b  # noqa: E402


def test_taxa_e_janela():
    assert b.taxa_por_minuto(6, 120) == 3.0          # R46: 6 cortes em 120 s = 3/min
    assert b.taxa_por_minuto(1, 0) is None
    assert b.dentro(0.0, 0, 2) and not b.dentro(2.0, 0, 2)   # [0, 2): 2,000 s falha


def test_uma_lista_de_eventos_para_todas_as_taxas():
    # R01: 4 s, cortes em 1, 2 e 3 s a 30 qps -> 40/min nos 3 s de abertura e 60/min no último segundo
    q = [{'t': i / 30, 'corte': 1 if i in (30, 60, 90) else 0} for i in range(120)]
    ev = b.eventos_de_corte(q)
    assert b.taxa_por_minuto(b.contar(ev, ini=0, fim=3), 3) == 40.0
    assert b.taxa_por_minuto(b.contar(ev, ini=3, fim=4), 1) == 60.0


def test_pisca_de_um_quadro_conta_uma_vez():
    q = [{'t': i / 30, 'corte': 1 if i in (30, 31) else 0} for i in range(60)]
    ev = b.eventos_de_corte(q)
    assert [e['estado'] for e in ev] == ['retido', 'bruto']
    assert b.contar(ev, 'retido') == 1 and b.contar(ev, 'bruto') == 2


def test_validacao_pareamento_unico():
    ev = [{'quadro': 30, 't': 1.0, 'estado': 'retido'}, {'quadro': 90, 't': 3.0, 'estado': 'retido'}]
    ev, perdidos = b.aplicar_validacao(ev, [1.01, 2.0], tolerancia_s=1 / 30)
    assert ev[0]['validado'] and not ev[1].get('validado') and perdidos == [2.0]


def test_fala_formatos_e_erros():
    a = b.carregar_fala({'palavras': [[0, 0.5, 'oi'], [0.5, 1.0, 'mãe']]})
    c = b.carregar_fala({'segmentos': [{'palavras': [[0, 0.5, 'oi'], [0.5, 1.0, 'mãe']]}]})
    d = b.carregar_fala({'words': [{'start': 0, 'end': 0.5, 'text': 'oi', 'type': 'word'},
                                   {'start': 0.5, 'end': 0.5, 'text': ' ', 'type': 'spacing'},
                                   {'start': 0.5, 'end': 1.0, 'text': 'mãe', 'type': 'word'}]})
    assert [x['palavra'] for x in a] == [x['palavra'] for x in c] == [x['palavra'] for x in d] == ['oi', 'mãe']
    with pytest.raises(SystemExit):
        b.palavra_por_indice(a, 99)
    with pytest.raises(SystemExit):
        b.carregar_fala({'palavras': [[1.0, 0.5, 'x']]})
    assert b.carregar_fala({'palavras': []}) == []   # fala ausente é aceita


def test_ocupacao_pela_uniao():
    occ, sob = b.ocupacao([(0, 2.5), (2, 3.7)], 4)   # R23: 92,5%, 0,5 s de sobreposição
    assert abs(occ - 0.925) < 1e-9 and abs(sob - 0.5) < 1e-9


def test_planos_dos_dois_formatos():
    p1 = b.carregar_planos([{'plano': '1', 't_ini': '0', 'dur': '1'}, {'plano': '2', 't_ini': '1', 'dur': '0.3'}])
    p2 = b.carregar_planos([{'inicio': '0', 'fim': '1'}, {'inicio': '1', 'duracao': '0.3'}])
    assert [(x['ini'], round(x['fim'], 3)) for x in p1] == [(x['ini'], round(x['fim'], 3)) for x in p2]
    with pytest.raises(SystemExit):
        b.carregar_planos([{'x': 1}])


def test_razao_e_matiz():
    assert b.razao_segura(0.1135, 0) is None and b.razao_segura(0.2, 0.1) == 2.0
    m = b.matiz_circular([2, 358], [1, 1])
    assert min(m, 360 - m) < 1                        # R35: vermelhos vizinhos continuam vermelhos
    assert b.matiz_circular([10, 200], [0.01, 0.01]) is None   # cinza não recebe matiz


def test_silabas_portugues():
    casos = {'saúde': 3, 'país': 2, 'lua': 2, 'quando': 2, 'água': 2, 'ideia': 3, '10': 1, 'cidade': 3, 'pão': 1}
    assert {w: b.silabas(w) for w in casos} == casos
    assert b.silabas('table', 'en') == 2 and b.silabas('hola', 'es') is None
    assert b.numero_por_extenso(125) == 'cento e vinte e cinco'
