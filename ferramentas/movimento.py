# Movimento dos personagens nos vídeos de teste (B'): curvas de animação, chaves (keyframes)
# e movimentos prontos (respirar, falar, entrar, pular, levar susto, andar, virar, balançar).
# As curvas têm os mesmos nomes do "Editor de Curvas" que o usuário mandou em 03/12/2026:
# dá para escolher uma curva lá e escrever o nome (ou colar o cubic-bezier) no montagem.json.
# Quem usa: montar_teste.py. Testes: test_movimento.py.
import math
import random
import re
import unicodedata

# Curvas cubic-bezier (x1, y1, x2, y2), como no CSS: começam em 0 e terminam em 1.
CURVAS = {
    'linear': (0.0, 0.0, 1.0, 1.0),
    'easy ease': (1 / 3, 0.0, 2 / 3, 1.0),
    'suave': (0.4, 0.0, 0.2, 1.0),
    'ease in': (0.42, 0.0, 1.0, 1.0),
    'ease out': (0.0, 0.0, 0.58, 1.0),
    'estalo': (0.16, 1.0, 0.3, 1.0),
    'passa e volta': (0.34, 1.56, 0.64, 1.0),
    'pico': (0.825, 0.0, 0.15, 1.0),
    'pico suave': (0.695, 0.0, 0.29, 1.0),
    'arranque tardio': (1.0, 0.0, 0.75, 1.0),
    'freio longo': (0.35, 0.0, 0.0, 1.0),
    'geo all day': (0.37, 0.0, 0.33, 0.98),
    # Medida no Custki (03/12/2026): o "soco" de zoom de cada corte. Não está no editor.
    'soco': (0.225, 0.65, 0.45, 1.0),
}


def _picos(n, d):
    return [(i * d / n, i * 100 / n, 0, .85 if i > 0 else 0, 0, .825 if i < n else 0) for i in range(n + 1)]


# Curvas de várias chaves do Editor de Curvas, com os números de lá: a duração (s) e as chaves
# (t, valor de 0 a 100, velocidade e influência de chegada, velocidade e influência de saída),
# como no After Effects. Cada trecho entre duas chaves é uma curva de Bézier.
VARIAS_CHAVES = {
    'avança e respira': (6, [(0, 0, 0, 0, 0, .4), (3, 55, 12.5, .4, 12.5, .4), (6, 100, 0, .6, 0, 0)]),
    'dois picos': (7, _picos(2, 7)),
    'três picos': (10, _picos(3, 10)),
    'segura no meio': (6, [(0, 0, 0, 0, 0, .825), (2.5, 50, 0, .85, 0, .4), (3.5, 50, 0, .4, 0, .825),
                           (6, 100, 0, .85, 0, 0)]),
    'freia e deriva': (5, [(0, 0, 0, 0, 0, .7), (2.2, 80, 8, .5, 8, .5), (5, 100, 0, .45, 0, 0)]),
}
# Outros nomes aceitos. "Elástico" não está no editor: veio da lista de curvas do tutorial
# (balança como mola e assenta).
APELIDOS = {'overshoot': 'passa e volta', 'elastico': 'elástico'}


def _sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def _normalizar_chaves(d, ks):
    """As chaves do editor em frações: tempo e valor de 0 a 1."""
    return tuple((t / d, v / 100, vi * d / 100, ii, vo * d / 100, io) for t, v, vi, ii, vo, io in ks)

# Campos de uma camada "peca" que pedem movimento (e fazem a peça ser desenhada a cada quadro).
CAMPOS_DE_MOVIMENTO = ('chaves', 'entra', 'acoes', 'respira', 'balanca', 'fala', 'trocas')


def curva(nome):
    """A curva pelo nome do editor ("Passa e volta"), pelo texto que o editor copia
    ("cubic-bezier(.34,1.56,.64,1)") ou por uma lista de 4 números."""
    if isinstance(nome, str):
        s = nome.strip().lower()
        s = APELIDOS.get(_sem_acento(s), s)
        m = re.fullmatch(r'cubic-bezier\((.*)\)', s)
        varias = {_sem_acento(k): k for k in VARIAS_CHAVES}
        if m:
            p = tuple(float(v) for v in m.group(1).split(','))
        elif s in CURVAS:
            p = CURVAS[s]
        elif _sem_acento(s) in varias:
            return ('chaves', _normalizar_chaves(*VARIAS_CHAVES[varias[_sem_acento(s)]]))
        elif _sem_acento(s) == 'elastico':
            return ('elastico',)
        else:
            todas = list(CURVAS) + list(VARIAS_CHAVES) + ['elástico']
            raise ValueError(f'curva desconhecida: "{nome}" (as conhecidas: {", ".join(todas)})')
    else:
        p = tuple(float(v) for v in nome)
    if len(p) != 4 or not (0 <= p[0] <= 1 and 0 <= p[2] <= 1):
        raise ValueError(f'curva inválida: {nome} (são 4 números, e o 1º e o 3º vão de 0 a 1)')
    return p


