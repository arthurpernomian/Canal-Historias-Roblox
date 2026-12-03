# Uso: python3 -I ferramentas/montar_teste.py PASTA [--pecas PASTA_DAS_PECAS] [--previa]
#
# Monta um vídeo de teste (B') de um trecho do roteiro, seguindo PASTA/montagem.json:
# - narração da ElevenLabs com tempos por palavra; as pausas são encurtadas e o ritmo
#   vai para as palavras por minuto pedidas;
# - um corte por linha do roteiro, com o cenário, as peças do Kromo e as inserções;
# - legenda de uma palavra por vez, com as palavras-chave em vermelho;
# - música por baixo da voz, com as paradas da coluna Som ("música para N s": a música
#   some do fim da linha até N s depois), e os efeitos da coluna Som que têm som pronto;
# - volume final de -14 LUFS.
# --previa salva só um quadro do meio de cada plano em PASTA/previa/, para conferir rápido.
# Sem --pecas, as peças do Kromo são geradas com ferramentas/avatar_pecas.py.
import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import signal

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from montagem import (envelope_da_musica, janela_do_zoom, janelas_da_legenda,  # noqa: E402
                      mapear, marcar_chaves, palavras_do_alinhamento, planos,
                      primeira_palavra_das_linhas, silencios, texto_da_legenda,
                      trechos_mantidos)
from roteiro_medir import ler_linhas  # noqa: E402

W, H, QPS, SR = 1920, 1080, 30, 48000
TELA = (2304, 1296)  # cada plano é montado 20% maior que o vídeo, para o zoom não perder nitidez
FONTE = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
VERMELHO = (235, 35, 40)


# ---------- som ----------

def ler_audio(arq, canais=1):
    bruto = subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-f', 'f32le', '-ac', str(canais),
                            '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(bruto, np.float32).astype(np.float64)
    return y if canais == 1 else y.reshape(-1, canais)


def juntar(y, trechos, fade=0.005):
    nf, partes = int(fade * SR), []
    for a, b in trechos:
        p = y[int(round(a * SR)):int(round(b * SR))].copy()
        if len(p) > 2 * nf:
            p[:nf] *= np.linspace(0, 1, nf)
            p[-nf:] *= np.linspace(1, 0, nf)
        partes.append(p)
    return np.concatenate(partes)


def mudar_ritmo(y, fator, tmp):
    if abs(fator - 1) < 0.005:
        return y
    a, b = os.path.join(tmp, 'ritmo-a.wav'), os.path.join(tmp, 'ritmo-b.wav')
    sf.write(a, y, SR, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', f'rubberband=tempo={fator:.4f}', b],
                   check=True)
    return sf.read(b)[0]


def preparar_narracao(pasta, cfg, narracoes, tmp):
    y = ler_audio(os.path.join(pasta, cfg['audio']))
    with open(os.path.join(pasta, cfg['alinhamento']), encoding='utf-8') as f:
        pal = palavras_do_alinhamento(json.load(f))
    inicios = primeira_palavra_das_linhas(narracoes, [p['texto'] for p in pal])
    trechos = trechos_mantidos(silencios(y, SR, cfg.get('limiar_db', -38.0)), len(y) / SR,
                               cfg['max_pausa'])
    y = juntar(y, trechos)
    for p in pal:
        p['ini'], p['fim'] = mapear(p['ini'], trechos), mapear(p['fim'], trechos)
    fala = pal[-1]['fim'] - pal[0]['ini']
    fator = min(max(fala / (len(pal) * 60 / cfg['ppm']), 0.85), 1.25)
    y = mudar_ritmo(y, fator, tmp)
    zero = max(pal[0]['ini'] / fator - 0.1, 0.0)
    y = y[int(zero * SR):]
    for p in pal:
        p['ini'], p['fim'] = p['ini'] / fator - zero, p['fim'] / fator - zero
    return y, pal, inicios, fator


