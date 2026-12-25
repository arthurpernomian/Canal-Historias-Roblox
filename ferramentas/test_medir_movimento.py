# Testes do medir_movimento.py: as contas (sem vídeo) e a calibração (um vídeo com a câmera
# de tamanho conhecido; precisa do ffmpeg e do OpenCV).
# Rode com: python3 -I -m pytest -q ferramentas/test_medir_movimento.py
import csv
import gzip
import math
import os
import shutil
import subprocess
import sys

import pytest

from medir_movimento import curva_mais_parecida, receita, resumir_planos
from movimento import CURVAS, bezier


def test_reconhece_a_curva_pelo_caminho():
    caminho = [bezier(CURVAS['ease out'], i / 20) for i in range(21)]
    nome, erro = curva_mais_parecida(caminho)
    assert nome == 'ease out' and erro < 1e-6


def linha(t, plano, zoom=1.0, dx=0.0, resto=0.0, corte=0):
    return {'t': t, 'plano': plano, 'corte': corte, 'zoom': zoom, 'dx': dx, 'dy': 0.0, 'giro': 0.0,
            'confianca': 100, 'resto': resto, 'cx0': '', 'cy0': '', 'cx1': '', 'cy1': ''}


def test_resume_os_planos():
    linhas = [linha(i / 30, 1, zoom=1.001) for i in range(60)]
    linhas += [linha(2 + i / 30, 2, resto=0.01, corte=int(i == 0)) for i in range(30)]
    p1, p2 = resumir_planos(30, linhas)
    assert p1['camera'] == 'zoom' and p1['zoom_total'] == pytest.approx(1.001 ** 59, abs=1e-4)
    assert p1['curva'] == 'linear' and p1['duracao'] == 2.0
    assert p2['camera'] == 'parada' and p2['resto_medio'] == pytest.approx(0.01)
    assert p2['quadros_parados'] == 0


def test_receita_soco_deriva_e_personagens():
    # plano 1 (2 s): soco de 2% nos 6 primeiros quadros e depois deriva de 0,3% por segundo
    soco = 1.02 ** (1 / 6)
    deriva = 1.003 ** (1 / 30)
    linhas = [linha(0, 1)] + [linha(i / 30, 1, zoom=soco if i <= 6 else deriva) for i in range(1, 60)]
    # plano 2 (1 s): parado, com uma troca seca de expressão (2 quadros mudando)
    linhas += [linha(2 + i / 30, 2, resto=0.02 if i in (10, 11) else 0.0, corte=int(i == 0)) for i in range(30)]
    # plano 3 (1 s): personagem se mexendo o plano todo
    linhas += [linha(3 + i / 30, 3, resto=0.01, corte=int(i == 0)) for i in range(30)]
    r = receita(30, linhas)
    assert r['planos_limpos'] == 3
    assert r['soco'] == pytest.approx(0.0, abs=1e-9)  # mediana de 3 planos: só o 1º tem soco
    assert r['planos_com_soco'] == pytest.approx(1 / 3)
    assert r['classes'] == {'parado': 1, 'troca': 1, 'mexendo': 1, 'pequenos': 0}
    r1 = receita(30, linhas[:60])
    assert r1['soco'] == pytest.approx(0.02, abs=1e-6)
    assert r1['deriva_zoom'] == pytest.approx(math.log(1.003), rel=1e-3)


