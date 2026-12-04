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
