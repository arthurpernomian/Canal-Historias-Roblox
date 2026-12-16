"""Junta a biblioteca (index.html, fotos, cenas e clipes) num arquivo só, para publicar. Uso: python -I juntar.py SAIDA.html"""
import base64
import json
import os
import sys

R = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(R, 'index.html'), encoding='utf-8').read()
A = {}
for p in ('fotos', 'cenas', 'clipes'):
    for f in sorted(os.listdir(os.path.join(R, p))):
        tipo = 'video/mp4' if f.endswith('.mp4') else 'image/webp'
        A[f'{p}/{f}'] = f'data:{tipo};base64,' + base64.b64encode(open(os.path.join(R, p, f), 'rb').read()).decode()
for a, b in (('src="fotos/capa.webp"', f'src="{A.pop("fotos/capa.webp")}"'), ('src="fotos/bolas.webp"', f'src="{A.pop("fotos/bolas.webp")}"'),
             ('src="${s}.webp"', 'src="${A[s+\'.webp\']}"'), ('src="clipes/${i}.mp4"', 'src="${A[`clipes/${i}.mp4`]}"'),
             ('const $=i=>', 'const A=' + json.dumps(A, separators=(',', ':')) + ',$=i=>')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(sys.argv[1], 'w', encoding='utf-8').write(s)
