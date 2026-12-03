# Monta a biblioteca visual (cerebro/biblioteca/biblioteca-visual.html): a página com os temas, o Kromo,
# os personagens, os cenários, os objetos, os materiais, os movimentos, os planos-tipo, as curvas e as cores,
# com os montadores de prompt, de personagem e de cena. A página é o modelo
# ferramentas/biblioteca_visual_modelo.html com os dados dentro; os dados vêm das fontes únicas:
#   cerebro/biblioteca/biblioteca.json  (o índice da biblioteca)
#   cerebro/prompt.md                   (os blocos de estilo, os modelos, o pedido de vídeo novo, os erros)
#   cerebro/regras.md                   (a lista de conferir, parte 7)
#   cerebro/chatgpt/pedidos.md          (os pedidos A1 a A4 das expressões que faltam)
#   ferramentas/movimento.py            (as curvas e os padrões dos movimentos, para a prévia)
#   ferramentas/montar_teste.py         (o obturador do desfoque de movimento)
#   ferramentas/catalogo_movimentos.py  (a peça e o enquadramento de cada demonstração)
# As imagens não vão dentro da página: ela aponta para cerebro/assets/ e para as pranchas e o vídeo
# de cerebro/biblioteca/. Refaça sempre que uma dessas fontes mudar.
#
# Uso: python3 -I ferramentas/biblioteca_visual.py [--saida ARQUIVO] [--assets CAMINHO]
# --assets é o caminho de cerebro/assets visto da página (padrão: calculado a partir de --saida).
# Para publicar a página com os arquivos ao lado, use --assets assets.
import argparse
import glob
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CEREBRO = os.path.join(RAIZ, 'cerebro')
BIBLIOTECA = os.path.join(CEREBRO, 'biblioteca')
ASSETS = os.path.join(CEREBRO, 'assets')
sys.path.insert(0, AQUI)
from movimento import CURVAS, PADROES, VARIAS_CHAVES, bezier, curva  # noqa: E402

AMOSTRAS = 121
PRANCHAS = [
    ('kromo-expressoes.jpg', 'As expressões prontas do Kromo, com o nome de cada peça'),
    ('kromo-poses.jpg', 'As poses do Kromo, com o nome de cada peça'),
    ('temas.jpg', 'Os temas: a paleta e a linha de cada um'),
    ('cenarios.jpg', 'Os cenários e as cenas que já existem'),
    ('curvas.jpg', 'As curvas de animação'),
    ('movimentos-1.jpg', 'Os movimentos, quadro a quadro (1 de 3)'),
    ('movimentos-2.jpg', 'Os movimentos, quadro a quadro (2 de 3)'),
    ('movimentos-3.jpg', 'Os movimentos, quadro a quadro (3 de 3)'),
]


def ler(caminho):
    with open(caminho, encoding='utf-8') as f:
        return f.read()


def curvas_amostradas():
    nomes = list(CURVAS) + list(VARIAS_CHAVES) + ['elástico']
    return {nome: [round(bezier(curva(nome), i / (AMOSTRAS - 1)), 4) for i in range(AMOSTRAS)]
            for nome in nomes}


def blocos_e_modelos(texto):
    """Os blocos de estilo e os modelos de prompt.md, pelos marcadores
    <!-- bloco: id --> e <!-- modelo: id; estilo: bloco -->, cada um seguido de um bloco ```.
    O nome do modelo é o título ### que vem antes, sem o que está entre parênteses."""
    blocos, modelos, titulo = {}, [], ''
    linhas = texto.split('\n')
    i = 0
    while i < len(linhas):
        ln = linhas[i]
        if ln.startswith('### '):
            titulo = re.sub(r'\s*\(.*?\)\s*$', '', ln[4:]).strip()
        m = re.match(r'<!-- (bloco|modelo): ([\w-]+)(?:; estilo: ([\w-]+))? -->$', ln.strip())
        if m:
            j = i + 1
            while not linhas[j].startswith('```'):
                j += 1
            k = j + 1
            while not linhas[k].startswith('```'):
                k += 1
            corpo = '\n'.join(linhas[j + 1:k])
            if m.group(1) == 'bloco':
                blocos[m.group(2)] = corpo
            else:
                estilo = m.group(3)
                modelos.append({'id': m.group(2), 'nome': titulo,
                                'estilo': None if estilo in (None, 'nenhum') else estilo, 'texto': corpo})
            i = k
        i += 1
    return blocos, modelos


def prompt_mestre(texto):
    m = re.search(r'```\n(Ideia nova: \[A IDEIA\]\. Siga[^\n]*)\n```', texto)
    if not m:
        raise SystemExit('cerebro/prompt.md: não achei o pedido completo ("Ideia nova: [A IDEIA]. Siga...")')
    return m.group(1)


def erros_do_chatgpt(texto):
    """A tabela "Quando o ChatGPT erra" (parte 5 de prompt.md)."""
    parte = texto.split('## 5.', 1)[1].split('\n## ', 1)[0]
    return [[a.strip(), b.strip()] for a, b in re.findall(r'^\| (?!Aconteceu|---)(.+?) \| (.+?) \|$', parte, re.M)]


def conferencia(texto):
    """As perguntas da parte 7 de regras.md."""
    parte = texto.split('## 7.', 1)[1].split('\n## ', 1)[0]
    itens = re.findall(r'^\d+\. (.+?)(?=\n\d+\. |\Z)', parte, re.M | re.S)
    return [re.sub(r'\s+', ' ', i).strip() for i in itens]


