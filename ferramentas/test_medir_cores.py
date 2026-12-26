# Testes do medir_cores.py (revisão de 26/12/2026: R18, R34, R35). Vídeos e imagens sintéticos, sem baixar nada.
# Rode com: python3 -I -m pytest -q ferramentas/test_medir_cores.py
import csv
import json
import shutil
import subprocess
import sys

import numpy as np
import pytest

cv2 = pytest.importorskip('cv2')
import medir_cores as mc  # noqa: E402

precisa_video = pytest.mark.skipif(shutil.which('ffmpeg') is None, reason='precisa do ffmpeg')

BGR = {'vermelho': (0, 0, 255), 'azul': (255, 0, 0), 'verde': (0, 255, 0)}
MATIZ = {'vermelho': 0, 'azul': 240, 'verde': 120}


def _dist_matiz(a, b):
    return abs((a - b + 180) % 360 - 180)


def _video(caminho, sequencia, qps=30, w=320, h=180):
    """sequencia: [(cor, segundos)]"""
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}',
                          '-r', str(qps), '-i', '-', '-c:v', 'libx264', '-crf', '10', '-pix_fmt', 'yuv420p', caminho],
                         stdin=subprocess.PIPE)
    for cor, seg in sequencia:
        q = np.zeros((h, w, 3), np.uint8)
        q[:] = BGR[cor]
        for _ in range(int(round(seg * qps))):
            p.stdin.write(q.tobytes())
    p.stdin.close()
    assert p.wait() == 0


def _tabela(caminho, linhas, campos):
    with open(caminho, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)


@precisa_video
@pytest.mark.parametrize('formato', ['quadro_a_quadro', 'medir_movimento'])
def test_r18_cada_plano_volta_com_a_sua_cor(tmp_path, formato):
    # quatro planos alternados de 1 s (vermelho, azul, vermelho, azul) e um de 0,3 s (verde)
    seq = [('vermelho', 1), ('azul', 1), ('vermelho', 1), ('azul', 1), ('verde', 0.3)]
    video = str(tmp_path / 'v.mp4')
    _video(video, seq)
    ini, linhas = 0.0, []
    for k, (_, d) in enumerate(seq, 1):
        if formato == 'quadro_a_quadro':
            linhas.append({'plano': f'P{k}', 't_ini': ini, 'dur': d})
        else:
            linhas.append({'plano': f'P{k}', 'inicio': ini, 'fim': ini + d, 'duracao': d})
        ini += d
    planos_csv = str(tmp_path / 'planos.csv')
    _tabela(planos_csv, linhas, list(linhas[0]))
    r = mc.medir_planos(video, planos_csv, semente=7)
    assert [p['plano'] for p in r['planos']] == ['P1', 'P2', 'P3', 'P4', 'P5']
    assert r['planos_sem_quadro'] == [] and r['semente'] == 7 and r['recorte'] == list(mc.RECORTE_PADRAO)
    for p, (cor, _) in zip(r['planos'], seq):
        assert p['matiz_graus'] is not None and _dist_matiz(p['matiz_graus'], MATIZ[cor]) < 8, (p, cor)
        assert p['paleta'] and p['tempos'][0] == pytest.approx(p['ini'] + p['dur'] / 2, abs=1e-3)
    # o geral também é de todos os planos (antes: um sim, um não, e só os de 0,5 s ou mais)
    assert r['geral']['imagens'] == 5


@precisa_video
def test_r18_plano_sem_quadro_aparece_com_motivo(tmp_path):
    video = str(tmp_path / 'v.mp4')
    _video(video, [('vermelho', 1)])
    r = mc.medir_planos(video, [{'id': 'A', 'ini': 0.0, 'fim': 1.0, 'dur': 1.0},
                                {'id': 'B', 'ini': 5.0, 'fim': 6.0, 'dur': 1.0}])
    assert [p['plano'] for p in r['planos']] == ['A', 'B']
    assert r['planos_sem_quadro'] == ['B'] and r['planos'][1]['motivo']


