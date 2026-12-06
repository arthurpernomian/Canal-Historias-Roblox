"""Põe o texto na thumbnail (edição; a imagem vem do ChatGPT, sem texto).

Uso:
    python3 -I ferramentas/thumbnail.py RECEITA.json [RECEITA.json ...]

Cada receita é um JSON com:
    {"imagem": "caminho/da/imagem.png",          # relativo à pasta da receita
     "saida": "nome-final.jpg",                  # sai em 1280x720, JPG com menos de 2 MB
     "textos": [{"texto": "QUEM?",
                 "fonte": "LuckiestGuy-Regular",  # um .ttf de ferramentas/fontes/
                 "altura": 0.22,                  # altura das letras, em fração da altura da imagem
                 "x": 0.78, "y": 0.2,             # o centro do texto, em fração da imagem
                 "cor": "#B6FF3B",
                 "contorno": {"cor": "#000000", "largura": 0.12},   # fração da altura das letras
                 "brilho": {"cor": "#7CFF00", "raio": 0.25, "forca": 1.0},
                 "sombra": {"cor": "#000000", "dx": 0.04, "dy": 0.06},
                 "girar": -6,                     # graus (positivo = sentido anti-horário)
                 "tremido": 0.0,                  # 0 a 1: cada letra num ângulo e altura um pouco diferentes
                 "espaco": 0.0}]}                 # espaço extra entre as letras (fração da altura)

Para cada receita, sai também a versão do tamanho do celular (168x94, aumentada
para dar para ver) com "-celular.png" no nome, e um aviso quando:
- as letras têm menos de 15% da altura da imagem (cerebro/testes/emocao-dirigida/tipografia.md);
- o contraste entre a cor das letras e o fundo é menor que 3 para 1 (WCAG) e não há contorno;
- o texto entra no canto de baixo, à direita (onde o YouTube põe a duração).
"""
import json
import math
import os
import random
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.join(AQUI, 'fontes')
LARGURA, ALTURA = 1280, 720
ALTURA_MINIMA = 0.15
CANTO_DO_TEMPO = (0.80, 0.84)  # x e y a partir dos quais o YouTube cobre com a duração


