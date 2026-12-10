# Uso: python3 -I ferramentas/pedidos_zip.py roteiros/<short>/imagens.md SAIDA.zip "Nome do Short"
# Junta os pedidos de imagem de um imagens.md num zip para o ChatGPT: prompts.txt (número, nome do
# arquivo, o que anexar e o prompt) e a folha de 4 vistas do Kromo com o número do pedido no nome.
# Pula os cenários da biblioteca fixa ("Não gerar"). Rode da raiz do repositório.
import re, sys, zipfile, os
md, saida, nome = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(md, encoding='utf-8').read()
kromo_secao = False
pedidos = []
partes = re.split(r'^(#{2,3} .*)$', s, flags=re.M)
atual_h2 = ''
for i in range(1, len(partes), 2):
    h, corpo = partes[i], partes[i+1]
    if h.startswith('## '):
        atual_h2 = h; continue
    if 'não gerar' in h.lower() or 'Não gerar' in corpo[:300] and '```' not in corpo:
        continue
    m = re.search(r'Salve como `imagens/([^`]+)`', corpo)
    p = re.search(r'```\n(.*?)\n```', corpo, re.S)
    if not (m and p):
        continue
    fim = corpo.find('\n\n', m.start())
    linha = corpo[m.start():fim if fim > 0 else len(corpo)].replace('\n', ' ')
    anexos = []
    if 'folha-4-vistas' in linha or 'folha de 4 vistas' in linha or ('O Kromo' in atual_h2 and 'anexe' in atual_h2.lower()):
        anexos.append('folha-4-vistas')
    for f in re.findall(r'[Aa]nexe a folha (\d+[ab]?)', linha):
        anexos.append('folha ' + f)
    depois = linha[linha.lower().find('anexe'):] if 'anexe' in linha.lower() else ''
    for f in re.findall(r'`imagens/([^`]+)`', depois):
        anexos.append('arquivo ' + f)
    num = h[4:].split('.')[0]
    pedidos.append((num, h[4:].strip(), m.group(1), anexos, p.group(1).strip()))
for q in pedidos:  # troca o arquivo pelo número do pedido que o gera (mesmo que venha depois)
    q[3][:] = ['folha ' + next((r[0] for r in pedidos if r[2] == a[8:]), a[8:]) if a.startswith('arquivo ') else a
               for a in q[3]]
with zipfile.ZipFile(saida, 'w', zipfile.ZIP_DEFLATED) as z:
    txt = [f'{nome}: {len(pedidos)} pedidos de imagem para o ChatGPT.\n',
           'Como fazer: um pedido por conversa (ou por mensagem). Anexe as imagens indicadas, na ordem, e cole o texto.',
           'Cenários e cenas: peça a imagem em pé (retrato). Folhas e objetos: fundo transparente (PNG).',
           'Salve cada imagem com o nome indicado e me mande tudo num zip.\n']
    for num, tit, arq, anexos, prompt in pedidos:
        lista = []
        for k, a in enumerate(anexos, 1):
            if a == 'folha-4-vistas':
                ref = f'pedido-{num}-anexo-{k}-folha-4-vistas.png'
                z.write('producao/avatar/oficial/folha-4-vistas.png', ref)
                lista.append(ref)
            else:
                lista.append(f'a imagem que você gerou no pedido {a.split()[1]}')
        txt.append('=' * 70)
        txt.append(f'PEDIDO {num}: {tit}')
        txt.append(f'Salve como: {arq}')
        txt.append('Anexe: ' + ('; '.join(f'{k}) {l}' for k, l in enumerate(lista, 1)) if lista else 'nada'))
        txt.append('-' * 70)
        txt.append(prompt + '\n')
    z.writestr('prompts.txt', '\n'.join(txt))
print(len(pedidos), [p[0] for p in pedidos])
