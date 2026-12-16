"""Mixa o som do S04 com a narração mais alta: "Só o meu audio da narração tem que ficar mais alto" [usuário, 16/12/2026].

Uso (Python do kromo3d-venv, com pyloudnorm): python som_voz_alta.py SAIDA.mp3
Parte do mapa aprovado da NUVEM (som v6, com a Numbers) sem mudar o mapa: mesmas músicas, efeitos e tempos. Só a música e os efeitos descem em relação
à voz, e o volume final continua o mesmo (-11 LUFS), então quem sobe é a voz. Precisa de producao/som-cache/musica/numbers-sem-voz.wav (fora do git).
"""
import json
import os
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
SOM = os.path.join(RAIZ, 'roteiros', 's04-preso-no-armario', 'som-3d')
MUSICA, DUCK, EFEITOS = -4, 10, -7                                    # dB: música nas brechas, quanto ela abaixa com a voz, efeitos

m = json.load(open(os.path.join(SOM, 'mapa-som.json'), encoding='utf-8'))
m['musica_db'] += MUSICA
m['duck_db'] = DUCK
for e in m['eventos']:
    e['db'] = e.get('db', 0) + EFEITOS
for k in ('voz', 'palavras', 'cache'):
    m[k] = os.path.normpath(os.path.join(SOM, m[k]))
for i in m['musicas'].values():
    if i.get('arquivo'):
        i['arquivo'] = os.path.normpath(os.path.join(SOM, i['arquivo']))
mapa = os.path.join(m['cache'], 'mapa-voz-alta.json')
json.dump(m, open(mapa, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, os.path.join(RAIZ, 'ferramentas', 'mixar_som.py'), mapa, *sys.argv[1:]], check=True)
