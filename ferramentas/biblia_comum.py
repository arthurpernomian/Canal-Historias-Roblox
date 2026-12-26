"""O que todos os programas da bíblia padrão usam igual (criado em 26/12/2026).

A bíblia padrão (`cerebro/biblia/BIBLIA-PADRAO.md`, revisão em `docs/recebidos/revisao-identidades-2026-12-26/`) pede que todas as
medidas saiam das mesmas definições. Este módulo é o endereço único delas:

- R01: uma lista de eventos de corte com estado (bruto, retido, validado); toda taxa sai da mesma lista e do mesmo estado.
- R08 e F12: janelas com início incluído e fim excluído ("antes de 2 s" = [0, 2)).
- R46: taxa = 60 × fronteiras ÷ segundos.
- R19: um formato só de fala (id, ini, fim, palavra, falante), lido de todos os formatos do projeto, recusando o que não fecha.
- R18: um formato só de tabela de planos (id, ini, fim, dur), lido das duas tabelas antigas.
- R23: ocupação da fala pela união dos intervalos (nunca passa de 100%).
- R30: razão só com base positiva estável.
- R35: matiz com média circular, omitida quando não há cor.
- R22: sílabas com regras do português (hiato com acento, algarismos por extenso); continua aproximado.
- R12 e R45: hash do arquivo e versão do programa para guardar junto de toda medida.
"""
import csv
import hashlib
import json
import math
import os
import re
import subprocess

VERSAO = '2026-12-26.1'

# ---------------------------------------------------------------- arquivos e versões

def hash_arquivo(caminho, limite=None):
    """SHA-256 do arquivo (inteiro, ou dos primeiros `limite` bytes para vídeos enormes lidos do Drive)."""
    h = hashlib.sha256()
    lido = 0
    with open(caminho, 'rb') as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
            lido += len(b)
            if limite and lido >= limite:
                break
    return h.hexdigest()


def versao_do_programa(caminho_py):
    """Commit do git em que o programa foi mudado pela última vez (ou 'sem-git')."""
    try:
        r = subprocess.run(['git', 'log', '-1', '--format=%h', '--', caminho_py], capture_output=True, text=True,
                           cwd=os.path.dirname(os.path.abspath(caminho_py)), timeout=10)
        return r.stdout.strip() or 'sem-commit'
    except Exception:
        return 'sem-git'


