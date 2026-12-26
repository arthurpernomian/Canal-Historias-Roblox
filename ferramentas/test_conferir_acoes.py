import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
import conferir_acoes as ca  # noqa: E402

FALA = [[0.0, 0.3, 'E'], [0.3, 0.8, 'puxei'], [0.8, 1.2, 'três'], [1.2, 1.6, 'vezes.'],
        [3.0, 3.4, 'Depois'], [3.4, 3.8, 'a'], [3.8, 4.3, 'vila'], [4.3, 4.9, 'inteira.']]


def test_le_os_dois_formatos(tmp_path):
    a = tmp_path / 'narr.json'
    a.write_text(json.dumps({'palavras': FALA}), encoding='utf-8')
    b = tmp_path / 'transc.json'
    b.write_text(json.dumps({'idioma': 'pt', 'segmentos': [{'ini': 0, 'fim': 1.6, 'texto': 'x', 'palavras': FALA[:4]},
                                                           {'ini': 3, 'fim': 4.9, 'texto': 'y', 'palavras': FALA[4:]}]}),
                 encoding='utf-8')
    assert ca.carregar_palavras(a) == ca.carregar_palavras(b)
    assert len(ca.carregar_palavras(b)) == 8


def test_nenhuma_acao_some_e_vizinhas_viram_um_momento():
    pal = [tuple(p) for p in FALA]
    idx = ca.marcar(pal)
    assert [pal[i][2] for i in idx] == ['puxei', 'três', 'vila', 'inteira.']
    momentos = ca.agrupar(pal, idx)
    assert len(momentos) == 2
    m = momentos[0]
    assert m['marcadas'] == ['puxei', 'três']
    assert m['ini'] == 0.0 and abs(m['fim'] - (1.2 + ca.DEPOIS_S)) < 1e-9
    t = ca.tempos_do_momento(m)
    assert len(t) == ca.FRAMES and t[0] == m['ini'] and abs(t[-1] - m['fim']) < 1e-6


def test_formato_desconhecido_para(tmp_path):
    c = tmp_path / 'x.json'
    c.write_text(json.dumps({'words': []}), encoding='utf-8')
    try:
        ca.carregar_palavras(c)
    except SystemExit as e:
        assert 'formato de fala desconhecido' in str(e)
    else:
        raise AssertionError('devia parar')


def test_ponta_a_ponta(tmp_path):
    video = tmp_path / 'v.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=108x192:rate=30:duration=6',
                    '-pix_fmt', 'yuv420p', str(video)], check=True)
    fala = tmp_path / 'f.json'
    fala.write_text(json.dumps({'segmentos': [{'palavras': FALA}]}), encoding='utf-8')
    saida = tmp_path / 'out'
    aqui = os.path.join(os.path.dirname(__file__), 'conferir_acoes.py')
    subprocess.run([sys.executable, '-I', aqui, str(video), str(fala), str(saida)], check=True)
    assert (saida / 'folha-00.jpg').exists() and (saida / 'conferencia.md').exists()
    assert (saida / 'conferencia.md').read_text(encoding='utf-8').count('\n| ') == 3   # cabeçalho, linha-guia não conta
