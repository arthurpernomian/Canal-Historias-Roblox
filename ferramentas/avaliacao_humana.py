"""Avaliação humana repetível (bíblia padrão, método F12; achado R02). Criado em 26/12/2026.

Achado R02 (crítico): o detector confunde descontinuidade visual com troca de plano e pode perder cortes reais. Por isso todo
corte medido é CANDIDATO e o número final sai da revisão humana. A seção "Como tornar a avaliação humana repetível" da revisão
(`docs/recebidos/revisao-identidades-2026-12-26/Revisao.md`) pede: uma cópia da ficha `10-Ficha.csv` por avaliador, 1ª passagem
cega (sem as previsões automáticas), 2ª passagem só nas divergências, e a comparação com regras fixas. Este programa faz isso.

Uso:
    python3 -I ferramentas/avaliacao_humana.py nova-ficha VIDEO.mp4 AVALIADOR SAIDA.csv [--eventos EVENTOS.csv] [--id-video ID]
    python3 -I ferramentas/avaliacao_humana.py comparar FICHA_A.csv FICHA_B.csv [--qps 30] [--janela INI FIM] [--saida R.json]
    python3 -I ferramentas/avaliacao_humana.py detector FICHA_REF.csv EVENTOS.csv [--qps 30] [--estado retido] [--janela INI FIM]

nova-ficha: grava a ficha com as colunas exatas da 10-Ficha.csv (separador ';') e uma linha inicial com avaliador, versão,
    id e hash do vídeo. Com --eventos, os candidatos do detector NÃO entram na ficha (1ª passagem cega): vão para
    SAIDA-candidatos-2a-passagem.csv, para abrir só na 2ª passagem.
comparar: B é a referência, A é a marcação (trocar a ordem troca precisão e sensibilidade).
    Cortes: primeiro quadro exato, depois tolerância de 1 quadro, sempre com pareamento único. Acertos, falsos alarmes,
    perdas, precisão = acertos ÷ marcações, sensibilidade = acertos ÷ cortes de referência; denominador zero = "indefinido".
    Notas 0/1/2/?/NA: matriz de discordâncias, kappa ponderado quadrático (só com variação), quantos ? e NA, e a lista das
    divergências críticas para o 3º revisor.
detector: mede os eventos do detector (CSV de biblia_comum.gravar_eventos) contra a ficha de referência, pelas mesmas regras,
    por classe da referência e por classe do detector.

Regras de tempo (F12): início incluído e fim excluído ([ini, fim)); um evento a 2,000 s fica fora de "antes de 2 s".
O quadro base 1 de um tempo t é floor(t × qps) + 1 (o quadro k base 0 cobre [k/qps, (k+1)/qps)).
Ação obrigatória (tipo ou critério com "obrigat") com quantidade observada diferente da esperada REPROVA (nota efetiva 0),
mesmo com nota 2.
"""
import argparse
import csv
import json
import math
import os
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biblia_comum as bc  # noqa: E402

COLUNAS = ['avaliador', 'versao', 'id_video', 'hash_video', 'id_plano', 'id_evento', 'id_item', 'inicio_s_inclusivo',
           'fim_s_exclusivo', 'quadro_inicial_base_1', 'quadro_final_inclusivo', 'tipo', 'pessoa_objeto', 'acao_esperada',
           'evidencia_visivel_ou_audivel', 'quantidade_esperada', 'quantidade_observada', 'nota_0_1_2_interrogacao_NA',
           'criterio_de_aceite', 'modo_de_visualizacao', 'duvida', 'parecer_inicial', 'revisor_final', 'decisao_final',
           'fundamento']

# classes de fronteira (F12): corte seco, transição gradual, clarão, giro, mudança interna, sobreposição, indeterminado
CLASSES_CORTE = ('corte_seco', 'transicao_gradual', 'clarao', 'giro', 'mudanca_interna', 'sobreposicao', 'indeterminado',
                 'corte')
NOTAS = ('0', '1', '2', '?', 'NA')
VERSAO_FICHA = 'F12-' + bc.VERSAO


def normalizar(texto):
    """'Transição gradual' -> 'transicao_gradual'."""
    t = unicodedata.normalize('NFKD', str(texto or '')).encode('ascii', 'ignore').decode().strip().lower()
    return '_'.join(t.replace('-', ' ').split())


