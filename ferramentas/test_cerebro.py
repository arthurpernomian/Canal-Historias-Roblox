# Testes do cérebro do canal (cerebro/): confere se as fontes únicas continuam batendo entre si.
# Rode com: python3 -I -m pytest -q ferramentas/test_cerebro.py
#
# O que ele garante:
# - todo prompt de imagem (exemplos do cérebro e imagens.md dos vídeos) termina com um dos blocos de
#   estilo de cerebro/prompt.md, palavra por palavra, e cenários e cenas começam com uma linha de tema;
# - a tabela de temas de cerebro/temas.md é igual à parte "temas" da biblioteca.json;
# - os ids da biblioteca são únicos, e tudo o que ela cita existe (peças, arquivos, pedidos, demos);
# - a biblioteca visual monta.
import glob
import json
import os
import re
import sys

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CEREBRO = os.path.join(RAIZ, 'cerebro')
sys.path.insert(0, AQUI)
import biblioteca_visual as bv  # noqa: E402

COMECO_DO_BLOCO = 'Estilo: render 3D de jogo de blocos, no visual do Roblox'
REFERENCIA_DO_KROMO = 'Use a imagem anexada como referência exata do personagem'


def ler(*partes):
    with open(os.path.join(RAIZ, *partes), encoding='utf-8') as f:
        return f.read()


@pytest.fixture(scope='module')
def bib():
    return json.loads(ler('cerebro', 'biblioteca', 'biblioteca.json'))


@pytest.fixture(scope='module')
def blocos():
    return bv.blocos_e_modelos(ler('cerebro', 'prompt.md'))[0]


def tabela_de_temas():
    """As linhas da tabela da parte 2 de temas.md: id -> (linha do tema, cores)."""
    parte = ler('cerebro', 'temas.md').split('## 2.', 1)[1].split('\n## ', 1)[0]
    saida = {}
    for m in re.finditer(r'^\| `([\w-]+)`: [^|]+ \| [^|]+ \| (.+?) \| ((?:#[0-9A-F]{6} ?)+) \|$', parte, re.M):
        saida[m.group(1)] = (m.group(2), m.group(3).split())
    return saida


def prompts_de_imagem():
    """Os blocos ``` que são prompts de imagem com bloco de estilo: (arquivo, linha, parágrafos).
    Entram os exemplos do cérebro e os imagens.md dos vídeos. Ficam de fora a definição dos
    próprios blocos (depois de <!-- bloco: ... -->) e as seções marcadas "(antiga", registro de
    prompts que não se usam mais."""
    arquivos = sorted(glob.glob(os.path.join(CEREBRO, '*.md')))
    arquivos += sorted(glob.glob(os.path.join(RAIZ, 'roteiros', '*', 'imagens.md')))
    saida = []
    for arq in arquivos:
        texto = open(arq, encoding='utf-8').read()
        secao, anterior = '', ''
        dentro, comeco, definicao, corpo = False, 0, False, []
        for n, ln in enumerate(texto.split('\n'), 1):
            if not dentro and ln.startswith('#'):
                secao = ln
            if ln.startswith('```'):
                if dentro:
                    paragrafos = [p.strip() for p in '\n'.join(corpo).split('\n\n') if p.strip()]
                    if any(p.startswith('Estilo:') for p in paragrafos) and '(antiga' not in secao and not definicao:
                        saida.append((os.path.relpath(arq, RAIZ), comeco, paragrafos))
                    corpo = []
                else:
                    comeco, definicao = n, anterior.startswith('<!-- bloco:')
                dentro = not dentro
            elif dentro:
                corpo.append(ln)
            if not dentro and ln.strip() and not ln.startswith('```'):
                anterior = ln.strip()
    return saida


# ---------- os blocos de estilo e os modelos ----------

def test_os_blocos_de_estilo_existem(blocos):
    assert sorted(blocos) == ['estilo-cena', 'estilo-cena-short', 'estilo-cenario', 'estilo-cenario-short',
                              'estilo-folha', 'estilo-objeto']
    # os blocos dos Shorts (imagens em pé) são os do vídeo longo, só com o formato trocado
    for b in ('estilo-cena', 'estilo-cenario'):
        assert blocos[b + '-short'] == blocos[b].replace('Formato horizontal 16:9', 'Formato vertical 9:16')
    for nome, texto in blocos.items():
        assert texto.startswith(COMECO_DO_BLOCO), nome
        assert '\n' not in texto, f'{nome}: o bloco é um parágrafo só'
        assert 'sem texto' in texto.lower(), f'{nome}: o bloco proíbe texto na imagem'


