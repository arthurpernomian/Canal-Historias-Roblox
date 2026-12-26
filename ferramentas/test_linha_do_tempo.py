import csv
import json

import pytest

import biblia_comum as bc
import linha_do_tempo as lt

FALA = {'palavras': [[0.0, 0.4, 'quem'], [0.4, 0.9, 'perde'], [1.0, 1.5, 'some'], [2.0, 2.6, 'agora']]}


def arquivos(tmp_path):
    (tmp_path / 'palavras.json').write_text(json.dumps(FALA), encoding='utf-8')
    mapa = {'palavras': 'palavras.json', 'efeitos': {'boom': {'id': 1, 'ate_s': 0.5}},
            'trilha': [{'musica': 'numbers', 'de': 0, 'ate': 3, 'ate_lado': 'fim'}],
            'eventos': [{'efeito': 'boom', 'palavra': 2, 'lado': 'fim', 'desloc_s': 0.1}],
            'baixas': [{'de': 1, 'ate': 1}]}
    (tmp_path / 'mapa.json').write_text(json.dumps(mapa), encoding='utf-8')
    ev = tmp_path / 'ev.csv'
    bc.gravar_eventos(str(ev), [{'quadro': 30, 't': 1.0, 'estado': 'retido'}, {'quadro': 60, 't': 2.0, 'estado': 'retido'}])
    planos = tmp_path / 'planos.csv'
    planos.write_text('plano,t_ini,dur\n1,0,1.0\n2,1.0,1.0\n3,2.0,0.8\n', encoding='utf-8')
    return tmp_path / 'mapa.json', ev, planos


def test_junta_tudo_em_ordem_de_tempo(tmp_path):
    mapa, ev, planos = arquivos(tmp_path)
    saida = tmp_path / 'linha.csv'
    assert lt.main([str(saida), '--som', str(mapa), '--eventos', str(ev), '--planos', str(planos)]) == 0
    linhas = list(csv.DictReader(open(saida, encoding='utf-8')))
    assert list(linhas[0].keys()) == lt.COLUNAS
    tempos = [float(l['t_ini']) for l in linhas]
    assert tempos == sorted(tempos)
    efeito = [l for l in linhas if l['tipo'] == 'som_efeito'][0]
    assert float(efeito['t_ini']) == pytest.approx(1.6) and float(efeito['t_fim']) == pytest.approx(2.1)
    musica = [l for l in linhas if l['tipo'] == 'som_musica'][0]
    assert (float(musica['t_ini']), float(musica['t_fim'])) == (0.0, 2.6)
    tipos = {l['tipo'] for l in linhas}
    assert tipos == {'corte', 'plano', 'palavra', 'som_musica', 'som_efeito', 'som_baixa'}
    # no mesmo instante (1,0 s) o corte vem antes do plano e da palavra
    em_1s = [l['tipo'] for l in linhas if float(l['t_ini']) == 1.0]
    assert em_1s == ['corte', 'plano', 'palavra']


def test_indice_de_palavra_fora_da_fala_e_erro(tmp_path):
    mapa, _, _ = arquivos(tmp_path)
    m = json.loads(mapa.read_text(encoding='utf-8'))
    m['eventos'][0]['palavra'] = 4
    mapa.write_text(json.dumps(m), encoding='utf-8')
    with pytest.raises(SystemExit):
        lt.montar(som=str(mapa))


def test_janela_inicio_incluido_fim_excluido(tmp_path):
    mapa, ev, planos = arquivos(tmp_path)
    linhas = lt.montar(eventos=str(ev), planos=str(planos), fala=str(tmp_path / 'palavras.json'), janela=(0.0, 2.0))
    cortes = [l['t_ini'] for l in linhas if l['tipo'] == 'corte']
    assert cortes == [1.0]                       # o corte a 2,000 s fica fora de [0, 2)
    planos_ok = [l['id'] for l in linhas if l['tipo'] == 'plano']
    assert planos_ok == ['p1', 'p2']             # o plano que começa em 2,0 não cruza [0, 2)
    assert 'agora' not in [l['texto'] for l in linhas]
