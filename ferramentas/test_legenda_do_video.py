from legenda_do_video import deslocar, tempo


def test_deslocar_soma_o_comeco_da_parte():
    p = [{'palavra': 'zero', 'inicio': 0.5, 'fim': 0.9}]
    assert deslocar(p, 62.5) == [{'palavra': 'zero', 'inicio': 63.0, 'fim': 63.4}]


def test_tempo_dos_capitulos():
    assert tempo(0) == '00:00' and tempo(65.9) == '01:05' and tempo(3725) == '1:02:05'
