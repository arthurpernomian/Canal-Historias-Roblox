import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import biblia_comum as bc  # noqa: E402
import medir_ritmo as mr  # noqa: E402

# 3 frases: 0–2 s, 2–4 s, 4–6 s
FALA = bc.carregar_fala({'palavras': [[0, 1, 'Na'], [1, 2, 'cidade.'], [2, 3, 'Ninguém'], [3, 4, 'volta.'],
                                      [4, 5, 'Hoje'], [5, 6, 'eu.']]})


def test_contas_e_acaso():
    r = mr.medir([2.0, 3.0, 4.0], 6.0, FALA, formato='terror-com-virada')
    assert r['cortes'] == 3 and r['cortes_por_min'] == 30.0          # 60 x 3 / 6
    assert r['fim_de_frase_pct'] == round(100 * 2 / 3, 1)              # 2,0 e 4,0 no fim de frase; 3,0 no meio
    assert r['fim_de_frase_ao_acaso_pct'] == round(100 * (0.3 + 0.6 + 0.6) / 6, 1)
    assert r['falhas'] and '17 a 26' in r['falhas'][0]                  # 30/min passa da regra do usuário


def test_dentro_da_faixa_nao_falha():
    r = mr.medir([20.0, 40.0], 6 * 20.0 / 6 * 1.0 + 0, FALA, formato='terror-com-virada')   # 2 cortes em 20 s = 6/min
    assert r['falhas']
    r = mr.medir([3.0 * i for i in range(1, 7)], 20.0, FALA, formato='terror-com-virada')  # 6 em 20 s = 18/min
    assert not r['falhas']


def test_ficha_funcao_e_corte_no_meio(tmp_path):
    f = tmp_path / 'planos.md'
    f.write_text('# Ficha\n\n| # | Tempo (s) | Função | Narração |\n|---|---|---|---|\n'
                 '| P01 | 0,00–2,00 | regra | Na cidade. |\n| P02 | 2,00–3,00 | explicação | Ninguém |\n'
                 '| P03 | 3,00–4,00 | detalhe | volta. |\n| P04 | 4,00–6,00 | xyz | Hoje eu. |\n', encoding='utf-8')
    planos = mr.ler_ficha(str(f))
    assert [p['funcao'] for p in planos] == ['regra', 'explicação', 'detalhe', 'xyz']
    r = mr.medir([p['ini'] for p in planos[1:]], 6.0, FALA, planos)
    assert r['corte_no_meio_da_frase_fora_de_rajada'] == []            # o corte em 3,0 s é de um "detalhe" (rajada)
    assert r['funcao_invalida'] == ['P04: xyz']
    planos[2]['funcao'] = 'explicação'
    r = mr.medir([p['ini'] for p in planos[1:]], 6.0, FALA, planos)
    assert len(r['corte_no_meio_da_frase_fora_de_rajada']) == 1


def test_linha_de_comando_com_eventos(tmp_path):
    ev = tmp_path / 'e.csv'
    bc.gravar_eventos(str(ev), [{'quadro': 60, 't': 2.0, 'estado': 'retido'}, {'quadro': 61, 't': 2.03, 'estado': 'bruto'}])
    fala = tmp_path / 'f.json'
    fala.write_text(json.dumps({'palavras': [[0, 1, 'Na'], [1, 2, 'cidade.'], [2, 3, 'Ninguém'], [3, 4, 'volta.']]}))
    saida = tmp_path / 'r.json'
    p = subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'medir_ritmo.py'), '--fala', str(fala), '--eventos', str(ev),
                        '--duracao', '4', '--saida', str(saida)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    r = json.load(open(saida))
    assert r['cortes'] == 1 and r['fim_de_frase_pct'] == 100.0        # só o retido conta


def test_ficha_sem_tempo_para(tmp_path):
    f = tmp_path / 'x.md'
    f.write_text('| a | b |\n|---|---|\n| 1 | 2 |\n')
    try:
        mr.ler_ficha(str(f))
    except SystemExit as e:
        assert 'Tempo' in str(e)
    else:
        raise AssertionError