def test_os_modelos_usam_blocos_que_existem(blocos):
    modelos = bv.blocos_e_modelos(ler('cerebro', 'prompt.md'))[1]
    assert len(modelos) >= 7
    assert len({m['id'] for m in modelos}) == len(modelos)
    for m in modelos:
        if m['estilo']:
            assert m['estilo'] in blocos, m['id']
            assert m['texto'].rstrip().endswith('[ESTILO]'), f'{m["id"]}: o bloco de estilo fecha o prompt'
        else:
            assert m['texto'].startswith(REFERENCIA_DO_KROMO), m['id']
        com_tema = m['texto'].startswith('[LINHA DO TEMA]')
        assert com_tema == (m['estilo'] in ('estilo-cena', 'estilo-cenario')), \
            f'{m["id"]}: só cenários e cenas começam com a linha do tema'


def test_todo_prompt_de_imagem_segue_o_cerebro(blocos):
    """Prompt = [linha do tema] + o que a imagem mostra + bloco de estilo inteiro (cerebro/prompt.md, parte 2)."""
    linhas_de_tema = {linha for linha, _ in tabela_de_temas().values()}
    prompts = prompts_de_imagem()
    assert len(prompts) >= 10, 'achei poucos prompts: o teste parou de enxergar os arquivos?'
    erros = []
    for arq, linha, paragrafos in prompts:
        onde = f'{arq}, linha {linha}'
        ultimo = paragrafos[-1]
        dono = [nome for nome, texto in blocos.items() if texto == ultimo]
        if not dono:
            erros.append(f'{onde}: o último parágrafo não é um bloco de estilo inteiro: {ultimo[:80]}...')
            continue
        estilos_no_meio = [p for p in paragrafos[:-1] if p.startswith('Estilo:')]
        if estilos_no_meio:
            erros.append(f'{onde}: tem outro parágrafo "Estilo:" antes do bloco')
        com_tema = paragrafos[0] in linhas_de_tema
        if dono[0] in ('estilo-cena', 'estilo-cenario') and not com_tema:
            erros.append(f'{onde}: cenário ou cena sem a linha do tema no começo (ou a linha mudou): {paragrafos[0][:80]}...')
        if dono[0] in ('estilo-folha', 'estilo-objeto') and com_tema:
            erros.append(f'{onde}: folha e objeto não levam a linha do tema')
        if paragrafos[0].startswith('Luz e cores:') and not com_tema:
            erros.append(f'{onde}: a linha do tema não é igual à da tabela de temas.md')
    assert not erros, '\n'.join(erros)


# ---------- os temas ----------

def test_a_tabela_de_temas_e_igual_a_biblioteca(bib):
    tabela = tabela_de_temas()
    assert list(tabela) == [t['id'] for t in bib['temas']], 'os temas (ou a ordem deles) mudaram num lugar só'
    for t in bib['temas']:
        linha, cores = tabela[t['id']]
        assert linha == t['linha'], f'{t["id"]}: a linha do tema é diferente em temas.md e na biblioteca.json'
        assert cores == t['paleta'], f'{t["id"]}: as cores de destaque são diferentes'
        assert linha.startswith('Luz e cores: '), t['id']


def test_as_cores_dos_temas_sao_validas(bib):
    for t in bib['temas']:
        assert len(t['paleta']) == 5, t['id']
        for c in t['paleta']:
            assert re.fullmatch(r'#[0-9A-F]{6}', c), (t['id'], c)


# ---------- a biblioteca ----------

def test_os_ids_sao_unicos(bib):
    for parte, itens in bib.items():
        if isinstance(itens, list) and itens and isinstance(itens[0], dict) and 'id' in itens[0]:
            ids = [i['id'] for i in itens]
            repetidos = sorted({i for i in ids if ids.count(i) > 1})
            assert not repetidos, f'{parte}: ids repetidos {repetidos}'
    pecas = [i['id'] for i in bib['expressoes'] + bib['poses']]
    assert len(set(pecas)) == len(pecas), 'uma expressão e uma pose com o mesmo id'


def test_o_que_os_temas_citam_existe(bib):
    expressoes = {e['id'] for e in bib['expressoes']}
    insercoes = {i['id'] for i in bib['insercoes']}
    temas = {t['id'] for t in bib['temas']}
    for t in bib['temas']:
        assert set(t['expressoes']) <= expressoes, (t['id'], set(t['expressoes']) - expressoes)
        assert set(t['insercoes']) <= insercoes, (t['id'], set(t['insercoes']) - insercoes)
    for o in bib['objetos']:
        assert set(o['temas']) <= temas, (o['id'], o['temas'])
    for c in bib['cenarios']:
        assert c['tema'] in temas, (c['id'], c['tema'])