def _trecho(a, b, u):
    """Valor no tempo u entre as chaves a e b (já em frações), como o editor calcula."""
    w = b[0] - a[0]
    px = (a[0], a[0] + a[5] * w, b[0] - b[3] * w, b[0])
    py = (a[1], a[1] + a[4] * a[5] * w, b[1] - b[2] * b[3] * w, b[1])

    def ponto(q, s):
        r = 1 - s
        return r * r * r * q[0] + 3 * r * r * s * q[1] + 3 * r * s * s * q[2] + s * s * s * q[3]
    lo, hi = 0.0, 1.0
    for _ in range(40):
        s = (lo + hi) / 2
        if ponto(px, s) < u:
            lo = s
        else:
            hi = s
    return ponto(py, (lo + hi) / 2)


def bezier(p, u):
    """Quanto do caminho já foi feito no tempo u (de 0 a 1), pela curva p (qualquer uma das
    que curva() devolve). Começa em 0 e termina em 1; no meio, pode passar de 1 (como na
    "Passa e volta" e na "Elástico")."""
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    if p[0] == 'chaves':
        ks = p[1]
        for a, b in zip(ks, ks[1:]):
            if u <= b[0]:
                return _trecho(a, b, u)
        return 1.0
    if p[0] == 'elastico':
        return 2 ** (-10 * u) * math.sin((10 * u - 0.75) * 2 * math.pi / 3) + 1
    x1, y1, x2, y2 = p
    lo, hi = 0.0, 1.0
    for _ in range(40):
        s = (lo + hi) / 2
        if 3 * (1 - s) ** 2 * s * x1 + 3 * (1 - s) * s * s * x2 + s ** 3 < u:
            lo = s
        else:
            hi = s
    s = (lo + hi) / 2
    return 3 * (1 - s) ** 2 * s * y1 + 3 * (1 - s) * s * s * y2 + s ** 3


def valor_nas_chaves(chaves, prop, t, padrao=None):
    """Valor de uma propriedade (x, base, altura, angulo) no instante t, pelas chaves:
    [{"t": 0, "x": 0.2}, {"t": 0.5, "x": 0.6, "curva": "Passa e volta"}]. Só contam as chaves
    que têm a propriedade. Cada trecho usa a curva da chave de chegada (padrão: Easy Ease);
    "curva": "segura" segura o valor anterior até a chave, e aí ele pula."""
    ks = sorted((k for k in chaves if prop in k), key=lambda k: k['t'])
    if not ks:
        return padrao
    if t <= ks[0]['t']:
        return ks[0][prop]
    for a, b in zip(ks, ks[1:]):
        if t < b['t']:
            nome = b.get('curva', 'easy ease')
            if str(nome).strip().lower() == 'segura':
                return a[prop]
            u = (t - a['t']) / (b['t'] - a['t'])
            return a[prop] + (b[prop] - a[prop]) * bezier(curva(nome), u)
    return ks[-1][prop]


def batidas_da_fala(inicios, intervalo=0.28):
    """Instantes dos pulinhos da fala: o começo das palavras, pulando as que vêm muito perto
    da anterior (a 230 palavras por minuto, um pulinho por palavra fica tremido)."""
    saida = []
    for t in sorted(inicios):
        if not saida or t - saida[-1] >= intervalo:
            saida.append(t)
    return saida


def tem_movimento(c):
    return any(c.get(k) for k in CAMPOS_DE_MOVIMENTO)


def peca_no_instante(c, tl):
    """A peça que aparece tl segundos depois de a camada começar: a da camada, ou a da última
    troca que já aconteceu ("trocas": [{"em": 1.2, "peca": "expressao-assustado"}]). É assim que
    a expressão muda no meio do plano, de uma vez, como nos vídeos de referência."""
    nome = c.get('peca')
    for tr in sorted(c.get('trocas', []), key=lambda tr: tr['em']):
        if tl >= tr['em']:
            nome = tr['peca']
    return nome


