# Testes do guia_narracao.py. Rode com: python3 -I -m pytest -q ferramentas/test_guia_narracao.py
import json
import os

import pytest

from guia_narracao import (FIM, INICIO, RAIZ, atualizar, em_html, em_md, legendas, marcar, montar)

ROTEIRO = """# Roteiro

## Parte 1 · 0:00–0:10

### 0:00 · Gancho

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
| 0:00 | Nesta cidade, quem tira zero vira zumbi. | a prova | |
| 0:02 | A diretora gritou: “Não tem festa!” | a diretora | |

Legenda em vermelho: ZERO, ZUMBI,
FESTA.

### 0:05 · Depois

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
| 0:05 | Cento e doze zumbis, e só um zumbi riu. | a quadra | |

## Parte 2 · 0:10–0:20

### 0:10 · Outro

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
| 0:10 | Isto é de outra parte. | nada | |
"""


def _destaques(pedacos):
    return [t for t, d in pedacos if d]


def test_legendas_le_cada_bloco_mesmo_quebrada_em_duas_linhas():
    assert legendas(ROTEIRO) == {'0:00 · Gancho': ['ZERO', 'ZUMBI', 'FESTA']}


def test_marcar_so_palavras_inteiras_e_sem_ligar_para_maiusculas():
    p = marcar('Cento e doze zumbis, e só um zumbi riu.', ['ZUMBI', 'só'])
    assert _destaques(p) == ['só', 'zumbi']
    assert ''.join(t for t, _ in p) == 'Cento e doze zumbis, e só um zumbi riu.'
    assert _destaques(marcar('...fui eu.', ['FUI EU'])) == ['fui eu']
    assert _destaques(marcar('O alto-falante chiou.', ['FALANTE'])) == []
    assert marcar('Nada aqui.', []) == [('Nada aqui.', False)]


def test_montar_pega_so_a_parte_pedida_com_notas_e_falas():
    dicas = {'parte': 'Parte 1', 'notas': ['tenso', 'leve'], 'falas': [['Não tem festa', 'Diretora, firme.']]}
    blocos = montar(ROTEIRO, dicas)
    assert [b['nome'] for b in blocos] == ['Gancho', 'Depois']
    assert blocos[0]['frases'][1]['dica'] == 'Diretora, firme.'
    assert blocos[0]['frases'][0]['dica'] == ''
    assert _destaques(blocos[0]['frases'][0]['pedacos']) == ['zero', 'zumbi']
    assert _destaques(blocos[1]['frases'][0]['pedacos']) == ['só']
    b = blocos[0]
    assert b['meta_s'] == pytest.approx(b['silabas'] / 7.0)
    assert b['faixa'][0] < b['meta_s'] < b['faixa'][1]


def test_montar_recusa_notas_a_menos_e_fala_que_nao_existe():
    with pytest.raises(SystemExit):
        montar(ROTEIRO, {'parte': 'Parte 1', 'notas': ['só uma'], 'falas': []})
    with pytest.raises(SystemExit):
        montar(ROTEIRO, {'parte': 'Parte 1', 'notas': ['a', 'b'], 'falas': [['frase que não existe', 'x']]})


def test_html_escapa_o_texto_e_traz_o_cronometro():
    dicas = {'parte': 'Parte 1', 'notas': ['tenso <e> leve', 'leve'], 'falas': []}
    h = em_html(montar(ROTEIRO, dicas))
    assert 'tenso &lt;e&gt; leve' in h
    assert h.count('class="crono"') == 2 and 'id="feito-2"' in h
    assert '<b class="k">zero</b>' in h


def test_atualizar_troca_so_o_trecho_entre_as_marcas(tmp_path):
    arq = tmp_path / 'g.md'
    arq.write_text(f'antes\n{INICIO}\nvelho\n{FIM}\ndepois\n', encoding='utf-8')
    atualizar(str(arq), 'novo')
    assert arq.read_text(encoding='utf-8') == f'antes\n{INICIO}\nnovo\n{FIM}\ndepois\n'
    sem = tmp_path / 's.md'
    sem.write_text('sem marcas', encoding='utf-8')
    with pytest.raises(SystemExit):
        atualizar(str(sem), 'novo')


def test_o_guia_do_video_01_esta_em_dia_com_o_roteiro():
    with open(os.path.join(RAIZ, 'roteiros/01-zero-vira-zumbi/narracao-dicas.json'), encoding='utf-8') as f:
        dicas = json.load(f)
    with open(os.path.join(RAIZ, dicas['roteiro']), encoding='utf-8') as f:
        blocos = montar(f.read(), dicas)
    for chave, gerar in (('md', em_md), ('html', em_html)):
        with open(os.path.join(RAIZ, dicas[chave]), encoding='utf-8') as f:
            s = f.read()
        trecho = s[s.index(INICIO) + len(INICIO):s.index(FIM)].strip('\n')
        assert trecho == gerar(blocos).strip('\n'), (
            f'o {dicas[chave]} está velho: rode python3 -I ferramentas/guia_narracao.py '
            'roteiros/01-zero-vira-zumbi/narracao-dicas.json')