def test_cada_peca_pronta_tem_imagem_e_cada_falta_tem_pedido(bib):
    pedidos = bv.pedidos_a(ler('cerebro', 'chatgpt', 'pedidos.md'))
    for e in bib['expressoes'] + bib['poses']:
        arquivo = os.path.join(CEREBRO, 'assets', 'kromo', e['id'] + '.webp')
        if e['status'] == 'pronto':
            assert os.path.exists(arquivo), f'{e["id"]}: está "pronto", mas a peça não existe'
        else:
            assert e['status'] == 'falta', e['id']
            assert e.get('pedido') in pedidos, f'{e["id"]}: falta, mas o pedido {e.get("pedido")} não está em pedidos.md'
            nome = e['id'].split('-', 1)[1]
            assert nome in pedidos[e['pedido']]['arquivo'], f'{e["id"]}: não aparece no nome do arquivo do pedido {e["pedido"]}'
    for arq in glob.glob(os.path.join(CEREBRO, 'assets', 'kromo', '*.webp')):
        nome = os.path.splitext(os.path.basename(arq))[0]
        assert any(e['id'] == nome for e in bib['expressoes'] + bib['poses']), f'{nome}.webp não está na biblioteca'


def test_os_arquivos_citados_existem(bib):
    for c in bib['cenarios']:
        if c['status'] != 'falta':
            assert c.get('arquivo') and os.path.exists(os.path.join(RAIZ, c['arquivo'])), c['id']
    for p in bib['personagens']:
        for ref in p.get('referencias') or []:
            assert os.path.exists(os.path.join(RAIZ, ref)), (p['id'], ref)
    for arq, _ in bv.PRANCHAS:
        assert os.path.exists(os.path.join(CEREBRO, 'biblioteca', 'pranchas', arq)), arq
    for ref in sorted(glob.glob(os.path.join(CEREBRO, 'chatgpt', 'referencias', '*'))):
        assert os.path.getsize(ref) > 0, ref
    assert len(glob.glob(os.path.join(CEREBRO, 'chatgpt', 'referencias', '*.jpg'))) == 4


def test_as_demonstracoes_existem_no_catalogo(bib):
    import catalogo_movimentos as cm
    titulos = {d[0] for d in cm.DEMOS}
    for m in bib['movimentos'] + bib['camera']:
        if m.get('demo'):
            assert m['demo'] in titulos, (m['id'], m['demo'])


def test_os_planos_tipo_usam_pecas_da_biblioteca(bib):
    pecas = {e['id'] for e in bib['expressoes'] + bib['poses']}
    for pt in bib['planos_tipo']:
        assert pt['json'].get('camadas') is not None or pt['json'].get('fundo'), pt['id']
        for c in pt['json'].get('camadas', []):
            if c.get('tipo') == 'peca':
                usadas = [c['peca']] + [t['peca'] for t in c.get('trocas', [])]
                for p in usadas:
                    assert p in pecas or p.upper() == p, f'{pt["id"]}: a peça {p} não existe (use um id da biblioteca ou um NOME-EM-MAIUSCULAS)'


# ---------- o ChatGPT e a biblioteca visual ----------

def test_as_instrucoes_do_chatgpt_cabem_e_falam_das_regras():
    texto = ler('cerebro', 'chatgpt', 'instrucoes.txt')
    assert len(texto) <= 8000, 'as instruções de um projeto do ChatGPT têm limite de 8.000 caracteres'
    for trecho in ('Luz e cores', 'FUNDO TRANSPARENTE', 'Nenhum texto', 'Kromo', '#A5D22B',
                   '04-cenarios-e-figurantes.jpg'):
        assert trecho in texto, trecho


def test_a_referencia_dos_cenarios_tem_as_cores_do_canal():
    import referencia_cenarios as rc
    for rel, img, _ in rc.imagens():
        assert rc.saturacao(img) >= 0.40, f'{rel}: cores apagadas (a regra pede 0,40 ou mais)'


def test_a_biblioteca_visual_monta(tmp_path):
    modelo = open(os.path.join(AQUI, 'biblioteca_visual_modelo.html'), encoding='utf-8').read()
    assert modelo.count('__DADOS__') == 1
    saida = tmp_path / 'biblioteca-visual.html'
    sys.argv = ['biblioteca_visual.py', '--saida', str(saida), '--assets', 'assets']
    bv.main()
    html = saida.read_text(encoding='utf-8')
    assert '__DADOS__' not in html
    assert '<title>Biblioteca visual do Kromo</title>' in html
    dados = json.loads(re.search(r'const D = (\{.*?\});\n', html, re.S).group(1).replace('<\\/', '</'))
    assert len(dados['modelos']) >= 7 and len(dados['bib']['temas']) == len(tabela_de_temas())
    assert all(u.startswith('assets/') for u in dados['urls'].values())