def eh_corte(tipo):
    return normalizar(tipo) in CLASSES_CORTE


def nota_normal(valor):
    v = str(valor or '').strip()
    if v.upper() == 'NA':
        return 'NA'
    if v in ('?', 'interrogacao'):
        return '?'
    if v in ('0', '1', '2'):
        return v
    if v in ('0.0', '1.0', '2.0', '0,0', '1,0', '2,0'):
        return v[0]
    return '' if v == '' else None


def numero(texto):
    if texto is None or str(texto).strip() == '':
        return None
    return float(str(texto).strip().replace(',', '.'))


def quadro_de_tempo(t, qps):
    """Quadro base 1 que começa em t (com folga numérica para 2.0 × 30 = 59.999…)."""
    return int(math.floor(t * qps + 1e-6)) + 1


# ---------------------------------------------------------------- ficha

def ler_ficha(caminho):
    with open(caminho, encoding='utf-8-sig', newline='') as f:
        linhas = list(csv.DictReader(f, delimiter=';'))
    if linhas and set(COLUNAS) - set(linhas[0].keys()):
        faltam = sorted(set(COLUNAS) - set(linhas[0].keys()))
        raise SystemExit(f'{caminho}: a ficha não tem as colunas {faltam}')
    for n, r in enumerate(linhas, 2):
        ini, fim = numero(r.get('inicio_s_inclusivo')), numero(r.get('fim_s_exclusivo'))
        if ini is not None and fim is not None and fim < ini:
            raise SystemExit(f'{caminho}, linha {n}: fim ({fim}) antes do início ({ini})')
        if nota_normal(r.get('nota_0_1_2_interrogacao_NA')) is None:
            raise SystemExit(f'{caminho}, linha {n}: nota {r.get("nota_0_1_2_interrogacao_NA")!r} fora de 0, 1, 2, ? e NA')
    return linhas


def gravar_ficha(caminho, linhas):
    with open(caminho, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=COLUNAS, delimiter=';')
        w.writeheader()
        for r in linhas:
            w.writerow({c: r.get(c, '') for c in COLUNAS})


def nova_ficha(video, avaliador, saida, eventos=None, id_video=None):
    """Cria a ficha de um avaliador. Os candidatos automáticos ficam FORA da ficha (1ª passagem cega)."""
    h = bc.hash_arquivo(video)
    vid = id_video or os.path.splitext(os.path.basename(video))[0]
    gravar_ficha(saida, [{'avaliador': avaliador, 'versao': VERSAO_FICHA, 'id_video': vid, 'hash_video': h}])
    candidatos = None
    if eventos:
        candidatos = os.path.splitext(saida)[0] + '-candidatos-2a-passagem.csv'
        evs = bc.ler_eventos(eventos)
        bc.gravar_eventos(candidatos, evs)
    bc.gravar_meta(saida, programa='avaliacao_humana.py', versao=bc.versao_do_programa(__file__), video=vid,
                   hash_video=h, avaliador=avaliador, candidatos_2a_passagem=candidatos,
                   regra='1ª passagem cega: não abrir os candidatos antes de terminar a ficha')
    return saida, candidatos


# ---------------------------------------------------------------- cortes

def cortes_da_ficha(linhas, qps, janela=None):
    """[{'quadro', 't', 'classe', 'id'}] das linhas de fronteira, só as que começam dentro de [ini, fim) da janela."""
    out = []
    for r in linhas:
        if not eh_corte(r.get('tipo')):
            continue
        q = numero(r.get('quadro_inicial_base_1'))
        t = numero(r.get('inicio_s_inclusivo'))
        if q is None and t is None:
            continue
        if q is None:
            q = quadro_de_tempo(t, qps)
        if t is None:
            t = (q - 1) / qps
        if janela and not bc.dentro(t, *janela):
            continue
        out.append({'quadro': int(q), 't': t, 'classe': normalizar(r.get('tipo')),
                    'id': r.get('id_evento') or r.get('id_item') or ''})
    return sorted(out, key=lambda c: c['quadro'])


