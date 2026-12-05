"""Monta o PDF com as 50 referências visuais do canal, para fixar na conversa do ChatGPT.

Uso: python3 -I ferramentas/referencias_visuais.py [--saida PDF]

Lê cerebro/chatgpt/referencias-visuais.json (as imagens, os títulos e as notas) e as regras de
cerebro/chatgpt/instrucoes.txt. Cada referência vira uma página: a imagem grande e, ao lado, o que
copiar dela e as cores principais, medidas na própria imagem. O texto fica no PDF como texto (não
como imagem), para o ChatGPT conseguir ler.
"""
import argparse
import colorsys
import io
import json
import os

from PIL import Image
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONTE_NEGRITO = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
LARG, ALT = landscape(A4)
MARGEM = 28


def sem_fundo(caminho):
    """A imagem em RGB; o fundo transparente vira branco."""
    im = Image.open(caminho).convert('RGBA')
    fundo = Image.new('RGBA', im.size, (255, 255, 255, 255))
    fundo.alpha_composite(im)
    return im, fundo.convert('RGB')


def cores_principais(im_rgba, n=6):
    """As n cores que mais aparecem (sem o fundo transparente), com a fração de cada uma."""
    im = im_rgba.copy()
    im.thumbnail((240, 240))
    px = [p[:3] for p in im.getdata() if p[3] > 200]
    if not px:
        return []
    amostra = Image.new('RGB', (len(px), 1))
    amostra.putdata(px)
    q = amostra.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    contagem = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in contagem)
    return [((pal[3 * i], pal[3 * i + 1], pal[3 * i + 2]), c / total) for c, i in contagem[:n]]


def saturacao_media(im_rgba):
    im = im_rgba.copy()
    im.thumbnail((200, 200))
    vals = [colorsys.rgb_to_hsv(*(v / 255 for v in p[:3]))[1] for p in im.getdata() if p[3] > 200]
    return sum(vals) / len(vals) if vals else 0.0


def quebrar(texto, fonte, tamanho, largura):
    linhas, atual = [], ''
    for palavra in texto.split():
        teste = (atual + ' ' + palavra).strip()
        if pdfmetrics.stringWidth(teste, fonte, tamanho) <= largura:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def escrever(c, texto, x, y, largura, tamanho=10, fonte='F', entrelinha=1.3, recuo=''):
    for i, linha in enumerate(quebrar(texto, fonte, tamanho, largura - pdfmetrics.stringWidth(recuo, fonte, tamanho))):
        c.setFont(fonte, tamanho)
        c.drawString(x, y, (recuo if i == 0 else ' ' * len(recuo)) + linha if recuo else linha)
        y -= tamanho * entrelinha
    return y


def pagina_de_regras(c, instrucoes, total):
    c.setFillColorRGB(0.65, 0.82, 0.17)
    c.rect(0, ALT - 70, LARG, 70, fill=1, stroke=0)
    c.setFillColorRGB(0, 0, 0)
    c.setFont('FB', 22)
    c.drawString(MARGEM, ALT - 45, f'As {total} referências visuais do canal do Kromo')
    y = ALT - 95
    y = escrever(c, 'Para que serve: fixe este arquivo na conversa (ou no projeto) do ChatGPT. Toda imagem nova do '
                 'canal tem que parecer que saiu do mesmo jogo que estas. Cada página mostra uma imagem aprovada e '
                 'diz o que copiar dela. O pedido de cada imagem (o prompt) diz o que desenhar; este arquivo diz COMO '
                 'desenhar. Se o pedido e este arquivo discordarem, vale o pedido para o conteúdo e este arquivo '
                 'para o estilo.', MARGEM, y, LARG - 2 * MARGEM, 11, 'F')
    y -= 8
    for bloco in instrucoes:
        c.setFont('FB', 12)
        c.drawString(MARGEM, y, bloco[0])
        y -= 16
        for linha in bloco[1]:
            y = escrever(c, linha, MARGEM, y, LARG - 2 * MARGEM, 9.5, 'F', recuo='• ')
            if y < 40:
                c.showPage()
                y = ALT - MARGEM
        y -= 6
    c.showPage()


def blocos_das_instrucoes(caminho):
    """As partes do instrucoes.txt que valem como regra de estilo: título em maiúsculas + linhas."""
    queremos = ('O ESTILO', 'O KROMO', 'OS LUGARES E AS PESSOAS DO FUNDO', 'CONSISTÊNCIA')
    blocos, atual = [], None
    for linha in open(caminho, encoding='utf-8').read().split('\n'):
        t = linha.strip()
        titulo = t.split('(')[0].strip()
        if titulo and titulo.upper() == titulo and any(ch.isalpha() for ch in titulo) and not t.startswith('-'):
            atual = None
            for q in queremos:
                if t.startswith(q):
                    atual = (t, [])
                    blocos.append(atual)
        elif atual is not None and t:
            atual[1].append(t.lstrip('- ').strip())
    return blocos


