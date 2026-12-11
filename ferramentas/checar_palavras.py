"""Confere, antes de montar, se toda palavra de ação, troca, texto e camada cai no corte certo da linha
(com o "divide", o que está no primeiro corte tem que vir antes da palavra da divisão). Uso:
    python3 -I ferramentas/checar_palavras.py producao/shorts/<nome>/short.json
Sem saída = tudo certo; cada problema sai numa linha (o montar_teste.py pararia nele)."""
import json, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import cenas_para_montagem as c
cfg = json.load(open(sys.argv[1]))
linhas = c.ler_linhas(open(cfg['roteiro']).read())
import os
arq = os.path.join(os.path.dirname(sys.argv[1]), cfg['cenas'], '01-inteira.jsonl')
minimo = cfg.get('dividir_a_partir_de')
for t in open(arq):
    cena = json.loads(t); n = cena['linha']; txt = linhas[n-1]['narracao']
    if 'divide' not in cena and minimo:
        cena = c.dividir_sozinho(cena, txt, minimo)
    k = c.posicao(txt, cena['divide']['em'], 1) if 'divide' in cena else 10**6
    def palavras(parte):
        out = []
        for q in parte.get('quem', []):
            for a in q.get('acao', []):
                w = a[2] if a[0] in ('anda','sai') and len(a) > 2 else (a[1] if a[0] not in ('anda','sai') and len(a) > 1 else 0)
                if isinstance(w, str): out.append(w)
            for tr in q.get('troca', []):
                if isinstance(tr[0], str): out.append(tr[0])
        for x in parte.get('texto', []) + parte.get('camadas', []):
            if isinstance(x.get('quando'), str): out.append(x['quando'])
        return out
    for w in palavras(cena):
        p = c.posicao(txt, w)
        if p is None or p >= k: print(n, 'parte 1:', w, '|', txt, '| divide em', cena.get('divide', {}).get('em'))
    if 'divide' in cena:
        for w in palavras(cena['divide']['depois']):
            p = c.posicao(txt, w, k)
            if p is None: print(n, 'parte 2:', w, '|', txt)