def parear(marcas, refs, tolerancia_quadros):
    """Pareamento único: os pares mais próximos primeiro (empate: o mais cedo). Devolve [(i_marca, i_ref, dist)]."""
    cands = []
    for i, m in enumerate(marcas):
        for j, r in enumerate(refs):
            d = abs(m['quadro'] - r['quadro'])
            if d <= tolerancia_quadros:
                cands.append((d, r['quadro'], m['quadro'], i, j))
    cands.sort()
    usados_m, usados_r, pares = set(), set(), []
    for d, _, _, i, j in cands:
        if i in usados_m or j in usados_r:
            continue
        usados_m.add(i)
        usados_r.add(j)
        pares.append((i, j, d))
    return sorted(pares, key=lambda p: refs[p[1]]['quadro'])


def razao(a, b):
    return 'indefinido' if b == 0 else round(a / b, 4)


def medir_cortes(marcas, refs, qps):
    """Quadro exato e tolerância de 1 quadro, com acertos, falsos alarmes, perdas, precisão e sensibilidade."""
    res = {'marcacoes': len(marcas), 'referencia': len(refs)}
    for nome, tol in (('quadro_exato', 0), ('tolerancia_1_quadro', 1)):
        pares = parear(marcas, refs, tol)
        ac = len(pares)
        difs = [(marcas[i]['quadro'] - refs[j]['quadro']) for i, j, _ in pares]
        bloco = {'acertos': ac, 'falsos_alarmes': len(marcas) - ac, 'perdas': len(refs) - ac,
                 'precisao': razao(ac, len(marcas)), 'sensibilidade': razao(ac, len(refs)),
                 'diferenca_media_quadros': round(sum(difs) / len(difs), 3) if difs else 'indefinido',
                 'diferenca_media_s': round(sum(difs) / len(difs) / qps, 4) if difs else 'indefinido'}
        # concordância por classe entre os pares
        mesma = sum(1 for i, j, _ in pares if marcas[i]['classe'] == refs[j]['classe'])
        bloco['mesma_classe_nos_pares'] = razao(mesma, ac)
        por_classe = {}
        par_ref = {j for _, j, _ in pares}
        par_marca = {i for i, _, _ in pares}
        for j, r in enumerate(refs):
            c = por_classe.setdefault(r['classe'], {'referencia': 0, 'acertos': 0, 'marcacoes': 0, 'acertos_marcacao': 0})
            c['referencia'] += 1
            c['acertos'] += j in par_ref
        for i, m in enumerate(marcas):
            c = por_classe.setdefault(m['classe'], {'referencia': 0, 'acertos': 0, 'marcacoes': 0, 'acertos_marcacao': 0})
            c['marcacoes'] += 1
            c['acertos_marcacao'] += i in par_marca
        for c in por_classe.values():
            c['sensibilidade'] = razao(c['acertos'], c['referencia'])
            c['precisao'] = razao(c['acertos_marcacao'], c['marcacoes'])
        bloco['por_classe'] = por_classe
        bloco['sem_par_marcacao'] = [marcas[i]['quadro'] for i in range(len(marcas)) if i not in par_marca]
        bloco['sem_par_referencia'] = [refs[j]['quadro'] for j in range(len(refs)) if j not in par_ref]
        res[nome] = bloco
    return res


# ---------------------------------------------------------------- notas

def obrigatoria(r):
    return 'obrigat' in normalizar(r.get('tipo')) or 'obrigat' in normalizar(r.get('criterio_de_aceite'))


def nota_efetiva(r):
    """(nota, motivo). Ação obrigatória com quantidade observada ≠ esperada reprova (0), mesmo com nota 2."""
    n = nota_normal(r.get('nota_0_1_2_interrogacao_NA'))
    if obrigatoria(r) and n in ('1', '2'):
        esp, obs = r.get('quantidade_esperada', '').strip(), r.get('quantidade_observada', '').strip()
        if esp:
            if not obs:
                return '?', 'ação obrigatória sem quantidade observada'
            try:
                igual = numero(esp) == numero(obs)
            except ValueError:
                igual = normalizar(esp) == normalizar(obs)
            if not igual:
                return '0', f'quantidade observada {obs} ≠ esperada {esp}: reprova'
    return n, ''


def chave_item(r):
    return r.get('id_item') or r.get('id_evento') or ''