def pecas_no_instante(c, tl):
    """[(peça, peso)]: a peça que aparece tl segundos depois de a camada começar. Numa troca com
    "funde" (segundos), a peça anterior some enquanto a nova aparece (as duas entram, com os pesos
    somando 1): serve para transformações, como a aluna virando zumbi. Sem "funde", a troca é seca."""
    nome, mistura = c.get('peca'), None
    for tr in sorted(c.get('trocas', []), key=lambda tr: tr['em']):
        if tl < tr['em']:
            break
        f = tr.get('funde', 0.0)
        mistura = None
        if f and tl < tr['em'] + f:
            k = bezier(CURVAS['easy ease'], (tl - tr['em']) / f)
            mistura = [(nome, 1.0 - k), (tr['peca'], k)]
        nome = tr['peca']
    return mistura or [(nome, 1.0)]


def camera_no_instante(pl, cam, tl, dur, indice):
    """Zoom e centro da câmera tl segundos depois do começo do plano (que dura dur segundos).
    pl é o plano do montagem.json ("zoom" [começo, fim], "curva_zoom", "centro", "centro_fim");
    cam é a parte "camera" do montagem.json, que vale para todos os planos:
    - "soco": quanto o plano começa mais aberto (0,025 = 2,5%) e fecha em "soco_duracao"
      segundos (0,2), com a curva "soco" (medida no Custki). Um plano pode ter o seu próprio
      "soco" (0 desliga);
    - "deriva_zoom" e "deriva_pan": para os planos sem "zoom" (ou sem "centro_fim"), a câmera
      aproxima e anda para o lado devagar, tanto por segundo (o pan troca de lado a cada plano).
      O pan é medido na tela, como nas referências: num plano com zoom, a câmera anda menos na
      imagem (dividido pelo zoom do meio do plano), para andar o mesmo tanto na tela;
    - "zoom_base": o zoom com que esses planos começam (1,06 deixa 2,8% de folga de cada lado
      para o pan andar; com zoom 1 não sobra imagem para os lados).
    O zoom nunca fica abaixo de 1 (a imagem não pode faltar na tela); num plano com soco que começa
    perto do zoom 1, a câmera fica (1 + soco) / zoom inicial mais perto no plano todo.
    Devolve (zoom, cx, cy)."""
    u = min(max(tl / max(dur, 1e-6), 0.0), 1.0)
    if 'zoom' in pl:
        z0, z1 = pl['zoom']
    else:
        z0 = cam.get('zoom_base', 1.0)
        z1 = z0 * (1.0 + cam.get('deriva_zoom', 0.0) * dur)
    k = bezier(curva(pl['curva_zoom']), u) if pl.get('curva_zoom') else u
    z = z0 + (z1 - z0) * k
    cx, cy = pl.get('centro', (0.5, 0.5))
    if 'centro_fim' in pl:
        cx, cy = cx + (pl['centro_fim'][0] - cx) * k, cy + (pl['centro_fim'][1] - cy) * k
    elif cam.get('deriva_pan'):
        cx += (1 if indice % 2 == 0 else -1) * cam['deriva_pan'] * dur * u / ((z0 + z1) / 2)
    soco = pl.get('soco', cam.get('soco', 0.0))
    if soco:
        z /= 1 + soco * (1 - bezier(CURVAS['soco'], tl / cam.get('soco_duracao', 0.2)))
        # o soco precisa de folga: se o plano começa perto do zoom 1, a câmera fica mais perto
        # no plano todo, para o começo do soco não cair abaixo de 1 (e o soco não sumir)
        z *= max(1.0, (1 + soco) / z0)
    return max(z, 1.0), cx, cy


def camera_de_perto(pl, cam, tl, dur, indice, fator):
    """A câmera da camada de perto (os personagens recortados por cima do cenário), para dar
    profundidade, como numa câmera de verdade: o que está perto anda mais na tela que o fundo.
    A camada de perto anda `fator` vezes o que o cenário anda no plano (o zoom e o pan, da
    deriva ou do próprio plano); o soco do corte é igual nas duas, e no começo do plano as duas
    câmeras são iguais. Com fator 1, é a câmera do cenário. Devolve (zoom, cx, cy)."""
    z, cx, cy = camera_no_instante(pl, cam, tl, dur, indice)
    if fator == 1:
        return z, cx, cy
    sem_soco = dict(pl, soco=0)
    z0, cx0, cy0 = camera_no_instante(sem_soco, cam, 0.0, dur, indice)
    zn, cxn, cyn = camera_no_instante(sem_soco, cam, tl, dur, indice)
    return (max(z * (zn / z0) ** (fator - 1), 1.0), cx + (fator - 1) * (cxn - cx0),
            cy + (fator - 1) * (cyn - cy0))

