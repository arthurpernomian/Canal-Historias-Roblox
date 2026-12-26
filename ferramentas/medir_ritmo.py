"""Mede o ritmo da montagem de um vídeo, de um esboço ou de uma ficha de planos (criado em 26/12/2026).

[usuário, 26/12/2026]: "Como você vai entender a dinâmica das montagens e ajustar o ritmo de acordo com o vídeo?"; "use os 17 a 26";
"Criar os dois" (este programa e a coluna Função na ficha de planos).

O que mede (as mesmas contas de `analises/10-formatos/ritmo-da-montagem.md`, feitas nas 41 referências):
- cortes por minuto (60 × cortes ÷ segundos) e plano mediano;
- quantos cortes caem a até 0,3 s do fim de uma frase, comparado com o que cairia ao acaso (a fração do vídeo coberta pelas janelas de
  ±0,3 s em volta dos fins de frase);
- a variação da duração dos planos (desvio ÷ média), os planos curtos (< 0,8 s) e longos (> 3 s);
- o plano mediano em cada quinto do vídeo (se acelera ou não no fim);
- com a ficha, os cortes que caem no MEIO de uma frase em plano que não é rajada (função "detalhe" ou "reação"): a lista para conferir.

Só os cortes por minuto do formato em uso são regra do usuário (terror com virada: 17 a 26). O resto é referência medida: fora dela
vira AVISO, não reprovação.

Uso:
  python3 -I ferramentas/medir_ritmo.py --fala FALA.json --ficha roteiros/<pasta>/planos.md [--formato terror-com-virada]
  python3 -I ferramentas/medir_ritmo.py --fala FALA.json --eventos VIDEO-planos-eventos.csv --video VIDEO.mp4
  opções: --duracao S (senão: fim do último plano, duração do vídeo ou fim da fala), --saida RITMO.json
Sai com código 1 se a regra do usuário (cortes por minuto) não for cumprida.
"""
import argparse
import bisect
import json
import os
import re
import statistics as st
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biblia_comum as bc  # noqa: E402

TOL_FRASE = 0.3
CURTO, LONGO = 0.8, 3.0
FUNCOES = ('regra', 'reação', 'detalhe', 'explicação', 'caso', 'pista', 'escada', 'ponto-baixo', 'virada', 'eco', 'respiro')
RAJADA = ('detalhe', 'reação')

# Regra do usuário (cortes por minuto) e referência medida em ritmo-da-montagem.md (o resto).
ALVOS = {
    'terror-com-virada': {'cortes_por_min': [17, 26], 'regra': 'usuário, 26/12/2026: "use os 17 a 26"',
                          'ref_fim_de_frase_pct': 56, 'ref_variacao': 0.72, 'ref_curtos_pct': 11, 'ref_longos_pct': 16},
    'desigualdade-heroi-excecao': {'cortes_por_min': None, 'ref_fim_de_frase_pct': 63, 'ref_variacao': 0.75,
                                   'ref_curtos_pct': 19, 'ref_longos_pct': 13},
    'aventura-sobrevivencia': {'cortes_por_min': None, 'ref_fim_de_frase_pct': 65, 'ref_variacao': 0.73,
                               'ref_curtos_pct': 5, 'ref_longos_pct': 29},
    'comedia-meme': {'cortes_por_min': None, 'ref_fim_de_frase_pct': 40, 'ref_variacao': 0.68,
                     'ref_curtos_pct': 10, 'ref_longos_pct': 19},
}


def _num(x):
    return float(x.strip().replace(',', '.'))


