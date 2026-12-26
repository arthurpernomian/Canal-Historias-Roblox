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


# ---------------------------------------------------------------- revisão de 26/12/2026 (R15, R16, R37)
# Vídeos sintéticos feitos aqui mesmo (ffmpeg lavfi ou numpy), sem baixar nada.

precisa_video = pytest.mark.skipif(shutil.which('ffmpeg') is None, reason='precisa do ffmpeg')


def _gravar(caminho, quadros, qps, w, h):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}',
                          '-r', str(qps), '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '16',
                          '-pix_fmt', 'yuv420p', caminho], stdin=subprocess.PIPE)
    for q in quadros:
        p.stdin.write(q.tobytes())
    p.stdin.close()
    assert p.wait() == 0


def _textura(w, h):
    cv2 = pytest.importorskip('cv2')
    img = cv2.imread(CENARIO)
    return cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)


def _camera(grande, w, h, giro=0.0, zoom=1.0):
    """Recorte w x h do centro da imagem grande, girada e com zoom em volta do centro."""
    import cv2
    H, W = grande.shape[:2]
    M = cv2.getRotationMatrix2D((W / 2, H / 2), giro, zoom)
    q = cv2.warpAffine(grande, M, (W, H), flags=cv2.INTER_LINEAR)
    y0, x0 = (H - h) // 2, (W - w) // 2
    return np.ascontiguousarray(q[y0:y0 + h, x0:x0 + w])


import numpy as np  # noqa: E402


@precisa_video
def test_r15_relogio_pelo_tempo_de_apresentacao(tmp_path):
    # R15: vídeo de taxa variável com 40 quadros (20 a cada 0,05 s, 20 a cada 0,0475 s); o último em 1,9 s
    pytest.importorskip('cv2')
    from medir_movimento import medir
    video = str(tmp_path / 'vfr.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc2=size=480x270:rate=20',
                    '-frames:v', '40', '-vf', "settb=1/1000,setpts='if(lt(N\\,20)\\,N*0.05\\,0.95+(N-19)*0.0475)/TB'",
                    '-fps_mode', 'passthrough', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    '-video_track_timescale', '1000', video], check=True)
    info = {}
    fps, linhas = medir(video, info=info)
    ts = [l['t'] for l in linhas]
    assert len(ts) == 40 and info['quadros'] == 40
    assert ts[-1] == pytest.approx(1.9, abs=1e-3)
    passos = np.diff(ts)
    assert passos[:19] == pytest.approx([0.05] * 19, abs=2e-3)
    assert float(np.mean(passos[19:])) == pytest.approx(0.0475, abs=1e-3)
    assert all(b > a for a, b in zip(ts, ts[1:]))
    assert linhas[0]['dq'] == pytest.approx(0.05, abs=1e-3) and linhas[-1]['dq'] > 0
    assert not info['truncado']


