# Uso: python3 -I ferramentas/guia_narracao.py DICAS.json
#
# Escreve o texto de uma parte do roteiro nos arquivos do guia de narração (o .md e a página
# .html), entre as marcas <!-- texto:inicio --> e <!-- texto:fim -->. O resto dos arquivos fica
# como está. Para cada bloco do roteiro, o guia mostra:
# - o tempo de fala na meta de 7 sílabas por segundo, a velocidade medida no Custki;
# - a faixa de tempo que o cronômetro da página chama de "no ponto" (de 6,0 a 7,6 sílabas por
#   segundo, contando as respirações);
# - a nota de como falar o bloco;
# - as palavras candidatas a destaque: as da "Legenda em vermelho" do bloco e as de exagero e de
#   negação (não, nunca, todo, tudo, inteiro, única, muito, você...), as que o Custki mais destaca;
# - a dica de voz de cada fala de personagem.
#
# DICAS.json (os caminhos são relativos à raiz do repositório):
#   {"roteiro": "roteiros/01-zero-vira-zumbi/roteiro.md", "parte": "Parte 1",
#    "md": "producao/voz/guia-de-narracao.md", "html": "producao/voz/guia-de-narracao.html",
#    "notas": ["como falar o bloco 1", "como falar o bloco 2", ...],
#    "falas": [["trecho de uma linha", "dica de voz"], ...]}
# Cada bloco da parte precisa de uma nota, e cada trecho de "falas" precisa aparecer numa linha.
import argparse
import html
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from medir_voz import silabas  # noqa: E402
from roteiro_medir import ler_linhas, palavras  # noqa: E402

META = 7.0              # sílabas por segundo de fala (Custki: 6,99 no vídeo todo)
NO_PONTO = (6.0, 7.6)   # sílabas por segundo no cronômetro, que conta também as respirações
EXAGERO = ['não', 'nunca', 'ninguém', 'nada', 'nenhum', 'nenhuma', 'todo', 'toda', 'todos', 'todas',
           'tudo', 'inteiro', 'inteira', 'único', 'única', 'muito', 'muita', 'muitos', 'muitas',
           'você', 'vocês', 'mais', 'maior', 'sempre', 'só']
INICIO, FIM = '<!-- texto:inicio -->', '<!-- texto:fim -->'


def legendas(texto):
    """{bloco: [palavras]}: a linha "Legenda em vermelho:" de cada bloco (### ...) do roteiro."""
    saida = {}
    for m in re.finditer(r'^### (.+?)\n(.*?)(?=^##|\Z)', texto, re.S | re.M):
        achou = re.search(r'Legenda em vermelho:(.*?)\.\s*(?:\n|$)', m.group(2), re.S)
        if achou:
            saida[m.group(1).strip()] = [w.strip() for w in achou.group(1).replace('\n', ' ').split(',')
                                         if w.strip()]
    return saida


def marcar(frase, chaves):
    """A frase em pedaços [(texto, destaque)]. Uma chave só conta como palavra inteira, sem
    diferença entre maiúsculas e minúsculas ("zumbi" não marca "zumbis")."""
    if not chaves:
        return [(frase, False)]
    padrao = '|'.join(sorted((re.escape(c) for c in chaves), key=len, reverse=True))
    rx = re.compile(r'(?<![\w-])(' + padrao + r')(?![\w-])', re.I)
    pedacos, i = [], 0
    for m in rx.finditer(frase):
        if m.start() > i:
            pedacos.append((frase[i:m.start()], False))
        pedacos.append((m.group(0), True))
        i = m.end()
    if i < len(frase):
        pedacos.append((frase[i:], False))
    return pedacos


def duracao(s):
    s = int(round(s))
    return f'{s} s' if s < 60 else f'{s // 60} min {s % 60:02d} s'


