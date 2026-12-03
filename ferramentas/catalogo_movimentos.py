# Monta o vídeo do catálogo de movimentos (cerebro/biblioteca/catalogo/movimentos.mp4): cada movimento
# que o montar_teste.py sabe fazer, com o nome e o pedaço do montagem.json que o produz.
# Serve para a biblioteca visual: ver, num lugar só, o que cada palavra do json faz.
# Refaça sempre que o motor de movimento mudar (movimento.py ou montar_teste.py).
#
# Uso: python3 -I ferramentas/catalogo_movimentos.py SAIDA.mp4 [--pecas PASTA_DAS_PECAS]
#      [--fundo IMAGEM]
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
import montar_teste as mt  # noqa: E402

FUNDO = os.path.join(RAIZ, 'producao/testes/2026-12-03-gancho/imagens/rua-segunda.jpg')
FONTE_TEXTO = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'

BUSTO = {'tipo': 'peca', 'x': 0.5, 'base': 1.05, 'altura': 0.92}
CORPO = {'tipo': 'peca', 'x': 0.5, 'base': 0.95, 'altura': 0.72}
PARADA = {'zoom': [1.06, 1.06], 'soco': 0}


def receita_da_camera():
    """A receita da câmera, como está na biblioteca (a parte "camera", id "receita")."""
    with open(os.path.join(RAIZ, 'cerebro/biblioteca/biblioteca.json'), encoding='utf-8') as f:
        return next(c for c in json.load(f)['camera'] if c['id'] == 'receita')['json']['camera']


RECEITA = receita_da_camera()


def porcento(x):
    return f'{x * 100:.1f}'.replace('.', ',')


def peca(base, **kw):
    return dict(base, **kw)


# (título, o pedaço do json, duração em s, plano, batidas da fala em s desde o começo do plano)
DEMOS = [
    ('Entrar de baixo', '"entra": {"de": "baixo"}  (curva: passa e volta)', 2.0,
     dict(PARADA, camadas=[peca(BUSTO, peca='expressao-feliz', entra={'de': 'baixo'}, respira=True)]), []),
    ('Pulo', '"acoes": [{"tipo": "pulo", "em": 0.5}]', 1.8,
     dict(PARADA, camadas=[peca(CORPO, peca='pose-06-pulando', acoes=[{'tipo': 'pulo', 'em': 0.5}])]), []),
    ('Susto', '"acoes": [{"tipo": "susto", "em": 0.5}]', 1.8,
     dict(PARADA, camadas=[peca(BUSTO, peca='expressao-assustado', acoes=[{'tipo': 'susto', 'em': 0.5}])]), []),
    ('Tremer de raiva', '"acoes": [{"tipo": "treme", "em": 0.4, "duracao": 0.8}]', 1.8,
     dict(PARADA, camadas=[peca(BUSTO, peca='expressao-bravo', acoes=[{'tipo': 'treme', 'em': 0.4,
                                                                         'duracao': 0.8}])]), []),
    ('Andar', '"acoes": [{"tipo": "anda", "em": 0.2, "ate": 0.7, "duracao": 1.4}]  (easy ease)', 2.2,
     dict(PARADA, camadas=[peca(CORPO, peca='pose-01-andando', x=0.3,
                                acoes=[{'tipo': 'anda', 'em': 0.2, 'ate': 0.7, 'duracao': 1.4}])]), []),
    ('Virar', '"acoes": [{"tipo": "vira", "em": 0.7}]', 1.8,
     dict(PARADA, camadas=[peca(CORPO, peca='pose-04-apontando', acoes=[{'tipo': 'vira', 'em': 0.7}])]), []),
    ('Sair pela direita', '"acoes": [{"tipo": "sai", "em": 0.9, "para": "direita"}]  (ease in)', 1.8,
     dict(PARADA, camadas=[peca(CORPO, peca='pose-10-acenando', acoes=[{'tipo': 'sai', 'em': 0.9,
                                                                          'para': 'direita'}])]), []),
    ('Respirar (parado, mas vivo)', '"respira": true', 2.6,
     dict(PARADA, camadas=[peca(BUSTO, peca='expressao-confiante', respira=True)]), []),
    ('Balançar de zumbi', '"zumbi": true, "balanca": true', 2.6,
     dict(PARADA, camadas=[peca(BUSTO, peca='expressao-triste', zumbi=True, balanca=True, respira=True)]), []),
    ('Pulinhos na fala', '"fala": true  (um pulinho em cada palavra)', 2.2,
     dict(PARADA, camadas=[peca(BUSTO, peca='expressao-rindo', fala=True, respira=True)]),
     [0.25, 0.55, 0.8, 1.15, 1.45, 1.75]),
    ('Troca seca de expressão', '"trocas": [{"quando": "palavra", "peca": "expressao-surpreso"}]', 2.0,
     dict(PARADA, camadas=[peca(BUSTO, peca='expressao-feliz', respira=True,
                                trocas=[{'em': 1.0, 'peca': 'expressao-surpreso'}])]), []),
    ('Desfoque de movimento: ligado', '"obturador": 0.32 (o padrão)', 1.5,
     dict(PARADA, camadas=[peca(CORPO, peca='pose-02-correndo', entra={'de': 'esquerda', 'duracao': 0.5,
                                                                       'curva': 'freio longo'})]), []),
    ('Desfoque de movimento: desligado', '"obturador": 0', 1.5,
     dict(PARADA, camadas=[peca(CORPO, peca='pose-02-correndo', obturador=0,
                                entra={'de': 'esquerda', 'duracao': 0.5, 'curva': 'freio longo'})]), []),
    ('Câmera: soco no corte', f'"soco": {RECEITA["soco"]}  (aproxima {porcento(RECEITA["soco"])}% em 0,2 s, '
     'no começo de todo plano)', 0.9,
     {'zoom': [1.25, 1.25], 'centro': [0.35, 0.5], 'soco': RECEITA['soco']}, []),
    ('Câmera: soco no corte', f'"soco": {RECEITA["soco"]}', 0.9,
     {'zoom': [1.3, 1.3], 'centro': [0.7, 0.45], 'soco': RECEITA['soco']}, []),
    ('Câmera: soco no corte', f'"soco": {RECEITA["soco"]}', 0.9,
     {'zoom': [1.15, 1.15], 'centro': [0.5, 0.55], 'soco': RECEITA['soco']}, []),
    ('Câmera: a receita (deriva e soco)', '"camera": ' + json.dumps(RECEITA), 3.0,
     {}, []),
    ('Câmera: aproximação dramática', '"zoom": [1.06, 1.3], "curva_zoom": "ease in"', 2.0,
     {'zoom': [1.06, 1.3], 'curva_zoom': 'ease in', 'soco': 0}, []),
]


