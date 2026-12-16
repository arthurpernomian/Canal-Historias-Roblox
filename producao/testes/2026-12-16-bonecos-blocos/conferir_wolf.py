"""Fotos do cabelo do Kromo. Uso: blender -b --python conferir_wolf.py -- SAIDA [wolf|oficial|topete]"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'conferir.py'), encoding='utf-8').read().split("V = (810, 1080)")[0]      # o mesmo estúdio de foto
exec(compile(src, 'conferir.py', 'exec'))
import wolfcut  # noqa: E402

import estilos  # noqa: E402

qual = (quais + ['topete'])[0] if quais[0] != 'kromo' else 'topete'
K = B.kromo(topo=wolfcut.wolf if qual == 'wolf' else estilos.ESTILOS[qual])
r6.pose(K, 1)
estilo.rosto(K, 1, 'confiante', 'lado')
R = (900, 900)
foto('w1', (-0.3, -8.5, 4.5), (0, 0, 4.7), 96, R)
foto('w2', (-5.0, -6.6, 5.6), (0, 0, 4.7), 96, R)
foto('w3', (8.4, -1.0, 5.2), (0, 0, 4.7), 96, R)
foto('w4', (0.6, 8.6, 5.4), (0, 0, 4.65), 96, R)
foto('w5', (3.0, -5.0, 10.2), (0, 0, 4.7), 96, R)
foto('w6', (-6, -16, 4.2), (0, 0, 3.0), 74, R)