def test_resumir_uma_pasta_do_repositorio_nao_deixa_o_quadros_csv(tmp_path):
    # no repositório, os quadros ficam só em quadros.csv.gz; refazer o resumo não pode deixar
    # uma cópia sem compressão (de uns 3 MB) ao lado
    import medir_movimento as mm
    linhas = [linha(i / 30, 1, zoom=1.001) for i in range(60)]
    with gzip.open(tmp_path / 'quadros.csv.gz', 'wt', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    sys.argv = ['medir_movimento.py', '--resumir', str(tmp_path)]
    mm.main()
    assert (tmp_path / 'resumo.txt').exists() and (tmp_path / 'planos.csv').exists()
    assert not (tmp_path / 'quadros.csv').exists()


# Calibração: um vídeo com câmera de tamanho conhecido, codificado como o montar_teste.py.
# A deriva lenta (0,6% de zoom e 1% de pan por segundo) anda menos de 1 pixel por quadro na
# medição; a ferramenta precisa achar o valor certo, senão a receita sai errada.
CENARIO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados-teste', 'rua-segunda.jpg')  # imagem com textura, guardada só para o teste (o 2D saiu em 25/12/2026)


def video_de_calibracao(caminho, segmentos, w=960, h=540, qps=30):
    """segmentos: (duração, zoom inicial, deriva do zoom por s, deriva do pan por s, legenda)."""
    from PIL import Image, ImageDraw
    from montagem import janela_do_zoom
    tela = (int(w * 1.2), int(h * 1.2))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{w}x{h}', '-r', str(qps), '-i', '-', '-c:v', 'libx264',
                          '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', caminho],
                         stdin=subprocess.PIPE)
    for k, (dur, z0, dz, dp, legenda) in enumerate(segmentos):
        base = Image.open(CENARIO).convert('RGB').resize(tela, Image.BICUBIC)
        if k % 2:
            base = base.transpose(Image.FLIP_LEFT_RIGHT)  # para o corte ser visto
        n = int(dur * qps)
        for i in range(n):
            u = i / n
            img = base.resize((w, h), Image.BICUBIC,
                              box=janela_do_zoom(tela[0], tela[1], z0 * (1 + dz * dur * u), 0.5 + dp * dur * u, 0.5))
            if legenda:  # texto parado na faixa da legenda, como nos vídeos
                d = ImageDraw.Draw(img)
                d.rectangle((w * 0.3, h * 0.82, w * 0.7, h * 0.92), fill='black')
                d.text((w * 0.32, h * 0.84), 'ZERO VIRA ZUMBI ' * 2, fill='white')
            p.stdin.write(img.tobytes())
    p.stdin.close()
    assert p.wait() == 0


@pytest.mark.skipif(shutil.which('ffmpeg') is None, reason='precisa do ffmpeg')
def test_mede_a_deriva_lenta_da_camera(tmp_path):
    pytest.importorskip('cv2')
    from medir_movimento import medir
    video = str(tmp_path / 'calibracao.mp4')
    segs = [(2.0, 1.06, 0.006, 0.0, False),   # só zoom, 0,6% por s
            (2.0, 1.10, 0.0, 0.01, False),    # só pan, 1% da imagem por s
            (2.0, 1.06, 0.006, 0.0, True)]    # só zoom, com a legenda parada por cima
    video_de_calibracao(video, segs)
    fps, linhas = medir(video)
    planos = resumir_planos(fps, linhas)
    assert len(planos) == 3
    u_fim = 59 / 60  # o último quadro do plano
    zoom_certo = 1 + 0.006 * 2 * u_fim
    pan_certo = 0.01 * 2 * u_fim * 1.10  # da imagem para a tela: vezes o zoom
    # o quanto a câmera andou, com erro de no máximo 5% (zoom) e 8% (pan)
    assert planos[0]['zoom_total'] - 1 == pytest.approx(zoom_certo - 1, rel=0.05)
    assert planos[0]['pan_total'] < 0.1 * pan_certo  # zoom puro no centro não é pan
    assert planos[1]['pan_total'] == pytest.approx(pan_certo, rel=0.08)
    assert planos[1]['zoom_total'] == pytest.approx(1.0, abs=0.001)
    assert planos[2]['zoom_total'] - 1 == pytest.approx(zoom_certo - 1, rel=0.05)
    # e a receita acha a deriva certa (por segundo, depois dos 0,2 s do soco)
    r = receita(fps, linhas)
    assert r['deriva_zoom'] == pytest.approx(math.log(1 + 0.006 * 2) / 2, rel=0.1)