def rms_db_na_fala(y, pal, janela=4096):
    k = len(y) // janela
    r = np.sqrt((y[:k * janela].reshape(k, janela) ** 2).mean(axis=1))
    t = (np.arange(k) + 0.5) * janela / SR
    fala = np.zeros(k, bool)
    for p in pal:
        fala |= (t >= p['ini']) & (t <= p['fim'])
    return 20 * np.log10(np.median(r[fala]) + 1e-12)


def voz_no_alto_falante(voz, a, b, cauda=0.35):
    """Troca a voz entre a e b (segundos) pela mesma voz saindo de um alto-falante de
    corredor: faixa de telefone, um pouco de distorção e eco."""
    ia, ib = int(a * SR), int(b * SR)
    ic = min(int((b + cauda) * SR), len(voz))
    seco = np.zeros(ic - ia)
    seco[:ib - ia] = voz[ia:ib]
    z = signal.sosfilt(signal.butter(4, [450, 3400], btype='bandpass', fs=SR, output='sos'), seco)
    z = np.tanh(2.5 * z / (np.abs(z).max() + 1e-12))
    eco = z.copy()
    for atraso, ganho in ((0.08, 0.35), (0.16, 0.2), (0.26, 0.1)):
        d = int(atraso * SR)
        eco[d:] += ganho * z[:-d]
    eco *= np.sqrt(np.mean(voz[ia:ib] ** 2)) / (np.sqrt(np.mean(eco[:ib - ia] ** 2)) + 1e-12)
    nf, nc = int(0.015 * SR), int(0.1 * SR)
    eco[:nf] *= np.linspace(0, 1, nf)
    eco[-nc:] *= np.linspace(1, 0, nc)
    seca = np.ones(len(voz))
    seca[ia:ib] = 0
    seca[ia:ia + nf] = np.linspace(1, 0, nf)
    seca[ib - nf:ib] = np.linspace(0, 1, nf)
    saida = voz * seca
    saida[ia:ic] += eco
    return saida