def gravar_meta(caminho_saida, **campos):
    """Grava <saida>.meta.json ao lado de uma medida: programa, versão, hash da entrada e opções."""
    meta = {'versao_comum': VERSAO, **campos}
    with open(caminho_saida + '.meta.json', 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    return meta

# ---------------------------------------------------------------- tempo e janelas

def dentro(t, ini, fim):
    """Janela com início incluído e fim excluído: [ini, fim)."""
    return ini <= t < fim


def taxa_por_minuto(n_fronteiras, segundos):
    """60 × fronteiras ÷ segundos (R46). Sem duração, não há taxa."""
    if segundos is None or segundos <= 0:
        return None
    return 60.0 * n_fronteiras / segundos

# ---------------------------------------------------------------- eventos de corte (R01, R02)

ESTADOS = ('bruto', 'retido', 'validado')
MIN_QUADROS_ENTRE_CORTES = 3   # um clarão ou pisca menor que isto gera dois picos e conta como um evento


def eventos_de_corte(quadros, chave_corte='corte', chave_t='t'):
    """Uma lista de eventos a partir das linhas do quadro a quadro.

    Cada evento: {'quadro': índice base 0 do 1º quadro novo, 't': tempo dele, 'estado': 'bruto' ou 'retido'}.
    'retido' = sobrou depois do filtro de pisca (picos a menos de MIN_QUADROS_ENTRE_CORTES do último retido viram um).
    Todo corte medido é CANDIDATO (R02); 'validado' só vem da revisão humana (aplicar_validacao).
    """
    eventos, ultimo = [], None
    for i, l in enumerate(quadros):
        if i == 0 or str(l[chave_corte]) not in ('1', '1.0', 'True'):
            continue
        estado = 'retido'
        if ultimo is not None and i - ultimo < MIN_QUADROS_ENTRE_CORTES:
            estado = 'bruto'
        else:
            ultimo = i
        eventos.append({'quadro': i, 't': float(l[chave_t]), 'estado': estado})
    return eventos


def aplicar_validacao(eventos, validados_t, tolerancia_s):
    """Marca 'validado' os eventos que casam um a um (pareamento único) com os tempos da revisão humana.

    Devolve (eventos, perdidos): perdidos = cortes da revisão sem evento perto (o detector perdeu).
    """
    usados = set()
    for e in eventos:
        e.pop('validado', None)
    perdidos = []
    for tv in sorted(validados_t):
        melhor, dist = None, None
        for k, e in enumerate(eventos):
            if k in usados:
                continue
            d = abs(e['t'] - tv)
            if d <= tolerancia_s and (dist is None or d < dist):
                melhor, dist = k, d
        if melhor is None:
            perdidos.append(tv)
        else:
            usados.add(melhor)
            eventos[melhor]['validado'] = True
    return eventos, perdidos


def contar(eventos, estado='retido', ini=0.0, fim=float('inf')):
    """Fronteiras no estado pedido dentro de [ini, fim). 'retido' inclui os validados retidos."""
    def ok(e):
        if estado == 'validado':
            return e.get('validado', False)
        if estado == 'retido':
            return e['estado'] == 'retido'
        return True   # bruto: todos
    return sum(1 for e in eventos if ok(e) and dentro(e['t'], ini, fim))


def gravar_eventos(caminho, eventos):
    with open(caminho, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['quadro', 't', 'estado', 'validado', 'classe'])
        for e in eventos:
            w.writerow([e['quadro'], round(e['t'], 4), e['estado'], int(e.get('validado', False)),
                        e.get('classe', 'candidato')])


def ler_eventos(caminho):
    out = []
    for r in csv.DictReader(open(caminho, encoding='utf-8')):
        out.append({'quadro': int(r['quadro']), 't': float(r['t']), 'estado': r['estado'],
                    'validado': r.get('validado') == '1', 'classe': r.get('classe', 'candidato')})
    return out

# ---------------------------------------------------------------- fala (R19, R23)

def carregar_fala(caminho_ou_dados):
    """Lê a fala de qualquer formato do projeto e devolve [{'id', 'ini', 'fim', 'palavra', 'falante'}] em ordem.

    Formatos aceitos:
    - narração: {"palavras": [[ini, fim, palavra], ...]}
    - transcrever_local: {"segmentos": [{"palavras": [[ini, fim, palavra], ...]}]}
    - comum: {"fala": [{"ini", "fim", "palavra", "falante"?}, ...]}
    - ElevenLabs/montagem: {"words": [{"start", "end", "text", "type"?}]} (só type == "word" ou sem type)
    Para (SystemExit) em formato desconhecido, tempo faltando, fim antes do início ou tempo negativo.
    """
    dados = caminho_ou_dados
    origem = 'dados'
    if isinstance(caminho_ou_dados, (str, os.PathLike)):
        origem = str(caminho_ou_dados)
        dados = json.load(open(caminho_ou_dados, encoding='utf-8'))
    brutas = None
    if isinstance(dados, dict):
        if 'fala' in dados:
            brutas = dados['fala']
        elif 'palavras' in dados:
            brutas = dados['palavras']
        elif 'segmentos' in dados:
            brutas = [p for s in dados['segmentos'] for p in s.get('palavras', [])]
        elif 'words' in dados:
            brutas = [w for w in dados['words'] if w.get('type', 'word') == 'word']
    if brutas is None:
        raise SystemExit(f'{origem}: formato de fala desconhecido')
    fala = []
    for p in brutas:
        if isinstance(p, dict):
            ini = p.get('ini', p.get('start'))
            fim = p.get('fim', p.get('end'))
            w = p.get('palavra', p.get('text'))
            quem = p.get('falante', p.get('speaker_id', 'narrador'))
        else:
            ini, fim, w = p[0], p[1], p[2]
            quem = p[3] if len(p) > 3 else 'narrador'
        if ini is None or fim is None or w is None:
            raise SystemExit(f'{origem}: palavra sem tempo ou sem texto: {p!r}')
        ini, fim = float(ini), float(fim)
        if ini < 0 or fim < ini:
            raise SystemExit(f'{origem}: tempo impossível em {p!r}')
        fala.append({'ini': ini, 'fim': fim, 'palavra': str(w).strip(), 'falante': str(quem)})
    fala.sort(key=lambda x: (x['ini'], x['fim']))
    for i, p in enumerate(fala):
        p['id'] = i
    return fala


def palavra_por_indice(fala, indice):
    """A palavra de índice pedido; índice fora da lista para com erro (R19: antes virava 'fim + 0,3 s')."""
    if not isinstance(indice, int) or indice < 0 or indice >= len(fala):
        raise SystemExit(f'índice de palavra {indice!r} fora da fala (0 a {len(fala) - 1})')
    return fala[indice]


def uniao_intervalos(intervalos):
    """Junta intervalos que se sobrepõem. Devolve a lista unida, em ordem."""
    out = []
    for a, b in sorted((float(a), float(b)) for a, b in intervalos if b > a):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(x) for x in out]


