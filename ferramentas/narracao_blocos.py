# Uso: python3 -I ferramentas/narracao_blocos.py ROTEIRO.md PASTA_SAIDA [--a-partir "COMEÇO DA LINHA"] [--max 1800]
#
# Divide a narração de um roteiro nosso (tabelas "| Tempo | Narração | Imagem | Som |") em blocos
# para a ElevenLabs e escreve um PASTA_SAIDA/NN-nome/pedido.json por bloco, com os ajustes da
# voz 3 (os mesmos do vídeo modelo), o texto de antes e o de depois. Cada parte do roteiro
# ("### tempo · nome") vira um ou mais blocos de até --max caracteres, sempre cortados entre
# linhas. As palavras da "Legenda em vermelho" de cada parte vão em MAIÚSCULAS, para a voz dar
# ênfase, como no vídeo modelo (só a primeira vez de cada uma no bloco, para não pesar). Não gasta nada: depois, rode narrar.py em cada pasta.
import argparse, json, os, re, unicodedata

AJUSTES = {
    "voz": "Kromo - narrador (voz 3)",
    "voice_id": "UrwlBwt9ZeZjLAezplhj",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {"stability": 0.35, "similarity_boost": 0.8, "style": 0.45, "use_speaker_boost": True},
    "seed": 11,
}

def nome_curto(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:30]

def ler_partes(texto):
    partes, atual = [], None
    linhas = texto.split('\n')
    i = 0
    while i < len(linhas):
        ln = linhas[i]
        if ln.startswith('### '):
            atual = {'nome': ln[4:].strip(), 'linhas': [], 'vermelho': []}
            partes.append(atual)
        elif ln.startswith('## '):
            atual = None
        elif atual is not None and ln.startswith('| ') and not ln.startswith('| Tempo') and not ln.startswith('|---'):
            cel = [c.strip() for c in ln.strip().strip('|').split('|')]
            if len(cel) >= 2 and cel[1]:
                atual['linhas'].append(cel[1])
        elif atual is not None and ln.startswith('Legenda em vermelho:'):
            txt = ln.split(':', 1)[1]
            while not txt.rstrip().endswith('.') and i + 1 < len(linhas) and linhas[i + 1].strip():
                i += 1
                txt += ' ' + linhas[i]
            atual['vermelho'] += [p.strip(' .') for p in txt.split(',') if p.strip(' .')]
        i += 1
    return [p for p in partes if p['linhas']]

def enfatizar(texto, palavras):
    for p in sorted(palavras, key=len, reverse=True):
        texto = re.sub(r'(?<!\w)' + re.escape(p) + r'(?!\w)', p.upper(), texto, count=1, flags=re.IGNORECASE)
    return re.sub(r'\.\.\.\s+\.\.\.', '... ', texto)

def blocos(partes, maximo, minimo=300):
    saida = []
    for parte in partes:
        tamanho = len(' '.join(parte['linhas']))
        if saida and tamanho < minimo:
            saida[-1] = (saida[-1][0], saida[-1][1] + parte['linhas'], saida[-1][2] + parte['vermelho'])
            continue
        pedacos = -(-tamanho // maximo)
        alvo = tamanho / pedacos
        atual = []
        for ln in parte['linhas']:
            if atual and len(' '.join(atual)) >= alvo and len(saida) - len([1 for b in saida if b[0] is parte]) >= 0 and sum(1 for b in saida if b[0] is parte) < pedacos - 1:
                saida.append((parte, atual, parte['vermelho']))
                atual = []
            atual.append(ln)
        if atual:
            saida.append((parte, atual, parte['vermelho']))
    return saida

def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument('roteiro'); a.add_argument('saida')
    a.add_argument('--a-partir', default=None, help='começa na linha que começa com este texto')
    a.add_argument('--max', type=int, default=1800)
    o = a.parse_args()
    partes = ler_partes(open(o.roteiro, encoding='utf-8').read())
    if o.a_partir:
        for k, p in enumerate(partes):
            idx = [j for j, l in enumerate(p['linhas']) if l.startswith(o.a_partir)]
            if idx:
                antes = ' '.join(l for q in partes[:k] for l in q['linhas']) + ' ' + ' '.join(p['linhas'][:idx[0]])
                p['linhas'] = p['linhas'][idx[0]:]
                partes = partes[k:]
                break
        else:
            raise SystemExit('não achei a linha de --a-partir')
    else:
        antes = ''
    bs = blocos(partes, o.max)
    textos = [enfatizar(' '.join(ls), v) for p, ls, v in bs]
    os.makedirs(o.saida, exist_ok=True)
    total = 0
    for n, ((p, ls, v), t) in enumerate(zip(bs, textos), 1):
        pasta = os.path.join(o.saida, f'{n:02d}-{nome_curto(p["nome"])}')
        os.makedirs(pasta, exist_ok=True)
        ped = dict(AJUSTES)
        prev = textos[n - 2] if n > 1 else enfatizar(antes.strip(), p['vermelho'])
        if prev:
            ped['previous_text'] = prev[-300:]
        ped['text'] = t
        if n < len(textos):
            ped['next_text'] = textos[n][:300]
        json.dump(ped, open(os.path.join(pasta, 'pedido.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        total += len(t)
        print(f'{pasta}: {len(t)} caracteres')
    print(f'{len(bs)} blocos, {total} caracteres, uns {round(total * 0.44)} créditos')

if __name__ == '__main__':
    main()
