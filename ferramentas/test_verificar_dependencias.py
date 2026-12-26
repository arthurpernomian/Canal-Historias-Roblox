import os

import verificar_dependencias as vd


def test_importa_de_outra_pasta_e_nao_executa_programa_sem_guarda(tmp_path):
    pasta = tmp_path / 'ferr'
    pasta.mkdir()
    (pasta / 'bom.py').write_text('import json\n\nif __name__ == "__main__":\n    pass\n', encoding='utf-8')
    # depende da pasta de onde foi chamado: falha quando importado de outra cwd
    (pasta / 'preso.py').write_text("open('so-aqui.txt').read()\n\nif __name__ == '__main__':\n    pass\n",
                                    encoding='utf-8')
    (pasta / 'so-aqui.txt').write_text('x', encoding='utf-8')
    marca = tmp_path / 'rodou.txt'
    (pasta / 'sem_guarda.py').write_text(f"import json\nopen({str(marca)!r}, 'w').write('rodou')\n", encoding='utf-8')
    (pasta / 'quebrado.py').write_text('import modulo_que_nao_existe_xyz\n\nif __name__ == "__main__":\n    pass\n',
                                       encoding='utf-8')
    cwd = tmp_path / 'outra'
    cwd.mkdir()
    assert vd.conferir_programa('bom', str(cwd), str(pasta)) == (True, '')
    ok, obs = vd.conferir_programa('preso', str(cwd), str(pasta))
    assert not ok and 'so-aqui.txt' in obs
    ok, obs = vd.conferir_programa('sem_guarda', str(cwd), str(pasta))
    assert ok and 'sem guarda' in obs and not marca.exists()
    ok, obs = vd.conferir_programa('quebrado', str(cwd), str(pasta))
    assert not ok and 'modulo_que_nao_existe_xyz' in obs
    assert vd.conferir_programa('nao_existe', str(cwd), str(pasta))[0] is False


def test_falta_obrigatoria_sai_com_codigo_1_e_opcional_so_avisa(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(vd, 'PROGRAMAS', [])
    monkeypatch.setattr(vd, 'EXECUTAVEIS', [])
    monkeypatch.setattr(vd, 'MODULOS', [('json', True, 'x'), ('modulo_opcional_xyz', False, 'y')])
    assert vd.main([]) == 0
    monkeypatch.setattr(vd, 'MODULOS', [('modulo_obrigatorio_xyz', True, 'x')])
    assert vd.main(['--json', str(tmp_path / 'r.json')]) == 1
    assert 'modulo_obrigatorio_xyz' in capsys.readouterr().out
    assert (tmp_path / 'r.json').exists()


def test_a_lista_da_biblia_existe_toda():
    faltam = [p for p in vd.PROGRAMAS if not os.path.isfile(os.path.join(vd.PASTA, p + '.py'))]
    assert faltam == []
