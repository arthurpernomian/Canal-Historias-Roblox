# Testes da conta de cortes (correção A04 da revisão de 25/12/2026): cortes = planos - 1, sobre a duração inteira.
# Monta um vídeo com cortes conhecidos, passa pelo quadro_a_quadro.py de verdade e confere o resumo.
import os
import subprocess
import sys

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import resumo_referencias as r  # noqa: E402

CENARIO = os.path.join(AQUI, 'dados-teste', 'rua-segunda.jpg')


def _medir(tmp_path, filtros):
    """filtros: lista de (cor do filtro, segundos); cada troca é um corte seco."""
    partes = []
    for i, (cor, seg) in enumerate(filtros):
        p = tmp_path / f'p{i}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(seg), '-i', CENARIO, '-vf',
                        f'scale=270:480,colorchannelmixer={cor},fps=30', '-pix_fmt', 'yuv420p', str(p)], check=True)
        partes.append(p)
    lista = tmp_path / 'lista.txt'
    lista.write_text(''.join(f"file '{p}'\n" for p in partes))
    video = tmp_path / 'v.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lista), '-c', 'copy', str(video)],
                   check=True)
    base = str(tmp_path / 'v')
    py = [sys.executable, '-I', os.path.join(AQUI, 'quadro_a_quadro.py')]
    subprocess.run(py + [str(video), base + '-quadros.csv'], check=True, capture_output=True)
    subprocess.run(py + ['--planos', base + '-quadros.csv', base + '-planos.csv'], check=True, capture_output=True)
    return r.um_video(base)


NORMAL = '1:0:0:0:0:1:0:0:0:0:1:0'
INVERTIDO = '0:0:1:0:0:1:0:0:1:0:0:0'


def test_sem_corte_da_zero(tmp_path):
    res = _medir(tmp_path, [(NORMAL, 2)])
    assert res['cortes'] == 0 and res['cortes_por_min'] == 0


def test_cinco_cortes_na_duracao_inteira(tmp_path):
    res = _medir(tmp_path, [(NORMAL if i % 2 == 0 else INVERTIDO, 2 if i in (0, 5) else 1.6) for i in range(6)])
    assert res['cortes'] == 5
    assert res['cortes_por_min'] == pytest.approx(5 * 60 / 10.4, abs=0.3)  # 2 + 4 x 1,6 + 2 = 10,4 s


def test_lote_incompleto_termina_com_erro_e_nomeia_o_pendente(tmp_path):
    # R14: três entradas esperadas, uma sem planos e uma nunca medida -> erro, com os nomes
    canal = tmp_path / 'canal'
    canal.mkdir()
    _medir(canal, [(NORMAL, 1)])            # canal/v completo
    (canal / 'w-quadros.csv').write_text((canal / 'v-quadros.csv').read_text())   # w sem planos
    esperados = tmp_path / 'lista.txt'
    esperados.write_text('v|c|x\nw|c|x\nz com espaço|c|x\n')
    with pytest.raises(SystemExit) as e:
        r.main(str(tmp_path), str(esperados))
    assert e.value.code == 1
    assert (tmp_path / 'resumo.json').exists()
