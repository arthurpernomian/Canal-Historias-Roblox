# Transforma a lista de cenas de um vídeo (um arquivo .jsonl por bloco da narração, uma linha do
# roteiro por linha do arquivo) nos montagem.json que o montar_teste.py monta. Serve para montar um
# vídeo inteiro, bloco a bloco, com as imagens que já existem: um cenário vazio e os personagens
# recortados das folhas, que entram, pulam, trocam de expressão e andam.
#
# Uso: python3 -I ferramentas/cenas_para_montagem.py producao/video-01/video.json
#
# O video.json diz: o roteiro, a pasta das imagens, a pasta da narração, a pasta das cenas, a pasta
# de saída e as músicas (nome que aparece no "música: X" do roteiro -> arquivo e crédito).
#
# Uma cena (uma linha do .jsonl):
#   {"linha": 145,                                 número da linha no roteiro inteiro (contando do 1)
#    "fundo": "cenario-corredor-faixas",           imagem da pasta das imagens, sem o .png
#    "foco": [0.5, 0.5], "zoom": 1.3,              opcional: enquadrar mais perto uma parte do fundo
#    "quem": [{"p": "duda-seria",                  a peça (nomes no avatar_pecas.py)
#              "x": 0.3,                            onde fica o meio dela (0 a 1); sem x, espalha
#              "tam": "medio",                      longe, medio, perto ou rosto
#              "entra": "esquerda",                 esquerda, direita, baixo, pulo; false: já está lá
#              "espelhar": true,                    virada para o outro lado
#              "troca": [["brava", "duda-brava"]],  na palavra "brava" da linha, vira outra peça
#              "acao": [["pulo", "agora"], ["anda", 0.8, "correu"], ["sai", "direita", "foi"]]}],
#    "efeito": "tremor" | "lembranca",
#    "texto": [...], "hud": {...},                 letras pintadas no cenário; contador fixo na tela
#    "camadas": [{"tipo": "clarao", "quando": "raio"}],  opcional: camadas prontas do montar_teste.py,
#                                                  postas por cima dos personagens (ex.: o clarão do raio)
#    "divide": {"em": "palavra", "depois": {...}}} o segundo corte da linha, a partir da palavra,
#                                                  com o que muda ("fundo", "foco", "zoom", "quem")
# Corpo inteiro ou busto: as peças das folhas 2x2 seguem a lista CORPO_INTEIRO (feita da FOLHAS do
# avatar_pecas.py). As peças das folhas de 2 desenhos dos Shorts vêm do folhas.json da pasta das imagens
# (e das "mais_imagens"; a pasta "imagens-ampliadas" usa o da pasta "imagens" ao lado): é de corpo
# inteiro toda peça cuja folha não tem "expr" no nome (as de expressões, "kromo-expr-1.png" ou
# "pacoca-expressoes-1.png", são busto). Para acertar uma peça à mão, o short.json pode ter
# "corpo_inteiro": [peças] e "busto": [peças].
# O que o programa põe sozinho, para o máximo de movimento: toda peça respira e balança um pouco; a
# do Kromo pula de leve nas palavras dele ("fala"); a primeira peça de um cenário novo entra na tela
# (a ação fica no começo do plano, como nos gráficos de movimento do Custki); nas outras, um
# pulinho logo depois do corte.
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from avatar_pecas import FOLHAS, folhas_da_pasta  # noqa: E402
from montagem import texto_da_legenda  # noqa: E402
from roteiro_medir import ler_linhas  # noqa: E402

# peças de corpo inteiro (o resto é busto, cortado na cintura)
CORPO_INTEIRO = {p for folha, ps in FOLHAS.items() for p in ps
                 if 'poses' in folha or folha.startswith(('pose-', 'folha-aluna', 'folha-alunos', 'folha-homem'))}
TAMANHOS = {  # (altura, base) em frações da tela
    True: {'longe': (0.42, 0.90), 'medio': (0.68, 0.96), 'perto': (1.0, 1.22), 'rosto': (1.3, 1.5)},
    False: {'longe': (0.45, 0.98), 'medio': (0.66, 1.03), 'perto': (0.88, 1.10), 'rosto': (1.15, 1.32)},
}
LUGARES = {1: [0.5], 2: [0.3, 0.7], 3: [0.2, 0.5, 0.8], 4: [0.15, 0.38, 0.62, 0.85]}


def corpo_inteiro_das_pastas(pastas, cfg):
    """Põe na CORPO_INTEIRO as peças dos folhas.json das pastas (as folhas sem "expr" no nome) e as do
    "corpo_inteiro" do short.json; tira as do "busto"."""
    for pasta in pastas:
        for folha, pecas in folhas_da_pasta(pasta).items():
            if 'expr' not in folha:
                CORPO_INTEIRO.update(pecas)
    CORPO_INTEIRO.update(cfg.get('corpo_inteiro', []))
    CORPO_INTEIRO.difference_update(cfg.get('busto', []))


