"""Lê o desempenho dos vídeos de um canal e guarda para comparar (o teste dos títulos).

    python3 -I ferramentas/desempenho_youtube.py KROMOVERSO [--dias 28]

Só leitura. Grava referencias/dados/desempenho/AAAA-MM-DD-CANAL.json e mostra
uma tabela: visualizações, retenção média, inscritos e os traços do título
(caracteres, "Roblox", maiúsculas, emoji). A comparação dos estilos de título
fica em cerebro/postagem.md, parte 3 ("O teste dos títulos").
"""
import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube as yt  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def juntar(videos, estatisticas):
    linhas = []
    for v in videos:
        e = estatisticas.get(v['id'], {})
        linhas.append({**v, **yt.tracos_do_titulo(v['titulo']),
                       'retencao_media_pct': e.get('averageViewPercentage'),
                       'duracao_media_vista_s': e.get('averageViewDuration'),
                       'minutos_assistidos': e.get('estimatedMinutesWatched'),
                       'inscritos_ganhos': e.get('subscribersGained'),
                       'compartilhamentos': e.get('shares')})
    return linhas


def comparar_por(linhas, traco):
    """Média de visualizações e de retenção de cada grupo (por exemplo, com e sem "Roblox")."""
    grupos = {}
    for l in linhas:
        if l['privacidade'] != 'public':
            continue
        grupos.setdefault(l[traco], []).append(l)
    saida = {}
    for chave, g in grupos.items():
        ret = [l['retencao_media_pct'] for l in g if l['retencao_media_pct'] is not None]
        saida[str(chave)] = {'videos': len(g),
                             'visualizacoes_media': round(sum(l['visualizacoes'] for l in g) / len(g), 1),
                             'retencao_media_pct': round(sum(ret) / len(ret), 1) if ret else None}
    return saida


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('canal')
    ap.add_argument('--dias', type=int, default=28)
    a = ap.parse_args(argv)
    token = yt.token_de_acesso(a.canal)
    canal = yt.canal_do_token(token)
    videos = yt.videos_do_canal(token, canal['uploads'])
    hoje = dt.date.today()
    try:
        est = yt.estatisticas_por_video(token, (hoje - dt.timedelta(days=a.dias)).isoformat(), hoje.isoformat())
    except yt.ErroYouTube as e:
        print('Sem as estatísticas (YouTube Analytics):', e)
        est = {}
    linhas = juntar(videos, est)
    resumo = {'canal': canal['titulo'], 'data': hoje.isoformat(), 'dias': a.dias, 'videos': linhas,
              'por_roblox_no_titulo': comparar_por(linhas, 'tem_roblox')}
    pasta = os.path.join(RAIZ, 'referencias', 'dados', 'desempenho')
    os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, f'{hoje.isoformat()}-{a.canal.lower()}.json')
    with open(arq, 'w', encoding='utf-8') as f:
        json.dump(resumo, f, ensure_ascii=False, indent=1)
    print(f"{canal['titulo']}: {len(linhas)} vídeos")
    for l in linhas:
        print(f"  {l['visualizacoes']:>7} vis | ret {l['retencao_media_pct'] or '-':>5}% | "
              f"{l['caracteres']:>3} car | {'Roblox' if l['tem_roblox'] else '      '} | {l['privacidade']:<8} | {l['titulo']}")
    print('Com e sem "Roblox" no título:', resumo['por_roblox_no_titulo'])
    print('Gravado em', os.path.relpath(arq, RAIZ))
    return 0


if __name__ == '__main__':
    sys.exit(main())
