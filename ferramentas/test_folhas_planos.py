# Testes do folhas_planos.py (revisão de 26/12/2026: R18 e R27). Vídeos sintéticos, sem baixar nada.
# Rode com: python3 -I -m pytest -q ferramentas/test_folhas_planos.py
import csv
import json
import shutil
import subprocess
import sys

import numpy as np
import pytest

cv2 = pytest.importorskip('cv2')
pytestmark = pytest.mark.skipif(shutil.which('ffmpeg') is None, reason='precisa do ffmpeg')
import folhas_planos as fp  # noqa: E402


def _video(caminho, quadros, qps, w, h):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}',
                          '-r', str(qps), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', caminho],
                         stdin=subprocess.PIPE)
    for q in quadros:
        p.stdin.write(q.tobytes())
    p.stdin.close()
    assert p.wait() == 0


@pytest.mark.parametrize('w,h', [(1080, 1440), (1080, 1920), (1920, 1080)])
def test_r27_circulo_continua_circulo(tmp_path, w, h):
    q = np.zeros((h, w, 3), np.uint8)
    cv2.circle(q, (w // 2, h // 2), min(w, h) // 3, (255, 255, 255), -1)
    video = str(tmp_path / 'c.mp4')
    _video(video, [q] * 5, 5, w, h)
    feitas = fp.extrair_celulas(video, [{'id': '1', 'ini': 0.0, 'fim': 1.0, 'dur': 1.0}], str(tmp_path / 's'))
    img = cv2.imread(feitas[0][0])
    assert img.shape[:2] == (fp.CEL_A, fp.CEL_L)
    ys, xs = np.nonzero((img > 200).all(axis=2))
    larg, alt = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    assert larg / alt == pytest.approx(1.0, abs=0.06), (larg, alt)


def test_r27_evento_de_dois_quadros_fora_do_meio_aparece_no_trecho(tmp_path):
    w, h, qps = 320, 240, 30
    quadros = []
    for i in range(60):
        q = np.zeros((h, w, 3), np.uint8)
        if i in (10, 11):
            q[:] = 255
        quadros.append(q)
    video = str(tmp_path / 'e.mp4')
    _video(video, quadros, qps, w, h)
    # a folha (meio do plano de 0 a 2 s) não vê o evento: é só triagem
    meio = fp.extrair_celulas(video, [{'id': '1', 'ini': 0.0, 'fim': 2.0, 'dur': 2.0}], str(tmp_path / 'f'),
                              rotular=False)
    assert cv2.imread(meio[0][0]).mean() < 20
    # a sequência completa do trecho acha os dois quadros, com o tempo de cada um
    qs = fp.extrair_trecho(video, 0.0, 1.0, str(tmp_path / 't'))
    assert len(qs) == 30
    claros = [t for c, t in qs if cv2.imread(c).mean() > 200]
    assert claros == pytest.approx([10 / 30, 11 / 30], abs=2e-3)


def test_r27_varias_amostras_por_plano(tmp_path):
    w, h = 320, 240
    video = str(tmp_path / 'v.mp4')
    _video(video, [np.full((h, w, 3), 40 * (i // 10), np.uint8) for i in range(60)], 30, w, h)
    feitas = fp.extrair_celulas(video, [{'id': 'A', 'ini': 0.0, 'fim': 2.0, 'dur': 2.0}], str(tmp_path / 's'),
                                amostras=4)
    assert [round(t, 3) for _, _, t in feitas] == [0.25, 0.75, 1.25, 1.75]


def test_r18_linha_de_comando_com_as_duas_tabelas_e_fala(tmp_path):
    w, h = 320, 240
    video = str(tmp_path / 'v.mp4')
    _video(video, [np.full((h, w, 3), 60 if i < 30 else 180, np.uint8) for i in range(60)], 30, w, h)
    fala = tmp_path / 'fala.json'
    fala.write_text(json.dumps({'palavras': [[0.1, 0.4, 'olha'], [1.2, 1.5, 'ali']]}), encoding='utf-8')
    for nome, campos, linhas in (
            ('qaq', ['t_ini', 'dur'], [{'t_ini': 0, 'dur': 1}, {'t_ini': 1, 'dur': 1}]),
            ('mov', ['plano', 'inicio', 'fim', 'duracao'],
             [{'plano': 1, 'inicio': 0, 'fim': 1, 'duracao': 1}, {'plano': 2, 'inicio': 1, 'fim': 2, 'duracao': 1}])):
        planos = tmp_path / f'{nome}.csv'
        with open(planos, 'w', newline='', encoding='utf-8') as f:
            wr = csv.DictWriter(f, fieldnames=campos)
            wr.writeheader()
            wr.writerows(linhas)
        out = tmp_path / f'saida-{nome}'
        sys.argv = ['folhas_planos.py', video, str(planos), str(fala), str(out), '--amostras', '2']
        fp.main()
        assert (out / 'folha-00.jpg').exists()
        indice = list(csv.DictReader(open(out / 'indice.csv', encoding='utf-8')))
        assert len(indice) == 4
        assert indice[0]['palavras_do_plano'] == 'olha' and indice[2]['palavras_do_plano'] == 'ali'
        assert (out / 'indice.csv.meta.json').exists()
    sys.argv = ['folhas_planos.py', video, '-', '-', str(tmp_path / 'tr'), '--trecho', '0.5', '0.6']
    fp.main()
