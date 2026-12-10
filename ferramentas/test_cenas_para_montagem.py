import cenas_para_montagem as c


def test_tem_palavra_ignora_pontuacao_e_maiusculas():
    assert c.tem_palavra('Aí ele gritou: “Você, o moleque!”', 'você')
    assert c.tem_palavra('Aí ele gritou: “Você, o moleque!”', 'o moleque')
    assert not c.tem_palavra('Aí ele gritou', 'correu')


def test_camada_corpo_inteiro_entra_e_ganha_movimento():
    erros = []
    k = c.camada({'p': 'duda-andando', 'x': 0.3, 'acao': [['anda', 0.7, 'foi']]}, 0, 1, True,
                 'E ela foi embora', erros, 10)
    assert k['sombra'] and k['respira'] and k['balanca']
    assert k['entra']['de'] == 'esquerda'
    assert k['acoes'][0] == {'tipo': 'anda', 'ate': 0.7, 'quando': 'foi', 'duracao': 1.0}
    assert not erros


def test_kromo_fala_e_palavra_errada_vira_aviso():
    erros = []
    k = c.camada({'p': 'expressao-feliz', 'troca': [['nada', 'expressao-rindo']]}, 1, 2, False,
                 'Eu ri muito', erros, 7)
    assert k['fala'] and not k['sombra']
    assert k['acoes'][0]['tipo'] == 'pulinho'  # cenário igual: pulinho logo depois do corte
    assert erros and 'linha 7' in erros[0]


def test_linha_comprida_vira_dois_cortes_e_as_acoes_vao_junto():
    texto = 'Aí o Kauã chegou devagar, olhou o envelope e disse que aquilo era ouro puro'
    cena = {'linha': 1, 'fundo': 'x', 'quem': [{'p': 'kaua-feliz', 'x': 0.4,
                                                 'acao': [['pulo', 'chegou'], ['susto', 'ouro']]}]}
    d = c.dividir_sozinho(cena, texto, 9)
    k = c.posicao(texto, d['divide']['em'], 1)
    assert 2 <= k < len(c.palavras_da_linha(texto)) - 1
    assert d['quem'][0]['acao'] == [['pulo', 'chegou']]
    q2 = d['divide']['depois']['quem'][0]
    assert q2['acao'] == [['susto', 'ouro']] and q2['entra'] is False
    assert d['divide']['depois']['zoom'] > 1


def test_linha_curta_nao_divide():
    cena = {'linha': 1, 'fundo': 'x'}
    assert c.dividir_sozinho(cena, 'Eu ri muito', 9) is cena


def test_folhas_json_dos_shorts_decidem_corpo_inteiro_ou_busto(tmp_path):
    (tmp_path / 'folhas.json').write_text(
        '{"cao-poses-1.png": ["t-cao-correndo", "t-cao-dormindo"], "cao-expr-1.png": ["t-cao-feliz", "t-cao-triste"]}',
        encoding='utf-8')
    antes = set(c.CORPO_INTEIRO)
    try:
        c.corpo_inteiro_das_pastas([str(tmp_path)], {'corpo_inteiro': ['t-figurante'], 'busto': ['t-cao-dormindo']})
        assert 't-cao-correndo' in c.CORPO_INTEIRO and 't-figurante' in c.CORPO_INTEIRO
        assert 't-cao-feliz' not in c.CORPO_INTEIRO and 't-cao-dormindo' not in c.CORPO_INTEIRO
    finally:
        c.CORPO_INTEIRO.clear()
        c.CORPO_INTEIRO.update(antes)
