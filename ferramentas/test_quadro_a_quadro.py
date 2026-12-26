import csv
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
QAQ = os.path.join(AQUI, 'quadro_a_quadro.py')


def rodar(*args):
    subprocess.run([sys.executable, '-I', QAQ, *map(str, args)], check=True, capture_output=True)


def test_cortes_viram_lista_unica_e_sem_rastreio_fica_vazio(tmp_path):
    v = tmp_path / 'v.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=160x284:rate=30:duration=2',
                    '-f', 'lavfi', '-i', 'color=red:size=160x284:rate=30:duration=1',
                    '-f', 'lavfi', '-i', 'testsrc2=size=160x284:rate=30:duration=1',
                    '-filter_complex', '[0][1][2]concat=n=3:v=1', '-pix_fmt', 'yuv420p', str(v)], check=True)
    rodar(v, tmp_path / 'q.csv')
    rodar('--planos', tmp_path / 'q.csv', tmp_path / 'p.csv')
    ev = list(csv.DictReader(open(tmp_path / 'p-eventos.csv')))
    assert [round(float(e['t']), 3) for e in ev] == [2.0, 3.0]
    planos = list(csv.DictReader(open(tmp_path / 'p.csv')))
    assert len(planos) == 3 and planos[1]['zoom_por_s'] == ''          # parede lisa: sem rastreio, não zero
    meta = json.load(open(str(tmp_path / 'q.csv') + '.meta.json'))
    assert meta['quadros'] == 120 and abs(meta['duracao_s'] - 4.0) < 1e-3 and len(meta['sha256_video']) == 64
    q = list(csv.DictReader(open(tmp_path / 'q.csv')))
    assert 'branco_faixa' in q[0] and 'legenda' not in q[0]
    assert q[45]['matiz'] != '' and abs(float(q[45]['matiz']) % 360) < 5 or float(q[70]['matiz']) < 5 \
        or float(q[70]['matiz']) > 355                                   # o plano vermelho fica perto de 0°/360°


def test_taxa_variavel_usa_o_tempo_de_cada_quadro(tmp_path):
    # R15: 40 quadros com intervalos diferentes; o último em 1,9 s
    v = tmp_path / 'vfr.mkv'
    expr = "if(lt(N,20),N*0.05,1.0+(N-20)*(0.9/19))/TB"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=160x284:rate=40:duration=1',
                    '-vf', f"settb=1/1000,setpts='round({expr})'", '-fps_mode', 'passthrough', '-c:v', 'ffv1', str(v)], check=True)
    rodar(v, tmp_path / 'q.csv')
    q = list(csv.DictReader(open(tmp_path / 'q.csv')))
    assert len(q) == 40
    assert abs(float(q[-1]['t']) - 1.9) < 0.01 and abs(float(q[19]['t']) - 0.95) < 0.01


def test_arquivo_ruim_para(tmp_path):
    ruim = tmp_path / 'ruim.mp4'
    ruim.write_bytes(b'nao sou video')
    r = subprocess.run([sys.executable, '-I', QAQ, str(ruim), str(tmp_path / 'q.csv')], capture_output=True, text=True)
    assert r.returncode != 0
