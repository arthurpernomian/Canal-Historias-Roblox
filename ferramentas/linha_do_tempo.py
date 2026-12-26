"""Uma linha do tempo única para cortes, planos, palavras e eventos de som (bíblia padrão, 2ª mudança da revisão). 26/12/2026.

A revisão (`docs/recebidos/revisao-identidades-2026-12-26/Revisao.md`) pede "uma linha do tempo única para cortes, ações,
palavras e eventos sonoros": o mesmo relógio para o que se vê e o que se ouve (R08), para conferir que o efeito cai na
palavra, que o corte vem com a regra falada e que a reação está na janela. Este programa junta tudo num CSV só, em ordem de
tempo, com as colunas t_ini, t_fim, tipo, id, texto, origem.

Uso:
    python3 -I ferramentas/linha_do_tempo.py SAIDA.csv [--eventos EVENTOS.csv] [--fala FALA.json] [--planos PLANOS.csv]
                                             [--som MAPA.json] [--janela INI FIM]

--eventos: CSV de biblia_comum.gravar_eventos (corte candidato, com estado e classe). tipo "corte".
--fala: qualquer formato aceito por biblia_comum.carregar_fala. tipo "palavra".
--planos: qualquer tabela aceita por biblia_comum.carregar_planos. tipo "plano".
--som: mapa de som do ferramentas/mixar_som.py. "eventos" (efeito preso a uma palavra, "lado" inicio|fim, "desloc_s")
    viram tipo "som_efeito"; "trilha" (música de "de" a "ate", índice de palavra ou "12.5s") vira "som_musica"; "eco",
    "baixas" e "voz_robo" viram "som_eco", "som_baixa" e "som_voz_robo". Se não vier --fala, usa as palavras do mapa.
    Índice de palavra fora da fala = ERRO (não vira "fim + 0,3 s" em silêncio, como no mixador antigo).
--janela INI FIM: só o que acontece dentro de [INI, FIM) (início incluído, fim excluído). Um evento pontual entra se
    INI <= t < FIM; um intervalo entra se cruza a janela (t_ini < FIM e t_fim > INI).
"""
import argparse
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biblia_comum as bc  # noqa: E402

COLUNAS = ['t_ini', 't_fim', 'tipo', 'id', 'texto', 'origem']
# ordem dentro do mesmo instante: o que se vê antes do que se ouve
ORDEM_TIPO = {'corte': 0, 'plano': 1, 'palavra': 2, 'som_musica': 3, 'som_efeito': 4, 'som_eco': 5, 'som_baixa': 6,
              'som_voz_robo': 7}


def linha(t_ini, t_fim, tipo, id_, texto, origem):
    return {'t_ini': round(float(t_ini), 4), 't_fim': round(float(t_fim), 4), 'tipo': tipo, 'id': str(id_),
            'texto': texto, 'origem': origem}


def de_eventos(caminho):
    out = []
    for k, e in enumerate(bc.ler_eventos(caminho)):
        estado = 'validado' if e['validado'] else e['estado']
        out.append(linha(e['t'], e['t'], 'corte', f"c{k}", f"{e.get('classe', 'candidato')} · {estado} · quadro {e['quadro']}",
                         os.path.basename(caminho)))
    return out


def de_fala(fala, origem):
    return [linha(p['ini'], p['fim'], 'palavra', f"w{p['id']}", p['palavra'], origem) for p in fala]


def de_planos(caminho):
    return [linha(p['ini'], p['fim'], 'plano', f"p{p['id']}", f"{p['dur']:.3f} s", os.path.basename(caminho))
            for p in bc.carregar_planos(caminho)]


def tempo_no_mapa(valor, fala, lado='inicio'):
    """Índice de palavra (ou '12.5s') -> segundos. Índice fora da fala para com erro (palavra_por_indice)."""
    if isinstance(valor, str):
        if valor.endswith('s'):
            return float(valor[:-1])
        raise SystemExit(f'valor de tempo {valor!r}: use índice de palavra (número) ou segundos ("12.5s")')
    p = bc.palavra_por_indice(fala, valor)
    if lado not in ('inicio', 'fim'):
        raise SystemExit(f'lado {lado!r}: use "inicio" ou "fim"')
    return p['ini'] if lado == 'inicio' else p['fim']