def efeito_chiado_de_alto_falante(dur, rng):
    """Chiado com estalos e zumbido de rede, com um clique ao ligar e outro ao desligar."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    chiado = signal.sosfilt(signal.butter(2, [1500, 7000], btype='bandpass', fs=SR, output='sos'),
                            rng.standard_normal(n))
    chiado *= 0.06 / (np.abs(chiado).max() + 1e-12) * (0.75 + 0.25 * np.sin(2 * np.pi * 3.1 * t))
    k = np.arange(300)
    for i in rng.integers(0, max(n - 300, 1), size=int(dur * 18)):
        chiado[i:i + 300] += (rng.uniform(0.1, 0.35) * rng.choice([-1, 1]) * np.exp(-k / 25)
                              * rng.standard_normal(300))[:len(chiado[i:i + 300])]
    chiado += 0.02 * np.sin(2 * np.pi * 60 * t) + 0.015 * np.sin(2 * np.pi * 120 * t)
    nk = int(0.05 * SR)
    kk = np.arange(nk) / SR
    clique = 0.5 * np.sin(2 * np.pi * 95 * kk) * np.exp(-kk / 0.012)
    for pos in (0, n - nk):
        chiado[pos:pos + nk] += clique
    nf = int(0.03 * SR)
    chiado[-nf:] *= np.linspace(1, 0, nf)
    return chiado


EFEITOS = {'chiado de alto-falante': efeito_chiado_de_alto_falante}


def itens_do_som(som):
    return [x.strip() for x in som.split(';') if x.strip()]


def montar_som(pasta, m, linhas, voz, pal, inicios, tempos, total):
    n = int(round(total * SR))
    voz = np.pad(voz, (0, max(0, n - len(voz))))[:n]
    fim_da_linha = [pal[(inicios + [len(pal)])[i + 1] - 1]['fim'] for i in range(len(linhas))]
    for i in m.get('voz_alto_falante', []):
        voz = voz_no_alto_falante(voz, pal[inicios[i]]['ini'] - 0.03, fim_da_linha[i] + 0.03)

    efeitos, paradas, avisos, rng = np.zeros(n), [], [], np.random.default_rng(7)
    for i, linha in enumerate(linhas):
        for item in itens_do_som(linha['som']):
            par = re.match(r'música para (\d+(?:[.,]\d+)?)\s*s', item)
            if par:
                paradas.append((fim_da_linha[i], fim_da_linha[i] + float(par.group(1).replace(',', '.'))))
            elif item.startswith('efeito:'):
                nome = item.split(':', 1)[1].strip()
                if nome not in EFEITOS:
                    avisos.append(f'efeito sem som pronto: {nome}')
                    continue
                a = tempos[i][0]
                e = EFEITOS[nome](fim_da_linha[i] + 0.2 - a, rng)
                ia = int(a * SR)
                efeitos[ia:ia + len(e)] += e[:n - ia]

    cfg = m['musica']
    arq = os.path.join(pasta, cfg['arquivo'])
    if not os.path.exists(arq):
        subprocess.run(['curl', '-s', '--fail', '-o', arq, cfg['url']], check=True)
    mus = ler_audio(arq, canais=2)
    ini = int(cfg.get('comeco', 0) * SR)
    mus = mus[ini:]
    if len(mus) < n:
        mus = np.tile(mus, (n // len(mus) + 1, 1))
    mus = signal.sosfilt(signal.butter(2, cfg.get('passa_altas_hz', 180), btype='highpass', fs=SR,
                                       output='sos'), mus[:n], axis=0)
    ganho = rms_db_na_fala(voz, pal) - cfg['abaixo_da_voz_db'] - rms_db_na_fala(mus.mean(axis=1), pal)
    mus *= 10 ** (ganho / 20)
    mus *= envelope_da_musica(n, SR, paradas, fim_some=m.get('final', 1.2))[:, None]
    medido = rms_db_na_fala(voz, pal) - rms_db_na_fala(mus.mean(axis=1), pal)
    mistura = mus + (voz + efeitos)[:, None]
    return mistura, paradas, avisos, medido


def normalizar(entrada, saida, alvo=-14.0):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', entrada, '-af',
                        f'loudnorm=I={alvo}:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True, check=True)
    med = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
    filtro = (f"loudnorm=I={alvo}:TP=-1.5:LRA=11:measured_I={med['input_i']}:"
              f"measured_TP={med['input_tp']}:measured_LRA={med['input_lra']}:"
              f"measured_thresh={med['input_thresh']}:offset={med['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', entrada, '-af', filtro, '-ar', str(SR), saida],
                   check=True)


def lufs(arq):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', arq, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True, check=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1])


# ---------- imagem ----------

def fonte(tamanho):
    return ImageFont.truetype(FONTE, max(8, round(tamanho)))


def carregar_fundo(pasta, arq):
    im = Image.open(os.path.join(pasta, arq)).convert('RGB')
    if im.size != TELA:
        im = im.resize(TELA, Image.LANCZOS)
    return im.convert('RGBA')


def montar_cartao(fundo, c):
    base = fundo.convert('RGB').filter(ImageFilter.GaussianBlur(40))
    base = Image.eval(base, lambda v: int(v * 0.45)).convert('RGBA')
    esc = c.get('escala', 0.74)
    w, h = round(TELA[0] * esc), round(TELA[1] * esc)
    x, y = (TELA[0] - w) // 2, round(c.get('y', 0.03) * TELA[1])
    sombra = Image.new('RGBA', TELA, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rectangle((x + 10, y + 16, x + w + 10, y + h + 16), fill=(0, 0, 0, 150))
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(18)))
    base.alpha_composite(fundo.resize((w, h), Image.LANCZOS), (x, y))
    return base


def colar_peca(tela, fundo, pecas, c):
    peca = Image.open(os.path.join(pecas, c['peca'] + '.png')).convert('RGBA')
    alfa = np.asarray(peca)[:, :, 3]
    ys, xs = np.nonzero(alfa > 10)
    peca = peca.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    alt = c['altura'] * TELA[1]
    peca = peca.resize((round(peca.width * alt / peca.height), round(alt)), Image.LANCZOS)
    if 'tom' in c:
        a = np.asarray(peca).astype(float)
        a[:, :, :3] *= np.array(c['tom'])
        peca = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    cx, base = c['x'] * TELA[0], c['base'] * TELA[1]
    camada = Image.new('RGBA', TELA, (0, 0, 0, 0))
    if c.get('sombra'):
        sw, sh = peca.width * 0.62, peca.height * 0.05
        ImageDraw.Draw(camada).ellipse((cx - sw / 2, base - sh * 0.75, cx + sw / 2, base + sh * 0.25),
                                       fill=(0, 0, 0, 110))
        camada = camada.filter(ImageFilter.GaussianBlur(14))
    camada.paste(peca, (round(cx - peca.width / 2), round(base - peca.height)), peca)
    tela.alpha_composite(camada)
    if 'frente_abaixo_de' in c:
        y = round(c['frente_abaixo_de'] * TELA[1])
        tela.paste(fundo.crop((0, y, TELA[0], TELA[1])), (0, y))


def desenhar_ranking(tela, c):
    larg, Ht = round(c['largura'] * TELA[0]), TELA[1]
    f_tit, f_lin = fonte(Ht * 0.04), fonte(Ht * 0.036)
    pad, alt_tit, alt_lin = round(Ht * 0.022), round(Ht * 0.07), round(Ht * 0.058)
    alt = pad * 2 + alt_tit + alt_lin * len(c['linhas'])
    painel = Image.new('RGBA', (larg, alt), (0, 0, 0, 0))
    d = ImageDraw.Draw(painel)
    d.rounded_rectangle((0, 0, larg - 1, alt - 1), radius=pad, fill=(16, 20, 36, 225),
                        outline=(255, 255, 255, 70), width=3)
    d.text((larg / 2, pad + alt_tit / 2), c['titulo'], font=f_tit, fill='white', anchor='mm')
    y = pad + alt_tit
    for pos, nome, nota in c['linhas']:
        meio = y + alt_lin / 2
        if not nome.strip('. '):
            d.text((larg / 2, meio), '• • •', font=f_lin, fill=(170, 175, 190), anchor='mm')
        else:
            if nome == c.get('destaque'):
                d.rounded_rectangle((pad / 2, y + 4, larg - pad / 2, y + alt_lin - 4), radius=10,
                                    fill=VERMELHO + (235,))
            d.text((pad * 1.2, meio), pos, font=f_lin, fill='white', anchor='lm')
            d.text((pad * 1.2 + larg * 0.2, meio), nome, font=f_lin, fill='white', anchor='lm')
            d.text((larg - pad * 1.2, meio), nota, font=f_lin, fill='white', anchor='rm')
        y += alt_lin
    tela.alpha_composite(painel, (round(c['x'] * TELA[0]), round(c['y'] * Ht)))


def desenhar_titulo(tela, c):
    f = fonte(c.get('tamanho', 0.09) * TELA[1])
    x, y = TELA[0] / 2, c.get('y', 0.12) * TELA[1]
    borda = max(4, round(f.size * 0.1))
    sombra = Image.new('RGBA', TELA, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).text((x + borda, y + borda), c['texto'], font=f, fill=(0, 0, 0, 160),
                                anchor='mm', stroke_width=borda, stroke_fill=(0, 0, 0, 160))
    tela.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(tela).text((x, y), c['texto'], font=f, fill=tuple(c.get('cor', (255, 214, 0))),
                              anchor='mm', stroke_width=borda, stroke_fill='black')


def desenhar_relogio(tela, c):
    """Pinta por cima do mostrador de um relógio da imagem, com os ponteiros na hora pedida."""
    k = 4
    r = c['raio'] * TELA[1] * k
    lado = int(2 * r) + 8
    o = lado / 2
    img = Image.new('RGBA', (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((o - r, o - r, o + r, o + r), fill=tuple(c.get('fundo', (214, 217, 228))) + (255,))
    tinta = tuple(c.get('tinta', (30, 34, 40))) + (255,)

    def traco(graus, de, ate, largura):
        a = math.radians(graus)
        dx, dy = math.sin(a), -math.cos(a)
        d.line((o + dx * r * de, o + dy * r * de, o + dx * r * ate, o + dy * r * ate), fill=tinta,
               width=round(r * largura))

    for i in range(12):
        traco(i * 30, 0.70, 0.86, 0.07)
    hora, minuto = c['hora'] % 12, c['minuto']
    traco((hora + minuto / 60) * 30, -0.12, 0.50, 0.11)
    traco(minuto * 6, -0.12, 0.76, 0.075)
    d.ellipse((o - r * 0.1, o - r * 0.1, o + r * 0.1, o + r * 0.1), fill=tinta)
    # um pouco desfocado, como o resto da imagem
    img = img.resize((lado // k, lado // k), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.7))
    tela.alpha_composite(img, (round(c['cx'] * TELA[0] - img.width / 2),
                               round(c['cy'] * TELA[1] - img.height / 2)))


def montar_plano(pasta, pecas, pl):
    fundo = carregar_fundo(pasta, pl['fundo'])
    tela = montar_cartao(fundo, pl['cartao']) if 'cartao' in pl else fundo.copy()
    for c in pl.get('camadas', []):
        if c['tipo'] == 'peca':
            colar_peca(tela, fundo, pecas, c)
        elif c['tipo'] == 'ranking':
            desenhar_ranking(tela, c)
        elif c['tipo'] == 'titulo':
            desenhar_titulo(tela, c)
        elif c['tipo'] == 'relogio':
            desenhar_relogio(tela, c)
        else:
            raise ValueError(f"camada desconhecida: {c['tipo']}")
    return tela.convert('RGB')


def faixas_da_legenda(pal, cfg):
    """Uma imagem (largura do vídeo) por palavra, com a posição vertical dela."""
    tam = round(cfg.get('tamanho', 0.105) * H)
    f, borda = fonte(tam), round(tam * 0.09)
    alt = round(tam * 2.2)
    y0 = round(cfg.get('altura', 0.82) * H - alt / 2)
    vermelho = marcar_chaves([p['texto'] for p in pal], cfg.get('chaves', []))
    faixas = []
    for p, v in zip(pal, vermelho):
        img = Image.new('RGBA', (W, alt), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((W / 2, alt / 2), texto_da_legenda(p['texto']), font=f,
                                 fill=VERMELHO if v else 'white', anchor='mm', stroke_width=borda,
                                 stroke_fill='black')
        faixas.append(img)
    return faixas, y0


def quadro(t, stills, m, tempos, janelas, faixas, y0):
    k = next(i for i, (a, b) in enumerate(tempos) if t < b or i == len(tempos) - 1)
    pl, (a, b) = m['planos'][k], tempos[k]
    z0, z1 = pl.get('zoom', (1.0, 1.0))
    cx, cy = pl.get('centro', (0.5, 0.5))
    u = min(max((t - a) / (b - a), 0.0), 1.0)
    img = stills[k].resize((W, H), Image.BICUBIC,
                           box=janela_do_zoom(TELA[0], TELA[1], z0 + (z1 - z0) * u, cx, cy))
    for (ini, fim), faixa in zip(janelas, faixas):
        if ini <= t < fim:
            img.paste(faixa, (0, y0), faixa)
            break
    return img


# ---------- tudo junto ----------

def main():
    p = argparse.ArgumentParser(description="Monta um vídeo de teste (B') de um trecho do roteiro.")
    p.add_argument('pasta')
    p.add_argument('--pecas', help='pasta com as peças do Kromo (saída do avatar_pecas.py)')
    p.add_argument('--previa', action='store_true', help='só um quadro de cada plano, em PASTA/previa/')
    a = p.parse_args()
    pasta = os.path.abspath(a.pasta)
    with open(os.path.join(pasta, 'montagem.json'), encoding='utf-8') as f:
        m = json.load(f)
    with open(os.path.join(RAIZ, m['roteiro']), encoding='utf-8') as f:
        linhas = [x for x in ler_linhas(f.read()) if x['bloco'] == m['bloco']][:m['linhas']]
    if len(linhas) != len(m['planos']):
        raise SystemExit(f"o trecho tem {len(linhas)} linhas e a montagem, {len(m['planos'])} planos")

    with tempfile.TemporaryDirectory() as tmp:
        pecas = a.pecas
        if not pecas:
            pecas = os.path.join(tmp, 'pecas')
            subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'avatar_pecas.py'),
                            os.path.join(RAIZ, 'producao/avatar/oficial'), pecas], check=True)

        voz, pal, inicios, fator = preparar_narracao(pasta, m['narracao'],
                                                     [x['narracao'] for x in linhas], tmp)
        total = pal[-1]['fim'] + m.get('final', 1.2)
        tempos = planos([pal[i]['ini'] for i in inicios], total)
        janelas = janelas_da_legenda(pal)
        faixas, y0 = faixas_da_legenda(pal, m.get('legenda', {}))
        stills = [montar_plano(pasta, pecas, pl) for pl in m['planos']]

        if a.previa:
            os.makedirs(os.path.join(pasta, 'previa'), exist_ok=True)
            for k, (ini, fim) in enumerate(tempos):
                quadro((ini + fim) / 2, stills, m, tempos, janelas, faixas, y0).save(
                    os.path.join(pasta, 'previa', f'plano-{k + 1:02d}.jpg'), quality=88)
            print('prévia em', os.path.join(pasta, 'previa'))
            return

        mistura, paradas, avisos, medido = montar_som(pasta, m, linhas, voz, pal, inicios, tempos, total)
        bruto, final = os.path.join(tmp, 'mistura.wav'), os.path.join(tmp, 'final.wav')
        sf.write(bruto, mistura, SR, subtype='FLOAT')
        normalizar(bruto, final)

        saida = os.path.join(pasta, m.get('saida', 'teste.mp4'))
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                               '-s', f'{W}x{H}', '-r', str(QPS), '-i', '-', '-i', final,
                               '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium',
                               '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                               '-shortest', '-movflags', '+faststart', saida], stdin=subprocess.PIPE)
        for i in range(int(math.ceil(total * QPS))):
            ff.stdin.write(quadro(i / QPS, stills, m, tempos, janelas, faixas, y0).tobytes())
        ff.stdin.close()
        if ff.wait() != 0:
            raise SystemExit('o ffmpeg falhou')

    fala = pal[-1]['fim'] - pal[0]['ini']
    print(f'vídeo: {saida}')
    print(f'duração {total:.1f} s | {len(pal)} palavras em {fala:.1f} s = {len(pal) / fala * 60:.0f} '
          f'palavras por minuto (ritmo da voz x{fator:.3f})')
    print(f'{len(tempos)} planos = {len(tempos) / total * 60:.0f} cortes por minuto | '
          f'plano mais curto {min(b - a for a, b in tempos):.1f} s, mais longo {max(b - a for a, b in tempos):.1f} s')
    print(f'música {medido:.1f} dB abaixo da voz | paradas da música: '
          + (', '.join(f'{x:.1f}–{y:.1f} s' for x, y in paradas) or 'nenhuma'))
    print(f'volume final: {lufs(saida):.1f} LUFS')
    for k, (ini, fim) in enumerate(tempos):
        print(f'  plano {k + 1}: {ini:5.2f}–{fim:5.2f} s  {linhas[k]["narracao"][:60]}')
    for av in avisos:
        print('aviso:', av)


if __name__ == '__main__':
    main()