def pedidos_a(texto):
    """Os pedidos A1 a A4 de cerebro/chatgpt/pedidos.md: título, nome do arquivo e o texto para colar."""
    saida = {}
    for m in re.finditer(r'### (A\d): ([^\n]*)\n\nNome do arquivo: `([^`]+)`\n\n```\n(.*?)\n```', texto, re.S):
        saida[m.group(1)] = {'titulo': m.group(2), 'arquivo': m.group(3), 'texto': m.group(4)}
    return saida


def obturador():
    m = re.search(r'^OBTURADOR = ([\d.]+)', ler(os.path.join(AQUI, 'montar_teste.py')), re.M)
    return float(m.group(1)) if m else 0.32


def palco_das_demos(bib):
    """Para cada movimento ou câmera com demonstração no catalogo_movimentos.py: a peça e o
    enquadramento usados lá, para o "Ver no palco" mostrar o movimento do mesmo jeito."""
    import catalogo_movimentos as cm
    por_titulo = {d[0]: d[3] for d in cm.DEMOS}
    saida = {}
    for mv in bib['movimentos'] + bib['camera']:
        pl = por_titulo.get(mv.get('demo'))
        for c in (pl or {}).get('camadas', []):
            if c.get('tipo') == 'peca':
                saida[mv['id']] = {k: c[k] for k in ('peca', 'x', 'base', 'altura') if k in c}
                break
    return saida


def cores_medidas():
    """As cores das referências (analises/*/movimento/cores.txt) e dos nossos testes
    (producao/testes/*/cores.txt), saídas do medir_cores.py."""
    saida = []
    arquivos = sorted(glob.glob(os.path.join(RAIZ, 'analises', '*', 'movimento', 'cores.txt')))
    arquivos += sorted(glob.glob(os.path.join(RAIZ, 'producao', 'testes', '*', 'cores.txt')))
    for arq in arquivos:
        texto = ler(arq)
        sat = re.search(r'saturação média ([\d.]+)', texto)
        bri = re.search(r'brilho médio ([\d.]+)', texto)
        paleta = re.findall(r'(#[0-9A-F]{6}) (\d+)%', texto)
        pasta = os.path.dirname(arq)
        nome = (os.path.basename(os.path.dirname(pasta)) if os.path.basename(pasta) == 'movimento'
                else 'nosso teste: ' + os.path.basename(pasta))
        saida.append({'video': nome,
                      'saturacao': float(sat.group(1)) if sat else None,
                      'brilho': float(bri.group(1)) if bri else None,
                      'paleta': [[c, int(p)] for c, p in paleta]})
    return saida


def dados(prefixo):
    bib = json.loads(ler(os.path.join(BIBLIOTECA, 'biblioteca.json')))
    texto_prompt = ler(os.path.join(CEREBRO, 'prompt.md'))
    blocos, modelos = blocos_e_modelos(texto_prompt)
    for m in modelos:
        if m['estilo'] and m['estilo'] not in blocos:
            raise SystemExit(f'cerebro/prompt.md: o modelo {m["id"]} usa o bloco {m["estilo"]}, que não existe')
    urls = {}
    for arq in sorted(glob.glob(os.path.join(ASSETS, '**', '*.*'), recursive=True)):
        rel = os.path.relpath(arq, ASSETS).replace(os.sep, '/')
        urls['cerebro/assets/' + rel] = prefixo + '/' + rel
    pecas = {os.path.splitext(os.path.basename(k))[0]: v for k, v in urls.items() if k.startswith('cerebro/assets/kromo/')}
    pranchas = [['pranchas/' + arq, legenda] for arq, legenda in PRANCHAS
                if os.path.exists(os.path.join(BIBLIOTECA, 'pranchas', arq))]
    return {
        'bib': bib, 'blocos': blocos, 'modelos': modelos, 'prompt_mestre': prompt_mestre(texto_prompt),
        'erros': erros_do_chatgpt(texto_prompt), 'conferir': conferencia(ler(os.path.join(CEREBRO, 'regras.md'))),
        'pedidos': pedidos_a(ler(os.path.join(CEREBRO, 'chatgpt', 'pedidos.md'))),
        'curvas': curvas_amostradas(), 'padroes': PADROES, 'obturador': obturador(),
        'pecas': pecas, 'urls': urls, 'palco_demo': palco_das_demos(bib), 'pranchas': pranchas,
        'cores': cores_medidas(),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--saida', default=os.path.join(BIBLIOTECA, 'biblioteca-visual.html'))
    ap.add_argument('--assets')
    a = ap.parse_args()
    prefixo = a.assets or os.path.relpath(ASSETS, os.path.dirname(os.path.abspath(a.saida))).replace(os.sep, '/')
    d = dados(prefixo)
    js = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    html = ler(os.path.join(AQUI, 'biblioteca_visual_modelo.html')).replace('__DADOS__', js)
    os.makedirs(os.path.dirname(os.path.abspath(a.saida)), exist_ok=True)
    with open(a.saida, 'w', encoding='utf-8') as f:
        f.write(html)
    b = d['bib']
    print(f'{a.saida}: {len(d["modelos"])} modelos, {len(b["temas"])} temas, {len(b["expressoes"])} expressões '
          f'({sum(e["status"] == "pronto" for e in b["expressoes"])} prontas), {len(d["pecas"])} peças, '
          f'{len(b["movimentos"])} movimentos, {len(b["planos_tipo"])} planos-tipo, {len(d["curvas"])} curvas, '
          f'{len(d["pranchas"])} pranchas, {os.path.getsize(a.saida) // 1024} KB')


if __name__ == '__main__':
    main()