def de_mapa_som(mapa, fala, origem='mapa'):
    out = []
    for k, e in enumerate(mapa.get('eventos', [])):
        t = tempo_no_mapa(e['palavra'], fala, e.get('lado', 'inicio')) + float(e.get('desloc_s', 0))
        dur = mapa.get('efeitos', {}).get(e.get('efeito'), {}).get('ate_s')
        out.append(linha(t, t + float(dur) if dur else t, 'som_efeito', f"e{k}",
                         f"{e.get('efeito')} · palavra {e['palavra']} ({fala[e['palavra']]['palavra']}) · "
                         f"{e.get('lado', 'inicio')} {float(e.get('desloc_s', 0)):+.2f} s", origem))
    for k, t in enumerate(mapa.get('trilha', [])):
        ini = tempo_no_mapa(t['de'], fala, t.get('de_lado', 'inicio')) + float(t.get('de_desloc_s', 0))
        fim = tempo_no_mapa(t['ate'], fala, t.get('ate_lado', 'inicio')) + float(t.get('ate_desloc_s', 0))
        if fim < ini:
            raise SystemExit(f'trilha {k} ({t.get("musica")}): termina ({fim:.2f} s) antes de começar ({ini:.2f} s)')
        out.append(linha(ini, fim, 'som_musica', f"m{k}", f"{t.get('musica')} · de {t['de']} até {t['ate']}", origem))
    for chave, tipo in (('eco', 'som_eco'), ('baixas', 'som_baixa'), ('voz_robo', 'som_voz_robo')):
        for k, b in enumerate(mapa.get(chave, [])):
            ini, fim = tempo_no_mapa(b['de'], fala), tempo_no_mapa(b['ate'], fala, 'fim')
            out.append(linha(ini, fim, tipo, f"{chave}{k}", f"palavras {b['de']} a {b['ate']}", origem))
    return out


def na_janela(l, janela):
    if not janela:
        return True
    ini, fim = janela
    if l['t_ini'] == l['t_fim']:
        return bc.dentro(l['t_ini'], ini, fim)
    return l['t_ini'] < fim and l['t_fim'] > ini


def montar(eventos=None, fala=None, planos=None, som=None, janela=None):
    linhas = []
    falas = None
    if fala:
        falas = bc.carregar_fala(fala)
        linhas += de_fala(falas, os.path.basename(fala) if isinstance(fala, str) else 'fala')
    if som:
        mapa = json.load(open(som, encoding='utf-8')) if isinstance(som, str) else som
        if falas is None:
            if 'palavras' not in mapa:
                raise SystemExit('o mapa de som não diz "palavras" e não veio --fala')
            cam = mapa['palavras']
            if isinstance(som, str) and not os.path.isabs(cam):
                junto = os.path.join(os.path.dirname(os.path.abspath(som)), cam)   # como o mixar_som.py: relativo ao mapa
                cam = junto if os.path.exists(junto) else cam
            falas = bc.carregar_fala(cam)
            linhas += de_fala(falas, os.path.basename(cam))
        linhas += de_mapa_som(mapa, falas, os.path.basename(som) if isinstance(som, str) else 'mapa')
    if eventos:
        linhas += de_eventos(eventos)
    if planos:
        linhas += de_planos(planos)
    linhas = [l for l in linhas if na_janela(l, janela)]
    linhas.sort(key=lambda l: (l['t_ini'], ORDEM_TIPO.get(l['tipo'], 9), l['t_fim'], l['id']))
    return linhas


def gravar(caminho, linhas):
    with open(caminho, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=COLUNAS)
        w.writeheader()
        w.writerows(linhas)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Linha do tempo única (cortes, planos, palavras, som)')
    ap.add_argument('saida')
    ap.add_argument('--eventos')
    ap.add_argument('--fala')
    ap.add_argument('--planos')
    ap.add_argument('--som')
    ap.add_argument('--janela', nargs=2, type=float, metavar=('INI', 'FIM'))
    a = ap.parse_args(argv)
    if not any((a.eventos, a.fala, a.planos, a.som)):
        ap.error('dê pelo menos uma entrada: --eventos, --fala, --planos ou --som')
    linhas = montar(a.eventos, a.fala, a.planos, a.som, tuple(a.janela) if a.janela else None)
    gravar(a.saida, linhas)
    conta = {}
    for l in linhas:
        conta[l['tipo']] = conta.get(l['tipo'], 0) + 1
    print(f'{len(linhas)} linhas em {a.saida}:', ', '.join(f'{k} {v}' for k, v in sorted(conta.items())))
    bc.gravar_meta(a.saida, programa='linha_do_tempo.py', versao=bc.versao_do_programa(__file__),
                   entradas={k: (v, bc.hash_arquivo(v)) for k, v in
                             (('eventos', a.eventos), ('fala', a.fala), ('planos', a.planos), ('som', a.som)) if v},
                   janela=a.janela)
    return 0


if __name__ == '__main__':
    sys.exit(main())