def eh_kromo(peca):
    return peca.startswith(('expressao-', 'pose-'))


def palavras_da_linha(texto):
    return [texto_da_legenda(p) for p in texto.split() if texto_da_legenda(p)]


def tem_palavra(texto, q):
    alvo = [texto_da_legenda(p) for p in str(q).split()]
    ps = palavras_da_linha(texto)
    return any(ps[i:i + len(alvo)] == alvo for i in range(len(ps) - len(alvo) + 1))


def quando(v):
    """Um "quando": número (segundos) ou palavra da linha."""
    try:
        return float(v)
    except (TypeError, ValueError):
        return v


def camada(q, k, n, novo_cenario, narracao, erros, linha):
    p = q['p']
    corpo = p in CORPO_INTEIRO or p.startswith('pose-')  # as poses do Kromo vêm das imagens oficiais
    alt, base = TAMANHOS[corpo].get(q.get('tam', 'medio'), TAMANHOS[corpo]['medio'])
    x = q.get('x', LUGARES.get(n, LUGARES[4])[min(k, 3)])
    c = {'tipo': 'peca', 'peca': p, 'x': x, 'base': base, 'altura': alt, 'sombra': corpo,
         'respira': True, 'balanca': {'graus': 1.5 if corpo else 1.0, 'periodo': 2.2 + 0.3 * k}}
    if q.get('espelhar'):
        c['espelhar'] = True
    if eh_kromo(p):
        c['fala'] = True
    entra = q.get('entra', 'auto')
    acoes = []
    if entra == 'auto':
        entra = ('esquerda' if x < 0.5 else 'direita' if corpo else 'baixo') if (novo_cenario and k == 0) else None
        if not entra:
            acoes.append({'tipo': 'pulinho', 'quando': 0.05 + 0.08 * k})
    if entra:
        c['entra'] = {'de': entra, 'duracao': 0.35}
    for a in q.get('acao', []):
        tipo = a[0]
        if tipo == 'anda':
            acoes.append({'tipo': 'anda', 'ate': float(a[1]), 'quando': quando(a[2]) if len(a) > 2 else 0.0,
                          'duracao': float(a[3]) if len(a) > 3 else 1.0})
        elif tipo == 'sai':
            acoes.append({'tipo': 'sai', 'para': a[1], 'quando': quando(a[2]) if len(a) > 2 else 0.0})
        else:
            acoes.append({'tipo': tipo, 'quando': quando(a[1]) if len(a) > 1 else 0.0})
    trocas = [{'peca': t[1], 'quando': quando(t[0]), 'pulinho': True} for t in q.get('troca', [])]
    for item in acoes + trocas:
        if isinstance(item['quando'], str) and not tem_palavra(narracao, item['quando']):
            erros.append(f'linha {linha}: a palavra "{item["quando"]}" não está na narração')
    if acoes:
        c['acoes'] = acoes
    if trocas:
        c['trocas'] = trocas
    return c


def posicao(texto, q, desde=0):
    """Onde a palavra (ou as palavras) q aparece pela primeira vez na linha, a partir de desde."""
    alvo = [texto_da_legenda(p) for p in str(q).split()]
    ps = palavras_da_linha(texto)
    return next((i for i in range(desde, len(ps) - len(alvo) + 1) if ps[i:i + len(alvo)] == alvo), None)


