"""Lê o desempenho dos vídeos de um canal e guarda para comparar; registra e avalia hipóteses de teste.

    python3 -I ferramentas/desempenho_youtube.py KROMOVERSO [--dias 28] [--escolha ESCOLHA.json]
    python3 -I ferramentas/desempenho_youtube.py hipotese SAIDA.json --descricao "..." --fator "..." \\
        --metrica percentual_medio_visto --janela-dias 7 --publico "Brasil, todos" --superficie "feed de Shorts" \\
        --melhora-minima 5 [--base 60.56] [--publicar-em 2026-12-28T12:00]
    python3 -I ferramentas/desempenho_youtube.py avaliar HIPOTESE.json RESULTADO.json

Só leitura no YouTube. Grava referencias/dados/desempenho/AAAA-MM-DD-CANAL.json e mostra uma tabela: visualizações,
percentual médio visto, duração média vista, escolha no feed, inscritos e os traços do título (caracteres, "Roblox",
maiúsculas, emoji). A comparação dos estilos de título fica em cerebro/postagem.md, parte 3 ("O teste dos títulos").

Bíblia padrão (revisão de 26/12/2026):
- Achado R11: "percentual médio visto" (averageViewPercentage), "duração média vista" (averageViewDuration) e a "escolha no
  feed" (quem escolheu ver em vez de deslizar) são campos SEPARADOS, cada um com janela, data e superfície. O percentual
  visto nunca é chamado de "ficou para ver". A API do YouTube Analytics não dá a escolha no feed: ela fica "indisponível",
  a menos que venha do export do Studio (--escolha, JSON {"janela", "data", "superficie", "fonte", "videos": {id: pct}}).
  As visualizações engajadas (engagedViews) são pedidas à parte; se a API recusar, ficam "indisponível".
- Achado R10: hipótese de desempenho só vira regra com teste definido ANTES de postar (métrica, janela, público, superfície
  e melhora mínima). `registrar_hipotese` grava isso num JSON e recusa registrar depois da postagem ou reescrever a
  hipótese; `avaliar_hipotese` diz se um resultado sustenta a hipótese, sem inferir causa de 1 vídeo.
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube as yt  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDISPONIVEL = 'indisponível'
SUPERFICIE_API = 'todas as superfícies (relatório por vídeo do YouTube Analytics, sem filtro)'
FONTE_ESCOLHA_SEM_DADO = 'a API do YouTube Analytics não fornece; só o Studio ("escolheram ver" × "deslizaram")'
METRICAS_HIPOTESE = {
    'percentual_medio_visto': 'percentual médio visto (averageViewPercentage), em %',
    'duracao_media_vista': 'duração média vista (averageViewDuration), em s',
    'escolha_no_feed': 'escolha no feed (escolheram ver em vez de deslizar), em %; só pelo Studio',
    'visualizacoes_engajadas': 'visualizações engajadas (engagedViews)',
    'visualizacoes': 'visualizações',
    'inscritos_ganhos': 'inscritos ganhos',
}


def metrica(valor, janela, data, superficie, fonte):
    """Um número com o contexto dele (R11): sem dado, o valor é 'indisponível', nunca outro indicador no lugar."""
    return {'valor': INDISPONIVEL if valor is None else valor, 'janela': janela, 'data': data,
            'superficie': superficie, 'fonte': fonte}


def juntar(videos, estatisticas, janela=None, data=None, superficie=SUPERFICIE_API, escolha=None):
    """Uma linha por vídeo, com cada métrica separada e o contexto (janela, data, superfície, fonte)."""
    janela = janela or 'não informada'
    data = data or dt.date.today().isoformat()
    escolha = escolha or {}
    valores_escolha = escolha.get('videos', {})
    linhas = []
    for v in videos:
        e = estatisticas.get(v['id'], {})
        esc = valores_escolha.get(v['id'])
        linhas.append({**v, **yt.tracos_do_titulo(v['titulo']),
                       'percentual_medio_visto_pct': e.get('averageViewPercentage'),
                       'duracao_media_vista_s': e.get('averageViewDuration'),
                       'escolha_no_feed_pct': esc,
                       'visualizacoes_engajadas': e.get('engagedViews'),
                       'minutos_assistidos': e.get('estimatedMinutesWatched'),
                       'inscritos_ganhos': e.get('subscribersGained'),
                       'compartilhamentos': e.get('shares'),
                       'metricas': {
                           'percentual_medio_visto': metrica(e.get('averageViewPercentage'), janela, data, superficie,
                                                             'YouTube Analytics: averageViewPercentage'),
                           'duracao_media_vista': metrica(e.get('averageViewDuration'), janela, data, superficie,
                                                          'YouTube Analytics: averageViewDuration (s)'),
                           'escolha_no_feed': metrica(esc, escolha.get('janela', janela) if esc is not None else janela,
                                                      escolha.get('data', data) if esc is not None else data,
                                                      escolha.get('superficie', 'feed de Shorts') if esc is not None
                                                      else 'feed de Shorts',
                                                      escolha.get('fonte', 'export do Studio') if esc is not None
                                                      else FONTE_ESCOLHA_SEM_DADO),
                           'visualizacoes_engajadas': metrica(e.get('engagedViews'), janela, data, superficie,
                                                              'YouTube Analytics: engagedViews'),
                       }})
    return linhas


def comparar_por(linhas, traco):
    """(Nome antigo, mantido para o teste e para quem já usa.) Média de visualizações e do PERCENTUAL MÉDIO VISTO de cada
    grupo. A chave é o percentual médio visto (averageViewPercentage), não "quem ficou para ver" (R11).
    Para relatório novo, use comparar_grupos (nomes certos)."""
    saida = {}
    for chave, g in comparar_grupos(linhas, traco).items():
        saida[chave] = {'videos': g['videos'], 'visualizacoes_media': g['visualizacoes_media'],
                        'percentual_medio_visto_pct': g['percentual_medio_visto_pct']}
    return saida


def _media(valores):
    v = [x for x in valores if isinstance(x, (int, float))]
    return round(sum(v) / len(v), 1) if v else None


def comparar_grupos(linhas, traco):
    """Por grupo (ex.: com e sem "Roblox" no título): vídeos públicos, médias de visualizações, percentual médio visto,
    duração média vista e escolha no feed (None quando ninguém do grupo tem o dado)."""
    grupos = {}
    for l in linhas:
        if l['privacidade'] != 'public':
            continue
        grupos.setdefault(l[traco], []).append(l)
    saida = {}
    for chave, g in grupos.items():
        saida[str(chave)] = {'videos': len(g),
                             'visualizacoes_media': round(sum(l['visualizacoes'] for l in g) / len(g), 1),
                             'percentual_medio_visto_pct': _media(l.get('percentual_medio_visto_pct') for l in g),
                             'duracao_media_vista_s': _media(l.get('duracao_media_vista_s') for l in g),
                             'escolha_no_feed_pct': _media(l.get('escolha_no_feed_pct') for l in g)}
    return saida


def visualizacoes_engajadas(token, inicio, fim):
    """engagedViews por vídeo, num pedido à parte (se a API recusar a métrica, o relatório principal não cai)."""
    q = urllib.parse.urlencode({'ids': 'channel==MINE', 'startDate': inicio, 'endDate': fim, 'metrics': 'engagedViews',
                                'dimensions': 'video', 'sort': '-engagedViews', 'maxResults': 200})
    r = yt._json('GET', f'{yt.ANALYTICS}?{q}', token)
    nomes = [c['name'] for c in r.get('columnHeaders', [])]
    return {linha[0]: dict(zip(nomes[1:], linha[1:])) for linha in r.get('rows', [])}


# ---------------------------------------------------------------- hipóteses (R10)

def _hora(texto):
    if texto is None or isinstance(texto, dt.datetime):
        return texto
    t = dt.datetime.fromisoformat(str(texto))
    return t if t.tzinfo else t.replace(tzinfo=yt.BRASILIA)


def registrar_hipotese(caminho, *, descricao, fator, metrica, janela_dias, publico, superficie, melhora_minima,
                       base=None, publicar_em=None, agora=None, videos_teste=(), videos_controle=()):
    """Grava a hipótese ANTES de postar. Recusa: métrica desconhecida, janela ou melhora <= 0, público ou superfície
    vazios, registro depois da postagem e reescrever uma hipótese já registrada (o critério não muda depois do dado)."""
    if metrica not in METRICAS_HIPOTESE:
        raise SystemExit(f'métrica {metrica!r}: use uma de {", ".join(METRICAS_HIPOTESE)}')
    if not janela_dias or janela_dias <= 0:
        raise SystemExit('a janela (dias depois da postagem) tem que ser maior que zero')
    if melhora_minima is None or melhora_minima <= 0:
        raise SystemExit('a melhora mínima tem que ser maior que zero')
    if not str(publico or '').strip() or not str(superficie or '').strip():
        raise SystemExit('diga o público e a superfície (ex.: "Brasil, todos" e "feed de Shorts")')
    if not str(fator or '').strip():
        raise SystemExit('diga o fator testado (um só por teste)')
    if os.path.exists(caminho):
        raise SystemExit(f'{caminho}: já existe. Uma hipótese registrada não se reescreve; crie outra.')
    agora = _hora(agora) or dt.datetime.now(yt.BRASILIA)
    pub = _hora(publicar_em)
    if pub is not None and agora >= pub:
        raise SystemExit('a hipótese tem que ser registrada ANTES de postar')
    h = {'descricao': descricao, 'fator_testado': fator, 'metrica': metrica, 'metrica_descricao': METRICAS_HIPOTESE[metrica],
         'janela_dias': janela_dias, 'publico': publico, 'superficie': superficie, 'melhora_minima': melhora_minima,
         'base': base, 'publicar_em': pub.isoformat() if pub else None, 'registrada_em': agora.isoformat(),
         'videos_teste': list(videos_teste), 'videos_controle': list(videos_controle),
         'regra': 'uma associação em um único episódio é insuficiente para inferir causa; repetir em outras histórias'}
    os.makedirs(os.path.dirname(os.path.abspath(caminho)), exist_ok=True)
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(h, f, ensure_ascii=False, indent=1)
    return h


def avaliar_hipotese(hipotese, resultado):
    """Diz se o resultado sustenta a hipótese registrada. Devolve {'veredito', 'motivos', 'diferenca', ...}.

    resultado: {'metrica', 'janela_dias', 'superficie', 'publico', 'teste': [valores], 'controle': [valores] (ou usa a
    'base' da hipótese), 'publicado_em': [datas] (opcional)}.
    Vereditos: 'inválido' (não é o teste combinado), 'inconclusivo' (dado indisponível, ou só 1 vídeo de teste), 'sustenta',
    'não sustenta'. Mesmo 'sustenta' é deste teste: virar regra pede repetir em outras histórias.
    """
    motivos = []
    for campo in ('metrica', 'janela_dias', 'superficie', 'publico'):
        if resultado.get(campo) != hipotese.get(campo):
            motivos.append(f'{campo} do resultado ({resultado.get(campo)!r}) ≠ o registrado ({hipotese.get(campo)!r})')
    reg = _hora(hipotese.get('registrada_em'))
    for p in resultado.get('publicado_em', []):
        if reg and _hora(p) <= reg:
            motivos.append(f'vídeo publicado em {p}, antes do registro da hipótese ({hipotese["registrada_em"]})')
    if motivos:
        return {'veredito': 'inválido', 'motivos': motivos, 'diferenca': None}
    teste = resultado.get('teste', [])
    controle = resultado.get('controle')
    valores = list(teste) + list(controle or [])
    if not teste or any(not isinstance(v, (int, float)) for v in valores):
        return {'veredito': 'inconclusivo', 'motivos': ['métrica indisponível ou sem valor em algum vídeo'],
                'diferenca': None}
    if controle:
        ref, de_onde = sum(controle) / len(controle), f'média de {len(controle)} vídeo(s) de controle'
    elif hipotese.get('base') is not None:
        ref, de_onde = float(hipotese['base']), 'base registrada'
    else:
        return {'veredito': 'inconclusivo', 'motivos': ['sem controle e sem base registrada para comparar'],
                'diferenca': None}
    dif = round(sum(teste) / len(teste) - ref, 4)
    saida = {'diferenca': dif, 'referencia': round(ref, 4), 'referencia_de': de_onde, 'n_teste': len(teste),
             'melhora_minima': hipotese['melhora_minima']}
    if len(teste) < 2:
        return {**saida, 'veredito': 'inconclusivo',
                'motivos': ['só 1 vídeo de teste: uma associação em um único episódio não prova causa']}
    if dif >= hipotese['melhora_minima']:
        return {**saida, 'veredito': 'sustenta',
                'motivos': ['a melhora passou da mínima neste teste; repetir em outras histórias antes de virar regra']}
    return {**saida, 'veredito': 'não sustenta', 'motivos': [f'a melhora ({dif}) ficou abaixo da mínima']}


# ---------------------------------------------------------------- linha de comando

def _fmt(v, largura):
    return f"{'-' if v is None else v:>{largura}}"


def main_relatorio(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('canal')
    ap.add_argument('--dias', type=int, default=28)
    ap.add_argument('--escolha', help='JSON do export do Studio com a escolha no feed por vídeo (R11)')
    a = ap.parse_args(argv)
    escolha = json.load(open(a.escolha, encoding='utf-8')) if a.escolha else None
    token = yt.token_de_acesso(a.canal)
    canal = yt.canal_do_token(token)
    videos = yt.videos_do_canal(token, canal['uploads'])
    hoje = dt.date.today()
    inicio = (hoje - dt.timedelta(days=a.dias)).isoformat()
    try:
        est = yt.estatisticas_por_video(token, inicio, hoje.isoformat())
    except yt.ErroYouTube as e:
        print('Sem as estatísticas (YouTube Analytics):', e)
        est = {}
    try:
        for vid, extra in visualizacoes_engajadas(token, inicio, hoje.isoformat()).items():
            est.setdefault(vid, {}).update(extra)
    except yt.ErroYouTube as e:
        print('Visualizações engajadas indisponíveis nesta API:', e)
    janela = f'{inicio} a {hoje.isoformat()} ({a.dias} dias)'
    linhas = juntar(videos, est, janela=janela, data=hoje.isoformat(), escolha=escolha)
    resumo = {'canal': canal['titulo'], 'data': hoje.isoformat(), 'dias': a.dias, 'janela': janela,
              'superficie': SUPERFICIE_API, 'videos': linhas,
              'por_roblox_no_titulo': comparar_grupos(linhas, 'tem_roblox'),
              'aviso': 'percentual médio visto não é "ficou para ver"; a escolha no feed só vem do Studio (R11)'}
    pasta = os.path.join(RAIZ, 'referencias', 'dados', 'desempenho')
    os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, f'{hoje.isoformat()}-{a.canal.lower()}.json')
    with open(arq, 'w', encoding='utf-8') as f:
        json.dump(resumo, f, ensure_ascii=False, indent=1)
    print(f"{canal['titulo']}: {len(linhas)} vídeos · janela {janela} · {SUPERFICIE_API}")
    print('    vis | % médio visto | duração vista | escolha no feed | car | título')
    for l in linhas:
        esc = l['escolha_no_feed_pct'] if l['escolha_no_feed_pct'] is not None else INDISPONIVEL
        print(f"  {l['visualizacoes']:>7} | {_fmt(l['percentual_medio_visto_pct'], 12)}% | "
              f"{_fmt(l['duracao_media_vista_s'], 12)} s | {esc:>15} | {l['caracteres']:>3} | "
              f"{'Roblox ' if l['tem_roblox'] else ''}{l['privacidade']} | {l['titulo']}")
    print('Com e sem "Roblox" no título:', resumo['por_roblox_no_titulo'])
    print('Gravado em', os.path.relpath(arq, RAIZ))
    return 0


def main_hipotese(argv):
    ap = argparse.ArgumentParser(prog='desempenho_youtube.py hipotese')
    ap.add_argument('saida')
    ap.add_argument('--descricao', required=True)
    ap.add_argument('--fator', required=True)
    ap.add_argument('--metrica', required=True, choices=sorted(METRICAS_HIPOTESE))
    ap.add_argument('--janela-dias', type=int, required=True)
    ap.add_argument('--publico', required=True)
    ap.add_argument('--superficie', required=True)
    ap.add_argument('--melhora-minima', type=float, required=True)
    ap.add_argument('--base', type=float)
    ap.add_argument('--publicar-em')
    ap.add_argument('--video-teste', action='append', default=[])
    ap.add_argument('--video-controle', action='append', default=[])
    a = ap.parse_args(argv)
    h = registrar_hipotese(a.saida, descricao=a.descricao, fator=a.fator, metrica=a.metrica, janela_dias=a.janela_dias,
                           publico=a.publico, superficie=a.superficie, melhora_minima=a.melhora_minima, base=a.base,
                           publicar_em=a.publicar_em, videos_teste=a.video_teste, videos_controle=a.video_controle)
    print(f"hipótese registrada em {h['registrada_em']}: {h['metrica']}, {h['janela_dias']} dias, {h['publico']}, "
          f"{h['superficie']}, melhora mínima {h['melhora_minima']}")
    return 0


def main_avaliar(argv):
    ap = argparse.ArgumentParser(prog='desempenho_youtube.py avaliar')
    ap.add_argument('hipotese')
    ap.add_argument('resultado')
    a = ap.parse_args(argv)
    r = avaliar_hipotese(json.load(open(a.hipotese, encoding='utf-8')), json.load(open(a.resultado, encoding='utf-8')))
    print('veredito:', r['veredito'], '| diferença:', r['diferenca'])
    for m in r['motivos']:
        print('  -', m)
    return 0 if r['veredito'] in ('sustenta', 'não sustenta') else 1


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv and argv[0] == 'hipotese':
        return main_hipotese(argv[1:])
    if argv and argv[0] == 'avaliar':
        return main_avaliar(argv[1:])
    return main_relatorio(argv)


if __name__ == '__main__':
    sys.exit(main())