def ler_ficha(caminho):
    """Planos da ficha (tabela Markdown com a coluna "Tempo (s)" no formato "ini–fim"; coluna "Função" opcional).

    Devolve [{'id', 'ini', 'fim', 'funcao'}]. Para se não achar a coluna de tempo ou se um tempo não fechar.
    """
    linhas = [l.strip() for l in open(caminho, encoding='utf-8') if l.strip().startswith('|')]
    cab = None
    planos = []
    for l in linhas:
        cel = [c.strip() for c in l.strip('|').split('|')]
        if cab is None:
            if any(c.lower().startswith('tempo') for c in cel):
                cab = [c.lower() for c in cel]
            continue
        if set(''.join(cel)) <= set('-: '):
            continue
        it = next(i for i, c in enumerate(cab) if c.startswith('tempo'))
        m = re.match(r'\s*([\d.,]+)\s*[–—-]\s*([\d.,]+)', cel[it] if it < len(cel) else '')
        if not m:
            continue
        ini, fim = _num(m.group(1)), _num(m.group(2))
        if fim <= ini:
            raise SystemExit(f'{caminho}: plano "{cel[0]}" com tempo {cel[it]} (fim antes do início)')
        funcao = ''
        for i, c in enumerate(cab):
            if c.startswith('função') or c.startswith('funcao'):
                funcao = cel[i].lower() if i < len(cel) else ''
        planos.append({'id': cel[0], 'ini': ini, 'fim': fim, 'funcao': funcao})
    if cab is None:
        raise SystemExit(f'{caminho}: não achei a coluna "Tempo (s)"')
    if not planos:
        raise SystemExit(f'{caminho}: nenhum plano com tempo "ini–fim"')
    planos.sort(key=lambda p: p['ini'])
    return planos


def duracao_video(video):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def fins_de_frase(fala):
    return sorted(p['fim'] for p in fala if p['palavra'].rstrip('"»”\')').endswith(('.', '!', '?', '…')))


def perto(t, lista, tol):
    i = bisect.bisect_left(lista, t)
    return any(abs(t - lista[j]) <= tol for j in (i - 1, i) if 0 <= j < len(lista))


def acaso(fins, dur, tol):
    """Fração do vídeo a até `tol` de um fim de frase: a chance de um corte ao acaso cair perto de um."""
    jan = bc.uniao_intervalos([(max(0, f - tol), min(dur, f + tol)) for f in fins])
    return sum(b - a for a, b in jan) / dur if dur > 0 else None


def dentro_de_frase(t, fala, fins, tol):
    """O corte cai enquanto uma frase ainda está sendo dita (há palavra antes e depois, sem fim de frase perto)."""
    if perto(t, fins, tol):
        return False
    antes = [p for p in fala if p['fim'] <= t + 1e-6]
    depois = [p for p in fala if p['ini'] >= t - 1e-6]
    if not antes or not depois:
        return False
    return not antes[-1]['palavra'].rstrip('"»”\')').endswith(('.', '!', '?', '…'))


