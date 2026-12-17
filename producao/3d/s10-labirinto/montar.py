"""Monta o S10 com o montador do S09: legenda, contadores, palavras grandes e linhas de impacto desta história.

Uso (Python do kromo3d-venv): python montar.py QUADROS SAIDA.mp4 --som ../../../roteiros/s10-labirinto-ep1/som-3d/s10-som-completo.mp3 [--de 0] [--ate 125.6] [--qps 30] [--crf 18]
"""
import importlib.util
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('montar_s09', os.path.join(AQUI, '..', 's09-ilha', 'montar.py'))
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
T.TMP = 'montagem-s10'
T.PAL = json.load(open(os.path.join(T.RAIZ, 'roteiros', 's10-labirinto-ep1', 'narracao', '01-kromo-3d', 'palavras.json'), encoding='utf-8'))['palavras']
B, V, R, A = T.B_, T.V_, T.R_, '&H0028D6FF'                            # branco, verde, vermelho e amarelo (ASS: azul-verde-vermelho)
T.M4.IMPACTOS = [(0.34, 0.4, 'branco'), (5.98, 0.45, 'ciano'), (7.08, 0.4, 'ciano'), (8.40, 0.4, 'ciano'), (12.84, 0.5, 'amarelo'), (17.36, 0.5, 'ciano'), (19.62, 0.4, 'branco'), (21.80, 0.4, 'amarelo'), (22.68, 0.5, 'branco'), (26.98, 0.5, 'branco'),
                 (32.86, 0.35, 'branco'), (58.66, 0.5, 'amarelo'), (68.98, 0.4, 'branco'), (81.06, 0.45, 'branco'), (91.60, 0.5, 'branco'), (97.00, 0.4, 'branco'), (102.90, 0.4, 'branco'), (114.22, 0.5, 'branco'), (116.04, 0.35, 'branco'), (123.90, 0.5, 'rosa')]
T.CONTADOR = [(27.10, 33.30, 'PARTICIPANTES 1', B), (33.90, 39.30, 'PARTICIPANTES 2', B), (39.70, 42.65, 'PARTICIPANTES 3', B), (43.10, 47.80, 'PARTICIPANTES 4', R),
              (57.40, 61.10, 'TENTATIVA 1', B), (61.30, 64.40, 'TENTATIVA 2', B), (64.64, 69.40, 'TENTATIVA 3', R), (95.70, 98.30, '60:00', R), (106.96, 108.66, '60:00', R), (116.04, 119.60, '59:59', R)]
T.GRANDES = [(22.68, 0.5, 'POF!', A, 0.14), (58.66, 0.55, 'TUM!', A, 0.13), (114.22, 0.7, 'TUMMM...', R, 0.13)]
T.CHAVE = {**dict.fromkeys(('SEQUESTRADO', 'PAROU', 'ESTÁTUA', 'SACO', 'ESCURO', 'SOZINHO', 'VERMELHAS', 'LABIRINTO', 'SOBREVIVAM', 'NUNCA', 'GRANDE', 'RELÓGIO', 'CAPUZ'), 'vermelho'),
           **dict.fromkeys(('PROFESSORA', 'QUATRO', 'GIZ', 'AMARELO', 'TANQUE', 'LIA', 'ANA'), 'amarelo'), 'CASA': 'verde', 'ROBÔ': 'ciano', 'BRILHAVAM': 'ciano', 'SOMBRA': 'ciano'}
if __name__ == '__main__':
    if '--ate' not in sys.argv:
        sys.argv += ['--ate', '125.6']
    T.main()