@precisa_video
def test_r18_semente_da_a_mesma_paleta_e_cli_grava_tudo(tmp_path):
    video = str(tmp_path / 'v.mp4')
    _video(video, [('vermelho', 1), ('azul', 1)])
    planos_csv = str(tmp_path / 'planos.csv')
    _tabela(planos_csv, [{'t_ini': 0, 'dur': 1}, {'t_ini': 1, 'dur': 1}], ['t_ini', 'dur'])
    saida = str(tmp_path / 'cores.json')
    sys.argv = ['medir_cores.py', video, planos_csv, '--semente', '3', '--recorte', '0.1,0.1,0.9,0.7',
                '--saida', saida]
    mc.main()
    r = json.load(open(saida, encoding='utf-8'))
    meta = json.load(open(saida + '.meta.json', encoding='utf-8'))
    assert r['recorte'] == [0.1, 0.1, 0.9, 0.7] and r['semente'] == 3 and len(r['planos']) == 2
    assert meta['recorte'] == [0.1, 0.1, 0.9, 0.7] and meta['semente'] == 3 and meta['hash_entrada']
    assert 'sRGB' in meta['espaco_de_cor'] and 'IMAGEM' in r['escopo']
    assert mc.medir_planos(video, planos_csv, semente=3)['geral']['paleta'] == \
        mc.medir_planos(video, planos_csv, semente=3)['geral']['paleta']


def _hsv(h, s, v, tam=(40, 40)):
    img = np.zeros((*tam, 3), np.uint8)
    img[:] = (h, s, v)
    return cv2.cvtColor(img, cv2.COLOR_HSV2BGR)


def test_r35_vermelhos_vizinhos_continuam_vermelhos_e_cinza_sem_matiz():
    img = np.concatenate([_hsv(1, 255, 255), _hsv(179, 255, 255)], axis=1)
    m = mc.medidas_da_imagem(img)
    assert _dist_matiz(m['matiz_graus'], 0) < 3   # a mediana linear dava 180°
    cinza = np.full((40, 40, 3), 128, np.uint8)
    assert mc.medidas_da_imagem(cinza)['matiz_graus'] is None
    assert mc.medir([cinza])['matiz_graus'] is None


def test_r35_v_do_hsv_e_luma_sao_coisas_diferentes():
    azul = np.zeros((20, 20, 3), np.uint8)
    azul[:] = (255, 0, 0)
    m = mc.medidas_da_imagem(azul)
    assert m['v_hsv'] == pytest.approx(1.0) and m['luma'] == pytest.approx(0.114, abs=0.002)
    r = mc.medir([azul])
    assert r['brilho'] == r['v_hsv'] and r['luma'] != r['v_hsv']


def test_r34_trocar_so_o_fundo_nao_muda_a_pele_no_recorte(tmp_path):
    pele = (140, 170, 225)   # BGR
    medidas = {}
    for nome, fundo in (('vermelho', (0, 0, 255)), ('azul', (255, 0, 0))):
        pasta = tmp_path / nome
        pasta.mkdir()
        img = np.zeros((90, 160, 3), np.uint8)
        img[:] = fundo
        img[30:60, 60:100] = pele
        cv2.imwrite(str(pasta / 'q.png'), img)
        com = mc.medir(mc.imagens_da_pasta(str(pasta), recorte=(0.40, 0.36, 0.60, 0.64)))
        sem = mc.medir(mc.imagens_da_pasta(str(pasta)))
        medidas[nome] = (com, sem)
    (c1, s1), (c2, s2) = medidas['vermelho'], medidas['azul']
    assert c1['saturacao'] == pytest.approx(c2['saturacao'], abs=0.01)
    assert c1['matiz_graus'] == pytest.approx(c2['matiz_graus'], abs=2)
    assert c1['luma'] == pytest.approx(c2['luma'], abs=0.01)
    # sem recorte, a "cor" é da imagem e muda com o fundo: por isso não se chama "cor da pele"
    assert _dist_matiz(s1['matiz_graus'], s2['matiz_graus']) > 60
    assert 'IMAGEM' in s1['escopo']
