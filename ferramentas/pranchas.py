# Monta as pranchas da biblioteca (cerebro/biblioteca/pranchas/): imagens fixas, com o id de cada
# item escrito embaixo, para a IA olhar a biblioteca inteira em poucas imagens (a IA não assiste
# vídeo nem abre a página HTML). Saem: as expressões e as poses do Kromo, os movimentos (cada um
# numa tira de 5 quadros, feita com o motor de verdade), as curvas, os temas e os cenários.
# Refaça quando a biblioteca mudar (biblioteca.json, peças, motor de movimento).
#
# Uso: python3 -I ferramentas/pranchas.py [--pecas PASTA_DAS_PECAS] [--saida PASTA]
# Sem --pecas, as peças do Kromo são geradas com ferramentas/avatar_pecas.py.
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import catalogo_movimentos as cm  # noqa: E402
import montar_teste as mt  # noqa: E402
from movimento import CURVAS, VARIAS_CHAVES, bezier, curva  # noqa: E402

BIB = os.path.join(RAIZ, 'cerebro', 'biblioteca')
NEGRITO = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
TEXTO = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FUNDO, ESCURO, SUAVE, VERDE = (246, 245, 241), (29, 29, 31), (93, 93, 102), (47, 125, 50)


def fonte(arq, tam):
    return ImageFont.truetype(arq, tam)


def quebrar(d, texto, f, largura):
    linhas, atual = [], ''
    for palavra in texto.split(' '):
        teste = (atual + ' ' + palavra).strip()
        if d.textlength(teste, font=f) <= largura or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    return linhas + ([atual] if atual else [])


def cabecalho(titulo, subtitulo, largura):
    img = Image.new('RGB', (largura, 86), FUNDO)
    d = ImageDraw.Draw(img)
    d.text((24, 14), titulo, font=fonte(NEGRITO, 30), fill=ESCURO)
    d.text((24, 54), subtitulo, font=fonte(TEXTO, 18), fill=SUAVE)
    return img


def empilhar(partes, saida):
    largura = max(p.width for p in partes)
    img = Image.new('RGB', (largura, sum(p.height for p in partes)), FUNDO)
    y = 0
    for p in partes:
        img.paste(p, (0, y))
        y += p.height
    img.save(saida, quality=86)
    print(f'{saida}: {img.width}x{img.height}')


