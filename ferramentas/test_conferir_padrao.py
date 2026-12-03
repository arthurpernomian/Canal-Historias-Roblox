# Testes do conferir_padrao.py. Rode com: python3 -I -m pytest -q ferramentas/test_conferir_padrao.py
import json
import os

from conferir_padrao import ALVOS, conferir, medidas_do_movimento, nome_ao_lado

ALVOS_DE_TESTE = [
    {'medida': 'cortes_por_minuto', 'nome': 'cortes por minuto', 'min': 25, 'max': 34, 'tipo': 'regra'},
    {'medida': 'saturacao', 'nome': 'saturação média', 'min': 0.40, 'tipo': 'regra'},
    {'medida': 'personagens_mexendo_pct', 'nome': 'personagem se mexendo (%)', 'min': 15, 'tipo': 'meta'},
]


def test_conferir_marca_o_que_ficou_fora_e_so_as_regras_reprovam():
    linhas, passou = conferir({'cortes_por_minuto': 26.0, 'saturacao': 0.47, 'personagens_mexendo_pct': 7},
                              ALVOS_DE_TESTE)
    assert [l['situacao'] for l in linhas] == ['ok', 'ok', 'abaixo da meta']
    assert passou
    linhas, passou = conferir({'cortes_por_minuto': 20.0, 'saturacao': 0.47}, ALVOS_DE_TESTE)
    assert linhas[0]['situacao'] == 'fora' and not passou
    assert linhas[2]['situacao'] == 'sem medida'


def test_medidas_do_movimento_em_porcentagem():
    r = {'soco': 0.029, 'planos_com_soco': 1.0, 'deriva_zoom': 0.0193, 'deriva_pan': 0.006,
         'classes': {'parado': 15, 'troca': 5, 'mexendo': 2, 'pequenos': 5}}
    m = medidas_do_movimento(r)
    assert m['soco_pct'] == 2.9 and m['planos_com_soco_pct'] == 100
    assert m['deriva_zoom_pct_s'] == 1.93 and m['deriva_pan_pct_s'] == 0.6
    assert m['personagens_mexendo_pct'] == 7


def test_os_alvos_do_canal_tem_tudo_o_que_a_conferencia_le():
    alvos = json.load(open(ALVOS, encoding='utf-8'))['alvos']
    for a in alvos:
        assert a['tipo'] in ('regra', 'meta') and ('min' in a or 'max' in a) and a['de_onde']
    # o vídeo modelo passa nas regras do canal (as medidas dele estão na pasta do teste)
    pasta = os.path.join(os.path.dirname(ALVOS), '..', '..', 'producao', 'testes', '2026-12-03-primeiro-minuto')
    medidas_json = os.path.join(pasta, 'primeiro-minuto-medidas.json')
    if os.path.exists(medidas_json):
        medidas = json.load(open(medidas_json, encoding='utf-8'))
        regras = [a for a in alvos if a['medida'] in medidas]
        _, passou = conferir(medidas, regras)
        assert passou


def test_nome_ao_lado_segue_o_sufixo_da_pasta_do_movimento():
    assert nome_ao_lado('/x/movimento', 'cores') == '/x/cores.txt'
    assert nome_ao_lado('/x/movimento-um-corte-por-linha', 'cores') == '/x/cores-um-corte-por-linha.txt'
