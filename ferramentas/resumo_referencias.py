"""Junta as medições quadro a quadro e de áudio de cada referência numa tabela (Markdown e JSON).

Uso: python resumo_referencias.py analises/07-quadro-a-quadro
Lê <canal>/<id>-quadros.csv (ou .csv.gz), <id>-planos.csv e <id>-audio/resumo.json; escreve RESUMO.md e resumo.json na pasta.

Ajustes da bíblia padrão (26/12/2026):
- R01: os cortes saem da lista única <id>-planos-eventos.csv (estado retido), quando existe; a duração sai do .meta.json.
- R14: lista cada vídeo incompleto (falta planos, quadros vazios) e termina com erro se faltar algum; com
  --esperados LISTA.txt (um id por linha) confere também os que nem começaram.
- R13: medida de áudio ausente vira "ausente", não quebra a tabela.
- R17: a coluna de branco na faixa se chama branco_faixa (aceita a antiga "legenda").
- R35: matiz pela média circular pesada pela saturação.
"""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biblia_comum as bc  # noqa: E402


def um_video(base):
    q = pd.read_csv(base + '-quadros.csv' if os.path.exists(base + '-quadros.csv') else base + '-quadros.csv.gz')
    p = pd.read_csv(base + '-planos.csv')
    if len(q) < 2:
        raise ValueError('menos de 2 quadros')
    qps = (len(q) - 1) / float(q.t.iloc[-1])
    dur = float(q.t.iloc[-1]) + 1 / qps   # duração inteira: o último quadro também dura 1/qps (correção A04, 26/12/2026)
    meta = base + '-quadros.csv.meta.json'
    if os.path.exists(meta):
        dur = float(json.load(open(meta, encoding='utf-8')).get('duracao_s', dur))
    n_cortes = len(p) - 1
    if os.path.exists(base + '-planos-eventos.csv'):
        n_cortes = bc.contar(bc.ler_eventos(base + '-planos-eventos.csv'), 'retido')   # R01
    branco = q['branco_faixa'] if 'branco_faixa' in q else q.get('legenda')
    # câmera: só quadros dentro do plano, com rastreio confiável (pontos >= 40 e sem corte)
    ok = q[(q.corte == 0) & (q.pontos >= 40)]
    pl = p[p.dur >= 0.5]
    zoom_s = (ok.zoom - 1).abs() * qps * 100            # % por segundo
    pan_s = np.hypot(ok.dx, ok.dy) * qps * 100            # % da largura por segundo
    r = {
        'duracao_s': round(dur, 1), 'qps': round(qps, 2), 'quadros': len(q),
        'planos': len(p), 'cortes': n_cortes, 'cortes_por_min': round(bc.taxa_por_minuto(n_cortes, dur), 1),  # R01, R46
        'plano_mediano_s': round(float(p.dur.median()), 2),
        'plano_p10_p90_s': [round(float(p.dur.quantile(.1)), 2), round(float(p.dur.quantile(.9)), 2)],
        'planos_com_soco_pct': round(float((p.soco_ini.abs().between(1, 15)).mean() * 100), 1),
        'soco_mediano_pct': round(float(p.soco_ini[p.soco_ini.abs().between(1, 15)].abs().median()), 2)
        if (p.soco_ini.abs().between(1, 15)).any() else None,
        # líquido por plano (o ruído de rastreio quadro a quadro se cancela); planos de 0,5 s ou mais
        'zoom_liquido_mediano_pct_s': round(float(pl.zoom_por_s.abs().median()), 2),
        'planos_aproximando_pct': round(float((pl.zoom_por_s > 1).mean() * 100), 1),
        'planos_afastando_pct': round(float((pl.zoom_por_s < -1).mean() * 100), 1),
        'pan_liquido_mediano_pct_s': round(float(np.hypot(pl.pan_x_por_s, pl.pan_y_por_s).median()), 2),
        'planos_parados_pct': round(float(((pl.zoom_por_s.abs() < 1) & (np.hypot(pl.pan_x_por_s, pl.pan_y_por_s) < 1)).mean() * 100), 1),
        'tremor_residuo_mediano': round(float(ok.residuo.median()), 3),
        'movimento_em_cena_mediano': round(float(q.mexe.median()), 3),
        'luma_mediana': round(float(q.luma.median()), 3),
        'luma_cima_meio_baixo': [round(float(q[c].median()), 3) for c in ('luma_cima', 'luma_meio', 'luma_baixo')],
        'saturacao_mediana': round(float(q.sat.median()), 3),
        'matiz_circular_graus': (lambda m: None if m is None else round(m, 1))(bc.matiz_circular(
            [float(x) for x in q.matiz.dropna()], [float(x) for x in q.sat[q.matiz.notna()]])),   # R35
        'rgb_medio': [round(float(q[c].median()), 3) for c in ('r', 'g', 'b')],
        'pct_quadros_escuros': round(float((q.luma < 0.2).mean() * 100), 1),
        'pixels_escuros_mediano': round(float(q.escuro.median()), 3),
        'pixels_estourados_mediano': round(float(q.estourado.median()), 4),
        'vinheta_mediana': round(float(q.vinheta.median()), 3),
        'nitidez_mediana': round(float(q.nitidez.median()), 1),
        'branco_faixa_mediano': None if branco is None else round(float(branco.median()), 4),   # R17: não é texto
    }
    aud = base + '-audio/resumo.json'
    if os.path.exists(aud):
        a = json.load(open(aud, encoding='utf-8'))
        r.update({'bpm': a.get('bpm'), 'palavras_por_min': a.get('palavras_por_min'),
                  'eventos_som_por_min': a.get('eventos_por_min'), 'lufs': a.get('lufs_integrado'),
                  'db_voz': (a.get('db_mediano') or {}).get('vocals', 'ausente'),
                  'db_sem_voz': (a.get('db_mediano') or {}).get('sem_voz', 'ausente')})   # R13
    return r


