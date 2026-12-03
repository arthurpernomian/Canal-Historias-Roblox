# Uso: python3 -I roteiro_medir.py ROTEIRO.md [--ppm 230] [--preencher] [--onde TERMO ...] [--comparar TRANSCRICAO ...]
# Mede um roteiro nosso (tabelas "| Tempo | Narração | Imagem | Som |"): o começo estimado de cada linha e de
# cada bloco, palavras, falas entre aspas, palavras por frase, linhas (cortes) e efeitos por minuto.
# Avisa algarismos e sinais na narração (a voz lê o que está escrito) e aspas sem par.
# --preencher escreve os tempos na coluna Tempo; --onde diz em que tempo um termo aparece;
# --comparar procura sequências de 6 palavras iguais às de outra transcrição (regra de não copiar).
import argparse
import re

CABECALHO = re.compile(r'^\|\s*Tempo\s*\|\s*Narração\s*\|\s*Imagem\s*\|\s*Som\s*\|$')
SEPARADOR = re.compile(r'^\|[\s:|-]+\|$')
ASPAS = re.compile(r'“([^”]*)”|"([^"]*)"')
SINAL = re.compile(r'\S*[0-9%+=º°ª/&$@#]\S*')


def ler_linhas(texto):
    linhas, parte, bloco, na_tabela = [], '', '', False
    for i, linha in enumerate(texto.split('\n')):
        s = linha.strip()
        if s.startswith('### ') or s.startswith('## '):
            if s.startswith('### '):
                bloco = s[4:].strip()
            else:
                parte, bloco = s[3:].strip(), ''
            na_tabela = False
        elif CABECALHO.match(s):
            na_tabela = True
        elif na_tabela and not s.startswith('|'):
            na_tabela = False
        elif na_tabela and not SEPARADOR.match(s):
            c = [x.strip() for x in s.strip('|').split('|')]
            if len(c) != 4:
                raise ValueError(f'linha {i + 1}: esperava 4 colunas e achei {len(c)}')
            linhas.append({'parte': parte, 'bloco': bloco, 'narracao': c[1], 'imagem': c[2],
                           'som': c[3], 'indice': i})
    return linhas


def palavras(texto):
    return sum(1 for t in texto.split() if re.search(r'\w', t))


def palavras_entre_aspas(texto):
    return sum(palavras(a or b) for a, b in ASPAS.findall(texto))


def frases(texto):
    # Reticências são pausa de suspense, não fim de frase. Texto depois do último ponto conta como uma frase.
    t = re.sub(r'\.{2,}|…', ' ', texto).strip()
    fins = list(re.finditer(r'[.!?]+(?=[\s”"]|$)', t))
    resto = t[fins[-1].end():] if fins else t
    return len(fins) + (1 if palavras(resto) else 0)


def _itens(som):
    return [x.strip().lower() for x in som.split(';') if x.strip()]


def efeitos(som):
    return sum(1 for x in _itens(som) if x.startswith('efeito'))


def pausa(som):
    for x in _itens(som):
        m = re.match(r'pausa\s+(\d+(?:[.,]\d+)?)\s*s\b', x)
        if m:
            return float(m.group(1).replace(',', '.'))
    return 0.0


def duracao(linha, ppm):
    return pausa(linha['som']) + palavras(linha['narracao']) * 60 / ppm


def tempos(linhas, ppm):
    t, saida = 0.0, []
    for linha in linhas:
        saida.append(t)
        t += duracao(linha, ppm)
    return saida


def mmss(segundos):
    s = int(segundos + 1e-6)
    return f'{s // 60}:{s % 60:02d}'


def preencher(texto, ppm):
    linhas = ler_linhas(texto)
    partes = texto.split('\n')
    for linha, t in zip(linhas, tempos(linhas, ppm)):
        partes[linha['indice']] = re.sub(r'^(\s*)\|[^|]*\|', lambda m: f'{m.group(1)}| {mmss(t)} |',
                                         partes[linha['indice']], count=1)
    return '\n'.join(partes)


def avisos(narracao):
    saida = [f'escreva por extenso: {t}' for t in SINAL.findall(narracao)]
    if narracao.count('“') != narracao.count('”') or narracao.count('"') % 2:
        saida.append('aspas sem par')
    return saida


def avisos_do_bloco(b):
    """Efeitos fora do que o plano.md pede (de 2 a 6 por minuto em cada bloco). Poucos efeitos só
    contam em blocos de 1 minuto ou mais."""
    por_minuto = b['efeitos'] / max(b['dur'], 1e-9) * 60
    if por_minuto > 6 or (por_minuto < 2 and b['dur'] >= 60):
        return [f'{por_minuto:.1f} efeitos por minuto (o plano pede de 2 a 6)'.replace('.', ',')]
    return []


def _normal(texto):
    return re.sub(r'[^\w\s]', ' ', texto.lower()).split()