def ocupacao(intervalos, duracao):
    """Fração do vídeo com fala, pela união (nunca passa de 1) e a sobreposição em segundos."""
    if not duracao or duracao <= 0:
        return None, None
    soma = sum(b - a for a, b in intervalos if b > a)
    uni = uniao_intervalos(intervalos)
    coberto = sum(b - a for a, b in uni)
    return coberto / duracao, soma - coberto


def pausas(fala, minimo=0.0):
    """Pausas entre palavras pela união; inclui a do começo e a do fim só se pedir (contar à parte)."""
    uni = uniao_intervalos([(p['ini'], p['fim']) for p in fala])
    return [b[0] - a[1] for a, b in zip(uni, uni[1:]) if b[0] - a[1] >= minimo]

# ---------------------------------------------------------------- planos (R18)

def carregar_planos(caminho_ou_linhas):
    """Lê uma tabela de planos de qualquer formato e devolve [{'id', 'ini', 'fim', 'dur'}].

    Aceita colunas (t_ini, dur) do quadro_a_quadro, (inicio, fim) ou (inicio, duracao) do medir_cores, e (ini, fim).
    Para (SystemExit) se não achar os tempos ou se um plano tiver duração <= 0.
    """
    linhas = caminho_ou_linhas
    if isinstance(caminho_ou_linhas, (str, os.PathLike)):
        linhas = list(csv.DictReader(open(caminho_ou_linhas, encoding='utf-8')))
    out = []
    for n, r in enumerate(linhas, 1):
        def num(*chaves):
            for c in chaves:
                if c in r and r[c] not in ('', None):
                    return float(r[c])
            return None
        ini = num('t_ini', 'inicio', 'ini')
        fim = num('fim', 't_fim')
        dur = num('dur', 'duracao')
        if ini is None or (fim is None and dur is None):
            raise SystemExit(f'plano {n}: sem tempo de início e fim/duração ({list(r)})')
        if fim is None:
            fim = ini + dur
        if dur is None:
            dur = fim - ini
        if dur <= 0:
            raise SystemExit(f'plano {n}: duração {dur}')
        pid = r.get('plano') or r.get('id') or str(n)
        out.append({'id': str(pid), 'ini': ini, 'fim': fim, 'dur': dur})
    return out

# ---------------------------------------------------------------- contas seguras (R30, R35)

def razao_segura(a, b, base_minima=0.005):
    """a / b só quando b é uma base positiva estável; senão None (antes um piso de 0,0001 dava 1.135×)."""
    if a is None or b is None or b < base_minima:
        return None
    return a / b


