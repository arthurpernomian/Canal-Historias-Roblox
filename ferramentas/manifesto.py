"""Manifesto do episódio para a passagem entre sessões (bíblia padrão, achado R45; direitos do achado R05). Criado em 26/12/2026.

Achado R45: ler o catálogo não basta para reproduzir um episódio; falta um conjunto fechado de versões. Teste de aceite:
"simular troca de sessão com um arquivo alterado: a sessão deve localizar a diferença antes de produzir". O manifesto guarda,
para cada arquivo de que o episódio depende, o caminho, o commit em que mudou por último (`git log -1 --format=%h -- arquivo`)
e o sha256 do conteúdo. A sessão nova roda `conferir` e só monta se nada mudou: nunca montar com a versão encontrada por acaso.

Achado R05: cada entrega registra música, origem, permissão/licença, comprovante e o resultado da verificação de direitos.
Reivindicação ativa ou faixa sem documento = a versão NÃO recebe o estado "liberado".

Uso:
    python3 -I ferramentas/manifesto.py criar roteiros/s18-x --formato terror-com-virada \\
        [--ativo producao/voz/s18.mp3 --ativo roteiros/s18-x/som-3d/mapa.json] \\
        [--musica "Numbers (instrumental)" --origem "..." --permissao "..." --comprovante "..." \\
         --verificacao sem_reivindicacao|reivindicacao_ativa|nao_verificado] \\
        [--duracao-s 150] [--voz "Killua 2MC8… · eleven_v4"] [--ultima-decisao "..."] [--pendencia "..."] \\
        [--ultimo-teste "..."] [--proximo-passo "..."]
    python3 -I ferramentas/manifesto.py conferir roteiros/s18-x [--exigir-liberado]

`conferir` recalcula tudo e lista o que mudou ou sumiu; sai com código 1 se algo mudou ou sumiu (e, com --exigir-liberado,
também se os direitos não estiverem liberados). Os caminhos ficam relativos à raiz do repositório.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biblia_comum as bc  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORMATOS = ('terror-com-virada', 'desigualdade-heroi-excecao', 'aventura-sobrevivencia', 'comedia-meme')
IDENTIDADES = ('cerebro/identidade-visual.md', 'cerebro/identidade-de-conteudo.md', 'cerebro/identidade-sonora.md')
VERIFICACOES = ('sem_reivindicacao', 'reivindicacao_ativa', 'nao_verificado')
NOME = 'manifesto.json'
A_PREENCHER = 'a preencher'


def arquivos_do_formato(formato):
    return list(IDENTIDADES) + [f'.claude/skills/{formato}/biblia-do-formato.md', f'.claude/skills/{formato}/SKILL.md']


def resolver(caminho, raiz):
    """Caminho absoluto: absoluto como veio; relativo à pasta atual se existir aí; senão relativo à raiz."""
    if os.path.isabs(caminho):
        return caminho
    if os.path.exists(caminho):
        return os.path.abspath(caminho)
    return os.path.join(raiz, caminho)


def relativo(caminho, raiz):
    return os.path.relpath(os.path.abspath(resolver(caminho, raiz)), raiz)


def commit_de(rel, raiz):
    try:
        r = subprocess.run(['git', 'log', '-1', '--format=%h', '--', rel], capture_output=True, text=True, cwd=raiz,
                           timeout=10)
        return r.stdout.strip() or 'sem-commit'
    except Exception:
        return 'sem-git'


def registro(rel, papel, raiz):
    cam = os.path.join(raiz, rel)
    if not os.path.isfile(cam):
        raise SystemExit(f'{rel}: não existe (o manifesto só guarda arquivos que existem)')
    return {'caminho': rel, 'papel': papel, 'sha256': bc.hash_arquivo(cam), 'commit': commit_de(rel, raiz),
            'bytes': os.path.getsize(cam)}


def estado_direitos(direitos, duracao_s=None):
    """'liberado' só com cada música documentada (permissão e comprovante) e verificada sem reivindicação (R05)."""
    if not direitos:
        return 'liberado', ['nenhuma música registrada (confira se o vídeo tem mesmo só voz e efeitos)']
    motivos, bloqueado = [], False
    for d in direitos:
        nome = d.get('musica') or '?'
        v = d.get('resultado_verificacao', 'nao_verificado')
        if v == 'reivindicacao_ativa':
            bloqueado = True
            longo = duracao_s is not None and duracao_s > 60
            motivos.append(f'{nome}: reivindicação ativa' + (' num Short de mais de 1 min (fica indisponível)' if longo else ''))
        elif v != 'sem_reivindicacao':
            motivos.append(f'{nome}: verificação de direitos não feita')
        for campo in ('origem', 'permissao', 'comprovante'):
            if str(d.get(campo, '')).strip() in ('', A_PREENCHER):
                motivos.append(f'{nome}: sem {campo}')
    if bloqueado:
        return 'bloqueado', motivos
    return ('pendente', motivos) if motivos else ('liberado', [])


def criar(pasta, formato, ativos=(), direitos=(), duracao_s=None, campos=None, raiz=None, data=None):
    raiz = raiz or RAIZ
    if formato not in FORMATOS:
        raise SystemExit(f'formato {formato!r}: use um de {", ".join(FORMATOS)}')
    pasta_abs = resolver(pasta, raiz)
    if not os.path.isdir(pasta_abs):
        raise SystemExit(f'{pasta}: a pasta do roteiro não existe')
    arquivos = [registro(rel, 'identidade/formato', raiz) for rel in arquivos_do_formato(formato)]
    arquivos += [registro(relativo(a, raiz), 'ativo', raiz) for a in ativos]
    direitos = [dict(d) for d in direitos]
    for d in direitos:
        d.setdefault('resultado_verificacao', 'nao_verificado')
        if d['resultado_verificacao'] not in VERIFICACOES:
            raise SystemExit(f'verificação {d["resultado_verificacao"]!r}: use {", ".join(VERIFICACOES)}')
        for c in ('origem', 'permissao', 'comprovante'):
            d.setdefault(c, A_PREENCHER)
    est, motivos = estado_direitos(direitos, duracao_s)
    c = campos or {}
    m = {'data': data or dt.date.today().isoformat(), 'formato': formato, 'perfil_ativo': formato,
         'versao_programa': bc.versao_do_programa(__file__), 'versao_comum': bc.VERSAO,
         'arquivos': arquivos, 'duracao_s': duracao_s, 'voz': c.get('voz', ''),
         'direitos': direitos, 'estado_direitos': est, 'motivos_direitos': motivos,
         'ultima_decisao': c.get('ultima_decisao', ''), 'pendencias': list(c.get('pendencias', [])),
         'ultimo_teste_aprovado': c.get('ultimo_teste', ''), 'proximo_passo': c.get('proximo_passo', '')}
    saida = os.path.join(pasta_abs, NOME)
    with open(saida, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
    return saida, m


def conferir(pasta, raiz=None):
    """Devolve (mudancas, manifesto). Cada mudança: {'caminho', 'o_que': 'alterado'|'sumiu', 'antes', 'agora'}."""
    raiz = raiz or RAIZ
    pasta_abs = resolver(pasta, raiz)
    cam = os.path.join(pasta_abs, NOME)
    if not os.path.isfile(cam):
        raise SystemExit(f'{cam}: sem manifesto. Crie com "manifesto.py criar" antes de produzir.')
    m = json.load(open(cam, encoding='utf-8'))
    mudancas = []
    for a in m['arquivos']:
        c = os.path.join(raiz, a['caminho'])
        if not os.path.isfile(c):
            mudancas.append({'caminho': a['caminho'], 'o_que': 'sumiu', 'antes': a['sha256'][:12], 'agora': None})
            continue
        h = bc.hash_arquivo(c)
        if h != a['sha256']:
            mudancas.append({'caminho': a['caminho'], 'o_que': 'alterado', 'antes': f"{a['sha256'][:12]} @ {a['commit']}",
                             'agora': f"{h[:12]} @ {commit_de(a['caminho'], raiz)}"})
    return mudancas, m


def main(argv=None):
    ap = argparse.ArgumentParser(description='Manifesto do episódio (R45, R05)')
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('criar')
    c.add_argument('pasta')
    c.add_argument('--formato', required=True, choices=FORMATOS)
    c.add_argument('--ativo', action='append', default=[], help='voz, mapa de som, música... (repita)')
    c.add_argument('--musica', action='append', default=[])
    c.add_argument('--origem', action='append', default=[])
    c.add_argument('--permissao', action='append', default=[])
    c.add_argument('--comprovante', action='append', default=[])
    c.add_argument('--verificacao', action='append', default=[], choices=VERIFICACOES)
    c.add_argument('--duracao-s', type=float)
    c.add_argument('--voz', default='')
    c.add_argument('--ultima-decisao', default='')
    c.add_argument('--pendencia', action='append', default=[])
    c.add_argument('--ultimo-teste', default='')
    c.add_argument('--proximo-passo', default='')
    k = sub.add_parser('conferir')
    k.add_argument('pasta')
    k.add_argument('--exigir-liberado', action='store_true')
    a = ap.parse_args(argv)
    if a.cmd == 'criar':
        def i(lista, n):
            return lista[n] if n < len(lista) else None
        direitos = []
        for n, nome in enumerate(a.musica):
            d = {'musica': nome}
            for campo, lista in (('origem', a.origem), ('permissao', a.permissao), ('comprovante', a.comprovante),
                                 ('resultado_verificacao', a.verificacao)):
                if i(lista, n) is not None:
                    d[campo] = i(lista, n)
            direitos.append(d)
        saida, m = criar(a.pasta, a.formato, a.ativo, direitos, a.duracao_s,
                         {'voz': a.voz, 'ultima_decisao': a.ultima_decisao, 'pendencias': a.pendencia,
                          'ultimo_teste': a.ultimo_teste, 'proximo_passo': a.proximo_passo})
        print(f'manifesto: {os.path.relpath(saida, RAIZ) if saida.startswith(RAIZ) else saida} '
              f'({len(m["arquivos"])} arquivos; direitos: {m["estado_direitos"]})')
        for x in m['motivos_direitos']:
            print('  direitos:', x)
        return 0
    mud, m = conferir(a.pasta)
    est, motivos = estado_direitos(m.get('direitos', []), m.get('duracao_s'))
    print(f'manifesto de {m["data"]}, formato {m["formato"]}: {len(m["arquivos"])} arquivos')
    if mud:
        print('MUDOU desde o manifesto (ver o que mudou antes de produzir; não montar com a versão encontrada por acaso):')
        for x in mud:
            print(f"  {x['o_que']:<9} {x['caminho']}  antes {x['antes']}  agora {x['agora']}")
    else:
        print('nada mudou')
    print('direitos:', est, *(['(' + '; '.join(motivos) + ')'] if motivos else []))
    if m.get('pendencias'):
        print('pendências:', '; '.join(m['pendencias']))
    if mud or (a.exigir_liberado and est != 'liberado'):
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