def itens_da_ficha(linhas, janela=None):
    out = {}
    for r in linhas:
        if eh_corte(r.get('tipo')):
            continue
        k = chave_item(r)
        n = nota_normal(r.get('nota_0_1_2_interrogacao_NA'))
        if not k or n == '':
            continue
        t = numero(r.get('inicio_s_inclusivo'))
        if janela and t is not None and not bc.dentro(t, *janela):
            continue
        nef, motivo = nota_efetiva(r)
        out[k] = {'nota': n, 'nota_efetiva': nef, 'motivo': motivo, 'obrigatoria': obrigatoria(r), 'linha': r}
    return out


def kappa_quadratico(pares):
    """Kappa ponderado (pesos quadráticos) para notas 0, 1, 2. Sem variação nas margens = 'indefinido'."""
    pares = [(int(a), int(b)) for a, b in pares if a in ('0', '1', '2') and b in ('0', '1', '2')]
    n = len(pares)
    if n < 2:
        return 'indefinido (amostra < 2)'
    k = 3
    obs = [[0] * k for _ in range(k)]
    for a, b in pares:
        obs[a][b] += 1
    lin = [sum(obs[i]) for i in range(k)]
    col = [sum(obs[i][j] for i in range(k)) for j in range(k)]
    w = [[(i - j) ** 2 / (k - 1) ** 2 for j in range(k)] for i in range(k)]
    o = sum(w[i][j] * obs[i][j] for i in range(k) for j in range(k)) / n
    e = sum(w[i][j] * lin[i] * col[j] for i in range(k) for j in range(k)) / (n * n)
    if e == 0:
        return 'indefinido (sem variação)'
    return round(1 - o / e, 4)


def comparar_notas(itens_a, itens_b):
    matriz = {a: {b: 0 for b in NOTAS} for a in NOTAS}
    pares, criticas, reprovadas = [], [], []
    for k in sorted(set(itens_a) | set(itens_b)):
        a, b = itens_a.get(k), itens_b.get(k)
        for lado, it in (('A', a), ('B', b)):
            if it and it['motivo']:
                reprovadas.append({'item': k, 'avaliador': lado, 'nota': it['nota'], 'nota_efetiva': it['nota_efetiva'],
                                   'motivo': it['motivo']})
        if a is None or b is None:
            so = a or b
            if so['obrigatoria']:
                criticas.append({'item': k, 'motivo': f'só o avaliador {"A" if a else "B"} avaliou uma ação obrigatória'})
            continue
        na, nb = a['nota_efetiva'], b['nota_efetiva']
        matriz[na][nb] += 1
        pares.append((na, nb))
        if na == nb:
            continue
        critica = a['obrigatoria'] or b['obrigatoria'] or {na, nb} == {'0', '2'} or '?' in (na, nb)
        if critica:
            criticas.append({'item': k, 'nota_A': na, 'nota_B': nb, 'motivo': 'divergência em ação obrigatória'
                             if (a['obrigatoria'] or b['obrigatoria']) else 'divergência 0 × 2 ou dúvida'})
    conta = lambda itens, v: sum(1 for i in itens.values() if i['nota_efetiva'] == v)  # noqa: E731
    return {'itens_pareados': len(pares), 'concordancia_exata': razao(sum(1 for a, b in pares if a == b), len(pares)),
            'matriz_A_linhas_B_colunas': matriz, 'kappa_ponderado_quadratico': kappa_quadratico(pares),
            'interrogacao': {'A': conta(itens_a, '?'), 'B': conta(itens_b, '?')},
            'NA': {'A': conta(itens_a, 'NA'), 'B': conta(itens_b, 'NA')},
            'reprovadas_por_quantidade': reprovadas, 'divergencias_criticas': criticas}


def comparar(ficha_a, ficha_b, qps=30, janela=None):
    la, lb = ler_ficha(ficha_a), ler_ficha(ficha_b)
    ha = {r['hash_video'] for r in la if r.get('hash_video')}
    hb = {r['hash_video'] for r in lb if r.get('hash_video')}
    aviso = None
    if ha and hb and ha != hb:
        aviso = 'as duas fichas têm hash de vídeo diferente: não são o mesmo arquivo'
    cortes = medir_cortes(cortes_da_ficha(la, qps, janela), cortes_da_ficha(lb, qps, janela), qps)
    notas = comparar_notas(itens_da_ficha(la, janela), itens_da_ficha(lb, janela))
    criticas = list(notas['divergencias_criticas'])
    tol = cortes['tolerancia_1_quadro']
    for q in tol['sem_par_marcacao']:
        criticas.append({'item': f'corte no quadro {q}', 'motivo': 'só A marcou (nem com 1 quadro de tolerância)'})
    for q in tol['sem_par_referencia']:
        criticas.append({'item': f'corte no quadro {q}', 'motivo': 'só B marcou (nem com 1 quadro de tolerância)'})
    return {'ficha_A': ficha_a, 'ficha_B_referencia': ficha_b, 'qps': qps, 'janela': janela, 'aviso': aviso,
            'cortes': cortes, 'notas': notas, 'para_o_3o_revisor': criticas}