def montar(texto, dicas):
    """Os blocos da parte, com as medidas, a nota e as frases marcadas."""
    leg = legendas(texto)
    blocos = []
    for x in ler_linhas(texto):
        if x['parte'].split(' · ')[0].strip() != dicas['parte']:
            continue
        if not blocos or blocos[-1]['titulo'] != x['bloco']:
            tempo, _, nome = x['bloco'].partition(' · ')
            blocos.append({'titulo': x['bloco'], 'tempo': tempo, 'nome': nome or tempo,
                           'chaves': leg.get(x['bloco'], []), 'linhas': []})
        blocos[-1]['linhas'].append(x['narracao'])
    if not blocos:
        raise SystemExit(f'nenhum bloco na parte "{dicas["parte"]}" do roteiro')
    if len(dicas['notas']) != len(blocos):
        raise SystemExit(f'a parte tem {len(blocos)} blocos e o DICAS.json tem {len(dicas["notas"])} notas')
    usadas = set()
    for b, nota in zip(blocos, dicas['notas']):
        texto_bloco = ' '.join(b['linhas'])
        b['nota'] = nota
        b['silabas'] = silabas(texto_bloco)
        b['palavras'] = palavras(texto_bloco)
        b['meta_s'] = b['silabas'] / META
        b['faixa'] = (b['silabas'] / NO_PONTO[1], b['silabas'] / NO_PONTO[0])
        b['frases'] = []
        for linha in b['linhas']:
            achadas = [(t, d) for t, d in dicas['falas'] if t in linha]
            usadas.update(t for t, _ in achadas)
            b['frases'].append({'pedacos': marcar(linha, b['chaves'] + EXAGERO),
                                'dica': achadas[0][1] if achadas else ''})
    faltam = [t for t, _ in dicas['falas'] if t not in usadas]
    if faltam:
        raise SystemExit(f'trechos de "falas" que não aparecem no texto: {faltam}')
    return blocos


def resumo_do_bloco(b):
    return (f"Meta: {duracao(b['meta_s'])} de fala ({b['palavras']} palavras). No cronômetro, de "
            f"{duracao(b['faixa'][0])} a {duracao(b['faixa'][1])} fica no ponto. Começa em {b['tempo']} no vídeo.")


def em_md(blocos):
    saida = []
    for k, b in enumerate(blocos, 1):
        saida += [f"### Bloco {k}: {b['nome']}", '', resumo_do_bloco(b), '', b['nota'], '']
        for n, f in enumerate(b['frases'], 1):
            frase = ''.join(f'**{t}**' if d else t for t, d in f['pedacos'])
            saida.append(f'{n}. {frase}' + (f"  \n   _{f['dica']}_" if f['dica'] else ''))
        saida.append('')
    return '\n'.join(saida)


def em_html(blocos):
    e = html.escape
    saida = []
    for k, b in enumerate(blocos, 1):
        itens = []
        for f in b['frases']:
            frase = ''.join(f'<b class="k">{e(t)}</b>' if d else e(t) for t, d in f['pedacos'])
            dica = f'<span class="dica">{e(f["dica"])}</span>' if f['dica'] else ''
            classe = ' class="fala"' if f['dica'] else ''
            itens.append(f'<li{classe}><span class="frase">{frase}</span>{dica}</li>')
        saida.append(
            f'<article class="bloco" id="bloco-{k}">\n'
            f'<header class="bloco-top">\n'
            f'<h3><span class="n">{k}</span>{e(b["nome"])}</h3>\n'
            f'<p class="meta">{e(resumo_do_bloco(b))}</p>\n'
            f'<div class="crono" data-silabas="{b["silabas"]}" data-de="{NO_PONTO[0]}" data-ate="{NO_PONTO[1]}">'
            f'<button type="button" aria-pressed="false">Cronometrar</button>'
            f'<output aria-live="polite">Aperte e leia o bloco em voz alta.</output></div>\n'
            f'<label class="feito"><input type="checkbox" id="feito-{k}"> Gravado</label>\n'
            f'</header>\n'
            f'<p class="nota">{e(b["nota"])}</p>\n'
            f'<ol class="linhas">\n' + '\n'.join(itens) + '\n</ol>\n'
            f'</article>')
    return '\n'.join(saida)


def atualizar(arq, novo):
    """Troca o que está entre as marcas INICIO e FIM do arquivo por `novo`."""
    with open(arq, encoding='utf-8') as f:
        s = f.read()
    a, b = s.find(INICIO), s.find(FIM)
    if a < 0 or b < a:
        raise SystemExit(f'{arq}: faltam as marcas {INICIO} e {FIM}')
    s = s[:a + len(INICIO)] + '\n' + novo.strip('\n') + '\n' + s[b:]
    with open(arq, 'w', encoding='utf-8') as f:
        f.write(s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dicas')
    a = ap.parse_args()
    with open(a.dicas, encoding='utf-8') as f:
        dicas = json.load(f)
    with open(os.path.join(RAIZ, dicas['roteiro']), encoding='utf-8') as f:
        blocos = montar(f.read(), dicas)
    atualizar(os.path.join(RAIZ, dicas['md']), em_md(blocos))
    atualizar(os.path.join(RAIZ, dicas['html']), em_html(blocos))
    for k, b in enumerate(blocos, 1):
        marcadas = sum(1 for f in b['frases'] if any(d for _, d in f['pedacos']))
        print(f"bloco {k}, {b['nome']}: {len(b['frases'])} linhas, {b['palavras']} palavras, meta "
              f"{duracao(b['meta_s'])}; {marcadas} linhas com destaque")


if __name__ == '__main__':
    main()
