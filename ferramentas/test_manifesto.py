import json
import os

import pytest

import manifesto as mf


def raiz_falsa(tmp_path, formato='terror-com-virada'):
    for rel in mf.arquivos_do_formato(formato):
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f'conteúdo de {rel}\n', encoding='utf-8')
    (tmp_path / 'roteiros' / 's18').mkdir(parents=True)
    (tmp_path / 'som').mkdir()
    (tmp_path / 'som' / 'mapa.json').write_text('{"eventos": []}', encoding='utf-8')
    return tmp_path


def test_troca_de_sessao_com_arquivo_alterado_e_localizada(tmp_path):
    raiz = raiz_falsa(tmp_path)
    saida, m = mf.criar('roteiros/s18', 'terror-com-virada', ativos=['som/mapa.json'], raiz=str(raiz))
    assert os.path.basename(saida) == 'manifesto.json'
    assert len(m['arquivos']) == 6 and all(len(a['sha256']) == 64 for a in m['arquivos'])
    assert mf.conferir('roteiros/s18', raiz=str(raiz))[0] == []
    # "outra sessão" muda a identidade sonora e apaga o mapa de som
    (raiz / 'cerebro' / 'identidade-sonora.md').write_text('mudou\n', encoding='utf-8')
    (raiz / 'som' / 'mapa.json').unlink()
    mud, _ = mf.conferir('roteiros/s18', raiz=str(raiz))
    assert {(x['caminho'], x['o_que']) for x in mud} == {('cerebro/identidade-sonora.md', 'alterado'),
                                                          ('som/mapa.json', 'sumiu')}


def test_conferir_sai_com_codigo_1_quando_muda(tmp_path, monkeypatch):
    raiz = raiz_falsa(tmp_path)
    monkeypatch.setattr(mf, 'RAIZ', str(raiz))
    monkeypatch.chdir(raiz)
    assert mf.main(['criar', 'roteiros/s18', '--formato', 'terror-com-virada']) == 0
    assert mf.main(['conferir', 'roteiros/s18']) == 0
    (raiz / '.claude/skills/terror-com-virada/SKILL.md').write_text('outra versão', encoding='utf-8')
    assert mf.main(['conferir', 'roteiros/s18']) == 1


def test_formato_tem_que_ser_um_dos_4(tmp_path):
    raiz = raiz_falsa(tmp_path)
    with pytest.raises(SystemExit):
        mf.criar('roteiros/s18', 'drama', raiz=str(raiz))
    with pytest.raises(SystemExit):   # formato válido, mas a bíblia dele não existe nesta raiz
        mf.criar('roteiros/s18', 'comedia-meme', raiz=str(raiz))


def test_r05_faixa_sem_documento_e_reivindicacao_ativa_nao_libera(tmp_path):
    raiz = raiz_falsa(tmp_path)
    _, m = mf.criar('roteiros/s18', 'terror-com-virada', raiz=str(raiz), duracao_s=150,
                    direitos=[{'musica': 'Faixa X', 'resultado_verificacao': 'reivindicacao_ativa'}])
    assert m['estado_direitos'] == 'bloqueado'
    assert any('mais de 1 min' in x for x in m['motivos_direitos'])
    assert any('sem comprovante' in x for x in m['motivos_direitos'])
    _, m = mf.criar('roteiros/s18', 'terror-com-virada', raiz=str(raiz),
                    direitos=[{'musica': 'Faixa Y'}])
    assert m['estado_direitos'] == 'pendente'
    _, m = mf.criar('roteiros/s18', 'terror-com-virada', raiz=str(raiz),
                    direitos=[{'musica': 'Faixa Z', 'origem': 'Pixabay', 'permissao': 'licença Pixabay',
                               'comprovante': 'docs/licencas/z.pdf', 'resultado_verificacao': 'sem_reivindicacao'}])
    assert m['estado_direitos'] == 'liberado'
    gravado = json.load(open(raiz / 'roteiros' / 's18' / 'manifesto.json', encoding='utf-8'))
    assert gravado['direitos'][0]['origem'] == 'Pixabay' and 'pendencias' in gravado and 'proximo_passo' in gravado