def trechos_iguais(nosso, deles, n=6):
    a, b = _normal(nosso), _normal(deles)
    deles_n = {tuple(b[i:i + n]) for i in range(len(b) - n + 1)}
    iguais = [i for i in range(len(a) - n + 1) if tuple(a[i:i + n]) in deles_n]
    trechos = []
    for i in iguais:
        if trechos and i == trechos[-1][1] - n + 1:
            trechos[-1][1] = i + n
        else:
            trechos.append([i, i + n])
    saida = []
    for ini, fim in trechos:
        t = ' '.join(a[ini:fim])
        if t not in saida:
            saida.append(t)
    return saida


def onde(linhas, termo, ppm):
    t = termo.lower()
    return [ts for linha, ts in zip(linhas, tempos(linhas, ppm))
            if t in linha['narracao'].lower() or t in linha['imagem'].lower()]


def resumo(linhas, ppm):
    blocos = {}
    for linha, t in zip(linhas, tempos(linhas, ppm)):
        b = blocos.setdefault((linha['parte'], linha['bloco']), dict(
            inicio=t, dur=0.0, pal=0, aspas=0, frases=0, efeitos=0, linhas=0, texto=[]))
        b['dur'] += duracao(linha, ppm)
        b['pal'] += palavras(linha['narracao'])
        b['aspas'] += palavras_entre_aspas(linha['narracao'])
        b['efeitos'] += efeitos(linha['som'])
        b['linhas'] += 1
        b['texto'].append(linha['narracao'])
    for b in blocos.values():
        # Uma frase pode começar numa linha e terminar na seguinte (o corte cai no meio dela).
        b['frases'] = frases(' '.join(b.pop('texto')))
    return blocos


def _linha_resumo(nome, b):
    minutos = max(b['dur'], 1e-9) / 60
    return (f"{nome[:38]:38} {mmss(b['inicio']) if 'inicio' in b else '':>6} {mmss(b['dur']):>7} "
            f"{b['pal']:>8} {round(100 * b['aspas'] / max(b['pal'], 1)):>5}% "
            f"{b['pal'] / max(b['frases'], 1):>9.1f} {b['linhas'] / minutos:>10.0f} "
            f"{b['efeitos'] / minutos:>11.1f}")


def main():
    p = argparse.ArgumentParser(description='Mede um roteiro nosso.')
    p.add_argument('roteiro')
    p.add_argument('--ppm', type=float, default=230, help='palavras por minuto (padrão: 230)')
    p.add_argument('--preencher', action='store_true', help='escreve os tempos na coluna Tempo')
    p.add_argument('--onde', nargs='+', default=[], metavar='TERMO')
    p.add_argument('--comparar', nargs='+', default=[], metavar='TRANSCRICAO')
    a = p.parse_args()

    texto = open(a.roteiro, encoding='utf-8').read()
    if a.preencher:
        texto = preencher(texto, a.ppm)
        with open(a.roteiro, 'w', encoding='utf-8') as f:
            f.write(texto)
    linhas = ler_linhas(texto)
    ts = tempos(linhas, a.ppm)

    print(f"{'bloco':38} {'começo':>6} {'duração':>7} {'palavras':>8} {'aspas':>6} "
          f"{'pal/frase':>9} {'linhas/min':>10} {'efeitos/min':>11}")
    total = dict(dur=0.0, pal=0, aspas=0, frases=0, efeitos=0, linhas=0)
    parte = None
    for (pt, bloco), b in resumo(linhas, a.ppm).items():
        if pt != parte:
            print(f'[{pt}]')
            parte = pt
        print(_linha_resumo(bloco, b))
        for k in total:
            total[k] += b[k]
    print(_linha_resumo('TOTAL', total))

    lista = [(mmss(t), av) for linha, t in zip(linhas, ts) for av in avisos(linha['narracao'])]
    lista += [(mmss(b['inicio']), f'bloco "{bloco}": {av}')
              for (_, bloco), b in resumo(linhas, a.ppm).items() for av in avisos_do_bloco(b)]
    print('\navisos:', 'nenhum' if not lista else '')
    for t, av in lista:
        print(f'  {t} {av}')
    for termo in a.onde:
        achados = onde(linhas, termo, a.ppm)
        print(f'onde "{termo}":', ', '.join(mmss(t) for t in achados) or 'não aparece')
    nosso = ' '.join(linha['narracao'] for linha in linhas)
    for arq in a.comparar:
        deles = re.sub(r'\[\d+:\d+(?::\d+)?\]', ' ', open(arq, encoding='utf-8').read())
        iguais = trechos_iguais(nosso, deles)
        print(f'\ntrechos iguais a {arq}:', 'nenhum' if not iguais else '')
        for t in iguais:
            print(f'  "{t}"')


if __name__ == '__main__':
    main()