def main(pasta, esperados=None):
    tudo, falhas = {}, []
    bases = sorted({c.split('-quadros.csv')[0] for c in glob.glob(os.path.join(pasta, '*', '*-quadros.csv*'))})
    for base in bases:
        nome = os.path.relpath(base, pasta).replace('\\', '/')
        if not os.path.exists(base + '-planos.csv'):
            falhas.append(f'{nome}: falta o -planos.csv')
            continue
        try:
            tudo[nome] = um_video(base)
        except Exception as e:  # um vídeo ruim não esconde os outros, mas entra na lista de falhas
            falhas.append(f'{nome}: {e}')
    if esperados:
        ids = [l.strip().split('|')[0] for l in open(esperados, encoding='utf-8') if l.strip()]
        feitos = {n.split('/')[-1] for n in tudo}
        falhas += [f'{i}: não medido' for i in ids if i not in feitos and not any(f.startswith(i) for f in falhas)]
    if not tudo:
        raise SystemExit(f'nenhuma medição completa (quadros + planos) em {pasta}: nada resumido')
    json.dump(tudo, open(os.path.join(pasta, 'resumo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    chaves = []  # a união das medidas de todos os vídeos, para nenhuma linha sumir (correção A02, 26/12/2026)
    for v in tudo.values():
        chaves += [k for k in v if k not in chaves]
    linhas = ['| medida | ' + ' | '.join(tudo) + ' |', '|---|' + '---|' * len(tudo)]
    for k in chaves:
        linhas.append(f'| {k} | ' + ' | '.join(str(v.get(k, 'ausente')) for v in tudo.values()) + ' |')
    open(os.path.join(pasta, 'RESUMO.md'), 'w', encoding='utf-8').write(
        '# Resumo das medições quadro a quadro [medido]\n\nGerado por `ferramentas/resumo_referencias.py`.\n\n'
        + '\n'.join(linhas) + '\n')
    print('\n'.join(linhas))
    if falhas:   # R14: lote parcial não pode parecer completo
        print(f'\nINCOMPLETO: {len(tudo)} resumidos, {len(falhas)} com problema:', *falhas, sep='\n  ')
        raise SystemExit(1)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('pasta')
    ap.add_argument('--esperados', help='lista com um id por linha (ou id|canal|drive): confere se todos foram medidos')
    a = ap.parse_args()
    main(a.pasta, a.esperados)