def pagina_da_referencia(c, n, total, grupo, item):
    im_rgba, im = sem_fundo(os.path.join(RAIZ, item['arquivo']))
    # faixa do grupo
    c.setFillColorRGB(0.65, 0.82, 0.17)
    c.rect(0, ALT - 34, LARG, 34, fill=1, stroke=0)
    c.setFillColorRGB(0, 0, 0)
    c.setFont('FB', 11)
    c.drawString(MARGEM, ALT - 22, grupo)
    c.drawRightString(LARG - MARGEM, ALT - 22, f'Referência {n} de {total}')
    # a imagem, à esquerda
    area_w, area_h = LARG * 0.6 - MARGEM, ALT - 34 - 2 * MARGEM
    esc = min(area_w / im.width, area_h / im.height)
    w, h = im.width * esc, im.height * esc
    menor = im.copy()
    menor.thumbnail((1600, 1600))
    buf = io.BytesIO()
    menor.save(buf, 'JPEG', quality=85)
    buf.seek(0)
    x0, y0 = MARGEM + (area_w - w) / 2, MARGEM + (area_h - h) / 2
    c.drawImage(ImageReader(buf), x0, y0, w, h)
    c.setStrokeColorRGB(0.8, 0.8, 0.8)
    c.rect(x0, y0, w, h, fill=0, stroke=1)
    # o texto, à direita
    tx, tw = LARG * 0.6 + 8, LARG * 0.4 - MARGEM - 8
    y = ALT - 34 - MARGEM - 4
    c.setFillColorRGB(0, 0, 0)
    y = escrever(c, f'{n}. {item["titulo"]}', tx, y, tw, 14, 'FB')
    y = escrever(c, item['tipo'] + f' · {im_rgba.width}x{im_rgba.height} px', tx, y - 2, tw, 9, 'F')
    y -= 8
    c.setFont('FB', 10.5)
    c.drawString(tx, y, 'O que copiar desta imagem:')
    y -= 15
    for nota in item['notas']:
        y = escrever(c, nota, tx, y, tw, 9.5, 'F', recuo='• ')
        y -= 3
    y -= 6
    c.setFont('FB', 10.5)
    c.drawString(tx, y, 'Cores principais (medidas na imagem):')
    y -= 18
    cores = cores_principais(im_rgba)
    for i, ((r, g, b), frac) in enumerate(cores):
        cx = tx + (i % 3) * (tw / 3)
        cy = y - (i // 3) * 22
        c.setFillColorRGB(r / 255, g / 255, b / 255)
        c.rect(cx, cy - 4, 16, 14, fill=1, stroke=1)
        c.setFillColorRGB(0, 0, 0)
        c.setFont('F', 8.5)
        c.drawString(cx + 20, cy, f'#{r:02X}{g:02X}{b:02X} {round(frac * 100)}%')
    y -= 22 * ((len(cores) + 2) // 3) + 4
    if item['tipo'].startswith(('Cenário', 'Cena')):  # nas folhas, o fundo liso puxa a média para baixo
        sat = saturacao_media(im_rgba)
        y = escrever(c, f'Saturação média: {sat:.2f} (o canal usa cores vivas: de 0,40 para cima).', tx, y, tw, 8.5, 'F')
    escrever(c, f'Arquivo no projeto: {item["arquivo"]}', tx, MARGEM + 10, tw, 7, 'F')
    c.showPage()


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--saida', default=os.path.join(RAIZ, 'cerebro', 'chatgpt', 'referencias-visuais-do-canal.pdf'))
    a = p.parse_args()
    pdfmetrics.registerFont(TTFont('F', FONTE))
    pdfmetrics.registerFont(TTFont('FB', FONTE_NEGRITO))
    cfg = json.load(open(os.path.join(RAIZ, 'cerebro', 'chatgpt', 'referencias-visuais.json'), encoding='utf-8'))
    itens = [(g['titulo'], i) for g in cfg['grupos'] for i in g['itens']]
    c = canvas.Canvas(a.saida, pagesize=landscape(A4))
    c.setTitle('As referências visuais do canal do Kromo')
    pagina_de_regras(c, blocos_das_instrucoes(os.path.join(RAIZ, 'cerebro', 'chatgpt', 'instrucoes.txt')), len(itens))
    for n, (grupo, item) in enumerate(itens, 1):
        pagina_da_referencia(c, n, len(itens), grupo, item)
    c.save()
    print(f'{a.saida}: {len(itens)} referências, {os.path.getsize(a.saida) / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