def dividir_sozinho(cena, texto, minimo):
    """Uma linha comprida (minimo palavras ou mais) sem "divide" vira dois cortes, como manda o padrão
    (linha com mais de 4 s numa imagem só vira dois cortes): no meio da linha, a câmera aproxima de
    quem está em cena (ou de outra parte do fundo). As ações e trocas que caem depois do corte passam
    para o segundo corte."""
    ps = palavras_da_linha(texto)
    if len(ps) < minimo:
        return cena
    meio = len(ps) // 2
    em = None
    for i in sorted(range(2, len(ps) - 1), key=lambda i: abs(i - meio)):
        for n in (1, 2):
            if posicao(texto, ' '.join(ps[i:i + n]), 1) == i:
                em, k = ' '.join(ps[i:i + n]), i
                break
        if em:
            break
    if not em:
        return cena
    quem1, quem2 = [], []
    for q in cena.get('quem', []):
        a1, a2, t1, t2 = [], [], [], []
        for a in q.get('acao', []):
            w = a[2] if a[0] in ('anda', 'sai') and len(a) > 2 else (a[1] if a[0] not in ('anda', 'sai') and len(a) > 1 else 0)
            pos = posicao(texto, w) if isinstance(w, str) else None
            (a2 if pos is not None and pos >= k else a1).append(a)
        peca = q['p']
        for t in q.get('troca', []):
            pos = posicao(texto, t[0]) if isinstance(t[0], str) else None
            if pos is not None and pos >= k:
                t2.append(t)
            else:
                t1.append(t)
                peca = t[1]
        if any(a[0] == 'sai' for a in a1):
            q1 = dict(q, acao=a1, troca=t1)
            quem1.append(q1)
            continue  # saiu de cena no primeiro corte
        quem1.append(dict(q, acao=a1, troca=t1))
        x = next((a[1] for a in a1 if a[0] == 'anda'), q.get('x'))
        q2 = dict(q, p=peca, acao=a2, troca=t2, entra=False)
        if x is not None:
            q2['x'] = x
        quem2.append(q2)
    zoom = float(cena.get('zoom', 1.0))
    xs = [q['x'] for q in quem2 if q.get('x') is not None]
    if xs:  # o meio entre quem está em cena (com duas pessoas, as duas ficam na tela)
        foco = [min(max(sum(xs) / len(xs), 0.25), 0.75), 0.5]
    else:
        fx, fy = cena.get('foco', [0.5, 0.5])
        foco = [min(max(fx + (0.12 if fx <= 0.5 else -0.12), 0.3), 0.7), fy]
    depois = {'foco': foco, 'zoom': round(min(zoom * 1.25, 1.7), 2), 'quem': quem2}
    return dict(cena, quem=quem1, divide={'em': em, 'depois': depois})


def plano_da_cena(cena, narracao, anterior, pasta_imagens, saida, erros):
    pl = {'fundo': os.path.relpath(os.path.join(pasta_imagens, cena['fundo'] + '.png'), saida)}
    if not os.path.exists(os.path.join(pasta_imagens, cena['fundo'] + '.png')):
        erros.append(f"linha {cena['linha']}: não existe a imagem {cena['fundo']}.png")
    if 'foco' in cena:
        pl['centro'] = cena['foco']
    if 'zoom' in cena:
        z = float(cena['zoom'])
        pl['zoom'] = [z, z * 1.04]
    if cena.get('efeito') == 'tremor':
        pl['tremor'] = 0.5
    elif cena.get('efeito') == 'lembranca':
        pl['efeito'] = 'lembranca'
    quem = cena.get('quem', [])
    novo = cena['fundo'] != anterior
    pl['camadas'] = [camada(q, k, len(quem), novo, narracao, erros, cena['linha']) for k, q in enumerate(quem)]
    # "texto": letras pintadas no cenário (andam com a câmera e ficam atrás dos personagens), como o placar no muro
    pl['camadas'] = [dict(tx, tipo='titulo') for tx in cena.get('texto', [])] + pl['camadas']
    # "hud": o contador ou placar fixo na tela (montar_teste.desenhar_hud)
    pl['camadas'] += cena.get('camadas', [])  # camadas prontas (ex.: "clarao"), por cima de tudo
    if cena.get('hud'):
        pl['hud'] = cena['hud'] if isinstance(cena['hud'], list) else [cena['hud']]
    return pl