def cor(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def luminancia(rgb):
    def canal(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (canal(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = sorted([luminancia(a), luminancia(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def ajustar_imagem(img):
    """Corta para 16:9 pelo meio e põe em 1280x720."""
    img = img.convert('RGB')
    w, h = img.size
    if w / h > 16 / 9:
        nw = round(h * 16 / 9)
        img = img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = round(w * 9 / 16)
        img = img.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return img.resize((LARGURA, ALTURA), Image.LANCZOS)


def fonte_para_altura(nome, altura_px):
    """A fonte no tamanho em que a letra maiúscula "H" tem `altura_px` de altura."""
    caminho = os.path.join(FONTES, nome if nome.endswith('.ttf') else nome + '.ttf')
    teste = ImageFont.truetype(caminho, 200)
    box = teste.getbbox('H')
    return ImageFont.truetype(caminho, max(8, round(200 * altura_px / (box[3] - box[1]))))


def mascara_do_texto(t, altura_px, seed):
    """A máscara das letras (L), com o tremido e o espaço entre letras, sem girar."""
    fonte = fonte_para_altura(t['fonte'], altura_px)
    espaco = t.get('espaco', 0.0) * altura_px
    tremido = t.get('tremido', 0.0)
    rnd = random.Random(seed)
    letras = []
    for ch in t['texto']:
        box = fonte.getbbox(ch)
        w = max(box[2], 1) + 4
        h = round(altura_px * 2)
        m = Image.new('L', (w + 40, h), 0)
        ImageDraw.Draw(m).text((20, h // 2), ch, font=fonte, fill=255, anchor='lm')
        if tremido and ch.strip():
            m = m.rotate(rnd.uniform(-12, 12) * tremido, resample=Image.BICUBIC)
        letras.append((m, w, rnd.uniform(-0.08, 0.08) * altura_px * tremido if ch.strip() else 0))
    total = sum(w for _, w, _ in letras) + espaco * (len(letras) - 1) + 80
    alto = round(altura_px * 2) + 80
    mask = Image.new('L', (round(total), alto), 0)
    x = 40
    for m, w, dy in letras:
        mask.paste(ImageChops.lighter(mask.crop((round(x) - 20, 40 + round(dy), round(x) - 20 + m.width,
                                                 40 + round(dy) + m.height)), m),
                   (round(x) - 20, 40 + round(dy)))
        x += w + espaco
    return mask.crop(mask.getbbox()) if mask.getbbox() else mask


def desenhar_texto(base, t, seed=0):
    altura_px = t.get('altura', 0.2) * ALTURA
    m = mascara_do_texto(t, altura_px, seed)
    pad = round(altura_px * 0.8)
    m = Image.eval(m, lambda v: v)
    grande = Image.new('L', (m.width + 2 * pad, m.height + 2 * pad), 0)
    grande.paste(m, (pad, pad))
    if t.get('girar'):
        grande = grande.rotate(t['girar'], resample=Image.BICUBIC, expand=True)
    cx, cy = t.get('x', 0.75) * LARGURA, t.get('y', 0.2) * ALTURA
    pos = [round(cx - grande.width / 2), round(cy - grande.height / 2)]
    # o texto (com o contorno) nunca encosta na borda: empurra para dentro, com 4% de margem
    vis = grande.getbbox() or (0, 0, grande.width, grande.height)
    folga = round(t.get('contorno', {}).get('largura', 0) * altura_px) if 'contorno' in t else 0
    for eixo, lim in ((0, LARGURA), (1, ALTURA)):
        margem = round(0.04 * lim)
        ini = pos[eixo] + vis[eixo] - folga
        fim = pos[eixo] + vis[eixo + 2] + folga
        if fim > lim - margem:
            pos[eixo] -= fim - (lim - margem)
        elif ini < margem:
            pos[eixo] += margem - ini
    pos = tuple(pos)

    camada = Image.new('RGBA', base.size, (0, 0, 0, 0))

    def pintar(mascara, rgb, desloc=(0, 0)):
        nonlocal camada
        tinta = Image.new('RGBA', mascara.size, rgb + (255,))
        tinta.putalpha(mascara)
        c = Image.new('RGBA', base.size, (0, 0, 0, 0))
        c.paste(tinta, (pos[0] + desloc[0], pos[1] + desloc[1]), tinta)
        camada = Image.alpha_composite(camada, c)

    largura_contorno = 0
    if 'contorno' in t:
        largura_contorno = max(1, round(t['contorno'].get('largura', 0.1) * altura_px))
    grosso = grande.filter(ImageFilter.MaxFilter(2 * largura_contorno + 1)) if largura_contorno else grande
    if 'brilho' in t:
        b = t['brilho']
        raio = max(1, round(b.get('raio', 0.2) * altura_px))
        brilho = grosso.filter(ImageFilter.MaxFilter(2 * (raio // 3) + 1)).filter(ImageFilter.GaussianBlur(raio))
        brilho = Image.eval(brilho, lambda v: min(255, round(v * b.get('forca', 1.0))))
        pintar(brilho, cor(b['cor']))
    if 'sombra' in t:
        s = t['sombra']
        pintar(grosso, cor(s.get('cor', '#000000')),
               (round(s.get('dx', 0.04) * altura_px), round(s.get('dy', 0.06) * altura_px)))
    if largura_contorno:
        pintar(grosso, cor(t['contorno'].get('cor', '#000000')))
    pintar(grande, cor(t.get('cor', '#FFFFFF')))

    avisos = []
    if t.get('altura', 0.2) < ALTURA_MINIMA:
        avisos.append(f'"{t["texto"]}": as letras têm {t["altura"]:.0%} da altura (mínimo {ALTURA_MINIMA:.0%})')
    caixa = (pos[0], pos[1], pos[0] + grande.width, pos[1] + grande.height)
    caixa_img = tuple(max(0, min(v, lim)) for v, lim in zip(caixa, (LARGURA, ALTURA, LARGURA, ALTURA)))
    fundo = base.crop(caixa_img).resize((1, 1), Image.BOX).getpixel((0, 0))
    k = contraste(cor(t.get('cor', '#FFFFFF')), fundo)
    if k < 3 and not largura_contorno:
        avisos.append(f'"{t["texto"]}": contraste {k:.1f} para 1 com o fundo, sem contorno')
    alfa = grosso.getbbox()
    if alfa:
        x1, y1 = (pos[0] + alfa[2]) / LARGURA, (pos[1] + alfa[3]) / ALTURA
        if x1 > CANTO_DO_TEMPO[0] and y1 > CANTO_DO_TEMPO[1]:
            avisos.append(f'"{t["texto"]}": entra no canto de baixo, à direita (a duração do vídeo cobre)')
    return Image.alpha_composite(base.convert('RGBA'), camada).convert('RGB'), avisos


def montar(receita_path):
    pasta = os.path.dirname(os.path.abspath(receita_path))
    r = json.load(open(receita_path, encoding='utf-8'))
    img = ajustar_imagem(Image.open(os.path.join(pasta, r['imagem'])))
    avisos = []
    for i, t in enumerate(r.get('textos', [])):
        img, av = desenhar_texto(img, t, seed=i)
        avisos += av
    saida = os.path.join(pasta, r['saida'])
    q = 92
    while True:
        img.save(saida, 'JPEG', quality=q, optimize=True)
        if os.path.getsize(saida) < 2 * 1024 * 1024 or q <= 60:
            break
        q -= 6
    celular = img.resize((168, 94), Image.LANCZOS).resize((504, 282), Image.NEAREST)
    celular.save(os.path.splitext(saida)[0] + '-celular.png')
    return saida, avisos


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for rp in sys.argv[1:]:
        saida, avisos = montar(rp)
        print('ok', saida, f'({os.path.getsize(saida) // 1024} KB)')
        for a in avisos:
            print('  aviso:', a)
