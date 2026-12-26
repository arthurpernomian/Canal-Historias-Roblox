import csv
import os

import pytest

import avaliacao_humana as ah
import biblia_comum as bc


def ficha(caminho, linhas, avaliador='A'):
    base = {'avaliador': avaliador, 'versao': 'x', 'id_video': 'v', 'hash_video': 'h'}
    ah.gravar_ficha(caminho, [{**base, **l} for l in linhas])
    return str(caminho)


def corte(t, tipo='corte seco', **extra):
    return {'tipo': tipo, 'inicio_s_inclusivo': str(t), **extra}


def test_colunas_iguais_a_ficha_da_revisao():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(raiz, 'docs/recebidos/revisao-identidades-2026-12-26/10-Ficha.csv'), encoding='utf-8-sig') as f:
        cab = next(csv.reader(f, delimiter=';'))
    assert cab == ah.COLUNAS


def test_nova_ficha_cega_guarda_candidatos_a_parte(tmp_path):
    video = tmp_path / 'v.mp4'
    video.write_bytes(b'video')
    ev = tmp_path / 'ev.csv'
    bc.gravar_eventos(str(ev), [{'quadro': 30, 't': 1.0, 'estado': 'retido'}])
    saida = tmp_path / 'ficha-ana.csv'
    f, cand = ah.nova_ficha(str(video), 'Ana', str(saida), str(ev))
    linhas = ah.ler_ficha(f)
    assert len(linhas) == 1 and linhas[0]['hash_video'] == bc.hash_arquivo(str(video))
    assert linhas[0]['avaliador'] == 'Ana' and linhas[0]['inicio_s_inclusivo'] == ''
    texto = saida.read_text(encoding='utf-8-sig')
    assert texto.splitlines()[0] == ';'.join(ah.COLUNAS)
    assert '1.0' not in texto          # os candidatos não entram na 1ª passagem
    assert bc.ler_eventos(cand)[0]['t'] == 1.0


def test_quadro_exato_e_tolerancia_com_pareamento_unico(tmp_path):
    # a 30 qps: 1.0 s = quadro 31. A marca 31, 61 e 62; B marca 31, 60 (1 quadro de 61 e 2 de 62) e 90.
    a = ficha(tmp_path / 'a.csv', [corte(1.0), corte(2.0), corte(61 / 30)])
    b = ficha(tmp_path / 'b.csv', [corte(1.0), corte(59 / 30), corte(3.0)], 'B')
    r = ah.comparar(a, b, qps=30)['cortes']
    ex, tol = r['quadro_exato'], r['tolerancia_1_quadro']
    assert (ex['acertos'], ex['falsos_alarmes'], ex['perdas']) == (1, 2, 2)
    # o quadro 60 de B só pode parear uma vez (com o 61 de A); o 62 sobra
    assert (tol['acertos'], tol['falsos_alarmes'], tol['perdas']) == (2, 1, 1)
    assert tol['precisao'] == round(2 / 3, 4) and tol['sensibilidade'] == round(2 / 3, 4)


def test_denominador_zero_e_indefinido(tmp_path):
    a = ficha(tmp_path / 'a.csv', [])
    b = ficha(tmp_path / 'b.csv', [])
    r = ah.comparar(a, b)['cortes']['quadro_exato']
    assert r['precisao'] == 'indefinido' and r['sensibilidade'] == 'indefinido'


def test_janela_inicio_incluido_fim_excluido(tmp_path):
    a = ficha(tmp_path / 'a.csv', [corte(0.0), corte(1.0), corte(2.0)])
    r = ah.comparar(a, a, janela=(0, 2))['cortes']
    assert r['marcacoes'] == 2          # o evento a 2,000 s fica fora de [0, 2)


def test_quantidade_errada_reprova_acao_obrigatoria_mesmo_com_nota_2(tmp_path):
    item = {'tipo': 'ação obrigatória', 'id_item': 'P34', 'inicio_s_inclusivo': '107.5', 'fim_s_exclusivo': '113',
            'quantidade_esperada': '25', 'nota_0_1_2_interrogacao_NA': '2'}
    a = ficha(tmp_path / 'a.csv', [{**item, 'quantidade_observada': '5'}])
    b = ficha(tmp_path / 'b.csv', [{**item, 'quantidade_observada': '25'}], 'B')
    r = ah.comparar(a, b)
    nt = r['notas']
    assert nt['matriz_A_linhas_B_colunas']['0']['2'] == 1
    assert nt['reprovadas_por_quantidade'][0]['nota_efetiva'] == '0'
    assert any(c['item'] == 'P34' for c in r['para_o_3o_revisor'])


def test_kappa_e_contagem_de_interrogacao_e_na(tmp_path):
    notas_a = ['0', '1', '2', '2', '?', 'NA']
    notas_b = ['0', '1', '2', '1', '2', 'NA']
    a = ficha(tmp_path / 'a.csv', [{'tipo': 'atuação', 'id_item': f'i{k}', 'nota_0_1_2_interrogacao_NA': n}
                                   for k, n in enumerate(notas_a)])
    b = ficha(tmp_path / 'b.csv', [{'tipo': 'atuação', 'id_item': f'i{k}', 'nota_0_1_2_interrogacao_NA': n}
                                   for k, n in enumerate(notas_b)], 'B')
    nt = ah.comparar(a, b)['notas']
    assert nt['interrogacao'] == {'A': 1, 'B': 0} and nt['NA'] == {'A': 1, 'B': 1}
    assert 0 < nt['kappa_ponderado_quadratico'] < 1
    # sem variação: kappa indefinido
    c = ficha(tmp_path / 'c.csv', [{'tipo': 'x', 'id_item': f'i{k}', 'nota_0_1_2_interrogacao_NA': '2'} for k in range(3)])
    assert 'indefinido' in str(ah.comparar(c, c)['notas']['kappa_ponderado_quadratico'])


def test_nota_invalida_para(tmp_path):
    a = ficha(tmp_path / 'a.csv', [{'tipo': 'x', 'id_item': 'i', 'nota_0_1_2_interrogacao_NA': '3'}])
    with pytest.raises(SystemExit):
        ah.ler_ficha(a)


def test_detector_contra_referencia_por_classe(tmp_path):
    ref = ficha(tmp_path / 'ref.csv', [corte(1.0), corte(2.0, 'transição gradual'), corte(3.0, 'clarão')])
    ev = tmp_path / 'ev.csv'
    # quadros base 0: 30 = 1,0 s (exato), 61 = 2,0333 s (1 quadro depois), 75 = falso alarme; 31 bruto (pisca) não conta
    bc.gravar_eventos(str(ev), [{'quadro': 30, 't': 1.0, 'estado': 'retido'}, {'quadro': 31, 't': 31 / 30, 'estado': 'bruto'},
                                {'quadro': 61, 't': 61 / 30, 'estado': 'retido'}, {'quadro': 75, 't': 2.5, 'estado': 'retido'}])
    r = ah.detector(ref, str(ev))['cortes']
    assert r['marcacoes'] == 3
    assert r['quadro_exato']['acertos'] == 1
    tol = r['tolerancia_1_quadro']
    assert (tol['acertos'], tol['falsos_alarmes'], tol['perdas']) == (2, 1, 1)
    assert tol['por_classe']['clarao']['sensibilidade'] == 0.0
    assert tol['por_classe']['transicao_gradual']['sensibilidade'] == 1.0