def main():
    cfg_arq = sys.argv[1]
    cfg = json.load(open(cfg_arq, encoding='utf-8'))
    raiz_cfg = os.path.dirname(os.path.abspath(cfg_arq))
    caminho = lambda p: os.path.join(RAIZ, p)  # noqa: E731
    corpo_inteiro_das_pastas([caminho(p) for p in [cfg['imagens']] + cfg.get('mais_imagens', [])], cfg)
    roteiro_txt = open(caminho(cfg['roteiro']), encoding='utf-8').read()
    linhas = ler_linhas(roteiro_txt)
    chaves = []
    for m in re.finditer(r'Legenda em vermelho:(.*?)(?:\n\n|\n#)', roteiro_txt, re.S):
        chaves += [c.strip(' .\n') for c in m.group(1).replace('\n', ' ').split(',') if c.strip(' .\n')]
    chaves = list(dict.fromkeys(chaves))
    # a música que toca no começo do primeiro bloco: a última "música:" das linhas de antes dele
    musica_atual = None
    for n in range(1, cfg['blocos'][0]['linhas'][0]):
        for item in linhas[n - 1]['som'].split(';'):
            if item.strip().startswith('música:'):
                musica_atual = next((k for k in cfg['musicas'] if k in item), musica_atual)
    erros = []
    for bloco in cfg['blocos']:
        nome, de, ate = bloco['narracao'], bloco['linhas'][0], bloco['linhas'][1]
        saida = os.path.join(raiz_cfg, cfg['saida'], nome)
        os.makedirs(saida, exist_ok=True)
        arq = os.path.join(raiz_cfg, cfg['cenas'], nome + '.jsonl')
        cenas = {}
        if os.path.exists(arq):
            for t in open(arq, encoding='utf-8'):
                if t.strip():
                    c = json.loads(t)
                    cenas[c['linha']] = c
        planos, anterior = [], None
        for n in range(de, ate + 1):
            cena = cenas.get(n)
            if cena is None:
                erros.append(f'{nome}: falta a cena da linha {n}')
                cena = {'linha': n, 'fundo': anterior or cfg['fundo_padrao']}
            minimo = bloco.get('dividir_a_partir_de', cfg.get('dividir_a_partir_de'))
            if 'divide' not in cena and minimo:  # o bloco pode ter o seu (fala lenta: mais cortes)
                cena = dividir_sozinho(cena, linhas[n - 1]['narracao'], minimo)
            pl = plano_da_cena(cena, linhas[n - 1]['narracao'], anterior, caminho(cfg['imagens']), saida, erros)
            if 'divide' in cena:
                d = cena['divide']
                if not tem_palavra(linhas[n - 1]['narracao'], d['em']):
                    erros.append(f'linha {n}: a palavra do "divide" ("{d["em"]}") não está na narração')
                dep = dict(cena, **d.get('depois', {}))
                dep.pop('divide', None)
                p2 = plano_da_cena(dep, linhas[n - 1]['narracao'], cena['fundo'], caminho(cfg['imagens']), saida, erros)
                if pl.get('efeito') and not p2.get('efeito'):
                    p2['efeito'] = None  # o "depois" sem lembrança: o efeito não continua no segundo corte
                pl['divide'] = {'em': d['em'], 'depois': {k: v for k, v in p2.items() if k != 'tremor'}}
            planos.append(pl)
            anterior = cena['fundo']
        # a música que toca no começo do bloco: a última "música:" dos blocos de antes
        musicas = {}
        for k, v in cfg['musicas'].items():
            musicas[k] = {'arquivo': os.path.relpath(os.path.join(raiz_cfg, v['arquivo']), saida),
                          'url': v['url'], 'credito': v['credito']}
        ordem = [musica_atual] + [k for k in musicas if k != musica_atual] if musica_atual in musicas else list(musicas)
        musicas = {k: musicas[k] for k in ordem}
        for n in range(de, ate + 1):
            for item in linhas[n - 1]['som'].split(';'):
                item = item.strip()
                if item.startswith('música:'):
                    achou = next((k for k in cfg['musicas'] if k in item), None)
                    if achou:
                        musica_atual = achou
        pasta_narr = caminho(os.path.join(cfg['narracao'], nome))
        m = {'sobre': f"{cfg.get('nome', 'Vídeo 01')}, bloco {nome} (linhas {de} a {ate} do roteiro), montado a partir das cenas "
                      f"em {cfg['cenas']}/{nome}.jsonl pelo ferramentas/cenas_para_montagem.py. Não edite à mão: "
                      "mude a cena e rode o programa de novo.",
             'base': cfg.get('base', 'cerebro/modelo/montagem-base.json'), 'roteiro': cfg['roteiro'],
             'linhas_do_roteiro': [de, ate], 'saida': nome + '.mp4', 'folhas': [cfg['imagens']] + cfg.get('mais_imagens', []),
             'narracao': {'audio': os.path.relpath(os.path.join(pasta_narr, 'narracao-bruta.mp3'), saida),
                          'alinhamento': os.path.relpath(os.path.join(pasta_narr, 'alinhamento.json'), saida),
                          'voz': cfg.get('voz', 'Kromo - narrador (voz 3), gravada em 04/12/2026 (roteiros/01-zero-vira-zumbi/narracao)')},
             'legenda': {'chaves': chaves}, 'musicas': musicas, 'planos': planos}
        m['narracao'].update(cfg.get('narracao_extra', {}))  # ex.: o fator_maximo dos Shorts
        if bloco.get('silenciar'):  # sons fora do texto conferidos (sons_fora_do_texto.py + transcrição)
            m['narracao']['silenciar'] = bloco['silenciar']
        if 'final' in cfg:  # os blocos são emendados: no fim de cada um, só a pausa entre os períodos
            m['final'] = cfg['final']
        m.update(bloco.get('extra', {}))
        with open(os.path.join(saida, 'montagem.json'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
    for e in erros:
        print('aviso:', e)
    print(f'{len(cfg["blocos"])} montagens escritas; {len(erros)} avisos')
    sys.exit(1 if erros else 0)


if __name__ == '__main__':
    main()