@precisa_video
def test_r15_um_quadro_so_nao_divide_por_zero(tmp_path):
    pytest.importorskip('cv2')
    import medir_movimento as mm
    video = str(tmp_path / 'um.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc2=size=480x270:rate=30',
                    '-frames:v', '1', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', video], check=True)
    fps, linhas = mm.medir(video)
    assert len(linhas) == 1 and fps > 0
    planos = mm.resumir_planos(fps, linhas)
    assert planos[0]['camera'] == 'sem_medida' and planos[0]['duracao'] > 0
    mm.escrever(str(tmp_path / 'saida'), fps, linhas, planos)
    mm.receita(fps, linhas)
    sys.argv = ['medir_movimento.py', '--resumir', str(tmp_path / 'saida')]
    mm.main()


@precisa_video
def test_r15_erro_do_decodificador_e_video_truncado(tmp_path):
    pytest.importorskip('cv2')
    from medir_movimento import medir
    for nome, extra in (('normal', []), ('rapido', ['-movflags', '+faststart'])):
        inteiro = str(tmp_path / f'{nome}.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc2=size=480x270:rate=30',
                        '-t', '3', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', *extra, inteiro], check=True)
        dados = open(inteiro, 'rb').read()
        cortado = str(tmp_path / f'{nome}-cortado.mp4')
        open(cortado, 'wb').write(dados[:len(dados) // 2])
        info = {}
        try:
            _, linhas = medir(cortado, info=info)
        except SystemExit as e:
            assert 'decodificador' in str(e) or 'nenhum quadro' in str(e)
        else:   # leu uma parte: tem de avisar que está truncado
            assert info['truncado'] and len(linhas) < 90
    with pytest.raises(SystemExit):
        medir(str(tmp_path / 'nao-existe.mp4'))


@precisa_video
def test_r16_tres_estados_da_camera(tmp_path):
    # R16: câmera fixa com ator móvel, câmera girando 30° e parede lisa dão três estados distintos
    pytest.importorskip('cv2')
    import medir_movimento as mm
    w, h, qps = 480, 270, 30
    fundo = _textura(w, h)
    ator = []
    for i in range(60):
        q = fundo.copy()
        x = 60 + 5 * i
        q[100:170, x:x + 50] = (0, 0, 220)
        ator.append(q)
    grande = _textura(900, 900)
    giro = [_camera(grande, w, h, giro=30 * i / 59) for i in range(60)]
    parede = [np.full((h, w, 3), 128, np.uint8) for _ in range(60)]
    estados = {}
    for nome, qs in (('ator', ator), ('giro', giro), ('parede', parede)):
        video = str(tmp_path / f'{nome}.mp4')
        _gravar(video, qs, qps, w, h)
        fps, linhas = mm.medir(video)
        planos = mm.resumir_planos(fps, linhas)
        assert len(planos) == 1, nome
        estados[nome] = planos[0]
    a, g, p = estados['ator'], estados['giro'], estados['parede']
    assert a['camera'] == 'parada' and a['resto_medio'] > 0.002 and a['cobertura_camera'] > 0.9
    assert 'giro' in g['camera'] and g['giro_percorrido'] == pytest.approx(30, rel=0.15)
    assert p['camera'] == 'sem_rastreio' and p['zoom_total'] == '' and p['resto_medio'] == ''
    assert len({a['camera'], g['camera'], p['camera']}) == 3
    # sem rastreio é faltante: a parede não entra nas classes dos personagens
    _, lp = mm.medir(str(tmp_path / 'parede.mp4'))
    assert all(l['camera_estado'] in ('inicio', 'sem_textura') and l['sujeito'] == '' for l in lp)
    r = mm.receita(30, lp)
    assert r['planos_sem_rastreio'] == 1 and sum(r['classes'].values()) == 0


def test_r16_giro_de_30_graus_nao_e_parada():
    linhas = [linha(0, 1)] + [dict(linha(i / 30, 1), giro=30 / 59) for i in range(1, 60)]
    p, = resumir_planos(30, linhas)
    assert p['camera'] == 'giro' and p['giro_total'] == pytest.approx(30, abs=0.01)


def test_r37_ida_e_volta_registra_percurso():
    linhas = [linha(0, 1)] + [linha(i / 30, 1, dx=0.002 if i <= 30 else -0.002) for i in range(1, 61)]
    # 30 passos para a direita e 30 para a esquerda
    p, = resumir_planos(30, linhas)
    assert p['pan_liquido'] == pytest.approx(0, abs=1e-6)
    assert p['pan_percorrido'] == pytest.approx(0.12, abs=1e-6)
    assert p['camera'] == 'pan' and p['oscilacao_pan'] == pytest.approx(1.0)


def _linhas_soco(qps, dur=1.0):
    """Zoom de 6% em ease out nos primeiros 0,3 s e depois parado, amostrado a qps (as linhas do medir)."""
    def z(t):
        u = min(t / 0.3, 1.0)
        return 1 + 0.06 * (1 - (1 - u) ** 3)
    n = int(round(dur * qps))
    out = [linha(0, 1)]
    for i in range(1, n):
        out.append(linha(i / qps, 1, zoom=z(i / qps) / z((i - 1) / qps)))
    return out


def test_r37_mesmo_impulso_em_24_30_e_60_qps_nas_contas():
    imp, soco = {}, {}
    for qps in (24, 30, 60):
        linhas = _linhas_soco(qps)
        p, = resumir_planos(qps, linhas)
        imp[qps] = p['impulso_s']
        soco[qps] = receita(qps, linhas)['soco']
    assert max(imp.values()) - min(imp.values()) < 0.01
    assert imp[60] == pytest.approx(0.161, abs=0.01)
    assert max(soco.values()) - min(soco.values()) < 0.002


@precisa_video
def test_r37_mesmo_impulso_em_24_30_e_60_qps_no_video(tmp_path):
    pytest.importorskip('cv2')
    import medir_movimento as mm
    w, h = 480, 270
    grande = _textura(int(w * 1.3), int(h * 1.3))

    def z(t):
        u = min(t / 0.3, 1.0)
        return 1 + 0.06 * (1 - (1 - u) ** 3)
    imp = {}
    for qps in (24, 30, 60):
        video = str(tmp_path / f'soco{qps}.mp4')
        _gravar(video, [_camera(grande, w, h, zoom=z(i / qps)) for i in range(qps)], qps, w, h)
        fps, linhas = mm.medir(video)
        p, = mm.resumir_planos(fps, linhas)
        assert 'zoom' in p['camera']
        imp[qps] = p['impulso_s']
    assert max(imp.values()) - min(imp.values()) < 0.03, imp
    assert imp[30] == pytest.approx(0.161, abs=0.03)