def detector(ficha_ref, eventos_csv, qps=30, estado='retido', janela=None):
    refs = cortes_da_ficha(ler_ficha(ficha_ref), qps, janela)
    marcas = []
    for e in bc.ler_eventos(eventos_csv):
        if estado == 'retido' and e['estado'] != 'retido':
            continue
        if estado == 'validado' and not e['validado']:
            continue
        if janela and not bc.dentro(e['t'], *janela):
            continue
        marcas.append({'quadro': e['quadro'] + 1, 't': e['t'], 'classe': normalizar(e.get('classe', 'candidato')),
                       'id': ''})
    return {'ficha_referencia': ficha_ref, 'eventos': eventos_csv, 'estado': estado, 'qps': qps, 'janela': janela,
            'cortes': medir_cortes(marcas, refs, qps)}


# ---------------------------------------------------------------- saída

def imprimir_cortes(c):
    print(f"cortes: {c['marcacoes']} marcações, {c['referencia']} na referência")
    for nome in ('quadro_exato', 'tolerancia_1_quadro'):
        b = c[nome]
        print(f"  {nome}: acertos {b['acertos']}, falsos alarmes {b['falsos_alarmes']}, perdas {b['perdas']}, "
              f"precisão {b['precisao']}, sensibilidade {b['sensibilidade']}, mesma classe {b['mesma_classe_nos_pares']}")
        for cl, v in sorted(b['por_classe'].items()):
            print(f"    {cl}: ref {v['referencia']} (sens. {v['sensibilidade']}), marc. {v['marcacoes']} "
                  f"(prec. {v['precisao']})")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('nova-ficha')
    n.add_argument('video')
    n.add_argument('avaliador')
    n.add_argument('saida')
    n.add_argument('--eventos')
    n.add_argument('--id-video')
    for nome in ('comparar', 'detector'):
        p = sub.add_parser(nome)
        p.add_argument('a')
        p.add_argument('b')
        p.add_argument('--qps', type=float, default=30)
        p.add_argument('--janela', nargs=2, type=float, metavar=('INI', 'FIM'))
        p.add_argument('--saida')
        if nome == 'detector':
            p.add_argument('--estado', choices=bc.ESTADOS, default='retido')
    a = ap.parse_args(argv)
    if a.cmd == 'nova-ficha':
        ficha, cand = nova_ficha(a.video, a.avaliador, a.saida, a.eventos, a.id_video)
        print('ficha:', ficha)
        if cand:
            print('candidatos guardados à parte (abrir só na 2ª passagem):', cand)
        return 0
    janela = tuple(a.janela) if a.janela else None
    if a.cmd == 'comparar':
        r = comparar(a.a, a.b, a.qps, janela)
        if r['aviso']:
            print('AVISO:', r['aviso'])
        imprimir_cortes(r['cortes'])
        nt = r['notas']
        print(f"notas: {nt['itens_pareados']} itens nas duas fichas, concordância {nt['concordancia_exata']}, "
              f"kappa ponderado {nt['kappa_ponderado_quadratico']}, ? A/B {nt['interrogacao']['A']}/"
              f"{nt['interrogacao']['B']}, NA A/B {nt['NA']['A']}/{nt['NA']['B']}")
        for x in nt['reprovadas_por_quantidade']:
            print(f"  reprovada: {x['item']} ({x['avaliador']}): {x['motivo']}")
        print(f"para o 3º revisor: {len(r['para_o_3o_revisor'])}")
        for x in r['para_o_3o_revisor']:
            print('  -', x)
    else:
        r = detector(a.a, a.b, a.qps, a.estado, janela)
        imprimir_cortes(r['cortes'])
    if a.saida:
        with open(a.saida, 'w', encoding='utf-8') as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        print('gravado em', a.saida)
    return 0


if __name__ == '__main__':
    sys.exit(main())