def rotulo(titulo, codigo, numero):
    img = Image.new('RGBA', (mt.W, mt.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f1, f2 = mt.fonte(54), ImageFont.truetype(FONTE_TEXTO, 30)
    t1 = f'{numero}. {titulo}'
    w = max(d.textlength(t1, font=f1), d.textlength(codigo, font=f2)) + 64
    d.rounded_rectangle((36, 36, 36 + w, 36 + 150), radius=22, fill=(16, 18, 24, 205))
    d.text((68, 56), t1, font=f1, fill='white')
    d.text((68, 128), codigo, font=f2, fill=(150, 230, 120))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--pecas')
    ap.add_argument('--fundo', default=FUNDO)
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        pecas = a.pecas
        if not pecas:
            pecas = os.path.join(tmp, 'pecas')
            subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'avatar_pecas.py'),
                            os.path.join(RAIZ, 'producao/avatar/oficial'), pecas], check=True)
        pasta, arq = os.path.split(os.path.abspath(a.fundo))
        planos, tempos, batidas, rotulos, t = [], [], [], [], 0.0
        numero, anterior = 0, None
        for titulo, codigo, dur, pl, bat in DEMOS:
            planos.append(dict(pl, fundo=arq))
            tempos.append((t, t + dur))
            batidas.append([t + b for b in bat])
            if titulo != anterior:
                numero += 1
            anterior = titulo
            rotulos.append(rotulo(titulo, codigo, numero))
            t += dur
        m = {'planos': planos, 'camera': RECEITA}
        stills = [mt.montar_plano(pasta, pecas, pl) for pl in planos]
        inicios = [[a0] * len(st['animadas']) for (a0, _), st in zip(tempos, stills)]
        video = mt.Video(m, tempos, stills, pecas, inicios, [], [], 0, batidas)
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                               '-s', f'{mt.W}x{mt.H}', '-r', str(mt.QPS), '-i', '-', '-c:v', 'libx264',
                               '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p',
                               '-movflags', '+faststart', a.saida], stdin=subprocess.PIPE)
        for i in range(int(math.ceil(t * mt.QPS))):
            ti = i / mt.QPS
            k = next(j for j, (a0, b0) in enumerate(tempos) if ti < b0 or j == len(tempos) - 1)
            img = video.imagem(ti).convert('RGBA')
            img.alpha_composite(rotulos[k])
            ff.stdin.write(img.convert('RGB').tobytes())
        ff.stdin.close()
        if ff.wait() != 0:
            raise SystemExit('o ffmpeg falhou')
    print(f'{a.saida}: {len(DEMOS)} planos, {t:.1f} s')


if __name__ == '__main__':
    main()
