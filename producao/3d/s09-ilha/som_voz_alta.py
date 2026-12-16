"""Mixa o som do S09 com a narração em média uns 14 dB acima da música e dos efeitos, como no S04 aprovado (era 7,5 na trilha da NUVEM).

Uso (Python do kromo3d-venv, com pyloudnorm no PYTHONPATH): python som_voz_alta.py SAIDA.mp3
Parte do mapa da NUVEM sem mudar o mapa: mesmas músicas, efeitos e tempos. Só a música e os efeitos descem; o volume final continua -11 LUFS.
"""
import json
import os
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
SOM = os.path.join(RAIZ, 'roteiros', 's09-ilha-dos-sonhos', 'som-3d')
MUSICA, DUCK, EFEITOS = -4, 10, -7                                    # dB: música nas brechas, quanto ela abaixa com a voz, efeitos

m = json.load(open(os.path.join(SOM, 'mapa-som.json'), encoding='utf-8'))
m['musica_db'] += MUSICA
m['duck_db'] = DUCK
for e in m['eventos']:
    e['db'] = e.get('db', 0) + EFEITOS
for k in ('voz', 'palavras', 'cache'):
    m[k] = os.path.normpath(os.path.join(SOM, m[k]))
mapa = os.path.join(m['cache'], 'mapa-s09-voz-alta.json')
json.dump(m, open(mapa, 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([sys.executable, os.path.join(RAIZ, 'ferramentas', 'mixar_som.py'), mapa, *sys.argv[1:]], check=True)