def medir(cortes, dur, fala, planos=None, formato=None):
    """cortes: tempos dos cortes (sem o 0). planos: da ficha, para as funções. Devolve o dicionário de resultado."""
    cortes = sorted(t for t in cortes if 0 < t < dur)
    bordas = [0.0] + cortes + [dur]
    durs = [b - a for a, b in zip(bordas, bordas[1:]) if b > a]
    fins = fins_de_frase(fala)
    no_fim = [perto(t, fins, TOL_FRASE) for t in cortes]
    quintos = [[] for _ in range(5)]
    for a, d in zip(bordas, durs):
        quintos[min(4, int(a / dur * 5))].append(d)
    r = {
        'duracao_s': round(dur, 2), 'planos': len(durs), 'cortes': len(cortes),
        'cortes_por_min': round(bc.taxa_por_minuto(len(cortes), dur), 1),
        'plano_mediano_s': round(st.median(durs), 2), 'plano_mais_longo_s': round(max(durs), 2),
        'fim_de_frase_pct': round(100 * sum(no_fim) / len(no_fim), 1) if no_fim else None,
        'fim_de_frase_ao_acaso_pct': None if not fins else round(100 * acaso(fins, dur, TOL_FRASE), 1),
        'variacao': round(st.pstdev(durs) / st.mean(durs), 2) if len(durs) > 1 else None,
        'curtos_pct': round(100 * sum(d < CURTO for d in durs) / len(durs), 1),
        'longos_pct': round(100 * sum(d > LONGO for d in durs) / len(durs), 1),
        'plano_mediano_por_quinto_s': [round(st.median(q), 2) if q else None for q in quintos],
        'frases': len(fins),
    }
    if planos is not None:
        sem_funcao = [p['id'] for p in planos if not p['funcao']]
        funcao_invalida = [f"{p['id']}: {p['funcao']}" for p in planos if p['funcao'] and p['funcao'] not in FUNCOES]
        meio = []
        for p in planos[1:]:
            if dentro_de_frase(p['ini'], fala, fins, TOL_FRASE) and p['funcao'] not in RAJADA:
                meio.append(f"{p['id']} ({p['ini']:.2f} s, função: {p['funcao'] or 'sem função'})")
        r.update({'planos_sem_funcao': sem_funcao, 'funcao_invalida': funcao_invalida,
                  'corte_no_meio_da_frase_fora_de_rajada': meio})
    avisos, falhas = [], []
    alvo = ALVOS.get(formato) if formato else None
    if alvo:
        faixa = alvo.get('cortes_por_min')
        if faixa and not (faixa[0] <= r['cortes_por_min'] <= faixa[1]):
            precisa = [round(faixa[0] * dur / 60), round(faixa[1] * dur / 60)]
            falhas.append(f"{r['cortes_por_min']} cortes por minuto, fora de {faixa[0]} a {faixa[1]} ({alvo['regra']}); "
                          f"em {dur:.0f} s são de {precisa[0]} a {precisa[1]} cortes, e há {len(cortes)}")
        if r['fim_de_frase_pct'] is not None and r['fim_de_frase_pct'] < alvo['ref_fim_de_frase_pct'] - 15:
            avisos.append(f"só {r['fim_de_frase_pct']}% dos cortes no fim de frase (referência {alvo['ref_fim_de_frase_pct']}%)")
        if r['variacao'] is not None and r['variacao'] < alvo['ref_variacao'] - 0.25:
            avisos.append(f"planos muito iguais: variação {r['variacao']} (referência {alvo['ref_variacao']})")
        if r['longos_pct'] > alvo['ref_longos_pct'] + 20:
            avisos.append(f"{r['longos_pct']}% de planos com mais de 3 s (referência {alvo['ref_longos_pct']}%): conferir se a câmera anda")
    if planos is not None:
        if r['planos_sem_funcao']:
            avisos.append(f"{len(r['planos_sem_funcao'])} planos sem a coluna Função preenchida")
        if r['funcao_invalida']:
            avisos.append('função fora da lista: ' + '; '.join(r['funcao_invalida']))
        if r['corte_no_meio_da_frase_fora_de_rajada']:
            avisos.append(f"{len(r['corte_no_meio_da_frase_fora_de_rajada'])} cortes no meio da frase fora de rajada")
    r['formato'] = formato
    r['avisos'] = avisos
    r['falhas'] = falhas
    return r


def principal():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fala', required=True)
    ap.add_argument('--ficha')
    ap.add_argument('--eventos', help='CSV de cortes do quadro_a_quadro.py --planos (usa os retidos)')
    ap.add_argument('--video', help='para a duração, quando vier --eventos')
    ap.add_argument('--duracao', type=float)
    ap.add_argument('--formato', choices=sorted(ALVOS))
    ap.add_argument('--saida')
    a = ap.parse_args()
    if bool(a.ficha) == bool(a.eventos):
        raise SystemExit('use --ficha OU --eventos')
    fala = bc.carregar_fala(a.fala)
    planos = None
    if a.ficha:
        planos = ler_ficha(a.ficha)
        cortes = [p['ini'] for p in planos[1:]]
        dur = a.duracao or planos[-1]['fim']
    else:
        ev = bc.ler_eventos(a.eventos)
        cortes = [e['t'] for e in ev if e['estado'] == 'retido']
        dur = a.duracao or (duracao_video(a.video) if a.video else (fala[-1]['fim'] if fala else None))
    if not dur:
        raise SystemExit('sem duração: use --duracao ou --video')
    r = medir(cortes, dur, fala, planos, a.formato)
    r['fonte'] = a.ficha or a.eventos
    if a.saida:
        json.dump(r, open(a.saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in r.items():
        if k not in ('avisos', 'falhas', 'corte_no_meio_da_frase_fora_de_rajada', 'planos_sem_funcao', 'funcao_invalida'):
            print(f'{k}: {v}')
    for x in r.get('corte_no_meio_da_frase_fora_de_rajada', []):
        print('  corte no meio da frase:', x)
    for x in r['avisos']:
        print('AVISO:', x)
    for x in r['falhas']:
        print('FALHA:', x)
    sys.exit(1 if r['falhas'] else 0)


if __name__ == '__main__':
    principal()