def matiz_circular(matizes_graus, pesos=None, peso_minimo=0.1):
    """Matiz médio pelo círculo (vermelhos de 2° e 358° dão ~0°, não 180°).

    pesos = saturação de cada amostra (0 a 1). Sem cor suficiente (peso médio < peso_minimo), devolve None.
    """
    if not matizes_graus:
        return None
    if pesos is None:
        pesos = [1.0] * len(matizes_graus)
    if sum(pesos) / len(pesos) < peso_minimo:
        return None
    x = sum(w * math.cos(math.radians(h)) for h, w in zip(matizes_graus, pesos))
    y = sum(w * math.sin(math.radians(h)) for h, w in zip(matizes_graus, pesos))
    if math.hypot(x, y) < 1e-9:
        return None
    return math.degrees(math.atan2(y, x)) % 360

# ---------------------------------------------------------------- sílabas (R22: aproximado, calibrar por língua)

_UNID = ['zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze',
         'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove']
_DEZ = ['', '', 'vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta', 'noventa']
_CEM = ['', 'cento', 'duzentos', 'trezentos', 'quatrocentos', 'quinhentos', 'seiscentos', 'setecentos', 'oitocentos',
        'novecentos']


def numero_por_extenso(n):
    """0 a 999.999 em português (para contar sílabas de algarismos)."""
    n = int(n)
    if n < 20:
        return _UNID[n]
    if n < 100:
        d, u = divmod(n, 10)
        return _DEZ[d] + (' e ' + _UNID[u] if u else '')
    if n == 100:
        return 'cem'
    if n < 1000:
        c, r = divmod(n, 100)
        return _CEM[c] + (' e ' + numero_por_extenso(r) if r else '')
    if n < 1000000:
        m, r = divmod(n, 1000)
        return ('mil' if m == 1 else numero_por_extenso(m) + ' mil') + (' e ' + numero_por_extenso(r) if r else '')
    return str(n)


def silabas(palavra, idioma='pt'):
    """Sílabas aproximadas. Em português: grupos de vogais, separando hiato com vogal acentuada (saú-de, pa-ís) e
    'i'/'u' tônicos antes de 'r', 'l', 'z' ou 'nh' no fim; algarismos viram extenso. Outro idioma: só 'en' tem regra;
    o resto devolve None (não comparar línguas sem calibrar, R22)."""
    w = palavra.lower().strip()
    if re.fullmatch(r'\d+', w):
        return sum(silabas(x, 'pt') or 0 for x in numero_por_extenso(w).split()) if idioma == 'pt' else None
    if idioma == 'en':
        w = re.sub(r'[^a-z]', '', w)
        if not w:
            return 0
        if len(w) > 2:
            w = re.sub(r'(?<!l)e$', '', w)
        return max(1, len(re.findall(r'[aeiouy]+', w)))
    if idioma != 'pt':
        return None
    w = re.sub(r'[^a-zà-úçü]', '', w)
    if not w:
        return 0
    n = 0
    for m in re.finditer(r'[aeiouáéíóúâêôãõàü]+', w):
        grupo = m.group()
        antes = w[m.start() - 1] if m.start() else ''
        if antes in 'qg' and grupo[0] in 'uü' and len(grupo) > 1:
            grupo = grupo[1:]   # qu, gu: o 'u' não é sílaba (quan-do, á-gua)
        k = 1
        # hiato: vogal com acento agudo depois de outra vogal começa sílaba nova (sa-ú-de, pa-ís, ra-í-zes)
        k += len(re.findall(r'(?<=[aeiouâêô])[íúáéó]', grupo))
        # 'ia', 'io', 'ua', 'ea', 'eo', 'oa', 'ue', 'ie' no fim do grupo: hiato comum (di-a, ri-o, lu-a, i-dei-a)
        if len(grupo) >= 2 and re.search(r'(ia|io|ua|ea|eo|oa|ie)$', grupo) and not re.search(r'[ãõ]', grupo) \
                and not (antes in 'qg' and m.group()[0] in 'uü' and len(grupo) == 1):
            k += 1
        n += min(k, len(grupo))
    return max(1, n)
