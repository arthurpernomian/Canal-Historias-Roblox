from juntar_video import juntar_medidas


def test_soma_cortes_e_pesa_pela_duracao():
    a = dict(duracao_s=60, cortes=30, plano_mais_curto_s=1, plano_mais_longo_s=3,
             plano_mediano_s=2, palavras_por_minuto=160, musica_abaixo_da_voz_db=15)
    b = dict(duracao_s=120, cortes=48, plano_mais_curto_s=0.8, plano_mais_longo_s=5,
             plano_mediano_s=2.3, palavras_por_minuto=190, musica_abaixo_da_voz_db=18)
    t = juntar_medidas([a, b])
    assert t['cortes'] == 78 and t['cortes_por_minuto'] == 26.0
    assert t['plano_mais_curto_s'] == 0.8 and t['plano_mais_longo_s'] == 5
    assert t['palavras_por_minuto'] == 180 and t['musica_abaixo_da_voz_db'] == 17