def grade_de_pecas(itens, pasta_assets, cols, cel, titulo, subtitulo, saida):
    """itens: (id, status). As que faltam aparecem como caixa vazia com o id."""
    w, h = cel
    linhas = math.ceil(len(itens) / cols)
    corpo = Image.new('RGB', (cols * w, linhas * h), FUNDO)
    d = ImageDraw.Draw(corpo)
    f = fonte(TEXTO, 15)
    for i, (ident, status) in enumerate(itens):
        x, y = (i % cols) * w, (i // cols) * h
        arq = os.path.join(pasta_assets, ident + '.webp')
        d.rounded_rectangle((x + 6, y + 6, x + w - 6, y + h - 6), radius=10,
                            fill=(255, 255, 255) if status == 'pronto' else (236, 233, 226),
                            outline=(222, 219, 211))
        if status == 'pronto' and os.path.exists(arq):
            p = Image.open(arq).convert('RGBA')
            esc = min((w - 24) / p.width, (h - 52) / p.height)
            p = p.resize((max(1, round(p.width * esc)), max(1, round(p.height * esc))), Image.LANCZOS)
            corpo.paste(p, (x + (w - p.width) // 2, y + 12 + (h - 52 - p.height) // 2), p)
        else:
            d.text((x + w / 2, y + (h - 40) / 2), 'falta gerar', font=fonte(TEXTO, 17), fill=SUAVE, anchor='mm')
        rot = ident.replace('expressao-', '')
        d.text((x + w / 2, y + h - 24), rot, font=f, fill=ESCURO if status == 'pronto' else SUAVE, anchor='mm')
    empilhar([cabecalho(titulo, subtitulo, corpo.width), corpo], saida)


def quadros_dos_movimentos(pecas, n=5):
    """Para cada demo do catálogo de movimentos (sem repetir título), n quadros do motor."""
    pasta, arq = os.path.split(os.path.abspath(cm.FUNDO))
    planos, tempos, batidas, t = [], [], [], 0.0
    for _, _, dur, pl, bat in cm.DEMOS:
        planos.append(dict(pl, fundo=arq))
        tempos.append((t, t + dur))
        batidas.append([t + b for b in bat])
        t += dur
    m = {'planos': planos, 'camera': {'zoom_base': 1.06, 'deriva_zoom': 0.006, 'deriva_pan': 0.01}}
    stills = [mt.montar_plano(pasta, pecas, pl) for pl in planos]
    inicios = [[a0] * len(st['animadas']) for (a0, _), st in zip(tempos, stills)]
    video = mt.Video(m, tempos, stills, pecas, inicios, [], [], 0, batidas)
    saida, vistos = [], set()
    for (titulo, codigo, dur, _, _), (a0, b0) in zip(cm.DEMOS, tempos):
        if titulo in vistos:
            continue
        vistos.add(titulo)
        qs = [video.imagem(a0 + (b0 - a0) * (0.02 + 0.96 * k / (n - 1))).convert('RGB') for k in range(n)]
        saida.append((titulo, codigo, qs))
    return saida


def tiras(movs, ids_por_demo, por_imagem, saida_base):
    qw, qh, rot_w, lh = 230, 129, 440, 150
    arquivos = []
    for parte in range(math.ceil(len(movs) / por_imagem)):
        grupo = movs[parte * por_imagem:(parte + 1) * por_imagem]
        corpo = Image.new('RGB', (rot_w + 5 * (qw + 8), len(grupo) * lh), FUNDO)
        d = ImageDraw.Draw(corpo)
        for i, (titulo, codigo, qs) in enumerate(grupo):
            y = i * lh
            d.text((20, y + 14), ids_por_demo.get(titulo, ''), font=fonte(NEGRITO, 22), fill=VERDE)
            d.text((20, y + 44), titulo, font=fonte(TEXTO, 18), fill=ESCURO)
            for j, linha in enumerate(quebrar(d, codigo, fonte(TEXTO, 14), rot_w - 36)[:4]):
                d.text((20, y + 72 + j * 18), linha, font=fonte(TEXTO, 14), fill=SUAVE)
            for k, q in enumerate(qs):
                corpo.paste(q.resize((qw, qh), Image.LANCZOS), (rot_w + k * (qw + 8), y + 10))
            d.line((20, y + lh - 2, corpo.width - 20, y + lh - 2), fill=(222, 219, 211), width=1)
        arq = f'{saida_base}-{parte + 1}.jpg'
        empilhar([cabecalho(f'Movimentos do motor ({parte + 1})',
                            'id na biblioteca.json, nome e o pedaço do montagem.json; 5 quadros do começo ao fim',
                            corpo.width), corpo], arq)
        arquivos.append(arq)
    return arquivos


def curvas(saida):
    nomes = list(CURVAS) + list(VARIAS_CHAVES) + ['elástico']
    cols, w, h = 5, 300, 190
    corpo = Image.new('RGB', (cols * w, math.ceil(len(nomes) / cols) * h), FUNDO)
    d = ImageDraw.Draw(corpo)
    for i, nome in enumerate(nomes):
        x, y = (i % cols) * w, (i // cols) * h
        d.rounded_rectangle((x + 8, y + 8, x + w - 8, y + h - 8), radius=10, fill=(255, 255, 255),
                            outline=(222, 219, 211))
        x0, x1, y0, y1 = x + 26, x + w - 26, y + h - 30, y + 50
        for v in (0, 1):
            yy = y0 + (y1 - y0) * v / 1.3 * 1.0
            d.line((x0, yy, x1, yy), fill=(222, 219, 211))
        pts = [(x0 + (x1 - x0) * k / 60, y0 + (y1 - y0) * bezier(curva(nome), k / 60) / 1.3) for k in range(61)]
        d.line(pts, fill=(217, 72, 15), width=3)
        d.text((x + 20, y + 16), nome, font=fonte(TEXTO, 17), fill=ESCURO)
    empilhar([cabecalho('As curvas do motor', 'de 0 a 100% do movimento no tempo; a linha de baixo é 0%, a de cima 100%',
                        corpo.width), corpo], saida)


def temas(bib, saida):
    w, lh = 1500, 116
    corpo = Image.new('RGB', (w, len(bib['temas']) * lh), FUNDO)
    d = ImageDraw.Draw(corpo)
    for i, t in enumerate(bib['temas']):
        y = i * lh
        d.text((20, y + 14), t['id'], font=fonte(NEGRITO, 22), fill=VERDE)
        d.text((20, y + 44), t['nome'], font=fonte(TEXTO, 18), fill=ESCURO)
        for k, cor in enumerate(t['paleta']):
            x = 300 + k * 118
            d.rounded_rectangle((x, y + 14, x + 108, y + 66), radius=8, fill=cor, outline=(200, 200, 200))
            d.text((x + 54, y + 82), cor, font=fonte(TEXTO, 14), fill=SUAVE, anchor='mm')
        for j, linha in enumerate(quebrar(d, t['quando'], fonte(TEXTO, 16), 560)[:3]):
            d.text((910, y + 18 + j * 22), linha, font=fonte(TEXTO, 16), fill=ESCURO)
        d.line((20, y + lh - 2, w - 20, y + lh - 2), fill=(222, 219, 211))
    empilhar([cabecalho('Os temas', 'id, nome, as cores de destaque e quando usar (a linha do prompt está em temas.md)', w),
              corpo], saida)


def cenarios(bib, saida):
    cols, w, h = 4, 380, 260
    itens = bib['cenarios']
    corpo = Image.new('RGB', (cols * w, math.ceil(len(itens) / cols) * h), FUNDO)
    d = ImageDraw.Draw(corpo)
    for i, c in enumerate(itens):
        x, y = (i % cols) * w, (i // cols) * h
        arq = os.path.join(RAIZ, c.get('arquivo', '-'))
        if os.path.exists(arq):
            corpo.paste(Image.open(arq).convert('RGB').resize((w - 20, (w - 20) * 9 // 16)), (x + 10, y + 10))
        else:
            d.rounded_rectangle((x + 10, y + 10, x + w - 10, y + 10 + (w - 20) * 9 // 16), radius=8,
                                fill=(236, 233, 226))
            d.text((x + w / 2, y + 10 + (w - 20) * 9 // 32), 'falta gerar', font=fonte(TEXTO, 17), fill=SUAVE,
                   anchor='mm')
        d.text((x + 12, y + 20 + (w - 20) * 9 // 16), c['id'], font=fonte(NEGRITO, 17), fill=VERDE)
        d.text((x + 12, y + 42 + (w - 20) * 9 // 16), f"{c['tipo']} · {c['status']}", font=fonte(TEXTO, 14),
               fill=SUAVE)
    empilhar([cabecalho('Os cenários', 'tipo "cenario" = vazio, para o personagem recortado; "cena" = com gente dentro',
                        corpo.width), corpo], saida)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pecas')
    ap.add_argument('--saida', default=os.path.join(BIB, 'pranchas'))
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    bib = json.load(open(os.path.join(BIB, 'biblioteca.json'), encoding='utf-8'))
    assets = os.path.join(RAIZ, 'cerebro', 'assets', 'kromo')
    grade_de_pecas([(e['id'], e['status']) for e in bib['expressoes']], assets, 7, (210, 250),
                   'As expressões do Kromo', 'o nome embaixo é o que vai em "peca" (com "expressao-" na frente)',
                   os.path.join(a.saida, 'kromo-expressoes.jpg'))
    grade_de_pecas([(p['id'], p['status']) for p in bib['poses']], assets, 5, (260, 300),
                   'As poses do Kromo', 'o nome embaixo é o que vai em "peca"', os.path.join(a.saida, 'kromo-poses.jpg'))
    curvas(os.path.join(a.saida, 'curvas.jpg'))
    temas(bib, os.path.join(a.saida, 'temas.jpg'))
    cenarios(bib, os.path.join(a.saida, 'cenarios.jpg'))
    ids = {m['demo']: m['id'] for k in ('movimentos', 'camera') for m in bib[k] if m.get('demo')}
    with tempfile.TemporaryDirectory() as tmp:
        pecas = a.pecas
        if not pecas:
            pecas = os.path.join(tmp, 'pecas')
            subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'avatar_pecas.py'),
                            os.path.join(RAIZ, 'producao/avatar/oficial'), pecas], check=True)
        tiras(quadros_dos_movimentos(pecas), ids, 6, os.path.join(a.saida, 'movimentos'))


if __name__ == '__main__':
    main()