def distancia_entre_poses(p0, p1, tela):
    """Quantos pixels a peça andou de uma pose para a outra (o maior entre ir para o lado, subir,
    crescer e girar), numa tela de tamanho tela = (largura, altura). Serve para decidir o
    desfoque de movimento."""
    w, h = tela
    alt = max(p0['altura'] * p0['esticar'], p1['altura'] * p1['esticar'])
    return max(abs(p1['x'] - p0['x']) * w,
               abs((p1['base'] - p1['sobe']) - (p0['base'] - p0['sobe'])) * h,
               abs(p1['altura'] * p1['esticar'] - p0['altura'] * p0['esticar']) * h,
               abs(math.radians(p1['angulo'] - p0['angulo'])) * alt * h,
               abs(p1['lx'] - p0['lx']) * alt * h * 0.4)


def _cfg(valor, padrao):
    """true vira o padrão; um dicionário completa o padrão."""
    return dict(padrao, **valor) if isinstance(valor, dict) else dict(padrao)


def _u(tl, ini, dur):
    return min(max((tl - ini) / dur, 0.0), 1.0) if dur > 0 else float(tl >= ini)


def _onda(u):
    """0 → 1 → 0, para os pulsos."""
    return math.sin(math.pi * min(max(u, 0.0), 1.0))


def _pulo(u, altura):
    """Pulo com preparação. Devolve (quanto sobe, esticar): agacha (até 18% do tempo), sobe
    e desce em parábola, esticado (até 82%), e amassa ao cair, assentando com a curva
    "Passa e volta"."""
    if u <= 0 or u >= 1:
        return 0.0, 1.0
    if u < 0.18:
        return 0.0, 1 - 0.10 * bezier(CURVAS['ease out'], u / 0.18)
    if u < 0.82:
        v = (u - 0.18) / 0.64
        return altura * 4 * v * (1 - v), (1 + 0.08 * (1 - 2 * v)) if v < 0.5 else (1 + 0.05 * (2 * v - 1))
    return 0.0, 0.88 + 0.12 * bezier(CURVAS['passa e volta'], (u - 0.82) / 0.18)


def _tremida(tl, forca):
    """Deslocamento (dx, dy) aleatório, mas sempre igual para o mesmo instante."""
    r = random.Random(int(tl * 60))
    return forca * r.uniform(-1, 1), forca * 0.7 * r.uniform(-1, 1)


ENTRADAS = ('baixo', 'esquerda', 'direita', 'pulo')
PADROES = {
    'entra': {'duracao': 0.35, 'curva': 'passa e volta'},
    'pulo': {'duracao': 0.6, 'altura': 0.10},
    'pulinho': {'duracao': 0.35, 'altura': 0.035},
    'susto': {'duracao': 0.5, 'altura': 0.03, 'forca': 0.007},
    'treme': {'duracao': 0.4, 'forca': 0.006},
    'anda': {'duracao': 1.0, 'curva': 'easy ease', 'passos': 2.2},
    'vira': {'duracao': 0.25},
    'sai': {'duracao': 0.3, 'curva': 'ease in'},
    'respira': {'forca': 0.012, 'periodo': 2.6},
    'balanca': {'graus': 3.5, 'periodo': 2.4},
    'fala': {'forca': 0.03, 'duracao': 0.2},
}


def _deslocamento(para, k, x, altura):
    """(dx, dy) de uma entrada ou saída, com k indo de 0 (no lugar) a 1 (fora da tela)."""
    if para == 'baixo':
        return 0.0, k * altura * 1.05
    if para == 'esquerda':
        return -k * (x + 0.45), 0.0
    if para == 'direita':
        return k * (1.45 - x), 0.0
    raise ValueError(f'direção desconhecida: {para} (use baixo, esquerda ou direita)')


