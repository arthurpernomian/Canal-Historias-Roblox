# Leitura comum dos scripts dos formatos (26/12/2026, bíblia padrão): tudo sai das mesmas definições de
# ferramentas/biblia_comum.py (eventos de corte, janelas [ini, fim), fala, ocupação, sílabas, razão segura).
import csv
import json
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'ferramentas'))
import biblia_comum as bc  # noqa: E402,F401

S = os.environ.get('PASTA', '.')  # pasta com lista.txt, grupos.json, medidas/ e saida/


def lista():
    """[(id, canal)] da lista.txt (id|canal|id_do_drive)."""
    out = []
    for l in open(os.path.join(S, 'lista.txt'), encoding='utf-8'):
        if l.strip():
            vid, canal, *_ = l.strip().split('|')
            out.append((vid, canal))
    return out


def medida(vid):
    """Tudo de um vídeo medido, ou levanta FileNotFoundError dizendo o que falta (R14)."""
    b = os.path.join(S, 'medidas', vid)
    faltam = [x for x in ('-pronto', '-quadros.csv', '-planos.csv', '-fala.json') if not os.path.exists(b + x)]
    if faltam:
        raise FileNotFoundError(f'{vid}: falta {", ".join(faltam)}')
    q = list(csv.DictReader(open(b + '-quadros.csv')))
    p = list(csv.DictReader(open(b + '-planos.csv')))
    meta = json.load(open(b + '-quadros.csv.meta.json')) if os.path.exists(b + '-quadros.csv.meta.json') else {}
    t_ult = float(q[-1]['t'])
    qps = (len(q) - 1) / t_ult if t_ult else 30
    dur = float(meta.get('duracao_s', t_ult + 1 / qps))
    ev_arq = b + '-planos-eventos.csv'
    eventos = bc.ler_eventos(ev_arq) if os.path.exists(ev_arq) else bc.eventos_de_corte(q)   # R01: lista única
    fj = json.load(open(b + '-fala.json', encoding='utf-8'))
    fala = bc.carregar_fala(fj)
    return {'id': vid, 'q': q, 'p': p, 'dur': dur, 'qps': qps, 'eventos': eventos, 'fala': fala,
            'idioma': fj.get('idioma', '?'), 'texto': ' '.join(s.get('texto', '') for s in fj.get('segmentos', []))}


def mediana_campo(linhas, campo, filtro=lambda l: True):
    import statistics as st
    v = [float(l[campo]) for l in linhas if filtro(l) and l.get(campo) not in ('', None)]
    return st.median(v) if v else None


def terminar(feitos, falhas):
    """R14: diz o que ficou de fora e sai com erro se faltar item."""
    if falhas:
        print(f'INCOMPLETO: {feitos} feitos, {len(falhas)} com problema:', *falhas, sep='\n  ', file=sys.stderr)
        sys.exit(1)