def pose(c, tl, batidas=()):
    """Como a peça está tl segundos depois de a camada começar. Devolve um dicionário:
    x (centro), base (linha do chão), altura (frações da tela), angulo (graus, girando pelos
    pés; positivo gira para a esquerda), esticar (altura x esticar e largura / esticar),
    sobe (quanto a peça está acima do chão, para a sombra ficar no chão) e lx (largura de
    1 a -1: negativo é a peça virada). batidas: instantes das palavras, em segundos desde o
    começo da camada, para os pulinhos da fala."""
    chaves = c.get('chaves', [])
    x = valor_nas_chaves(chaves, 'x', tl, c.get('x', 0.5))
    base = valor_nas_chaves(chaves, 'base', tl, c.get('base', 1.0))
    altura = valor_nas_chaves(chaves, 'altura', tl, c.get('altura', 0.8))
    angulo = valor_nas_chaves(chaves, 'angulo', tl, c.get('angulo', 0.0))
    esticar, sobe, lx, dx, dy = 1.0, 0.0, 1.0, 0.0, 0.0

    if c.get('entra'):
        e = c['entra']
        cfg = _cfg(e if isinstance(e, dict) else {'de': e}, PADROES['entra'])
        if cfg['de'] not in ENTRADAS:
            raise ValueError(f"entrada desconhecida: {cfg['de']} (use {', '.join(ENTRADAS)})")
        k = bezier(curva(cfg['curva']), _u(tl, 0.0, cfg['duracao']))
        if cfg['de'] == 'pulo':
            altura *= max(k, 0.05)
        else:
            ex, ey = _deslocamento(cfg['de'], 1 - k, x, altura)
            dx, dy = dx + ex, dy + ey

    for a in sorted(c.get('acoes', []), key=lambda a: a['em']):
        tipo = a['tipo']
        if tipo not in PADROES or tipo in ('entra', 'respira', 'balanca', 'fala'):
            raise ValueError(f'ação desconhecida: {tipo}')
        cfg = _cfg(a, PADROES[tipo])
        u = _u(tl, a['em'], cfg['duracao'])
        if tipo in ('pulo', 'pulinho'):
            s, f = _pulo(u, cfg['altura'])
            sobe, esticar = sobe + s, esticar * f
        elif tipo == 'susto':
            s, f = _pulo(_u(tl, a['em'], cfg['duracao'] * 0.45), cfg['altura'])
            sobe, esticar = sobe + s, esticar * f
            if 0 < u < 1:
                tx, ty = _tremida(tl, cfg['forca'] * (1 - u))
                dx, dy = dx + tx, dy + ty
        elif tipo == 'treme':
            if 0 < u < 1:
                tx, ty = _tremida(tl, cfg['forca'] * (1 - u))
                dx, dy = dx + tx, dy + ty
        elif tipo == 'anda':
            x = x + (cfg['ate'] - x) * bezier(curva(cfg['curva']), u)
            if 0 < u < 1:
                fase = (tl - a['em']) * cfg['passos']
                sobe += 0.012 * abs(math.sin(math.pi * fase))
                angulo += 2.5 * math.sin(math.pi * fase)
        elif tipo == 'vira':
            lx *= math.cos(math.pi * bezier(CURVAS['easy ease'], u))
        elif tipo == 'sai':
            k = bezier(curva(cfg['curva']), u)
            ex, ey = _deslocamento(cfg.get('para', 'baixo'), k, x, altura)
            dx, dy = dx + ex, dy + ey

    for tr in c.get('trocas', []):
        if 0 <= tl - tr['em'] < 0.14 and tr.get('pulinho', False):
            esticar *= 1 - 0.045 * _onda((tl - tr['em']) / 0.14)

    if c.get('respira'):
        cfg = _cfg(c['respira'], PADROES['respira'])
        esticar *= 1 + cfg['forca'] * math.sin(2 * math.pi * tl / cfg['periodo'])
    if c.get('balanca'):
        cfg = _cfg(c['balanca'], PADROES['balanca'])
        angulo += cfg['graus'] * math.sin(2 * math.pi * tl / cfg['periodo'])
    if c.get('fala'):
        cfg = _cfg(c['fala'], PADROES['fala'])
        for b in batidas:
            if 0 <= tl - b < cfg['duracao']:
                p = _onda((tl - b) / cfg['duracao'])
                esticar *= 1 + cfg['forca'] * p
                sobe += cfg['forca'] * 0.25 * p

    if abs(lx) < 0.05:
        lx = math.copysign(0.05, lx)
    return {'x': x + dx, 'base': base + dy, 'altura': altura, 'angulo': angulo,
            'esticar': esticar, 'sobe': sobe, 'lx': lx}
